"""Streamlit helpers: Ahrefs status in the sidebar and the 'ask first' button pattern used for every Ahrefs fetch."""
import streamlit as st

from modules import ahrefs_guard as guard
from modules.i18n import t, is_nl


_CLIENT_VIEW = False


class _View:
    """Client view flag per browser session (a module global would leak between sessions on a shared server).
    bool(_CLIENT_VIEW) keeps working for the code below."""
    def __bool__(self):
        try:
            return bool(st.session_state.get("_ahrefs_client_view", _FALLBACK["v"]))
        except Exception:
            return _FALLBACK["v"]


_FALLBACK = {"v": False}
_CLIENT_VIEW = _View()


def set_client_view(flag: bool) -> None:
    """Client view: no credit counters, no load buttons. Stored results are still shown."""
    _FALLBACK["v"] = bool(flag)
    try:
        st.session_state["_ahrefs_client_view"] = bool(flag)
    except Exception:
        pass


def client_view() -> bool:
    return bool(_CLIENT_VIEW)


def _n(v) -> str:
    """A count with thousands separator, formatted as before in English (1,234 / 1.234)."""
    s = f"{v:,}"
    return s.replace(",", "\u0000").replace(".", ",").replace("\u0000", ".") if is_nl() else s


def render_status(api_key: str = "") -> None:
    if _CLIENT_VIEW:
        return
    s = guard.status()
    if not s["enabled"]:
        st.warning(t("**Ahrefs is on hold.** No Ahrefs requests are made; only results stored earlier are shown. "
                     "Set `AHREFS_ENABLED=1` when credits are available."))
    elif s["blocked"]:
        st.warning(t("**Ahrefs paused** for {minutes} min ({reason}).", minutes=s["blocked_minutes"], reason=s["reason"]))
    elif s["refresh_locked"]:
        st.warning(t("**Ahrefs refresh limit.** Data for this client was refreshed on {last}. A refresh "
                     "is possible once every {days} days, so the next one can run from "
                     "{next}. Stored results are shown; no credits are used.",
                     last=guard._d(s["refresh_last"]), days=guard.min_days_between(), next=guard._d(s["refresh_next"])))
    else:
        if s["refresh_last"]:
            st.caption(t("Last Ahrefs refresh: {last}. After a refresh the next one is possible "
                         "{days} days later.", last=guard._d(s["refresh_last"]), days=guard.min_days_between()))
        st.caption(t("This client, this month: **{used} / {budget} credits** "
                     "(requests today: {calls} / {cap}). Fetched results are stored for "
                     "{ttl} days and cost nothing again.", used=_n(s["units_used"]), budget=_n(s["units_budget"]),
                     calls=s["calls"], cap=s["cap"], ttl=guard.CACHE_TTL_DAYS))
        if api_key:
            try:
                from modules.ahrefs_client import workspace_usage
                w = workspace_usage(api_key)
                if w.get("used") is not None:
                    st.caption(t("Whole Ahrefs subscription (all users): {used} / {limit} credits, "
                                 "resets {reset}.", used=_n(w["used"]), limit=_n(w["limit"]), reset=str(w["reset"])[:10]))
            except Exception:
                pass


UNITS_PER_REQUEST = 50     # measured: page/domain summaries cost 50 units each


def gated(key: str, what: str, pending: int, fetch, units_each: int = 0):
    """Run fetch() without asking when everything is already stored (pending == 0). Otherwise show what it will cost
    and wait for a click. Returns the result, or None when nothing was fetched (yet)."""
    if pending == 0:
        try:
            return fetch()
        except RuntimeError as e:
            st.warning(str(e))
            return None
    if _CLIENT_VIEW:
        return None                       # clients never trigger or see Ahrefs fetches
    s = guard.status()
    if not s["enabled"] or s["blocked"]:
        st.info(t("{what}: not loaded. ", what=what) + (t("Ahrefs is on hold.") if not s["enabled"]
                                                        else t("Ahrefs paused ({reason}).", reason=s["reason"])))
        return None
    if s["refresh_locked"]:
        st.info(t("{what}: not loaded. Ahrefs was refreshed on {last}; to protect credits the next "
                  "refresh is possible from {next} (once every {days} days).", what=what,
                  last=guard._d(s["refresh_last"]), next=guard._d(s["refresh_next"]), days=guard.min_days_between()))
        return None
    need = pending * (units_each or UNITS_PER_REQUEST)
    if need > s["units_remaining"]:
        st.warning(t("{what} needs about {need} credits, but this client has {left} left this month "
                     "(budget {budget}).", what=what, need=_n(need), left=_n(s["units_remaining"]), budget=_n(s["units_budget"])))
        return None
    if pending > s["remaining"]:
        st.warning(t("{what} needs about {pending} Ahrefs requests, but only {left} are left today "
                     "(limit {cap}). Narrow the selection or raise `AHREFS_DAILY_CAP`.", what=what, pending=pending,
                     left=s["remaining"], cap=s["cap"]))
        return None
    st.info(t("**{what}** is not loaded. It needs about **{pending} Ahrefs requests = ~{need} credits**; the result is "
              "stored afterwards. After loading, the next refresh for this client is possible in "
              "{days} days.", what=what, pending=pending, need=_n(need), days=guard.min_days_between()))
    if st.button(t("Load from Ahrefs (~{need} credits)", need=_n(need)), key=key):
        try:
            with st.spinner(t("Fetching from Ahrefs…")):
                return fetch()
        except RuntimeError as e:
            st.warning(str(e))
    return None


def load(key: str, what: str, pending: int, fetch_live, fetch_stored, units_each: int = 0):
    """Like gated(), but falls back to the latest stored result (any age, or the snapshot) instead of showing nothing.
    fetch_live() may call Ahrefs; fetch_stored() never does."""
    res = None
    if pending == 0:
        try:
            res = fetch_live()
        except RuntimeError as e:
            st.warning(str(e))
    elif _CLIENT_VIEW:
        if st.session_state.get("_ahrefs_refresh"):       # the client pressed 'Refresh Ahrefs data' (once a week)
            try:
                with st.spinner(t("Refreshing Ahrefs data…")):
                    res = fetch_live()
            except RuntimeError:
                st.info(t("The Ahrefs data could not be refreshed right now. The latest stored data is shown."))
    else:
        res = gated(key, what, pending, fetch_live, units_each)
    if res is None or (hasattr(res, "__len__") and len(res) == 0):
        try:
            res = fetch_stored()
        except RuntimeError:
            res = None
    return res


def render_snapshot_export(name: str) -> None:
    """Analyst view only: the stored Ahrefs results of this client as one line for the hosted app's secrets."""
    if _CLIENT_VIEW:
        return
    line = guard.export_snapshot()
    if not line:
        return
    with st.expander(t("Publish Ahrefs data to the online dashboard")):
        st.caption(t("The online dashboard never calls Ahrefs. It shows the results stored here. Copy the block below to the "
                     "very bottom of the app's secrets on Streamlit Cloud. If there already is an `[ahrefs_snapshots]` block, "
                     "keep that heading once and replace only the `{name} = ...` line. Size: {size} KB.",
                     name=name, size=f"{len(line) / 1024:.0f}"))
        st.code(f'[ahrefs_snapshots]\n{name} = "{line}"', language="toml")


def render_client_refresh() -> None:
    """Client view, sidebar: when the Ahrefs data was last updated and a refresh button that works once per
    AHREFS_MIN_DAYS_BETWEEN days. Only shown when this client has Ahrefs data and Ahrefs is switched on."""
    import time
    if not _CLIENT_VIEW:
        return
    last = guard.last_stored_ts()
    s = guard.status()
    if not last or not s["enabled"]:
        return
    days = guard.min_days_between()
    nxt = last + days * 86400
    locked = time.time() < nxt or s["blocked"] or s["units_remaining"] <= 0
    st.markdown(t("**Ahrefs data**"))
    st.caption(t("Last update: {date}", date=guard._d(last)))
    if st.button(t("↻ Refresh Ahrefs data"), key="ahrefs_client_refresh", disabled=locked, width="stretch",
                 help=t("Fetches the newest Ahrefs numbers (Domain Rating, URL Rating, competitors per keyword). "
                        "Possible once every {days} days, to limit the use of Ahrefs credits.", days=days)):
        st.session_state["_ahrefs_refresh"] = True
    if time.time() < nxt:
        st.caption(t("A refresh is possible once every {days} days, to limit the use of Ahrefs credits. "
                     "Next refresh possible from {date}.", days=days, date=guard._d(nxt)))
