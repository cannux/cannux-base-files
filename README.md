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

> **Status: in progress.** The import and build workflows are in place. The Cannux identity changes come next.

## What it is

A rebuild of Debian's `base-files` package that identifies the system as Cannux, with `NAME="Cannux"`, `ID=cannux` and `ID_LIKE=debian` in `/etc/os-release`. Versions carry a `cannux` suffix (e.g. `13.8cannux1`) so upgrades from Debian behave correctly.

Changes are kept as small as possible and tracked against Debian's version, so every difference is easy to review.

## How it works

Two branches keep Debian's work and Cannux's changes apart:

| Branch | Holds |
| --- | --- |
| `debian/trixie` | Debian's `base-files` source **exactly as released**, one commit per Debian version |
| `main` | Debian's source plus the Cannux changes, each in its own reviewable commit |

**Importing a Debian release.** Every Monday, the **Import Debian source** workflow checks whether Debian has published a newer `base-files` for trixie, and imports it when it has. It can also be run by hand from **Actions → Import Debian source → Run workflow**. It downloads the source from Debian's archive and verifies it twice: apt checks it against Debian's signed Release file, and `dscverify` checks the uploader's signature. It then commits the source to `debian/trixie`, recording the checksums and signature in the commit message, and opens a pull request into `main`. Merge it with a **merge commit**, so git carries the Cannux changes over to the new Debian version. The pull request lists what to do around the merge: resolving a conflict in `etc/os-release` if there is one, adding a `debian/changelog` entry such as `13.8+deb13u9cannux1`, and updating `cannux-live`.

**Building.** The **Build package** workflow builds the `.deb` on every push, checks it with `lintian`, and keeps it as an artifact for 30 days. `cannux-live` uses that artifact for test images. These are unsigned test builds: packages for the Cannux archive are signed on Cannux infrastructure, never on GitHub.

To see exactly what Cannux changes, compare the two branches: `git diff debian/trixie main`.

## Contributing

Contributions are welcome. Please read the [contributing guide](https://github.com/cannux/.github/blob/main/CONTRIBUTING.md) and the [security policy](https://github.com/cannux/.github/blob/main/SECURITY.md) and follow the [code of conduct](https://github.com/cannux/.github/blob/main/CODE_OF_CONDUCT.md). All commits must be signed.

## Licence

Same terms as Debian's `base-files` package, as set out in its `debian/copyright` file (added when the Debian source is imported). Cannux changes are released under those same terms.

---

<details>
<summary><strong>Français</strong></summary>

<br>

**cannux-base-files** : Le paquet base-files de Debian recompilé avec l'identité de Cannux : os-release, issue et informations de version.

> **État : en cours.** Les flux d'importation et de compilation sont en place. Les changements d'identité de Cannux viennent ensuite.

#### Description

Une recompilation du paquet `base-files` de Debian qui identifie le système comme Cannux, avec `NAME="Cannux"`, `ID=cannux` et `ID_LIKE=debian` dans `/etc/os-release`. Les versions portent le suffixe `cannux` (p. ex. `13.8cannux1`) pour que les mises à niveau depuis Debian se fassent correctement.

Les modifications sont réduites au minimum et suivies par rapport à la version de Debian, afin que chaque différence soit facile à examiner.

#### Fonctionnement

Deux branches séparent le travail de Debian et les changements de Cannux : `debian/trixie` contient la source `base-files` de Debian **telle que publiée**, et `main` contient cette source plus les changements de Cannux, chacun dans sa propre validation.

**Importer une version de Debian :** chaque lundi, le flux **Import Debian source** vérifie si Debian a publié un `base-files` plus récent pour trixie et l'importe le cas échéant. On peut aussi le lancer à la main depuis **Actions → Import Debian source → Run workflow**. Le flux télécharge la source depuis l'archive de Debian et la vérifie deux fois (fichier Release signé de Debian, puis signature de l'expéditeur avec `dscverify`), la valide dans `debian/trixie` et ouvre une demande de tirage vers `main`. Fusionnez-la avec une **validation de fusion** (merge commit).

**Compilation :** le flux **Build package** compile le `.deb` à chaque envoi, le vérifie avec `lintian` et le conserve 30 jours comme artefact. Ce sont des paquets de test non signés.

Pour voir exactement ce que Cannux change : `git diff debian/trixie main`.

#### Contribuer

Les contributions sont les bienvenues. Veuillez lire le [guide de contribution](https://github.com/cannux/.github/blob/main/CONTRIBUTING.md) et la [politique de sécurité](https://github.com/cannux/.github/blob/main/SECURITY.md) et respecter le [code de conduite](https://github.com/cannux/.github/blob/main/CODE_OF_CONDUCT.md). Toutes les validations (commits) doivent être signées.

#### Licence

Mêmes conditions que le paquet `base-files` de Debian, telles qu'énoncées dans son fichier `debian/copyright` (ajouté lors de l'importation de la source Debian). Les modifications de Cannux sont publiées selon ces mêmes conditions.

</details>

<p align="center"><sub>Part of <a href="https://cannux.ca/">Cannux</a>, a community-run sovereign Canadian Linux distribution · Not affiliated with the Government of Canada</sub></p>
