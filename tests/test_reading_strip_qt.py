"""Bande de lecture dans la fenêtre de synchronisation (V0.8.6.3, étape 2).

Même avec les images sur l'essentiel de la fenêtre, une page entière
montre ses lignes en petit : une page de 30 lignes en donne une quinzaine
de pixels de haut. La bande, sous les deux pages et sur toute leur
largeur, montre en grand les lignes à lire : en haut celles du témoin de
gauche, en dessous celles de droite (sélection, sinon correspondantes en
rose). Les pages restent entières au-dessus. Un bouton de la barre la
masque ; un séparateur règle sa hauteur ; elle reste en mode
concentration."""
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


def _at(pair, widget):
    return widget.mapTo(pair, QPoint(0, 0))


def _select_first_line(panel):
    panel.select_overlay_line(0, Qt.KeyboardModifier.NoModifier)
    _settle()


def test_the_strip_is_under_both_pages_and_spans_their_width(app, setting):
    pair = _pair(setting, 740, LAPTOP_WIDTH)
    try:
        strip = pair.reading_strip
        assert strip.isVisible()
        assert pair.strip_splitter.orientation() == Qt.Orientation.Vertical
        assert pair.strip_splitter.widget(0) is pair.visual_splitter and pair.strip_splitter.widget(1) is strip
        bottom = max(_at(pair, p.view).y() + p.view.height() for p in (pair.left_panel, pair.right_panel))
        assert _at(pair, strip).y() >= bottom
        assert _at(pair, strip).x() <= _at(pair, pair.left_panel).x() + 4
        right = _at(pair, pair.right_panel).x() + pair.right_panel.width()
        assert _at(pair, strip).x() + strip.width() >= right - 4
        assert not pair._review_area.isAncestorOf(strip)
    finally:
        _dispose(pair)


def test_the_strip_button_hides_and_shows_it(app, setting):
    pair = _pair(setting, 740, LAPTOP_WIDTH)
    try:
        assert pair.toolbar.isAncestorOf(pair.strip_button)
        assert pair.strip_button.isCheckable() and pair.strip_button.isChecked()
        page = pair.left_panel.view.height()
        pair.strip_button.click()
        _settle()
        assert pair.reading_strip.isHidden()
        assert pair.left_panel.view.height() > page          # la place revient aux pages
        pair.strip_button.click()
        _settle()
        assert pair.reading_strip.isVisible()
    finally:
        _dispose(pair)


def test_a_selected_line_appears_large_in_its_row(app, setting):
    pair = _pair(setting, 740, LAPTOP_WIDTH)
    try:
        _select_first_line(pair.left_panel)
        row = pair.reading_strip.rows[0]
        assert row.kind == 'selected' and len(row.crops.pixmaps) == 1
        crop = row.crops.pixmaps[0]
        # Cadre de la ligne (x 10 à 400, y 1 à 20) et ses marges, en pixels de l'image.
        assert 390 <= crop.width() <= 410 and 19 < crop.height() <= 30
        shown = crop.height() * row.crops.width() / crop.width()
        on_page = 19 * pair.left_panel.view.transform().m11()
        assert shown >= 2 * on_page, (shown, on_page)
        assert pair.left_witness['id'] in row.header.text()
    finally:
        _dispose(pair)


def test_the_counterpart_of_a_linked_line_appears_in_the_other_row(app, setting):
    pair = _pair(setting, 740, LAPTOP_WIDTH)
    try:
        _select_first_line(pair.left_panel)                  # alpha 1, liée à beta 1
        row = pair.reading_strip.rows[1]
        assert row.kind == 'counterpart' and len(row.crops.pixmaps) == 1
        assert tr('legend.counterpart') in row.header.text()
    finally:
        _dispose(pair)


def test_rows_without_lines_say_what_to_do(app, setting):
    pair = _pair(setting, 740, LAPTOP_WIDTH)
    try:
        _select_first_line(pair.left_panel)
        pair.left_panel.clear_selection()
        _settle()
        for row in pair.reading_strip.rows:
            assert row.kind == 'empty' and not row.crops.pixmaps
            assert row.hint.isVisible() and row.hint.text() == tr('strip.empty')
    finally:
        _dispose(pair)


def test_focus_mode_keeps_the_strip(app, setting):
    pair = _pair(setting, 740, LAPTOP_WIDTH)
    try:
        pair.focus_button.click()
        _settle()
        assert pair.reading_strip.isVisible()
        pair.focus_button.click()
        _settle()
    finally:
        _dispose(pair)


@pytest.mark.parametrize('language', ['fr', 'en', 'de', 'it', 'cs', 'ru', 'ja'])
def test_the_strip_is_named_in_every_language(app, setting, language):
    set_language(language)
    try:
        pair = _pair(setting, 740)
        try:
            assert pair.strip_button.text() == tr('alignment.view.strip') != 'alignment.view.strip'
            assert pair.strip_button.toolTip() == tr('alignment.view.strip.tip') != 'alignment.view.strip.tip'
            for key in ('strip.empty', 'strip.elsewhere', 'strip.more'):
                assert tr(key, count=2) != key
        finally:
            _dispose(pair)
    finally:
        set_language('fr')
