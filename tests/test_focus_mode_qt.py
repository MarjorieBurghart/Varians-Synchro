"""Mode concentration de la fenêtre de synchronisation (V0.8.6.3, étape 1).

Un bouton de la barre (ou F11 ; ⇧⌘F sous macOS, où F11 montre le bureau)
ne laisse que les deux images et leurs commandes de page : la barre du
haut et le panneau de vérification disparaissent, une barre étroite garde
l'essentiel (Associer, Dissocier, groupe précédent ou suivant, Valider et
suivant, Quitter). La fenêtre passe en plein écran (agrandie sous macOS,
où le plein écran d'une fenêtre modale ouvre un autre bureau). Échap,
le bouton ou le raccourci rendent la fenêtre telle qu'elle était ; Échap
ne ferme plus la fenêtre tant que le mode est actif."""
from __future__ import annotations

import pytest
pytest.importorskip('PySide6')
from PySide6.QtCore import QCoreApplication, Qt
from PySide6.QtWidgets import QApplication

from varians_synchro import shortcuts
from varians_synchro.i18n import set_language, tr
from test_stale_links import setting  # noqa: F401  (fixture)
from test_pair_layout_qt import _dispose, _pair


@pytest.fixture(scope='module')
def app():
    return QApplication.instance() or QApplication([])


def _settle():
    for _ in range(3):
        QCoreApplication.processEvents()


def _on_screen(setting):
    """La fenêtre, plus petite que l'écran, comme à l'ouverture (sans écran,
    celui de Qt ne fait que 800 × 600 pixels)."""
    pair = _pair(setting)
    screen = pair.screen().availableGeometry()
    pair.resize(int(screen.width() * .8), int(screen.height() * .85))
    _settle()
    return pair


def test_the_focus_button_is_at_the_end_of_the_bar(app, setting):
    pair = _pair(setting, 740)
    try:
        assert pair.toolbar.isAncestorOf(pair.focus_button)
        assert pair.focus_button.isCheckable() and not pair.focus_button.isChecked()
        assert pair.focus_button.text() == tr('alignment.view.focus')
        assert 'F11' in pair.focus_button.toolTip()
        assert pair.focus_bar.isHidden()
    finally:
        _dispose(pair)


def test_focus_mode_leaves_only_the_images(app, setting):
    pair = _on_screen(setting)
    try:
        image_width, image_height = pair.left_panel.view.width(), pair.left_panel.view.height()
        pair.focus_button.click()
        _settle()
        assert pair.in_focus_mode()
        assert pair.toolbar.isHidden() and pair._review_area.isHidden()
        assert pair.focus_bar.isVisible()
        assert pair.windowState() & Qt.WindowState.WindowFullScreen
        assert pair.left_panel.view.width() > image_width
        assert pair.left_panel.view.height() >= image_height
        for button in (pair.focus_associate_button, pair.focus_unlink_button, pair.focus_previous_button,
                       pair.focus_next_button, pair.focus_validate_button, pair.focus_exit_button):
            assert pair.focus_bar.isAncestorOf(button) and button.isVisible()
        # Les commandes de page de chaque témoin restent : on change de folio.
        assert pair.left_panel.page_combo.isVisible() and pair.right_panel.next.isVisible()
    finally:
        _dispose(pair)


def test_escape_leaves_focus_mode_without_closing_the_window(app, setting):
    pair = _on_screen(setting)
    try:
        size = pair.size()
        pair.focus_button.click()
        _settle()
        pair.reject()                                   # Échap
        _settle()
        assert pair.isVisible() and not pair.in_focus_mode()
        assert not pair.focus_button.isChecked()
        assert pair.toolbar.isVisible() and pair._review_area.isVisible() and pair.focus_bar.isHidden()
        assert not pair.windowState() & Qt.WindowState.WindowFullScreen
        assert pair.size() == size
        pair.reject()                                   # Échap, hors du mode : la fenêtre se ferme
        _settle()
        assert not pair.isVisible()
    finally:
        _dispose(pair)


def test_a_hidden_review_panel_stays_hidden_after_focus_mode(app, setting):
    pair = _pair(setting, 740)
    try:
        pair.review_button.click()                      # panneau masqué
        pair.focus_button.click()
        _settle()
        pair.focus_exit_button.click()
        _settle()
        assert pair._review_area.isHidden() and not pair.review_button.isChecked()
    finally:
        _dispose(pair)


def test_the_focus_bar_runs_the_usual_commands(app, setting, monkeypatch):
    pair = _pair(setting, 740)
    calls = []
    monkeypatch.setattr(pair, 'attach', lambda kind: calls.append(('attach', kind)))
    monkeypatch.setattr(pair, 'detach_lines', lambda: calls.append('detach'))
    monkeypatch.setattr(pair, 'move_review', lambda delta: calls.append(('move', delta)))
    monkeypatch.setattr(pair, 'validate_and_next', lambda: calls.append('validate'))
    try:
        pair.focus_button.click()
        _settle()
        for button in (pair.focus_associate_button, pair.focus_unlink_button, pair.focus_previous_button,
                       pair.focus_next_button, pair.focus_validate_button):
            button.click()
        assert calls == [('attach', 'correspondence'), 'detach', ('move', -1), ('move', 1), 'validate']
    finally:
        _dispose(pair)


def test_the_shortcut_toggles_focus_mode(app, setting):
    pair = _pair(setting, 740)
    try:
        assert [key.toString() for key in pair.focus_shortcut.keys()] == ['F11']
        pair.focus_shortcut.activated.emit()
        _settle()
        assert pair.in_focus_mode() and pair.focus_button.isChecked()
        pair.focus_shortcut.activated.emit()
        _settle()
        assert not pair.in_focus_mode()
    finally:
        _dispose(pair)


def test_on_macos_the_shortcut_is_shift_command_f_and_the_window_is_maximised(app, setting, monkeypatch):
    monkeypatch.setattr(shortcuts, 'PLATFORM', 'darwin')
    assert shortcuts.sequences('focus_mode') == ('Ctrl+Shift+F', 'F11')
    assert '⇧⌘F' in tr('alignment.view.focus.tip')
    pair = _pair(setting, 740)
    try:
        pair.focus_button.click()
        _settle()
        assert pair.windowState() & Qt.WindowState.WindowMaximized
        assert not pair.windowState() & Qt.WindowState.WindowFullScreen
    finally:
        _dispose(pair)


@pytest.mark.parametrize('language', ['fr', 'en', 'de', 'it', 'cs', 'ru', 'ja'])
def test_focus_mode_is_named_in_every_language(app, setting, language):
    set_language(language)
    try:
        pair = _pair(setting, 740)
        try:
            for widget, key in ((pair.focus_button, 'alignment.view.focus'),
                                (pair.focus_exit_button, 'alignment.focus.exit')):
                assert widget.text() == tr(key) != key
            assert pair.focus_button.toolTip() == tr('alignment.view.focus.tip') != 'alignment.view.focus.tip'
        finally:
            _dispose(pair)
    finally:
        set_language('fr')
