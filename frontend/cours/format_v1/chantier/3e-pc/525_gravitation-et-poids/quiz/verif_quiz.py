# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Gravitation et poids » (physique-chimie 3e, notion 525).

Chaque clé est recalculée : nature de l'interaction gravitationnelle, effet d'un changement de masse ou de
distance (F proportionnelle aux masses, inversement proportionnelle à d²), calcul de F pour Hubble, poids d'un
objet en vol, P = m × g (conversions g → kg, t → kg), m = P / g, poids sur d'autres astres et rangement, orbite
(force vers le centre, ligne droite sans attraction), charge maximale (étagère, câble), somme des masses, longueur
d'une flèche et choix du bon schéma. Réalisme : Hubble à 540 km d'altitude, ballon de basket, smartphone,
camion de 4,5 t, bloc de 600 kg, robot de 140 kg.
Structure, parties, niveaux, vrai-faux, schémas d'énoncé sans vert, longueurs des flèches sur les schémas,
largeurs, données absentes du cours, des exercices et de la fiche.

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


COURS = norm((DOSSIER / "cours_527.txt").read_text(encoding="utf-8"))
SOURCES = norm("".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_527.txt", "exercices.txt", "fiche_465.txt")))


def absent(tok):
    """Donnée absente des sources (un nombre n'est pas confondu avec un autre : 140 ≠ 1 140, 3,6 ≠ 3,65)."""
    motif = re.escape(tok)
    if tok[0].isdigit():
        motif = r"(?<![0-9}{])(?<!\\,)(?<!\{,\})" + motif
    if tok[-1].isdigit():
        motif += r"(?![0-9]|\{,\}[0-9]|\\,[0-9])"
    return re.search(motif, SOURCES) is None


def dans_cours(*morceaux):
    return all(norm(m) in COURS for m in morceaux)


def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


def pos(x):
    return f"{x:.3f}"


def mill(n):
    """Écriture d'un entier avec espace fine des milliers ($5\\,880$)."""
    s = str(int(n))
    return s if len(s) <= 3 else s[:-3] + "\\," + s[-3:]


ENONCES = {"a5", "c5", "x8"}
gT, gL, gM, gJ = MF.G_T, MF.G_L, MF.G_M, MF.G_J

V.titre("Structure")
V.structure()
PP = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [PP[0:2], PP[2:4], PP[4:6]], "quiz 1 : I-II ; quiz 2 : III-IV ; quiz 3 : V-VI")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["parties"] == PP and [q["partie"] for q in EXO["questions"]] == [PP[0], PP[1], PP[2], PP[3], PP[3], PP[4], PP[5], PP[5]],
     "épreuve : les six parties dans l'ordre")
V.ok(EXO["duree"] <= 30 and EXO.get("contexte_figure") == "x_contexte", "épreuve : 30 minutes au plus, schéma de contexte")
ROM = ("I", "II", "III", "IV", "V", "VI")
V.ok(len(PP) == 6 and all(f"## {r}. {p}\n" in COURS for r, p in zip(ROM, PP)), "parties = titres des six sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"].split("\n")[0] for q in V.QUESTIONS), "chaque correction renvoie à son schéma dès l'étape 1")
V.ok(all(q.get("figure_corrige") == q["id"] + "_corrige" and q["id"] + "_corrige" in FIG for q in V.QUESTIONS), "un schéma par correction")
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == ENONCES, f"schémas d'énoncé seulement là où il y a quelque chose à lire : {sorted(ENONCES)}")
V.ok(all(q["figure"] == q["id"] + "_enonce" and "(figure)" in q["enonce"] for q in V.QUESTIONS if q.get("figure")), "chaque énoncé à schéma y renvoie")
V.ok(not any("(figure)" in q["enonce"] for q in V.QUESTIONS if not q.get("figure")), "aucun énoncé sans schéma n'y renvoie")
V.ok(all("otGreen" not in FIG[q["figure"]] and "green" not in FIG[q["figure"]] for q in V.QUESTIONS if q.get("figure")),
     "schémas d'énoncé sans vert (aucune réponse, aucune force verte)")
V.ok("(figure)" in EXO["contexte"] and "otGreen" not in FIG["x_contexte"] and "green" not in FIG["x_contexte"], "contexte : renvoie au schéma, sans vert")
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
V.ok(not any(re.search(r"\bpèse\b", q["enonce"] + "".join(q.get("choix", []))) for q in V.QUESTIONS), "aucun énoncé ne dit « pèse » pour une masse")

V.titre("Largeurs (téléphone)")
from PIL import Image  # noqa: E402
IMG = Path(__file__).resolve().parent / "figures" / "images"
larg = {n: Image.open(IMG / (n + ".png")).size[0] for n in FIG}
V.ok(max(larg.values()) <= 730, f"les {len(FIG)} images font au plus 730 px de large (max {max(larg.values())} px)")

V.titre("Données")
for mot in ("satellite météo", "poire", "Hubble", "basket", "farine", "smartphone", "billes", "gourde", "casque", "station météo",
            "étagère", "carton", "camion", "hélicoptère", "robot",
            "1{,}1", "6{,}91", "9{,}2", "0{,}60", "5{,}9", "190", "1{,}9", "29{,}4", "4{,}8", "7{,}4", "7{,}84", "9{,}92",
            "60", "588", "222", "96", "78{,}4", "4{,}5", "1\\,300", "5\\,800", "56\\,840", "45\\,400", "12\\,784",
            "600", "5\\,880", "10\\,500", "1\\,100", "950", "140", "1\\,372", "224", "104", "65", "87{,}5", "2{,}8", "1{,}75"):
    V.ok(absent(mot), f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(not absent("pomme") and not absent("1\\,025") and not absent("18{,}5"), "contrôle du balayage : « pomme », « 1 025 », « 18,5 » bien trouvés")
V.ok(dans_cours("| Lune | $1{,}6$ |", "| Mars | $3{,}7$ |", "| Jupiter | $24{,}8$ |", "$g \\approx 9{,}8$ N/kg") and (gT, gL, gM, gJ) == (9.8, 1.6, 3.7, 24.8),
     "valeurs de g = tableau du cours")

# ================================================================== quiz 1
V.titre("Quiz 1 : interaction gravitationnelle et poids")
V.ok(dans_cours("C’est une action **à distance** et toujours **attractive**"), "cours : à distance, attractive")
V.cle(Q["a1"], [c == "À distance et attractive." for c in Q["a1"]["choix"]])
V.ok("(0.000,0.000) -- (1.200,0.000)" in FIG["a1_corrige"] and "(4.600,0.000) -- (3.400,0.000)" in FIG["a1_corrige"], "a1 : deux flèches opposées de 1,2 cm, sur la droite des centres")
V.ok(dans_cours("point d’application : le **centre de gravité** G de l’objet"), "cours : le poids part de G")
V.vf(Q["a2"], False)
V.ok("(1.800,1.250) -- (1.800,0.050)" in FIG["a2_corrige"], "a2 : le poids part de G (centre de la poire), vertical, vers le bas")


def effet(chg):
    km, kd = 1, 1
    if "masse" in chg and "double" in chg:
        km = 2
    if "distance" in chg:
        kd = 2 if "double" in chg else (0.5 if "divise" in chg else (3 if "triple" in chg else 1))
    k = km / kd ** 2
    return f"$F$ est multipliée par ${round(k)}$." if k >= 1 else f"$F$ est divisée par ${round(1 / k)}$."


ef = [effet(g) for g in Q["a3"]["gauche"]]
V.ok(ef == Q["a3"]["droite"], f"a3 : effets recalculés avec F = G mA mB / d² {ef}")
V.ok(len(set(Q["a3"]["droite"])) == 4, "a3 : quatre effets différents")
h = MF.HUBBLE
F4 = MF.GRAV * h["mT"] * h["m"] / h["d"] ** 2
V.ok(abs(F4 / 1e4 - 9.17) < 0.01, f"a4 : F = {F4:.4g} N")
V.saisies(Q["a4"], F4 / 1e4, tol=0.05)
V.ok(abs((h["d"] - 6.37e6) / 1e3 - 540) < 1 and 1.0e4 <= h["m"] <= 1.2e4, "réalisme : Hubble à 540 km d'altitude, 11 t")
fausses = {"1,4": MF.GRAV ** 0 * h["mT"] * h["m"] / h["d"] ** 2 / 1e15, "6,3": MF.GRAV * h["mT"] * h["m"] / h["d"] / 1e11,
           "10,8": h["m"] * gT / 1e4, "6,6": h["mT"] * h["m"] / 1e28}
V.ok(all(abs(float(k.replace(",", ".")) - v) < 0.06 for k, v in fausses.items()) and set(fausses) == set(Q["a4"]["refusees"]),
     "a4 : refusées = oubli de G, oubli du carré, m × g, produit des masses")
V.ok(f"{fr(h['mT'] * h['m'] / 1e28, 2)} \\times 10^{{28}}" in FIG["a4_corrige"] and f"{fr(h['d'] ** 2 / 1e13, 2)} \\times 10^{{13}}" in FIG["a4_corrige"]
     and "9{,}2 \\times 10^{4}" in FIG["a4_corrige"], "a4 : calculs du schéma")
P5 = MF.A5["m"] * gT
V.ok(f"${fr(MF.A5['m'], 2)}$ kg" in Q["a5"]["enonce"] and abs(P5 - 5.88) < 1e-9 and 0.55 <= MF.A5["m"] <= 0.65, "a5 : ballon de basket de 0,60 kg (réalisme)")
V.cle(Q["a5"], [True, False, True, False, f"${fr(P5)}$ N" in Q["a5"]["choix"][4]])
xb = 1.9
yb = MF._y_parab(xb)
V.ok(f"({pos(xb)},{pos(yb)}) -- ({pos(xb)},{pos(yb - P5 / MF.A5['ech'])})" in FIG["a5_corrige"], f"a5 : P de {P5 / MF.A5['ech']:.2f} cm (1 cm pour 4 N), depuis le centre")

# ================================================================== quiz 2
V.titre("Quiz 2 : masse et poids, autres astres")
V.ok(dans_cours("| en kg | en N |", "| balance | dynamomètre |"), "cours : masse en kg (balance), poids en N (dynamomètre)")
V.cle(Q["b1"], [c == "La masse du paquet." for c in Q["b1"]["choix"]])
P2 = MF.B2["m_g"] / 1000 * gT
V.ok(abs(P2 - 1.862) < 1e-9 and 150 <= MF.B2["m_g"] <= 230, "b2 : P = 1,862 N ; réalisme, smartphone de 190 g")
V.saisies(Q["b2"], P2, tol=0.05)
V.ok(str(round(MF.B2["m_g"] * gT)) in Q["b2"]["refusees"], "b2 : refusée, la masse laissée en grammes")
m3 = MF.B3["P"] / gT
V.vf(Q["b3"], abs(m3 - 3) < 1e-9)
V.ok("$29{,}4$ N" in FIG["b3_corrige"] and "= 3$ kg" in FIG["b3_corrige"], "b3 : lecture et masse sur le schéma")
poids = {n: m * g for n, m, g, _ in MF.B4}
rang = sorted(poids, key=poids.get)
V.ok(rang == Q["b4"]["etapes"], f"b4 : ordre recalculé {[round(poids[n], 2) for n in rang]} N")
V.ok([n for n, *_ in sorted(MF.B4, key=lambda t: t[1])] != rang, "b4 : piège, l'ordre des masses n'est pas celui des poids")
for n, m, g, lab in MF.B4:
    V.ok(f"${fr(m) if m % 1 else int(m)}$ kg" in Q["b4"]["enonce"] and f"= {fr(g)}$ N/kg" in Q["b4"]["enonce"], f"b4 : {n.lower()} dans l'énoncé")
ordre_enonce = sorted(MF.B4, key=lambda t: Q["b4"]["enonce"].index(t[3].split(",")[0]))
V.ok([t[0] for t in ordre_enonce] != rang, "b4 : l'énoncé ne cite pas les objets dans l'ordre de la réponse")
m5, k5 = MF.B5["m"], MF.B5["ech"]
V.cle(Q["b5"], [True, False, f"= {round(m5 * gM)}$ N" in Q["b5"]["choix"][2] and abs(m5 * gM - 222) < 1e-9, m5 * gM > m5 * gT,
                f"${round(m5 * gL)}$ N" in Q["b5"]["choix"][4]])
for i, g in enumerate((gT, gM, gL)):
    x = 0.55 + 2.25 * i
    V.ok(f"({pos(x)},{pos(0.75)}) -- ({pos(x)},{pos(0.75 - m5 * g / k5)})" in FIG["b5_corrige"], f"b5 : P = {round(m5 * g)} N, flèche de {m5 * g / k5:.2f} cm depuis G")

# ================================================================== quiz 3
V.titre("Quiz 3 : mouvements des astres et situations concrètes")
V.ok(dans_cours("Les satellites artificiels sont retenus autour de la Terre de la même façon"), "cours : satellites retenus par l'attraction")
V.cle(Q["c1"], [c == "L’attraction gravitationnelle de la Terre." for c in Q["c1"]["choix"]])
a = math.radians(45)
x1, y1 = 2.2 * math.cos(a), 2.2 * math.sin(a)
x2, y2 = x1 + 0.95 * math.cos(math.radians(225)), y1 + 0.95 * math.sin(math.radians(225))
V.ok(f"({pos(x1)},{pos(y1)}) -- ({pos(x2)},{pos(y2)})" in FIG["c1_corrige"], "c1 : F dirigée vers le centre de la Terre")
V.ok(dans_cours("Sans attraction, la Lune filerait en ligne droite à vitesse constante"), "cours : sans attraction, ligne droite")
V.vf(Q["c2"], True)
P1 = MF.C3["m"] * gT
n3 = int(MF.C3["max"] // P1)
V.saisies(Q["c3"], n3)
V.ok(n3 == 3 and (n3 + 1) * P1 > MF.C3["max"] and "$235{,}2$ N" in FIG["c3_corrige"] and "$313{,}6$ N" in FIG["c3_corrige"], "c3 : 3 cartons (235,2 N), pas 4 (313,6 N)")
V.ok(str(int(MF.C3["max"] // MF.C3["m"])) in Q["c3"]["refusees"], "c3 : refusée, 300 divisé par la masse")
mt = MF.C4["vide_t"] * 1000 + MF.C4["sable"]
P4 = mt * gT
V.ok(round(P4) == 56840 and mt == 5800, "c4 : 5 800 kg, 56 840 N")
V.cle(Q["c4"], [c == f"${mill(round(P4))}$ N" for c in Q["c4"]["choix"]])
V.ok(round(MF.C4["vide_t"] * 1000 * gT + MF.C4["sable"]) == 45400 and round((MF.C4["vide_t"] + MF.C4["sable"]) * gT) == 12784,
     "c4 : distracteurs (masse + poids ; tonnes non converties ; oubli de g)")
V.ok(8000 <= MF.C4["vide_t"] * 1000 * gT <= 60000, "réalisme : petit camion de 4,5 t, 1,3 t de sable")
P5c = MF.C5["m"] * gT
V.cle(Q["c5"], [f"${mill(round(P5c))}$ N" in Q["c5"]["choix"][0], False, True,
                MF.C5["lourd"] * gT <= MF.C5["max"], MF.C5["leger"] * gT <= MF.C5["max"]])
L5 = P5c / MF.C5["ech"]
V.ok(f"(1.200,0.310) -- (1.200,{pos(0.31 + L5)})" in FIG["c5_corrige"] and f"(1.200,0.000) -- (1.200,{pos(-L5)})" in FIG["c5_corrige"],
     f"c5 : T et P de {L5:.2f} cm (1 cm pour 3 000 N), T au point d'attache, P en G")

# ================================================================== épreuve
V.titre("Épreuve : le robot lunaire")
X = MF.X
V.ok(f"masse ${X['m']}$ kg" in EXO["contexte"] and "$g_{\\text{Lune}} = 1{,}6$ N/kg" in EXO["contexte"], "contexte : 140 kg et g de la Lune")
V.ok(dans_cours("de même valeur $F$, en newtons (N)"), "cours : même valeur")
V.cle(Q["x1"], [c == "Elles ont la même valeur." for c in Q["x1"]["choix"]])
V.ok("(4.500,0.000) -- (3.300,0.000)" in FIG["x1_corrige"] and "(0.000,0.000) -- (1.200,0.000)" in FIG["x1_corrige"], "x1 : flèches de même longueur")
V.vf(Q["x2"], False)
PT, PL = X["m"] * gT, X["m"] * gL
V.saisies(Q["x3"], round(PT))
V.ok(round(PT) == 1372 and "1\\,372" in FIG["x3_corrige"], "x3 : 1 372 N")
V.cle(Q["x4"], [c.startswith(f"Sa masse reste ${X['m']}$ kg") for c in Q["x4"]["choix"]])
V.ok("224" not in FIG["x4_corrige"], "x4 : le schéma ne donne pas la réponse de la question suivante")
V.saisies(Q["x5"], round(PL))
V.ok(fr(X["m"] / gL) in Q["x5"]["refusees"][2].replace(",", "{,}"), "x5 : refusée, masse divisée par g")
V.cle(Q["x6"], [False, True, True, False, True])
m7 = X["bras"] / gL
V.saisies(Q["x7"], m7)
V.ok(abs(m7 - 65) < 1e-9 and fr(X["bras"] / gT) in Q["x7"]["explication"], "x7 : 65 kg ; erreur avec g de la Terre (10,6 kg)")
L8 = PL / X["ech"]
bons = [l for l, (dep, L) in MF.X8.items() if dep == "G" and abs(L - L8) < 1e-9]
V.ok(bons == ["C"] and abs(MF.X8["A"][1] - 1.75) < 1e-9 and MF.X8["B"][0] == "contact", "x8 : seul C est juste (A : 1,75 cm = la masse ; B : pas en G)")
V.cle(Q["x8"], [c == f"Le schéma {bons[0]}." for c in Q["x8"]["choix"]])
V.ok(f"${fr(L8)}$ cm" in Q["x8"]["explication"] and "2{,}8 = " not in FIG["x8_enonce"], "x8 : 2,8 cm dans la correction, rien dans l'énoncé")
for i, l in enumerate("ABC"):
    dep, L = MF.X8[l]
    y0 = 0.555 * 0.85 if dep == "G" else 0.0
    xg = 2.2 * i + 0.65 * 0.85
    xe = xg + L * math.cos(math.radians(-90))
    V.ok(f"({pos(xg)},{pos(y0)}) -- ({pos(xe)},{pos(y0 - L)})" in FIG["x8_enonce"], f"x8 : schéma {l}, flèche de {L:.2f} cm")

V.fin()
