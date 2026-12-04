# -*- coding: utf-8 -*-
"""Vérifications du quiz « Deuxième loi de Newton » (notion 445).

Centre de masse refait (symétrie, masses), deuxième loi refaite pour chaque situation (luge, wagonnets, pente, grue,
marteau, voiture garée, tramway), distracteurs reproduits (erreurs de signe, de projection, d'unité), flèches des
figures relues dans le code TikZ (sens et longueurs proportionnelles aux forces), programme Python exécuté.

    python verif_quiz.py
"""
import contextlib
import io
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
POINTS = FM.POINTS
G = 9.81
NB = r"(-?\d+(?:\.\d+)?)"


def executer(enonce):
    code = re.search(r"```python\n(.*?)```", enonce, re.S).group(1)
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, {})
    return sortie.getvalue().strip()


def proche(a, b, tol=1e-9):
    return abs(a - b) <= tol


def val(choix):
    """« $1{,}24 \\times 10^{3}\\ \\mathrm{N}$, vers… » -> 1240.0"""
    m = re.search(r"\$(\d+(?:\{,\}\d+)?)(?: \\times 10\^\{(-?\d+)\})?\\ \\mathrm\{N\}", choix)
    x = float(m.group(1).replace("{,}", "."))
    return x * 10 ** int(m.group(2)) if m.group(2) else x


def deux_chiffres(x):
    """Arrondi à 2 chiffres significatifs."""
    if x == 0:
        return 0.0
    e = math.floor(math.log10(abs(x)))
    return round(x / 10 ** e, 1) * 10 ** e


def fleches(code, style):
    """Segments « \\draw[style] (x0,y0) -- (x1,y1) » d'une figure."""
    motif = r"\\draw\[" + re.escape(style) + r"\] \(" + NB + "," + NB + r"\) -- \(" + NB + "," + NB + r"\)"
    return [tuple(map(float, m)) for m in re.findall(motif, code)]


V.titre("Structure")
V.structure()
for nom, code in FIG.items():
    if nom.endswith("_corrige"):
        V.ok("otGreenDark" in code, f"{nom} : vert « réponse » écrit en clair")
ex = V.QUIZ["quiz"][3]
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque question a un résultat")
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS if q["type"] != "vf"),
     "chaque question (hors vrai/faux) signale une erreur fréquente")

# ====================================================================== quiz 1
V.titre("a1 : culbuto")
pts = POINTS["a1"]
sur_axe = {n: p for n, p in pts.items() if p[0] == 0}
plus_bas = min(sur_axe, key=lambda n: sur_axe[n][1])
V.ok(plus_bas == "3" and pts["4"][0] != 0, "a1 : G sur l'axe de symétrie et le plus bas (base lestée) : point 3 ; le 4 est hors de l'axe")
V.cle(Q["a1"], [c.startswith(f"le point {plus_bas}") for c in Q["a1"]["choix"]])
V.ok("(0,0.5) circle (0.16)" in FIG["a1_corrige"] and "point 3" in FIG["a1_corrige"], "a1 : le corrigé entoure le point 3")

V.titre("a2 : mouvement du centre de masse")
V.vf(Q["a2"], True)

V.titre("a3 : barre et deux masses")
P = POINTS["a3"]
d1 = P["m2"] / (P["m1"] + P["m2"]) * P["L"]
V.ok(proche(d1, 40) and proche(P["m1"] * d1, P["m2"] * (P["L"] - d1)), f"a3 : d1 = {d1} cm, m1 d1 = m2 d2")
V.saisies(Q["a3"], d1, tol=Q["a3"]["tolerance"])
V.ok("$40$ cm" in FIG["a3_corrige"] and "$20$ cm" in FIG["a3_corrige"] and "40" not in FIG["a3_enonce"], "a3 : cotes 40 / 20 cm dans le corrigé seulement")

V.titre("a4 : référentiels")
cles = ["terrestre", "géocentrique", "héliocentrique", "train"]
V.ok(all(c in d for c, d in zip(cles, Q["a4"]["droite"])) and len(set(Q["a4"]["droite"])) == 4, "a4 : appariement terrestre / géocentrique / héliocentrique / train")

V.titre("a5 : objet suspendu dans une voiture qui accélère")
th = POINTS["a5"]["theta"]
fil = fleches(FIG["a5_enonce"], "otInk!80,line width=0.8pt")[0]
V.ok(fil[2] < fil[0] and proche(math.degrees(math.atan((fil[0] - fil[2]) / (fil[1] - fil[3]))), th, 0.05),
     f"a5 : objet en arrière du point d'attache, fil incliné de {th}°")
V.ok("(1.8,4.0) -- (3.8,4.0)" in FIG["a5_enonce"], "a5 : le mouvement va vers la droite (l'avant)")
c5 = FIG["a5_corrige"]
py = float(re.search(r"\\draw\[vecV\] \(" + NB + "," + NB + r"\) -- \+\+\(0,(-[\d.]+)\)", c5).group(3))
tx, ty = map(float, re.search(r"\\draw\[vecV\] \(" + NB + "," + NB + r"\) -- \+\+\(" + NB + "," + NB + r"\);\n\\draw\[vecV,densely", c5).groups()[2:])
sx = float(re.search(r"\\draw\[vecV,densely dashed\] \(" + NB + "," + NB + r"\) -- \+\+\(" + NB + ",0\)", c5).group(3))
V.ok(proche(ty, -py, 1e-3) and proche(tx / ty, math.tan(math.radians(th)), 1e-3), "a5 : composante verticale de T = P, T le long du fil")
V.ok(sx > 0 and proche(sx, 2 * tx, 2e-3), "a5 : P + T horizontale vers l'avant (dessinée 2 fois plus longue, comme indiqué)")
V.ok(G * math.tan(math.radians(th)) > 0, f"a5 : a = g tan θ ≈ {G * math.tan(math.radians(th)):.1f} m/s² vers l'avant : la voiture accélère")
V.cle(Q["a5"], [True, True, False, False])

# ====================================================================== quiz 2
V.titre("b1 : rond-point")
V.vf(Q["b1"], False)
V.ok("\\draw[vecV] (0,1.85) -- (0,0.75)" in FIG["b1_corrige"], "b1 : somme des forces du cycliste (0 ; 1,85) vers le centre (0 ; 0)")

V.titre("b2 : palet qui ralentit")
fa, fb, fc, fd = (FIG["b2_" + c] for c in "abcd")
V.ok("$\\vec{f}$" in fa and "(-0.95," in fa and "$\\vec{F}$" not in fa, "b2 a : frottement vers l'arrière, pas de force motrice")
V.ok("$\\vec{F}$" in fb, "b2 b : force « du mouvement » ajoutée (faux)")
V.ok("$\\vec{f}$" not in fc, "b2 c : frottement oublié (faux : le palet ne ralentirait pas)")
V.ok("(0.95," in fd and "(-0.95," not in fd, "b2 d : frottement vers l'avant (faux)")
V.cle(Q["b2"], [True, False, False, False])

V.titre("b3 : luge tirée")
P = POINTS["b3"]
a3_ = (P["F"] - P["f"]) / P["m"]
V.ok(proche(a3_, 1.6), f"b3 : a = (F − f)/m = {a3_}")
V.saisies(Q["b3"], a3_, tol=Q["b3"]["tolerance"])
V.ok(proche(P["F"] / P["m"], 2.0) and proche((P["F"] + P["f"]) / P["m"], 2.4), "b3 : distracteurs F/m = 2,0 et (F + f)/m = 2,4")
fo = fleches(FIG["b3_enonce"], "vecO")
lF = max(x1 - x0 for x0, _, x1, _ in fo)
lf = max(x0 - x1 for x0, _, x1, _ in fo)
V.ok(proche(lF / lf, P["F"] / P["f"], 1e-3), "b3 : flèches F et f proportionnelles aux forces")
fv = fleches(FIG["b3_corrige"], "vecV")[0]
V.ok(proche((fv[2] - fv[0]) / lF, (P["F"] - P["f"]) / P["F"], 1e-3), "b3 : somme des forces à la même échelle")
V.ok("1{,}6$ m/s" in FIG["b3_corrige"] and "$24$ N" in FIG["b3_corrige"], "b3 : valeurs du corrigé")

V.titre("b4 : méthode")
V.ok(len(Q["b4"]["etapes"]) == 5 and "système" in Q["b4"]["etapes"][0] and Q["b4"]["etapes"][-1].startswith("Résoudre"), "b4 : de système et référentiel à la résolution")

V.titre("b5 : wagonnets")
P = POINTS["b5"]
a5_ = P["F"] / (P["mA"] + P["mB"])
T5 = P["mB"] * a5_
V.ok(proche(T5, 320) and proche(P["F"] - T5, P["mA"] * a5_), f"b5 : a = {a5_}, T = {T5} N, contrôle avec A")
vals = [val(c) for c in Q["b5"]["choix"]]
V.cle(Q["b5"], [proche(v, T5) for v in vals])
V.ok(proche(vals[1], P["F"]) and proche(vals[2], P["mA"] * a5_), "b5 : distracteurs F et mA a")
V.ok("$800$ N" in FIG["b5_enonce"] and "320" not in FIG["b5_enonce"] and "$320$ N" in FIG["b5_corrige"], "b5 : figures")

# ====================================================================== quiz 3
V.titre("c1 : pente sans frottement")
a_c1 = G * math.sin(math.radians(POINTS["c1"]["alpha"]))
V.ok(abs(a_c1 - 2.04) < 0.005, f"c1 : a = g sin α = {a_c1:.3f}")
V.saisies(Q["c1"], a_c1, tol=Q["c1"]["tolerance"])
V.ok("2{,}0$ m/s" in FIG["c1_corrige"] and "12^\\circ" in FIG["c1_enonce"], "c1 : figures")

V.titre("c2 : grue")
P = POINTS["c2"]
T2 = P["m"] * (G + P["a"])
vals = [val(c) for c in Q["c2"]["choix"]]
V.cle(Q["c2"], [abs(v - T2) / T2 < 0.005 for v in vals])
V.ok(abs(vals[1] - P["m"] * G) < 5 and abs(vals[2] - P["m"] * (G - P["a"])) < 5 and proche(vals[3], P["m"] * P["a"]), "c2 : distracteurs mg, m(g − a), ma")
fv = fleches(FIG["c2_corrige"], "vecV")
V.ok(proche(fv[0][3] - fv[0][1], T2 / 1000, 1e-3) and proche(fv[1][1] - fv[1][3], P["m"] * G / 1000, 1e-3), "c2 : flèches T et P à l'échelle")

V.titre("c3 : lancer du marteau")
P = POINTS["c3"]
T3 = P["m"] * P["v"] ** 2 / P["R"]
vals = [val(c) for c in Q["c3"]["choix"]]
V.cle(Q["c3"], [proche(v, deux_chiffres(T3), 1e-6) for v in vals])
V.ok(proche(vals[1], deux_chiffres(P["m"] * P["v"] / P["R"]), 1e-6) and proche(vals[2], deux_chiffres(P["m"] * P["v"] ** 2 * P["R"]), 1e-6), "c3 : distracteurs m v / R et m v² R")
V.ok(T3 / (P["m"] * G) > 30, f"c3 : T = {T3 / (P['m'] * G):.0f} fois le poids")
V.ok("2{,}4 \\times 10^{3}" in FIG["c3_corrige"], "c3 : valeur du corrigé")

V.titre("c4 : méthode d'Euler")
P = POINTS["c4"]
sortie = executer(Q["c4"]["enonce"])
V.ok(sortie == f"{round(FM.euler_c4(3)[3], 2)}" == "2.27", f"c4 : le programme affiche « {sortie} » = Euler de la figure")
V.cle(Q["c4"], [c.strip("`") == sortie for c in Q["c4"]["choix"]])
V.ok(Q["c4"]["choix"][1] == f"`{round(3 * G * P['dt'], 2)}`" and Q["c4"]["choix"][2] == f"`{round(P['m'] * G / P['k'], 2)}`"
     and Q["c4"]["choix"][3] == f"`{round(G * P['dt'], 2)}`", "c4 : distracteurs chute libre, vitesse limite, un seul pas")
V.ok("g, m, k, dt = 9.81, 0.020, 0.050, 0.1" in Q["c4"]["enonce"] and P["k"] / P["m"] != 2.0, "c4 : données du programme = figure, différentes du cours (k/m = 2,0)")
v = FM.euler_c4(3)
a2_, a3e = G - P["k"] / P["m"] * v[1], G - P["k"] / P["m"] * v[2]
V.ok(all(s in Q["c4"]["explication"] for s in (f"{a2_:.2f}".replace(".", "{,}"), f"{v[2]:.2f}".replace(".", "{,}"), f"{a3e:.2f}".replace(".", "{,}"))),
     f"c4 : étapes de l'explication ({a2_:.2f} ; {v[2]:.2f} ; {a3e:.2f})")
V.ok("2{,}27" in FIG["c4_corrige"] and "3{,}9" in FIG["c4_corrige"], "c4 : valeurs de la figure")

V.titre("c5 : voiture garée en pente")
P = POINTS["c5"]
f5 = P["m"] * G * math.sin(math.radians(P["alpha"]))
V.saisies(Q["c5"], f5, tol=Q["c5"]["tolerance"])
V.ok(abs(P["m"] * G * math.cos(math.radians(P["alpha"])) - 9661) < 1 and abs(P["m"] * G * math.tan(math.radians(P["alpha"])) - 1730) < 1, "c5 : distracteurs mg cos α et mg tan α")
V.ok("1{,}7 \\times 10^{3}" in FIG["c5_corrige"] and "10^\\circ" in FIG["c5_enonce"], "c5 : figures")

# ====================================================================== épreuve
V.titre("Épreuve : tramway")
Pe = POINTS["ex"]
V.cle(Q["x1"], [True, False, False, False])
a = Pe["vmax"] / Pe["t1"]
V.ok(proche(a, 1.2), f"x2 : a = {a}")
V.saisies(Q["x2"], a, tol=Q["x2"]["tolerance"])
V.ok("(0,0) (10,12) (20,12)" in FIG["ex_enonce"] and "1{,}2" not in FIG["ex_enonce"] and "1{,}2" in FIG["x2_corrige"], "x2 : graphique et corrigé")
S = Pe["m"] * a
vals = [val(c) for c in Q["x3"]["choix"]]
V.cle(Q["x3"], [proche(v, S) and "avant" in c for v, c in zip(vals, Q["x3"]["choix"])])
V.ok(proche(vals[1], deux_chiffres(Pe["m"] * G)), "x3 : distracteur poids")
F = S + Pe["f"]
V.ok(proche(F, 54000), f"x4 : F = m a + f = {F}")
V.saisies(Q["x4"], F, tol=Q["x4"]["tolerance"])
V.vf(Q["x5"], False)
V.ok("6{,}0 \\times 10^{3}" in Q["x5"]["explication"], "x5 : F = f à vitesse constante")
th = math.degrees(math.atan(a / G))
V.ok(round(th) == 7 and round(math.degrees(math.atan(G / a))) == 83, f"x6 : θ = {th:.2f}° (distracteur {math.degrees(math.atan(G / a)):.1f}°)")
V.cle(Q["x6"], [True, False, False, False])
sangle = fleches(FIG["x6_corrige"], "otNavy!80,line width=1.4pt")[0]
V.ok(sangle[2] < sangle[0] and proche(math.degrees(math.atan((sangle[0] - sangle[2]) / (sangle[1] - sangle[3]))), th, 0.01), "x6 : sangle inclinée vers l'arrière, du bon angle")
V.ok("theta" not in FIG["x6_enonce"] and "7^\\circ" in FIG["x6_corrige"], "x6 : pas de réponse dans l'énoncé")
vv = Pe["v_virage"]
F7 = Pe["m"] * vv ** 2 / Pe["R"]
vals = [val(c) for c in Q["x7"]["choix"]]
V.cle(Q["x7"], [proche(v, deux_chiffres(F7), 1e-6) and "centre" in c for v, c in zip(vals, Q["x7"]["choix"])])
V.ok(proche(vals[1], deux_chiffres(Pe["m"] * 18 ** 2 / Pe["R"]), 1e-6) and proche(vals[2], deux_chiffres(Pe["m"] * vv / Pe["R"]), 1e-6), "x7 : distracteurs km/h et carré oublié")
V.ok("{30}" in FIG["x7_corrige"] and "3{,}3 \\times 10^{4}" in FIG["x7_corrige"], "x7 : formule de la figure")
V.ok((F - Pe["f"]) / (Pe["m"] + 5000) < a, "x8 : plus lourd, même force -> accélération plus faible")
V.cle(Q["x8"], [True, True, False, False])

V.fin()
