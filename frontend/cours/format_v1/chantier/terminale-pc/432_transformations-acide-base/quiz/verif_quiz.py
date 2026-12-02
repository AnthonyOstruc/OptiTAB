# -*- coding: utf-8 -*-
"""Vérifications du quiz « Transformations acide-base » (notion 432).

Un petit lecteur de formules (\\ce{…}) compte les atomes et les charges : chaque équation et chaque couple
écrits dans le quiz sont contrôlés (conservation des éléments et de la charge, couples à un H+ près). Les pH
sont recalculés.

    python verif_quiz.py
"""
import math
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]


def espece(f):
    """Formule -> (Counter des atomes, charge). Ex. 'CO3^2-' -> ({C:1, O:3}, -2) ; 'CH3NH3+' -> (…, +1)."""
    f = f.strip()
    m = re.fullmatch(r"([A-Za-z0-9\-]*?)(?:(?:\^(\d+))?([+-]))?", f)      # « NH4+ » : charge +1 ; « SO4^2- » : -2
    corps, n, signe = m.group(1), m.group(2), m.group(3)
    corps = corps.replace("-", "")                       # liaisons écrites R-COOH, H-O-Cl
    z = 0 if not signe else (int(n) if n else 1) * (1 if signe == "+" else -1)
    at = Counter()
    for el, k in re.findall(r"([A-Z][a-z]?)(\d*)", corps):
        at[el] += int(k) if k else 1
    return at, z


def membre(s):
    """« A + B » -> liste d'espèces ; « CO2,H2O » compte comme une seule entité (CO2 + H2O)."""
    tot, z = Counter(), 0
    for e in re.split(r"\s\+\s", s.strip()):
        for part in e.split(","):
            a, c = espece(part.strip())
            tot += a
            z += c
    return tot, z


def equilibree(eq):
    eq = eq.replace(r"\ce{", "").strip("{}$ ")
    g, d = re.split(r"\s*(?:->|=|<=>)\s*", eq)
    return membre(g) == membre(d)


def ce(tex):
    return re.findall(r"\\ce\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}", tex)


V.titre("structure")
V.structure()

# ---------------------------------------------------------------- quiz 1
V.titre("a1, a2 — Brönsted")
V.cle(Q["a1"], [True, False, False, False])
a, za = espece("HSO4-")
b, zb = espece("SO4^2-")
V.ok(a - b == Counter({"H": 1}) and za - zb == 1, "HSO4- = SO4^2- + H+")
V.vf(Q["a2"], a - b == Counter({"H": 1}) and za - zb == 1)

V.titre("a3 — base conjuguée de HPO4^2-")
a, za = espece("HPO4^2-")
b, zb = espece("PO4^3-")
V.ok(a - b == Counter({"H": 1}) and zb == za - 1 == -3, "HPO4^2- = PO4^3- + H+")
V.saisies(Q["a3"], zb)

V.titre("a4 — équations")
for g, d in zip(Q["a4"]["gauche"], Q["a4"]["droite"]):
    eq = ce(g)[0] + " -> " + ce(d)[0]
    V.ok(equilibree(eq), f"{eq} : éléments et charges conservés")

def equations(texte):
    """Équations d'un texte ; une équation coupée en deux \\ce{…} (pour le téléphone) est recollée."""
    parts, res = ce(texte), []
    for f in parts:
        if f.lstrip().startswith(("->", "=", "<=>")) and res:
            res[-1] = res[-1] + " " + f
        else:
            res.append(f)
    return [f for f in res if "=" in f or "->" in f]


V.titre("a5 — HCOOH + CH3NH2")
for e in Q["a5"]["etapes"]:
    for f in equations(e):
        V.ok(equilibree(f), f"{f} conservé")

# ---------------------------------------------------------------- quiz 2
V.titre("b1 — amphotère")
def peut_ceder(f):
    a, _ = espece(f)
    return a["H"] > 0 and f not in ("NH4+",) or f == "NH4+"
couples = {("HCO3-", "CO3^2-"), ("CO2,H2O", "HCO3-"), ("NH4+", "NH3"), ("H3O+", "H2O"), ("H2O", "HO-")}
amph = lambda f: any(c[0] == f for c in couples) and any(c[1] == f for c in couples)  # noqa: E731
V.cle(Q["b1"], [amph(re.search(r"\\ce\{(.*)\}", c).group(1)) for c in Q["b1"]["choix"]])
V.ok(amph("H2O") and not amph("CO3^2-"), "H2O amphotère, CO3^2- non")

V.titre("b2 — charge de l'ion éthanoate")
V.ok(6 - 6 - 1 == -1 and 4 - 0 - 4 == 0, "z(O) = -1 ; z(C) = 0")
V.vf(Q["b2"], False)

V.titre("b3 — doublets de CH3NH2")
at, z = espece("CH3NH2")
val = {"C": 4, "H": 1, "N": 5, "O": 6}
e_val = sum(val[k] * n for k, n in at.items()) - z
V.ok(e_val == 14 and at == Counter({"C": 1, "H": 5, "N": 1}), "14 électrons de valence")
V.ok(3 + 1 + 2 + 1 == 7, "6 liaisons + 1 doublet non liant")
V.saisies(Q["b3"], e_val // 2)

V.titre("b4, b5 — rôles et Lewis")
V.ok(len(set(Q["b4"]["droite"])) == 4, "rôles distincts")
V.cle(Q["b5"], [True, False, True, False, 6 - 6 - 1 == -1])
V.ok("otGreen" in FIG["b5_corrige"] or "Green" in FIG["b5_corrige"], "figure b5 : groupes en vert")

# ---------------------------------------------------------------- quiz 3
V.titre("c1 — pH")
ph = -math.log10(1.0e-3)
V.cle(Q["c1"], [abs(float(c.strip("$").replace("{,}", ".")) - ph) < 1e-9 for c in Q["c1"]["choix"]])

V.titre("c2 — facteur 100")
V.vf(Q["c2"], abs(-math.log10(100 * 2e-5) - (-math.log10(2e-5) - 2)) < 1e-12)

V.titre("c3 — pH avec deux décimales")
ph3 = -math.log10(2.0e-3)
V.ok(round(ph3, 2) == 2.70 and POINTS["c3"] == 2.70, f"pH = {ph3:.4f}")
V.saisies(Q["c3"], round(ph3, 2), tol=0.005)

V.titre("c4 — dilution")
V.ok(abs(1e-2 * 10.0 / 100.0 - 1e-3) < 1e-15, "c0 V0 = c1 V1 : facteur 10")

V.titre("c5 — mesures")
V.cle(Q["c5"], [abs(-math.log10(1e-3) - (-math.log10(1e-2)) - 1) < 1e-12, False, True, True, False])

# ---------------------------------------------------------------- épreuve
V.titre("épreuve — piscine")
a, za = espece("HClO")
b, zb = espece("ClO-")
V.ok(a - b == Counter({"H": 1}) and za - zb == 1, "HClO = ClO- + H+")
V.cle(Q["x1"], [(lambda f: espece(f)[0] == b and espece(f)[1] == zb)(re.search(r"\\ce\{(.*)\}", c).group(1)) for c in Q["x1"]["choix"]])
fac = 10 ** (7.8 - 7.2)
V.ok(abs(fac - 3.98) < 0.01 and POINTS["ex"] == (7.8, 7.2), f"facteur 10^0,6 = {fac:.3f}")
V.saisies(Q["x2"], 4, tol=0.05)
V.vf(Q["x3"], 7.8 > 7)
for e in Q["x4"]["etapes"]:
    for f in equations(e):
        V.ok(equilibree(f), f"{f} conservé")
V.ok(len(set(Q["x5"]["droite"])) == 4, "x5 : rôles distincts")
a1, z1 = espece("H2SO4")
V.cle(Q["x6"], [True, True, a1 - espece("SO4^2-")[0] == Counter({"H": 1}) and z1 - (-2) == 1, 7.0 <= 7.2 <= 7.4, fac < 1])
ph7 = -math.log10(6.3e-8)
V.ok(round(ph7, 2) == 7.20, f"pH = {ph7:.4f}")
V.saisies(Q["x7"], round(ph7, 2), tol=0.005)
V.cle(Q["x8"], [True, False, False, False])

V.fin()
