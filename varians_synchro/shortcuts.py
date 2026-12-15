"""Raccourcis clavier selon le système (V0.8.6.3), sans Qt, comme dans Varians.

Sur macOS, Qt fait de « Ctrl » la touche ⌘ (Commande) : « Ctrl+S » y est ⌘S.
Restent deux difficultés, que ce module règle :

- les touches F1 à F12 demandent la touche fn sur la plupart des Mac, et
  certains portables n'en ont pas : l'aide (F1), la recherche dans l'aide
  (F3, Maj+F3), le parcours des groupes à vérifier (F8, Maj+F8) et le mode
  concentration (F11) reçoivent un équivalent (⌘?, ⌘G et ⇧⌘G, ⌘↓ et ⌘↑, ⇧⌘F) ;
- ⌥ + lettre y tape un caractère (⌥V : « √ ») : « Valider et suivant »
  (Alt+V) reçoit ⌥⌘V.

``sequences(action)`` donne les séquences d'une action, au format portable
de ``QKeySequence`` (« Ctrl » = ⌘ sous macOS, « Meta » = ⌃) : sous macOS,
l'équivalent d'abord, la touche d'avant ensuite ; ailleurs, celles d'avant.
``display(texte)`` et ``display_html(html)`` écrivent les raccourcis d'un
texte de l'interface ou de l'aide pour le système : sous macOS, avec les
symboles ⌃ ⌥ ⇧ ⌘ dans l'ordre d'Apple et les équivalents Mac, quelle que
soit la langue (« Maj+F8 », « Strg+Eingabe », « Ctrl+Invio »…) ; ailleurs,
tels quels.
"""
from __future__ import annotations

import re
import sys

# Système visé ; les tests le changent pour vérifier les règles de macOS.
PLATFORM = sys.platform

# Action : (séquences ailleurs, séquences sous macOS).
ACTIONS: dict[str, tuple[tuple[str, ...], tuple[str, ...]]] = {
    'help': (('F1',), ('Ctrl+?', 'F1')),
    'find_next': (('F3',), ('Ctrl+G', 'F3')),
    'find_previous': (('Shift+F3',), ('Ctrl+Shift+G', 'Shift+F3')),
    'review_next': (('F8',), ('Ctrl+Down', 'F8')),
    'review_previous': (('Shift+F8',), ('Ctrl+Up', 'Shift+F8')),
    'validate_next': (('Alt+V',), ('Ctrl+Alt+V', 'Alt+V')),
    # Mode concentration de la fenêtre de synchronisation : F11 montre le
    # bureau sous macOS ; ⇧⌘F plutôt que ⌃⌘F, que le système peut prendre
    # pour le plein écran de la fenêtre principale.
    'focus_mode': (('F11',), ('Ctrl+Shift+F', 'F11')),
}


def is_mac(platform: str | None = None) -> bool:
    return (platform or PLATFORM) == 'darwin'


def sequences(action: str, platform: str | None = None) -> tuple[str, ...]:
    """Les séquences de *action* (``ACTIONS``) pour le système."""
    default, mac = ACTIONS[action]
    return mac if is_mac(platform) else default


# --- Raccourcis écrits dans les textes ---------------------------------------------

# Sous macOS, l'équivalent écrit d'un raccourci d'ailleurs : la première
# séquence Mac de chaque action dont le raccourci change.
_MAC_EQUIVALENT = {default[0]: mac[0] for default, mac in ACTIONS.values() if default[0] != mac[0]}

_MODIFIERS = {'Ctrl': 'Ctrl', 'Strg': 'Ctrl', 'Shift': 'Shift', 'Maj': 'Shift', 'Umschalt': 'Shift',
              'Maiusc': 'Shift', 'Alt': 'Alt'}
_ARROWS = {'←': 'Left', '→': 'Right', '↑': 'Up', '↓': 'Down'}
# La touche Entrée, telle que l'écrivent les sept langues de l'interface.
_RETURN = ('Entrée', 'Enter', 'Eingabe', 'Invio', 'Return')
_CLICK = ('clic', 'click', 'Klick', 'kliknutí', 'щелчок', 'クリック')
_KEY = (r'F1[0-2](?!\d)|F[1-9](?!\d)|(?:' + '|'.join(_RETURN) + r')(?!\w)|' + '|'.join(_CLICK)
        + r'|[A-Z0-9?←→↑↓](?![A-Za-z0-9])')
_SHORTCUT = re.compile(
    r'(?<![\w+])(?:(?P<mods>(?:(?:' + '|'.join(_MODIFIERS) + r')\s*\+\s*)+)(?P<key>' + _KEY + r')'
    r'|(?P<fkey>F1[0-2]|F[1-9])(?![\w]))')
# Ordre d'Apple : Contrôle, Option, Maj, Commande.
_SYMBOLS = (('Meta', '⌃'), ('Alt', '⌥'), ('Shift', '⇧'), ('Ctrl', '⌘'))
_KEY_SYMBOLS = {'Left': '←', 'Right': '→', 'Up': '↑', 'Down': '↓', 'Return': '↩'}


def _canonical(mods: str, key: str) -> tuple[str, str]:
    """``("Ctrl+Shift+A", mot)`` : la séquence portable d'un raccourci écrit,
    et le mot de la touche quand c'en est un (« clic »)."""
    names = {_MODIFIERS[m.strip()] for m in mods.split('+') if m.strip()}
    word = key if key in _CLICK else ''
    if key in _RETURN:
        key = 'Return'
    elif key in _CLICK:
        key = 'Click'
    key = _ARROWS.get(key, key)
    order = [name for name in ('Ctrl', 'Alt', 'Shift') if name in names]
    return '+'.join(order + [key]), word


def _mac_text(sequence: str, word: str) -> str:
    parts = sequence.split('+')
    key = parts[-1] if not sequence.endswith('++') else '+'
    mods = set(parts[:-1])
    symbols = ''.join(symbol for name, symbol in _SYMBOLS if name in mods)
    if word:
        return f'{symbols} {word}'
    return symbols + _KEY_SYMBOLS.get(key, key)


def _replace(match: re.Match) -> str:
    if match.group('fkey'):
        sequence, word = match.group('fkey'), ''
    else:
        sequence, word = _canonical(match.group('mods'), match.group('key'))
    return _mac_text(_MAC_EQUIVALENT.get(sequence, sequence), word)


def display(text: str, platform: str | None = None) -> str:
    """*text* avec ses raccourcis écrits pour le système (voir le module)."""
    if not text or not is_mac(platform):
        return text
    return _SHORTCUT.sub(_replace, text)


_TAG = re.compile(r'(<[^>]*>)')
_KBD = re.compile(r'<kbd\b[^>]*>$')
_MODIFIER_SYMBOLS = dict(_SYMBOLS)


def display_html(html: str, platform: str | None = None) -> str:
    """``display`` sur le texte d'une page HTML, hors des balises et de leurs
    attributs. Sous macOS, un modificateur seul dans ``<kbd>`` (l'aide écrit
    « <kbd>Ctrl</kbd>+clic ») prend aussi son symbole : ⌘, ⇧, ⌥."""
    if not html or not is_mac(platform):
        return html
    parts = _TAG.split(html)
    for index, part in enumerate(parts):
        if part.startswith('<'):
            continue
        if index and _KBD.match(parts[index - 1]) and part.strip() in _MODIFIERS:
            parts[index] = part.replace(part.strip(), _MODIFIER_SYMBOLS[_MODIFIERS[part.strip()]])
        else:
            parts[index] = display(part, platform)
    return ''.join(parts)
