# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Raisonner et démontrer » (3e, notion 250).

Chaque clé est recalculée : contre-exemples cherchés par balayage, propriétés de nombres testées sur des centaines
d'entiers et démontrées avec sympy (identités), géométrie relue sur les coordonnées des figures (angles, longueurs,
parallélisme, angle droit), suffisance des informations du losange démontrée sur un parallélogramme quelconque,
recette de Yasmine testée et démontrée. Structure, parties, niveaux, vrai-faux, figures d'énoncé sans vert,
largeurs des images, données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif, n as NS, x as XS  # noqa: E402

V = Verif(__file__)
Q, MF = V.Q, V.FIGM
FIG = MF.FIGURES
D = MF.DONNEES
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_245.txt", "exercices.txt", "fiche_165.txt")).replace(" ", " ")
n_, a_, b_, x_ = sp.symbols("n a b x")


def absent(tok):
    motif = re.escape(tok)
    if tok[0].isdigit():
        motif = r"(?<![0-9}])" + motif
    if tok[-1].isdigit():
        motif += r"(?![0-9]|\{,\}[0-9])"
    return re.search(motif, SOURCES) is None


def ang(o, p, q):
    a1 = math.atan2(p[1] - o[1], p[0] - o[0])
    a2 = math.atan2(q[1] - o[1], q[0] - o[0])
    d = abs(math.degrees(a1 - a2)) % 360
    return min(d, 360 - d)


def dist(p, q):
    return math.hypot(q[0] - p[0], q[1] - p[1])


def vect(p, q):
    return (q[0] - p[0], q[1] - p[1])


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


V.titre("Structure")
V.structure()
PP = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [PP[0:2], PP[2:3], PP[3:4]], "quiz 1 : parties I-II ; quiz 2 : III ; quiz 3 : IV")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["parties"] == PP and [q["partie"] for q in EXO["questions"]] == [PP[0], PP[0], PP[1], PP[1], PP[2], PP[2], PP[3], PP[3]],
     "épreuve : les quatre parties, deux questions chacune, dans l'ordre")
V.ok(EXO["duree"] <= 30 and EXO.get("contexte_figure") == "x_recette", "épreuve : 30 minutes au plus, tableau de Yasmine en figure de contexte")
cours = (DOSSIER / "cours_245.txt").read_text(encoding="utf-8")
ROM = ("I", "II", "III", "IV")
V.ok(len(PP) == 4 and all(f"## {r}. {p}\n" in cours for r, p in zip(ROM, PP)), "parties = titres des quatre sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") == q["id"] + "_corrige" and q["id"] + "_corrige" in FIG for q in V.QUESTIONS), "un schéma par correction")
ENONCES = {"a4", "b1", "b2", "b3", "b5", "c3", "x5", "x6"}
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == ENONCES, "figures d'énoncé : a4, b1, b2, b3, b5, c3, x5, x6")
V.ok(all(Q[i]["figure"] == i + "_enonce" for i in ENONCES), "figures d'énoncé nommées <id>_enonce")
V.ok(all("figure" in Q[i]["enonce"] for i in ENONCES) and not any("figure" in q["enonce"] for q in V.QUESTIONS if q["id"] not in ENONCES),
     "les énoncés renvoient à leur figure, et seulement s'il y en a une")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        V.ok(re.search(r"::: resultat\nVraies : ", q["explication"]) is not None, f"{q['id']} : résultat « Vraies : … »")

V.titre("Largeurs (téléphone)")
from PIL import Image  # noqa: E402
IMG = Path(__file__).resolve().parent / "figures" / "images"
larg = {n: Image.open(IMG / (n + ".png")).size[0] for n in FIG}
V.ok(max(larg.values()) <= 730, f"les {len(FIG)} images font au plus 730 px de large (max {max(larg.values())} px)")

V.titre("Données")
for mot in ("Yasmine", "recette", "se termine par", "opposés par le sommet", "quatre entiers consécutifs", "6n + 15", "7{,}5",
            "2{,}8", "9{,}2", "89{,}75", "38^\\circ", "52^\\circ", "55^\\circ", "70^\\circ", "RSTU", "KLMN", "GHI", "XYZ", "STU",
            "1 + 3 + 5", "n(n + 2)", "4n + 6", "2n^2 + 2n", "Théo calcule", "Mila", "Ana ", "Paul", "289", "256"):
    V.ok(absent(mot), f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(not absent("Tom"), "contrôle du balayage : « Tom » (exercice 2488) est bien trouvé")

# ================================================================== quiz 1
V.titre("Quiz 1 : contre-exemple, réciproque, contraposée")
couples = [tuple(Fr(c.replace("$", "").replace("{,}", ".").replace("−", "-")) for c in ch.split(" et ")) for ch in Q["a1"]["choix"]]
V.cle(Q["a1"], [not (a + b > a and a + b > b) for a, b in couples])

sommes = [sum(range(1, 2 * k, 2)) for k in (2, 3, 4, 5)]
V.ok(sommes == [4, 9, 16, 25] and all(f"= {s}$" in Q["a2"]["enonce"] for s in sommes), "a2 : les quatre sommes de Théo (4, 9, 16, 25) sont justes")
V.ok(all(sum(range(1, 2 * k, 2)) == k * k for k in range(1, 400)), "a2 : la propriété est vraie (testée jusqu'à 399 impairs), mais 4 exemples ne la démontrent pas")
V.vf(Q["a2"], False)

V.ok(15 % 5 == 0 and 15 % 10 != 0, "a3 : 15 est divisible par 5 sans se terminer par 0 : contre-exemple à la réciproque")
V.ok(all(k % 5 == 0 for k in range(0, 5000) if k % 10 == 0) and all(k % 10 != 0 for k in range(0, 5000) if k % 5 != 0),
     "a3 : la propriété et sa contraposée sont vraies (balayage jusqu'à 5 000)")
g, d = Q["a3"]["gauche"], Q["a3"]["droite"]
V.ok(g == ["L'hypothèse", "La conclusion", "La réciproque", "La contraposée"]
     and "se termine par $0$" in d[0] and "divisible par $5$" in d[1]
     and re.search(r"Si un nombre entier est divisible par \$5\$, alors il se termine par \$0\$", d[2])
     and re.search(r"n'est pas divisible par \$5\$, alors il ne se termine pas par \$0\$", d[3]), "a3 : paires hypothèse, conclusion, réciproque, contraposée")

A4 = D["a4"]
V.ok(Fr(A4["OR"]).limit_denominator() / Fr(str(A4["OP"])) == Fr(str(A4["OS"])) / Fr(A4["OQ"]) == Fr(2, 5), "a4 : OR/OP = OS/OQ = 0,4")
O, Pp, Qq, R, S = MF.config_a4()
V.ok(abs(cross(vect(R, S), vect(Pp, Qq))) < 1e-9, "a4 : sur la figure, (RS) // (PQ) (calcul vectoriel)")
V.ok("2{,}8" in Q["a4"]["enonce"] and "$OQ = 7$" in Q["a4"]["enonce"], "a4 : énoncé conforme aux données de la figure")
V.cle(Q["a4"], [c.startswith("La réciproque du théorème de Thalès") for c in Q["a4"]["choix"]])

c5 = Q["a5"]["choix"]
V.ok("ont la même mesure, alors ils sont opposés par le sommet" in c5[0]
     and "n'ont pas la même mesure, alors ils ne sont pas opposés par le sommet" in c5[2], "a5 : réciproque et contraposée bien écrites")
T1, T2, T3 = (3.35, 0.0), (6.05, 0.0), (4.7, 1.35 * math.tan(math.radians(40)))
V.ok(abs(ang(T1, T2, T3) - ang(T2, T1, T3)) < 1e-9, "a5 : sur la figure, angles à la base égaux (contre-exemple à la réciproque)")
V.cle(Q["a5"], [True, False, True, False, True])

# ================================================================== quiz 2
V.titre("Quiz 2 : démontrer en géométrie")
R1, S1, T1b, U1 = MF.R1, MF.S1, MF.T1, MF.U1
V.ok(abs(dist(R1, T1b) - dist(S1, U1)) < 1e-9 and all(abs(ang(p2, p1, p3) - 90) < 1e-9 for p1, p2, p3 in
                                                      ((R1, S1, T1b), (S1, T1b, U1), (T1b, U1, R1), (U1, R1, S1))),
     "b1 : figure = parallélogramme de diagonales égales, rectangle")
V.ok(Q["b1"]["choix"][1].startswith("« Si un quadrilatère est un rectangle") and "quadrilatère a des diagonales" in Q["b1"]["choix"][2],
     "b1 : pièges = sens inverse et propriété fausse (trapèze)")
V.cle(Q["b1"], [c.startswith("« Si un parallélogramme a des diagonales de même longueur") for c in Q["b1"]["choix"]])

B2 = D["b2"]
gi2, s2 = Fr(str(B2["GI"])) ** 2, Fr(B2["GH"]) ** 2 + Fr(B2["HI"]) ** 2
H, I, Gp, angH = MF.tri_b2()
V.ok(gi2 == Fr(8464, 100) and s2 == 85 and gi2 != s2, "b2 : GI² = 84,64 ≠ 85 = GH² + HI² : pas rectangle")
V.ok(abs(angH - 89.75) < .01 and abs(ang(H, I, Gp) - angH) < 1e-9 and abs(dist(H, Gp) / dist(H, I) - 6 / 7) < 1e-9
     and abs(dist(Gp, I) / dist(H, I) - 9.2 / 7) < 1e-9, f"b2 : figure à l'échelle, angle en H = {angH:.3f}° (≈ 89,75°)")
V.vf(Q["b2"], False)

Xp, Yp, Z = MF.tri_b3()
V.ok(abs(ang(Xp, Yp, Z) - 38) < 1e-9 and abs(ang(Yp, Xp, Z) - 52) < 1e-9 and abs(ang(Z, Xp, Yp) - 90) < 1e-9,
     "b3 : figure : X = 38°, Y = 52°, Z = 90°")
V.ok(180 - 38 - 52 == 90 and "180^\\circ - 38^\\circ - 52^\\circ = 90^\\circ" in Q["b3"]["etapes"][2], "b3 : calcul de Z")
e3 = Q["b3"]["etapes"]
V.ok(e3[0].startswith("On sait que") and e3[1].startswith("Or") and e3[2].startswith("Donc") and "rectangle en $Z$" in e3[3],
     "b3 : ordre On sait que, Or, Donc, conclusion")

u1, u2, v1, v2 = sp.symbols("u1 u2 v1 v2", real=True)
uu, vv = sp.Matrix([u1, u2]), sp.Matrix([v1, v2])     # K origine, L = u, N = v, M = u + v
losange = sp.expand(vv.dot(vv) - uu.dot(uu))           # nul ⇔ KL = KN (losange)
conds = {
    0: sp.expand(uu.dot(uu) - vv.dot(vv)),              # KL² = LM² (LM = KN)
    1: sp.expand((uu + vv).dot(vv - uu)),               # (KM) ⊥ (LN)
    2: sp.expand((uu + vv).dot(uu + vv) - (vv - uu).dot(vv - uu)),   # KM² = LN²
    3: sp.expand((-uu).dot(vv)),                        # angle en L droit : LK · LM = 0
    4: sp.Integer(0),                                   # KL = MN : toujours vrai
}
suffit = []
for k in range(5):
    c = conds[k]
    if c == 0:
        suffit.append(False)
        continue
    suffit.append(sp.simplify(c + losange) == 0 or sp.simplify(c - losange) == 0)
rect = {u1: 4, u2: 0, v1: 0, v2: 2}
V.ok(all(conds[k].subs(rect) == 0 for k in (2, 3, 4)) and losange.subs(rect) != 0, "b4 : le rectangle 4 × 2 vérifie KM = LN, l'angle droit et KL = MN sans être un losange")
V.cle(Q["b4"], suffit)

T, U, Sb = MF.tri_b5()
Vp, W = (-.55, Sb[1]), (4.55, Sb[1])
aT, aU, aS = ang(T, U, Sb), ang(U, T, Sb), ang(Sb, T, U)
V.ok(abs(ang(Sb, Vp, T) - 55) < 1e-9 and abs(aS - 70) < 1e-9 and abs(ang(Sb, U, W) - 55) < 1e-9, "b5 : figure : VST = 55°, TSU = 70°, WSU = 55°")
V.ok(abs(aT - 55) < 1e-9 and abs(aU - 55) < 1e-9, "b5 : alternes-internes : T = U = 55°")
iso_S = abs(dist(Sb, T) - dist(Sb, U)) < 1e-9
equi = iso_S and abs(dist(T, U) - dist(Sb, T)) < 1e-9
rect_S = abs(aS - 90) < 1e-9
iso_T = abs(dist(T, Sb) - dist(T, U)) < 1e-9
V.cle(Q["b5"], [iso_S, equi, rect_S, iso_T])

# ================================================================== quiz 3
V.titre("Quiz 3 : calcul littéral")
PAIRES = [(4, 10), (6, 6), (8, 2), (-2, 14)]


def couvre(e1, e2):
    """Écriture juste : les deux nombres sont toujours pairs, et tout couple de nombres pairs est atteint."""
    grille = [(a, b) for a in range(-10, 11) for b in range(-10, 11)]
    pairs = all(e1.subs({a_: a, b_: b}) % 2 == 0 and e2.subs({a_: a, b_: b}) % 2 == 0 for a, b in grille)
    tous = all(any(e1.subs({a_: a, b_: b}) == p[0] and e2.subs({a_: a, b_: b}) == p[1] for a, b in grille) for p in PAIRES)
    return pairs and tous


ecr = []
for ch in Q["c1"]["choix"]:
    t1, t2 = [sp.sympify(s.replace("$", "").replace("2a", "2*a").replace("2b", "2*b"), locals={"a": a_, "b": b_}) for s in ch.split(" et ")]
    V.ok(True, f"c1 : « {ch} » lu {t1}, {t2} → {'juste' if couvre(t1, t2) else 'faux'}")
    ecr.append(couvre(t1, t2))
V.cle(Q["c1"], ecr)

somme4 = sum(n_ + k for k in range(4))
V.ok(sp.expand(somme4 - 2 * (2 * n_ + 3)) == 0 and all(sum(m + k for k in range(4)) % 2 == 0 for m in range(-300, 300)),
     "c2 : n + (n+1) + (n+2) + (n+3) = 2(2n + 3), pair (balayage de −300 à 300)")
V.vf(Q["c2"], all(sum(m + k for k in range(4)) % 2 == 0 for m in range(-300, 300)))

prog = (x_ * 4 + 6) / 2 - x_
V.ok(sp.simplify(prog - (x_ + 3)) == 0 and (5 * 4 + 6) / 2 - 5 == 8, "c3 : ((4x + 6) ÷ 2) − x = x + 3 ; contrôle avec 5 : 8")
V.saisies(Q["c3"], XS + 3)
V.ok(sp.simplify((x_ * 4 + 3) - x_ - (3 * x_ + 3)) == 0, "c3 : l'erreur « diviser seulement le 6 » donne 3x + 3 (refusée)")

V.ok(sp.expand(n_ * (n_ + 2) + 1 - (n_ + 1) ** 2) == 0 and 3 * 5 + 1 == 16 and 6 * 8 + 1 == 49, "c4 : n(n + 2) + 1 = (n + 1)² ; 16 et 49")
e4 = Q["c4"]["etapes"]
V.ok("n + 2" in e4[0] and "n(n + 2) + 1$" in e4[1] and "n^2 + 2n + 1$" in e4[2] and "(n + 1)^2" in e4[3] and "carré d'un entier" in e4[4],
     "c4 : étapes lettre, traduction, développement, factorisation, conclusion")

E = range(-200, 201)
props = [all((6 * m + 15) % 3 == 0 for m in E), all((6 * m + 15) % 2 == 1 for m in E), all((6 * m + 15) % 6 == 0 for m in E),
         all((6 * m + 15) % 5 == 0 for m in E), all((6 * m + 15) % 9 == 0 for m in E)]
V.ok(sp.expand(3 * (2 * n_ + 5) - (6 * n_ + 15)) == 0 and sp.expand(2 * (3 * n_ + 7) + 1 - (6 * n_ + 15)) == 0, "c5 : 3(2n + 5) et 2(3n + 7) + 1")
V.ok(21 % 5 and 21 % 6 and 21 % 9, "c5 : n = 1 donne 21, contre-exemple pour 5, 6 et 9")
V.cle(Q["c5"], props)

# ================================================================== épreuve
V.titre("Épreuve : la recette de Yasmine")
REC = MF.RECETTE
V.ok(all(a * a + b * b == c * c for a, b, c in REC.values()), "tableau : les quatre triangles (n = 2 à 5) sont rectangles")
V.ok(sp.expand((n_ ** 2 - 1) ** 2 + (2 * n_) ** 2 - (n_ ** 2 + 1) ** 2) == 0, "recette démontrée : (n² − 1)² + (2n)² = (n² + 1)²")
V.ok(all(m * m + 1 > max(2 * m, m * m - 1) for m in range(2, 1000)), "contexte : le plus grand côté est n² + 1 pour n ≥ 2")
V.cle(Q["x1"], [True, False, False, False])
V.ok(REC[3] == (6, 8, 10) and max(REC[3]) % 2 == 0 and max(REC[2]) % 2 == 1, "x2 : n = 3 donne 10 (pair) ; n = 2 donne 5 (impair)")
V.vf(Q["x2"], max(REC[3]) % 2 == 0)
V.ok("est rectangle, alors il est obtenu par la recette" in Q["x3"]["choix"][0]
     and "n'est pas rectangle, alors il n'est pas obtenu" in Q["x3"]["choix"][1], "x3 : réciproque juste ; la contraposée en piège")
V.cle(Q["x3"], [True, False, False, False])
tri = tuple(sorted(D["x4"]))
rect4 = tri[0] ** 2 + tri[1] ** 2 == tri[2] ** 2
de_recette = any(tuple(sorted((2 * m, m * m - 1, m * m + 1))) == tri for m in range(2, 500))
V.ok(rect4 and not de_recette and not any(m * m == 19 for m in range(10)), "x4 : 12-16-20 rectangle, pas obtenu par la recette (n² = 19 impossible)")
V.cle(Q["x4"], [rect4, de_recette, rect4 and not de_recette, False, False])
A, B, C = MF.tri_abc(.3)
X5 = D["x5"]
V.ok(X5["AC"] ** 2 == 289 == X5["AB"] ** 2 + X5["BC"] ** 2 and (X5["AB"], X5["BC"], X5["AC"]) == REC[4], "x5 : n = 4, 17² = 64 + 225 = 289")
V.ok(abs(ang(B, A, C) - 90) < 1e-9 and abs(dist(B, C) / dist(A, B) - 15 / 8) < 1e-9, "x5 : figure à l'échelle, angle droit en B")
e5 = Q["x5"]["etapes"]
V.ok("[AC]" in e5[0] and "289" in e5[1] and e5[2].startswith("Or") and "rectangle en $B$" in e5[3], "x5 : ordre des étapes")
A6, B6, C6 = MF.tri_abc(.28)
d_dir = (1.0, 0.0)
V.ok(abs(cross(d_dir, vect(B6, C6))) < 1e-12 and abs(d_dir[0] * (A6[0] - B6[0]) + d_dir[1] * (A6[1] - B6[1])) < 1e-12,
     "x6 : (d) ⊥ (AB) et (d) // (BC) sur la figure")
V.cle(Q["x6"], [True, False, False, False])
V.saisies(Q["x7"], NS ** 4 + 2 * NS ** 2 + 1, var=NS)
perim = [2 * m + (m * m - 1) + (m * m + 1) for m in range(2, 600)]
V.ok(all(p == 2 * m * (m + 1) for p, m in zip(perim, range(2, 600))), "x8 : périmètre = 2n² + 2n = 2n(n + 1)")
V.cle(Q["x8"], [all(p % 4 == 0 for p in perim), all(p % 2 == 1 for p in perim), all(p % 3 == 0 for p in perim),
                all(math.isqrt(p) ** 2 == p for p in perim)])
V.ok(perim[2] == 40 and perim[0] == 12, "x8 : contre-exemples n = 4 (40) et n = 2 (12)")
V.fin()
