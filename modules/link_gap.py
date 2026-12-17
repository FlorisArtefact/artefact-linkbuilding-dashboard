"""How many links does a page need to reach a target position? A competition comparison per keyword.

For the main keyword of a page we look at the pages that rank in the target group today (for example the top 3) and
compare their number of referring domains with ours. The gap is the estimate. It is a direction, not a promise:
content, internal links, technique and domain authority count too. Pure Python, no Streamlit and no API calls."""
from __future__ import annotations

import math
from statistics import median
from urllib.parse import urlparse

import pandas as pd

from modules.i18n import t, num, is_nl

DR_GAP = 10          # competitors this many DR points stronger: say so next to the estimate
COUNTRIES = {"NL": "nl", "EN": "gb", "UK": "gb", "GB": "gb", "DE": "de", "FR": "fr", "BE": "be", "ES": "es", "IT": "it",
             "AT": "at", "CH": "ch", "US": "us", "IE": "ie", "DK": "dk", "SE": "se", "NO": "no", "PL": "pl", "PT": "pt"}


def country_for(market: str, overrides: dict | None = None) -> str:
    m = str(market or "").upper()
    return str((overrides or {}).get(m) or COUNTRIES.get(m) or m.lower())


def host(url) -> str:
    s = str(url or "").strip()
    if not s:
        return ""
    if "://" not in s:
        s = "https://" + s
    return urlparse(s).netloc.lower().removeprefix("www.")


def _n0(x) -> str:
    """A whole number in a sentence. English keeps the old text (no thousands separator), Dutch gets 1.234."""
    return num(x) if is_nl() else f"{x:.0f}"


def _num(v):
    try:
        f = float(v)
        return None if math.isnan(f) else f
    except (TypeError, ValueError):
        return None


def organic(serp_rows: list | None) -> pd.DataFrame:
    """Organic results in SERP order, ranked 1..n (ads, images and other features are left out).
    Columns: Rank, URL, Domain, DR, UR, Referring domains."""
    rows = []
    for r in sorted([r for r in (serp_rows or []) if isinstance(r, dict)], key=lambda r: _num(r.get("position")) or 1e9):
        typ = r.get("type")
        types = [str(x).lower() for x in typ] if isinstance(typ, (list, tuple)) else ([str(typ).lower()] if typ else [])
        if not r.get("url") or (types and "organic" not in types):
            continue
        if any(x["URL"] == r["url"] for x in rows):
            continue
        rows.append({"Rank": len(rows) + 1, "URL": r["url"], "Domain": host(r["url"]), "DR": _num(r.get("domain_rating")),
                     "UR": _num(r.get("url_rating")), "Referring domains": _num(r.get("refdomains"))})
    return pd.DataFrame(rows, columns=["Rank", "URL", "Domain", "DR", "UR", "Referring domains"])


def target_group(position, n_results: int = 10) -> int:
    """The realistic next step, same rule as the budget advice: on page 1 -> the top 3, otherwise -> page 1."""
    p = _num(position)
    return 3 if (p is not None and p <= 10.5) else min(10, max(3, n_results))


def estimate(serp_rows: list | None, own_host: str, own_refdomains=None, own_dr=None, position=None,
             target: int | None = None) -> dict:
    """Compare our page with the pages in the target group for one keyword.

    Returns {'ok', 'target', 'group' (DataFrame of the competitors compared), 'own_refdomains', 'own_dr', 'own_rank',
    'median', 'lowest', 'needed' (to match the typical page in the group), 'needed_low' (to match the weakest page in
    the group), 'median_dr', 'status', 'note'}. ok=False with a note when there is not enough data."""
    org = organic(serp_rows)
    own_host = host(own_host)
    mine = org[org["Domain"] == own_host] if own_host else org.iloc[:0]
    own_rank = int(mine["Rank"].iloc[0]) if len(mine) else None
    rd = _num(own_refdomains)
    if rd is None and len(mine):
        rd = _num(mine["Referring domains"].iloc[0])
    dr = _num(own_dr)
    if dr is None and len(mine):
        dr = _num(mine["DR"].iloc[0])
    tgt = int(target or target_group(position if position is not None else own_rank, len(org)))
    name = "the top 3" if tgt <= 3 else "page 1"        # page 1 = the organic results Ahrefs returns (up to 10)
    where = t("in the top 3") if tgt <= 3 else t("in page 1")     # the same, inside a sentence
    out = {"ok": False, "target": tgt, "target_name": name, "group": org.iloc[:0], "own_refdomains": rd, "own_dr": dr, "own_rank": own_rank,
           "median": None, "lowest": None, "needed": None, "needed_low": None, "median_dr": None, "status": "", "note": ""}
    comp = org[(org["Domain"] != own_host) & (org["Rank"] <= tgt)] if own_host else org[org["Rank"] <= tgt]
    comp = comp[comp["Referring domains"].notna()]
    if comp.empty:
        out["note"] = t("No competitor data for this keyword.")
        return out
    if rd is None:
        out["note"] = t("The number of referring domains of our own page is not known yet.")
        return out
    vals = [float(v) for v in comp["Referring domains"]]
    med, low = float(median(vals)), float(min(vals))
    drs = [float(v) for v in comp["DR"].dropna()]
    med_dr = float(median(drs)) if drs else None
    needed, needed_low = max(0, math.ceil(med - rd)), max(0, math.ceil(low - rd))
    out.update(ok=True, group=comp.reset_index(drop=True), median=med, lowest=low, needed=needed, needed_low=needed_low,
               median_dr=med_dr)
    stronger = med_dr is not None and dr is not None and med_dr - dr >= DR_GAP
    pos = _num(position)
    if (own_rank is not None and own_rank <= tgt) or (pos is not None and pos <= tgt + 0.5):
        out.update(needed=0, needed_low=0, status=("Already in the top 3" if tgt <= 3 else "Already on page 1"))
        out["note"] = t("The page already ranks {where} for this keyword (our page: {rd} referring domains, "
                        "the others {where}: {med} typical). New links here are for holding the position.",
                        where=where, rd=_n0(rd), med=_n0(med))
        return out
    if needed == 0 and stronger:
        out["status"] = "Domain strength is the gap"
        out["note"] = t("The page already has as many referring domains ({rd}) as the typical page {where} "
                        "({med}), but the competing domains are stronger overall (Domain Rating {med_dr} against "
                        "{dr}). Links that build the authority of the whole site help here; extra links to this page "
                        "alone are unlikely to be what is missing. Also check content and internal links.",
                        rd=_n0(rd), where=where, med=_n0(med), med_dr=_n0(med_dr), dr=_n0(dr))
    elif needed == 0:
        out["status"] = "Links are not the gap"
        out["note"] = t("The page already has as many referring domains ({rd}) as the typical page {where} "
                        "({med}). More links are unlikely to be what is missing: look at content, internal links "
                        "and technique first.", rd=_n0(rd), where=where, med=_n0(med))
    else:
        out["status"] = "Link gap"
        out["note"] = t("Pages {where} have {med} referring domains (typical) and at least {low}; "
                        "our page has {rd}.", where=where, med=_n0(med), low=_n0(low), rd=_n0(rd))
        if stronger:
            out["note"] += " " + t("The competing domains are also stronger overall (DR {med_dr} against {dr}), so "
                                   "count on the upper end of the range.", med_dr=_n0(med_dr), dr=_n0(dr))
    return out


def table(candidates: pd.DataFrame, serps: dict, strength: dict, link_price: float | None = None,
          key=lambda u: u) -> tuple:
    """candidates: rows with Page, Keyword, Country, Position, Links (+ optional Market).
    serps: {(keyword, country): rows}; strength: {key(url): {'ur','refdomains','dr'}}.
    Returns (table DataFrame, {page: estimate dict}) for the pages that have competitor data."""
    rows, detail = [], {}
    for _, c in candidates.iterrows():
        s = serps.get((str(c["Keyword"]).strip().lower(), c["Country"]))
        if s is None:
            continue
        own = strength.get(key(c["Page"]), {})
        e = estimate(s, c["Page"], own.get("refdomains"), own.get("dr"), c.get("Position"))
        detail[c["Page"]] = {**e, "keyword": c["Keyword"], "country": c["Country"], "own_ur": own.get("ur")}
        if not e["ok"]:
            continue
        lo, hi = sorted((e["needed_low"], e["needed"]))
        row = {"Page": c["Page"], "Main keyword": c["Keyword"], "Position now": c.get("Position"),
               "Target": "Top 3" if e["target"] <= 3 else "Page 1",
               "Extra links needed (est.)": (f"{hi}" if lo == hi else f"{lo}-{hi}"), "_needed": hi,
               "Our referring domains": e["own_refdomains"], "Typical in target group": e["median"],
               "Est. budget": (hi * link_price if link_price else None), "Read as": e["status"],
               "Links so far": c.get("Links")}
        if "Market" in c.index:
            row = {"Market": c["Market"], **row}
        rows.append(row)
    tbl = pd.DataFrame(rows)
    if not tbl.empty:
        tbl = tbl.sort_values(["_needed", "Position now"], ascending=[True, True]).reset_index(drop=True)
    return tbl, detail
