# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Les signaux lumineux » (physique-chimie 3e, notion 532).

Chaque clé est recalculée ou relue dans le cours : sources primaires et objets diffusants, trajet de la lumière
jusqu'à l'œil, propagation rectiligne (vide compris), ombres et éclipses, c = 3,0 × 10⁸ m/s, t = d / c,
conversions (ms, µs, ns), année-lumière, couleur d'un objet, ondes électromagnétiques, usages, écho radar
d = c × t / 2, fibre optique (200 000 km/s dans le verre). Épreuve : la route de nuit.
Structure, parties, niveaux, vrai-faux, schémas d'énoncé sans vert et sans réponse, largeurs, données absentes
du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, MF = V.Q, V.FIGM
FIG = MF.FIGURES
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]


def norm(t):
    return t.replace(" ", " ").replace(" ", " ")


COURS = norm((DOSSIER / "cours_534.txt").read_text(encoding="utf-8"))
SOURCES = norm("".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_534.txt", "exercices.txt", "fiche_472.txt")))


def absent(tok):
    """Donnée absente des sources (un nombre n'est pas confondu avec un autre : 0,4 ≠ 0,40, 14 ≠ 0,14)."""
    motif = re.escape(tok)
    if tok[0].isdigit():
        motif = r"(?<![0-9}{])(?<!\\,)(?<!\{,\})" + motif
    if tok[-1].isdigit():
        motif += r"(?![0-9]|\{,\}[0-9]|\\,[0-9])"
    return re.search(motif, SOURCES) is None


def dans_cours(*morceaux):
    return all(norm(m) in COURS for m in morceaux)


fr = MF.fr


def num(t):
    return float(t.replace(",", ".").replace(" ", ""))


def proche(a, b, tol=1e-9):
    return abs(a - b) <= tol * max(1.0, abs(b))


C, CV, VS, AL = MF.C, MF.C_VERRE, MF.V_SON, MF.AL
ENONCES = {"a5"}
UNITES = {"µs": 1e-6, "ms": 1e-3, "s": 1.0, "min": 60.0}


def duree(txt):
    """« $13$ min $20$ s » → 800 s."""
    total = 0.0
    for v, u in re.findall(r"\$([0-9{},\\ ]+)\$ (µs|ms|min|s)", txt):
        total += num(v.replace("{,}", ",").replace("\\,", "")) * UNITES[u]
    return total


V.titre("Structure")
V.structure()
PP = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [PP[0:2], PP[2:3], PP[3:5]], "quiz 1 : I-II ; quiz 2 : III ; quiz 3 : IV-V")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for b in V.QUIZ["quiz"][:3] for q in b["questions"]] == list("DDEEA" "DEEEA" "DEEEA"), "niveaux : D D E E A, puis D E E E A (×2)")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["parties"] == PP and [q["partie"] for q in EXO["questions"]] == [PP[0], PP[1], PP[2], PP[2], PP[3], PP[3], PP[4], PP[4]],
     "épreuve : les cinq parties dans l'ordre")
V.ok(EXO["duree"] <= 30 and EXO.get("contexte_figure") == "x_contexte", "épreuve : 30 minutes au plus, schéma de contexte")
ROM = ("I", "II", "III", "IV", "V")
V.ok(len(PP) == 5 and all(f"## {r}. {p}\n" in COURS for r, p in zip(ROM, PP)), "parties = titres des cinq sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"].split("\n")[0] for q in V.QUESTIONS), "chaque correction renvoie à son schéma dès l'étape 1")
V.ok(all(q.get("figure_corrige") == q["id"] + "_corrige" and q["id"] + "_corrige" in FIG for q in V.QUESTIONS), "un schéma par correction")
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == ENONCES, f"schéma d'énoncé là où il y a un montage à lire : {sorted(ENONCES)}")
V.ok(all(q["figure"] == q["id"] + "_enonce" and "(figure)" in q["enonce"] for q in V.QUESTIONS if q.get("figure")), "chaque énoncé à schéma y renvoie")
V.ok(not any("(figure)" in q["enonce"] for q in V.QUESTIONS if not q.get("figure")), "aucun énoncé sans schéma n'y renvoie")
V.ok(all("otGreen" not in FIG[q["figure"]] and "green" not in FIG[q["figure"]] for q in V.QUESTIONS if q.get("figure")),
     "schémas d'énoncé sans vert (aucune réponse)")
V.ok("ray(" not in FIG["a5_enonce"] and "rayon]" not in FIG["a5_enonce"] and "otInk!70] (5.400" not in FIG["a5_enonce"], "a5 : ni rayons ni ombre dans l'énoncé")
V.ok("(figure)" in EXO["contexte"] and "otGreen" not in FIG["x_contexte"] and "green" not in FIG["x_contexte"], "contexte : renvoie au schéma, sans vert")
V.ok(all("otGreen" in FIG[q["id"] + "_corrige"] for q in V.QUESTIONS), "chaque schéma de correction porte la réponse en vert")
V.ok("green" not in MF.PREAMBULE_EXTRA.replace("otGreenDark", ""), "styles : légendes sans vert (vert réservé aux réponses)")
V.ok("allerQ/.style={red" in MF.PREAMBULE_EXTRA and "retourQ/.style={blue" in MF.PREAMBULE_EXTRA, "aller en rouge, écho en bleu")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
V.ok({q["type"] for q in V.QUESTIONS} == {"qcm", "vf", "saisie", "multi", "associer", "ordre"}, "les six types de questions")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        V.ok(re.search(r"::: resultat\nVraies : ", q["explication"]) is not None, f"{q['id']} : résultat « Vraies : … »")
V.ok(not any("brevet" in (q["enonce"] + q["explication"]) for q in V.QUESTIONS) and "brevet" not in EXO["contexte"], "jamais le mot « brevet »")
V.ok(not any(re.search(r"(premi|deuxi|troisi|derni)[eè]re? (proposition|réponse|affirmation)", q["explication"]) for q in V.QUESTIONS),
     "aucune correction ne désigne un choix par sa place")

V.titre("Largeurs (téléphone)")
from PIL import Image  # noqa: E402
IMG = Path(__file__).resolve().parent / "figures" / "images"
larg = {n: Image.open(IMG / (n + ".png")).size[0] for n in FIG}
V.ok(max(larg.values()) <= 730, f"les {len(FIG)} images font au plus 730 px de large (max {max(larg.values())} px)")

V.titre("Données")
for mot in ("guirlande", "Jupiter", "Léna", "Jade", "chat", "3\\,000", "0{,}01", "Vénus est", "1{,}08", "360", "4\\,500", "1{,}2", "2{,}4",
            "Sirius", "8{,}6", "8{,}2", "tomate", "poussins", "aquarium", "poignet", "0{,}12", "18", "120", "0{,}6", "0{,}4",
            "Sacha", "cycliste", "54", "180", "0{,}16", "klaxon", "chevreuil", "camion", "0{,}3", "45"):
    V.ok(absent(mot), f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(not absent("2{,}56") and not absent("384\\,000") and not absent("3{,}84"), "contrôle du balayage : « 2,56 », « 384 000 », « 3,84 » bien trouvés")

# ================================================================== quiz 1
V.titre("Quiz 1 : sources, vision, propagation")
V.ok(dans_cours("Une **source primaire** de lumière produit elle-même la lumière qu’elle émet"), "cours : source primaire")
V.cle(Q["a1"], [c.startswith("Une guirlande lumineuse allumée") for c in Q["a1"]["choix"]])
V.ok(dans_cours("Elle se propage aussi dans le **vide**"), "cours : la lumière se propage dans le vide")
V.vf(Q["a2"], False)
V.ok(dans_cours("On voit un objet lorsque de la lumière issue de cet objet **entre dans l’œil**",
                "renvoie dans toutes les directions une partie de la lumière qu’il reçoit"), "cours : vision et diffusion")
V.ok(Q["a3"]["etapes"][0].startswith("La lampe") and Q["a3"]["etapes"][-1].endswith("l’œil de Léna."), "a3 : de la lampe à l’œil")
V.ok(dans_cours("Une éclipse de Soleil se produit quand la Lune passe entre le Soleil et la Terre"), "cours : éclipse de Soleil")
V.cle(Q["a4"], [c.startswith("La Lune est entre le Soleil et la Terre") for c in Q["a4"]["choix"]])
xs, rs, xl, rl, xt, rt = 0.0, 0.55, 3.2, 0.22, 5.4, 0.5
ya = rs + (rl - rs) / (xl - xs) * (xt - rt - xs)
V.ok(0 < ya < rt and f"{ya:.3f}" in FIG["a4_corrige"], "a4 : cône d'ombre de la Lune calculé, il atteint la Terre")
yh = MF.YS + (MF.YH - MF.YS) / (MF.XO - MF.XS) * (MF.XE - MF.XS)
yb = MF.YS + (MF.YB - MF.YS) / (MF.XO - MF.XS) * (MF.XE - MF.XS)
V.ok(-0.8 < yb < yh < 2.8 and f"{yh:.3f}" in FIG["a5_corrige"] and f"{yb:.3f}" in FIG["a5_corrige"], "a5 : ombre limitée par les rayons qui frôlent la silhouette, dans le drap")
V.ok(dans_cours("Les bords de l’ombre portée sont donnés par les rayons qui passent juste au bord de l’objet."), "cours : bords de l'ombre portée")
c5a = Q["a5"]["choix"]
gr_pres = (MF.XE - MF.XS) / (MF.XO - MF.XS)
gr_loin = (MF.XE - MF.XS) / (MF.XO + 1.5 - MF.XS)
V.cle(Q["a5"], ["ombre portée" in c5a[0], "verre transparent" in c5a[1] and False, "frôlent" in c5a[2],
                "rapprochant la silhouette du drap" in c5a[3] and gr_loin > gr_pres, "ligne droite" in c5a[4]])

# ================================================================== quiz 2
V.titre("Quiz 2 : la vitesse de la lumière")
V.ok(dans_cours("$$c \\approx 300\\,000 \\text{ km/s} = 3{,}0 \\times 10^{8} \\text{ m/s}$$"), "cours : c ≈ 3,0 × 10⁸ m/s")
V.cle(Q["b1"], [c == "$3{,}0 \\times 10^{8}$ m/s" for c in Q["b1"]["choix"]])
d2 = C * MF.B2["t"]
V.vf(Q["b2"], proche(d2, 3e6))
V.saisies(Q["b3"], round(MF.B3["d"] / C, 6))
V.ok([num(r) for r in Q["b3"]["refusees"]] == [round(2 * MF.B3["d"] / C, 6), round(MF.B3["d"] / C / 100, 6), round(MF.B3["d"] / C / 1000, 6)],
     "b3 : refusées, aller-retour, erreurs d'exposant")
V.ok(1.0e11 < MF.B3["d"] < 1.1e11, "réalisme : Vénus à 108 millions de km du Soleil")
V.ok(Q["b4"]["gauche"] == [t for t, _, _ in MF.B4] and Q["b4"]["droite"] == [dur for _, _, dur in MF.B4], "b4 : énoncé = données du schéma")
V.ok(all(proche(duree(dur), d / C, 1e-6) for _, d, dur in MF.B4) and len({dur for _, _, dur in MF.B4}) == 4, "b4 : durées recalculées (t = d / c)")
V.ok(dans_cours("la distance parcourue par la lumière en un an, environ $9{,}5 \\times 10^{15}$ m"), "cours : année-lumière")
al = MF.B5["al"]
c5b = Q["b5"]["choix"]
V.cle(Q["b5"], [f"${fr(al)}$ ans" in c5b[0], "unité de durée" in c5b[1] and False,
                f"${fr(al * AL / 1e16)} \\times 10^{{16}}$ m" in c5b[2] and abs(al * AL / 1e16 - 8.2) < 0.05,
                "aussitôt" in c5b[3] and False, "$9{,}5 \\times 10^{15}$ m" in c5b[4] and proche(C * 365.25 * 86400, AL, 0.01)])

# ================================================================== quiz 3
V.titre("Quiz 3 : couleurs, rayonnements, transmission")
V.ok(dans_cours("Un objet éclairé en lumière blanche paraît rouge parce qu’il diffuse surtout la lumière rouge et absorbe les autres couleurs."), "cours : couleur d'un objet")
V.cle(Q["c1"], [c.startswith("Elle diffuse surtout la lumière rouge") for c in Q["c1"]["choix"]])
V.ok(dans_cours("les **ondes électromagnétiques**, qui se propagent toutes dans le vide à la vitesse de la lumière"), "cours : ondes électromagnétiques dans le vide")
V.vf(Q["c2"], False)
V.ok([g[0].lower() + g[1:] for g in Q["c3"]["gauche"]] == [u for u, _ in MF.C3] and Q["c3"]["droite"] == [r[0].upper() + r[1:] for _, r in MF.C3],
     "c3 : associations = tableau du schéma")
V.ok(dans_cours("chauffage par lampes infrarouges", "stérilisation de l’eau"), "cours : chauffage infrarouge, stérilisation par ultraviolet")
t4 = MF.C4["t_ms"] * 1e-3
d4 = C * t4 / 2 / 1000
V.saisies(Q["c4"], round(d4, 6))
V.ok([num(r) for r in Q["c4"]["refusees"]] == [round(2 * d4, 6), round(d4 * 1000, 6), round(d4 / 10, 6)], "c4 : refusées, sans division, en m, exposant")
V.ok(dans_cours("la distance vaut $d = \\dfrac{c \\times t}{2}$"), "cours : écho radar")
L = MF.C5["L_km"]
tv, t0 = L * 1000 / CV * 1000, L * 1000 / C * 1000
c5c = Q["c5"]["choix"]
V.cle(Q["c5"], [f"${fr(tv)}$ ms" in c5c[0], "plus vite que dans le vide" in c5c[1] and CV > C, "réflexions successives" in c5c[2],
                "impulsions sonores" in c5c[3] and False, f"${fr(t0)}$ ms" in c5c[4]])
V.ok(dans_cours("environ $200\\,000$ km/s dans le verre", "La lumière y est guidée par des réflexions successives sur sa paroi"), "cours : verre, guidage")

# ================================================================== épreuve
V.titre("Épreuve : la route de nuit")
X = MF.X
V.ok("$c = 3{,}0 \\times 10^{8}$ m/s" in EXO["contexte"] and "$340$ m/s" in EXO["contexte"], "contexte : données c et vitesse du son")
V.ok("écho reçu" in FIG["x_contexte"] and f"{X['t7_us'] * MF.KT:.3f}" in FIG["x_contexte"] and "$d" not in FIG["x_contexte"], "contexte : écho à 0,4 µs, sans distance")
V.cle(Q["x1"], [c.startswith("Les phares éclairent le cycliste") for c in Q["x1"]["choix"]])
V.vf(Q["x2"], True)
d = X["d_cycliste"]
V.saisies(Q["x3"], round(d / C * 1e9, 6))
V.ok([num(r) for r in Q["x3"]["refusees"]] == [round(2 * d / C * 1e9, 6), round(d / C * 1e6, 6), round(d / C * 1e7, 6)], "x3 : refusées, aller-retour, µs, mantisse")
ts = d / VS
V.cle(Q["x4"], [c == f"Environ ${fr(ts, 2)}$ s." for c in Q["x4"]["choix"]])
V.ok(Q["x4"]["choix"][1:] == [f"Environ ${fr(d / C * 1e9, 0)}$ ns, comme la lumière.", f"Environ ${fr(2 * ts, 2)}$ s.", f"Environ ${fr(VS / d)}$ s."],
     "x4 : distracteurs, lumière, double, v ÷ d")
V.ok(dans_cours("tout corps chaud en émet"), "cours : un corps chaud émet de l'infrarouge")
V.cle(Q["x5"], [c.startswith("L’infrarouge émis") for c in Q["x5"]["choix"]])
V.ok(dans_cours("Au-delà du rouge se trouve l’**infrarouge** ; au-delà du violet, l’**ultraviolet**."), "cours : infrarouge au-delà du rouge")
c6 = Q["x6"]["choix"]
V.cle(Q["x6"], ["même nature" in c6[0], "au-delà du violet" in c6[1] and False, "même dans le noir" in c6[2],
                "moins vite" in c6[3] and False, "mélange de lumières colorées" in c6[4]])
t7, t8 = X["t7_us"] * 1e-6, X["t8_us"] * 1e-6
d7, d8 = C * t7 / 2, C * t8 / 2
V.saisies(Q["x7"], round(d7, 6))
V.ok([num(r) for r in Q["x7"]["refusees"]] == [round(2 * d7, 6), round(d7 / 1000, 6), round(d7 / 10, 6)], "x7 : refusées, sans division, km, exposant")
V.cle(Q["x8"], [c.startswith(f"Le camion n’est plus qu’à ${fr(d8, 0)}$ m") and f"${fr(d7 - d8, 0)}$ m" in c for c in Q["x8"]["choix"]])
V.ok(f"${fr(2 * d8, 0)}$ m" in Q["x8"]["choix"][1] and d8 < d7, "x8 : distracteur sans division (90 m), la distance diminue")
V.ok(10 < (d7 - d8) < 30, "réalisme : rapprochement de 15 m/s (54 km/h d'écart), plausible sur voie rapide")

V.fin()
