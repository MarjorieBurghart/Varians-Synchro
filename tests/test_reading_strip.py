"""Bande de lecture (V0.8.6.3, étape 2), partie sans Qt : quelles lignes de
chaque témoin montrer en grand, et quel cadre découper dans l'image.

Sous les deux pages, la bande montre, pour chaque témoin, les lignes
sélectionnées de la page affichée ; à défaut, ses lignes correspondantes
(en rose) ; à défaut, rien. Chaque ligne est découpée dans l'image en
pleine résolution, avec une marge pour les hampes et les hastes."""
from varians_synchro.reading_strip import MAX_LINES, crop_box, lines_to_show

PAGE = ['A::p1::1', 'A::p1::2', 'A::p1::3', 'A::p1::4']


def test_the_selected_lines_of_the_page_come_first():
    kind, ids, more = lines_to_show(['A::p1::3', 'A::p1::1'], {'A::p1::2'}, PAGE)
    assert kind == 'selected' and ids == ['A::p1::1', 'A::p1::3'] and more == 0


def test_without_selection_the_counterparts_are_shown():
    kind, ids, more = lines_to_show([], {'A::p1::4', 'A::p1::2'}, PAGE)
    assert kind == 'counterpart' and ids == ['A::p1::2', 'A::p1::4'] and more == 0


def test_a_selection_on_another_page_is_said_rather_than_hidden():
    kind, ids, _more = lines_to_show(['A::p2::1'], set(), PAGE)
    assert kind == 'elsewhere' and ids == []


def test_a_selection_on_another_page_gives_way_to_the_counterparts_of_this_page():
    kind, ids, _more = lines_to_show(['A::p2::1'], {'A::p1::3'}, PAGE)
    assert kind == 'counterpart' and ids == ['A::p1::3']


def test_nothing_to_show():
    assert lines_to_show([], set(), PAGE) == ('empty', [], 0)


def test_a_long_selection_is_cut_and_counted():
    page = [f'A::p1::{i}' for i in range(1, 20)]
    kind, ids, more = lines_to_show(page, set(), page)
    assert kind == 'selected' and ids == page[:MAX_LINES] and more == len(page) - MAX_LINES


def test_the_crop_keeps_a_margin_for_ascenders_and_descenders():
    x, y, w, h = crop_box(100, 200, 800, 40, 2000, 3000)
    assert y < 200 and y + h > 240                 # marge au-dessus et au-dessous
    assert h >= 40 * 1.5                           # au moins un quart de ligne de chaque côté
    assert x < 100 and x + w > 900


def test_the_crop_stays_inside_the_image():
    x, y, w, h = crop_box(5, 3, 600, 40, 610, 45)
    assert (x, y) == (0, 0) and x + w <= 610 and y + h <= 45


def test_an_empty_line_gives_no_crop():
    assert crop_box(10, 10, 0, 20, 100, 100) is None
    assert crop_box(10, 10, 20, 0, 100, 100) is None
    assert crop_box(200, 10, 20, 20, 100, 100) is None          # hors de l'image
