"""Fenêtre de synchronisation : les manuscrits d'abord (V0.8.6.3, étape 1).

Une capture de l'interface anglaise (0.8.6.2) montrait les deux images sur
14 % de la hauteur de la fenêtre : au-dessus, deux rangées d'actions, une
consigne, les cadres visibles, la légende, les onglets, puis quatre rangées
de commandes par témoin ; en dessous, la vérification et la liste des
groupes. Pour lire l'écriture, il fallait zoomer page après page.

Désormais :
- une seule barre en haut (actions, menus, cadres visibles, recherche dans
  le texte TEI, vue textuelle, panneau de révision), qui
  passe sur deux rangées plutôt que de cacher des boutons ;
- la vue textuelle par un bouton, plus d'onglets ;
- la vérification, la liste des groupes, la légende et l'état dans un
  panneau à droite des images, qu'on élargit ou qu'on masque : une page en
  portrait est limitée par la hauteur de l'écran, pas par sa largeur ;
- la légende reste visible, en échantillons de couleur ;
- les entrées de la liste sont courtes (lignes consécutives regroupées),
  le texte complet en bulle d'aide."""
from __future__ import annotations

import sys

import pytest
pytest.importorskip('PySide6')
from PySide6.QtCore import QCoreApplication, QPoint, Qt
from PySide6.QtWidgets import QApplication

from varians_synchro.i18n import set_language, tr
from varians_synchro.physical_alignment import add_pair_link
from test_stale_links import _uid, setting  # noqa: F401  (fixture)
from test_pair_layout_qt import LAPTOP_WIDTH, TYPICAL_WIDTH, _dispose, _pair


@pytest.fixture(scope='module')
def app():
    return QApplication.instance() or QApplication([])


def _left(pair, widget):
    return widget.mapTo(pair, QPoint(0, 0)).x()


def _top(pair, widget):
    return widget.mapTo(pair, QPoint(0, 0)).y()


def _rows(pair):
    """Nombre de rangées de la barre du haut."""
    row = pair._toolbar_row
    tallest = max(row.itemAt(i).sizeHint().height() for i in range(row.count()))
    return round((pair.toolbar.height() + 6) / (tallest + 6))


def test_one_bar_above_the_images_holds_every_window_command(app, setting):
    """Deux rangées au plus sur un écran de 1536 pixels ; trois au plus sur
    celui d'un petit portable (1366), où les polices de Windows, plus larges,
    font passer les boutons d'affichage (étape 2 et option « Superposés »)
    sur une troisième rangée."""
    pair = _pair(setting, 740, TYPICAL_WIDTH)
    try:
        commands = (pair.associate_button, pair.unlink_button, pair.interpolate_button, pair.more_actions,
                    pair.scope_actions, pair.overlay_filter, pair.text_view_button, pair.review_button)
        for command in commands:
            assert pair.toolbar.isAncestorOf(command) and command.isVisible()
            assert _top(pair, command) + command.height() <= _top(pair, pair.tabs)
        assert _rows(pair) <= 2
        pair.resize(LAPTOP_WIDTH, 740)
        QCoreApplication.processEvents()
        assert _rows(pair) <= 3
    finally:
        _dispose(pair)


def test_the_text_view_is_a_button_not_a_tab(app, setting):
    pair = _pair(setting, 740)
    try:
        assert pair.tabs.tabBar().isHidden()
        assert pair.text_view_button.isCheckable() and not pair.text_view_button.isChecked()
        pair.text_view_button.click()
        assert pair.tabs.currentIndex() == 1
        pair.tabs.setCurrentIndex(0)                    # un groupe ou une recherche ramène aux images
        assert not pair.text_view_button.isChecked()
        assert pair.text_view_button.text() == tr('alignment.view.text')
    finally:
        _dispose(pair)


def test_the_review_panel_is_beside_the_images(app, setting):
    pair = _pair(setting, 740, LAPTOP_WIDTH)
    try:
        splitter = pair.review_splitter
        assert splitter.orientation() == Qt.Orientation.Horizontal
        assert splitter.widget(0) is pair.tabs and splitter.widget(1) is pair._review_area
        assert _left(pair, pair._review_area) >= _left(pair, pair.tabs) + pair.tabs.width()
        for widget in (pair.review_filter, pair.previous_review_button, pair.next_review_button,
                       pair.validate_review_button, pair.batch_review_button, pair.local_review_button,
                       pair.revalidate_button, pair.links, pair.legend, pair.status):
            assert pair._review_area.isAncestorOf(widget) and widget.isVisible()
        # La liste faisait 50 pixels de haut (deux à quatre groupes). Relevés à
        # 740 pixels : 61 % sous Linux ; 27 % sous Windows dans une fenêtre de
        # 1170 pixels, où boutons, légende et état passent plus tôt à la ligne.
        assert pair.links.height() >= .25 * pair.height()
        assert pair._review_area.width() <= .3 * pair.width()
    finally:
        _dispose(pair)


def test_the_review_panel_can_be_widened_or_hidden(app, setting):
    pair = _pair(setting, 740)
    try:
        images, review = pair.review_splitter.sizes()
        pair.review_splitter.setSizes([images - 200, review + 200])
        QCoreApplication.processEvents()
        assert pair._review_area.width() >= review + 190
        wide_images = pair.tabs.width()
        assert pair.review_button.isCheckable() and pair.review_button.isChecked()
        pair.review_button.click()
        QCoreApplication.processEvents()
        assert pair._review_area.isHidden()
        assert pair.tabs.width() > wide_images + 150
        pair.review_button.click()
        QCoreApplication.processEvents()
        assert pair._review_area.isVisible()
    finally:
        _dispose(pair)


def test_the_legend_stays_visible_as_colour_samples(app, setting):
    pair = _pair(setting, 740)
    try:
        names = [label.text() for _swatch, label in pair.legend_items]
        assert names == [tr(key) for key in ('legend.unsynchronised', 'legend.manual', 'legend.automatic',
                                             'legend.ignored', 'legend.selected', 'legend.counterpart',
                                             'legend.absence', 'legend.to_check')]
        for swatch, label in pair.legend_items:
            assert swatch.isVisible() and label.isVisible()
        assert tr('scope.legend') in pair.legend.toolTip()
        # La consigne d'usage, qui occupait une ligne, dans la bulle des images.
        for panel in (pair.left_panel, pair.right_panel):
            assert tr('ui.cliquez.sur.une.ligne.deja.liee.pour') in panel.view.toolTip()
    finally:
        _dispose(pair)


def test_the_group_entries_are_short_and_their_tooltip_complete(app, setting):
    project, a, b, session, _first, _last = setting
    add_pair_link(project, session, [_uid(a, 'alpha 2'), _uid(a, 'alpha 3'), _uid(a, 'alpha 4')],
                  [_uid(b, 'beta 2')])
    pair = _pair(setting, 740)
    try:
        pair.review_filter.setCurrentIndex(pair.review_filter.findData('all'))
        pair.populate()
        entries = [pair.links.item(i) for i in range(pair.links.count())]
        grouped = [e for e in entries if '–' in e.text()]
        assert len(grouped) == 1
        page = a['pages'][0].get('label') or a['pages'][0]['id']
        assert f'{page}:2–4' in grouped[0].text()
        assert f'{page}:2, {page}:3, {page}:4' in grouped[0].toolTip()
        assert pair.links.wordWrap()
    finally:
        _dispose(pair)


def test_the_window_opens_almost_as_wide_as_the_screen():
    from varians_synchro.ui_pair import pair_window_size
    for screen_width, screen_height in ((1366, 728), (1536, 826), (1920, 1040), (2560, 1400)):
        width, _height = pair_window_size(screen_width, screen_height)
        assert int(screen_width * .9) <= width <= screen_width


@pytest.mark.parametrize('language', ['fr', 'en', 'de', 'it', 'cs', 'ru', 'ja'])
def test_the_new_commands_are_named_in_every_language(app, setting, language):
    set_language(language)
    try:
        pair = _pair(setting, 740)
        try:
            for button, key in ((pair.text_view_button, 'alignment.view.text'),
                                (pair.review_button, 'alignment.view.review')):
                assert button.text() == tr(key) != key
                assert button.toolTip() and button.toolTip() != key + '.tip'
        finally:
            _dispose(pair)
    finally:
        set_language('fr')


def test_the_review_panel_opens_at_about_a_quarter_of_the_width(app, setting):
    """Un quart de la largeur au départ (340 pixels au plus). Le partage se
    faisait avant que la fenêtre ait sa taille : le panneau restait à sa
    largeur minimale, ou plus large que voulu sous Windows."""
    pair = _pair(setting)
    try:
        pair.resize(1311, 740)                       # 96 % d'un écran de 1366 pixels
        pair._review_sized = False
        pair.hide()
        pair.show()
        for _ in range(3):
            QCoreApplication.processEvents()
        share = pair._review_area.width() / pair.review_splitter.width()
        assert .2 <= share <= .27, share
    finally:
        _dispose(pair)


def test_the_review_panel_fits_its_share_of_a_laptop_screen(app, setting):
    """Sa largeur minimale tient dans le quart d'une fenêtre de 1311 pixels.
    Sous Windows (CI), le menu du filtre réglé sur son choix le plus long,
    puis la légende et le libellé du filtre, côte à côte avec ce qu'ils
    nomment, imposaient 420 à 436 pixels au panneau : les images
    rétrécissaient et leurs commandes passaient sur deux rangées."""
    pair = _pair(setting, 740)
    try:
        assert pair._review_area.minimumSizeHint().width() <= .24 * LAPTOP_WIDTH
        # Une étiquette de la légende passe à la ligne plutôt que d'élargir.
        _swatch, label = pair.legend_items[5]
        assert label.wordWrap()
        assert label.minimumSizeHint().width() < label.sizeHint().width()
    finally:
        _dispose(pair)


def test_the_bar_rows_with_windows_widths(app, setting):
    """CI Windows, étape 2 : le bouton « Bande de lecture » faisait passer
    la barre sur trois rangées, à 1311 pixels de large. Le menu des cadres
    visibles prenait la largeur de son choix le plus long ; il se règle sur
    quelques caractères, et les boutons d'affichage sont des boutons
    d'outil, larges comme leur texte. Avec l'option « Superposés », trois
    rangées à 1311 pixels, deux à 1474. Sous Linux, style « Windows » de Qt et police deux
    fois plus grande : trois rangées sans la correction, comme sur la CI
    Windows. Ailleurs, les vraies largeurs du système (sous Windows, la
    police doublée faisait quatre rangées), comme test_small_screen_qt."""
    from PySide6.QtGui import QFont
    style, previous = app.style().name(), QFont(app.font())
    app.setStyle('Windows')
    larger = QFont(previous)
    larger.setPointSizeF(previous.pointSizeF() * (2 if sys.platform.startswith('linux') else 1))
    app.setFont(larger)
    try:
        pair = _pair(setting, 740, TYPICAL_WIDTH)
        try:
            assert _rows(pair) <= 2
            pair.resize(LAPTOP_WIDTH, 740)
            QCoreApplication.processEvents()
            assert _rows(pair) <= 3
        finally:
            _dispose(pair)
    finally:
        app.setFont(previous)
        app.setStyle(style)
