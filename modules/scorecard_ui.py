"""Campaign scorecard: the three questions the client actually asks, on one line each."""
import streamlit as st

from modules.i18n import t, num, pct, month, is_nl

_CSS = """
<style>
.sc-wrap{display:flex;gap:.9rem;flex-wrap:wrap;margin:.2rem 0 .6rem}
.sc-card{flex:1;min-width:200px;background:#fff;border:1px solid #E8ECF2;border-top:4px solid var(--c);
  border-radius:12px;padding:.9rem 1.1rem;box-shadow:0 2px 10px rgba(27,45,91,.06)}
.sc-q{font-size:.72rem;text-transform:uppercase;letter-spacing:.8px;color:#8B9BB4}
.sc-a{font-size:1.25rem;font-weight:700;color:#1B2D5B;margin:.25rem 0}
.sc-d{font-size:.82rem;color:#4A5875;line-height:1.4}
.sc-sum{background:#F0F4F8;border-radius:8px;padding:.6rem 1rem;color:#1B2D5B;font-size:.9rem}
</style>
"""
GREEN, AMBER, GREY = "#1E9E5A", "#E08A00", "#8B9BB4"


def _card(question: str, answer: str, detail: str, color: str) -> str:
    return (f'<div class="sc-card" style="--c:{color}"><div class="sc-q">{question}</div>'
            f'<div class="sc-a">{answer}</div><div class="sc-d">{detail}</div></div>')


def _x1(v) -> str:
    """One decimal without a thousands separator (1.5 in English, 1,5 in Dutch)."""
    s = f"{v:.1f}"
    return s.replace(".", ",") if is_nl() else s


def _n(v) -> str:
    """A count with thousands separator, formatted as before in English (1,234 / 1.234)."""
    s = f"{v:,}"
    return s.replace(",", "\u0000").replace(".", ",").replace("\u0000", ".") if is_nl() else s


def render_scorecard(roi_total: dict, growth: dict | None, ranking: dict | None, demo_mode: bool, evidence: dict | None = None,
                     budget: dict | None = None, search: dict | None = None) -> None:
    """search: given (also empty) for clients without revenue data: a Search Console card replaces the revenue cards."""
    st.markdown(_CSS, unsafe_allow_html=True)
    cards, positive, known = [], 0, 0
    budget_card = ""
    if budget and budget.get("conclusions"):
        _bc = {"increase": GREEN, "maintain": AMBER, "decrease": AMBER, "start": GREY, "unknown": GREY}.get(budget.get("key"), GREY)
        budget_card = _card(t("What do we advise for the budget?"), budget["headline"].capitalize(),
                            budget["conclusions"][0] + t(" Details in the Budget advice tab."), _bc)

    # 1) Payback
    adv = (roi_total or {}).get("advice", {}).get("key", "unknown")
    base = ((roi_total or {}).get("scenarios", {}).get("base", {}) or {}).get("roi")
    ind = t(" (indicative — traffic estimate)") if (roi_total or {}).get("mode") == "traffic" else ""
    q_rev = t("Is the budget visible in revenue?")
    if adv == "increase":
        cards.append(_card(q_rev, t("Revenue above budget"), t("Linked pages bring ≈ {x}x their link budget{ind}. An indication, not proof of cause.", x=_x1(base), ind=ind), GREEN)); positive += 1; known += 1
    elif adv == "maintain":
        cards.append(_card(q_rev, t("Around break-even"), t("Revenue ≈ {x}x budget{ind}. Direction unclear yet.", x=_x1(base), ind=ind), AMBER)); known += 1
    elif adv == "decrease":
        cards.append(_card(q_rev, t("Not yet visible"), t("Revenue ≈ {x}x budget{ind} on the linked pages. "
                           "Links also lift the whole domain and act with a delay.", x=_x1(base), ind=ind), AMBER)); known += 1
    else:
        cards.append(_card(q_rev, t("Not enough data"), t("Needs revenue data (or a traffic estimate) and spend."), GREY))

    # 2) Organic growth — year-over-year evidence first (seasonality-free), before/after growth as fallback
    ev_ = evidence or {}
    vd = ev_.get("verdict")
    q_org = t("Do we see organic growth?")
    if vd in ("accelerating", "stable", "slowing"):
        g_, d_, b_ = ev_["yoy_now_linked"], ev_["yoy_now_domain"], ev_.get("yoy_before_domain")
        txt = (t("Linked pages {g} year-over-year (change vs. before the campaign: {acc} pp); whole domain {d}",
                 g=pct(g_, 0, sign=True), acc=f"{ev_['acceleration'] * 100:+.0f}", d=pct(d_, 0, sign=True))
               + (t(" (before: {b}).", b=pct(b_, 0, sign=True)) if b_ is not None else "."))
        label, col = {"accelerating": ("Growing faster than before", GREEN), "stable": ("No clear change yet", GREY),
                      "slowing": ("Not outgrowing the past yet", AMBER)}[vd]
        cards.append(_card(q_org, t(label), txt, col)); known += 1; positive += 1 if vd == "accelerating" else 0
    elif vd in ("too_early", "no_baseline"):
        cards.append(_card(q_org, t("Too early to judge") if vd == "too_early" else t("Not enough history"),
                           t("Links need months to work; most linked pages are young or had no traffic a year ago."), GREY))
    elif growth:
        out, g, dg = growth.get("Outperformance"), growth.get("Growth"), growth.get("Domain growth")
        txt = (t("Linked pages {g} vs. domain {dg} (same months, around first link).", g=pct(g, 0, sign=True), dg=pct(dg, 0, sign=True))
               if dg is not None else t("Linked pages {g}.", g=pct(g, 0, sign=True)))
        if out is not None and out >= 0.10:
            cards.append(_card(q_org, t("Ahead of the domain"), txt, GREEN)); positive += 1
        elif out is not None and out <= -0.10:
            cards.append(_card(q_org, t("Behind the domain"), txt + t(" Check other causes."), AMBER))
        else:
            cards.append(_card(q_org, t("In line with the domain"), txt, GREY))
        known += 1
    else:
        cards.append(_card(q_org, t("Revenue data pending"), t("Needs monthly organic revenue per page; it is not connected yet."), GREY))

    if search is not None:   # no revenue data at all: drop the two revenue cards, show Google growth instead
        cards, positive, known = [], 0, 0
        if search.get("clicks_then"):   # campaign evaluation headline: last month before the links vs. latest month
            search = {**search, "clicks": search["clicks_now"], "clicks_before": search["clicks_then"],
                      "month": search["now_month"], "month_before": search["base_month"]}
        if search.get("clicks_before"):
            ch = search["clicks"] / search["clicks_before"] - 1
            cards.append(_card(t("Is the site growing in Google?"), t("Growing") if ch > 0.05 else (t("Stable") if ch > -0.05 else t("Fewer clicks")),
                               t("{c} clicks in {m} vs. {c0} in {m0} ({ch}). Search Console, whole site.",
                                 c=num(search["clicks"]), m=month(search["month"], "%B %Y"), c0=num(search["clicks_before"]),
                                 m0=month(search["month_before"], "%B %Y"), ch=pct(ch, 0, sign=True)), GREEN if ch > 0.05 else GREY))
            known += 1; positive += 1 if ch > 0.05 else 0
    # 3) Rankings
    st_ = (ranking or {}).get("status", "unknown")
    q_rank = t("Are rankings getting better?")
    if search is not None and search.get("nb_top10_now") is not None:   # Search Console clients: page-1 terms, not avg. position
        a, b = search["nb_top10_then"], search["nb_top10_now"]
        good = b > a * 1.05
        cards.append(_card(q_rank, t("More terms on page 1") if good else t("Stable"),
                           t("Search terms without the brand name in Google's top 10: {a} in {m0} vs. "
                             "{least}{b} in {m1}. The average position "
                             "drops because the site now shows up for far more terms. See Campaign evaluation.",
                             a=_n(a), m0=month(search["base_month"], "%B %Y"), least=t("at least ") if search.get("capped") else "",
                             b=_n(b), m1=month(search["now_month"], "%B %Y")), GREEN if good else GREY))
        known += 1
        positive += 1 if good else 0
    elif st_ in ("improving", "stable", "mixed", "declining"):
        r = ranking
        parts = []
        if r.get("pos_start") is not None:
            parts.append(t("Avg. position {a} → {b}", a=_x1(r["pos_start"]), b=_x1(r["pos_now"])))
        if r.get("top10_start") is not None:
            parts.append(t("top-10 queries {a} → {b}", a=_n(r["top10_start"]), b=_n(r["top10_now"])))
        uses_ahrefs = False
        if r.get("top3_start") is not None:
            parts.append(t("Ahrefs top-3 keywords {a} → {b}", a=_n(r["top3_start"]), b=_n(r["top3_now"])))
            uses_ahrefs = True
        if r.get("traffic_change") is not None:
            parts.append(t("Ahrefs traffic estimate {x}", x=pct(r["traffic_change"], 0, sign=True)))
            uses_ahrefs = True
        det = "; ".join(parts) + (t(". Position and top-10 from Search Console, the rest Ahrefs estimates; see the Results tab.")
                                  if uses_ahrefs else t(". Measured by Google Search Console; see the Results tab."))
        label = {"improving": "Improving", "stable": "Stable", "mixed": "Mixed signals", "declining": "Mixed to weaker"}[st_]
        cards.append(_card(q_rank, t(label), det,
                           {"improving": GREEN, "stable": GREY, "mixed": GREY, "declining": GREY}[st_]))
        known += 1
        positive += 1 if st_ == "improving" else 0
    else:
        cards.append(_card(q_rank, t("No data yet"), t("Needs placed links in the selected market and ranking data."), GREY))

    st.markdown(f'<div class="section-title">{t("🎯 Campaign scorecard — what the signals say so far")}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="sc-wrap">{budget_card}{"".join(cards)}</div>', unsafe_allow_html=True)
    caveat = ""
    out_ = (growth or {}).get("Outperformance")
    if adv == "increase" and (vd == "slowing" or (not vd and out_ is not None and out_ <= -0.10)):
        caveat = t(' <br><b>Note:</b> the revenue-vs-budget figure counts 100% of the linked pages revenue, while those '
                   'pages are growing slower than the domain. Treat it as an <b>upper bound</b>, not as proof.')
    if known:
        summary = t('Read together: <b>{positive} of {known}</b> available signals point the right way. '
                    'This is direction, not proof — links work with a delay and rankings and revenue also depend on content, '
                    'technique and competition.', positive=positive, known=known)
        st.markdown(f'<div class="sc-sum">{summary}{caveat}{t(" <b>DEMO DATA.</b>") if demo_mode else ""}</div>', unsafe_allow_html=True)
