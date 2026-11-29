# -*- coding: utf-8 -*-
"""Vérification de la notion 434 « Titrages pH-métriques et conductimétriques ».

    python -X utf8 verif_434.py

1. Tous les calculs du cours, de la fiche et des 12 exercices, refaits en calcul exact (sympy),
   avec les arrondis et les chiffres significatifs écrits dans les textes.
2. Chaque valeur contrôlée est cherchée telle quelle dans le fichier où elle est écrite.
3. Cohérence des courbes (figures/chimie_434.py) avec les énoncés : volumes à l'équivalence
   lus (tangentes, dérivée, intersection de droites), pH, conductivités, tableau de mesures.
4. Les programmes Python du cours et de l'exercice 4 sont extraits des textes et EXÉCUTÉS.
"""
import importlib.util
import math
import re
import sys
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
COURS = (ICI / "cours_435.txt").read_text(encoding="utf-8")
FICHE = (ICI / "fiche_373.txt").read_text(encoding="utf-8")
EXOS = (ICI / "exercices.txt").read_text(encoding="utf-8")
# Après import, les Id nouveau-N sont devenus de vrais Id : on garde l'ordre du fichier.
_L = [m.group(0) for m in re.finditer(r"=== .*?\nId: (\S+)\n.*?(?=\n=== |\Z)", EXOS, re.S)]
BLOCS = {f"nouveau-{i}": bloc for i, bloc in enumerate(_L, 1)}

N = 0


def ok(cond, msg):
    global N
    N += 1
    if not cond:
        print("ÉCHEC :", msg)
        sys.exit(1)


def cs(x, n):
    """Arrondi à n chiffres significatifs (float)."""
    x = float(x)
    if x == 0:
        return 0.0
    return round(x, n - 1 - int(math.floor(math.log10(abs(x)))))


def fr(x, dec):
    """Écriture LaTeX française avec dec décimales : 6.30 -> 6{,}30."""
    return f"{float(x):.{dec}f}".replace(".", "{,}")


def dans(texte, motif, ou):
    ok(motif in texte, f"« {motif} » absent de {ou}")


def egal(valeur, attendu, tol=1e-9, msg=""):
    ok(abs(float(valeur) - float(attendu)) <= tol, f"{msg} : {float(valeur)} ≠ {attendu}")


R = sp.Rational
log10 = lambda x: sp.log(x, 10)

# ====================================================================== COURS
# ammoniaque commerciale : 28 %, d = 0,90, M = 17,0 -> 15 mol/L
c = R(28, 100) * R(90, 100) * 1000 / R(170, 10)
egal(cs(c, 2), 15, msg="ammoniaque commerciale")
dans(COURS, r"&\approx 15\ \mathrm{mol\cdot L^{-1}}", "cours")
# dilution 100 fois : V0 = 500,0 / 100 = 5,0 mL ; F = 15 / 0,15
egal(R(15) / R(15, 100), 100, msg="F ammoniaque")
egal(R(5000, 10) / 100, 5, msg="V0 ammoniaque")
dans(COURS, r"V_0 = \dfrac{500{,}0\ \mathrm{mL}}{100} = 5{,}0\ \mathrm{mL}", "cours")
# exemple de la relation à l'équivalence : 0,100 x 12,6 / 20,0 = 6,30e-2
ca = R(100, 1000) * R(126, 10) / R(200, 10)
egal(ca, R(63, 1000), msg="exemple équivalence")
dans(COURS, r"&= 6{,}30 \times 10^{-2}\ \mathrm{mol\cdot L^{-1}}", "cours")
# composition : n0 = 0,200 mmol, cB = 0,100 -> VE = 2,00 mL ; V = 1,00 et 3,00 mL
n0, cb = R(200, 1000), R(100, 1000)
egal(n0 / cb, 2, msg="VE cours")
for v, h, oh, na in ((1, R(1, 10), 0, R(1, 10)), (3, 0, R(1, 10), R(3, 10))):
    nb = cb * v
    egal(max(n0 - nb, 0), h, msg=f"H3O+ à {v} mL")
    egal(max(nb - n0, 0), oh, msg=f"HO- à {v} mL")
    egal(nb, na, msg=f"Na+ à {v} mL")
dans(COURS, r"$n(\ce{H3O+}) = 0{,}200 - 0{,}100 = 0{,}100\ \mathrm{mmol}$", "cours")
dans(COURS, r"$n(\ce{HO-}) = 0{,}300 - 0{,}200 = 0{,}100\ \mathrm{mmol}$", "cours")
# incertitude de l'exemple : sqrt((0,001/0,100)^2 + (0,1/12,6)^2 + (0,05/20,0)^2) ≈ 1,3e-2 ; u ≈ 0,08e-2
ur = sp.sqrt(R(1, 100) ** 2 + (R(1, 10) / R(126, 10)) ** 2 + (R(5, 100) / 20) ** 2)
egal(cs(ur, 2), 0.013, msg="incertitude relative cours")
egal(cs(ur * ca, 1), 0.0008, msg="u(cA) cours")
egal(cs(ur ** 2, 2), 1.7e-4, msg="carré de l'incertitude relative cours")
dans(COURS, r"&\approx 1{,}7 \times 10^{-4}", "cours")
dans(COURS, r"\approx \sqrt{1{,}7 \times 10^{-4}} \approx 1{,}3 \times 10^{-2}", "cours")
dans(COURS, r"u(c_\mathrm{A}) = 0{,}08 \times 10^{-2}\ \mathrm{mol\cdot L^{-1}}", "cours")

# ---------------------------------------------------------------- courbes (modèle exact)
sys.path.insert(0, str(ICI / "figures"))
spec = importlib.util.spec_from_file_location("fig434", ICI / "figures" / "figures.py")
F = importlib.util.module_from_spec(spec)
spec.loader.exec_module(F)
import chimie_434 as C  # noqa: E402

# acide éthanoïque et chlorhydrique 5,00e-2 (20,0 mL) par la soude 0,100 : VE = 10,0 mL
egal(R(5, 100) * 20 / R(1, 10), 10, msg="VE cours pH")
egal(round(F.fh(10), 1), 7.0, msg="pHE HCl cours")
egal(round(F.fe(10), 1), 8.6, msg="pHE éthanoïque cours")
dans(COURS, r"$\mathrm{pH_E} \approx 8{,}6$", "cours")
egal(round(F.TANG_COURS["ve"], 1), 10.0, msg="tangentes cours : VE")
egal(round(F.TANG_COURS["phe"], 1), 8.6, msg="tangentes cours : pHE")
dmax = max(F.DER_E, key=lambda t: t[1])
egal(dmax[0], 10.0, msg="dérivée cours : maximum")
# demi-équivalence : pH = pKa = 4,76 -> 4,8
egal(round(F.fe(5), 1), 4.8, msg="demi-équivalence")
dans(COURS, r"$\mathrm{pH} \approx 4{,}8$ pour $V_\mathrm{B} = 5{,}0\ \mathrm{mL}$", "cours")
# hélianthine : le pH passe de 3,0 à 4,4 pendant les trois premiers millilitres
egal(round(F.fe(0), 1), 3.0, msg="pH initial éthanoïque cours")
egal(round(F.fe(3), 1), 4.4, msg="pH à 3 mL")
dans(COURS, r"le pH passe de $3{,}0$ à $4{,}4$", "cours")
# indicateurs : la zone de la phénolphtaléine contient pHE ; pas celle de l'hélianthine
ok(8.2 <= F.fe(10) <= 10.0, "phénolphtaléine pour l'acide éthanoïque")
ok(not (3.1 <= F.fe(10) <= 4.4), "hélianthine exclue")
# conductimétrie du cours : VE = 2,0 mL lu à l'intersection
egal(round(F.VEC[0], 1), 2.0, msg="VE conductimétrie cours")
dans(COURS, r"On retrouve $V_\mathrm{E} = 2{,}0\ \mathrm{mL}$", "cours")
# afficheurs des montages : 8,64 (pHE éthanoïque) et 0,426 mS/cm (sigma initiale du cours)
egal(round(F.fe(10), 2), 8.64, msg="afficheur pH-mètre")
egal(round(F.SIG_C[0][1], 3), 0.426, msg="afficheur conductimètre")
# λ du tableau du cours = valeurs du modèle
for ion, lam in C.LAMBDA.items():
    if ion == "K+":
        continue
    dec = 2 if lam < 10 else 1
    if ion == "H3O+":
        dec = 1
    dans(COURS, f"| $\\ce{{{ion}}}$ | ${fr(lam, dec)}$ |", "cours (tableau des λ)")
# python du cours : programme extrait et exécuté
code = re.search(r"```python\n(.*?)```", COURS, re.S).group(1)
import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
env = {}
exec(code.replace("plt.show()", ""), env)
plt.close("all")
ok(len(env["V"]) == 51 and abs(env["V"][-1] - 5.0) < 1e-9, "programme du cours : volumes")
ok(abs(env["nH3O"][10] - 0.100) < 1e-9 and env["nHO"][10] == 0, "programme du cours : V = 1,0 mL")
ok(abs(env["nHO"][30] - 0.100) < 1e-9 and env["nH3O"][30] == 0, "programme du cours : V = 3,0 mL")
ok(all(x == 0.2 for x in env["nCl"]), "programme du cours : Cl- constant")

# ====================================================================== FICHE
dans(FICHE, r"$37\ \% = 0{,}37$", "fiche")
dans(FICHE, r"phénolphtaléine $8{,}2$ à $10{,}0$", "fiche")
dans(FICHE, r"$\lambda(\ce{H3O+}) = 35{,}0$", "fiche")

# ====================================================================== EXERCICE 1
E = BLOCS["nouveau-1"]
m_sol = R(119, 100) * 1000
egal(m_sol, 1190, msg="ex1 masse d'un litre")
m_hcl = R(37, 100) * m_sol
egal(cs(m_hcl, 2), 440, msg="ex1 masse HCl")
dans(E, r"\approx 4{,}4 \times 10^{2}\ \mathrm{g}", "ex1")
n = m_hcl / R(365, 10)
egal(cs(n, 3), 12.1, msg="ex1 n dans un litre")
egal(cs(n, 2), 12, msg="ex1 c0")
dans(E, r"\approx 12{,}1\ \mathrm{mol}", "ex1")
egal(R(12) / R(12, 100), 100, msg="ex1 F")
v0 = R(12, 100) * R(5000, 10) / n
egal(cs(v0, 2), 5.0, msg="ex1 V0 (c0 non arrondi)")
dans(E, r"= 5{,}0\ \mathrm{mL}", "ex1")

# ====================================================================== EXERCICE 2
E = BLOCS["nouveau-2"]
egal(R(5, 100) * R(124, 10) / 10, R(62, 1000), msg="ex2 q1")
dans(E, r"= 6{,}20 \times 10^{-2}\ \mathrm{mol\cdot L^{-1}}", "ex2")
egal(cs(R(1, 10) * R(96, 10) / 20, 2), 0.048, msg="ex2 q2")
dans(E, r"= 4{,}8 \times 10^{-2}\ \mathrm{mol\cdot L^{-1}}", "ex2")
c3 = R(1, 10) * 15 / (2 * 10)
egal(c3, R(75, 1000), msg="ex2 q3a")
dans(E, r"= 7{,}50 \times 10^{-2}\ \mathrm{mol\cdot L^{-1}}", "ex2")
m3 = c3 * R(25, 100) * 106
egal(cs(m3, 3), 1.99, msg="ex2 q3b")
dans(E, r"&\approx 1{,}99\ \mathrm{g}", "ex2")
egal(R(1, 10) * 15 / 10, R(15, 100), msg="ex2 q4 (oubli du 2)")
egal(R(15, 100) / c3, 2, msg="ex2 q4 facteur 2")

# ====================================================================== EXERCICE 3
E = BLOCS["nouveau-3"]
ca3 = R(2, 100) * 15 / 20
egal(ca3, R(15, 1000), msg="ex3 cA")
egal(C.EX3["ca"], 0.0150, msg="ex3 modèle cohérent avec le corrigé")
egal(round(F.TANG3["ve"], 1), 15.0, msg="ex3 VE lu par les tangentes")
egal(round(F.TANG3["phe"], 1), 7.0, msg="ex3 pHE lu")
ph0 = -log10(ca3)
egal(round(float(ph0), 2), 1.82, msg="ex3 pH initial")
egal(round(F.f3(0), 1), 1.8, msg="ex3 pH initial de la courbe")
dans(E, r"\approx 1{,}82$", "ex3")
ok(6.0 <= F.f3(15) <= 7.6, "ex3 BBT")
egal(round(F.TANG3["v1"]), 13, msg="ex3 point de contact T1")
egal(round(F.TANG3["v2"]), 17, msg="ex3 point de contact T2")

# ====================================================================== EXERCICE 4
E = BLOCS["nouveau-4"]
egal(R(1, 10) * 10, 1, msg="ex4 n0")
egal(1 / R(1, 10), 10, msg="ex4 VE")
for v, attendu in ((R(4), (R(6, 10), R(4, 10), R(4, 10), 0)), (R(15), (0, 1, R(15, 10), R(5, 10)))):
    nb = R(1, 10) * v
    calc = (max(1 - nb, 0), min(nb, 1), nb, max(nb - 1, 0))
    for x, y in zip(calc, attendu):
        egal(x, y, msg=f"ex4 composition à {v} mL")
dans(E, r"$V_\mathrm{B} = 15{,}0\ \mathrm{mL}$ : $0$ ; $1{,}00$ ; $1{,}50$ ; $0{,}50\ \mathrm{mmol}$", "ex4")
code = re.search(r"```python\n(.*?)```", E, re.S).group(1)
code = code.replace("nA.append(...)", "nA.append(max(n0 - n, 0))")
code = code.replace("nHO.append(...)", "nHO.append(max(n - n0, 0))")
ok("..." not in code, "ex4 : lignes à compléter remplacées")
env = {}
exec(code.replace("plt.show()", ""), env)
plt.close("all")
ok(env["V"][30] == 15.0, "ex4 V[30]")
ok(str(env["nHO"][30]) == "0.5", f"ex4 affichage de nHO[30] : {env['nHO'][30]!r}")
dans(E, "`print(nHO[30])` affiche `0.5`", "ex4")
ok(env["nI"][-1] == 1.0 and env["nA"][20] == 0, "ex4 palier et disparition à 10 mL")
idx = env["V"].index(10.0)
ok(env["nI"][idx] == 1.0 and env["nI"][idx - 1] < 1.0, "ex4 palier atteint à VE")

# ====================================================================== EXERCICE 5
E = BLOCS["nouveau-5"]
dmax5 = max(F.DER5, key=lambda t: t[1])
egal(dmax5[0], 10.0, msg="ex5 maximum de la dérivée")
egal(round(F.f5(10), 1), 8.7, msg="ex5 pHE")
cs5 = R(1, 10) * 10 / 10
egal(cs5, R(1, 10), msg="ex5 c(S)")
egal(10 * cs5, 1, msg="ex5 c vinaigre")
egal(C.EX5["ca"], 0.100, msg="ex5 modèle cohérent")
pct = R(601, 10) / R(1010)
egal(round(float(pct) * 100, 2), 5.95, msg="ex5 pourcentage")
dans(E, r"\approx 0{,}0595$$" + "\n" + r"soit $5{,}95\ \%$", "ex5")
ok(8.2 <= F.f5(10) <= 10.0, "ex5 phénolphtaléine")
ok(F.f5(9.9) >= 6.0, "ex5 BBT vire au pied du saut, juste avant VE")
ok(F.f5(0) < 3.1 < 4.4 < F.f5(3.5), "ex5 hélianthine vire pendant les premiers millilitres")

# ====================================================================== EXERCICE 6
E = BLOCS["nouveau-6"]
egal(round(F.VE6[0], 1), 10.0, msg="ex6 VE lu")
egal(R(5, 100) * 10 / 20, R(25, 1000), msg="ex6 cB")
dans(E, r"= 2{,}50 \times 10^{-2}\ \mathrm{mol\cdot L^{-1}}", "ex6")
egal(R(763, 100) - R(199, 10), R(-1227, 100), msg="ex6 bilan avant")
egal(cs(R(35) + R(763, 100), 3), 42.6, msg="ex6 bilan après")
egal(round(float((R(35) + R(763, 100)) / (R(199, 10) - R(763, 100))), 1), 3.5, msg="ex6 rapport des pentes")
d1, d2 = F.D61[0], F.D62[0]
ok(d1 < 0 < d2 and abs(d2) > 2.5 * abs(d1), "ex6 pentes de la courbe cohérentes")
sig0 = (R(501, 100) + R(199, 10)) * R(1, 1000) * R(25, 10)          # S/m
egal(cs(sig0, 3), 0.0623, msg="ex6 sigma0 (S/m)")
egal(cs(sig0 * 10, 3), 0.623, msg="ex6 sigma0 (mS/cm)")
egal(round(F.SIG6[0][1], 2), 0.63, msg="ex6 sigma0 mesurée sur la figure")
dans(E, r"\sigma_0 \approx 0{,}623\ \mathrm{mS\cdot cm^{-1}}", "ex6")
egal(round(F.SIG6[10][1], 2), 0.31, msg="ex6 minimum (alt)")
egal(round(F.SIG6[-1][1], 2), 1.25, msg="ex6 dernier point (alt)")

# ====================================================================== EXERCICE 7
E = BLOCS["nouveau-7"]
ca7 = R(1, 10) * R(124, 10) / 20
egal(ca7, R(62, 1000), msg="ex7 cA")
t1, t2, t3 = R(1, 100) ** 2, (R(1, 10) / R(124, 10)) ** 2, (R(3, 100) / 20) ** 2
egal(cs(t2, 2), 6.5e-5, msg="ex7 terme VE")
egal(cs(t3, 2), 2.3e-6, msg="ex7 terme pipette")
ur7 = sp.sqrt(t1 + t2 + t3)
egal(cs(ur7, 2), 0.013, msg="ex7 incertitude relative")
egal(cs(ur7 ** 2, 2), 1.7e-4, msg="ex7 carré")
dans(E, r"&\approx 1{,}7 \times 10^{-4}", "ex7")
u7 = ur7 * ca7
egal(cs(u7, 1), 0.0008, msg="ex7 u(cA)")
z7 = abs(ca7 - R(625, 10000)) / R(8, 10000)
egal(cs(z7, 1), 0.6, msg="ex7 z")
ok(abs(ca7 - R(625, 10000)) / u7 <= 2, "ex7 compatible (u non arrondie)")
dans(E, r"\approx 0{,}6$$", "ex7")

# ====================================================================== EXERCICE 8
E = BLOCS["nouveau-8"]
egal(round(F.VE8[0], 1), 15.2, msg="ex8 VE lu")
ccl = R(1, 10) * R(152, 10) / 10
egal(ccl, R(152, 1000), msg="ex8 [Cl-]")
cm = ccl * R(5844, 100)
egal(cs(cm, 3), 8.88, msg="ex8 concentration en masse")
ecart = abs(cm - 9) / 9
egal(cs(ecart, 2), 0.013, msg="ex8 écart relatif")
ok(ecart < R(5, 100), "ex8 conforme")
egal(R(619, 100) + R(714, 100), R(1333, 100), msg="ex8 somme des λ")
ok(F.D81[0] < 0 < F.D82[0] and abs(F.D81[0]) < 0.2 * F.D82[0], "ex8 pentes : faible baisse puis hausse")
egal(round(F.SIG8[0][1], 2), 0.92, msg="ex8 premier point (alt)")
egal(round(F.SIG8[-1][1], 2), 1.34, msg="ex8 dernier point (alt)")

# ====================================================================== EXERCICE 9
E = BLOCS["nouveau-9"]
lignes = re.findall(r"\| \$(\d+)\{,\}(\d)\$ \| \$(\d+)\{,\}(\d+)\$ \|", E)
tab = [(float(f"{a}.{b}"), float(f"{c_}.{d}")) for a, b, c_, d in lignes]
ok(len(tab) == 10, "ex9 tableau : 10 mesures")
for (v, p), (v2, p2) in zip(tab, F.TAB9):
    egal(v, v2, msg="ex9 tableau V")
    egal(p, p2, msg=f"ex9 tableau pH à {v} mL (= modèle)")
quot = [((b - a) / R(2, 10)) for (_, a), (_, b) in zip([(0, sp.nsimplify(p)) for _, p in tab],
                                                        [(0, sp.nsimplify(p)) for _, p in tab][1:])]
attendus = [0.55, 0.70, 1.05, 1.95, 20.0, 3.10, 1.20, 0.80, 0.55]
for q, a in zip(quot, attendus):
    egal(q, a, 1e-9, msg="ex9 quotient ΔpH/ΔV")
k = max(range(len(quot)), key=lambda i: quot[i])
egal((tab[k][0] + tab[k + 1][0]) / 2, 13.7, 1e-9, msg="ex9 VE")
egal(C.EX9["ca"] * C.EX9["va"] / C.EX9["cb"], 13.74, 0.01, msg="ex9 VE du modèle")
n9 = R(2, 100) * R(137, 10) / 1000
egal(n9, R(274, 1000000), msg="ex9 n prise d'essai")
m9 = 10 * n9 * R(1802, 10)
egal(cs(m9 * 1000, 3), 494, msg="ex9 masse (mg)")
egal(cs(abs(m9 * 1000 - 494) + abs(494 - 500), 1), 6, msg="ex9 écart absolu")
egal(cs(R(6, 500), 2), 0.012, msg="ex9 écart relatif")
egal(cs(m9 * 100, 2), 49, msg="ex9 masse sans le facteur 10 (mg)")

# ====================================================================== EXERCICE 10
E = BLOCS["nouveau-10"]
egal(round(F.VE101[0], 1), 3.0, msg="ex10 VE1 lu")
egal(round(F.VE102[0], 1), 11.0, msg="ex10 VE2 lu")
c1 = R(1, 10) * 3 / 20
egal(c1, R(15, 1000), msg="ex10 c1(S)")
egal(20 * c1, R(3, 10), msg="ex10 c1 vinaigre")
c2 = R(1, 10) * 8 / 20
egal(c2, R(4, 100), msg="ex10 c2(S)")
egal(20 * c2, R(8, 10), msg="ex10 c2 vinaigre")
egal(cs(R(8, 10) * R(601, 10), 2), 48, msg="ex10 concentration en masse")
ok(F.D101[0] < 0 < F.D102[0] < F.D103[0], "ex10 pentes des trois portions")

# ====================================================================== EXERCICE 11
E = BLOCS["nouveau-11"]
egal(cs(R(15, 100) * R(117, 100) * 1000 / 40, 2), 4.4, msg="ex11 c attendue")
egal(round(F.TANG11["ve"], 1), 17.2, msg="ex11 VE lu")
egal(round(F.TANG11["phe"], 1), 7.0, msg="ex11 pHE lu")
c50 = R(1, 10) * R(172, 10) / 20
egal(c50, R(86, 1000), msg="ex11 c50")
egal(C.EX11["cb"], 0.0860, msg="ex11 modèle cohérent")
cS = 50 * c50
egal(cS, R(43, 10), msg="ex11 cS")
egal(cS * 40, 172, msg="ex11 masse dans un litre")
t11 = cS * 40 / (R(117, 100) * 1000)
egal(cs(t11, 3), 0.147, msg="ex11 titre")
ur11 = sp.sqrt((R(15, 100) / R(172, 10)) ** 2 + R(1, 100) ** 2)
egal(cs(ur11, 2), 0.013, msg="ex11 incertitude relative")
egal(cs(ur11 ** 2, 2), 1.8e-4, msg="ex11 carré")
dans(E, r"&\approx 1{,}8 \times 10^{-4}", "ex11")
u11 = ur11 * t11 * 100
egal(cs(u11, 1), 0.2, msg="ex11 u(t) en %")
egal(cs(abs(R(147, 10) - 15) / R(2, 10), 2), 1.5, msg="ex11 z")
ok(abs(t11 * 100 - 15) / u11 <= 2, "ex11 compatible (valeurs non arrondies)")
egal(R(2500, 10) / 50, 5, msg="ex11 V0")

# ====================================================================== EXERCICE 12
E = BLOCS["nouveau-12"]
egal(round(F.VE12[0], 1), 14.0, msg="ex12 VE lu")
cS12 = R(1, 10) * 14 / 10
egal(cS12, R(14, 100), msg="ex12 cS")
c012 = 20 * cS12
egal(c012, R(28, 10), msg="ex12 c0")
m12 = c012 * 17
egal(m12, R(476, 10), msg="ex12 masse d'ammoniac dans un litre")
t12 = m12 / (R(98, 100) * 1000)
egal(cs(t12, 3), 0.0486, msg="ex12 titre")
egal(cs(t12 * 100, 2), 4.9, msg="ex12 titre en %")
egal(cs(abs(t12 * 100 - 5) / 5, 1), 0.03, msg="ex12 écart relatif")
egal(cs(R(735, 100) + R(763, 100), 3), 15.0, msg="ex12 bilan avant")
egal(cs(R(35) + R(763, 100), 3), 42.6, msg="ex12 bilan après")
ok(F.D121[0] < F.D122[0], "ex12 pente plus forte après l'équivalence")
p0 = F.SIG12[0][1]
ok(0.05 < p0 < 0.15, "ex12 conductivité initiale faible mais non nulle")
ok(F.SIG12[0][1] > F.D121[1] and F.SIG12[1][1] > F.D121[0] + F.D121[1], "ex12 deux premiers points au-dessus")
ve_vrai = C.EX12["c_ammoniac"] * C.EX12["v0"] / C.EX12["ca"]
phe12 = C.ph_base_par_acide(ve_vrai, C.EX12["v0"], C.EX12["c_ammoniac"], C.EX12["ca"], 9.25)
egal(round(phe12, 1), 5.2, msg="ex12 pHE sans eau ajoutée")
ok(4.2 <= phe12 <= 6.2 and not (3.1 <= phe12 <= 4.4) and not (6.0 <= phe12 <= 7.6), "ex12 rouge de méthyle seul")
egal(round(p0, 2), 0.09, msg="ex12 sigma initiale (alt)")
egal(round(F.VE12[1], 2), 0.99, 0.01, msg="ex12 sigma à l'équivalence (alt ≈ 0,98)")

# ====================================================================== cohérence générale
ok(len(BLOCS) == 12, "12 exercices")
types = [re.match(r"=== (\w[\w ]*?) -", b).group(1) for b in BLOCS.values()]
ok(types.count("Découverte") == 3 and types.count("Entraînement") == 4 and types.count("Problème") == 3
   and types.count("Type bac") == 2, f"progression {types}")
ok(len({re.match(r"=== (.*)", b).group(1) for b in BLOCS.values()}) == 12, "titres tous différents")
for nom, b in BLOCS.items():
    nq = len(re.findall(r"^\d+\. ", b.split("Étapes:")[0], re.M))
    ne = len(re.findall(r"^## Question \d+", b, re.M))
    ok(nq == ne, f"{nom} : {nq} questions dans l'énoncé, {ne} dans le corrigé")
    ok(b.count("::: resultat") >= ne, f"{nom} : un résultat encadré par question")
    ok("::: attention" in b or "::: retenir" in b, f"{nom} : erreur fréquente ou à retenir")


# ---------------------------------------------------------------- reprise du 27/11 (audit)
import re
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_435.txt').read_text(encoding='utf-8')
_sp = _ilu.spec_from_file_location('_figrep', _ICI / 'figures' / 'figures.py')
FMR = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FMR)
def _ok(c, m):
    if not c:
        raise AssertionError('reprise du 27/11 : ' + m)
for _b in _EX.split("\n===\n"):
    if re.search(r"^=== Type (bac|examen)", _b, re.M):
        _en = _b.split("Énoncé:")[1].split("Étapes:")[0]
        _pts = [float(p.replace(",", ".")) for p in re.findall(r"^\d+\. \((\d+(?:,\d+)?) points?\)", _en, re.M)]
        _tot = re.search(r"Barème : (\d+(?:,\d+)?) points", _en)
        _ok(_tot is not None and abs(sum(_pts) - float(_tot.group(1).replace(",", "."))) < 1e-9
            and len(_pts) == len(re.findall(r"^## Question \d+ : ", _b, re.M)), f"barème : {_pts}")

_ok(FMR.LAMBDA_HO > FMR.LAMBDA_CL and "(0,0.9) rectangle (3.184,1.3)" in FMR.FIGURES["ex6_ions_cor"], "ex. 6 : barres proportionnelles à λ(HO-) et λ(Cl-)")
for _b in _EX.split("\n===\n"):
    if "Étapes:" in _b:
        for _p in re.split(r"^## Question \d+ : ", _b.split("Étapes:")[1].split("Solution:")[0], flags=re.M)[1:]:
            _ok("::: attention Erreur fréquente" in _p, "une erreur fréquente par question")

print(f"TOUT EST JUSTE : {N} contrôles.")
