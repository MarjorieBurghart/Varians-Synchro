"""Le témoin pivot s'appelle « pivot » dans les sept langues (V0.8.6.3).

Le témoin qui sert à synchroniser les autres est le témoin pivot : un choix
technique, sans connotation. « Manuscrit de base » (témoin de base, base
witness, Leithandschrift, základní rukopis, 底本…) a en philologie un sens
précis, celui du manuscrit dont l'édition suit le texte : il ne doit jamais
désigner le pivot (comme dans Varians).

- Chaque texte dont le français parle du pivot emploie, dans chaque langue,
  le terme qui le traduit (pivot, Pivot, pivotní, опорный, ピボット).
- Aucun texte ne parle de manuscrit, de témoin ou de lignes « de base »,
  sauf celui qui dit justement que le pivot n'est pas le manuscrit de base
  de l'édition (``NAMES_THE_BASE_MANUSCRIPT``)."""
from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
LANGUAGES = ("fr", "en", "de", "it", "cs", "ru", "ja")
PIVOT = {"fr": r"(?i)pivot", "en": r"(?i)pivot", "de": r"(?i)pivot", "it": r"(?i)pivot",
         "cs": r"(?i)pivot", "ru": r"(?i)опорн", "ja": r"ピボット"}
BASE = {"fr": r"(?i)(témoin|manuscrit|texte|ligne)s?\s+de\s+base|\bde\s+la\s+base\b",
        "en": r"(?i)\bbase[- ](witness|manuscript|text|line)",
        "de": r"(?i)leithandschrift|grundhandschrift|basis(text|zeuge|handschrift|zeile)",
        "it": r"(?i)(testimone|manoscritto|testo|riga|righe|quello)\s+(di\s+)?base",
        "cs": r"(?i)základní\w*\s+(rukopis|svěd|text|řád)",
        "ru": r"(?i)базов\w*\s+(свидет|рукоп|спис|строк|текст)|основн\w*\s+(свидет|рукоп|спис)",
        "ja": r"底本"}
# Textes qui nomment le manuscrit de base pour dire que le pivot ne l'est pas.
NAMES_THE_BASE_MANUSCRIPT: set[str] = set()


def _catalog(language):
    root = ET.parse(ROOT / "i18n" / f"{language}.xml").getroot()
    return {string.get("key"): string.text or "" for string in root.findall("string")}


@pytest.mark.parametrize("language", LANGUAGES[1:])
def test_every_pivot_text_says_pivot(language):
    french, catalog = _catalog("fr"), _catalog(language)
    missing = [key for key, text in french.items()
               if re.search(PIVOT["fr"], text) and not re.search(PIVOT[language], catalog.get(key, ""))]
    assert not missing, missing


@pytest.mark.parametrize("language", LANGUAGES)
def test_nothing_is_called_a_base_manuscript(language):
    found = [key for key, text in _catalog(language).items()
             if re.search(BASE[language], text) and key not in NAMES_THE_BASE_MANUSCRIPT]
    assert not found, found


# « Témoin de référence » désignait aussi le pivot (export, synchronisation) :
# un seul nom, pivot, dans l'interface et dans l'aide (V0.8.6.3).
REFERENCE_WITNESS = {"fr": r"(?i)témoins?\s+de\s+référence", "en": r"(?i)reference[- ]witness",
                     "de": r"(?i)referenz(text)?zeug", "it": r"(?i)testimon[ei]\s+di\s+riferimento",
                     "cs": r"(?i)referenční\w*\s+svěd", "ru": r"(?i)свидетел\w*\s+отсчёта",
                     "ja": r"参照伝本"}


@pytest.mark.parametrize("language", LANGUAGES)
def test_the_pivot_is_never_called_a_reference_witness(language):
    texts = [key for key, text in _catalog(language).items() if re.search(REFERENCE_WITNESS[language], text)]
    help_page = (ROOT / "help" / f"{language}.html").read_text(encoding="utf-8")
    passages = [m.group(0) for m in re.finditer(REFERENCE_WITNESS[language], re.sub(r"<[^>]+>", "", help_page))]
    assert not texts and not passages, (texts, passages)
