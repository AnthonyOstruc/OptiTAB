# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Puissances et notation scientifique » (4e, notion 252).

Tous les calculs refaits en nombres exacts (puissances, règles des puissances de 10, préfixes, notation scientifique,
ordres de grandeur) ; réponses refusées expliquées ; leurres des QCM tous faux ; nombres dessinés dans les figures
relus ; figure du contexte sans vert ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import re
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("noteV",)  # notes vertes (corrigés)

V = Verif(__file__)
Q, FIG, MF = V.Q, V.FIG, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_247.txt", "exercices.txt", "fiche_167.txt"))
DN = MF.DONNEES
R = sp.Rational


def d(t):
    """'3{,}5', '-125', '\\dfrac{1}{9}' → Rational exact."""
    t = t.strip().strip("$").replace("{,}", ".").replace(r"\,", "").replace(",", ".").replace("−", "-")
    m = re.fullmatch(r"\\dfrac\{(-?\d+)\}\{(-?\d+)\}", t)
    if m:
        return R(int(m.group(1)), int(m.group(2)))
    return sp.nsimplify(t, rational=True)


def sci(t):
    """'$4{,}9 \\times 10^{-4}$ …' → (Rational a, n) ; '$10^{3}$' → (1, 3)."""
    m = re.search(r"(?:(-?[\d{},]+) \\times )?10\^\{(-?\d+)\}", t)
    return (d(m.group(1)) if m.group(1) else 1), int(m.group(2))


def val(t):
    a, n = sci(t)
    return a * R(10) ** n


def ordre(x):
    """Ordre de grandeur (exposant) d'un réel positif : 10^n si a < 5, 10^(n+1) si a ≥ 5."""
    n = sp.floor(sp.log(x, 10))
    while R(10) ** n > x:
        n -= 1
    while R(10) ** (n + 1) <= x:
        n += 1
    a = x / R(10) ** n
    return int(n) if a < 5 else int(n) + 1


def est_sci(a):
    return 1 <= a < 10


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:1], P[1:3], P[3:5]], "quiz 1 : partie I ; quiz 2 : II-III ; quiz 3 : IV-V")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok([q["partie"] for q in EXO["questions"]] == [P[0], P[0], P[1], P[2], P[3], P[3], P[4], P[4]],
     "épreuve : parties I, I, II, III, IV, IV, V, V (ordre du cours)")
V.ok(EXO["duree"] == 25, "épreuve : 25 minutes")
cours = (DOSSIER / "cours_247.txt").read_text(encoding="utf-8")
V.ok(all(f"## {r}. {p}\n" in cours for r, p in zip(("I", "II", "III", "IV", "V"), P)) and len(P) == 5,
     "parties = titres des cinq sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), "un schéma dans chaque correction")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
V.ok(all("brevet" not in str(b).lower() for b in V.QUIZ["quiz"]), "le mot « brevet » n'apparaît pas")
V.ok(all(not q.get("figure") for q in V.QUESTIONS) and EXO.get("contexte_figure") == "x_contexte",
     "pas de figure d'énoncé ; le contexte de l'épreuve a la sienne")
V.ok(all("forme irréductible" not in q["enonce"] for q in V.QUESTIONS), "aucune saisie ne demande une forme irréductible")

V.titre("Données")
for mot in ("(-5)^3", "3^{-2}", "-6^2", "(-6)^2", "(-1)^{7}", "6^{0}", "(-3)^3", "(-7)^{10}", "(-7)^{9}", "2^{-4}", "(-9)^{0}",
            r"10^{8} \times 10^{-5}", r"\dfrac{10^{-4}}{10^{-6}}", "GW", "mW", "µW", "pollen", r"\left(10^{-2}\right)^{4}",
            r"0{,}000\,49", r"9 \times 10^{5}", r"6 \times 10^{-8}", "5{,}4", "7{,}5", "9{,}6", "8{,}1", "2{,}3", "éléphant",
            "coccinelle", "immeuble", "2^{10}", "2^{40}", "1\\,024", "3{,}072", "3{,}21", "1{,}07", "3$ µm", "doubl"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

# ====================================================================== épreuve
V.titre("Épreuve : la culture de bactéries")
V.ok(DN["contexte"] == {"temps": (0, 20, 40), "nombres": (1, 2, 4), "longueur_um": 3} and "otGreen" not in FIG["x_contexte"],
     "contexte : 1, 2, 4 bactéries à 0, 20, 40 min ; 3 µm ; aucune réponse")
nb = lambda minutes: 2 ** (minutes // 20)
V.ok(all(nb(t) == n for t, n in zip((0, 20, 40), (1, 2, 4))), "contexte : le nombre double toutes les 20 min")
V.cle(Q["x1"], [d(c) == nb(120) for c in Q["x1"]["choix"]])
V.ok(nb(120) == 64 and [d(c) for c in Q["x1"]["choix"][1:]] == [2 * 6, 6 ** 2, 2 ** 2], "x1 : 2⁶ = 64 ; leurres 12 (2 × 6), 36 (6²), 4 (2², en heures)")
V.ok(DN["x1"]["bacteries"][-1] == 64 and DN["x1"]["minutes"][-1] == 120, "x1 : tableau jusqu'à 120 min et 64 bactéries")
V.vf(Q["x2"], 2 ** 10 == 1024 and 10 * 20 == 3 * 60 + 20)
V.ok(DN["x2"] == {"doublements": 10, "minutes": 200} and 32 * 32 == 1024, "x2 : 200 min = 3 h 20 min ; 32 × 32 = 1 024")
V.saisies(Q["x3"], 3 * 4)
V.ok(abs(sp.log(R(2) ** 40, 10).evalf() - 12) < R(1, 2) and [int(r) for r in Q["x3"]["refusees"]] == [3 + 4, 40, 3 ** 4],
     "x3 : 2⁴⁰ ≈ 1,1 × 10¹² ; refusés 7 (somme), 40, 81 (3⁴)")
V.cle(Q["x4"], [val(c) == 3 * R(10) ** -6 for c in Q["x4"]["choix"]])
V.ok([sci(c)[1] for c in Q["x4"]["choix"][1:]] == [-3, -9, 6], "x4 : leurres milli (−3), nano (−9), signe (6)")
L = 1024 * 3 * R(10) ** -6
e5 = Q["x5"]["etapes"]
V.ok(L == R(3072, 10 ** 6) and L == R(3072, 1000) * R(10) ** 3 * R(10) ** -6 and L == R(3072, 1000) * R(10) ** -3,
     "x5 : 1 024 × 3 × 10⁻⁶ = 3 072 × 10⁻⁶ = 3,072 × 10³ × 10⁻⁶ = 3,072 × 10⁻³")
V.ok(e5[0].startswith(r"$L = 1\,024") and e5[1].startswith(r"$L = 3\,072") and r"10^{3} \times 10^{-6}" in e5[2] and r"3{,}072 \times 10^{-3}" in e5[3],
     "x5 : étapes dans l'ordre du calcul")
N30 = R(107, 100) * R(10) ** 9
V.ok(abs(2 ** 30 - N30) / 2 ** 30 < R(1, 200), "x6 : 2³⁰ = 1 073 741 824 ≈ 1,07 × 10⁹")
V.cle(Q["x6"], [est_sci(R(107, 100)), N30 > R(99, 10) * R(10) ** 8, est_sci(R(107, 10)), N30 == 107000000, N30 > 10 ** 9])
long7 = N30 * 3 * R(10) ** -6
V.ok(long7 == R(321, 100) * 10 ** 3 and ordre(long7) == 3, "x7 : 3,21 × 10³ m, ordre de grandeur 10³ m")
V.cle(Q["x7"], [sci(c)[1] == ordre(long7) for c in Q["x7"]["choix"]])
V.ok([sci(c)[1] for c in Q["x7"]["choix"][1:]] == [4, 9 * -6, 9 - (-6)], "x7 : leurres 10⁴ (arrondi), 10⁻⁵⁴ (produit), 10¹⁵ (différence)")
V.vf(Q["x8"], R(321, 100) * 10 ** 9 == long7)
V.ok(R(321, 100) * 10 ** 9 / long7 == 10 ** 6 and DN["x8"] == {"estimation": 3e3, "calculatrice": 3.21e9}, "x8 : 10⁶ fois trop grand ; figure")

# ====================================================================== quiz 1
V.titre("Quiz 1 : puissances d'un nombre relatif")
V.cle(Q["a1"], [d(c) == (-5) ** 3 for c in Q["a1"]["choix"]])
V.ok([d(c) for c in Q["a1"]["choix"][1:]] == [5 ** 3, -5 * 3, 5 * 3], "a1 : leurres 125 (signe), −15 et 15 (exposant en facteur)")
V.vf(Q["a2"], R(3) ** -2 < 0)
V.ok(R(3) ** -2 == R(1, 9), "a2 : 3⁻² = 1/9 > 0")
vals = [sp.sympify(e) for _, e in DN["a3"]]
V.ok(vals == [-36, 36, -1, 1] and [v for v, _ in DN["a3"]] == vals, "a3 : −6² = −36, (−6)² = 36, (−1)⁷ = −1, 6⁰ = 1 (évalués)")
V.ok(Q["a3"]["droite"] == [f"${v}$" for v in vals] and len(set(vals)) == 4, "a3 : associations dans l'ordre, valeurs distinctes")
E = 6 - 2 * (-3) ** 3
V.saisies(Q["a4"], E)
V.ok(E == 60 and [d(r) for r in Q["a4"]["refusees"]] == [(6 - 2) * (-3) ** 3, 6 - 2 * 3 ** 3, 6 - 2 * (-3 * 3)],
     "a4 : 60 ; refusés −108 (6 − 2 d'abord), −48 (signe), 24 (exposant en facteur)")
V.cle(Q["a5"], [(-7) ** 10 > 0, (-7) ** 9 > 0, R(2) ** -4 == R(1, 16), R(2) ** -4 == -16, sp.Integer(-9) ** 0 == 1])

# ====================================================================== quiz 2
V.titre("Quiz 2 : puissances de 10 et préfixes")
V.cle(Q["b1"], [val(c) == R(10) ** 8 * R(10) ** -5 for c in Q["b1"]["choix"]])
V.ok([sci(c)[1] for c in Q["b1"]["choix"][1:]] == [8 + 5, 8 * -5, -3], "b1 : leurres 10¹³, 10⁻⁴⁰, 10⁻³")
V.vf(Q["b2"], R(10) ** -4 / R(10) ** -6 == 10 ** 2)
V.ok(R(1, 10 ** 4) / R(1, 10 ** 6) == 100, "b2 : 0,000 1 ÷ 0,000 001 = 100")
pref = {"G": 9, "M": 6, "m": -3, "µ": -6}
V.ok(DN["b3"] == pref and [pref[g.split("$ ")[1][0]] for g in Q["b3"]["gauche"]] == [sci(dr)[1] for dr in Q["b3"]["droite"]]
     and all(sci(dr)[0] == 4 for dr in Q["b3"]["droite"]), "b3 : GW → 10⁹, MW → 10⁶, mW → 10⁻³, µW → 10⁻⁶ (dans l'ordre)")
mm = 25 * R(10) ** -6 * 10 ** 3
V.saisies(Q["b4"], mm)
V.ok(mm == R(25, 1000) and [d(r) for r in Q["b4"]["refusees"]] == [25 * 1000, R(25, 100), R(25, 10000), R(25, 10)],
     "b4 : 0,025 mm ; refusés 25 000 (× 1 000), 0,25, 0,002 5 et 2,5 (virgule)")
F = R(10) ** 3 * (R(10) ** -2) ** 4 / R(10) ** -7
e5 = Q["b5"]["etapes"]
V.ok(F == 100 and (R(10) ** -2) ** 4 == R(10) ** -8 and R(10) ** 3 * R(10) ** -8 == R(10) ** -5 and R(10) ** -5 / R(10) ** -7 == 100,
     "b5 : (10⁻²)⁴ = 10⁻⁸ ; 10³ × 10⁻⁸ = 10⁻⁵ ; 10⁻⁵ / 10⁻⁷ = 10²")
V.ok("= 10^{-8}" in e5[0] and "= 10^{-5}" in e5[1] and r"\dfrac{10^{-5}}{10^{-7}}" in e5[2] and "= 10^{2}" in e5[3],
     "b5 : étapes dans l'ordre (puissance, produit, quotient)")

# ====================================================================== quiz 3
V.titre("Quiz 3 : notation scientifique et ordres de grandeur")
x = R(49, 100000)
V.cle(Q["c1"], [val(c) == x and est_sci(sci(c)[0]) for c in Q["c1"]["choix"]])
V.ok(val(Q["c1"]["choix"][1]) == x and not est_sci(sci(Q["c1"]["choix"][1])[0]), "c1 : 49 × 10⁻⁵ égal mais pas scientifique")
G = 9 * R(10) ** 5 * 6 * R(10) ** -8
V.ok(G == R(54, 10) * R(10) ** -2 and est_sci(R(54, 10)), "c2 : G = 5,4 × 10⁻²")
V.saisies(Q["c2"], -2)
V.ok([int(r) for r in Q["c2"]["refusees"]] == [5 - 8, 5 * -8, 5 - (-8)], "c2 : refusés −3 (non corrigé), −40 (produit), 13 (différence)")
nombres = [val(e) for e in Q["c3"]["etapes"]]
V.ok(nombres == sorted(nombres) and len(set(nombres)) == 4 and [a for a, _ in DN["c3"]] == [7.5, 9.6, 8.1, 2.3],
     "c3 : 7,5 × 10⁻⁴ < 9,6 × 10⁻³ < 8,1 × 10⁻² < 2,3 × 10⁻¹ (ordre croissant)")
V.ok([sci(e)[0] for e in Q["c3"]["etapes"]] != sorted(sci(e)[0] for e in Q["c3"]["etapes"]), "c3 : piège — les premiers facteurs ne sont pas rangés")
V.cle(Q["c4"], [sci(c)[1] == ordre(6 * 10 ** 3) for c in Q["c4"]["choix"]])
V.ok(ordre(6000) == 4 and [sci(c)[1] for c in Q["c4"]["choix"][1:]] == [3, 6, 6 * 3] and DN["c4"] == {"masse": 6000, "seuil": 5000},
     "c4 : 10⁴ ; leurres 10³ (exposant gardé), 10⁶, 10¹⁸")
oc, oi = ordre(R(8, 1000)), ordre(20)
V.ok(oc == -2 and oi == 1 and ordre(R(20 * 1000, 8)) == 3, "c5 : coccinelle 10⁻², immeuble 10¹, rapport 2 500 → 10³")
V.cle(Q["c5"], [oc == -2, oc == -3, oi == 1, oi - oc == 3, oi - oc == -1])

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
