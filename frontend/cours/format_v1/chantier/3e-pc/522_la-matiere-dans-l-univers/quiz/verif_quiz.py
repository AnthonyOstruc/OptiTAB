# -*- coding: utf-8 -*-
r"""Vérifications du quiz « La matière dans l'Univers » (physique-chimie 3e, notion 522).

Chaque clé est recalculée : nature d'un astre déduite de sa description (produit sa lumière, tourne autour d'une
étoile ou d'une planète, regroupement d'étoiles), ordre des planètes (table PLANETES du cours), famille d'une
planète par sa masse volumique et sa taille, regard dans le passé, conversions a.l. → km et ua → km, rangement
de tailles en puissances de dix, rapport de tailles (soustraction des exposants), origine des éléments (Big Bang
pour H et He, étoiles pour les autres), masse volumique à volume égal, composition déduite de ρ,
t = d / c, km → ua, ρ = m / V.
Réalisme : distances de Véga, Altaïr, Cérès ; tailles de Phobos, de la Lune, de Saturne, du Soleil ; Titan
(volume recalculé depuis le diamètre, masse volumique 1,88 g/cm³) ; distance Terre-Saturne compatible avec
les distances moyennes du cours.
Structure, parties, niveaux, vrai-faux, contexte sans vert, largeurs, positions à l'échelle sur les schémas,
données absentes du cours, des exercices et de la fiche.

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


COURS = norm((DOSSIER / "cours_524.txt").read_text(encoding="utf-8"))
SOURCES = norm("".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_524.txt", "exercices.txt", "fiche_462.txt")))


def absent(tok):
    motif = re.escape(tok)
    if tok[0].isdigit():
        motif = r"(?<![0-9}])" + motif
    if tok[-1].isdigit():
        motif += r"(?![0-9]|\{,\}[0-9])"
    return re.search(motif, SOURCES) is None


def dans_cours(*morceaux):
    return all(norm(m) in COURS for m in morceaux)


def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


def pos(x):
    """Coordonnée telle qu'écrite dans le code TikZ (3 décimales)."""
    return f"{x:.3f}"


PLA = {p[0]: p for p in MF.PLANETES}               # nom → (nom, diamètre km, distance Mkm, ρ, couleur, tellurique)
TERRE_D = PLA["Terre"][1]


def famille(rho):
    """Famille d'une planète d'après la méthode du cours (4 à 5,5 g/cm³ : roches et métaux ; ≈ 1 : gaz)."""
    if 3.5 <= rho <= 6:
        return "tellurique"
    return "gazeuse" if rho < 2 else "?"


def nature(desc):
    """Nature d'un astre déduite de sa description."""
    if "propre lumière" in desc:
        return "Une étoile."
    if "regroupement" in desc and "étoiles" in desc:
        return "Une galaxie."
    centre = re.search(r"tourne autour (?:du |de la |de l’|de )(\w+)", desc).group(1)
    if centre == "Soleil":
        return "Une planète."
    return "Un satellite naturel." if centre in PLA else "?"


V.titre("Structure")
V.structure()
PP = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [PP[0:2], PP[2:4], PP[4:6]], "quiz 1 : I-II ; quiz 2 : III-IV ; quiz 3 : V-VI")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["parties"] == PP and [q["partie"] for q in EXO["questions"]] == [PP[0], PP[1], PP[2], PP[2], PP[3], PP[4], PP[5], PP[5]],
     "épreuve : les six parties dans l'ordre")
V.ok(EXO["duree"] <= 30 and EXO.get("contexte_figure") == "x_contexte", "épreuve : 30 minutes au plus, données en figure de contexte")
ROM = ("I", "II", "III", "IV", "V", "VI")
V.ok(len(PP) == 6 and all(f"## {r}. {p}\n" in COURS for r, p in zip(ROM, PP)), "parties = titres des six sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"].split("\n")[0] for q in V.QUESTIONS), "chaque correction renvoie à son schéma dès l'étape 1")
V.ok(all(q.get("figure_corrige") == q["id"] + "_corrige" and q["id"] + "_corrige" in FIG for q in V.QUESTIONS), "un schéma par correction")
V.ok(not any(q.get("figure") for q in V.QUESTIONS) and not any("figure" in q["enonce"] for q in V.QUESTIONS),
     "aucune figure d'énoncé (rien à lire sur un schéma), aucun énoncé n'y renvoie")
V.ok("(figure)" in EXO["contexte"] and "otGreen" not in FIG["x_contexte"], "contexte : renvoie au tableau, sans vert")
V.ok(all("otGreen" in FIG[q["id"] + "_corrige"] for q in V.QUESTIONS), "chaque schéma de correction porte la réponse en vert")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
V.ok({q["type"] for q in V.QUESTIONS} == {"qcm", "vf", "saisie", "multi", "associer", "ordre"}, "les six types de questions")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        V.ok(re.search(r"::: resultat\nVraies : ", q["explication"]) is not None, f"{q['id']} : résultat « Vraies : … »")
V.ok(not any("brevet" in q["enonce"] for q in V.QUESTIONS), "aucun énoncé ne parle du brevet")
V.ok(not any(re.search(r"(premi|deuxi|troisi|derni)[eè]re? (proposition|réponse|affirmation)", q["explication"]) for q in V.QUESTIONS),
     "aucune correction ne désigne un choix par sa place")

V.titre("Largeurs (téléphone)")
from PIL import Image  # noqa: E402
IMG = Path(__file__).resolve().parent / "figures" / "images"
larg = {n: Image.open(IMG / (n + ".png")).size[0] for n in FIG}
V.ok(max(larg.values()) <= 730, f"les {len(FIG)} images font au plus 730 px de large (max {max(larg.values())} px)")

V.titre("Données")
for mot in ("Titan", "Véga", "Altaïr", "16{,}7", "Cérès", "2{,}77", "Bételgeuse", "Triton", "M33", "Phobos", "berger", "bactérie",
            "affiche", "1{,}44", "4\\,800", "9{,}6", "1{,}35", "7{,}2", "9\\,000", "0{,}4", "3{,}6", "1{,}2", "calcium", "silicium",
            "0{,}92", "1\\,875", "5\\,150", "415{,}5"):
    V.ok(absent(mot), f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(not absent("Big Bang") and not absent("12\\,760"), "contrôle du balayage : « Big Bang » et « 12 760 » (cours) sont bien trouvés")

# ================================================================== quiz 1
V.titre("Quiz 1 : structures emboîtées, système solaire")
V.ok(dans_cours("Notre galaxie, la **Voie lactée**, contient plus de $100$ milliards d’étoiles ; le Soleil n’est que l’une d’elles",
                "L’**Univers** contient des centaines de milliards de galaxies"), "cours : le Soleil, une étoile de la Voie lactée")
V.cle(Q["a1"], [c.startswith("C’est une étoile parmi plus de $100$ milliards") for c in Q["a1"]["choix"]])
V.ok("Voie lactée" in FIG["a1_corrige"] and "système solaire" in FIG["a1_corrige"] and "$100$ milliards" in FIG["a1_corrige"],
     "a1 : schéma, Univers ⊃ Voie lactée ⊃ système solaire ⊃ Soleil")
V.ok(dans_cours("Une **étoile** est une énorme boule de gaz très chaude qui **produit sa propre lumière**"), "cours : définition d'une étoile")
V.vf(Q["a2"], "Vénus" not in PLA)
V.ok(PLA["Vénus"][5] and "Vénus : planète" in FIG["a2_corrige"], "a2 : Vénus, planète tellurique, éclairée par le Soleil (schéma)")
V.ok(dans_cours("Un **satellite naturel** est un astre qui **tourne autour d’une planète**"), "cours : définition d'un satellite")
nat = [nature(g) for g in Q["a3"]["gauche"]]
V.ok(nat == Q["a3"]["droite"], f"a3 : natures déduites des descriptions {nat}")
V.ok([g.split(" :")[0] for g in Q["a3"]["gauche"]] == [a for a, _ in MF.A3]
     and [d[:-1].split(" ", 1)[1] for d in Q["a3"]["droite"]] == [b for _, b in MF.A3], "a3 : tableau du schéma = associations")
ordre = [n for n, *_ in sorted(MF.PLANETES, key=lambda p: p[2]) if n in Q["a4"]["etapes"]]
V.ok(ordre == Q["a4"]["etapes"] == MF.ORDRE_A4, f"a4 : ordre recalculé depuis les distances du cours {ordre}")
V.ok(all(n in FIG["a4_corrige"] for n in PLA), "a4 : les huit planètes sur le schéma")
d5, r5 = MF.EXO_A5["diametre"], MF.EXO_A5["rho"]
V.ok(dans_cours("environ $4$ à $5{,}5$ g/cm$^3$ (roches, métaux) ou environ $1$ g/cm$^3$ (gaz)"), "cours : familles et masses volumiques")
V.ok("$9\\,000$ km" in Q["a5"]["enonce"] and f"${fr(r5)}$ g/cm$^3$" in Q["a5"]["enonce"], "a5 : données de l'énoncé = schéma")
V.cle(Q["a5"], [famille(r5) == "tellurique", famille(r5) == "gazeuse", d5 < TERRE_D, False, True])
V.ok("12\\,760$" in FIG["a5_corrige"] and TERRE_D == 12760, "a5 : diamètre de la Terre du cours (12 760 km)")

# ================================================================== quiz 2
V.titre("Quiz 2 : distances et tailles")
V.ok(dans_cours("on la voit telle qu’elle était il y a $8{,}6$ ans. Regarder loin, c’est donc regarder **dans le passé**"),
     "cours : regarder loin, c'est regarder dans le passé")
V.ok(24 <= MF.VEGA_AL <= 26 and f"${MF.VEGA_AL}$ années-lumière" in Q["b1"]["enonce"], "réalisme : Véga à 25 a.l.")
V.cle(Q["b1"], [c == f"Telle qu’elle était il y a ${MF.VEGA_AL}$ ans." for c in Q["b1"]["choix"]])
V.ok(dans_cours("$$1 \\text{ a.l.} \\approx 9{,}5 \\times 10^{12} \\text{ km}$$"), "cours : 1 a.l. ≈ 9,5 × 10¹² km")
dA = MF.ALTAIR_AL * 9.5e12
mant = dA / 10 ** math.floor(math.log10(dA))
V.ok(16 <= MF.ALTAIR_AL <= 17.5 and "$16{,}7$ a.l." in Q["b2"]["enonce"], "réalisme : Altaïr à 16,7 a.l.")
V.vf(Q["b2"], round(mant, 1) == 1.6 and math.floor(math.log10(dA)) == 14)
V.ok(f"{fr(mant, 2)} \\times 10^{{14}}" in FIG["b2_corrige"] and f"{fr(mant, 2)} \\times 10^{{14}}" in Q["b2"]["explication"],
     f"b2 : {mant:.4f} × 10¹⁴ km écrit sur le schéma et dans la correction")
V.ok(dans_cours("Des ua vers les km : on **multiplie** par $150$ millions de km") and MF.UA_MKM == 150, "cours : ua → km, × 150 millions")
V.ok(2.7 <= MF.CERES_UA <= 2.8 and "$2{,}77$ ua" in Q["b3"]["enonce"], "réalisme : Cérès à 2,77 ua")
V.saisies(Q["b3"], MF.CERES_UA * MF.UA_MKM, tol=Q["b3"]["tolerance"])
mars_ua = PLA["Mars"][2] / MF.UA_MKM
V.ok(f"${fr(mars_ua, 2)}$ ua" in Q["b3"]["explication"] and mars_ua < MF.CERES_UA < PLA["Jupiter"][2] / MF.UA_MKM,
     f"b3 : Cérès entre Mars ({mars_ua:.2f} ua) et Jupiter")
V.ok(f"({pos(MF.CERES_UA * MF.UA_CM)},{pos(0)}) circle" in FIG["b3_corrige"] and f"({pos(MF.UA_CM)},{pos(0)}) circle" in FIG["b3_corrige"],
     "b3 : Terre et Cérès placées à l'échelle sur l'axe des ua")
tailles = {n: a * 10 ** e for n, a, e in MF.TAILLES_B4}
rang = sorted(tailles, key=tailles.get)
V.ok([r[0].upper() + r[1:] for r in rang] == Q["b4"]["etapes"], f"b4 : ordre recalculé {rang}")
for n, a, e in MF.TAILLES_B4:
    ecrit = f"${fr(a) if a % 1 else int(a)} \\times 10^{{{e}}}$ m" if a != 1 else f"$10^{{{e}}}$ m"
    V.ok(ecrit in Q["b4"]["enonce"] and ecrit in FIG["b4_corrige"], f"b4 : {n} = {ecrit} dans l'énoncé et sur le schéma")
V.ok(abs(tailles["Saturne"] - PLA["Saturne"][1] * 1e3) / tailles["Saturne"] < 0.02
     and abs(tailles["le Soleil"] - 109 * TERRE_D * 1e3) / tailles["le Soleil"] < 0.02 and dans_cours("environ $109$ fois plus large que la Terre"),
     "réalisme : Saturne (table du cours) et Soleil (109 × Terre) à 2 % près")
V.ok(15e3 <= tailles["Phobos"] <= 27e3 and 3.4e6 <= tailles["la Lune"] <= 3.6e6 and dans_cours("la Voie lactée environ $10^{21}$ m"),
     "réalisme : Phobos ≈ 22 km, Lune ≈ 3 474 km, Voie lactée 10²¹ m (cours)")
k5 = MF.B5["bactérie"] - MF.B5["atome"]
cm = 10 ** k5 * MF.B5["rond_cm"]
V.ok(dans_cours("Un atome mesure environ $10^{-10}$ m") and k5 == 4, "b5 : 10⁻⁶ / 10⁻¹⁰ = 10⁴ (atome du cours)")
V.cle(Q["b5"], [c == f"${cm // 100}$ m." for c in Q["b5"]["choix"]])
V.ok(f"$-6 - (-10) = {k5}$" in FIG["b5_corrige"] and "$100$ m" in FIG["b5_corrige"], "b5 : schéma, rapport 10⁴ et 100 m")

# ================================================================== quiz 3
V.titre("Quiz 3 : les éléments et la masse volumique")
BB = {"hydrogène", "hélium"}
V.ok(dans_cours("se sont formés les noyaux des éléments les plus légers : l’**hydrogène** (H) et l’**hélium** (He)",
                "C’est ainsi que se sont formés le carbone (C), l’azote (N), l’oxygène (O), le fer (Fe)"), "cours : Big Bang (H, He), étoiles (C, N, O, Fe…)")
V.cle(Q["c1"], [c.startswith("Il s’est formé lors du Big Bang") for c in Q["c1"]["choix"]])
ELEM = ("hydrogène", "hélium", "calcium", "silicium", "fer", "carbone", "oxygène")
el2 = [next(e for e in ELEM if e in c) for c in Q["c2"]["choix"]]
V.cle(Q["c2"], [e not in BB for e in el2])
V.ok(FIG["c2_corrige"].count("line join=round] ") == sum(e not in BB for e in el2), "c2 : schéma, une coche par élément fabriqué dans une étoile")
V.ok(dans_cours("Les éléments chimiques sont les **mêmes** sur Terre, dans le Soleil et dans les galaxies lointaines"), "cours : mêmes éléments partout")
V.vf(Q["c3"], False)
V.ok(dans_cours("à volume égal, la masse volumique est proportionnelle à la masse"), "cours : à volume égal, ρ proportionnelle à m")
ra, kk = MF.RHO_C4
V.saisies(Q["c4"], ra * kk)
V.ok(f"${kk}$ fois plus massive" in Q["c4"]["enonce"] and f"${fr(ra)}$ g/cm$^3$" in Q["c4"]["enonce"] and f"{fr(ra * kk)}$ g/cm$^3$" in FIG["c4_corrige"],
     "c4 : données de l'énoncé = schéma")
V.ok(dans_cours("Saturne a même une masse volumique ($0{,}69$ g/cm$^3$) inférieure à celle de l’eau") and PLA["Saturne"][3] == 0.69,
     "cours : Saturne, 0,69 g/cm³")
V.ok(famille(MF.RHO_C5) == "gazeuse" and MF.RHO_C5 < 1 and "$0{,}4$ g/cm$^3$" in Q["c5"]["enonce"], "c5 : 0,4 g/cm³ < 1 → surtout des gaz")
V.cle(Q["c5"], [c.startswith("Elle est formée surtout de gaz légers") for c in Q["c5"]["choix"]])
V.ok(f"({pos(MF.RHO_C5 * MF.RHO_CM)},0) circle" in FIG["c5_corrige"] and f"({pos(MF.RHO_CM)},0) circle" in FIG["c5_corrige"],
     "c5 : exoplanète et eau placées à l'échelle")

# ================================================================== épreuve
V.titre("Épreuve : direction Titan")
T = MF.TITAN
v_calc = 4 / 3 * math.pi * (T["diam_km"] / 2 * 1e3) ** 3
rho = T["m"] / T["V"]
V.ok(abs(v_calc - T["V"]) / T["V"] < 0.02, f"réalisme : volume recalculé depuis le diamètre {v_calc:.3e} m³ ≈ 7,2 × 10¹⁹ m³")
V.ok(abs(rho / 1000 - 1.88) < 0.02 and abs(T["m"] - 1.345e23) / 1.345e23 < 0.01, f"réalisme : Titan, ρ = {rho:.0f} kg/m³ (valeur admise 1 880)")
dmin, dmax = (PLA["Saturne"][2] - PLA["Terre"][2]) * 1e6, (PLA["Saturne"][2] + PLA["Terre"][2]) * 1e6
V.ok(dmin <= T["d_km"] <= dmax, f"réalisme : Terre-Saturne {T['d_km']:.2e} km entre {dmin:.2e} et {dmax:.2e} km (distances du cours)")
for t in ("$5\\,150$ km", "$1{,}35 \\times 10^{23}$ kg", "$7{,}2 \\times 10^{19}$ m$^3$", "$1{,}44 \\times 10^{9}$ km", "satellite de Saturne"):
    V.ok(t in FIG["x_contexte"], f"contexte : tableau, {t}")
V.ok("3{,}0 \\times 10^{5}$ km/s" in norm(EXO["contexte"]) and "= 1{,}5 \\times 10^{8}$ km" in norm(EXO["contexte"]) and MF.C_KMS == 3.0e5,
     "contexte : c et 1 ua = constantes du cours")
V.cle(Q["x1"], [c == nature("tourne autour de Saturne") for c in Q["x1"]["choix"]])
V.vf(Q["x2"], not PLA["Saturne"][5] and dans_cours("les **planètes géantes gazeuses** (Jupiter, Saturne, Uranus, Neptune)"))
t_s = T["d_km"] / MF.C_KMS
V.saisies(Q["x3"], t_s)
V.ok(f"{int(t_s / 60)}$ min" in FIG["x3_corrige"] and f"${int(t_s / 60)}$ min" in Q["x3"]["explication"], f"x3 : {t_s:.0f} s = {t_s / 60:.0f} min")
n_ua = T["d_km"] / (MF.UA_MKM * 1e6)
V.cle(Q["x4"], [c == f"${fr(n_ua)}$ ua." for c in Q["x4"]["choix"]])
V.ok(f"${fr(T['d_km'] / 1.5e8 / 100, 2)}$ ua." in Q["x4"]["choix"] or "$0{,}10$ ua." in Q["x4"]["choix"], "x4 : distracteur « division inversée » (0,10 ua)")
V.ok(abs(1.5e8 / T["d_km"] - 0.10) < 0.005 and "$96$ ua." in Q["x4"]["choix"] and "$2{,}2 \\times 10^{17}$ ua." in Q["x4"]["choix"]
     and abs(T["d_km"] * 1.5e8 / 2.2e17 - 1) < 0.02, "x4 : distracteurs 0,10 (inverse), 96 (× 10), 2,2 × 10¹⁷ (produit) recalculés")
V.ok(f"= {fr(n_ua)}$ ua" in FIG["x4_corrige"], "x4 : 9,6 ua sur le schéma")
e_ch4, e_titan = -10, round(math.log10(T["diam_km"] * 1e3))
V.ok(e_titan == 7 and "$10^{-10}$ m" in Q["x5"]["enonce"] and "$10^{7}$ m" in Q["x5"]["enonce"], "x5 : Titan 5,15 × 10⁶ m → ordre de grandeur 10⁷ m")
V.cle(Q["x5"], [c == f"$10^{{{e_titan - e_ch4}}}$ fois." for c in Q["x5"]["choix"]])
V.ok(f"\\times 10^{{{e_titan - e_ch4}}}" in FIG["x5_corrige"], "x5 : × 10¹⁷ sur le schéma")
V.cle(Q["x6"], [True, False, "hydrogène" in BB, "carbone" not in BB and "azote" not in BB, False])
V.saisies(Q["x7"], rho, tol=Q["x7"]["tolerance"])
V.ok(f"{fr(rho / 1000)}$ g/cm$^3$" in FIG["x7_corrige"], f"x7 : {rho / 1000:.2f} g/cm³ sur le schéma")
rg = rho / 1000
V.ok(MF.RHO_REF["glace"] < rg < MF.RHO_REF["roches"] < MF.RHO_REF["fer"] and rg > 1, "x8 : glace < Titan < roches ; Titan plus dense que l'eau")
V.ok("$0{,}92$" in Q["x8"]["enonce"] and "roches environ $3$" in Q["x8"]["enonce"] and "$7{,}9$" in Q["x8"]["enonce"], "x8 : repères de l'énoncé = schéma")
V.cle(Q["x8"], [c.startswith("Titan est un mélange de roches et de glace") for c in Q["x8"]["choix"]])
V.ok(f"({pos(rg * MF.X8_CM)},0) circle" in FIG["x8_corrige"] and f"({pos(MF.RHO_REF['fer'] * MF.X8_CM)},0) circle" in FIG["x8_corrige"],
     "x8 : Titan et le fer placés à l'échelle")

V.fin()
