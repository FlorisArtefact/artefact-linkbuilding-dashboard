"""'How many links to reach the target position?': competition comparison per keyword, shown under the linked pages."""
from __future__ import annotations

import pandas as pd
import streamlit as st

from modules import link_gap as lg
from modules.budget_advice import norm_key
from modules.i18n import t, cols, keys, tr_values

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
    tbl, detail = lg.table(cand if multi_market else cand.drop(columns=["Market"]), serps,
                           {norm_key(u): v for u, v in skey.items()}, link_price, key=norm_key)
    st.markdown(f'<div class="section-title">{t("How many links to reach the target position?")}</div>', unsafe_allow_html=True)
    intro = t('Per page we take the keyword it is seen for most in Google and compare the page with '
              'the pages that rank in the target group today: <b>how many websites link to them (referring domains) and '
              'how many link to us</b>. The gap is the number of extra links to expect, assuming content, internal links '
              'and technique are in order. Target: on page 1 the top 3, otherwise page 1.')
    st.markdown(f'<div class="ba-basis">{intro}</div>', unsafe_allow_html=True)
    if tbl.empty:
        st.info(t("Competitor data is stored, but the number of referring domains of our own pages is not known yet."))
        return
    gap = tbl[tbl["_needed"] > 0]
    c = st.columns(3)
    c[0].metric(t("Pages compared"), f"{len(tbl)}")
    c[1].metric(t("Pages with a link gap"), f"{len(gap)}",
                help=t("Pages where the pages in the target group have more referring domains."))
    c[2].metric(t("Pages without a link gap"), f"{int((tbl['_needed'] == 0).sum())}",
                help=t("These pages are already in the target group, or already have as many referring domains as the pages "
                       "in it. For the second kind: look at content, internal links and technique first."))
    show = pd.concat([gap, tbl[tbl["_needed"] == 0]]).drop(columns=["_needed"])
    if not link_price:
        show = show.drop(columns=["Est. budget"])
    disp = show.copy()
    for col in ("Target", "Read as"):        # values stay English in the model; translated here, for display
        disp[col] = tr_values(disp[col])
    st.dataframe(cols(disp), width="stretch", hide_index=True, column_config=keys({
        "Page": st.column_config.LinkColumn(t("Page"), display_text=r"https?://[^/]+(/.*)", width="medium",
                                            help=t("Click to open the page. The market shows which domain it is on.")),
        "Position now": st.column_config.NumberColumn(t("Position now"), format="%.1f",
                                                       help=t("Average Google position for the main keyword, last 90 days (Search Console).")),
        "Links so far": st.column_config.NumberColumn(t("Links placed by us"), format="%d"),
        "Our referring domains": st.column_config.NumberColumn(t("Websites linking to our page"), format="%,.0f",
                                                                help=t("Referring domains to this exact page (Ahrefs), all links, not only ours.")),
        "Typical in target group": st.column_config.NumberColumn(t("Typical for target group"), format="%,.0f",
                                                                  help=t("Median number of referring domains of the competing pages in the target group.")),
        "Extra links needed (est.)": st.column_config.TextColumn(
            t("Extra links needed (estimate)"),
            help=t("Lower number: to match the weakest page in the target group. Higher number: to match the typical page.")),
        "Est. budget": st.column_config.NumberColumn(t("At the average link price"), format=f"{currency}%,.0f",
                                                     help=t("Higher number of the range × the average price of one link so far.")),
        "Read as": st.column_config.TextColumn(t("Read as"))}))
    labels = {f"{detail[p]['keyword']}  ·  {p}": p for p in show["Page"] if detail.get(p, {}).get("ok")}
    if labels:
        with st.expander(t("Competition per keyword: who ranks in the target group?")):
            pick = labels[st.selectbox(t("Keyword and page"), list(labels), key="lg_pick")]
            d = detail[pick]
            st.markdown(t("**{keyword}** ({country}), target: {target}. {note}", keyword=d["keyword"],
                          country=d["country"].upper(), target=t(d["target_name"]), note=d["note"]))
            g = d["group"].copy()
            own = pd.DataFrame([{"Rank": d["own_rank"] if d["own_rank"] else float("nan"), "URL": pick,
                                 "Domain": lg.host(pick) + (t(" (our page)") if d["own_rank"] else t(" (our page, outside the top 10)")),
                                 "DR": d["own_dr"],
                                 "UR": d.get("own_ur"), "Referring domains": d["own_refdomains"]}])
            g = pd.concat([g, own], ignore_index=True)
            st.dataframe(cols(g), width="stretch", hide_index=True, column_config=keys({
                "Rank": st.column_config.NumberColumn(t("Google rank"), format="%d", help=t("Rank among the normal (organic) results.")),
                "URL": st.column_config.LinkColumn(t("Page"), max_chars=60),
                "DR": st.column_config.NumberColumn("Domain Rating", format="%.0f"),
                "UR": st.column_config.NumberColumn("URL Rating", format="%.0f"),
                "Referring domains": st.column_config.NumberColumn(t("Websites linking to the page"), format="%,.0f")}))
    st.caption(t("An estimate, not a promise. It counts websites linking to the page; the quality and relevance of a link, the "
                 "content, internal links and site speed also decide the position. One placed link usually adds one referring "
                 "domain. Competitor numbers are Ahrefs estimates for one keyword and move over time"
                 " (data of {date}).", date=as_of) if as_of else
               t("An estimate, not a promise. It counts websites linking to the page; the quality and relevance of a link, the "
                 "content, internal links and site speed also decide the position. One placed link usually adds one referring "
                 "domain. Competitor numbers are Ahrefs estimates for one keyword and move over time."))
