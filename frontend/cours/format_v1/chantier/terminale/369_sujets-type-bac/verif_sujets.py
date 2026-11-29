# -*- coding: utf-8 -*-
"""Vérification des sujets type bac 02 à 06 de la notion 369 (Terminale).

    python verif_sujets.py            (écrit aussi verif_sujets_log.txt)

Chaque valeur du corrigé est RECALCULÉE ici (sympy, math.comb), jamais recopiée ; le barème est relu
dans le texte du corrigé et additionné (exercice par exercice, puis 18 + 2 de langue = 20) ;
les fonctions Python des corrigés sont extraites du texte et exécutées.
Le sujet 01 est contrôlé par verif_bac.py.
"""
import re
import sys
import math
from math import comb, exp, log, sqrt, acos, degrees
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
LOG = []
NB = [0, 0]


def ok(cond, msg):
    NB[0] += 1
    if not cond:
        NB[1] += 1
    LOG.append(("OK  " if cond else "ERREUR ") + msg)


def arr(x, n):
    return round(float(x) + 0.0, n)


def fr(x, n):
    """Écriture française du texte : 0.358 → « 0{,}358 »."""
    return f"{x:.{n}f}".replace(".", "{,}")


x, t, C = sp.symbols("x t C", real=True)
TXT = (ICI / "exercices.txt").read_text(encoding="utf-8")
BLOCS = {re.search(r"^Id: (\S+)", b, re.M).group(1): b for b in TXT.split("\n===\n") if re.search(r"^Id: ", b, re.M)}
sys.path.insert(0, str(ICI / "figures"))
import figures as FIG  # noqa: E402


def sujet(num):
    """Bloc du sujet « Sujet NN » (Id en ligne ou nouveau-N)."""
    for b in BLOCS.values():
        if re.search(rf"^=== Type bac - Sujet {num:02d} :", b, re.M):
            return b
    raise KeyError(num)


def parties(bloc):
    en = bloc.split("Énoncé:")[1].split("Étapes:")[0]
    et = bloc.split("Étapes:")[1].split("Solution:")[0]
    so = bloc.split("Solution:")[1]
    return en, et, so


def bareme(bloc, attendus):
    """Relit « ::: point Barème » question par question, additionne par exercice et compare au tableau."""
    en, et, _ = parties(bloc)
    tableau = [int(v) for v in re.findall(r"^\| Exercice \d \| [^|]+\| \$(\d+)\$ \|$", en, re.M)]
    ok(tableau == attendus, f"tableau des points de l'énoncé {tableau} = {attendus}")
    ok(re.search(r"^\| Langue \| [^|]+\| \$2\$ \|$", en, re.M) is not None and sum(attendus) == 18, "18 points + 2 de langue = 20")
    exos = re.split(r"^## Exercice \d+ : ", et, flags=re.M)[1:]
    ok(len(exos) == len(attendus), f"{len(exos)} exercices dans le corrigé")
    for k, (ex, pts) in enumerate(zip(exos, attendus), 1):
        ok(re.match(rf"[^\n]*\({pts} points\)", ex) is not None, f"exercice {k} : titre « ({pts} points) »")
        ok(re.search(rf"^## Exercice {k} : [^\n]*\({pts} points\)$", en, re.M) is not None, f"exercice {k} : énoncé « ({pts} points) »")
        qs = re.split(r"^## Question \d+ : ", ex, flags=re.M)[1:]
        total = 0.0
        for j, q in enumerate(qs, 1):
            m = re.search(r"::: point Barème\n\$(\d+(?:\{,\}\d+)?)\$ point", q)
            ok(m is not None, f"exercice {k} Q{j} : barème présent")
            if m:
                v = float(m.group(1).replace("{,}", "."))
                total += v
                # détail entre parenthèses : la somme des sous-points doit redonner le total de la question
                det = re.search(r"::: point Barème\n[^\n]*?point : ([^\n]*)\.", q)
                if det:
                    sous = [float(s.replace("{,}", ".")) for s in re.findall(r"\$(\d+(?:\{,\}\d+)?)\$", det.group(1))]
                    ok(abs(sum(sous) - v) < 1e-9, f"exercice {k} Q{j} : détail {sous} = {v}")
        ok(abs(total - pts) < 1e-9, f"exercice {k} : barème des questions = {total} (attendu {pts})")


def dans(bloc, *morceaux):
    for m in morceaux:
        ok(m in bloc, f"texte : « {m} »")


def python_du_corrige(bloc, nom):
    # fonction complétée du corrigé si elle y est, sinon fonction donnée dans l'énoncé
    en, et, _ = parties(bloc)
    m = re.search(rf"```python\n((?:from [^\n]*\n\n)?def {nom}\(.*?)```", et, re.S) or \
        re.search(rf"```python\n((?:from [^\n]*\n\n)?def {nom}\(.*?)```", en, re.S)
    code = m.group(1)
    esp = {}
    exec(code, esp)
    return esp[nom], code


# =========================================================================== SUJET 02
LOG.append("======== SUJET 02")
B = sujet(2)
EN, ET, SO = parties(B)
bareme(B, [5, 4, 4, 5])

LOG.append("== Exercice 1 : probabilités, sommes de variables")
pA, pAC, pBC = sp.Rational(6, 10), sp.Rational(9, 10), sp.Rational(75, 100)
pAinterC, pBinterC = pA * pAC, (1 - pA) * pBC
pC = pAinterC + pBinterC
ok(pAinterC == sp.Rational(54, 100) and pBinterC == sp.Rational(3, 10) and pC == sp.Rational(84, 100), "P(A∩C) = 0,54 ; P(B∩C) = 0,3 ; P(C) = 0,84")
ok(pA * (1 - pAC) == sp.Rational(6, 100) and (1 - pA) * (1 - pBC) == sp.Rational(1, 10), "feuilles 0,06 et 0,1")
ok(sp.Rational(825, 1000) == (pAC + pBC) / 2 and (pAC + pBC) / 2 != pC, "piège de la moyenne simple : 0,825 ≠ 0,84")
pCB = pBinterC / pC
ok(pCB == sp.Rational(5, 14) and arr(pCB, 3) == 0.357, f"P_C(B) = 5/14 ≈ {float(pCB):.5f}")
p = float(1 - pC)
ok(abs(p - 0.16) < 1e-15, "p = 0,16")
L20 = [comb(20, k) * p ** k * (1 - p) ** (20 - k) for k in range(21)]
ok([fr(v, 4) for v in L20[:3]] == ["0{,}0306", "0{,}1165", "0{,}2109"], f"P(X = 0, 1, 2) = {[round(v, 5) for v in L20[:3]]}")
dans(ET, r"0{,}030\,6", r"0{,}116\,5", r"0{,}210\,9")
p2 = sum(L20[:3])
ok(fr(p2, 3) == "0{,}358" and fr(1 - p2, 3) == "0{,}642", f"P(X ≤ 2) ≈ {p2:.5f} ; P(X ≥ 3) ≈ {1 - p2:.5f}")
ok(abs(20 * p - 3.2) < 1e-12, "E(X) = 3,2")
ok(4 * 180 == 720 and 4 * 10 ** 2 == 400 and sqrt(400) == 20, "E(S) = 720 ; V(S) = 400 ; σ(S) = 20")
ok(sp.Rational(400, 40 ** 2) == sp.Rational(1, 4), "Bienaymé-Tchebychev : 400/1 600 = 0,25")
ok(720 - 40 == 680 and 720 + 40 == 760, "]680 ; 760[ centré sur 720, demi-longueur 40")
nn = sp.symbols("n", positive=True)
ok(sp.solve(sp.Eq(sp.Rational(100, 1) / (nn * 4), sp.Rational(5, 100)), nn) == [500], "100/(4n) = 0,05 ⟺ n = 500")
ok(all((25 / n <= 0.05) == (n >= 500) for n in range(1, 2000)), "25/n ≤ 0,05 ⟺ n ≥ 500 (entiers 1 à 1 999)")
dans(SO, "0{,}358", "0{,}642", "3{,}2", r"\frac{5}{14} \approx 0{,}357", "n \\geqslant 500")

LOG.append("== Exercice 2 : espace")
O_, A_, B_, C_ = sp.Matrix([0, 0, 0]), sp.Matrix([3, 0, 0]), sp.Matrix([0, 6, 0]), sp.Matrix([0, 0, 2])
AB, AC = B_ - A_, C_ - A_
ok(list(AB) == [-3, 6, 0] and list(AC) == [-3, 0, 2], "AB(−3 ; 6 ; 0), AC(−3 ; 0 ; 2)")
ok(AB.cross(AC) != sp.zeros(3, 1), "AB et AC non colinéaires")
n2 = sp.Matrix([2, 1, 3])
ok(n2.dot(AB) == 0 and n2.dot(AC) == 0, "n·AB = n·AC = 0")
plan = lambda P: 2 * P[0] + P[1] + 3 * P[2] - 6  # noqa: E731
ok(plan(A_) == 0 and plan(B_) == 0 and plan(C_) == 0, "A, B, C vérifient 2x + y + 3z − 6 = 0")
tt = sp.solve(sp.Eq(plan(t * n2), 0), t)
ok(tt == [sp.Rational(3, 7)], f"t = {tt}")
H = n2 * sp.Rational(3, 7)
ok(list(H) == [sp.Rational(6, 7), sp.Rational(3, 7), sp.Rational(9, 7)] and plan(H) == 0, "H(6/7 ; 3/7 ; 9/7) dans le plan")
ok(sp.Rational(12, 7) + sp.Rational(3, 7) + sp.Rational(27, 7) == 6, "vérification 12/7 + 3/7 + 27/7 = 6")
OH = sp.sqrt(H.dot(H))
ok(sp.simplify(OH - 3 * sp.sqrt(14) / 7) == 0 and 126 == 9 * 14 and fr(float(OH), 2) == "1{,}60", f"OH = 3√14/7 ≈ {float(OH):.4f}")
ok(sp.Abs(plan(O_)) / n2.norm() == OH, "contrôle : distance de O au plan par la formule = OH")
ok(AB.dot(AC) == 9 and AB.norm() == 3 * sp.sqrt(5) and AC.norm() == sp.sqrt(13), "AB·AC = 9 ; AB = 3√5 ; AC = √13")
cosA = AB.dot(AC) / (AB.norm() * AC.norm())
ok(sp.simplify(cosA - 3 / sp.sqrt(65)) == 0 and fr(float(cosA), 3) == "0{,}372", f"cos BAC = 3/√65 ≈ {float(cosA):.5f}")
ang = degrees(acos(float(cosA)))
ok(fr(ang, 2) == "68{,}15" and fr(ang, 1) == "68{,}2", f"angle BAC ≈ {ang:.4f}°")
ok(fr(acos(float(cosA)), 2) == "1{,}19", "en radians : 1,19 (piège cité)")
V = sp.Abs(sp.Matrix.hstack(A_, B_, C_).det()) / 6
ok(V == 6 and sp.Rational(1, 3) * 9 * 2 == 6, "volume OABC = 6 (déterminant et base OAB × OC)")
aire = AB.cross(AC).norm() / 2
ok(sp.simplify(aire - 3 * sp.sqrt(14)) == 0 and sp.simplify(18 / OH - aire) == 0, "aire ABC = 3√14 = 18/OH (produit vectoriel)")
ok(fr(float(aire), 2) == "11{,}22", f"aire ≈ {float(aire):.4f}")
dans(SO, r"68{,}2°", r"3\sqrt{14} \approx 11{,}22", r"\frac{3\sqrt{14}}{7} \approx 1{,}60")

LOG.append("== Exercice 3 : suite et équation différentielle")
u = [sp.Integer(1200)]
for _ in range(40):
    u.append(sp.Rational(92, 100) * u[-1] + 120)
ok(u[1] == 1224, "u_1 = 1 224")
ok(all(sp.simplify(u[k] - (1500 - 300 * sp.Rational(92, 100) ** k)) == 0 for k in range(41)), "u_n = 1 500 − 300 × 0,92^n (n ≤ 40)")
ok(all(sp.simplify((u[k + 1] - 1500) - sp.Rational(92, 100) * (u[k] - 1500)) == 0 for k in range(40)), "v_{n+1} = 0,92 v_n")
ok(sp.Rational(92, 100) * 1500 == 1380 and 120 / sp.Rational(8, 100) == 1500, "0,92 × 1 500 = 1 380 ; 120/0,08 = 1 500")
ok(fr(float(u[21]), 1) == "1447{,}9" and fr(float(u[22]), 1) == "1452{,}1", f"u_21 ≈ {float(u[21]):.3f} ; u_22 ≈ {float(u[22]):.3f}")
dans(ET, r"u_{21} \approx 1\,447{,}9", r"u_{22} \approx 1\,452{,}1")
annee, code = python_du_corrige(B, "annee")
ok(annee(1450) == 22 == next(k for k, v in enumerate(u) if v >= 1450), "annee(1450) exécutée = 22")
ok(annee(1300) == next(k for k, v in enumerate(u) if v >= 1300), "annee(1300) cohérente avec la suite")
ok(2026 + 22 == 2048, "année 2048")
y = sp.Function("y")
sol = sp.dsolve(sp.Eq(y(t).diff(t), -sp.Rational(8, 100) * y(t) + 120), y(t), ics={y(0): 1200}).rhs
ok(sp.simplify(sol - (1500 - 300 * sp.exp(-sp.Rational(8, 100) * t))) == 0, "dsolve : f(t) = 1 500 − 300e^{−0,08t}")
gen = C * sp.exp(-sp.Rational(8, 100) * t) + 1500
ok(sp.simplify(gen.diff(t) - (-sp.Rational(8, 100) * gen + 120)) == 0, "Ce^{−0,08t} + 1 500 solution générale")
ok(sp.simplify(sol.diff(t) - 24 * sp.exp(-sp.Rational(8, 100) * t)) == 0 and sp.limit(sol, t, sp.oo) == 1500, "f' = 24e^{−0,08t} ; limite 1 500")
T = sp.solve(sp.Eq(sol, 1450), t)
ok(len(T) == 1 and sp.simplify(T[0] - sp.log(6) / sp.Rational(8, 100)) == 0 and fr(float(T[0]), 1) == "22{,}4", f"t = ln 6/0,08 ≈ {float(T[0]):.4f}")
ok(2026 + float(T[0]) < 2049, "t ≈ 22,4 : courant de l'année 2048")
ok(abs(FIG.S2_T - float(T[0])) < 1e-9 and FIG.S2_N == 22, "figures : t et n = 22 tracés = calculés")

LOG.append("== Exercice 4 : logarithme")
xp = sp.symbols("xp", positive=True)
f = (1 + sp.log(xp)) / xp
ok(sp.limit(f, xp, 0, "+") == -sp.oo and sp.limit(f, xp, sp.oo) == 0, "limites −∞ en 0 et 0 en +∞")
fp = sp.diff(f, xp)
ok(sp.simplify(fp - (-sp.log(xp) / xp ** 2)) == 0 and f.subs(xp, 1) == 1, "f'(x) = −ln x / x² ; f(1) = 1")
ok(sp.solve(sp.Eq(f, 0), xp) == [sp.exp(-1)], "f(x) = 0 ⟺ x = 1/e")
fn = sp.lambdify(xp, f)
ok(fr(fn(5.35), 4) == "0{,}5004" and fr(fn(5.36), 4) == "0{,}4998", f"f(5,35) ≈ {fn(5.35):.6f} ; f(5,36) ≈ {fn(5.36):.6f}")
beta = sp.nsolve(f - sp.Rational(1, 2), xp, 5.3)
alpha = sp.nsolve(f - sp.Rational(1, 2), xp, 0.5)
ok(5.35 < beta < 5.36 and 0 < alpha < 1, f"α ≈ {float(alpha):.5f} ; β ≈ {float(beta):.5f}")
ok(abs(FIG.S2_BETA - float(beta)) < 1e-9 and abs(FIG.S2_ALPHA - float(alpha)) < 1e-9, "figures : α et β tracés = calculés")
fpp = sp.diff(f, xp, 2)
ok(sp.simplify(fpp - (2 * sp.log(xp) - 1) / xp ** 3) == 0, "f''(x) = (2 ln x − 1)/x³")
xi = sp.sqrt(sp.E)
ok(fpp.subs(xp, xi) == 0 and fpp.subs(xp, 1.5) < 0 < fpp.subs(xp, 1.8), "f'' s'annule et change de signe en √e")
ok(sp.simplify(f.subs(xp, xi) - sp.Rational(3, 2) / xi) == 0 and fr(float(f.subs(xp, xi)), 2) == "0{,}91", "f(√e) = 3/(2√e) ≈ 0,91")
ok(sp.simplify(fp.subs(xp, sp.exp(-1)) - sp.E ** 2) == 0 and f.subs(xp, sp.exp(-1)) == 0, "f'(1/e) = e² ; f(1/e) = 0")
Tg = sp.E ** 2 * xp - sp.E
ok(sp.simplify(Tg - (sp.E ** 2 * (xp - sp.exp(-1)))) == 0, "T : y = e²x − e")
grille = [0.02 + k * (float(xi) - 0.02) / 4000 for k in range(4001)]
ok(all(fn(v) <= float(sp.E ** 2) * v - float(sp.E) + 1e-12 for v in grille), "f(x) ≤ e²x − e sur ]0 ; √e] (4 001 points)")
F = sp.log(xp) + sp.log(xp) ** 2 / 2
ok(sp.simplify(sp.diff(F, xp) - f) == 0, "F' = f")
ok(F.subs(xp, sp.E) == sp.Rational(3, 2) and sp.simplify(F.subs(xp, sp.exp(-1)) + sp.Rational(1, 2)) == 0, "F(e) = 3/2 ; F(1/e) = −1/2")
ok(sp.simplify(sp.integrate(f, (xp, sp.exp(-1), sp.E)) - 2) == 0, "∫_{1/e}^{e} f = 2")
ok(all(fn(exp(-1) + k * (exp(1) - exp(-1)) / 500) >= -1e-12 for k in range(501)), "f ≥ 0 sur [1/e ; e]")
dans(SO, r"5{,}35 \lt \beta \lt 5{,}36", r"T : y = e^2x - e", r"= 2$ u.a.")

# =========================================================================== SUJET 03
LOG.append("======== SUJET 03")
B = sujet(3)
EN, ET, SO = parties(B)
bareme(B, [4, 5, 5, 4])

LOG.append("== Exercice 1 : vrai ou faux")
k_ = sp.symbols("k", integer=True, positive=True)
n_ = sp.symbols("n", integer=True, positive=True)
ok(sp.simplify(sp.summation(2 * k_ - 1, (k_, 1, n_)) - n_ ** 2) == 0, "A1 : Σ(2k − 1) = n² (sympy)")
ok(all(sum(range(1, 2 * m, 2)) == m * m for m in range(1, 200)), "A1 : vérifié pour n = 1 à 199")
ok(sp.expand(n_ ** 2 + 2 * n_ + 1 - (n_ + 1) ** 2) == 0 and 2 * (n_ + 1) - 1 == 2 * n_ + 1, "A1 : hérédité k² + 2k + 1 = (k + 1)²")
from itertools import permutations  # noqa: E402
ok(len(list(permutations(range(10), 4))) == 5040 == 10 * 9 * 8 * 7 and comb(10, 4) == 210 and 210 * 24 == 5040, "A2 : 5 040 codes ; 210 = C(10,4) ; 210 × 24")
G = -sp.cos(2 * x) / 2
ok(sp.simplify(sp.diff(G, x) - sp.sin(2 * x)) == 0 and G.subs(x, 0) == -sp.Rational(1, 2), "A3 : G' = sin(2x) mais G(0) = −1/2")
G0 = sp.Rational(1, 2) - sp.cos(2 * x) / 2
ok(sp.simplify(sp.diff(G0, x) - sp.sin(2 * x)) == 0 and G0.subs(x, 0) == 0 and sp.simplify(G0 - sp.sin(x) ** 2) == 0, "A3 : bonne primitive ½ − ½cos(2x) = sin²x")
s_ = sp.symbols("s")
d1 = sp.Matrix([1 + t, 2 - t, 3 * t])
d2 = sp.Matrix([2 * s_, s_, 1 + 2 * s_])
solu = sp.solve(list(d1 - d2), [t, s_], dict=True)
ok(solu == [{t: 1, s_: 1}] and list(d1.subs(t, 1)) == [2, 1, 3], "A4 : sécantes en (2 ; 1 ; 3) pour t = s = 1")
ok(sp.Matrix([1, -1, 3]).cross(sp.Matrix([2, 1, 2])) != sp.zeros(3, 1), "A4 : directions non colinéaires")
dans(SO, "5\\,040", "(2\\,;1\\,;3)")

LOG.append("== Exercice 2 : dépistage")
pM, se, fp = sp.Rational(2, 100), sp.Rational(95, 100), sp.Rational(3, 100)
pMT, pNT = pM * se, (1 - pM) * fp
pT = pMT + pNT
ok(pMT == sp.Rational(19, 1000) and pNT == sp.Rational(294, 10000) and pT == sp.Rational(484, 10000), "P(M∩T) = 0,019 ; P(M̄∩T) = 0,0294 ; P(T) = 0,0484")
ok(pM * (1 - se) == sp.Rational(1, 1000) and (1 - pM) * (1 - fp) == sp.Rational(9506, 10000), "feuilles 0,001 et 0,9506 (figure)")
pTM = pMT / pT
ok(fr(float(pTM), 3) == "0{,}393" and float(pTM) < 0.4, f"P_T(M) ≈ {float(pTM):.5f}")
p = float(pT)
P0 = (1 - p) ** 30
ok(fr(P0, 3) == "0{,}226" and fr(1 - P0, 3) == "0{,}774", f"P(X = 0) ≈ {P0:.5f} ; P(X ≥ 1) ≈ {1 - P0:.5f}")
ok(abs(comb(30, 0) * p ** 0 * (1 - p) ** 30 - P0) < 1e-15, "P(X = 0) par la formule binomiale")
ok(abs(30 * p - 1.452) < 1e-12, "E(X) = 1,452")
a2, b2 = pM * se ** 2, (1 - pM) * fp ** 2
ok(a2 == sp.Rational(1805, 100000) and b2 == sp.Rational(882, 1000000) and a2 + b2 == sp.Rational(18932, 1000000), "P(T1∩T2) = 0,01805 + 0,000882 = 0,018932")
ok(pT ** 2 != a2 + b2, "piège : P(T)² ≠ P(T1∩T2)")
q = a2 / (a2 + b2)
ok(fr(float(q), 3) == "0{,}953", f"P_(T1∩T2)(M) ≈ {float(q):.5f}")
EY = 10 * (1 - pT) + 20 * pT
ok(EY == sp.Rational(10484, 1000) and (1 - pT) + pT == 1, "E(Y) = 10,484")
ok(abs(FIG.S3_PT - 0.0484) < 1e-15 and abs(FIG.S3_2M - 0.01805) < 1e-15 and abs(FIG.S3_2N - 0.000882) < 1e-15, "figures : P(T) et chemins des deux tests")
dans(SO, "0{,}393", "0{,}774", "1{,}452", "0{,}018\\,932", "0{,}953", "10{,}484")

LOG.append("== Exercice 3 : x e^x et suite d'intégrales")
f3 = x * sp.exp(x)
ok(sp.limit(f3, x, -sp.oo) == 0 and sp.limit(f3, x, sp.oo) == sp.oo, "limites 0 et +∞")
ok(sp.simplify(sp.diff(f3, x) - (x + 1) * sp.exp(x)) == 0 and f3.subs(x, -1) == -sp.exp(-1), "f' = (x + 1)e^x ; f(−1) = −1/e")
ok(sp.simplify(sp.diff(f3, x, 2) - (x + 2) * sp.exp(x)) == 0 and f3.subs(x, -2) == -2 * sp.exp(-2), "f'' = (x + 2)e^x ; f(−2) = −2e^{−2}")
ok(fr(float(-2 * sp.exp(-2)), 2) == "-0{,}27" and fr(float(-sp.exp(-1)), 2) == "-0{,}37", "−2e^{−2} ≈ −0,27 ; −1/e ≈ −0,37")
al = sp.nsolve(f3 - 1, x, 0.5)
ok(0.56 < al < 0.57 and fr(0.56 * exp(0.56), 3) == "0{,}980" and fr(0.57 * exp(0.57), 3) == "1{,}008", f"α ≈ {float(al):.5f} ; f(0,56), f(0,57)")
ok(abs(FIG.S3_ALPHA - float(al)) < 1e-9, "figures : α tracé = calculé")
I = [sp.integrate(x ** m * sp.exp(x), (x, 0, 1)) for m in range(8)]
ok(sp.simplify(I[0] - (sp.E - 1)) == 0 and sp.simplify(I[1] - 1) == 0, "I_0 = e − 1 ; I_1 = 1")
ok(sp.simplify(I[2] - (sp.E - 2)) == 0 and sp.simplify(I[3] - (6 - 2 * sp.E)) == 0, "I_2 = e − 2 ; I_3 = 6 − 2e")
ok(all(sp.simplify(I[m + 1] - (sp.E - (m + 1) * I[m])) == 0 for m in range(7)), "I_{n+1} = e − (n + 1) I_n (n ≤ 6)")
ok(all(0 <= float(I[m + 1]) <= float(I[m]) <= float(sp.E) / (m + 1) for m in range(7)), "0 ≤ I_{n+1} ≤ I_n ≤ e/(n + 1)")
ok(sp.simplify(sp.integrate(sp.E * x ** n_, (x, 0, 1)) - sp.E / (n_ + 1)) == 0, "∫ e xⁿ = e/(n + 1)")
integrale, code = python_du_corrige(B, "integrale")
ok(abs(integrale(3) - float(6 - 2 * sp.E)) < 1e-12 and fr(integrale(3), 3) == "0{,}563", f"integrale(3) exécutée = {integrale(3):.6f}")
ok(all(abs(integrale(m) - float(I[m])) < 1e-9 for m in range(8)), "integrale(n) = I_n pour n ≤ 7")
dans(SO, "0{,}56 \\lt \\alpha \\lt 0{,}57", "I_3 = 6 - 2e \\approx 0{,}563")

LOG.append("== Exercice 4 : pyramide")
P3 = {k: sp.Matrix(v) for k, v in {"A": (0, 0, 0), "B": (4, 0, 0), "C": (4, 4, 0), "D": (0, 4, 0), "S": (2, 2, 4)}.items()}
I3 = (P3["S"] + P3["C"]) / 2
J3 = (P3["S"] + P3["D"]) / 2
ok(list(I3) == [3, 3, 2] and list(J3) == [1, 3, 2], "I(3 ; 3 ; 2), J(1 ; 3 ; 2)")
AB3, IJ3, AI3 = P3["B"] - P3["A"], J3 - I3, I3 - P3["A"]
ok(IJ3 == -AB3 / 2, "IJ = −½ AB")
n3 = sp.Matrix([0, 2, -3])
ok(n3.dot(AB3) == 0 and n3.dot(AI3) == 0 and AB3.cross(AI3) != sp.zeros(3, 1), "n ⟂ AB et AI, non colinéaires")
pl3 = lambda M: 2 * M[1] - 3 * M[2]  # noqa: E731
ok(all(pl3(M) == 0 for M in (P3["A"], P3["B"], I3, J3)), "A, B, I, J dans 2y − 3z = 0")
tH = sp.solve(pl3(P3["S"] + t * n3), t)
ok(tH == [sp.Rational(8, 13)], f"t_H = {tH}")
H3 = P3["S"] + sp.Rational(8, 13) * n3
ok(list(H3) == [2, sp.Rational(42, 13), sp.Rational(28, 13)] and pl3(H3) == 0, "H(2 ; 42/13 ; 28/13)")
SH = (H3 - P3["S"]).norm()
ok(sp.simplify(SH - 8 / sp.sqrt(13)) == 0 and fr(float(SH), 2) == "2{,}22", f"SH = 8/√13 ≈ {float(SH):.4f}")
ok(sp.Abs(pl3(P3["S"])) / n3.norm() == SH, "contrôle : distance de S au plan par la formule")
K3 = sp.Matrix([3, 0, 0])
ok((I3 - K3).dot(AB3) == 0 and (I3 - K3).norm() == sp.sqrt(13), "IK ⟂ AB, IK = √13")
aireT = (AB3.norm() + IJ3.norm()) / 2 * sp.sqrt(13)
aireV = (AB3.cross(I3 - P3["A"]).norm() + (I3 - P3["A"]).cross(J3 - P3["A"]).norm()) / 2
ok(sp.simplify(aireT - 3 * sp.sqrt(13)) == 0 and sp.simplify(aireV - aireT) == 0 and fr(float(aireT), 2) == "10{,}82", "aire ABIJ = 3√13 (deux triangles ABI + AIJ)")
V1 = sp.Rational(1, 3) * aireT * SH
ok(sp.simplify(V1 - 8) == 0, "volume SABIJ = 8")
tet = lambda a, b, c, d: sp.Abs(sp.Matrix.hstack(b - a, c - a, d - a).det()) / 6  # noqa: E731
ok(tet(P3["S"], P3["A"], P3["B"], I3) + tet(P3["S"], P3["A"], I3, J3) == 8, "contrôle : SABI + SAIJ = 8 (déterminants)")
V3 = sp.Rational(1, 3) * 16 * 4
ok(V3 == sp.Rational(64, 3) and V1 / V3 == sp.Rational(3, 8) and V3 - 8 == sp.Rational(40, 3), "V = 64/3 ; rapport 3/8 ; reste 40/3")
ok(tet(P3["S"], P3["A"], P3["B"], P3["C"]) + tet(P3["S"], P3["A"], P3["C"], P3["D"]) == V3, "contrôle : volume SABCD par déterminants")
dans(SO, "SH = \\frac{8}{\\sqrt{13}} \\approx 2{,}22", "fraction $\\frac{3}{8}$")

# =========================================================================== SUJET 04
LOG.append("======== SUJET 04")
B = sujet(4)
EN, ET, SO = parties(B)
bareme(B, [4, 5, 4, 5])

LOG.append("== Exercice 1 : urne")
from itertools import combinations  # noqa: E402
urne = ["R"] * 4 + ["N"] * 6
tir = list(combinations(range(10), 3))
ok(len(tir) == 120 == comb(10, 3), "120 tirages simultanés (énumérés)")
loiX = {k: sp.Rational(sum(1 for c in tir if sum(urne[i] == "R" for i in c) == k), 120) for k in range(4)}
ok(loiX == {0: sp.Rational(1, 6), 1: sp.Rational(1, 2), 2: sp.Rational(3, 10), 3: sp.Rational(1, 30)}, f"loi de X par énumération : {loiX}")
ok(sum(loiX.values()) == 1 and [comb(4, k) * comb(6, 3 - k) for k in range(4)] == [20, 60, 36, 4], "20 + 60 + 36 + 4 = 120")
EX = sum(k * v for k, v in loiX.items())
EX2 = sum(k * k * v for k, v in loiX.items())
ok(EX == sp.Rational(6, 5) and EX2 == 2 and EX2 - EX ** 2 == sp.Rational(14, 25), "E(X) = 1,2 ; E(X²) = 2 ; V(X) = 0,56")
EG = sum((5 * k - 7) * v for k, v in loiX.items())
VG = sum((5 * k - 7) ** 2 * v for k, v in loiX.items()) - EG ** 2
ok(EG == -1 and VG == 14, "E(G) = −1 ; V(G) = 14 (calculés sur la loi de G)")
ok(sp.solve(5 * EX - sp.Symbol("m"), sp.Symbol("m")) == [6], "mise équitable m = 6")
pY = 1 - loiX[0]
ok(pY == sp.Rational(5, 6), "p = 5/6")
LY = [comb(10, k) * float(pY) ** k * (1 - float(pY)) ** (10 - k) for k in range(11)]
ok(fr(sum(LY[8:]), 3) == "0{,}775" and fr(LY[8], 3) == "0{,}291" and fr(LY[9], 3) == "0{,}323" and fr(LY[10], 3) == "0{,}162",
   f"P(Y ≥ 8) ≈ {sum(LY[8:]):.5f} ; P(8), P(9), P(10)")
ok(fr(round(LY[8], 3) + round(LY[9], 3) + round(LY[10], 3), 3) == "0{,}776", "somme des arrondis 0,776 (piège cité)")
ok(10 * EG == -10 and 10 * VG == 140 and fr(sqrt(140), 1) == "11{,}8", "E(S) = −10 ; V(S) = 140 ; σ ≈ 11,8")
dans(SO, "0{,}775", "m = 6", "V(S) = 140")

LOG.append("== Exercice 2 : trigonométrie")
f4 = sp.sin(x) * (1 + sp.cos(x))
xs = sp.symbols("xs")
cx_, sx_ = sp.cos(xs), sp.sin(xs)
Apt, Mpt, Mpp = sp.Matrix([-1, 0]), sp.Matrix([cx_, sx_]), sp.Matrix([cx_, -sx_])
aire = sp.Abs(((Mpt - Apt)[0] * (Mpp - Apt)[1] - (Mpt - Apt)[1] * (Mpp - Apt)[0])) / 2
ok(all(abs(float(aire.subs(xs, v)) - float(f4.subs(x, v))) < 1e-12 for v in [0.1 * k for k in range(32)]), "aire AMM' (déterminant) = f(x) sur [0 ; π]")
ok(sp.simplify(f4.subs(x, -x) + f4) == 0 and sp.simplify(f4.subs(x, x + 2 * sp.pi) - f4) == 0, "f impaire, 2π-périodique")
fp4 = sp.diff(f4, x)
ok(sp.simplify(fp4 - (2 * sp.cos(x) - 1) * (sp.cos(x) + 1)) == 0, "f' = (2cos x − 1)(cos x + 1)")
ok(sp.expand((2 * x - 1) * (x + 1)) == 2 * x ** 2 + x - 1, "2X² + X − 1 = (2X − 1)(X + 1)")
ok(sp.simplify(f4.subs(x, sp.pi / 3) - 3 * sp.sqrt(3) / 4) == 0 and fr(float(3 * sp.sqrt(3) / 4), 2) == "1{,}30", "f(π/3) = 3√3/4 ≈ 1,30")
ok(fp4.subs(x, 0.5) > 0 and fp4.subs(x, 1.5) < 0 and fp4.subs(x, sp.pi) == 0, "signe de f' : + puis −")
M3 = sp.Matrix([sp.Rational(1, 2), sp.sqrt(3) / 2])
ok(sp.simplify((M3 - Apt).norm() - sp.sqrt(3)) == 0 and sp.simplify(2 * sp.sin(sp.pi / 3) - sp.sqrt(3)) == 0, "AM = MM' = √3")
ok(sp.limit(f4 / x, x, 0) == 2 and sp.limit(sp.sin(x) / x, x, 0) == 1, "lim f(x)/x = 2")
ok(f4.subs(x, sp.pi / 2) == 1, "f(π/2) = 1")
al4 = sp.nsolve(f4 - 1, x, 0.57)
fn4 = sp.lambdify(x, f4, "math")
ok(0.57 < al4 < 0.58 and fr(fn4(0.57), 4) == "0{,}9939" and fr(fn4(0.58), 4) == "1{,}0064", f"α ≈ {float(al4):.5f} ; f(0,57), f(0,58)")
dans(ET, r"f(0{,}57) \approx 0{,}993\,9", r"f(0{,}58) \approx 1{,}006\,4", r"$f(0{,}57) \approx 0{,}994$")
ok(abs(FIG.S4_ALPHA - float(al4)) < 1e-9, "figures : α tracé = calculé")
ok(fr(fn4(math.radians(0.57)), 2) == "0{,}02", "en degrés : f(0,57°) ≈ 0,02 (piège cité)")
F4 = -sp.cos(x) - sp.cos(x) ** 2 / 2
ok(sp.simplify(sp.diff(F4, x) - f4) == 0, "F' = f")
I4 = sp.integrate(f4, (x, 0, sp.pi))
ok(I4 == 2 and F4.subs(x, sp.pi) == sp.Rational(1, 2) and F4.subs(x, 0) == -sp.Rational(3, 2), "∫_0^π f = 2 ; F(π) = 1/2 ; F(0) = −3/2")
ok(fr(float(2 / sp.pi), 2) == "0{,}64", "valeur moyenne 2/π ≈ 0,64")
dans(SO, "0{,}57 \\lt \\alpha \\lt 0{,}58", "\\frac{2}{\\pi} \\approx 0{,}64")

LOG.append("== Exercice 3 : suite homographique")
g4 = (4 * x - 2) / (x + 1)
from fractions import Fraction  # noqa: E402  (calcul exact et rapide des termes)
u4 = [Fraction(3)]
for _ in range(25):
    u4.append((4 * u4[-1] - 2) / (u4[-1] + 1))
ok(u4[1] == Fraction(5, 2) and u4[2] == Fraction(16, 7), "u_1 = 5/2 ; u_2 = 16/7")
ok(sp.simplify(sp.diff(g4, x) - 6 / (x + 1) ** 2) == 0 and g4.subs(x, 2) == 2 and g4.subs(x, 3) == sp.Rational(5, 2), "g' = 6/(x + 1)² ; g(2) = 2 ; g(3) = 5/2")
ok(all(2 <= u4[k + 1] <= u4[k] <= 3 for k in range(25)), "2 ≤ u_{n+1} ≤ u_n ≤ 3 (n ≤ 24)")
ok(sp.solve(sp.Eq(g4, x), x) == [1, 2], "points fixes 1 et 2")
v4 = [(u - 2) / (u - 1) for u in u4]
ok(v4[0] == Fraction(1, 2) and all(v4[k + 1] == Fraction(2, 3) * v4[k] for k in range(25)), "v_{n+1} = 2/3 v_n ; v_0 = 1/2")
uu = sp.symbols("uu", positive=True)
ok(sp.simplify((g4.subs(x, uu) - 2) - 2 * (uu - 2) / (uu + 1)) == 0 and sp.simplify((g4.subs(x, uu) - 1) - 3 * (uu - 1) / (uu + 1)) == 0, "u_{n+1} − 2 et u_{n+1} − 1")
ok(all(u4[k] == (2 - v4[k]) / (1 - v4[k]) for k in range(26)), "u_n = (2 − v_n)/(1 − v_n)")
rang, code = python_du_corrige(B, "rang")
ok(rang(0.001) == 16 == FIG.S4_RANG, "rang(0.001) exécutée = 16")
ok(fr(float(u4[15] - 2), 5) == "0{,}00114" and fr(float(u4[16] - 2), 5) == "0{,}00076", f"u_15 − 2 ≈ {float(u4[15] - 2):.6f} ; u_16 − 2 ≈ {float(u4[16] - 2):.6f}")
dans(SO, "renvoie $16$", "v_0 = \\frac{1}{2}")

LOG.append("== Exercice 4 : pavé droit")
Pv = {k: sp.Matrix(v) for k, v in {"A": (0, 0, 0), "B": (4, 0, 0), "D": (0, 2, 0), "E": (0, 0, 2), "G": (4, 2, 2)}.items()}
n4 = sp.Matrix([1, 2, 2])
BD4, BE4 = Pv["D"] - Pv["B"], Pv["E"] - Pv["B"]
ok(n4.dot(BD4) == 0 and n4.dot(BE4) == 0 and BD4.cross(BE4) != sp.zeros(3, 1), "n ⟂ BD et BE, non colinéaires")
pl4 = lambda M: M[0] + 2 * M[1] + 2 * M[2] - 4  # noqa: E731
ok(all(pl4(Pv[k]) == 0 for k in "BDE"), "B, D, E dans x + 2y + 2z − 4 = 0")
tK = sp.solve(pl4(t * Pv["G"]), t)
K4 = Pv["G"] * tK[0]
ok(tK == [sp.Rational(1, 3)] and K4 == (Pv["B"] + Pv["D"] + Pv["E"]) / 3, "K = (AG) ∩ (BDE) = (4/3 ; 2/3 ; 2/3), centre de gravité")
ok(Pv["G"].cross(n4) != sp.zeros(3, 1), "AG non colinéaire à n : (AG) non orthogonale")
sH = sp.solve(pl4(t * n4), t)
H4 = n4 * sH[0]
ok(sH == [sp.Rational(4, 9)] and list(H4) == [sp.Rational(4, 9), sp.Rational(8, 9), sp.Rational(8, 9)], "H(4/9 ; 8/9 ; 8/9)")
ok(H4.norm() == sp.Rational(4, 3) and sp.Abs(pl4(Pv["A"])) / n4.norm() == sp.Rational(4, 3), "AH = 4/3 (et formule de distance)")
ok(sp.simplify(K4.norm() - sp.sqrt(24) / 3) == 0 and fr(float(K4.norm()), 2) == "1{,}63", "AK = √24/3 ≈ 1,63 > AH")
Mt = t * Pv["G"]
DM2 = sp.expand((Mt - Pv["D"]).dot(Mt - Pv["D"]))
ok(DM2 == 24 * t ** 2 - 8 * t + 4, "DM_t² = 24t² − 8t + 4")
t0 = sp.solve(sp.diff(DM2, t), t)[0]
M0 = Mt.subs(t, t0)
ok(t0 == sp.Rational(1, 6) and list(M0) == [sp.Rational(2, 3), sp.Rational(1, 3), sp.Rational(1, 3)], "t = 1/6 ; M0(2/3 ; 1/3 ; 1/3)")
ok(DM2.subs(t, t0) == sp.Rational(10, 3) and sp.simplify(sp.sqrt(sp.Rational(10, 3)) - sp.sqrt(30) / 3) == 0 and fr(float(sp.sqrt(30) / 3), 2) == "1{,}83", "DM0 = √(10/3) = √30/3 ≈ 1,83")
ok((M0 - Pv["D"]).dot(Pv["G"]) == 0, "DM0 ⟂ AG")
DA, DG = Pv["A"] - Pv["D"], Pv["G"] - Pv["D"]
ok(DA.dot(DG) == 0 and DG.norm() == 2 * sp.sqrt(5) and Pv["G"].norm() == 2 * sp.sqrt(6), "ADG rectangle en D ; DG = 2√5 ; AG = 2√6")
ok(sp.simplify(2 * 2 * sp.sqrt(5) / (2 * sp.sqrt(6)) - sp.sqrt(30) / 3) == 0, "DM0 = AD × DG / AG")
dans(SO, "H\\left(\\frac{4}{9}\\,;\\frac{8}{9}\\,;\\frac{8}{9}\\right)", "\\frac{\\sqrt{30}}{3} \\approx 1{,}83")

out = "\n".join(LOG) + f"\n\n{NB[0]} contrôles, {NB[1]} erreur(s)\n"
(ICI / "verif_sujets_log.txt").write_text(out, encoding="utf-8")
print(out)
sys.exit(1 if NB[1] else 0)
