# -*- coding: utf-8 -*-
"""Vérifications du quiz « Effet Doppler » (notion 454).

Toutes les réponses refaites par le calcul (f_R = f_E v/(v ∓ v_E), récepteur mobile, v_E isolée, expression à deux
fréquences et f_E = 2 f_a f_e/(f_a + f_e), radar 2 f u/c, Δλ/λ = v/c, échographie, incertitude relative, programme
Python exécuté), sens des décalages déduits du mouvement relatif, distracteurs reproduits, figures relues (crêtes à
l'échelle, centres des fronts d'onde, points des courbes, comptage des crêtes), énoncés sans vert, données absentes
du cours et des exercices.

    python verif_quiz.py
"""
import contextlib
import io
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
POINTS = FM.POINTS
VS, VT, C = 340.0, 343.0, 3.00e8


def proche(a, b, tol=1e-9):
    return abs(a - b) <= tol


def nombre(texte):
    """Premier nombre d'un texte LaTeX ($2{,}4 \\times 10^{3}$ → 2400, `25 63` → 25)."""
    m = re.search(r"(-?\d+(?:\{,\}\d+)?)(?:\s*\\times\s*10\^\{(-?\d+)\})?", texte)
    x = float(m.group(1).replace("{,}", "."))
    return x * 10 ** int(m.group(2)) if m.group(2) else x


V.titre("Structure")
V.structure()
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque question a un résultat")
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS),
     "chaque question signale une erreur fréquente")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_455.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_393.txt").read_text(encoding="utf-8")
V.ok(all(f"## {n}. {p}" in cours for n, p in zip(("I", "II", "III", "IV"), V.QUIZ["parties"])), "parties = titres du cours")
for mot in ("voiturette", "1\\,500", "scooter", "cloche", "glaces", "635", "81\\ ", "22{,}5", "680", "bateau", "corne de brume",
            "504", "480", "17{,}0", "486{,}1", "485{,}9", "490{,}0", "34{,}7", "4{,}90", "$76\\ \\mathrm{km","7{,}5\\ \\mathrm{MHz}",
            "6{,}0\\ \\mathrm{kHz}", "400\\ \\mathrm{Hz}", "6\\,000", "0{,}80", "45\\ ", "1\\,200", "1\\,244", "800", "3\\,430",
            "0{,}50\\ \\mathrm{m", "passage à niveau", "automobiliste", "drone", "714", "658", "685", "10{,}525", "1\\,010",
            "352", "14{,}0", "14{,}4"):
    V.ok(mot not in cours and mot not in exos and mot not in fiche, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
VERTS_STYLES = ("legV", "otGreen", "coteV", "flV")
for q in V.QUESTIONS:
    for nom in [q.get("figure")] + q.get("choix_figures", []):
        if nom:
            V.ok(not any(m in FIG[nom] for m in VERTS_STYLES), f"{q['id']} : figure « {nom} » sans aucun style vert")
V.ok(not any(m in FIG["ex_enonce"] for m in VERTS_STYLES), "épreuve : figure du contexte sans aucun style vert")


def percu(fE, v, vE=0.0, vR=0.0):
    """Fréquence perçue, axe émetteur → récepteur : vE > 0 si l'émetteur va vers le récepteur, vR > 0 si le récepteur va vers l'émetteur."""
    return fE * (v + vR) / (v - vE)


# ====================================================================== quiz 1
V.titre("a1 : fréquence constante à l'approche")
A1 = POINTS["a1"]
fr1 = [percu(A1["fE"], VS, A1["vE"]) for _d in (9.0, 5.0, 1.0)]
V.ok(len({round(x, 9) for x in fr1}) == 1 and proche(fr1[0], A1["fR"]) and round(fr1[0]) == 1518,
     f"a1 : f_R = {fr1[0]:.2f} Hz à 9, 5 et 1 m (indépendante de la distance)")
V.vf(Q["a1"], len({round(x, 9) for x in fr1}) > 1)
V.ok(f"{{{A1['fR']:.3f}}}" in FIG["a1_corrige"] and "20*log10(9.0/(9.0-4.0*x))" in FIG["a1_corrige"],
     "a1 : figure, palier à f_R et niveau sonore en 20 log(d0/d)")
V.ok("4{,}0" in FIG["a1_enonce"] and "1\\,500" in FIG["a1_enonce"], "a1 : figure d'énoncé, mêmes données")

V.titre("a2 : plus aigu ?")
# (vitesse de l'émetteur vers le récepteur, vitesse du récepteur vers l'émetteur), en m/s, axe des deux
situations = [(8.0, 0.0), (8.0, -8.0), (0.0, 5.0), (-6.0, 0.0), (15.0, -15.0)]
aigu = [percu(500, VS, e, r) > 500 + 1e-9 for e, r in situations]
V.cle(Q["a2"], aigu)
V.ok([round(percu(500, VS, e, r), 6) == 500 for e, r in situations] == [False, True, False, False, True],
     "a2 : pilote et voitures à la même vitesse : aucun décalage")

V.titre("a3 : fronts d'onde")
vt = FM.A3["vt"]
centres = {n: [float(c) for c in re.findall(r"\\draw\[otNavy,line width=0.7pt\] \((-?[\d.]+),0\) circle", FIG[n])]
           for n in Q["a3"]["choix_figures"]}
bon = [len(c) == 4 and all(proche(c[k], -(k + 1) * 0.4 * vt, 1e-3) for k in range(4)) for c in centres.values()]
V.cle(Q["a3"], bon)
V.ok(centres["a3_b"] == [0.0] * 4 and all(x > 0 for x in centres["a3_c"]) and proche(centres["a3_d"][0], -vt, 1e-3),
     "a3 : distracteurs (immobile, sens inverse, v_E = v)")
V.ok(all(-(k + 1) * 0.4 * vt + (k + 1) * vt > 0 for k in range(4)), "a3 : émetteur à l'intérieur de toutes les crêtes (v_E < v)")

V.titre("a4 : sirène de police")
A4 = POINTS["a4"]
f4 = percu(A4["fE"], VS, A4["kmh"] / 3.6)
V.ok(proche(f4, 680.0, 1e-9) and proche(A4["lamR"], 0.5, 1e-12) and proche(VS / A4["lamR"], 680.0), f"a4 : f_R = {f4:.3f} Hz, λ_R = 0,500 m")
V.saisies(Q["a4"], f4, tol=Q["a4"]["tolerance"])
V.ok(round(percu(635, VS, -22.5)) == 596 and round(percu(635, VS, 81)) == 834, "a4 : distracteurs (signe, km/h)")
pas = [b - a for a, b in zip(A4["x"], A4["x"][1:])]
pasR = [b - a for a, b in zip(A4["xR"], A4["xR"][1:])]
V.ok(all(proche(p / A4["K"], A4["lam"], 1e-12) for p in pas) and all(proche(p / A4["K"], 0.5, 1e-12) for p in pasR),
     "a4 : crêtes à l'échelle (0,535 m et 0,500 m)")
V.ok("$635$ Hz" in FIG["a4_enonce"] and "$81\\ \\mathrm{km\\cdot h^{-1}}$" in FIG["a4_enonce"], "a4 : figure d'énoncé, mêmes données")

V.titre("a5 : bateau")
A5 = POINTS["a5"]
v5 = VS * (A5["fE"] / A5["fR"] - 1)
V.ok(proche(v5, 17.0, 1e-9) and proche(percu(504, VS, -v5), 480.0, 1e-9), f"a5 : v_E = {v5:.3f} m/s, et l'éloignement redonne 480 Hz")
V.saisies(Q["a5"], v5, tol=Q["a5"]["tolerance"])
V.ok(round(VS * 24 / 504, 1) == 16.2 and round(v5 * 3.6) == 61, "a5 : distracteurs (mauvaise fréquence, km/h)")
V.ok("(axis cs:17.00,480) circle" in FIG["a5_corrige"] and "{504*340/(340+x)}" in FIG["a5_corrige"], "a5 : figure, point sur la courbe")

# ====================================================================== quiz 2
V.titre("b1 : raie décalée vers le bleu")
B1 = POINTS["b1"]
dl1 = B1["obs"] - B1["lab"]
V.vf(Q["b1"], dl1 > 0)
V.ok(round(C * abs(dl1) / B1["lab"] / 1e5, 1) == 1.2, f"b1 : v = {C * abs(dl1) / B1['lab']:.3g} m/s")

V.titre("b2 : expressions")
d = Q["b2"]["droite"]
V.ok("c}" in d[0] and "2\\," in d[0] and "v_{\\mathrm{us}}" in d[1] and "2\\," in d[1] and "\\lambda" in d[2] and "2\\," not in d[2]
     and "v - u" in d[3], "b2 : facteur 2 pour les réflexions seulement ; c, v_us et v aux bonnes places")

V.titre("b3 : radar")
B3 = POINTS["b3"]
u3 = B3["df"] * C / (2 * B3["fE"]) * 3.6
V.ok(proche(u3, 76.25, 0.01) and u3 > B3["lim"], f"b3 : u = {u3:.2f} km/h > 70")
V.saisies(Q["b3"], u3, tol=Q["b3"]["tolerance"])
V.ok(round(2 * u3) == 153 and round(u3 / 2) == 38 and round(u3 / 3.6, 1) == 21.2, "b3 : distracteurs (sans le 2, 2 en trop, m/s)")
V.ok(round(2 * B3["fE"] * (70 / 3.6) / C / 1e3, 2) == 4.50, "b3 : 70 km/h donnerait 4,50 kHz")
V.ok(f"(axis cs:{B3['kmh']:.2f},4.90) circle" in FIG["b3_corrige"], "b3 : figure, point (76,25 ; 4,90)")

V.titre("b4 : galaxie")
B4 = POINTS["b4"]
v4 = C / 1e3 * (B4["obs"] - B4["lab"]) / B4["lab"]
vals = [nombre(c) for c in Q["b4"]["choix"]]
sens = ["éloigne" in c for c in Q["b4"]["choix"]]
V.ok(round(v4, -2) == 2400 and vals[1:] == [2400, 2.4e6, 3.7e7], f"b4 : v = {v4:.0f} km/s ; choix {vals}")
V.cle(Q["b4"], [abs(x - v4) / v4 < 0.01 and s == (B4["obs"] > B4["lab"]) for x, s in zip(vals, sens)])
V.ok(round(v4 * 1e3, -5) == 2.4e6 and round(C / 1e3 * B4["lab"] / 3.9, -6) == 3.7e7, "b4 : distracteurs (m/s, rapport inversé)")

V.titre("b5 : échographie")
B5 = POINTS["b5"]
u5 = abs(B5["df"]) * B5["vus"] / (2 * B5["fE"])
V.ok(proche(u5, 0.616, 1e-12), f"b5 : u = {u5:.3f} m/s")
V.saisies(Q["b5"], u5, tol=Q["b5"]["tolerance"])
V.ok(round(2 * u5, 2) == 1.23 and round(6.0e3 * VS / (2 * 7.5e6), 2) == 0.14, "b5 : distracteurs (sans le 2, son dans l'air)")

# ====================================================================== quiz 3
V.titre("c1 : buzzer grave ou aigu")
C1 = POINTS["c1"]
V.ok(C1["d1"] < 1 < C1["d2"] and round(C1["d1"], 1) == 0.9 and round(C1["d2"]) == 14, f"c1 : décalages {C1['d1']:.2f} et {C1['d2']:.2f} Hz")
V.vf(Q["c1"], C1["d1"] > C1["d2"])

V.titre("c2 : protocole")
V.ok(len(Q["c2"]["etapes"]) == 5 and "ensuite" in Q["c2"]["etapes"][1], "c2 : 5 étapes, ordre imposé")

V.titre("c3 : récepteur en mouvement")
C3 = POINTS["c3"]
f3 = percu(1200, VS, 0, 45 / 3.6)
V.ok(proche(f3, C3["fR"]) and round(f3) == 1244, f"c3 : f_R = {f3:.2f} Hz")
V.saisies(Q["c3"], f3, tol=Q["c3"]["tolerance"])
V.ok(round(percu(1200, VS, 12.5)) == 1246 and round(percu(1200, VS, 0, 45)) == 1359, "c3 : distracteurs (émetteur mobile, km/h)")
n0 = len([x for x in C3["cretes"] if x <= C3["L0"]])
n1 = len([x for x in C3["cretes"] if x <= C3["L1"]])
V.ok(n0 == 12 and n1 == 12 and C3["cretes"][-1] > C3["L1"] and proche(C3["L1"] / C3["lam"], 12.441, 1e-3)
     and proche(C3["L1"] / C3["lam"] / C3["dt"], f3, 1e-6), "c3 : figure à l'échelle, 12 crêtes, 12,44 λ en 10 ms")

V.titre("c4 : programme Python")
programme = re.search(r"```python\n(.*?)```", Q["c4"]["enonce"], re.S).group(1)
sortie = io.StringIO()
with contextlib.redirect_stdout(sortie):
    exec(programme, {})
lignes = sortie.getvalue().split("\n")[:-1]
V.ok(lignes == ["5 12", "15 37", "25 63"], f"c4 : le programme affiche {lignes}")
V.cle(Q["c4"], [c.strip("`") == lignes[-1] for c in Q["c4"]["choix"]])
V.ok(round(800 * 25 / 343) == 58 and round(800 * 343 / 368 - 800) == -54 and round(800 * 343 / 318) == 863,
     "c4 : distracteurs (approximation, éloignement, f_a)")
V.ok([round(x) for x in POINTS["c4"]["exact"]] == [12, 37, 63], "c4 : figure, mêmes points")

V.titre("c5 : précision")
C5 = POINTS["c5"]
r5 = 100 * C5["u"] / C5["df"]
V.ok(round(C5["df"], 1) == 5.0 and round(r5) == 20 and round(C5["vmin"], 2) == 0.40 and round(C5["vmax"], 2) == 0.60,
     f"c5 : Δf = {C5['df']:.2f} Hz, {r5:.1f} %")
V.saisies(Q["c5"], 20.0, tol=Q["c5"]["tolerance"])
V.ok(round(100 / 3430, 2) == 0.03, "c5 : distracteur 0,03 %")

# ====================================================================== épreuve
V.titre("Épreuve : le drone de livraison")
EX = POINTS["ex"]
fa, fe = EX["fa"], EX["fe"]
vE = VT * (fa - fe) / (fa + fe)
fE = fa * (VT - vE) / VT
V.ok(proche(vE, 14.0, 1e-12) and proche(fE, fe * (VT + vE) / VT, 1e-9) and proche(fE, 2 * fa * fe / (fa + fe), 1e-9),
     f"contexte : v_E = {vE:.3f} m/s, f_E = {fE:.3f} Hz (approche et éloignement d'accord)")
V.ok(proche(percu(fE, VT, vE), fa, 1e-9) and proche(percu(fE, VT, -vE), fe, 1e-9), "contexte : f_E et v_E redonnent 714 et 658 Hz")
V.ok(round(VT / fa, 3) == 0.480 and round(VT / fe, 3) == 0.521, "x1 : λ = 0,480 et 0,521 m")
X1 = POINTS["x1"]
V.ok(all(proche(X1["xa"][k] / EX["K1"], (k + 1) * VT / fa) for k in range(3)) and
     all(proche(-X1["xe"][k] / EX["K1"], (k + 1) * VT / fe) for k in range(3)), "x1 : crêtes à l'échelle devant et derrière")
V.cle(Q["x1"], [True, False, False, False])
V.ok(len(Q["x2"]["etapes"]) == 4, "x2 : 4 étapes")
V.saisies(Q["x3"], vE, tol=Q["x3"]["tolerance"])
V.ok(round(VT * 56 / 658, 1) == 29.2 and round(vE * 3.6, 1) == 50.4, "x3 : distracteurs (une seule fréquence, km/h)")
V.saisies(Q["x4"], fE, tol=Q["x4"]["tolerance"])
V.ok((fa + fe) / 2 == 686 and abs(686 - fE) > Q["x4"]["tolerance"], "x4 : la moyenne 686 Hz est refusée")
V.ok(round(fa - fE) == 29 and round(fE - fe) == 27, "x4 : décalages +29 et −27 Hz (figure)")
u = EX["dfR"] * C / (2 * EX["fR"])
V.saisies(Q["x5"], u, tol=Q["x5"]["tolerance"])
V.ok(round(u, 1) == 14.4 and round(2 * u, 1) == 28.8 and abs(u - vE) > Q["x5"]["tolerance"], f"x5 : u = {u:.3f} m/s ; 14,0 refusé")
V.cle(Q["x6"], [True, True, True, False, False])
V.ok(round(VT * 50 / 1370, 1) == 12.5, "x6 : arrondir à 710 et 660 Hz donne 12,5 m/s")
vE35 = EX["v35"] * (fa - fe) / (fa + fe)
V.saisies(Q["x7"], vE35, tol=Q["x7"]["tolerance"])
V.ok(round(100 * (u - vE) / u, 1) == 2.7 and round(100 * (u - vE35) / u, 1) == 0.2 and round(vE * 343 / 352, 1) == 13.6,
     "x7 : écarts au radar 2,7 % puis 0,2 % ; distracteur 13,6")
d1 = fE * vE35 / (EX["v35"] - vE35)
d2 = fE * 2 * vE35 / (EX["v35"] - 2 * vE35)
V.ok(round(d1, 1) == 29.1 and round(d2, 1) == 60.9 and round(2 * d1, 1) == 58.3, f"x8 : écarts {d1:.2f} et {d2:.2f} Hz")
V.vf(Q["x8"], proche(d2, 2 * d1, 1e-6))
V.ok(proche(POINTS["x8"]["d1"], d1) and proche(POINTS["x8"]["d2"], d2), "x8 : figure, mêmes points")

V.fin()
