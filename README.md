# conseiller-taxe-giga

**Panneau posé sur [Taxe au Giga](https://taxe-au-giga.fr/) qui montre quel bonus acheter, et dans combien de temps.**

[![Ouvrir la page d'installation](https://img.shields.io/badge/Ouvrir_la_page_d%27installation_%E2%86%97-19d3a2?style=for-the-badge)](https://bowler-hats.github.io/conseiller-taxe-giga/)

![Conseil en mode Passif : Satellite à acheter, suite des achats prévue](captures/passif.png)

| Mode Auto, pendant une série de clics | Téléphone |
|---|---|
| ![Mode Auto pendant une série de clics, colonne En direct ; 2.6 clics/s : Tampon à acheter](captures/auto-clics.png) | ![Panneau réduit sur téléphone](captures/mobile.png) |

## Pourquoi

Dans le jeu, un bonus coûte plus cher à chaque achat, et le meilleur choix change sans cesse. Le panneau choisit celui qui minimise l'attente avant de pouvoir le payer, plus le temps pour qu'il se rembourse.

## Ce qu'il fait

- **Conseiller** : le bonus à acheter surligné, le compte à rebours jusqu'au prochain achat et les sept suivants.
- **Suivre le jeu** : le mode **Auto** mesure la cadence réelle des clics, **Passif** ne compte que la production, **Actif** prend une cadence fixée à la main.
- **Prévenir** : Facture dorée (un bonus à cliquer, visible quelques secondes), Rafale (clics ×10), événements du jeu et limites de clics. Un son, à cocher, annonce les Factures dorées et les événements.

## Installer ou ouvrir

Ouvrir la [page d'installation](https://bowler-hats.github.io/conseiller-taxe-giga/), glisser le bouton vert dans la barre de favoris, puis cliquer ce favori sur la page du jeu.

<details>
<summary><b>Autres façons</b> : script utilisateur, favori figé, favori créé à la main</summary>

- **Script utilisateur** (Tampermonkey, Violentmonkey) : ouvrir [`conseiller.user.js`](https://raw.githubusercontent.com/bowler-hats/conseiller-taxe-giga/prod/conseiller.user.js), l'extension propose l'installation. Le panneau s'ouvre à chaque visite du jeu.
- **Favori figé** : créer un favori dont l'adresse est le contenu de [`bookmarklet.txt`](bookmarklet.txt). Rien n'est chargé à distance.
- **Favori à jour, à la main** : la même chose avec [`bookmarklet-auto.txt`](bookmarklet-auto.txt), si le glisser échoue.

</details>

**Mises à jour** : le favori de la page d'installation charge la dernière version à chaque clic, et l'extension met à jour le script utilisateur. Le favori figé est à refaire à chaque version.

## À savoir

- Il lit ce que le jeu affiche. **Aucun clic, aucun achat, aucun appel au serveur du jeu.**
- Le barème (prix et effet de chaque bonus) est recopié du code du jeu : une alerte rose apparaît quand un prix ou la puissance de clic affichés n'y correspondent plus.

## Comment c'est fait

`conseiller.js` est la seule source ; le script utilisateur, les favoris et la page d'installation en sont tirés. Une veille compare deux fois par jour le jeu au barème. Essais : `cd dev/tests && npm install && npm test`.

Modes, panneau, calcul, construction et veille en détail : [`dev/fonctionnement.md`](dev/fonctionnement.md).

## Aller plus loin

Ce qui a changé à chaque version : [versions](https://github.com/bowler-hats/conseiller-taxe-giga/releases).

[Contributions](https://github.com/bowler-hats/.github/blob/main/CONTRIBUTING.md) · [Problèmes de sécurité](SECURITY.md) · [Licence MIT](LICENSE)

Le jeu Taxe au Giga et son contenu (nom, textes, images, barème, captures de ses écrans) appartiennent à leurs auteurs : ils ne sont pas couverts par la licence du code, et le dépôt n'en reprend que ce qu'il faut pour lire la page et conseiller.
