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
- la place des images à 700 et 740 pixels de haut (``FLOORS``), la ligne
  d'état sous l'image sur une seule ligne avec les mesures de Windows et Linux ;
- que la fenêtre tient encore sur un petit écran, dans les sept langues ;
- que la liste du bas peut céder sa place aux images (séparateur) ;
- que l'image entière suit la taille de la vue tant qu'on n'a pas zoomé,
  et garde le zoom choisi ensuite."""
from __future__ import annotations

import sys

import pytest
pytest.importorskip('PySide6')
from PySide6.QtCore import QCoreApplication, QEvent, QRectF
from PySide6.QtGui import QFont, QImage, QPixmap
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication, QGraphicsScene, QProxyStyle, QSplitter, QStyle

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


def _pair(setting, height=None):
    from varians_synchro.ui_pair import PairDialog
    _real_images(setting)
    pair = PairDialog(setting[0], setting[3])
    if height:
        pair.resize(1170, height)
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
    assert pair_window_size(1920, 1040)[0] == 1170                # largeur d'avant


def _floor(metrics, height):
    """Hauteur d'image attendue, en pixels, pour une fenêtre de *height*.

    Les polices diffèrent d'un système à l'autre : les seuils sont des parts
    de la fenêtre, pas des mesures d'une machine. Mesures imitant macOS :
    jamais sous le minimum de l'image (150 pixels ; jusqu'en V0.8.6.2, 7 et
    13 pour 700 et 740 pixels de haut). Mesures du système : 35 % de la
    fenêtre au moins (jusqu'en V0.8.6.2, 15 et 20 %). Relevés sur la CI pour
    740 pixels : 181 (imitation, Linux), 151 (imitation, Windows) ; 338
    (Linux), 293 (Windows), plus de 320 (vrai style de macOS)."""
    return 150 if metrics == 'mac' else int(.35 * height)


@pytest.mark.parametrize('height', [700, 740])
def test_the_images_keep_their_room_on_a_laptop(metrics, setting, height):
    pair = _pair(setting, height)
    try:
        for panel in (pair.left_panel, pair.right_panel):
            assert panel.view.height() >= _floor(metrics, height), (metrics, height, panel.view.height())
            if metrics == 'default':                         # ligne d'état sur une ligne
                assert panel.status.height() <= panel.status.fontMetrics().lineSpacing() + 6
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


def test_the_review_list_starts_small_and_can_be_enlarged(app, setting):
    """La liste des groupes, sous un séparateur, ne prend d'abord que sa
    hauteur minimale (les images ont le reste) ; on l'agrandit en tirant le
    séparateur vers le haut."""
    pair = _pair(setting, 740)
    try:
        splitter = pair.review_splitter
        assert isinstance(splitter, QSplitter) and splitter.widget(0) is pair.tabs
        assert splitter.isAncestorOf(pair.links)
        assert pair.links.height() == pair.links.minimumHeight() >= 50
        image, review = splitter.sizes()
        splitter.setSizes([image - 150, review + 150])     # tirer le séparateur vers le haut
        QCoreApplication.processEvents()
        assert pair.links.height() >= pair.links.minimumHeight() + 140
    finally:
        _dispose(pair)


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
    double-clic."""
    from varians_synchro.i18n import tr
    status = tr('viewer.status', width=4000, height=6000)
    assert status == '4000 × 6000 pixels'
    pair = _pair(setting, 740)
    try:
        tip = pair.left_panel.view.toolTip()
        assert tip == tr('viewer.view.tip') and 'molette' in tip.lower() and 'double-clic' in tip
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
