# -*- coding: utf-8 -*-
"""Vérifications du quiz « Notion de liste » (notion 164).

Chaque programme Python des énoncés est EXÉCUTÉ (bloc ```python``` extrait du texte) et sa sortie comparée à la
réponse attendue ; chaque écriture des questions « associer » est ÉVALUÉE ; les variantes fautives des distracteurs
sont exécutées aussi (remove lu comme un indice, filtre après le calcul, range(5), H[0], H = H.append…).
Figures (POINTS) = exécutions ; énoncés sans vert ; lignes de code ≤ 38 caractères (téléphone) ; données absentes
du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import io
import math
import random
import re
import sys
from contextlib import redirect_stdout
from fractions import Fraction as Fr
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif, VERTS  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
POINTS = FM.POINTS


def codes(texte):
    return re.findall(r"```python\n(.*?)\n```", texte, re.S)


def code(texte):
    m = codes(texte)
    assert len(m) == 1, "un seul programme attendu"
    return m[0]


def executer(c, ns=None, graine=None):
    if graine is not None:
        random.seed(graine)
    ns = dict(ns or {})
    out = io.StringIO()
    with redirect_stdout(out):
        exec(c, ns)
    return out.getvalue().strip(), ns


def evaluer(expr, ns):
    try:
        return eval(expr, dict(ns))
    except IndexError:
        return "IndexError"


def nombre(t):
    """« $4{,}75$ », « environ $3{,}31$ » → 4.75 ; 3.31."""
    m = re.search(r"-?\d+(?:\{,\}\d+)?", t)
    return float(m.group().replace("{,}", "."))


def sans_bq(t):
    return t.strip().strip("`")


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque question a un résultat")
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_152.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_62.txt").read_text(encoding="utf-8")
romains = ("I", "II", "III", "IV", "V", "VI", "VII")
V.ok(len(V.QUIZ["parties"]) == 7 and all(f"## {n}. {p}" in cours for n, p in zip(romains, V.QUIZ["parties"])),
     "parties = titres I à VII du cours (tous)")
for mot in ("8, 3, 8, 5", "21, 34, 18", "6, 2, 9, 4, 7", "6, 3, 9, 3, 1", "4, 7, 10, 13", "range(1, 5)", "/ 2 + 10",
            "7, 12, 5, 20", "imin", "5, 9, 2, 9, 4", "3*x + 2", "randint(1, 5)", "**3", "* k + 1", "rebond", "balle",
            "0.8", "roue"):
    V.ok(mot not in cours and mot not in exos and mot not in fiche, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
longues = [(q["id"], l) for q in V.QUESTIONS for champ in ("enonce", "explication") for c in codes(q.get(champ, ""))
           for l in c.split("\n") if len(l) > 38]
V.ok(not longues, f"lignes de code ≤ 38 caractères (téléphone) {longues}")
V.ok(all(not any(m in FIG[q["figure"]] for m in VERTS) for q in V.QUESTIONS if q.get("figure")), "figures d'énoncé sans vert")
V.ok(not any(m in FIG["ex_enonce"] for m in VERTS), "épreuve : figure du contexte sans vert")
textes_ex = " ".join(re.findall(r"\\node\[[^\]]*\][^{]*\{(.*?)\};", FIG["ex_enonce"]))
V.ok("h_0" in textes_ex and all(t not in textes_ex for t in ("160", "128", "102", "1\\,275", "h_3")),
     f"épreuve : étiquettes de la figure du contexte ({textes_ex}) : ni h₁, ni h₂, ni h₃ chiffrés, ni la distance")
V.ok(all(str(e) not in FIG["c3_enonce"] for e in FM.E_C3), "c3 : la roue de l'énoncé ne donne pas les effectifs")

# ================================================================ quiz 1
V.titre("Quiz 1 : éléments et indices")
q = Q["a1"]
L = [8, 3, 8, 5]
V.vf(q, len(L) == 3)
V.ok(len(L) == 4 == POINTS["a1"] and len(set(L)) == 3, "a1 : len = 4 (3 valeurs distinctes seulement), figure conforme")

q = Q["a2"]
_, ns = executer(code(q["enonce"]))
S = ns["S"]
V.saisies(q, S[2] + S[-2])
V.ok(POINTS["a2"] == (S[2], S[-2], 58), "a2 : figure = S[2], S[-2] et 58")
V.ok(S[1] + S[-2] == 74 and S[2] + S[-1] == 43, "a2 : distracteurs 74 (indices comptés depuis 1) et 43 (S[-1] au lieu de S[-2])")
V.ok("74" in q["explication"], "a2 : l'erreur fréquente cite 74")

q = Q["a3"]
nsV = {"V": [int(t) for t in re.search(r"\[([\d, ]+)\]", q["enonce"]).group(1).split(", ")]}
V.ok(nsV["V"] == FM.V_A3, "a3 : liste de l'énoncé = liste de la figure")
obtenus = [evaluer(sans_bq(g), nsV) for g in q["gauche"]]
attendus = ["IndexError" if "IndexError" in d else nombre(d) for d in q["droite"]]
V.ok(obtenus == attendus, f"a3 : écritures évaluées {obtenus} = colonne de droite, alignées")
V.ok(POINTS["a3"] == tuple(obtenus[:3]), "a3 : figure conforme")

q = Q["a4"]
c = code(q["enonce"])
out, _ = executer(c)
V.cle(q, [sans_bq(ch) == out for ch in q["choix"]])
V.ok(out == "[9, 3, 1]" and POINTS["a4"] == [9, 3, 1], "a4 : exécution [9, 3, 1], figure conforme")
var_b, _ = executer(c.replace("L.remove(3)", "del L[3]"))
var_c, _ = executer(c.replace("L.remove(3)", "while 3 in L:\n    L.remove(3)"))
var_d, _ = executer(c.replace("x = L.pop(1)", "x = L[1]"))
V.ok([var_b, var_c, var_d] == [sans_bq(ch) for ch in q["choix"][1:]],
     "a4 : distracteurs exécutés (remove lu comme un indice ; tous les 3 supprimés ; pop qui ne supprime pas)")

q = Q["a5"]
_, ns = executer(code(q["enonce"]))
w = ns["w"]
V.ok(w == [3 * n + 1 for n in range(1, 9)] == FM.W_A5, "a5 : w contient w₁ … w₈ avec w_n = 3n + 1")
terme = lambda n: 3 * n + 1  # noqa: E731
V.cle(q, [w[0] == terme(1), w[5] == 19 == terme(6), all(w[n] == terme(n) for n in range(1, 8)),
          w[-1] == terme(8), evaluer("w[8]", ns) == terme(8)])
V.ok(POINTS["a5"] == (4, 19, 25, 8), "a5 : figure conforme")

# ================================================================ quiz 2
V.titre("Quiz 2 : générer et parcourir")
q = Q["b1"]
res = eval(sans_bq(re.search(r"`(\[3 \* k.*?\])`", q["enonce"]).group(1)))
V.vf(q, res == [3, 6, 9, 12])
V.ok(res == POINTS["b1"] and [3 * k for k in range(1, 6)] == [3, 6, 9, 12, 15] and [3 * k for k in range(4)] == [0, 3, 6, 9],
     "b1 : figure conforme ; listes de l'erreur fréquente exactes")

q = Q["b2"]
c = code(q["enonce"])
out, ns = executer(c)
V.ok(out == "25.0" and ns["v"] == POINTS["b2"] == [100, 60.0, 40.0, 30.0, 25.0], "b2 : affichage 25.0 ; liste 100, 60, 40, 30, 25 (figure)")
V.saisies(q, 25)
o5, _ = executer(c.replace("range(4)", "range(5)"))
V.ok(ns["v"][3] == 30 and ns["v"][2] == 40 and o5 == "22.5", "b2 : distracteurs 30 (un tour de moins), 40, 22,5 (un tour de trop)")

q = Q["b3"]
N = FM.N_B3
V.ok("N = [" + ", ".join(map(str, N)) + "]" in q["enonce"], "b3 : liste de l'énoncé = figure")
expr = code(q["enonce"])
res = eval(expr, {"N": N})
V.cle(q, [eval(sans_bq(ch)) == res for ch in q["choix"]])
V.ok(res == POINTS["b3"] == [7, 15, 4, 11], "b3 : [7, 15, 4, 11], figure conforme")
V.ok([eval(sans_bq(ch)) for ch in q["choix"][1:]] == [[x for x in N if x > 8], [x - 5 for x in N], [y for y in (x - 5 for x in N) if y > 8]],
     "b3 : distracteurs = oubli du calcul, oubli du filtre, filtre appliqué après le calcul")

q = Q["b4"]
retraits = [0, 0, 4, 8, 0]
prog = "\n".join(" " * r + sans_bq(e) for r, e in zip(retraits, q["etapes"]))
V.ok(prog == codes(q["explication"])[0], "b4 : le programme de la correction = les étapes dans l'ordre")
out, _ = executer(prog, {"L": FM.L_B4})
V.ok(out == "3 2" and POINTS["b4"] == ([0, 1, 1, 3, 3], 3, 2), "b4 : exécution sur [7, 4, 9, 2, 5] → « 3 2 » ; suivi 0, 1, 1, 3, 3 (figure)")
random.seed(164)
bon = True
for _ in range(300):
    Lr = [random.randint(-9, 9) for _ in range(random.randint(1, 8))]
    o, _ = executer(prog, {"L": Lr})
    bon &= o == f"{Lr.index(min(Lr))} {min(Lr)}"
V.ok(bon, "b4 : sur 300 listes au hasard, le programme donne l'indice (premier) et la valeur du minimum")

q = Q["b5"]
L = FM.L_B5
V.ok("L = [5, 9, 2, 9, 4]" in q["enonce"], "b5 : liste de l'énoncé = figure")
imax = 0
for i in range(len(L)):
    if L[i] > L[imax]:
        imax = i
c9 = 0
for x in L:
    if x == 9:
        c9 = c9 + 1
V.cle(q, [[x for x in L] == [5, 9, 2, 9, 4], list(range(len(L))) == list(range(6)), imax == 1,
          sum(L) / len(L) == 5.8, c9 != 2])
V.ok(POINTS["b5"] == (1, 29, 5.8) and c9 == 2, "b5 : figure conforme ; compter les 9 avec for x in L donne bien 2")

# ================================================================ quiz 3
V.titre("Quiz 3 : mathématiques, erreurs, lecture d'un programme")
q = Q["c1"]
_, ns = executer(code(q["enonce"]))
V.vf(q, ns["L"] == [1, 2, 3])
V.ok(ns["L"] is None and POINTS["c1"] is None, "c1 : L vaut None après L = L.append(3)")

q = Q["c2"]
_, ns = executer(code(q["enonce"]))
X, Y = ns["X"], ns["Y"]
V.ok(X == FM.X_C2 == [-1, -0.5, 0, 0.5, 1, 1.5, 2] and Y == FM.Y_C2, "c2 : X et Y exécutés = figure")
V.saisies(q, Fr(Y[3]).limit_denominator())
xx = sp.Symbol("x")
g = -xx**2 + 3 * xx + 2
V.ok(g.subs(xx, sp.Rational(1, 2)) == sp.Rational(13, 4) and g.subs(xx, 3) == 2 and Y[4] == 4 and Y[5] == 4.25 and X[3] == 0.5,
     "c2 : g(0,5) = 13/4 ; distracteurs g(3) = 2, Y[4] = 4, Y[5] = 4,25, X[3] = 0,5")
V.ok(POINTS["c2"] == (0.5, 3.25, 2), "c2 : figure conforme")

q = Q["c3"]
c = code(q["enonce"])
_, ns = executer(c, graine=7)
V.ok(len(ns["R"]) == 300 and len(ns["E"]) == 5 and sum(ns["E"]) == 300, "c3 : programme exécuté : 300 lancers, 5 effectifs")
E = FM.E_C3
V.ok(f"E = {E}" in q["enonce"] and sum(E) == 300, "c3 : effectifs de l'énoncé (somme 300) = figure")
f3, f2 = E[2] / 300, E[1] / 300
V.ok(round(f3, 3) == 0.203 and f2 == 0.21 and E[2] == 61, "c3 : 61/300 ≈ 0,203 ; distracteur secteur 2 : 63/300 = 0,21")
V.cle(q, [True, False, False, False])
V.ok(POINTS["c3"] == (61, 300, f3), "c3 : figure conforme")

q = Q["c4"]
_, ns = executer(code(q["enonce"]))
P = ns["P"]
V.ok(all(abs(p - nombre(d)) < 0.005 for p, d in zip(P, q["droite"])), f"c4 : taux exécutés {P} = colonne de droite, alignés")
V.ok([float(sans_bq(gg).split("= ")[1]) for gg in q["gauche"]] == ns["H"], "c4 : valeurs de h de la colonne de gauche = liste H")
hh = sp.Symbol("h")
V.ok(sp.simplify(((1 + hh)**3 - 1) / hh - (3 + 3 * hh + hh**2)) == 0 and sp.diff(xx**3, xx).subs(xx, 1) == 3,
     "c4 : taux = 3 + 3h + h² ; f'(1) = 3")
V.ok(all(abs(a - b) < 1e-12 for a, b in zip(POINTS["c4"], P)), "c4 : figure conforme (pentes 7 et 4,75)")

q = Q["c5"]
_, ns = executer(code(q["enonce"]))
L = ns["L"]
V.ok(L == [1, 2, 5, 16, 65] == POINTS["c5"], "c5 : L = [1, 2, 5, 16, 65] (figure)")
V.cle(q, [len(range(1, 5)) == 4, len(L) == 4, L[3] == 16, list(range(1, 5))[0] == 0, L[-1] == 65])

# ================================================================ épreuve
V.titre("Épreuve : les rebonds d'une balle")
exacte = [200 * Fr(4, 5)**n for n in range(6)]
q = Q["x1"]
c = code(q["enonce"])
V.ok("    ..." in c, "x1 : programme à trous")
H = None
verites = []
for ch in q["choix"]:
    try:
        _, ns = executer(c.replace("    ...", "    " + sans_bq(ch)))
        Hc = ns["H"]
        juste = Hc is not None and len(Hc) == 6 and all(abs(a - float(b)) < 1e-9 for a, b in zip(Hc, exacte))
    except Exception:
        juste = False
    verites.append(juste)
V.cle(q, verites)
_, ns = executer(c.replace("    ...", "    " + sans_bq(q["choix"][0])))
H = ns["H"]
V.ok(H == FM.H6 and POINTS["x1"] == H[:5], "x1 : liste exécutée = figures")

q = Q["x2"]
V.vf(q, len(H) - 1 == 6)
V.ok(len(H) == 6 and evaluer("H[6]", {"H": H}) == "IndexError" and POINTS["x2"] == (6, True), "x2 : 6 éléments, H[6] → IndexError")

q = Q["x3"]
V.ok(H[3] == 102.4 and exacte[3] == Fr(512, 5), "x3 : H[3] exécuté = 102.4 = 200 × 0,8³")
V.saisies(q, Fr(512, 5))
V.ok(H[2] == 128 and abs(H[4] - 81.92) < 1e-9 and H[1] == 160, "x3 : distracteurs 128 (H[2]), 81,92 (H[4]), 160 (H[1])")
V.ok(all(abs(a - float(b)) < 1e-9 for a, b in zip(POINTS["x3"], exacte)), "x3 : tableau de suivi de la figure conforme")

q = Q["x4"]
V.cle(q, [len(eval(sans_bq(ch))) == 6 and all(abs(a - b) < 1e-9 for a, b in zip(eval(sans_bq(ch)), H)) for ch in q["choix"]])

q = Q["x5"]
c = code(q["enonce"])
out, ns = executer(c, {"H": H})
d_ex = exacte[0] + 2 * sum(exacte[1:])
V.ok(out == "1275.7" and d_ex == Fr(159464, 125) and abs(float(d_ex) - 1275.712) < 1e-9, "x5 : affichage 1275.7 ; distance exacte 1 275,712")
V.saisies(q, d_ex, tol=0.05)
V.ok(abs(float(exacte[0] + sum(exacte[1:])) - 737.856) < 1e-9 and abs(float(2 * sum(exacte)) - 1475.712) < 1e-9
     and abs(float(2 * sum(exacte[1:])) - 1075.712) < 1e-9, "x5 : distracteurs 737,9 (sans ×2), 1 475,7 (h₀ doublé), 1 075,7 (sans h₀)")
seg = FM.trajectoire(FM.H6)
V.ok(POINTS["x5"][0] == 6 and abs(POINTS["x5"][1] - float(d_ex)) < 1e-9 and [s[2] for s in seg] == FM.H6
     and all(abs(s[1] - s[0] - 2 * math.sqrt(2 * s[2] / FM.G_CM)) < 1e-12 for s in seg[1:]),
     "x5 : figure : 6 contacts ; sommets = h₀ … h₅ ; durée d'un arc = 2√(2h/g) (chute libre)")

q = Q["x6"]
obtenus = [evaluer(sans_bq(gg), {"H": H}) for gg in q["gauche"]]
V.ok(all(abs(o - nombre(dd)) < 0.005 for o, dd in zip(obtenus, q["droite"])), f"x6 : écritures évaluées {obtenus} = colonne de droite, alignées")
V.ok(abs(sum(H) - 737.856) < 1e-9 and H[1] == 160, "x6 : somme 737,856 ; distracteur de l'erreur fréquente H[1] = 160")

q = Q["x7"]
c1 = code(Q["x1"]["enonce"]).replace("    ...", "    " + sans_bq(Q["x1"]["choix"][0])).replace("range(5)", "range(10)")
_, ns = executer(c1)
H11 = ns["H"]
out, _ = executer(code(q["enonce"]), {"H": H11})
V.ok(len(H11) == 11 and H11 == FM.H11 and out == "7", "x7 : liste prolongée (11 éléments) ; affichage 7")
V.cle(q, [nombre(ch) == int(out) for ch in q["choix"]])
V.ok(len([h for h in H11[1:] if h > 50]) == 6 and len([h for h in H11 if h > 40]) == 8 and len(H11) == 11
     and abs(H11[7] - 41.943) < 1e-3 and abs(H11[10] - 21.47) < 0.01, "x7 : distracteurs 6 (rebonds seuls), 8, 11 ; h₇ ≈ 41,9 ; h₁₀ ≈ 21,5")
V.ok(POINTS["x7"] == (11, 7), "x7 : figure conforme")

q = Q["x8"]
c = code(q["enonce"])
_, ns = executer(c, {"H": H})
Qs = ns["Q"]
try:
    executer(c.replace("range(n - 1)", "range(n)"), {"H": H})
    erreur = False
except IndexError:
    erreur = True
ecarts = [H[i + 1] - H[i] for i in range(5)]
V.cle(q, [all(abs(x - 0.8) < 1e-12 for x in Qs), len(Qs) == len(H), erreur,
          max(ecarts) - min(ecarts) < 1e-9, all(H11[i + 1] < H11[i] for i in range(10)) and H11[-1] < 25])
V.ok(len(Qs) == 5 and 0.8000000000000002 in Qs and Qs == POINTS["x8"], "x8 : 5 quotients, dont 0.8000000000000002 (cité), figure conforme")
V.ok([round(e, 6) for e in ecarts[:3]] == [-40, -32, -25.6], "x8 : écarts −40, −32, −25,6 (cités)")
V.ok("81.92000000000002" in Q["x6"]["explication"] and repr(H[4]) == "81.92000000000002", "x6 : affichage Python cité exact")

V.fin()
