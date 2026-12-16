"""'How many links to reach the target position?': competition comparison per keyword, shown under the linked pages."""
from __future__ import annotations

import pandas as pd
import streamlit as st

from modules import link_gap as lg
from modules.budget_advice import norm_key

MAX_PAGES = 40            # SERP requests cost credits: the pages seen most in Google first


def candidates(pages: pd.DataFrame, main_keywords: dict, countries: dict, default_market: str) -> pd.DataFrame:
    """Linked pages with a main keyword. pages: budget_advice.page_table rows (Page, Links, Position, optional Market).
    main_keywords: {norm_key(page): {'keyword', 'position', 'impressions'}}."""
    rows = []
    if pages is None or pages.empty:
        return pd.DataFrame()
    for _, r in pages.iterrows():
        mk = main_keywords.get(norm_key(r["Page"]))
        if not mk:
            continue
        m = r["Market"] if "Market" in pages.columns else default_market
        rows.append({"Market": m, "Page": r["Page"], "Keyword": mk["keyword"], "Country": lg.country_for(m, countries),
                     "Position": mk["position"], "Impressions": mk["impressions"], "Links": r.get("Links")})
    c = pd.DataFrame(rows)
    return c.sort_values("Impressions", ascending=False).head(MAX_PAGES).reset_index(drop=True) if not c.empty else c


def render(cand: pd.DataFrame, serps: dict | None, strength: dict | None, link_price: float | None, currency: str = "€",
           multi_market: bool = True, as_of: str = "") -> None:
    """Draws the block. serps/strength are what is stored or was just loaded (may be empty)."""
    if cand is None or cand.empty or not serps:
        return
    skey = {norm_key(u): v for u, v in (strength or {}).items()}
    t, detail = lg.table(cand if multi_market else cand.drop(columns=["Market"]), serps,
                         {norm_key(u): v for u, v in skey.items()}, link_price, key=norm_key)
    st.markdown('<div class="section-title">How many links to reach the target position?</div>', unsafe_allow_html=True)
    st.markdown('<div class="ba-basis">Per page we take the keyword it is seen for most in Google and compare the page with '
                'the pages that rank in the target group today: <b>how many websites link to them (referring domains) and '
                'how many link to us</b>. The gap is the number of extra links to expect, assuming content, internal links '
                'and technique are in order. Target: on page 1 the top 3, otherwise page 1.</div>', unsafe_allow_html=True)
    if t.empty:
        st.info("Competitor data is stored, but the number of referring domains of our own pages is not known yet.")
        return
    gap = t[t["_needed"] > 0]
    c = st.columns(3)
    c[0].metric("Pages compared", f"{len(t)}")
    c[1].metric("Pages with a link gap", f"{len(gap)}", help="Pages where the pages in the target group have more referring domains.")
    c[2].metric("Pages without a link gap", f"{int((t['_needed'] == 0).sum())}",
                help="These pages are already in the target group, or already have as many referring domains as the pages "
                     "in it. For the second kind: look at content, internal links and technique first.")
    show = pd.concat([gap, t[t["_needed"] == 0]]).drop(columns=["_needed"])
    if not link_price:
        show = show.drop(columns=["Est. budget"])
    st.dataframe(show, width="stretch", hide_index=True, column_config={
        "Page": st.column_config.LinkColumn("Page", display_text=r"https?://[^/]+(/.*)", width="medium",
                                            help="Click to open the page. The market shows which domain it is on."),
        "Position now": st.column_config.NumberColumn("Position now", format="%.1f",
                                                       help="Average Google position for the main keyword, last 90 days (Search Console)."),
        "Links so far": st.column_config.NumberColumn("Links placed by us", format="%d"),
        "Our referring domains": st.column_config.NumberColumn("Websites linking to our page", format="%,.0f",
                                                                help="Referring domains to this exact page (Ahrefs), all links, not only ours."),
        "Typical in target group": st.column_config.NumberColumn("Typical for target group", format="%,.0f",
                                                                  help="Median number of referring domains of the competing pages in the target group."),
        "Extra links needed (est.)": st.column_config.TextColumn(
            "Extra links needed (estimate)",
            help="Lower number: to match the weakest page in the target group. Higher number: to match the typical page."),
        "Est. budget": st.column_config.NumberColumn("At the average link price", format=f"{currency}%,.0f",
                                                     help="Higher number of the range × the average price of one link so far."),
        "Read as": st.column_config.TextColumn("Read as")})
    labels = {f"{detail[p]['keyword']}  ·  {p}": p for p in show["Page"] if detail.get(p, {}).get("ok")}
    if labels:
        with st.expander("Competition per keyword: who ranks in the target group?"):
            pick = labels[st.selectbox("Keyword and page", list(labels), key="lg_pick")]
            d = detail[pick]
            st.markdown(f"**{d['keyword']}** ({d['country'].upper()}), target: {d['target_name']}. {d['note']}")
            g = d["group"].copy()
            own = pd.DataFrame([{"Rank": d["own_rank"] if d["own_rank"] else float("nan"), "URL": pick,
                                 "Domain": lg.host(pick) + (" (our page)" if d["own_rank"] else " (our page, outside the top 10)"),
                                 "DR": d["own_dr"],
                                 "UR": d.get("own_ur"), "Referring domains": d["own_refdomains"]}])
            g = pd.concat([g, own], ignore_index=True)
            st.dataframe(g, width="stretch", hide_index=True, column_config={
                "Rank": st.column_config.NumberColumn("Google rank", format="%d", help="Rank among the normal (organic) results."),
                "URL": st.column_config.LinkColumn("Page", max_chars=60),
                "DR": st.column_config.NumberColumn("Domain Rating", format="%.0f"),
                "UR": st.column_config.NumberColumn("URL Rating", format="%.0f"),
                "Referring domains": st.column_config.NumberColumn("Websites linking to the page", format="%,.0f")})
    st.caption("An estimate, not a promise. It counts websites linking to the page; the quality and relevance of a link, the "
               "content, internal links and site speed also decide the position. One placed link usually adds one referring "
               "domain. Competitor numbers are Ahrefs estimates for one keyword and move over time"
               + (f" (data of {as_of})." if as_of else "."))
