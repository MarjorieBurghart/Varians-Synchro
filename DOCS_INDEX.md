# Documentation de Varians-Synchro

**User guide** — shown in the application by « Ouvrir le guide utilisateur » or F1: [fr](help/fr.html), [en](help/en.html), [de](help/de.html), [cs](help/cs.html), [it](help/it.html), [ru](help/ru.html), [ja](help/ja.html)

**Developer guide**: [fr](docs/developer/fr.md), [en](docs/developer/en.md), [de](docs/developer/de.md), [cs](docs/developer/cs.md), [it](docs/developer/it.md), [ru](docs/developer/ru.md), [ja](docs/developer/ja.md)

**Dossier de maintenance et de passation (français)** : [commencer ici](MAINTENANCE_PASSATION_V0856/00_LIRE_EN_PREMIER.md). Contrats des données, architecture et flux, carte du code, moteurs, export, tests, décisions ; il complète les guides ci-dessus sans les remplacer.

**Références techniques (français)** :

- [Architecture](docs/developer/ARCHITECTURE.md) : les modules et leurs choix, thème par thème.
- [Format des projets `.vsynch`](docs/developer/FORMAT_PROJET.md).
- [Export vers Varians](docs/developer/EXPORT_VARIANS.md) : projet pré-renseigné et fichiers de synchronisation.
- [Internationalisation](docs/developer/INTERNATIONALISATION.md) : catalogues, `tr`, aide en sept langues.
- [Portabilité](docs/developer/PORTABILITE.md) : installation sous Windows, macOS, Linux.
- [Version prête à l'emploi](packaging/LISEZMOI.md) : construction par PyInstaller, vérification `--self-test`, publication avec chaque release.
- [Code signing policy](docs/CODE_SIGNING_POLICY.md) : politique de signature de la version prête à l'emploi (SignPath Foundation), rôles, confidentialité.
- [Red team](docs/RED_TEAM.md) : faiblesses trouvées avant publication, décisions, corrections et limites connues.

**Historique** : [`CHANGELOG.md`](CHANGELOG.md) résume chaque version ; les anciennes notes de livraison (journaux, recettes, anciens guides) sont dans l'historique Git, recensées dans [`docs/HISTORIQUE.md`](docs/HISTORIQUE.md).

**Translations**: all seven XML catalogs have the same keys, all filled ([coverage](docs/i18n_coverage.json)). This is full *catalog coverage*, not a professional native-speaker validation; see the [native review priorities](docs/I18N_NATIVE_REVIEW_V0855.md) and the [list of keys translated in V0.8.5.5](docs/i18n_completed_v0855.txt).
