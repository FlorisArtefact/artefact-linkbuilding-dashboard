"""
'Budget advice' tab. Main question: WHERE should the next link budget go? Answered per page, substantiated with
Google demand, current position, value per visit (GA4) and how pages respond to earlier links.
Whether a market's total budget could go up or down is secondary and sits at the bottom.
Maths in modules/budget_advice.py; this file only renders.
"""
import pandas as pd
import streamlit as st

from modules import budget_advice as ba
from modules.i18n import t, pct, money, cols, keys, is_nl

_CSS = """
<style>
.ba-hero{border-radius:14px;padding:1.3rem 1.6rem 1.4rem;background:linear-gradient(120deg,#1B2D5B 0%,#2A4080 60%,#8B1060 100%);
  color:#fff;margin-bottom:.6rem;box-shadow:0 6px 24px rgba(27,45,91,.18)}
.ba-hero .top{font-size:.78rem;opacity:.75;letter-spacing:.6px;text-transform:uppercase}
.ba-hero .h{font-size:1.55rem;font-weight:700;margin:.3rem 0 .9rem;line-height:1.25}
.ba-tiles{display:flex;gap:.8rem;flex-wrap:wrap}
.ba-tile{flex:1;min-width:170px;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.25);border-radius:10px;padding:.75rem 1rem}
.ba-tile.main{flex:1.6;background:rgba(255,255,255,.22);border-color:rgba(255,255,255,.6)}
.ba-tile .lab{font-size:.7rem;text-transform:uppercase;letter-spacing:.8px;opacity:.78}
.ba-tile .big{font-size:1.7rem;font-weight:700;line-height:1.15;margin-top:.15rem;word-break:break-word}
.ba-tile .sub{font-size:.8rem;opacity:.85;margin-top:.15rem}
.ba-basis{font-size:.85rem;color:#4A5875;margin:.2rem 0 1rem}
.ba-chips{display:flex;gap:.5rem;flex-wrap:wrap;margin:.2rem 0 .6rem}
.ba-chip{border-radius:999px;padding:.2rem .75rem;font-size:.82rem;font-weight:600;background:#EEF1F6;color:#1B2D5B}
</style>
"""


def _money(v, cur="€") -> str:
    return "" if v is None or pd.isna(v) else money(v, cur)


def _dec(v, d: int = 1) -> str:
    """A number without thousands separator, as the English text has it; Dutch gets a decimal comma."""
    s = f"{v:.{d}f}"
    return s.replace(".", ",") if is_nl() else s


def _tr(series):
    """Translate the text values of a table column for display (empty cells stay empty)."""
    return series.map(lambda v: t(v) if isinstance(v, str) and v else v) if is_nl() else series


def _short(u) -> str:
    k = ba.norm_key(u)
    path = k.split("/", 1)[1] if "/" in k else ""
    if not path:
        return "Homepage"
    parts = path.rstrip("/").split("/")
    last = parts[-1]
    if len(last) <= 6 and len(parts) > 1 and any(ch.isdigit() for ch in last):   # ids like S37231: use the segment before
        last = parts[-2]
    return last.replace("-", " ").capitalize()


def render_budget_advice(client: str, period_label: str, overall_key: str, market_rows: list, pages: pd.DataFrame,
                         targets: pd.DataFrame, pipeline: pd.DataFrame, pipeline_total: float, has_links: bool,
                         has_revenue: bool, currency: str = "€", market_names: dict | None = None,
                         allocation: pd.DataFrame | None = None, focus_set: bool = False,
                         curve: dict | None = None, link_price: float | None = None, after_pages=None) -> dict:
    st.markdown(_CSS, unsafe_allow_html=True)
    acts = pages["_action"].value_counts().to_dict() if pages is not None and not pages.empty else {}
    al = allocation if allocation is not None else pd.DataFrame()
    valued = "Extra revenue (90d, rough)" in al.columns

    # ── Management summary: a few tiles, one line ─────────────────────────────
    tiles = ""
    if not al.empty:
        top = al.iloc[0]
        share = t("{share} of the next budget (proposal)", share=pct(top["Share of next budget"]))
        tiles += (f'<div class="ba-tile main"><div class="lab">{t("Best place for the next link")}</div>'
                  f'<div class="big">{_short(top["Page"])}</div>'
                  f'<div class="sub">{share}'
                  + (f' · {top["Market"]}' if "Market" in al.columns else "") + '</div></div>')
        top3 = al.head(3)
        tiles += (f'<div class="ba-tile"><div class="lab">{t("Top 3 pages together")}</div><div class="big">{pct(top3["Share of next budget"].sum())}</div>'
                  f'<div class="sub">{", ".join(_short(u) for u in top3["Page"])}</div></div>')
        n_linked = int((al["Links so far"] > 0).sum())
        n_pages = t("{n} pages", n=len(al))
        split = t("{linked} with links already, {new} new", linked=n_linked, new=len(al) - n_linked)
        tiles += (f'<div class="ba-tile"><div class="lab">{t("In the plan")}</div><div class="big">{n_pages}</div>'
                  f'<div class="sub">{split}</div></div>')
    if acts.get("pause"):
        n_pages = t("{n} page(s)", n=acts["pause"])
        tiles += (f'<div class="ba-tile"><div class="lab">{t("Pause links")}</div><div class="big">{n_pages}</div>'
                  f'<div class="sub">{", ".join(_short(u) for u in pages[pages["_action"] == "pause"]["Page"].head(2))}</div></div>')
    elif acts.get("wait"):
        n_pages = t("{n} page(s)", n=acts["wait"])
        young = t("first link under {months} months old", months=ba.WAIT_MONTHS)
        tiles += (f'<div class="ba-tile"><div class="lab">{t("Too early to judge")}</div><div class="big">{n_pages}</div>'
                  f'<div class="sub">{young}</div></div>')
    if not tiles:
        tiles = (f'<div class="ba-tile main"><div class="lab">{t("Not enough data")}</div><div class="big">{t("No advice yet")}</div>'
                 f'<div class="sub">{t("Needs Search Console data and placed links")}</div></div>')
    hero_top = t("Budget advice · {client} · {period}", client=client, period=period_label)
    st.markdown(f'<div class="ba-hero"><div class="top">{hero_top}</div>'
                f'<div class="h">{t("Where the next link budget works best")}</div>'
                f'<div class="ba-tiles">{tiles}</div></div>', unsafe_allow_html=True)
    basis = [t("search demand and current position in Google (Search Console)")]
    if valued:
        basis.append(t("value per visit (GA4 organic revenue per page)"))
    basis.append(t("how pages responded to earlier links"))
    if focus_set:
        basis.append(t("your priority pages"))
    based_on = t("Based on {items} and {last}. Shares and amounts are a proposal to discuss.",
                 items=", ".join(basis[:-1]), last=basis[-1])
    st.markdown(f'<div class="ba-basis">{based_on}</div>', unsafe_allow_html=True)

    if not al.empty and "How calculated" in al.columns:
        _method(al.iloc[0], curve, link_price, currency, valued)

    # ── 1. Allocation ─────────────────────────────────────────────────────────
    if not al.empty:
        st.markdown(f'<div class="section-title">{t("1 · Where to build on next")}</div>', unsafe_allow_html=True)
        hint = t("Pages ranked by what a better position is worth: how often they are "
                 "seen in Google, how far they are from the top 3{value}"
                 ", and whether earlier links already moved them. Pages already in the top 3 or far from page 1 are left out.",
                 value=t(", what a visit earns") if valued else "")
        st.markdown(f'<div class="section-hint">{hint}</div>', unsafe_allow_html=True)
        show = al.copy()
        if "Client focus" in show.columns:
            show["Client focus"] = _tr(show["Client focus"])
        cfg = keys({
            "Page": st.column_config.LinkColumn(t("Page")),
            "Share of next budget": st.column_config.ProgressColumn(t("Share of next budget (proposal)"), format="percent",
                                                                    min_value=0, max_value=1),
            "Links so far": st.column_config.NumberColumn(t("Links so far"), format="%d"),
            "Position": st.column_config.NumberColumn(t("Avg. position"), format="%.1f"),
            "Impressions (90d)": st.column_config.NumberColumn(t("Seen in Google (90d)"), format="%,.0f"),
            "Extra clicks (90d, rough)": st.column_config.NumberColumn(t("Extra clicks at top 3 (90d, rough)"), format="%,.0f",
                help=t("Impressions × the difference in typical click rate between the current position and position 3.")),
            "Value per visit": st.column_config.NumberColumn(t("Value per visit"), format="€%.2f",
                help=t("GA4 organic revenue ÷ organic sessions of this page; site average when the page has too few visits.")),
            "Extra revenue (90d, rough)": st.column_config.NumberColumn(t("Extra revenue at top 3 (90d, rough)"), format="€%,.0f"),
            "Target position": st.column_config.NumberColumn(t("Realistic target position"), format="%d"),
            "Extra revenue per year (rough)": st.column_config.NumberColumn(t("Extra revenue per year (rough)"), format="€%,.0f"),
            "Upside per € of one link": st.column_config.NumberColumn(t("Upside per year ÷ price of one link"), format="%.1f×",
                help=t("What reaching the target is worth per year, divided by the average price of one link so far.")),
            "How calculated": st.column_config.TextColumn(t("The sum"), width="large"),
            "Extra visits per year (rough)": st.column_config.NumberColumn(t("Extra visitors per year (rough)"), format="%,.0f"),
            "Link price per extra visit": st.column_config.NumberColumn(t("Price of one link per extra visitor (year 1)"),
                format="€%.2f", help=t("Average price of one link ÷ extra visitors per year at the target position. "
                                       "Compare with the cost per click in Google Ads.")),
            "Client focus": st.column_config.TextColumn(t("Your priority")),
            "Why here": st.column_config.TextColumn(t("Why here"), width="large"),
        })
        order = [c for c in ["Market", "Page", "Share of next budget", "Links so far", "Position", "Target position",
                             "Impressions (90d)", "Extra clicks (90d, rough)", "Value per visit", "Extra revenue per year (rough)",
                             "Upside per € of one link", "Extra visits per year (rough)", "Link price per extra visit",
                             "How calculated", "Client focus", "Why here"] if c in show.columns]
        top = show.copy()
        top.insert(0, "Name", top["Page"].map(_short))
        compact = [c for c in ["Market", "Name", "Links so far", "Position", "Impressions (90d)",
                               "Extra revenue per year (rough)", "Extra visits per year (rough)", "Share of next budget"]
                   if c in top.columns]
        st.dataframe(cols(top[compact]), width="stretch", hide_index=True, column_config=cfg)
        with st.expander(t("All columns: page URL, the sum per page and why")):
            st.dataframe(cols(show[order]), width="stretch", hide_index=True, column_config=cfg)
        if not focus_set:
            st.caption(t("Your own priorities (for example a brand or product range you want to grow) can be added; "
                         "those pages then weigh 1.5× in the ranking."))

    # ── 2. Linked pages ───────────────────────────────────────────────────────
    if pages is not None and not pages.empty:
        st.markdown(f'<div class="section-title">{t("2 · Pages with links: more, wait or pause?")}</div>', unsafe_allow_html=True)
        st.markdown('<div class="ba-chips">' + "".join(
            f'<span class="ba-chip">{t(ba.ACTIONS[a])}: {acts[a]}</span>' for a in
            ["more", "one_more", "pause", "wait", "keep", "watch"] if acts.get(a)) + '</div>', unsafe_allow_html=True)
        show = pages.drop(columns=[c for c in ["_action", "Impressions (90d)"] if c in pages.columns]).copy()
        if not has_revenue or not show["Development"].astype(bool).any():
            show = show.drop(columns=["Development"])
        for c in ("Action", "Development"):      # values stay English in the model; translated here, for display
            if c in show.columns:
                show[c] = _tr(show[c])
        st.dataframe(cols(show), width="stretch", hide_index=True, column_config=keys({
            "Page": st.column_config.LinkColumn(t("Page")),
            "Spent": st.column_config.NumberColumn(t("Spent (all time)"), format="€%,.0f"),
            "First link": st.column_config.DateColumn(t("First link"), format="DD-MM-YYYY"),
            "Latest link": st.column_config.DateColumn(t("Latest link"), format="DD-MM-YYYY"),
            "Clicks (90d)": st.column_config.NumberColumn(t("Google clicks (90d)"), format="%,.0f"),
            "Position": st.column_config.NumberColumn(t("Avg. Google position"), format="%.1f"),
            "Development": st.column_config.TextColumn(t("Revenue development"),
                                                       help=t("Year-over-year growth now vs. before the first link.")),
        }))
        if after_pages is not None:      # competition comparison: how many links to the target position
            after_pages()

    # ── 3. Pipeline value ─────────────────────────────────────────────────────
    if pipeline is not None and not pipeline.empty:
        st.markdown(f'<div class="section-title">{t("3 · Proposed domains with the most reach per euro")}</div>', unsafe_allow_html=True)
        st.dataframe(cols(pipeline), width="stretch", hide_index=True, column_config=keys({
            "Price": st.column_config.NumberColumn(t("Price"), format="€%,.0f"),
            "DR": st.column_config.NumberColumn("DR", format="%d"),
            "Monthly organic visitors (Ahrefs est.)": st.column_config.NumberColumn(
                t("Monthly organic visitors (est.)"), format="%,.0f"),
            "Visitors per €": st.column_config.NumberColumn(t("Visitors per €"), format="%,.0f"),
        }))

    # ── Secondary: market totals ──────────────────────────────────────────────
    mt = ba.market_table(market_rows, currency) if (has_links and has_revenue) else pd.DataFrame()
    if not mt.empty:
        with st.expander(t("Per market: is there room for more budget? (secondary)")):
            for c in [c for c in ba.market_conclusion(mt, currency) if not c.startswith("Proposal")]:
                st.markdown(f"- {c}")
            show = mt.copy()
            show["Market"] = show["Market"].map(lambda m: (market_names or {}).get(m, m))
            show["Revenue vs. budget"] = show["Revenue vs. budget"].map(lambda v: "" if v is None or pd.isna(v) else f"{_dec(v, 1)}x")
            show["Spent"] = show["Spent"].map(lambda v: _money(v, currency))
            show["Signal"] = _tr(show["Signal"])
            st.dataframe(cols(show[["Market", "Spent", "Revenue vs. budget", "Signal"]]), width="stretch", hide_index=True,
                         column_config=keys({"Spent": st.column_config.TextColumn(t("Spent (selected period)")),
                                             "Signal": st.column_config.TextColumn(t("Room for more budget?"))}))

    with st.expander(t("📐 How this advice is made")):
        st.markdown(t("- Ranking of pages: extra clicks a realistic step up would roughly bring (impressions × click-rate "
                      "gain measured on your own site){value}, × 1.2 for pages that already "
                      "respond to links{focus}. The share of the next budget follows that score.",
                      value=t(" × value per visit (GA4)") if valued else "",
                      focus=t(", × 1.5 for your priority pages") if focus_set else ""))
        for r in ba.RULES:
            st.markdown(f"- {t(r)}")
        st.markdown(t("- Links also lift the whole domain and work with a delay, so a page-level signal is a direction, not proof."))
    return {}


_SOURCES = [("Search Engine Land: realistic SEO forecasting, step by step", "https://searchengineland.com/guide/seo-forecasting"),
            ("Pixis: forecasting extra clicks from SEO (impressions × CTR at target, own CTR curve)",
             "https://pixis.ai/blog/how-to-forecast-extra-clicks-from-seo-fixes/"),
            ("Search Engine Journal: top-result CTR fell after AI Overviews (why we measure your own CTR)",
             "https://www.searchenginejournal.com/google-ctrs-drop-32-for-top-result-after-ai-overview-rollout/551730/"),
            ("Ahrefs: AI Overviews reduce clicks", "https://ahrefs.com/blog/ai-overviews-reduce-clicks-update")]

_CARD = ('<div style="background:#fff;border-radius:12px;padding:.8rem 1rem;border-top:3px solid #E5007D;height:100%;'
         'box-shadow:0 2px 10px rgba(27,45,91,.06)"><div style="font-weight:700;color:#1B2D5B">{h}</div>'
         '<div style="font-size:.85rem;color:#4A5875;margin-top:.3rem">{t}</div></div>')


def _method(top, curve, link_price, cur, valued) -> None:
    """Visible explanation of the advice: four steps, the sum for the top page, the CTR curve used and sources."""
    st.markdown(f'<div class="section-title">{t("How the advice is calculated")}</div>', unsafe_allow_html=True)
    intro = t("The standard way to size an SEO opportunity: <b>how often a page is seen in Google "
              "× how many more of those people click when it ranks higher{value}"
              "</b>. Every number comes from your own {data}"
              ", not from estimates.", value=t(" × what a visit is worth") if valued else "",
              data=t("Search Console and GA4 data") if valued else t("Search Console data"))
    st.markdown(f'<div class="ba-basis">{intro}</div>', unsafe_allow_html=True)
    steps = [(t("1 · Demand"), t("How often the page was shown in Google in the last 90 days (Search Console impressions).")),
             (t("2 · Realistic step up"), t("Page 1 → top 3. Page 2 → position 7. Not a jump to #1.")),
             (t("3 · Click chance"), t("Share of people that click at each position, <b>measured on your own site</b>. "
                                       "Published benchmarks only fill gaps.")),
             (t("4 · Value of a visit"), t("GA4 organic revenue ÷ organic sessions of that page (site average when the page "
                                           "has few visits).") if valued else
                                         t("No revenue data shared (no GA4), so the value is shown as <b>what one link costs per "
                                           "extra visitor</b>. Compare it with what a click costs in Google Ads."))]
    for col, (h, body) in zip(st.columns(4), steps):
        col.markdown(_CARD.format(h=h, t=body), unsafe_allow_html=True)
    c3 = (curve or {}).get((3, 3), {})
    if c3.get("source") == "own data" and c3.get("ctr", 1) < c3.get("benchmark", 0):
        own = t("On this site the measured click chance at position 3 is "
                "{own}, below the published {bench}. Using your own numbers keeps the upside "
                "conservative.", own=pct(c3["ctr"], 1), bench=pct(c3["benchmark"]))
        st.markdown(f'<div class="ba-basis" style="margin-top:.7rem">{own}</div>', unsafe_allow_html=True)
    ex = f"<b>{_short(top['Page'])}</b>: {top['How calculated']}"
    yr = top.get("Extra revenue per year (rough)")
    if valued and yr is not None and pd.notna(yr):
        ex += t(" ≈ <b>{amount} per year</b>", amount=money(yr, cur))
        if link_price:
            ex += t(". One link costs on average {price}, so reaching the target is worth about "
                    "<b>{x}× the price of one link</b> per year", price=money(link_price, cur), x=_dec(yr / link_price, 0))
    cpv = top.get("Link price per extra visit")
    if not valued and cpv is not None and pd.notna(cpv):
        ex += t(". One link costs on average {price}: about <b>{cur}{cpv} per extra visitor</b> in the first "
                "year alone. Compare that with what a click on the same terms costs in Google Ads, which stops when the ad budget stops",
                price=money(link_price, cur), cur=cur, cpv=_dec(cpv, 2))
    st.markdown('<div style="background:#EEF1F6;border-radius:12px;padding:.9rem 1.1rem;margin:.8rem 0;color:#1B2D5B">'
                '<div style="font-size:.72rem;letter-spacing:.8px;text-transform:uppercase;opacity:.7">'
                f'{t("Worked example: the top page")}</div><div style="margin-top:.3rem">{ex}.</div></div>', unsafe_allow_html=True)
    share = t("Share of the next budget per page = that page's upside ÷ the upside of all pages "
              "in the list. Pages that already moved after earlier links count 1.2×. This ranks where money works best; "
              "how many links a page needs to reach the target still depends on competition, content and technique.")
    st.markdown(f"<div class=\"ba-basis\">{share}</div>", unsafe_allow_html=True)
    with st.expander(t("Click chance per position used here, and sources")):
        if curve:
            dash = "-" if is_nl() else "–"
            rows = [{"Position": (f"{lo}" if lo == hi else f"{lo}{dash}{hi}"), "Click chance": v["ctr"] * 100,
                     "Source": t(v["source"]), "Impressions measured (90d)": v["impressions"],
                     "Published benchmark": v["benchmark"] * 100} for (lo, hi), v in curve.items()]
            st.dataframe(cols(pd.DataFrame(rows)), hide_index=True, width="stretch", column_config=keys({
                "Click chance": st.column_config.NumberColumn(format="%.1f%%"),
                "Published benchmark": st.column_config.NumberColumn(format="%.1f%%"),
                "Impressions measured (90d)": st.column_config.NumberColumn(format="%,.0f")}))
            st.caption(t("Homepages are left out of the measurement because brand searches inflate their click rate. "
                         "Bands with fewer than 2,000 impressions use the benchmark."))
        st.markdown("\n".join(f"- [{t(title)}]({u})" for title, u in _SOURCES))
