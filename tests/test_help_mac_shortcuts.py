"""L'aide explique les raccourcis du Mac (V0.8.6.3), dans les sept langues.

Sous macOS, l'aide est réécrite à l'ouverture (``shortcuts.display_html``) :
sa table des raccourcis y montre directement ⌘?, ⌘↓, ⌥⌘V… Une note placée
juste après la table (``raccourcis-mac``) dit pourquoi : ⌘ tient la place de
Ctrl, les touches de fonction demandent fn et ont donc un équivalent, et ⌥
plus une lettre tape un caractère. Cette note n'écrit aucun raccourci que la
réécriture changerait (pas même « F1 », qui deviendrait ⌘?) : elle se lit de
même sur tous les systèmes. Le LISEZMOI, lu avant le premier lancement, cite
aussi la touche de l'aide sur Mac."""
from __future__ import annotations

import re
from pathlib import Path

import pytest

from varians_synchro import shortcuts

ROOT = Path(__file__).resolve().parents[1]
LANGUAGES = ('fr', 'en', 'de', 'ja', 'cs', 'it', 'ru')
README_FILES = {'fr': 'LISEZMOI.txt', 'en': 'README.txt', 'de': 'LIESMICH.txt', 'it': 'LEGGIMI.txt',
                'cs': 'README-cs.txt', 'ru': 'README-ru.txt', 'ja': 'README-ja.txt'}


def _page(language):
    return (ROOT / 'help' / f'{language}.html').read_text(encoding='utf-8')


def _note(page):
    match = re.search(r'<p id="raccourcis-mac">(.*?)</p>', page, re.S)
    assert match, 'note raccourcis-mac absente'
    return match.group(1)


@pytest.mark.parametrize('language', LANGUAGES)
def test_the_note_follows_the_shortcut_table(language):
    page = _page(language)
    table_end = page.index('</table>', page.index('<h2 id="raccourcis">')) + len('</table>')
    assert page[table_end:].lstrip().startswith('<p id="raccourcis-mac">')


@pytest.mark.parametrize('language', LANGUAGES)
def test_the_note_names_the_mac_keys_and_their_equivalents(language):
    note = _note(_page(language))
    for symbol in ('⌘', '⌥', '⇧', 'fn'):
        assert symbol in note, symbol
    for equivalent in ('⌘?', '⌘G', '⇧⌘G', '⌘↓', '⌘↑', '⌥⌘V'):
        assert equivalent in note, equivalent


@pytest.mark.parametrize('language', LANGUAGES)
def test_the_note_reads_the_same_on_every_system(language):
    note = _note(_page(language))
    assert shortcuts.display_html(note, 'darwin') == note


@pytest.mark.parametrize('language', LANGUAGES)
def test_the_help_on_a_mac_shows_no_windows_shortcut(language):
    page = shortcuts.display_html(_page(language), 'darwin')
    page = page.replace(_note(page), '')          # la note nomme Ctrl, Alt, Maj pour les expliquer
    text = re.sub(r'<[^>]*>', ' ', page)
    left = re.findall(r'\b(?:Ctrl|Strg|Alt|Shift|Maj|Umschalt|Maiusc)\b|(?<![\w-])F1?\d\b', text)
    assert not left


@pytest.mark.parametrize('language', LANGUAGES)
def test_the_readme_gives_the_help_key_of_the_mac(language):
    text = (ROOT / 'packaging' / 'readme' / README_FILES[language]).read_text(encoding='utf-8')
    assert '(F1' in text and '⌘?' in text
