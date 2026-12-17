"""Dutch interface texts: one translation per English text, same placeholders, English unchanged."""
import importlib
import pkgutil
import re

import modules.i18n_nl as nl_pkg
from modules import i18n


def _dicts():
    for m in pkgutil.iter_modules(nl_pkg.__path__):
        yield m.name, importlib.import_module(f"modules.i18n_nl.{m.name}").NL


def test_no_conflicting_translations():
    seen = {}
    for name, d in _dicts():
        for k, v in d.items():
            assert seen.setdefault(k, v) == v, f"{name}: two Dutch texts for {k!r}"


def test_placeholders_match():
    ph = lambda s: sorted(set(re.findall(r"\{(\w+)", s)))
    for name, d in _dicts():
        for k, v in d.items():
            assert ph(k) == ph(v), f"{name}: placeholders differ for {k!r}"


def test_english_is_passthrough_and_dutch_formats():
    i18n.set_language("en")
    assert i18n.t("Clicks") == "Clicks" and i18n.money(1234) == "€1,234"
    i18n.set_language("nl")
    try:
        assert i18n.money(1234) == "€ 1.234" and i18n.pct(0.125, 1, sign=True) == "+12,5%"
    finally:
        i18n.set_language("en")


def test_dutch_singular_and_plural():
    i18n.set_language("nl")
    try:
        assert i18n.t("{n} page(s)", n=1) == "1 pagina"
        assert i18n.t("{n} page(s)", n=12) == "12 pagina's"
    finally:
        i18n.set_language("en")
    assert i18n.t("{n} page(s)", n=1) == "1 page(s)"
