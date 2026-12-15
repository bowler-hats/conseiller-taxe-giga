#!/usr/bin/env python3
"""Mode Auto : quel seuil de pause sépare le jeu passif d'une absence ?

Compare la moyenne sur 3 h d'horloge, des seuils fixes (30, 45, 60, 90 min) et un seuil adaptatif (2 × la médiane des pauses),
sur 12 journées simulées pour trois rythmes de jeu. Coût : courbe mesurée le 05/11/2026 sur la partie du mainteneur
(perte de production sur 24 h selon le rapport entre la cadence retenue et la vraie, à 0.8 clic/s).
Résultat (05/11/2026, règle d'avant la v2.46 : les `seuil` premières minutes de toute pause comptaient) : seuil de 60 min
retenu, le plus robuste ; le seuil adaptatif surestime ; tous coûtent moins de 1 %.
Règle modélisée depuis le 15/12/2026 (CON-4) : celle de la v2.46 de conseiller.js, où une pause plus longue que le seuil est
écartée en entier (minutes sans clic comptées à 0 seulement si la pause finit avant le seuil, et nuit ou réunion hors moyenne).
Recoupée avec une transcription de `pastMinutes()` qui prend les 180 dernières minutes comptées et ignore la minute en cours
(le code en prend 179 plus la minute en cours, d'où des écarts de quelques % sur une rafale) : sur 2185 points, 2183 à moins de
2 %, les deux autres sur une pause en cours d'exactement 60 min, où le code est de toute façon « absent ».
Limite de la référence (15/12/2026) : `vrai` compte comme présence toutes les pauses de `journees()`, même celles que la règle
écarte (absence, aucun clic prévu) ; les seuils bas y sont donc pénalisés par construction, et le classement ci-dessous (les
seuils plus hauts semblent meilleurs : à des pauses de 20 et 35 min, 60 min donne ×1.42 et ×2.34, 90 min ×1.28 et ×1.75) ne dit
rien du seuil à garder. Avec une référence cohérente avec la règle (clics prévus contre clics réels sur 24 h, Auto muet quand le
code dit « absent »), 60 min vaut 90 min : ×1.40, ×1.58, ×2.13 contre ×1.48, ×1.66, ×2.09 pour des pauses de 10, 20 et 35 min.
Le « plus robuste » du 05/11 n'est donc ni confirmé ni infirmé : mesure à refaire avec cette référence (CON-27).
Usage : python3 dev/sim/presence.py
"""
import random, statistics as st, bisect
COUT = [(0, -0.24), (0.5, -0.19), (0.75, -0.06), (0.9, -0.02), (1, 0), (1.1, 0.01), (1.25, -0.04), (1.5, -0.52), (2, -2.15), (3, -11.11), (5, -21)]
def cout(r):
    xs = [a for a, _ in COUT]; i = bisect.bisect(xs, r)
    if i == 0: return COUT[0][1]
    if i >= len(COUT): return COUT[-1][1]
    (x0, y0), (x1, y1) = COUT[i - 1], COUT[i]; return y0 + (y1 - y0) * (r - x0) / (x1 - x0)
def journees(jours, pause_moy, rng):
    m = []  # clics par minute, None = absent
    while len(m) < jours * 1440:
        for _ in range(rng.choice([1, 2, 3])):  # blocs de présence dans la journée
            bloc = rng.randint(60, 300); t = 0
            while t < bloc:
                g = int(rng.expovariate(1 / pause_moy)); m += [0] * min(g, bloc - t); t += g
                if t >= bloc: break
                d = rng.randint(1, 3); m += [rng.randint(240, 420) for _ in range(d)]; t += d
            m += [None] * rng.randint(45, 120)  # absence courte
        m += [None] * rng.randint(420, 540)  # nuit
    return m
def estime(m, k, seuil):
    # remonte au plus 24 h ; minutes comptées : présentes ou absentes (panneau ouvert), sauf une pause sans clic plus longue
    # que le seuil, écartée en entier (règle de la v2.46 de conseiller.js ; avant, ses `seuil` premières minutes comptaient)
    lo = max(0, k - 1439); seq = [0 if x is None else x for x in m[lo:k]]   # 1439 min : `k > m0 - JOUR` dans pastMinutes()
    cnt = [True] * len(seq); i = 0
    while i < len(seq):
        if seq[i] != 0: i += 1; continue
        j = i
        while j < len(seq) and seq[j] == 0: j += 1
        if seuil is not None and j - i > seuil: cnt[i:j] = [False] * (j - i)   # la pause en cours (fin de seq) est jugée de même
        i = j
    tot = n = 0
    for i in range(len(seq) - 1, -1, -1):
        if cnt[i]: tot += seq[i]; n += 1
        if n >= 180: break
    return tot / 60 / max(n, 30)
def seuil_adapt(m, k):
    # 2 × la médiane des pauses entre séries terminées des dernières 24 h, borné à 20-90 min
    lo = max(0, k - 1439); seq = [0 if x is None else x for x in m[lo:k]]; gaps = []; run = 0; seen = False
    for x in seq:
        if x: 
            if seen and run: gaps.append(run)
            run = 0; seen = True
        else: run += 1
    gaps = [g for g in gaps if g < 240]
    return min(90, max(20, 2 * st.median(gaps))) if gaps else 45
for pause_moy in (10, 20, 35):
    rng = random.Random(7); m = journees(12, pause_moy, rng)
    pres = [x for x in m if x is not None]; vrai = sum(pres) / 60 / len(pres)
    pts = [k for k in range(2880, len(m), 7) if m[k] is not None]
    print(f"\npauses de {pause_moy} min en moyenne entre séries · vraie cadence de présence {vrai:.2f}/s")
    for nom, f in [('horloge 3 h (sans seuil)', lambda k, m=m: estime(m, k, None)), ('seuil 30 min', lambda k, m=m: estime(m, k, 30)), ('seuil 45 min', lambda k, m=m: estime(m, k, 45)),
                   ('seuil 60 min', lambda k, m=m: estime(m, k, 60)), ('seuil 90 min', lambda k, m=m: estime(m, k, 90)), ('seuil adaptatif', lambda k, m=m: estime(m, k, seuil_adapt(m, k)))]:
        r = [f(k) / vrai for k in pts]; c = [cout(x) for x in r]
        print(f"  {nom:<22} médiane ×{st.median(r):.2f} · surestimé ×1.5+ {100*sum(x>=1.5 for x in r)/len(r):4.1f} % du temps · ×2+ {100*sum(x>=2 for x in r)/len(r):4.1f} % · coût moyen {st.mean(c):+.3f} %")
