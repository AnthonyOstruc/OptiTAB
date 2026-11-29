TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 4 + ["Problème"] * 3 + ["Type examen"] * 2
import importlib.util
import re as re_

spec_ = importlib.util.spec_from_file_location("fig505", ICI / "figures" / "figures.py")
FM = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(FM)
NA = 6.02e23


def composition(formule):
    """'Cu(OH)2' -> {'Cu': 1, 'O': 2, 'H': 2} ; gère un niveau de parenthèses."""
    tot = {}
    for groupe, mult in re_.findall(r"\(([^()]*)\)(\d*)", formule):
        for el, n in re_.findall(r"([A-Z][a-z]?)(\d*)", groupe):
            tot[el] = tot.get(el, 0) + int(n or 1) * int(mult or 1)
    reste = re_.sub(r"\([^()]*\)\d*", "", formule)
    for el, n in re_.findall(r"([A-Z][a-z]?)(\d*)", reste):
        tot[el] = tot.get(el, 0) + int(n or 1)
    return tot


def bilan(cote):
    tot, q = {}, 0
    for coef, formule, charge in cote:
        for el, n in composition(formule).items():
            tot[el] = tot.get(el, 0) + coef * n
        q += coef * charge
    return tot, q


EQUATIONS = {  # nom : (réactifs, produits) ; (coefficient, formule, charge)
    "propane": ([(1, "C3H8", 0), (5, "O2", 0)], [(3, "CO2", 0), (4, "H2O", 0)]),
    "argent": ([(1, "Ag", 1), (1, "Cl", -1)], [(1, "AgCl", 0)]),
    "zinc": ([(1, "Zn", 0), (2, "H", 1)], [(1, "Zn", 2), (1, "H2", 0)]),
    "éthylène": ([(1, "C2H4", 0), (3, "O2", 0)], [(2, "CO2", 0), (2, "H2O", 0)]),
    "calcaire": ([(1, "CaCO3", 0)], [(1, "CaO", 0), (1, "CO2", 0)]),
    "eau": ([(2, "H2", 0), (1, "O2", 0)], [(2, "H2O", 0)]),
    "magnésium": ([(1, "Mg", 0), (2, "H", 1)], [(1, "Mg", 2), (1, "H2", 0)]),
    "méthane": ([(1, "CH4", 0), (2, "O2", 0)], [(1, "CO2", 0), (2, "H2O", 0)]),
    "bicarbonate": ([(1, "HCO3", -1), (1, "CH3COOH", 0)], [(1, "CO2", 0), (1, "H2O", 0), (1, "CH3COO", -1)]),
    "fer": ([(4, "Fe", 0), (3, "O2", 0)], [(2, "Fe2O3", 0)]),
    "butane": ([(2, "C4H10", 0), (13, "O2", 0)], [(8, "CO2", 0), (10, "H2O", 0)]),
    "azoture": ([(2, "NaN3", 0)], [(2, "Na", 0), (3, "N2", 0)]),
    "ammoniac": ([(1, "N2", 0), (3, "H2", 0)], [(2, "NH3", 0)]),
    "aluminium": ([(4, "Al", 0), (3, "O2", 0)], [(2, "Al2O3", 0)]),
    "éthanol": ([(1, "C2H6O", 0), (3, "O2", 0)], [(2, "CO2", 0), (3, "H2O", 0)]),
    "cuivre": ([(1, "Cu", 2), (2, "HO", -1)], [(1, "Cu(OH)2", 0)]),
}
for nom, (cr, cp) in EQUATIONS.items():
    br, qr = bilan(cr)
    bp, qp = bilan(cp)
    ok(br == bp, f"équation {nom} : éléments conservés {br} / {bp}")
    ok(qr == qp, f"équation {nom} : charges conservées ({qr} / {qp})")
TEXTES = {
    "propane": "C_3H_8 + 5\\,O_2 \\rightarrow 3\\,CO_2 + 4\\,H_2O", "argent": "Ag^+(aq) + Cl^-(aq) \\rightarrow AgCl(s)",
    "zinc": "Zn(s) + 2\\,H^+(aq) \\rightarrow Zn^{2+}(aq) + H_2(g)", "éthylène": "C_2H_4 + 3\\,O_2 \\rightarrow 2\\,CO_2 + 2\\,H_2O",
    "calcaire": "CaCO_3 \\rightarrow CaO + CO_2", "eau": "2\\,H_2 + O_2 \\rightarrow 2\\,H_2O",
    "magnésium": "Mg(s) + 2\\,H^+(aq) \\rightarrow Mg^{2+}(aq) + H_2(g)", "méthane": "CH_4 + 2\\,O_2 \\rightarrow CO_2 + 2\\,H_2O",
    "fer": "4\\,Fe + 3\\,O_2 \\rightarrow 2\\,Fe_2O_3", "butane": "2\\,C_4H_{10} + 13\\,O_2 \\rightarrow 8\\,CO_2 + 10\\,H_2O",
    "azoture": "2\\,NaN_3 \\rightarrow 2\\,Na + 3\\,N_2", "ammoniac": "N_2 + 3\\,H_2 \\rightarrow 2\\,NH_3",
    "aluminium": "4\\,Al + 3\\,O_2 \\rightarrow 2\\,Al_2O_3", "éthanol": "C_2H_6O + 3\\,O_2 \\rightarrow 2\\,CO_2 + 3\\,H_2O",
    "cuivre": "Cu^{2+} + 2\\,HO^- \\rightarrow Cu(OH)_2",
}
for nom, txt in TEXTES.items():
    ok(txt in TOUT, f"équation {nom} écrite dans les textes")
# exercice 2 : schéma cohérent avec les compositions
for cr, cp in FM.EQ2:
    def tot(cote):
        t_, q_ = {}, 0
        for c, f in cote:
            for el, n in FM.COMPO2[f].items():
                t_[el] = t_.get(el, 0) + c * n
            q_ += c * FM.CHARGES2.get(f, 0)
        return t_, q_
    ok(tot(cr) == tot(cp), f"ex2 équation du schéma ajustée : {cr} -> {cp}")

# ---------------------------------------------------------------- schémas moléculaires : conservation des atomes
ok(FM.compter(FM.SYS_INIT) == FM.compter(FM.SYS_FIN) == {"C": 3, "O": 10}, "c_systeme : atomes conservés")
ok(FM.compter(FM.LIM_INIT) == FM.compter(FM.LIM_FIN) == {"H": 12, "O": 4}, "c_limitant : atomes conservés")
ok(sum(1 for n_, _, _ in FM.LIM_FIN if n_ == "H2") == 2 and sum(1 for n_, _, _ in FM.LIM_FIN if n_ == "H2O") == 4, "c_limitant : 4 H2O et 2 H2")
ok(sum(1 for n_, _, _ in FM.SYS_FIN if n_ == "O2") == 2, "c_systeme : 2 O2 restants")

# ---------------------------------------------------------------- cours
egal(0.60 / 5, 0.12, 2, "cours propane quotient O2")
egal(0.60 - 5 * 0.10, 0.10, 2, "cours propane O2 restant")
egal(3 * 0.10, 0.30, 2, "cours CO2")
egal(4 * 0.10, 0.40, 2, "cours H2O")
egal(0.40 / 2, 0.20, 2, "cours mélange stœchiométrique")
p_cours = [b_ for b_ in BLOCS_PYTHON if "C3H8" in b_][0]
ok(lance(p_cours) == "x = 0.1\nC3H8 0.0\nO2 0.1", "programme du cours")
ok("```console\nx = 0.1\nC3H8 0.0\nO2 0.1\n```" in COURS, "console du cours")
adapt = p_cours.replace('nu = {"C3H8": 1, "O2": 5}', 'nu = {"H2": 2, "O2": 1}').replace('n = {"C3H8": 0.10, "O2": 0.60}', 'n = {"H2": 0.40, "O2": 0.20}')
ok(lance(adapt) == "x = 0.2\nH2 0.0\nO2 0.0", "cours remarque : mélange stœchiométrique")
ok(FM.compter([("C", 0, 0)]) == {"C": 1}, "outil compter")

# ---------------------------------------------------------------- exercices 4, 5, 8, 9
egal(FM.X4, 1.5, 1, "ex4 x")
ok(FM.FIN4 == {"H2": 0.0, "O2": 0.5, "H2O": 3.0}, "ex4 état final")
egal(2 * FM.N4["H2"], 2 * FM.FIN4["H2O"], 1, "ex4 atomes H")
egal(2 * FM.N4["O2"], 2 * FM.FIN4["O2"] + FM.FIN4["H2O"], 1, "ex4 atomes O")
egal(FM.X5, 0.20, 2, "ex5 x")
ok(abs(FM.FIN5["O2"] - 0.10) < 1e-9 and FM.FIN5["CO2"] == 0.20 and abs(FM.FIN5["H2O"] - 0.40) < 1e-9, "ex5 état final")
sci(0.20 * NA, 1.20, 3, "ex5 molécules de CO2")
sci(0.20 * NA * 7.31e-26, 8.8, 2, "ex5 masse de CO2")
egal(FM.X8, 0.10, 2, "ex8 x")
egal(0.40 / 3, 0.13, 2, "ex8 quotient O2")
ok(abs(FM.FIN8["O2"] - 0.10) < 1e-9 and abs(FM.FIN8["Fe2O3"] - 0.20) < 1e-9 and abs(FM.FIN8["Fe"]) < 1e-9, "ex8 état final")
sci(0.40 * NA, 2.41, 3, "ex8 atomes de fer")
sci(0.40 * NA * 9.27e-26, 2.2, 2, "ex8 masse de fer")
egal(3 / 4 * 0.40, 0.30, 2, "ex8 dioxygène minimal")
egal(FM.X9, 1.5, 1, "ex9 x")
ok(FM.FIN9 == {"A": 1.0, "B": 0.0}, "ex9 état final")
p9 = [b_ for b_ in BLOCS_PYTHON if "nA, nB" in b_][0]
ok(lance(p9) == "B limitant 1.0", "ex9 sortie")
ok("```console\nB limitant 1.0\n```" in EXOS, "ex9 console")
ok(lance(p9.replace("nA, nB = 4.0, 1.5", "nA, nB = 3.0, 1.5")) == "mélange stœchiométrique", "ex9 3,0 et 1,5")
ok(lance(p9.replace("nA, nB = 4.0, 1.5", "nA, nB = 2.0, 1.5")) == "A limitant 0.5", "ex9 2,0 et 1,5")

# ---------------------------------------------------------------- exercices 6, 7
ok(FM.V6 == [5, 10, 15, 20] and FM.V6_STOECH == 10, "ex6 volumes")
ok(FM.R6[0] < FM.R6[1] == FM.R6[2] == FM.R6[3], "ex6 ballons : le premier plus petit, les trois autres égaux")
ok([t1 - t0 for _, _, t0, t1 in FM.T7] == [7, -7, 6], "ex7 variations")

# ---------------------------------------------------------------- exercices 10 à 12
egal(13 / 2 * FM.N10_BUTANE, 0.065, 3, "ex10 dioxygène")
egal(8 / 2 * FM.N10_BUTANE, 0.040, 3, "ex10 CO2")
egal(10 / 2 * FM.N10_BUTANE, 0.050, 3, "ex10 eau")
egal(8 * 2 + 10, 26, 0, "ex10 atomes d'oxygène")
sci(2 * 1.67e-27, 3.34, 3, "ex11 masse H2")
N11 = FM.M11_H2 / 3.34e-27
sci(N11, 1.50, 3, "ex11 N")
sci(N11 / NA, 2.5, 2, "ex11 n")
sci(N11 / NA / 2, 1.2, 2, "ex11 O2")
egal(N11 * 2.99e-26, 45, 0, "ex11 masse d'eau")
egal(2.49e3 / 2 / 1e3, 1.2, 1, "ex11 calcul écrit")
me12 = 3.82e-26 + 3 * 2.33e-26
sci(me12, 1.081, 4, "ex12 masse NaN3")
N12 = FM.M12_AZOTURE / me12
sci(N12, 6.0, 2, "ex12 N")
egal(N12 / NA, 1.00, 2, "ex12 n")
egal(1.5 * 1.00, 1.50, 2, "ex12 N2")
# cours : effets thermiques
ok(True, "fin")
