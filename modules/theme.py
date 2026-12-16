"""The dashboard look: the Artefact 2027 brand (navy + orange signal, Spectral + Geist).

This is the default. The earlier look stays available per browser session with ?theme=classic in the URL
(?theme=2027 switches back). It works by recolouring at
render time: every HTML block (st.markdown) and every Plotly figure passes through `recolor`, which maps the classic
palette to the 2027 palette. No module constants are changed, so two sessions with different looks never interfere.
"""
import base64
import json
import os
import re

import streamlit as st

NAVY, ORANGE, SLATE, STEEL, MIST, FOG, CLOUD, NAVY_SOFT = (
    "#0A1636", "#FF6436", "#5B6472", "#7D8EA2", "#B3BDC7", "#D5DCE6", "#E8EEF3", "#2A3654")

# classic colour -> 2027 colour (keys lower-case)
MAP = {
    "#1b2d5b": NAVY, "#002554": NAVY, "#1b2d6b": NAVY, "#202a54": NAVY, "#2a4080": NAVY, "#8b1060": NAVY, "#752e7d": NAVY,
    "#e5007d": ORANGE, "#ff0066": ORANGE, "#db1f7a": ORANGE,
    "#00b4c8": STEEL, "#8b9bb4": STEEL, "#f28c28": MIST, "#7b3fa0": SLATE,
    "#4a5875": SLATE, "#5b6b86": SLATE,
    "#c9d2e0": FOG, "#c9d2e3": FOG, "#e6eaf2": FOG, "#e8ecf2": CLOUD,
    "#eef1f6": CLOUD, "#f0f4f8": CLOUD, "#f6f8fb": "#F7F9FB",
    "27,45,91": "10,22,54", "0,20,60": "10,22,54",
    "roboto": "Geist",
}
_RX = re.compile("|".join(re.escape(k) for k in sorted(MAP, key=len, reverse=True)), re.I)


def active() -> bool:
    try:
        return st.session_state.get("_theme") != "classic"
    except Exception:
        return False


def recolor(s: str) -> str:
    return _RX.sub(lambda m: MAP[m.group(0).lower()], s)


def logo_html(dark_background: bool = False, width: int = 150) -> str:
    """The 2027 wordmark from the brand template (navy for light backgrounds, white for navy)."""
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets",
                     "artefact-2027-white.png" if dark_background else "artefact-2027-navy.png")
    try:
        with open(f, "rb") as fh:
            return (f'<img src="data:image/png;base64,{base64.b64encode(fh.read()).decode()}" alt="Artefact" '
                    f'style="width:{width}px;display:block">')
    except OSError:
        return '<span style="letter-spacing:.3em;font-weight:500">ARTEFACT</span>'


CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Geist:wght@300;400;500;600&family=Spectral:wght@400;500&display=swap');
.stApp, .stApp p, .stApp div, .stApp input, .stApp button, .stApp label, .stApp li {font-family:'Geist',sans-serif;}
.stApp {background:#F7F9FB;}
[data-testid="stSidebar"] {background:#FFFFFF; border-right:1px solid #D5DCE6;}
/* headlines in Spectral, regular weight */
.dash-header h1, .section-title, .ba-hero .h, .lg-title, .sc-a, .ba-tile .big, [data-testid="stMetricValue"],
.stApp h1, .stApp h2, .stApp h3 {font-family:'Spectral',serif !important; font-weight:400 !important; letter-spacing:0;}
/* flat navy instead of gradients; orange only as a signal */
.dash-header, .ba-hero {background:#0A1636 !important; box-shadow:none !important; border-radius:6px !important;}
.ba-tile {border-radius:4px !important; background:rgba(255,255,255,.06) !important; border:none !important;
  border-top:1px solid rgba(255,255,255,.22) !important;}
.ba-tile.main .big {color:#FF6436;}
.ba-hero .top, .ba-tile .lab, .sc-q {letter-spacing:.09em;}
.sc-card {border-radius:4px !important; box-shadow:none !important;}
.ba-chip {border-radius:4px !important;}
.artefact-pill {display:none !important;}
.client-logo {border-radius:4px !important;}
[data-baseweb="tab-highlight"] {background-color:#FF6436 !important;}
[data-baseweb="tab"][aria-selected="true"] p {color:#0A1636 !important;}
[data-testid="stMetric"] {border-radius:4px !important; box-shadow:none !important; border-top:1px solid #B3BDC7;}
[data-testid="stExpander"] details {border-radius:4px !important;}
.stApp button[kind="primary"], .stApp button[kind="primaryFormSubmit"],
[data-testid="stForm"] button[data-testid="stBaseButton-primaryFormSubmit"] {background:#0A1636 !important; border:none !important;
  border-radius:4px !important;}
.stApp a {color:#0A1636;}
.boot-title {font-family:'Spectral',serif !important; font-weight:400 !important;}
/* login: navy with the fine dot grid and the dotted wordmark shape of the Artefact site */
.stApp:has([data-testid="stForm"] .lg-title) {background-color:#0A1636 !important;
  background-image:url("data:image/svg+xml;base64,__LAMBDA__"), radial-gradient(rgba(255,255,255,.10) 1px, transparent 1.5px) !important;
  background-repeat:no-repeat, repeat !important; background-size:min(30vw, 480px) auto, 16px 16px !important;
  background-position:right 4vw center, 0 0 !important;}
@media (max-width: 1200px) {.stApp:has([data-testid="stForm"] .lg-title) {background-image:
  radial-gradient(rgba(255,255,255,.10) 1px, transparent 1.5px) !important; background-size:16px 16px !important;
  background-repeat:repeat !important; background-position:0 0 !important;}}
.lg-foot {color:rgba(255,255,255,.7) !important;}
[data-testid="stForm"] {border-radius:6px !important; box-shadow:none !important;}
.lg-src {border-radius:4px !important;}
.t27-brand {display:flex; align-items:center; gap:.6rem; margin:0 0 .4rem;}
.t27-eyebrow {display:flex; align-items:center; gap:.45rem; font-size:.72rem; letter-spacing:.09em; text-transform:uppercase;
  color:#5B6472; font-weight:500;}
.t27-eyebrow::before {content:""; width:7px; height:7px; border-radius:50%; background:#FF6436; display:inline-block;}
</style>
"""


def _lambda_svg() -> str:
    """The dotted wordmark shape for the login background: a field of dots, masked to the letter shape. Dots grow
    towards the bottom, like on the Artefact site."""
    w, h, step = 700, 680, 20
    dots = []
    for row, y in enumerate(range(10, h, step)):
        r = 2.4 + 4.2 * (y / h)
        half_out = 60 + (y / h) * 290            # outer edge of the legs at this height
        half_in = max(0.0, (y - 190) / (h - 190)) * 215      # inner cut-out starts below the apex
        for x in range(10, w, step):
            d = abs(x - w / 2)
            if half_in <= d <= half_out:
                dots.append(f'<circle cx="{x}" cy="{y}" r="{r:.1f}"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"><g fill="#FFFFFF" opacity=".92">'
            + "".join(dots) + "</g></svg>")


CSS = CSS.replace("__LAMBDA__", base64.b64encode(_lambda_svg().encode()).decode())


def install() -> None:
    """Wrap st.markdown / st.plotly_chart once. The wrappers act for every session except those on ?theme=classic."""
    if getattr(st, "_lb_theme_installed", False):
        return
    from streamlit.delta_generator import DeltaGenerator
    import plotly.graph_objects as go

    def _is_on():
        try:
            return st.session_state.get("_theme") != "classic"
        except Exception:
            return False

    def wrap_md(orig):
        def markdown(*a, **k):
            try:
                if _is_on():
                    idx = 1 if (a and isinstance(a[0], DeltaGenerator)) else 0
                    if len(a) > idx and isinstance(a[idx], str):
                        a = a[:idx] + (recolor(a[idx]),) + a[idx + 1:]
                    elif isinstance(k.get("body"), str):
                        k["body"] = recolor(k["body"])
            except Exception:
                pass
            return orig(*a, **k)
        return markdown

    def wrap_plot(orig):
        def plotly_chart(*a, **k):
            try:
                if _is_on():
                    idx = 1 if (a and isinstance(a[0], DeltaGenerator)) else 0
                    if len(a) > idx and hasattr(a[idx], "to_json"):
                        a = a[:idx] + (go.Figure(json.loads(recolor(a[idx].to_json()))),) + a[idx + 1:]
            except Exception:
                pass
            return orig(*a, **k)
        return plotly_chart

    DeltaGenerator.markdown = wrap_md(DeltaGenerator.markdown)
    DeltaGenerator.plotly_chart = wrap_plot(DeltaGenerator.plotly_chart)
    st.markdown = wrap_md(st.markdown)
    st.plotly_chart = wrap_plot(st.plotly_chart)
    st._lb_theme_installed = True
