# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Théorème de Pythagore » (4e, notion 283).

Tous les calculs refaits en nombres exacts (fractions et racines entières) : hypoténuses et côtés de l'angle
droit, valeurs exactes et arrondis, réciproque et contraposée sur chaque triplet, sommet de l'angle droit,
situations concrètes ; chaque choix relu et comparé ; longueurs des figures relues (triangles tracés à l'échelle) ;
figures d'énoncé et du contexte sans vert ; données absentes du cours, des exercices et de la fiche.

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

quiz_verif_commun.VERTS += ("noteV", "geoReponse")  # notes et traits verts des corrigés

V = Verif(__file__)
Q, FIG, MF = V.Q, V.FIG, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_278.txt", "exercices.txt", "fiche_199.txt"))
DN = MF.DONNEES


def D(x):
    return Fr(str(x))


def rect(a, b, c):
    """Le triangle de côtés a, b, c est-il rectangle (calcul exact) ?"""
    x, y, z = sorted(D(t) for t in (a, b, c))
    return z * z == x * x + y * y


def racine_entiere(n):
    r = math.isqrt(int(n))
    return r if r * r == n else None


def arrondi(x, n=1):
    return round(x + 1e-12, n)


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[2:3], P[3:5]], "quiz 1 : parties I-II ; quiz 2 : III ; quiz 3 : IV-V")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([[q["niveau"][0] for q in b["questions"]] for b in V.QUIZ["quiz"][:3]] == [list("DDEEA"), list("DEEEA"), list("DEEEA")],
     "niveaux : D D E E A, puis D E E E A deux fois")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok([q["partie"] for q in EXO["questions"]] == [P[0], P[1], P[2], P[2], P[3], P[3], P[4], P[4]],
     "épreuve : parties I, II, III, III, IV, IV, V, V (ordre du cours)")
V.ok(EXO["duree"] == 25, "épreuve : 25 minutes")
cours = (DOSSIER / "cours_278.txt").read_text(encoding="utf-8")
V.ok(all(f"## {r}. {p}\n" in cours for r, p in zip(("I", "II", "III", "IV", "V"), P)) and len(P) == 5, "parties = titres des cinq sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), "un schéma dans chaque correction")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
V.ok(all("brevet" not in str(b).lower() for b in V.QUIZ["quiz"]), "le mot « brevet » n'apparaît pas")
V.ok([(q["id"], q["figure"]) for q in V.QUESTIONS if q.get("figure")] == [("a1", "a1")]
     and EXO.get("contexte_figure") == "x_contexte"
     and all(m not in FIG[n] for n in ("a1", "x_contexte") for m in ("otGreen", "geoReponse")),
     "figures d'énoncé (a1, contexte) sans vert")
V.ok(len({tuple(q["bonnes"]) for q in V.QUESTIONS if q["type"] == "multi"}) == 4, "les quatre questions à cocher ont des grilles différentes")
V.ok(all(q["explication"].split("::: resultat")[1].strip().startswith("Vraies :") for q in V.QUESTIONS if q["type"] == "multi"),
     "résultat des questions à cocher : « Vraies : … »")

V.titre("Données")
for mot in ("tyrolienne", "cerf-volant", "filet", "poteau", "PQR", "TUV", "XYZ", "JKL", "NPQ", "ABD", "HUV", "RSU", "CDE",
            "MPN", "TPA", "$25$ cm²", "$144$", "$476", "$136", "3\\,136", "$52$", "$53$", "37{,}21", "13{,}69", "53{,}29",
            "72{,}25", "5\\,929", "77{,}44", "79{,}21", "28{,}09", "1\\,369", "3\\,681", "1\\,681"):
    if re.fullmatch(r"[A-Z]{3}", mot):   # nom de triangle : mot entier (« CDE » figure dans le pavé ABCDEFGH)
        absent = re.search(r"(?<![A-Za-z])%s(?![A-Za-z])" % mot, SOURCES) is None
    else:
        absent = mot not in SOURCES
    V.ok(absent, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

# ====================================================================== épreuve
V.titre("Épreuve : la tyrolienne")
d = DN["TPA"]
V.ok(9 ** 2 + 40 ** 2 == 1681 == 41 ** 2 and d == {"TP": 9, "PA": 40, "TA": 41}, "x3 : 9² + 40² = 1 681 = 41²")
V.cle(Q["x1"], [True, False, False, False])  # angle droit en P : hypoténuse [TA]
V.vf(Q["x2"], True)
V.saisies(Q["x3"], 41)
V.ok(all(r not in ("41",) for r in Q["x3"]["refusees"]) and "49" in Q["x3"]["refusees"], "x3 : 9 + 40 = 49 refusé")
pb2 = 12 ** 2 - 9 ** 2
V.ok(pb2 == 63 and racine_entiere(63) is None and arrondi(math.sqrt(63)) == 7.9 and abs(DN["TPB"]["PB"] - math.sqrt(63)) < 1e-12,
     f"x4 : PB² = 144 − 81 = 63, PB = √63 ≈ {math.sqrt(63):.4f} → 7,9")
V.saisies(Q["x4"], Fr(79, 10))
V.ok(arrondi(math.sqrt(144 + 81), 0) == 15, "x4 : l'erreur « additionner » donne 15 (refusé)")
V.ok(rect(2.8, 4.5, 5.3) and D(2.8) ** 2 + D(4.5) ** 2 == D("28.09") == D(5.3) ** 2, "x5 : 2,8² + 4,5² = 28,09 = 5,3² : rectangle en P")
V.ok(Q["x5"]["etapes"][0].startswith("Repérer le plus long côté") and "réciproque" in Q["x5"]["etapes"][-1], "x5 : plus long côté d'abord, réciproque en dernier")
c = DN["CDE"]
V.ok(not rect(3.9, 8, 8.8) and D(8.8) ** 2 == D("77.44") and D(3.9) ** 2 + 64 == D("79.21") == D(8.9) ** 2,
     "x6 : 77,44 ≠ 79,21 (pas rectangle) ; 79,21 = 8,9²")
V.ok(87 < DN["angle_D"] < 89, f"x6 : l'angle en D dessiné mesure {DN['angle_D']:.2f}° (≈ 88°, pas droit)")
V.cle(Q["x6"], [max(c.values()) == c["CE"], rect(3.9, 8, 8.8), not rect(3.9, 8, 8.8), False, rect(3.9, 8, 8.9)])
V.ok(35 ** 2 + 12 ** 2 == 1369 == 37 ** 2, "x7 : 35² + 12² = 1 369 = 37²")
V.saisies(Q["x7"], 37)
tc = math.sqrt(9 ** 2 + 60 ** 2)
V.ok(9 ** 2 + 60 ** 2 == 3681 and arrondi(tc) == 60.7 and arrondi(math.sqrt(3600 - 81)) == 59.3, f"x8 : TC = √3 681 ≈ {tc:.3f} → 60,7 ; leurre √3 519 ≈ 59,3")
V.cle(Q["x8"], [ch == r"${}$ m".format(f"{arrondi(tc):.1f}".replace(".", "{,}")) for ch in Q["x8"]["choix"]])

# ====================================================================== quiz 1
V.titre("Quiz 1 : triangle rectangle et théorème")
Qq, Pp, Rr = MF.rect_pts(MF.A1["a"], MF.A1["b"], MF.A1["U"], MF.A1["rot"], MF.A1["origine"])
V.ok(abs((Pp[0] - Qq[0]) * (Rr[0] - Qq[0]) + (Pp[1] - Qq[1]) * (Rr[1] - Qq[1])) < 1e-9 and abs(Pp[1] - Qq[1]) < 1e-9,
     "a1 : figure : angle droit en Q, côté [PQ] horizontal (le piège), hypoténuse [PR] oblique")
V.cle(Q["a1"], [True, False, False, False])
V.vf(Q["a2"], any(a * a > a * a + b * b for a in range(1, 30) for b in range(1, 30)))
V.ok(Q["a3"]["droite"] == [r"$TV^2 = TU^2 + UV^2$", r"$UV^2 = TU^2 + TV^2$", r"$TU^2 = TV^2 + UV^2$", r"$XY^2 = XZ^2 + YZ^2$"],
     "a3 : en U → [TV], en T → [UV], en V → [TU], en Z → [XY]")
for g, dr in zip(Q["a3"]["gauche"], Q["a3"]["droite"]):
    tri, som = re.findall(r"\$([A-Z]{3})\$ rectangle en \$([A-Z])\$", g)[0]
    hyp = set(tri) - {som}
    gauche_egal = re.findall(r"\$([A-Z]{2})\^2 =", dr)[0]
    V.ok(set(gauche_egal) == hyp, f"a3 : {tri} rectangle en {som} : hypoténuse [{''.join(sorted(hyp))}] seule à gauche")
V.ok(DN["carres"] == (25, 144, 169) and 25 + 144 == 169 == 13 ** 2, "a4 : 25 + 144 = 169 = 13²")
V.saisies(Q["a4"], 169)
V.cle(Q["a5"], [False, True, True, 6 ** 2 + 8 ** 2 == 100, False])

# ====================================================================== quiz 2
V.titre("Quiz 2 : calculer une longueur")
V.ok(10 ** 2 + 24 ** 2 == 676 == 26 ** 2 and abs(math.sqrt(24 ** 2 - 10 ** 2) - 21.817) < .001, "b1 : 100 + 576 = 676 = 26² ; leurre √476 ≈ 21,8")
V.cle(Q["b1"], [ch == r"$26$ cm" for ch in Q["b1"]["choix"]])
V.ok(10 ** 2 - 6 ** 2 == 64 and math.sqrt(136) > 10, "b2 : NQ² = 100 − 36 = 64, NQ = 8 ; √136 > 10 serait plus long que l'hypoténuse")
V.vf(Q["b2"], 6 ** 2 + 10 ** 2 == 10 ** 2 - 6 ** 2)
V.ok(65 ** 2 - 33 ** 2 == 3136 == 56 ** 2 and arrondi(math.sqrt(65 ** 2 + 33 ** 2), 0) == 73, "b3 : 4 225 − 1 089 = 3 136 = 56²")
V.saisies(Q["b3"], 56)
V.ok(4 ** 2 + 6 ** 2 == 52 and racine_entiere(52) is None and arrondi(math.sqrt(52)) == 7.2, f"b4 : UV = √52 ≈ {math.sqrt(52):.3f} → 7,2")
V.ok(Q["b4"]["etapes"][-1].endswith(r"$UV \approx 7{,}2$ cm."), "b4 : l'arrondi en dernier")
s53 = math.sqrt(53)
V.cle(Q["b5"], [2 ** 2 + 7 ** 2 == 53, 49 < 53 < 64 and 7 < s53 < 8, s53 == 9, 53 == 45, arrondi(s53) == 7.3])

# ====================================================================== quiz 3
V.titre("Quiz 3 : rectangle ou non, situations concrètes")
V.cle(Q["c1"], [True, False, False, False])  # démontrer « rectangle » : la réciproque
V.ok(D(6.1) ** 2 == D("37.21") == D(1.1) ** 2 + 36, "c2 : 6,1² = 37,21 = 1,1² + 6²")
V.vf(Q["c2"], rect(1.1, 6, 6.1))


def sommet_droit(cotes):
    """cotes : {"RS": …} ; renvoie le sommet de l'angle droit, ou None."""
    if not rect(*cotes.values()):
        return None
    hyp = max(cotes, key=lambda k: D(cotes[k]))
    return (set("RSU") - set(hyp)).pop()


attendu = [sommet_droit(c) for c in DN["c3"]]
V.ok(attendu == ["S", "R", "U", None], f"c3 : angles droits en {attendu}")
lus = [dict((k, float(v.replace("{,}", "."))) for k, v in re.findall(r"\$([A-Z]{2}) = ([0-9{},]+)\$", g)) for g in Q["c3"]["gauche"]]
V.ok(lus == [{k: float(v) for k, v in c.items()} for c in DN["c3"]], "c3 : longueurs de l'énoncé = longueurs dessinées")
V.ok(Q["c3"]["droite"] == [f"rectangle en ${s}$" if s else "pas rectangle" for s in attendu], "c3 : paires justes")
V.ok(85 ** 2 - 36 ** 2 == 5929 == 77 ** 2 and DN["cerf"] == {"fil": 85, "sol": 36, "h": 77}, "c4 : 7 225 − 1 296 = 5 929 = 77²")
V.saisies(Q["c4"], 77)
V.cle(Q["c5"], [6 ** 2 + 8 ** 2 == 10 ** 2, True, False, True, 30 ** 2 + 40 ** 2 == 70 ** 2])

V.titre("Longueurs dessinées")
V.ok(all(rect(*t.values()) for t in (DN["TPA"], DN["MPN"], DN["JKL"], DN["NPQ"], DN["ABD"], DN["zone"], DN["cerf"])),
     "les triangles rectangles dessinés vérifient l'égalité de Pythagore")
V.ok(abs(DN["TPC"]["TC"] - tc) < 1e-12 and abs(DN["HUV"]["UV"] - math.sqrt(52)) < 1e-12 and abs(DN["b5"] - s53) < 1e-12,
     "valeurs non entières dessinées : √3 681, √52, √53")
for n, t in (("x3_corrige", "41 m"), ("x5_corrige", "28{,}09"), ("x6_corrige", "8{,}9"), ("x7_corrige", "37 m"),
             ("x8_corrige", "60{,}7"), ("a4_corrige", "$169$"), ("b1_corrige", "26 cm"), ("b2_corrige", "8 cm"),
             ("b3_corrige", "56 mm"), ("b4_corrige", "7{,}2"), ("b5_corrige", "7{,}3"), ("c4_corrige", "77 m")):
    V.ok(t in FIG[n], f"{n} : « {t} » dessiné")

V.fin()
