# Cartographie mainteneur : responsabilités, composants et points d'entrée

**Inventaire exact des symboles :** `annexes/INVENTAIRE_MODULES_AUTOGENERE.md` (généré par analyse statique du code et reproductible). Livraison v0.8.5.6 d'origine : **37 fichiers Python dans `varians_synchro`**, dont `__init__.py` ; **54 fichiers `tests/test_*.py`** (l'inventaire annexé suit l'état courant du code).

## Vue des modules fonctionnels

| Groupe | Modules | Fonctions et décisions clés |
|---|---|---|
| Application | `gui`, `guided_ui`, `ui_*`, `viewer`, `qt_lifecycle`, `app_icon`, `ui_help`, `help_search`, `error_report`, `error_log_ui`, `spyder_launch` | Shell PySide6, fenêtres, sélection, images, icône, erreurs imprévues, journal des erreurs dans l'interface, processus Spyder |
| Projet, ressources | `core`, `project_state`, `resource_workflow`, `bulk_binding` | Format `.vsynch`, sauvegarde/backup, témoins, ressources, liaisons page↔XML |
| Pages et géométries | `imaging`, `page_xml`, `alto_geometry`, `hd_registry`, `page_order`, `page_management` | IIIF, ALTO/PAGE, polygones, copies HD, folios |
| Lignes et correspondances | `physical_alignment`, `reading_stream`, `line_scope`, `correspondence_navigation`, `group_labels`, `reading_strip`, `selection_policy`, `overlay_selection`, `overlay_filters` | UID, flux physique, groupes, exclusion, navigation et surlignages |
| Algorithmes | `automatic`, `textual_progress`, `interpolation`, `residual_alignment`, `rapid_review`, `review`, `exceptions` | Propositions HTR, progression, corrections, validation, absences |
| Édition TEI | `tei_binding`, `tei_visual`, `alignment` | Extraction et rattachement TEI, preview, alignement historique |
| Export et vérification | `varians_export`, `varians_project_export`, `validation` | Deux niveaux de JSON, projet Varians, audit |
| Traduction | `i18n`, `shortcuts` | Chargement de sept catalogues XML, placeholders, changement de langue ; raccourcis selon le système (équivalents du Mac, raccourcis des textes et de l'aide écrits à la manière du Mac), sans Qt |
| Erreurs | `errors`, `error_log` | Messages des moteurs traduisibles (`Localized`, `localized_text`) ; journal des erreurs sans Qt (`varians-synchro.log`) : exceptions non rattrapées, erreurs montrées, Manifest IIIF sans réponse |

## Points d'entrée depuis la racine

| Script | Exécution attendue | Effets |
|---|---|---|
| `run.py` | GUI normale ou lancement isolé Spyder ; `--self-test RAPPORT.json` | Lance l'application (ou la vérification d'une installation, `varians_synchro/self_test.py`) ; Qt requis ; point d'entrée de la version prête à l'emploi |
| `packaging/` | Version prête à l'emploi (PyInstaller) | `varians_synchro.spec` (recette), `build.py` (construction, vérification, archive), LISEZMOI ×7, licences ; voir `packaging/LISEZMOI.md` |
| `start_windows.bat`, `start_unix.sh` | Raccourcis locaux | Sélection de l'interpréteur, lancement `run.py` |
| `start_isolated.py` | Démarrage isolé pour dépannage | Lance une instance de l'application dans autre processus |
| `audit_vsynch.py` | `python audit_vsynch.py projet.vsynch [--base Mu]` | Audit sans écrire le projet |
| `recette_v085.py` | `python recette_v085.py projet.vsynch [--base Mu]` | Contrôles complets sans écrire le projet ; rapport éventuel |
| `exporter_json_varians.py` | `python exporter_json_varians.py projet.vsynch --base Mu --output DOSSIER` | Publie JSON et rapport dans dossier vide |
| `verifier_base_keys_json.py` | `python verifier_base_keys_json.py fichier.json` | Examen local d'un export JSON |
| `creer_demo.py` | Voir `--help` / lecture du script | Données de démonstration ; peut écrire des fichiers |
| `diagnostic_spyder.py`, `diagnostic_flux_lecture.py` | Diagnostic ponctuel | Contrôles d'environnement / lecture ; étudier options avant usage |
| `tools/generate_module_inventory.py` | `python tools/generate_module_inventory.py` | Régénère l'inventaire AST du présent dossier |
| `tools/check_maintenance.py` | `python tools/check_maintenance.py` | Vérifie dossier, liens internes, catalogues et inventaire AST |

## Points d'attention pour une refactorisation

`guided_ui.make_guided_window()` charge PySide6 et rend la fenêtre principale ; les fenêtres sont dans les modules `ui_*`, une par module, et s'importent directement :

| Module | Fenêtre |
|---|---|
| `ui_main_window` | fenêtre principale `GuidedWindow` (projet, pages, synchronisation, avancement, exports) |
| `ui_pair` | `PairDialog` : synchronisation visuelle d'une paire de témoins (environ 950 lignes ; constructeur en méthodes `_build_*`) |
| `ui_proposals` | `ProposalReviewDialog` : fenêtre commune des propositions (HTR–HTR, progression textuelle, interpolation géométrique, lignes résiduelles) ; `line_names`, `replaced_machine_groups` |
| `ui_pages` | `PagesDialog` : images et associations ALTO/PAGE, copies HD, export HTR |
| `ui_batch_binding` | `BatchBindingDialog` : association automatique par lot |
| `ui_resources` | `WitnessResourceDialog` : ajout et modification d'un témoin |
| `ui_tei_binding` | `TEIPhysicalBindingDialog` : liaison TEI ↔ lignes physiques |
| `ui_reading_order`, `ui_scope` | ordre de lecture ; périmètre physique d'un témoin |
| `ui_reading_strip` | `ReadingStrip` : bande de lecture de la fenêtre de synchronisation (lignes à lire en grand, sous les pages) |
| `ui_widgets` | widgets Qt qui traduisent leurs textes (`QLabel`, `QMessageBox`…), `_run_modal`, `FlowLayout` (commandes en rangée qui passent à la ligne, V0.8.6.3) et `app_settings` (réglages retenus, redirigés par les tests) |

Les fenêtres utilisent les widgets de `ui_widgets` à la place de ceux de PySide6 : un texte qui leur est passé est traduit. Un test qui remplace une boîte de dialogue (`QMessageBox.question`…) remplace la méthode de la classe de `ui_widgets`. Le module `viewer.py` définit plusieurs classes Qt. `alignment.py` est une couche historique TEI conservée ; ne pas la supprimer tant que des projets antérieurs la nécessitent. L'exportateur `varians_project_export.py` n'est **pas** un simple wrapper de `varians_export.py` : il prépare également XML projet, TEI copiée, cache IIIF et ressources sous contraintes propres.

**Pour un changement donné**, identifier (1) contrat persistant, (2) branche métier, (3) appel GUI, (4) validations, (5) exports dépendants, (6) tests ; ne pas modifier un seul module en supposant que le flux s'y termine.
