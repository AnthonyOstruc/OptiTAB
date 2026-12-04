# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Avancement et bilan de matière » (physique-chimie Première, notion 481).

Chaque équation est contrôlée élément par élément et charge par charge (outils/quiz_chimie.py) ; chaque bilan est
RECALCULÉ par un tableau d'avancement générique (nombres stœchiométriques lus dans l'équation de l'énoncé, quantités
initiales recalculées depuis les masses, volumes et concentrations, fractions exactes) ; les programmes Python des
énoncés sont exécutés et leur affichage comparé ; figures relues (POINTS) ; énoncés sans vert ; données absentes du
cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import contextlib
import io
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
from quiz_chimie import ce, equilibree  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]


def norm(eq):
    return re.sub(r"\s+", " ", eq.replace("{", "").replace("}", "")).strip()


def equation(texte):
    """Première équation (avec ->) d'un texte, normalisée."""
    return next(norm(e) for e in ce(texte) if "->" in e)


def membres(eq):
    """'2 C4H10 + 13 O2 -> 8 CO2 + 10 H2O' -> ({'C4H10': 2, 'O2': 13}, {'CO2': 8, 'H2O': 10})."""
    g, d = eq.split("->")

    def lire(m):
        out = {}
        for t in re.split(r"\s\+\s", m.strip()):
            mm = re.fullmatch(r"(\d+)\s+(\S+)|(\S+)", t.strip())
            coef, sp = (int(mm.group(1)), mm.group(2)) if mm.group(1) else (1, mm.group(3))
            out[sp] = coef
        return out
    return lire(g), lire(d)


def bilan(eq, n0):
    """Tableau d'avancement : (xmax, réactifs limitants, état final) d'une transformation totale."""
    reac, prod = membres(eq)
    hyp = {sp: Fr(n0[sp]) / a for sp, a in reac.items()}
    xmax = min(hyp.values())
    lim = sorted(sp for sp, v in hyp.items() if v == xmax)
    fin = {sp: Fr(n0[sp]) - a * xmax for sp, a in reac.items()}
    fin.update({sp: Fr(n0.get(sp, 0)) + c * xmax for sp, c in prod.items()})
    return xmax, lim, fin


def nombres(tex):
    """Nombres décimaux d'un texte LaTeX, dans l'ordre (formules chimiques ignorées)."""
    s = re.sub(r"\\ce\{[^{}]*\}", "", tex)
    s = re.sub(r"\\ \\mathrm\{[^{}]*(\{[^{}]*\}[^{}]*)*\}", "", s)
    s = s.replace("$", "").replace(r"\,", "").replace("{,}", ".")
    return [Fr(m) for m in re.findall(r"(?<![A-Za-z_^\d.])(\d+(?:\.\d+)?)", s)]


def executer(code):
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, {})
    return sortie.getvalue().strip()


def code_de(texte):
    return re.search(r"```python\n(.*?)```", texte, re.S).group(1)


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_483.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_421.txt").read_text(encoding="utf-8")
romains = ("I", "II", "III", "IV", "V")
V.ok(all(f"## {r}. {p}" in cours for r, p in zip(romains, V.QUIZ["parties"])) and "## VI." not in cours, "parties = titres du cours (I à V)")
for mot in ("plomb", "PbI2", "iodure", "baryum", "BaSO4", "butane", "C4H10", "photosynth", "C6H12O6", "NH3 + 5", "4 Al",
            "CuO", "N2O4", "2 HI", "Cu(OH)2", "Fe + 2 H", "233{,}4", "461{,}0", "= 5{,}8", "0{,}78", "1{,}56", "fusée", "cartouche",
            "serre", "seringue"):
    V.ok(mot not in cours and mot not in exos and mot not in fiche, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), f"un schéma dans chacun des {len(V.QUESTIONS)} corrigés")
for n in ("a1_enonce", "c2_enonce", "ex_enonce"):
    V.ok(not any(s in FIG[n] for s in ("otGreen", "legV")), f"figure d'énoncé « {n} » sans vert")
textes = [EXO["contexte"]]
for q in V.QUESTIONS:
    textes += [q["enonce"], q["explication"]] + q.get("choix", []) + q.get("gauche", []) + q.get("droite", []) + q.get("etapes", [])
V.ok(not any('" + _' in t or '+ r"' in t for t in textes), "aucun morceau de code Python dans les textes affichés")

V.titre("Équations (éléments et charges)")
eqs = sorted({norm(e) for t in textes for e in ce(t) if re.search(r"\s(->|=)\s", e)})
for e in eqs:
    V.ok(equilibree(e), e)
V.ok(len(eqs) >= 12, f"{len(eqs)} équations contrôlées")

# ================================================================ quiz 1
V.titre("Quiz 1 : état initial, état final et avancement")
eq = equation(Q["a1"]["enonce"])
xm, lim, fin = bilan(eq, {"H2": 6, "O2": 2})
V.ok(eq == "2 H2 + O2 -> 2 H2O" and lim == ["O2"] and fin == {"H2": 2, "O2": 0, "H2O": 4}, "a1 : 6 H2 + 2 O2 → 2 H2 restantes et 4 H2O")
V.cle(Q["a1"], [nombres(c) == [fin["H2"], fin["H2O"]] and "dihydrogène" in c and "dioxygène" not in c for c in Q["a1"]["choix"]])
V.ok(POINTS["a1"] == {"H2": 6, "O2": 2, "H2_reste": 2, "H2O": 4} and FIG["a1_enonce"].count("circle (0.090)") == 12
     and FIG["a1_enonce"].count("circle (0.130)") == 4, "a1_enonce : 6 molécules H2 (12 atomes H) et 2 molécules O2 (4 atomes O)")
reac, prod = membres(equation(Q["a2"]["enonce"]))
V.ok(set(reac) | set(prod) == {"Ba^2+", "SO4^2-", "BaSO4"}, "a2 : ni Cl- ni Na+ dans l'équation : spectateurs")
V.vf(Q["a2"], False)
reac, prod = membres(equation(Q["a3"]["enonce"]))
V.saisies(Q["a3"], reac["CO2"] * Fr("0.050"), tol=Q["a3"]["tolerance"])
reac, prod = membres(equation(Q["a4"]["enonce"]))
n0 = {"NH3": Fr("2.0"), "O2": Fr("3.0")}


def expr(sp):
    if sp in reac:
        return f"${str(float(n0[sp])).replace('.', '{,}')} - {reac[sp]}x$"
    return f"${prod[sp]}x$"


attendu = [expr(ce(g)[0]) for g in Q["a4"]["gauche"]]
V.ok(Q["a4"]["droite"] == attendu, f"a4 : {attendu}")
eq = equation(Q["a5"]["enonce"])
reac, prod = membres(eq)
nCu, nHO = Fr("0.20") * Fr("15.0"), Fr("0.50") * Fr("10.0")
V.ok((nCu, nHO) == (3, 5), "a5 : 3,0 mmol de Cu2+ et 5,0 mmol de HO- (c × V en mmol)")
V.cle(Q["a5"], [nCu == nombres(Q["a5"]["choix"][0])[0], nHO - reac["HO-"] * 1 == 3, reac["HO-"] == 1, prod["Cu(OH)2"] * 2 == 2, False])

# ================================================================ quiz 2
V.titre("Quiz 2 : réactif limitant et état final")
xm, lim, fin = bilan(equation(Q["b1"]["enonce"]), {"Al": Fr("0.60"), "O2": Fr("0.60")})
V.ok(xm == Fr("0.15") and lim == ["Al"] and fin["O2"] == Fr("0.15"), "b1 : Al limitant, xmax = 0,15 mol, reste 0,15 mol de O2")
V.cle(Q["b1"], [c.startswith("l'aluminium") and nombres(c) == [xm] for c in Q["b1"]["choix"]])
xm, lim, fin = bilan(equation(Q["b2"]["enonce"]), {"Cu": Fr("0.40"), "O2": Fr("0.20")})
V.ok(lim == ["Cu", "O2"] and fin["Cu"] == 0 and fin["O2"] == 0 and fin["CuO"] == Fr("0.40"), "b2 : mélange stœchiométrique, 0,40 mol de CuO")
V.vf(Q["b2"], fin["Cu"] > 0)
xm, lim, fin = bilan(equation(Q["b3"]["enonce"]), {"Ba^2+": Fr("0.10") * 25, "SO4^2-": Fr("0.20") * 10})
V.ok(xm == 2 and lim == ["SO4^2-"], "b3 : SO4^2- limitant, xmax = 2,0 mmol")
V.saisies(Q["b3"], fin["BaSO4"] / 1000 * Fr("233.4"), tol=Q["b3"]["tolerance"])
V.ok(abs(Fr("2.5") / 1000 * Fr("233.4") - Fr("0.584")) < Fr("0.001"), "b3 : le refus 0,584 g correspond à l'erreur fréquente (ions baryum)")
et = Q["b4"]["etapes"]
V.ok(["équation" in et[0], "initiales" in et[1], "tableau" in et[2], "plus petite" in et[3], "x_{\\max}" in et[4]] == [True] * 5
     and equilibree(norm(ce(et[0])[0])), "b4 : ordre des étapes (équation équilibrée, quantités, tableau, xmax, état final)")
eq = equation(Q["b5"]["enonce"])
n_but = Fr("5.8") / Fr("58.0")
xm, lim, fin = bilan(eq, {"C4H10": n_but, "O2": Fr("0.78")})
V.ok(n_but == Fr("0.10") and xm == Fr("0.050") and lim == ["C4H10"], "b5 : 0,10 mol de butane, limitant, xmax = 0,050 mol")
V.cle(Q["b5"], [lim == ["O2"], nombres(Q["b5"]["choix"][1])[-1] == n_but, nombres(Q["b5"]["choix"][2])[0] == xm,
                nombres(Q["b5"]["choix"][3])[0] == fin["CO2"], nombres(Q["b5"]["choix"][4])[0] == fin["O2"]])

# ================================================================ quiz 3
V.titre("Quiz 3 : avancement final et Python")
reac, prod = membres(equation(Q["c1"]["enonce"]))
xf = Fr("1.56") / prod["HI"]
V.ok(xf == Fr("0.78") and xf < 1, "c1 : xf = 0,78 mol < xmax = 1,0 mol : non totale")
V.cle(Q["c1"], [nombres(c)[0] == xf and "non totale" in c for c in Q["c1"]["choix"]])
reac, prod = membres(equation(Q["c2"]["enonce"]))
xf = Fr("0.036") / Fr("24.0") / prod["H2"] * 1000
V.saisies(Q["c2"], xf, tol=Q["c2"]["tolerance"])
V.ok(xf == Fr("1.5") and reac["Fe"] == 1, "c2 : xf = 1,5 mmol = xmax (fer limitant) : totale")
code = code_de(Q["c3"]["enonce"])
aff = executer(code)
V.ok(aff == "0.15", f"c3 : le programme affiche {aff}")
V.vf(Q["c3"], aff == "0.2")
V.ok(executer(code.replace("min(", "max(")) == "0.2", "c3 : avec max, il afficherait 0.2 (erreur fréquente)")
ctx = {"nA": 0.60, "nB": 0.60, "a": 4, "b": 3, "r": 0.123456}
ctx["xmax"] = eval("min(nA / a, nB / b)", {}, ctx)
vals = [eval(g.strip("`"), {}, ctx) for g in Q["c4"]["gauche"]]
V.ok(abs(vals[0] - 0.15) < 1e-12 and abs(vals[1]) < 1e-12 and abs(vals[2] - 0.30) < 1e-12 and vals[3] == 0.12,
     "c4 : expressions exécutées : xmax = 0,15 ; Al restant 0 ; Al2O3 0,30 ; arrondi")
V.ok(len(set(Q["c4"]["droite"])) == 4 and "maximal" in Q["c4"]["droite"][0] and "restant" in Q["c4"]["droite"][1]
     and "formé" in Q["c4"]["droite"][2] and "arrondie" in Q["c4"]["droite"][3], "c4 : rôles distincts et bien appariés")
reac, prod = membres(equation(Q["c5"]["enonce"]))
xmax = Fr("0.50") / reac["N2O4"]
xf = Fr("0.40") / prod["NO2"]
V.cle(Q["c5"], [nombres(Q["c5"]["choix"][0])[0] == xmax, nombres(Q["c5"]["choix"][1])[0] == xf, xf < xmax,
                nombres(Q["c5"]["choix"][3])[0] == xmax - xf, xf == xmax])

# ================================================================ épreuve
V.titre("Épreuve : la pluie d'or")
ctxt = EXO["contexte"]
V.ok(all(t in ctxt for t in ("30{,}0", "20{,}0", "0{,}100", "0{,}69", "461{,}0")), "contexte : toutes les données")
eq = equation(ctxt)
nPb, nI = Fr("0.100") * Fr("20.0"), Fr("0.100") * Fr("30.0")
xm, lim, fin = bilan(eq, {"Pb^2+": nPb, "I-": nI})
V.ok(eq == "Pb^2+ + 2 I- -> PbI2" and xm == Fr("1.5") and lim == ["I-"] and fin["Pb^2+"] == Fr("0.5"),
     "bilan : I- limitant (pourtant plus abondant), xmax = 1,50 mmol, reste 0,50 mmol de Pb2+")
reac, prod = membres(eq)
V.ok("K+" not in reac and "NO3-" not in reac, "x1 : K+ et NO3- absents de l'équation")
V.cle(Q["x1"], [c.startswith("des ions spectateurs") for c in Q["x1"]["choix"]])
V.saisies(Q["x2"], nI, tol=Q["x2"]["tolerance"])
V.cle(Q["x3"], [c == f"$3{{,}}00 - {reac['I-']}x$" for c in Q["x3"]["choix"]])
V.cle(Q["x4"], ["iodure" in c and nombres(c) == [xm] for c in Q["x4"]["choix"]])
m = fin["PbI2"] / 1000 * Fr("461.0")
V.saisies(Q["x5"], m, tol=Q["x5"]["tolerance"])
xf = Fr("0.69") / Fr("461.0") * 1000
V.ok(abs(xf - xm) / xm < Fr(1, 100), f"x6 : xf = {float(xf):.4f} mmol ≈ xmax (écart < 1 %, masse donnée à 2 chiffres)")
V.vf(Q["x6"], True)
V_st = reac["I-"] * nPb / Fr("0.100")
V.cle(Q["x7"], [nombres(c)[0] == V_st for c in Q["x7"]["choix"]])
code = code_de(Q["x8"]["enonce"])
aff = executer(code)
aff4 = executer(code.replace("3.00", "4.00"))
aff_max = executer(code.replace("min(", "max("))
V.ok(aff == "1.5 0.5 0.0" and aff4 == "2.0 0.0 0.0" and aff_max.endswith("-1.0"), f"x8 : affichages {aff} | {aff4} | max : {aff_max}")
ch = Q["x8"]["choix"]
V.cle(Q["x8"], [f"`{aff}`" in ch[0], aff_max == aff, nombres(ch[2])[0] == fin["Pb^2+"], f"`{aff4}`" in ch[3], False])

# ================================================================ figures
V.titre("Figures")
P = POINTS
V.ok(abs(P["a3"]["n"] - 0.30) < 1e-12 and "0{,}30" in FIG["a3_corrige"], "a3_corrige : 0,30 mol")
V.ok(P["a4"]["coef"] == [4, 5, 4, 6] and all(t in FIG["a4_corrige"] for t in ("2{,}0 - 4x", "3{,}0 - 5x", "$4x$", "$6x$")), "a4_corrige : tableau")
V.ok(P["a5"]["Cu"] == 3.0 and P["a5"]["HO"] == 5.0 and P["a5"]["HO_x1"] == 3.0, "a5_corrige : 3,0 ; 5,0 ; 3,0 mmol")
V.ok(all(abs(a - b) < 1e-12 for a, b in zip(P["b1"]["hyp"], [0.15, 0.20])) and abs(P["b1"]["O2_reste"] - 0.15) < 1e-12, "b1_corrige : hypothèses 0,15 et 0,20")
V.ok(P["b2"]["hyp"][0] == P["b2"]["hyp"][1] and abs(P["b2"]["CuO"] - 0.40) < 1e-12, "b2_corrige : stœchiométrique")
V.ok(abs(P["b3"]["m"] - 0.4668) < 1e-9 and "0{,}467" in FIG["b3_corrige"], "b3_corrige : 0,467 g")
V.ok(P["b5"]["final"][1:] == [0.78 - 0.65, 0.40, 0.50] or all(abs(a - b) < 1e-9 for a, b in zip(P["b5"]["final"][1:], [0.13, 0.40, 0.50])),
     "b5_corrige : état final 0 ; 0,13 ; 0,40 ; 0,50")
V.ok(abs(P["c1"]["xf"] - 0.78) < 1e-12 and abs(P["c1"]["reste"] - 0.22) < 1e-12, "c1_corrige : 0,78 et 0,22 mol")
V.ok(abs(P["c2"]["n"] - 1.5e-3) < 1e-15 and "36" in FIG["c2_enonce"], "c2 : 36 mL → 1,5 mmol")
V.ok(abs(P["c3"]["min"] - 0.15) < 1e-12 and abs(P["c3"]["max"] - 0.20) < 1e-12, "c3_corrige : min 0,15 ; max 0,20")
V.ok(abs(P["c4"]["Al2O3"] - 0.30) < 1e-12 and abs(P["c4"]["Al_reste"]) < 1e-12, "c4_corrige : valeurs")
V.ok(P["c5"]["xf"] == 0.2 and abs(P["c5"]["reste"] - 0.30) < 1e-12, "c5_corrige : xf 0,20 ; reste 0,30 mmol")
V.ok(P["epreuve"] == {"V1": 20.0, "V2": 30.0, "c": 0.100, "M": 461.0, "m": 0.69}, "ex_enonce : mêmes données que le contexte")
V.ok(P["x2"] == {"I": 3.0, "Pb": 2.0} and P["x4"]["xmax"] == 1.5 and abs(P["x5"]["m"] - 0.6915) < 1e-9, "x2, x4, x5 : 3,00 ; 1,50 ; 0,692")
V.ok(abs(P["x6"]["xf"] * 1000 - 1.4967) < 1e-3 and abs(P["x7"]["V"] - 40.0) < 1e-12, "x6, x7 : 1,50 mmol ; 40,0 mL")
V.ok(P["x8"]["affiche"] == [float(v) for v in aff.split()], "x8_corrige : même affichage que le programme")

V.fin()
