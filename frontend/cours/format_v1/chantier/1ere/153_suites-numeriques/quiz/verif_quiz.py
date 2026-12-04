# -*- coding: utf-8 -*-
"""Vérifications du quiz « Suites numériques » (notion 153).

Toutes les réponses refaites par le calcul (termes par récurrence, formules testées sur le nuage, variations,
plus petit terme, raison, terme général, taux réciproque, sommes arithmétiques et géométriques, comportement,
escalier, programmes Python exécutés, modèles, valeur d'équilibre ; épreuve des deux plans), distracteurs
reproduits, valeurs citées dans les corrigés recalculées, figures relues (POINTS = calcul), énoncés sans vert,
données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import contextlib
import io
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
POINTS = FM.POINTS


def proche(a, b, tol=1e-9):
    return abs(a - b) <= tol


def fr(x, nd):
    """Écriture française d'un nombre arrondi : 319{,}1 ; 0{,}664\\,8 ; 2\\,287."""
    s = f"{x:.{nd}f}"
    ent, _, dec = s.partition(".")
    signe = "-" if ent.startswith("-") else ""
    ent = ent.lstrip("-")
    if len(ent) > 3:
        ent = ent[:-3] + "\\," + ent[-3:]
    if len(dec) > 3:
        dec = dec[:3] + "\\," + dec[3:]
    return signe + ent + ("{,}" + dec if dec else "")


def cite(q, x, nd):
    V.ok(fr(x, nd) in q["explication"], f"{q['id']} : la valeur {fr(x, nd)} est citée dans le corrigé")


def executer(q):
    code = re.search(r"```python\n(.*?)```", q["enonce"], re.S).group(1)
    tampon = io.StringIO()
    with contextlib.redirect_stdout(tampon):
        exec(code, {})
    return tampon.getvalue().strip()


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque question a un résultat")
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS),
     "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_153.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_80.txt").read_text(encoding="utf-8")
V.ok(all(f"## {n}. {p}" in cours for n, p in zip(("I", "II", "III", "IV", "V", "VI"), V.QUIZ["parties"])),
     "parties = titres du cours")
for mot in ("4n - 1", "2w_n", "n^2 - 5n + 4", "0{,}5x + 1", "2n - 8", "7 - 4n", "u_3 = 11", "17{,}6", "0{,}85",
            "5 + 9 + 13", "860", "2\\,287", "cycliste", "0{,}5^n", "0{,}6x + 2", "0{,}6u_n", "2 * u - 10", "0{,}75",
            "abeilles", "citerne", "1{,}015", "0{,}94", "480", "MWh", "électricité", "plan A", "4\\,125", "4\\,022",
            "2037", "2057", "330"):
    V.ok(mot not in cours and mot not in exos and mot not in fiche, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
VERTS_STYLES = ("legV", "otGreen", "flecheV", "guideV")
for q in V.QUESTIONS:
    if q.get("figure"):
        V.ok(not any(m in FIG[q["figure"]] for m in VERTS_STYLES), f"{q['id']} : figure « {q['figure']} » sans aucun style vert")
V.ok(not any(m in FIG["ex_enonce"] for m in VERTS_STYLES), "épreuve : figure du contexte sans aucun style vert")
V.ok(all("figure_corrige" not in q or "otGreenDark" in FIG[q["figure_corrige"]] for q in V.QUESTIONS),
     "chaque figure de corrigé porte la réponse en vert")
V.ok(sum(1 for q in V.QUESTIONS if q.get("figure_corrige")) >= 12, "schémas dans au moins 12 corrigés")

# ================================================================ quiz 1
V.titre("Quiz 1 : générer une suite, sens de variation")
u = lambda n: 4 * n - 1  # noqa: E731
V.ok(all(u(n + 1) - u(n) == 4 for n in range(50)), "a1 : u_{n+1} − u_n = 4")
V.vf(Q["a1"], all(u(n + 1) == u(n) + 1 for n in range(50)))
V.ok(POINTS["a1"]["pts"] == [(n, u(n)) for n in range(6)], "a1 : nuage de la figure = (n ; 4n − 1)")
V.ok("$u_0 = -1$, $u_1 = 3$, $u_2 = 7$, $u_3 = 11$" in Q["a1"]["explication"], "a1 : premiers termes cités justes")

w = [5]
for _ in range(4):
    w.append(2 * w[-1] - 4)
V.ok(w[:4] == [5, 6, 8, 12], f"a2 : w_0..w_3 = {w[:4]}")
V.saisies(Q["a2"], w[3], 0)
V.ok(2 * 3 - 4 == 2 and w[4] == 20, "a2 : distracteurs 2 (formule explicite) et 20 (w_4)")

A3 = [(n, n * n - 5 * n + 4) for n in range(7)]
V.ok(POINTS["a3"]["pts"] == A3, "a3 : nuage de l'énoncé = n² − 5n + 4")
formules = [lambda n: n * n - 5 * n + 4, lambda n: n * n - 4 * n + 4, lambda n: -n * n + 5 * n + 4, lambda n: 4 - 2 * n]
V.cle(Q["a3"], [all(g(n) == y for n, y in A3) for g in formules])
V.ok(all(g(0) == 4 for g in formules), "a3 : les quatre formules donnent u_0 = 4 (piège annoncé)")
V.ok("a3_enonce" in FIG and "grid=none" not in FIG["a3_enonce"], "a3 : énoncé avec quadrillage pour la lecture")

fa = lambda t: 0.5 * t + 1  # noqa: E731
ua = [6.0]
for _ in range(60):
    ua.append(fa(ua[-1]))
decroissante = all(ua[k + 1] < ua[k] for k in range(40))  # au-delà, 2 + 4 × 0,5^k = 2 en flottant
V.ok(all(proche(ua[k] - 2, 4 * 0.5 ** k) for k in range(60)), "a4 : u_n − 2 = 4 × 0,5^n")
V.cle(Q["a4"], [0.5 > 0, ua[1] == 4 and ua[2] == 3, all(ua[k + 1] >= ua[k] for k in range(60)), decroissante,
                all(proche(ua[k + 1] - ua[k], 0.5) for k in range(60))])
V.ok(POINTS["a4"]["us"] == [6, 4, 3, 2.5], f"a4 : escalier de la figure {POINTS['a4']['us']}")

ub = [10]
for n in range(30):
    ub.append(ub[-1] + 2 * n - 8)
V.ok(all(ub[n] == n * n - 9 * n + 10 for n in range(31)), "a5 : u_n = n² − 9n + 10")
V.ok(min(ub) == -10 and [n for n, t in enumerate(ub) if t == -10] == [4, 5], "a5 : minimum −10 atteint en n = 4 et 5")
V.saisies(Q["a5"], min(ub), 0)
V.ok(POINTS["a5"]["pts"] == [(n, ub[n]) for n in range(10)], "a5 : nuage de la figure = calcul")
V.ok("$u_1 = 10 - 8 = 2$, $u_2 = 2 - 6 = -4$, $u_3 = -4 - 4 = -8$, $u_4 = -8 - 2 = -10$" in Q["a5"]["explication"],
     "a5 : calcul des termes cité juste")

# ================================================================ quiz 2
V.titre("Quiz 2 : suites arithmétiques et géométriques")
ud = lambda n: 7 - 4 * n  # noqa: E731
V.ok(all(ud(n + 1) - ud(n) == -4 for n in range(50)), "b1 : raison −4")
V.vf(Q["b1"], all(ud(n + 1) - ud(n) == 7 for n in range(50)))

r = (32 - 11) / (10 - 3)
u0 = 11 - 3 * r
V.ok(r == 3 and u0 == 2, "b2 : r = 3, u_0 = 2")
V.saisies(Q["b2"], u0 + 25 * r, 0)
V.ok(POINTS["b2"]["u25"] == u0 + 25 * r and 32 + 25 * r == 107, "b2 : figure u_25 = 77 ; distracteur 107")

k = 1 / 0.85
V.ok(proche(POINTS["b3"]["k"], k), "b3 : coefficient de la figure = 1/0,85")
pourc = [float(re.search(r"\$(\d+(?:\{,\}\d+)?)\\,\\%", c).group(1).replace("{,}", ".")) for c in Q["b3"]["choix"]]
V.cle(Q["b3"], [abs(p - (k - 1) * 100) < 0.05 for p in pourc])
V.ok(proche(0.85 * 1.15, 0.9775) and proche(1 / 1.15, 0.8696, 1e-4), "b3 : contrôle 0,977 5 et distracteur 13,0 %")
V.ok("1{,}176" in Q["b3"]["explication"] and "0{,}977\\,5" in Q["b3"]["explication"], "b3 : valeurs citées")

termes = list(range(5, 82, 4))
V.ok(len(termes) == 20 and termes[-1] == 81, "b4 : 20 termes de 5 à 81")
V.saisies(Q["b4"], sum(termes), 0)
V.ok(POINTS["b4"] == {"n": 20, "S": 860}, "b4 : figure 20 termes, S = 860")
V.ok(19 * 43 == 817 and 21 * 43 == 903, "b4 : distracteurs 817 (19 termes) et 903 (21 termes)")

S8 = sum(200 * 1.1 ** j for j in range(8))
V.ok(proche(S8, 200 * (1 - 1.1 ** 8) / (1 - 1.1), 1e-9), "b5 : formule du cours = somme directe")
V.saisies(Q["b5"], S8, 0.5)
V.ok(proche(POINTS["b5"]["S"], S8), "b5 : figure = somme")
S7 = 200 * (1 - 1.1 ** 7) / (1 - 1.1)
V.ok(round(S7) == 1897 and round(200 * (1 - 1.1 ** 9) / (1 - 1.1)) == 2716, "b5 : distracteurs 1 897 et 2 716")
cite(Q["b5"], 1.1 ** 8, 4)
cite(Q["b5"], S8, 1)
V.ok("2\\,287" in FIG["b5_corrige"] and "1 - 1{,}1^8" in FIG["b5_corrige"], "b5 : figure écrite avec la formule du cours")

# ================================================================ quiz 3
V.titre("Quiz 3 : comportement, algorithmes et méthodes")
uc = lambda n: 3 - 2 * 0.5 ** n  # noqa: E731
V.vf(Q["c1"], abs(uc(60) - 3) < 1e-12 and all(uc(n) < 3 for n in range(40)))
V.ok([uc(n) for n in (0, 1, 2)] == [1, 2, 2.5] and uc(5) == 2.9375, "c1 : u_0, u_1, u_2, u_5")
cite(Q["c1"], uc(10), 3)
V.ok(POINTS["c1"]["pts"] == [(n, uc(n)) for n in range(10)], "c1 : nuage de la figure = calcul")

us = POINTS["c2"]["us"]
V.ok(all(proche(a, b) for a, b in zip(us, [0, 2, 3.2, 3.92, 4.352])), f"c2 : escalier de la figure {us}")
V.ok(proche(0.6 * 5 + 2, 5), "c2 : point d'intersection d'abscisse 5")
V.ok(len(Q["c2"]["etapes"]) == 5 and "y = x" in Q["c2"]["etapes"][0] and "u_0 = 0" in Q["c2"]["etapes"][1],
     "c2 : étapes dans l'ordre du cours")

sortie = executer(Q["c3"])
V.ok(sortie == "3 330", f"c3 : affichage {sortie}")
V.cle(Q["c3"], [c.strip("`") == sortie for c in Q["c3"]["choix"]])
V.ok("`2 170`" in Q["c3"]["choix"], "c3 : distracteur « dernière valeur sous le seuil »")

V.ok(proche(1 + 1.5 / 100, 1.015) and proche(1 - 6 / 100, 0.94), "c4 : coefficients 1,015 et 0,94")
V.ok(["25" in Q["c4"]["gauche"][0], "1{,}5" in Q["c4"]["gauche"][1], "6\\,\\%" in Q["c4"]["gauche"][2],
      "6$ litres" in Q["c4"]["gauche"][3]] == [True] * 4, "c4 : situations")
V.ok(Q["c4"]["droite"] == [r"$u_{n+1} = u_n + 25$", r"$u_{n+1} = 1{,}015\,u_n$", r"$u_{n+1} = 0{,}94\,u_n$",
                           r"$u_{n+1} = u_n - 6$"], "c4 : relations associées dans l'ordre")

ue = [4.0]
for _ in range(300):
    ue.append(0.75 * ue[-1] + 6)
V.ok(abs(ue[-1] - 24) < 1e-9 and all(proche(ue[n], 24 - 20 * 0.75 ** n, 1e-9) for n in range(40)), "c5 : u_n = 24 − 20 × 0,75^n → 24")
V.saisies(Q["c5"], 24, 0)
V.ok(ue[1:4] == [9, 12.75, 15.5625], "c5 : u_1, u_2, u_3")
cite(Q["c5"], ue[15], 2)
V.ok(all(proche(a, b) for a, b in zip(POINTS["c5"]["us"], ue)), "c5 : nuage de la figure = calcul")

# ================================================================ épreuve
V.titre("Épreuve : deux plans d'économies d'énergie")
a = lambda n: 480 - 15 * n  # noqa: E731
b = lambda n: 480 * 0.96 ** n  # noqa: E731
V.ok(FM.EX == {"a0": 480, "r": -15, "q": 0.96}, "figures : données de l'épreuve")
V.ok(all(s in FIG["ex_enonce"] for s in ("$465$", "$450$", "$460{,}8$", "$442{,}368$")), "contexte : valeurs de la figure")
V.ok(proche(b(2), 442.368), "contexte : b_2 = 442,368")
V.cle(Q["x1"], [True, False, False, False])
V.ok(all(a(n + 1) - a(n) == -15 for n in range(40)) and all(proche(b(n + 1) / b(n), 0.96) for n in range(40)),
     "x1 : raisons −15 et 0,96")
V.saisies(Q["x2"], a(10), 0)
V.ok(a(9) == 345 and a(11) == 315, "x2 : distracteurs 345 et 315")
V.saisies(Q["x3"], b(10), 0.5)
cite(Q["x3"], b(10), 1)
cite(Q["x3"], 0.96 ** 10, 4)
V.ok(480 - 10 * 19.2 == 288, "x3 : distracteur 288")
croise = [n for n in range(1, 60) if a(n) < b(n)]
V.ok(croise[0] == 14 and croise == list(range(14, 60)), "x4 : a_n < b_n exactement à partir de n = 14")
V.cle(Q["x4"], [all(a(n + 1) < a(n) and b(n + 1) < b(n) for n in range(60)), b(1) < a(1) and b(2) < a(2),
                all(b(n) < a(n) for n in range(1, 60)), 2025 + croise[0] == 2039 and croise == list(range(14, 60)),
                all(proche(b(n) - b(n + 1), 19.2) for n in range(5))])
for val, nd in ((b(13), 1), (b(14), 1), (b(2), 1)):
    cite(Q["x4"], val, nd)
V.ok(proche(b(1) - b(2), 18.432) and "18{,}432" in Q["x4"]["explication"], "x4 : baisse de la 2e année 18,432")
V.ok(all(0.04 * b(n) < 15 for n in range(7, 60)) and b(7) < 375 < b(6), "x4 : baisse du plan B < 15 dès n = 7 (b < 375)")
V.ok("entre $13$ et $14$" in FIG["x4_corrige"], "x4 : figure, croisement entre 13 et 14")
SA = sum(a(n) for n in range(10))
V.saisies(Q["x5"], SA, 0)
V.ok(SA == 4125 and sum(a(n) for n in range(11)) == 4455, "x5 : 4 125 ; distracteur 4 455 (11 termes)")
SB = sum(b(n) for n in range(10))
V.ok(proche(SB, 480 * (1 - 0.96 ** 10) / 0.04), "x6 : formule = somme directe")
V.saisies(Q["x6"], SB, 0.5)
V.ok(round(480 * (1 - 0.96 ** 9) / 0.04) == 3690 and round(480 * (1 - 0.96 ** 11) / 0.04) == 4341, "x6 : distracteurs 3 690 et 4 341")
cite(Q["x6"], (1 - 0.96 ** 10) / 0.04, 3)
V.ok(round(SA - SB) == 103, "x6 : écart 103 MWh")
sortie = executer(Q["x7"])
V.ok(sortie == "2037", f"x7 : affichage {sortie}")
V.cle(Q["x7"], [c.strip("$") == sortie for c in Q["x7"]["choix"]])
V.ok(b(11) >= 300 > b(12), "x7 : b_11 ≥ 300 > b_12")
cite(Q["x7"], b(11), 1)
cite(Q["x7"], b(12), 1)
n0 = next(n for n in range(100) if a(n) == 0)
V.vf(Q["x8"], n0 == 32 and 2025 + n0 == 2057 and a(33) < 0 and all(b(n) > 0 for n in range(500)) and b(500) < 1e-6)
V.ok(POINTS["x8"]["n0"] == n0, "x8 : figure a_32 = 0")

V.fin()
