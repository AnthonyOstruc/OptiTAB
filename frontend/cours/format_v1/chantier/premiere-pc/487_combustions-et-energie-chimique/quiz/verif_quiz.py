# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Combustions et énergie chimique » (physique-chimie Première, notion 487).

Équations lues dans les énoncés et les figures : conservation des éléments, plus petits entiers, coefficient du
dioxygène recalculé par la formule $x + y/4 - z/2$ ; masses molaires recalculées ; énergies libérées et pouvoirs
calorifiques recalculés ; liaisons comptées depuis les formules brutes (chaîne carbonée linéaire) et énergies de
réaction estimées avec la table du cours ; mesure à la canette recalculée ; masses de CO2 par mégajoule et par heure
de vol recalculées ; chaque risque associé à la cause donnée par le cours.

    python verif_quiz.py
"""
import re
import sys
from fractions import Fraction
from math import gcd
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]
MA = {"C": 12.0, "H": 1.0, "O": 16.0}


def atomes(formule):
    d = {}
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", formule):
        d[el] = d.get(el, 0) + int(n or 1)
    return d


def masse_molaire(formule):
    return sum(MA[el] * n for el, n in atomes(formule).items())


def membre(texte):
    out = []
    for terme in texte.split(" + "):
        m = re.fullmatch(r"\s*(\d+)?\s*([A-Za-z0-9]+)\s*", terme)
        out.append((int(m.group(1) or 1), m.group(2)))
    return out


def equations(texte):
    """Toutes les équations mhchem « a A + b B -> c C + d D » d'un texte : [(gauche, droite)]."""
    res = []
    for corps in re.findall(r"\\ce\{([^}]*->[^}]*)\}", texte):
        g, d = corps.split("->")
        res.append((membre(g), membre(d)))
    return res


def bilan(cote):
    tot = {}
    for c, e in cote:
        for el, n in atomes(e).items():
            tot[el] = tot.get(el, 0) + c * n
    return tot


def ajustee(eq):
    g, d = eq
    coefs = [c for c, _ in g + d]
    p = 0
    for c in coefs:
        p = gcd(p, c)
    return bilan(g) == bilan(d) and p == 1


def o2_par_mole(formule):
    a = atomes(formule)
    return Fraction(a.get("C", 0)) + Fraction(a.get("H", 0), 4) - Fraction(a.get("O", 0), 2)


def equation_attendue(formule):
    """Plus petits entiers de la combustion complète d'un combustible CxHyOz."""
    a = atomes(formule)
    co2, h2o, o2 = Fraction(a["C"]), Fraction(a["H"], 2), o2_par_mole(formule)
    k = 1
    while any((k * v).denominator != 1 for v in (co2, h2o, o2)):
        k += 1
    return [(k, formule), (int(k * o2), "O2")], [(int(k * co2), "CO2"), (int(k * h2o), "H2O")]


def norme(eq):
    g, d = eq
    return sorted(g), sorted(d)


def e(v):
    return f"{round(v):,}".replace(",", "\\,")


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque corrigé se termine par un résultat encadré")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_489.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_427.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI")
V.ok(all(f"## {r}. {p}" in cours for r, p in zip(romains, V.QUIZ["parties"])) and "## VII." not in cours,
     "parties = titres du cours (I à VI)")
V.ok(EXO["parties"] == V.QUIZ["parties"], "l'épreuve couvre les six parties du cours")
for mot in ("dodécane", "hexane", "heptane", "nonane", "méthanol", "propan-1-ol", "butan-1-ol", "paraffine", "bougie",
            "lampe à huile", "avion", "638", "1\\,428", "3\\,855", "7\\,514", "44{,}8", "997", "19{,}8", "0{,}95", "15{,}5",
            "30{,}5", "18\\,810", "44{,}2", "25{,}8", "21\\,945", "0{,}85", "99\\,450", "2\\,250", "18\\,056", "23\\,732",
            "5\\,676", "23\\,831", "31\\,334", "7\\,503", "61{,}6", "68{,}5", "0{,}75", "C12H26", "C9H20", "C6H14", "C7H16"):
    V.ok(mot not in tout, f"« {mot} » absent du cours, des exercices et de la fiche")
V.ok(not re.search(r"(?<![A-Za-zéÉ])[ée]thane", tout.replace("Méthane", "").replace("méthane", "")),
     "« éthane » absent du cours, des exercices et de la fiche (méthane exclu)")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), f"un schéma dans chacun des {len(V.QUESTIONS)} corrigés")
for n in ("c1_enonce", "ex_enonce"):
    V.ok(not any(s in FIG[n] for s in ("otGreen", "legV")), f"figure d'énoncé « {n} » sans vert")
V.ok(not any(m in FIG["c1_enonce"] for m in ("pesée", "Delta m", "avant")), "c1_enonce : ne dit pas qu'il faut peser la bougie")

# table des énergies de liaison du cours
D = {l: int(v) for l, v in re.findall(r"\| (C–H|C–C|O=O|O–H|C=O)[^|]*\| \$(\d+)\$ \|", cours)}
V.ok(D == {"C–H": 415, "C–C": 348, "O=O": 498, "O–H": 463, "C=O": 804}, f"énergies de liaison lues dans le cours : {D}")
V.ok(dict(POINTS["liaisons"]) == D, "ex_enonce : même table que le cours")
V.ok(all(f"{l}, ${d}$" in Q["b5"]["enonce"] for l, d in D.items() if l in ("C–H", "C–C", "O=O", "C=O", "O–H")),
     "b5 : énergies de liaison de l'énoncé = table du cours")


def liaisons(formule, coef_o2):
    """Liaisons rompues et formées pour une mole d'alcane CnH2n+2 (chaîne linéaire)."""
    a = atomes(formule)
    n, h = a["C"], a["H"]
    assert h == 2 * n + 2 and "O" not in a
    rompues = [("C–H", h, D["C–H"]), ("C–C", n - 1, D["C–C"]), ("O=O", coef_o2, D["O=O"])]
    formees = [("C=O", 2 * n, D["C=O"]), ("O–H", h, D["O–H"])]
    return rompues, formees


def somme(liste):
    return sum(k * d for _, k, d in liste)


# ================================================================ quiz 1
V.titre("Quiz 1 : combustions et équations")
q = Q["a1"]
V.cle(q, ["dioxygène" in c for c in q["choix"]])
V.ok("comburant" in cours and "dioxygène" in cours, "a1 : le cours définit le comburant (dioxygène)")
V.ok("la paraffine" in FIG["a1_corrige"] and "comburant : le dioxygène" in FIG["a1_corrige"], "a1_corrige : triangle du feu de la bougie")
V.vf(Q["a2"], False)
V.ok("il trouble l’eau de chaux" in cours and "de la buée apparaît" in cours, "a2 : tests du cours (buée = eau ; eau de chaux = CO2)")
V.ok("troublée : $\\ce{CO2}$" in FIG["a2_corrige"] and "de l'eau" in FIG["a2_corrige"], "a2_corrige : chaque test et ce qu'il révèle")
q = Q["a3"]
eq = equation_attendue("C6H14")
V.ok(eq[0][1] == (19, "O2"), f"a3 : équation recalculée {eq}")
V.saisies(q, 19, 0)
(eqf,) = equations(FIG["a3_corrige"])
V.ok(ajustee(eqf) and norme(eqf) == norme(eq), "a3_corrige : équation ajustée, plus petits entiers")
q = Q["a4"]
for g, dr in zip(q["gauche"], q["droite"]):
    formule = re.search(r"\\ce\{(\w+)\}", g).group(1)
    (eqd,) = equations(dr)
    V.ok(ajustee(eqd) and norme(eqd) == norme(equation_attendue(formule)), f"a4 : {formule} ↔ équation ajustée et minimale")
    V.ok(sum(1 for d2 in q["droite"] if f" {formule} " in f" {d2.replace('$', ' ').replace('{', ' ').replace('}', ' ')} "
             or re.search(rf"\b\d* ?{formule}\b", d2)) == 1, f"a4 : une seule équation contient {formule}")
for nom, formule, c, h, o in POINTS["a4"]:
    a = atomes(formule)
    V.ok((c, h, o) == (a["C"], a["H"] / 2, float(o2_par_mole(formule))), f"a4_corrige : {nom} {c} CO2, {h} H2O, {o} O2 par mole")
    V.ok(nom in "".join(q["gauche"]), f"a4_corrige : {nom} est un combustible de l'énoncé")
q = Q["a5"]
a = atomes("C3H8O")
o2 = o2_par_mole("C3H8O")
(eqc,) = equations(q["choix"][2])
V.ok(o2 == Fraction(9, 2) and o2_par_mole("C3H8") == 5, f"a5 : {o2} O2 par mole de propan-1-ol, 5 pour le propane")
V.cle(q, [(a["C"], a["H"] // 2) == (3, 4), o2 == 5, ajustee(eqc) and norme(eqc) == norme(equation_attendue("C3H8O")),
          Fraction(3 * 3 + 1, 2) == o2, True])
(eqf,) = equations(FIG["a5_corrige"])
V.ok(ajustee(eqf), "a5_corrige : équation ajustée")

# ================================================================ quiz 2
V.titre("Quiz 2 : énergie libérée et énergies de liaison")
q = Q["b1"]
V.cle(q, ["cède" in c for c in q["choix"]])
V.ok("$638$ kJ par mole" in FIG["b1_corrige"], "b1_corrige : énergie cédée par mole")
pc_hexane = 44.8e6 / 1e3   # J/g
V.vf(Q["b2"], abs(pc_hexane - 44.8e3) < 1e-9)
q = Q["b3"]
n = 50.0 / masse_molaire("CH4O")
V.ok(masse_molaire("CH4O") == 32.0, "b3 : M(méthanol) = 32,0 g/mol recalculée")
V.saisies(q, n * 638, 4)
V.ok(round(n * 638) == 997 and f"{n:.4f}" == "1.5625", f"b3 : n = {n:.4f} mol, Q = {n * 638:.1f} kJ")
q = Q["b4"]
mots = ["formules développées", "rompues", "formées", "E_r", "signe"]
V.ok(all(m in t for m, t in zip(mots, q["etapes"])), "b4 : formules, rompues, formées, différence, signe")
V.ok("\\sum D_{\\text{rompues}} - \\sum D_{\\text{formées}}" in cours, "b4 : même relation que le cours")
q = Q["b5"]
(eqb,) = equations(q["enonce"])
V.ok(ajustee(eqb) and norme(eqb) == norme(equation_attendue("C9H20")), "b5 : équation du nonane ajustée")
r, fo = liaisons("C9H20", 14)
er = somme(r) - somme(fo)
V.ok(POINTS["b5"] == (r, fo), f"b5_corrige : liaisons comptées {r} / {fo}")
V.ok((somme(r), somme(fo), er) == (18056, 23732, -5676), f"b5 : rompues {somme(r)}, formées {somme(fo)}, E_r = {er}")
V.cle(q, [[(l, k) for l, k, _ in r] == [("C–H", 20), ("C–C", 8), ("O=O", 14)],
          [(l, k) for l, k, _ in fo] == [("C=O", 18), ("O–H", 20)], er == -5676, False, False])
V.ok(all(e(v) in FIG["b5_corrige"] for v in (somme(r), somme(fo), -er)), "b5_corrige : totaux et bilan affichés")

# ================================================================ quiz 3
V.titre("Quiz 3 : mesurer et choisir un combustible")
q = Q["c1"]
V.cle(q, ["paraffine brûlée" in c for c in q["choix"]])
V.ok("Delta m" in FIG["c1_corrige"] and "otGreenDark" in FIG["c1_corrige"], "c1_corrige : pesée de la bougie en vert")
V.vf(Q["c2"], False)
V.ok("gaz toxique et inodore" in cours, "c2 : le cours dit que le monoxyde de carbone est inodore")
q = Q["c3"]
dt = 30.5 - 15.5
Qeau = 300 * 4.18 * dt
pc = Qeau / 1000 / 0.95
V.saisies(q, pc, 0.1)
V.ok(round(Qeau) == 18810 and round(pc, 1) == 19.8, f"c3 : Δθ = {dt}, Q = {Qeau:.0f} J, PC = {pc:.2f} kJ/g")
V.ok("18\\,810" in FIG["c3_corrige"] and "19{,}8" in FIG["c3_corrige"], "c3_corrige : mêmes valeurs")
q = Q["c4"]
regle = [("Intoxication", "monoxyde"), ("Explosion", "fuite de gaz"), ("effet de serre", "dioxyde de carbone"),
         ("Pollution", "particules")]
V.ok(all(m1 in g and m2 in d for g, d, (m1, m2) in zip(q["gauche"], q["droite"], regle)), "c4 : chaque risque et sa cause")
V.ok(all(m in cours for m in ("explosions (fuites de gaz)", "intoxications au monoxyde de carbone", "particules, oxydes d’azote")),
     "c4 : risques et causes cités par le cours")
q = Q["c5"]
g_mj = {}
for nom, formule, er_ in POINTS["c5"]:
    g_mj[nom] = atomes(formule)["C"] * 44.0 / (er_ / 1000)
    V.ok(f"{er_:,}".replace(",", "\\,") in q["enonce"], f"c5 : E_r du {nom} dans l'énoncé")
V.ok(round(g_mj["éthane"], 1) == 61.6 and round(g_mj["hexane"], 1) == 68.5, f"c5 : {g_mj}")
hc = {nom: atomes(fo_)["H"] / atomes(fo_)["C"] for nom, fo_, _ in POINTS["c5"]}
V.cle(q, [atomes("C2H6")["C"] * 44.0 == 88.0, abs(g_mj["éthane"] - 62) < 1, g_mj["hexane"] < g_mj["éthane"],
          abs(g_mj["hexane"] - g_mj["éthane"]) < 0.5, hc["éthane"] > hc["hexane"] and g_mj["éthane"] < g_mj["hexane"]])
V.ok("61{,}6" in Q["c5"]["explication"] and "68{,}5" in Q["c5"]["explication"], "c5 : valeurs du corrigé")
V.ok("2{,}3" in Q["c5"]["explication"] and round(hc["hexane"], 1) == 2.3, "c5 : rapport H/C de l'hexane")

# ================================================================ épreuve
V.titre("Épreuve : le kérosène d'un avion")
ctx = EXO["contexte"]
M = masse_molaire("C12H26")
V.ok(M == 170.0 and "$M = 170\\ " in ctx, f"épreuve : M(dodécane) = {M} g/mol recalculée")
for t in ("$\\ce{C12H26}$", "$3\\,000$ L", "$0{,}75$ kg/L", "$E_r = -7\\,514", "$M(\\ce{CO2}) = 44{,}0", "4{,}18"):
    V.ok(t in ctx, f"épreuve : donnée « {t} »")
V.vf(Q["x1"], False)
V.ok("le kérosène" in FIG["x1_corrige"] and "comburant : le dioxygène" in FIG["x1_corrige"], "x1_corrige : triangle du feu du kérosène")
q = Q["x2"]
att = equation_attendue("C12H26")
V.ok(norme(att) == norme(([(2, "C12H26"), (37, "O2")], [(24, "CO2"), (26, "H2O")])), f"x2 : équation recalculée {att}")
V.cle(q, [ajustee(equations(c)[0]) and norme(equations(c)[0]) == norme(att) for c in q["choix"]])
(eqf,) = equations(FIG["x2_corrige"])
V.ok(ajustee(eqf), "x2_corrige : équation ajustée")
pc = 7514 / M
V.saisies(Q["x3"], pc, 0.1)
V.ok(round(pc, 1) == 44.2, f"x3 : PC = {pc:.3f} MJ/kg")
m = 0.75 * 3000
Qv = m * round(pc, 1)
V.saisies(Q["x4"], Qv, 500)
V.ok(m == 2250 and round(Qv) == 99450 and round(Qv / 3.6, -2) == 27600, f"x4 : m = {m} kg, Q = {Qv:.0f} MJ = {Qv / 3.6:.0f} kWh")
V.ok("99\\,450" in FIG["x4_corrige"] and "27\\,600" in FIG["x4_corrige"], "x4_corrige : mêmes valeurs")
r, fo = liaisons("C12H26", 18.5)
er = somme(r) - somme(fo)
V.ok(POINTS["x5"] == (r, fo), f"x5_corrige : liaisons comptées {r} / {fo}")
V.ok((round(somme(r)), somme(fo), round(er)) == (23831, 31334, -7503), f"x5 : rompues {somme(r)}, formées {somme(fo)}, E_r = {er}")
V.cle(Q["x5"], [[(l, k) for l, k, _ in r][:2] == [("C–H", 26), ("C–C", 11)], somme(fo) < somme(r),
                [(l, k) for l, k, _ in fo] == [("C=O", 24), ("O–H", 26)], abs(er + 7500) < 10 and abs(er + 7514) < 20, False])
V.ok(all(e(v) in FIG["x5_corrige"] for v in (somme(r), somme(fo), -er)), "x5_corrige : totaux et bilan affichés")
V.ok("phase gazeuse" in cours, "x5 : le cours limite la méthode à la phase gazeuse")
q6 = 420 * 4.18 * 12.5
pc_mes = q6 / 1000 / 0.85
ecart = (round(pc, 1) - round(pc_mes, 1)) / round(pc, 1) * 100
cands = [float(re.search(r"\d+", c).group()) for c in Q["x6"]["choix"]]
V.ok(round(q6) == 21945 and round(pc_mes, 1) == 25.8 and round(ecart) == 42, f"x6 : Q = {q6:.0f} J, PC = {pc_mes:.2f}, écart = {ecart:.1f} %")
V.cle(Q["x6"], [abs(c - ecart) < 1.5 for c in cands])
V.ok(round(pc_mes / pc * 100) == 58 and round((pc - pc_mes) / pc_mes * 100) == 71, "x6 : distracteurs 58 % (rapport) et 71 % (mauvaise référence)")
n_dod = m * 1000 / M
m_co2 = n_dod * 12 * 44.0 / 1e6
V.saisies(Q["x7"], m_co2, 0.1)
V.ok(f"{n_dod:.3g}" == "1.32e+04" and f"{n_dod * 12:.3g}" == "1.59e+05" and round(m_co2, 1) == 7.0,
     f"x7 : n = {n_dod:.0f} mol, n(CO2) = {n_dod * 12:.0f} mol, m = {m_co2:.3f} t")
q = Q["x8"]
V.cle(q, ["prélevé" in c for c in q["choix"]])
V.ok("biocarburants, dont le carbone vient du $\\ce{CO2}$ absorbé récemment par les plantes" in cours, "x8 : même idée que le cours")
V.ok("photosynthèse" in FIG["x8_corrige"] and "combustion" in FIG["x8_corrige"], "x8_corrige : cycle du carbone")

# ================================================================ figures
V.titre("Figures")
for q in V.QUESTIONS:
    n = q["figure_corrige"]
    V.ok(n in FIG and "otGreenDark" in FIG[n], f"{n} : présente et en vert")
V.fin()
