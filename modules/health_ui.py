"""UI for the free health checks: other reasons a page may not be moving (technical) and whether links still stand."""
import pandas as pd
import streamlit as st

from modules import health_check as hc
from modules.i18n import t, cols, keys, is_nl


@st.cache_data(ttl=3600, show_spinner=False)
def _landing(urls: tuple) -> list:
    return hc.run_landing_checks(list(urls))


@st.cache_data(ttl=3600, show_spinner=False)
def _links(pairs: tuple) -> list:
    return hc.run_link_checks(list(pairs))


def _tr_issues(v):
    """Display text for health_check 'Issues' (the stored value stays English: the code compares it with 'OK')."""
    if not is_nl() or not isinstance(v, str):
        return v
    out = []
    for p in v.split(", "):
        if p.startswith("slow (") and p.endswith("s)"):
            out.append(t("slow ({s}s)", s=p[6:-2].replace(".", ",")))
        elif p.startswith("HTTP ") and p != "HTTP error":
            out.append(p)
        else:
            out.append(t(p))
    return ", ".join(out)


def _tr_result(v):
    """Display text for health_check 'Result' (the stored value stays English: the code compares it with 'OK')."""
    if not is_nl() or not isinstance(v, str):
        return v
    if v.startswith("article HTTP "):
        code = v[len("article HTTP "):]
        return t("article HTTP error") if code == "error" else t("article HTTP {code}", code=code)
    if v.startswith("present (") and v.endswith(")"):
        return t("present ({rel})", rel=v[9:-1])
    return t(v)


def _show(df: pd.DataFrame, column: str, fn) -> pd.DataFrame:
    """Display copy with one status column and the column names translated."""
    if not is_nl():
        return df
    out = df.copy()
    out[column] = out[column].map(fn)
    return cols(out)


def render_health_section(raw_links: dict, flags: dict, demo_mode: bool) -> None:
    st.markdown(f'<div class="section-title">{t("🩺 Health check: are the links and pages doing their job?")}</div>',
                unsafe_allow_html=True)
    st.caption(t("Free checks that rule out technical reasons when a page does not move: is the landing page reachable and "
                 "indexable, and is each placed link still live and followed? Runs only when you press the button."))
    frames = [d for d in raw_links.values() if d is not None and not d.empty and "Live Link" in d.columns]
    if not frames:
        st.info(t("No placements to check."))
        return
    links = pd.concat(frames, ignore_index=True).dropna(subset=["Live Link"])
    pl = links[links.get("Link to", pd.Series(dtype=str)).astype(str).str.startswith("http")]
    pairs = tuple(sorted({(str(a), str(b)) for a, b in zip(pl["Live Link"], pl["Link to"])}))
    pages = tuple(sorted({b for _, b in pairs}))
    if not pairs:
        st.info(t("No placements with a target URL yet."))
        return
    if not st.button(t("▶ Run health check ({pages} landing pages + {links} links)", pages=len(pages), links=len(pairs)), key="run_health"):
        st.session_state.setdefault("health_done", False)
        if not st.session_state.get("health_done"):
            return
    st.session_state["health_done"] = True
    with st.spinner(t("Checking pages and links…")):
        lp = pd.DataFrame(hc.demo_landing(list(pages)) if demo_mode else _landing(pages))
        lk = pd.DataFrame(hc.demo_links(list(pairs)) if demo_mode else _links(pairs))

    lp_bad, lk_bad = lp[lp["Issues"] != "OK"], lk[lk["Result"] != "OK"]
    lost = lk[(~lk["Link present"])]
    c1, c2, c3, c4 = st.columns(4)
    c1.metric(t("Landing pages OK"), f"{len(lp) - len(lp_bad)} / {len(lp)}")
    c2.metric(t("Landing pages with an issue"), len(lp_bad))
    c3.metric(t("Links OK"), f"{len(lk) - len(lk_bad)} / {len(lk)}")
    c4.metric(t("Links missing / dead"), len(lost), help=t("Article is gone (HTTP error) or our link is no longer in it."))

    if len(lp_bad):
        with st.expander(t("⚠️ Landing pages with issues ({n})", n=len(lp_bad)), expanded=True):
            st.dataframe(_show(lp_bad[["Landing Page", "Status", "Issues", "Seconds"]], "Issues", _tr_issues),
                         width="stretch", hide_index=True)
    if len(lk_bad):
        with st.expander(t("⚠️ Links to follow up ({n})", n=len(lk_bad)), expanded=True):
            st.dataframe(_show(lk_bad[["Live Link", "Link to", "Result"]], "Result", _tr_result), width="stretch", hide_index=True,
                         column_config=keys({"Live Link": st.column_config.LinkColumn(t("Live Link"), max_chars=60)}))
    if not len(lp_bad) and not len(lk_bad):
        st.success(t("Everything checked looks fine technically."))
    st.caption(t("Indicative: some sites block automated requests (shown as errors), and a canonical or redirect is not always "
                 "a problem. Use this as a to-do list for follow-up with the publisher or the site team.")
               + (t(" **DEMO DATA.**") if demo_mode else ""))
