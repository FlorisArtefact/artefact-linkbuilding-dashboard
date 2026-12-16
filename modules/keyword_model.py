"""Search terms per landing page (Search Console): which terms a page ranks for and where the opportunities are.
Pure pandas, no Streamlit and no API calls, so it can be unit-tested."""
from __future__ import annotations

import pandas as pd

from modules.budget_advice import norm_key

TOP3, PAGE1, PAGE2 = 3.5, 10.5, 20.5          # average positions: up to 3.5 counts as top 3, up to 10.5 as page 1
MIN_IMPRESSIONS = 10                           # terms seen less often than this in the period are noise
OPP_MIN_IMPRESSIONS = 100                      # an opportunity is a term on position 4-20 that is seen at least this often

LABELS = {"top3": "In the top 3", "push": "Page 1: push to top 3", "page2": "Page 2: close to page 1", "far": "Beyond page 2"}


def opportunity(position) -> str:
    """Where a term stands, as an opportunity label."""
    if position is None or pd.isna(position):
        return ""
    if position <= TOP3:
        return LABELS["top3"]
    if position <= PAGE1:
        return LABELS["push"]
    if position <= PAGE2:
        return LABELS["page2"]
    return LABELS["far"]


def is_opportunity(position, impressions):
    """Position 4-20 (page 1 outside the top 3, or page 2) and seen often enough to matter. Works on Series."""
    return (position > TOP3) & (position <= PAGE2) & (impressions >= OPP_MIN_IMPRESSIONS)


def clean(pq: pd.DataFrame | None) -> pd.DataFrame:
    """Page+query rows -> one row per (page, query): Clicks, Impressions, impression-weighted Position, plus a page key."""
    cols = ["_k", "Page", "Query", "Clicks", "Impressions", "Position"]
    if pq is None or pq.empty or not {"Page", "Query", "Impressions", "Position"} <= set(pq.columns):
        return pd.DataFrame(columns=cols)
    d = pq.copy()
    d["_k"] = d["Page"].map(norm_key)
    for c in ("Clicks", "Impressions", "Position"):
        d[c] = pd.to_numeric(d.get(c, 0), errors="coerce").fillna(0)
    d["_pw"] = d["Position"] * d["Impressions"]
    g = d.groupby(["_k", "Query"], as_index=False).agg(Page=("Page", "first"), Clicks=("Clicks", "sum"),
                                                       Impressions=("Impressions", "sum"), _pw=("_pw", "sum"))
    g["Position"] = g["_pw"] / g["Impressions"].where(g["Impressions"] > 0)
    return g[cols]


def page_keywords(pq: pd.DataFrame | None, url: str, min_impressions: int = MIN_IMPRESSIONS) -> pd.DataFrame:
    """All search terms of one page, most seen first. Columns: Keyword, Position, Impressions, Clicks, CTR (in %), Opportunity, Is opportunity."""
    d = clean(pq)
    d = d[(d["_k"] == norm_key(url)) & (d["Impressions"] >= min_impressions)]
    out = pd.DataFrame({"Keyword": d["Query"], "Position": d["Position"].round(1), "Impressions": d["Impressions"],
                        "Clicks": d["Clicks"], "CTR": (100 * d["Clicks"] / d["Impressions"].where(d["Impressions"] > 0)).round(1),
                        "Opportunity": d["Position"].map(opportunity),
                        "Is opportunity": is_opportunity(d["Position"], d["Impressions"])})
    return out.sort_values("Impressions", ascending=False).reset_index(drop=True)


def main_keyword(pq: pd.DataFrame | None, url: str) -> dict | None:
    """The term a page is seen for most often: {'keyword', 'position', 'impressions'}. None without data."""
    t = page_keywords(pq, url, min_impressions=1)
    if t.empty:
        return None
    r = t.iloc[0]
    return {"keyword": str(r["Keyword"]), "position": float(r["Position"]), "impressions": float(r["Impressions"])}


def summary(pq: pd.DataFrame | None, min_impressions: int = MIN_IMPRESSIONS) -> pd.DataFrame:
    """One row per page (key '_k'): Top keyword, Keywords (ranking terms), Top 10 keywords, Opportunity keywords
    (terms on positions 4-20 that are seen at least OPP_MIN_IMPRESSIONS times)."""
    d = clean(pq)
    d = d[d["Impressions"] >= min_impressions]
    if d.empty:
        return pd.DataFrame(columns=["_k", "Top keyword", "Keywords", "Top 10 keywords", "Opportunity keywords"])
    rows = []
    for k, g in d.groupby("_k"):
        g = g.sort_values("Impressions", ascending=False)
        rows.append({"_k": k, "Top keyword": g["Query"].iloc[0], "Keywords": int(len(g)),
                     "Top 10 keywords": int((g["Position"] <= PAGE1).sum()),
                     "Opportunity keywords": int(is_opportunity(g["Position"], g["Impressions"]).sum())})
    return pd.DataFrame(rows)


def main_keywords(pq: pd.DataFrame | None) -> dict:
    """{page key: {'keyword', 'position', 'impressions'}}: per page the term it is seen for most often."""
    d = clean(pq)
    if d.empty:
        return {}
    top = d.sort_values("Impressions", ascending=False).drop_duplicates("_k")
    return {r["_k"]: {"keyword": str(r["Query"]), "position": float(r["Position"]), "impressions": float(r["Impressions"])}
            for _, r in top.iterrows() if pd.notna(r["Position"])}
