# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Cosinus dans le triangle rectangle » (4e, notion 287).

Tous les calculs refaits à la calculatrice (cosinus et Arccos en degrés, théorème de Pythagore), arrondis comme
dans les énoncés ; chaque choix relu ; leurres des saisies expliqués (division au lieu de multiplication, mode
radians, autre angle, côté opposé, troncature) ; triangles dessinés relus (angle droit, angle marqué, longueurs
à l'échelle) ; figures d'énoncé et du contexte sans vert ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("noteV", "otGreen", "geoReponse", r"\rl ")  # notes, traits et noms verts des corrigés

V = Verif(__file__)
Q, FIG, MF = V.Q, V.FIG, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_286.txt", "exercices.txt", "fiche_221.txt"))
DN = MF.DONNEES


def cosd(a):
    return math.cos(math.radians(a))


def acosd(x):
    return math.degrees(math.acos(x))


def angle(S, p, q):
    """Mesure en degrés de l'angle de sommet S entre S→p et S→q."""
    a = math.atan2(p[1] - S[1], p[0] - S[0]) - math.atan2(q[1] - S[1], q[0] - S[0])
    a = abs(math.degrees(a)) % 360
    return min(a, 360 - a)


def rect(p, R, q):
    return abs((p[0] - R[0]) * (q[0] - R[0]) + (p[1] - R[1]) * (q[1] - R[1])) < 1e-9


def num(t):
    """Premier nombre décimal d'un choix (« environ $3{,}11$ km » → 3.11)."""
    return float(re.search(r"\d+(?:\{,\}\d+)?", t).group().replace("{,}", "."))


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[2:4], P[4:6]], "quiz 1 : I-II ; quiz 2 : III-IV ; quiz 3 : V-VI")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([[q["niveau"][0] for q in b["questions"]] for b in V.QUIZ["quiz"][:3]] == [list("DDEEA"), list("DEEEA"), list("DEEEA")],
     "niveaux : D D E E A, puis D E E E A deux fois")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok([q["partie"] for q in EXO["questions"]] == [P[0], P[1], P[2], P[3], P[3], P[4], P[5], P[5]],
     "épreuve : parties I, II, III, IV, IV, V, VI, VI (ordre du cours)")
V.ok(EXO["duree"] == 25, "épreuve : 25 minutes")
cours = (DOSSIER / "cours_286.txt").read_text(encoding="utf-8")
V.ok(len(P) == 6 and all(f"## {r}. {p}\n" in cours for r, p in zip(("I", "II", "III", "IV", "V", "VI"), P)),
     "parties = titres des six sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), "un schéma dans chaque correction")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
V.ok({q["type"] for q in V.QUESTIONS} == {"qcm", "vf", "saisie", "multi", "associer", "ordre"}, "les six types de questions")
V.ok(all("brevet" not in str(b).lower() for b in V.QUIZ["quiz"]), "le mot « brevet » n'apparaît pas")
V.ok([(q["id"], q["figure"]) for q in V.QUESTIONS if q.get("figure")] == [("a1", "a1")]
     and EXO.get("contexte_figure") == "x_contexte"
     and not any(quiz_verif_commun.vert(FIG[n]) for n in ("a1", "x_contexte")),
     "figures d'énoncé (a1, contexte) sans vert")
multis = [tuple(q["bonnes"]) for q in V.QUESTIONS if q["type"] == "multi"]
V.ok(len(multis) == 4 and len(set(multis)) == 4, "les quatre questions à cocher ont des grilles différentes")
V.ok(all(q["explication"].split("::: resultat")[1].strip().startswith("Vraies :") for q in V.QUESTIONS if q["type"] == "multi"),
     "résultat des questions à cocher : « Vraies : … »")
V.ok(not any(re.search(r"(premi|deuxi|troisi|quatri|derni)[eè]re? (réponse|proposition|choix|affirmation)", q["explication"])
             for q in V.QUESTIONS), "aucun corrigé ne cite un choix par son rang")

V.titre("Données")
for mot in ("hauban", "antenne", "escalator", "avion", "ski", "KLM", "XYZ", "GHK", "PQR", "EFG", "STU", "LMN", "BCD",
            r"72^\circ", r"38^\circ", r"48^\circ", r"36^\circ", r"34^\circ", r"15^\circ", r"20^\circ", r"54^\circ",
            r"50^\circ", r"42^\circ", "0{,}35", "0{,}309", "9{,}5", "10{,}5", "8{,}1", "5{,}9", "12{,}4", "3{,}11",
            "752", "274", "19{,}3", "20{,}4", "0{,}743", r"\frac{6}{11}", r"\frac{3}{11}", r"\frac{2{,}8}{8}"):
    absent = re.search(r"(?<![A-Za-zÀ-ÿ0-9{,}])" + re.escape(mot) + r"(?![A-Za-zÀ-ÿ0-9])", SOURCES.replace(r"\dfrac", r"\frac")) is None
    V.ok(absent, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

# ====================================================================== épreuve
V.titre("Épreuve : l'antenne et ses haubans")
A = DN["antenne"]
U = A["U"]
V.ok(all(p[0] == 0 for p in (A["H"], A["M"], A["N"], A["P"])) and all(p[1] == 0 for p in (A["A"], A["B"], A["C"])),
     "contexte : mât vertical (x = 0), ancrages au sol (y = 0)")
V.ok(abs(math.dist(A["M"], A["A"]) / U - 30) < 1e-9 and abs(angle(A["A"], A["H"], A["M"]) - 50) < 1e-9,
     "contexte à l'échelle : MA = 30 m, angle MAH = 50°")
V.ok(abs(math.dist(A["H"], A["B"]) / U - 12) < 1e-9 and abs(angle(A["B"], A["H"], A["N"]) - 54) < 1e-9,
     "contexte à l'échelle : HB = 12 m, angle NBH = 54°")
V.ok(abs(math.dist(A["H"], A["C"]) / U - 3) < 1e-9 and abs(math.dist(A["P"], A["C"]) / U - 11) < 1e-9,
     "contexte à l'échelle : HC = 3 m, PC = 11 m")
V.ok(A["P"][1] < A["N"][1] < A["M"][1], "contexte : N et P plus bas que le sommet M")
V.ok("30 m" in FIG["x_contexte"] and r"$50^\circ$" in FIG["x_contexte"] and "12" not in FIG["x_contexte"].split("\\node")[-1],
     "contexte : seules les données du texte (30 m, 50°) sont écrites")
V.cle(Q["x1"], [True, False, False, False])
V.vf(Q["x2"], True)
rad = 30 * math.cos(50)
V.ok(math.floor(rad * 100) == 2894 and "28{,}94" in Q["x3"]["enonce"] and round(math.cos(50), 3) == .965 and round(cosd(50), 3) == .643,
     "x3 : 30 × cos(50 rad) = 28,94… ; cos 50° ≈ 0,643, cos(50 rad) ≈ 0,965")
V.cle(Q["x3"], [True, False, False, False])
ah = 30 * cosd(50)
V.saisies(Q["x4"], round(ah, 1), tol=0)
V.ok(round(30 / cosd(50), 1) == 46.7 and round(rad, 1) == 28.9 and round(math.sqrt(900 - ah ** 2)) == 23,
     "x4 : leurres 46,7 (division), 28,9 (radians), 23 (le mât), 19,2 et 19 (troncature, arrondi à l'unité)")
nb = 12 / cosd(54)
V.saisies(Q["x5"], round(nb, 1), tol=0)
V.ok(round(12 * cosd(54), 1) == 7.1 and round(12 / cosd(36), 1) == 14.8 and round(12 * math.tan(math.radians(54)), 1) == 16.5
     and round(nb, 2) == 20.42, "x5 : NB = 20,41… ; leurres 7,1 (multiplication), 14,8 (angle 36°), 16,5 (hauteur NH), 20,5")
pch = acosd(3 / 11)
V.saisies(Q["x6"], round(pch), tol=0)
V.ok(round(90 - pch) == 16 and round(3 / 11, 2) == .27 and round(math.acos(3 / 11), 1) == 1.3 and f"{pch:.2f}" == "74.17",
     "x6 : PCH = 74,17… ; leurres 16 (angle avec le mât), 0,27 (le cosinus), 1,3 (radians)")
V.cle(Q["x7"], [90 - 50 == 40, cosd(40) > cosd(50), round(30 * cosd(60), 6) == 25, False, abs(60 * cosd(50) - 2 * ah) < 1e-12])
V.ok(round(30 * cosd(60), 6) == 15, "x7 : à 60°, ancrage à 15 m")
mh2 = 900 - ah ** 2
V.ok(math.floor(ah * 1000) == 19283 and round(mh2, 1) == 528.1 and round(math.sqrt(mh2), 1) == 23.0
     and abs(DN["x8"]["MH"] - math.sqrt(mh2)) < 1e-9, "x8 : AH = 19,283… ; MH² ≈ 528,1 ; MH ≈ 23,0 m")
V.ok(Q["x8"]["etapes"][0].startswith("Le mât est vertical") and "19{,}283" in Q["x8"]["etapes"][1]
     and "Pythagore" in Q["x8"]["etapes"][2] and "23{,}0" in Q["x8"]["etapes"][3], "x8 : angle droit, cosinus, Pythagore, arrondi final")

V.titre("Quiz 1 : vocabulaire et cosinus")
K1, L1, M1 = MF.K1, MF.L1, MF.M1
V.ok(rect(K1, L1, M1), "a1 : triangle KLM rectangle en L (dessin)")
V.cle(Q["a1"], [True, False, False, False])
V.vf(Q["a2"], False)
X3, Y3, Z3 = MF.X3, MF.Y3, MF.Z3
V.ok(rect(X3, Y3, Z3), "a3 : triangle XYZ rectangle en Y (dessin)")
V.ok(Q["a3"]["droite"] == ["$[XZ]$", "$[XY]$", "$[YZ]$", r"$\dfrac{XY}{XZ}$"], "a3 : hypoténuse, adjacents aux deux angles, cosinus")
V.saisies(Q["a4"], 0.35, tol=0)
V.ok(2.8 / 8 == .35 and round(8 / 2.8, 2) == 2.86 and round(8 / 2.8, 3) == 2.857, "a4 : 2,8 / 8 = 0,35 ; leurres 2,86 et 2,857 (inversé)")
V.cle(Q["a5"], [cosd(70) > cosd(20), True, False, False, True])
V.ok(round(cosd(10), 2) == .98 and round(cosd(80), 2) == .17, "a5 : cos 10° ≈ 0,98 ; cos 80° ≈ 0,17")
p1, p2 = DN["a5"]["petit"], DN["a5"]["grand"]
V.ok(abs(math.dist(p1[0], p1[1]) / math.dist(p1[0], p1[2]) - .8) < 1e-12 and abs(math.dist(p2[0], p2[1]) / math.dist(p2[0], p2[2]) - .8) < 1e-12
     and abs(math.dist(p1[0], p1[2]) / MF.U5a - 2.5) < 1e-9 and abs(math.dist(p2[0], p2[2]) / MF.U5a - 5) < 1e-9,
     "a5 : triangles dessinés 2 / 2,5 et 4 / 5, même cosinus 0,8")

V.titre("Quiz 2 : calculatrice et longueur")
V.cle(Q["b1"], [True, False, False, False])
V.ok(round(cosd(42), 3) == .743 and "0{,}743" in FIG["b1_corrige"], "b1 : cos 42° ≈ 0,743 (schéma)")
V.vf(Q["b2"], round(cosd(72), 3) == .309)
V.ok(f"{cosd(72):.6f}" == "0.309017" and round(math.cos(72), 3) == -.967, "b2 : cos 72° = 0,309 016… ; cos(72 rad) ≈ −0,967")
pq = 12 * cosd(38)
V.saisies(Q["b3"], round(pq, 1), tol=0)
V.ok(round(12 / cosd(38), 1) == 15.2 and round(12 * math.sin(math.radians(38)), 1) == 7.4 and math.floor(pq * 10) / 10 == 9.4,
     "b3 : PQ = 9,45… ; leurres 15,2 (division), 7,4 (côté opposé), 9,4 (troncature)")
eg = 7 / cosd(48)
V.cle(Q["b4"], [num(ch) == round(eg, 1) for ch in Q["b4"]["choix"]])
V.ok(round(7 * cosd(48), 1) == 4.7 and round(eg, 2) == 10.46, "b4 : EG = 10,46… ; leurre 4,7 (multiplication)")
st = 10 * cosd(36)
V.cle(Q["b5"], [round(st, 1) == 8.1, abs(10 / cosd(36) - st) < 1e-9, round(10 * .8, 1) == round(st, 1), True, st > 10])
V.ok(round(st, 2) == 8.09 and round(st ** 2, 2) == 65.45 and round(100 - st ** 2, 2) == 34.55 and round(math.sqrt(100 - st ** 2), 1) == 5.9,
     "b5 : ST = 8,09… ; TU² ≈ 34,55 ; TU ≈ 5,9 cm")

V.titre("Quiz 3 : angle et problèmes concrets")
mln = acosd(6 / 11)
V.ok(round(mln) == 57 and 6 / 11 < 1 < 11 / 6 and round(6 / 11 * 90) != 57, "c1 : Arccos(6/11) ≈ 57° ; 11/6 > 1 impossible ; 6/11 × 90 ≈ 49")
V.cle(Q["c1"], [True, False, False, False])
cbd = acosd(4.8 / 6)
V.saisies(Q["c2"], round(cbd), tol=0)
V.ok(abs(4.8 / 6 - .8) < 1e-12 and f"{cbd:.2f}" == "36.87" and round(90 - cbd) == 53, "c2 : cos = 0,8 ; 36,87° ; leurres 53 (autre angle), 36 (troncature)")
h = 15 * cosd(34)
V.vf(Q["c3"], round(h, 1) == 8.4)
V.ok(round(h, 1) == 12.4 and f"{h:.2f}" == "12.44" and round(225 - h ** 2, 1) == 70.4 and round(math.sqrt(225 - h ** 2), 1) == 8.4,
     "c3 : horizontale 12,43… m ; hauteur √70,4 ≈ 8,4 m (le piège)")
d = 3 / cosd(15)
V.cle(Q["c4"], [i == 0 and round(d, 2) == num(ch) for i, ch in enumerate(Q["c4"]["choix"])])
V.ok(round(3 * cosd(15), 2) == 2.90 and round(3 / math.sin(math.radians(15)), 1) == 11.6, "c4 : 3,105… km ; leurres 2,90 (multiplication), 11,6")
hz = 800 * cosd(20)
dv = math.sqrt(800 ** 2 - hz ** 2)
V.cle(Q["c5"], [round(hz) == 752, round(dv) == 274, 800 - 752 == round(dv), 800 * cosd(30) > hz, round(math.sqrt(800 ** 2 - 752 ** 2)) == round(dv)])
V.ok(f"{hz:.2f}" == "751.75" and round(dv, 1) == 273.6 and 800 ** 2 - 752 ** 2 == 74496 and round(math.sqrt(74496), 1) == 272.9
     and round(800 * cosd(30)) == 693, "c5 : 751,75… m ; 273,6 m ; avec 752 : √74 496 ≈ 272,9 ; à 30° : 693 m")

V.titre("Triangles dessinés")
for nom, (s, r_, t, adj, ang) in {
        "mha": ("A", "H", "M", 19.2836, 50), "x5": ("B", "H", "N", 12, 54), "x6": ("C", "H", "P", 3, pch),
        "a4": ("G", "H", "K", 2.8, acosd(.35)), "b3": ("P", "Q", "R", pq, 38), "b4": ("E", "F", "G", 7, 48),
        "b5": ("S", "T", "U_", st, 36), "c1": ("L", "M", "N", 6, mln), "c2": ("B", "C", "D", 4.8, cbd)}.items():
    dd = DN[nom]
    S_, R_, T_ = dd[s], dd[r_], dd[t]
    V.ok(rect(S_, R_, T_) and abs(math.dist(S_, R_) / dd["U"] - adj) < 1e-3 and abs(angle(S_, R_, T_) - ang) < 1e-6,
         f"{nom} : angle droit, côté adjacent {adj:.4g} et angle {ang:.4g}° à l'échelle")
V.ok(abs(math.dist(DN["x5"]["B"], DN["x5"]["N"]) / DN["x5"]["U"] - nb) < 1e-9, "x5 : hypoténuse dessinée = 20,41… m")
V.ok(abs(math.dist(DN["x6"]["C"], DN["x6"]["P"]) / DN["x6"]["U"] - 11) < 1e-9, "x6 : hypoténuse dessinée = 11 m")
V.ok(abs(math.dist(DN["a4"]["G"], DN["a4"]["K"]) / DN["a4"]["U"] - 8) < 1e-9, "a4 : hypoténuse dessinée = 8 cm")
V.ok(abs(math.dist(DN["b3"]["P"], DN["b3"]["R"]) / DN["b3"]["U"] - 12) < 1e-9, "b3 : hypoténuse dessinée = 12 cm")
V.ok(abs(math.dist(DN["c1"]["L"], DN["c1"]["N"]) / DN["c1"]["U"] - 11) < 1e-9, "c1 : hypoténuse dessinée = 11 cm")
V.ok(abs(math.dist(DN["c2"]["B"], DN["c2"]["D"]) / DN["c2"]["U"] - 6) < 1e-9, "c2 : hypoténuse dessinée = 6 cm")
for nom, (o, hh, sommet, L, a) in {"c3": ("A", "H", "B", 15, 34), "c5": ("A", "K", "S", 800, 20)}.items():
    dd = DN[nom]
    V.ok(abs(math.dist(dd[o], dd[sommet]) / dd["U"] - L) < 1e-9 and abs(angle(dd[o], dd[hh], dd[sommet]) - a) < 1e-9
         and rect(dd[o], dd[hh], dd[sommet]), f"{nom} : {L} m à {a}°, angle droit, à l'échelle")
V.ok(abs(angle(DN["c4"]["D"], DN["c4"]["H"], DN["c4"]["V"]) - 15) < 1e-9 and abs(math.dist(DN["c4"]["D"], DN["c4"]["H"]) / DN["c4"]["U"] - 3) < 1e-9,
     "c4 : 3 km à l'horizontale, 15°, à l'échelle")
for n, t in (("x4_corrige", r"19{,}3$ m"), ("x5_corrige", r"20{,}4$ m"), ("x6_corrige", r"74^\circ"), ("x8_corrige", r"23{,}0$ m"),
             ("a4_corrige", "0{,}35"), ("b2_corrige", "0{,}309"), ("b3_corrige", r"9{,}5$ cm"), ("b4_corrige", r"10{,}5$ cm"),
             ("b5_corrige", r"8{,}1$ cm"), ("b5_corrige", r"5{,}9$ cm"), ("c1_corrige", r"57^\circ"), ("c2_corrige", r"37^\circ"),
             ("c3_corrige", r"12{,}4$ m"), ("c4_corrige", r"3{,}11$ km"), ("c5_corrige", r"752$ m"), ("c5_corrige", r"274$ m")):
    V.ok(t in FIG[n], f"{n} : « {t} » dessiné")

V.fin()
