"""Tab 'Effect on organic': is the development better since link building started? Pages with links vs. without,
the whole domain, and domain authority — all year-over-year so seasonality is out of the picture."""
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from modules import evidence_model as ev
from modules.i18n import t, num, pct, money, month, cols, keys, tr_values, plotly_separators, is_nl

NAVY, PINK, TEAL, MID, WHITE = "#1B2D5B", "#E5007D", "#00B4C8", "#8B9BB4", "#FFFFFF"
GROUP_COLORS = {"Pages with links": PINK, "Pages without links": MID, "Whole domain": NAVY}


def combine(per_lang: dict, langs: list):
    """Pool several markets into one monthly table + one links table (paths prefixed so markets never collide)."""
    ms, ls = [], []
    for lang in langs:
        d = per_lang.get(lang, {})
        m, lk = d.get("monthly"), d.get("links")
        if m is not None and not m.empty:
            ms.append(m.assign(path=f"/{lang}" + m["path"].astype(str)))
        if lk is not None and not lk.empty and "Link to" in lk.columns:
            ls.append(lk.assign(**{"Link to": f"https://x/{lang}" + lk["Link to"].astype(str).str.replace(r"^https?://[^/]+", "", regex=True)}))
    return (pd.concat(ms, ignore_index=True) if ms else pd.DataFrame(),
            pd.concat(ls, ignore_index=True) if ls else pd.DataFrame())


def _pct(v, digits=0):
    return t("n/a") if v is None or pd.isna(v) else pct(v, digits, sign=True)


def _pp(v):
    return t("n/a") if v is None or pd.isna(v) else t("{n} pp", n=f"{v * 100:+.0f}")


def _cat(v):
    """Category labels come from the client config; only the two built-in ones are translated."""
    return t(v) if v in ("Home", "Other") else v


def _mk(v):
    """Market codes stay as they are; only the 'All markets' option is translated."""
    return t(v) if v == "All markets" else v


def _verdict_box(s: dict, metric: str) -> None:
    v = s.get("verdict")
    g = s["groups"]["Pages with links"]
    d = s["groups"]["Whole domain"]
    since = month(s["campaign_start"], "%b %Y")
    gb, gn, db, dn = _pct(g["yoy_before"]), _pct(g["yoy_now"]), _pct(d["yoy_before"]), _pct(d["yoy_now"])
    msgs = {
        "accelerating": ("#1E9E5A", t("Pages with links are growing faster than before the campaign"),
                         t("Year-over-year, linked pages went from {before} (before {since}) to {now} "
                           "(last 3 months): {pp}. The whole domain: {d_before} → {d_now}.",
                           before=gb, since=since, now=gn, pp=_pp(g["acceleration"]), d_before=db, d_now=dn)),
        "stable": ("#8B9BB4", t("No clear change yet on the linked pages"),
                   t("Linked pages: {before} → {now} year-over-year. The whole domain: "
                     "{d_before} → {d_now}.", before=gb, now=gn, d_before=db, d_now=dn)),
        "slowing": ("#E08A00", t("Linked pages are not outgrowing their own past yet"),
                    t("Linked pages: {before} → {now} year-over-year ({pp}). Check the "
                      "other causes listed below before drawing conclusions.", before=gb, now=gn, pp=_pp(g["acceleration"]))),
        "too_early": ("#8B9BB4", t("Too early to judge"),
                      t("The first links date from {since}; only {n} complete month(s) have passed. Links need "
                        "about {min}+ months, commercial terms often 6–12.", since=since, n=s["months_since"], min=ev.MIN_MONTHS)),
        "no_baseline": ("#8B9BB4", t("Not enough history on the linked pages"),
                        t("These pages had little or no organic traffic a year ago, so a year-over-year comparison is not possible. "
                          "See the page table: new pages are shown by their current level.")),
    }
    color, title, body = msgs.get(v, ("#8B9BB4", t("No data"), ""))
    ga, da = g.get("acceleration"), d.get("acceleration")
    if v in ("accelerating", "stable", "slowing") and ga is not None and da is not None and da > ga + 0.05:
        body += " " + t("<b>Note:</b> the whole domain improved even more ({da}) than the linked pages ({ga}). That fits with links "
                        "lifting the entire site (homepage and category links), but it can also be other causes such as promotions or "
                        "seasonality-independent events, so read it as a direction.", da=_pp(da), ga=_pp(ga))
    elif v in ("accelerating", "stable", "slowing") and ga is not None and da is not None and ga > da + 0.05:
        body += " " + t("The whole domain changed {da}, so the linked pages stand out from the rest of the site.", da=_pp(da))
    head = t("Verdict · {metric} · campaign since {since}", metric=t(metric).lower(), since=since)
    st.markdown(f"""<div style="background:#fff;border:1px solid #E8ECF2;border-left:6px solid {color};border-radius:12px;
        padding:.9rem 1.2rem;box-shadow:0 2px 10px rgba(27,45,91,.06);margin:.3rem 0 .8rem">
        <div style="font-size:.72rem;text-transform:uppercase;letter-spacing:.8px;color:{MID}">{head}</div>
        <div style="font-size:1.2rem;font-weight:700;color:{NAVY};margin:.2rem 0">{title}</div>
        <div style="font-size:.88rem;color:#4A5875">{body}</div></div>""", unsafe_allow_html=True)



def _page_table(per_lang: dict, langs: list) -> pd.DataFrame:
    """Per-page GA4 totals for the selected period, keyed like combine() keys the links ('/<market>' + path)."""
    rows = []
    for lang in langs:
        d = per_lang.get(lang, {}).get("pages")
        if d is None or d.empty or "path" not in d.columns:
            continue
        d = d.copy()
        d["key"] = (f"/{lang}" + d["path"].astype(str)).map(ev.norm_path)
        d["type"] = d["path"].astype(str).map(ev.page_type)
        rows.append(d)
    return pd.concat(rows, ignore_index=True) if rows else pd.DataFrame()


def _profile_text(pages: pd.DataFrame, links_df: pd.DataFrame, metric: str, cur: str) -> str:
    """Hover text: which pages make up the grey line, and how they compare with the linked pages."""
    pr = ev.group_profile(pages, links_df, "Revenue" if "revenue" in metric.lower() else "Sessions")
    if not pr:
        return ""
    def mix(types):
        lab = {"Commercial page": ("commercial page", "commercial pages"), "Content / blog": ("blog/content page", "blog/content pages"),
               "Homepage": ("homepage", "homepages")}
        return ", ".join(f"{num(n)} {t(lab.get(k, (k.lower(), k.lower()))[n != 1])}"
                         for k, n in sorted(types.items(), key=lambda x: -x[1])) or t("none")
    a, b = pr["Pages with links"], pr["Pages without links"]
    unit = metric.lower().replace("organic ", "")
    fmt = (lambda v: money(v, cur)) if cur else (lambda v: num(v))
    return (t("**Grey line, pages without links:** the whole site minus the linked pages. In the selected period that is **{n} pages** ({mix}). Median {median} per page.",
              n=num(b["pages"]), mix=mix(b["types"]), median=fmt(b["median"])) + "\n\n"
            + t("**Pink line, pages with links:** {n} pages ({mix}). Median {median} per page.",
                n=a["pages"], mix=mix(a["types"]), median=fmt(a["median"])) + "\n\n"
            + t("So the grey line is the rest of the site, not a matched control group: the pages differ in size, type "
                "and competition. It is used as a baseline for the same seasons, prices and site changes. Read the lines "
                "for direction: if pink grows faster than grey after the first link, the linked pages outgrow the rest of "
                "the site. Links to the homepage and categories also pass value to unlinked pages, so the gap understates "
                "the effect rather than overstates it."))

def _events_for(site_events: list | None, markets: list) -> list:
    """Site changes from the client config that apply to the selected markets: [{label, date (Timestamp|None)}]."""
    out = []
    for e in site_events or []:
        mk = e.get("markets") or []
        if mk and not set(mk) & set(markets):
            continue
        d = pd.to_datetime(e.get("date") or None, errors="coerce")
        out.append({"label": str(e.get("label", "")).strip(), "date": None if pd.isna(d) else d,
                    "when": str(e.get("when", "")).strip(), "scope": str(e.get("scope", "")).strip()})
    return [e for e in out if e["label"]]


def _events_note(events: list) -> str:
    if not events:
        return ""
    def one(e):
        when = e.get("when") or (month(e["date"], "%B %Y") if e["date"] is not None else t("date to be confirmed"))
        return f"<li><b>{e['label']}</b>: {when}" + (f" ({e['scope']})" if e.get("scope") else "") + "</li>"
    return ('<div style="background:#FFF8E1;border-left:4px solid #F2A900;border-radius:8px;padding:.7rem 1rem;margin:.2rem 0 .8rem;'
            'color:#1B2D5B;font-size:.9rem">' + t('<b>Site changes in this period</b> (dotted lines in the chart)')
            + '<ul style="margin:.3rem 0 .4rem 1.1rem;padding:0">' + "".join(one(e) for e in events) + '</ul>'
            + t('Changes like these usually move organic traffic and revenue on their own, and they probably had a large effect '
                'here, mostly on collection pages, which are also the pages that received links. Read the lines around these '
                'moments with that in mind: a dip or jump there says little about the links themselves.') + '</div>')


def _yoy_chart(pv: pd.DataFrame, links_df: pd.DataFrame, start, title: str, events: list | None = None) -> go.Figure:
    fig = go.Figure()
    groups = ev.group_series(pv, ev.linked_paths(links_df))
    for name, s in groups.items():
        c = ev.yoy_curve(s)
        if c.empty:
            continue
        # Each point covers the months up to and including its month, so it is drawn at the end of that month.
        fig.add_trace(go.Scatter(x=c.index + pd.offsets.MonthBegin(1), y=c.values, name=t(name), mode="lines",
                                 line=dict(color=GROUP_COLORS[name], width=3 if name != "Whole domain" else 2,
                                           dash="dot" if name == "Whole domain" else "solid")))
    if start is not None:
        fig.add_vrect(x0=start, x1=start + pd.DateOffset(months=ev.MIN_MONTHS), fillcolor="#FFF3CD", opacity=0.55, line_width=0,
                      layer="below")
        fig.add_shape(type="line", x0=start, x1=start, y0=0, y1=1, yref="paper", line=dict(color=NAVY, width=1.5, dash="dash"))
        fig.add_annotation(x=start, y=1.02, yref="paper", text=t("first links"), showarrow=False, font=dict(size=11, color=NAVY))
    for i, e in enumerate([e for e in (events or []) if e["date"] is not None]):
        fig.add_shape(type="line", x0=e["date"], x1=e["date"], y0=0, y1=1, yref="paper",
                      line=dict(color="#F2A900", width=1.5, dash="dot"))
        fig.add_annotation(x=e["date"], y=0.93 - 0.08 * (i % 3), yref="paper", text=e["label"], showarrow=False,
                           xanchor="left", xshift=4, font=dict(size=10, color="#8A6100"))
    fig.add_hline(y=0, line_color="#C9D2E0", line_width=1)
    fig.update_layout(title=dict(text=title, font=dict(size=13, color=NAVY)), height=360, paper_bgcolor=WHITE, plot_bgcolor=WHITE,
                      font=dict(family="Roboto", color=NAVY, size=11), margin=dict(t=50, b=30, l=50, r=20),
                      legend=dict(orientation="h", y=-0.15), yaxis=dict(tickformat="+.0%", gridcolor="#E8ECF2", zeroline=False),
                      xaxis=dict(showgrid=False, hoverformat=t("data up to %-d %b %Y")), hovermode="x unified",
                      separators=plotly_separators())
    return fig


MARKET_COLORS = ["#1B2D5B", "#E5007D", "#00B4C8", "#1B2D5B", "#E5007D", "#00B4C8"]


def dr_by_market(history: dict, langs: list, per_lang: dict, domains: dict) -> pd.DataFrame:
    """Domain Rating per market: at the first link, now, and the change. One row per market with Ahrefs history."""
    rows = []
    for l in langs:
        h = history.get(l)
        if h is None or h.empty or "DR" not in h or not h["DR"].notna().any():
            continue
        h = h.dropna(subset=["DR"]).sort_values("month")
        start = ev.campaign_start(per_lang.get(l, {}).get("links"))
        before = h[h["month"] <= start] if start is not None else h.iloc[:0]
        ref = before.iloc[-1] if len(before) else h.iloc[0]
        last = h.iloc[-1]
        row = {"Market": l, "Domain": domains.get(l, ""), "First link": start, "DR at first link": float(ref["DR"]),
               "DR now": float(last["DR"]), "Change": float(last["DR"] - ref["DR"])}
        if "Refdomains" in h and pd.notna(last.get("Refdomains")) and pd.notna(ref.get("Refdomains")):
            row["Referring domains at first link"] = float(ref["Refdomains"])
            row["Referring domains now"] = float(last["Refdomains"])
        rows.append(row)
    return pd.DataFrame(rows)


def _dr_markets_chart(history: dict, langs: list, per_lang: dict, flags: dict) -> go.Figure:
    fig = go.Figure()
    for i, l in enumerate(langs):
        h = history.get(l)
        if h is None or h.empty or "DR" not in h or not h["DR"].notna().any():
            continue
        h = h.dropna(subset=["DR"]).sort_values("month")
        col = MARKET_COLORS[i % len(MARKET_COLORS)]
        dash = ["solid", "solid", "solid", "dash", "dot", "dashdot"][i % 6]      # also readable without colour
        fig.add_trace(go.Scatter(x=h["month"], y=h["DR"], name=f"{flags.get(l, '')} {l}".strip(), mode="lines+markers",
                                 line=dict(color=col, width=3, dash=dash), marker=dict(size=5)))
        start = ev.campaign_start(per_lang.get(l, {}).get("links"))
        at = h[h["month"] <= start] if start is not None else h.iloc[:0]
        if len(at):      # open circle: the month of the first link in this market
            fig.add_trace(go.Scatter(x=[at.iloc[-1]["month"]], y=[at.iloc[-1]["DR"]], mode="markers", showlegend=False,
                                     hoverinfo="skip", marker=dict(size=13, color=WHITE, line=dict(color=col, width=3))))
    fig.update_layout(title=dict(text=t("Domain Rating per market (open circle = first link in that market)"),
                                 font=dict(size=13, color=NAVY)),
                      height=340, paper_bgcolor=WHITE, plot_bgcolor=WHITE, font=dict(family="Roboto", color=NAVY, size=11),
                      margin=dict(t=50, b=30, l=50, r=20), legend=dict(orientation="h", y=-0.15), hovermode="x unified",
                      yaxis=dict(title="Domain Rating (0-100)", gridcolor="#E8ECF2", zeroline=False),
                      xaxis=dict(showgrid=False), separators=plotly_separators())
    return fig


def _authority_chart(h: pd.DataFrame, start) -> go.Figure:
    fig = go.Figure()
    if "Refdomains" in h and h["Refdomains"].notna().any():
        fig.add_trace(go.Bar(x=h["month"], y=h["Refdomains"], name=t("Referring domains"), marker_color="#C9D2E0", yaxis="y2"))
    if "DR" in h and h["DR"].notna().any():
        fig.add_trace(go.Scatter(x=h["month"], y=h["DR"], name="Domain Rating", mode="lines+markers", line=dict(color=PINK, width=3)))
    if start is not None:
        fig.add_shape(type="line", x0=start, x1=start, y0=0, y1=1, yref="paper", line=dict(color=NAVY, width=1.5, dash="dash"))
    fig.update_layout(title=dict(text=t("Domain authority: Domain Rating and referring domains"), font=dict(size=13, color=NAVY)),
                      height=320, paper_bgcolor=WHITE, plot_bgcolor=WHITE, font=dict(family="Roboto", color=NAVY, size=11),
                      margin=dict(t=50, b=30, l=50, r=50), legend=dict(orientation="h", y=-0.15),
                      yaxis=dict(title="DR", gridcolor="#E8ECF2", zeroline=False),
                      yaxis2=dict(title=t("Ref. domains"), overlaying="y", side="right", showgrid=False), xaxis=dict(showgrid=False),
                      hovermode="x unified", separators=plotly_separators())
    return fig


def render_evidence_section(per_lang: dict, langs: list, domains: dict, history: dict, gsc_monthly: dict, currency: str,
                            categories: dict | None, content_keywords: list | None, demo_mode: bool, flags: dict,
                            site_events: list | None = None):
    """per_lang: {lang: {"monthly": df|None, "links": df}}; history: {lang: Ahrefs domain history df};
    gsc_monthly: {lang: df}. Returns a small headline dict for the scorecard."""
    st.markdown('<div class="section-title">' + t("🏆 Is the organic development better since link building started?") + '</div>',
                unsafe_allow_html=True)
    st.markdown('<div class="section-hint">'
                + t('Every number compares a period with the <b>same months one year earlier</b>, so seasonality '
                    'is out. We look at the pages that received links, at pages that did not, and at the whole domain.') + '</div>',
                unsafe_allow_html=True)
    have = [l for l in langs if per_lang.get(l, {}).get("monthly") is not None and not per_lang[l]["monthly"].empty]
    c1, c2 = st.columns([2, 2])
    options = (["All markets"] if len(have) > 1 else []) + have
    market = c1.selectbox(t("Market"), options or ["—"], key=f"ev_market_{'-'.join(have)}", format_func=_mk)
    metric = c2.radio(t("Measure"), ["Organic revenue", "Organic sessions"], horizontal=True, key="ev_metric", format_func=t,
                      help=t("Sessions are steadier month to month; revenue is what the business cares about."))
    headline = None
    if not have:
        from modules.ahrefs_ui import client_view as _cv3
        st.info(t("💡 Monthly organic revenue per page is not connected yet, so the year-over-year comparison cannot be shown.") if _cv3() else
                t("💡 Waiting for GA4 (monthly organic revenue per page). The authority view below already works with Ahrefs."))
    else:
        sel = have if market == "All markets" else [market]
        monthly, links = combine(per_lang, sel)
        value = "Revenue" if metric == "Organic revenue" else "Sessions"
        from modules.growth_model import monthly_pivot
        pv = monthly_pivot(monthly, value=value)
        s = ev.summary(pv, links) if not pv.empty else {}
        if not s:
            st.info(t("Not enough data to compare (needs link dates and at least a year of monthly history)."))
        else:
            _verdict_box(s, metric)
            cur = currency if value == "Revenue" else ""
            k = st.columns(4)
            for col, name in zip(k[:3], ["Pages with links", "Pages without links", "Whole domain"]):
                g = s["groups"][name]
                col.metric(t(name), _pct(g["yoy_now"]), delta=t("before campaign: {v}", v=_pct(g["yoy_before"])) if g["yoy_before"] is not None
                           else t("no baseline before"), delta_color="off",
                           help=t("Last 3 complete months versus the same 3 months a year earlier.")
                                + ("" if name != "Pages without links" else " " + t("These are all other pages of the site with "
                                   "organic traffic, not a matched control group; see the ⓘ under the chart.")))
            _wd = s["groups"]["Whole domain"]
            if _wd.get("acceleration") is not None:
                k[3].metric(t("Domain since first links"), _pp(_wd["acceleration"]), delta_color="off", delta_arrow="off",
                            delta=t("was {before}, now {now}", before=_pct(_wd["yoy_before"]), now=_pct(_wd["yoy_now"])),
                            help=t("Change in year-over-year growth of the whole domain: now versus the months just before the "
                                   "first link. Links to the homepage and categories lift the whole site, so this is the "
                                   "broadest signal. Season, prices and site changes play a part too."))
            _evs = _events_for(site_events, sel)
            st.plotly_chart(_yoy_chart(pv, links, s["campaign_start"],
                                       t("Year-over-year growth of {metric} (rolling 3 months) · {market}",
                                         metric=t(metric).lower(), market=_mk(market)), _evs),
                            width="stretch")
            if _evs:
                st.markdown(_events_note(_evs), unsafe_allow_html=True)
            if s.get("above_control_value") is not None:
                with st.expander(t("Rough estimate: linked pages versus the trend of pages without links")):
                    v = s["above_control_value"]
                    st.markdown(t("Last 3 months: **{v}**. This is what the linked pages did "
                                  "minus what they would have done if they had grown exactly like the pages WITHOUT links.",
                                  v=("+" if v >= 0 else "-") + (money(abs(v), cur) if cur else num(abs(v)))))
                    st.caption(t("Read with care: the pages without links are thousands of small pages that grow from a low base, "
                                 "while the linked pages are the largest pages with the most competition. Links to the homepage "
                                 "and categories also lift the unlinked pages. So this number can understate the effect of links."))
            _pt = _profile_text(_page_table(per_lang, sel), links, metric, cur)
            if _pt:
                st.markdown(t("ⓘ **Which pages are the grey line (pages without links)?** Hover the question mark."), help=_pt)
            st.caption(t("Yellow band = first 3 months after the first link: too early to expect an effect. If the pink line rises above the "
                         "grey one after the dashed line, linked pages are doing better than the rest."))

            # Share of the domain: works for NEW pages too (no year-ago baseline needed) and cancels seasonality.
            grp = ev.group_series(pv, ev.linked_paths(links))
            tot = grp["Whole domain"].rolling(3).sum()
            share = (grp["Pages with links"].rolling(3).sum() / tot.where(tot > 0)).dropna()
            share = share[share.index >= s["campaign_start"] - pd.DateOffset(months=15)]
            if len(share) > 3:
                pre = share[share.index < s["campaign_start"]]
                a_, b_ = (pre.iloc[-1] if len(pre) else None), share.iloc[-1]
                f2 = go.Figure(go.Scatter(x=share.index, y=share.values, mode="lines", line=dict(color=PINK, width=3), name=t("Share")))
                f2.add_vrect(x0=s["campaign_start"], x1=s["campaign_start"] + pd.DateOffset(months=ev.MIN_MONTHS), fillcolor="#FFF3CD",
                             opacity=0.55, line_width=0, layer="below")
                f2.add_shape(type="line", x0=s["campaign_start"], x1=s["campaign_start"], y0=0, y1=1, yref="paper",
                             line=dict(color=NAVY, width=1.5, dash="dash"))
                f2.update_layout(title=dict(text=t("Share of {metric} that comes from the pages that received links (rolling 3 months)",
                                                   metric=t(metric).lower()),
                                            font=dict(size=13, color=NAVY)), height=280, paper_bgcolor=WHITE, plot_bgcolor=WHITE,
                                 font=dict(family="Roboto", color=NAVY, size=11), margin=dict(t=50, b=30, l=50, r=20),
                                 yaxis=dict(tickformat=".0%", gridcolor="#E8ECF2", zeroline=False, rangemode="tozero"),
                                 xaxis=dict(showgrid=False), separators=plotly_separators())
                st.plotly_chart(f2, width="stretch")
                st.caption(t("Share before the campaign: {a} → now {b}. "
                             "Works for new pages too: if the linked pages take a growing share of the site's organic results, they are "
                             "doing better than the rest, whatever the season.",
                             a=pct(a_, 1) if a_ is not None else t("n/a"), b=pct(b_, 1)))
            headline = {"verdict": s["verdict"], "metric": metric, "market": market, "acceleration": s["groups"]["Pages with links"]["acceleration"],
                        "yoy_now_linked": s["groups"]["Pages with links"]["yoy_now"], "yoy_now_domain": s["groups"]["Whole domain"]["yoy_now"],
                        "yoy_before_domain": s["groups"]["Whole domain"]["yoy_before"]}

            pt = ev.page_table(pv, links, content_keywords, categories)
            if not pt.empty:
                st.markdown('<div class="section-title">' + t("By type of page") + '</div>', unsafe_allow_html=True)
                st.markdown('<div class="section-hint">'
                            + t('Homepage and category links also lift the whole domain; commercial pages show '
                                'their own development. Pages younger than 3 months are not counted.') + '</div>', unsafe_allow_html=True)
                ct = ev.cohort_table(pt, "Type")
                if not ct.empty:
                    _ct = ct.drop(columns=["Last 3 months", "Same months last year"])
                    _ct["Type"] = tr_values(_ct["Type"])
                    st.dataframe(cols(_ct), width="stretch", hide_index=True,
                                 column_config=keys({"YoY now (pooled)": st.column_config.NumberColumn(t("YoY now (pooled)"), format="percent")}))
                new = pt[(pt["Status"] == "No baseline (new page)") & (pt["Months since"] >= ev.MIN_MONTHS)]
                if len(new):
                    _sum = new["Last 3 months"].sum()
                    st.info(t("**{n} linked pages had little or no {what} a year ago** "
                              "(new or rebuilt pages). A year-over-year comparison is not possible for them; together they delivered "
                              "{v} in the last 3 months.", n=len(new),
                              what=t("organic revenue") if value == "Revenue" else t("organic traffic"),
                              v=money(_sum, cur) if cur else num(_sum)))
                with st.expander(t("📋 All linked pages ({n})", n=len(pt))):
                    show = pt[["Landing Page", "Type", "Category", "First link", "Months since", "YoY before", "YoY now", "Acceleration",
                               "Last 3 months", "Status"]].copy()
                    # Text with "—" for missing values: an empty number cell shows as a grey "None" in the table.
                    for c, unit in (("YoY before", "{n}%"), ("YoY now", "{n}%"), ("Acceleration", "{n} pp")):
                        show[c] = show[c].map(lambda v, u=unit: "—" if pd.isna(v) else t(u, n=f"{v * 100:+.0f}"))
                    show["First link"] = show["First link"].map(lambda d: month(d, "%b %Y") if pd.notna(d) else d)
                    show = show.rename(columns={"Acceleration": "Change"})
                    # "All markets" uses internal keys like https://x/EN/collections/...: show them as "EN · /collections/..."
                    show["Landing Page"] = show["Landing Page"].astype(str).str.replace(
                        r"^https://x/([A-Z]{2})(/.*)?$", lambda m: f"{m.group(1)} · {m.group(2) or '/'}", regex=True)
                    show["Type"], show["Status"] = tr_values(show["Type"]), tr_values(show["Status"])
                    show["Category"] = show["Category"].map(_cat)
                    st.dataframe(cols(show), width="stretch", hide_index=True, column_config=keys({
                        "Last 3 months": st.column_config.NumberColumn(format="%,.0f")}))

    # ── Whole-domain authority & search visibility (works without GA4) ─────────────
    st.markdown('<div class="section-title">' + t("The whole domain: authority and search visibility") + '</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-hint">'
                + t('Links also lift the entire site. Authority and total visibility show that part of the story, '
                    'including links to the homepage.') + '</div>', unsafe_allow_html=True)
    drm = dr_by_market(history, langs, per_lang, domains)
    if not drm.empty:
        st.markdown(t("**Domain Rating development per market**"))
        st.plotly_chart(_dr_markets_chart(history, langs, per_lang, flags), width="stretch")
        show = drm.copy()
        show["Market"] = show["Market"].map(lambda l: f"{flags.get(l, '')} {l}".strip())
        _cfg = {
            "First link": st.column_config.DateColumn(t("First link"), format="MMM YYYY"),
            "DR at first link": st.column_config.NumberColumn(format="%.0f"),
            "DR now": st.column_config.NumberColumn(format="%.0f"),
            "Change": st.column_config.NumberColumn(t("Change in DR"), format="%+.0f"),
            "Referring domains at first link": st.column_config.NumberColumn(format="%,.0f"),
            "Referring domains now": st.column_config.NumberColumn(format="%,.0f")}
        if is_nl():      # a date column gets English month names from the browser: show the month as Dutch text instead
            show["First link"] = show["First link"].map(lambda d: month(d, "%b %Y") if pd.notna(d) else "")
            _cfg["First link"] = st.column_config.TextColumn(t("First link"))
        st.dataframe(cols(show), width="stretch", hide_index=True, column_config=keys(_cfg))
        st.caption(t("Source: Ahrefs, one point per month, each market has its own domain. Domain Rating is logarithmic: "
                     "every next point takes more referring domains than the one before, and links outside this campaign "
                     "count too. Details per domain are below.") + (" " + t("**DEMO DATA.**") if demo_mode else ""))
    dom_market = market if market in langs else (langs[0] if langs else None)
    if len(langs) > 1:
        dom_market = st.selectbox(t("Domain"), langs, index=langs.index(dom_market) if dom_market in langs else 0,
                                  key="ev_dom_market", format_func=lambda l: f"{flags.get(l, '')} {l} · {domains.get(l, '')}".strip(" ·"))
    h = history.get(dom_market)
    start = ev.campaign_start(per_lang.get(dom_market, {}).get("links"))
    if h is not None and not h.empty:
        first, last = h.iloc[0], h.iloc[-1]
        at_start = h[h["month"] <= (start or h["month"].min())]
        ref = at_start.iloc[-1] if len(at_start) else first
        a, b, c = st.columns(3)
        if "DR" in h:
            a.metric("Domain Rating", f"{last['DR']:.0f}", delta=t("{n} since campaign start", n=f"{last['DR'] - ref['DR']:+.0f}"),
                     delta_color="normal")
        if "Refdomains" in h:
            b.metric(t("Referring domains"), num(last["Refdomains"]),
                     delta=t("{n} since campaign start", n=num(last["Refdomains"] - ref["Refdomains"], 0, sign=True)))
        if "OrgTraffic" in h:
            c.metric(t("Organic traffic (Ahrefs estimate)"), num(last["OrgTraffic"]),
                     delta=t("{n} since campaign start", n=pct(last["OrgTraffic"] / ref["OrgTraffic"] - 1, 0, sign=True))
                     if ref["OrgTraffic"] else None)
        st.plotly_chart(_authority_chart(h, start), width="stretch")
        st.caption(t("Domain Rating moves slowly and on a logarithmic scale, so a small campaign rarely moves it by itself; referring "
                     "domains and traffic are the more sensitive signals. Referring domains also grow from links outside this "
                     "campaign. Ahrefs numbers are estimates.") + (" " + t("**DEMO DATA.**") if demo_mode else ""))
    else:
        from modules.ahrefs_ui import client_view
        if not client_view():     # client view: simply leave the block out instead of announcing it is missing
            st.info(t("Ahrefs history is not loaded for this domain (use the load button above, once Ahrefs is switched on)."))
    g = gsc_monthly.get(dom_market)
    if g is not None and not g.empty:
        fig = go.Figure(go.Scatter(x=g["month"], y=g["Clicks"], mode="lines+markers", line=dict(color=TEAL, width=3), name=t("Clicks")))
        if start is not None:
            fig.add_shape(type="line", x0=start, x1=start, y0=0, y1=1, yref="paper", line=dict(color=NAVY, width=1.5, dash="dash"))
        fig.update_layout(title=dict(text=t("Google organic clicks per month (Search Console)"), font=dict(size=13, color=NAVY)), height=280,
                          paper_bgcolor=WHITE, plot_bgcolor=WHITE, font=dict(family="Roboto", color=NAVY, size=11),
                          margin=dict(t=50, b=30, l=50, r=20), yaxis=dict(gridcolor="#E8ECF2", zeroline=False, rangemode="tozero"),
                          xaxis=dict(showgrid=False), separators=plotly_separators())
        st.plotly_chart(fig, width="stretch")
    elif dom_market and not demo_mode:
        st.caption(t("Search Console history for {market} is not connected yet.", market=dom_market))

    with st.expander(t("🧭 How to read this: what else moves organic results")):
        st.markdown(t(
            "- **Delay:** links take weeks to months to work; for commercial terms often 6–12 months. Young pages are never counted as a miss.\n"
            "- **Homepage and category links** raise the authority of the whole domain, so the pages *without* links also benefit. That is why "
            "the domain and authority views matter next to the page view.\n"
            "- **Other causes:** competition, technical issues, content, cannibalisation, internal links, page speed, indexability, "
            "Google updates, seasonality and promotions. Use the health check in *Links & health* to rule out the technical ones.\n"
            "- **Not proof:** a better development is a reason to keep investing, a weaker one is a reason to look closer, not to stop."))
    return headline
