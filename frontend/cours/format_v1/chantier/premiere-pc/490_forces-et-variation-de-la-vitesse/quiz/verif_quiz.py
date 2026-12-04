# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Forces et variation de la vitesse » (physique-chimie Première, notion 490).

Vitesses recalculées à partir des positions (v_i = M_{i-1}M_{i+1} / 2τ), vecteurs variation de vitesse par
coordonnées, sommes des forces (ΣF = m Δv/Δt), rôle de la masse, durée de la course au décollage ; les trois
programmes Python des énoncés sont EXÉCUTÉS et leurs affichages comparés au texte ; figures à l'échelle (POINTS) ;
données absentes du cours, des exercices et de la fiche ; distracteurs des saisies = erreurs typiques.

    python verif_quiz.py
"""
import contextlib
import io
import re
import sys
from math import cos, radians, sqrt, sin
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif, lire  # noqa: E402

V = Verif(__file__)
Q, FIG, POINTS = V.Q, V.FIG, V.FIGM.POINTS
EXO = V.QUIZ["quiz"][3]
g = 9.8


def f(v):
    return f"{v:.3f}"


def fleche(nom, x0, y0, x1, y1):
    return f"({f(x0)},{f(y0)}) -- ({f(x1)},{f(y1)})" in FIG[nom]


def nombre(t):
    """Premier nombre d'un texte LaTeX ($3{,}0\\ \\mathrm{…}$, $1\\,100$, $1{,}4 \\times 10^{5}$, $-0{,}2$…)."""
    m = re.search(r"(-?)(\d+(?:\\,\d{3})*(?:\{,\}\d+)?)(?: \\times 10\^\{(-?\d+)\})?", t)
    v = float(m.group(2).replace("\\,", "").replace("{,}", "."))
    if m.group(3):
        v *= 10 ** int(m.group(3))
    return -v if m.group(1) == "-" else v


def executer(texte, remplace=None):
    """Exécute le programme Python d'un énoncé (éventuellement modifié) et renvoie ce qu'il affiche."""
    code = re.findall(r"```python\n(.*?)\n```", texte, re.S)
    assert len(code) == 1, "un seul programme par énoncé"
    src = code[0]
    if remplace:
        assert src.count(remplace[0]) == 1
        src = src.replace(*remplace)
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(src, {})
    return sortie.getvalue().strip()


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q["explication"]) and "\n2. **" in q["explication"] for q in V.QUESTIONS),
     "chaque corrigé est rédigé en étapes numérotées")
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque corrigé se termine par un résultat encadré")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_492.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_430.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV")
V.ok(all(f"## {r}. {p}" in cours for r, p in zip(romains, V.QUIZ["parties"])) and "## V." not in cours,
     "parties = titres du cours (I à IV)")
V.ok(EXO["parties"] == V.QUIZ["parties"], "l'épreuve couvre les quatre parties du cours")
for mot in ("trottinette", "sprinter", "kayak", "luge", "rond-point", "téléski", "goutte de pluie", "avion de ligne",
            "40$ ms", "0{,}25$ s", "7{,}0 \\times 10^{4}", "1{,}6 \\times 10^{5}", "74\\ \\mathrm", "1\\,100$ kg",
            "7{,}2", "75$ kg", "120$ kg", "32$ kg", "0{,}50$ kg", "1{,}5$ m de hauteur", "dt = 0.05", "x = x + v * dt"):
    V.ok(mot not in tout, f"« {mot} » absent du cours, des exercices et de la fiche")
V.ok(not re.search(r"(?<!\d)9\{,\}6", tout), "« 9,6 » (coordonnée de v3) absent du cours, des exercices et de la fiche")
V.ok(all(q.get("figure_corrige") for q in V.QUESTIONS), f"un schéma dans chacun des {len(V.QUESTIONS)} corrigés")
for n in ("a5_enonce", "b5_enonce", "ex_enonce"):
    V.ok(not any(s in FIG[n] for s in ("otGreen", "legV")), f"figure d'énoncé « {n} » sans vert")
V.ok("vec" not in FIG["a5_enonce"] and "vec" not in FIG["ex_enonce"], "a5_enonce, ex_enonce : positions seules, aucun vecteur")
V.ok("Delta" not in FIG["b5_enonce"] and FIG["b5_enonce"].count("vecf") == 1, "b5_enonce : un seul vecteur vitesse, pas de Δv")

# ================================================================ quiz 1
V.titre("Quiz 1 : vecteur vitesse et variation de vitesse")
q = Q["a1"]
v2 = 0.24 / (2 * 0.040)
V.cle(q, [abs(nombre(c) - v2) < 1e-9 for c in q["choix"]])
V.ok(abs(nombre(q["choix"][1]) - 0.24 / 0.040) < 1e-9, f"a1 : v2 = {v2:g} m/s ; distracteur 6,0 = division par τ")
A1 = POINTS["a1"]
d = A1["M1M3"] / 2 / A1["ech_pos"]
V.ok(abs(A1["v2"] - v2) < 1e-12 and fleche("a1_corrige", d, 0, d + v2 / A1["ech_v"], 0),
     "a1_corrige : v2 depuis M2, 1,5 cm pour 3,0 m/s")
V.ok(d + A1["L"] < 2 * d - 0.3, "a1_corrige : la flèche s'arrête nettement avant M3")
V.vf(Q["a2"], False)
A2 = POINTS["a2"]
R2, th2 = A2["R"], radians(A2["th"])
yc = -R2 + R2 * cos(th2)
V.ok(fleche("a2_corrige", 0, 0, A2["L"], 0) and fleche("a2_corrige", -R2 * sin(th2), yc, R2 * sin(th2), yc),
     "a2_corrige : v_i horizontal en M_i (sommet de l'arc), parallèle à la corde [M_{i-1}M_{i+1}]")
q = Q["a3"]
v1, v3 = (12.0, 0.0), (9.6, 7.2)
dv = (v3[0] - v1[0], v3[1] - v1[1])
ndv = sqrt(dv[0] ** 2 + dv[1] ** 2)
V.saisies(q, ndv, 0.05)
V.ok(abs(sqrt(v3[0] ** 2 + v3[1] ** 2) - 12) < 1e-9 and abs(dv[0] + 2.4) < 1e-9 and abs(dv[1] - 7.2) < 1e-9,
     f"a3 : |v3| = 12 m/s, Δv = (−2,4 ; 7,2), Δv = {ndv:.3f} m/s")
A3 = POINTS["a3"]
V.ok(fleche("a3_corrige", v1[0] / 4, 0, v3[0] / 4, v3[1] / 4) and A3["ech"] == 4.0, "a3_corrige : Δv de l'extrémité de v1 à celle de v3 (1 cm pour 4 m/s)")
q = Q["a4"]
cles = [("freine", "opposé"), ("accélère", "dans le sens"), ("virage", "intérieur"), ("glisse", "\\vec 0")]
V.ok(all(a in gch and b in dr for (a, b), gch, dr in zip(cles, q["gauche"], q["droite"])), "a4 : associations conformes au cours")
q = Q["a5"]
A5 = POINTS["a5"]
x = A5["x"]
v2b = (x[3] - x[1]) / 100 / (2 * 0.25)
v4b = (x[5] - x[3]) / 100 / (2 * 0.25)
ratio = abs(v4b - v2b) / (2 * 0.25)
V.ok(x == [0, 15, 28, 39, 48, 55] and abs(v2b - 0.48) < 1e-9 and abs(v4b - 0.32) < 1e-9 and abs(ratio - 0.32) < 1e-9,
     f"a5 : positions {x} cm ; v2 = {v2b:g}, v4 = {v4b:g} m/s ; Δv/Δt = {ratio:g} m/s²")
V.cle(q, [A5["d"] == sorted(A5["d"], reverse=True), abs(v2b - 0.48) < 1e-9, abs(v4b - 0.64) < 1e-9, v4b > v2b, abs(ratio - 0.32) < 1e-9])
V.ok(abs((x[5] - x[3]) / 100 / 0.25 - 0.64) < 1e-9, "a5 : distracteur 0,64 = division par τ")
e = A5["ech_pos"]
V.ok(all(f"({f(xi / e)},0.000) circle" in FIG["a5_enonce"] for xi in x), "a5_enonce : six positions à l'échelle 1 cm pour 10 cm")
V.ok(fleche("a5_corrige", x[2] / e, 0, x[2] / e + v2b / A5["ech_v"], 0) and fleche("a5_corrige", x[4] / e, 0, x[4] / e + v4b / A5["ech_v"], 0),
     "a5_corrige : v2 et v4 depuis M2 et M4, à l'échelle")
V.ok(x[2] / e + v2b / A5["ech_v"] < x[3] / e - 0.1 and x[4] / e + v4b / A5["ech_v"] < x[5] / e - 0.1,
     "a5_corrige : les flèches s'arrêtent avant le point suivant")
c = A5["ech_c"]
V.ok(fleche("a5_corrige", 1.0 + v2b / c, -2.95, 1.0 + v4b / c, -2.95), "a5_corrige : Δv3 de l'extrémité de v2 à celle de v4, vers l'arrière")

# ================================================================ quiz 2
V.titre("Quiz 2 : forces et variation de vitesse")
V.cle(Q["b1"], ["compensent" in c for c in Q["b1"]["choix"]])
B1 = POINTS["b1"]
V.ok(fleche("b1_corrige", 0, 0, 0, -B1["L"]) and fleche("b1_corrige", 0, 0, 0, B1["L"]), "b1_corrige : poids et force de l'air de même longueur, depuis le centre")
V.vf(Q["b2"], False)
V.ok(fleche("b2_corrige", 1.9, 1.0, 1.9, -1.0), "b2_corrige : Δv = v_après − v_avant, vers le bas, deux fois la longueur")
q = Q["b3"]
F = 75 * 6.0 / 1.5
V.saisies(q, F, 2)
V.ok(F == 300 and 75 * 6.0 == 450 and 6.0 / 1.5 == 4.0 and 75 * 6.0 * 1.5 == 675, "b3 : ΣF = 300 N ; distracteurs 4,0 ; 450 ; 675")
q = Q["b4"]
V.ok(len(q["etapes"]) == 4 and q["etapes"][0].startswith("Définir le système") and "frottements" in q["etapes"][1]
     and "Delta" in q["etapes"][3], "b4 : système, inventaire, somme, comparaison avec Δv")
q = Q["b5"]
B5 = POINTS["b5"]
dvb = 2 * 10 * sin(10 / 20 * 0.50 / 2)
Fb = 1100 * 2.5 / 0.50
V.ok(abs(dvb - 2.5) < 0.01 and abs(B5["dv"] - dvb) < 1e-12, f"b5 : Δv = 2 v sin(θ/2) = {dvb:.3f} m/s (θ = v Δt / R = 0,25 rad)")
V.cle(q, [False, True, abs(Fb - 5.5e3) < 1, False, True])
(t1, t3) = B5["t"]
V.ok(abs(t1[0] - t3[0]) < 1e-9 and abs((t1[1] - t3[1]) * B5["ech_c"] - dvb) < 1e-9 and fleche("b5_corrige", *t1, *t3),
     "b5_corrige : Δv de l'extrémité de v à celle de v', vertical, à l'échelle")

# ================================================================ quiz 3
V.titre("Quiz 3 : masse, inertie et simulation")
q = Q["c1"]
dv8, dv32 = 40 * 0.40 / 8.0, 40 * 0.40 / 32
V.ok(abs(dv8 - 2.0) < 1e-9, "c1 : luge vide, 40 × 0,40 / 8,0 = 2,0 m/s (donnée cohérente)")
V.cle(q, [abs(nombre(c) - dv32) < 1e-9 for c in q["choix"]])
C1 = POINTS["c1"]
V.ok(fleche("c1_corrige", 0.1, 0, 0.1 + dv8, 0) and fleche("c1_corrige", 0.1, -0.6, 0.1 + dv32, -0.6), "c1_corrige : Δv à l'échelle (2,0 et 0,50)")
V.vf(Q["c2"], False)
C2 = POINTS["c2"]
texact = sqrt(2 * 30 / g)
err = {dt: max(abs(z - (30 - g / 2 * t ** 2)) for t, z in C2["sim"][dt] if z >= 0) for dt in (0.5, 0.1)}
V.ok(C2["h"] == 30 and err[0.1] < err[0.5] / 3,
     f"c2 : chute de 30 m (arrivée {texact:.2f} s) ; écart maximal à la courbe exacte {err[0.5]:.2f} m (pas 0,5), {err[0.1]:.2f} m (pas 0,1)")
q = Q["c3"]
vf_ = 2.0 + 60 / 120 * 3.0
V.saisies(q, vf_, 0.02)
V.ok(abs(vf_ - 3.5) < 1e-9 and 2.0 + 60 * 3.0 == 182, "c3 : v = 3,5 m/s ; distracteur 182 = masse oubliée")
q = Q["c4"]
aff = executer(q["enonce"])
tvol = (8 + sqrt(64 + 2 * g * 1.5)) / g
V.ok(aff == "1.8" and "1{,}8" in q["explication"] and abs(tvol - 1.8) < 0.01, f"c4 : le programme affiche {aff} ; durée exacte {tvol:.3f} s")
cles = [("v, z, t", "départ"), ("v = v - g", "poids"), ("z = z + v", "hauteur"), ("while", "Répéter")]
V.ok(all(a in gch and b in dr for (a, b), gch, dr in zip(cles, q["gauche"], q["droite"])), "c4 : chaque ligne associée à son rôle")
q = Q["c5"]
aff = executer(q["enonce"])
aff2 = executer(q["enonce"], ("0.50, 2.0, 0.1", "0.50, 2.0, 0.01"))
V.ok(aff == "0.8 -0.2" and "`0.8 -0.2`" in q["enonce"], f"c5 : le programme affiche « {aff} »")
V.ok(aff2.split()[0] == "0.75" and "$0{,}75$ s" in q["explication"], f"c5 : avec dt = 0.01 il affiche « {aff2} »")
V.cle(q, [abs(2.0 / 0.50 * 0.1 - 0.40) < 1e-12, abs(3.0 / (2.0 / 0.50) - 0.75) < 1e-12, False, True, False])
C5 = POINTS["c5"]
V.ok(abs(C5["arret"] - 0.75) < 1e-12 and len(C5["sim"]) == 9 and abs(C5["sim"][-1][1] + 0.2) < 1e-9, "c5_corrige : 8 pas de simulation, dernier à −0,2")

# ================================================================ épreuve
V.titre("Épreuve de synthèse : un avion au décollage")
EX = POINTS["ex"]
xs = [20 * t + t ** 2 for t in range(0, 13, 2)]
V.ok(EX["x"] == xs == [0, 44, 96, 156, 224, 300, 384], f"positions x = 20 t + t² : {xs}")
V.ok(all(f"$x_{i} = {xi}" in EXO["contexte"] for i, xi in enumerate(xs) if i) and "$x_0 = 0$" in EXO["contexte"],
     "contexte : les sept positions sont celles du modèle")
vs = {i: (xs[i + 1] - xs[i - 1]) / 4.0 for i in range(1, 6)}
V.ok(vs == {1: 24, 2: 28, 3: 32, 4: 36, 5: 40} and EX["v"] == vs, f"vitesses v1 à v5 : {list(vs.values())} m/s")
V.cle(Q["x1"], [abs(nombre(c) - vs[2]) < 1e-9 for c in Q["x1"]["choix"]])
V.ok(abs(nombre(Q["x1"]["choix"][0]) - 112 / 2.0) < 1e-9, "x1 : distracteur 56 = division par τ")
V.vf(Q["x2"], True)
V.saisies(Q["x3"], vs[4], 0.1)
V.ok((xs[5] - xs[3]) / 2.0 == 72, "x3 : distracteur 72 = division par τ")
dv3 = vs[4] - vs[2]
V.cle(Q["x4"], [bool(re.search(r"\d", c)) and abs(nombre(c) - dv3) < 1e-9 and "avant" in c for c in Q["x4"]["choix"]])
V.ok(abs(nombre(Q["x4"]["choix"][2]) - (vs[4] + vs[2])) < 1e-9, "x4 : distracteur 64 = somme des vitesses")
SF = 7.0e4 * dv3 / 4.0
V.saisies(Q["x5"], SF / 1e5, 0.02)
V.ok(abs(SF - 1.4e5) < 1e-6 and abs(7.0e4 * dv3 / 2.0 - 2.8e5) < 1e-6, f"x5 : ΣF = {SF:g} N ; avec Δt = τ : 2,8e5 N")
fr = 1.6e5 - SF
V.cle(Q["x6"], [True, abs(1.6e5 - SF) < 1, abs(fr - 2.0e4) < 1e-6, abs((SF * 4.0 / 1.4e5) / (SF * 4.0 / 7.0e4) - 0.5) < 1e-12, False])
V.ok(abs(7.0e4 * g - 6.86e5) < 1 and "6{,}9 \\times 10^{5}" in Q["x6"]["explication"], "x6 : m g = 6,9e5 N")
t74 = (74 - 20) / (SF / 7.0e4)
V.saisies(Q["x7"], t74, 0.1)
V.ok(t74 == 27 and 74 / 2.0 == 37 and (74 - vs[2]) / 2.0 == 23, "x7 : 27 s ; distracteurs 37 (départ arrêté), 54 (Δv), 23 (depuis M2)")
q = Q["x8"]
aff = executer(q["enonce"])
exact = 20 * 27 + 27 ** 2
V.ok(aff == "27.0 1296.0" and f"`{aff}`" in q["enonce"] and exact == 1269 and "1\\,269" in q["enonce"],
     f"x8 : le programme affiche « {aff} » ; distance exacte {exact} m")
V.ok(abs(1.6e5 - 2.0e4) / 70000 == 2.0, "x8 : (Fp − f) / m = 2,0 m/s² dans le programme, comme au calcul")
V.cle(q, ["pas" in c and "fin de l'intervalle" in c for c in q["choix"]])
aff10 = executer(q["enonce"], ("m, dt = 70000, 1.0", "m, dt = 70000, 0.1"))
V.ok(abs(float(aff10.split()[1]) - exact) < 4, f"x8 : avec dt = 0.1 la distance simulée vaut {aff10.split()[1]} m, proche de {exact}")
X8 = POINTS["x8"]
V.ok(X8["sim"] == 1296 and X8["exact"] == 1269 and FIG["x8_corrige"].count(") rectangle (") == 27, "x8_corrige : 27 rectangles, aire 1 296 m")
X6 = POINTS["x6"]
V.ok(abs(X6["f"] - fr) < 1e-6 and fleche("x6_corrige", 0.9, 0, 0.9 + 1.6e5 / X6["ech"], 0) and fleche("x6_corrige", 0.9, 0, 0.9 - fr / X6["ech"], 0)
     and fleche("x6_corrige", 0.9, -0.8, 0.9 + SF / X6["ech"], -0.8), "x6_corrige : poussée, frottements et somme depuis G, à l'échelle")
X1 = POINTS["x1"]
V.ok(fleche("x1_corrige", xs[2] / X1["e"], 0, xs[2] / X1["e"] + vs[2] / X1["ev"], 0) and xs[2] / X1["e"] + vs[2] / X1["ev"] < xs[3] / X1["e"] - 0.3,
     "x1_corrige : v2 depuis M2, à l'échelle, s'arrête avant M3")
V.ok(all(fleche("x2_corrige", 0, -0.45 * k, vs[i] / 10, -0.45 * k) for k, i in enumerate(range(1, 6))), "x2_corrige : v1 à v5 à l'échelle")
V.ok(fleche("x4_corrige", 1.0 + vs[2] / 10, -1.0, 1.0 + vs[4] / 10, -1.0), "x4_corrige : Δv3 de l'extrémité de v2 à celle de v4")
V.ok(all(f"$M_{i}$" in FIG["ex_enonce"] for i in range(7)) and all(f"({f(xi / EX['ech'])},0.000) circle" in FIG["ex_enonce"] for xi in xs),
     "ex_enonce : sept positions à l'échelle 1 cm pour 75 m")

# ================================================================ figures
V.titre("Figures")
for q in V.QUESTIONS:
    n = q["figure_corrige"]
    V.ok(n in FIG and "otGreenDark" in FIG[n], f"{n} : présente et en vert")
V.fin()
