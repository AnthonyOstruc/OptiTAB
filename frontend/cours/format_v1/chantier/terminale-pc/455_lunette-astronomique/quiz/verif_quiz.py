# -*- coding: utf-8 -*-
"""Vérifications du quiz « Lunette astronomique » (notion 455).

Toutes les réponses refaites par le calcul (vergence, relation de conjugaison, réglage afocal f'_1 + f'_2,
G = f'_1/f'_2, angle apparent G α, D², champ G α ≤ champ, cercle oculaire D/G, programme Python exécuté),
distracteurs reproduits, clés des QCM recalculées à partir des tracés (point de convergence dans le plan focal sur
le rayon central, faisceau de sortie parallèle à B1O2), figures relues (échelles, positions, rayons concourants),
énoncés sans vert, données absentes du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import contextlib
import io
import re
import sys
from math import atan, degrees, pi, radians, tan
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
POINTS = FM.POINTS


def proche(a, b, tol=1e-9):
    return abs(a - b) <= tol


V.titre("Structure")
V.structure()
V.ok(all("::: resultat" in q["explication"] for q in V.QUESTIONS), "chaque question a un résultat")
V.ok(all("::: attention Erreur fréquente" in q["explication"] for q in V.QUESTIONS),
     "chaque question signale une erreur fréquente")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_456.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_394.txt").read_text(encoding="utf-8")
V.ok(all(f"## {n}. {p}" in cours for n, p in zip(("I", "II", "III", "IV"), V.QUIZ["parties"])), "parties = titres du cours")
for mot in ("12{,}5", "10{,}5", "7{,}0\\ \\mathrm{cm}", "2{,}5\\ \\delta", "25\\ \\delta", "75/600", "150/600",
            "24\\ \\mathrm{mm}", "640", "1\\,500", "9{,}0 \\times 10^{-5}", "1{,}8 \\times 10^{-2}", "100/1\\,000",
            "oculaire de $4{,}5", "5{,}0\\ \\mathrm{mm}", "Pléiades", "1{,}19", "3{,}1 \\times 10^{-2}", "1{,}25",
            "80\\ \\delta", "64\\ \\mathrm{mm}", "2{,}0 \\times 10^{-4}", "9{,}6", "0{,}96", "Saturne", "anneaux",
            "club", "32\\ \\mathrm{cm}", "68^\\circ"):
    V.ok(mot not in cours and mot not in exos and mot not in fiche, f"donnée « {mot} » absente du cours, des exercices et de la fiche")
VERTS_STYLES = ("legV", "otGreen", "coteV")
for q in V.QUESTIONS:
    for nom in [q.get("figure")] + q.get("choix_figures", []):
        if nom:
            V.ok(not any(m in FIG[nom] for m in VERTS_STYLES), f"{q['id']} : figure « {nom} » sans aucun style vert")
V.ok(not any(m in FIG["ex_enonce"] for m in VERTS_STYLES), "épreuve : figure du contexte sans aucun style vert")

# ====================================================================== quiz 1
V.titre("a1 : vergence → distance focale")
fa1 = 1 / 12.5
V.ok(proche(fa1, 0.080) and proche(fa1 * 100, 8.0), f"a1 : f' = 1/12,5 = {fa1:.3f} m = {fa1 * 100:.1f} cm")
V.vf(Q["a1"], proche(fa1 * 100, 8.0))
V.ok(proche(POINTS["a1"]["fl"], 8.0 * FM.A1["k"]), "a1 : figure, F' à 8,0 cm à l'échelle")

V.titre("a2 : image d'une étoile dans le plan focal")
fl, ta = FM.A2["f"], tan(radians(FM.A2["a"]))
cibles = FM.a2_cibles()
verites = []
for nom in Q["a2"]["choix_figures"]:
    xc, yc = cibles[nom[-1]]
    dans_plan = proche(xc, fl)
    sur_central = proche(yc, -xc * ta)           # rayon passant par O, non dévié (lumière descendante)
    verites.append(dans_plan and sur_central)
V.cle(Q["a2"], verites)
V.ok(proche(cibles["b"][1], 0.0) and cibles["c"][0] > fl and cibles["d"][1] > 0,
     "a2 : distracteurs = convergence en F', au-delà du plan focal, au-dessus de l'axe")

V.titre("a3 : relation de conjugaison")
f3, oa = 7.0, -10.5
oap = 1 / (1 / f3 + 1 / oa)
gam = oap / oa
V.ok(proche(oap, 21.0) and proche(gam, -2.0), f"a3 : OA' = {oap:.2f} cm, γ = {gam:.2f}")
V.saisies(Q["a3"], 21, tol=0.2)
V.ok({"4.2", "-21", "-4.2"} <= set(Q["a3"]["refusees"]) and proche(1 / (1 / f3 + 1 / 10.5), 4.2)
     and proche(1 / (1 / oa - 1 / f3), -4.2), "a3 : distracteurs = signe de OA oublié (4,2), relation inversée (−4,2), −21")
P3 = POINTS["a3"]
kx, ky = FM.A3["kx"], FM.A3["ky"]
V.ok(proche(P3["xi"], 21 * kx) and proche(P3["yi"], -2 * 1.5 * ky), "a3 : image placée à 21 cm, deux fois plus grande, renversée")
# les trois rayons issus de B passent par B'
xa, h, xi, yi, flx = P3["xa"], P3["h"], P3["xi"], P3["yi"], P3["fl"]
r1 = h - h * xi / flx                               # parallèle puis par F'
r2 = h * xi / xa                                     # par O
r3 = h * (0 + flx) / (xa + flx)                      # par F : ordonnée sur la lentille, puis parallèle
V.ok(proche(r1, yi) and proche(r2, yi) and proche(r3, yi), "a3 : les trois rayons particuliers se coupent en B'")

V.titre("a4 : lunette afocale")
P4 = POINTS["a4"]
sorties = [y2 + P4["pente"] * 1.0 for y2 in P4["y2"]]
paralleles = len({round(P4["pente"], 12)}) == 1 and proche(P4["pente"], -P4["yb"] / P4["f2"])
verites = [proche(P4["x2"] - P4["f2"], P4["f1"]),      # F2 = F'1
           P4["f1"] < P4["f2"],                         # objectif de plus petite focale ?
           paralleles,                                  # faisceau parallèle en sortie
           P4["yb"] > 0,                                # image droite ? (lumière descendante : renversée si yb < 0)
           proche(P4["x2"], P4["f1"] - P4["f2"])]       # O1O2 = f'1 − f'2 ?
V.cle(Q["a4"], verites)

V.titre("a5 : monter une lunette afocale")
f1a, f2a = 100 / 2.5, 100 / 25
V.ok(proche(f1a, 40) and proche(f2a, 4.0) and proche(f1a + f2a, 44), "a5 : 40 cm + 4,0 cm = 44 cm")
V.saisies(Q["a5"], 44, tol=0.2)
V.ok(proche(f1a - f2a, 36) and proche(2.5 + 25, 27.5), "a5 : distracteurs 36 (différence) et 27,5 (vergences ajoutées)")
P5 = POINTS["a5"]
V.ok(proche(P5["f1"], 4.0) and proche(P5["f2"], 0.4) and proche(P5["x2"], 4.4), "a5 : figure à l'échelle 1 unité = 10 cm")
V.ok("44\\ \\mathrm{{cm}}" in FIG["a5_corrige"] or "44\\ \\mathrm{cm}" in FIG["a5_corrige"], "a5 : cote de 44 cm sur la figure")

# ====================================================================== quiz 2
V.titre("b1 : le diamètre ne change pas G")
G75, G150 = 600 / 24, 600 / 24
V.vf(Q["b1"], proche(G150, 2 * G75))
V.ok(proche(G75, 25) and proche((150 / 75) ** 2, 4), "b1 : G = 25 pour les deux ; lumière × 4")

V.titre("b2 : établir G")
e = Q["b2"]["etapes"]
V.ok(len(e) == 4 and "O_1" in e[0] and "triangle $O_1A_1B_1$" in e[1] and e[2].startswith("Ce même segment")
     and "rapport" in e[3], "b2 : ordre imposé par la logique (B1, puis tan α, puis « ce même segment », puis rapport)")
P = POINTS["b2"]
V.ok(proche(tan(radians(P["ap"])) / tan(radians(P["a"])), FM.B2["f1"] / FM.B2["f2"], 1e-9),
     "b2 : figure, tan α'/tan α = f'1/f'2 = 4")

V.titre("b3 : programme Python")
code = Q["b3"]["enonce"].split("```python")[1].split("```")[0]
tampon = io.StringIO()
with contextlib.redirect_stdout(tampon):
    exec(code, {})
lignes = tampon.getvalue().strip().splitlines()
V.ok(lignes == ["40 16.0 0.0014", "16 40.0 0.0036", "8 80.0 0.0072"], f"b3 : affichage {lignes}")
choix = [c.strip("`") for c in Q["b3"]["choix"]]
V.cle(Q["b3"], [c == lignes[-1] for c in choix])
V.ok(choix[3] == lignes[0], "b3 : distracteur = première ligne")

V.titre("b4 : lire G sur le schéma à l'échelle")
P = POINTS["b4"]
k = FM.B4["k"]
V.ok(proche(P["f1"] / k, 32) and proche(P["x2"] / k, 40), "b4 : convergence à 32 cm, oculaire à 40 cm (règle)")
Gb4 = P["f1"] / P["f2"]
V.ok(proche(Gb4, 4) and proche(P["pente"], 4 * P["ta"]), "b4 : G = 4 et tan α' = 4 tan α sur la figure")
V.saisies(Q["b4"], 4, tol=0.05)
V.ok(proche(40 / 8, 5) and "5" in Q["b4"]["refusees"], "b4 : distracteur 40/8 = 5 (longueur prise pour f'1)")

V.titre("b5 : oculaire pour Saturne")
Gmin = 1.8e-2 / 9.0e-5
f2max = 1500 / Gmin
V.ok(proche(Gmin, 200) and proche(f2max, 7.5), f"b5 : G ≥ {Gmin:.0f}, f'2 ≤ {f2max:.2f} mm")
V.saisies(Q["b5"], 7.5, tol=0.05)
V.ok(proche(POINTS["b5"]["x0"], 7.5) and proche(POINTS["b5"]["K"], 1500 * 9.0e-5 * 100), "b5 : courbe 13,5/f'2 et seuil croisé en 7,5 mm")

# ====================================================================== quiz 3
V.titre("c1 : grossissement maximal utile")
Gc1 = 1000 / 4.5
V.vf(Q["c1"], Gc1 > 2 * 100)
V.ok(round(Gc1) == 222 and proche(POINTS["c1"]["G"], Gc1), "c1 : G ≈ 222 > 200, placé sur la figure")

V.titre("c2 : fiche technique")
V.ok(len(Q["c2"]["gauche"]) == 4 and "Le grossissement" in Q["c2"]["droite"][1] and "cercle oculaire" in Q["c2"]["droite"][3],
     "c2 : appariements (D → lumière, f'1/f'2 → G, champ → ciel, D/G → cercle oculaire)")

V.titre("c3 : lumière collectée")
V.ok(proche((100 / 5.0) ** 2, 400) and POINTS["c3"]["n"] == 20, "c3 : (100/5,0)² = 400 ; 20 pupilles sur la figure")
V.saisies(Q["c3"], 400, tol=4)

V.titre("c4 : les Pléiades en entier")
champ = radians(68)
V.ok(proche(champ, 1.19, 0.005), f"c4 : 68° = {champ:.4f} rad ≈ 1,19 rad")
f2s = [int(re.search(r"\$(\d+)\\", c).group(1)) for c in Q["c4"]["choix"]]
ok_f = [f for f in f2s if 1000 / f * 3.1e-2 <= 1.19]
meilleur = min(ok_f)
V.cle(Q["c4"], [f == meilleur for f in f2s])
V.ok(meilleur == 30 and sorted(ok_f) == [30, 40], "c4 : 40 et 30 mm conviennent, 30 mm grossit le plus")
V.ok(min(f for f in f2s if 1000 / f * 3.1e-2 <= 68) == 9, "c4 : distracteur « champ en degrés » → 9 mm")
V.ok([d[0] for d in POINTS["c4"] if d[2] <= 1.19] == [40, 30], "c4 : figure, amas entier pour 40 et 30 mm seulement")

V.titre("c5 : cercle oculaire et pupille")
f2c5 = 5.0 * 1000 / 100
V.ok(proche(f2c5, 50) and proche(POINTS["c5"]["f2max"], 50), "c5 : f'2 ≤ d f'1/D = 50 mm")
V.saisies(Q["c5"], 50, tol=0.2)
V.ok(proche(100 / (1000 / 50), 5.0), "c5 : contrôle, d = 5,0 mm avec l'oculaire de 50 mm")

# ====================================================================== épreuve de synthèse
V.titre("x1 : objectif et distance")
fA, fB = 100 / 1.25, 100 / 80
V.ok(proche(fA, 80) and proche(fB, 1.25) and proche(fA + fB, 81.25), "x1 : 80 cm + 1,25 cm = 81,25 cm")
verites = []
for c in Q["x1"]["choix"]:
    obj = "A" if "$L_{\\mathrm{A}}$ ;" in c else "B"
    dist = float(re.search(r"à \$(\d+(?:\{,\}\d+)?)", c).group(1).replace("{,}", "."))
    verites.append(obj == ("A" if fA > fB else "B") and proche(dist, fA + fB))
V.cle(Q["x1"], verites)

V.titre("x2 : faisceau de sortie")
verites = []
for nom in Q["x2"]["choix_figures"]:
    d = POINTS[nom]
    verites.append(d["pente"] is not None and proche(d["pente"], -d["yb"] / d["f2"]))
V.cle(Q["x2"], verites)
V.ok(POINTS["x2_a"]["yb"] < 0 and POINTS["x2_a"]["pente"] > POINTS["x2_a"]["ta"], "x2 : image renversée et α' > α")

V.titre("x3 : grossissement")
G = fA / fB
V.ok(proche(G, 64), "x3 : G = 80/1,25 = 64")
V.saisies(Q["x3"], 64, tol=0.2)
V.ok(proche((fA + fB) / fB, 65) and proche(80 / 12.5, 6.4), "x3 : distracteurs 65 (longueur) et 6,4 (unités mélangées)")

V.titre("x4 : anneaux de Saturne")
ap = degrees(G * 2.0e-4)
V.ok(proche(ap, 0.7334, 1e-4), f"x4 : α' = {G * 2e-4:.4f} rad = {ap:.4f}°")
V.saisies(Q["x4"], ap, tol=0.01)
V.ok(POINTS["x4"]["ra"] > POINTS["x4"]["rl"] and proche(POINTS["x4"]["lune"], degrees(9.6e-3)),
     "x4 : figure, anneaux plus grands que la Lune à l'œil nu (0,73° > 0,55°)")

V.titre("x5 : cercle oculaire")
V.saisies(Q["x5"], 64 / G, tol=0.05)

V.titre("x6 : filtre solaire")
V.vf(Q["x6"], False)
V.ok("devant l’objectif" in FIG["x6_corrige"] and "devant l'objectif" not in Q["x6"]["enonce"], "x6 : figure, filtre devant l'objectif")

V.titre("x7 : la Lune en entier")
Gmax = 0.96 / 9.6e-3
f2min = 800 / Gmax
V.ok(proche(Gmax, 100) and proche(f2min, 8.0), f"x7 : G ≤ {Gmax:.0f}, f'2 ≥ {f2min:.1f} mm")
V.saisies(Q["x7"], 8.0, tol=0.05)
V.ok([round(d[2], 3) for d in POINTS["x7"]] == [0.614, 0.96, 1.536], "x7 : figure, Gα = 0,61 ; 0,96 ; 1,54 rad")

V.titre("x8 : oculaire de 5,0 mm")
G5 = 800 / 5.0
d5 = 64 / G5
nouvelle = 80 + 0.5
verites = [G5 > 2 * 64, proche(d5, 0.40), 0.96 / G5 < 0.96 / G, False, nouvelle > fA + fB]
V.cle(Q["x8"], verites)
V.ok(proche(fA + fB - nouvelle, 0.75), "x8 : O1O2 passe de 81,25 à 80,50 cm (rapprocher de 7,5 mm)")

V.fin()
