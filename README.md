<p align="center">
  <a href="https://cannux.ca/">
    <img src="https://cannux.ca/images/Tuque.svg" alt="Tuque, the Cannux mascot" width="96">
  </a>
</p>

<h1 align="center">cannux-base-files</h1>

<p align="center">
  Debian base-files rebuilt with Cannux identity: os-release, issue and version info.<br>
  <a href="https://cannux.ca/">cannux.ca</a> ·
  <a href="https://github.com/cannux/cannux">Main repository</a> ·
  <a href="https://cannux.ca/fr/">Français</a>
</p>

> **Status: not started.** This repository is part of the [Cannux launch plan](https://github.com/cannux/cannux). Nothing here is ready to use yet.

## What it is

A rebuild of Debian's `base-files` package that identifies the system as Cannux, with `NAME="Cannux"`, `ID=cannux` and `ID_LIKE=debian` in `/etc/os-release`. Versions carry a `cannux` suffix (e.g. `13.8cannux1`) so upgrades from Debian behave correctly.

Changes are kept as small as possible and tracked against Debian's version, so every difference is easy to review.

## Using it

Planned for Phase 6. Work starts by importing Debian's source with `dgit clone base-files trixie`, which brings in its `debian/copyright`. The package is then built with `git-buildpackage` and `sbuild`.

## Contributing

Contributions are welcome. Please read the [contributing guide](https://github.com/cannux/.github/blob/main/CONTRIBUTING.md) and the [security policy](https://github.com/cannux/.github/blob/main/SECURITY.md) and follow the [code of conduct](https://github.com/cannux/.github/blob/main/CODE_OF_CONDUCT.md). All commits must be signed.

## Licence

Same terms as Debian's `base-files` package, as set out in its `debian/copyright` file (added when the Debian source is imported). Cannux changes are released under those same terms.

---

<details>
<summary><strong>Français</strong></summary>

<br>

**cannux-base-files** : Le paquet base-files de Debian recompilé avec l'identité de Cannux : os-release, issue et informations de version.

> **État : pas encore commencé.** Ce dépôt fait partie du [plan de lancement de Cannux](https://github.com/cannux/cannux). Rien n'est encore prêt à utiliser.

#### Description

Une recompilation du paquet `base-files` de Debian qui identifie le système comme Cannux, avec `NAME="Cannux"`, `ID=cannux` et `ID_LIKE=debian` dans `/etc/os-release`. Les versions portent le suffixe `cannux` (p. ex. `13.8cannux1`) pour que les mises à niveau depuis Debian se fassent correctement.

Les modifications sont réduites au minimum et suivies par rapport à la version de Debian, afin que chaque différence soit facile à examiner.

#### Utilisation

Prévu à la phase 6. Le travail commence par l'importation de la source Debian avec `dgit clone base-files trixie`, qui apporte son fichier `debian/copyright`. Le paquet est ensuite compilé avec `git-buildpackage` et `sbuild`.

#### Contribuer

Les contributions sont les bienvenues. Veuillez lire le [guide de contribution](https://github.com/cannux/.github/blob/main/CONTRIBUTING.md) et la [politique de sécurité](https://github.com/cannux/.github/blob/main/SECURITY.md) et respecter le [code de conduite](https://github.com/cannux/.github/blob/main/CODE_OF_CONDUCT.md). Toutes les validations (commits) doivent être signées.

#### Licence

Mêmes conditions que le paquet `base-files` de Debian, telles qu'énoncées dans son fichier `debian/copyright` (ajouté lors de l'importation de la source Debian). Les modifications de Cannux sont publiées selon ces mêmes conditions.

</details>

<p align="center"><sub>Part of <a href="https://cannux.ca/">Cannux</a>, a community-run sovereign Canadian Linux distribution · Not affiliated with the Government of Canada</sub></p>
