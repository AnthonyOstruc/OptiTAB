# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Synthèse d'espèces chimiques » (physique-chimie Seconde, notion 506).

Masses, densité et rapports frontaux recalculés ; équations des deux synthèses relues atome par atome (nombres
stœchiométriques minimaux par force brute) ; masse molaire de l'acide salicylique retrouvée à partir de la masse d'une
molécule ; réactif limitant des quatre mélanges et de l'épreuve ; chromatogrammes relus tache par tache ; ordre du
montage à reflux comparé aux hauteurs du schéma ; programmes Python exécutés et affichages comparés aux affirmations ;
énoncés sans vert ; données absentes du cours, des exercices et de la fiche.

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
SOURCES = "".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_508.txt", "exercices.txt", "fiche_446.txt"))
MASSE = {"H": 1.008, "C": 12.011, "O": 15.999}


# ---------------------------------------------------------------- équations
def compo(formule):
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
    return pile[0]


def membre(texte):
    return [e.strip() for e in texte.split(" + ")]


def conservee(eq):
    g, d = eq.split(" \\rightarrow ")
    return sum((compo(f) for f in membre(g)), Counter()) == sum((compo(f) for f in membre(d)), Counter())


def plus_petits(formes_g, formes_d, nmax=8):
    formes = formes_g + formes_d
    signes = [1] * len(formes_g) + [-1] * len(formes_d)
    cc = [compo(fo) for fo in formes]
    elements = sorted({el for c in cc for el in c})
    for coefs in sorted(itertools.product(range(1, nmax + 1), repeat=len(formes)), key=sum):
        if all(sum(s * k * c[el] for s, k, c in zip(signes, coefs, cc)) == 0 for el in elements):
            return coefs
    return None


def masse_molaire(formule):
    return sum(MASSE[el] * n for el, n in compo(formule).items())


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

V.titre("Données")
for mot in ("linalol", "lavande", "girofle", "toluène", "butanoate", "ananas", "cinnamique", "camphre", "175", "gaulthérie",
            "salicylate", "7{,}5", "4{,}8", "13{,}8", "2{,}29", "6{,}5", "2{,}1", "4{,}9", "1{,}18", "22{,}0", "25{,}0",
            "0{,}88", "0{,}64", "0{,}60", "7{,}0"):
    V.ok(mot not in SOURCES, f"donnée « {mot} » absente du cours, des exercices et de la fiche")

V.titre("Quiz 1 : origine des espèces et sécurité")
V.cle(Q["a1"], ["synthétique" in c and "identique" in c for c in Q["a1"]["choix"]])
V.ok(ecrit(Q["a1"], "existe", "lavande") and "artificielle" in Q["a1"]["choix"][2], "a1 : le linalol existe dans la lavande, donc pas artificiel")
V.vf(Q["a2"], False)
V.ok("irritante" in FIG["a2_corrige"] and ecrit(Q["a2"], "point d'exclamation"), "a2 : l'huile de girofle est irritante (point d'exclamation)")
fleurs = 1.0 / 0.30 / 0.010
V.saisies(Q["a3"], fleurs, Q["a3"]["tolerance"])
V.ok(abs(POINTS["a3"]["fleurs"] - fleurs) < 1e-9 and dec(1.0 * 0.010 * 0.30, 3) == "0{,}003" and "0,003" in Q["a3"]["refusees"],
     f"a3 : {fleurs:.1f} kg de fleurs ; le produit 1,0 × 0,01 × 0,30 = 0,003 est refusé")
V.ok(ecrit(Q["a3"], "3{,}3 \\times 10^{2}") and "3{,}3 \\times 10^{2}" in FIG["a3_corrige"], "a3 : 3,3 × 10² kg dans la correction et le schéma")
for i, (g, d, sens) in enumerate(zip(Q["a4"]["gauche"], Q["a4"]["droite"], POINTS["a4"])):
    sens = sens.replace("\\\\", " ").replace("’", "'")
    V.ok(g == f"pictogramme {i + 1}" and d.startswith(sens), f"a4 : pictogramme {i + 1} dessiné = « {sens} »")
V.ok(all(m not in FIG["a4_enonce"] for m in ("corrosif", "comburant", "pression", "environnement")), "a4 : énoncé sans les noms des dangers")
T = POINTS["a5"]
nocif = "exclamation" in T or "sante" in T
V.cle(Q["a5"], ["flamme" in T, not nocif, nocif, False, "sante" in T])
V.ok(T == ["flamme", "exclamation", "sante"] and "Toluène" in FIG["a5_enonce"], "a5 : étiquette du toluène : flamme, point d'exclamation, danger pour la santé")

V.titre("Quiz 2 : sécurité et étapes d'une synthèse")
V.cle(Q["b1"], [POINTS["b1"]["tau_chaud"] < POINTS["b1"]["tau_froid"], False, False, False])
V.ok(ecrit(Q["b1"], "réactif limitant", "même quantité"), "b1 : chauffer accélère sans changer la quantité finale")
V.vf(Q["b2"], False)
V.ok("bidon de" in FIG["b2_corrige"] and "jamais" in FIG["b2_corrige"], "b2 : bidon de récupération, jamais l'évier")
rho = 22.0 / 25.0
V.saisies(Q["b3"], rho / 1.00, Q["b3"]["tolerance"])
V.ok(dec(25.0 / 22.0, 2) == "1{,}14" and "1,14" in Q["b3"]["refusees"] and abs(POINTS["b3"]["d"] - rho) < 1e-12 and rho < 1,
     f"b3 : d = {rho:.3f} < 1 (au-dessus de l'eau) ; V / m = 1,14 refusé")
hauteurs = [MF.CIBLES[k][0] for k in ("support", "chauffe", "ballon", "refrigerant")] + [MF.T_HAUT]
V.ok(hauteurs == sorted(hauteurs) and len(set(hauteurs)) == 5, "b4 : les cinq éléments numérotés de bas en haut sur le schéma")
V.ok(all(p.split()[0] in e for p, e in zip(POINTS["b4"], Q["b4"]["etapes"])), "b4 : l'ordre attendu suit le schéma (support → haut ouvert)")
V.cle(Q["b5"], [True, True, False, True, False])
V.ok(all(m in FIG["b5_corrige"] for m in ("filtrat", "cristaux d’acide cinnamique", "eau glacée", "étuve")),
     "b5 : cristaux sur le filtre, filtrat dans la fiole, lavage à l'eau glacée, étuve")

V.titre("Quiz 3 : identification et quantité de produit")
dp, dr = POINTS["c1"]["depots"]
V.cle(Q["c1"], [len(dp) == 1 and dp == dr, len(dp) == 2, dp != dr, False])
V.vf(Q["c2"], False)
V.ok(POINTS["c2"] == 175 and ecrit(Q["c2"], "175$ °C", "en dessous"), "c2 : un camphre impur fond en dessous de 175 °C")
rf3 = POINTS["c3"]["d"] / POINTS["c3"]["D"]
V.saisies(Q["c3"], rf3, Q["c3"]["tolerance"])
V.ok(dec(rf3, 2) == "0{,}64" and dec(7.5 / 4.8, 2) == "1{,}56" and "1,56" in Q["c3"]["refusees"] and 0 < rf3 < 1,
     f"c3 : Rf = 4,8 / 7,5 = {rf3:.2f} ; D / d = 1,56 refusé")
V.ok("$D$" in FIG["c3_enonce"] and "$d$" in FIG["c3_enonce"] and "R_f" not in FIG["c3_enonce"], "c3 : énoncé avec D et d, sans le résultat")
EQ4 = "C_4H_8O_2 + C_2H_6O \\rightarrow C_6H_{12}O_2 + H_2O"
V.ok(conservee(EQ4) and EQ4 in Q["c4"]["enonce"] and plus_petits(["C_4H_8O_2", "C_2H_6O"], ["C_6H_{12}O_2", "H_2O"]) == (1, 1, 1, 1),
     "c4 : équation du butanoate d'éthyle conservée, nombres stœchiométriques égaux à 1")
for (a, e, m), g, d in zip(POINTS["c4"], Q["c4"]["gauche"], Q["c4"]["droite"]):
    V.ok(g == f"${dec(a, 2)}$ mol d'acide et ${dec(e, 2)}$ mol d'éthanol" and d == f"${dec(min(a, e), 2)}$ mol" and m == min(a, e),
         f"c4 : {a} mol d'acide et {e} mol d'éthanol → {min(a, e)} mol d'ester")
code5 = programme(Q["c5"]["enonce"])
out5 = executer(code5)
out70 = executer(code5.replace("D = 7.0", "D = 70"))
V.ok(out5 == ["0.3 False", "0.7 True"] and out5 == POINTS["c5"]["lignes"], f"c5 : affichage exécuté {out5}")
V.ok(out70 == ["0.03 False", "0.07 False"] and ecrit(Q["c5"], "`0.03`", "`0.07`"), f"c5 : avec D = 70 → {out70}")
V.cle(Q["c5"], [len(out5) == 2, out5[0] == "0.3 False", len(out5) == 1, out5[1] == "0.7 True" and "4.9]" in code5,
                float(out70[0].split()[0]) == 100 * float(out5[0].split()[0])])

V.titre("Épreuve : l'huile de gaulthérie")
EQX = "C_7H_6O_3 + CH_4O \\rightarrow C_8H_8O_3 + H_2O"
V.ok(conservee(EQX) and EQX in Q["x7"]["enonce"] and plus_petits(["C_7H_6O_3", "CH_4O"], ["C_8H_8O_3", "H_2O"]) == (1, 1, 1, 1),
     "épreuve : équation de la synthèse conservée, nombres stœchiométriques égaux à 1")
V.ok(all(f in EXO["contexte"] for f in ("C_8H_8O_3", "C_7H_6O_3", "CH_4O", "6{,}5", "1{,}18")) and POINTS["epreuve"]["front"] == 6.5,
     "épreuve : formules, front à 6,5 cm et densité 1,18 dans le contexte")
V.cle(Q["x1"], ["synthétique" in c and "identique" in c for c in Q["x1"]["choix"]])
V.vf(Q["x2"], True)
V.ok("corrosif" in FIG["x2_corrige"] and "gants, lunettes" in FIG["x2_corrige"], "x2 : corrosif → gants et lunettes")
V.cle(Q["x3"], [c.startswith("condenser") for c in Q["x3"]["choix"]])
V.ok("haut ouvert" in FIG["x3_corrige"] and "condensent" in FIG["x3_corrige"], "x3 : vapeurs condensées, haut ouvert")
V.vf(Q["x4"], POINTS["x4"]["ester"] < POINTS["x4"]["aqueuse"])
V.ok(POINTS["x4"] == {"ester": 1.18, "aqueuse": 1.0} and "\\fill[otOrange!22] (-1,0.9)" in FIG["x4_corrige"],
     "x4 : ester (1,18) dessous, dessiné comme la phase organique du bas")
S, N, R, A = POINTS["epreuve"]["depots"]
h_ester, h_acide = R[0], A[0]
rf5 = h_ester / POINTS["epreuve"]["front"]
V.saisies(Q["x5"], rf5, Q["x5"]["tolerance"])
V.ok(h_ester in S and dec(rf5, 2) == "0{,}60" and dec(6.5 / 3.9, 2) == "1{,}67" and "1,67" in Q["x5"]["refusees"] and ecrit(Q["x5"], "3{,}9"),
     f"x5 : Rf = 3,9 / 6,5 = {rf5:.2f} ; D / d = 1,67 refusé")
V.ok(len(R) == 1 and len(A) == 1, "x6 : références R et A pures (une tache chacune)")
V.cle(Q["x6"], [h_ester in S, len(S) == 1, h_acide in S, h_ester not in N, h_ester in N and h_ester in S])
n_ac = 13.8e-3 / 2.29e-25 / 6.02e23
M_ac = 2.29e-25 * 6.02e23 * 1e3
V.ok(abs(M_ac - masse_molaire("C_7H_6O_3")) / masse_molaire("C_7H_6O_3") < 0.005,
     f"x7 : 2,29 × 10⁻²⁵ kg × N_A = {M_ac:.1f} g/mol ≈ M(C7H6O3) = {masse_molaire('C_7H_6O_3'):.1f} g/mol")
V.saisies(Q["x7"], min(n_ac, 0.50), Q["x7"]["tolerance"])
V.ok(n_ac < 0.50 and dec(n_ac, 3) == "0{,}100" and abs(POINTS["x7"]["n"] - n_ac) < 1e-12 and ecrit(Q["x7"], "6{,}03 \\times 10^{22}")
     and f"{13.8 / 2.29e-25 / 6.02e23:.0f}" == "100" and "100" in Q["x7"]["refusees"],
     f"x7 : n = {n_ac:.4f} mol d'acide, limitant ; l'oubli de la conversion (100 mol) est refusé")
code8 = programme(Q["x8"]["enonce"])
out8 = executer(code8)
V.ok(out8 == ["0.1 0.1 0.4", "0.3 0.3 0.2", "0.6 0.5 0.0"] and out8 == POINTS["x8"]["lignes"], f"x8 : affichage exécuté {out8}")
V.ok("reste = round(n_al - x, 2)" in code8 and "n_al = 0.50" in code8, "x8 : la dernière colonne est le méthanol restant")
V.cle(Q["x8"], [plus_petits(["C_7H_6O_3", "CH_4O"], ["C_8H_8O_3", "H_2O"]) == (1, 1, 1, 1),
                out8[2].split()[1] == "0.5" and float(out8[2].split()[0]) > 0.50,
                out8[1] == "0.3 0.3 0.2", "reste = round(n_ac" in code8, len(out8) == 4])

V.titre("Résultats cités par leur contenu")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        res = re.search(r"::: resultat\n(.*?)\n:::", q["explication"], re.S).group(1)
        V.ok(res.startswith("Vraies : ") and res.count(" ; ") == len(q["bonnes"]) - 1, f"{q['id']} : résultat « Vraies : … » ({len(q['bonnes'])} éléments)")

V.fin()
