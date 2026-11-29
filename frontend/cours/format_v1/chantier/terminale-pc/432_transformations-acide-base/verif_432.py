# -*- coding: utf-8 -*-
"""Vérification (sympy) des calculs de la notion 432 « Transformations acide-base ».

    python verif_432.py

1. Équations : TOUTES les demi-équations et équations écrites en \\ce{…} dans le cours,
   la fiche et les exercices sont extraites automatiquement ; chacune doit conserver
   les éléments et la charge. Chaque addition de demi-équations (tableaux \\begin{array})
   doit donner exactement l'équation écrite sous le trait.
2. Lewis : électrons de valence, doublets, liaisons, charges formelles.
3. pH et concentrations : chaque valeur écrite, avec la règle « décimales du pH =
   chiffres significatifs de [H3O+] ».
4. Problèmes : stœchiométrie, volumes, encadrements (sympy, valeurs exactes puis arrondies).
5. Programme Python de l'exercice « Tester la relation… » : extrait du fichier, complété,
   exécuté ; son affichage doit être celui de l'énoncé.
"""
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent
ok = 0
erreurs = []


def check(cond, msg):
    global ok
    if cond:
        ok += 1
    else:
        erreurs.append(msg)


# ======================================================================== formules
def lire(s):
    c, i = Counter(), 0
    while i < len(s):
        if s[i] == "(":
            prof, j = 1, i + 1
            while prof:
                prof += {"(": 1, ")": -1}.get(s[j], 0)
                j += 1
            k = j
            while k < len(s) and s[k].isdigit():
                k += 1
            mult = int(s[j:k]) if k > j else 1
            for e, n in lire(s[i + 1: j - 1]).items():
                c[e] += n * mult
            i = k
            continue
        m2 = re.match(r"([A-Z][a-z]?)(\d*)", s[i:])
        if not m2:
            raise ValueError(f"formule illisible : {s}")
        c[m2.group(1)] += int(m2.group(2)) if m2.group(2) else 1
        i += len(m2.group(0))
    return c


def espece(t):
    """Composition et charge d'une espèce mhchem (« NH4+ », « CO3^2- », « CH3-COO- », « CO2,H2O »)."""
    t = re.sub(r"\((aq|l|g|s)\)$", "", t.strip())
    if t == "H+":
        return Counter({"H": 1}), 1
    if t == "CO2,H2O":
        return Counter({"C": 1, "O": 3, "H": 2}), 0
    charge = 0
    m = re.search(r"(\^\d+)?([+-])$", t)
    corps = t
    if m:
        n = (m.group(1) or "").lstrip("^")
        charge = (int(n) if n else 1) * (1 if m.group(2) == "+" else -1)
        corps = t[: m.start()]
    return lire(corps.replace("-", "")), charge


def membre(s):
    tot, q, liste = Counter(), 0, Counter()
    for t in s.split(" + "):
        t = t.strip()
        m = re.match(r"^(\d+) (.+)$", t)
        k, t = (int(m.group(1)), m.group(2)) if m else (1, t)
        nom = re.sub(r"\((aq|l|g|s)\)$", "", t)
        c, z = espece(t)
        for e, n in c.items():
            tot[e] += k * n
        q += k * z
        liste[nom] += k
    return tot, q, liste


SEP = r" (?:=|->|<=>) "


def equilibree(eq):
    g, d = re.split(SEP, eq)
    (cg, qg, _), (cd, qd, _) = membre(g), membre(d)
    return cg == cd and qg == qd


def textes():
    out = {}
    for f in ["cours_433.txt", "fiche_371.txt", "exercices.txt"]:
        out[f] = (ICI / f).read_text(encoding="utf-8")
    return out


TXT = textes()
TOUT = "\n".join(TXT.values())
# équations écrites sur deux lignes pour le téléphone (« \ce{A + B} \\ & \quad \ce{-> C + D} »
# ou « $\ce{A + B}$ $\ce{-> C + D}$ ») : on les recolle avant de les contrôler
COUPE = re.compile(r"\\ce\{([^{}]*)\}(?:\s*\\\\\s*&\s*\\quad\s*|\$ \$)\\ce\{((?:->|<=>)[^{}]*)\}")
n_coupees = len(COUPE.findall(TOUT))
TOUT = COUPE.sub(lambda m: "\\ce{" + m.group(1) + " " + m.group(2) + "}", TOUT)
check(n_coupees == 12, f"12 équations écrites sur deux lignes, recollées ({n_coupees})")

# --- 1a. toutes les équations écrites --------------------------------------------
equations = set()
for brut in re.findall(r"\\ce\{((?:[^{}]|\{[^{}]*\})*)\}", TOUT):
    if re.search(SEP, brut):
        equations.add(brut)
check(len(equations) >= 45, f"au moins 45 équations distinctes extraites ({len(equations)})")
for eq in sorted(equations):
    try:
        check(equilibree(eq), f"équation non équilibrée : {eq}")
    except Exception as exc:  # noqa: BLE001
        erreurs.append(f"équation illisible : {eq} ({exc})")

# --- 1b. chaque addition de demi-équations donne l'équation sous le trait ----------
def especes_ligne(eq):
    g, d = re.split(SEP, eq)
    return membre(g)[2], membre(d)[2]


additions = re.findall(r"\\begin\{array\}\{rl\}(.*?)\\end\{array\}", TOUT, re.S)
check(len(additions) == 12, f"12 additions de demi-équations (cours 1, n4 4, n5 3, n6, n9, n10, n11) : {len(additions)}")
for bloc in additions:
    eqs = re.findall(r"\\ce\{([^}]*)\}", bloc)
    if len(eqs) != 3:
        erreurs.append(f"addition mal formée : {bloc[:60]}")
        continue
    (g1, d1), (g2, d2), (g, d) = (especes_ligne(e) for e in eqs)
    gauche, droite = g1 + g2, d1 + d2
    commun = gauche & droite          # les H+ (et seulement eux) s'éliminent
    check(set(commun) == {"H+"}, f"élimination autre que H+ : {eqs}")
    check(gauche - commun == g and droite - commun == d, f"somme incorrecte : {eqs}")

# --- 1c. décomptes d'éléments écrits dans le texte ----------------------------------
def compte(s):
    return membre(s)[0]


check(compte("CH3COOH + NH3") == Counter(C=2, H=7, O=2, N=1), "cours : 2 C, 7 H, 2 O, 1 N")
check(compte("C2H5NH2 + H2O") == Counter(C=2, H=9, N=1, O=1), "5571 : 2 C, 9 H, 1 N, 1 O")
check(compte("CH3NH3+") == Counter(C=1, H=6, N=1), "n1 : CH3NH3+ = 1 C, 6 H, 1 N")
check(compte("CH3NH2 + H3O+") == Counter(C=1, H=8, N=1, O=1), "n4 q1 : 1 C, 8 H, 1 N, 1 O")
check(compte("HCO3- + HO-") == Counter(C=1, H=2, O=4), "n4 q2 : 1 C, 2 H, 4 O")
check(compte("HCOOH + CO3^2-") == Counter(C=2, H=2, O=5), "n4 q3 : 2 C, 2 H, 5 O")
check(compte("NH4+ + HO-") == Counter(N=1, H=5, O=1), "n4 q4 : 1 N, 5 H, 1 O")
check(compte("H3O+ + HO-") == Counter(H=4, O=2), "n5 q2 : 4 H, 2 O")
check(compte("CO2,H2O + CO3^2-") == Counter(C=2, H=2, O=6), "n9 q3 : 2 C, 2 H, 6 O")
check(compte("(CH3)3N + CH3COOH") == Counter(C=5, H=13, N=1, O=2), "n10 q3 : 5 C, 13 H, 1 N, 2 O")
# couples : un seul H+ d'écart (et pas deux)
for a, b, n in (("HSO4-", "SO4^2-", 1), ("H2SO4", "SO4^2-", 2), ("H2SO4", "HSO4-", 1),
                ("H3PO4", "H2PO4-", 1), ("H2PO4-", "HPO4^2-", 1), ("HPO4^2-", "PO4^3-", 1)):
    (ca, qa), (cb, qb) = espece(a), espece(b)
    check(ca["H"] - cb["H"] == n and qa - qb == n, f"{a}/{b} : {n} H+ d'écart")
# formules semi-développées = formules brutes
check(espece("H-COOH")[0] == espece("HCOOH")[0] == Counter(C=1, H=2, O=2), "acide méthanoïque CH2O2")
check(espece("CH3-CH(OH)-COOH")[0] == Counter(C=3, H=6, O=3), "acide lactique C3H6O3")
check(espece("(CH3)3N")[0] == Counter(C=3, H=9, N=1), "triméthylamine C3H9N")

# ======================================================================== Lewis
VAL = {"H": 1, "C": 4, "N": 5, "O": 6}


def electrons(formule):
    c, q = espece(formule)
    return sum(VAL[e] * n for e, n in c.items()) - q


def z(e, nl, l):
    return VAL[e] - nl - l


check(z("O", 6, 1) == -1 and z("N", 0, 4) == 1, "charges : O du carboxylate −1, N de l'ammonium +1")
check(z("O", 4, 2) == 0 and z("C", 0, 4) == 0, "O doublement lié et C : charge nulle")
# éthylamine (5571) et ion éthylammonium
check(electrons("C2H5NH2") == 20 and 1 + 5 + 1 + 2 == 9, "éthylamine : 20 électrons, 9 liaisons")
check(electrons("C2H5NH2") // 2 - 9 == 1, "éthylamine : 1 doublet non liant")
check(electrons("C2H5NH3+") // 2 == 10 and 1 + 5 + 1 + 3 == 10, "éthylammonium : 10 liaisons, 0 doublet non liant")
check(2 * 4 + 2 == 10, "N avec 4 liaisons et 1 doublet : 10 électrons (octet violé)")
# acide méthanoïque / ion méthanoate
check(electrons("HCOOH") == 18, "HCOOH : 18 électrons, 9 doublets")
check(1 + 2 + 1 + 1 == 5 and 9 - 5 == 4, "HCOOH : 5 doublets liants, 4 non liants")
check(electrons("HCOO-") == 18 and 9 - (1 + 2 + 1) == 5, "HCOO− : 18 électrons, 4 liants, 5 non liants")
dchi_OH, dchi_CH = sp.Rational(344 - 220, 100), sp.Rational(255 - 220, 100)
check(dchi_OH == sp.Rational(124, 100) and dchi_CH == sp.Rational(35, 100), "Δχ(O–H) = 1,24 ; Δχ(C–H) = 0,35")
# triméthylamine
check(electrons("(CH3)3N") == 26 and 3 + 9 == 12 and 26 // 2 - 12 == 1, "triméthylamine : 13 doublets, 12 liants, 1 non liant")
# ion lactate C3H5O3−
check(electrons("CH3CH(OH)COO-") == 36, "ion lactate : 36 électrons")
liants = 4 + 2 + 1 + 1 + 2 + 1   # C–H, C–C, C–O(H), O–H, C=O, C–O−
check(liants == 11 and 18 - liants == 7 and 2 + 2 + 3 == 7, "ion lactate : 11 liants, 7 non liants (2 + 2 + 3)")


# ======================================================================== pH
def pH(h):
    return -sp.log(sp.nsimplify(h), 10)


def h3o(p):
    return sp.Integer(10) ** (-sp.nsimplify(p))


def dec(x, n):
    return round(float(x), n)


def cs(x, n):
    return float(f"{float(x):.{n - 1}e}")


# cours
check(dec(pH("2.5e-4"), 2) == 3.60, "cours : pH(2,5e-4) = 3,60")
check(cs(h3o("8.20"), 2) == 6.3e-9, "cours : 10^-8,20 = 6,3e-9")
check(dec(sp.log(2, 10), 1) == 0.3 and cs(sp.Integer(10) ** sp.Rational(3, 10), 1) == 2, "log 2 ≈ 0,3 ; 10^0,3 ≈ 2")
cours_mes = {1: 1.08, 2: 2.05, 3: 3.03, 4: 3.98}
for n, m in cours_mes.items():
    check(dec(pH(f"1e-{n}"), 2) == n and abs(m - n) < 0.081, f"cours, tableau : pH attendu {n},00, mesuré {m}")
check("2,05" in (ICI / "figures" / "figures.py").read_text(encoding="utf-8"), "figure de la dilution : afficheur 2,05 (= tableau)")
# n2
check([dec(pH(x), 2) for x in ("1.0e-3", "4.0e-5", "2.0e-9")] == [3.00, 4.40, 8.70], "n2 q1 : 3,00 ; 4,40 ; 8,70")
check(cs(h3o("2.0"), 1) == 1e-2 and cs(h3o("7.40"), 2) == 4.0e-8 and cs(h3o("11.3"), 1) == 5e-12,
      "n2 q2 : 1e-2 ; 4,0e-8 ; 5e-12")
check(abs(float(h3o("7.40")) - 3.98e-8) < 0.005e-8 and abs(float(h3o("11.3")) - 5.01e-12) < 0.005e-12, "n2 q2 : valeurs intermédiaires")
check(dec(pH("4.0e-5"), 3) == 4.398 and dec(pH("2.0e-9"), 3) == 8.699, "n2 q1 : 4,398 et 8,699")
check(h3o(3) / h3o(4) == 10 and cs(h3o("3.0") / h3o("3.3"), 1) == 2, "n2 q4 : facteurs 10 et 2")
acides = [p for p in (3.00, 4.40, 8.70, 2.0, 7.40, 11.3) if p < 7]
check(len(acides) == 3, "n2 q3 : trois solutions acides, trois basiques")
# 5571
check(cs(h3o("11.8"), 1) == 2e-12 and abs(float(h3o("11.8")) - 1.58e-12) < 0.005e-12, "5571 : 10^-11,8 ≈ 1,58e-12 → 2e-12")
# figure de l'échelle (n2) : valeurs des étiquettes = valeurs du corrigé
fig = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
for t in ("2a : pH = 2,0", "1a : pH = 3,00", "1b : pH = 4,40", "2b : pH = 7,40", "1c : pH = 8,70", "2c : pH = 11,3"):
    check(t in fig, f"figure n2 : étiquette « {t} »")

# ======================================================================== n7 : ballon
rho, pct, Ma, Mb, Vm = sp.Rational(101, 100), sp.Rational(6, 100), 60, 84, 24
c_vin = rho * 1000 * pct / Ma                         # mol/L
check(c_vin == sp.Rational(101, 100) and dec(c_vin, 1) == 1.0, "n7 q2 : c = 1,01 ≈ 1,0 mol/L")
check(rho * 1000 == 1010 and rho * 1000 * pct == sp.Rational(606, 10), "n7 q2 : 1 010 g et 60,6 g")
na, nb = c_vin * sp.Rational(5, 100), sp.Rational(500, 100) / Mb
check(cs(na, 3) == 5.05e-2 and cs(nb, 3) == 5.95e-2 and na < nb, "n7 q3 : 5,05e-2 < 5,95e-2 mol, acide limitant")
check(cs(nb - na, 2) == 9.0e-3, "n7 q3 : reste 9,0e-3 mol de HCO3−")
V = na * Vm
check(cs(V, 3) == 1.21 and cs(V, 2) == 1.2, "n7 q4 : V(CO2) = 1,21 ≈ 1,2 L")
Vb = sp.Rational(4, 3) * sp.pi * sp.Rational(75, 10) ** 3
check(cs(Vb, 3) == 1770 and V * 1000 < Vb, "n7 q4 : boule de 15 cm = 1,77e3 cm³ > V(CO2)")
D = (6 * V * 1000 / sp.pi) ** sp.Rational(1, 3)
check(round(float(D)) == 13 and V * 1000 == sp.Rational(1212), "n7 q4 : D = (6 × 1 212 / π)^(1/3) ≈ 13 cm")
n_req = (Vb / 1000) / Vm
check(cs(n_req, 3) == 7.36e-2, "n7 q5 : 7,36e-2 mol")
check(round(float(n_req / c_vin * 1000)) == 73 and cs(n_req * Mb, 2) == 6.2, "n7 q5 : 73 mL et 6,2 g")
check(80 > float(n_req / c_vin * 1000) and 7 > float(n_req * Mb), "n7 q5 : 80 mL et 7 g suffisent")

# ======================================================================== n8 : test de la relation
cs8 = [sp.Rational(1, 10 ** k) for k in range(1, 7)]
mes = [sp.Rational(x) for x in ("1.10", "2.04", "3.02", "4.01", "4.98", "5.81")]
u = sp.Rational(3, 100)
zs = [abs(m - pH(c)) / u for c, m in zip(cs8, mes)]
check([round(float(x), 1) for x in zs] == [3.3, 1.3, 0.7, 0.3, 0.7, 6.3], "n8 : quotients z")
check([float(x) <= 2 for x in zs] == [False, True, True, True, True, False], "n8 : compatibles de 1e-2 à 1e-5")
check(sp.Rational(1, 100) * 100 / sp.Rational(1, 10) == 10, "n8 q1 : V0 = c1 × V1 / c0 = 10,0 mL")
check(cs(h3o("5.81"), 2) == 1.5e-6, "n8 q5 : 10^-5,81 = 1,5e-6 mol/L")
for t in ("(a,3.3) (f,6.3)", "(b,1.3) (c,0.7) (d,0.3) (e,0.7)"):
    check(t in fig, f"figure n8 : barres {t}")
# programme Python : extrait, complété, exécuté
ex = TXT["exercices.txt"]
bloc = ex[ex.index("=== Problème - Tester la relation"):]
code = re.search(r"```python\n(.*?)```", bloc, re.S).group(1)
attendu = re.search(r"```console\n(.*?)```", bloc, re.S).group(1).strip()
check("    pH_att = ...  # à compléter" in code, "n8 : ligne à compléter présente")
corrige = re.search(r"```python\n(\s*pH_att = -log10\(c\[i\]\).*?)\n```", bloc, re.S).group(1)
complet = code.replace("    pH_att = ...  # à compléter", corrige.rstrip())
r = subprocess.run([sys.executable, "-c", complet], capture_output=True, text=True)
check(r.returncode == 0 and r.stdout.strip() == attendu, f"n8 : affichage du programme\n{r.stdout}\n{r.stderr}")

# ======================================================================== n9 : océans
h85, h24 = h3o("8.11"), h3o("8.04")
check(cs(h85, 2) == 7.8e-9 and cs(h24, 2) == 9.1e-9, "n9 q4 : 7,8e-9 et 9,1e-9")
rap = h24 / h85
check(sp.simplify(rap - sp.Integer(10) ** sp.Rational(7, 100)) == 0 and round(float(rap), 3) == 1.175,
      "n9 q4 : rapport 10^0,07 = 1,175")
check(round(float(rap - 1) * 100, 1) == 17.5 and round(9.1 / 7.8, 2) == 1.17, "n9 q4 : +17,5 % ; 9,1/7,8 ≈ 1,17")
lo, hi = sp.Rational("8.04") - sp.Rational("0.50"), sp.Rational("8.04") - sp.Rational("0.15")
check(lo == sp.Rational("7.54") and hi == sp.Rational("7.89"), "n9 q5 : 7,54 ≤ pH ≤ 7,89")
check(cs(h3o(hi), 2) == 1.3e-8 and cs(h3o(lo), 2) == 2.9e-8, "n9 q5 : 1,3e-8 ≤ [H3O+] ≤ 2,9e-8")
check(cs(sp.Integer(10) ** sp.Rational(15, 100), 2) == 1.4 and cs(sp.Integer(10) ** sp.Rational(1, 2), 2) == 3.2,
      "n9 q5 : facteurs 1,4 et 3,2")
check(lo > 7, "n9 q6 : pH 2100 > 7")
for t in ("1985 : 8,11", "2024 : 8,04", "2100 : entre 7,54 et 7,89", "(7.54,0) -- (7.89,0)"):
    check(t in fig, f"figure n9 : « {t} »")

# ======================================================================== n10 : poisson
M_tma = 3 * sp.Rational(120, 10) + 9 * 1 + 14
check(M_tma == 59, "n10 : M = 59,0 g/mol")
n_tma = sp.Rational(10, 1000) / M_tma
check(cs(n_tma, 2) == 1.7e-4, "n10 q5 : n(amine) = 1,7e-4 mol")
n_ac = 1 * sp.Rational(50, 10000)
check(cs(n_ac, 2) == 5.0e-3, "n10 q5 : n(acide) = 5,0e-3 mol")
check(round(5.0e-3 / 1.7e-4) == 29 and round(float(n_ac / n_tma)) == 30, "n10 q5 : environ 30 fois plus d'acide")

# ======================================================================== n11 : acide lactique
check(cs(h3o("7.40"), 2) == 4.0e-8 and cs(h3o("7.20"), 2) == 6.3e-8, "n11 q4 : 4,0e-8 et 6,3e-8")
check(cs(h3o("7.20") / h3o("7.40"), 2) == 1.6, "n11 q4 : facteur 10^0,2 ≈ 1,6")
check(7.20 < 7.35, "n11 q4 : acidose")
n_lac = (sp.Integer(15) - 1) * sp.Rational(1, 1000) * 5
check(cs(n_lac, 2) == 7.0e-2, "n11 q5 : n(acide lactique) = 7,0e-2 mol")
n_hc = sp.Integer(24) / 1000 * 5
check(n_hc == sp.Rational(12, 100) and n_hc > n_lac, "n11 q5 : 0,12 mol de HCO3− > 7,0e-2 mol")
check(cs(n_lac * sp.Rational(254, 10), 2) == 1.8, "n11 q5 : V(CO2) = 1,8 L")
check(cs(sp.Integer(10) ** sp.Rational(1, 10), 3) == 1.26, "n11 : 10^0,1 ≈ 1,26 (amplitude normale)")
for t in ("4{{,}}0\\\\times10^{{-8}}", "6{{,}}3\\\\times10^{{-8}}", "10^{{0{{,}}2}} \\\\approx 1{{,}}6"):
    check(t in fig, f"figure n11 : « {t} »")

# ======================================================================== cohérence générale
ids = re.findall(r"^Id:\s*(\S+)", ex, re.M)
check(len(ids) == 12 and len(set(ids)) == 12 and "5571" in ids, "12 exercices, Id distincts, 5571 conservé")
titres = re.findall(r"^=== (.+)$", ex, re.M)
check(len(set(titres)) == 12, "12 titres distincts")
types = [t.split(" - ")[0] for t in titres]
check(types == ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type bac"] * 2,
      "progression 3 Découverte + 4 Entraînement + 3 Problème + 2 Type bac")
check(not re.search(r"^\s*\[\\ce", TOUT, re.M), "aucune ligne d'aligned commençant par [\\ce (piège MathJax)")


# ---------------------------------------------------------------- reprise du 27/11 (audit)
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_433.txt').read_text(encoding='utf-8')
_sp = _ilu.spec_from_file_location('_figrep', _ICI / 'figures' / 'figures.py')
FMR = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FMR)
_ok = check
for _b in _EX.split("\n===\n"):
    if re.search(r"^=== Type (bac|examen)", _b, re.M):
        _en = _b.split("Énoncé:")[1].split("Étapes:")[0]
        _pts = [float(p.replace(",", ".")) for p in re.findall(r"^\d+\. \((\d+(?:,\d+)?) points?\)", _en, re.M)]
        _tot = re.search(r"Barème : (\d+(?:,\d+)?) points", _en)
        _ok(_tot is not None and abs(sum(_pts) - float(_tot.group(1).replace(",", "."))) < 1e-9
            and len(_pts) == len(re.findall(r"^## Question \d+ : ", _b, re.M)), f"barème : {_pts}")

_ok(FMR.FIGURES["en_n8_chaine"].count("{fiole}") == 6, "énoncé de « Tester la relation » : six fioles S0 à S5")
for _b in _EX.split("\n===\n"):
    if "Étapes:" in _b:
        for _p in re.split(r"^## Question \d+ : ", _b.split("Étapes:")[1].split("Solution:")[0], flags=re.M)[1:]:
            _ok("::: attention Erreur fréquente" in _p, "une erreur fréquente par question")


# ---------------------------------------------------------------- reprise du 27/11 (audit)
import re
import importlib.util as _ilu
from pathlib import Path as _P
_ICI = _P(__file__).resolve().parent
_EX = (_ICI / 'exercices.txt').read_text(encoding='utf-8')
_COURS = (_ICI / 'cours_433.txt').read_text(encoding='utf-8')
_sp = _ilu.spec_from_file_location('_figrep', _ICI / 'figures' / 'figures.py')
FMR = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(FMR)
def _ok(c, m):
    if not c:
        raise AssertionError('reprise du 27/11 : ' + m)
for _n in ("ex_n3_lewis", "ex_lewis_ethylamine", "ex_n10_lewis"):
    _ok("Stealth" not in FMR.FIGURES[_n], "question 1 : une seule espèce (pas la paire conjuguée) : " + _n)
for _n in ("ex_n3_paire_cor", "ex_ethylamine_paire_cor", "ex_n10_paire_cor"):
    _ok("Stealth" in FMR.FIGURES[_n], "question suivante : la paire conjuguée : " + _n)

print(f"{ok} contrôles justes, {len(erreurs)} erreur(s) ; {len(equations)} équations, {len(additions)} additions")
for e in erreurs:
    print("  ✗", e)
print("TOUT EST JUSTE" if not erreurs else "ERREURS À CORRIGER")
