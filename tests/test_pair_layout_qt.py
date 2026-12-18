"""Fenêtre de synchronisation sur un portable (V0.8.6.3) : les images restent visibles.

Une capture venue d'un Mac montrait les deux images de la synchronisation
réduites à une bande de quelques pixels, les boutons du zoom coupés : la
personne ne voyait pas les manuscrits à aligner. La fenêtre s'ouvrait à
740 pixels de haut au plus, quel que soit l'écran ; les rangées de commandes,
plus hautes sous macOS (police de 13 points, marges et espacements plus
grands), prenaient toute la place, et l'image, sans hauteur minimale, cédait.
Agrandir la fenêtre ne suffisait pas : l'image restait à la taille calculée
à l'ouverture, il fallait zoomer.

Les tests imitent les mesures de macOS (style Fusion aux marges et
espacements du Mac, police de 13 points) et vérifient :
- la hauteur de la fenêtre à l'ouverture, prise sur l'écran ;
- la place des images à 700 et 740 pixels de haut (``_floor``) ;
- que la fenêtre tient encore sur un petit écran, dans les sept langues ;
- que la liste des groupes est à côté des images (test_pair_window_layout_qt) ;
- que l'image entière suit la taille de la vue tant qu'on n'a pas zoomé,
  et garde le zoom choisi ensuite."""
from __future__ import annotations

import sys

import pytest
pytest.importorskip('PySide6')
from PySide6.QtCore import QCoreApplication, QEvent, QRectF
from PySide6.QtGui import QFont, QImage, QPixmap
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication, QGraphicsScene, QProxyStyle, QStyle

from varians_synchro.i18n import set_language
from test_stale_links import setting  # noqa: F401  (fixture)


class MacMetrics(QProxyStyle):
    """Marges et espacements des mises en page de macOS (voir la capture)."""
    _VALUES = {QStyle.PixelMetric.PM_LayoutLeftMargin: 20, QStyle.PixelMetric.PM_LayoutRightMargin: 20,
               QStyle.PixelMetric.PM_LayoutTopMargin: 20, QStyle.PixelMetric.PM_LayoutBottomMargin: 20,
               QStyle.PixelMetric.PM_LayoutVerticalSpacing: 10,
               QStyle.PixelMetric.PM_LayoutHorizontalSpacing: 10}

    def pixelMetric(self, metric, option=None, widget=None):
        return self._VALUES.get(metric, super().pixelMetric(metric, option, widget))


@pytest.fixture(scope='module')
def app():
    return QApplication.instance() or QApplication([])


@pytest.fixture(params=['mac', 'default'])
def metrics(request, app):
    style, font = app.style().name(), QFont(app.font())
    if request.param == 'mac':
        app.setStyle(MacMetrics('Fusion'))
        bigger = QFont(app.font())
        bigger.setPointSize(13)
        app.setFont(bigger)
    yield request.param
    app.setStyle(style)
    app.setFont(font)
    set_language('fr')


def _dispose(widget):
    QCoreApplication.processEvents()
    widget.close()
    widget.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)


def _real_images(setting):
    """De vraies images (500 × 800, la taille du PAGE d'essai) : la ligne
    d'état sous l'image dit alors sa taille, comme dans le logiciel."""
    for witness in setting[1:3]:
        for source in witness['image_sources']:
            image = QImage(500, 800, QImage.Format.Format_RGB32)
            image.fill(0xEEE6D2)
            image.save(source['reference'], 'PNG')


# La fenêtre s'ouvre à 96 % de la largeur de l'écran : 1311 pixels sur un
# écran de 1366, le plus étroit des portables courants.
LAPTOP_WIDTH = 1311
# 96 % d'un écran de 1536 pixels : 1920 × 1080 à 125 %, le réglage le plus
# courant des portables sous Windows (celui de la capture de l'utilisatrice).
TYPICAL_WIDTH = 1474


def _pair(setting, height=None, width=1170):
    from varians_synchro.ui_pair import PairDialog
    _real_images(setting)
    pair = PairDialog(setting[0], setting[3])
    if height:
        pair.resize(width, height)
    pair.show()
    for _ in range(500):                                    # images lues dans un fil : 5 s au plus
        if pair.left_panel._pixmap_item is not None and pair.right_panel._pixmap_item is not None:
            break
        QTest.qWait(10)
    assert pair.left_panel._pixmap_item is not None and pair.right_panel._pixmap_item is not None
    QCoreApplication.processEvents()
    return pair


def test_the_window_opens_with_most_of_the_screen_height():
    from varians_synchro.ui_pair import pair_window_size
    for screen_width, screen_height in ((1440, 875), (1470, 919), (1920, 1040), (2560, 1400)):
        width, height = pair_window_size(screen_width, screen_height)
        assert height >= int(screen_height * .9), (screen_width, screen_height)
        assert width <= screen_width and height <= screen_height
    assert pair_window_size(1366, 728)[1] <= 728                  # petit écran


def _floor(metrics, height):
    """Hauteur des images attendue, en pixels, pour une fenêtre de *height* :
    les pages, et la bande de lecture sous elles depuis l'étape 2.

    Les polices diffèrent d'un système à l'autre : les seuils sont des parts
    de la fenêtre, pas des mesures d'une machine. Jusqu'en V0.8.6.2 : 1 à 2 %
    avec les mesures du Mac, 15 à 20 % avec celles du système. Après la
    première passe de V0.8.6.3 (rangées regroupées) : 150 pixels au moins et
    35 %. Depuis l'étape 1 (barre unique, une rangée par témoin, révision sur
    le côté), pour une fenêtre de 1311 pixels de large (``LAPTOP_WIDTH``) :
    45 % avec les mesures du Mac, 60 % avec celles du système. Relevés sans
    écran sous Linux à 740 pixels de haut : 71 % (imitation du Mac), 83 %
    (système) ; avec une police 1,3 fois plus grande, 62 % et 72 %. Les
    polices de Windows, plus larges, font passer plus tôt les rangées de
    commandes sur deux lignes : la CI Windows a relevé 49,6 % avec
    l'imitation du Mac (police de 13 points), fenêtre de 700 pixels."""
    return int((.45 if metrics == 'mac' else .60) * height)


def _page_floor(metrics, height):
    """Hauteur des pages seules, la bande de lecture affichée (étape 2) :
    elles servent à se repérer et à sélectionner, la bande à lire. Relevés
    sans écran sous Linux, 1311 × 740 : 48 % (imitation du Mac), 55 %
    (système), la bande prenant 23 % de la fenêtre."""
    return int((.25 if metrics == 'mac' else .40) * height)


@pytest.mark.parametrize('height', [700, 740])
def test_the_images_keep_their_room_on_a_laptop(metrics, setting, height):
    """Les images : les pages et, dessous, la bande de lecture, qui en
    montre les lignes en grand (V0.8.6.3, étape 2)."""
    pair = _pair(setting, height, LAPTOP_WIDTH)
    try:
        strip = pair.reading_strip.height() if pair.reading_strip.isVisible() else 0
        for panel in (pair.left_panel, pair.right_panel):
            images = panel.view.height() + strip
            assert images >= _floor(metrics, height), (metrics, height, panel.view.height(), strip)
            assert panel.view.height() >= _page_floor(metrics, height), (metrics, height, panel.view.height())
    finally:
        _dispose(pair)


@pytest.mark.parametrize('language', ['fr', 'en', 'de', 'it', 'cs', 'ru', 'ja'])
def test_the_window_still_fits_a_small_screen(app, setting, language):
    style, font = app.style().name(), QFont(app.font())
    app.setStyle(MacMetrics('Fusion'))
    bigger = QFont(app.font())
    bigger.setPointSize(13)
    app.setFont(bigger)
    set_language(language)
    from varians_synchro.ui_pair import PairDialog
    pair = PairDialog(setting[0], setting[3])
    try:
        size = pair.minimumSizeHint()
        assert size.height() <= 640, (language, size)
        # 1024 pixels de large au plus : un écran de portable en « texte plus
        # grand ». Pas sous Windows, dont la police de 13 points est bien plus
        # large que celle du Mac : test_small_screen_qt y vérifie la largeur
        # avec ses propres polices.
        if not sys.platform.startswith('win'):
            assert size.width() <= 1024, (language, size)
        assert pair.left_panel.view.minimumHeight() >= 150
    finally:
        _dispose(pair)
        app.setStyle(style)
        app.setFont(font)
        set_language('fr')


def test_the_whole_page_follows_the_view_until_the_user_zooms(app):
    from varians_synchro.viewer import ZoomableGraphicsView
    scene = QGraphicsScene()
    scene.addPixmap(QPixmap(400, 600))
    scene.setSceneRect(QRectF(0, 0, 400, 600))
    view = ZoomableGraphicsView(scene)
    try:
        view.resize(300, 150)
        view.show()
        QCoreApplication.processEvents()
        view.fit_whole(scene.sceneRect())
        small = view.transform().m11()
        view.resize(300, 600)                               # la fenêtre s'agrandit
        QCoreApplication.processEvents()
        fitted = view.transform().m11()
        assert fitted > 2 * small
        view.scale(1.25, 1.25)                              # l'utilisateur zoome
        zoomed = view.transform().m11()
        view.resize(300, 300)
        QCoreApplication.processEvents()
        assert view.transform().m11() == pytest.approx(zoomed)
        view.fit_whole(scene.sceneRect())                   # « Adapter »
        view.resize(300, 600)
        QCoreApplication.processEvents()
        assert view.transform().m11() == pytest.approx(fitted, rel=.02)
        view.fitInView(QRectF(0, 0, 40, 30))                # zoom sur une ligne
        line_zoom = view.transform().m11()
        view.resize(300, 500)
        QCoreApplication.processEvents()
        assert view.transform().m11() == pytest.approx(line_zoom)
    finally:
        _dispose(view)


def test_adapter_shows_the_whole_page_and_keeps_following(app, setting):
    pair = _pair(setting, 740)
    try:
        panel = pair.left_panel
        panel.scene.clear()
        panel._pixmap_item = panel.scene.addPixmap(QPixmap(400, 600))
        panel.scene.setSceneRect(QRectF(0, 0, 400, 600))
        panel.fit_page()
        before = panel.view.transform().m11()
        pair.resize(1170, 1000)
        QCoreApplication.processEvents()
        assert panel.view.transform().m11() > before
    finally:
        _dispose(pair)


def test_the_mouse_hints_are_on_the_image_not_in_the_status(app, setting):
    """La ligne d'état sous l'image ne dit plus que la taille de l'image (et
    les contours) : « molette : zoom ; glisser : déplacer » la faisait passer
    sur deux lignes ; ce rappel est dans la bulle d'aide de l'image, avec le
    double-clic (et, depuis l'étape 1, la consigne qui était au-dessus des
    images : test_pair_window_layout_qt)."""
    from varians_synchro.i18n import tr
    status = tr('viewer.status', width=4000, height=6000)
    assert status == '4000 × 6000 pixels'
    pair = _pair(setting, 740)
    try:
        tip = pair.left_panel.view.toolTip()
        assert tip.startswith(tr('viewer.view.tip')) and 'molette' in tip.lower() and 'double-clic' in tip
    finally:
        _dispose(pair)


@pytest.mark.parametrize('language', ['fr', 'en', 'de', 'it', 'cs', 'ru', 'ja'])
def test_the_help_explains_the_room_of_the_images(language):
    """Aide, « La fenêtre de synchronisation » : agrandir la fenêtre, « Adapter »
    qui garde la page entière, la liste des groupes sous un séparateur."""
    from pathlib import Path
    import re
    page = (Path(__file__).resolve().parents[1] / 'help' / f'{language}.html').read_text(encoding='utf-8')
    section = page[page.index('<h2 id="synchronisation">'):]
    section = section[:section.index('<h3>')]
    match = re.search(r'<p id="synchronisation-place">(.*?)</p>', section, re.S)
    assert match, language
    assert 'data-tr="viewer.fit_page"' in match.group(1)
