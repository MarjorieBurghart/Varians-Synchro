"""Noms courts des lignes d'un groupe (V0.8.6.3) : la liste des groupes, dans
un panneau latéral étroit, regroupe les lignes consécutives d'une même page
(« 2v:45–46 » plutôt que « 2v:45, 2v:46 »). Le texte complet reste dans la
bulle d'aide de l'entrée."""
from varians_synchro.group_labels import compact_line_names

LINES = {'a': ('BSB Clm 14713 2v', 45), 'b': ('BSB Clm 14713 2v', 46), 'c': ('BSB Clm 14713 2v', 47),
         'd': ('BSB Clm 14713 2v', 49), 'e': ('BSB Clm 14713 3r', 1), 'f': ('BSB Clm 14713 3r', 2)}


def test_consecutive_lines_of_a_page_become_a_range():
    assert compact_line_names(LINES, ['a', 'b'], '?') == 'BSB Clm 14713 2v:45–46'
    assert compact_line_names(LINES, ['a', 'b', 'c'], '?') == 'BSB Clm 14713 2v:45–47'


def test_a_gap_or_a_new_page_starts_a_new_name():
    assert compact_line_names(LINES, ['a', 'b', 'd'], '?') == 'BSB Clm 14713 2v:45–46, BSB Clm 14713 2v:49'
    assert (compact_line_names(LINES, ['c', 'e', 'f'], '?')
            == 'BSB Clm 14713 2v:47, BSB Clm 14713 3r:1–2')


def test_a_single_line_keeps_its_name():
    assert compact_line_names(LINES, ['d'], '?') == 'BSB Clm 14713 2v:49'


def test_the_order_of_the_group_is_kept():
    assert compact_line_names(LINES, ['e', 'a'], '?') == 'BSB Clm 14713 3r:1, BSB Clm 14713 2v:45'


def test_an_unknown_line_is_named_and_never_merged():
    assert compact_line_names(LINES, ['a', 'x', 'b'], 'ligne modifiée') == (
        'BSB Clm 14713 2v:45, ligne modifiée, BSB Clm 14713 2v:46')
    assert compact_line_names(LINES, ['x', 'y'], 'ligne modifiée') == 'ligne modifiée, ligne modifiée'


def test_no_line_is_the_empty_set():
    assert compact_line_names(LINES, [], '?') == '∅'
