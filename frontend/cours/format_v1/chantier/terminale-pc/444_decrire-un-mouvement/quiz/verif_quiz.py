# -*- coding: utf-8 -*-
"""Vérifications du quiz « Décrire un mouvement » (notion 444).

Dérivées des équations horaires refaites avec sympy ; vitesses et accélérations des chronophotographies recalculées
à partir des positions qui servent à dessiner les figures ; aires sous v(t), relation sans le temps, repère de Frenet,
produits scalaires v·a, accélérations centripètes et ordre de grandeur refaits ; flèches des figures relues dans le code
TikZ ; programmes Python exécutés, distracteurs reproduits.

    python verif_quiz.py
"""
import contextlib
import io
import math
import re
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
POINTS = FM.POINTS
t = sp.symbols("t", real=True)


def num(texte):
    """« 9{,}6 » ou « 1\\,600 » -> float."""
    return float(texte.replace("{,}", ".").replace("\\,", "").replace(" ", ""))


def expr(latex):
    """« 2{,}0\\,t^2 + 4{,}0 » -> expression sympy en t."""
    s = latex.replace("{,}", ".").replace("\\,", "*").replace("^", "**").replace("$", "").strip()
    return sp.sympify(s, locals={"t": t})


def executer(enonce):
    code = re.search(r"```python\n(.*?)```", enonce, re.S).group(1)
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, {})
    return sortie.getvalue().strip()


def proche(a, b, tol=1e-9):
    return abs(a - b) <= tol


V.titre("Structure")
V.structure()
for nom, code in FIG.items():
    if nom.endswith("_corrige"):
        V.ok("otGreenDark" in code, f"{nom} : vert « réponse » écrit en clair")
ex = V.QUIZ["quiz"][3]
V.ok(all("::: resultat" in q["explication"] for q in ex["questions"]), "épreuve : chaque question a un résultat")
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS if q["type"] != "vf"),
     "chaque question (hors vrai/faux) signale une erreur fréquente")

# ====================================================================== quiz 1
V.titre("a1 : caillou dans le pneu (cycloïde)")
R = 1.0
cyc = [(R * (th - math.sin(th)), R * (1 - math.cos(th))) for th in [k * math.pi / 8 for k in range(17)]]
# une trajectoire circulaire garderait une distance constante à un centre : ici le point retouche le sol (y = 0)
V.ok(proche(cyc[0][1], 0) and proche(cyc[16][1], 0, 1e-9) and proche(max(y for _, y in cyc), 2 * R),
     "cycloïde : contact au sol à chaque tour, hauteur maximale 2R (pas un cercle)")
V.vf(Q["a1"], False)
V.ok("cycloïde" in FIG["a1_corrige"] and "cercle de la roue" in FIG["a1_corrige"], "a1 : corrigé montre les deux trajectoires")

V.titre("a2 : trajectoire rectiligne")
x2, y2 = 2.0 * t, 4.0 - 1.0 * t
X = sp.symbols("X")
traj = sp.simplify(y2.subs(t, sp.solve(sp.Eq(x2, X), t)[0]))
V.ok(sp.simplify(traj - (4 - X / 2)) == 0, f"a2 : y = {traj} (droite)")
V.ok(sp.diff(traj, X, 2) == 0, "a2 : dérivée seconde nulle, la trajectoire est une droite")
V.cle(Q["a2"], [True, False, False, False])
V.ok("0{,}50" in FIG["a2_corrige"], "a2 : équation de la droite sur la figure")

V.titre("a3 : norme de la vitesse")
P3 = POINTS["a3"]
xa = P3["vx"] * t + P3["x0"]
ya = sp.Rational(-5, 2) * t ** 2 + 10 * t
V.ok(proche(float(sp.diff(ya, t, 2)), P3["a_y"]) and proche(float(sp.diff(ya, t).subs(t, 0)), P3["v0y"]), "a3 : figure = équations de l'énoncé")
vxa = float(sp.diff(xa, t).subs(t, 0.4))
vya = float(sp.diff(ya, t).subs(t, 0.4))
va = math.hypot(vxa, vya)
V.ok(proche(vxa, 6.0) and proche(vya, 8.0), f"a3 : v_x = {vxa}, v_y = {vya}")
V.saisies(Q["a3"], va, tol=Q["a3"]["tolerance"])
V.ok("x(t) = 6{,}0\\,t + 3{,}0" in Q["a3"]["enonce"], "a3 : énoncé avec x0 = 3,0 comme la figure")

V.titre("a4 : la vitesse, dérivée de la position")
q = Q["a4"]
for g, d in zip(q["gauche"], q["droite"]):
    xg = expr(g.split("=")[1])
    dv = expr(re.search(r"=\s*([^$]*)\$", d).group(1))
    V.ok(sp.simplify(sp.diff(xg, t) - dv) == 0, f"a4 : ({sp.sstr(xg)})' = {sp.sstr(dv)}")
der = [sp.simplify(sp.diff(expr(g.split("=")[1]), t)) for g in q["gauche"]]
V.ok(len(set(map(sp.sstr, der))) == 4, "a4 : quatre vitesses distinctes")

V.titre("a5 : autoporteur, vitesse en M3")
P5 = POINTS["a5"]
ang = [math.pi / 2 + 2 * P5["dtheta"] - k * P5["dtheta"] for k in range(5)]
M = [(P5["R"] * math.cos(a), P5["R"] * math.sin(a)) for a in ang]
corde = math.dist(M[1], M[3])
V.ok(abs(corde * 100 - num(re.search(r"M_2M_4 = ([\d{},]+)", Q["a5"]["enonce"]).group(1))) < 0.05,
     f"a5 : M2M4 = {corde * 100:.2f} cm (énoncé 9,6 cm)")
v3 = corde / (2 * P5["tau"])
v_vraie = P5["R"] * P5["dtheta"] / P5["tau"]
V.ok(abs(v3 - v_vraie) / v_vraie < 0.05, f"a5 : approximation {v3:.3f} m/s proche de la vitesse exacte {v_vraie:.3f} m/s")
tang = (math.sin(ang[2]), -math.cos(ang[2]))                      # sens horaire
cordev = (M[3][0] - M[1][0], M[3][1] - M[1][1])
paral = abs(tang[0] * cordev[1] - tang[1] * cordev[0]) < 1e-12 and tang[0] * cordev[0] + tang[1] * cordev[1] > 0
radial = abs(M[2][0] * cordev[0] + M[2][1] * cordev[1]) < 1e-12
v_m2 = (math.sin(ang[1]), -math.cos(ang[1]))
V.ok(abs(corde / P5["tau"] - 0.96) < 0.01, "a5 : le distracteur M2M4/τ vaut bien 0,96 m/s")
V.cle(Q["a5"], [abs(v3 - 0.48) < 0.005, False, paral, not radial, math.dist(v_m2, tang) < 1e-9])
V.ok("0{,}48" in FIG["a5_corrige"], "a5 : valeur de v3 sur la figure")

# ====================================================================== quiz 2
V.titre("b1 : virage à vitesse constante")
u1 = (math.sin(math.radians(150)), -math.cos(math.radians(150)))
u2 = (math.sin(math.radians(30)), -math.cos(math.radians(30)))
dv = (u2[0] - u1[0], u2[1] - u1[1])
V.ok(math.hypot(*dv) > 0.5 and abs(dv[0]) < 1e-12 and dv[1] < 0, "b1 : Δv non nul, vers le centre (vers le bas au sommet)")
V.ok(f"{-0.62 * math.hypot(*dv):.3f}" in FIG["b1_corrige"].replace("-0.0", "0.0") or "1.074" in FIG["b1_corrige"],
     "b1 : Δv tracé à la même échelle que les vitesses")
V.vf(Q["b1"], math.hypot(*dv) == 0)

V.titre("b2 : palet qui ralentit")
xs = FM.b2_positions()
P2 = POINTS["b2"]
m13, m35 = xs[3] - xs[1], xs[5] - xs[3]
V.ok(proche(m13, 9.0, 1e-9) and proche(m35, 7.0, 1e-9), f"b2 : M1M3 = {m13:.2f} cm, M3M5 = {m35:.2f} cm")
V.ok("$9{,}0$ cm" in FIG["b2_enonce"] and "$7{,}0$ cm" in FIG["b2_enonce"], "b2 : cotes de la figure")
v2b, v4b = m13 / 100 / (2 * P2["tau"]), m35 / 100 / (2 * P2["tau"])
a3b = (v4b - v2b) / (2 * P2["tau"])
V.ok(proche(a3b, P2["a"], 1e-9), f"b2 : a3 = {a3b:.3f} m/s² = accélération du modèle")
V.saisies(Q["b2"], abs(a3b), tol=Q["b2"]["tolerance"])
V.ok(abs((v2b - v4b) / P2["tau"] - 1.0) < 1e-9, "b2 : distracteur Δv/τ = 1,0")

V.titre("b3 : ascenseur, aire sous v(t)")
pts = POINTS["b3"]
aire = sum((pts[i + 1][0] - pts[i][0]) * (pts[i + 1][1] + pts[i][1]) / 2 for i in range(len(pts) - 1))
V.ok(proche(aire, 24.0), f"b3 : aire = {aire} m")
vals = [num(re.search(r"\$([\d{},]+)\\", c).group(1)) for c in Q["b3"]["choix"]]
V.cle(Q["b3"], [proche(v, aire) for v in vals])
V.ok(proche(vals[1], 3.0 * 10), "b3 : distracteur vmax × durée = 30 m")

V.titre("b4 : décollage")
P4 = POINTS["b4"]
duree = P4["v"] / P4["a"]
d = P4["v"] ** 2 / (2 * P4["a"])
v_mi = math.sqrt(2 * P4["a"] * d / 2)
x_t = sp.Rational(1, 2) * P4["a"] * t ** 2
V.ok(proche(float(x_t.subs(t, duree)), d), "b4 : ½at² = v²/(2a)")
V.cle(Q["b4"], [proche(duree, 40), proche(d, 1600), proche(d, 3200), sp.degree(x_t, t) == 1, proche(v_mi, 40)])
V.ok(abs(v_mi - 57) < 0.5, f"b4 : à mi-distance v = {v_mi:.1f} m/s")

V.titre("b5 : ballon, accéléré ou ralenti")
P5b = POINTS["b5"]
tS = P5b["v0y"] / P5b["g"]
prod = {}
for nom, tt in (("A", P5b["tA"]), ("S", tS), ("D", P5b["tD"])):
    vx, vy = P5b["v0x"], P5b["v0y"] - P5b["g"] * tt
    prod[nom] = vx * 0 + vy * (-P5b["g"])
V.ok(prod["A"] < 0 and abs(prod["S"]) < 1e-9 and prod["D"] > 0, f"b5 : v·a = {prod}")
ralentis = {n for n, p in prod.items() if p < -1e-9}
V.cle(Q["b5"], [ralentis == {"A"}, ralentis == {"D"}, ralentis == {"A", "S"}, not ralentis])
V.ok(1.0 < 2 * tS < 1.5, "b5 : durée de vol réaliste")

# ====================================================================== quiz 3
V.titre("c1 : flèche de l'accélération")
code = FIG["c1_enonce"]
Mc = re.search(r"\\node\[leg,anchor=west\] at \(([-\d.]+),([-\d.]+)\) \{\$M\$\}", code)
fl = re.findall(r"\\draw\[otInk,line width=1\.0pt.*?\] \(([-\d.]+),([-\d.]+)\) -- \+\+\(([-\d.]+),([-\d.]+)\);", code)
noms = re.findall(r"selectfont\] at \([-\d.]+,[-\d.]+\) \{(\d)\}", code)
mx, my = float(fl[0][0]), float(fl[0][1])
vers_centre = [(-mx / math.hypot(mx, my)), (-my / math.hypot(mx, my))]
centripete = []
for (_, _, dx, dy), n in zip(fl, noms):
    dx, dy = float(dx), float(dy)
    cosang = (dx * vers_centre[0] + dy * vers_centre[1]) / math.hypot(dx, dy)
    centripete.append((n, cosang > 0.999))
V.ok(len(fl) == 4 and [n for n, c in centripete if c] == ["2"], f"c1 : seule la flèche 2 pointe vers O ({centripete})")
V.cle(Q["c1"], [n == "2" for n in "1234"])

V.titre("c2 : tambour de lave-linge")
Pc = POINTS["c2"]
Rc, Tc = Pc["D"] / 2, 60 / Pc["N"]
vc = 2 * math.pi * Rc / Tc
ac = vc ** 2 / Rc
V.ok(abs(ac - 3948) < 1 and abs(ac / 9.81 - 400) < 5, f"c2 : a = {ac:.0f} m/s² ≈ {ac / 9.81:.0f} g")
V.saisies(Q["c2"], ac, tol=Q["c2"]["tolerance"])
V.ok(abs(4 * math.pi ** 2 * Pc["D"] / Tc ** 2 - 7896) < 1, "c2 : distracteur diamètre pris pour rayon = 7 896")
V.ok("50" in FIG["c2_enonce"] and "1\\,200" in FIG["c2_enonce"], "c2 : données de la figure")

V.titre("c3 : direction de l'accélération")
signes = {}
for nom in ("c3_a", "c3_b", "c3_c"):
    m = re.search(r"\\draw\[vecO\] \(0,0\) -- \(([-\d.]+),-0\.85\)", FIG[nom])
    signes[nom] = float(m.group(1))
V.ok(signes["c3_a"] > 0 and signes["c3_b"] == 0 and signes["c3_c"] < 0, f"c3 : a_t > 0, = 0, < 0 ({signes})")
md = re.search(r"\\draw\[vecO\] \(0,0\) -- \(([-\d.]+),0\)", FIG["c3_d"])
V.ok(md and float(md.group(1)) < 0 and "arc" not in FIG["c3_d"], "c3 : rectiligne, a opposé à v")
g = Q["c3"]["gauche"]
V.ok("rapide" in g[0] and "uniforme" in g[1] and "lent" in g[2] and g[3].startswith("rectiligne"), "c3 : paires dans l'ordre des figures")

V.titre("c4 : ordres de grandeur")
acc = {nom: FM.acc_c4(d) for nom, d in POINTS["c4"].items()}
ordre = sorted(acc, key=acc.get)
mots = {"grande roue": "grande roue", "équateur": "équateur", "rond-point": "rond-point", "ventilateur": "ventilateur"}
V.ok([next(n for n in mots if n in e) for e in Q["c4"]["etapes"]] == ordre, f"c4 : ordre croissant {ordre}")
V.ok(all(acc[ordre[i + 1]] / acc[ordre[i]] > 5 for i in range(3)), "c4 : écarts nets entre deux rangs")
cible = {"grande roue": 3.3e-3, "équateur": 3.4e-2, "rond-point": 4.0, "ventilateur": 4.9e3}
V.ok(all(abs(acc[n] / cible[n] - 1) < 0.02 for n in cible), "c4 : valeurs de la correction")
donnees = {"grande roue": ("30", "10"), "équateur": ("6\\,370", "24"), "rond-point": ("25", "36"), "ventilateur": ("20", "1\\,500")}
V.ok(all(all(v in e for v in donnees[next(n for n in mots if n in e)]) for e in Q["c4"]["etapes"]), "c4 : données des étapes = données du calcul")
V.ok(proche(POINTS["c4"]["rond-point"]["v"], 36 / 3.6), "c4 : 36 km/h = 10 m/s")

V.titre("c5 : programme Python")
sortie = executer(Q["c5"]["enonce"])
V.ok(sortie == "4.9 4.9", f"c5 : le programme affiche « {sortie} »")
V.cle(Q["c5"], [c.strip("`") == sortie for c in Q["c5"]["choix"]])
Pp = POINTS["c5"]
V.ok(f"{round(2 * math.pi * Pp['R'] / Pp['T'], 1)} 4.9" == "1.6 4.9" and round(4 * math.pi ** 2 * Pp["R"] / Pp["T"], 1) == 9.9,
     "c5 : distracteurs (vitesse, T non élevé au carré)")
V.ok("R, T, tau = 0.50, 2.0, 0.10" in Q["c5"]["enonce"], "c5 : figure = programme")

# ====================================================================== épreuve
V.titre("Épreuve : karting")
Pe = POINTS["ex"]
xk = sp.Rational(3, 2) * t ** 2
vk = sp.diff(xk, t)
V.ok(sp.simplify(vk - 3 * t) == 0, "x1 : v = 3,0 t")
V.cle(Q["x1"], [sp.simplify(expr(c.split("=")[1]) - vk) == 0 for c in Q["x1"]["choix"]])
V.vf(Q["x2"], sp.diff(xk, t, 2) == 3)
AB = float(xk.subs(t, Pe["tB"]))
vB = float(vk.subs(t, Pe["tB"]))
V.ok(proche(AB, 54) and proche(vB, 18) and proche(AB, 0.5 * Pe["tB"] * vB), f"x3 : AB = {AB} m = aire du triangle")
V.saisies(Q["x3"], AB, tol=Q["x3"]["tolerance"])
a_virage = vB ** 2 / Pe["R"]
V.saisies(Q["x4"], a_virage, tol=Q["x4"]["tolerance"])
vmax = math.sqrt(5.0 * Pe["R"])
V.cle(Q["x5"], [True, False, True, proche((2 * vB) ** 2 / Pe["R"] / a_virage, 2), vmax >= 14 and vmax < 14.5])
dCD = vB ** 2 / (2 * Pe["afrein"])
t3 = vB / Pe["afrein"]
vals = [num(re.search(r"\$([\d{},]+)\\", c).group(1)) for c in Q["x6"]["choix"]]
V.cle(Q["x6"], [proche(v, dCD) for v in vals])
V.ok(proche(vals[1], vB ** 2 / Pe["afrein"]) and proche(vals[2], t3), "x6 : distracteurs (facteur 2 oublié, durée)")
sortie = executer(Q["x7"]["enonce"])
V.ok(sortie == "[1.5, 3.0, 4.5] 3.0", f"x7 : le programme affiche « {sortie} »")
V.cle(Q["x7"], [c.strip("`") == sortie for c in Q["x7"]["choix"]])
xp = [float(xk.subs(t, 0.5 * k)) for k in range(5)]
V.ok(re.search(r"x = \[([^\]]*)\]", Q["x7"]["enonce"]).group(1).replace(" ", "") == ",".join(f"{v:.3f}" for v in xp),
     "x7 : positions du programme = loi x = 1,5 t²")
total = Pe["tB"] + math.pi * Pe["R"] / vB + t3
V.ok(abs(total - 15.98) < 0.01, f"x8 : durée totale {total:.2f} s")
V.saisies(Q["x8"], total, tol=Q["x8"]["tolerance"])
V.ok(abs(Pe["tB"] + 2 * math.pi * Pe["R"] / vB + t3 - 23) < 0.1, "x8 : distracteur cercle entier = 23 s")
V.ok("R = 40" in FIG["ex_enonce"] and "54" not in FIG["ex_enonce"] and "27" not in FIG["ex_enonce"], "épreuve : figure sans réponse")
V.ok("$= 54$ m" in FIG["x3_corrige"] and "$= 27$ m" in FIG["x6_corrige"] and "8{,}1" in FIG["x4_corrige"], "épreuve : valeurs des figures corrigées")

V.fin()
