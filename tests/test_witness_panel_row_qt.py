"""Les commandes d'un témoin sur une seule rangée (V0.8.6.3, étape 1).

Au-dessus de chaque image, la fenêtre de synchronisation prenait trois
rangées de commandes (quatre jusqu'en V0.8.6.2) : page, zoom, options. Les
options d'affichage (texte HTR, cadres des lignes, repères discrets) passent
dans un menu « Affichage » ; le reste tient sur une rangée quand la place
suffit, sur deux sinon. Rien n'est caché qui servait en travaillant : le
nombre de lignes sélectionnées, « Effacer sélection » et l'état de l'image
(dont « aucun contour polygonal ») restent sous l'image."""
from __future__ import annotations

import pytest
pytest.importorskip('PySide6')
from PySide6.QtCore import QCoreApplication, QPoint
from PySide6.QtWidgets import QApplication

from varians_synchro.i18n import set_language, tr
from test_stale_links import setting  # noqa: F401  (fixture)


@pytest.fixture(scope='module')
def app():
    return QApplication.instance() or QApplication([])


def _panel(witness, width):
    from varians_synchro.viewer import LineImagePanel
    panel = LineImagePanel(witness)
    panel.resize(width, 600)
    panel.show()
    QCoreApplication.processEvents()
    return panel


def _top(panel, widget):
    return widget.mapTo(panel, QPoint(0, 0)).y()


def _row_controls(panel):
    return (panel.page_combo, panel.prev, panel.next, panel.zoom_out_button, panel.zoom_in_button,
            panel.fit_button, panel.line_button, panel.display_button)


def test_the_page_and_zoom_commands_share_one_row(app, setting):
    panel = _panel(setting[1], 900)
    try:
        controls = _row_controls(panel)
        centres = {_top(panel, c) + c.height() // 2 for c in controls}
        assert max(centres) - min(centres) <= 4, centres
        # L'image commence sous cette seule rangée.
        assert _top(panel, panel.view) <= max(_top(panel, c) + c.height() for c in controls) + 12
    finally:
        panel.deleteLater()


def test_a_narrow_panel_wraps_its_commands_without_hiding_any(app, setting):
    panel = _panel(setting[1], 260)
    try:
        for control in _row_controls(panel):
            assert control.isVisible()
            left = control.mapTo(panel, QPoint(0, 0)).x()
            assert left >= 0 and left + control.width() <= panel.width()
            assert _top(panel, control) < _top(panel, panel.view)
    finally:
        panel.deleteLater()


def test_the_display_options_are_in_the_display_menu(app, setting):
    panel = _panel(setting[1], 900)
    try:
        actions = panel.display_button.menu().actions()
        for option in (panel.show_htr, panel.overlay_toggle, panel.compact_overlay):
            assert option in actions and option.isCheckable()
        assert panel.overlay_toggle.isChecked() and not panel.show_htr.isChecked()
        assert not panel.compact_overlay.isChecked()
        assert panel.display_button.text() == tr('viewer.display_menu')
        panel.show_htr.setChecked(True)                    # toujours le volet du texte
        QCoreApplication.processEvents()
        assert panel.htr_panel.isVisible()
    finally:
        panel.deleteLater()


def test_the_selection_and_the_image_state_stay_under_the_image(app, setting):
    panel = _panel(setting[1], 900)
    try:
        bottom = _top(panel, panel.view) + panel.view.height()
        for widget in (panel.status, panel.selection_status, panel.clear_button):
            assert widget.isVisible()
            assert _top(panel, widget) >= bottom - 2
        assert panel.clear_button.text() == tr('viewer.clear_selection')
        panel._on_error('serveur absent', panel._request_serial)
        assert 'serveur absent' in panel.status.text()
    finally:
        panel.deleteLater()


@pytest.mark.parametrize('language', ['fr', 'en', 'de', 'it', 'cs', 'ru', 'ja'])
def test_the_display_menu_is_named_in_every_language(app, setting, language):
    set_language(language)
    try:
        panel = _panel(setting[1], 900)
        assert panel.display_button.text() == tr('viewer.display_menu')
        assert panel.display_button.text() != 'viewer.display_menu'
        panel.deleteLater()
    finally:
        set_language('fr')


def test_the_image_state_stays_on_one_line_when_there_is_room(app, setting):
    """Une étiquette qui passe à la ligne demande d'ordinaire une largeur
    étroite : « 500 × 800 pixels · 6 contours… » prenait deux lignes sous
    l'image alors que la place ne manquait pas."""
    panel = _panel(setting[1], 900)
    try:
        panel.status.setText(tr('viewer.status', width=1399, height=1984) + tr('viewer.no_polygon'))
        QCoreApplication.processEvents()
        panel.layout().activate()
        QCoreApplication.processEvents()
        assert panel.status.height() < 2 * panel.status.fontMetrics().lineSpacing()
    finally:
        panel.deleteLater()
