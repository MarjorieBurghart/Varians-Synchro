"""Témoins superposés (V0.8.6.3, proposition 4), une option de la fenêtre
de synchronisation.

Selon le manuscrit, côte à côte ou l'un au-dessus de l'autre : pour une
page à une colonne et à longues lignes, le témoin de gauche passe en haut,
celui de droite en dessous, chacun sur toute la largeur des images, sa
page ajustée à la largeur (l'écriture environ deux fois plus grande qu'en
page entière) ; on la fait défiler. Un bouton de la barre passe d'une
disposition à l'autre ; le choix est retenu d'une ouverture à l'autre."""
from __future__ import annotations

import pytest
pytest.importorskip('PySide6')
from PySide6.QtCore import QCoreApplication, QPoint, Qt
from PySide6.QtWidgets import QApplication

from varians_synchro.i18n import set_language, tr
from test_stale_links import setting  # noqa: F401  (fixture)
from test_pair_layout_qt import LAPTOP_WIDTH, _dispose, _pair


@pytest.fixture(scope='module')
def app():
    return QApplication.instance() or QApplication([])


def _settle():
    for _ in range(4):
        QCoreApplication.processEvents()


def _page_width_on_screen(panel):
    return panel.scene.sceneRect().width() * panel.view.transform().m11()


def test_the_stacked_button_is_in_the_bar_and_off_at_first(app, setting):
    pair = _pair(setting, 740, LAPTOP_WIDTH)
    try:
        assert pair.toolbar.isAncestorOf(pair.stacked_button)
        assert pair.stacked_button.isCheckable() and not pair.stacked_button.isChecked()
        assert pair.visual_splitter.orientation() == Qt.Orientation.Horizontal
    finally:
        _dispose(pair)


def test_stacked_witnesses_take_the_full_width_and_fit_it(app, setting):
    pair = _pair(setting, 740, LAPTOP_WIDTH)
    try:
        side_by_side = pair.left_panel.view.transform().m11()
        pair.stacked_button.click()
        _settle()
        assert pair.visual_splitter.orientation() == Qt.Orientation.Vertical
        left, right = pair.left_panel, pair.right_panel
        assert left.mapTo(pair, QPoint(0, 0)).y() < right.mapTo(pair, QPoint(0, 0)).y()
        for panel in (left, right):
            assert panel.width() >= .95 * pair.visual_splitter.width()
            viewport = panel.view.viewport().width()
            assert viewport - 2 <= _page_width_on_screen(panel) <= viewport + 1     # ajustée à la largeur
            assert panel.view.horizontalScrollBar().maximum() <= 1                 # sans défilement de côté
        assert left.view.transform().m11() > 1.5 * side_by_side                   # écriture plus grande
    finally:
        _dispose(pair)


def test_back_side_by_side_the_whole_page_is_shown_again(app, setting):
    pair = _pair(setting, 740, LAPTOP_WIDTH)
    try:
        pair.stacked_button.click()
        _settle()
        pair.stacked_button.click()
        _settle()
        assert pair.visual_splitter.orientation() == Qt.Orientation.Horizontal
        for panel in (pair.left_panel, pair.right_panel):
            shown = panel.scene.sceneRect().height() * panel.view.transform().m11()
            assert shown <= panel.view.viewport().height() + 1                     # page entière
    finally:
        _dispose(pair)


def test_the_width_fit_follows_the_window_until_the_user_zooms(app, setting):
    pair = _pair(setting, 740, LAPTOP_WIDTH)
    try:
        pair.stacked_button.click()
        _settle()
        pair.resize(LAPTOP_WIDTH - 200, 740)
        _settle()
        panel = pair.left_panel
        viewport = panel.view.viewport().width()
        assert viewport - 2 <= _page_width_on_screen(panel) <= viewport + 1
        panel.view.scale(1.25, 1.25)                                               # l'utilisateur zoome
        zoomed = panel.view.transform().m11()
        pair.resize(LAPTOP_WIDTH, 740)
        _settle()
        assert panel.view.transform().m11() == pytest.approx(zoomed)
    finally:
        _dispose(pair)


def test_the_counterpart_is_brought_into_view_at_the_same_scale(app, setting):
    pair = _pair(setting, 740, LAPTOP_WIDTH)
    try:
        pair.stacked_button.click()
        _settle()
        other = pair.right_panel
        scale = other.view.transform().m11()
        pair.left_panel.select_overlay_line(5, Qt.KeyboardModifier.NoModifier)       # alpha 6, liée à beta 6
        _settle()
        assert other.view.transform().m11() == pytest.approx(scale)
        line = other._rectangles[5]
        shown = other.view.mapFromScene(line.sceneBoundingRect()).boundingRect()
        assert other.view.viewport().rect().contains(shown.center())
    finally:
        _dispose(pair)


def test_the_choice_is_remembered(app, setting):
    pair = _pair(setting, 740, LAPTOP_WIDTH)
    try:
        pair.stacked_button.click()
        _settle()
    finally:
        _dispose(pair)
    again = _pair(setting, 740, LAPTOP_WIDTH)
    try:
        assert again.stacked_button.isChecked()
        assert again.visual_splitter.orientation() == Qt.Orientation.Vertical
        again.stacked_button.click()                      # et de nouveau côte à côte
        _settle()
    finally:
        _dispose(again)
    third = _pair(setting, 740, LAPTOP_WIDTH)
    try:
        assert not third.stacked_button.isChecked()
    finally:
        _dispose(third)


@pytest.mark.parametrize('language', ['fr', 'en', 'de', 'it', 'cs', 'ru', 'ja'])
def test_the_stacked_button_is_named_in_every_language(app, setting, language):
    set_language(language)
    try:
        pair = _pair(setting, 740)
        try:
            assert pair.stacked_button.text() == tr('alignment.view.stacked') != 'alignment.view.stacked'
            assert pair.stacked_button.toolTip() == tr('alignment.view.stacked.tip') != 'alignment.view.stacked.tip'
        finally:
            _dispose(pair)
    finally:
        set_language('fr')
