## Non publié

- Windows : `Varians-Synchro.exe` porte son nom et sa version (ressource VERSIONINFO : nom du produit, version du produit et du fichier, nom de fichier d'origine, licence), qu'exige la signature par SignPath ; la construction refuse l'archive Windows si l'exécutable ne les porte pas (`packaging/windows_version.py`, `packaging/build.py`).

## V0.8.6.5 — licence libre et politique de signature (29/12/2026)

- Licence : Varians-Synchro est un logiciel libre, distribué sous la licence GNU GPL, version 3 ou (au choix) toute version ultérieure. Le texte est à la racine du dépôt (`LICENSE`, que GitHub reconnaît) et dans le dossier `licences` des archives ; le README, les sept LISEZMOI des archives et l'aide (« Installer et lancer ») le disent, dans les sept langues. Une licence approuvée par l'OSI permet de demander la signature gratuite de SignPath Foundation (plus d'avertissement « Windows a protégé votre ordinateur ») ; la GPL figure aussi parmi les licences autorisées pour le code des administrations françaises. Les composants livrés gardent leur propre licence.
- Politique de signature (« Code signing policy », `docs/CODE_SIGNING_POLICY.md`), condition de la signature gratuite de SignPath Foundation : ce qui est signé (le programme Windows des versions prêtes à l'emploi), les rôles (Marjorie Burghart, seule personne de l'équipe, relit et fusionne les PR proposées par un assistant IA et approuve chaque signature) et la confidentialité (le réseau ne sert qu'aux manifestes et images IIIF dont l'utilisateur donne l'adresse). Le README y renvoie. Rien n'est encore signé : la demande à SignPath reste à faire.
- Version 0.8.6.5 (`core.VERSION`).

## V0.8.6.4 — fenêtre de synchronisation : les manuscrits d'abord (16/12/2026)

- Fenêtre de synchronisation, les manuscrits d'abord (étape 1) : une capture de l'interface anglaise (0.8.6.2) montrait les deux images sur 14 % de la hauteur de la fenêtre ; il fallait zoomer pour lire l'écriture. Une seule barre en haut réunit les commandes de la fenêtre (actions, menus, cadres visibles, recherche dans le texte TEI) ; elle passe sur deux rangées plutôt que de cacher un bouton. La vue textuelle est un bouton à bascule (plus d'onglets). Au-dessus de chaque image, une seule rangée : page, zoom et un menu « Affichage » (texte HTR, cadres des lignes, repères discrets) ; sous l'image restent l'état de l'image, le nombre de lignes sélectionnées et « Effacer sélection ». La vérification, la liste des groupes, la légende des couleurs (en échantillons, toujours visible) et l'état de la synchronisation sont dans un panneau à droite des images, qu'on élargit en tirant son bord ou qu'on masque (bouton « Vérification ») ; la liste y est bien plus haute (au moins un quart de la fenêtre au lieu de 50 pixels, soit deux à quatre groupes), les lignes consécutives d'une page regroupées (« 2v:45–47 »), l'entrée complète en bulle d'aide. Mode concentration (bouton « Concentration », F11, ⇧⌘F sous macOS) : les images seules sur tout l'écran (fenêtre agrandie sous macOS), une barre étroite pour associer, dissocier, passer d'un groupe à l'autre et valider ; Échap rend la fenêtre telle qu'elle était. La fenêtre s'ouvre à 96 % de la largeur de l'écran (1 170 pixels au plus jusque-là). Mesuré sans écran à 1 168 × 768 pixels (la fenêtre de la capture) : images de 661 pixels de haut (86 %) au lieu de 366 avant cette étape. Aide (« La fenêtre de synchronisation », « Raccourcis ») et dix-huit nouveaux textes dans les sept langues.
- Fenêtre de synchronisation, bande de lecture (étape 2) : même sur l'essentiel de la fenêtre, une page entière montre ses lignes en petit. Sous les deux pages, sur toute leur largeur, la bande montre en grand les lignes à lire : en haut celles du témoin de gauche, en dessous celles de droite ; pour chaque témoin, ses lignes sélectionnées sur la page affichée, à défaut ses lignes correspondantes (en rose), six au plus. Chaque ligne est découpée dans l'image lue en pleine résolution, avec une marge pour les hampes et les hastes, et affichée à la largeur de la bande. Sa hauteur se règle par un séparateur (environ un quart de la hauteur au départ) ; le bouton « Bande de lecture » la masque ; elle reste en mode concentration. Mesuré sans écran à 1 311 × 740 pixels : pages 55 % de la hauteur, bande 23 %. Aide et cinq nouveaux textes dans les sept langues.
- Fenêtre de synchronisation, option « Superposés » (proposition 4) : selon le manuscrit, les témoins côte à côte ou l'un au-dessus de l'autre. Pour une page à une colonne et à longues lignes, le bouton « Superposés » met le témoin de gauche en haut, celui de droite en dessous, chacun sur toute la largeur, sa page ajustée à la largeur : l'écriture environ deux fois plus grande qu'en page entière ; on fait défiler la page, et une correspondante est amenée en vue à la même échelle. Le choix est retenu d'une ouverture à l'autre. Les boutons d'affichage de la barre sont plus étroits ; la barre tient sur deux rangées sur un écran de 1 536 pixels, trois sur un écran de 1 366 avec les polices de Windows. Aide et deux nouveaux textes dans les sept langues.
- Version 0.8.6.4 (`core.VERSION`).

## V0.8.6.3 — écritures non latines, macOS, terminologie pivot (15/12/2026)

- Écritures non latines : la comparaison du texte reconnu (alignement automatique d'après le HTR, ressemblance des groupes entre deux repères) ne gardait que les lettres a à z et les chiffres ; l'arabe, l'hébreu, le grec, le cyrillique, le chinois et le japonais y devenaient vides, et ces propositions ne voyaient rien. Elle garde maintenant les lettres et les chiffres de toutes les écritures, sans signes diacritiques (accents, voyelles arabes et hébraïques, iota souscrit, dakuten) ni tatwil, formes de pleine et demi-chasse ramenées à la forme simple ; æ et œ valent ae et oe ; u/v et i/j restent confondus (`automatic.normalize`). La proposition par quantité de texte comptait déjà les lettres de toutes les écritures. L'écriture verticale (colonnes lues de droite à gauche) reste à traiter pour la proposition géométrique entre repères (voir « Risques et limites »).
- Raccourcis sous macOS, comme dans Varians : les touches de fonction demandent fn sur la plupart des Mac, et ⌥ suivi d'une lettre y tape un caractère. L'aide s'ouvre aussi par ⌘?, la recherche dans l'aide passe d'une occurrence à l'autre par ⌘G et ⇧⌘G, les groupes à vérifier se parcourent par ⌘↓ et ⌘↑, « Valider et suivant » se fait par ⌥⌘V ; les touches d'avant marchent toujours. Sous macOS, l'interface et l'aide écrivent les raccourcis à la manière du Mac (⇧⌘A, ⌘↩, ⌘ clic…), dans les sept langues ; une note de l'aide (« Raccourcis ») et le LISEZMOI l'expliquent. Sous Windows et Linux, rien ne change (`shortcuts.py`, sans Qt ; `ui_widgets.system_shortcut`).
- Fenêtre de synchronisation sur un portable : sous macOS, les deux images pouvaient être réduites à une bande de quelques pixels, les boutons du zoom coupés (capture d'une utilisatrice, qui ne voyait pas les manuscrits à aligner). La fenêtre s'ouvre désormais à 92 % de la hauteur de l'écran (740 pixels au plus jusque-là) ; les commandes prennent moins de hauteur sans élargir la fenêtre (moins de 1 280 pixels avec les polices de Windows, dans les sept langues) : « Cadres visibles » à côté des menus « Autres opérations » et « Périmètre », consigne sous la légende des couleurs, deux rangées de commandes par témoin au lieu de trois (« Effacer sélection » à côté du choix de la page, nombre de lignes sélectionnées à côté de la ligne d'état), rappel « molette : zoom ; glisser : déplacer » dans la bulle d'aide de l'image ; la consigne du bas, qui répétait les bulles d'aide d'« Associer » et « Dissocier », est retirée. La zone de vérification et la liste des groupes sont sous un séparateur, à leur hauteur minimale au départ ; l'image a une hauteur minimale (150 pixels). « Adapter » garde la page entière quand la fenêtre change de taille, jusqu'au prochain zoom : agrandir la fenêtre agrandit l'image. Mesuré sans écran avec les mesures de macOS, pour une fenêtre de 740 pixels de haut : 189 pixels d'image au lieu de 13 (338 au lieu de 146 avec les mesures de Windows et Linux) ; la fenêtre s'ouvrant plus haute sur un écran de portable, l'image y gagne encore. Aide (« La fenêtre de synchronisation ») dans les sept langues.
- Terminologie : le témoin sur lequel les autres sont alignés s'appelle « pivot » partout, dans les sept langues, comme dans Varians. Deux messages d'erreur parlaient de « témoin de base » ou de « la base » (français, italien), terme qui désigne en philologie le manuscrit dont l'édition suit le texte ; plusieurs traductions disaient « texte de référence », « référence technique », « témoin de référence » (anglais, allemand, italien, tchèque, japonais, parfois russe) ; l'aide disait « témoin de référence ». Un test le vérifie dans les catalogues et dans l'aide.
- Version 0.8.6.3 (`core.VERSION`).

## V0.8.6.2 — compatibilité avec Varians fondée sur le format (15/11/2026)

- Compatibilité avec Varians fondée sur le format, et non plus sur un numéro de Varians : le `project.xml` exporté est au format `teiManuscriptProject` en version 1 (celui qu'écrit Varians pour un nouveau projet), les synchronisations au format `tei-manuscript-alignment` en version 1 ; `RAPPORT_EXPORT_VARIANS.txt` cite ces formats au lieu d'une version de Varians. La CI ouvre le projet exporté avec la dernière version publiée de Varians (son résumé dit laquelle), à chaque envoi et chaque lundi, ou avec la version demandée en lançant le workflow à la main ; un test vérifie que Varians écrit toujours le même format de `project.xml`. Une nouvelle version de Varians ne demande donc plus de modifier Varians-Synchro, tant que le format ne change pas. Vérifié avec Varians 0.9.4.7.
- Version 0.8.6.2 (`core.VERSION`).

## V0.8.6.1 — macOS, Varians 0.9.4.6, journal des erreurs (13/11/2026)

- macOS : le titre des boîtes de message, que Qt n'y affiche pas (« Fichier introuvable », « Projet modifié »…), en devient le message principal, le texte passant dessous, comme une alerte du Mac ; Entrée ouvre l'élément choisi d'une liste (page, fiche d'un témoin, lien de la synchronisation), ce que Qt n'y faisait pas, comme le dit l'aide.
- Journal des erreurs, comme dans Varians : quand quelque chose échoue, il en reste une trace à joindre à un signalement, le fichier `varians-synchro.log` (`%LOCALAPPDATA%\Varians-Synchro\logs` sous Windows, `~/Library/Logs/Varians-Synchro` sous macOS, `~/.local/state/varians-synchro/logs` sous Linux ; 1 Mo, plus deux fichiers plus anciens). Il reçoit les erreurs imprévues avec leur pile d'appels, les erreurs montrées à l'écran et les Manifests IIIF qui n'ont pas répondu, avec les versions du logiciel, de Python, de Qt et du système ; jamais le texte des transcriptions. La boîte « Action impossible » dit où le détail est noté, et son bouton « Journal des erreurs » ouvre le dossier, comme celui de la fenêtre d'aide. Textes et aide (« Fichiers, sauvegardes et dépannage ») dans les sept langues.
- Export du projet pour Varians vérifié avec Varians 0.9.4.6 (la CI le récupère ; `VARIANS_REF`) : le projet exporté s'ouvre avec le vrai code de Varians et, désormais, dans sa vraie fenêtre (sans écran ni réseau), avec ses témoins, l'édition dans l'éditeur et aucune boîte. La version vérifiée (`VARIANS_VERIFIED_VERSION`) est citée par `RAPPORT_EXPORT_VARIANS.txt` ; un test la compare à celle de la CI.
- Versions testées des dépendances : `constraints.txt` fixe PySide6 (6.12.0), pytest, lxml et Saxon (tests de compatibilité avec Varians) et les outils de construction des archives ; les tests de GitHub Actions et le workflow « Binaries » installent ces versions (`-c constraints.txt`). Une nouvelle version de PySide6 ne change plus une release sans qu'on l'ait voulu.
- Vérification du code par ruff, comme pour Varians (`ruff.toml` : règles minimales, qui ne visent que de vrais défauts ; pas de style) ; la CI la lance avant les tests. Défauts corrigés : `tools/check_maintenance.py` s'arrêtait sur une erreur au lieu de dire « Catalogue absent : fr » ; deux fonctions créées dans une boucle d'un test voyaient la variable de la dernière itération ; 63 imports et 18 variables inutilisés retirés (sans changement de comportement : une lecture qui vérifie la référence d'une session est gardée).
- CI : la suite des tests passe aussi sous macOS ; un test bloqué ne retient plus le job (30 minutes au plus, pile d'appels au-delà de 5 minutes), les tests en échec sont nommés en fin de passe.
- Version 0.8.6.1 (`core.VERSION`).

## V0.8.6.0 — version prête à l'emploi (04/11/2026)

- Version prête à l'emploi, sans Python à installer, comme pour Varians : une archive par système (Windows x64, macOS Apple Silicon et Intel, Linux x64), construite par PyInstaller (`packaging/`) et jointe automatiquement à chaque release publiée par le workflow « Binaries », avec son empreinte SHA-256. À côté du programme : le LISEZMOI dans les sept langues (installation et premier lancement d'un logiciel non signé, premier essai, mise à jour, vérification, composants), les textes des licences et le projet d'exemple `demo_local_ALTO`. L'aide (« Présentation → Installer et lancer », sept langues) et le README l'expliquent.
- `Varians-Synchro --self-test RAPPORT.json` (avec Python : `python run.py --self-test RAPPORT.json`) vérifie une installation en quelques secondes, sans réseau : traductions, aide, ressources, projet d'exemple ouvert et enregistré sur une copie, une synchronisation et ses deux exports vers Varians, fenêtre principale. Chaque archive est vérifiée ainsi sur son système, fenêtre comprise, avant d'être publiée.
- Version 0.8.6.0 (`core.VERSION`) ; le contrôle de maintenance lit la version dans le code.

Depuis V0.8.5.6, jusque-là non publié :

- Dépôt GitHub : CI Linux et Windows, empreintes SHA remplacées par l’historique Git.
- Export du projet pour Varians vérifié en l’ouvrant avec le vrai code de Varians 0.9.4.0 ; ordre de lecture corrigé et lignes hors périmètre respectés.
- Projet Varians pré-renseigné sans édition TEI du pivot : plus de refus ; le projet reçoit la TEI vide que Varians crée pour une nouvelle transcription, et les messages indiquent comment y préparer les `<pb/>` et `<lb/>` du pivot dans Varians (« Paramètres du projet »).
- Correspondances périmées après une nouvelle segmentation : avertissement avant de changer le XML d’une page, marque dans la liste, exclusion des calculs, revalidation.
- Retrait d'une ressource enregistrée (dossier d'images, Manifest IIIF, fichier ALTO/PAGE, édition TEI) dans la fiche du témoin, et du témoin lui-même (« Retirer le témoin… ») : le logiciel dit d'abord ce que le retrait entraîne ; les groupes qui touchaient des lignes retirées sont gardés, marqués périmés ; le témoin pivot ne peut pas être retiré ; aucun fichier n'est supprimé du disque.
- Interface : barre de progression du téléchargement HD, fenêtres libérées après fermeture, export HTR hors du fil de l’interface avec annulation, erreurs imprévues affichées, « Annuler » de la liaison TEI sans effet sur le projet, appels différés (vignettes, ordre des pages, visionneuse) abandonnés avec leur fenêtre, fenêtre « Propositions HTR–HTR » : bouton « Enregistrer la sélection » (au lieu de « Conserver la sélection », trompeur sans présélection), boutons « Tout / Rien », sélection vide refusée, espaces rétablies dans les traductions ; étape « 3 · Aligner les témoins » : les paires déjà alignées forment une liste (textes traduits) où un double-clic ou Entrée rouvre la synchronisation d’une paire et un simple clic la choisit dans les deux menus.
- Code : `guided_ui.py` (3 300 lignes) découpé en modules `ui_*`, une fenêtre par module, sans changement du code des classes ; `make_guided_window()` sans paramètre ; les quatre fenêtres de propositions de la synchronisation passent par une fenêtre commune (`ui_proposals.py`), désormais testée, sans changement de comportement.
- Aide : le guide utilisateur, réécrit (présentation, premier essai, parcours « nouveau projet Varians » et « ajouter un témoin à un projet Varians existant », notions, étapes, format des fichiers de synchronisation JSON, dépannage), s'affiche dans une fenêtre du logiciel (bouton ou F1 ; dans la fenêtre de synchronisation, F1 ouvre sa section), avec la recherche de Varians ; sept langues (`help/<langue>.html`), libellés cités vérifiés d'après les catalogues ; l'ancien guide `docs/user/*.md` est retiré.
- Projet d'exemple (`demo_local_ALTO/`) : A y est déjà le témoin pivot ; le « Premier essai » de l'aide le fait constater et dit comment changer de pivot, au lieu de le faire définir.
- Terminologie alignée sur celle de Varians : en japonais ピボット伝本 (pivot) et シグラム (sigle), en allemand « Textzeuge » (interface et guide).
- Messages d'erreur de l'alignement (`physical_alignment.py`) traduits dans les sept langues : « Associez des pages ALTO aux deux témoins avant de synchroniser », notamment, s'affichait en français partout ; la ligne d'erreur de la liste des paires (étape 3) aussi.
- Messages d'erreur et avertissements de tous les moteurs (162 messages : import des ressources, copies HD, ordre de lecture, liaison TEI, révision, exports…) traduits dans les sept langues ; ceux qui citent un sigle ou un fichier gardent ces valeurs. La révision rapide n'écrit plus ses erreurs en anglais.
- Icône : le logo de Varians-Synchro (sur une pastille blanche, lisible sur fond sombre) est l'icône des fenêtres, de la barre des tâches et du Dock ; sous Windows, la fenêtre a sa propre entrée dans la barre des tâches au lieu de celle de Python. `icons/varians_synchro.ico` pour un raccourci ; icônes produites à partir de `logo/` par `tools/generate_icons.py`.
- Projet : un chemin de fichier relatif est lu par rapport au dossier du `.vsynch` ; l'exemple livré (`demo_local_ALTO/`) n'a plus que des chemins relatifs et s'ouvre tel quel (il pointait vers des chemins de l'environnement où il avait été créé). À l'enregistrement, un fichier situé dans le dossier du `.vsynch` ou en dessous est désormais écrit en chemin relatif (il était réécrit en chemin complet) : un projet rangé avec ses fichiers peut être déplacé ou copié ; un fichier ailleurs garde son chemin complet.
- Documentation du dépôt : les 57 anciennes notes de la racine (journaux de version détaillés, recettes, anciens guides) sont retirées ; elles restent dans l'historique Git, recensées avec un lien dans `docs/HISTORIQUE.md`. Les références techniques encore valables (architecture, format `.vsynch`, export vers Varians, internationalisation, portabilité) sont mises à jour dans `docs/developer/`, et le README est réduit à l'essentiel.
- Textes encore affichés en français ou en code brut, désormais traduits : état et type des groupes dans la liste de la synchronisation (« [validé] … · correspondance » au lieu de « [validated] … · correspondence »), propositions HTR–HTR, repères périmés et avertissements de repères du contrôle de cohérence, message du dossier non vide des copies HD (il parlait des JSON de Varians), résumé des témoins, choix des pages et des fichiers XML, barre d'état de la visionneuse, filtres « Projet » et « Images » des boîtes de fichiers. Un test refuse désormais toute phrase en dur dans les fenêtres et tout code d'avertissement sans message.
- Manifest IIIF qui n'a pas répondu à l'ajout du témoin : il est signalé « indisponible » dans la fiche du témoin, et « Réessayer » l'interroge de nouveau (ressaisir son adresse aussi) ; le logiciel dit s'il a répondu et combien de pages il contient. Auparavant, l'adresse déjà connue était ignorée et le Manifest restait indisponible pour de bon.
- Red team avant publication (intégrité, fichiers reçus, moteurs, interface), voir [`docs/RED_TEAM.md`](docs/RED_TEAM.md). Corrigé, avec un test pour chaque point :
  - Lignes ignorées : quand une page reçoit un autre fichier ALTO/PAGE, la marque suit la ligne retrouvée à l'identique, les autres marques sont retirées et la confirmation le dit ; auparavant, elle passait à la ligne de même rang (un titre courant revenait dans le pivot exporté).
  - « Créer un projet Varians pré-renseigné » refuse une liaison TEI du pivot périmée, qui aurait mis ses `<lb/>` en face d'autres lignes.
  - Sigles libres comme dans Varians (« BnF lat. 123 ») : les exports en tirent l'identifiant XML et le nom des fichiers par la règle de Varians ; un sigle déjà pris, deux sigles de même nom de fichier ou un nom réservé par Windows sont refusés dès la création.
  - Projet reçu : les fichiers désignés hors de son dossier ou sur un partage réseau ne sont lus qu'après une question (« Non » par défaut) ; refusés, ils sont introuvables et leurs chemins gardés. Liens symboliques et noms contenant « \ » gardent leur chemin ; fichiers et dossiers d'export créés selon le masque de l'utilisateur.
  - Texte reçu (sigle, texte HTR ou TEI, nom de projet, réponse d'un serveur) affiché en texte brut, jamais interprété comme du HTML.
  - Réseau et images : redirections limitées à http/https, échéance totale par téléchargement, Manifest chargé sans figer la fiche (attente annulable), miniatures IIIF bornées ; seuls JPEG, PNG, TIFF, WebP et JPEG 2000 sont décodés comme images de page (plus SVG ni PDF).
  - Fermer la fenêtre des pages pendant un téléchargement ne plante plus le logiciel.
  - Moteurs : enregistrer des propositions en temps linéaire (0,5 s au lieu de 3 min 30 s pour 3 000 lignes) ; propositions HTR–HTR dans l'ordre de lecture corrigé ; déplacer une région garde l'ordre des lignes corrigé ; « Recalculer jusqu'au prochain ancrage » après une correction ; second passage résiduel sans groupe périmé ; réimportation HTR tout ou rien ; une page ALTO/PAGE associée à une seule image ; fichiers PAGE à groupes ou régions imbriqués lus correctement (l'audit signale ceux déjà importés).
  - Clavier : Entrée n'active plus de bouton par défaut (dans une liste, elle fait comme le double-clic) ; toutes les questions ont « Non » par défaut ; Échap ou la croix demandent avant d'abandonner une fiche de témoin ou un périmètre modifiés ; F1 dans toute fenêtre ; fiche d'un témoin au clavier ; Ctrl+S, Ctrl+O, Ctrl+N.
  - Petit écran : la fenêtre de synchronisation tient sous 1 280 px dans les sept langues, polices de Windows comprises (commandes sur plusieurs rangées, consigne de l'onglet texte coupée) ; fenêtres bornées à l'écran.
  - Traductions : boutons standard de Qt (Oui, Non, OK, Annuler), diagnostics de la liaison TEI, avertissements de l'association par lots.
  - Fiche du témoin : associations faites dans la fiche gardées après une modification ; « Réessayer » après un retrait ; compte de la confirmation « par ordre » ; case pivot grisée dans la fiche du pivot ; une paire ouverte puis fermée sans groupe ne laisse plus de session vide.

## V0.8.5.6 — dossier autonome de maintenance et passation (19/10/2026)

- Création de `MAINTENANCE_PASSATION_V0856/` : architecture, flux, inventaire de modules, contrats persistants, moteurs, TEI, IIIF, exports, GUI/i18n, tests, conventions, limites et ADR.
- Ajout de `tools/generate_module_inventory.py` (inventaire AST reproductible), `tools/check_maintenance.py` (intégrité du dossier et des empreintes) et `tests/test_maintenance_0856.py`.
- Mise à jour des points d’entrée documentaires, version applicative `core.VERSION` ; format `.vsynch` 1 et algorithmes inchangés.
- Voir [`CHANGELOG_V0856.md`](https://github.com/MarjorieBurghart/Varians-Synchro/blob/f09a9b75b252114b5f416335d0f19cdd6162eaae/CHANGELOG_V0856.md) et [`TESTS_V0856.md`](https://github.com/MarjorieBurghart/Varians-Synchro/blob/f09a9b75b252114b5f416335d0f19cdd6162eaae/TESTS_V0856.md).

## V0.8.5.5 — Traductions intégrales des catalogues (18/10/2026)

- 244 messages précédemment en anglais traduits dans chacun des catalogues allemand, tchèque, italien, russe et japonais ; 1 220 entrées au total.
- 653 clés conservées dans chacun des sept catalogues ; paramètres techniques et séquences XML inchangés.
- Documentation sur la validation linguistique native à effectuer ; listes historiques des replis supprimées et couverture mise à jour.
- Moteur d’alignement, fichiers `.vsynch` et exports Varians inchangés.
- Voir [`CHANGELOG_V0855.md`](https://github.com/MarjorieBurghart/Varians-Synchro/blob/f09a9b75b252114b5f416335d0f19cdd6162eaae/CHANGELOG_V0855.md) et [`TESTS_V0855.md`](https://github.com/MarjorieBurghart/Varians-Synchro/blob/f09a9b75b252114b5f416335d0f19cdd6162eaae/TESTS_V0855.md).

# V0.8.5.3 — Copies HD réutilisables et séparation des actions HTR

Voir [`CHANGELOG_V0853.md`](https://github.com/MarjorieBurghart/Varians-Synchro/blob/f09a9b75b252114b5f416335d0f19cdd6162eaae/CHANGELOG_V0853.md).

# V0.8.5.2 — Correction du message de fin de téléchargement IIIF HD

Voir [`CHANGELOG_V0852.md`](https://github.com/MarjorieBurghart/Varians-Synchro/blob/f09a9b75b252114b5f416335d0f19cdd6162eaae/CHANGELOG_V0852.md) : fin de téléchargement explicitement distinguée d'une annulation, sans changer le téléchargement lui-même.

# V0.8.5.1 — Interface, IIIF HD et finalisation

Détails : [`CHANGELOG_V0851.md`](https://github.com/MarjorieBurghart/Varians-Synchro/blob/f09a9b75b252114b5f416335d0f19cdd6162eaae/CHANGELOG_V0851.md).

# Version V0.8.5 — consolidation

Voir [CHANGELOG_V085.md](https://github.com/MarjorieBurghart/Varians-Synchro/blob/f09a9b75b252114b5f416335d0f19cdd6162eaae/CHANGELOG_V085.md) pour les modifications, garanties et limites de validation.

## V0.8.4.2 — Sélection visuelle et repères

- Clic simple de sélection exclusif sur tout le témoin, y compris les folios non affichés.
- Ctrl+clic / Maj+clic pour ajouts ponctuels / plages de lignes en ordre documentaire.
- Aperçu rose des correspondances recalculé depuis toute la sélection effective, effacé avec les sélections.
- Repères discrets désactivés par défaut ; changement manuel conservé.
- Aucun changement du moteur V0.7.4, de la TEI liée ou du JSON d’export.

## V0.8.4.1 — Aperçu TEI unique (correctif ergonomique)

- Un seul aperçu TEI/manuscrit à la fois dans la fenêtre de liaison ; première ligne sélectionnée par défaut.
- Toute sélection de ligne remplace le même recadrage, y compris « Fin » et les résultats de recherche.
- Aucune requête IIIF automatique pour la dernière ligne avant qu’elle ne soit sélectionnée.
- Confirmation spécifique si les extrémités n’ont pas été affichées pour vérification.
- Modèle des données, algorithmes V0.7.4 et exports Varians inchangés.

## V0.8.4 — Contrôle visuel des liaisons TEI

- Aperçus automatiques du début et de la fin avec texte TEI et image manuscrite surlignée.
- Contrôle intermédiaire facultatif, recherche de lignes TEI et ouverture dans le visualiseur.
- Recherche TEI dans la synchronisation intertémoins, sans modifier les alignements.
- Recadrage local/IIIF régional v2/v3, chargement asynchrone et avertissement si image absente.
- Voir [`CHANGELOG_V084.md`](https://github.com/MarjorieBurghart/Varians-Synchro/blob/f09a9b75b252114b5f416335d0f19cdd6162eaae/CHANGELOG_V084.md).

## V0.8.1.2 — Urgent : ouverture et création de projets

- Corrige deux affectations `self.project` inaccessibles dans `guided_ui.py`.
- Ouvrir un `.vsynch` chargé avec succès restitue immédiatement les témoins, les pages, les ressources, le pivot et les sessions en mémoire et à l’écran.
- Nouveau projet remplace le document courant uniquement après création enregistrée avec succès.
- Annulation ou fichier invalide : le document courant et son chemin restent inchangés.
- Tests de régression spécifiques qui exécutent les vraies méthodes GUI sans Qt, et tests d’intégration Qt optionnels.
- Aucun changement des formats `.vsynch`, des lignes ALTO/PAGE, des correspondances, du moteur d’alignement ou des exports Varians.

---

# Varians-Synchro V0.7.4 — Recette et stabilisation

- **Export atomique** : `validated/`, `working/` et `rapport_export.json` sont préparés, relus, puis publiés ensemble ; refus des dossiers déjà remplis et nettoyage des sorties temporaires en cas d'échec.
- **Contrat Varians vérifié** : `verify_export_payloads` contrôle les pages, les identifiants physiques, les `base_keys` et leur existence dans le témoin pivot. Les JSON de correspondance eux-mêmes restent inchangés.
- **Contrôle global** en lecture seule (`validation.py`) pour tous les témoins/paires et les absences ; bouton dans « 4 · Progression » et CLI `audit_vsynch.py` sans Qt.
- **Repères croisés isolés** : les intervalles adjacents à une paire de repères contradictoire ne sont plus traités comme sûrs par le moteur cumulatif.
- **Recette sur Mu–F–A** et tests de charge, de réouverture, d'intégrité, de reprise d'anciens projets, de traduction et d'export.
- Catalogues XML FR/EN complétés ; aucun changement des sources ALTO/PAGE, des images ou des sessions existantes.
- Voir [`AUDIT_INTEGRITE_V074.md`](https://github.com/MarjorieBurghart/Varians-Synchro/blob/f09a9b75b252114b5f416335d0f19cdd6162eaae/AUDIT_INTEGRITE_V074.md) et [`RAPPORT_RECETTE_V074.md`](https://github.com/MarjorieBurghart/Varians-Synchro/blob/f09a9b75b252114b5f416335d0f19cdd6162eaae/RAPPORT_RECETTE_V074.md).

---

## V0.7.3 — Exceptions éditoriales et absences confirmées

- Confirmation explicite, propre à chaque paire, d’une absence de correspondance pour une sélection de lignes d’un seul témoin (Ctrl+Maj+A).
- Passage possible entre folios et groupes d’absence distincts pour une sélection disjointe.
- Conversion transactionnelle des seules propositions automatiques incertaines ; les restes demeurent révisables et non validés.
- Protection stricte des décisions humaines/validées, du périmètre ignoré et des références ALTO/PAGE modifiées.
- Suppression explicite des absences depuis la file de révision ; libellés indiquant le témoin où le passage manque.
- Compteurs d’absences par paire et rapport d’export enrichi ; **aucune fausse `base_keys` produite**.
- Nouveaux libellés FR/EN, guide dédié et tests de non-régression.
- Algorithme V0.7.1, ordre des pages, garde de sauvegarde et lancement isolé Spyder inchangés.

## V0.7.2.3 — Contrôle des base_keys avant export Varians

- Audit non destructif des JSON secondaires, en deux variantes : validés et travail.
- Avertissement avant l’export en cas de `base_keys` absents dans un témoin secondaire, ou de propositions non encore validées.
- Diagnostic des principales causes (pas de session directe, liens absents, références périmées, absences seules).
- `rapport_export.json` enrichi de `audit`; ligne de commande et message de succès détaillent les comptes.
- Catalogues français et anglais et documentation actualisés. Moteur d’alignement inchangé.

## V0.7.2.2 — Réorganisation visuelle des pages

- Dans « Pages et ALTO/PAGE » : glisser-déposer, Monter, Descendre, Inverser l’ordre.
- Miniatures des images locales et des Canvas IIIF disposant d’un service d’image,
  chargées à la demande dans la liste (pas de téléchargement massif du Manifest).
- Présentation explicite des deux notions distinctes : ordre de lecture et liaison image ↔ XML.
- Ordre enregistré via les champs `reading_order` : associations, IDs et alignements inchangés.
- Intégration à la sauvegarde sécurisée V0.7.2.1.
- Nouveaux textes traduits en français et en anglais dans les catalogues XML.
- Nouveau module `page_management.py` avec tests de non-régression.

## V0.7.2.1 — Sécurité des sauvegardes
- Avertissement à la fermeture du logiciel si le projet `.vsynch` contient des changements non enregistrés : Enregistrer / Ne pas enregistrer / Annuler (Annuler par défaut).
- Même protection lors de Nouveau projet et Ouvrir projet ; sans dialogue inutile si le projet n’a pas été modifié.
- Comparaison déterministe de l’ensemble du projet en mémoire avec le dernier état sauvegardé, y compris les modifications depuis les panneaux secondaires.
- Sauvegarde annulée ou échouée : la fermeture ou le remplacement du projet est interdit, sans perte des modifications.
- Marque visuelle des modifications non enregistrées ; le changement de langue conserve cet état sans déclencher d’alerte.
- Catalogues FR/EN mis à jour, documentation et tests dédiés.

## V0.7.2 — Révision rapide (J3)
- File des correspondances ordonnée selon le flux de lecture, filtres À vérifier / Validés / Absences / Tous.
- Navigation et contrôle simultané des images ; raccourcis F8, Maj+F8 et Alt+V.
- Validation d’un groupe puis suivant ; validation explicite par lots avec contrôle atomique des empreintes.
- Recalcul local entre le groupe validé sélectionné et le prochain repère compatible.
- Ni changements des identifiants physiques, ni modification du moteur V0.7.1 ni de l’export Varians.
- Traductions françaises et anglaises à jour.

## V0.7.1.1 — isolation du lancement Spyder
- Démarrage séparé avec même Python pour ne pas mélanger les runtimes Qt natifs.
- Journal horodaté de démarrage et `faulthandler` ; lancement explicite alternatif.
- Aucune modification des correspondances, des exports ni des projets.
- Voir [`GUIDE_STABILITE_SPYDER.md`](https://github.com/MarjorieBurghart/Varians-Synchro/blob/f09a9b75b252114b5f416335d0f19cdd6162eaae/GUIDE_STABILITE_SPYDER.md).

# V0.7.1 — Progression textuelle entre repères (J2)

- Nouveau moteur `textual_progress.py` : flux de lecture multi-folios, estimation HTR **quantitative** (nombre de signes, sans comparaison des mots), puis repli sur géométrie des lignes de base PAGE ou largeur des boîtes, enfin poids uniforme.
- Appariement monotone et déterministe, sans limite sur le ratio de lignes ou sur les groupes automatiques 1↔n/n↔1 ; les groupes n↔m validés servent de repères et restent pris en charge pour la correction manuelle.
- Les groupes manuels, validés et les absences confirmées sont protégés. Les anciennes propositions automatiques incertaines peuvent être remplacées après prévisualisation et accord, de manière atomique. Aucun changement des identifiants ni du format `.vsynch`.
- Interface : nouveau bouton principal « Synchroniser entre repères (texte) », anciennes fonctions géométriques sous « Autres opérations ». Diagnostics des repères contradictoires, lacunes unilatérales et lignes restant après les repères ; traductions FR/EN actualisées.
- Export JSON pour Varians inchangé ; comparaison effectuée sur le projet réel Mu–F : export validé strictement identique après recalcul.
- Tests supplémentaires sur les folios successifs, les repères n↔m, omissions, exclusions, remplacement sûr, différents rapports de ligne et performances. Documentation dans [`GUIDE_PROGRESSION_TEXTUELLE.md`](https://github.com/MarjorieBurghart/Varians-Synchro/blob/f09a9b75b252114b5f416335d0f19cdd6162eaae/GUIDE_PROGRESSION_TEXTUELLE.md).

---

# V0.7.0 — Début de la refonte (J1)

- Nouveau module `reading_stream.py` : flux continu de lignes ALTO/PAGE, folios et colonnes successifs, lignes ignorées exclues du calcul.
- Intervalles multi-folios entre repères validés 1↔1, 1↔n, n↔m ; diagnostics de repères périmés, discontinus ou inversés.
- Correction manuelle réversible de l’ordre des pages, régions et lignes dans le projet, sans changement des identifiants physiques.
- Identifiants de `TextBlock` ALTO et de `TextRegion` PAGE capturés à l’import, lignes de base PAGE conservées.
- Nouvel inspecteur accessible dans les autres opérations de l’alignement visuel ; traductions FR/EN.
- Commande autonome `diagnostic_flux_lecture.py` (lecture seule).
- Préservation des préférences d’ordre même après actualisation de l’inventaire d’images.
- Ancien moteur conservé provisoirement ; export Varians inchangé et vérifié sur Mu–F.

## V0.6.16
- Exclusion réelle des lignes ignorées de l’export JSON Varians, sans renumérotation des lignes physiques.
- Identifiant IIIF Canvas conservé dans les métadonnées d’image de chaque page.
- Tests de comptage des lignes TEI attendues et de conservation de `base_keys`.

# V0.6.14 — Propositions pour lignes résiduelles et interface ALTO/PAGE

- Nouveau second passage conservateur `residual_alignment.py` : détecte des lignes encore non alignées pouvant rejoindre des **groupes automatiques non validés** existants, d'après la géométrie et le voisinage.
- Prévisualisation avec choix des propositions, confirmation explicite, contrôle des conflits et écriture atomique. Aucun changement des liens validés, manuels ou corrigés manuellement.
- Détection des situations risquées : lignes libres des deux côtés, voisin ambigu, groupes protégés, données manquantes, sources modifiées.
- Conservation des identifiants des groupes ; provenance des extensions ajoutée aux `evidence`.
- Nouveau bouton secondaire **« Compléter les lignes restantes… »** dans la zone de filtres visuels et commande équivalente dans « Autres opérations ».
- Renommage de la case **« Cadres ALTO »** en **« Cadres lignes »** / **« Line outlines »**, dans les catalogues XML français et anglais.
- Tests de sécurité supplémentaires sur la compatibilité, les filtres d'exclusion, l'intégrité des liens et les cas ambigus.

---

# V0.6.13 — Entrée native PAGE-XML (parallèlement à ALTO)

- Nouvelle importation PAGE-XML (`PcGts`) : `Page`, `TextRegion`, `TextLine/Coords`, `TextEquiv/Unicode`, ordre des régions lorsque disponible.
- Détection automatique ALTO/PAGE au chargement, indépendamment du nom du fichier.
- Modèle interne de lignes compatible avec la synchronisation visuelle, HTR–HTR et l'interpolation géométrique ; contours PAGE polygonaux exacts.
- Association aux images locales ou IIIF, propositions grâce à `Page@imageFilename`, et réimportation des sorties HTR au format PAGE.
- Mêmes sauvegarde `.vsynch` et identifiants que les versions ALTO, champ historique `alto_sources` conservé pour les anciens projets.
- Interface et traductions XML mises à jour en français/anglais ; prise en charge multiplateforme préservée.
- Nouveaux tests de compatibilité PAGE/ALTO et documentation [`GUIDE_PAGE_XML.md`](https://github.com/MarjorieBurghart/Varians-Synchro/blob/f09a9b75b252114b5f416335d0f19cdd6162eaae/GUIDE_PAGE_XML.md).

---

## V0.6.12 — Polygones ALTO et sélection sur les contours

- Chargement du contour `<TextLine><Shape><Polygon POINTS="…"/></Shape></TextLine>` à l'importation des ALTO (namespace 3/4 accepté).
- Lecture non destructive à la demande des polygones dans les ALTO d'origine pour les projets déjà importés (contrôle des identifiants et rectangles avant application).
- Dessin des polygones inclinés au lieu des rectangles englobants lorsque disponibles ; repli sur les rectangles en leur absence.
- Sélection directement sur les zones polygonales, sans confusion avec les rectangles englobants qui se chevauchent.
- Mode compact basculé automatiquement selon la disponibilité des polygones, sauf si l'utilisateur a modifié ce choix explicitement.
- Diagnostic de la présence de polygones visible dans le panneau ; traduction FR/EN ajoutée aux catalogues XML.
- Aucun changement aux identifiants persistants de ligne, associations ou fichiers source.
- Tests de régression sur les polygones inclinés et anciens projets.

# Historique des versions

## V0.6.11 — 10 octobre 2026

- Ajout du périmètre documentaire des lignes ALTO à l'échelle de chaque témoin (`ignored_line_ids`).
- Commandes de marquage **Ignorer** et **Réintégrer** dans le visualiseur, disponibles pour des sélections multiples sur les deux témoins.
- Confirmation préalable si des groupes déjà synchronisés doivent être ajustés, puis modification atomique de toutes les paires concernées.
- Interdiction d'associer une ligne encore marquée ignorée.
- Exclusion des lignes ignorées du moteur d'interpolation géométrique (y compris ses calculs de géométrie), du HTR–HTR et des statistiques de progression.
- Palette d'overlay plus contrastée : violet pour les lignes non synchronisées, gris pointillé pour les lignes ignorées, vert manuel, bleu automatique, orange actif, rose inspection.
- Libellés FR/EN ajoutés aux catalogues XML.
- Tests de non-régression pour l'atomicité des changements, les groupes n:m, l'ouverture des anciens projets, les statistiques, les moteurs HTR et géométriques, les traductions et les styles.

# Historique des modifications

## V0.6.10 — Extension et dissociation partielle des groupes

- Correction du bouton **Dissocier** : action accessible dans la barre supérieure et compatible avec les lignes sélectionnées sur les images et dans la vue textuelle.
- Ajout de la dissociation **partielle** : seuls les membres sélectionnés sont retirés ; le groupe est conservé lorsqu'il reste des lignes des deux côtés.
- Séparation explicite de la **suppression d'un groupe entier**, effectuée depuis la liste des groupes et soumise à confirmation.
- **Associer les lignes** étend automatiquement un groupe existant si une seule des lignes sélectionnées appartient déjà à une correspondance, sans obligation de dissocier au préalable.
- Refus atomique des tentatives d'assembler plusieurs groupes distincts ou de contredire une absence déjà confirmée.
- Les corrections sont enregistrées sous `evidence.manual_corrections` et la validation antérieure est respectée.
- Internationalisation des nouvelles commandes et erreurs dans les XML FR/EN.
- Le calcul automatique géométrique de V0.6.9 n'a pas été modifié : ses résidus peuvent être traités avec les nouvelles corrections manuelles.

## V0.6.9

Voir [`GUIDE_INTERPOLATION_COLONNES.md`](https://github.com/MarjorieBurghart/Varians-Synchro/blob/f09a9b75b252114b5f416335d0f19cdd6162eaae/GUIDE_INTERPOLATION_COLONNES.md) pour le recalcul automatique de colonnes et la protection des corrections manuelles.
