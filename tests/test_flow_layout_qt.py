"""Rangées de commandes qui passent à la ligne (``FlowLayout``, V0.8.6.3).

La fenêtre de synchronisation range ses commandes en rangées : la barre du
haut, celle de chaque témoin, le panneau de révision. Sur un grand écran,
chaque rangée tient sur une ligne ; sur un portable, en allemand ou en
russe, elle passe sur deux plutôt que de couper ou de cacher des boutons.
La hauteur prise est alors celle des lignes réellement occupées."""
from __future__ import annotations

import pytest
pytest.importorskip('PySide6')
from PySide6.QtCore import QCoreApplication
from PySide6.QtWidgets import QApplication, QPushButton, QVBoxLayout, QWidget

from varians_synchro.ui_widgets import FlowLayout


@pytest.fixture(scope='module')
def app():
    return QApplication.instance() or QApplication([])


def _row(count=6, text='Commande'):
    host = QWidget()
    outer = QVBoxLayout(host)
    flow = FlowLayout()
    outer.addLayout(flow)
    buttons = [QPushButton(f'{text} {i}') for i in range(count)]
    for button in buttons:
        flow.addWidget(button)
    outer.addStretch(1)
    return host, flow, buttons


def _rows(buttons):
    return len({button.y() for button in buttons if button.isVisible()})


def test_the_commands_share_one_row_when_there_is_room(app):
    host, flow, buttons = _row()
    host.resize(sum(b.sizeHint().width() for b in buttons) + 200, 200)
    host.show()
    QCoreApplication.processEvents()
    try:
        assert _rows(buttons) == 1
        assert [b.x() for b in buttons] == sorted(b.x() for b in buttons)
        assert flow.heightForWidth(host.width()) <= max(b.sizeHint().height() for b in buttons) + 2
    finally:
        host.deleteLater()


def test_the_commands_go_to_a_second_row_rather_than_being_cut(app):
    host, flow, buttons = _row()
    one_row = sum(b.sizeHint().width() for b in buttons)
    host.resize(one_row // 2 + 40, 300)
    host.show()
    QCoreApplication.processEvents()
    try:
        assert _rows(buttons) >= 2
        for button in buttons:                                  # aucun bouton coupé ni caché
            assert button.isVisible()
            assert button.width() >= button.sizeHint().width()
            assert 0 <= button.x() and button.geometry().right() < host.width()
        height = max(b.sizeHint().height() for b in buttons)
        assert flow.heightForWidth(host.width()) >= 2 * height
    finally:
        host.deleteLater()


def test_a_hidden_command_leaves_no_gap(app):
    host, _flow, buttons = _row(3)
    host.resize(800, 200)
    host.show()
    buttons[1].hide()
    QCoreApplication.processEvents()
    try:
        gap = buttons[2].x() - buttons[0].geometry().right()
        assert gap < buttons[1].sizeHint().width()
    finally:
        host.deleteLater()


def test_the_narrowest_width_is_that_of_the_widest_command(app):
    host, flow, buttons = _row(4)
    widest = max(b.minimumSizeHint().width() for b in buttons)
    assert flow.minimumSize().width() <= widest + 2
    assert flow.sizeHint().width() >= sum(b.sizeHint().width() for b in buttons)
    host.deleteLater()
