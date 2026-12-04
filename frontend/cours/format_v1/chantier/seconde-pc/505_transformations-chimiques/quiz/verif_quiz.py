# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Transformations chimiques » (physique-chimie Seconde, notion 505).

Chaque équation est relue atome par atome et charge par charge (analyseur de formules) ; nombres stœchiométriques
recherchés par force brute (plus petits entiers) ; réactif limitant, état final et quantités recalculés à partir des
quotients n / nombre stœchiométrique ; courbe n(H2) = f(n(H+)) reconstruite ; masses des entités CO et O2 recalculées ;
clés des qcm, vrai-faux, cases à cocher et associations recalculées ; programmes Python exécutés et affichages
comparés aux affirmations ; énoncés sans vert ; données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import contextlib
import io
import itertools
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402
import quiz_verif_commun  # noqa: E402

quiz_verif_commun.VERTS += ("legV", "flV", "flVV")  # notes et flèches vertes de ce chapitre

V = Verif(__file__)
Q, FIG, POINTS, MF = V.Q, V.FIG, V.FIGM.POINTS, V.FIGM
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_507.txt", "exercices.txt", "fiche_445.txt"))
U = 1.6605e-27
MASSE = {"C": 12.011, "O": 15.999}


# ---------------------------------------------------------------- analyse des équations
def compo(formule):
    """Formule (sans état) → (Counter des atomes, charge)."""
    charge = 0
    m = re.search(r"\^\{?(\d*)([+-])\}?$", formule)
    if m:
        charge = (int(m.group(1)) if m.group(1) else 1) * (1 if m.group(2) == "+" else -1)
        formule = formule[:m.start()]
    pile = [Counter()]
    for t in re.finditer(r"([A-Z][a-z]?|\(|\))(?:_\{?(\d+)\}?)?", formule):
        tok, n = t.group(1), int(t.group(2) or 1)
        if tok == "(":
            pile.append(Counter())
        elif tok == ")":
            c = pile.pop()
            for k, v in c.items():
                pile[-1][k] += v * n
        else:
            pile[-1][tok] += n
    return pile[0], charge


def membre(texte):
    """« 2\\,C_2H_2 + 5\\,O_2 » → liste (coefficient, formule)."""
    texte = re.sub(r"\((s|l|g|aq)\)", "", texte)
    especes = []
    for e in texte.split(" + "):
        e = e.strip()
        m = re.fullmatch(r"(\d+)\\,(.+)", e)
        especes.append((int(m.group(1)), m.group(2)) if m else (1, e))
    return especes


def bilan(especes):
    tot, ch = Counter(), 0
    for k, form in especes:
        c, q = compo(form)
        for el, n in c.items():
            tot[el] += k * n
        ch += k * q
    return tot, ch


def equation(eq):
    g, d = eq.split(" \\rightarrow ")
    return membre(g), membre(d)


def conservee(eq):
    g, d = equation(eq)
    return bilan(g) == bilan(d)


def formules(eq):
    g, d = equation(eq)
    return {f for _, f in g + d}


def math(texte):
    return re.search(r"\\mathrm\{(.*)\}", texte).group(1)


def plus_petits(formes_g, formes_d, nmax=12):
    """Plus petits nombres stœchiométriques entiers qui conservent éléments et charges."""
    formes = formes_g + formes_d
    signes = [1] * len(formes_g) + [-1] * len(formes_d)
    cc = [compo(fo) for fo in formes]
    elements = sorted({el for c, _ in cc for el in c})
    for coefs in sorted(itertools.product(range(1, nmax + 1), repeat=len(formes)), key=sum):
        if all(sum(s * k * c[el] for s, k, (c, _) in zip(signes, coefs, cc)) == 0 for el in elements) \
                and sum(s * k * q for s, k, (_, q) in zip(signes, coefs, cc)) == 0:
            return coefs
    return None


def dec(v, nd):
    return f"{v:.{nd}f}".replace(".", "{,}")


def programme(enonce):
    return re.search(r"```python\n(.*?)```", enonce, re.S).group(1)


def executer(code):
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, {})
    return sortie.getvalue().split("\n")[:-1]


def ecrit(q, *morceaux):
    texte = q["enonce"] + q.get("explication", "") + "".join(q.get("choix", []))
    return all(m in texte for m in morceaux)


V.titre("Structure")
V.structure()
P = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [P[0:2], P[1:3], P[3:5]], "quiz 1 : parties I-II ; quiz 2 : II-III ; quiz 3 : IV-V")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(set(EXO["parties"]) == set(P) and {q["partie"] for q in EXO["questions"]} == set(P), "épreuve : les cinq parties du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
for q in V.QUESTIONS:
    for bloc in re.findall(r"```python\n(.*?)```", q["enonce"], re.S):
        V.ok(max(len(l) for l in bloc.split("\n")) <= 36, f"{q['id']} : lignes de code de 36 caractères au plus (téléphone)")

V.titre("Analyseur de formules")
V.ok(compo("Fe(OH)_3") == (Counter({"Fe": 1, "O": 3, "H": 3}), 0) and compo("Cu^{2+}") == (Counter({"Cu": 1}), 2)
     and compo("NO_3^-") == (Counter({"N": 1, "O": 3}), -1) and compo("P_4O_{10}") == (Counter({"P": 4, "O": 10}), 0)
     and compo("C_6H_{12}O_6") == (Counter({"C": 6, "H": 12, "O": 6}), 0), "analyseur : Fe(OH)3, Cu2+, NO3-, P4O10, C6H12O6")
V.ok(not conservee("Cu + Ag^+ \\rightarrow Cu^{2+} + Ag") and conservee("Zn + 2\\,H^+ \\rightarrow Zn^{2+} + H_2"),
     "analyseur : détecte une charge non conservée")

V.titre("Données")
for mot in ("iodure", "plomb", "casserole", "acétylène", "C_2H_2", "H_2O_2 \\rightarrow", "Fe^{3+}", "P_4", "Diane", "CuO",
            "catalytique", "glucose", "C_6H", "SO_2", "SO_3", "Al^{3+}", "chaux vive", "levure", "baryum", "ammonium",
            "dichlore", "Cl_2", "rail", "aluminothermie", "creuset", "0{,}075", "0{,}020", "21{,}0", "8{,}5"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(not re.search(r"C_2H_6(?!O)", SOURCES), "éthane C2H6 absent des sources (seul l'éthanol C2H6O y figure)")

V.titre("Quiz 1 : système chimique et équation")
EQ1 = "Pb^{2+}(aq) + 2\\,I^-(aq) \\rightarrow PbI_2(s)"
V.ok(conservee(EQ1) and EQ1 in Q["a1"]["explication"], "a1 : équation de la pluie d'or conservée")
roles = {r[0]: r[2] for r in POINTS["a1"]}
especes_eq = formules(EQ1)
V.ok(all((roles[e] == "spectatrice") == (e not in especes_eq) for e in roles), "a1 : spectatrices = espèces absentes de l'équation")
V.cle(Q["a1"], [{e for e, r in roles.items() if r == "spectatrice"} == {"K^+", "NO_3^-"}, False, False, False])
V.vf(Q["a2"], False)
V.ok(ecrit(Q["a2"], "H_2O(l)") or "H_2O(l)" in FIG["a2_corrige"], "a2 : même espèce H2O dans le liquide et la vapeur")
c3 = plus_petits(["C_2H_2", "O_2"], ["CO_2", "H_2O"])
V.ok(c3 == (2, 5, 4, 2), f"a3 : plus petits entiers {c3}")
V.saisies(Q["a3"], c3[1], 0)
V.ok("2,5" in Q["a3"]["refusees"] and conservee("2\\,C_2H_2 + 5\\,O_2 \\rightarrow 4\\,CO_2 + 2\\,H_2O"), "a3 : 5/2 refusé ; équation ajustée conservée")
for (eqx, x), g, d in zip(POINTS["a4"], Q["a4"]["gauche"], Q["a4"]["droite"]):
    sols = [k for k in range(1, 11) if conservee(eqx.replace("x\\,", f"{k}\\,"))]
    V.ok(sols == [x] and d == f"$x = {x}$" and all(t in g for t in eqx.replace("x\\,", "").split(" ") if t not in ("+", "\\rightarrow")),
         f"a4 : {eqx} → x = {sols}")
EQ5 = math(Q["a5"]["enonce"].split("équation ")[1])
FAUX5 = math(Q["a5"]["choix"][2])
g5, d5 = equation(EQ5)
V.ok(conservee(EQ5) and bilan(g5)[1] == bilan(d5)[1] == 2, f"a5 : {EQ5} conservée, charge +2")
V.ok(bilan(membre(FAUX5.split(" \\rightarrow ")[0]))[0] == bilan(membre(FAUX5.split(" \\rightarrow ")[1]))[0] and not conservee(FAUX5),
     "a5 : l'écriture avec un seul Ag+ conserve les éléments mais pas la charge")
V.cle(Q["a5"], [bilan(g5)[0]["Ag"] == bilan(d5)[0]["Ag"] == 2, bilan(g5)[1] == bilan(d5)[1] == 2, conservee(FAUX5),
                "NO_3" in EQ5, "2\\,Ag(s)" in EQ5])

V.titre("Quiz 2 : équation et réactif limitant")
cles = []
for ch in Q["b1"]["choix"]:
    e = math(ch)
    cles.append(conservee(e) and formules(e) == {"Cu", "O_2", "CuO"} and plus_petits(["Cu", "O_2"], ["CuO"]) == tuple(k for k, _ in sum(equation(e), [])))
V.cle(Q["b1"], cles)
m_co, m_o2 = (MASSE["C"] + MASSE["O"]) * U, 2 * MASSE["O"] * U
V.ok(f"{m_co:.2e}" == "4.65e-26" and f"{m_o2:.2e}" == "5.31e-26" and ecrit(Q["b2"], "4{,}65 \\times 10^{-26}", "5{,}31 \\times 10^{-26}"),
     "b2 : masses des molécules CO et O2 recalculées")
m_b2 = 2e-3 / m_co / 2 * m_o2 * 1e3
V.ok(dec(m_b2, 1) == "1{,}1" and ecrit(Q["b2"], "1{,}1") and abs(POINTS["b2"]["m_O2"] - m_b2) < 0.01, f"b2 : 2 g de CO pour {m_b2:.3f} g de O2")
V.vf(Q["b2"], abs(m_b2 - 1) < 1e-6)
V.ok(conservee("2\\,CO + O_2 \\rightarrow 2\\,CO_2"), "b2 : équation conservée")
EQ3 = "C_6H_{12}O_6 + 6\\,O_2 \\rightarrow 6\\,CO_2 + 6\\,H_2O"
V.ok(conservee(EQ3) and EQ3 in Q["b3"]["enonce"], "b3 : combustion du glucose conservée")
q3 = (0.010 / 1, 0.075 / 6)
x3 = min(q3)
V.saisies(Q["b3"], 6 * x3, Q["b3"]["tolerance"])
V.ok(x3 == q3[0] and abs(POINTS["b3"]["CO2"] - 0.060) < 1e-12 and "0,075" in Q["b3"]["refusees"] and abs(6 * q3[1] - 0.075) < 1e-12
     and ecrit(Q["b3"], dec(0.075 - 6 * x3, 3)), f"b3 : glucose limitant, CO2 = {6 * x3:.3f} mol ; erreur 6 × 0,0125 = 0,075")
EQ4 = "2\\,SO_2 + O_2 \\rightarrow 2\\,SO_3"
x4 = min(0.50 / 2, 0.20 / 1)
V.ok(conservee(EQ4) and abs(POINTS["b4"]["x"] - x4) < 1e-12, f"b4 : {EQ4} conservée, x = {x4}")
etapes = Q["b4"]["etapes"]
V.ok([e.split(" ")[0] for e in etapes] == ["Écrire", "Calculer", "Conclure", "Établir", "Vérifier"], "b4 : ordre écrire, calculer, conclure, établir, vérifier")
V.ok(EQ4 in etapes[0] and dec(0.50 / 2, 2) in etapes[1] and dec(x4, 2) in etapes[2] and dec(0.50 - 2 * x4, 2) in etapes[3]
     and dec(2 * x4, 2) in etapes[3] and abs((0.50 - 2 * x4) + 2 * x4 - 0.50) < 1e-12, "b4 : valeurs des étapes recalculées ; soufre conservé")
V.ok(ecrit(Q["b4"], dec(0.50 - x4, 2)), "b4 : erreur fréquente 0,50 − 0,20 = 0,30 citée")
EQ5b = "2\\,Al + 6\\,H^+ \\rightarrow 2\\,Al^{3+} + 3\\,H_2"
V.ok(conservee(EQ5b) and EQ5b in Q["b5"]["enonce"], "b5 : équation de l'aluminium conservée (éléments et charges)")


def h2(nh, nal=0.020):
    return 3 * min(nal / 2, nh / 6)


C5 = POINTS["b5"]["courbe"]
V.ok(all(abs(h2(x) - y) < 1e-12 for x, y in C5) and abs(C5[1][0] - 0.060) < 1e-12 and abs(C5[1][1] - 0.030) < 1e-12,
     "b5 : courbe = 3 × min(0,020 / 2 ; n(H+) / 6), coude en (0,060 ; 0,030)")
V.ok("(0.06,0.03)" in FIG["b5_enonce"] and "otGreen" not in FIG["b5_enonce"], "b5 : coude tracé, énoncé sans vert")
al_reste = 0.020 - 2 * min(0.020 / 2, 0.080 / 6)
V.cle(Q["b5"], [0.059 / 6 < 0.020 / 2, abs(h2(0.08) - h2(0.06)) < 1e-12, abs(h2(0.1) - 0.020) < 1e-12,
                abs(0.060 / 6 - 0.020 / 2) < 1e-12, al_reste > 1e-12])

V.titre("Quiz 3 : effets thermiques et Python")
V.ok(conservee("CaO + H_2O \\rightarrow Ca(OH)_2") and POINTS["c1"] == (20, 80), "c1 : équation de la chaux vive conservée ; 20 → 80 °C")
V.cle(Q["c1"], [POINTS["c1"][1] > POINTS["c1"][0], False, False, False])
V.vf(Q["c2"], False)
T0, T1 = POINTS["c3"]
V.saisies(Q["c3"], T1 - T0, Q["c3"]["tolerance"])
V.ok(T1 - T0 < 0 and "29,5" in Q["c3"]["refusees"] and "12,5" in Q["c3"]["refusees"] and dec(T0 - abs(T1), 1) == "12{,}5",
     f"c3 : Δθ = {T1 - T0} °C (endothermique) ; erreurs de signe refusées")
V.ok("21{,}0" in FIG["c3_enonce"] and "-8{,}5" in FIG["c3_enonce"] and "otGreen" not in FIG["c3_enonce"], "c3 : énoncé avec les deux températures, sans vert")
REGLE = {"rompre": "demande de l'énergie", "former": "libère de l'énergie", "libérée l'emporte": "transformation exothermique",
         "demandée l'emporte": "transformation endothermique"}
for g, d in zip(Q["c4"]["gauche"], Q["c4"]["droite"]):
    attendu = [v for k, v in REGLE.items() if k in g]
    V.ok(attendu == [d], f"c4 : « {g} » → {d}")
code5 = programme(Q["c5"]["enonce"])
out5 = executer(code5)
V.ok(out5 == ["0.05 0.1", "0.15 0.3", "0.25 0.3"] and out5 == POINTS["c5"]["lignes"], f"c5 : affichage exécuté {out5}")
V.ok(conservee("2\\,Na + Cl_2 \\rightarrow 2\\,NaCl") and "nNa = 0.30" in code5, "c5 : équation conservée, 0,30 mol de sodium")
V.cle(Q["c5"], ["x = nNa / 2" in code5 and "if nCl2 < x" in code5, 0.05 < 0.30 / 2, out5[-1] == "0.25 0.5",
                abs(0.15 - 0.30 / 2) < 1e-12, "reste" in code5])

V.titre("Épreuve : souder des rails")
EQX = "Fe_2O_3 + 2\\,Al \\rightarrow Al_2O_3 + 2\\,Fe"
OX, AL = 50, 90
V.ok(conservee(EQX) and plus_petits(["Fe_2O_3", "Al"], ["Al_2O_3", "Fe"]) == (1, 2, 1, 2), "épreuve : équation ajustée et minimale")
V.ok(f"${OX}$ mol d'oxyde de fer et ${AL}$ mol d'aluminium" in EXO["contexte"] and POINTS["epreuve"]["x"] == min(OX, AL / 2),
     "épreuve : 50 mol d'oxyde de fer et 90 mol d'aluminium")
_, dx = equation(EQX)
V.ok({f for _, f in dx} == {"Al_2O_3", "Fe"} and [r[2] for r in POINTS["x1"]] == ["réactif", "réactif", "produit", "produit"], "x1 : produits Fe et Al2O3")
V.cle(Q["x1"], [True, False, False, False])
V.vf(Q["x2"], False)
V.cle(Q["x3"], [conservee(math(c)) and formules(math(c)) == {"Fe_2O_3", "Al", "Al_2O_3", "Fe"}
                and plus_petits(["Fe_2O_3", "Al"], ["Al_2O_3", "Fe"]) == tuple(k for k, _ in sum(equation(math(c)), []))
                for c in Q["x3"]["choix"]])
xq = {"Fe_2O_3": OX / 1, "Al": AL / 2}
lim = min(xq, key=xq.get)
x = xq[lim]
V.vf(Q["x4"], lim == "Fe_2O_3")
V.ok(lim == "Al" and x == 45 and OX < AL, "x4 : aluminium limitant (45 < 50) bien que plus abondant")
V.saisies(Q["x5"], 2 * x, Q["x5"]["tolerance"])
V.ok(POINTS["x5"] == 90 and "100" in Q["x5"]["refusees"], "x5 : 90 mol de fer ; 2 × 50 = 100 refusé")
fin = {e: b for e, a, b in POINTS["x6"]}
V.ok(fin["$\\mathrm{Fe_2O_3}$"] == OX - x == 5 and fin["$\\mathrm{Al}$"] == AL - 2 * x == 0 and fin["$\\mathrm{Al_2O_3}$"] == x
     and fin["$\\mathrm{Fe}$"] == 2 * x, "x6 : état final recalculé")
V.cle(Q["x6"], [OX - x == 5, AL - 2 * x == 40, x == 45, OX / 1 == AL / 2, 2 * OX == 2 * (OX - x) + 2 * x])
V.ok(AL - OX == 40 and ecrit(Q["x6"], "90 - 50"), "x6 : le piège 40 = 90 − 50 expliqué")
V.saisies(Q["x7"], 2 * OX, Q["x7"]["tolerance"])
V.ok(POINTS["x7"] == 100 and "25" in Q["x7"]["refusees"] and ecrit(Q["x7"], "10$ mol"), "x7 : 100 mol ; 50 / 2 = 25 refusé ; il en manque 10")
code8 = programme(EXO["questions"][7]["enonce"])
out8 = executer(code8)
V.ok(out8 == ["x = 45.0", "fer : 90.0", "oxyde restant : 5.0"] and out8 == POINTS["x8"]["lignes"], f"x8 : affichage exécuté {out8}")
out8b = executer(code8.replace("n_al = 50, 90", "n_al = 50, 120"))
V.ok(out8b[-1] == "oxyde restant : 0", f"x8 : avec n_al = 120 → {out8b[-1]}")
V.cle(Q["x8"], [float(out8[0].split()[-1]) == min(50, 90 / 2), "fer : 90.0" in out8, "oxyde restant : 0" in out8,
                out8b[-1] == "oxyde restant : 0", "n_al -" in code8])

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
