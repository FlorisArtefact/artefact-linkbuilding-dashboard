"""Interface language. English is the source text: t("English text") returns the Dutch text when the client's
language is "nl" (client config: "ui_language": "nl"). A text without a translation stays English.

Rules for callers
- Only wrap text a user reads. Never wrap values the code compares, looks up or uses as a key (DataFrame column
  names, dict keys, status codes): keep those English and translate where they are shown (cols(), tr_values()).
- Text with numbers in it: t("{n} links went live in {month}", n=num(n), month=month(ts)). No f-string inside t().
- Numbers, percentages, money and dates go through num(), pct(), money(), month(): Dutch uses 1.234,5 and "mrt 2026".
"""
from __future__ import annotations

import importlib
import pkgutil
import threading

# One server serves several clients at once, each run in its own thread: the language is kept per thread.
# Worker threads (parallel data loading) have none set and fall back to the language set last.
_LOCAL = threading.local()
_LAST = "en"
_NL: dict | None = None
MISSING: set = set()      # English texts asked for in Dutch without a translation (read by the tests)

_MONTHS_NL = ["januari", "februari", "maart", "april", "mei", "juni", "juli", "augustus", "september", "oktober",
              "november", "december"]
_MONTHS_NL_SHORT = ["jan", "feb", "mrt", "apr", "mei", "jun", "jul", "aug", "sep", "okt", "nov", "dec"]
_DAYS_NL = ["maandag", "dinsdag", "woensdag", "donderdag", "vrijdag", "zaterdag", "zondag"]


def set_language(code: str | None) -> None:
    global _LAST
    _LOCAL.lang = _LAST = "nl" if str(code or "").strip().lower().startswith("nl") else "en"


def lang() -> str:
    return getattr(_LOCAL, "lang", _LAST)


def is_nl() -> bool:
    return lang() == "nl"


def _load_nl() -> dict:
    """All NL dicts from modules/i18n_nl/*.py merged. The same English text must not get two different translations."""
    global _NL
    if _NL is None:
        merged: dict = {}
        from modules import i18n_nl
        for m in pkgutil.iter_modules(i18n_nl.__path__):
            merged.update(getattr(importlib.import_module(f"modules.i18n_nl.{m.name}"), "NL", {}))
        _NL = merged
    return _NL


def t(text: str, **kw) -> str:
    """Translate a source text; with keyword arguments the result is filled in with str.format."""
    out = text
    if lang() == "nl" and isinstance(text, str):
        hit = _load_nl().get(text)
        if hit is None:
            MISSING.add(text)
        else:
            out = _plural_nl(hit, kw.get("n"))
    return out.format(**kw) if kw else out


_PLURALS = (("pagina('s)", "pagina", "pagina's"), ("link(s)", "link", "links"), ("maand(en)", "maand", "maanden"))


def _plural_nl(text: str, n) -> str:
    """Dutch only: with a count {n}, write 'pagina' or 'pagina's' instead of 'pagina('s)'."""
    try:
        one = int(str(n).replace(".", "")) == 1
    except (TypeError, ValueError):
        return text
    for both, single, many in _PLURALS:
        text = text.replace(both, single if one else many)
    return text


def _swap(s: str) -> str:
    return s.replace(",", "\u0000").replace(".", ",").replace("\u0000", ".") if lang() == "nl" else s


def num(x, d: int = 0, sign: bool = False) -> str:
    """1,234.5 in English, 1.234,5 in Dutch. sign=True adds a plus for positive numbers."""
    return _swap(f"{x:+,.{d}f}" if sign else f"{x:,.{d}f}")


def pct(x, d: int = 0, sign: bool = False) -> str:
    """A fraction as a percentage: 0.125 gives 12.5% (English) or 12,5% (Dutch)."""
    return _swap(f"{x:+.{d}%}" if sign else f"{x:.{d}%}")


def money(x, symbol: str = "€", d: int = 0) -> str:
    """€1,234 in English, € 1.234 in Dutch."""
    return f"{symbol} {num(x, d)}" if lang() == "nl" else f"{symbol}{num(x, d)}"


def month(ts, fmt: str = "%b %Y") -> str:
    """strftime with Dutch month and day names when the language is Dutch. Supports %b %B %a %A next to the usual codes."""
    if ts is None:
        return ""
    if lang() != "nl":
        return ts.strftime(fmt)
    f = (fmt.replace("%B", _MONTHS_NL[ts.month - 1]).replace("%b", _MONTHS_NL_SHORT[ts.month - 1])
         .replace("%A", _DAYS_NL[ts.weekday()]).replace("%a", _DAYS_NL[ts.weekday()][:2]))
    return ts.strftime(f)


def cols(df):
    """A copy of the DataFrame with translated column names, for display only."""
    if lang() != "nl" or df is None:
        return df
    return df.rename(columns={c: t(c) for c in df.columns if isinstance(c, str)})


def keys(d: dict) -> dict:
    """A dict with translated keys (for column_config and format dicts that are keyed by column name)."""
    if lang() != "nl" or not d:
        return d
    return {(t(k) if isinstance(k, str) else k): v for k, v in d.items()}


def names(seq) -> list:
    """A list of translated names (for subset=[...] and column order lists used together with cols())."""
    return [t(c) if isinstance(c, str) else c for c in seq]


def tr_values(series):
    """A Series with every text value translated (for a status or action column that is shown in a table)."""
    if lang() != "nl" or series is None:
        return series
    return series.map(lambda v: t(v) if isinstance(v, str) else v)


def plotly_separators() -> str:
    """Decimal and thousands separator for Plotly layouts: fig.update_layout(separators=plotly_separators())."""
    return ",." if lang() == "nl" else ".,"
