# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Pyramides, cônes et volumes » (4e, notion 289).

Tous les calculs refaits (fractions exactes ou flottants avec arrondi explicite) : volumes du pavé, du prisme, du
cylindre, de la pyramide et du cône, théorème de Pythagore dans le cône, faces et arêtes d'une pyramide, patrons
(nombre de faces, côtés qui se rejoignent, angle du secteur), conversions, coordonnées dans un pavé ; chaque choix
relu ; figures relues (dimensions dessinées, perpendicularité, vraies grandeurs) ; figures d'énoncé et du contexte
sans vert et sans la réponse ; données absentes du cours, des exercices et de la fiche.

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

quiz_verif_commun.VERTS += ("otGreen", "[rep]", "[repc]", "[vert]", "[vertc]", "boiteV")

V = Verif(__file__)
Q, FIG, MF = V.Q, V.FIG, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_288.txt", "exercices.txt", "fiche_223.txt"))
DN = MF.DONNEES


def D(x):
    return Fr(str(x))


def nombres(txt):
    """Nombres écrits à la française dans un texte LaTeX ($1\\,080$, $3{,}6$…)."""
    t = txt.replace(r"\,", "").replace("{,}", ".")
    return [float(x) for x in re.findall(r"\d+(?:\.\d+)?", t)]


def triplet(txt):
    return tuple(nombres(txt))


def aire(pts):
    s = sum(Fr(pts[i][0]) * Fr(pts[(i + 1) % len(pts)][1]) - Fr(pts[(i + 1) % len(pts)][0]) * Fr(pts[i][1]) for i in range(len(pts)))
    return abs(s) / 2


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[2:4], P[4:7]], "quiz 1 : I-II ; quiz 2 : III-IV ; quiz 3 : V-VII")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([[q["niveau"][0] for q in b["questions"]] for b in V.QUIZ["quiz"][:3]] == [list("DDEEA"), list("DEEEA"), list("DEEEA")],
     "niveaux : D D E E A, puis D E E E A deux fois")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok([q["partie"] for q in EXO["questions"]] == [P[0], P[1], P[2], P[3], P[4], P[4], P[5], P[6]],
     "épreuve : parties I à VII dans l'ordre du cours (V deux fois)")
V.ok(EXO["duree"] == 25, "épreuve : 25 minutes")
cours = (DOSSIER / "cours_288.txt").read_text(encoding="utf-8")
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
ENONCES = ("a1", "a5", "b1", "b4", "b5", "c4", "x8")
V.ok(sorted(q["figure"] for q in V.QUESTIONS if q.get("figure")) == sorted(ENONCES) and EXO.get("contexte_figure") == "x_contexte"
     and not any(quiz_verif_commun.vert(FIG[n]) for n in ENONCES + ("x_contexte",)),
     "figures d'énoncé (a1, a5, b1, b4, b5, c4, x8, contexte) sans vert")
V.ok(not any(t in FIG[n] for n, t in (("b1", "génératrice"), ("b5", "$21$"), ("c4", "(4"), ("x8", "3{,}6"), ("a5", "hauteur"),
                                      ("x_contexte", "3{,}5"), ("a1", "168"), ("b4", "patron"))),
     "aucune figure d'énoncé ne donne la réponse")
multis = [tuple(q["bonnes"]) for q in V.QUESTIONS if q["type"] == "multi"]
V.ok(len(multis) == 4 and len(set(multis)) == 4, "les quatre questions à cocher ont des grilles différentes")
V.ok(all(q["explication"].split("::: resultat")[1].strip().startswith("Vraies :") for q in V.QUESTIONS if q["type"] == "multi"),
     "résultat des questions à cocher : « Vraies : … »")
V.ok(not any(re.search(r"(premi|deuxi|troisi|quatri|cinqui|derni)[eè]re? (réponse|proposition|choix|affirmation)", q["explication"])
             for q in V.QUESTIONS), "aucun corrigé ne cite un choix par son rang")
tout = "".join(str(q) for q in V.QUESTIONS) + EXO["contexte"]
maths = " ".join(re.findall(r"\$([^$]*)\$", tout))
maths = re.sub(r"\\mathcal\{B\}", " ", maths)
maths = re.sub(r"\\[a-zA-Z]+", " ", maths)
lettres = set("".join(re.findall(r"[A-Z]+", maths))) - {"V", "L"}          # V : volume ; L : longueur du pavé
V.ok(lettres <= set("HIJKNQRTUWXYZ") and not (lettres & set("ABCDEFGMOS")),
     f"points nommés sans aucune lettre du cours ni des exercices ({''.join(sorted(lettres))})")

V.titre("Données")
for mot in ("chocolat", "Noé", "chapeau", "KHIJN", "3{,}6", "1{,}2", "3{,}7", "3{,}5", "12{,}25", "4{,}8", "14{,}4", "5{,}28",
            "1{,}68", "0{,}6", "600", "125", "384", "128", "168", "56{,}5", "45", "42", "225", "289", "29", "441", "21",
            "270", "810", "405", "125{,}7", "502{,}7", "4{,}5", r"4\,500", "41", r"1\,080", r"3\,392{,}9", r"10\,178{,}8"):
    absent = re.search(r"(?<![A-Za-zÀ-ÿ0-9{,}])" + re.escape(mot) + r"(?![A-Za-zÀ-ÿ0-9])", SOURCES.replace(r"\dfrac", r"\frac")) is None
    V.ok(absent, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

# ====================================================================== épreuve
V.titre("Épreuve : les chocolats de Noé")
c, hp = (D(x) for x in DN["chocolats"]["pyramide"])
r, g, hc = (D(x) for x in DN["chocolats"]["cone"])
Lb, lb, hb = DN["chocolats"]["boite"]
V.ok((c, hp, r, g) == (2, D("3.6"), D("1.2"), D("3.7")) and (Lb, lb, hb) == (12, 8, 4), "données du contexte reprises par les figures")
vb = Lb * lb * hb
V.cle(Q["x1"], [nombres(x)[0] == vb for x in Q["x1"]["choix"]])
V.ok(vb == 384 and Fr(vb, 3) == 128 and Lb * lb == 96 and Lb + lb + hb == 24, "x1 : 384 cm³ ; leurres 128 (÷ 3), 96 (sans la hauteur), 24 (somme)")
som = (1, 1, D("3.6"))
aretes = [sum((a - b) ** 2 for a, b in zip(som, s)) for s in ((0, 0, 0), (2, 0, 0), (2, 2, 0), (0, 2, 0))]
V.vf(Q["x2"], len(set(aretes)) == 1)
V.ok(aretes[0] == D("14.96") and aretes[0] != 4, "x2 : arêtes latérales de √14,96 ≈ 3,87 cm, pas 2 cm (non équilatérales)")
kh2 = g * g - r * r
V.ok(kh2 == D("12.25") and D("3.5") ** 2 == kh2 and hc == D("3.5"), "x3 : KH² = 13,69 − 1,44 = 12,25 ; KH = 3,5")
V.saisies(Q["x3"], D("3.5"), tol=0)
V.ok(g - r == D("2.5") and g + r == D("4.9") and round(math.sqrt(float(g * g + r * r)), 2) == 3.89, "x3 : leurres 2,5 ; 4,9 ; 3,89 (somme des carrés)")
V.cle(Q["x4"], [True, False, False, True, True])
th = DN["x4"]["angle"]
V.ok(abs(th - 360 * 1.2 / 3.7) < 1e-9 and abs(2 * math.pi * 3.7 * th / 360 - 2 * math.pi * 1.2) < 1e-9,
     "x4 : secteur de 116,8° : arc = 2π × 1,2 (périmètre de la base)")
V.ok(abs(DN["x4"]["hc"] - math.sqrt(1 + 3.6 ** 2)) < 1e-9 and abs(DN["x4"]["arete"] - math.sqrt(14.96)) < 1e-9,
     "x4 : triangles du patron dessinés avec les vraies arêtes latérales (√14,96) et hauteur √13,96")
vp = c * c * hp / 3
V.saisies(Q["x5"], vp, tol=0)
V.ok(vp == D("4.8") and c * c * hp == D("14.4") and c * hp / 3 == D("2.4") and 4 * c * hp / 3 == D("9.6") and c * hp == D("7.2"),
     "x5 : 4,8 cm³ ; leurres 14,4 (sans ÷ 3), 2,4 (côté au lieu de l'aire), 9,6 (périmètre), 7,2")
vc = math.pi * 1.2 ** 2 * 3.5 / 3
leurres6 = [vc, math.pi * 1.44 * 3.5, math.pi * 2.4 ** 2 * 3.5 / 3, math.pi * 1.44 * 3.7 / 3]
V.ok([round(x, 2) for x in leurres6] == [5.28, 15.83, 21.11, 5.58] and abs(1.44 * 3.5 / 3 - 1.68) < 1e-12,
     "x6 : 1,68π ≈ 5,28 ; leurres 15,83 (sans ÷ 3), 21,11 (diamètre), 5,58 (génératrice)")
V.cle(Q["x6"], [nombres(x)[0] == round(vc, 2) for x in Q["x6"]["choix"]])
V.ok(D("0.6") * 1000 == 600 and 600 / vp == 125 and "4{,}8" in Q["x7"]["etapes"][1], "x7 : 0,6 L = 600 cm³ ; 600 ÷ 4,8 = 125")
centre = ((4 + 6) / 2, (2 + 4) / 2)
V.cle(Q["x8"], [triplet(x) == (centre[0], centre[1], 3.6) for x in Q["x8"]["choix"]])
V.ok(centre == (5, 3) and float(hp) < hb, "x8 : centre (5 ; 3), sommet à 3,6 cm du fond (sous le couvercle de 4 cm)")

# ====================================================================== quiz 1
V.titre("Quiz 1 : solides droits et pyramides")
pr = DN["a1"]["pts"]
base = [pr[k][:2] for k in "abc"]
V.ok(aire(base) == 24 and pr["d"][2] - pr["a"][2] == 7, "a1 : prisme dessiné avec une base de 24 cm² et une hauteur de 7 cm")
V.cle(Q["a1"], [nombres(x)[0] == 24 * 7 for x in Q["a1"]["choix"]])
V.ok(24 * 7 == 168 and 168 / 3 == 56 and 168 / 2 == 84 and 24 + 7 == 31, "a1 : 168 cm³ ; leurres 56 (÷ 3), 84 (÷ 2), 31")
V.vf(Q["a2"], 3 + 1 == 4)
vols = [7 * 3 * 2, 15 * 3, round(math.pi * 9 * 2, 1), 4 ** 3]
V.ok([nombres(x)[0] for x in Q["a3"]["droite"]] == vols and len(set(vols)) == 4, f"a3 : volumes {vols} dans l'ordre des solides")
V.ok([nombres(x) for x in Q["a3"]["gauche"]] == [[7, 3, 2], [15, 3], [3, 2], [4]], "a3 : solides lus dans l'énoncé")
V.ok(aire([p[:2] for k, p in DN["a3"]["prisme_base"].items() if k in "abc"]) == 15, "a3 : prisme dessiné avec une base de 15 cm²")
n7 = 14 // 2
V.saisies(Q["a4"], n7 + 1, tol=0)
V.ok(2 * n7 == 14 and n7 + 1 == 8, "a4 : 2n = 14, n = 7, n + 1 = 8 faces ; leurre 7 (base oubliée)")
K, H, I, J, N = (DN["a5"][k] for k in "KHIJN")
haut = sub(K, H)
pied_centre = ((H[0] + J[0]) / 2, (H[1] + J[1]) / 2)
V.ok(dot(haut, sub(I, H)) == 0 and dot(haut, sub(N, H)) == 0, "a5 : [KH] perpendiculaire à [HI] et [HN], donc à la base")
V.cle(Q["a5"], [dot(haut, sub(I, H)) == 0 and dot(haut, sub(N, H)) == 0, (H[0], H[1]) == pied_centre,
                dot(sub(K, H), sub(I, H)) == 0, 2 * 4 == 8, False])

# ====================================================================== quiz 2
V.titre("Quiz 2 : cône, perspective, patrons")
V.cle(Q["b1"], [True, False, False, False])
kr = math.isqrt(15 ** 2 + 8 ** 2)
V.ok(kr * kr == 289 and kr == 17, "b2 : 15² + 8² = 289 = 17²")
V.saisies(Q["b2"], kr, tol=0)
CX, CY = MF.CX, MF.CY
ang = math.degrees(math.atan2(CY, CX))
V.vf(Q["b3"], abs(ang - 90) < 1e-9)
V.ok(abs(ang - 40) < 1e-9, "b3 : en perspective cavalière, l'angle droit de la base est dessiné à 40°")
DB = DN["b4"]
valide = {k: len(lat) == 4 and all(a is not None for a in lat) and len(set(lat)) == 1 for k, lat in DB.items()}
V.ok(valide == {"W": False, "X": False, "Y": True, "Z": False}, "b4 : seule Y a 1 carré et 4 triangles de mêmes côtés")
V.ok(sum(a is not None for a in DB["W"]) == 3 and len(set(DB["X"])) == 2 and len(DB["Z"]) == 3, "b4 : W (3 faces latérales), X (côtés inégaux), Z (base triangulaire)")
V.cle(Q["b4"], [valide[re.search(r"\$([WXYZ])\$", x).group(1)] for x in Q["b4"]["choix"]])
kh = math.isqrt(29 ** 2 - 20 ** 2)
V.ok(kh * kh == 441 and kh == 21, "b5 : 29² − 20² = 441 = 21²")
V.cle(Q["b5"], [True, True, kh == 21, kh == 9, kh > 29])

# ====================================================================== quiz 3
V.titre("Quiz 3 : volumes, unités, repérage")
v1 = Fr(9 * 9 * 10, 3)
V.cle(Q["c1"], [nombres(x)[0] == v1 for x in Q["c1"]["choix"]])
V.ok(v1 == 270 and 81 * 10 == 810 and 9 * 10 / 3 == 30 and 810 / 2 == 405, "c1 : 270 cm³ ; leurres 810, 30, 405")
v2 = math.pi * 16 * 7.5 / 3
V.ok(abs(16 * 7.5 / 3 - 40) < 1e-12 and round(v2, 1) == 125.7, "c2 : 40π ≈ 125,7 cm³")
V.saisies(Q["c2"], v2, tol=0.05)
V.ok(round(3 * v2) == 377 and round(math.pi * 64 * 7.5 / 3, 1) == 502.7 and round(math.pi * 4 * 7.5 / 3, 1) == 31.4,
     "c2 : leurres 377 (sans ÷ 3), 502,7 (diamètre), 31,4 (rayon non élevé au carré)")
V.vf(Q["c3"], D("4.5") * 1000 == 450)
V.ok(D("4.5") * 1000 == 4500, "c3 : 4,5 m³ = 4 500 dm³ = 4 500 L")
noms = "RTUWXYZK"
dims = (4, 2, 3)
coords = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0), (0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)]
zc = tuple(d * e for d, e in zip(dims, coords[noms.index("Z")]))
V.ok(zc == (4, 2, 3) and "pave(4, 2, 3, v, noms=\"RTUWXYZK\")" in (Path(MF.__file__).read_text(encoding="utf-8")), "c4 : Z(4 ; 2 ; 3) dans le pavé dessiné")
V.cle(Q["c4"], [triplet(x) == zc for x in Q["c4"]["choix"]])
kh5 = math.isqrt(41 ** 2 - 9 ** 2)
v5 = Fr(81 * kh5, 3)
V.ok(kh5 * kh5 == 1600 and kh5 == 40 and v5 == 1080, "c5 : KH = √1 600 = 40 ; V = 1 080π")
V.cle(Q["c5"], [kh5 == 40, v5 == 1080, round(3 * float(v5) * math.pi, 1) == 3392.9, False, round(float(v5) * math.pi / 1000, 1) == 3.4])
V.ok(round(3 * 1080 * math.pi, 1) == 10178.8 and round(1080 * math.pi, 1) == 3392.9, "c5 : leurre 10 178,8 (sans ÷ 3) ; 3 392,9 cm³ ≈ 3,4 L")

V.titre("Figures")
for n, t in (("x1_corrige", "384"), ("x3_corrige", r"$3{,}5$ cm"), ("x5_corrige", r"4{,}8"), ("x6_corrige", r"5{,}28"),
             ("x7_corrige", "125"), ("x8_corrige", r"$(5\ ;\ 3\ ;\ 3{,}6)$"), ("a1_corrige", "168"), ("a3_corrige", r"56{,}5"),
             ("a4_corrige", "$14$"), ("b2_corrige", "17"), ("b5_corrige", "21"), ("c1_corrige", "270"), ("c2_corrige", r"125{,}7"),
             ("c3_corrige", r"4\,500"), ("c4_corrige", r"Z(4\ ;\ 2\ ;\ 3)"), ("c5_corrige", r"1\,080\pi")):
    V.ok(t in FIG[n], f"{n} : « {t} » dessiné")

V.fin()
