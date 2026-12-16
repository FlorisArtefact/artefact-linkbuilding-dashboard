"""Streamlit helpers: Ahrefs status in the sidebar and the 'ask first' button pattern used for every Ahrefs fetch."""
import streamlit as st

from modules import ahrefs_guard as guard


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


def render_status(api_key: str = "") -> None:
    if _CLIENT_VIEW:
        return
    s = guard.status()
    if not s["enabled"]:
        st.warning("**Ahrefs is on hold.** No Ahrefs requests are made; only results stored earlier are shown. "
                   "Set `AHREFS_ENABLED=1` when credits are available.")
    elif s["blocked"]:
        st.warning(f"**Ahrefs paused** for {s['blocked_minutes']} min ({s['reason']}).")
    elif s["refresh_locked"]:
        st.warning(f"**Ahrefs refresh limit.** Data for this client was refreshed on {guard._d(s['refresh_last'])}. A refresh "
                   f"is possible once every {guard.min_days_between()} days, so the next one can run from "
                   f"{guard._d(s['refresh_next'])}. Stored results are shown; no credits are used.")
    else:
        if s["refresh_last"]:
            st.caption(f"Last Ahrefs refresh: {guard._d(s['refresh_last'])}. After a refresh the next one is possible "
                       f"{guard.min_days_between()} days later.")
        st.caption(f"This client, this month: **{s['units_used']:,} / {s['units_budget']:,} credits** "
                   f"(requests today: {s['calls']} / {s['cap']}). Fetched results are stored for "
                   f"{guard.CACHE_TTL_DAYS} days and cost nothing again.")
        if api_key:
            try:
                from modules.ahrefs_client import workspace_usage
                w = workspace_usage(api_key)
                if w.get("used") is not None:
                    st.caption(f"Whole Ahrefs subscription (all users): {w['used']:,} / {w['limit']:,} credits, "
                               f"resets {str(w['reset'])[:10]}.")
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
        st.info(f"{what}: not loaded. " + ("Ahrefs is on hold." if not s["enabled"] else f"Ahrefs paused ({s['reason']})."))
        return None
    if s["refresh_locked"]:
        st.info(f"{what}: not loaded. Ahrefs was refreshed on {guard._d(s['refresh_last'])}; to protect credits the next "
                f"refresh is possible from {guard._d(s['refresh_next'])} (once every {guard.min_days_between()} days).")
        return None
    need = pending * (units_each or UNITS_PER_REQUEST)
    if need > s["units_remaining"]:
        st.warning(f"{what} needs about {need:,} credits, but this client has {s['units_remaining']:,} left this month "
                   f"(budget {s['units_budget']:,}).")
        return None
    if pending > s["remaining"]:
        st.warning(f"{what} needs about {pending} Ahrefs requests, but only {s['remaining']} are left today "
                   f"(limit {s['cap']}). Narrow the selection or raise `AHREFS_DAILY_CAP`.")
        return None
    st.info(f"**{what}** is not loaded. It needs about **{pending} Ahrefs requests = ~{need:,} credits**; the result is "
            f"stored afterwards. After loading, the next refresh for this client is possible in "
            f"{guard.min_days_between()} days.")
    if st.button(f"Load from Ahrefs (~{need:,} credits)", key=key):
        try:
            with st.spinner("Fetching from Ahrefs…"):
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
                with st.spinner("Refreshing Ahrefs data…"):
                    res = fetch_live()
            except RuntimeError:
                st.info("The Ahrefs data could not be refreshed right now. The latest stored data is shown.")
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
    with st.expander("Publish Ahrefs data to the online dashboard"):
        st.caption("The online dashboard never calls Ahrefs. It shows the results stored here. Copy the block below to the "
                   "very bottom of the app's secrets on Streamlit Cloud. If there already is an `[ahrefs_snapshots]` block, "
                   f"keep that heading once and replace only the `{name} = ...` line. Size: {len(line) / 1024:.0f} KB.")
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
    st.markdown("**Ahrefs data**")
    st.caption(f"Last update: {guard._d(last)}")
    if st.button("↻ Refresh Ahrefs data", key="ahrefs_client_refresh", disabled=locked, width="stretch",
                 help=f"Fetches the newest Ahrefs numbers (Domain Rating, URL Rating, competitors per keyword). "
                      f"Possible once every {days} days, to limit the use of Ahrefs credits."):
        st.session_state["_ahrefs_refresh"] = True
    if time.time() < nxt:
        st.caption(f"A refresh is possible once every {days} days, to limit the use of Ahrefs credits. "
                   f"Next refresh possible from {guard._d(nxt)}.")
