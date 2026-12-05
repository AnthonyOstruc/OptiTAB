# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Translations, agrandissements et réductions » (4e, notion 288).

Tous les calculs refaits en fractions exactes : déplacements sur quadrillage et dans un repère, parallélogrammes
(vecteurs égaux, quadrilatère croisé), frises (n − 1 décalages), pavage (somme de deux translations), coefficients,
périmètres, échelles avec conversion d'unités, aires multipliées par k² ; chaque choix relu ; figures relues
(longueurs et coefficients dessinés, images des transformations) ; figures d'énoncé et du contexte sans vert ;
données absentes du cours, des exercices et de la fiche.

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

quiz_verif_commun.VERTS += ("noteV", "otGreen", "vectv", "[image]", "[constr]", "[fl]", "boiteV")

V = Verif(__file__)
Q, FIG, MF = V.Q, V.FIG, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_287.txt", "exercices.txt", "fiche_222.txt"))
DN = MF.DONNEES


def D(x):
    return Fr(str(x))


def aire(pts):
    """Aire d'un polygone (formule du lacet)."""
    s = sum(Fr(pts[i][0]) * Fr(pts[(i + 1) % len(pts)][1]) - Fr(pts[(i + 1) % len(pts)][0]) * Fr(pts[i][1]) for i in range(len(pts)))
    return abs(s) / 2


def plus(p, v):
    return (p[0] + v[0], p[1] + v[1])


def moins(p, q):
    return (p[0] - q[0], p[1] - q[1])


def coupe(a, b, c, d):
    """Les segments [ab] et [cd] se coupent-ils en un point intérieur ?"""
    def o(p, q, r):
        return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    return o(a, b, c) * o(a, b, d) < 0 and o(c, d, a) * o(c, d, b) < 0


def fr_dec(x):
    t = f"{float(x):.4f}".rstrip("0").rstrip(".")
    return t.replace(".", "{,}")


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[2:4], P[4:7]], "quiz 1 : I-II ; quiz 2 : III-IV ; quiz 3 : V-VII")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([[q["niveau"][0] for q in b["questions"]] for b in V.QUIZ["quiz"][:3]] == [list("DDEEA"), list("DEEEA"), list("DEEEA")],
     "niveaux : D D E E A, puis D E E E A deux fois")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok([q["partie"] for q in EXO["questions"]] == [P[0], P[1], P[2], P[3], P[4], P[5], P[5], P[6]],
     "épreuve : parties I à VII dans l'ordre du cours (VI deux fois)")
V.ok(EXO["duree"] == 25, "épreuve : 25 minutes")
cours = (DOSSIER / "cours_287.txt").read_text(encoding="utf-8")
V.ok(len(P) == 7 and all(f"## {r}. {p}\n" in cours for r, p in zip(("I", "II", "III", "IV", "V", "VI", "VII"), P)),
     "parties = titres des sept sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), "un schéma dans chaque correction")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
V.ok({q["type"] for q in V.QUESTIONS} == {"qcm", "vf", "saisie", "multi", "associer", "ordre"}, "les six types de questions")
V.ok(all("brevet" not in str(b).lower() for b in V.QUIZ["quiz"]), "le mot « brevet » n'apparaît pas")
V.ok([(q["id"], q["figure"]) for q in V.QUESTIONS if q.get("figure")] == [("a1", "a1"), ("b4", "b4")]
     and EXO.get("contexte_figure") == "x_contexte"
     and not any(quiz_verif_commun.vert(FIG[n]) for n in ("a1", "b4", "x_contexte")),
     "figures d'énoncé (a1, b4, contexte) sans vert")
multis = [tuple(q["bonnes"]) for q in V.QUESTIONS if q["type"] == "multi"]
V.ok(len(multis) == 4 and len(set(multis)) == 4, "les quatre questions à cocher ont des grilles différentes")
V.ok(all(q["explication"].split("::: resultat")[1].strip().startswith("Vraies :") for q in V.QUESTIONS if q["type"] == "multi"),
     "résultat des questions à cocher : « Vraies : … »")
V.ok(not any(re.search(r"(premi|deuxi|troisi|quatri|derni)[eè]re? (réponse|proposition|choix|affirmation)", q["explication"])
             for q in V.QUESTIONS), "aucun corrigé ne cite un choix par son rang")
lettres = set(re.findall(r"\$([A-Z])'?\$|\$([A-Z])\(", "".join(str(q) for q in V.QUESTIONS)))
V.ok(not ({x for p in lettres for x in p if x} & set("ABCDEFGHIJKLMOR")), "aucune lettre du cours ni des exercices (A à M, O, R)")

V.titre("Données")
for mot in ("cantine", "maison", "affiche", "village", "locomotive", "pentagone", "PQSTU", "6{,}5", "4{,}2", "2{,}8",
            "22{,}4", "1{,}4", "17", "10{,}2", r"25\,000", "1{,}75", "3{,}25", "52", "87", "7{,}6", "3{,}8", "15{,}2",
            "37", "7{,}4", "740", "35", "80", r"2\,400", "0{,}24"):
    absent = re.search(r"(?<![A-Za-zÀ-ÿ0-9{,}])" + re.escape(mot) + r"(?![A-Za-zÀ-ÿ0-9])", SOURCES.replace(r"\dfrac", r"\frac")) is None
    V.ok(absent, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

# ====================================================================== épreuve
V.titre("Épreuve : la frise de la cantine")
M = DN["maison"]["pts"]
pas = DN["maison"]["pas"]
V.ok(aire(M) == 6 and M[3] == (1, 4) and M[1][0] - M[0][0] == 2, "maison PQSTU : largeur 2, hauteur 4, aire 6 carreaux")
M2 = [plus(p, pas) for p in M]
V.ok(pas == (5, 0) and M2[0][0] - M[1][0] == 3, "translation : 5 carreaux vers la droite ; de Q à P' : 3 carreaux (le piège)")
V.cle(Q["x1"], [True, False, False, False])
p_, pp, tp, t_ = M[0], M2[0], M2[3], M[3]
V.vf(Q["x2"], moins(pp, p_) == moins(tp, t_) and moins(t_, p_) != (0, 0))
V.ok(coupe(pp, tp, t_, p_) is False and coupe(p_, pp, tp, t_) is False, "x2 : PP'T'T n'est pas croisé (côtés opposés disjoints)")
st, st2 = moins(M[3], M[2]), moins(M2[3], M2[2])
V.cle(Q["x3"], [False, True, st[0] * st2[1] - st[1] * st2[0] == 0, False, aire(M2) == 6])
dec = DN["maison"]["nb"] - 1
V.saisies(Q["x4"], dec * pas[0], tol=0)
V.ok(dec * pas[0] == 35 and 8 * 5 == 40 and DN["x4"]["longueur_frise"] == 37, "x4 : 7 × 5 = 35 ; leurres 40 (8 décalages), 37 (longueur de la frise)")
k = D("7.6") / 2
V.saisies(Q["x5"], k, tol=0)
V.ok(k == D("3.8") and 4 * k == D("15.2") and D("7.6") - 2 == D("5.6") and round(2 / 7.6, 2) == .26,
     "x5 : k = 3,8 ; hauteur 15,2 ; leurres 5,6 (soustraction), 0,26 (inversé)")
ech = Fr(37, 740)
V.ok(ech == Fr(1, 20) and DN["x4"]["longueur_frise"] * 20 == 740, "x6 : la frise de 37 cm, peinte à 7,4 m = 740 cm : échelle 1/20")
V.cle(Q["x6"], [v == ech for v in (Fr(1, 20), Fr(37) / D("7.4"), Fr(740, 37), Fr(37, 7400))])
V.ok(Fr(37) / D("7.4") == 5 and Fr(740, 37) == 20 and Fr(37, 7400) == Fr(1, 200), "x6 : leurres 5 (sans conversion), 20 (inversé), 1/200")
h = (max(y for _, y in M) - min(y for _, y in M)) * 20
V.ok(h == 80 and "740" in Q["x7"]["etapes"][0] and r"\dfrac{1}{20}" in Q["x7"]["etapes"][1]
     and "$20$ cm" in Q["x7"]["etapes"][2] and "80" in Q["x7"]["etapes"][3], "x7 : conversion, échelle, sens, 4 × 20 = 80 cm")
V.saisies(Q["x8"], aire(M) * 20 * 20, tol=0)
V.ok(aire(M) * 400 == 2400 and aire(M) * 20 == 120 and Fr(2400, 10000) == D("0.24"), "x8 : 6 × 400 = 2 400 cm² = 0,24 m² ; leurre 120")

V.titre("Quiz 1 : translation et parallélogramme")
A1 = DN["a1"]
t1 = moins(A1["N'"], A1["N"])
V.ok(t1 == (5, 1) and plus(A1["W"], t1) == A1["X"], "a1 : déplacement (5 ; 1), image de W = X")
V.ok(A1["Y"] == plus(A1["W"], (5, -1)) and A1["Z"] == plus(A1["W"], (5, 0)) and A1["U"] == moins(A1["W"], t1),
     "a1 : leurres Y (vers le bas), Z (sans le vertical), U (sens contraire)")
V.cle(Q["a1"], [True, False, False, False])
q2 = MF.Q2
V.ok(moins(q2["V'"], q2["V"]) == moins(q2["T'"], q2["T"]) and coupe(q2["V'"], q2["T"], q2["T'"], q2["V"]),
     "a2 : VV'T'T parallélogramme (figure), VV'TT' croisé")
V.vf(Q["a2"], False)
t3 = DN["a3"]["t"]
V.ok(plus(DN["a3"]["S"], t3) == (3, 0), "a3 : S(−1 ; 2) + (4 ; −2) = S'(3 ; 0)")
for g, d in zip(Q["a3"]["gauche"], Q["a3"]["droite"]):
    nom, x, y = re.match(r"\$(\w)\((-?\d+) ; (-?\d+)\)\$", g).groups()
    ix, iy = re.match(r"\$\((-?\d+) ; (-?\d+)\)\$", d).groups()
    V.ok((int(x), int(y)) == DN["a3"][nom] and plus((int(x), int(y)), t3) == (int(ix), int(iy)), f"a3 : {nom}({x} ; {y}) a pour image ({ix} ; {iy})")
a4 = DN["a4"]
V.ok(abs(math.dist(a4["N"], a4["N'"]) - 6.5) < 1e-9 and abs(math.dist(a4["N"], a4["W"]) - 4.2) < 1e-9
     and abs(math.dist(a4["N'"], a4["W'"]) - 4.2) < 1e-9, "a4 : figure à l'échelle, NN' = 6,5 et NW = N'W' = 4,2")
V.saisies(Q["a4"], D("4.2"), tol=0)
q5 = DN["a5"]
mil1 = ((q5["V"][0] + q5["X'"][0]) / 2, (q5["V"][1] + q5["X'"][1]) / 2)
mil2 = ((q5["V'"][0] + q5["X"][0]) / 2, (q5["V'"][1] + q5["X"][1]) / 2)
V.ok(moins(q5["X'"], q5["X"]) == moins(q5["V'"], q5["V"]) and mil1 == mil2 == MF.Mi, "a5 : XX' = VV' (vecteurs égaux), diagonales de même milieu")
V.cle(Q["a5"], [True, True, mil1 == mil2, False, False])

V.titre("Quiz 2 : conservation, frises, pavages")
V.cle(Q["b1"], [True, False, False, False])
V.vf(Q["b2"], False)
fan = DN["fanion"]
V.ok(aire(fan["pts"]) == 6 and aire(fan["axiale"]) == aire(fan["centrale"]) == aire(fan["translation"]) == 6,
     "b1, b2, b5 : fanion de 6 carreaux et ses trois images, même aire")
V.ok(all(max(x for x, _ in t) <= 9 and min(x for x, _ in t) >= 0 and max(y for _, y in t) <= 6 and min(y for _, y in t) >= 0
         for t in (fan["pts"], fan["axiale"], fan["centrale"], fan["translation"])), "b1, b2, b5 : images dans leur quadrillage")
V.saisies(Q["b3"], 8 * D("2.8"), tol=0)
V.ok(8 * D("2.8") == D("22.4") and 9 * D("2.8") == D("25.2"), "b3 : 8 × 2,8 = 22,4 cm ; leurre 25,2 (9 décalages)")
som = plus(DN["b4"]["t1"], DN["b4"]["t2"])
V.ok(som == (6, 3), "b4 : (4 ; 0) + (2 ; 3) = (6 ; 3)")
choix = [tuple(int(n) for n in re.findall(r"\$(\d+)\$", c)) for c in Q["b4"]["choix"]]
V.cle(Q["b4"], [len(c) == 2 and c == som for c in choix])
V.cle(Q["b5"], [True, False, True, False, True])

V.titre("Quiz 3 : agrandir, réduire, échelle, aires")
V.cle(Q["c1"], [True, False, False, False])
V.ok(180 * D("1.4") == 252, "c1 : 180 × 1,4 = 252 (impossible)")
V.saisies(Q["c2"], 17 * D("0.6"), tol=0)
V.ok(17 * D("0.6") == D("10.2") and round(17 / .6, 1) == 28.3 and 17 * D("0.36") == D("6.12"), "c2 : 10,2 cm ; leurres 28,3 (division), 6,12 (k²)")
dist = 7 * 25000
V.saisies(Q["c3"], Fr(dist, 100000), tol=0)
V.ok(dist == 175000 and Fr(dist, 100000) == D("1.75"), "c3 : 7 × 25 000 = 175 000 cm = 1,75 km")
V.vf(Q["c4"], D("3.25") * 16 == 52)
V.ok(D("3.25") * 4 == 13, "c4 : leurre 13 (× 4)")
V.cle(Q["c5"], [True, round(2000 / 87) == 23, False, False, False])
V.ok(D("2.1") * 87 == D("182.7") and 87 * 87 == 7569, "c5 : 2,1 × 87 = 182,7 cm (et non m) ; aires ÷ 7 569")

V.titre("Figures")
G5 = DN["x5"]["grande"]
V.ok(abs(G5[1][0] - G5[0][0] - 7.6) < 1e-9 and abs(G5[3][1] - G5[0][1] - 15.2) < 1e-9, "x5 : affiche dessinée 7,6 sur 15,2 (k = 3,8)")
b6 = DN["x6"]["barres"]
V.ok(abs(b6[1] / b6[0] - 20) < 1e-9, "x6 : barres du dessin et du mur dans le rapport 20")
t1c, t1g = DN["c1"]["depart"], DN["c1"]["agrandi"]
V.ok(all(abs(math.dist(t1g[i], t1g[(i + 1) % 3]) / math.dist(t1c[i], t1c[(i + 1) % 3]) - 1.4) < 1e-9 for i in range(3)), "c1 : côtés × 1,4")
pg, pp_ = DN["c2"]["grand"], DN["c2"]["petit"]
V.ok(all(abs(math.dist(pg[i], pg[(i + 1) % 5]) - 3.4) < 1e-9 and abs(math.dist(pp_[i], pp_[(i + 1) % 5]) - 2.04) < 1e-9 for i in range(5)),
     "c2 : pentagones de côtés 3,4 (17 cm) et 2,04 (10,2 cm)")
t4c, t4g = DN["c4"]["depart"], DN["c4"]["agrandi"]
V.ok(all(abs(math.dist(t4g[i], t4g[(i + 1) % 3]) / math.dist(t4c[i], t4c[(i + 1) % 3]) - 4) < 1e-9 for i in range(3)), "c4 : côtés × 4")
for n, t in (("x1_corrige", r"$5$ carreaux"), ("x3_corrige", r"$4 + 2 = 6$"), ("x4_corrige", r"$7 \times 5 = 35$"),
             ("x5_corrige", r"3{,}8"), ("x6_corrige", r"\dfrac{1}{20}"), ("x7_corrige", r"$4 \times 20 = 80$ cm"),
             ("x8_corrige", r"2\,400"), ("a4_corrige", r"$4{,}2$ cm"), ("b3_corrige", r"22{,}4"),
             ("b4_corrige", r"$4 + 2 = 6$"), ("c2_corrige", r"$10{,}2$ cm"), ("c3_corrige", r"$1{,}75$ km"),
             ("c4_corrige", r"52"), ("c5_corrige", r"\approx 23")):
    V.ok(t in FIG[n], f"{n} : « {t} » dessiné")

V.fin()
