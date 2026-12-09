"""Raccourcis clavier selon le système (V0.8.6.3), comme dans Varians.

Sur macOS, Qt fait de « Ctrl » la touche ⌘ (Commande) : « Ctrl+S » y est
⌘S, et c'est bien. Mais les touches F1 à F12 demandent la touche fn sur la
plupart des Mac (certains portables n'en ont pas), et ⌥ + lettre y tape un
caractère (⌥V : « √ »). ``shortcuts.sequences`` donne donc, sous macOS,
l'équivalent habituel d'abord (⌘? pour l'aide, ⌘G dans la recherche de
l'aide, ⌘↓ ⌘↑ pour parcourir les groupes à vérifier, ⌥⌘V pour valider et
passer au suivant), la touche d'avant ensuite ; ailleurs, rien ne change.

``shortcuts.display`` écrit les raccourcis d'un texte de l'interface ou de
l'aide pour le système : sous macOS, avec les symboles ⌃ ⌥ ⇧ ⌘ dans l'ordre
d'Apple et les équivalents Mac, quelle que soit la langue (« Maj+F8 »,
« Strg+Eingabe », « Ctrl+Invio »…) ; ailleurs, tel quel."""
from __future__ import annotations

import ast
from pathlib import Path

import pytest

from varians_synchro import shortcuts
from varians_synchro.shortcuts import ACTIONS, display, display_html, sequences

ROOT = Path(__file__).resolve().parents[1]


def test_nothing_changes_outside_macos():
    for action, (default, _mac) in ACTIONS.items():
        assert sequences(action, 'win32') == default == sequences(action, 'linux'), action
    assert display('Suivant (F8), Ctrl+Maj+A, Alt+V', 'linux') == 'Suivant (F8), Ctrl+Maj+A, Alt+V'


@pytest.mark.parametrize('action, default, mac', [
    ('help', ('F1',), ('Ctrl+?', 'F1')),
    ('find_next', ('F3',), ('Ctrl+G', 'F3')),
    ('find_previous', ('Shift+F3',), ('Ctrl+Shift+G', 'Shift+F3')),
    ('review_next', ('F8',), ('Ctrl+Down', 'F8')),
    ('review_previous', ('Shift+F8',), ('Ctrl+Up', 'Shift+F8')),
    ('validate_next', ('Alt+V',), ('Ctrl+Alt+V', 'Alt+V')),
])
def test_macos_gets_the_usual_mac_keys_first(action, default, mac):
    assert sequences(action, 'linux') == default
    assert sequences(action, 'darwin') == mac


def test_no_two_actions_share_a_mac_shortcut():
    seen = {}
    for action in ACTIONS:
        for sequence in sequences(action, 'darwin'):
            assert sequence not in seen, (sequence, action, seen.get(sequence))
            seen[sequence] = action


@pytest.mark.parametrize('text, mac', [
    ('Ctrl+S', '⌘S'), ('Ctrl+A', '⌘A'), ('Strg+O', '⌘O'),
    ('Ctrl+Maj+A', '⇧⌘A'), ('Ctrl+Shift+A', '⇧⌘A'), ('Strg+Umschalt+A', '⇧⌘A'), ('Ctrl+Maiusc+A', '⇧⌘A'),
    ('Ctrl+Maj+R', '⇧⌘R'),
    ('F1', '⌘?'), ('F3', '⌘G'), ('Maj+F3', '⇧⌘G'), ('Umschalt+F3', '⇧⌘G'), ('Maiusc+F3', '⇧⌘G'),
    ('F8', '⌘↓'), ('Maj+F8', '⌘↑'), ('Shift+F8', '⌘↑'), ('Umschalt+F8', '⌘↑'),
    ('Alt+V', '⌥⌘V'),
    ('Ctrl+Entrée', '⌘↩'), ('Ctrl+Enter', '⌘↩'), ('Strg+Eingabe', '⌘↩'), ('Ctrl+Invio', '⌘↩'),
    ('Ctrl+clic', '⌘ clic'), ('Ctrl+click', '⌘ click'),
])
def test_each_spelling_becomes_its_mac_form(text, mac):
    assert display(text, 'darwin') == mac


def test_a_sentence_keeps_its_words():
    text = 'Occurrence suivante (F3) ; Confirmer l’absence des lignes sélectionnées (Ctrl+Maj+A)'
    assert display(text, 'darwin') == 'Occurrence suivante (⌘G) ; Confirmer l’absence des lignes sélectionnées (⇧⌘A)'
    assert display('（Ctrl+Enter）。', 'darwin') == '（⌘↩）。'
    for plain in ('f. 12r', 'F80', 'XF3', 'Ctrl', 'Entrée', 'U+FFFF', '{path}', 'Ctrl+Entrées'):
        assert display(plain, 'darwin') == plain


def test_html_tags_and_attributes_are_left_alone():
    html = '<p title="F8"><kbd>F3</kbd> et <a href="#F1">Ctrl+S</a></p>'
    assert display_html(html, 'darwin') == '<p title="F8"><kbd>⌘G</kbd> et <a href="#F1">⌘S</a></p>'
    assert display_html(html, 'linux') == html


def test_a_modifier_alone_in_a_key_tag_takes_its_mac_symbol():
    """L'aide écrit « <kbd>Ctrl</kbd>+clic » : sous macOS, Qt fait de Ctrl
    la touche ⌘ pour les clics aussi."""
    html = '<li><kbd>Ctrl</kbd>+clic ; <kbd>Maj</kbd>+clic (<kbd>Ctrl</kbd>, <kbd>Maj</kbd>)</li>'
    assert display_html(html, 'darwin') == ('<li><kbd>⌘</kbd>+clic ; <kbd>⇧</kbd>+clic '
                                            '(<kbd>⌘</kbd>, <kbd>⇧</kbd>)</li>')
    for name, symbol in (('Strg', '⌘'), ('Umschalt', '⇧'), ('Maiusc', '⇧'), ('Shift', '⇧'), ('Alt', '⌥')):
        assert display_html(f'<kbd>{name}</kbd>', 'darwin') == f'<kbd>{symbol}</kbd>'
    assert display_html('<b>Ctrl</b> la touche Ctrl', 'darwin') == '<b>Ctrl</b> la touche Ctrl'
    assert display_html(html, 'linux') == html


def test_the_platform_can_be_set_for_the_tests(monkeypatch):
    monkeypatch.setattr(shortcuts, 'PLATFORM', 'darwin')
    assert sequences('review_next') == ('Ctrl+Down', 'F8') and display('F8') == '⌘↓'
    monkeypatch.setattr(shortcuts, 'PLATFORM', 'linux')
    assert sequences('review_next') == ('F8',) and display('F8') == 'F8'


def test_the_module_does_not_need_qt():
    tree = ast.parse((ROOT / 'varians_synchro' / 'shortcuts.py').read_text(encoding='utf-8'))
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            names = [node.module or ''] if isinstance(node, ast.ImportFrom) else [a.name for a in node.names]
            assert not any(name.startswith('PySide6') for name in names)
