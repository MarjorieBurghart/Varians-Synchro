"""Bande de lecture de la fenêtre de synchronisation (V0.8.6.3, étape 2).

Sous les deux pages, sur toute leur largeur : en haut les lignes à lire du
témoin de gauche, en dessous celles du témoin de droite (la sélection, à
défaut les correspondantes en rose ; voir ``reading_strip``). Chaque ligne
est découpée dans l'image de la page, lue en pleine résolution, et affichée
à la largeur de la bande : une ligne qui mesure une quinzaine de pixels de
haut sur une page entière en mesure plusieurs dizaines ici."""
from __future__ import annotations

import html

from PySide6.QtCore import QRectF, QSize, Qt
from PySide6.QtGui import QPainter
from PySide6.QtWidgets import QFrame, QLabel as DataLabel, QScrollArea, QSizePolicy, QVBoxLayout, QWidget

from .i18n import tr
from .ui_widgets import QLabel


class LineCropsView(QWidget):
    """Line images one under the other, each at the full width of the view."""
    GAP = 4

    def __init__(self, parent=None):
        super().__init__(parent)
        self.pixmaps = []
        policy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        policy.setHeightForWidth(True)
        self.setSizePolicy(policy)

    def set_pixmaps(self, pixmaps):
        self.pixmaps = list(pixmaps)
        self.updateGeometry()
        self.update()

    def hasHeightForWidth(self):
        return True

    def heightForWidth(self, width):
        if not self.pixmaps or width <= 0:
            return 0
        heights = [round(p.height() * width / max(1, p.width())) for p in self.pixmaps]
        return sum(heights) + self.GAP * (len(heights) - 1)

    def sizeHint(self):
        return QSize(400, self.heightForWidth(400))

    def minimumSizeHint(self):
        return QSize(50, 0)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)
        width, top = self.width(), 0.0
        for pixmap in self.pixmaps:
            height = pixmap.height() * width / max(1, pixmap.width())
            painter.drawPixmap(QRectF(0, top, width, height), pixmap, QRectF(pixmap.rect()))
            top += height + self.GAP
        painter.end()


class StripRow(QWidget):
    """The lines of one witness: a header (siglum, lines), a hint when
    there is nothing to show, and the line images."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.kind = 'empty'
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(2)
        # Sigla and page labels are data: never passed to the translation.
        self.header = DataLabel()
        self.header.setTextFormat(Qt.TextFormat.RichText)
        self.header.setWordWrap(True)
        layout.addWidget(self.header)
        self.hint = QLabel(tr('strip.empty'))
        self.hint.setWordWrap(True)
        self.hint.setEnabled(False)               # grey: a hint, not content
        layout.addWidget(self.hint)
        self.crops = LineCropsView()
        layout.addWidget(self.crops)

    def show_lines(self, witness_id, kind, crops, more):
        self.kind = kind
        names = ', '.join(name for name, _ in crops)
        header = f'<b>{html.escape(witness_id)}</b>'        # the siglum is data
        if names:
            header += ' · ' + html.escape(names)
        if kind == 'counterpart':
            header += ' — ' + html.escape(tr('legend.counterpart'))
        if more:
            header += ' ' + html.escape(tr('strip.more', count=more))
        self.header.setText(header)
        hints = {'empty': 'strip.empty', 'elsewhere': 'strip.elsewhere', 'loading': 'viewer.loading'}
        self.hint.setText(tr(hints.get(kind, 'strip.empty')))
        self.hint.setVisible(not crops)
        self.crops.set_pixmaps([pixmap for _, pixmap in crops])
        self.crops.setVisible(bool(crops))


class ReadingStrip(QFrame):
    """Two rows, left witness above right witness, in a vertical scroll area
    (several selected lines may not fit the height chosen for the strip)."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFrameShape(QFrame.Shape.StyledPanel)
        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setFrameShape(QFrame.Shape.NoFrame)
        self.scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        content = QWidget()
        layout = QVBoxLayout(content)
        layout.setContentsMargins(6, 4, 6, 4)
        layout.setSpacing(8)
        self.rows = [StripRow(), StripRow()]
        for row in self.rows:
            layout.addWidget(row)
        layout.addStretch(1)
        self.scroll.setWidget(content)
        outer.addWidget(self.scroll)
        self.setMinimumHeight(60)

    def refresh(self, sides):
        """*sides*: ``(witness_id, panel)`` for the left and right witness."""
        for row, (witness_id, panel) in zip(self.rows, sides):
            kind, crops, more = panel.reading_lines()
            row.show_lines(witness_id, kind, crops, more)
