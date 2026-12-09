# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés sur les périmètres et les aires (6e) ».

    python -X utf8 contenu/exercices-corriges/perimetres-aires-6e/verifier.py

1. Recalcule chaque nombre de l'énoncé, du corrigé et de la FAQ, et contrôle
   qu'il est bien écrit dans formulaire.md (arrondis compris).
2. Contrôle les schémas : chaque figure de la page est dessinée par
   figures.py, proportions des plans, largeur des images, textes de
   remplacement.
3. Compare l'outil « Aire et périmètre sur quadrillage »
   (scripts/ressources/outils/quadrillage.js, exécuté par Node) à un calcul
   indépendant sur des milliers de figures, et vérifie les bornes annoncées
   (plus petit et plus grand périmètre) sur TOUTES les figures d'au plus
   9 carreaux.
"""
import importlib.util
import json
import math
import random
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image

ICI = Path(__file__).resolve().parent
FRONT = ICI.parents[2]
TEXTE = (ICI / "formulaire.md").read_text(encoding="utf-8")
INFO = json.loads(TEXTE.split("---")[1])
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
erreurs = []
controles = 0


def ok(cond, quoi):
    global controles
    controles += 1
    if not cond:
        erreurs.append(quoi)


def tex(v, dec=None):
    """18.6 → « 18{,}6 » ; 100000 → « 100\\,000 » (écriture de la page)."""
    if dec is not None:
        v = round(v, dec)
        s = f"{v:.{dec}f}"
    else:
        s = f"{v:.10f}".rstrip("0").rstrip(".")
    ent, _, frac = s.partition(".")
    if len(ent) > 4:
        ent = ent[:-3] + "\\," + ent[-3:]
    return ent + ("{,}" + frac if frac else "")


def ecrit(fragment, quoi):
    ok(fragment in TEXTE, f"absent de formulaire.md : {quoi} ({fragment})")


def egal(a, b, quoi):
    ok(abs(a - b) < 1e-9, f"{quoi} : {a} ≠ {b}")


def arrondi_net(v, dec, quoi):
    """L'arrondi demandé ne doit pas tomber sur un « 5 » ambigu."""
    r = v * 10 ** dec
    ok(abs(r - math.floor(r) - 0.5) > 0.02, f"{quoi} : {v} est trop près d'un arrondi ambigu")


PI = math.pi

# ---------------------------------------------------------------- Exercice 1
egal(2 * (7.5 + 4), 23, "Ex1 rectangle")
ecrit("2 \\times (7{,}5 + 4) = 2 \\times 11{,}5 = 23", "Ex1 rectangle")
egal(4 * 6.2, 24.8, "Ex1 carré")
ecrit("4 \\times 6{,}2 = 24{,}8", "Ex1 carré")
ok(24.8 > 23, "Ex1 : le carré doit avoir le plus grand périmètre")
egal(2 * 7.5 + 4, 19, "Ex1 erreur parenthèses")
ecrit("2 \\times 7{,}5 + 4 = 19", "Ex1 erreur")
egal(30 / 2 - 9, 6, "Ex1 largeur")
egal(2 * (9 + 6), 30, "Ex1 vérification")
ecrit("\\ell = 15 - 9 = 6", "Ex1 largeur")
ecrit("30 - 9 = 21", "Ex1 erreur")
egal(2 * (12.5 + 8), 41, "Ex1 jardin")
ecrit("2 \\times (12{,}5 + 8) = 2 \\times 20{,}5 = 41", "Ex1 jardin")
egal(41 - 1.5, 39.5, "Ex1 grillage")
ok(math.ceil(39.5 / 10) == 4 and 3 * 10 < 39.5 <= 4 * 10, "Ex1 rouleaux")
ecrit("donc $4$ rouleaux", "Ex1 rouleaux")
ecrit("3{,}95", "Ex1 erreur rouleaux")

# ---------------------------------------------------------------- Exercice 2
egal(round(2 * PI * 4, 2), 25.13, "Ex2 cercle")
ecrit("8 \\times \\pi \\approx 25{,}13", "Ex2 cercle")
egal(8 * 3.14, 25.12, "Ex2 avec 3,14")
ok(round(8 * 3.14, 1) == round(8 * PI, 1) == 25.1, "Ex2 même arrondi au dixième")
ecrit("environ $25{,}1$ cm", "Ex2 cercle")
ok(round(PI * 4, 1) == 12.6, "Ex2 erreur rayon")
ecrit("\\pi \\times 4 \\approx 12{,}6", "Ex2 erreur")
roue = PI * 70
ok(round(roue, 1) == 219.9, "Ex2 roue")
arrondi_net(roue, 1, "Ex2 roue")
ecrit("\\pi \\times 70 \\approx 219{,}9", "Ex2 roue")
ok(round(roue / 100, 1) == 2.2, "Ex2 roue en m")
ok(3 < roue / 70 < 3.2, "Ex2 « un peu plus de 3 fois »")
tours = 100000 / roue
ok(round(tours, 1) == 454.7, "Ex2 tours")
ok(454 * roue < 100000 <= 455 * roue, "Ex2 455 tours")
ecrit("100\\,000 \\div (\\pi \\times 70) \\approx 454{,}7", "Ex2 tours")
ecrit("faire $455$ tours", "Ex2 tours")
ok(round(157 / PI, 2) == 49.97, "Ex2 tronc")
ecrit("157 \\div \\pi \\approx 49{,}97", "Ex2 tronc")
ok(450 < 157 * PI < 500, "Ex2 erreur « près de 5 m »")

# ---------------------------------------------------------------- Schémas (figures.py) et mesures sur quadrillage
spec = importlib.util.spec_from_file_location("figures_6e", ICI / "figures" / "figures.py")
FIG = importlib.util.module_from_spec(spec)
spec.loader.exec_module(FIG)
ok(set(FIG.FIGURES) == {f["nom"] for f in INFO["figures"]}, "figures.py et les figures de la page ne correspondent pas")


def mesures(cases):
    """Aire, périmètre (côtés libres), morceaux, trous — calcul indépendant de l'outil."""
    s = set(cases)
    aire = len(s)
    per = sum((x + dx, y + dy) not in s for (x, y) in s for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
    morceaux, vu = 0, set()
    for c in s:
        if c in vu:
            continue
        morceaux += 1
        pile = [c]
        vu.add(c)
        while pile:
            x, y = pile.pop()
            for v in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if v in s and v not in vu:
                    vu.add(v)
                    pile.append(v)
    if s:
        x0, x1 = min(x for x, _ in s) - 1, max(x for x, _ in s) + 1
        y0, y1 = min(y for _, y in s) - 1, max(y for _, y in s) + 1
    else:
        x0 = x1 = y0 = y1 = 0
    dehors, pile = {(x0, y0)}, [(x0, y0)]
    while pile:
        x, y = pile.pop()
        for v in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if x0 <= v[0] <= x1 and y0 <= v[1] <= y1 and v not in s and v not in dehors:
                dehors.add(v)
                pile.append(v)
    trous = sum((x, y) not in s and (x, y) not in dehors for x in range(x0, x1 + 1) for y in range(y0, y1 + 1))
    return aire, per, morceaux, trous


src = (ICI / "figures" / "figures.py").read_text(encoding="utf-8")
# ---------------------------------------------------------------- Exercice 3
egal(8 * 5.5, 44, "Ex3 rectangle")
egal(7 * 7, 49, "Ex3 carré")
ecrit("$8 \\times 5{,}5 = 44$", "Ex3")
ecrit("$7 \\times 7 = 49$", "Ex3")
ecrit("$7 \\times 4 = 28$", "Ex3 erreur")
egal(4.2 * 3.5, 14.7, "Ex3 chambre")
egal(14.7 / 2, 7.35, "Ex3 paquets")
ok(7 * 2 < 14.7 <= 8 * 2, "Ex3 8 paquets")
ecrit("4{,}2 \\times 3{,}5 = 14{,}7", "Ex3 chambre")
ecrit("14{,}7 \\div 2 = 7{,}35", "Ex3 paquets")
ecrit("$8$ paquets de parquet", "Ex3 paquets")
egal(4.2 + 3.5, 7.7, "Ex3 erreur")
egal(3 * 100, 300, "Ex3 m² → dm²")
egal(2500 / 100, 25, "Ex3 cm² → dm²")
egal(44 / 100, 0.44, "Ex3 cm² → dm²")
for frag in ("= 300 \\text{ dm}^2", "= 25 \\text{ dm}^2", "= 0{,}44 \\text{ dm}^2"):
    ecrit(frag, "Ex3 conversions")
ok(math.isqrt(36) ** 2 == 36 and math.isqrt(36) == 6, "Ex3 côté")
egal((36 / 4) ** 2, 81, "Ex3 erreur")
ecrit("$9 \\times 9 = 81$ cm²", "Ex3 erreur")

# ---------------------------------------------------------------- Exercice 4
egal(2 * (24 + 15), 78, "Ex4 périmètre")
egal(78 - 3, 75, "Ex4 clôture")
ecrit("2 \\times (24 + 15) = 2 \\times 39 = 78", "Ex4")
ecrit("$78 - 3 = 75$ m", "Ex4")
egal(24 * 15 - 36, 324, "Ex4 gazon")
ecrit("24 \\times 15 - 6 \\times 6 = 360 - 36 = 324", "Ex4")
egal(324 / 50, 6.48, "Ex4 sacs")
ok(6 * 50 < 324 <= 7 * 50, "Ex4 7 sacs")
ecrit("324 \\div 50 = 6{,}48", "Ex4")
egal(4 * 6, 24, "Ex4 planches")
egal(48 * 30, 1440, "Ex4 agrandi")
egal(4 * 360, 1440, "Ex4 fois 4")
egal(2 * (48 + 30), 156, "Ex4 périmètre agrandi")
egal(2 * 78, 156, "Ex4 périmètre double")
ecrit("48 \\times 30 = 1\\,440", "Ex4")
ecrit("1\\,440 = 4 \\times 360", "Ex4")
ecrit("2 \\times (48 + 30) = 156", "Ex4")
ok("L, H, p = 24 * s, 15 * s, 6 * s" in src and "x0p, porte = 17 * s, 3 * s" in src, "Ex4 : proportions du plan")
ok(17 + 3 <= 24, "Ex4 : portail dans le côté")

# ---------------------------------------------------------------- Schémas : proportions des plans
ok("L, H, porte, x0p = 12.5 * s, 8 * s, 1.5 * s, 7.0 * s" in src, "Ex1 : proportions du jardin")
# ---------------------------------------------------------------- Référencement et forme de la page
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
figs = INFO["figures"]
appels = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", CORPS)]
ok(sorted(appels) == list(range(1, len(figs))), f"appels d'images {sorted(appels)} pour {len(figs)} figures")
ok(figs[-1].get("carte") and figs[-1]["nom"] == INFO["vignette"], "la carte doit être la dernière figure")
for f in figs:
    ok(len(f["alt"]) >= 15, f"alt trop court : {f['nom']}")
    png = ICI / "figures" / "images" / (f["nom"] + ".png")
    ok(png.exists(), f"image manquante : {png.name}")
    if png.exists():
        with Image.open(png) as im:
            ok(im.width <= 900, f"{png.name} : {im.width} px de large")
    ok(f'"{f["nom"]}":' in src, f"figure absente de figures.py : {f['nom']}")
ok("brevet" not in TEXTE.lower(), "« brevet » interdit en 6e")
ok("sweelco" not in TEXTE.lower(), "nom interdit")
nb_ex = len(re.findall(r"^## Exercice \d+ :", CORPS, re.M))
ok(nb_ex == 4, f"{nb_ex} exercices")
ok(re.search(r"## Exercice 4 :.*\n\n\*[^*]*· Synthèse ·", CORPS) is not None, "le dernier exercice doit être une « Synthèse »")
for bloc in CORPS.split("[CORRECTION]")[1:]:
    corr = bloc.split("[FIN_CORRECTION]")[0]
    for q in re.split(r"^#### ", corr, flags=re.M)[1:]:
        titre = q.splitlines()[0]
        for boite in ("::: methode", "::: etape", "::: resultat", "::: attention Erreur fréquente"):
            ok(boite in q, f"« {titre} » : il manque {boite}")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 1, "marqueurs ABONNEMENT / OUTIL")
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l’exercice 2")
ok(CORPS.index("## Exercice 3") < CORPS.index("[OUTIL]") < CORPS.index("## Exercice 4"), "outil après l’exercice 3")
for chemin in INFO["liees"]:
    ok((FRONT / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
# FAQ
faq = " ".join(r for _, r in INFO["faq"])
for frag in ("périmètre de 14 cm et une aire de 12 cm²", "2 × 11,5 = 23 cm", "4 × 6,2 = 24,8 cm", "π × 70 ≈ 219,9 cm",
             "44 cm²", "49 m²", "48 − 6 = 42 m²", "32 + 10", "3 m² = 300 dm²", "2 500 cm² = 25 dm²", "1 m² = 10 000 cm²"):
    ok(frag in faq, f"FAQ : {frag}")

# ---------------------------------------------------------------- L'outil, comparé au calcul indépendant
HARNAIS = r"""
const fs = require('fs'), vm = require('vm')
const bac = { window: {} }
vm.createContext(bac)
vm.runInContext(fs.readFileSync(process.argv[1], 'utf8'), bac)
const Q = bac.window.OTQuadrillage
const cas = JSON.parse(fs.readFileSync(0, 'utf8'))
const out = cas.map((c) => {
  const r = Q.calculer(c)
  return { aire: r.aire, perimetre: r.perimetre, morceaux: r.morceaux, trous: r.trous, min: r.min, max: r.max,
           html: Q.resultatHtml(r), txt: Q.resultatTxt(r), bords: Object.keys(r.bords).length }
})
process.stdout.write(JSON.stringify({ out, cols: Q.COLS, lignes: Q.LIGNES, exemples: Q.EXEMPLES }))
"""


def outil(cas):
    r = subprocess.run(["node", "-e", HARNAIS, str(FRONT / "scripts" / "ressources" / "outils" / "quadrillage.js")],
                       input=json.dumps(cas), capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        print(r.stderr)
        sys.exit(1)
    return json.loads(r.stdout)


COLS, LIGNES = 10, 8
rnd = random.Random(20261207)


def croissance(n):
    """Une figure d'un seul morceau de n carreaux, tirée au hasard dans le quadrillage."""
    s = {(rnd.randrange(COLS), rnd.randrange(LIGNES))}
    while len(s) < n:
        x, y = rnd.choice(sorted(s))
        dx, dy = rnd.choice(((1, 0), (-1, 0), (0, 1), (0, -1)))
        if 0 <= x + dx < COLS and 0 <= y + dy < LIGNES:
            s.add((x + dx, y + dy))
    return s


figures = []
for _ in range(1500):
    d = rnd.random()
    figures.append({(x, y) for x in range(COLS) for y in range(LIGNES) if rnd.random() < d * 0.9})
for _ in range(2500):
    figures.append(croissance(rnd.randint(1, 40)))
figures.append(set())
figures.append({(x, y) for x in range(COLS) for y in range(LIGNES)})
figures.append({(x, y) for x in range(1, 6) for y in range(1, 6)} - {(3, 3)})            # un trou
figures.append({(x, y) for x in range(1, 8) for y in range(1, 6)} - {(2, 2), (5, 3)})    # deux trous


def en_cles(s):
    return [f"{x},{y}" for (x, y) in sorted(s)]


res = outil([en_cles(s) for s in figures])
ok(res["cols"] == COLS and res["lignes"] == LIGNES, "taille du quadrillage")
for s, r in zip(figures, res["out"]):
    a, p, m, t = mesures(s)
    ok((r["aire"], r["perimetre"], r["morceaux"], r["trous"]) == (a, p, m, t),
       f"outil : {sorted(s)[:6]}… donne {(r['aire'], r['perimetre'], r['morceaux'], r['trous'])} au lieu de {(a, p, m, t)}")
    ok(r["bords"] == a, "outil : bords de chaque case")
    if a:
        ok(r["min"] == 2 * math.ceil(2 * math.sqrt(a) - 1e-9) and r["max"] == 2 * a + 2, f"outil : bornes pour {a} carreaux")
        if m == 1 and t == 0:
            ok(r["min"] <= p <= r["max"], f"outil : périmètre {p} hors de [{r['min']} ; {r['max']}]")
        ok(f"<strong>{a} carreau" in r["html"] and f"<strong>{p} côté" in r["html"], "outil : affichage")
        ok(r["txt"] == f"Aire : {a} carreaux. Périmètre : {p} côtés de carreau.", "outil : annonce")
    else:
        ok("Cliquez" in r["html"], "outil : quadrillage vide")
    ok("NaN" not in r["html"] and "undefined" not in r["html"], "outil : NaN ou undefined affiché")
    ok("carreaus" not in r["html"], "outil : faute « carreaus »")

ex = {lib: [tuple(map(int, k.split(","))) for k in cases] for lib, cases in res["exemples"]}
# les exemples de l'outil : même aire de 12 carreaux, périmètres de 14, 16 et 26 côtés (une seule pièce, sans trou)
for lib, attendu in (("Rectangle 4 × 3", (12, 14, 1, 0)), ("Escalier", (12, 16, 1, 0)), ("Peigne", (12, 26, 1, 0)),
                     ("Rectangle 6 × 2", (12, 16, 1, 0)), ("Carré 3 × 3", (9, 12, 1, 0))):
    ok(mesures(ex[lib]) == attendu, f"exemple {lib} : {mesures(ex[lib])} au lieu de {attendu}")
for lib, cases in ex.items():
    ok(all(0 <= x < COLS and 0 <= y < LIGNES for x, y in cases), f"exemple {lib} hors du quadrillage")
    ok(len(set(cases)) == len(cases), f"exemple {lib} : case en double")

# bornes annoncées : vraies sur TOUTES les figures d'un seul morceau d'au plus 9 carreaux
fixes = {frozenset([(0, 0)])}
for n in range(1, 10):
    if n > 1:
        suivantes = set()
        for f in fixes:
            for (x, y) in f:
                for v in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if v not in f:
                        g = f | {v}
                        x0, y0 = min(a for a, _ in g), min(b for _, b in g)
                        suivantes.add(frozenset((a - x0, b - y0) for a, b in g))
        fixes = suivantes
    sans_trou = [f for f in fixes if mesures(f)[3] == 0]
    pers = {mesures(f)[1] for f in sans_trou}
    ok(min(pers) == 2 * math.ceil(2 * math.sqrt(n) - 1e-9), f"{n} carreaux : plus petit périmètre {min(pers)}")
    ok(max(pers) == 2 * n + 2, f"{n} carreaux : plus grand périmètre {max(pers)}")
    ok(len(fixes) == [1, 2, 6, 19, 63, 216, 760, 2725, 9910][n - 1], f"{n} carreaux : {len(fixes)} figures")

# ---------------------------------------------------------------- Bilan
if erreurs:
    print(f"{len(erreurs)} ERREUR(S) sur {controles} contrôles :")
    for e in erreurs[:40]:
        print(" -", e)
    sys.exit(1)
print(f"{controles} contrôles, 0 erreur.")
