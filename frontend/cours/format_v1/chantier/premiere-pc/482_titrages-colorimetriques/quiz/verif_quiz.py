# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Titrages colorimétriques » (physique-chimie Première, notion 482).

Chaque équation est contrôlée élément par élément et charge par charge (outils/quiz_chimie.py) ; chaque relation à
l'équivalence est RECALCULÉE à partir des nombres stœchiométriques lus dans l'équation de l'énoncé (n_titré / a =
n_titrant / b), en fractions exactes ; dilutions, écarts relatifs et concentrations en masse recalculés ; figures
relues (POINTS) ; énoncés sans vert ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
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


def coefs(eq):
    """Nombres stœchiométriques des réactifs : '2 A + B -> C' -> {'A': 2, 'B': 1}."""
    out = {}
    for t in re.split(r"\s\+\s", eq.split("->")[0].strip()):
        mm = re.fullmatch(r"(\d+)\s+(\S+)|(\S+)", t.strip())
        coef, sp = (int(mm.group(1)), mm.group(2)) if mm.group(1) else (1, mm.group(3))
        out[sp] = coef
    return out


def titre(eq, titre_sp, titrant_sp, n_titrant):
    """Quantité d'espèce titrée à l'équivalence : n_titré = a / b × n_titrant."""
    c = coefs(eq)
    return Fr(c[titre_sp], c[titrant_sp]) * n_titrant


def nombres(tex):
    """Nombres décimaux d'un texte LaTeX, dans l'ordre (formules chimiques et exposants ignorés)."""
    s = re.sub(r"\\ce\{[^{}]*\}", "", tex)
    s = re.sub(r"\\mathrm\{[^{}]*(\{[^{}]*\}[^{}]*)*\}", "", s)
    s = re.sub(r"\\times\s*10\^\{(-?\d+)\}", r"e\1", s)
    s = s.replace("$", "").replace(r"\,", "").replace("{,}", ".").replace(r"\ ", " ")
    out = []
    for m, e in re.findall(r"(?<![A-Za-z_^\d.])(\d+(?:\.\d+)?)\s*(e-?\d+)?", s):
        out.append(Fr(m) * (Fr(10) ** int(e[1:]) if e else 1))
    return out


def proche(a, b, rel=Fr(1, 200)):
    return abs(Fr(a) - Fr(b)) <= rel * abs(Fr(b))


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_484.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_422.txt").read_text(encoding="utf-8")
romains = ("I", "II", "III", "IV")
V.ok(all(f"## {r}. {p}" in cours for r, p in zip(romains, V.QUIZ["parties"])) and "## V." not in cours, "parties = titres du cours (I à IV)")
for mot in ("cérium", "Ce^4+", "ferroïne", "bromure", "Br-", "fixateur", "chlorose", "engrais", "Mohr", "photograph",
            "13{,}6", "12{,}4", "0{,}0250", "158{,}1", "14{,}5", "11{,}8", "0{,}0300", "0{,}0962", "0{,}0122", "0{,}0150",
            "0{,}0500", "200\\ \\mathrm{g"):
    V.ok(mot not in cours and mot not in exos and mot not in fiche, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), f"un schéma dans chacun des {len(V.QUESTIONS)} corrigés")
for n in ("a1_enonce", "ex_enonce"):
    V.ok(not any(s in FIG[n] for s in ("otGreen", "legV")), f"figure d'énoncé « {n} » sans vert")
V.ok("titrante" not in FIG["a1_enonce"] and "titrée" not in FIG["a1_enonce"], "a1_enonce : ne donne pas la réponse (ni « titrante » ni « titrée »)")
textes = [EXO["contexte"]]
for q in V.QUESTIONS:
    textes += [q["enonce"], q["explication"]] + q.get("choix", []) + q.get("gauche", []) + q.get("droite", []) + q.get("etapes", [])
V.ok(not any('" + _' in t or '+ r"' in t for t in textes), "aucun morceau de code Python dans les textes affichés")

V.titre("Équations (éléments et charges)")
eqs = sorted({norm(e) for t in textes for e in ce(t) if re.search(r"\s(->|=)\s", e)})
for e in eqs:
    V.ok(equilibree(e), e)
V.ok(len(eqs) >= 4, f"{len(eqs)} équations contrôlées")

# ================================================================ quiz 1
V.titre("Quiz 1 : principe et équivalence")
V.cle(Q["a1"], [c == "la solution titrante" for c in Q["a1"]["choix"]])
V.vf(Q["a2"], False)
V.ok("rapide" in Q["a2"]["explication"] and "totale" in Q["a2"]["explication"] and "unique" in Q["a2"]["explication"],
     "a2 : rapide, totale, unique")
eq = equation(Q["a3"]["enonce"])
c1 = titre(eq, "Fe^2+", "Ce^4+", Fr("0.0500") * Fr("13.6")) / Fr("20.0")
V.ok(c1 == Fr("0.034"), f"a3 : c1 = {float(c1)} mol/L")
V.saisies(Q["a3"], c1, tol=Q["a3"]["tolerance"])
V.ok(proche(Fr("0.0500") * Fr("20.0") / Fr("13.6"), Fr("0.0735")), "a3 : le refus 0,0735 est l'erreur fréquente (volumes inversés)")
n0 = c1 * 20
etats = []
for v in (0, 5, Fr("13.6"), 20):
    fe, cei = n0 - Fr("0.0500") * v, Fr("0.0500") * v - n0
    etats.append("aucun" if v == 0 else ("Ce limitant" if fe > 0 else ("stœchio" if fe == 0 else "Ce excès")))
V.ok(etats == ["aucun", "Ce limitant", "stœchio", "Ce excès"], f"a4 : états recalculés {etats}")
dr = Q["a4"]["droite"]
V.ok("aucun produit" in dr[0] and "limitant" in dr[1] and "stœchiométriques" in dr[2] and "en excès" in dr[3], "a4 : appariements")
eq = equation(Q["a5"]["enonce"])
nE = Fr("1.00e-2") * Fr("14.5") / 1000
nFe = titre(eq, "Fe^2+", "Cr2O7^2-", nE)
c1 = nFe / Fr("10.0e-3")
V.ok(coefs(eq) == {"Cr2O7^2-": 1, "H+": 14, "Fe^2+": 6} and c1 == Fr("0.087"), f"a5 : facteur 6, c1 = {float(c1)}")
ch = Q["a5"]["choix"]
V.cle(Q["a5"], [nombres(ch[0])[0] == nE, "{6}" in ch[1] and "{1}" in ch[1], nombres(ch[2])[0] == c1, nombres(ch[3])[0] == c1,
                False])
V.ok(nombres(ch[2])[0] == nE / Fr("10.0e-3"), "a5 : le choix faux 1,45 × 10⁻² est l'oubli du facteur 6")

# ================================================================ quiz 2
V.titre("Quiz 2 : équivalence et couleur")
V.cle(Q["b1"], [c == "la teinte violette disparaît" for c in Q["b1"]["choix"]])
V.vf(Q["b2"], False)
eq = equation(Q["b3"]["enonce"])
n1 = Fr("0.0150") * Fr("20.0")
VE = titre(eq, "Ag+", "Br-", n1) / Fr("0.0250")
V.ok(VE == 12, f"b3 : VE = {float(VE)} mL")
V.saisies(Q["b3"], VE, tol=Q["b3"]["tolerance"])
V.ok(proche(Fr("0.0250") * 20 / Fr("0.0150"), Fr("33.3")), "b3 : le refus 33,3 est l'erreur fréquente")
et = Q["b4"]["etapes"]
V.ok("incolore" in et[0] and "reste incolore" in et[1] and "s'efface" in et[2] and "persiste" in et[3] and "ménisque" in et[4],
     "b4 : ordre des observations")
V.cle(Q["b5"], [False, True, True, False, True])
V.ok("rouge" in Q["b5"]["enonce"] and "bleu pâle" in Q["b5"]["enonce"], "b5 : couleurs de la ferroïne données dans l'énoncé")

# ================================================================ quiz 3
V.titre("Quiz 3 : couleur et contrôle de qualité")
ec = abs(Fr("0.0962") - Fr("0.100")) / Fr("0.100") * 100
V.ok(ec == Fr("3.8"), f"c1 : écart relatif {float(ec)} %")
V.cle(Q["c1"], [nombres(c)[0] == ec for c in Q["c1"]["choix"]])
V.ok(round(float(abs(Fr("0.0962") - Fr("0.100")) / Fr("0.0962") * 100), 1) == 4.0, "c1 : le distracteur 4,0 % divise par la mesure")
V.saisies(Q["c2"], Fr("0.0122") * 25, tol=Q["c2"]["tolerance"])
e4, e16 = Fr("0.05") / 4, Fr("0.05") / 16
V.ok(e4 == 4 * e16 and e4 * 100 == Fr("1.25") and e16 * 100 == Fr("0.3125"), "c3 : 1,25 % (≈ 1,3) contre 0,31 % (≈ 0,3)")
V.vf(Q["c3"], e4 < e16)
V.ok(Q["c4"]["droite"] == ["le bleu apparaît et persiste", "le bleu disparaît", "la ferroïne passe du rouge au bleu pâle",
                           "un précipité rouge brique apparaît"] and "par le diiode" in Q["c4"]["gauche"][0]
     and Q["c4"]["gauche"][1].startswith("diiode titré"), "c4 : titrant coloré → apparaît ; titré coloré → disparaît")
eq = equation(Q["c5"]["enonce"])
nE = Fr("0.0300") * Fr("11.8") / 1000
nFe = titre(eq, "Fe^2+", "Ce^4+", nE) * Fr("100.0") / Fr("20.0")
mFe = nFe * Fr("55.8")
ten = mFe / Fr("5.00") * 100
ec = abs(ten - 2) / 2 * 100
V.ok(proche(mFe, Fr("0.0988"), Fr(1, 500)) and round(float(ten), 2) == 1.98 and round(float(ec), 1) == 1.2,
     f"c5 : m(Fe) = {float(mFe) * 1000:.1f} mg ; teneur {float(ten):.3f} % ; écart {float(ec):.2f} %")
ch = Q["c5"]["choix"]
V.cle(Q["c5"], [nombres(ch[0])[0] == nE, nombres(ch[1])[0] == nFe, abs(nombres(ch[2])[1] / 1000 - mFe) < Fr("0.001"),
                ec < 2, not (10 <= Fr("11.8") <= 20)])

# ================================================================ épreuve
V.titre("Épreuve : le fixateur photographique")
ctxt = EXO["contexte"]
V.ok(all(t in ctxt for t in ("5{,}0", "100{,}0", "10{,}0", "2{,}50 \\times 10^{-2}", "12{,}4", "158{,}1", "200", "5\\ \\%")),
     "contexte : toutes les données")
eq = equation(ctxt)
F = Fr("100.0") / Fr("5.0")
nE = Fr("2.50e-2") * Fr("12.4")                      # mmol
n1 = titre(eq, "S2O3^2-", "I2", nE)
c1 = n1 / Fr("10.0")
c0 = F * c1
t0 = c0 * Fr("158.1")
ec = abs(t0 - 200) / 200 * 100
V.ok(F == 20 and nE == Fr("0.31") and n1 == Fr("0.62") and c0 == Fr("1.24"), "bilan : F = 20, nE = 0,310 mmol, n1 = 0,620 mmol, c0 = 1,24 mol/L")
V.cle(Q["x1"], [c.startswith("une pipette jaugée") for c in Q["x1"]["choix"]])
V.cle(Q["x2"], ["bleu foncé" in c for c in Q["x2"]["choix"]])
V.saisies(Q["x3"], nE, tol=Q["x3"]["tolerance"])
V.cle(Q["x4"], [c == r"$n_1 = 2\,n_{\mathrm{E}}$" for c in Q["x4"]["choix"]])
V.saisies(Q["x5"], c0, tol=Q["x5"]["tolerance"])
V.ok(round(float(t0)) == 196, f"x6 : t0 = {float(t0):.2f} g/L")
pieges = [round(float(t0)), round(float(c0 / 2 * Fr("158.1"))), round(float(c1 * Fr("158.1")), 1), float(c0)]
V.ok(pieges == [196, 98, 9.8, 1.24], f"x6 : distracteurs = erreurs fréquentes {pieges}")
V.cle(Q["x6"], [nombres(c)[0] == 196 for c in Q["x6"]["choix"]])
V.ok(round(float(ec), 1) == 2.0, f"x7 : écart {float(ec):.2f} %")
V.vf(Q["x7"], ec < 5)
ch = Q["x8"]["choix"]
sans = F * Fr("12.4")
V.ok(sans == 248 and round(float(Fr("0.05") / Fr("12.4")) * 100, 1) == 0.4, "x8 : 248 mL sans dilution ; une goutte ≈ 0,4 %")
V.cle(Q["x8"], [nombres(ch[0])[0] == sans and sans > 25, False, True, nombres(ch[3])[1] == Fr("0.4"), False])

# ================================================================ figures
V.titre("Figures")
P = POINTS
V.ok(abs(P["a3"]["c1"] - 0.034) < 1e-12 and "0{,}0340" in FIG["a3_corrige"], "a3_corrige : 0,0340 mol/L")
V.ok(abs(P["a4"]["n0"] - 0.68) < 1e-12 and P["a4"]["lignes"] == [(0.0, 0.68, 0.0), (5.0, 0.43, 0.0), (13.6, 0.0, 0.0), (20.0, 0.0, 0.32)]
     and all(t in FIG["a4_corrige"] for t in ("0{,}430", "0{,}320", "0{,}680")), "a4_corrige : 0,680 ; 0,430 ; 0 ; 0,320 mmol")
V.ok(abs(P["a5"]["c1"] - 0.087) < 1e-12 and "8{,}70" in FIG["a5_corrige"], "a5_corrige : 8,70 × 10⁻² mol/L")
V.ok(abs(P["b3"]["VE"] - 12.0) < 1e-12 and "12{,}0" in FIG["b3_corrige"], "b3_corrige : 12,0 mL")
V.ok(abs(P["c1"]["ecart"] - 0.038) < 1e-12 and "3{,}8" in FIG["c1_corrige"], "c1_corrige : 3,8 %")
V.ok(abs(P["c2"]["c0"] - 0.305) < 1e-12 and "0{,}305" in FIG["c2_corrige"], "c2_corrige : 0,305 mol/L")
V.ok(abs(P["c3"]["petit"] / P["c3"]["grand"] - 4) < 1e-12 and "1{,}3" in FIG["c3_corrige"] and "0{,}3" in FIG["c3_corrige"], "c3_corrige : 1,3 % et 0,3 %")
V.ok(abs(P["c5"]["nE"] - 3.54e-4) < 1e-12 and abs(P["c5"]["mFe"] - 0.098766) < 1e-9 and round(P["c5"]["teneur"], 2) == 1.98
     and round(P["c5"]["ecart"] * 100, 1) == 1.2 and "1{,}77" in FIG["c5_corrige"], "c5_corrige : 3,54e-4 → 1,77e-3 mol → 98,8 mg → 1,98 %")
E = P["epreuve"]
V.ok(abs(E["c0"] - 1.24) < 1e-12 and abs(E["t0"] - 196.044) < 1e-9 and abs(E["nE"] - 0.31) < 1e-12, "épreuve : POINTS = calcul exact")
V.ok("2{,}50" in FIG["ex_enonce"] and "10{,}0" in FIG["ex_enonce"] and "amidon" in FIG["ex_enonce"], "ex_enonce : mêmes données que le contexte")
V.ok("0{,}310" in FIG["x3_corrige"] and "0{,}620" in FIG["x4_corrige"] and "1{,}24" in FIG["x5_corrige"]
     and "196" in FIG["x6_corrige"] and "2{,}0" in FIG["x7_corrige"], "x3 à x7 : valeurs des corrigés")
V.ok(abs(P["x8"]["sans"] - 248) < 1e-9 and "248" in FIG["x8_corrige"], "x8_corrige : 248 mL")

V.fin()
