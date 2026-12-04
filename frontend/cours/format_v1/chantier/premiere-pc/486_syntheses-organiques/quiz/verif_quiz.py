# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Synthèses organiques » (physique-chimie Première, notion 486).

Formules brutes lues dans les équations de l'énoncé : conservation des éléments, masses molaires recalculées et
comparées aux données ; quantités initiales ($m = \rho V$, $n = m/M$), réactif limitant, masse maximale et
rendement recalculés ; masse récupérée après recristallisation recalculée depuis les solubilités ; position des
phases déduite des densités ; rapport frontal mesuré sur la plaque dessinée ; pureté jugée au banc Kofler et sur
le chromatogramme ; bandes du spectre infrarouge simulé comparées aux domaines des données ; effet de chaque cause
d'erreur sur le rendement ; ordre des opérations comparé à la méthode du cours.

    python verif_quiz.py
"""
import re
import sys
from math import exp
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]
MA = {"C": 12.0, "H": 1.0, "N": 14.0, "O": 16.0}


def atomes(formule):
    d = {}
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", formule):
        d[el] = d.get(el, 0) + int(n or 1)
    return d


def masse_molaire(formule):
    return sum(MA[el] * n for el, n in atomes(formule).items())


def equation(texte):
    """Réactifs et produits d'une équation mhchem « A + B -> C + D » (coefficients 1)."""
    m = re.search(r"\\ce\{([^}]*->[^}]*)\}", texte)
    gauche, droite = m.group(1).split("->")
    return [t.strip() for t in gauche.split(" + ")], [t.strip() for t in droite.split(" + ")]


def bilan(especes):
    tot = {}
    for e in especes:
        for el, n in atomes(e).items():
            tot[el] = tot.get(el, 0) + n
    return tot


def T(bandes, s):
    """Transmittance du spectre simulé (même expression que la fonction spectre du cours)."""
    return 96 - sum(p * exp(-((s - c) / w) ** 2) for c, p, w in bandes)


def nb(t):
    return t.replace(".", "{,}")


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque corrigé se termine par un résultat encadré")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_488.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_426.txt").read_text(encoding="utf-8")
romains = ("I", "II", "III", "IV", "V", "VI")
V.ok(all(f"## {r}. {p}" in cours for r, p in zip(romains, V.QUIZ["parties"])) and "## VII." not in cours,
     "parties = titres du cours (I à VI)")
V.ok(EXO["parties"] == V.QUIZ["parties"], "l'épreuve couvre les six parties du cours")
for mot in ("acétanilide", "aniline", "méthanoate", "propyle", "propan-1-ol", "butano", "benzoate de méthyle", "cyclohexane",
            "toluène", "0{,}36", "1{,}8", "2{,}72", "0{,}28", "114", "107", "7{,}40", "5{,}25", "9{,}2", "17{,}5", "0{,}88",
            "0{,}96", "0{,}79", "1{,}09", "1{,}03", "0{,}92", "1\\,735", "1735", "11{,}64", "7{,}92", "1{,}02", "93{,}0"):
    V.ok(mot not in cours and mot not in exos and mot not in fiche, f"« {mot} » absent du cours, des exercices et de la fiche")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), f"un schéma dans chacun des {len(V.QUESTIONS)} corrigés")
for n in ("c1_enonce", "c2_enonce", "c3_enonce", "ex_enonce", "x4_enonce", "x6_enonce"):
    V.ok(not any(s in FIG[n] for s in ("otGreen", "legV")), f"figure d'énoncé « {n} » sans vert")
V.ok(not any(m in FIG["x4_enonce"] for m in ("yellow", "cyan", "ester", "eau", "organique")),
     "x4_enonce : rien n'indique quelle phase contient l'ester (deux gris neutres)")
V.ok("0{,}36" not in FIG["c3_enonce"] and "R_f" not in FIG["c3_enonce"], "c3_enonce : ne donne pas le rapport frontal")
V.ok(not any(m in FIG["c1_enonce"] for m in ("114", "impur", "pur")), "c1_enonce : ne donne ni la valeur attendue ni la conclusion")
V.ok(not any(m in FIG["c2_enonce"] for m in ("impureté", "même espèce")), "c2_enonce : ne dit pas ce que sont les taches")
V.ok(not any(m in FIG["x6_enonce"] for m in ("C=O", "O–H", "C–H")), "x6_enonce : aucune bande nommée")

# ================================================================ quiz 1
V.titre("Quiz 1 : étapes et chauffage à reflux")
q = Q["a1"]
V.ok("sulfate de magnésium anhydre" in q["enonce"] and "déjà séparée" in q["enonce"], "a1 : séchage d'une phase déjà isolée")
V.ok(q["choix"][q["bonne"]] == "de purification" and "Purification" in FIG["a1_corrige"], "a1 : purification (cours : sécher = purifier)")
V.ok("**Sécher** une phase organique" in cours and "3. **Purification**" in cours, "a1 : le cours range le séchage dans la purification")
V.vf(Q["a2"], False)
V.ok("le haut du réfrigérant reste ouvert" in cours, "a2 : le cours dit que le haut reste ouvert")
V.ok("haut ouvert" in FIG["a2_corrige"] and "entrée de" in FIG["a2_corrige"], "a2_corrige : haut ouvert et entrée d'eau nommés")
q = Q["a3"]
regle = [("reflux", "transformation"), ("filtrer sous vide les cristaux formés", "isolement"),
         ("minimum d'eau bouillante", "purification"), ("Kofler", "analyse")]
V.ok(all(m in g and d == attendu for g, d, (m, attendu) in zip(q["gauche"], q["droite"], regle)),
     "a3 : chaque opération associée à son étape (reflux, isolement, recristallisation, Kofler)")
V.ok("minimum de solvant chaud" in cours and "recristallisation" in cours, "a3 : recristallisation = minimum de solvant chaud (cours)")
_cl = re.findall(r"etap=([A-Za-z!0-9]+),", FIG["a3_corrige"])
V.ok(_cl == ["otOrange", "otNavy", "otGreenDark", "violet"], "a3_corrige : une couleur par étape, dans l'ordre du cours")
q = Q["a4"]
e = q["etapes"]
idx = lambda mot: next(i for i, t in enumerate(e) if mot in t)
V.ok(idx("pierre ponce") < idx("réfrigérant") < idx("Ouvrir l'eau") < idx("chauffe-ballon") < idx("Abaisser"),
     "a4 : remplir, réfrigérant, eau, chauffage, arrêt (unique ordre possible)")
V.ok("entre par le bas" in e[idx("Ouvrir l'eau")] and "**entre par le bas**" in cours, "a4 : l'eau entre par le bas (cours)")
V.ok("on l’abaisse pour arrêter immédiatement le chauffage" in cours, "a4 : arrêt par le support élévateur (cours)")
q = Q["a5"]
teb_alcool, teb_ester = 97, 102
verites = [False, True, teb_alcool < 120 and teb_ester < 120, False, True]
V.cle(q, verites)
V.ok(f"$T_{{eb}} = {teb_alcool}$" in q["enonce"] and f"$T_{{eb}} = {teb_ester}$" in q["enonce"], "a5 : températures d'ébullition de l'énoncé")
V.ok("c’est un **catalyseur**" in cours and "régularisent l’ébullition" in cours, "a5 : catalyseur et pierre ponce selon le cours")
V.ok("catalyseur" in FIG["a5_corrige"] and "ébullition" in FIG["a5_corrige"], "a5_corrige : rôles nommés")

# ================================================================ quiz 2
V.titre("Quiz 2 : isoler et purifier")
q = Q["b1"]
tf, t_bain = 114, 0
V.ok(f"$T_f = {tf}$" in q["enonce"] and t_bain < tf, "b1 : l'acétanilide est solide dans le bain glacé")
V.ok(q["choix"][q["bonne"]] == "une filtration sous vide", "b1 : solide dans un liquide → filtration sous vide")
V.ok("acétanilide" in FIG["b1_corrige"] and "filtrat" in FIG["b1_corrige"], "b1_corrige : cristaux et filtrat nommés")
q = Q["b2"]
V.vf(q, False)
V.ok("encore moins soluble dans l’eau salée" in cours, "b2 : le cours définit le relargage (moins soluble)")
V.ok("0{,}92" in q["enonce"] and 0.92 < 1.0 and FIG["b2_corrige"].index("phase organique") < FIG["b2_corrige"].index("eau salée"),
     "b2_corrige : ester (0,92) au-dessus de l'eau salée")
q = Q["b3"]
P = POINTS["b3"]
V.ok(all(t in q["enonce"] for t in ("$3{,}0$ g", "$70$ mL", "$50$ g/L à $100$ °C", "$4{,}0$ g/L à $0$ °C")), "b3 : données de l'énoncé = POINTS")
V.ok(P["s_chaud"] * P["V"] >= P["m"], f"b3 : tout se dissout à 100 °C ({P['s_chaud'] * P['V']:.2f} g ≥ {P['m']} g)")
m_rec = P["m"] - P["s_froid"] * P["V"]
V.saisies(q, m_rec, 0.01)
V.ok(abs(m_rec - 2.72) < 1e-9, f"b3 : récupéré = {m_rec:.2f} g")
q = Q["b4"]
techn = []
for g in q["gauche"]:
    if "Cristaux" in g:
        techn.append("filtration sous vide")
    elif "non miscibles" in g:
        techn.append("décantation dans une ampoule")
    elif "miscibles" in g:
        t1, t2 = map(int, re.findall(r"T_\{eb\} = (\d+)", g))
        techn.append("distillation" if abs(t2 - t1) >= 20 else "?")
    elif "traces d'eau" in g:
        techn.append("sulfate de magnésium anhydre, puis filtration")
V.ok(techn == q["droite"], f"b4 : techniques recalculées {techn}")
q = Q["b5"]
P = POINTS["b5"]
V.ok(f"densité ${nb(str(P['d_ester']))}$" in q["enonce"] and f"densité ${nb(str(P['d_eau']))}$" in q["enonce"], "b5 : densités de l'énoncé")
ester_en_bas = P["d_ester"] > P["d_eau"]
V.cle(q, [True, False, ester_en_bas, not ester_en_bas, True])
V.ok("CO2" in FIG["b5_corrige"] and FIG["b5_corrige"].index("phase aqueuse") < FIG["b5_corrige"].index("phase organique"),
     "b5_corrige : phase aqueuse en haut, ester en bas, CO2 nommé")
V.ok("HCO3^-" in q["explication"] and "C6H5COO^-" in q["explication"], "b5 : équation du lavage écrite")
gauche, droite = ["C6H5COOH", "HCO3"], ["C6H5COO", "CO2", "H2O"]
V.ok(bilan(gauche) == bilan(droite), "b5 : équation du lavage équilibrée (éléments)")

# ================================================================ quiz 3
V.titre("Quiz 3 : analyse et rendement")
q = Q["c1"]
P = POINTS["c1"]
V.ok(f"${P['lu']}$ °C" in FIG["c1_enonce"] and f"${P['pur']}$ °C" in q["enonce"], "c1 : valeurs lue et tabulée")
impur = P["pur"] - P["lu"] > 2
V.cle(q, [not impur, impur, False, False])
_m = re.search(r"\\draw\[otNavy,line width=1\.0pt\] \(([\d.]+),", FIG["c1_enonce"])
x_lu = float(_m.group(1))
t_lu = 50 + x_lu / 6.0 * 200
V.ok(abs(t_lu - P["lu"]) < 0.5, f"c1_enonce : limite dessinée à {t_lu:.1f} °C sur l'échelle")
q = Q["c2"]
P = POINTS["c2"]
meme = any(abs(a - b) < 1e-9 for a in P["P"] for b in P["R"])
V.vf(q, len(P["P"]) == 1 and meme)
V.ok(meme and len(P["P"]) == 2, "c2 : une tache de P à la hauteur de R, et une seconde")
q = Q["c3"]
P = POINTS["c3"]
rf = P["h"] / P["H"]
V.saisies(q, rf, 0.005)
V.ok(abs(P["h_dessin"] / P["H_dessin"] - rf) < 1e-9, f"c3_enonce : plaque dessinée à l'échelle (h/H mesuré = {P['h_dessin'] / P['H_dessin']:.2f})")
V.ok(0 < rf < 1, "c3 : 0 < Rf < 1")
q = Q["c4"]
e = q["etapes"]
V.ok(["quantité initiale" in e[0], "limitant" in e[1], "n_{\\max}" in e[2], "m_{\\max} =" in e[3], "\\eta" in e[4]] == [True] * 5,
     "c4 : même ordre que la méthode du cours")
V.ok(cours.index("Calculer** la quantité initiale") < cours.index("Déterminer** le réactif limitant")
     < cours.index("En déduire** la quantité maximale") < cours.index("Calculer** $\\eta"), "c4 : méthode du cours dans cet ordre")
q = Q["c5"]
reac, prod = equation(q["enonce"])
V.ok(bilan(reac) == bilan(prod), f"c5 : équation équilibrée ({bilan(reac)})")
M_an, M_anh, M_ac = masse_molaire(reac[0]), masse_molaire(reac[1]), masse_molaire(prod[0])
V.ok((M_an, M_anh, M_ac) == (93.0, 102.0, 135.0), f"c5 : masses molaires recalculées {M_an}, {M_anh}, {M_ac}")
V.ok(all(t in q["enonce"] for t in ("$5{,}0$ mL d'aniline ($\\rho = 1{,}02$ g/mL, $M = 93{,}0$ g/mol)",
                                    "$8{,}0$ mL d'anhydride éthanoïque ($\\rho = 1{,}08$ g/mL, $M = 102$ g/mol)",
                                    "$5{,}25$ g d'acétanilide", "$M = 135$ g/mol")), "c5 : données de l'énoncé")
n1, n2 = 1.02 * 5.0 / M_an, 1.08 * 8.0 / M_anh
m_max = min(n1, n2) * M_ac
eta = 5.25 / m_max
V.ok(abs(m_max - POINTS["c5"]["m_max"]) < 0.005 and round(eta * 100) == 71, f"c5 : m_max = {m_max:.3f} g, η = {eta:.3f}")
V.cle(q, [n1 < n2, n2 <= n1, abs(m_max - 7.40) < 0.005 and round(eta * 100) == 71, False, True])
V.ok("5{,}48" in q["explication"] and "8{,}47" in q["explication"], f"c5 : n1 = {n1:.4f}, n2 = {n2:.4f} mol dans le corrigé")

# ================================================================ épreuve
V.titre("Épreuve : l'arôme d'ananas")
reac, prod = equation(EXO["contexte"])
V.ok(bilan(reac) == bilan(prod), "épreuve : équation équilibrée")
M_acide, M_eth, M_est = masse_molaire(reac[0]), masse_molaire(reac[1]), masse_molaire(prod[0])
V.ok((M_acide, M_eth, M_est) == (88.0, 46.0, 116.0), f"épreuve : masses molaires recalculées {M_acide}, {M_eth}, {M_est}")
for t in ("$M = 88{,}0$ g/mol, $\\rho = 0{,}96$ g/mL", "$M = 46{,}0$ g/mol, $\\rho = 0{,}79$ g/mL",
          "$M = 116$ g/mol, $\\rho = 0{,}88$ g/mL", "$9{,}2$ mL d'acide butanoïque", "$17{,}5$ mL d'éthanol",
          "$V_{\\text{exp}} = 9{,}0$ mL"):
    V.ok(t in EXO["contexte"], f"épreuve : donnée « {t} »")
V.ok("$9{,}2$ mL d'acide butanoïque" in FIG["ex_enonce"] and "$17{,}5$ mL d'éthanol" in FIG["ex_enonce"],
     "ex_enonce : mêmes volumes que le texte")
V.ok("H2SO4" not in EXO["contexte"].split("$$")[1], "épreuve : l'acide sulfurique n'est pas dans l'équation")
n1 = 0.96 * 9.2 / M_acide
n2 = 0.79 * 17.5 / M_eth
m_max = min(n1, n2) * M_est
m_exp = 0.88 * 9.0
eta = m_exp / m_max * 100
V.vf(Q["x1"], False)
V.ok("isolement :\\\\produit brut" in FIG["x1_corrige"], "x1_corrige : l'étape b donne le produit brut")
V.cle(Q["x2"], [False, True, False, False])
V.saisies(Q["x3"], n1, 0.001)
V.ok(abs(n1 - 0.1004) < 1e-4 and "8{,}83" in Q["x3"]["explication"], f"x3 : n1 = {n1:.4f} mol (m = {0.96 * 9.2:.3f} g)")
P = POINTS["x4"]
V.ok(P["d_ester"] < P["d_eau"] and "densité $1{,}1$" in EXO["contexte"], "x4 : ester moins dense que l'eau salée")
V.cle(Q["x4"], [P["d_ester"] < P["d_eau"], P["d_ester"] > P["d_eau"], False, False])
q = Q["x5"]
V.ok(["eau salée" in q["droite"][0], "hydrogénocarbonate" in q["droite"][1], "sulfate de magnésium" in q["droite"][2]] == [True] * 3
     and "éthanol" in q["gauche"][0] and "butanoïque" in q["gauche"][1] and "eau" in q["gauche"][2], "x5 : chaque impureté et son élimination")
B = POINTS["x6"]
co = [c for c, p, w in B if 1650 <= c <= 1750 and p > 60 and w <= 30]
ch = [c for c, p, w in B if 2800 <= c <= 3100]
large_oh = [c for c, p, w in B if 2500 <= c <= 3400 and w > 60]
V.ok(co == [1735], f"x6 : une bande C=O fine et intense à {co}")
V.ok(ch and not large_oh, f"x6 : bandes C–H fines {ch}, aucune bande large O–H")
V.ok(T(B, 3300) > 90 and min(T(B, s) for s in range(2500, 2800, 10)) > 90, "x6 : spectre plat vers 3 300 et de 2 500 à 2 800 cm⁻¹")
V.cle(Q["x6"], [co == [1735], not large_oh, T(B, 3300) > 90, False, False])
V.ok(T(B, 1735) < 20, f"x6 : creux C=O à T = {T(B, 1735):.0f} %")
V.ok(abs(n2 - 0.300) < 0.001 and "n_2 = 0{,}300" in Q["x7"]["enonce"], f"x7 : n2 = {n2:.4f} mol donné")
V.saisies(Q["x7"], eta, 1)
V.ok(round(eta) == 68 and abs(m_max - POINTS["x7"]["m_max"]) < 0.005 and abs(m_exp - POINTS["x7"]["m_exp"]) < 1e-9,
     f"x7 : m_max = {m_max:.3f} g, m_exp = {m_exp:.2f} g, η = {eta:.1f} %")
effets = {"eaux de lavage": -1, "transvasements": -1, "pas parfaitement sec": +1, "pas terminée": -1}
signes = [next(v for k, v in effets.items() if k in c) for c in Q["x8"]["choix"]]
V.cle(Q["x8"], [s > 0 for s in signes])

# ================================================================ figures
V.titre("Figures")
for q in V.QUESTIONS:
    n = q["figure_corrige"]
    V.ok(n in FIG and any(s in FIG[n] for s in ("otGreen", "legV")), f"{n} : présente et en vert")
V.fin()
