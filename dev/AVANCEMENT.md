Handover notes in French (read by the handover tools): the backlog of what remains to do.

# Registre d'avancement — Conseiller Taxe au Giga

Registre unique de ce qui reste à faire, à vérifier, à décider ou à surveiller (skill `passation`, posé le 01/12/2026 à la demande du mainteneur). Une ligne ne disparaît jamais : `fait …`, `abandonné : raison` ou `fusionné → ID` ; les lignes closes descendent dans `dev/AVANCEMENT-clos.md` à la clôture d'un lot. Le détail vit ailleurs, appelé par l'identifiant. Versions : `vX.Y.Z` calculées par changie (`CHANGELOG.md`, étiquettes et versions GitHub posées par le workflow `release` depuis le 10/12/2026).

Priorités : P0 sécurité ou perte, P1 fausse un montant ou une décision, P2 fiabilité, P3 confort, P4 à l'occasion, V veille.

## Carte des fichiers

| Fichier ou dossier | Rôle |
|---|---|
| `dev/AVANCEMENT.md` | source : ce registre |
| `dev/AVANCEMENT-clos.md` | archive : lignes closes du registre |
| `dev/contexte.md` | source : contexte (savoir, état, décisions, pièges) |
| `CLAUDE.md` | source : reprise et règles du dépôt |
| `dev/lots/` | détail : cahiers des lots |
| `conseiller.js` | source : le Conseiller |
| `conseiller.user.js`, `bookmarklet.txt`, `bookmarklet-auto.txt`, `index.html` | source générée par `dev/outils/build.py` |
| `dev/outils/` | outils (construction, captures, contrôle navigateur, `passation.sh`, `verifier-memoires.sh`, hook de commit) |
| `dev/tests/`, `dev/veille/`, `dev/sim/` | source : tests, veille du jeu, simulations |
| `dev/page-install.html`, `captures/`, `polices/` | source : page d'installation et ses ressources |
| `CHANGELOG.md`, `.changie.yaml`, `.changes/`, `tools/`, `.claude/`, `README.md`, `SECURITY.md`, `LICENSE`, `renovate.json`, `.npmrc`, `ruff.toml`, `.github/`, `.gitignore`, `passation.conf` | source : dépôt, historique et CI |

## Lots

| Lot | Items | Type et relecture | Fichiers | Prérequis | Statut |
|---|---|---|---|---|---|
| C1 | CON-5, CON-6, CON-7 | mineur, dépendances : auteur | `renovate.json`, `.github/`, `dev/tests/` | — | fait 01/12 : Renovate configuré (`renovate.json`), demande n° 16 fusionnée ; arrivé : `dev/contexte.md` |

## Lignes

| ID | P | Nature | Ligne | Gain | Qui | Coût | Lot | Dép. | Statut |
|---|---|---|---|---|---|---|---|---|---|
| CON-1 | P4 | panneau | Deux onglets ouverts s'écrasent leur compteur de clics (audit du 05/11) | — | — | — | — | — | ouverte : limite assumée |
| CON-2 | P4 | veille | La relance horaire de secours de la veille peut faire une requête juste après un échec (audit du 05/11) | — | — | — | — | — | ouverte : limite assumée |
| CON-3 | P4 | panneau | Lecture de la boutique non mise en cache, ≈ 1.4 ms/s (audit du 05/11) | — | — | — | — | — | ouverte : limite assumée |
| CON-5 | V | dépendances | Geste à risque : Renovate fusionne seul (tests verts, hors 17 h – 19 h, par Renovate lui-même : `platformAutomerge` à false, voir `renovate.json` ; actions et dépendances de test non majeures, versions de plus de 7 jours). Décidé par le mainteneur le 01/12. Effet possible : une mise à jour piégée ou cassante arrive sur `main` sans relecture. Signal : un test qui casse après une fusion de Renovate, ou un paquet retiré pour compromission. Porteurs : `renovate.json`, app Renovate du compte. Revenir : retirer la règle `automerge` de `renovate.json` | zéro clic par mois | — | — | C1 | — | ouverte : en veille tant que la fusion automatique tient |
| CON-6 | V | sécurité | Geste à risque : « Dependabot security updates » et leur regroupement coupés le 01/12 (accord du mainteneur), Renovate proposant les correctifs. Effet possible : si Renovate s'arrête, plus de correctif proposé d'office (les alertes restent). Signal : une alerte de faille sans demande « [SECURITY] » de Renovate. Porteur : Settings › Advanced Security. Revenir : rallumer le réglage | pas de doublon | — | — | C1 | — | ouverte : en veille |
| CON-14 | P1 | dépôt | Réglages après transfert comparés au relevé d'avant transfert du 04/12 (protection-main sans contournement : deletion, non_fast_forward, required_signatures ; environnements attente-veille et github-pages, 1 règle chacun ; Pages depuis `prod` ; CodeQL par défaut, analyse des secrets, push protection, signalement privé actifs) : ruleset `protection-main` et contournements, environnements, Pages depuis `prod`, CodeQL, analyse des secrets, push protection, signalement privé | protections intactes | Claude (lecture), le mainteneur (réglages) | ≈ 20 min | — | CON-13 | en cours (05/12 05:48) : lu par l'API le 05/12 vers 5 h 45, identiques au relevé : ruleset (règles, aucun contournement), CodeQL par défaut, analyse des secrets, push protection, signalement privé, configuration d'org `public-baseline` appliquée, réglages de fusion. Non lisibles par la session (API refusée) : environnements et source de Pages, à relire par le mainteneur ; Pages : un déploiement `github-pages` depuis `prod` après la v2.50 le confirmera |
| CON-20 | P3 | dépôt | Dépôt public encore en français (README, CHANGELOG, commentaires des workflows et du code) alors que la règle des dépôts publics le veut en anglais, notes de `dev/` exceptées ; `CLAUDE.md` passé en anglais le 10/12 | lecture par des tiers | Claude ; portée à valider par le propriétaire | ≈ 3 h | — | — | ouverte : portée de la traduction à décider |
| CON-25 | P3 | dépôt | Première version au format `vX.Y.Z` (règle 7) : à la prochaine demande qui change un chemin livré, vérifier que `tools/pret.sh` écrit le numéro, que `const VERSION` le suit, que le workflow `release` pose l'étiquette et publie une version immuable (`gh api repos/bowler-hats/conseiller-taxe-giga/releases/latest --jq .tag_name`) | critère de la règle 7 du lot P | Claude | ≈ 15 min | — | CON-24 | ouvert : à la prochaine livraison du conseiller |
| CON-27 | P3 | simulation | Seuil d'absence du mode Auto (`PAUSE` à 60 min dans `conseiller.js`) : refaire la mesure du 05/11 sous la règle de la v2.46 avec une référence cohérente avec la règle. Le premier essai du 15/12 (`dev/sim/presence.py`, `vrai` = toutes les pauses comptées présentes) classe les seuils hauts meilleurs (à pauses de 20 et 35 min : ×1.42 et ×2.34 pour 60 min, ×1.28 et ×1.75 pour 90 min) mais pénalise les seuils bas par construction ; avec clics prévus contre clics réels sur 24 h, 60 min vaut 90 min (×1.40, ×1.58, ×2.13 contre ×1.48, ×1.66, ×2.09 à 10, 20 et 35 min), et toutes les cadences restent surestimées de ×1.4 à ×2.1 sur des pauses tirées en loi exponentielle (modèle à valider). À faire avec la mesure : le commentaire « le plus robuste des seuils essayés » de `conseiller.js:90` (chemin livré : fragment changie) | cadence Auto juste ; justification du seuil exacte | Claude, puis décision du mainteneur si un seuil change | ≈ 1 h | — | CON-4 | ouverte : mesure à refaire ; aucune décision à prendre avant son résultat |
