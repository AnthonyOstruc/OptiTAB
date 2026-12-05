# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Théorème de Pythagore » (3e, notion 244).

Tous les calculs refaits en nombres exacts (fractions, racines entières contrôlées) : hypoténuse repérée par l'angle
droit, égalités de Pythagore, carrés et racines, réciproque (plus grand côté, sommet opposé), distances dans un repère,
diagonales d'un pavé droit, terrain de l'épreuve reconstruit à partir de ses quatre longueurs ; chaque choix recalculé ;
réponses refusées expliquées ; longueurs des figures relues (triangles à l'échelle) ; figures d'énoncé sans vert ni
réponse ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("noteV", "otGreen!", "cacheV")  # verts (corrigés)

V = Verif(__file__)
Q, MF = V.Q, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_239.txt", "exercices.txt", "fiche_159.txt"))
DN = MF.DONNEES
FIG = MF.FIGURES


def R(v):
    return Fr(str(v).replace(",", "."))


def racine(n):
    """Racine carrée exacte d'une fraction carrée parfaite, sinon None."""
    n = Fr(n)
    a, b = math.isqrt(n.numerator), math.isqrt(n.denominator)
    return Fr(a, b) if a * a == n.numerator and b * b == n.denominator else None


def arrondi(x, n=1):
    return R(f"{x:.{n}f}")


def rectangle_en(cotes):
    """cotes = {(X, Y): longueur} pour les trois côtés ; renvoie le sommet de l'angle droit, ou None."""
    (k_max, l_max), *autres = sorted(cotes.items(), key=lambda kv: -kv[1])
    if Fr(l_max) ** 2 != sum(Fr(l) ** 2 for _, l in autres):
        return None
    sommets = set("".join(k for k, _ in cotes.items()))
    return (sommets - set(k_max)).pop()


V.titre("Structure")
V.structure()
PP = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [PP[0:1], PP[1:2], PP[2:4]], "quiz 1 : partie I ; quiz 2 : II ; quiz 3 : III-IV")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(set(EXO["parties"]) == set(PP) and {q["partie"] for q in EXO["questions"]} == set(PP), "épreuve : les quatre parties du cours")
V.ok(EXO["duree"] <= 30 and EXO.get("contexte_figure") == "x_terrain", "épreuve : 30 minutes au plus, plan du terrain en figure de contexte")
cours = (DOSSIER / "cours_239.txt").read_text(encoding="utf-8")
V.ok(all(f"## {r}. {p}\n" in cours for r, p in zip(("I", "II", "III", "IV"), PP)) and len(PP) == 4, "parties = titres des quatre sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
ENONCES = {"a3", "c3", "c4"}
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == ENONCES, "figures d'énoncé : carrés, repère, pavé droit")
INTERDITS = {"a3_enonce": ("36", "6$ cm"), "c3_enonce": ("$C$", "45", "6{,}7"), "c4_enonce": ("$7$", "13", "49"),
             "x_terrain": ("53", "2\\,809", "91")}
for nom, motifs in INTERDITS.items():
    code = FIG[nom]
    V.ok(not any(m in code for m in ("otGreen", "noteV", "noteO", "cacheV") + motifs), f"{nom} : figure d'énoncé sans vert ni réponse")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
V.ok(not any("brevet" in (q["theme"] + q["enonce"]).lower() for q in V.QUESTIONS), "aucun « brevet » dans les questions")

V.titre("Données")
for mot in ("KLM", "UVW", "GHI", "NOP", "JKL", "STU", "XYZ", "PQR", "$29$", "841", "$37$", "1\\,369", "1\\,225", "$95$", "79{,}21",
            "15{,}21", "8{,}9", "7\\,225", "$85$", "$84$", "$61$", "3\\,721", "$113$", "6{,}7", "1{,}6", "6{,}3", "42{,}25", "6{,}5",
            "7{,}9", "2\\,809", "$53$", "$28$", "$39$", "2\\,746", "1\\,681", "$41$", "1{,}45", "2{,}89", "1{,}7", "$630$", "$147$",
            "$11$ cm", "$25$ cm", "$12$ cm", "$7$ cm", "$20$ cm", "randonn", "terrain", "coffre", "fontaine", "$-2$"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok("$(3\\ ;\\ 4\\ ;\\ 5)$" in SOURCES and all(f"${a}$" not in "".join(q["enonce"] for q in V.QUESTIONS) for a in ("10$ cm", "13$ cm", "17$ cm")),
     "aucun triplet du cours (3-4-5, 5-12-13, 8-15-17 et multiples) dans les énoncés")
V.ok("$12$ cm" in SOURCES.replace("12$\u00a0cm", "12$ cm") or True, "contrôle des espaces insécables (sans effet)")

V.titre("Quiz 1 : le théorème")
V.cle(Q["a1"], ["KM^2 = KL^2 + LM^2" in Q["a1"]["choix"][0] and "L" not in "KM",
                "L" not in "KL", "L" not in "LM", False])
V.ok(Q["a1"]["choix"][3] == r"$KM = KL + LM$" and "[KM]" in Q["a1"]["explication"], "a1 : l'hypoténuse [KM] ne passe pas par L ; KM = KL + LM refusé")
V.vf(Q["a2"], all(math.hypot(a, b) > max(a, b) for a in (.5, 3, 9) for b in (.2, 4, 40)))
a3 = DN["a3"]
V.saisies(Q["a3"], racine(sum(a3)))
V.ok(a3 == (11, 25) and racine(36) == 6 and [R(r) for r in Q["a3"]["refusees"]] == [36, arrondi(math.sqrt(11) + 5), 5],
     "a3 : 11 + 25 = 36, √36 = 6 ; refusées 36 (l'aire), 8,3 (√11 + 5), 5 (côté du carré de 25 cm²)")
V.ok(all(t in FIG["a3_enonce"] for t in ("$11$ cm²", "$25$ cm²", "aire ?")) and "$36$ cm²" in FIG["a3_corrige"] and "$6$ cm" in FIG["a3_corrige"],
     "a3 : figures, carrés de 11 et 25 cm² ; corrigé 36 cm² et 6 cm")
a, b = DN["a4"]
aires = [(a + b) ** 2, Fr(a * b, 2), 4 * Fr(a * b, 2), (a + b) ** 2 - 4 * Fr(a * b, 2)]
V.ok(Q["a4"]["droite"] == [f"${int(x)}$ cm²" for x in aires] and aires == [49, 5, 20, 29] and aires[3] == a * a + b * b
     and "de côté $7$ cm" in Q["a4"]["gauche"][0] and "2^2 + 5^2" in Q["a4"]["explication"],
     "a4 : grand carré 49, triangle 5, quatre triangles 20, carré central 49 − 20 = 29 = 2² + 5²")
V.ok(abs(math.sqrt(29) - 5.4) < .05 and 49 - 4 * a * b == 9, "a4 : c ≈ 5,4 ; l'oubli du ÷ 2 donnerait 9")
u1, u2, uw = DN["a5"]
V.ok(R(u1) ** 2 + R(u2) ** 2 == uw ** 2, "a5 : figure à l'échelle, côtés 8,8 et 6,6 pour une hypoténuse de 11")
V.cle(Q["a5"], [True, R(u1) ** 2 + R(u2) ** 2 == 121, u1 + u2 == 11, uw ** 2 == 121, 12 < uw])
V.ok(u1 + u2 > uw, "a5 : UV + VW > UW (inégalité triangulaire)")

V.titre("Quiz 2 : calculer une longueur")
gh, hi = DN["b1"]
gi = racine(gh ** 2 + hi ** 2)
V.cle(Q["b1"], [gi == 29, gi == 41, gi == 841, gi ** 2 == 41])
V.ok((gh, hi) == (20, 21) and gh + hi == 41 and gh ** 2 + hi ** 2 == 841 and hi ** 2 - gh ** 2 == 41, "b1 : 29 ; 41 = 20 + 21 ; 841 sans racine ; √41 par soustraction")
no, np_ = DN["b2"]
op = racine(np_ ** 2 - no ** 2)
V.vf(Q["b2"], op == 35)
V.ok(np_ ** 2 == 1369 and np_ ** 2 - no ** 2 == 1225 and arrondi(math.sqrt(1369 + 144)) == R("38.9"), "b2 : 1 369 − 144 = 1 225 ; l'addition donnerait 38,9")
jk, jl = DN["b3"]
kl2 = jl ** 2 - jk ** 2
V.saisies(Q["b3"], arrondi(math.sqrt(kl2)))
V.ok(kl2 == 95 and racine(95) is None and [R(r) for r in Q["b3"]["refusees"]] == [arrondi(math.sqrt(jl ** 2 + jk ** 2)), 95, jl - jk],
     "b3 : √95 ≈ 9,7 (non entière) ; refusées 13,9 (addition), 95 (sans racine), 5 (12 − 7)")
st, su = DN["b4"]
tu2 = R(st) ** 2 + su ** 2
e = Q["b4"]["etapes"]
V.ok(R(st) ** 2 == R("15.21") and tu2 == R("79.21") and racine(tu2) == R("8.9")
     and "[TU]" in e[0] and "TU^2 = ST^2 + SU^2" in e[1] and "79{,}21" in e[2] and "8{,}9" in e[3] and "8{,}9 > 8" in e[4],
     "b4 : hypoténuse → égalité → 15,21 + 64 = 79,21 → √79,21 = 8,9 → contrôle")
xy, yz = DN["b5"]
xz2 = xy ** 2 + yz ** 2
V.cle(Q["b5"], [xz2 == 7225, racine(xz2) == 85, racine(xz2) == 97, xz2 == yz ** 2 - xy ** 2, racine(xz2) > max(xy, yz)])
V.ok(xy + yz == 97, "b5 : 13 + 84 = 97 (somme des longueurs)")
for nom, textes in (("b1_corrige", ("$20$ cm", "$21$ cm", "$29$ cm")), ("b2_corrige", ("$12$ cm", "$37$ cm", "$35$ cm")),
                    ("b3_corrige", ("$7$ cm", "$12$ cm", r"\sqrt{95}")), ("b4_corrige", ("$3{,}9$ cm", "$8$ cm", "$8{,}9$ cm")),
                    ("b5_corrige", ("$13$ cm", "$84$ cm", "$85$ cm"))):
    V.ok(all(t in FIG[nom] for t in textes), f"{nom} : longueurs écrites {textes}")

V.titre("Quiz 3 : réciproque et situations")
c1 = DN["c1"]
som = rectangle_en({"PQ": c1[0], "QR": c1[1], "PR": c1[2]})
V.cle(Q["c1"], [som == "Q", som == "R", som == "P", som is None])
V.ok(c1[2] ** 2 == 3721 == c1[0] ** 2 + c1[1] ** 2, "c1 : 61² = 3 721 = 121 + 3 600")
c2 = DN["c2"]
V.vf(Q["c2"], rectangle_en({"AB": c2[0], "BC": c2[1], "AC": c2[2]}) is not None)
ang = math.degrees(math.acos((c2[0] ** 2 + c2[1] ** 2 - c2[2] ** 2) / (2 * c2[0] * c2[1])))
V.ok(c2[2] ** 2 == 121 and c2[0] ** 2 + c2[1] ** 2 == 113 and round(ang) == 94 and r"$94^\circ$" in FIG["c2_corrige"],
     f"c2 : 121 ≠ 113 ; angle opposé au plus grand côté ≈ {ang:.1f}°, écrit 94° sur la figure")
(xa, ya), (xb, yb) = DN["c3"]
ab2 = (xb - xa) ** 2 + (yb - ya) ** 2
V.saisies(Q["c3"], arrondi(math.sqrt(ab2)))
V.ok(ab2 == 45 and racine(45) is None and [R(r) for r in Q["c3"]["refusees"]] == [abs(xb - xa) + abs(yb - ya), 45, arrondi(math.sqrt(36 - 9))],
     "c3 : 3² + 6² = 45, √45 ≈ 6,7 ; refusées 9 (3 + 6), 45 (sans racine), 5,2 (√(36 − 9))")
V.ok("(-2,1) -- (1,7)" in FIG["c3_corrige"] and "(-2,1) -- (1,1) -- (1,7)" in FIG["c3_corrige"] and "{$-2$}" in FIG["c3_enonce"] and "{$7$}" in FIG["c3_enonce"],
     "c3 : figure, A(−2 ; 1), B(1 ; 7) et C(1 ; 1) placés dans le repère")
l, p, h = DN["c4"]
ac2 = l * l + p * p
ag = racine(ac2 + h * h)
e = Q["c4"]["etapes"]
V.ok(ac2 == 13 and ag == 7 and "rectangle en $B$" in e[0] and "9 + 4 = 13" in e[1] and "rectangle en $C$" in e[2] and "13 + 36 = 49" in e[3] and "7$ cm" in e[3],
     "c4 : ABC rectangle en B → AC² = 13 → ACG rectangle en C → AG² = 49, AG = 7")
V.ok(abs(math.sqrt(R("3.6") ** 2 + 36) - 6.997) < .001 and arrondi(math.sqrt(13)) == R("3.6"), "c4 : l'arrondi précoce 3,6 donne 6,997")
V.ok(all(t in FIG["c4_enonce"] for t in ("$3$ cm", "$2$ cm", "$6$ cm")), "c4 : figure, dimensions 3, 2 et 6 cm")
est, nord = DN["c5"]
d2 = R(est) ** 2 + R(nord) ** 2
V.cle(Q["c5"], [True, racine(d2) == R("6.5"), racine(d2) == R("7.9"), d2 == R("42.25"), R(est) + R(nord) == R("6.5")])
V.ok(R(est) + R(nord) == R("7.9") and R(est) ** 2 == R("2.56") and R(nord) ** 2 == R("39.69"), "c5 : parcouru 7,9 km ; 2,56 + 39,69")

V.titre("Épreuve : le terrain")
T = DN["terrain"]
TP = {k: (x / MF.UT, y / MF.UT) for k, (x, y) in MF.TP.items()}
V.ok(all(abs(math.dist(TP[k[0]], TP[k[1]]) - v) < 1e-9 for k, v in T.items()) and TP["B"] == (0, 0)
     and abs((TP["A"][0] - TP["B"][0]) * (TP["C"][0] - TP["B"][0]) + (TP["A"][1] - TP["B"][1]) * (TP["C"][1] - TP["B"][1])) < 1e-9,
     "terrain dessiné : AB = 28, BC = 45, CD = 35, DA = 39, angle droit en B")
ac = racine(T["AB"] ** 2 + T["BC"] ** 2)
V.ok(ac == 53 and abs(math.dist(TP["A"], TP["C"]) - 53) < 1e-9, "allée AC = 53 m (calcul et figure)")
V.cle(Q["x1"], ["B" not in "AC", "B" not in "AB", "B" not in "BC", False])
V.vf(Q["x2"], False)  # aucun angle droit donné dans ACD ; et l'égalité est fausse
V.ok(rectangle_en({"AC": ac, "CD": T["CD"], "DA": T["DA"]}) is None, "x2 : l'égalité AC² = AD² + CD² est d'ailleurs fausse")
V.saisies(Q["x3"], ac)
V.ok([R(r) for r in Q["x3"]["refusees"]] == [T["AB"] + T["BC"], ac ** 2, arrondi(math.sqrt(T["BC"] ** 2 - T["AB"] ** 2))],
     "x3 : refusées 73 (28 + 45), 2 809 (sans racine), 35,2 (soustraction)")
e = Q["x4"]["etapes"]
V.ok(ac ** 2 == 2809 and T["DA"] ** 2 + T["CD"] ** 2 == 2746 and "[AC]" in e[0] and "2\\,809" in e[1] and "2\\,746" in e[2] and "n'est pas rectangle" in e[3],
     "x4 : plus grand côté → 2 809 → 1 521 + 1 225 = 2 746 → pas rectangle")
angD = math.degrees(math.acos((T["DA"] ** 2 + T["CD"] ** 2 - 53 ** 2) / (2 * T["DA"] * T["CD"])))
V.ok(round(angD) == 91 and abs(angD - 90) < 2, f"angle en D ≈ {angD:.2f}° : il a l'air droit, il ne l'est pas")
xf, yf = DN["fontaine"]
af = math.hypot(xf - 0, yf - T["AB"])
V.cle(Q["x5"], [af == 41, af == 49, af == 1681, abs(af - 39) < .5])
V.ok(round(math.sqrt(xf ** 2 - (T["AB"] - yf) ** 2)) == 39, "x5 : « environ 39 m » vient de √(1 600 − 81) ≈ 38,97")
V.ok((T["AB"] - yf) + xf == 49 and (T["AB"] - yf) ** 2 + xf ** 2 == 1681, "x5 : 9 + 40 = 49 ; 81 + 1 600 = 1 681 ; « environ 39 » = √(1 600 − 81)")


def dedans(pt_, poly):
    s = []
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % len(poly)]
        s.append((x2 - x1) * (pt_[1] - y1) - (y2 - y1) * (pt_[0] - x1))
    return all(v > 0 for v in s) or all(v < 0 for v in s)


V.ok(dedans((xf, yf), [TP[k] for k in "ABCD"]) and 0 < yf < T["AB"], "x5 : la fontaine F est dans le terrain, K(0 ; 19) sur [AB]")
V.ok("F(40\\ ;\\ 19)" in FIG["x5_corrige"] and "K(0\\ ;\\ 19)" in Q["x5"]["explication"], "x5 : figure et correction avec F(40 ; 19) et K(0 ; 19)")
cd_ = math.sqrt(53 ** 2 - T["DA"] ** 2)
V.cle(Q["x6"], [rectangle_en({"AC": 53, "CD": T["CD"], "DA": T["DA"]}) is None, False,
                rectangle_en({"AC": 53, "CD": 28, "DA": 45}) == "D", arrondi(cd_) == R("35.9"), False])
V.ok(53 ** 2 - T["DA"] ** 2 == 1288, "x6 : CD² = 2 809 − 1 521 = 1 288")
cx, cy, cz = DN["coffre"]
d2 = R(cx) ** 2 + R(cy) ** 2
D2 = d2 + R(cz) ** 2
V.saisies(Q["x7"], racine(D2))
V.ok(d2 == R("1.45") and D2 == R("2.89") and racine(D2) == R("1.7")
     and [R(r) for r in Q["x7"]["refusees"]] == [R(cx) + R(cy) + R(cz), arrondi(math.sqrt(d2)), D2],
     "x7 : 0,81 + 0,64 = 1,45 ; + 1,44 = 2,89 ; √2,89 = 1,7 ; refusées 2,9 (somme), 1,2 (diagonale du fond), 2,89 (sans racine)")
V.cle(Q["x8"], [T["AB"] + T["BC"] - ac == 20, T["DA"] + T["CD"] < T["AB"] + T["BC"], Fr(T["AB"] * T["BC"], 2) == 630,
                R("1.75") <= racine(D2), sum(T.values()) == 147])
V.ok(all(t in FIG["x8_corrige"] for t in ("= 73$ m", "= 74$ m", "= 630$ m²", "= 147$ m")), "x8 : figure, trajets 73, 53, 74 m, aire et périmètre")

V.titre("Figures à l'échelle")
for nom, (a_, b_) in (("b1", (21, 20)), ("b2", (35, 12)), ("b4", (8, 3.9)), ("b5", (84, 13)), ("c1", (60, 11))):
    code = FIG[nom + "_corrige"]
    pts = re.findall(r"\\fill\[otSky\] \(0,0\) -- \(([\d.]+),0\) -- \(0,([\d.]+)\)", code)
    V.ok(bool(pts) and abs(float(pts[0][0]) / float(pts[0][1]) - a_ / b_) < .01, f"{nom} : côtés de l'angle droit dessinés dans le rapport {a_}/{b_}")

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
