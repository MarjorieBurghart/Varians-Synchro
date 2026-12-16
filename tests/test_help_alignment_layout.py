"""L'aide décrit la fenêtre de synchronisation telle qu'elle est (V0.8.6.3,
étape 1), dans les sept langues : barre unique, menu Affichage de chaque
témoin, panneau de vérification à droite (élargi ou masqué), mode
concentration (F11, Échap), vue textuelle par un bouton, entrées courtes
de la liste des groupes, et ⇧⌘F dans la note sur le Mac."""
from __future__ import annotations

import re
from pathlib import Path

import pytest

HELP = Path(__file__).resolve().parents[1] / 'help'
LANGUAGES = ['fr', 'en', 'de', 'it', 'cs', 'ru', 'ja']


def _paragraph(text, ident):
    match = re.search(rf'<(p|h3)[^>]*id="{ident}"[^>]*>(.*?)</p>', text, re.S)
    assert match, ident
    return match.group(2)


@pytest.mark.parametrize('language', LANGUAGES)
def test_the_window_layout_is_described(language):
    text = (HELP / f'{language}.html').read_text(encoding='utf-8')
    place = _paragraph(text, 'synchronisation-place')
    for key in ('viewer.display_menu', 'viewer.fit_page', 'alignment.view.review', 'alignment.view.focus',
                'alignment.focus.exit'):
        assert f'data-tr="{key}"' in place, (language, key)
    assert '<kbd>F11</kbd>' in place


@pytest.mark.parametrize('language', LANGUAGES)
def test_the_text_view_is_a_button_and_no_longer_a_tab(language):
    text = (HELP / f'{language}.html').read_text(encoding='utf-8')
    assert 'data-tr="alignment.tab.text"' not in text
    assert 'data-tr="alignment.view.text"' in text


@pytest.mark.parametrize('language', LANGUAGES)
def test_the_group_list_names_lines_in_a_row_as_a_range(language):
    text = (HELP / f'{language}.html').read_text(encoding='utf-8')
    start = text.index('id="revision"')
    end = text.index('id="absences"')
    assert '<code>2v:45–47</code>' in text[start:end]


@pytest.mark.parametrize('language', LANGUAGES)
def test_the_legend_and_the_display_menu_are_explained(language):
    text = (HELP / f'{language}.html').read_text(encoding='utf-8')
    start = text.index('<h3>', text.index('id="synchronisation-place"'))
    end = text.index('id="revision"')
    section = text[start:end]
    assert section.count('data-tr="viewer.display_menu"') >= 1
    assert 'data-tr="viewer.clear_selection"' in section


@pytest.mark.parametrize('language', LANGUAGES)
def test_the_shortcut_table_and_the_mac_note_name_focus_mode(language):
    text = (HELP / f'{language}.html').read_text(encoding='utf-8')
    table = text[text.index('id="raccourcis"'):text.index('id="raccourcis-mac"')]
    assert re.search(r'<tr><td><kbd>F11</kbd></td>', table)
    assert '⇧⌘F' in _paragraph(text, 'raccourcis-mac')
    # Sous macOS, l'aide écrit F11 « ⇧⌘F » : la note du Mac ne cite pas F11.
    assert 'F11' not in _paragraph(text, 'raccourcis-mac')


@pytest.mark.parametrize('language', LANGUAGES)
def test_the_reading_strip_is_described_after_the_window_layout(language):
    """Étape 2 : un paragraphe sur la bande de lecture, juste après celui
    de la disposition de la fenêtre."""
    text = (HELP / f'{language}.html').read_text(encoding='utf-8')
    strip = _paragraph(text, 'bande-lecture')
    assert 'data-tr="alignment.view.strip"' in strip
    assert text.index('id="synchronisation-place"') < text.index('id="bande-lecture"') < text.index('<h3>', text.index('id="synchronisation-place"'))


@pytest.mark.parametrize('language', LANGUAGES)
def test_the_stacked_layout_is_described_after_the_reading_strip(language):
    """Proposition 4 : un paragraphe sur l'option « Superposés », après
    celui de la bande de lecture."""
    text = (HELP / f'{language}.html').read_text(encoding='utf-8')
    stacked = _paragraph(text, 'superposes')
    assert 'data-tr="alignment.view.stacked"' in stacked and 'data-tr="alignment.view.strip"' in stacked
    assert text.index('id="bande-lecture"') < text.index('id="superposes"') < text.index('<h3>', text.index('id="synchronisation-place"'))
