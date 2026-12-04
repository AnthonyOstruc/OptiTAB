# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Procédés sommatoires discrets » (MPSI, notion 476).

Sommes recalculées avec sympy (summation, limites, équivalents) et en fractions exactes (sommes partielles, produits
de Cauchy, familles doubles) ; restes de séries alternées encadrés et comparés aux valeurs exactes ; affirmations
générales réfutées par un contre-exemple explicite, vérifié numériquement ; pour les questions « associer »,
l'unicité de l'appariement est contrôlée (une seule bijection possible) ; choix, paires et étapes relus dans
l'ordre ; valeurs des figures relues dans POINTS ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import cmath
import itertools
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS, FM = V.Q, V.FIG, V.FIGM.POINTS, V.FIGM
EXO = V.QUIZ["quiz"][3]
EQ = {q["id"]: q for q in EXO["questions"]}
BS = chr(92)
R = sp.Rational
n, k, p, q, t, N = sp.symbols("n k p q t N", positive=True, integer=False)
ni = sp.symbols("ni", integer=True, positive=True)
oo = sp.oo


def textes(code):
    return [s.replace("\\strut ", "") for s in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


def norm(s):
    s = s.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace(BS + "tfrac", BS + "frac").replace("$", "").replace("’", "'")
    for p_, q_ in ((BS + "leqslant", BS + "le"), (BS + "geqslant", BS + "ge"), (BS + "gt", ">"), (BS + "lt", "<"),
                   (BS + "left", ""), (BS + "right", ""), (BS + ",", ""), (BS + ";", ""), (BS + " ", ""),
                   (BS + "displaystyle", ""), (BS + "limits", ""), (BS + "bigl", ""), (BS + "bigr", ""), (BS + "big", ""),
                   (BS + "Big", ""), (BS + "operatorname", "")):
        s = s.replace(p_, q_)
    return re.sub(r"\s+", "", s)


def nombre(s):
    t_ = norm(s)
    m = re.fullmatch(r"(-?)\\frac\{(\d+)\}\{(\d+)\}", t_)
    if m:
        return (-1 if m.group(1) else 1) * R(int(m.group(2)), int(m.group(3)))
    if t_ == "\\mathrm{e}^{1/3}":
        return sp.exp(R(1, 3))
    return R(t_)


def somme(expr, a=0):
    return sp.simplify(sp.summation(expr.subs(n, ni), (ni, a, oo)))


def appariements(applicable):
    """Nombre de bijections gauche -> droite compatibles avec la matrice applicable[i][j]."""
    m = len(applicable)
    return sum(all(applicable[i][s[i]] for i in range(m)) for s in itertools.permutations(range(m)))


def psum(f, a, b):
    return sum(f(j) for j in range(a, b + 1))


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q_["explication"] for q_ in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q_["explication"]) and "\n2. **" in q_["explication"] and "\n3. **" in q_["explication"]
         for q_ in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure" in q_["explication"] or "figure)" in q_["explication"] for q_ in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all(q_.get("figure_corrige") in FIG for q_ in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
V.ok(all("::: resultat\nJustes : " in q_["explication"] for q_ in V.QUESTIONS if q_["type"] == "multi"),
     "questions à cocher : le résultat nomme les affirmations justes par leur contenu (« Justes : … »)")
rang_re = re.compile(r"(la|le) (1re|1er|2e|3e|4e|5e)( |,|\.)|choix [A-E]\b|(première|deuxième|seconde|troisième|"
                     r"quatrième|cinquième|dernière) (affirmation|proposition|réponse|égalité|ligne|fraction|suite|fonction|"
                     r"famille|partie|couple|vecteur|système|matrice|permutation|colonne|somme|inégalité|variable|loi|"
                     r"expression|justification|forme|série)|\*\*(Le|La) dernier", re.I)
V.ok(not [q_["id"] for q_ in V.QUESTIONS if rang_re.search(q_["explication"] + q_["enonce"] + " ".join(q_.get("choix", [])))],
     "aucun choix cité par son rang, ni dans les corrigés ni dans les autres choix (les choix sont mélangés à l'affichage)")
V.ok(not [q_["id"] for q_ in V.QUESTIONS for e_ in q_.get("etapes", []) if not e_.endswith(".$")],
     "étapes d'ordre : le point final est dans la formule (pas de point seul en début de ligne)")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_477.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_415.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI", "VII")
P7 = V.QUIZ["parties"]
V.ok(len(P7) == 7 and all(f"## {r}. {p_}" in cours for r, p_ in zip(romains, P7)) and "## VIII." not in cours,
     "parties = titres du cours (I à VII)")
QZ = V.QUIZ["quiz"][:3]
V.ok([bl["parties"] for bl in QZ] == [P7[0:2], P7[2:4], P7[4:7]], "les trois quiz se partagent les sept parties (2 + 2 + 3)")
V.ok([bl["duree"] for bl in QZ] == [8, 8, 9], "durées : 8 min pour deux parties, 9 min pour trois")
for bl in QZ:
    types = [q_["type"] for q_ in bl["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {bl['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q_["niveau"][0] for q_ in bl["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {bl['titre']} » : Découverte → Entraînement → Approfondissement")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == P7, "l'épreuve porte sur les sept parties")
V.ok(len(EXO["questions"]) == 8 and {q_["partie"] for q_ in EXO["questions"]} == set(P7),
     "l'épreuve a 8 questions qui couvrent les sept parties")
V.ok([q_["niveau"][0] for q_ in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] <= 30 and not EXO.get("contexte_figure"), "épreuve : 30 min au plus ; pas de figure de contexte (aucune réponse dévoilée)")
V.ok("{" not in EXO["titre"] and "^" not in EXO["titre"] and "$" not in EXO["titre"], "titre de l'épreuve en texte simple (pas de formule brute)")
vfs = [q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf"]
V.ok(vfs.count(True) >= 2 and vfs.count(False) >= 2, "vrai-faux : réponses vraies et fausses mêlées")

# --- données absentes des sources
enonces = " ".join(q_["enonce"] + " " + " ".join(q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", []) + q_.get("etapes", []))
                   for q_ in V.QUESTIONS) + " " + EXO["contexte"]
tout_txt = enonces + " ".join(q_["explication"] for q_ in V.QUESTIONS)
DONNEES = [
    r"\frac{2^n + (-1)^n}{5^n}", r"\sqrt[3]{n + 1} - \sqrt[3]{n}", r"\frac{1}{n(n + 3)}", r"\frac{n + 1}{n^3 + 2}",
    r"\frac{1}{\sqrt{n} + 3}", r"\frac{3 + \sin n}{n^2}", r"\frac{n}{2n + 7}", r"\frac{1}{\sqrt{n(n + 2)}}", r"\frac{1}{k^4}",
    r"\frac{1}{\sqrt[3]{k}}", r"\frac{\cos(3n)}{n^2 + 1}", r"\frac{i^n}{n}", r"\frac{(-1)^n n}{n + 1}", r"\frac{(-1)^n}{2n + 1}",
    r"\frac{\mathrm{e}^{in}}{n\sqrt{n}}", r"\frac{(-1)^n}{n^3}", r"\frac{\sqrt{n}}{n + 4}", r"\frac{1}{3^p\,4^q}",
    r"\frac{1}{p\,q^2}", r"\left(-\frac{1}{2}\right)^k \left(\frac{1}{4}\right)^{n-k}", r"\frac{n^2 + 1}{2n^2 + 3}",
    r"\frac{1}{\sqrt{n}} - \frac{1}{\sqrt{n + 1}}", r"\frac{(\ln n)^2}{n^{3/2}}", r"\frac{(-1)^n}{\sqrt[3]{n}}", r"\frac{1}{p^2q^2}",
    r"u_n = \frac{n}{3^n}", r"\frac{n + 1}{3^n}", r"\frac{1}{3^n\,n!}", r"n\left(\frac{i}{3}\right)^n", r"\frac{3^n}{n^2}",
    r"\frac{\sin n}{3^n}", r"\frac{n}{3^n + n}", r"\frac{n^2}{3^n}",
]
absentes = [d for d in DONNEES if norm(d) not in norm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if norm(d) in norm(tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = [r"\sqrt{n + 1} - \sqrt{n}", r"\cos^2 n", r"n^{1 + 1/n}", r"\frac{(-1)^n}{\ln n}", r"(p + q)^2", r"\frac{1}{k^3}",
        r"\frac{(-1)^n}{\sqrt{n}}", r"2 + \cos n"]
manq = [d for d in deja if norm(d) not in norm(tout)]
V.ok(not manq and not [d for d in deja if norm(d) in norm(tout_txt)],
     f"exemples relevés dans les sources (√(n + 1) − √n, cos² n, n^(1 + 1/n), (−1)ⁿ/ln n, (p + q)², 1/k³, (−1)ⁿ/√n, "
     f"2 + cos n) : aucun n'est repris {manq}")

# ================================================================ quiz 1
V.titre("Quiz 1 : séries numériques et séries à termes positifs")
S1 = somme((R(2, 5)) ** n + (R(-1, 5)) ** n)
c_a1 = [nombre(c) for c in Q["a1"]["choix"][:3]]
V.cle(Q["a1"], [c == S1 for c in c_a1] + [False])
V.ok(S1 == R(5, 2) and c_a1[1] == somme(R(2, 5) ** n) == R(5, 3) and c_a1[2] == R(5, 3) + 1 / (1 - R(1, 5))
     and "diverge" in Q["a1"]["choix"][3] and POINTS["a1"][:2] == (Fr(5, 3), Fr(5, 6))
     and all(a < b for a, b in zip(POINTS["a1"][2], POINTS["a1"][2][1:])) and abs(POINTS["a1"][2][-1] - Fr(5, 2)) < Fr(1, 100),
     "a1 : 5/3 + 5/6 = 5/2 ; 5/3 = une seule des deux séries, 35/12 = raison −1/5 prise pour 1/5 ; la série converge ; "
     "sommes partielles croissantes vers 5/2 (figure)")
SN_a2 = [psum(lambda j: (j + 1) ** (1 / 3) - j ** (1 / 3), 1, M) for M in (1, 10, 100, 1000)]
V.vf(Q["a2"], False)
V.ok(all(abs(s_ - ((M + 1) ** (1 / 3) - 1)) < 1e-9 for s_, M in zip(SN_a2, (1, 10, 100, 1000)))
     and sp.limit((n + 1) ** R(1, 3) - n ** R(1, 3), n, oo) == 0
     and sp.limit(((n + 1) ** R(1, 3) - n ** R(1, 3)) * 3 * n ** R(2, 3), n, oo) == 1
     and sp.limit((N + 1) ** R(1, 3) - 1, N, oo) == oo and abs(POINTS["a2"][0] - (21 ** (1 / 3) - 1)) < 1e-9,
     "a2 : S_N = ∛(N + 1) − 1 (télescopage vérifié) → +∞ ; terme ∼ 1/(3n^{2/3}) → 0 : la série diverge (Faux) ; figure")
S3 = somme(1 / (n * (n + 3)), 1)
V.saisies(Q["a3"], S3)
V.ok(S3 == R(11, 18) and sp.apart(1 / (n * (n + 3))) == R(1, 3) / n - R(1, 3) / (n + 3)
     and POINTS["a3"][0] == Fr(11, 18) and abs(POINTS["a3"][1] - 11 / 18) < 1e-3,
     "a3 : 1/(n(n + 3)) = (1/3)(1/n − 1/(n + 3)), somme 11/18 ; 11/6, 1/3, 1/4 refusés ; tableau")
ser4 = [(n + 1) / (n ** 3 + 2), 1 / (sp.sqrt(n) + 3), (3 + sp.sin(n)) / n ** 2, n / (2 * n + 7)]
g4 = [norm(x) for x in Q["a4"]["gauche"]]
V.ok(g4 == [norm(r"\frac{n + 1}{n^3 + 2}"), norm(r"\frac{1}{\sqrt{n} + 3}"), norm(r"\frac{3 + \sin n}{n^2}"), norm(r"\frac{n}{2n + 7}")],
     "a4 : séries de gauche relues")
n2u3 = [float(j ** 2 * (3 + math.sin(j)) / j ** 2) for j in range(1, 400)]
equiv_n2 = [sp.limit(n ** 2 * s_, n, oo) == 1 if i != 2 else False for i, s_ in enumerate(ser4)]
equiv_rac = [sp.limit(sp.sqrt(n) * s_, n, oo) == 1 if i != 2 else False for i, s_ in enumerate(ser4)]
borne4 = [all(0 <= float(s_.subs(n, j)) <= 4 / j ** 2 + 1e-15 for j in range(1, 2000)) for s_ in ser4]
gross = [sp.limit(s_, n, oo) != 0 if i != 2 else False for i, s_ in enumerate(ser4)]
app4 = [[equiv_n2[i], equiv_rac[i], borne4[i], gross[i]] for i in range(4)]
V.ok(max(n2u3) > 3.9 and min(n2u3) < 2.1 and app4 == [[True, False, True, False], [False, True, False, False],
                                                       [False, False, True, False], [False, False, False, True]]
     and appariements(app4) == 1 and POINTS["a4"] == ("converge", "diverge", "converge", "diverge"),
     "a4 : équivalents 1/n² et 1/√n (limites), (3 + sin n)/n² entre 0 et 4/n² sans équivalent (n²u_n prend des valeurs "
     "proches de 2 et de 4), n/(2n + 7) → 1/2 ; un seul appariement possible ; tableau")
t0 = all(psum(lambda j: 1 / math.sqrt(j), 1, M) >= psum(lambda j: 1 / j, 1, M) for M in (10, 100, 1000))
s_eq1, s_eq2 = somme(1 / (n * (n + 1)), 1), somme(1 / n ** 2, 1)
t1 = sp.limit((1 / (n * (n + 1))) / (1 / n ** 2), n, oo) == 1 and s_eq1 == s_eq2
t2 = not (sp.limit(n / sp.sqrt(n * (n + 2)), n, oo) == 1)
t3 = max(psum(lambda j: Fr(1, j ** 4), 1, M) for M in (1, 2, 5, 50)) <= Fr(4, 3) and somme(1 / n ** 4, 1) <= R(4, 3)
bas = sp.integrate(t ** R(-1, 3), (t, 1, N + 1))
haut = 1 + sp.integrate(t ** R(-1, 3), (t, 1, N))
t4 = sp.limit(bas / (R(3, 2) * N ** R(2, 3)), N, oo) == 1 == sp.limit(haut / (R(3, 2) * N ** R(2, 3)), N, oo)
V.cle(Q["a5"], [t0, t1, t2, t3, t4])
V.ok(s_eq1 == 1 and s_eq2 == sp.pi ** 2 / 6 and somme(1 / n ** 4, 1) == sp.pi ** 4 / 90 and POINTS["a5"] == (Fr(4, 3), Fr(3, 2)),
     "a5 : 1/(n(n + 1)) ∼ 1/n² mais sommes 1 et π²/6 ; 1/√(n(n + 2)) ∼ 1/n diverge ; Σ1/k⁴ ≤ 4/3 (ζ(4) = π⁴/90) ; "
     "Σ k^{−1/3} encadrée par deux intégrales équivalentes à (3/2)n^{2/3} ; tableau")

# ================================================================ quiz 2
V.titre("Quiz 2 : convergence absolue et séries alternées")
mod_b1 = [all(abs(math.cos(3 * j)) / (j * j + 1) <= 1 / j ** 2 for j in range(1, 3000)),
          False, False, False]
V.cle(Q["b1"], mod_b1)
ib1 = [sum(1j ** j / j for j in range(1, M + 1)) for M in (2000, 4000)]
ab1 = [psum(lambda j: (-1) ** j / (2 * j + 1), 0, M) for M in (2000, 4000)]
V.ok(somme(1 / n ** 2, 1).is_finite and somme(1 / n, 1) == oo and sp.limit(n / (n + 1), n, oo) == 1
     and sp.limit((1 / (2 * n + 1)) / (1 / (2 * n)), n, oo) == 1 and abs(ib1[0] - ib1[1]) < 1e-3 and abs(ab1[0] - ab1[1]) < 1e-3
     and abs(ab1[1] - math.pi / 4) < 1e-3 and POINTS["b1"] == (True, False, False, False),
     "b1 : |cos(3n)|/(n² + 1) ≤ 1/n² ; iⁿ/n et (−1)ⁿ/(2n + 1) convergent (sommes partielles stables, π/4) sans "
     "convergence absolue ; (−1)ⁿn/(n + 1) diverge grossièrement ; tableau")
V.vf(Q["b2"], somme(1 / n ** R(3, 2), 1).is_finite)
Sb2 = sum(cmath.exp(1j * j) / j ** 1.5 for j in range(1, 20001))
V.ok(abs(POINTS["b2"][0] - Sb2) < 0.08 and abs(POINTS["b2"][1][0] - math.cos(1)) < 1e-12,
     "b2 : |eⁱⁿ/n^{3/2}| = 1/n^{3/2}, Riemann 3/2 > 1 ; somme de la figure proche de la somme à 20 000 termes")
Nb3 = min(M for M in range(1, 100) if Fr(1, (M + 1) ** 3) <= Fr(1, 1000))
V.saisies(Q["b3"], Nb3, 0)
Sb3 = sum(Fr((-1) ** j, j ** 3) for j in range(1, 400))
R9 = Sb3 - sum(Fr((-1) ** j, j ** 3) for j in range(1, 10))
V.ok(Nb3 == 9 and Fr(1, 9 ** 3) > Fr(1, 1000) and abs(R9) <= Fr(1, 1000) and POINTS["b3"] == 9,
     "b3 : 1/(N + 1)³ ≤ 10⁻³ ⟺ N ≥ 9 ; avec 1/N³, on trouverait 10 ; |R₉| ≤ 10⁻³ vérifié ; tableau")
fb4 = sp.sqrt(t) / (t + 4)
et_b4 = Q["b4"]["etapes"]
ab4 = [math.sqrt(j) / (j + 4) for j in range(1, 300)]
V.ok(sp.simplify(sp.diff(fb4, t) - (4 - t) / (2 * sp.sqrt(t) * (t + 4) ** 2)) == 0
     and all(a < b for a, b in zip(ab4[:3], ab4[1:4])) and all(a > b for a, b in zip(ab4[3:], ab4[4:]))
     and sp.limit(sp.sqrt(n) * sp.sqrt(n) / (n + 4), n, oo) == 1
     and [e_.split()[0] for e_ in et_b4] == ["Écrire", "Limite", "Décroissance", "Conclure"]
     and "\\dfrac{4 - t}{2\\sqrt{t}\\,(t + 4)^2} \\le 0" in et_b4[2] and "n = 4.$" in et_b4[3]
     and all(abs(a - b) < 1e-12 for a, b in zip(POINTS["b4"], ab4[:16])),
     "b4 : f'(t) = (4 − t)/(2√t (t + 4)²) ; a₁ < a₂ < a₃ < a₄ puis décroissance ; a_n ∼ 1/√n ; étapes dans l'ordre ; figure")
v5 = lambda j: (-1) ** j / j ** (1 / 3)  # noqa: E731
u5 = lambda j: v5(j) + 1 / j ** (2 / 3)  # noqa: E731
c1_ = not (sp.limit(1 + n ** R(-2, 3) / n ** R(-1, 3), n, oo) == 1
           and abs(psum(v5, 1, 20000) - psum(v5, 1, 40000)) < 0.01 and psum(u5, 1, 40000) - psum(u5, 1, 20000) > 1)
c2_ = not (abs(psum(lambda j: (-1) ** j / (j + 1), 0, 20000) - math.log(2)) < 1e-3 and somme(1 / (n + 1), 0) == oo)
alt = [somme((-1) ** n / (n + 1)), somme((-1) ** n / 2 ** n), somme((-1) ** n / (n + 1) ** 2)]
c3_ = all(0 <= x <= 1 for x in alt)
c4_ = all(sum(abs(x) for x in seq) < float("inf") and sum(x * x for x in seq) <= sum(abs(x) for x in seq)
          for seq in ([(-1) ** j / 2 ** j for j in range(60)], [math.sin(j) / j ** 2 for j in range(1, 3000)]))
V.cle(Q["b5"], [True, c1_, c2_, c3_, c4_])
V.ok(alt == [sp.log(2), R(2, 3), sp.pi ** 2 / 12] and POINTS["b5"] == (True, False, False, True, True),
     "b5 : uₙ = vₙ + n^{−2/3} ∼ vₙ = (−1)ⁿ/∛n, Σvₙ converge et Σuₙ diverge ; Σ(−1)ⁿ/(n + 1) = ln 2 sans convergence "
     "absolue ; sommes alternées ln 2, 2/3, π²/12 entre 0 et a₀ = 1 ; tableau")

# ================================================================ quiz 3
V.titre("Quiz 3 : familles sommables et choix de la méthode")
Sc1 = somme(R(1, 3) ** n) * somme(R(1, 4) ** n)
c_c1 = [nombre(c) for c in Q["c1"]["choix"]]
V.cle(Q["c1"], [c == Sc1 for c in c_c1])
V.ok(Sc1 == 2 and c_c1[1:] == [R(3, 2) + R(4, 3), somme(R(1, 12) ** n), somme(R(1, 3) ** n, 1) * somme(R(1, 4) ** n, 1)]
     and POINTS["c1"] == ([Fr(4, 3), Fr(4, 9), Fr(4, 27)], Fr(2)),
     "c1 : (3/2)(4/3) = 2 par Fubini (famille positive) ; 17/6 = somme, 12/11 = diagonale, 1/6 = indices à partir de 1 ; tableau")
ligne_c2 = sp.simplify(sp.summation(1 / (p * ni ** 2), (ni, 1, oo)))
V.vf(Q["c2"], somme(ligne_c2.subs(p, n), 1).is_finite)
V.ok(sp.simplify(ligne_c2 - sp.pi ** 2 / (6 * p)) == 0 and somme(1 / n, 1) == oo
     and all(abs(a - math.pi ** 2 / 6 / (i + 1)) < 1e-12 for i, a in enumerate(POINTS["c2"])),
     "c2 : lignes ζ(2)/p, somme des lignes infinie : la famille n'est pas sommable (Faux) ; tableau")
cn = lambda m: sum(Fr(-1, 2) ** j * Fr(1, 4) ** (m - j) for j in range(m + 1))  # noqa: E731
Sc3 = somme((R(-1, 2)) ** n) * somme(R(1, 4) ** n)
V.saisies(Q["c3"], Sc3)
V.ok(Sc3 == R(8, 9) and abs(sum(cn(m) for m in range(80)) - Fr(8, 9)) < Fr(1, 10 ** 12)
     and POINTS["c3"][0] == [cn(m) for m in range(6)] and POINTS["c3"][2] == Fr(8, 9)
     and somme(R(1, 2) ** n) * somme(R(1, 4) ** n) == R(8, 3) and R(2, 3) + R(4, 3) == 2,
     "c3 : produit de Cauchy (2/3)(4/3) = 8/9, confirmé par 80 termes exacts ; 8/3 = signe oublié, 2 = somme ; tableau")
ser_c4 = [(n ** 2 + 1) / (2 * n ** 2 + 3), 1 / sp.sqrt(n) - 1 / sp.sqrt(n + 1), sp.log(n) ** 2 / n ** R(3, 2), (-1) ** n / n ** R(1, 3)]
SN_tel = sp.simplify(sp.summation(1 / sp.sqrt(ni) - 1 / sp.sqrt(ni + 1), (ni, 1, N)))
som_ln = psum(lambda j: math.log(j) ** 2 / j ** 1.5, 2, 20000)
grossC = [True, False, False, False]
telC = [False, sp.limit(SN_tel, N, oo) == 1, False, False]
regle = [sp.limit(n ** R(5, 4) * ser_c4[0], n, oo) == 0, sp.limit(n ** R(5, 4) * ser_c4[1], n, oo) == 0,
         sp.limit(n ** R(5, 4) * ser_c4[2], n, oo) == 0, False]
altC = [False, False, False, somme(1 / n, 1) == oo and all(1 / j ** (1 / 3) >= 1 / j for j in range(1, 500)) and all(1 / j ** (1 / 3) > 1 / (j + 1) ** (1 / 3) for j in range(1, 500))]
app_c4 = [[grossC[i], telC[i], regle[i], altC[i]] for i in range(4)]
V.ok(sp.limit(ser_c4[0], n, oo) == R(1, 2) and som_ln > 1 and app_c4 == [[True, False, False, False], [False, True, True, False],
                                                                        [False, False, True, False], [False, False, False, True]]
     and appariements(app_c4) == 1 and POINTS["c4"] == (Fr(1, 2), 1),
     "c4 : limite 1/2 ; S_N = 1 − 1/√(N + 1) → 1 ; n^{5/4}(ln n)²/n^{3/2} → 0 (somme > 1, donc pas 1) ; (−1)ⁿ/∛n alternée "
     "sans convergence absolue ; un seul appariement possible ; tableau")
u_c5 = lambda a, b: 1 if b == a else (-1 if b == a + 1 else 0)  # noqa: E731
lignes_c5 = [sum(u_c5(a, b) for b in range(a + 3)) for a in range(30)]
colonnes_c5 = [sum(u_c5(a, b) for a in range(b + 1)) for b in range(30)]
f0 = not (all(x == 0 for x in lignes_c5) and sum(colonnes_c5) == 1 and sum(abs(u_c5(a, b)) for a in range(30) for b in range(31)) == 60)
f2 = sp.simplify(somme(1 / n ** 2, 1) ** 2 - sp.pi ** 4 / 36) == 0
an = lambda j: (-1) ** j / (j + 1) ** (1 / 3)  # noqa: E731
cc = [sum(an(j) * an(m - j) for j in range(m + 1)) for m in range(301)]
f3 = not (all(abs(cc[m]) >= (m + 1) * (2 / (m + 2)) ** (2 / 3) - 1e-12 for m in range(301)) and abs(cc[300]) > 5)
perm = [(-1) ** j / 2 ** j for j in range(80)]
perm2 = [perm[j ^ 1] for j in range(80)]
f4 = abs(sum(perm) - sum(perm2)) < 1e-15 and abs(sum(perm) - 2 / 3) < 1e-15
V.cle(Q["c5"], [f0, True, f2, f3, f4])
V.ok(colonnes_c5[0] == 1 and all(x == 0 for x in colonnes_c5[1:]) and POINTS["c5"] == ([1, 0, 0, 0], [0, 0, 0, 0]),
     "c5 : contre-exemple de Fubini (lignes de somme 0, colonnes 1 puis 0, Σ|u| infinie) ; (ζ(2))² = π⁴/36 ; produit de "
     "Cauchy de (−1)ⁿ/∛(n + 1) : |cₙ| ≥ (n + 1)(2/(n + 2))^{2/3}, |c₃₀₀| > 5 ; permutation sans effet sur une famille sommable ; tableau")

# ================================================================ épreuve
V.titre("Épreuve : autour de la raison un tiers")
Sx1 = somme(R(1, 3) ** n, 2)
c_x1 = [nombre(c) for c in EQ["x1"]["choix"]]
V.cle(EQ["x1"], [c == Sx1 for c in c_x1])
V.ok(Sx1 == R(1, 6) and c_x1[1:] == [somme(R(1, 3) ** n), somme(R(1, 3) ** n, 1), R(1, 9)] and R(3, 2) - 1 - R(1, 3) == Sx1
     and POINTS["x1"] == (Fr(1, 6), Fr(3, 2)),
     "x1 : (1/9)/(2/3) = 1/6 = 3/2 − 1 − 1/3 ; 3/2 et 1/2 = mauvais premier indice ; bâtons")
V.vf(EQ["x2"], sp.limit(n ** 3 / 3 ** n, n, oo) == 0 and somme(1 / n ** 2, 1).is_finite)
V.ok(POINTS["x2"] == [Fr(j ** 3, 3 ** j) for j in range(1, 13)] and max(POINTS["x2"]) == 1 == POINTS["x2"][2]
     and all(Fr(j, 3 ** j) >= Fr(1, 3 ** j) for j in range(1, 50)),
     "x2 : n³/3ⁿ → 0 (maximum 1 en n = 3) ; minoration par 1/3ⁿ inopérante ; figure")
Sx3 = somme(n / 3 ** n, 1)
V.saisies(EQ["x3"], Sx3)
cols3 = [somme(R(1, 3) ** n, j) for j in range(1, 5)]
V.ok(Sx3 == R(3, 4) == R(3, 2) * somme(R(1, 3) ** n, 1) and cols3 == [R(1, 2), R(1, 6), R(1, 18), R(1, 54)]
     and POINTS["x3"][0] == [Fr(1, 2), Fr(1, 6), Fr(1, 18), Fr(1, 54)] and abs(POINTS["x3"][1] - Fr(3, 4)) < Fr(1, 10 ** 20),
     "x3 : Σ n/3ⁿ = 3/4 par sommation par paquets (colonnes (3/2)/3^k) et par sympy ; 1/2, 9/4, 3/2 refusés ; tableau")
v_x4 = [somme(R(1, 3) ** n), somme(R(2, 3) ** n), somme((n + 1) / 3 ** n), somme(1 / (3 ** n * sp.factorial(n)))]
cauchy = all(sum(Fr(1, 3 ** j) * Fr(1, 3 ** (m - j)) for j in range(m + 1)) == Fr(m + 1, 3 ** m) for m in range(15))
V.ok([nombre(d) for d in EQ["x4"]["droite"]] == v_x4 == [R(3, 2), 3, R(9, 4), sp.exp(R(1, 3))] and cauchy
     and POINTS["x4"][:3] == (Fr(3, 2), Fr(3), Fr(9, 4)) and abs(POINTS["x4"][3] - math.exp(1 / 3)) < 1e-15,
     "x4 : 3/2, 3, 9/4 = (3/2)² (produit de Cauchy, cₙ = (n + 1)/3ⁿ vérifié), e^{1/3} (paires dans l'ordre) ; tableau")
uu = lambda j: Fr(j, 3 ** j)  # noqa: E731
Sx5 = Fr(-1, 3) / (1 - Fr(-1, 3)) ** 2
S3x5 = sum((-1) ** j * uu(j) for j in range(1, 4))
R3 = Sx5 - S3x5
verites_x5 = [0 <= R3 <= Fr(4, 81), Fr(-4, 81) <= R3 <= 0, 0 <= R3 <= Fr(5, 243), R3 >= Fr(4, 81)]
V.cle(EQ["x5"], verites_x5)
V.ok(Sx5 == Fr(-3, 16) and abs(sum((-1) ** j * uu(j) for j in range(1, 400)) - Sx5) < Fr(1, 10 ** 100)
     and S3x5 == Fr(-2, 9) and R3 == Fr(5, 144) and uu(4) == Fr(4, 81) and uu(5) == Fr(5, 243)
     and all(uu(j + 1) <= uu(j) for j in range(1, 100)) and POINTS["x5"] == (Fr(-3, 16), Fr(-2, 9), Fr(-14, 81), Fr(5, 144)),
     "x5 : S = −3/16, S₃ = −2/9, R₃ = 5/144 ∈ [0 ; 4/81] (signe et majoration du premier terme négligé, u₄) ; "
     "5/243 = u₅ ne majore pas ; droite graduée")
z = sp.I / 3
Sx6 = sp.simplify(z / (1 - z) ** 2)
Sx6num = sum((1j / 3) ** j * j for j in range(1, 200))
v_x6 = [False,                                              # z = −1/3 : Σ|n zⁿ| = Σ n/3ⁿ converge
        somme(n / 3 ** n, 1).is_finite,
        False,                                              # |z| = 1 : |n zⁿ| = n
        sp.Abs(Sx6) <= R(3, 4),
        sp.simplify(Sx6 - (R(-9, 50) + R(6, 25) * sp.I)) == 0]
V.cle(EQ["x6"], v_x6)
V.ok(abs(complex(Sx6) - Sx6num) < 1e-12 and sp.Abs(Sx6) == R(3, 10) and sp.simplify(3 * sp.I / (8 - 6 * sp.I) - Sx6) == 0
     and abs(POINTS["x6"][0] - Sx6num) < 1e-12,
     "x6 : Σ n(i/3)ⁿ = z/(1 − z)² = −9/50 + 6i/25 (contrôlé par 200 termes), module 3/10 ≤ 3/4 ; convergence absolue "
     "pour |z| = 1/3, divergence grossière pour |z| = 1 ; figure")
v_x7 = [False,
        sp.limit(3 ** n / n ** 2, n, oo) == oo,
        all(abs(math.sin(j)) / 3 ** j <= 1 / 3 ** j for j in range(200)),
        not (somme(n / 3 ** n, 1).is_finite and somme(1 / n, 1) == oo),
        sp.limit((n / (3 ** n + n)) / (n / 3 ** n), n, oo) == 1]
V.cle(EQ["x7"], v_x7)
V.ok(somme(n / 3 ** n, 1) == R(3, 4) and POINTS["x7"] == (False, True, True, False, True),
     "x7 : Σ(−1)ⁿn/3ⁿ converge absolument (pas besoin du théorème des séries alternées) ; 3ⁿ/n² → +∞ ; |sin n|/3ⁿ ≤ 1/3ⁿ ; "
     "convergente + divergente diverge ; n/(3ⁿ + n) ∼ n/3ⁿ ; tableau")
Sx8 = somme(n ** 2 / 3 ** n, 1)
V.saisies(EQ["x8"], Sx8)
V.ok(Sx8 == R(3, 2) == R(3, 2) * (2 * R(3, 4) - R(1, 2))
     and POINTS["x8"][0] == [(2 * j - 1) * Fr(3, 2) / 3 ** j for j in range(1, 5)] and abs(POINTS["x8"][1] - 1.5) < 1e-12
     and abs(POINTS["x8"][2] - Fr(3, 2)) < Fr(1, 10 ** 20) and Fr(1, 3) + Fr(4, 9) + Fr(9, 27) + Fr(16, 81) > Fr(13, 10),
     "x8 : Σ n²/3ⁿ = (3/2)(2 × 3/4 − 1/2) = 3/2 par paquets et par sympy ; contrôle numérique du corrigé (> 1,3) ; tableau")

# ================================================================ figures
V.titre("Figures")
larg = [nom for nom, code in FIG.items() for s in textes(code) if "\\lt" in s or "\\gt" in s]
V.ok(not larg, f"aucune commande \\lt ou \\gt dans les figures (inconnues de LaTeX) {larg}")
V.ok(sorted(FIG) == sorted(f"{q_['id']}_corrige" for q_ in V.QUESTIONS), f"{len(FIG)} figures : un corrigé par question")

V.fin()
