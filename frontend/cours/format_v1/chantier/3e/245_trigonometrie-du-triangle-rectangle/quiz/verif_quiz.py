# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Trigonométrie du triangle rectangle » (3e, notion 245).

Tous les calculs refaits avec math (cos, sin, tan et leurs réciproques en degrés) : côtés repérés par l'angle droit et
le sommet de l'angle, rapports CAH SOH TOA, longueurs (multiplier ou diviser), angles (touches inverses), angle
d'élévation, pentes en pourcentage ; épreuve de la rampe reconstruite à partir de SH = 0,54 m ; chaque choix recalculé ;
réponses refusées expliquées ; triangles des figures dessinés à l'échelle ; figures d'énoncé sans vert ni réponse ;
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

quiz_verif_commun.VERTS += ("noteV", "otGreen!", "\\rl ")  # verts (corrigés)

V = Verif(__file__)
Q, MF = V.Q, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_240.txt", "exercices.txt", "fiche_160.txt"))
DN = MF.DONNEES
FIG = MF.FIGURES
rad = math.radians


def deg(x):
    return math.degrees(x)


def R(v):
    return Fr(str(v).replace(",", "."))


def arrondi(x, n=1):
    return R(f"{x:.{n}f}")


def cotes(sommet_angle, sommet_droit, tiers):
    """Côtés d'un triangle rectangle pour l'angle de sommet donné : (adjacent, opposé, hypoténuse)."""
    return ("".join(sorted(sommet_angle + sommet_droit)), "".join(sorted(sommet_droit + tiers)),
            "".join(sorted(sommet_angle + tiers)))


def seg(t):
    return "".join(sorted(t.strip("$[]")))


V.titre("Structure")
V.structure()
PP = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [PP[0:2], PP[2:3], PP[3:5]], "quiz 1 : parties I-II ; quiz 2 : III ; quiz 3 : IV-V")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(set(EXO["parties"]) == set(PP) and {q["partie"] for q in EXO["questions"]} == set(PP), "épreuve : les cinq parties du cours")
V.ok(EXO["duree"] <= 30 and EXO.get("contexte_figure") == "x_rampe" and "pas à l'échelle" in EXO["contexte"],
     "épreuve : 30 minutes au plus, schéma de la rampe annoncé « pas à l'échelle »")
cours = (DOSSIER / "cours_240.txt").read_text(encoding="utf-8")
V.ok(all(f"## {r}. {p}\n" in cours for r, p in zip(("I", "II", "III", "IV", "V"), PP)) and len(PP) == 5, "parties = titres des cinq sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") == q["id"] + "_corrige" and q["id"] + "_corrige" in FIG for q in V.QUESTIONS), "un schéma par correction")
ENONCES = {"c4"}
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == ENONCES, "figure d'énoncé : la tour (c4) ; contexte de l'épreuve : la rampe")
INTERDITS = {"c4_enonce": ("21{,}6", "23{,}3", "$h"), "x_rampe": ("7{,}74", "3{,}4", "2{,}9", "10{,}8", "^\\circ")}
for nom, motifs in INTERDITS.items():
    code = FIG[nom]
    V.ok(not any(m in code for m in ("otGreen", "noteV", "noteO", "\\rl ") + motifs), f"{nom} : figure d'énoncé sans vert ni réponse")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
V.ok(not any("brevet" in (q["theme"] + q["enonce"]).lower() for q in V.QUESTIONS), "aucun « brevet » dans les questions")

V.titre("Données")
for mot in ("MNP", "GHK", "XYZ", "PQR", "UVW", "RSU", "TUV", "NPQ", "HJK", "DFG", "WXZ", "RHS", "$33^\\circ", "$41^\\circ", "$54^\\circ",
            "$64^\\circ", "$27^\\circ", "28{,}6", "$42^\\circ", "$4^\\circ", "3{,}8", "0{,}54", "$1{,}7$", "15\\ \\%", "10{,}8", "0{,}96",
            "23{,}2", "7{,}74", "10{,}81", "87{,}1", "$24$ m", "$24$ cm", "$25$ cm", "médiathèque", "tour"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok("$40^\\circ" in SOURCES and "$20$ m" in SOURCES and "10\\ \\%" in SOURCES, "le cours traite l'arbre (20 m, 40°) et la pente de 10 % : le quiz prend la tour (24 m, 42°) et 15 %")

V.titre("Quiz 1 : les côtés et les rapports")
adj, opp, hyp = cotes("P", "N", "M")
V.cle(Q["a1"], [seg(c) == adj for c in Q["a1"]["choix"][:3]] + [False])
V.ok((adj, opp, hyp) == ("NP", "MN", "MP"), "a1 : angle en P, droit en N : adjacent [NP], opposé [MN], hypoténuse [MP]")
o, a_ = DN["a2"][1], DN["a2"][0]
V.vf(Q["a2"], o / a_ > 1 and 0 < deg(math.atan(o / a_)) < 90)
V.ok(Fr(o, a_) == R("1.8") and "1{,}8" in FIG["a2_corrige"] and "hypoténuse" not in FIG["a2_corrige"], "a2 : exemple 9/5 = 1,8 > 1 ; figure sans l'hypoténuse (inutile pour la tangente)")
gh, hk, gk = DN["a3"]
V.ok(gh ** 2 + hk ** 2 == gk ** 2, "a3 : 7² + 24² = 25², le triangle GHK est bien rectangle en H")
V.saisies(Q["a3"], Fr(hk, gk))
V.ok([R(r) for r in Q["a3"]["refusees"]] == [Fr(gh, gk), arrondi(hk / gh, 2), arrondi(gk / hk, 2)],
     "a3 : refusées 0,28 (7/25, le cosinus), 3,43 (24/7, la tangente), 1,04 (25/24, quotient renversé)")
# a4 : XYZ rectangle en Y
aX, oX, hX = cotes("X", "Y", "Z")
aZ, oZ, hZ = cotes("Z", "Y", "X")
attendu = [(aX, hX), (oX, hX), (oX, aX), (oZ, aZ)]
lus = [tuple(seg(t) for t in re.findall(r"\\dfrac\{(\w+)\}\{(\w+)\}", d)[0]) for d in Q["a4"]["droite"]]
V.ok(lus == attendu and len(set(Q["a4"]["droite"])) == 4, "a4 : cos X = XY/XZ, sin X = YZ/XZ, tan X = YZ/XY, tan Z = XY/YZ (associations dans l'ordre)")
aP, oP, hP = cotes("P", "Q", "R")
aR, oR, hR = cotes("R", "Q", "P")
V.cle(Q["a5"], [hP == "PR", aP == "PQ", oR == "QR", aR == "QR", 180 - 90 == 180])
V.ok(180 - 90 == 90 and oR == "PQ", "a5 : P + R = 90° (et non 180°) ; pour R, le côté opposé est [PQ]")

V.titre("Quiz 2 : calculer une longueur")
a_, h_ = DN["b1"]
vw = h_ * math.sin(rad(a_))
V.cle(Q["b1"], [True, abs(h_ * math.cos(rad(a_)) - vw) < 1e-9, abs(h_ / math.sin(rad(a_)) - vw) < 1e-9, abs(math.sin(rad(a_)) / h_ - vw) < 1e-9])
V.ok(arrondi(vw) == R("6.5") and arrondi(h_ * math.cos(rad(a_))) == R("10.1") and "6{,}5" in Q["b1"]["explication"] and "10{,}1" in Q["b1"]["explication"],
     f"b1 : VW = 12 sin 33° ≈ {vw:.3f} ; 12 cos 33° ≈ 10,1 = UV")
a_, c_ = DN["b2"]
ru = c_ / math.cos(rad(a_))
V.vf(Q["b2"], abs(c_ * math.cos(rad(a_)) - ru) < .05)
V.ok(arrondi(ru) == R("8.0") and arrondi(c_ * math.cos(rad(a_))) == R("4.5") and c_ * math.cos(rad(a_)) < c_, f"b2 : RU = 6 / cos 41° ≈ {ru:.3f} ; 6 cos 41° ≈ 4,5 < 6 impossible")
a_, c_ = DN["b3"]
uv = c_ * math.tan(rad(a_))
V.saisies(Q["b3"], arrondi(uv))
V.ok([R(r) for r in Q["b3"]["refusees"]] == [R(4), arrondi(c_ * math.cos(rad(a_))), arrondi(c_ / math.tan(rad(a_)))] and arrondi(c_ * math.sin(rad(a_))) == R("4.0"),
     "b3 : refusées 4 (5 sin 54° ≈ 4,0), 2,9 (5 cos 54°), 3,6 (5 / tan 54°)")
a_, c_ = DN["b4"]
nq = R(c_) / Fr(math.cos(rad(a_)))
e = Q["b4"]["etapes"]
V.ok(arrondi(float(nq)) == R("8.7") and "cosinus" in e[0] and "\\cos 64^\\circ = \\dfrac{3{,}8}{NQ}" in e[1] and "NQ \\times \\cos 64^\\circ = 3{,}8" in e[2]
     and "8{,}7" in e[3] and "8{,}7 > 3{,}8" in e[4], f"b4 : cosinus → égalité → produit en croix → NQ ≈ {float(nq):.3f} → contrôle")
V.ok(arrondi(c_ * math.cos(rad(a_))) == R("1.7") and "1{,}7" in Q["b4"]["explication"], "b4 : l'erreur 3,8 × cos 64° ≈ 1,7 cm citée")
a_, h_ = DN["b5"]
jk, hj = h_ * math.sin(rad(a_)), h_ * math.cos(rad(a_))
V.cle(Q["b5"], [arrondi(jk) == R("4.1"), arrondi(hj) == R("8.0"), abs(h_ / math.cos(rad(a_)) - hj) < .05, 90 - a_ == 63, jk > h_])
V.ok(arrondi(h_ / math.cos(rad(a_))) == R("10.1"), "b5 : 9 / cos 27° ≈ 10,1 (division à tort)")

V.titre("Quiz 3 : angles et problèmes")
df, dg = DN["c1"]
fdg = deg(math.acos(df / dg))
V.cle(Q["c1"], [round(fdg) == 64, round(fdg) == 26, round(fdg) == 24, False])
V.ok(round(deg(math.asin(df / dg))) == 26 and round(deg(math.atan(df / dg))) == 24 and arrondi(df / dg, 2) == R("0.44") and arrondi(fdg) == R("63.6"),
     f"c1 : cos⁻¹(4/9) ≈ {fdg:.2f}° ; pièges 26° (sin⁻¹), 24° (tan⁻¹), 0,44 (le rapport)")
c2 = R(DN["c2"])
V.vf(Q["c2"], 90 - c2 == R("61.4"))
V.ok(180 - c2 == R("151.4") and "151{,}4" in Q["c2"]["explication"], "c2 : 90 − 28,6 = 61,4 ; l'erreur 180 − 28,6 = 151,4 citée")
wx, xz = DN["c3"]
xwz = deg(math.atan(xz / wx))
V.saisies(Q["c3"], arrondi(xwz))
V.ok([R(r) for r in Q["c3"]["refusees"]] == [arrondi(deg(math.atan(wx / xz))), arrondi(deg(math.asin(xz / wx))), arrondi(deg(math.acos(xz / wx)))],
     "c3 : refusées 66,8 (tan⁻¹(7/3)), 25,4 (sin⁻¹(3/7)), 64,6 (cos⁻¹(3/7))")
d_, a_, y_ = DN["c4"]
h_ = d_ * math.tan(rad(a_))
e = Q["c4"]["etapes"]
V.ok(arrondi(h_) == R("21.6") and arrondi(h_ + y_) == R("23.3") and "tangente" in e[1] and "21{,}6" in e[2] and "23{,}3" in e[3] and "1{,}7" in Q["c4"]["enonce"],
     f"c4 : h = 24 tan 42° ≈ {h_:.3f} ; tour ≈ {h_ + y_:.2f} m")
V.ok(all(t in FIG["c4_enonce"] for t in ("$1{,}7$ m", "$24$ m", "$42^\\circ$")), "c4 : figure d'énoncé, 1,7 m, 24 m et 42°")
tr = re.findall(r"\\fill\[otMuted!22\] \(([\d.]+),0\) rectangle \(([\d.]+),([\d.]+)\)", FIG["c4_enonce"])
V.ok(bool(tr) and abs(float(tr[0][2]) / float(tr[0][0]) - (y_ + h_) / d_) < .005,
     f"c4 : tour dessinée à l'échelle (hauteur / distance = {(y_ + h_) / d_:.3f})")
p_ = DN["c5"]
alpha = deg(math.atan(p_ / 100))
V.cle(Q["c5"], [Fr(p_, 100) == R("0.15"), arrondi(alpha) == R("8.5"), abs(alpha - 15) < .05, 200 * Fr(p_, 100) == 30, deg(math.atan(1)) == 90])
V.ok(abs(deg(math.atan(1)) - 45) < 1e-9, "c5 : pente de 100 % ⇔ 45°")
cod = re.findall(r"\\fill\[otSky\] \(0,0\) -- \(([\d.]+),0\) -- \(([\d.]+),([\d.]+)\)", FIG["c5_corrige"])
V.ok(bool(cod) and abs(float(cod[0][2]) / float(cod[0][0]) - .15) < .005, "c5 : triangle dessiné avec une pente de 15/100")

V.titre("Épreuve : la rampe")
sh = R(DN["rampe"])
V.ok(sh == R("0.54"), "SH = 0,54 m")
adj, opp, hyp = cotes("R", "H", "S")
V.cle(Q["x1"], [seg(c) == adj for c in Q["x1"]["choix"][:3]] + [False])
V.vf(Q["x2"], (opp, hyp) == ("HR", "RS"))
V.ok((adj, opp, hyp) == ("HR", "HS", "RS"), "x1-x2 : pour α, adjacent [RH], opposé [SH], hypoténuse [RS] ; RH/RS = cos α")
rs1 = float(sh) / math.sin(rad(4))
V.saisies(Q["x3"], arrondi(rs1, 2))
V.ok([R(r) for r in Q["x3"]["refusees"]] == [arrondi(float(sh) / math.tan(rad(4)), 2), arrondi(float(sh) * math.sin(rad(4)), 2), sh],
     f"x3 : RS = 0,54 / sin 4° ≈ {rs1:.4f} ; refusées 7,72 (tangente, RH), 0,04 (produit), 0,54 (SH)")
al2 = deg(math.asin(float(sh) / 9))
e = Q["x4"]["etapes"]
V.ok(sh / 9 == R("0.06") and arrondi(al2) == R("3.4") and "sinus" in e[0] and "0{,}06" in e[1] and "3{,}4" in e[2] and "3{,}4^\\circ < 4^\\circ" in e[3],
     f"x4 : sin α = 0,06 → α ≈ {al2:.4f}° → contrôle < 4°")
pente2 = 100 * math.tan(rad(al2))
V.cle(Q["x5"], [round(pente2) == 6, round(pente2, 1) == 3.4, False, round(pente2) == 60])
rh2 = math.sqrt(81 - float(sh) ** 2)
V.ok(abs(pente2 - 6.01) < .01 and arrondi(rh2, 2) == R("8.98") and round(float(sh) / rh2, 2) == .06, f"x5 : pente ≈ {pente2:.3f} % ; RH ≈ {rh2:.3f} m")
a5 = deg(math.atan(.05))
rh = sh / R("0.05")
V.cle(Q["x6"], [pente2 > 5, arrondi(a5) == R("2.9"), abs(a5 - 5) < .05, rh == R("10.8"), False])
L1, L2 = 9, 18  # même hauteur : doubler la longueur divise la pente par environ 2
p1 = 100 * float(sh) / math.sqrt(L1 ** 2 - float(sh) ** 2)
p2 = 100 * float(sh) / math.sqrt(L2 ** 2 - float(sh) ** 2)
V.ok(abs(p1 / p2 - 2) < .01, f"x6 : rampe de 9 m → {p1:.2f} %, de 18 m → {p2:.2f} % (divisée par 2, pas doublée)")
rs3 = float(rh) / math.cos(rad(a5))
V.saisies(Q["x7"], arrondi(rs3, 2))
V.ok([R(r) for r in Q["x7"]["refusees"]] == [arrondi(float(rh) * math.cos(rad(a5)), 2), rh + sh, rh]
     and abs(math.hypot(float(rh), float(sh)) - rs3) < 1e-9,
     f"x7 : RS = 10,8 / cos α ≈ {rs3:.4f} = √(10,8² + 0,54²) ; refusées 10,79 (produit), 11,34 (somme), 10,8 (RH)")
sin_a, tan_a = float(sh) / rs3, float(sh) / float(rh)
V.cle(Q["x8"], [abs(tan_a - .05) < 1e-12, math.cos(rad(a5)) > .99, sin_a > tan_a, arrondi(90 - a5) == R("87.1"), abs(sin_a - float(sh / rh)) < 1e-6])
V.ok(round(math.cos(rad(a5)), 3) == .999 and "0{,}999" in Q["x8"]["explication"] and "2{,}86" in Q["x8"]["explication"],
     f"x8 : cos α ≈ {math.cos(rad(a5)):.4f} ; α ≈ {a5:.3f}°")

V.titre("Figures à l'échelle")
ECH = {"a2": DN["a2"][1] / DN["a2"][0], "a3": DN["a3"][1] / DN["a3"][0], "b1": math.tan(rad(DN["b1"][0])), "b2": math.tan(rad(DN["b2"][0])),
       "b3": math.tan(rad(DN["b3"][0])), "b4": math.tan(rad(DN["b4"][0])), "b5": math.tan(rad(DN["b5"][0])),
       "c1": math.sqrt(DN["c1"][1] ** 2 - DN["c1"][0] ** 2) / DN["c1"][0], "c3": DN["c3"][1] / DN["c3"][0], "c2": math.tan(rad(DN["c2"]))}
for nom, t in ECH.items():
    cod = re.findall(r"\\fill\[otSky\] \(0,0\) -- \(([\d.]+),0\) -- \(([\d.]+),([\d.]+)\)", FIG[nom + "_corrige"])
    V.ok(bool(cod) and abs(float(cod[0][2]) / float(cod[0][0]) - t) < .01 * t, f"{nom} : côté opposé / côté adjacent dessinés = {t:.3f}")
for nom, textes in (("b1_corrige", ("$12$ cm", "6{,}5")), ("b2_corrige", ("$6$ cm", "8{,}0", "4{,}5")), ("b3_corrige", ("$5$ cm", "6{,}9")),
                    ("b4_corrige", ("$3{,}8$ cm", "8{,}7")), ("b5_corrige", ("$9$ cm", "4{,}1", "8{,}0", "63^\\circ")),
                    ("c1_corrige", ("$4$ cm", "$9$ cm", "63{,}6")), ("c3_corrige", ("$7$ cm", "$3$ cm", "23{,}2")),
                    ("x3_corrige", ("7{,}74", "7{,}72")), ("x4_corrige", ("3{,}4",)), ("x6_corrige", ("10{,}8", "2{,}9")),
                    ("x7_corrige", ("10{,}81",)), ("x8_corrige", ("87{,}1", "2{,}86"))):
    V.ok(all(t in FIG[nom] for t in textes), f"{nom} : valeurs écrites {textes}")

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
