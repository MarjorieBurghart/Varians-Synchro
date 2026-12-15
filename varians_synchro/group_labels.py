"""Noms courts des lignes d'un groupe, pour la liste des groupes (V0.8.6.3).

La liste des groupes est dans un panneau étroit, à droite des images. Une
entrée y nommait chaque ligne (« BSB Clm 14713 2v:45, BSB Clm 14713 2v:46
↔ … ») et tenait rarement sur une ligne. Les lignes consécutives d'une même
page y sont désormais regroupées (« BSB Clm 14713 2v:45–46 ») ; l'entrée
garde le texte complet dans sa bulle d'aide. Sans Qt."""
from __future__ import annotations


def compact_line_names(lines, ids, missing):
    """Les noms des lignes *ids*, dans leur ordre, les lignes consécutives
    d'une même page regroupées : « 2v:45–47, 3r:1 ».

    *lines* associe à chaque identifiant de ligne ``(page, rang)`` ; une
    ligne absente de *lines* (modifiée depuis) est nommée *missing* et
    n'est jamais regroupée. Aucune ligne : « ∅ »."""
    runs = []                     # [page, premier rang, dernier rang] ou [None, nom, None]
    for uid in ids:
        known = lines.get(uid)
        if known is None:
            runs.append([None, missing, None])
            continue
        page, ordinal = known
        last = runs[-1] if runs else None
        if last and last[0] == page and last[2] + 1 == ordinal:
            last[2] = ordinal
        else:
            runs.append([page, ordinal, ordinal])
    names = []
    for page, first, end in runs:
        if page is None:
            names.append(first)
        elif first == end:
            names.append(f'{page}:{first}')
        else:
            names.append(f'{page}:{first}–{end}')
    return ', '.join(names) or '∅'
