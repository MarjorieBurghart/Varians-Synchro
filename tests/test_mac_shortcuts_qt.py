"""Raccourcis de macOS dans les vraies fenêtres (V0.8.6.3), comme dans Varians.

``shortcuts.PLATFORM`` est mis à « darwin » avant d'ouvrir une fenêtre :
ses raccourcis reçoivent alors les séquences de macOS (``shortcuts.sequences``
: l'équivalent d'abord, la touche d'avant ensuite), et les textes de
l'interface et de l'aide écrivent leurs raccourcis à la manière du Mac
(⌘?, ⌘↓, ⇧⌘A…). Les séquences sont au format portable de Qt, le même sur
tous les systèmes : « Ctrl » y est la touche ⌘ sous macOS. Ailleurs (les
autres tests, sous Linux, Windows et macOS : ``conftest.py`` met « linux »),
rien ne change. Aucun raccourci n'est pris deux fois dans une fenêtre, ni
gardé par macOS pour lui."""
from __future__ import annotations

import pytest
pytest.importorskip('PySide6')
from PySide6.QtCore import QCoreApplication, QEvent, Qt
from PySide6.QtGui import QAction, QKeySequence, QShortcut
from PySide6.QtWidgets import QApplication

from varians_synchro import shortcuts, ui_help
from varians_synchro.core import new_project
from varians_synchro.i18n import set_language, tr
from test_stale_links import setting  # noqa: F401  (fixture)

# Raccourcis que macOS garde pour lui, au format portable de Qt (« Ctrl » = ⌘,
# « Meta » = ⌃, « Alt » = ⌥) : Spotlight et sa fenêtre, visualiseur de
# caractères, masquer, masquer les autres, placer dans le Dock, passer d'une
# app ou d'une fenêtre à l'autre, captures d'écran, verrouiller, forcer à
# quitter, masquer le Dock ; ⌥← ⌥→ (mot par mot) ; ⌃ + flèches (Mission
# Control, bureaux).
MAC_RESERVED = {'Ctrl+Space', 'Ctrl+Alt+Space', 'Ctrl+Meta+Space', 'Ctrl+H', 'Ctrl+Alt+H', 'Ctrl+M',
                'Ctrl+Tab', 'Ctrl+`', 'Ctrl+Shift+3', 'Ctrl+Shift+4', 'Ctrl+Shift+5', 'Ctrl+Meta+Q',
                'Ctrl+Alt+Esc', 'Ctrl+Alt+D', 'Alt+Left', 'Alt+Right',
                'Meta+Left', 'Meta+Right', 'Meta+Up', 'Meta+Down'}


@pytest.fixture(scope='module')
def app():
    return QApplication.instance() or QApplication([])


@pytest.fixture
def mac(monkeypatch):
    monkeypatch.setattr(shortcuts, 'PLATFORM', 'darwin')
    yield
    set_language('fr')


def _text(sequence):
    return sequence.toString(QKeySequence.SequenceFormat.PortableText)


def _keys(shortcut):
    return tuple(_text(sequence) for sequence in shortcut.keys())


def _expected(action):
    return tuple(_text(QKeySequence(s)) for s in shortcuts.sequences(action))


def _dispose(widget):
    QCoreApplication.processEvents()
    widget.close()
    widget.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)


def _all_shortcuts(window):
    """(séquence, périmètre, nom) de chaque raccourci : un raccourci attaché
    à un widget (contexte Widget ou WidgetWithChildren) ne vaut que pour lui."""
    local = (Qt.ShortcutContext.WidgetShortcut, Qt.ShortcutContext.WidgetWithChildrenShortcut)
    found = []
    for shortcut in window.findChildren(QShortcut):
        scope = id(shortcut.parent()) if shortcut.context() in local else 'window'
        found += [(_text(sequence), scope, shortcut.objectName()) for sequence in shortcut.keys()]
    for action in window.findChildren(QAction):
        scope = id(action.parent()) if action.shortcutContext() in local else 'window'
        found += [(_text(sequence), scope, action.text()) for sequence in action.shortcuts()]
    return found


def _no_conflict(window):
    found = _all_shortcuts(window)
    seen = {}
    for sequence, scope, name in found:
        assert (sequence, scope) not in seen, f'{sequence} : {seen[(sequence, scope)]} et {name}'
        seen[(sequence, scope)] = name
    assert not {sequence for sequence, _, _ in found} & MAC_RESERVED


def _with_keys(window, keys):
    return [s for s in window.findChildren(QShortcut) if _keys(s) == keys]


def test_the_synchronisation_window_takes_the_mac_keys(app, mac, setting):
    from varians_synchro.ui_pair import PairDialog
    pair = PairDialog(setting[0], setting[3])
    try:
        assert _keys(pair.review_shortcut_F8) == _expected('review_next') == ('Ctrl+Down', 'F8')
        assert _keys(pair.review_shortcut_Shift_F8) == _expected('review_previous') == ('Ctrl+Up', 'Shift+F8')
        assert _keys(pair.review_shortcut_Alt_V) == _expected('validate_next') == ('Ctrl+Alt+V', 'Alt+V')
        assert len(_with_keys(pair, ('Ctrl+?', 'F1'))) == 1
        _no_conflict(pair)
    finally:
        _dispose(pair)


def test_the_main_window_and_the_dialogs_open_the_help_with_the_mac_key(app, mac):
    from varians_synchro.ui_main_window import GuidedWindow
    from varians_synchro.ui_resources import WitnessResourceDialog
    window = GuidedWindow()
    dialog = WitnessResourceDialog(new_project('Essai'))
    try:
        for widget in (window, dialog):
            assert len(_with_keys(widget, ('Ctrl+?', 'F1'))) == 1, widget
            _no_conflict(widget)
    finally:
        window._suppress_close_confirmation = True
        _dispose(dialog)
        _dispose(window)


def test_the_help_window_searches_with_the_mac_keys_and_names_them(app, mac):
    dialog = ui_help.HelpDialog()
    try:
        assert len(_with_keys(dialog, _expected('find_next'))) == 1
        assert len(_with_keys(dialog, _expected('find_previous'))) == 1
        _no_conflict(dialog)
        text = dialog.browser.toPlainText()
        assert '⌘↓' in text and '⇧⌘A' in text and '⌘↩' in text and '⌥⌘V' in text
        assert 'F8' not in text and 'Ctrl+' not in text
    finally:
        _dispose(dialog)


def test_the_texts_name_the_mac_keys(app, mac):
    assert tr('help.search.next.tip').endswith('(⌘G)')
    assert tr('help.search.prev.tip').endswith('(⇧⌘G)')
    assert '(⇧⌘A)' in tr('exception.action.confirm')
    assert '(⌘↩)' in tr('alignment.action.link_lines.tip')


def test_nothing_changes_elsewhere(app, setting):
    from varians_synchro.ui_pair import PairDialog
    pair = PairDialog(setting[0], setting[3])
    try:
        assert _keys(pair.review_shortcut_F8) == ('F8',)
        assert _keys(pair.review_shortcut_Alt_V) == ('Alt+V',)
        assert len(_with_keys(pair, ('F1',))) == 1
    finally:
        _dispose(pair)
    assert tr('help.search.next.tip').endswith('(F3)')
