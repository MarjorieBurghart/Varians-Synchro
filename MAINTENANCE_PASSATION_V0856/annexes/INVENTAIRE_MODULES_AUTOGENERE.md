# Inventaire technique généré automatiquement (code v0.8.6.4)

Génération reproductible : `python tools/generate_module_inventory.py` depuis la racine.
Inspection statique AST : **aucun module applicatif n’est importé ni exécuté**.
Les numéros de ligne sont ceux de **cette livraison uniquement**.

**61 fichiers Python** dans `varians_synchro/` (dont `__init__.py`).

## `varians_synchro/__init__.py` (3 lignes)
**Dépendances internes observées** : `core`
Pas de fonction ou classe déclarée au premier niveau.

## `varians_synchro/alignment.py` (164 lignes)
**Objet (docstring source)** : Manual physical-line alignments, independent of editorial XML (v0.3). Sessions store rich links; the legacy Varians JSON is an export projection. The application NEVER edits source TEI/ALTO files.
**Dépendances internes observées** : `imaging`, `physical_alignment`
**Fonctions au premier niveau** : `base_key` (l.16), `get_base_lines` (l.21), `target_lines` (l.32), `create_session` (l.51), `_indices` (l.69), `add_link` (l.76), `remove_link` (l.102), `export_varians` (l.108)

## `varians_synchro/alto_geometry.py` (164 lignes)
**Objet (docstring source)** : ALTO physical-line polygon geometry (pure Python, no Qt dependency). PERO and other HTR engines may describe a sloping text line using <TextLine><Shape><Polygon POINTS="x,y ..."/></Shape></TextLine>. The TextLine HPOS/VPOS/WIDTH/HEIGHT attributes are only an axis-aligned *envelope*, which can overlap neighbouring lines even when the polygons don't. This module never changes the source file or the persistent line identifiers. For projects imported before polygons were stored, original ALTO files are consulted on demand and cached; if missing, original bounding boxes remain.
**Dépendances internes observées** : `imaging`, `page_xml`
**Fonctions au premier niveau** : `parse_alto_points` (l.22), `_local_name` (l.49), `textline_polygon` (l.53), `_source_geometry` (l.66), `_cached_source_geometry` (l.83), `page_line_polygons` (l.87), `polygon_contains` (l.145)

## `varians_synchro/app_icon.py` (46 lignes)
**Objet (docstring source)** : Icône de l'application : le logo de Varians-Synchro. Les images de ``icons/`` (à côté de ``run.py``) sont produites à partir du logo (``logo/*.psd``) par ``tools/generate_icons.py``. Ce module ne charge PySide6 qu'à l'appel d'``application_icon`` : il s'importe sans Qt.
**Fonctions au premier niveau** : `icon_files` (l.17), `application_icon` (l.22), `use_own_taskbar_entry` (l.33)

## `varians_synchro/automatic.py` (189 lignes)
**Objet (docstring source)** : Conservative, offline, deterministic TEI/HTR line alignment proposals. No generative AI or source modification. Only unassigned intervals are eligible. The sequence matcher detects shared textual spans, projects matched character intervals to physical lines, and NEVER labels interpolation as verified.
**Dépendances internes observées** : `alignment`, `errors`
**Fonctions au premier niveau** : `_kept` (l.22), `normalize` (l.29), `_concatenate` (l.44), `_free_spans` (l.54), `propose_alignment` (l.62), `apply_proposals` (l.170)

## `varians_synchro/bulk_binding.py` (204 lignes)
**Objet (docstring source)** : Conservative batch page↔ALTO/PAGE proposals and atomic confirmation. Strong matches use explicit XML imageFilename / unique filename stems. The ordinal fallback is ALWAYS labeled as provisional and requires user approval. No matching operation modifies page order, line IDs or source data.
**Dépendances internes observées** : `errors`, `page_order`, `reading_stream`
**Fonctions au premier niveau** : `_stem` (l.18), `_strong` (l.22), `_page_candidates` (l.26), `_xml_candidates` (l.36), `binding_fingerprint` (l.43), `propose_bindings` (l.61), `binding_selection_conflicts` (l.137), `apply_binding_choices` (l.171)

## `varians_synchro/core.py` (435 lignes)
**Objet (docstring source)** : Varians-Synchro: persistent inventory of documentary resources. No TEI, ALTO or remote source is ever modified by the application. Version 0.1 deliberately does not assert that page/image matches are verified.
**Dépendances internes observées** : `alto_geometry`, `errors`, `imaging`, `page_xml`, `tei_binding`, `witness_ids`
**Fonctions au premier niveau** : `new_project` (l.23), `default_mode` (l.29), `_staged_file` (l.39), `save_project` (l.62), `_is_relative_file_path` (l.107), `_map_file_paths` (l.116), `_resolve_relative_paths` (l.136), `_is_network_path` (l.149), `suspicious_paths` (l.153), `_refuse_paths` (l.178), `_with_relative_paths` (l.196), `load_project` (l.225), `validate_project` (l.245), `create_witness` (l.276), `add_image_source` (l.296), `add_alto_source` (l.304), `lname` (l.312), `inspect_line_source` (l.316), `add_line_source` (l.330), `inspect_alto` (l.335), `import_tei` (l.377), `inspect_manifest` (l.399), `diagnostic` (l.405), `check_alto_files` (l.414)

## `varians_synchro/correspondence_navigation.py` (62 lignes)
**Objet (docstring source)** : Read-only reciprocal navigation over a physical ALTO pair session. This module never changes line selection or alignment data. Links with confirmed absences have no target lines, and can be reported to the researcher without manufacturing a fictitious counterpart. Direct links only: no transitive inference and no assumption that HTR is reliable.
**Fonctions au premier niveau** : `build_pair_navigation_index` (l.11), `combined_counterparts` (l.38)

## `varians_synchro/error_log.py` (137 lignes)
**Objet (docstring source)** : Journal des erreurs de Varians-Synchro, sans Qt (comme celui de Varians). Quand quelque chose échoue chez un utilisateur, il en reste une trace, qu'il peut envoyer : le fichier ``varians-synchro.log``, dans le dossier de ``log_dir`` (bouton « Journal des erreurs » de la fenêtre d'aide, ou de la boîte « Action impossible »). Il garde au plus ``MAX_BYTES`` octets, plus ``BACKUPS`` fichiers plus anciens (``varians-synchro.log.1``, ``.2``). ``install`` (appelé au démarrage de l'interface, voir ``error_log_ui``) ouvre le journal, y écrit une ligne d'en-tête (versions de Varians-Synchro, de Python, de Qt et du système) et y note les exceptions non 
**Fonctions au premier niveau** : `log_dir` (l.49), `logger` (l.69), `installed` (l.75), `journal_path` (l.80), `install` (l.85), `uninstall` (l.111), `_excepthook` (l.125), `_thread_excepthook` (l.132)

## `varians_synchro/error_log_ui.py` (47 lignes)
**Objet (docstring source)** : Le journal des erreurs dans l'interface (voir ``error_log``). ``install_for_application`` l'ouvre au démarrage (``gui.main``), avec les versions de Varians-Synchro, de PySide6 et de Qt. ``open_log_folder`` ouvre son dossier dans le gestionnaire de fichiers du système, pour joindre ``varians-synchro.log`` à un signalement : bouton « Journal des erreurs » de la fenêtre d'aide et de la boîte « Action impossible » (``error_report``).
**Dépendances internes observées** : `core`, `i18n`, `ui_widgets`
**Fonctions au premier niveau** : `install_for_application` (l.20), `log_folder` (l.29), `open_log_folder` (l.36)

## `varians_synchro/error_report.py` (76 lignes)
**Objet (docstring source)** : Erreur imprévue dans une action de l'interface : un message à l'écran. Sans ce crochet, une exception levée dans un clic (slot Qt) n'allait qu'à la console ou au journal de démarrage : pour l'utilisateur, rien ne se passait. Le crochet garde ce comportement (le détail technique reste dans la console) et montre en plus un message, traduit quand le texte de l'erreur est connu des catalogues. Quand le journal des erreurs est ouvert (``error_log``), le message dit où le détail est noté, et un bouton « Journal des erreurs » ouvre son dossier.
**Dépendances internes observées** : `error_log_ui`, `i18n`, `ui_widgets`
**Fonctions au premier niveau** : `describe` (l.20), `show` (l.27), `install` (l.64)

## `varians_synchro/errors.py` (68 lignes)
**Objet (docstring source)** : Messages des moteurs, traduisibles. Les moteurs (sans Qt) écrivent leurs erreurs et avertissements en français : c'est le texte des journaux, des tests et de ``str(exc)``. L'interface les montre dans sa langue : - un message fixe est la valeur française d'une clé du catalogue ; ``tr(texte)`` le traduit par l'alias français ; - un message avec des valeurs (un sigle, un fichier…) est un ``Localized`` : une chaîne française qui garde sa clé et ses valeurs, pour que ``localized_text`` le traduise avec les mêmes valeurs. ``localized(ValueError, 'clé', sigle=…)`` construit l'exception ; ``localized_text(exc_ou_texte)`` donne le texte à afficher, et
**Dépendances internes observées** : `i18n`
**Classes déclarées au premier niveau** : `Localized` (l.23)
**Fonctions au premier niveau** : `_rebuild` (l.36), `localized` (l.40), `localized_text` (l.45), `_text` (l.60)

## `varians_synchro/exceptions.py` (166 lignes)
**Objet (docstring source)** : V0.7.3: safe, explicit, pair-local confirmed textual absences. No inference of omission from geometry or HTR. A selected passage in ONE witness is asserted to lack a counterpart in the other witness of this pair. Existing *uncertain automatic* groups can be partially peeled away; manual or validated groups are never silently rewritten. Preview and commit are separate, checked, all-or-nothing operations.
**Dépendances internes observées** : `physical_alignment`, `reading_stream`
**Fonctions au premier niveau** : `_digest` (l.20), `_selection` (l.25), `_runs` (l.47), `preview_confirmed_absence` (l.58), `confirm_absence` (l.94), `pair_exception_summary` (l.151)

## `varians_synchro/group_labels.py` (38 lignes)
**Objet (docstring source)** : Noms courts des lignes d'un groupe, pour la liste des groupes (V0.8.6.3). La liste des groupes est dans un panneau étroit, à droite des images. Une entrée y nommait chaque ligne (« BSB Clm 14713 2v:45, BSB Clm 14713 2v:46 ↔ … ») et tenait rarement sur une ligne. Les lignes consécutives d'une même page y sont désormais regroupées (« BSB Clm 14713 2v:45–46 ») ; l'entrée garde le texte complet dans sa bulle d'aide. Sans Qt.
**Fonctions au premier niveau** : `compact_line_names` (l.11)

## `varians_synchro/gui.py` (44 lignes)
**Objet (docstring source)** : Minimal PySide6 application shell for witness-centered Varians-Synchro. The historical V0.5 editor and its TXT interface were retired in V0.8.0. The legacy project *data* are still readable: no project migration discards older text resources or alignment sessions. The historical algorithm modules remain in the package for backwards-compatible project introspection.
**Dépendances internes observées** : `app_icon`, `error_log_ui`, `error_report`, `guided_ui`, `i18n`, `qt_lifecycle`
**Fonctions au premier niveau** : `main` (l.18)

## `varians_synchro/guided_ui.py` (23 lignes)
**Objet (docstring source)** : Point d'entrée de l'interface de Varians-Synchro. Les fenêtres sont réparties dans les modules ``ui_*`` : - ``ui_main_window`` : fenêtre principale (``GuidedWindow``) ; - ``ui_pair`` : synchronisation visuelle d'une paire de témoins ; - ``ui_pages`` : images et associations ALTO/PAGE d'un témoin ; - ``ui_batch_binding`` : association automatique par lot ; - ``ui_resources`` : ajout et modification d'un témoin ; - ``ui_tei_binding`` : liaison TEI ↔ lignes physiques ; - ``ui_reading_order``, ``ui_scope`` : ordre de lecture, périmètre ; - ``ui_widgets`` : widgets Qt qui traduisent leurs textes, ``_run_modal``. Ce module ne charge PySide6 qu'à l'
**Dépendances internes observées** : `ui_main_window`
**Fonctions au premier niveau** : `make_guided_window` (l.20)

## `varians_synchro/hd_registry.py` (160 lignes)
**Objet (docstring source)** : Durable, source-bound IIIF HD downloads linked to manuscript Canvas IDs. No network requests. The registry stores where successful downloads live; it never turns an image into a new manuscript page or replaces an IIIF source. The original ``images.json`` remains the authoritative download receipt.
**Dépendances internes observées** : `errors`, `imaging`
**Fonctions au premier niveau** : `_sha256` (l.19), `inspect_hd_folder` (l.27), `register_hd_snapshot` (l.83), `register_hd_folder` (l.91), `local_copy_plan` (l.97), `varians_remote_key` (l.135), `varians_offline_index` (l.149)

## `varians_synchro/help_search.py` (121 lignes)
**Objet (docstring source)** : Recherche dans l'aide de Varians-Synchro, sans Qt (reprise de Varians). L'aide est une longue page découpée en sections (un titre et le texte qui le suit). La recherche ne tient compte ni des accents ni de la casse, ni des signes typographiques (« ’ » vaut « ' », « » » vaut « " », une espace insécable une espace). Plusieurs mots : les sections qui les contiennent tous, dans n'importe quel ordre ; entre guillemets, l'expression exacte. Les positions sont celles du texte de l'aide (une par caractère) ; la fenêtre d'aide les passe à Qt avec ``Utf16Positions``.
**Classes déclarées au premier niveau** : `Section` (l.25), `Hit` (l.34), `Utf16Positions` (l.106)
**Fonctions au premier niveau** : `fold` (l.43), `query_terms` (l.61), `search` (l.71), `_excerpt` (l.92)

## `varians_synchro/i18n.py` (127 lignes)
**Objet (docstring source)** : Varians-Synchro localization: XML catalogs, same schema as Varians. The files ``i18n/fr.xml`` and ``i18n/en.xml`` live beside ``run.py``. All UI message values (including the French defaults) come from these files. Application state, source texts, folio labels and manuscripts are NEVER translated.
**Fonctions au premier niveau** : `_load_one` (l.23), `_parameters` (l.41), `reload_catalogs` (l.45), `available_languages` (l.73), `language_labels` (l.77), `set_language` (l.82), `get_language` (l.89), `tr` (l.93), `is_catalog_text` (l.110), `french` (l.116), `translate_template` (l.123)

## `varians_synchro/imaging.py` (432 lignes)
**Objet (docstring source)** : IIIF/local page registry, ALTO-to-page mapping, export for external HTR. Images and ALTO are immutable external inputs. An export is a temporary working copy.
**Dépendances internes observées** : `core`, `errors`, `line_scope`, `page_order`, `witness_ids`
**Classes déclarées au premier niveau** : `_HTTPOnlyRedirect` (l.22)
**Fonctions au premier niveau** : `urlopen` (l.35), `_open` (l.41), `_read_until` (l.47), `_http_bytes` (l.58), `_label` (l.71), `_first` (l.82), `parse_manifest` (l.88), `fetch_manifest` (l.127), `create_pages` (l.131), `bind_alto` (l.176), `mapped_alto_page` (l.189), `bind_line_source` (l.196), `mapped_line_page` (l.200), `suggest_alto_bindings` (l.204), `suggest_line_bindings` (l.223), `image_request_url` (l.227), `image_bytes` (l.236), `export_iiif_htr_zip` (l.246), `import_htr_results` (l.285), `iiif_hd_url` (l.331), `export_iiif_hd_images` (l.351)

## `varians_synchro/interpolation.py` (376 lignes)
**Objet (docstring source)** : Geometry-first manuscript column matching between confirmed 1:1 anchors. This module never assumes a transcription is correct. A physical ALTO column can be aligned between its first and last confirmed lines even when the ALTO reading-order list is interleaved with other columns, text lines are ragged, or OCR order contains small vertical inversions. The output is *suggestions*, not validated textual equivalence; no source or confirmed link is modified.
**Dépendances internes observées** : `automatic`, `i18n`, `physical_alignment`
**Fonctions au premier niveau** : `_bbox` (l.20), `_center_y` (l.32), `_overlap_ratio` (l.36), `_column_interval` (l.42), `_htr_similarity` (l.115), `_partition` (l.138), `_unlinked_segments` (l.204), `_anchor_row` (l.252), `suggest_between_anchors` (l.257)

## `varians_synchro/line_scope.py` (142 lignes)
**Objet (docstring source)** : Project-wide witness ALTO scope: lines excluded from the edited work. Ignored != unaligned != confirmed textual absence. Only project witness records contain ignored_line_ids; no ALTO file, source image or pair-level setting is altered. Existing projects need no migration.
**Dépendances internes observées** : `errors`, `physical_alignment`
**Fonctions au premier niveau** : `ignored_ids` (l.13), `_same_line_key` (l.17), `carried_ignored_lines` (l.21), `carry_ignored_lines` (l.50), `linked_scope_conflicts` (l.59), `update_ignored_lines` (l.73)

## `varians_synchro/overlay_filters.py` (57 lignes)
**Objet (docstring source)** : Pure, UI-independent semantics for ALTO line-overlay filtering. The source of truth is always the physical-pair alignment session. Filtering changes visibility of image frames only; it never mutates links or selected IDs. In particular, interpolated geometric links are AUTOMATIC proposals, despite not having an origin string beginning with ``automatic``.
**Fonctions au premier niveau** : `style_for_link` (l.21), `overlay_visible` (l.40)

## `varians_synchro/overlay_selection.py` (63 lignes)
**Objet (docstring source)** : Unambiguous picking of visual ALTO lines when their bounding boxes overlap. Pure geometry: no Qt dependency; remains usable in tests and on every Python platform. The imported ALTO rectangles are never changed. At a click point inside several boxes, prefer the nearest vertical centreline (and then the closest horizontal centre), rather than the arbitrary graphics-item z-order.
**Dépendances internes observées** : `alto_geometry`
**Fonctions au premier niveau** : `choose_line_at` (l.13), `choose_line_geometry` (l.42)

## `varians_synchro/page_management.py` (37 lignes)
**Objet (docstring source)** : Human page ordering; never change page identity or ALTO/PAGE associations. Only ``reading_order`` is written. The image and its XML binding stay together, including when a page is moved across a folio or an image-source boundary.
**Dépendances internes observées** : `page_order`, `reading_stream`
**Fonctions au premier niveau** : `page_ids_in_reading_order` (l.12), `commit_page_order` (l.16), `invert_page_order` (l.23), `move_page_by_id` (l.27)

## `varians_synchro/page_order.py` (65 lignes)
**Objet (docstring source)** : Documentary reading order for pages, independent of dialog import order. IIIF Canvas order is authoritative. For local images, common folio labels (e.g. f014v, 1r, 1v, 2r) or natural filename numbers are used. Mixed-source witnesses retain their source-group order; a future page-order editor may allow manual cross-group reordering. This module never renumbers page IDs.
**Fonctions au premier niveau** : `_natural` (l.16), `folio_key` (l.21), `_local_key` (l.34), `ordered_pages` (l.43)

## `varians_synchro/page_xml.py` (195 lignes)
**Objet (docstring source)** : PAGE-XML (PRImA / PAGE) parser for Varians-Synchro. Produces the same physical-line inventory as ALTO, with true PAGE TextLine Coords polygons and line-level TextEquiv/Unicode. No image/HTR processing or transformation of the source file is performed. Namespace versions are accepted by local element name, after checking the PAGE document structure.
**Dépendances internes observées** : `alto_geometry`
**Fonctions au premier niveau** : `_name` (l.18), `_direct` (l.22), `_line_text` (l.26), `_region_order` (l.48), `_own_lines` (l.85), `_baseline_points` (l.103), `_line_info` (l.122), `inspect_page_xml` (l.146)

## `varians_synchro/physical_alignment.py` (630 lignes)
**Objet (docstring source)** : Alignment between physical ALTO lines without TEI or TXT. These sessions have no editorial base: `reference_witness_id` is a reversible technical display/comparison choice, not an assertion about the edition. Original ALTO and images are never edited. Legacy TEI sessions remain separate.
**Dépendances internes observées** : `alignment`, `automatic`, `errors`, `imaging`, `line_scope`, `page_order`, `reading_stream`
**Fonctions au premier niveau** : `_now` (l.22), `_hash` (l.26), `line_uid` (l.31), `physical_lines` (l.37), `_witness` (l.70), `create_pair_session` (l.74), `pair_indices` (l.97), `link_is_stale` (l.106), `stale_link_ids` (l.122), `_revalidation_check` (l.131), `revalidate_pair_links` (l.145), `revalidate_pair_link` (l.171), `page_links_impact` (l.177), `_link_context` (l.211), `add_pair_link` (l.224), `extend_pair_link` (l.262), `detach_pair_lines` (l.336), `is_revisable_automatic` (l.396), `replace_revisable_pair_proposals` (l.408), `remove_pair_link` (l.477), `set_pair_link_states` (l.484), `pair_progress` (l.501), `verify_pair_sessions` (l.532), `suggest_htr_pair_alignment` (l.546), `apply_pair_proposals` (l.614)

## `varians_synchro/project_state.py` (35 lignes)
**Objet (docstring source)** : Reliable, UI-independent detection of project changes since the last save. The project is a JSON-serializable dictionary and nested editors mutate it in place. Comparing its persisted JSON representation catches every such mutation, without a fragile collection of per-button `dirty = True` assignments.
**Classes déclarées au premier niveau** : `ProjectChangeTracker` (l.19)
**Fonctions au premier niveau** : `project_fingerprint` (l.13)

## `varians_synchro/qt_lifecycle.py` (57 lignes)
**Objet (docstring source)** : One QApplication per process, with Spyder/IPython-friendly window lifetime. This module deliberately has no Qt dependency so lifecycle logic is unit-testable without a graphical display. `QApplication` and the main window are injected by `gui.main()` after importing PySide6.
**Fonctions au premier niveau** : `launch` (l.11)

## `varians_synchro/rapid_review.py` (117 lignes)
**Objet (docstring source)** : V0.7.2 — rapid, non-destructive human review of physical correspondences. This module never auto-validates machine suggestions. Display sorting and filtering have no effect on .vsynch storage order or Varians JSON export.
**Dépendances internes observées** : `physical_alignment`, `reading_stream`
**Fonctions au premier niveau** : `ordered_links` (l.20), `review_counts` (l.53), `pending_ids` (l.60), `following_anchor_interval` (l.64), `verify_before_review` (l.78), `validate_checked` (l.100), `suggestions_for_interval` (l.106)

## `varians_synchro/reading_stream.py` (218 lignes)
**Objet (docstring source)** : V0.7: continuous documentary reading streams and human anchor intervals. This layer never infers textual equivalence. It only orders physical lines and extracts *every active line* strictly between user-confirmed homologous anchors. No ALTO/PAGE, saved line UID, fingerprint, or existing pair link is rewritten. Overrides are stored in the documentary witness's page dictionaries: ``reading_order`` (all pages), ``reading_region_order`` (region identifiers), ``reading_line_order`` (the line UIDs of one page). The last takes precedence.
**Dépendances internes observées** : `errors`, `imaging`, `page_order`, `physical_alignment`
**Classes déclarées au premier niveau** : `ReadingOrderError` (l.19)
**Fonctions au premier niveau** : `_unique_order` (l.23), `set_page_order` (l.28), `_region` (l.37), `set_region_order` (l.41), `set_line_order` (l.62), `reset_page_line_order` (l.72), `rebind_page` (l.79), `page_regions` (l.102), `reading_stream` (l.108), `anchor_intervals` (l.151)

## `varians_synchro/reading_strip.py` (57 lignes)
**Objet (docstring source)** : Bande de lecture de la fenêtre de synchronisation (V0.8.6.3, étape 2), partie sans Qt. Sous les deux pages, la bande montre en grand, pour chaque témoin, les lignes à lire : celles qui sont sélectionnées sur la page affichée ; à défaut, ses lignes correspondantes (montrées en rose) ; à défaut, rien. Les pages restent entières au-dessus, pour se repérer et sélectionner ; la bande sert à lire. Chaque ligne est découpée dans l'image de la page, lue en pleine résolution, avec une marge pour les hampes et les hastes.
**Fonctions au premier niveau** : `lines_to_show` (l.21), `crop_box` (l.42)

## `varians_synchro/residual_alignment.py` (288 lignes)
**Objet (docstring source)** : Conservative second-pass suggestions for orphan physical manuscript lines. The *existing* partner link is expanded only after a separate preview/commit. This is not a transcription or a claim that texts match: a neighbouring line may carry an omission or addition. Never auto-extend a human/validated link. PAGE and ALTO share the physical_lines interface; neither source is modified.
**Dépendances internes observées** : `physical_alignment`
**Fonctions au premier niveau** : `_box` (l.17), `_cy` (l.28), `_overlap` (l.32), `_same_column` (l.37), `_local_pitch` (l.41), `_linked_info` (l.55), `_nearest_group` (l.80), `suggest_residual_extensions` (l.115), `apply_residual_extensions` (l.221)

## `varians_synchro/resource_removal.py` (156 lignes)
**Objet (docstring source)** : Retirer un témoin ou une ressource enregistrée (sans Qt). Le retrait se calcule sur une copie du projet, puis remplace le projet d'un bloc (tout ou rien) ; ``removal_impact`` en donne les conséquences avant que l'utilisateur confirme. Règles : - un fichier ALTO/PAGE retiré libère les pages qui lui étaient associées ; une source d'images retirée emporte ses pages ; - les groupes qui touchent des lignes disparues sont gardés : ils deviennent périmés (``physical_alignment.link_is_stale``), exclus des calculs et de l'export, et l'utilisateur les dissocie ensuite ; - retirer un témoin retire ses synchronisations et ses éditions TEI ; le témoin piv
**Dépendances internes observées** : `imaging`, `line_scope`, `physical_alignment`, `varians_export`
**Fonctions au premier niveau** : `_witness` (l.27), `_line_ids` (l.34), `_drop_resource` (l.38), `_drop_witness` (l.81), `_staged` (l.96), `removal_impact` (l.105), `_replace` (l.142), `remove_resource` (l.148), `remove_witness` (l.154)

## `varians_synchro/resource_workflow.py` (164 lignes)
**Objet (docstring source)** : Witness-centered project resources, with non-destructive staged import. The physical-line alignment model is deliberately not touched. Source files are only inspected, never rewritten. GUI dialogs collect selections first; ``apply_witness_draft`` commits them as one coherent project change.
**Dépendances internes observées** : `core`, `errors`, `imaging`, `page_order`, `tei_binding`
**Fonctions au premier niveau** : `_local_key` (l.22), `_manifest_key` (l.26), `_xml_kind` (l.31), `store_tei_reference` (l.38), `set_project_pivot` (l.63), `unavailable_manifests` (l.69), `resource_summary` (l.75), `apply_witness_draft` (l.88)

## `varians_synchro/review.py` (96 lignes)
**Objet (docstring source)** : Review policy and batch operations for line alignment sessions (v0.5). Confidence is a heuristic matching score, NEVER a scholarly verification. All operations preserve immutable link identity and never modify source files.
**Dépendances internes observées** : `alignment`
**Fonctions au premier niveau** : `configure_session` (l.13), `prepare_proposals` (l.22), `bulk_set_state` (l.44), `session_progress` (l.65), `project_progress` (l.93)

## `varians_synchro/selection_policy.py` (40 lignes)
**Objet (docstring source)** : Pure cross-folio line selection rules shared by manuscript and text clicks. Selection is transient visual UI state, never written to .vsynch or used by the matching algorithm itself. All UIDs belong to one witness; the caller supplies the already validated documentary reading order, including ignored lines.
**Fonctions au premier niveau** : `update_line_selection` (l.10)

## `varians_synchro/self_test.py` (208 lignes)
**Objet (docstring source)** : Vérification d'une installation de Varians-Synchro. ``Varians-Synchro --self-test RAPPORT.json`` (ou ``python run.py --self-test RAPPORT.json``) contrôle, sans réseau : - ``translations`` : les sept catalogues de l'interface, mêmes clés, chacun lisible dans sa langue ; - ``help`` : l'aide dans les sept langues ; - ``resources`` : les icônes et le projet d'exemple (``demo_local_ALTO``) ; - ``project`` : le projet d'exemple ouvert, ses fichiers ALTO retrouvés, puis enregistré, sur une copie (l'exemple livré n'est jamais modifié) ; - ``alignment`` : une synchronisation A ↔ B, un groupe, puis « Exporter JSON pour Varians » et « Créer un projet Va
**Dépendances internes observées** : `app_icon`, `core`, `i18n`, `physical_alignment`, `project_state`, `ui_main_window`, `varians_export`, `varians_project_export`
**Fonctions au premier niveau** : `frozen` (l.42), `_data_folder` (l.47), `_translations` (l.54), `_help` (l.80), `_resources` (l.88), `_project` (l.98), `_alignment` (l.115), `_window` (l.134), `run` (l.165)

## `varians_synchro/shortcuts.py` (135 lignes)
**Objet (docstring source)** : Raccourcis clavier selon le système (V0.8.6.3), sans Qt, comme dans Varians. Sur macOS, Qt fait de « Ctrl » la touche ⌘ (Commande) : « Ctrl+S » y est ⌘S. Restent deux difficultés, que ce module règle : - les touches F1 à F12 demandent la touche fn sur la plupart des Mac, et certains portables n'en ont pas : l'aide (F1), la recherche dans l'aide (F3, Maj+F3), le parcours des groupes à vérifier (F8, Maj+F8) et le mode concentration (F11) reçoivent un équivalent (⌘?, ⌘G et ⇧⌘G, ⌘↓ et ⌘↑, ⇧⌘F) ; - ⌥ + lettre y tape un caractère (⌥V : « √ ») : « Valider et suivant » (Alt+V) reçoit ⌥⌘V. ``sequences(action)`` donne les séquences d'une action, au for
**Fonctions au premier niveau** : `is_mac` (l.45), `sequences` (l.49), `_canonical` (l.77), `_mac_text` (l.91), `_replace` (l.101), `display` (l.109), `display_html` (l.121)

## `varians_synchro/spyder_launch.py` (82 lignes)
**Objet (docstring source)** : Safe Spyder entrypoint: start the Qt GUI in a separate Python process. No Qt imports are permitted here. A single Spyder kernel may load a different Qt binding or platform plugin; creating Qt widgets in that same native process can terminate the kernel without raising a Python exception.
**Fonctions au premier niveau** : `in_spyder_kernel` (l.20), `isolated_environment` (l.42), `log_directory` (l.53), `launch_isolated` (l.63)

## `varians_synchro/tei_binding.py` (283 lignes)
**Objet (docstring source)** : Safe, witness-specific TEI extraction and explicit TEI↔physical line bindings. TEI is read only. Bindings are *not* witness-to-witness correspondence links. No '<lb/>' without the exact target @edRef is silently assigned. Unresolved apparatus readings block bulk linking, never fabricate witness text.
**Dépendances internes observées** : `errors`, `reading_stream`, `witness_ids`
**Fonctions au premier niveau** : `_local` (l.24), `_refs` (l.28), `_digest` (l.32), `_stamp` (l.36), `extract_witness_tei` (l.41), `_resource` (l.158), `preview_tei_binding` (l.168), `apply_tei_binding` (l.208), `refresh_tei_source` (l.228), `tei_binding_status` (l.249), `linked_tei_texts` (l.265)

## `varians_synchro/tei_visual.py` (159 lignes)
**Objet (docstring source)** : Read-only visual review model for TEI↔physical-line proposals. This module deliberately has no PySide6 dependency. It never changes project sources, correspondence groups, TEI bindings, or the TEI XML. All coordinates are expressed in the XML page coordinate system, then projected to the actual image/IIIF Canvas dimensions for fetching and rendering.
**Dépendances internes observées** : `alto_geometry`, `imaging`, `physical_alignment`, `reading_stream`
**Fonctions au premier niveau** : `_positive` (l.17), `review_pairs` (l.27), `line_preview_descriptor` (l.35), `fetch_preview_bytes` (l.126), `render_transform` (l.133)

## `varians_synchro/textual_progress.py` (342 lignes)
**Objet (docstring source)** : V0.7.1: linear, multi-folio text-quantity alignment between human anchors. The two streams are *declared homologous by the editor*: this module never tries to prove equivalence through geometry or OCR. Weight-based cuts are only *tentative* estimates of manuscript line segmentation. No source, existing link, line UID, or TEI is changed by previewing. Protected links (manual / validated / absence) form immutable obstacles. Automatic groups may be recalculated after explicit confirmation with the existing atomic writer.
**Dépendances internes observées** : `physical_alignment`, `reading_stream`
**Fonctions au premier niveau** : `_chars` (l.23), `_length` (l.28), `_weights` (l.48), `_cumulative` (l.107), `_partition` (l.116), `_method` (l.164), `_segments` (l.172), `suggest_textual_progress` (l.268)

## `varians_synchro/ui_batch_binding.py` (212 lignes)
**Objet (docstring source)** : Fenêtre « Associer automatiquement les images et les ALTO/PAGE » : propositions par lot, que l’utilisateur peut modifier.
**Dépendances internes observées** : `bulk_binding`, `errors`, `i18n`, `ui_widgets`
**Classes déclarées au premier niveau** : `ProtectedBindingComboBox` (l.14), `BatchBindingDialog` (l.26)

## `varians_synchro/ui_help.py` (293 lignes)
**Objet (docstring source)** : Aide intégrée de Varians-Synchro : le guide ``help/<langue>.html`` affiché dans une fenêtre du logiciel (et non plus un fichier ouvert par une autre application). La fenêtre n'est pas modale : on lit l'aide en travaillant. ``open_help`` en garde une par fenêtre parente ; ouverte depuis la fenêtre de synchronisation (elle-même modale), elle en est l'enfant et reste donc utilisable. Recherche reprise de Varians (``help_search``) : un champ (Ctrl+F), la liste des sections qui contiennent tous les mots, avec un extrait, et les occurrences surlignées, parcourues par ◀ ▶ (F3, Maj+F3). Le sommaire, fait de liens, n'est pas une section.
**Dépendances internes observées** : `error_log_ui`, `errors`, `help_search`, `i18n`, `shortcuts`, `ui_widgets`
**Classes déclarées au premier niveau** : `HelpDialog` (l.42)
**Fonctions au premier niveau** : `help_path` (l.32), `open_help` (l.275)

## `varians_synchro/ui_main_window.py` (729 lignes)
**Objet (docstring source)** : Fenêtre principale de Varians-Synchro : projet et témoins, pages, synchronisation, avancement et exports.
**Dépendances internes observées** : `core`, `errors`, `i18n`, `physical_alignment`, `project_state`, `resource_workflow`, `tei_binding`, `ui_batch_binding`, `ui_help`, `ui_pages`, `ui_pair`, `ui_resources`, `ui_scope`, `ui_tei_binding`, `ui_widgets`, `validation`, `varians_export`, `varians_project_export`
**Classes déclarées au premier niveau** : `_PairList` (l.29), `GuidedWindow` (l.46)

## `varians_synchro/ui_pages.py` (608 lignes)
**Objet (docstring source)** : Fenêtre « Images et associations ALTO/PAGE » d’un témoin : ordre des pages, association des XML, copies HD et export pour une HTR.
**Dépendances internes observées** : `errors`, `hd_registry`, `i18n`, `imaging`, `page_management`, `page_order`, `physical_alignment`, `reading_stream`, `ui_batch_binding`, `ui_widgets`, `viewer`
**Classes déclarées au premier niveau** : `DraggablePagesList` (l.27), `HDDownloadThread` (l.40), `HTRExportThread` (l.77), `PagesDialog` (l.102)

## `varians_synchro/ui_pair.py` (1277 lignes)
**Objet (docstring source)** : Fenêtre « Synchronisation visuelle entre témoins » : groupes de lignes de deux témoins, propositions, révision rapide et revalidation.
**Dépendances internes observées** : `correspondence_navigation`, `errors`, `exceptions`, `group_labels`, `i18n`, `interpolation`, `line_scope`, `overlay_filters`, `physical_alignment`, `rapid_review`, `reading_stream`, `residual_alignment`, `shortcuts`, `tei_binding`, `textual_progress`, `ui_proposals`, `ui_reading_order`, `ui_reading_strip`, `ui_widgets`, `viewer`
**Classes déclarées au premier niveau** : `PairDialog` (l.98)
**Fonctions au premier niveau** : `pair_window_size` (l.39), `_beside` (l.68), `_toggle` (l.79), `_flowing` (l.89)

## `varians_synchro/ui_proposals.py` (88 lignes)
**Objet (docstring source)** : Fenêtre où l'on choisit, parmi des propositions calculées, celles à enregistrer ; outils communs aux fenêtres de propositions de la synchronisation (HTR–HTR, progression textuelle, interpolation géométrique, lignes résiduelles). La fenêtre ne fait que montrer et sélectionner : chaque appelant garde ses vérifications, ses confirmations et son enregistrement (``add_buttons``).
**Dépendances internes observées** : `physical_alignment`, `ui_widgets`
**Classes déclarées au premier niveau** : `ProposalReviewDialog` (l.43)
**Fonctions au premier niveau** : `line_names` (l.16), `named` (l.21), `replaced_machine_groups` (l.26), `ask` (l.36)

## `varians_synchro/ui_reading_order.py` (185 lignes)
**Objet (docstring source)** : Fenêtre « Ordre de lecture » : pages, régions et lignes d’un témoin.
**Dépendances internes observées** : `errors`, `i18n`, `imaging`, `page_order`, `reading_stream`, `ui_widgets`
**Classes déclarées au premier niveau** : `ReadingOrderDialog` (l.15)

## `varians_synchro/ui_reading_strip.py` (132 lignes)
**Objet (docstring source)** : Bande de lecture de la fenêtre de synchronisation (V0.8.6.3, étape 2). Sous les deux pages, sur toute leur largeur : en haut les lignes à lire du témoin de gauche, en dessous celles du témoin de droite (la sélection, à défaut les correspondantes en rose ; voir ``reading_strip``). Chaque ligne est découpée dans l'image de la page, lue en pleine résolution, et affichée à la largeur de la bande : une ligne qui mesure une quinzaine de pixels de haut sur une page entière en mesure plusieurs dizaines ici.
**Dépendances internes observées** : `i18n`, `ui_widgets`
**Classes déclarées au premier niveau** : `LineCropsView` (l.21), `StripRow` (l.63), `ReadingStrip` (l.103)

## `varians_synchro/ui_resources.py` (473 lignes)
**Objet (docstring source)** : Fenêtre « Ajouter un témoin… » / « Modifier le témoin et ses ressources » : sigle, images, XML, TEI et Manifests IIIF, appliqués d’un bloc.
**Dépendances internes observées** : `errors`, `i18n`, `reading_stream`, `resource_removal`, `resource_workflow`, `ui_batch_binding`, `ui_widgets`
**Classes déclarées au premier niveau** : `_ManifestFetcher` (l.18), `WitnessResourceDialog` (l.35)

## `varians_synchro/ui_scope.py` (88 lignes)
**Objet (docstring source)** : Fenêtre « Périmètre » : lignes d’un témoin exclues de l’étude.
**Dépendances internes observées** : `errors`, `i18n`, `line_scope`, `ui_widgets`, `viewer`
**Classes déclarées au premier niveau** : `SingleWitnessScopeDialog` (l.14)

## `varians_synchro/ui_tei_binding.py` (449 lignes)
**Objet (docstring source)** : Fenêtre « Liaison TEI ↔ lignes physiques » : contrôle visuel d’une ligne TEI sur l’image, sur un brouillon du projet.
**Dépendances internes observées** : `errors`, `i18n`, `tei_binding`, `tei_visual`, `ui_widgets`, `viewer`
**Classes déclarées au premier niveau** : `TEILineFetchThread` (l.23), `TEIReviewCard` (l.39), `TEIPhysicalBindingDialog` (l.164)

## `varians_synchro/ui_widgets.py` (534 lignes)
**Objet (docstring source)** : Widgets Qt qui traduisent leurs textes, ouverture modale d'une fenêtre et appels différés liés à une fenêtre. Les fenêtres de l'interface utilisent ces classes à la place de celles de PySide6 : un texte passé à ``QLabel``, ``setWindowTitle`` ou ``QMessageBox.warning`` est une clé de traduction (ou un texte français connu des catalogues) et s'affiche dans la langue choisie. Sous macOS, deux comportements de Qt sont compensés ici : le titre d'une boîte de message, que Qt n'y affiche pas, en devient le message principal (``set_alert_texts``) ; Entrée ouvre l'élément choisi d'une liste, ce que Qt n'y fait pas (``_ReturnOpens``).
**Dépendances internes observées** : `i18n`, `shortcuts`
**Classes déclarées au premier niveau** : `FlowLayout` (l.202), `QLabel` (l.310), `QPushButton` (l.326), `_ReturnOpens` (l.340), `QListWidget` (l.357), `QComboBox` (l.365), `QTabWidget` (l.372), `QTreeWidget` (l.377), `QDialog` (l.385), `QMainWindow` (l.443), `QMessageBox` (l.495), `QInputDialog` (l.516), `QFileDialog` (l.525)
**Fonctions au premier niveau** : `_run_modal` (l.31), `call_soon` (l.43), `start_detached` (l.62), `install_qt_translation` (l.103), `fit_to_screen` (l.125), `_stop_detached_threads` (l.138), `_text_format` (l.144), `plain_tip` (l.155), `page_image_reader_ok` (l.167), `decode_page_image` (l.172), `app_settings` (l.184), `system_shortcut` (l.192), `on_macos` (l.335), `title_of` (l.451), `set_alert_texts` (l.457), `message_box` (l.473), `_answer` (l.486)

## `varians_synchro/validation.py` (193 lignes)
**Objet (docstring source)** : Read-only V0.7.4 preflight for documentary streams and physical pairs. The audit NEVER repairs historical links, guesses an omission, or modifies data. Warnings may reflect unavailable external resources on a different workstation. Hard errors mark contradictions that must not be silently treated as reliable.
**Dépendances internes observées** : `core`, `page_xml`, `physical_alignment`, `reading_stream`, `tei_binding`, `varians_export`
**Fonctions au premier niveau** : `_item` (l.17), `_read_otherwise` (l.26), `audit_project` (l.47)

## `varians_synchro/varians_export.py` (473 lignes)
**Objet (docstring source)** : Export physical-line sessions to the Varians alignment JSON schema. The files follow the alignment format ALIGNMENT_FORMAT, version ALIGNMENT_FORMAT_VERSION; compatibility rests on that format, not on a Varians release number. Opening the exported project in the latest published Varians release is checked by tests/test_varians_094_compat.py (the real Varians code reads it), on every push and every week. Lines are written in the witness's reading order (reading_stream). One explicit technical reference witness is used for these export files. This DOES NOT magically create an editorial TEI line mapping. The TEI XML <lb/> line IDs must still be 
**Dépendances internes observées** : `core`, `errors`, `imaging`, `page_order`, `physical_alignment`, `reading_stream`, `witness_ids`
**Fonctions au premier niveau** : `_get_witness` (l.41), `_image_block` (l.45), `_build_witness_cache` (l.62), `_line_fingerprint` (l.116), `_shared_pero_uuid` (l.123), `_safe_same_segmentation_after_format_change` (l.136), `_reference_health` (l.166), `witness_file_names` (l.178), `links_kept_by_uuid_continuity` (l.196), `_pair_for_base` (l.222), `make_varians_alignments` (l.230), `inspect_varians_export` (l.325), `verify_export_payloads` (l.372), `export_varians_alignments` (l.416)

## `varians_synchro/varians_project_export.py` (379 lignes)
**Objet (docstring source)** : Build a directly openable Varians project.xml bundle from Synchro resources. Target syntax: Varians's documented teiManuscriptProject format with one TEI edition. This is a physical mapping export; it does NOT assert that line links have been reconciled with TEI <lb/> unless the editor independently confirms it. The caller must run a final integration test against their installed Varians.
**Dépendances internes observées** : `core`, `errors`, `hd_registry`, `tei_binding`, `varians_export`, `witness_ids`
**Fonctions au premier niveau** : `_varians_safe_id` (l.34), `_source_path` (l.39), `_relative_or_absolute` (l.46), `_cache_varians_manifest` (l.52), `blank_tei_edition` (l.101), `export_varians_project` (l.146)

## `varians_synchro/viewer.py` (929 lignes)
**Objet (docstring source)** : Reusable manuscript page viewer with clickable ALTO overlay. Images can be IIIF or local. Full physical lines are the interaction unit; HTR is supplementary and never needed for visual selection. A 4200px-wide IIIF request provides useful magnification without downloading all canvases.
**Dépendances internes observées** : `alto_geometry`, `errors`, `i18n`, `imaging`, `overlay_filters`, `overlay_selection`, `page_order`, `physical_alignment`, `reading_stream`, `reading_strip`, `selection_policy`, `ui_widgets`
**Classes déclarées au premier niveau** : `OneLineFirstLabel` (l.59), `LegendSwatch` (l.72), `FetchThread` (l.91), `ZoomableGraphicsView` (l.118), `ClickableLine` (l.191), `WitnessLineList` (l.260), `LineImagePanel` (l.282), `PageViewer` (l.912)
**Fonctions au premier niveau** : `line_style` (l.49)

## `varians_synchro/witness_ids.py` (69 lignes)
**Objet (docstring source)** : Sigle d'un témoin et identifiant XML que Varians en tire. Varians-Synchro garde le sigle saisi comme identifiant du témoin (il entre dans l'identifiant de chaque ligne et ne change donc jamais). Varians, lui, a besoin d'un ``xml:id`` (NCName) : quand le sigle n'en est pas un, il en tire un par :func:`witness_id_for_siglum` et garde le sigle pour l'affichage (``siglum`` dans project.xml, ``<idno type="siglum">`` dans la TEI). Cette règle est celle de Varians (module ``witness_ids``, V0.9.2.8.2), reprise à l'identique : les exports nomment les témoins et leurs fichiers comme Varians les nommerait (« BnF lat. 123 » → « BnF_lat._123 »). Module sa
**Fonctions au premier niveau** : `_in` (l.30), `_start_char` (l.35), `_name_char` (l.39), `is_xml_id` (l.43), `witness_id_for_siglum` (l.48), `file_key` (l.60), `is_reserved_on_windows` (l.67)

## Attention à la lecture

Les méthodes des classes (notamment celles des fenêtres `ui_*`), les fonctions de tests et les importations dynamiques ne sont pas détaillés ici. Cette liste est **un point d’entrée**, pas une analyse d’appels complète. Les dépendances proviennent d’une inspection syntaxique (AST) et peuvent inclure des chemins conditionnels. Pour les contrats, consulter les chapitres métiers du dossier.
