# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Fractions et nombres premiers » (4e, notion 251).

Tous les calculs refaits en nombres exacts (divisibilité, décompositions par sympy.factorint, fractions avec
fractions.Fraction, étapes des calculs évaluées) ; réponses refusées expliquées ; leurres des QCM tous faux ;
nombres dessinés dans les figures relus (arbres, barres, droites) ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import re
import sys
from fractions import Fraction as Fr
from math import gcd, prod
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
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_246.txt", "exercices.txt", "fiche_166.txt"))
DN = MF.DONNEES


def val(c):
    r"""Choix « $-\dfrac{a}{b}$ … » ou « $n$ » → Fraction (premier nombre écrit)."""
    m = re.search(r"(-?)\\dfrac\{(\d+)\}\{(\d+)\}", c)
    if m:
        return Fr(int(m.group(2)), int(m.group(3))) * (-1 if m.group(1) else 1)
    return Fr(int(re.search(r"-?\d+", c).group(0)))


def ev(t):
    r"""Écriture LaTeX d'un calcul (\dfrac, \times, \div, ^) → valeur exacte."""
    e = t.replace("$", "")
    while r"\dfrac" in e:
        e = re.sub(r"\\dfrac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", e)
    e = e.replace(r"\times", "*").replace(r"\div", "/").replace(r"\left", "").replace(r"\right", "").replace("^", "**")
    return sp.nsimplify(sp.sympify(e, rational=True))


def facteurs(t):
    r"""« 2^2 \times 3 \times 11 » → {2: 2, 3: 1, 11: 1}."""
    d = {}
    for terme in t.replace("$", "").split(r"\times"):
        terme = terme.strip()
        b, _, e = terme.partition("^")
        d[int(b)] = d.get(int(b), 0) + (int(e) if e else 1)
    return d


def arbre_ok(nom, n):
    """Relit l'arbre dessiné : chaque nœud composé = facteur premier × nœud suivant ; feuilles premières."""
    noeuds = dict(re.findall(r"\(([pc]\d+)\) at \([^)]*\) \{(\d+)\}", FIG[nom]))
    k = max(int(c[1:]) for c in noeuds if c.startswith("c"))
    bon = int(noeuds["c0"]) == n
    feuilles = []
    for i in range(1, k + 1):
        p, c = int(noeuds[f"p{i}"]), int(noeuds[f"c{i}"])
        bon &= sp.isprime(p) and p * c == int(noeuds[f"c{i - 1}"])
        feuilles.append(p)
    bon &= sp.isprime(int(noeuds[f"c{k}"]))
    feuilles.append(int(noeuds[f"c{k}"]))
    return bon and prod(feuilles) == n, feuilles


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[2:4], P[4:7]], "quiz 1 : parties I-II ; quiz 2 : III-IV ; quiz 3 : V-VII")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok([q["partie"] for q in EXO["questions"]] == [P[0], P[1], P[2], P[3], P[4], P[5], P[5], P[6]],
     "épreuve : parties I, II, III, IV, V, VI, VI, VII (ordre du cours)")
V.ok(EXO["duree"] == 25, "épreuve : 25 minutes")
cours = (DOSSIER / "cours_246.txt").read_text(encoding="utf-8")
V.ok(all(f"## {r}. {p}\n" in cours for r, p in zip(("I", "II", "III", "IV", "V", "VI", "VII"), P)) and len(P) == 7,
     "parties = titres des sept sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), "un schéma dans chaque correction")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
V.ok(all("brevet" not in str(b).lower() for b in V.QUIZ["quiz"]), "le mot « brevet » n'apparaît pas")
V.ok(all(not q.get("figure") for q in V.QUESTIONS) and not EXO.get("contexte_figure"), "aucune figure d'énoncé")

V.titre("Données")
for mot in ("{65}{143}", "{156}{228}", "{18}{33}", "{6}{11}", "{11}{20}", "{17}{30}", "{5}{9}", "{8}{15}", "{7}{30}", "{2}{15}",
            "{3}{11}", "{5}{14}", "{4}{21}", "{9}{14}", "{15}{28}", "{21}{5}", "{1}{40}", "{5}{11}", "{5}{12}", "{26}{33}",
            "{25}{45}", "{34}{60}", "{7}{36}", r"2\,754", "$67$", "$69$", "$77$", "$85$", "$87$", "$89$", "$132$", "$140$",
            "$98$", "$195$", "$396$", "264", "168", "144", "tulipe", "sablé", "madeleine", "kermesse", "fleuriste"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

# ====================================================================== épreuve
V.titre("Épreuve : la kermesse du collège")
S, M = 264, 168
V.ok(sp.factorint(S) == {2: 3, 3: 1, 11: 1} and sp.factorint(M) == {2: 3, 3: 1, 7: 1}, "264 = 2³ × 3 × 11 ; 168 = 2³ × 3 × 7")
V.cle(Q["x1"], [S % int(val(c)) != 0 for c in Q["x1"]["choix"]])
V.ok(sum(int(ch) for ch in str(S)) == 12 and 64 == 4 * 16, "x1 : somme des chiffres 12 ; 64 = 4 × 16")
V.vf(Q["x2"], sp.factorint(M) == facteurs(r"2^3 \times 3 \times 7") and r"2^3 \times 3 \times 7" in Q["x2"]["enonce"])
ok2, f2 = arbre_ok("x2_corrige", M)
V.ok(ok2 and f2 == [2, 2, 2, 3, 7], "x2 : arbre 168 → 2, 2, 2, 3, 7 (chaque étape et feuilles premières)")
g = gcd(S, M)
V.ok(g == 24 and Fr(M, S) == Fr(7, 11) and S // g == 11 and M // g == 7, "x3 : facteurs communs 24 ; 168/264 = 7/11 ; 24 sachets de 11 sablés")
V.saisies(Q["x3"], sp.Integer(S // g))
V.ok([int(r) for r in Q["x3"]["refusees"]] == [M // g, g, S // 8], "x3 : refusés 7 (madeleines), 24 (sachets), 33 (simplifié par 8)")
V.ok(r"\dfrac{168}{264}" in FIG["x3_corrige"] and r"\dfrac{7}{11}" in FIG["x3_corrige"] and "24" in FIG["x3_corrige"], "x3 : figure 168/264 = 7/11, 24 sachets")
V.cle(Q["x4"], [Fr(5, 11) > Fr(5, 12), Fr(5, 11) < Fr(5, 12), Fr(5, 11) == Fr(5, 12), False])
V.ok(Fr(5, 11) == Fr(60, 132) and Fr(5, 12) == Fr(55, 132) and DN["x4"] == {"haut": (5, 11), "bas": (5, 12)}, "x4 : 60/132 > 55/132 ; barres 5/11 et 5/12")
s5 = Fr(5, 11) + Fr(1, 3)
V.cle(Q["x5"], [val(c) == s5 for c in Q["x5"]["choix"]])
V.ok(s5 == Fr(26, 33) and [val(c) for c in Q["x5"]["choix"][1:]] == [Fr(5 + 1, 11 + 3), Fr(5, 11) * Fr(1, 3), Fr(5 + 1, 33)],
     "x5 : 26/33 ; leurres 6/14 (tout additionné), 5/33 (produit), 6/33 (numérateurs non transformés)")
V.ok(DN["x5"] == {"parts": 33, "lignes": (15, 11, 26)}, "x5 : barres 15/33 + 11/33 = 26/33")
choc = Fr(3, 5) * Fr(5, 11)
V.cle(Q["x6"], [True, False, choc == Fr(3, 11), choc * S == 36, choc * S == 72])
V.ok(choc * S == 72 and Fr(3, 5) * Fr(5, 11) * S / 2 == 36 and DN["x6"] == {"parts": 11, "vendus": 5, "chocolat": 3}, "x6 : 72 sablés ; barre 3 parts sur 11")
q7 = Fr(21, 5) / Fr(1, 40)
V.saisies(Q["x7"], sp.Integer(q7))
V.ok(q7 == M and [Fr(r) for r in Q["x7"]["refusees"]] == [Fr(21, 5) * Fr(1, 40), Fr(1, 40) / Fr(21, 5), Fr(21 * 40)],
     "x7 : 168 = nombre de madeleines ; refusés 21/200 (produit), 1/168 (division à l'envers), 840 (oubli du ÷ 5)")
reste = (1 - s5) * S
donnes = Fr(3, 4) * reste
V.cle(Q["x8"], [val(c) == donnes for c in Q["x8"]["choix"]])
V.ok(reste == 56 and donnes == 42 and [val(c) for c in Q["x8"]["choix"][1:]] == [Fr(3, 4) * S, reste, reste / 4],
     "x8 : reste 56, donnés 42 ; leurres 198 (3/4 du total), 56 (reste), 14 (un quart)")
V.ok(DN["x8"] == {"total": 264, "parts": 33, "vendus": 26, "zoom": (4, 3, 14)} and 33 * 8 == S and 4 * 14 == reste, "x8 : figure 33 parts de 8, reste en 4 parts de 14")

# ====================================================================== quiz 1
V.titre("Quiz 1 : nombres premiers et décomposition")
V.cle(Q["a1"], [sp.isprime(int(val(c))) for c in Q["a1"]["choix"]])
V.ok(69 == 3 * 23 and 77 == 7 * 11 and 85 == 5 * 17 and 67 % 7 == 4 and 11 * 11 > 67, "a1 : 69 = 3 × 23, 77 = 7 × 11, 85 = 5 × 17 ; 67 = 7 × 9 + 4")
V.vf(Q["a2"], 2754 % 4 == 0)
V.ok(2754 % 2 == 0 and 54 % 4 == 2 and DN["a2"] == {"multiples": (48, 52, 56, 60), "orange": 54}, "a2 : 2 754 pair, 54 = 4 × 13 + 2 ; droite 48, 52, 56, 60")
e3 = Q["a3"]["etapes"]
V.ok(all(ev(t.split("=")[1]) == 396 for t in e3) and [t.count(r"\times") for t in e3[:3]] == [1, 2, 3], "a3 : chaque étape vaut 396, un facteur de plus à chaque étape")
V.ok(facteurs(e3[-1].split("=")[1]) == sp.factorint(396), "a3 : dernière étape = décomposition de 396")
ok3, f3 = arbre_ok("a3_corrige", 396)
V.ok(ok3 and f3 == [2, 2, 3, 3, 11], "a3 : arbre 396 → 2, 2, 3, 3, 11")
V.ok(all(facteurs(d) == sp.factorint(int(val(g_))) for g_, d in zip(Q["a4"]["gauche"], Q["a4"]["droite"])), "a4 : chaque nombre associé à sa décomposition")
V.ok(all(prod(f_) == n and all(sp.isprime(x) for x in f_) for n, f_ in DN["a4"])
     and [n for n, _ in DN["a4"]] == [int(val(g_)) for g_ in Q["a4"]["gauche"]], "a4 : tableau de la figure = énoncé")
V.ok(prod((2, 7, 7)) == 98 and prod((2, 2, 7)) == 28, "a4 : erreur fréquente 2 × 7² = 98 ≠ 2² × 7 = 28")
V.cle(Q["a5"], [not sp.isprime(1), sp.isprime(87), [p for p in sp.primerange(2, 1000) if p % 2 == 0] == [2],
                all(sp.isprime(k) for k in range(3, 100, 2)), all(89 % p for p in (2, 3, 5, 7)) and 11 * 11 > 89 and sp.isprime(89)])
V.ok(87 == 3 * 29 and 9 == 3 * 3, "a5 : contre-exemples 87 = 3 × 29 et 9 = 3 × 3")

# ====================================================================== quiz 2
V.titre("Quiz 2 : fractions égales, irréductibles, comparaison")
V.cle(Q["b1"], [val(c) == Fr(6, 11) for c in Q["b1"]["choix"]])
V.ok([val(c) for c in Q["b1"]["choix"][1:]] == [Fr(6 + 2, 11 + 2), Fr(6 + 6, 11 + 6), Fr(6, 11 * 2)], "b1 : leurres +2 et +6 aux deux termes, ×2 en bas seulement")
V.ok(DN["b1"] == {"haut": (6, 11), "bas": (18, 33)}, "b1 : barres 6/11 et 18/33")
V.vf(Q["b2"], Fr(65, 143) == Fr(5, 11))
V.ok(sp.factorint(65) == {5: 1, 13: 1} and sp.factorint(143) == {11: 1, 13: 1} and 65 * 11 == 143 * 5 == 715, "b2 : 65 = 5 × 13 ; 143 = 11 × 13 ; 715")
V.saisies(Q["b3"], sp.Integer(gcd(156, 228)))
V.ok(gcd(156, 228) == 12 and Fr(156, 228) == Fr(13, 19) and sp.factorint(156) == {2: 2, 3: 1, 13: 1} and sp.factorint(228) == {2: 2, 3: 1, 19: 1},
     "b3 : 156 = 2² × 3 × 13, 228 = 2² × 3 × 19, on divise par 12")
V.ok(all(156 % int(r) == 0 and 228 % int(r) == 0 and gcd(156 // int(r), 228 // int(r)) > 1 for r in Q["b3"]["refusees"]),
     "b3 : refusés 2, 4, 6 : diviseurs communs qui laissent une fraction simplifiable")
V.cle(Q["b4"], [Fr(-17, 30) < Fr(-11, 20), Fr(-11, 20) < Fr(-17, 30), Fr(-11, 20) == Fr(-17, 30), False])
V.ok(Fr(11, 20) == Fr(33, 60) and Fr(17, 30) == Fr(34, 60) and DN["b4"] == {"vert": -34, "bleu": -33, "den": 60}, "b4 : −34/60 < −33/60 ; droite en soixantièmes")
V.cle(Q["b5"], [Fr(5, 9) == Fr(25, 45) and Fr(8, 15) == Fr(24, 45), Fr(5, 9) < Fr(8, 15), Fr(5, 9) > Fr(8, 15),
                -Fr(5, 9) > -Fr(8, 15), -Fr(5, 9) < -Fr(8, 15)])
V.ok(DN["b5"] == {"positifs": (24, 25), "negatifs": (-25, -24), "den": 45}, "b5 : droites en quarante-cinquièmes")

# ====================================================================== quiz 3
V.titre("Quiz 3 : opérations et problèmes")
c1 = Fr(7, 30) + Fr(2, 15)
V.cle(Q["c1"], [val(c) == c1 for c in Q["c1"]["choix"]])
V.ok(c1 == Fr(11, 30) and [val(c) for c in Q["c1"]["choix"][1:]] == [Fr(7 + 2, 30 + 15), Fr(7 + 2, 30), Fr(11, 15)],
     "c1 : 11/30 ; leurres 9/45, 9/30 (2/15 non transformé), 11/15")
V.ok(DN["c1"] == {"parts": 30, "lignes": (7, 4, 11)}, "c1 : barres 7/30 + 4/30 = 11/30")
V.vf(Q["c2"], Fr(-3, 11) * Fr(3, 11) == 1)
V.ok(Fr(-3, 11) * Fr(-11, 3) == 1 and Fr(-3, 11) + Fr(3, 11) == 0, "c2 : inverse −11/3, opposé 3/11")
c3 = Fr(5, 14) - Fr(4, 21)
V.saisies(Q["c3"], sp.Rational(c3.numerator, c3.denominator))
V.ok(c3 == Fr(1, 6) and [Fr(r) for r in Q["c3"]["refusees"]] == [Fr(5 - 4, 21 - 14), Fr(5 - 4, 14 - 21), Fr(5 + 4, 14 + 21)],
     "c3 : 1/6 ; refusés 1/7, −1/7 (soustraction terme à terme), 9/35")
e4 = Q["c4"]["etapes"]
V.ok(all(ev(t.split("=")[1]) == sp.Rational(-6, 5) for t in e4) and ev(r"-\dfrac{9}{14} \div \dfrac{15}{28}") == sp.Rational(-6, 5),
     "c4 : chaque étape vaut −6/5")
T = 144
matin = Fr(5, 12) * T
apres = Fr(2, 3) * (T - matin)
V.cle(Q["c5"], [matin == 60, 1 - Fr(5, 12) - Fr(2, 3) == (T - matin - apres) / T, apres == 56, apres == 96,
                (T - matin - apres) / T == Fr(7, 36)])
V.ok(T - matin - apres == 28 and Fr(1, 3) * Fr(7, 12) == Fr(7, 36) and 1 - Fr(5, 12) - Fr(2, 3) < 0, "c5 : 60, 56, reste 28 = 7/36 ; 1 − 5/12 − 2/3 < 0")
V.ok(DN["c5"] == {"total": 144, "parts": 12, "matin": 5, "zoom": (3, 2, 28)} and 12 * 12 == T, "c5 : barre 12 parts de 12, reste en 3 parts de 28")

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
