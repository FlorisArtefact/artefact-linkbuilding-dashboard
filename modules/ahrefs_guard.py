"""Safety net around every Ahrefs API call (credits are limited; one run once used ~1 million).

- Paused unless AHREFS_ENABLED=1: no network call is made, only results already on disk are used.
- Disk cache (default 30 days): a result is paid for once, also across restarts and for every user of the app.
- Daily cap on real requests (AHREFS_DAILY_CAP, default 300), shared by all sessions via a small state file.
- Circuit breaker: the first 401/402/403/429 stops all further calls for a while, no retry storm.
Pure Python, no Streamlit, so it can be unit-tested without touching the API.
"""
from __future__ import annotations

import hashlib
import json
import os
import threading
import time
from datetime import date
from pathlib import Path

from modules.i18n import t, is_nl

_ROOT = Path(__file__).resolve().parent.parent
CACHE_DIR = Path(os.getenv("AHREFS_CACHE_DIR") or _ROOT / ".cache" / "ahrefs")
CACHE_TTL_DAYS = int(os.getenv("AHREFS_CACHE_DAYS", "30"))
BREAKER_MINUTES = 60
REFRESH_WINDOW_MINUTES = 60   # one refresh may take several requests; they all belong to the same refresh
_lock = threading.Lock()


class AhrefsBlocked(RuntimeError):
    """Raised instead of calling Ahrefs: paused, daily cap reached, or breaker tripped."""


CLIENT = os.getenv("AHREFS_CLIENT", "default")   # the app sets this from the client config: budgets are per client


def set_client(name: str) -> None:
    global CLIENT
    CLIENT = (name or "default").strip() or "default"


def monthly_budget() -> int:
    """Credits (API units) one client may use per calendar month through this app."""
    return int(os.getenv("AHREFS_MONTHLY_UNITS", "200000"))


def estimate_units(endpoint: str, data) -> int:
    """Fallback when Ahrefs does not report the cost in the response headers. Any request costs at least 50 units;
    keyword rows ~12 each (measured 2026-11-04), SERP rows 10 and batch rows 8 (sum of the selected fields, Ahrefs docs)."""
    if not isinstance(data, dict):
        return 50
    return max(50, len(data.get("keywords", [])) * 12, len(data.get("positions", [])) * 10, len(data.get("targets", [])) * 8)


def min_days_between() -> int:
    """A client's Ahrefs data may be refreshed once per this many days (0 = no limit)."""
    return int(os.getenv("AHREFS_MIN_DAYS_BETWEEN", "7"))


def refresh_info(s: dict | None = None) -> dict:
    """last = start of the latest refresh for this client; locked = a new refresh is not allowed yet."""
    s = s if s is not None else _read_state()
    # the newest stored result also counts: a hosted app loses its state file on a restart, the snapshot remembers
    last = max(float(s.get("refresh", {}).get(CLIENT, 0) or 0), last_stored_ts())
    now = time.time()
    open_ = bool(last) and now - last < REFRESH_WINDOW_MINUTES * 60
    nxt = last + min_days_between() * 86400 if last else 0
    return {"last": last or None, "next": nxt or None, "open": open_,
            "locked": bool(last) and not open_ and min_days_between() > 0 and now < nxt}


def daily_cap() -> int:
    return int(os.getenv("AHREFS_DAILY_CAP", "300"))


def enabled() -> bool:
    return os.getenv("AHREFS_ENABLED", "0").strip() == "1"


def _key(endpoint: str, params: dict) -> str:
    raw = endpoint + json.dumps(params, sort_keys=True, default=str)
    return hashlib.sha1(raw.encode()).hexdigest()


def _path(endpoint: str, params: dict) -> Path:
    return CACHE_DIR / f"{_key(endpoint, params)}.json"


def cache_get(endpoint: str, params: dict):
    p = _path(endpoint, params)
    try:
        if p.exists() and time.time() - p.stat().st_mtime < CACHE_TTL_DAYS * 86400:
            return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        pass
    return None


def cache_has(endpoint: str, params: dict) -> bool:
    return cache_get(endpoint, params) is not None


def cache_put(endpoint: str, params: dict, data) -> None:
    try:
        CACHE_DIR.mkdir(parents=True, exist_ok=True)
        _path(endpoint, params).write_text(json.dumps(data), encoding="utf-8")
        if is_stable(endpoint):
            _stable_path(endpoint, params).write_text(
                json.dumps({"client": CLIENT, "endpoint": endpoint, "ts": time.time(), "data": data}), encoding="utf-8")
            _TS_MEMO.clear()
    except Exception:
        pass


# ── Latest stored result, whatever its age ────────────────────────────────────
# For a few slow-moving reports the dashboard keeps showing the last result it has: the weekly/monthly date in the
# request (and the 30-day cache) would otherwise make a chart disappear until someone pays for a refresh. The same
# results can be bundled into one text line (a "snapshot") for a hosted copy of the app that never calls Ahrefs.
STABLE_ENDPOINTS = ("site-explorer/domain-rating-history", "site-explorer/refdomains-history",
                    "site-explorer/metrics-history", "serp-overview/serp-overview", "batch-analysis/batch-analysis")
_VOLATILE = ("date", "date_from", "date_to", "_week")
_SNAPSHOT: dict = {}
_LOADED: set = set()


def is_stable(endpoint: str) -> bool:
    return endpoint in STABLE_ENDPOINTS


def stable_key(endpoint: str, params: dict) -> str:
    return _key(endpoint, {k: v for k, v in params.items() if k not in _VOLATILE})


def _stable_path(endpoint: str, params: dict) -> Path:
    return CACHE_DIR / f"latest-{stable_key(endpoint, params)}.json"


def stored_get(endpoint: str, params: dict):
    """(data, timestamp) of the latest stored result: fresh cache, else the last result on disk, else the snapshot.
    (None, None) when nothing is stored. Never makes a request."""
    d = cache_get(endpoint, params)
    if d is not None:
        try:
            return d, _path(endpoint, params).stat().st_mtime
        except Exception:
            return d, None
    if not is_stable(endpoint):
        return None, None
    try:
        p = _stable_path(endpoint, params)
        if p.exists():
            j = json.loads(p.read_text(encoding="utf-8"))
            return j["data"], j.get("ts")
    except Exception:
        pass
    e = _SNAPSHOT.get(stable_key(endpoint, params))
    return (e["data"], e.get("ts")) if e else (None, None)


_TS_MEMO: dict = {}


def last_stored_ts(client: str | None = None) -> float:
    """When the newest stored result of this client was fetched (0 when there is none). Remembered for a few seconds."""
    c = client or CLIENT
    k = (str(CACHE_DIR), c)
    m = _TS_MEMO.get(k)
    if m and time.time() - m[0] < 20:
        return m[1]
    ts = 0.0
    for p in CACHE_DIR.glob("latest-*.json") if CACHE_DIR.exists() else []:
        try:
            j = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        if j.get("client") == c:
            ts = max(ts, float(j.get("ts") or 0))
    for e in _SNAPSHOT.values():
        if e.get("c") == c:
            ts = max(ts, float(e.get("ts") or 0))
    _TS_MEMO[k] = (time.time(), ts)
    return ts


def stored_all(endpoint: str) -> list:
    """Every stored result of one report, oldest first: [(timestamp, data)]. Disk results of this client plus the
    snapshot. Used where the request itself changes over time (a page list that grows)."""
    found = {}
    for p in sorted(CACHE_DIR.glob("latest-*.json")) if CACHE_DIR.exists() else []:
        try:
            j = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        if j.get("endpoint") == endpoint and j.get("client") == CLIENT:
            found[p.stem[len("latest-"):]] = (j.get("ts") or 0, j["data"])
    for k, e in _SNAPSHOT.items():
        if e.get("ep") == endpoint and k not in found:
            found[k] = (e.get("ts") or 0, e["data"])
    return sorted(found.values(), key=lambda x: x[0])


def export_snapshot(client: str | None = None) -> str:
    """All latest stored results of one client as one compact text line (zlib + base64). '' when there are none."""
    import base64
    import zlib
    out = {}
    for p in sorted(CACHE_DIR.glob("latest-*.json")) if CACHE_DIR.exists() else []:
        try:
            j = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        if j.get("client") == (client or CLIENT):
            out[p.stem[len("latest-"):]] = {"ts": j.get("ts"), "ep": j.get("endpoint"), "c": j.get("client"), "data": j["data"]}
    if not out:
        return ""
    return base64.b64encode(zlib.compress(json.dumps(out, separators=(",", ":")).encode(), 9)).decode()


def load_snapshot(text: str) -> int:
    """Add a snapshot line to the in-memory store (newest result per key wins). Returns the number of results read.
    Keys are specific to a domain, page list or keyword, so snapshots of several clients can live side by side."""
    import base64
    import zlib
    h = hashlib.sha1(str(text).encode()).hexdigest()
    if h in _LOADED:                      # the app reruns on every click: read each snapshot once
        return 0
    try:
        d = json.loads(zlib.decompress(base64.b64decode(str(text).strip())).decode())
    except Exception:
        return 0
    _LOADED.add(h)
    _TS_MEMO.clear()
    n = 0
    for k, e in d.items():
        if isinstance(e, dict) and "data" in e:
            if k not in _SNAPSHOT or (e.get("ts") or 0) >= (_SNAPSHOT[k].get("ts") or 0):
                _SNAPSHOT[k] = e
            n += 1
    return n


def has_snapshot() -> bool:
    return bool(_SNAPSHOT)


def _state_file() -> Path:
    return CACHE_DIR / "_state.json"


def _read_state() -> dict:
    try:
        s = json.loads(_state_file().read_text(encoding="utf-8"))
    except Exception:
        s = {}
    if s.get("day") != date.today().isoformat():
        s = {"day": date.today().isoformat(), "calls": 0, "blocked_until": s.get("blocked_until", 0),
             "reason": s.get("reason", ""), "units": s.get("units", {}), "refresh": s.get("refresh", {})}
    return s


def _write_state(s: dict) -> None:
    try:
        CACHE_DIR.mkdir(parents=True, exist_ok=True)
        _state_file().write_text(json.dumps(s), encoding="utf-8")
    except Exception:
        pass


def _month_units(s: dict) -> int:
    m = s.get("units", {})
    return int(m.get(CLIENT, 0)) if m.get("_month") == date.today().strftime("%Y-%m") else 0


def status() -> dict:
    s = _read_state()
    blocked = s.get("blocked_until", 0) > time.time()
    used = _month_units(s)
    ri = refresh_info(s)
    return {"refresh_last": ri["last"], "refresh_next": ri["next"], "refresh_locked": ri["locked"],
            "enabled": enabled(), "calls": s["calls"], "cap": daily_cap(), "remaining": max(daily_cap() - s["calls"], 0),
            "client": CLIENT, "units_used": used, "units_budget": monthly_budget(),
            "units_remaining": max(monthly_budget() - used, 0),
            "blocked": blocked, "reason": s.get("reason", "") if blocked else "",
            "blocked_minutes": max(int((s.get("blocked_until", 0) - time.time()) / 60) + 1, 0) if blocked else 0}


def check_allowed() -> None:
    st = status()
    if not st["enabled"]:
        raise AhrefsBlocked(t("Ahrefs is on hold (set AHREFS_ENABLED=1 to switch it on). Only stored results are shown."))
    if st["blocked"]:
        raise AhrefsBlocked(t("Ahrefs calls are paused for {minutes} more minutes ({reason}).",
                              minutes=st["blocked_minutes"], reason=st["reason"]))
    if st["refresh_locked"]:
        raise AhrefsBlocked(t("Ahrefs data for {client} was refreshed on {last}. To protect credits a "
                              "refresh is possible once every {days} days; next from {next}. "
                              "Stored results are shown.", client=st["client"], last=_d(st["refresh_last"]),
                              days=min_days_between(), next=_d(st["refresh_next"])))
    if st["units_remaining"] <= 0:
        raise AhrefsBlocked(t("Monthly Ahrefs budget of {budget} credits for {client} is used up. "
                              "Stored results still work; raise AHREFS_MONTHLY_UNITS to continue.",
                              budget=_n(st["units_budget"]), client=st["client"]))
    if st["remaining"] <= 0:
        raise AhrefsBlocked(t("Daily Ahrefs limit of {cap} requests reached. Stored results still work.", cap=st["cap"]))


def _n(v) -> str:
    """A count with thousands separator, formatted as before in English (1,234 / 1.234)."""
    s = f"{v:,}"
    return s.replace(",", ".") if is_nl() else s


def _d(ts) -> str:
    return time.strftime("%d-%m-%Y", time.localtime(ts)) if ts else "-"


def register_call() -> None:
    with _lock:
        s = _read_state()
        if not refresh_info(s)["open"]:                 # first real request of a new refresh
            s.setdefault("refresh", {})[CLIENT] = time.time()
        s["calls"] += 1
        _write_state(s)


def register_units(n: int) -> None:
    with _lock:
        s = _read_state()
        u = s.get("units", {})
        if u.get("_month") != date.today().strftime("%Y-%m"):
            u = {"_month": date.today().strftime("%Y-%m")}
        u[CLIENT] = int(u.get(CLIENT, 0)) + int(n)
        s["units"] = u
        _write_state(s)


def trip(reason: str, minutes: int = BREAKER_MINUTES) -> None:
    with _lock:
        s = _read_state()
        s["blocked_until"] = time.time() + minutes * 60
        s["reason"] = reason
        _write_state(s)
