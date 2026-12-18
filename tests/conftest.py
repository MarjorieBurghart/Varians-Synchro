"""Fenêtres encore ouvertes à la fin des tests : libérées avant l'arrêt de Python.

À l'arrêt de l'interpréteur, PySide détruit les fenêtres que Python garde
encore (``PySide::destroyQCoreApplication``). Selon l'ordre de ce passage,
la destruction d'une fenêtre pouvait toucher un objet déjà libéré : la suite
réussissait, puis le processus s'arrêtait sur une erreur de segmentation
(``QObject::~QObject``), une fois sur huit environ — un échec de la CI.

Les tests libèrent les fenêtres qu'ils ouvrent ; ce filet libère, par le
mécanisme ordinaire de Qt (``deleteLater``), celles qui resteraient. Rien
n'est montré ni demandé : ``closeEvent`` n'est pas appelé.

Le journal des erreurs d'un test (``error_log``, ouvert par ``gui.main``)
va dans un dossier temporaire, jamais dans celui de l'utilisateur, et il est
refermé après le test.
"""
import gc
import sys

import pytest


@pytest.fixture(autouse=True)
def _isolated_error_log(tmp_path_factory, monkeypatch):
    monkeypatch.setenv('VARIANS_SYNCHRO_LOG_DIR', str(tmp_path_factory.getbasetemp() / 'journal-des-erreurs'))
    yield
    error_log = sys.modules.get('varians_synchro.error_log')
    if error_log is not None:
        error_log.uninstall()


@pytest.fixture(autouse=True)
def _settings_in_a_temporary_file(tmp_path_factory, monkeypatch):
    """Les réglages retenus par les fenêtres (``ui_widgets.app_settings``,
    par exemple la disposition de la fenêtre de synchronisation) vont dans
    un fichier propre à chaque test, jamais dans ceux de l'utilisateur."""
    try:
        from PySide6.QtCore import QSettings
        from varians_synchro import ui_widgets
    except ImportError:
        yield
        return
    path = str(tmp_path_factory.mktemp('reglages') / 'Varians-Synchro.ini')
    monkeypatch.setattr(ui_widgets, 'app_settings', lambda: QSettings(path, QSettings.Format.IniFormat))
    yield


@pytest.fixture(autouse=True)
def _shortcuts_of_windows_and_linux(monkeypatch):
    """Les raccourcis de Windows et Linux pour tous les tests, même sous
    macOS (CI) : ``test_mac_shortcuts_qt.py`` vérifie ceux du Mac."""
    from varians_synchro import shortcuts
    monkeypatch.setattr(shortcuts, 'PLATFORM', 'linux')


def pytest_sessionfinish(session, exitstatus):
    if 'PySide6.QtWidgets' not in sys.modules:
        return
    from PySide6.QtCore import QCoreApplication, QEvent
    from PySide6.QtWidgets import QApplication
    app = QApplication.instance()
    if app is None:
        return
    for _ in range(3):
        widgets = QApplication.topLevelWidgets()
        if not widgets:
            break
        for widget in widgets:
            widget.hide()
            widget.deleteLater()
        QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
        gc.collect()
