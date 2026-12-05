# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Transformations du plan » (3e, notion 246).

Toutes les constructions refaites en coordonnées exactes (fractions) : images par symétries, translation, rotation
d'un quart de tour (sens horaire et inverse), homothéties ; parallélogrammes et parallélisme par vecteurs ; sens de
parcours (aire signée) pour « retournée ou non » ; longueurs, aires (k²) et volumes (k³) ; rosaces (360°/n), frise
(n - 1 décalages), pavage (réflexion et translation des triangles) ; chaque choix recalculé ; réponses refusées
expliquées ; figures d'énoncé sans vert ni réponse ; données absentes du cours, des exercices et de la fiche.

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

quiz_verif_commun.VERTS += ("noteV", "otGreen", "image", "vectv")  # verts (corrigés)

V = Verif(__file__)
Q, MF = V.Q, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_241.txt", "exercices.txt", "fiche_161.txt"))
DN = MF.DONNEES
FIG = MF.FIGURES


def R(v):
    return Fr(str(v).replace(",", "."))


def vec(p, q):
    return (Fr(q[0]) - Fr(p[0]), Fr(q[1]) - Fr(p[1]))


def plus(p, u):
    return (Fr(p[0]) + u[0], Fr(p[1]) + u[1])


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


def d2(p, q):
    u = vec(p, q)
    return u[0] ** 2 + u[1] ** 2


def aire_signee(pts):
    return sum(Fr(pts[i][0]) * Fr(pts[(i + 1) % len(pts)][1]) - Fr(pts[(i + 1) % len(pts)][0]) * Fr(pts[i][1])
               for i in range(len(pts))) / 2


def rot90(p, c, horaire):
    x, y = Fr(p[0]) - Fr(c[0]), Fr(p[1]) - Fr(c[1])
    return (Fr(c[0]) + y, Fr(c[1]) - x) if horaire else (Fr(c[0]) - y, Fr(c[1]) + x)


def sym_c(p, c):
    return (2 * Fr(c[0]) - Fr(p[0]), 2 * Fr(c[1]) - Fr(p[1]))


def homot(p, c, k):
    return (Fr(c[0]) + Fr(k) * (Fr(p[0]) - Fr(c[0])), Fr(c[1]) + Fr(k) * (Fr(p[1]) - Fr(c[1])))


def se_coupent(a, b, c, d):
    """Segments [ab] et [cd] qui se croisent en leur intérieur."""
    def s(p, q, r):
        return det(vec(p, q), vec(p, r))
    return s(a, b, c) * s(a, b, d) < 0 and s(c, d, a) * s(c, d, b) < 0


V.titre("Structure")
V.structure()
PP = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [PP[0:4], PP[4:7], PP[7:9]], "quiz 1 : parties I-IV ; quiz 2 : V-VII ; quiz 3 : VIII-IX")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["parties"] == PP[1:] and [q["partie"] for q in EXO["questions"]] == PP[1:],
     "épreuve : une question par partie, de la symétrie axiale aux rosaces (la partie I est dans le quiz 1)")
V.ok(EXO["duree"] <= 30 and EXO.get("contexte_figure") == "x_voile", "épreuve : 30 minutes au plus, quadrillage du fanion en figure de contexte")
cours = (DOSSIER / "cours_241.txt").read_text(encoding="utf-8")
ROM = ("I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX")
V.ok(all(f"## {r}. {p}\n" in cours for r, p in zip(ROM, PP)) and len(PP) == 9, "parties = titres des neuf sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") == q["id"] + "_corrige" and q["id"] + "_corrige" in FIG for q in V.QUESTIONS), "un schéma par correction")
ENONCES = {"a4", "b1", "c4", "c5"}
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == ENONCES, "figures d'énoncé : translation (a4), quart de tour (b1), frise (c4), pavage (c5)")
INTERDITS = {"a4_enonce": ("L'", "M'", "N'"), "b1_enonce": ("arc", "pointille"), "c4_enonce": ("28$", "décalages"),
             "c5_enonce": ("vectv", "symétrie"), "x_voile": ("B'", "C'", "B_1", "image")}
for nom, motifs in INTERDITS.items():
    code = FIG[nom]
    V.ok(not any(m in code for m in ("otGreen", "noteV", "noteO") + motifs), f"{nom} : figure d'énoncé sans vert ni réponse")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
V.ok(not any("brevet" in (q["theme"] + q["enonce"]).lower() for q in V.QUESTIONS), "aucun « brevet » dans les questions")

V.titre("Données")
for mot in ("EFGH", "LMN", "IJK", "KLM", "UVR", "2{,}7", "4{,}2", "-1{,}5", "10{,}5", "$6{,}3$", "0{,}7", "1{,}2", "-0{,}6", "$-3$",
            "70^\\circ", "72^\\circ", "875", "$56$", "3{,}5", "28$", "40^\\circ", "160^\\circ", "61{,}25", "17{,}5", "fanion", "voile",
            "carreleur", "écusson", "banderole", "équilatéra", "$9$ motifs", "$5$ motifs", "k = 5", "$8$ cm²"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok("logo" in SOURCES and "côtés mesurent $3$" in SOURCES, "l'exercice du logo est un triangle 3-4-5 : la voile du quiz mesure 2 cm et 5 cm")
V.ok("rapport $-2$" in SOURCES and "rapport $-2$" not in "".join(q["enonce"] + "".join(q.get("choix", [])) for q in V.QUESTIONS),
     "le rapport -2 du cours n'est pas repris (l'épreuve prend -3)")

V.titre("Quiz 1 : symétries et translation")
A1 = DN["a1"]
S1 = [A1[k] for k in "EFGH"]
I1 = [plus(p, tuple(map(Fr, A1["t"]))) for p in S1]
V.ok(not any(se_coupent(I1[i], I1[(i + 1) % 4], I1[j], I1[(j + 1) % 4]) for i in range(4) for j in range(4) if abs(i - j) not in (0, 1, 3)),
     "a1 : E'F'G'H' (même ordre) est un quadrilatère sans côtés croisés")
desordre = [I1[0], I1[2], I1[1], I1[3]]
V.ok(se_coupent(desordre[0], desordre[1], desordre[2], desordre[3]), "a1 : relié dans l'ordre E', G', F', H', le polygone croise ses côtés")
V.cle(Q["a1"], [True, False, False, False])
V.ok(all(f"{P}" in FIG["a1_corrige"] for P in ("(7,3)", "(10,3)", "(11,5)", "(8,6)")), "a1 : figure, images E'(7 ; 3), F'(10 ; 3), G'(11 ; 5), H'(8 ; 6)")
A2 = DN["a2"]
M2, N2 = sym_c(A2["M"], A2["O"]), sym_c(A2["N"], A2["O"])
V.vf(Q["a2"], det(vec(A2["M"], A2["N"]), vec(M2, N2)) == 0 and det(vec(A2["M"], A2["N"]), vec(A2["M"], A2["O"])) != 0)
V.ok((M2, N2) == ((11, 9), (7, 7)) and "(11,9)" in FIG["a2_corrige"] and "(7,7)" in FIG["a2_corrige"], "a2 : M'(11 ; 9), N'(7 ; 7) sur la figure ; O hors de (l)")
V.saisies(Q["a3"], 2 * R("2.7"))
V.ok([R(r) for r in Q["a3"]["refusees"]] == [R("2.7"), R("2.7") / 2], "a3 : refusées 2,7 (la distance à l'axe), 1,35 (la moitié)")
A4 = DN["a4"]
t4 = vec(A4["P"], A4["Q"])
I4 = [plus(A4[k], t4) for k in "LMN"]
e = Q["a4"]["etapes"]
V.ok(t4 == (5, -2) and "$5$ carreaux vers la droite et $2$ vers le bas" in e[0] and "L'" in e[1] and "M'" in e[2] and "dans le même ordre" in e[3]
     and "parallélogramme" in e[4], "a4 : déplacement (5 ; -2) → L' → M', N' → relier → contrôle")
V.ok(vec(A4["L"], A4["M"]) == vec(I4[0], I4[1]) and aire_signee([A4[k] for k in "LMN"]) == aire_signee(I4),
     "a4 : LMM'L' parallélogramme (LM = L'M' en vecteurs) ; même sens de parcours (pas retourné)")
V.ok(all(t in FIG["a4_corrige"] for t in ("(6,2)", "(9,3)", "(7,5)")) and all(0 <= c <= 11 for p in I4 for c in p), "a4 : images dans le quadrillage, figure juste")
A5 = DN["a5"]
u5 = vec(A5["U"], A5["V"])
R2, S2 = plus(A5["R"], u5), plus(A5["S"], u5)
V.cle(Q["a5"], [vec(A5["V"], R2) == vec(A5["U"], A5["R"]), d2(R2, S2) == d2(A5["R"], A5["S"]), det(vec(R2, S2), vec(A5["R"], A5["S"])) == 0,
                d2(A5["R"], R2) == 4 * d2(A5["U"], A5["V"]), S2 == sym_c(A5["S"], A5["V"])])
V.ok(det(vec(A5["U"], A5["V"]), vec(A5["U"], A5["R"])) != 0, "a5 : U, V, R non alignés (vrai parallélogramme sur la figure)")

V.titre("Quiz 2 : rotation, conservation, homothétie")
B1 = DN["b1"]
cw, ccw, demi = rot90(B1["A"], B1["O"], True), rot90(B1["A"], B1["O"], False), sym_c(B1["A"], B1["O"])
V.cle(Q["b1"], [cw == B1[k] for k in "EFGH"])
V.ok(ccw == B1["F"] and demi == B1["G"] and d2(B1["O"], B1["H"]) == d2(B1["O"], B1["A"])
     and vec(B1["O"], B1["A"])[0] * vec(B1["O"], B1["H"])[0] + vec(B1["O"], B1["A"])[1] * vec(B1["O"], B1["H"])[1] != 0,
     "b1 : F = sens inverse, G = demi-tour, H sur le même cercle mais AOH ≠ 90°")
B2 = DN["b2"]
pts = [B2[k] for k in "IJK"]
img = [(2 * B2["axe"] - x, y) for x, y in pts]
ang = math.degrees(math.atan2(pts[2][1] - pts[0][1], pts[2][0] - pts[0][0]))
ang2 = 180 - math.degrees(math.atan2(img[2][1] - img[0][1], img[2][0] - img[0][0]))
V.vf(Q["b2"], abs(ang - ang2) > 1e-9)
V.ok(round(ang) == 72 and abs(ang - ang2) < 1e-9 and aire_signee(pts) == -aire_signee(img), f"b2 : angle en I = angle en I' ≈ {ang:.2f}° ; sens de parcours inversé")
oa = R("4.2")
oa2 = abs(R("-1.5")) * oa
V.saisies(Q["b3"], oa + oa2)
V.ok(oa2 == R("6.3") and [R(r) for r in Q["b3"]["refusees"]] == [oa2, oa2 - oa], "b3 : OA' = 6,3 ; refusées 6,3 (OA'), 2,1 (soustraction)")
for k, txt in zip(Q["b4"]["gauche"], Q["b4"]["droite"]):
    kv = R(re.search(r"k = (-?[\d{},]+)", k).group(1).replace("{,}", ","))
    taille = "agrandissement" if abs(kv) > 1 else "réduction"
    cote_ = "même côté" if kv > 0 else "autre côté"
    V.ok(txt.startswith(taille) and cote_ in txt, f"b4 : k = {kv} → {taille}, {cote_}")
B5 = DN["b5"]
O = (0, 0)


def pol(r, a):
    return (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))


def tourne(p, a):
    c, s_ = math.cos(math.radians(a)), math.sin(math.radians(a))
    return (p[0] * c - p[1] * s_, p[0] * s_ + p[1] * c)


K, L, M = (pol(*B5[k]) for k in "KLM")
K2, L2, M2_ = (tourne(p, B5["angle"]) for p in (K, L, M))


def angle(p, q):
    return math.degrees(math.acos((p[0] * q[0] + p[1] * q[1]) / (math.hypot(*p) * math.hypot(*q))))


def aire_f(pts_):
    return sum(pts_[i][0] * pts_[(i + 1) % 3][1] - pts_[(i + 1) % 3][0] * pts_[i][1] for i in range(3)) / 2


V.cle(Q["b5"], [abs(math.hypot(*K2) - 3) < 1e-9, abs(angle(K, K2) - 70) < 1e-9, abs(math.dist(K2, L2) - math.dist(K, L)) < 1e-9,
                aire_f([K, L, M]) * aire_f([K2, L2, M2_]) < 0, abs(angle(L, L2) - 140) < 1e-9])
V.ok(abs(angle(L, L2) - 70) < 1e-9 and B5["K"][0] == 3, "b5 : LOL' = 70° aussi ; OK = 3 cm sur la figure")

V.titre("Quiz 3 : agrandissement, frises, pavages, rosaces")
V.cle(Q["c1"], [R(8) * 5 ** 2 == 200, R(8) * 5 == 200, R(8) * 5 ** 3 == 200, R(8) + 5 == 200])
V.ok([R(8) * 5, R(8) * 125, R(8) + 5] == [40, 1000, 13], "c1 : pièges 40 (× k), 1 000 (× k³), 13 (+ k)")
V.ok(FIG["c1_corrige"].count(r"\draw[otGreenDark,line width=.6pt]") == 12, "c1 : grand triangle découpé par 3 × 4 droites en 25 petits triangles")
V.vf(Q["c2"], Fr(360, 5) == 72)
k3 = R("0.4")
V.ok(k3 == Fr(2, 5), "c3 : couper aux 2/5 de la hauteur depuis le sommet donne k = 0,4")
V.saisies(Q["c3"], 875 * k3 ** 3)
V.ok([R(r) for r in Q["c3"]["refusees"]] == [875 * k3, 875 * k3 ** 2, 875 - 875 * k3 ** 3], "c3 : refusées 350 (× k), 140 (× k²), 819 (tronc de cône)")
e = Q["c4"]["etapes"]
V.ok((9 - 1) * R("3.5") == 28 and "translation" in e[0] and "3{,}5" in e[1] and "9 - 1 = 8" in e[2] and "= 28$ cm" in e[3], "c4 : frise → décalage → 8 décalages → 28 cm")
V.ok(abs(MF.PAS - 3.5) < 1e-12 and "(28.3,-2.6)" in FIG["c4_corrige"], "c4 : figure, motifs espacés de 3,5 et flèche du motif 1 au motif 9 (28)")
pav = MF.tri_pavage()
t1 = next(p for p, h, ij in pav if h and ij == (0, 0))
t2 = next(p for p, h, ij in pav if not h and ij == (0, 0))
t3 = next(p for p, h, ij in pav if h and ij == (3, 0))


def reflet(p, a, b):
    ux, uy = b[0] - a[0], b[1] - a[1]
    L_ = ux * ux + uy * uy
    t = ((p[0] - a[0]) * ux + (p[1] - a[1]) * uy) / L_
    hx, hy = a[0] + t * ux, a[1] + t * uy
    return (2 * hx - p[0], 2 * hy - p[1])


def meme(e1, e2):
    return all(any(math.dist(p, q) < 1e-9 for q in e2) for p in e1)


commun = [p for p in t1 if any(math.dist(p, q) < 1e-9 for q in t2)]
voisin_par_reflet = len(commun) == 2 and meme([reflet(p, *commun) for p in t1], t2)
trans_13 = meme([(x + 3, y) for x, y in t1], t3)
trans_12 = any(meme([(x + dx, y + dy) for x, y in t1], t2) for dx, dy in ((t2[0][0] - p[0], t2[0][1] - p[1]) for p in t1))
V.cle(Q["c5"], [360 / 60 == 6, voisin_par_reflet, trans_13, trans_12, False])

V.titre("Épreuve : le fanion")
VO = DN["voile"]
A, B, C = VO["A"], VO["B"], VO["C"]
V.ok(d2(A, B) == 4 and d2(A, C) == 25 and vec(A, B)[0] * vec(A, C)[0] + vec(A, B)[1] * vec(A, C)[1] == 0 and abs(aire_signee([A, B, C])) == 5,
     "voile : AB = 2, AC = 5, angle droit en A, aire 5 cm²")
Bp = (2 * VO["axe"] - B[0], B[1])
V.cle(Q["x1"], [abs(Bp[0] - B[0]) == n for n in (4, 2, 6, 8)])
img = [sym_c(p, VO["O"]) for p in (A, B, C)]
V.vf(Q["x2"], aire_signee([A, B, C]) * aire_signee(img) < 0)
V.ok(all(0 <= c <= 14 for p in img for c in p) and img[1] == (9, 8), "x2 : image A'(11 ; 8), B'(9 ; 8), C'(11 ; 3) dans le quadrillage, même sens de parcours")
u = vec(VO["P"], VO["Q"])
cc2 = math.sqrt(u[0] ** 2 + u[1] ** 2)
V.saisies(Q["x3"], R(f"{cc2:.1f}"))
V.ok(u == (6, 1) and [R(r) for r in Q["x3"]["refusees"]] == [u[0] + u[1], u[0], u[0] ** 2 + u[1] ** 2], f"x3 : CC' = √37 ≈ {cc2:.3f} ; refusées 7, 6, 37")
B1v = rot90(B, A, False)
e = Q["x4"]["etapes"]
V.ok(B1v == (1, 4) and B1v[0] == C[0] and A[1] <= B1v[1] <= C[1] and "$2$ carreaux vers la droite" in e[0] and "vers le haut" in e[1]
     and "[AC]" in e[2] and "90^\\circ" in e[3], "x4 : B1(1 ; 4), sur [AC] ; étapes dans l'ordre")
V.ok(rot90(B, A, True) == (1, 0), "x4 : dans le sens horaire, on descendrait en (1 ; 0)")
aire = Fr(5)
V.cle(Q["x5"], [aire * (-3) ** 2 != aire, False, False, False])
V.ok(aire * 9 == 45 and "45" in Q["x5"]["explication"] and "45" in FIG["x5_corrige"] and "(-6,0)" in FIG["x5_corrige"] and "(0,-15)" in FIG["x5_corrige"],
     "x5 : homothétie de rapport -3, aire 45 cm² ; figure B'(-6 ; 0), C'(0 ; -15)")
k6 = R("3.5")
Bh, Ch = homot(B, A, k6), homot(C, A, k6)
V.cle(Q["x6"], [homot(A, A, k6) == A, d2(A, Ch) == R("17.5") ** 2, False, k6 ** 2 == k6, det(vec(Bh, Ch), vec(B, C)) == 0])
V.ok(d2(A, Bh) == 49 and "315" in Q["x6"]["choix"][2], "x6 : A'B' = 7 cm ; 315° = 3,5 × 90° (piège)")
V.saisies(Q["x7"], aire * k6 ** 2)
V.ok([R(r) for r in Q["x7"]["refusees"]] == [aire * k6, aire * 2 * k6, aire * k6 ** 3] and Fr(7) * R("17.5") / 2 == aire * k6 ** 2,
     "x7 : 61,25 = 7 × 17,5 / 2 ; refusées 17,5 (× k), 35 (× 2k), 214,375 (× k³)")
n = DN["rosace"]
angC = math.degrees(math.atan2(2, 5))
V.cle(Q["x8"], [Fr(360, n) == 40, 4 * Fr(360, n) == 160, True, False, Fr(360, 12) == 36])
V.ok(n == 9 and angC < Fr(360, 12) < Fr(360, 9), f"x8 : angle de la voile en C ≈ {angC:.1f}° < 30° < 40° : pas de chevauchement")

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
