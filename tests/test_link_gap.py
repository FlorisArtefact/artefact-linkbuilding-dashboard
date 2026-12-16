"""Links needed per page, keywords per page and the stored-result/snapshot layer. No real API calls."""
import os
import sys

import pandas as pd
import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from modules import ahrefs_client, ahrefs_guard as guard, keyword_model as kw, link_gap as lg  # noqa: E402


def _serp(own_rd=4, own_pos=7):
    rows = [{"url": None, "position": 1, "type": ["ai_overview"], "refdomains": None},
            {"url": "https://www.big.com/straps", "position": 2, "type": ["organic"], "domain_rating": 80, "url_rating": 30, "refdomains": 40},
            {"url": "https://shop-b.nl/bandjes", "position": 3, "type": ["organic"], "domain_rating": 45, "url_rating": 18, "refdomains": 12},
            {"url": "https://shop-c.nl/x", "position": 4, "type": ["organic", "sitelink"], "domain_rating": 50, "url_rating": 20, "refdomains": 9},
            {"url": "https://ads.example/x", "position": 5, "type": ["paid_top"], "refdomains": 999},
            {"url": "https://shop-d.nl/y", "position": 6, "type": ["organic"], "domain_rating": 30, "url_rating": 10, "refdomains": 3}]
    rows.append({"url": "https://www.ours.nl/collections/a", "position": own_pos, "type": ["organic"], "domain_rating": 35,
                 "url_rating": 12, "refdomains": own_rd})
    return rows


def test_organic_skips_features_and_ads_and_reranks():
    o = lg.organic(_serp())
    assert list(o["Rank"]) == [1, 2, 3, 4, 5]
    assert "ads.example" not in set(o["Domain"]) and o["Domain"].iloc[0] == "big.com"


def test_estimate_gap_to_top3_uses_median_and_weakest():
    e = lg.estimate(_serp(own_rd=4), "https://ours.nl/collections/a", own_refdomains=4, own_dr=35, position=7.2)
    assert e["ok"] and e["target"] == 3
    assert e["median"] == 12 and e["lowest"] == 9            # competitors in the top 3: 40, 12, 9
    assert e["needed"] == 8 and e["needed_low"] == 5
    assert e["status"] == "Link gap" and "stronger overall" in e["note"]      # median DR 50 vs 35


def test_estimate_no_gap_says_links_are_not_the_problem():
    e = lg.estimate(_serp(), "ours.nl", own_refdomains=25, own_dr=50, position=7)
    assert e["needed"] == 0 and e["status"] == "Links are not the gap"
    e = lg.estimate(_serp(), "ours.nl", own_refdomains=25, own_dr=30, position=7)       # same links, weaker domain
    assert e["needed"] == 0 and e["status"] == "Domain strength is the gap"


def test_page_already_in_target_group_needs_no_links():
    e = lg.estimate(_serp(own_pos=1), "ours.nl", own_refdomains=1, own_dr=35, position=2.3)
    assert e["ok"] and e["needed"] == 0 and e["status"] == "Already in the top 3"


def test_estimate_page_two_targets_page_one_and_handles_missing_data():
    e = lg.estimate(_serp(), "ours.nl", own_refdomains=1, own_dr=35, position=14)
    assert e["target"] == 5                                  # only 5 organic results known -> that group
    assert lg.estimate([], "ours.nl", 3, 30, 8)["ok"] is False
    assert lg.estimate(_serp(), "other.nl", None, None, 8)["ok"] is False      # own page not in SERP, no own numbers


def test_table_and_country():
    cand = pd.DataFrame([{"Market": "NL", "Page": "https://ours.nl/collections/a", "Keyword": "Bandjes", "Country": "nl",
                          "Position": 7.0, "Links": 2}])
    t, detail = lg.table(cand, {("bandjes", "nl"): _serp()}, {"https://ours.nl/collections/a": {"refdomains": 4, "dr": 35, "ur": 12}}, 600)
    assert t.loc[0, "Extra links needed (est.)"] == "5-8" and t.loc[0, "Est. budget"] == 4800
    assert detail["https://ours.nl/collections/a"]["own_ur"] == 12
    assert lg.country_for("EN") == "gb" and lg.country_for("EN", {"EN": "us"}) == "us" and lg.country_for("NL") == "nl"


def test_keywords_per_page():
    pq = pd.DataFrame([
        {"Page": "https://www.ours.nl/collections/a/", "Query": "bandjes", "Clicks": 10, "Impressions": 1000, "Position": 8.0},
        {"Page": "https://ours.nl/collections/a", "Query": "bandjes", "Clicks": 10, "Impressions": 1000, "Position": 6.0},
        {"Page": "https://ours.nl/collections/a", "Query": "horloge bandje", "Clicks": 1, "Impressions": 300, "Position": 14.0},
        {"Page": "https://ours.nl/collections/a", "Query": "top term", "Clicks": 50, "Impressions": 200, "Position": 2.0},
        {"Page": "https://ours.nl/collections/a", "Query": "ruis", "Clicks": 0, "Impressions": 3, "Position": 40.0}])
    t = kw.page_keywords(pq, "https://ours.nl/collections/a")
    assert list(t["Keyword"]) == ["bandjes", "horloge bandje", "top term"]
    assert t.loc[0, "Position"] == 7.0 and t.loc[0, "Impressions"] == 2000          # merged, impression-weighted
    assert list(t["Opportunity"]) == [kw.LABELS["push"], kw.LABELS["page2"], kw.LABELS["top3"]]
    assert list(t["Is opportunity"]) == [True, True, False]
    s = kw.summary(pq).iloc[0]
    assert (s["Top keyword"], s["Keywords"], s["Top 10 keywords"], s["Opportunity keywords"]) == ("bandjes", 3, 2, 2)
    assert kw.main_keywords(pq)["ours.nl/collections/a"]["keyword"] == "bandjes"
    assert kw.page_keywords(pd.DataFrame(), "x").empty and kw.main_keywords(None) == {}


class _Resp:
    def __init__(self, body, units=None):
        self.status_code, self._b = 200, body
        self.headers = {"x-api-units-cost-total": str(units)} if units else {}

    def json(self):
        return self._b


@pytest.fixture
def api(tmp_path, monkeypatch):
    monkeypatch.setattr(guard, "CACHE_DIR", tmp_path)
    monkeypatch.setattr(guard, "_SNAPSHOT", {})
    monkeypatch.setattr(guard, "_LOADED", set())
    monkeypatch.setenv("AHREFS_ENABLED", "1")
    calls = []

    def get(url, **k):
        calls.append(("GET", url, k.get("params")))
        return _Resp({"positions": _serp()}, units=110)

    def post(url, **k):
        calls.append(("POST", url, k.get("json")))
        return _Resp({"targets": [{"url": t["url"], "url_rating": 12, "refdomains": 4, "domain_rating": 35} for t in k["json"]["targets"]]})

    monkeypatch.setattr(ahrefs_client.requests, "get", get)
    monkeypatch.setattr(ahrefs_client.requests, "post", post)
    return calls


def test_serp_and_batch_are_fetched_once_and_cost_is_counted(api):
    pairs = [("bandjes", "nl")]
    assert ahrefs_client.pending_serps(pairs) == 1 and ahrefs_client.pending_page_strength(["https://ours.nl/a"]) == 1
    s = ahrefs_client.get_serps("k", pairs)
    p = ahrefs_client.get_page_strength("k", ["https://ours.nl/a", "https://ours.nl/b"])
    assert len(s[("bandjes", "nl")]) == 7 and p["https://ours.nl/b"] == {"ur": 12, "refdomains": 4, "dr": 35}
    assert "_week" not in api[0][2] and "_week" not in api[1][2]          # cache-only keys are not sent to Ahrefs
    assert api[0][2]["country"] == "nl" and api[1][2]["targets"][0]["mode"] == "exact"
    ahrefs_client.get_serps("k", pairs); ahrefs_client.get_page_strength("k", ["https://ours.nl/a", "https://ours.nl/b"])
    assert len(api) == 2 and ahrefs_client.pending_serps(pairs) == 0     # second time from the store
    assert guard.status()["units_used"] == 110 + 50                       # header cost, and the 50 minimum for the batch


def test_offline_never_calls_and_survives_a_new_week_and_a_grown_page_list(api, monkeypatch):
    with pytest.raises(ahrefs_client.NotStored):
        ahrefs_client.guarded_get("k", "serp-overview/serp-overview", {"keyword": "x", "country": "nl"}, offline=True)
    assert ahrefs_client.get_serps("k", [("x", "nl")], offline=True) == {} and api == []
    ahrefs_client.get_serps("k", [("bandjes", "nl")]); ahrefs_client.get_page_strength("k", ["https://ours.nl/a"])
    ahrefs_client.get_domain_history("k", "ours.nl")
    n = len(api)
    monkeypatch.setattr(ahrefs_client, "_week_start", lambda: "2031-01-06")       # later: every dated cache key changes
    assert ahrefs_client.pending_serps([("bandjes", "nl")]) == 1                   # a refresh would cost a request ...
    assert ("bandjes", "nl") in ahrefs_client.get_serps("k", [("bandjes", "nl")], offline=True)   # ... but the last result stays
    assert "https://ours.nl/a" in ahrefs_client.get_page_strength("k", ["https://ours.nl/a", "https://ours.nl/new"], offline=True)
    ahrefs_client.get_domain_history("k", "ours.nl", offline=True)
    assert len(api) == n


def test_snapshot_round_trip_feeds_a_copy_without_cache(api, tmp_path, monkeypatch):
    guard.set_client("Client A")
    ahrefs_client.get_serps("k", [("bandjes", "nl")]); ahrefs_client.get_page_strength("k", ["https://ours.nl/a"])
    line = guard.export_snapshot()
    assert line and "\n" not in line and guard.export_snapshot("Someone else") == ""
    empty = tmp_path / "hosted"; empty.mkdir()
    monkeypatch.setattr(guard, "CACHE_DIR", empty)                 # the hosted app: no disk cache, Ahrefs on hold
    monkeypatch.setenv("AHREFS_ENABLED", "0")
    assert not guard.has_snapshot() and ahrefs_client.get_serps("stored", [("bandjes", "nl")], offline=True) == {}
    assert guard.load_snapshot(line) == 2 and guard.load_snapshot(line) == 0 and guard.load_snapshot("garbage") == 0
    n = len(api)
    assert len(ahrefs_client.get_serps("stored", [("bandjes", "nl")], offline=True)[("bandjes", "nl")]) == 7
    assert ahrefs_client.get_page_strength("stored", ["https://ours.nl/a"], offline=True)["https://ours.nl/a"]["ur"] == 12
    with pytest.raises(guard.AhrefsBlocked):                       # a live call stays impossible on the hosted app
        ahrefs_client.get_serps("stored", [("bandjes", "nl")])
    assert len(api) == n
    guard.set_client("default")
