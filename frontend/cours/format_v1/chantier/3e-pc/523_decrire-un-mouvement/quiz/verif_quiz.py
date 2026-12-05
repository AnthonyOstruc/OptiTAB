# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Décrire un mouvement » (physique-chimie 3e, notion 523).

Chaque clé est recalculée : mouvement relatif (objets liés ou non à l'objet de référence), nature d'une
trajectoire (droite, cercle, courbe ; points alignés ou cocycliques pour le dauphin), évolution de la vitesse
d'après les écarts d'une chronophotographie (skieuse, bowling, montée du drone intégrée depuis le graphique),
v = d / t, conversions × 3,6, durée en heures et minutes, rangement de vitesses converties, lecture de
graphiques v(t) et d(t) (paliers, phases, distance d'une phase), v = 2πR / T (éolienne, géostationnaire, drone).
Réalisme : vitesses d'une boule de bowling, d'un service, d'un bus, d'une joggeuse, d'une pale d'éolienne, d'un
satellite géostationnaire, d'un drone de livraison et hauteur de vol.
Structure, parties, niveaux, vrai-faux, schémas d'énoncé sans vert, largeurs, données absentes du cours, des
exercices et de la fiche.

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
    return t.replace(" ", " ").replace(" ", " ")


COURS = norm((DOSSIER / "cours_525.txt").read_text(encoding="utf-8"))
SOURCES = norm("".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_525.txt", "exercices.txt", "fiche_463.txt")))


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


def evolution(ecarts, tol=1e-9):
    """Évolution de la vitesse d'après des écarts pris à intervalles de temps égaux (méthode du cours)."""
    d = [b - a for a, b in zip(ecarts, ecarts[1:])]
    if all(abs(x) < tol for x in d):
        return "uniforme"
    if all(x > tol for x in d):
        return "accéléré"
    if all(x < -tol for x in d):
        return "ralenti"
    return "?"


def phase(p0, p1):
    """Nature d'une phase d'un graphique v(t) entre deux points."""
    (_, v0), (_, v1) = p0, p1
    return "uniforme" if v0 == v1 else ("accéléré" if v1 > v0 else "ralenti")


ENONCES = {"a4", "b1", "c1", "c2", "c3", "x3", "x5", "x6"}

V.titre("Structure")
V.structure()
PP = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [PP[0:2], PP[2:4], PP[4:6]], "quiz 1 : I-II ; quiz 2 : III-IV ; quiz 3 : V-VI")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["parties"] == PP and [q["partie"] for q in EXO["questions"]] == [PP[0], PP[1], PP[2], PP[3], PP[4], PP[4], PP[5], PP[5]],
     "épreuve : les six parties dans l'ordre")
V.ok(EXO["duree"] <= 30 and EXO.get("contexte_figure") == "x_contexte", "épreuve : 30 minutes au plus, schéma de contexte")
ROM = ("I", "II", "III", "IV", "V", "VI")
V.ok(len(PP) == 6 and all(f"## {r}. {p}\n" in COURS for r, p in zip(ROM, PP)), "parties = titres des six sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"].split("\n")[0] for q in V.QUESTIONS), "chaque correction renvoie à son schéma dès l'étape 1")
V.ok(all(q.get("figure_corrige") == q["id"] + "_corrige" and q["id"] + "_corrige" in FIG for q in V.QUESTIONS), "un schéma par correction")
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == ENONCES, f"schémas d'énoncé seulement là où il y a quelque chose à lire : {sorted(ENONCES)}")
V.ok(all(q["figure"] == q["id"] + "_enonce" and "(figure)" in q["enonce"] for q in V.QUESTIONS if q.get("figure")),
     "chaque énoncé à schéma y renvoie")
V.ok(not any("(figure)" in q["enonce"] for q in V.QUESTIONS if not q.get("figure")), "aucun énoncé sans schéma n'y renvoie")
V.ok(all("otGreen" not in FIG[q["figure"]] for q in V.QUESTIONS if q.get("figure")), "schémas d'énoncé sans vert (aucune réponse)")
V.ok("(figure)" in EXO["contexte"] and "otGreen" not in FIG["x_contexte"], "contexte : renvoie au schéma, sans vert")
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
for mot in ("avion", "phare", "voilier", "pomme", "aiguille", "valise", "lob", "dauphin", "gommette", "Lucas", "skieuse", "bowling",
            "1{,}75", "7{,}0", "144", "rameur", "5{,}7", "trottinette", "scooter", "cheval", "14{,}4", "20{,}5", "54", "joggeuse",
            "216", "éolienne", "57", "283", "géostationnaire", "42\\,000", "2{,}6", "11\\,000", "6{,}4", "10{,}8", "125{,}7"):
    if mot == "avion":
        V.ok(SOURCES.count("avion") == 1 and "saute d’un avion" in SOURCES, "« avion » : seulement la parachutiste des exercices (autre situation)")
        continue
    V.ok(absent(mot), f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(not absent("3{,}6") and not absent("384\\,000"), "contrôle du balayage : « 3,6 » et « 384 000 » (cours) sont bien trouvés")

# ================================================================== quiz 1
V.titre("Quiz 1 : objet de référence et trajectoire")
V.ok(dans_cours("**immobile** par rapport à l’objet de référence si sa position par rapport à lui ne change pas",
                "il est **immobile par rapport au train**"), "cours : immobile = position qui ne change pas par rapport à l'objet de référence")
DANS_AVION = ("son siège",)
V.cle(Q["a1"], [any(o in c for o in DANS_AVION) for c in Q["a1"]["choix"]])
V.ok("otGreenDark,rounded corners" in FIG["a1_corrige"].replace("{", "").replace("}", "") or f"fill[{MF.VD},rounded corners" in FIG["a1_corrige"],
     "a1 : le siège (objet de référence) en vert sur le schéma")
V.ok("s’éloigne" in Q["a2"]["enonce"], "a2 : le voilier s'éloigne, la distance au phare change")
V.vf(Q["a2"], not ("s’éloigne" in Q["a2"]["enonce"]))
V.ok("distance qui augmente" in FIG["a2_corrige"], "a2 : schéma, distance qui augmente")


def trajectoire(desc):
    """Nature de la trajectoire d'après la description (exemples du cours : bille qui tombe, point d'une roue, ballon lancé)."""
    if "par rapport au train" in desc and "posée dans un train" in desc:
        return "Un seul point : la valise est immobile."
    if "tombe" in desc:
        return "Rectiligne."
    if "aiguille" in desc:
        return "Circulaire."
    if "lancée" in desc:
        return "Curviligne."
    return "?"


V.ok(dans_cours("**rectiligne** : une portion de droite (une bille qui tombe", "**circulaire** : une portion de cercle (un point d’une roue",
                "**curviligne** : une courbe quelconque (un ballon lancé"), "cours : trois trajectoires et leurs exemples")
tr = [trajectoire(g) for g in Q["a3"]["gauche"]]
V.ok(tr == Q["a3"]["droite"], f"a3 : trajectoires déduites des descriptions {tr}")
V.ok(all(t in FIG["a3_corrige"] for t in ("rectiligne", "circulaire", "curviligne", "immobile")), "a3 : les quatre cas sur le schéma")
D = MF.DAUPHIN
(x0, y0), (xm, ym), (x1, y1) = D[0], D[len(D) // 2], D[-1]
aligne = all(abs((x - x0) * (y1 - y0) - (y - y0) * (x1 - x0)) < 1e-6 for x, y in D)
# cercle passant par le premier, le milieu et le dernier point : les autres points en sont-ils ?
ax, ay, bx, by, cx_, cy_ = x0, y0, xm, ym, x1, y1
dd = 2 * (ax * (by - cy_) + bx * (cy_ - ay) + cx_ * (ay - by))
ux = ((ax ** 2 + ay ** 2) * (by - cy_) + (bx ** 2 + by ** 2) * (cy_ - ay) + (cx_ ** 2 + cy_ ** 2) * (ay - by)) / dd
uy = ((ax ** 2 + ay ** 2) * (cx_ - bx) + (bx ** 2 + by ** 2) * (ax - cx_) + (cx_ ** 2 + cy_ ** 2) * (bx - ax)) / dd
r0 = math.hypot(ax - ux, ay - uy)
ecart_cercle = max(abs(math.hypot(x - ux, y - uy) - r0) for x, y in D)
V.ok(not aligne and ecart_cercle > 0.05, f"a4 : positions ni alignées ni sur un cercle (écart au cercle {ecart_cercle:.2f} cm)")
V.cle(Q["a4"], [c == "Curviligne." for c in Q["a4"]["choix"]])
SUR_MANEGE, SUR_SOL = {"Lucas", "gommette"}, {"mère"}


def bouge(a, b):
    """a est-il en mouvement par rapport à b ? (le manège tourne par rapport au sol)"""
    return (a in SUR_MANEGE) != (b in SUR_MANEGE)


V.cle(Q["a5"], [bouge("gommette", "mère"), not bouge("gommette", "Lucas"), bouge("gommette", "mère") == bouge("gommette", "Lucas"),
                not bouge("mère", "Lucas"), bouge("Lucas", "mère")])
V.ok("pour la mère : trajectoire circulaire" in FIG["a5_corrige"] and "pour Lucas : gommette immobile" in FIG["a5_corrige"],
     "a5 : schéma, les deux points de vue")

# ================================================================== quiz 2
V.titre("Quiz 2 : évolution de la vitesse et vitesse moyenne")
V.ok(dans_cours("écarts **égaux** : la vitesse est constante", "écarts **de plus en plus grands** : la vitesse augmente"),
     "cours : écarts égaux → uniforme ; de plus en plus grands → accéléré")
e1 = [round(b - a, 6) for a, b in zip(MF.SKI, MF.SKI[1:])]
V.ok(evolution(e1) == "accéléré", f"b1 : écarts {e1} de plus en plus grands")
V.ok("$0{,}4$ ; $0{,}8$ ; $1{,}2$ ; $1{,}6$ ; $2{,}0$ cm" in Q["b1"]["explication"] and [fr(v * MF.SKI_CM) for v in e1] == ["0{,}4", "0{,}8", "1{,}2", "1{,}6", "2{,}0"],
     "b1 : écarts de la correction = schéma")
V.ok(f"${fr(MF.SKI_DT)}$ s" in Q["b1"]["explication"] and f"${fr(MF.SKI_DT)}$ s" in FIG["b1_enonce"], "b1 : 0,5 s entre deux positions")
V.cle(Q["b1"], [c == "Rectiligne accéléré." for c in Q["b1"]["choix"]])
Bw = MF.BOWLING
v2 = Bw["ecart_m"] / Bw["dt_s"]
V.ok(f"${fr(Bw['dt_s'], 2)}$ s" in Q["b2"]["enonce"] and f"${fr(Bw['ecart_m'], 2)}$ m" in Q["b2"]["enonce"], "b2 : données de l'énoncé = schéma")
V.ok(5 <= v2 <= 9, f"réalisme : boule de bowling à {v2:.1f} m/s ({v2 * 3.6:.0f} km/h)")
V.vf(Q["b2"], f"à ${fr(v2)}$ m/s" in Q["b2"]["enonce"] and evolution([Bw["ecart_m"]] * (Bw["n"] - 1)) == "uniforme")
V.ok(dans_cours("Des m/s vers les km/h : on **multiplie par $3{,}6$**"), "cours : m/s → km/h, × 3,6")
V.ok(f"${MF.SERVICE_MS}$ m/s" in Q["b3"]["enonce"] and 30 <= MF.SERVICE_MS <= 60, "réalisme : service à 40 m/s (144 km/h)")
V.saisies(Q["b3"], MF.SERVICE_MS * 3.6)
V.ok(set(Q["b3"]["refusees"]) >= {fr(MF.SERVICE_MS / 3.6).replace("{,}", ","), str(MF.SERVICE_MS)}, "b3 : refusées, division par 3,6 et oubli de conversion")


def kmh(v, u):
    return v * 3.6 if u == "m/s" else v


rang = sorted(MF.B4, key=lambda t: kmh(t[1], t[2]))
V.ok([n[0].upper() + n[1:] for n, *_ in rang] == Q["b4"]["etapes"], f"b4 : ordre recalculé {[round(kmh(v, u), 1) for _, v, u in rang]} km/h")
for n, v, u in MF.B4:
    ecrit = f"{n}, ${fr(v) if v % 1 else int(v)}$ {u}"
    V.ok(ecrit in Q["b4"]["enonce"], f"b4 : énoncé, {ecrit}")
    w = round(kmh(v, u), 1)
    V.ok(f"${fr(w) if w % 1 else int(w)}$" in FIG["b4_corrige"], f"b4 : {n}, {w} km/h sur le schéma")
V.ok(len({round(kmh(v, u), 1) for _, v, u in MF.B4}) == 5 and min(abs(kmh(a[1], a[2]) - kmh(b[1], b[2])) for a, b in zip(rang, rang[1:])) >= 0.4,
     "b4 : cinq vitesses distinctes, au moins 0,4 km/h d'écart entre voisines")
tot = MF.B5["h"] + MF.B5["min"] / 60
v5 = MF.B5["d_km"] / tot
V.ok(v5 == 27, "b5 : 36 ÷ 4/3 = 27 km/h")
V.cle(Q["b5"], [c == f"${round(v5)}$ km/h." for c in Q["b5"]["choix"]])
V.ok(MF.B5["d_km"] / 1.2 == 30 and "$30$ km/h." in Q["b5"]["choix"] and "1{,}20$ h" in Q["b5"]["explication"], "b5 : distracteur « 1 h 20 = 1,20 h » (30 km/h)")
V.ok(round(MF.B5["d_km"] / 80, 2) == 0.45 and "$0{,}45$ km/h." in Q["b5"]["choix"], "b5 : distracteur « 36 ÷ 80 min » (0,45)")

# ================================================================== quiz 3
V.titre("Quiz 3 : graphiques et mouvement circulaire")
V.ok(dans_cours("Une portion **horizontale** : la vitesse est constante, le mouvement est uniforme",
                "Sur un graphique $d(t)$, une droite horizontale signifie « l’objet ne bouge plus »"), "cours : portions horizontales de v(t) et d(t)")
(t1, v1), (t2, v2b) = MF.BUS[1], MF.BUS[2]
V.ok(phase(MF.BUS[1], MF.BUS[2]) == "uniforme" and phase(MF.BUS[0], MF.BUS[1]) == "accéléré" and phase(MF.BUS[2], MF.BUS[3]) == "ralenti",
     "c1 : bus, accéléré, uniforme, ralenti")
V.ok(f"Entre ${t1}$ s et ${t2}$ s" in Q["c1"]["enonce"] and 8 <= v1 <= 15, f"c1 : palier de {t1} à {t2} s ; réalisme, bus à {v1} m/s ({v1 * 3.6:.0f} km/h)")
V.cle(Q["c1"], [c == "Uniforme." for c in Q["c1"]["choix"]])
V.ok(f"({pos(t1 * MF.KT_BUS)},{pos(v1 * MF.KV_BUS)}) -- ({pos(t2 * MF.KT_BUS)},{pos(v1 * MF.KV_BUS)})" in FIG["c1_corrige"], "c1 : palier en vert à sa place")
V.ok(FIG["c1_enonce"] == FIG["c3_enonce"], "c1 et c3 : même graphique du bus")
(ta, da), (tb, db) = MF.JOG[1], MF.JOG[2]
V.ok(da == db and f"Entre ${ta}$ et ${tb}$ min" in Q["c2"]["enonce"], f"c2 : d reste égale à {da} km de {ta} à {tb} min")
V.ok(7 <= da / (ta / 60) <= 12 and 7 <= (MF.JOG[3][1] - db) / ((MF.JOG[3][0] - tb) / 60) <= 12, "réalisme : joggeuse à 9 km/h")
V.vf(Q["c2"], da != db)
V.saisies(Q["c3"], v1 * (t2 - t1))
V.ok(str(v1 * t2) in Q["c3"]["refusees"] and str(t2 - t1) in Q["c3"]["refusees"], "c3 : refusées, 12 × 30 et la durée seule")
E = MF.EOL
v4 = 2 * math.pi * E["R_m"] / E["T_s"]
V.ok(dans_cours("La distance parcourue en un tour est le périmètre du cercle : $d = 2 \\times \\pi \\times R$"), "cours : d = 2πR")
V.ok(40 <= v4 <= 90 and 30 <= E["R_m"] <= 80, f"réalisme : bout de pale à {v4:.1f} m/s ({v4 * 3.6:.0f} km/h)")
V.saisies(Q["c4"], v4, tol=Q["c4"]["tolerance"])
V.ok(f"\\approx {round(2 * math.pi * E['R_m'])}$ m" in Q["c4"]["explication"] and f"{round(v4)}$ m/s" in FIG["c4_corrige"], "c4 : 283 m et 57 m/s")
V.ok(fr(E["R_m"] / E["T_s"], 0) == "9" and "9" in Q["c4"]["refusees"], "c4 : refusée, rayon ÷ durée (9)")
G = MF.GEO
dg = 2 * math.pi * G["R_km"]
vg = dg / G["T_h"]
V.ok(41500 <= G["R_km"] <= 42500 and abs(vg - 11050) < 300, f"réalisme : orbite géostationnaire ≈ 42 164 km, v ≈ 11 050 km/h ({vg:.0f})")
V.ok(fr(dg / 1e5) == "2{,}6" and round(vg, -3) == 11000, f"c5 : {dg:.4g} km par tour, {vg:.0f} km/h")
V.cle(Q["c5"], [True, False, fr(dg / 1e5) == "2{,}6", round(vg, -3) == 11000, False])
V.ok(f"circle ({pos(G['R_terre_km'] / G['R_km'] * MF.GEO_CM)})" in FIG["c5_corrige"] and f"circle ({pos(MF.GEO_CM)})" in FIG["c5_corrige"],
     "c5 : Terre et orbite à l'échelle (6 371 / 42 000)")

# ================================================================== épreuve
V.titre("Épreuve : le drone de livraison")
M = MF.MONTEE
V.ok(MF.drone and "1. montée verticale" in FIG["x_contexte"] and "2. trajet en ligne droite" in FIG["x_contexte"] and "3. un tour" in FIG["x_contexte"],
     "contexte : les trois étapes du vol sur le schéma")
V.cle(Q["x1"], [c == "Par rapport au drone." for c in Q["x1"]["choix"]])
V.vf(Q["x2"], "verticale" in Q["x2"]["enonce"])
Y = MF.X3_Y
ec = [round(b - a, 6) for a, b in zip(Y, Y[1:])]
V.ok(all(abs(MF.altitude(t) - h) < 1e-9 for t, h in zip(MF.X3_T, Y)) and MF.X3_T == list(range(8)), "x3 : positions = hauteurs intégrées depuis le graphique, une par seconde")
V.ok(evolution(ec[:5]) == "accéléré" and evolution(ec[5:]) == "uniforme", f"x3 : écarts {ec}, accéléré puis uniforme")
V.ok("($0{,}3$ m, $0{,}9$ m, $1{,}5$ m, $2{,}1$ m, $2{,}7$ m)" in Q["x3"]["explication"] and [fr(x) for x in ec[:5]] == ["0{,}3", "0{,}9", "1{,}5", "2{,}1", "2{,}7"]
     and ec[5:] == [3.0, 3.0] and "($3$ m chaque seconde)" in Q["x3"]["explication"], "x3 : écarts de la correction recalculés")
V.cle(Q["x3"], [c == "Elle augmente, puis elle reste constante." for c in Q["x3"]["choix"]])
V.ok(abs(MF.X3_CM * 4 - 1) < 1e-9 and "$1$ cm pour $4$ m" in FIG["x3_enonce"], "x3 : échelle 1 cm pour 4 m = X3_CM")
V.ok(all(f"(0.000,{pos(y * MF.X3_CM)}) circle" in FIG["x3_enonce"] for y in Y), "x3 : positions placées à l'échelle")
Tj = MF.TRAJET
v_tr = Tj["d_km"] / (Tj["min"] / 60)
V.ok(f"${fr(Tj['d_km'])}$ km" in Q["x4"]["enonce"] and f"${Tj['min']}$ min" in Q["x4"]["enonce"] and 30 <= v_tr <= 80,
     f"x4 : énoncé = données ; réalisme, drone à {v_tr:.0f} km/h")
V.saisies(Q["x4"], v_tr)
V.ok(fr(Tj["d_km"] / 8) == "0{,}8" and fr(Tj["d_km"] * 8) == "51{,}2" and {"0,8", "51,2"} <= set(Q["x4"]["refusees"]), "x4 : refusées, d ÷ min et d × min")
pal = [(a, b) for a, b in zip(M, M[1:]) if phase(a, b) == "uniforme"]
V.ok(len(pal) == 1, "x5 : un seul palier sur le graphique de la montée")
(p1, vp), (p2, _) = pal[0]
V.saisies(Q["x5"], vp * (p2 - p1))
V.ok(abs((MF.altitude(p2) - MF.altitude(p1)) - vp * (p2 - p1)) < 1e-9, "x5 : hauteur du palier = intégrale du graphique")
V.ok({str(vp * p2), str(vp * M[-1][0])} <= set(Q["x5"]["refusees"]), "x5 : refusées, 3 × 25 et 3 × 30")
h_fin = MF.altitude(M[-1][0])
V.ok(50 <= h_fin <= 120, f"réalisme : altitude de vol {h_fin:.0f} m (≤ 120 m, plafond des drones)")
vmax = max(v for _, v in M)
V.cle(Q["x6"], [phase(M[0], M[1]) == "accéléré", vmax == 0, fr(vmax * 3.6) == "10{,}8" and vmax == 3, phase(M[2], M[3]) == "ralenti", h_fin == 0])
V.ok(f"$h = {vp} \\times {p2 - p1} = {vp * (p2 - p1)}$ m" in FIG["x5_corrige"] and "uniforme" in FIG["x6_corrige"] and "ralenti" in FIG["x6_corrige"],
     "x5, x6 : schémas, calcul du palier et trois phases")
C = MF.CERCLE
v7 = 2 * math.pi * C["R_m"] / C["T_s"]
V.saisies(Q["x7"], v7, tol=Q["x7"]["tolerance"])
V.ok(fr(C["R_m"] / C["T_s"]) == "0{,}8" and fr(2 * math.pi * C["R_m"]) == "125{,}7" and {"0,8", "125,7"} <= set(Q["x7"]["refusees"]),
     "x7 : refusées, R ÷ T et le périmètre seul")
V.ok(f"\\approx {fr(v7)}$ m/s" in FIG["x7_corrige"] and f"{fr(2 * math.pi * C['R_m'])}$ m" in Q["x7"]["explication"], f"x7 : {v7:.2f} m/s sur le schéma")
V.ok(dans_cours("La valeur de la vitesse ne change pas, mais sa **direction** change à chaque instant"), "cours : valeur constante, direction qui change")
V.cle(Q["x8"], [c.startswith("Sa valeur reste la même, mais sa direction change") for c in Q["x8"]["choix"]])
V.ok(FIG["x8_corrige"].count(f"{MF.VD},line width=1.0pt,-") == 4, "x8 : quatre flèches de même longueur, tangentes au cercle")

V.fin()
