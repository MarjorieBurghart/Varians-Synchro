"""Bande de lecture de la fenêtre de synchronisation (V0.8.6.3, étape 2),
partie sans Qt.

Sous les deux pages, la bande montre en grand, pour chaque témoin, les
lignes à lire : celles qui sont sélectionnées sur la page affichée ; à
défaut, ses lignes correspondantes (montrées en rose) ; à défaut, rien.
Les pages restent entières au-dessus, pour se repérer et sélectionner ; la
bande sert à lire. Chaque ligne est découpée dans l'image de la page, lue
en pleine résolution, avec une marge pour les hampes et les hastes."""
from __future__ import annotations

# Lignes montrées par témoin ; au-delà, la bande dit combien il en reste.
MAX_LINES = 6
# Marge autour du cadre ALTO/PAGE d'une ligne, en part de sa hauteur
# (verticalement) et de sa largeur (horizontalement) : les cadres de ligne
# coupent souvent les hampes, les hastes et les signes suscrits.
VERTICAL_MARGIN = .3
HORIZONTAL_MARGIN = .01


def lines_to_show(selected, counterparts, page_lines, limit=MAX_LINES):
    """``(sorte, lignes, reste)`` : les lignes d'un témoin à montrer.

    *selected* : sa sélection, sur toutes ses pages ; *counterparts* : ses
    lignes correspondantes (en rose) ; *page_lines* : les lignes de la page
    affichée, dans l'ordre de la page. Sortes : ``selected``,
    ``counterpart``, ``elsewhere`` (lignes sélectionnées sur une autre page
    seulement, rien en rose ici) et ``empty``. Les lignes suivent l'ordre de
    la page ; *reste* compte celles que *limit* laisse de côté."""
    chosen = set(selected)
    on_page = [uid for uid in page_lines if uid in chosen]
    kind = 'selected'
    if not on_page:
        pink = set(counterparts)
        on_page = [uid for uid in page_lines if uid in pink]
        kind = 'counterpart'
    if not on_page:
        return ('elsewhere' if chosen else 'empty'), [], 0
    return kind, on_page[:limit], max(0, len(on_page) - limit)


def crop_box(x, y, width, height, image_width, image_height,
             vertical=VERTICAL_MARGIN, horizontal=HORIZONTAL_MARGIN):
    """Le cadre à découper pour une ligne de cadre (*x*, *y*, *width*,
    *height*), marges comprises, dans une image de *image_width* ×
    *image_height* pixels : ``(x, y, largeur, hauteur)`` en pixels entiers,
    ou ``None`` pour une ligne vide ou hors de l'image."""
    if width <= 0 or height <= 0:
        return None
    dx, dy = width * horizontal, height * vertical
    left = max(0, int(x - dx))
    top = max(0, int(y - dy))
    right = min(image_width, int(round(x + width + dx)))
    bottom = min(image_height, int(round(y + height + dy)))
    if right <= left or bottom <= top:
        return None
    return left, top, right - left, bottom - top
