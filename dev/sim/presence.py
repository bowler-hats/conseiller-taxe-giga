#!/usr/bin/env python3
"""Mode Auto : quel seuil de pause sépare le jeu passif d'une absence ?

Compare la moyenne sur 3 h d'horloge, des seuils fixes (30, 45, 60, 90 et, pour la référence cohérente, 120 min) et un seuil adaptatif (2 × la médiane des pauses),
sur 12 journées simulées pour trois rythmes de jeu. Coût : courbe mesurée le 05/11/2026 sur la partie du mainteneur
(perte de production sur 24 h selon le rapport entre la cadence retenue et la vraie, à 0.8 clic/s).
Résultat (05/11/2026, règle d'avant la v2.46 : les `seuil` premières minutes de toute pause comptaient) : seuil de 60 min
retenu, le plus robuste ; le seuil adaptatif surestime ; tous coûtent moins de 1 %.
Règle modélisée depuis le 15/12/2026 (CON-4) : celle de la v2.46 de conseiller.js, où une pause plus longue que le seuil est
écartée en entier (minutes sans clic comptées à 0 seulement si la pause finit avant le seuil, et nuit ou réunion hors moyenne).
Recoupée avec une transcription de `pastMinutes()` qui prend les 180 dernières minutes comptées et ignore la minute en cours
(le code en prend 179 plus la minute en cours, d'où des écarts de quelques % sur une rafale) : sur 2185 points, 2183 à moins de
2 %, les deux autres sur une pause en cours d'exactement 60 min, où le code est de toute façon « absent ».
Référence cohérente avec la règle (CON-27, 15/12/2026) : à chaque point où le code dit « présent », clics prévus (cadence estimée
× minutes où Auto joue sur les 24 h suivantes) contre clics réels. Lecture (A), celle du code : les `seuil` premières minutes de
toute pause comptent comme jouées, la pause n'étant jugée absence qu'après coup. Lecture (B) : Auto muet sur toute pause plus
longue que le seuil, un oracle que le code ne peut pas suivre ; elle ne sert que d'indication (le seuil le plus bas y gagne par
construction). Résultat sous (A) : aucun seuil de 30 à 120 min ne domine ; 60 min a le coût le plus bas à pauses de 20 min, à
0,2 point du meilleur à 10 min et à 0,5 point à 35 min ; tous surestiment de ×1.3 à ×2.6. Réserves : la courbe `COUT` mesurée sur
un rapport de cadences est appliquée ici à un rapport de volumes, les pauses exponentielles sont un modèle non validé, et les
écarts de 0,2 à 0,5 point ne portent pas de dispersion (moyenne de 5 graines). 60 min reste donc un compromis, pas « le plus
robuste ». Premier essai du 15/12 (`vrai` = toutes les pauses comptées présentes) : bloc ci-dessous gardé pour mémoire, il
pénalise les seuils bas par construction.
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

def lignes(seuil, pm, graine, jours, lecture):
    m = journees(jours, pm, random.Random(graine)); N = len(m)
    z = [0 if x is None else x for x in m]; rang = [0] * N; long = [0] * N; i = 0
    while i < N:
        if z[i]: i += 1; continue
        j = i
        while j < N and z[j] == 0: j += 1
        for t in range(i, j): rang[t] = t - i + 1; long[t] = j - i
        i = j
    r = []
    for k in range(2880, N - 1440, 7):
        if rang[k] > seuil: continue   # le code dit « absent » : Auto muet
        reel = sum(z[k:k + 1440])
        actif = sum(1 for t in range(k, k + 1440) if (rang[t] <= seuil if lecture == 'A' else long[t] <= seuil))
        if reel: r.append(estime(m, k, seuil) * 60 * actif / reel)
    return st.median(r), st.mean(cout(x) for x in r)
print("\nRéférence cohérente (clics prévus / clics réels sur 24 h ; médiane du rapport, coût moyen ; 5 graines)")
for lecture in 'AB':
    for pm in (10, 20, 35):
        for seuil in (30, 45, 60, 90, 120):
            v = [lignes(seuil, pm, g, 12, lecture) for g in range(7, 12)]
            print(f"  ({lecture}) pauses {pm:>2} min · seuil {seuil:>3} : ×{st.mean(x[0] for x in v):.2f} · coût {st.mean(x[1] for x in v):+.3f} %")
