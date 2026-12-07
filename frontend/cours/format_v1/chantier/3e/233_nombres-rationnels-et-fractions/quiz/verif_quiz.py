# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Nombres rationnels et fractions » (3e, notion 233).

Tous les calculs refaits en fractions exactes (sommes, produits, quotients, priorités, fractions d'une quantité
et d'un reste, comparaisons, écritures décimales et valeurs approchées) ; réponses refusées expliquées ;
nombres dessinés dans les figures relus (parts, bonds, positions sur les droites) ; énoncés sans vert ;
données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("noteV", "cadreV", "flecheV", "accolV", "otGreen!35", "otGreen!55")  # verts (corrigés)

V = Verif(__file__)
Q, FIG, MF = V.Q, V.FIG, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_228.txt", "exercices.txt", "fiche_148.txt"))
DN = MF.DONNEES


def R(fr):
    return sp.Rational(fr.numerator, fr.denominator)


def nb(t):
    """'13/27' ou '0,1875' → Fraction."""
    t = t.replace(",", ".").replace("−", "-")
    return Fr(t) if "/" in t else Fr(t)


def decimale(fr, n):
    """n premiers chiffres après la virgule de fr (positif), par la division posée."""
    e, r = divmod(fr.numerator, fr.denominator)
    ch = []
    for _ in range(n):
        r *= 10
        c, r = divmod(r, fr.denominator)
        ch.append(str(c))
    return str(e), "".join(ch)


def finie(fr):
    d = fr.denominator
    for p in (2, 5):
        while d % p == 0:
            d //= p
    return d == 1


def facteurs(n):
    out, p = [], 2
    while n > 1:
        while n % p == 0:
            out.append(p)
            n //= p
        p += 1
    return out


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[2:3], P[3:5]], "quiz 1 : parties I-II ; quiz 2 : III ; quiz 3 : IV-V")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(set(EXO["parties"]) == set(P) and {q["partie"] for q in EXO["questions"]} == set(P), "épreuve : les cinq parties du cours")
V.ok(EXO["duree"] <= 30, "épreuve : 30 minutes au plus")
cours = (DOSSIER / "cours_228.txt").read_text(encoding="utf-8")
V.ok(all(f"## {r}. {p}\n" in cours for r, p in zip(("I", "II", "III", "IV", "V"), P)) and len(P) == 5,
     "parties = titres des cinq sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), "un schéma dans chaque correction")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")

V.titre("Données")
for mot in ("jardin", "potager", "pelouse", "ruban", "concert", "spectateur", "association", "budget", "trail", "relais",
            "Inès", "Malo", "Sacha", "Lou", "ravitaillement", "km/h", r"\sqrt{11}", "{22}{7}", "0{,}36", "{91}{143}",
            "{3}{14}", "{5}{21}", "{19}{42}", "{7}{16}", "{5}{11}", "{13}{20}", "{11}{4}", "0{,}4375", "2{,}75", "0{,}65",
            "{4}{15}", "{7}{20}", "{37}{60}", "{23}{60}", "{4}{11}", "{9}{20}", "{8}{15}", "{6}{25}", "{27}{16}",
            "{3}{16}", "{-35}{24}", "{18}{49}", "{15}{28}", "14 + 7", "{10}{13}", "840", "{11}{14}", "{9}{11}",
            "{2}{11}", "{3}{11}", "{5}{13}", "{8}{13}", "{13}{15}", "{11}{6}", "1{,}83", "{2}{9}", "{7}{27}",
            "{13}{27}", "{14}{27}", "{4}{7}", "{8}{27}", "{27}{4}", "{7}{3}", "$81$"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

# ====================================================================== épreuve
V.titre("Épreuve : le trail en relais")
T = 81
ines, malo, part_sacha = Fr(2, 9), Fr(7, 27), Fr(4, 7)
ctx = EXO["contexte"]
V.ok(all(t in ctx for t in ("$81$ km", r"$\dfrac{2}{9}$", r"$\dfrac{7}{27}$", r"$\dfrac{4}{7}$ de la distance qui reste")),
     "contexte : 81 km, Inès 2/9, Malo 7/27, Sacha 4/7 du reste")
deux, neuf = decimale(ines, 6)
V.ok(deux == "0" and neuf == "222222" and not finie(ines), "x1 : 2 ÷ 9 = 0,222 222… (illimitée, périodique)")
V.cle(Q["x1"], [c.startswith(r"$0{,}222\ldots$") for c in Q["x1"]["choix"]])
V.ok(Fr(2, 10) != ines and Fr(9, 2) == 1 / ines and Fr(29, 100) != ines, "x1 : 0,2 = 2/10, 4,5 = 9/2 (inverse), 0,29 : leurres faux")
V.ok(MF.FIGURES["x1_corrige"].count("{$1$}") == 3 and MF.FIGURES["x1_corrige"].count("{$8$}") == 3
     and 2 * 10 - 9 * 2 == 2, "x1 : division posée 20 − 18 = 2 trois fois (figure)")
km_ines = ines * T
V.vf(Q["x2"], km_ines == 18)
V.ok(Fr(T, 2) * 9 == Fr(729, 2) and "364{,}5" in Q["x2"]["explication"], "x2 : erreur 81 ÷ 2 × 9 = 364,5 km")
V.ok(DN["x2"] == {"parts": 9, "vertes": 2, "valeur": T // 9}, "x2 : figure en 9 parts de 9 km, 2 vertes")
somme = ines + malo
V.ok(somme == Fr(13, 27) and math.gcd(13, 27) == 1, "x3 : 2/9 + 7/27 = 13/27, irréductible")
V.saisies(Q["x3"], R(somme))
V.ok([nb(r) for r in Q["x3"]["refusees"]] == [Fr(9, 36), 1 - somme, somme * T], "x3 : refusés 9/36 (2+7)/(9+27), 14/27 (reste), 39 (km)")
V.ok(DN["x3"] == {"parts": 27, "ines": ines * 27, "malo": malo * 27, "neuviemes": 3}, "x3 : figure 6 + 7 parts sur 27, neuvièmes de 3 parts")
km_malo = malo * T
V.ok(km_malo == 21 and ines < malo and ines.denominator < malo.denominator, "x4 : 6/27 < 7/27 ; 18 km < 21 km ; piège du dénominateur")
V.cle(Q["x4"], [c.startswith(r"Malo, car $\dfrac{2}{9} = \dfrac{6}{27}$") for c in Q["x4"]["choix"]])
V.ok(DN["x4"] == {"parts": 27, "ines": 6, "malo": 7} and (malo - ines) * T == 3, "x4 : figure 6 et 7 parts ; écart 1/27 = 3 km")
etape = Fr(27, 4)
n_bonds = T / etape
V.ok(n_bonds == 12 and T == 3 * 27 and T * etape == Fr(2187, 4) and "546{,}75" in Q["x5"]["explication"], "x5 : 81 ÷ 27/4 = 12 ; 81 = 3 × 27 ; erreur 81 × 27/4 = 546,75")
e5 = Q["x5"]["etapes"]
V.ok(r"\dfrac{4}{27}" in e5[0] and "81 \\times 4" in e5[1] and "3 \\times 27" in e5[2] and e5[3] == r"$= 3 \times 4$" and "$= 12$" in e5[4],
     "x5 : inverse → une fraction → décomposition → simplification → 12")
V.ok(DN["x5"] == {"bonds": 12, "longueur": etape}, "x5 : figure de 12 bonds de 27/4 km")
reste = 1 - somme
sacha = part_sacha * reste
V.ok(reste == Fr(14, 27) and sacha == Fr(8, 27) and sacha * T == 24 and part_sacha * T > 46 and part_sacha * T < 47,
     "x6 : reste 14/27 ; 4/7 × 14/27 = 8/27 ; 24 km ; 4/7 × 81 ≈ 46 km")
V.cle(Q["x6"], [reste == Fr(14, 27), sacha == Fr(8, 27), sacha == part_sacha, sacha * T == 24, sacha == part_sacha + reste])
V.ok(DN["x6"] == {"parts": 27, "avant": 13, "paquet": 2, "sacha": 8} and reste * 27 / 7 == 2 and 4 * 2 == 8, "x6 : figure reste de 14 parts en 7 paquets de 2, Sacha 4 paquets")
duree = Fr(7, 3)
vitesse = km_malo / duree
V.ok(duree * 60 == 140 and vitesse == 9 and km_malo * duree == 49 and duree != Fr(233, 100), "x7 : 7/3 h = 140 min = 2 h 20 ; 21 ÷ 7/3 = 9 km/h ; 21 × 7/3 = 49")
V.cle(Q["x7"], [duree * 60 == 2 * 60 + 20, vitesse == 9, km_malo * duree == vitesse, 1 / duree == Fr(3, 7), duree == Fr(233, 100)])
V.ok(DN["x7"] == {"parts": 7, "km_part": km_malo / 7, "vertes": 3} and 3 * (km_malo / 7) == vitesse, "x7 : figure 7 tiers d'heure de 3 km, 3 tiers = 9 km")
lou = reste - sacha
V.ok(lou == ines and lou * T == 18 and (ines + malo + sacha + lou) == 1, "x8 : Lou 6/27 = 2/9 (18 km) ; total 27/27")
V.ok(round(float(malo), 2) == 0.26 and decimale(malo, 6)[1] == "259259", "x8 : 7/27 = 0,259 259… ≈ 0,26")
V.cle(Q["x8"], [lou == ines, ines < malo < sacha, -malo < -sacha, round(float(malo), 2) == 0.26, malo == Fr(26, 100)])
V.ok(DN["x8"] == {"positifs": (6, 7, 8), "negatifs": (-8, -7)}, "x8 : figure 6/27, 7/27, 8/27 et −8/27, −7/27")

# ====================================================================== quiz 1
IDS_AD = ['c4']

# ---------------------------------------------------------------- aucun choix nommé A, B, C ou D (lettres des boutons du site)
_LETTRE_AD = re.compile(r"(?<![\w'’\\])[A-D](?![\w'’])")


def _lettres_ad(t_):
    return _LETTRE_AD.findall(re.sub(r"\\(?:text\w*|mathrm|mathbf|widehat|overrightarrow)\b", " ", t_.replace("$", " ")))


def _textes_ad(code):
    """Textes des nœuds TikZ « ... at (x,y) {texte}; » d'une figure."""
    return re.findall(r"\] at \([^()]*\) \{(.*)\};", code)


V.ok(not any(_lettres_ad(c_) for q_ in V.QUESTIONS if q_["type"] in ("qcm", "associer")
             for c_ in q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", [])),
     "qcm et associer : aucun choix ne contient une lettre A, B, C ou D seule (le site donne déjà ces lettres aux boutons)")
for _id in IDS_AD:
    V.ok(not any(_lettres_ad(t_) for t_ in [Q[_id]["enonce"], Q[_id]["explication"]] + _textes_ad(FIG.get(_id + "_enonce", "")) + _textes_ad(FIG.get(_id + "_corrige", ""))),
         f"{_id} : aucun point ni objet nommé A, B, C ou D, ni dans l'énoncé, ni dans le corrigé, ni dans les figures")

V.titre("Quiz 1 : rationnels, sommes et différences")
V.ok(math.isqrt(11) ** 2 != 11 and Fr("0.36") == Fr(9, 25), "a1 : 11 n'est pas un carré ; 0,36 = 9/25")
V.cle(Q["a1"], [c == r"$\sqrt{11}$" for c in Q["a1"]["choix"]])
V.ok(facteurs(91) == [7, 13] and facteurs(143) == [11, 13] and Fr(91, 143) == Fr(7, 11), "a2 : 91 = 7 × 13, 143 = 11 × 13 ; 91/143 = 7/11")
V.ok(all(91 % p and 143 % p for p in (2, 3, 5)), "a2 : ni 2, ni 3, ni 5 ne divisent 91 et 143 (erreur fréquente)")
V.vf(Q["a2"], math.gcd(91, 143) == 1)
A = Fr(3, 14) + Fr(5, 21)
V.ok(A == Fr(19, 42) and 42 == math.lcm(14, 21) and Fr(3, 14) == Fr(9, 42) and Fr(5, 21) == Fr(10, 42), "a3 : 9/42 + 10/42 = 19/42 (ppcm 42)")
V.saisies(Q["a3"], R(A))
V.ok([nb(r) for r in Q["a3"]["refusees"]] == [Fr(8, 35), Fr(8, 42), Fr(15, 294)], "a3 : refusés 8/35, 8/42, 15/294 (produit)")
fr_a4 = [Fr(7, 16), Fr(5, 11), Fr(13, 20), Fr(11, 4)]
V.ok(Fr("0.4375") == fr_a4[0] and Fr("0.65") == fr_a4[2] and Fr("2.75") == fr_a4[3] and decimale(fr_a4[1], 6)[1] == "454545"
     and not finie(fr_a4[1]) and all(finie(x) for x in fr_a4[:1] + fr_a4[2:]), "a4 : 0,4375 ; 0,4545… (illimitée) ; 0,65 ; 2,75")
V.ok(Q["a4"]["droite"] == [r"$0{,}4375$", r"$0{,}454\,545\ldots$", r"$0{,}65$", r"$2{,}75$"]
     and Q["a4"]["gauche"] == [r"$\dfrac{7}{16}$", r"$\dfrac{5}{11}$", r"$\dfrac{13}{20}$", r"$\dfrac{11}{4}$"], "a4 : associations dans l'ordre")
pot, pel = Fr(4, 15), Fr(7, 20)
fleurs = 1 - pot - pel
V.ok(pot + pel == Fr(37, 60) and fleurs == Fr(23, 60) and 60 % 15 == 0 and 60 % 20 == 0, "a5 : 16/60 + 21/60 = 37/60 ; fleurs 23/60")
V.cle(Q["a5"], [60 % 15 == 0 and 60 % 20 == 0, pot + pel == Fr(37, 60), pot + pel == Fr(11, 35), fleurs == Fr(23, 60), fleurs > Fr(1, 2)])
V.ok(DN["a5"] == {"total": 60, "parts": (pot * 60, pel * 60, fleurs * 60)}, "a5 : figure à l'échelle 16, 21, 23 soixantièmes")

# ====================================================================== quiz 2
V.titre("Quiz 2 : produits, quotients et priorités")
x = Fr(-4, 11)
cands = [Fr(-11, 4), Fr(11, 4), Fr(4, 11), Fr(7, 11)]
V.cle(Q["b1"], [x * c == 1 for c in cands])
V.ok(x * Fr(11, 4) == -1 and x + Fr(4, 11) == 0, "b1 : avec 11/4 le produit vaut −1 ; 4/11 est l'opposé")
V.vf(Q["b2"], Fr(9, 20) * Fr(8, 15) == Fr(6, 25))
V.ok(9 * 8 == 72 and 20 * 15 == 300 and math.gcd(72, 300) == 12, "b2 : 72/300, simplifié par 12")
C = Fr(9, 8) - Fr(5, 9) * Fr(27, 16)
faux = (Fr(9, 8) - Fr(5, 9)) * Fr(27, 16)
V.ok(Fr(5, 9) * Fr(27, 16) == Fr(15, 16) and C == Fr(3, 16) and faux == Fr(123, 128), "b3 : produit 15/16 ; C = 3/16 ; gauche à droite 123/128")
V.saisies(Q["b3"], R(C))
V.ok([nb(r) for r in Q["b3"]["refusees"]] == [faux, Fr(15, 16), -C], "b3 : refusés 123/128, 15/16 (produit seul), −3/16")
prod = Fr(-35, 24) * Fr(18, 49)
e4 = Q["b4"]["etapes"]
num, den = [5, 7, 2, 3, 3], [2, 2, 2, 3, 7, 7]
V.ok(math.prod(num) == 35 * 18 and math.prod(den) == 24 * 49 and prod == Fr(-15, 28) and Fr(-630, 1176) == prod,
     "b4 : 5·7·2·3·3 = 630, 2·2·2·3·7·7 = 1 176 ; −15/28")
V.ok(" \\times ".join(map(str, num)) in e4[2] and " \\times ".join(map(str, den)) in e4[2] and "-\\dfrac{15}{28}" in e4[4]
     and "négatif" in e4[0], "b4 : signe → une fraction → décomposition → simplification → −15/28")
V.cle(Q["b5"], [Fr(14 + 7, 7) == 3, Fr(14 + 7, 7) == 14 + 1, Fr(14 * 5, 7) == 10, Fr(10, 13) / 5 == Fr(2, 13), Fr(10, 13) / 5 == Fr(50, 13)])
V.ok(DN["b5"] == {"lignes": 3, "par_ligne": 7, "bleues": 2}, "b5 : figure 3 groupes de 7 (14 bleus + 7 orange)")

# ====================================================================== quiz 3
V.titre("Quiz 3 : fraction d'une quantité et comparaisons")
pres = Fr(11, 14) * 840
V.ok(pres == 660 and 840 // 14 == 60 and 3 * 60 == 180 and round(840 / (11 / 14)) == 1069, "c1 : 660 ; part 60 ; 180 vides ; 840 ÷ 11/14 ≈ 1 069")
V.cle(Q["c1"], [c.startswith(r"$660$") for c in Q["c1"]["choix"]])
V.ok(DN["c1"] == {"parts": 14, "vertes": 11}, "c1 : figure 11 parts sur 14")
V.vf(Q["c2"], Fr(-4, 5) < Fr(-9, 11))
V.ok(Fr(-4, 5) == Fr(-44, 55) and Fr(-9, 11) == Fr(-45, 55) and DN["c2"]["points"] == (-45, -44), "c2 : −44/55 et −45/55 (figure en cinquante-cinquièmes)")
mat = Fr(4, 9) * (1 - Fr(2, 11))
V.ok(1 - Fr(2, 11) == Fr(9, 11) and mat == Fr(4, 11) and 1 - Fr(2, 11) - mat == Fr(5, 11), "c3 : reste 9/11 ; 4/9 × 9/11 = 4/11 ; il reste 5/11")
V.saisies(Q["c3"], R(mat))
V.ok([nb(r) for r in Q["c3"]["refusees"]] == [Fr(4, 9), Fr(4, 9) * Fr(2, 11), Fr(5, 11)], "c3 : refusés 4/9 (du reste), 8/99, 5/11")
V.ok(DN["c3"] == {"parts": 11, "salle": 2, "materiel": 4}, "c3 : figure 2 + 4 parts sur 11")
pts = MF.C4_POINTS
ordre = sorted(pts, key=lambda k: pts[k])
V.ok(ordre == ["G", "E", "H", "F"] and pts["E"] < Fr(1, 2) < pts["H"], "c4 : de gauche à droite G, E, H, F ; 1/2 entre E et H")
V.ok(Fr(39, 143) == pts["G"] and Fr(55, 143) == pts["E"] and Fr(120, 195) == pts["H"] and Fr(169, 195) == pts["F"], "c4 : 39/143 < 55/143 ; 120/195 < 169/195")
ga = [Fr(3, 11), Fr(5, 13), Fr(8, 13), Fr(13, 15)]
V.ok([pts[d.split("$")[1]] for d in Q["c4"]["droite"]] == ga, "c4 : chaque fraction associée au bon point")
U, x0 = DN["c4"]["U"], DN["c4"]["x0"]
V.ok(min(abs(U * float(a - b)) for a in pts.values() for b in pts.values() if a != b) > .55, "c4 : points espacés de plus de 5,5 mm sur la figure")
V.ok(Q["c4"]["figure"] == "c4_enonce" and "otGreen" not in MF.FIGURES["c4_enonce"], "c4 : droite d'énoncé sans les fractions")
mor = Fr(11, 6)
V.ok(decimale(mor, 5) == ("1", "83333") and round(float(mor), 2) == 1.83 and 6 * Fr("1.83") == Fr("10.98"), "c5 : 11/6 = 1,8333… ≈ 1,83 ; 6 × 1,83 = 10,98")
V.cle(Q["c5"], [True, mor == Fr("1.83"), round(float(mor), 2) == 1.83, not finie(mor), 6 * Fr("1.83") == 11])

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
