# -*- coding: utf-8 -*-
"""Vérifications du quiz « Stratégies de synthèse organique » (notion 443).

Équations équilibrées (éléments et charges) et catégories de réactions déduites des formules ; rendements, masses
maximales, économies d'atomes, avancement à l'équilibre et rendements globaux recalculés ; plaques de CCM relues sur
le dessin (taches par piste, rapports frontaux) ; molécule de la question de protection relue (quiz_chemfig) ;
programme Python exécuté, distracteurs reproduits.

    python verif_quiz.py
"""
import contextlib
import io
import math
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
from quiz_chemfig import Molecule, masse_txt, meme_nom  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS


def ce(texte):
    return re.findall(r"\\ce\{((?:[^{}]|\{[^{}]*\})*)\}", texte)


def espece(t):
    """« CH3-CH2-COO- » -> (Counter des éléments, charge). Le dernier « - » ou « + » final est la charge."""
    t = t.strip()
    m = re.match(r"(\d+)\s+(.*)", t)
    k, t = (int(m.group(1)), m.group(2)) if m else (1, t)
    charge = 0
    if t.endswith("-") and not t.endswith("--"):
        charge, t = -1, t[:-1]
    elif t.endswith("+"):
        charge, t = 1, t[:-1]
    f = re.sub(r"[-=~]", "", t)

    def groupe(s, i):
        c = Counter()
        while i < len(s):
            if s[i] == "(":
                sous, i = groupe(s, i + 1)
                mm = re.match(r"\d+", s[i:])
                n = int(mm.group()) if mm else 1
                i += mm.end() if mm else 0
                for e, v in sous.items():
                    c[e] += v * n
            elif s[i] == ")":
                return c, i + 1
            else:
                mm = re.match(r"([A-Z][a-z]?)(\d*)", s[i:])
                c[mm.group(1)] += int(mm.group(2)) if mm.group(2) else 1
                i += mm.end()
        return c, i

    c = groupe(f, 0)[0]
    return Counter({e: v * k for e, v in c.items()}), charge * k, f, charge


def membre(m):
    return [espece(t) for t in re.split(r"\s\+\s", m.strip())]


def reaction(texte):
    """Recolle les morceaux \\ce d'un texte -> (réactifs, produits)."""
    morceaux = []
    for m in ce(texte):
        morceaux.append(m)
        if "->" in m or "<=>" in m:
            break
    s = " ".join(morceaux)
    g, d = re.split(r"\s*(?:->|<=>)\s*", s)
    return membre(g), membre(d)


def equilibree(g, d):
    cg, cd = Counter(), Counter()
    for c, q, _, _ in g:
        cg.update(c)
        cg["charge"] += q
    for c, q, _, _ in d:
        cd.update(c)
        cd["charge"] += q
    return +cg == +cd and cg["charge"] == cd["charge"]


def categorie(g, d):
    if len(g) == 2 and len(d) == 1:
        return "addition"
    if len(g) == 1 and len(d) == 2:
        return "élimination"
    if len(g) == 2 and len(d) == 2:
        for cr, _, _, qr in g:
            for cp, _, _, qp in d:
                moins_h = cr.copy()
                moins_h["H"] -= 1
                if qr == 0 and qp == -1 and +moins_h == +cp:
                    return "acide-base"
        return "substitution"
    return "?"


def ccm(fig, y0=0.6, echelle=0.6):
    """Taches par piste lues sur le dessin : {piste: [h en cm]}."""
    pistes = {round(float(x), 2): p for x, p in re.findall(r"\\node\[(?:leg|legV),anchor=north\] at \(([\d.]+),-0\.05\) \{(\w+)\}", fig)}
    taches = {p: [] for p in pistes.values()}
    for x, y in re.findall(r"\\fill\[otNavy\] \(([\d.]+),([\d.]+)\) ellipse", fig):
        taches[pistes[round(float(x), 2)]].append(round((float(y) - y0) / echelle, 3))
    return taches


V.titre("structure")
V.structure()
for nom, tex in FIG.items():
    if nom.endswith("_enonce"):
        V.ok("otGreenDark" not in tex and "legV" not in tex, f"{nom} : aucune réponse en vert dans l'énoncé")
V.ok("eau piégée" not in FIG["b1_enonce"] and "eau formée" not in FIG["b1_enonce"], "b1 : l'énoncé ne nomme pas l'eau piégée")

# ---------------------------------------------------------------- quiz 1
V.titre("a1 à a3")
V.cle(Q["a1"], [True, False, False, False])
V.vf(Q["a2"], False)
V.cle(Q["a3"], [True, True, True, False, False])
# volumes du protocole : 2-méthylpropan-1-ol (M = 74,1 ; ρ = 0,80) et acide propanoïque (M = 74,1 ; ρ = 0,99)
n_al, n_ac = 14 * 0.80 / 74.1, 22 * 0.99 / 74.1
V.ok(abs(n_al - 0.150) < 0.003 and abs(n_ac - 0.300) < 0.008, f"protocole : {n_al:.3f} mol d'alcool, {n_ac:.3f} mol d'acide")

V.titre("a4 — rendement")
a4 = POINTS["a4"]
V.ok(masse_txt("C7H14O2") == a4["M_ester"], "M(propanoate de 2-méthylpropyle, C7H14O2) = 130")
V.ok(abs(a4["m_max"] - 19.5) < 1e-9 and abs(a4["eta"] - 0.7385) < 1e-3, f"m_max = {a4['m_max']} g ; η = {a4['eta']:.4f}")
V.saisies(Q["a4"], 100 * a4["eta"], tol=1)
V.ok(round(100 * a4["m"] / (a4["n_acide"] * a4["M_ester"])) == 37, "erreur fréquente : 37 % avec l'acide")

V.titre("a5")
V.ok(len(Q["a5"]["etapes"]) == 5 and "Distiller" in Q["a5"]["etapes"][3], "ordre : refroidir, séparer, laver, distiller, identifier")

# ---------------------------------------------------------------- quiz 2
V.titre("b1, b2")
V.cle(Q["b1"], [True, False, False, False])
V.vf(Q["b2"], True)

V.titre("b3 — CCM")
b3 = POINTS["b3"]
t = ccm(FIG["b3_enonce"])
V.ok(t == ccm(FIG["b3_corrige"]), "énoncé et corrigé : mêmes taches")
V.ok(t["A"] == [b3["h_alcool"]] and t["E"] == [b3["h_ester"]] and sorted(t["B"]) == sorted([b3["h_alcool"], b3["h_ester"]]),
     f"taches lues : {t}")
rf_e, rf_a = b3["h_ester"] / b3["H"], b3["h_alcool"] / b3["H"]
V.ok(abs(rf_e - 0.55) < 1e-9 and abs(rf_a - 0.30) < 1e-9, f"R_f = {rf_e:.2f} et {rf_a:.2f}")
V.cle(Q["b3"], [b3["h_alcool"] in t["B"], len(t["B"]) == 1, abs(rf_e - 0.55) < 0.005, abs(rf_a - 0.30) < 0.005, False])

V.titre("b4 — catégories")
for g_txt, d in zip(Q["b4"]["gauche"], Q["b4"]["droite"]):
    g, p = reaction(g_txt)
    V.ok(equilibree(g, p), f"équilibrée : {' '.join(ce(g_txt))}")
    V.ok(categorie(g, p) == d, f"catégorie : {categorie(g, p)}")
V.ok(len(set(Q["b4"]["droite"])) == 4, "catégories distinctes")

V.titre("b5 — excès d'alcool")
b5 = POINTS["b5"]
a_, b_, c_ = 3.0, -12.0, 8.0
x = (-b_ - math.sqrt(b_ * b_ - 4 * a_ * c_)) / (2 * a_)
x2 = (-b_ + math.sqrt(b_ * b_ - 4 * a_ * c_)) / (2 * a_)
V.ok(abs(x * x / ((1 - x) * (2 - x)) - 4.0) < 1e-9 and abs(x - b5["x"]) < 1e-9, f"x = {x:.4f} mol (autre racine {x2:.2f} > 1)")
V.saisies(Q["b5"], 100 * x, tol=0.6)
x_eq = (8 - math.sqrt(64 - 4 * 3 * 4)) / 6   # mélange équimolaire : 3 x² - 8 x + 4 = 0
V.ok(abs(x_eq ** 2 / (1 - x_eq) ** 2 - 4.0) < 1e-9 and abs(100 * x_eq - 66.67) < 0.01, "rappel : 67 % pour un mélange équimolaire")

# ---------------------------------------------------------------- quiz 3
V.titre("c1 — rendement global")
g1 = math.prod(POINTS["c1"])
V.ok(abs(g1 - 0.6072) < 1e-4 and abs(POINTS["c1_vals"][-1] - 100 * g1) < 1e-9, f"η = {g1:.4f}")
moy = sum(POINTS["c1"]) / 3
V.cle(Q["c1"], [abs(100 * g1 - v) < 0.5 for v in (61, 85, 75, 255)])
V.ok(abs(100 * moy - 85) < 0.5 and min(POINTS["c1"]) == 0.75 and abs(100 * sum(POINTS["c1"]) - 255) < 1e-9,
     "distracteurs : moyenne 85 %, plus faible 75 %, somme 255 %")

V.titre("c2, c3 — économie d'atomes")
V.vf(Q["c2"], False)
c3 = POINTS["c3"]
g, p = reaction(Q["c3"]["enonce"])
V.ok(equilibree(g, p), "équation du 1-bromobutane équilibrée")
V.ok(masse_txt("C4H10O") == c3["M_alcool"] and abs(masse_txt("HBr") - c3["M_HBr"]) < 1e-9
     and abs(masse_txt("C4H9Br") - c3["M_produit"]) < 1e-9, "masses molaires des données")
V.ok(abs(c3["EA"] - 0.8838) < 1e-4, f"EA = {c3['EA']:.4f}")
V.saisies(Q["c3"], 100 * c3["EA"], tol=0.6)
V.ok(round(100 / c3["EA"]) == 113, "erreur fréquente : 113 % en inversant")

V.titre("c4 — protection")
m4 = Molecule(POINTS["c4"])
V.ok(m4.familles() == {"alcool", "aldéhyde"} and meme_nom("3-hydroxy-2,2-diméthylpropanal", m4.noms()),
     f"molécule : {m4.brute()}, {m4.familles()}, {m4.noms()}")

V.titre("c5 — deux voies")
v1, v2 = math.prod(POINTS["c5"]["voie1"]), math.prod(POINTS["c5"]["voie2"])
V.ok(abs(v1 - 0.504) < 1e-9 and abs(v2 - 0.6375) < 1e-9, f"η1 = {v1:.4f} ; η2 = {v2:.4f}")
V.ok(r"\approx 50~\%" in FIG["c5_corrige"] and r"\approx 64~\%" in FIG["c5_corrige"], "rendements globaux du corrigé")
V.cle(Q["c5"], [v2 > v1, abs(v1 - 0.80) < 0.005, True, True, False])

# ---------------------------------------------------------------- épreuve
V.titre("épreuve — éthanoate de benzyle")
ex = POINTS["ex"]
g, p = reaction(EXO_CTX := V.QUIZ["quiz"][3]["contexte"])
V.ok(equilibree(g, p), "équation de l'estérification équilibrée")
V.ok([masse_txt(f) for f in ("C2H4O2", "C7H8O", "C9H10O2", "H2O")] == [ex["M_acide"], ex["M_alcool"], ex["M_ester"], ex["M_eau"]],
     "masses molaires des données")
V.ok(abs(ex["n_alcool"] - 0.100) < 1e-12 and ex["n_alcool"] < ex["n_acide"], "alcool limitant : 0,100 mol")
V.cle(Q["x1"], [True, False, False, False])
V.vf(Q["x2"], True)
V.cle(Q["x3"], [ex["n_alcool"] < ex["n_acide"], ex["n_acide"] < ex["n_alcool"], False, False])
V.ok(abs(ex["m_max"] - 15.0) < 1e-9, f"m_max = {ex['m_max']} g")
V.saisies(Q["x4"], ex["m_max"], tol=0.1)
V.ok(abs(ex["eta"] - 0.76) < 1e-9, f"η = {ex['eta']}")
V.saisies(Q["x5"], 100 * ex["eta"], tol=0.6)

V.titre("x6 — CCM")
t6 = ccm(FIG["x6_enonce"])
V.ok(t6 == ccm(FIG["x6_corrige"]), "énoncé et corrigé : mêmes taches")
V.ok(sorted(t6["P1"]) == sorted([ex["h_alcool"], ex["h_ester"]]) and t6["P2"] == [ex["h_ester"]] == t6["E"]
     and t6["B"] == [ex["h_alcool"]], f"taches lues : {t6}")
rf = ex["h_ester"] / ex["H"]
V.cle(Q["x6"], [ex["h_alcool"] in t6["P1"], ex["h_alcool"] in t6["P2"], abs(rf - 0.62) < 0.005,
                ex["h_alcool"] == ex["h_ester"], t6["P2"] == t6["E"]])

V.titre("x7 — programme Python")
code = re.search(r"```python\n(.*?)```", Q["x7"]["enonce"], re.S).group(1)


def executer(source):
    tampon = io.StringIO()
    with contextlib.redirect_stdout(tampon):
        exec(source, {})
    return tampon.getvalue().strip()


sortie = executer(code)
V.ok(sortie == "0.89 0.76", f"programme exécuté : {sortie}")
V.cle(Q["x7"], [c.strip("`") == sortie for c in Q["x7"]["choix"]])
V.ok(executer(code.replace("min(", "max(")) == Q["x7"]["choix"][1].strip("`"), "distracteur : max au lieu de min")
inv = code.replace('M["ester"] / (M["acide"] + M["alcool"])', '(M["acide"] + M["alcool"]) / M["ester"]')
V.ok(executer(inv) == Q["x7"]["choix"][2].strip("`"), "distracteur : rapport inversé")
V.ok(" ".join(reversed(sortie.split())) == Q["x7"]["choix"][3].strip("`"), "distracteur : ordre d'affichage")

V.titre("x8")
V.ok(abs(ex["EA"] - 0.8929) < 1e-4, f"EA = {ex['EA']:.4f}")
V.cle(Q["x8"], [True, False, abs(ex["EA"] - 0.89) < 0.005, abs((1 - ex["EA"]) - 0.24) < 0.01, False])

V.fin()
