# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Absorbance et dosage par étalonnage » (physique-chimie Première, notion 479).

Toutes les réponses refaites en fractions exactes (c = A / (ε ℓ), V0 = c Vf / c0, k = A / c, σ = k c, facteurs de
dilution, conversions mS/cm → S/m et µmol → mol, t = c M) ; couleurs perçues lues sur le cercle chromatique du cours
(couleur opposée) ; chaque choix numérique relu et comparé au calcul ; gamme de l'épreuve relue point par point
(alignement avec l'origine) ; figures relues (POINTS) ; énoncés sans vert ; données absentes du cours, des
exercices et de la fiche.

    python verif_quiz.py
"""
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]


def nombre(tex):
    r"""Valeur exacte d'un nombre écrit en LaTeX (après le dernier signe =) : « $1{,}6 \times 10^{-2}\ \mathrm{L}$ »."""
    s = re.sub(r"\\ \\mathrm\{[^{}]*(\{[^{}]*\}[^{}]*)*\}", "", tex)
    s = s.replace("$", "").replace(r"\,", "").replace("{,}", ".").replace(",", ".")
    s = s.split("=")[-1]
    m = re.search(r"(?<![A-Za-z_^\d.])(\d+(?:\.\d+)?)(?:\s*\\times\s*10\^\{(-?\d+)\})?", s)
    v = Fr(m.group(1))
    return v * Fr(10) ** int(m.group(2)) if m.group(2) else v


def exact(a, b):
    return Fr(a) == Fr(b)


def arrondi(v, nd):
    return Fr(round(Fr(v) * 10 ** nd), 10 ** nd)


# cercle chromatique du cours (figures/figures.py : cercle()) : angle de chaque couleur
ANGLES = {"rouge": 0, "jaune": 60, "vert": 120, "cyan": 180, "bleu": 240, "magenta": 300}


def opposee(couleur):
    a = (ANGLES[couleur] + 180) % 360
    return next(c for c, b in ANGLES.items() if b == a)


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_481.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_419.txt").read_text(encoding="utf-8")
romains = ("I", "II", "III", "IV")
V.ok(all(f"## {r}. {p}" in cours for r, p in zip(romains, V.QUIZ["parties"])) and "## V." not in cours, "parties = titres du cours (I à IV)")
for mot in ("quinol", "E104", "bétanine", "betterave", "535", "E162", "KCl", "0{,}150", "hydropon", "0{,}64", "0{,}57",
            "420", "2{,}4 \\times 10^{4}", "0{,}72", "0{,}016", "0{,}56", "0{,}060", "12{,}5", "1{,}20", "550{,}5", "sulfate de cuivre",
            "0{,}51", "74{,}6", "saumure", "0{,}84", "16{,}8", "800\\ \\mathrm{\\mu"):
    V.ok(mot not in cours and mot not in exos and mot not in fiche, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), f"un schéma dans chacun des {len(V.QUESTIONS)} corrigés")
for n in [q["figure"] for q in V.QUESTIONS if q.get("figure")] + [EXO["contexte_figure"]]:
    V.ok(not any(s in FIG[n] for s in ("otGreen", "legV")), f"figure d'énoncé « {n} » sans vert")
textes = [EXO["contexte"]] + [q["enonce"] + q["explication"] + " ".join(q.get("choix", [])) for q in V.QUESTIONS]
V.ok(not any('" + _' in t or '+ r"' in t for t in textes), "aucun morceau de code Python dans les textes affichés")

# ================================================================ quiz 1
V.titre("Quiz 1 : couleur et absorbance")
V.ok("bleu vers $450" in cours and opposee("bleu") == "jaune", "a1 : 420 nm (violet-bleu) absorbé → jaune perçu")
V.cle(Q["a1"], [c == opposee("bleu") for c in Q["a1"]["choix"]])
V.ok(POINTS["a1"]["lmax"] == 420 and "(x-420)" in FIG["a1_enonce"] and "lambda_{\\max}" not in FIG["a1_enonce"],
     "a1_enonce : spectre de maximum 420 nm, sans lecture de λmax ni couleur perçue")
V.ok("rouge-orangé" in cours and opposee("rouge") == "cyan", "a2 : une solution bleue absorbe le rouge-orangé")
V.vf(Q["a2"], False)
V.ok(POINTS["a2"] == {"absorbe": 30, "percu": 210}, "a2_corrige : flèche du rouge-orangé (30°) vers le bleu-cyan (210°)")

eps, l, A = Fr("2.4e4"), Fr("1.00"), Fr("0.72")
c_a3 = A / (eps * l)
V.ok(c_a3 == Fr("3.0e-5"), "a3 : c = 0,72 / 2,4 × 10^4 = 3,0 × 10^-5 mol/L")
V.saisies(Q["a3"], c_a3 * 10 ** 6, tol=Q["a3"]["tolerance"])
V.ok(abs(POINTS["a3"]["c_umol"] - 30) < 1e-9, "a3_corrige : 30 µmol/L")

unites = {"absorbance": "sans unité", "coefficient": r"L\cdot mol^{-1}\cdot cm^{-1}", "largeur": r"\mathrm{cm}$", "concentration": r"mol\cdot L^{-1}"}
for g, d in zip(Q["a4"]["gauche"], Q["a4"]["droite"]):
    cle = next(k for k in unites if k in g.lower())
    V.ok(unites[cle] in d, f"a4 : {g} → {d}")
V.ok(len(set(Q["a4"]["droite"])) == 4, "a4 : quatre unités distinctes")

V.ok("$A = 1$ quand la solution ne laisse passer qu’un dixième" in cours, "a5 : A = 1 ↔ un dixième (cours)")
V.cle(Q["a5"], [
    Fr("0.50") / Fr("1.00") == Fr(1, 2),  # A proportionnelle à ℓ
    True,  # A proportionnelle à c (solution diluée)
    Fr("2.8") <= Fr("1.5"),  # domaine de validité : A ≲ 1,5 à 2
    "dépend de l’espèce, de la longueur d’onde" in cours,
    Fr(1, 10) == Fr(1, 2),  # A = 1 : un dixième transmis
])
V.ok(POINTS["a5"]["transmis"] == [1.0, 0.1, 0.01], "a5_corrige : 100 %, 10 %, 1 % transmis pour A = 0, 1, 2")

# ================================================================ quiz 2
V.titre("Quiz 2 : le dosage spectrophotométrique")
V.ok("solvant" in Q["b1"]["choix"][0] and "$A = 0$" in Q["b1"]["choix"][0] and "faire le blanc" in cours, "b1 : blanc = solvant seul, A = 0")
V.cle(Q["b1"], [("solvant" in c and "A = 0" in c) for c in Q["b1"]["choix"]])
V.vf(Q["b2"], Fr(2) * Fr("0.4") == Fr("0.8"))
V0 = Fr(40) * Fr("100.0") / Fr(800)
V.ok(V0 == 5, "b3 : V0 = 40 × 100,0 / 800 = 5,0 mL")
V.saisies(Q["b3"], V0, tol=Q["b3"]["tolerance"])
V.ok(any(exact(nombre(s), Fr(800, 40)) for s in Q["b3"]["refusees"]), "b3 : le facteur de dilution 20 est refusé")
mots = ("Préparer", "Régler", "Mesurer", "Tracer", "Mesurer")
V.ok([e.split()[0] for e in Q["b4"]["etapes"]] == list(mots) and "solution mère" in Q["b4"]["etapes"][0]
     and "étalons" in Q["b4"]["etapes"][2] and "échantillon" in Q["b4"]["etapes"][4], "b4 : gamme, blanc, étalons, droite, échantillon")
pts = POINTS["b5"]["pts"]
k_b5 = Fr("0.80") / 50
V.ok(all(exact(Fr(str(a)), k_b5 * c) for c, a in pts) and k_b5 == Fr("0.016"), "b5 : cinq points alignés avec l'origine, k = 0,016")
V.cle(Q["b5"], [
    exact(nombre(Q["b5"]["choix"][0]), k_b5),
    Fr("1.20") <= max(Fr(str(a)) for _, a in pts),  # hors gamme : pas d'extrapolation
    exact(Fr("0.56") / k_b5, nombre(Q["b5"]["choix"][2].split("concentration de")[-1])),
    False,  # la droite passe par l'origine (Beer-Lambert, blanc fait)
    exact(k_b5 * 25, nombre(Q["b5"]["choix"][4].split("absorbance de")[-1])),
])
V.ok("droite" in FIG["b5_enonce"] or "addplot" in FIG["b5_enonce"], "b5_enonce : droite et points, sans lecture")
V.ok(abs(POINTS["b5"]["c_056"] - 35) < 1e-9 and abs(POINTS["b5"]["A_25"] - 0.40) < 1e-12, "b5_corrige : 35 µmol/L et A = 0,40")

# ================================================================ quiz 3
V.titre("Quiz 3 : conductimétrie et choix de la méthode")
V.ok(r"1\ \mathrm{mS\cdot cm^{-1}} = 0{,}1\ \mathrm{S\cdot m^{-1}}" in cours, "c1 : 1 mS/cm = 0,1 S/m (cours)")
s_c1 = Fr("0.64") * Fr(10) ** -3 / Fr(10) ** -2
V.cle(Q["c1"], [exact(nombre(c), s_c1) for c in Q["c1"]["choix"]])
V.ok(exact(nombre(Q["c1"]["choix"][3]), Fr("0.64") * Fr(10) ** -3), "c1 : distracteur = mS convertis seuls")
c_c2 = Fr("0.57") / Fr("0.150")
V.ok(c_c2 == Fr("3.8"), "c2 : c = 0,57 / 0,150 = 3,8 mmol/L")
V.saisies(Q["c2"], c_c2, tol=Q["c2"]["tolerance"])
V.ok("0{,}57" in FIG["c2_enonce"] and "0{,}57" not in Q["c2"]["enonce"].split("figure")[0].split("affiche")[-1], "c2_enonce : valeur lue sur l'afficheur")
V.vf(Q["c3"], Fr(42) * 10 == Fr("4.2"))
V.ok(POINTS["c3"]["c"] == 420, "c3_corrige : 420 µmol/L")
methodes = {"colorant": "Spectrophotométrie, à", "chlorure": "Conductimétrie", "fer(iii)": "complexe coloré", "saumure": "Dilution, puis"}
for g, d in zip(Q["c4"]["gauche"], Q["c4"]["droite"]):
    cle = next(k for k in methodes if k in g.lower())
    V.ok(methodes[cle] in d, f"c4 : {g} → {d}")
V.ok("thiocyanate" in cours, "c4 : le complexe fer(III)-thiocyanate est au cours")
c_dil = Fr("0.51") / Fr("0.150")
c_sol = 50 * c_dil  # mmol/L
t = c_sol / 1000 * Fr("74.6")
V.cle(Q["c5"], [
    False,  # σ = k c seulement pour des solutions diluées
    exact(nombre(Q["c5"]["choix"][1]), c_dil),
    exact(nombre(Q["c5"]["choix"][2]), c_sol / 1000),
    False,  # k dépend de la température
    round(float(t)) == int(nombre(Q["c5"]["choix"][4])),
])
V.ok(c_dil == Fr("3.4") and c_sol == 170 and abs(float(t) - 12.682) < 1e-9, f"c5 : 3,4 mmol/L → 170 mmol/L → t = {float(t):.2f} g/L")
V.ok(abs(POINTS["c5"]["t"] - float(t)) < 1e-9, "c5_corrige : même t que la question")

# ================================================================ épreuve
V.titre("Épreuve : la bétanine d'une boisson")
ctx = EXO["contexte"]
gamme = [(Fr("4.0"), Fr("0.24")), (Fr("8.0"), Fr("0.48")), (Fr("16.0"), Fr("0.96")), (Fr("20.0"), Fr("1.20"))]
V.ok("| $A$ | $0{,}24$ | $0{,}48$ | $0{,}96$ | $1{,}20$ |" in ctx and "| $4{,}0$ | $8{,}0$ | $16{,}0$ | $20{,}0$ |" in ctx, "contexte : gamme recopiée")
k = Fr("1.20") / Fr("20.0")
V.ok(all(a == k * c for c, a in gamme), "épreuve : quatre étalons alignés avec l'origine, k = 0,060 L/µmol")
V.ok(all(t in ctx for t in ("535", "80", "100{,}0", "1{,}00", "0{,}84", "550{,}5", "$20$ fois")), "contexte : toutes les données")
V.ok(POINTS["epreuve"]["pts"] == [(float(c), float(a)) for c, a in gamme], "ex_enonce / figures : même gamme")
V.ok(opposee("vert") == "magenta" and "vert vers $530" in cours, "x1 : 535 nm (vert) absorbé → magenta")
V.cle(Q["x1"], [c.startswith(opposee("vert")) for c in Q["x1"]["choix"]])
V.ok(Q["x2"]["bonne"] == 0 and "maximale" in Q["x2"]["choix"][0], "x2 : λmax, absorbance maximale")
V.ok("la mesure la plus sensible" in cours, "x2 : justification du cours")
V0x = Fr("16.0") * Fr("100.0") / 80
V.ok(V0x == 20, "x3 : V0 = 16,0 × 100,0 / 80 = 20,0 mL")
V.saisies(Q["x3"], V0x, tol=Q["x3"]["tolerance"])
V.ok(all(exact(c * Fr("100.0") / 80, v) for c, v in zip([g[0] for g in gamme], (5, 10, 20, 25))), "épreuve : pipettes de 5,0 ; 10,0 ; 20,0 ; 25,0 mL")
V.cle(Q["x4"], [exact(nombre(c), k) and "L\\cdot \\mu mol^{-1}" in c for c in Q["x4"]["choix"]])
V.ok(arrondi(1 / k, 1) == Fr("16.7"), "x4 : distracteur c / A = 16,7")
c_dilx = Fr("0.84") / k
V.ok(c_dilx == 14, "x5 : c = 0,84 / 0,060 = 14,0 µmol/L")
V.saisies(Q["x5"], c_dilx, tol=Q["x5"]["tolerance"])
V.ok(Fr("0.24") <= Fr("0.84") <= Fr("1.20"), "x5 : mesure dans la gamme")
c_b = 20 * c_dilx
V.cle(Q["x6"], [exact(nombre(c), c_b) for c in Q["x6"]["choix"]])
V.ok(exact(nombre(Q["x6"]["choix"][1]), c_dilx / 20) and exact(nombre(Q["x6"]["choix"][3]), k * c_b), "x6 : distracteurs ÷ 20 et A de la boisson pure")
epsx = k * 10 ** 6 / Fr("1.00")
V.vf(Q["x7"], epsx == nombre(Q["x7"]["enonce"].split("vaut")[-1]))
A_pure = k * c_b
t_b = c_b * Fr(10) ** -6 * Fr("550.5")
V.cle(Q["x8"], [
    round(float(A_pure)) == 17 and A_pure > Fr("1.20"),
    arrondi(t_b, 2) == Fr("0.15"),
    False,  # pas d'extrapolation
    False,  # blanc = solvant
    "du moins concentré au plus concentré" in cours,
])
V.ok(abs(float(t_b) - 0.154) < 5e-4, f"x8 : t = {float(t_b):.4f} g/L")

# ================================================================ figures
V.titre("Figures")
P = POINTS
V.ok(P["x1"] == {"absorbe": "vert", "percu": "magenta"} and P["a1"]["percu"] == "jaune", "cercles : couleurs opposées")
V.ok(P["b3"]["V0"] == 5 and P["b3"]["F"] == 20 and "5{,}0" in FIG["b3_corrige"], "b3_corrige : 5,0 mL, facteur 20")
V.ok(abs(P["c1"]["sigma"] - 0.064) < 1e-12 and "0{,}064" in FIG["c1_corrige"], "c1_corrige : 0,064 S/m")
V.ok(abs(P["c2"]["c"] - 3.8) < 1e-12 and "3{,}8" in FIG["c2_corrige"], "c2_corrige : 3,8 mmol/L")
V.ok(P["x3"]["V0"] == 20 and "20{,}0" in FIG["x3_corrige"], "x3_corrige : 20,0 mL")
V.ok(abs(P["x4"]["k"] - 0.06) < 1e-12 and all(abs(v - 0.06) < 1e-12 for v in P["x4"]["ks"]), "x4_corrige : k = 0,060 pour chaque étalon")
V.ok(abs(P["x5"]["c"] - 14) < 1e-9 and "14{,}0" in FIG["x5_corrige"], "x5_corrige : 14,0 µmol/L")
V.ok(P["x6"]["c"] == 280 and "280" in FIG["x6_corrige"], "x6_corrige : 280 µmol/L")
V.ok(abs(P["x7"]["eps"] - 6.0e4) < 1e-6 and "6{,}0 \\times 10^{4}" in FIG["x7_corrige"], "x7_corrige : ε = 6,0 × 10^4")
V.ok(abs(P["x8"]["A_pure"] - 16.8) < 1e-9 and abs(P["x8"]["t"] - float(t_b)) < 1e-12, "x8_corrige : A = 16,8 ; t = 0,154 g/L")
V.ok("(x-535)" in FIG["ex_enonce"] and "lambda_{\\max}" not in FIG["ex_enonce"], "ex_enonce : spectre de la bétanine, sans lecture")
V.ok("(x-535)" in FIG["x2_corrige"] and "lambda_{\\max} = 535" in FIG["x2_corrige"], "x2_corrige : lecture de λmax = 535 nm")

V.fin()
