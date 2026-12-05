# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Puissance et énergie électriques » (physique-chimie 3e, notion 530).

Chaque clé est recalculée ou relue dans le cours : unité de puissance, puissance ou énergie, I = P ÷ U,
comparaison de puissances (kW → W), intensité totale d'un circuit et disjoncteur, E = P × t avec les conversions
de durées (min → h, min → s), Wh / kWh / J, relevés du compteur et coût, économies (DEL, veille), unités.
Épreuve : la piscine de Mathéo. Réalisme des valeurs (puissances d'appareils courants, consommation d'un foyer).
Structure, parties, niveaux, vrai-faux, schémas d'énoncé sans vert et sans réponse, largeurs, données absentes
du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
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


COURS = norm((DOSSIER / "cours_532.txt").read_text(encoding="utf-8"))
SOURCES = norm("".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_532.txt", "exercices.txt", "fiche_470.txt")))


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
    return abs(a - b) < tol


ENONCES = {"a5", "b5"}

V.titre("Structure")
V.structure()
PP = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [PP[0:2], PP[2:4], PP[4:6]], "quiz 1 : I-II ; quiz 2 : III-IV ; quiz 3 : V-VI")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for b in V.QUIZ["quiz"][:3] for q in b["questions"]] == list("DDEEA" "DEEEA" "DEEEA"), "niveaux : D D E E A, puis D E E E A (×2)")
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
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == ENONCES, f"schémas d'énoncé seulement là où il y a un montage ou des relevés à lire : {sorted(ENONCES)}")
V.ok(all(q["figure"] == q["id"] + "_enonce" and "(figure)" in q["enonce"] for q in V.QUESTIONS if q.get("figure")), "chaque énoncé à schéma y renvoie")
V.ok(not any("(figure)" in q["enonce"] for q in V.QUESTIONS if not q.get("figure")), "aucun énoncé sans schéma n'y renvoie")
V.ok(all("otGreen" not in FIG[q["figure"]] and "green" not in FIG[q["figure"]] for q in V.QUESTIONS if q.get("figure")),
     "schémas d'énoncé sans vert (aucune réponse)")
V.ok("(figure)" in EXO["contexte"] and "otGreen" not in FIG["x_contexte"] and "green" not in FIG["x_contexte"], "contexte : renvoie au schéma, sans vert")
V.ok(all("otGreen" in FIG[q["id"] + "_corrige"] for q in V.QUESTIONS), "chaque schéma de correction porte la réponse en vert")
V.ok("green" not in MF.PREAMBULE_EXTRA.replace("otGreenDark", ""), "styles : légendes sans vert (vert réservé aux réponses)")
V.ok(MF.BLEU.startswith("blue") and MF.ROUGE.startswith("red"), "énergie électrique en bleu, courant en rouge")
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
for mot in ("3{,}4", "1\\,380", "0{,}65", "1\\,350", "85", "0{,}07", "1\\,750", "2\\,100", "16{,}7", "7{,}6", "Inès", "fer à repasser",
            "264", "225", "2{,}7", "2{,}8", "9{,}24", "35", "280", "2{,}1", "0{,}7", "850", "204\\,000", "750", "1{,}125", "gaufrier",
            "déshumidificateur", "18\\,347", "18\\,706", "359", "0{,}25", "1{,}4", "217", "42", "3\\,780", "630", "3{,}15", "halogène",
            "imprimante", "17\\,520", "17{,}5", "8\\,760", "2\\,400", "720", "1\\,728\\,000", "0{,}48", "0{,}288", "28\\,800",
            "piscine", "Mathéo", "pompe", "920", "3\\,450", "7{,}36", "883{,}2", "220{,}8", "221", "5{,}52", "400", "4{,}4", "2{,}96",
            "355{,}2", "88{,}8", "1{,}035", "62{,}1", "3{,}726", "3\\,726\\,000"):
    V.ok(absent(mot), f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(not absent("2\\,200") and not absent("0{,}20") and not absent("sèche-cheveux"), "contrôle du balayage : « 2 200 », « 0,20 », « sèche-cheveux » bien trouvés")

# ================================================================== quiz 1
V.titre("Quiz 1 : la puissance et l'intensité")
V.ok(dans_cours("Elle s’exprime en **watts** (W). On utilise aussi le kilowatt : $1$ kW $= 1\\,000$ W."), "cours : le watt, 1 kW = 1 000 W")
V.cle(Q["a1"], [c == "Le watt (W)." for c in Q["a1"]["choix"]])
V.ok(dans_cours("le wattheure (Wh) et le kilowattheure (kWh) sont des unités d’énergie"), "cours : W et Wh")
A2 = MF.A2
V.vf(Q["a2"], all(proche(A2["P"] * m / 60, A2["P"]) for m, _ in A2["durees"]))
V.ok([round(A2["P"] * m / 60, 2) for m, _ in A2["durees"]] == [1.7, 3.4, 5.1] and all(f"${fr(A2['P'] * m / 60)}$ kWh" in FIG["a2_corrige"] for m, _ in A2["durees"]),
     "a2 : 1,7 / 3,4 / 5,1 kWh sur les barres")
V.ok(dans_cours("$$P = U \\times I$$", "avec $P$ en watts (W), $U$ en volts (V) et $I$ en ampères (A)"), "cours : P = U × I")
P3, U3 = MF.A3["P"], MF.A3["U"]
V.saisies(Q["a3"], P3 / U3)
V.ok([num(r) for r in Q["a3"]["refusees"]] == [P3 * U3, round(U3 / P3, 2), P3 / 1000], "a3 : refusées, produit, U ÷ P, puissance en kW")
V.ok(proche(P3 / U3, 6) and f"${fr(P3, 0)}$ W" in FIG["a3_corrige"], "a3 : 6 A, plaque de la cafetière")
V.ok(Q["a4"]["etapes"] == [t for t, _ in sorted(MF.A4, key=lambda c: c[1])], "a4 : ordre croissant après conversion en W")
V.ok(all(proche(num(t.rsplit(" ", 1)[0]) * (1000 if "kW" in t else 1), v) for t, v in MF.A4), "a4 : conversions justes")
ordre_enonce = [t for t, _ in MF.A4]
V.ok(ordre_enonce not in (Q["a4"]["etapes"], Q["a4"]["etapes"][::-1]) and all(MF.valeur_tex(t) in Q["a4"]["enonce"] for t in ordre_enonce)
     and [Q["a4"]["enonce"].index(MF.valeur_tex(t)) for t in ordre_enonce] == sorted(Q["a4"]["enonce"].index(MF.valeur_tex(t)) for t in ordre_enonce),
     "a4 : énoncé dans l'ordre de A4, différent de la réponse")
V.ok(all(f"${fr(v, 0)}$" in FIG["a4_corrige"] for _, v in MF.A4), "a4 : conversions dans le tableau")
V.ok(dans_cours("l’intensité dans le circuit est la somme des intensités de chaque appareil",
                "coupe le courant si l’intensité dépasse sa valeur nominale"), "cours : disjoncteur, intensités additionnées")
(_, P51), (_, P52) = MF.A5["app"]
U5, cal = MF.A5["U"], MF.A5["cal"]
i1, i2 = P51 / U5, P52 / U5
c5a = Q["a5"]["choix"]
V.cle(Q["a5"], [f"${fr(i1 + i2)}$ A" in c5a[0], "ne coupe pas" in c5a[1] and i1 + i2 <= cal, "seule la plus grande" in c5a[2] and False,
                c5a[3] == "Le disjoncteur coupe le courant." and i1 + i2 > cal, f"${fr(i1)}$ A" in c5a[4] and "radiateur seul" in c5a[4]])
V.ok(i1 < cal and i2 < cal < i1 + i2, "a5 : chaque appareil sous 16 A, le total au-dessus")
V.ok(f"${cal}$ A" in FIG["a5_enonce"] and f"${fr(P51, 0)}$ W" in FIG["a5_enonce"] and "approx" not in FIG["a5_enonce"]
     and f"{fr(i1 + i2)}" in FIG["a5_corrige"], "a5 : puissances dans l'énoncé, intensités seulement dans la correction")

# ================================================================== quiz 2
V.titre("Quiz 2 : l'énergie, le compteur et la facture")
V.ok(dans_cours("$$E = P \\times t$$", "avec $P$ en watts (W) et $t$ en secondes (s), $E$ est en **joules** (J)",
                "avec $P$ en kilowatts (kW) et $t$ en heures (h), $E$ est en **kilowattheures** (kWh)"), "cours : E = P × t et ses unités")
V.cle(Q["b1"], [c == "$E = P \\times t$" for c in Q["b1"]["choix"]])
B2 = MF.B2
eb, ef = B2["box_W"] * B2["box_h"], B2["four_kW"] * 1000 * B2["four_min"] / 60
V.vf(Q["b2"], eb > ef)
V.ok(proche(eb, 264) and proche(ef, 225) and f"${eb}$ Wh" in Q["b2"]["explication"] and f"${fr(ef, 0)}$ Wh" in Q["b2"]["explication"], "b2 : 264 Wh et 225 Wh")
V.ok(dans_cours("Dans $E = P \\times t$ avec des kWh, la durée doit être en heures"), "cours : la durée en heures")
B3 = MF.B3
t3 = B3["h"] + B3["min"] / 60
V.saisies(Q["b3"], round(B3["P"] * t3, 6))
V.ok([num(r) for r in Q["b3"]["refusees"]] == [round(B3["P"] * (B3["h"] + B3["min"] / 100), 2), B3["P"] * B3["min"], round(B3["P"] * t3 * 1000)],
     "b3 : refusées, 3,30 h, minutes, Wh")
res4 = [MF.resultat_b4(c) for c in MF.B4]
V.ok([round(r, 6) for r in res4] == [280, 0.7, 204000, 1.125], "b4 : 280 Wh ; 0,7 kWh ; 204 000 J ; 1,125 kWh")
V.ok(Q["b4"]["droite"] == [MF.ecrit_b4(c) for c in MF.B4] and len(set(Q["b4"]["droite"])) == 4, "b4 : énergies recalculées, dans l'ordre des appareils")
V.ok(all(t in g for g, t in zip(Q["b4"]["gauche"], ("$35$ W pendant $8$ h", "$2{,}1$ kW pendant $20$ min", "$850$ W pendant $240$ s", "$750$ W pendant $1$ h $30$ min")))
     and [(c[1], c[2]) for c in MF.B4] == [(35, 28800), (2100, 1200), (850, 240), (750, 5400)], "b4 : données de l'énoncé = données du calcul")
V.ok(dans_cours("La différence entre deux relevés donne l’énergie consommée entre ces deux dates.",
                "ne diminue pas l’énergie consommée, mais réduit la facture", "On paie l’énergie consommée (en kWh), pas la puissance"),
     "cours : relevés, heures creuses, on paie l'énergie")
B5 = MF.B5
d = B5["r2"] - B5["r1"]
rad = B5["rad_kW"] * B5["rad_h"] * B5["jours"]
c5b = Q["b5"]["choix"]
V.cle(Q["b5"], ["mesure la puissance" in c5b[0] and False, f"${d}$ kWh" in c5b[1], "heures creuses diminue" in c5b[2] and False,
                f"environ ${round(d * B5['prix'])}$ €" in c5b[3] and abs(d * B5["prix"] - 90) < 0.5, f"${fr(rad, 0)}$ kWh" in c5b[4] and rad > d / 2])
V.ok(d == 359 and proche(rad, 217) and 150 < d < 600, "b5 : 359 kWh en un mois (foyer chauffé à l'électricité), radiateur 217 kWh")
V.ok(f"${fr(B5['r1'], 0)}$ kWh" in FIG["b5_enonce"] and f"{d}$ kWh" not in FIG["b5_enonce"] and f"{d}$ kWh" in FIG["b5_corrige"], "b5 : relevés dans l'énoncé, différence seulement dans la correction")

# ================================================================== quiz 3
V.titre("Quiz 3 : économiser l'énergie, choisir ses unités")
V.ok(dans_cours("on économise de l’énergie en utilisant des appareils moins puissants pour le même service, ou en les faisant fonctionner moins longtemps"),
     "cours : agir sur la puissance ou la durée")
V.cle(Q["c1"], [c.startswith("Utiliser un appareil moins puissant") for c in Q["c1"]["choix"]])
C2 = MF.C2
eco = (C2["Ph"] - C2["Pd"]) * C2["h"] * C2["j"] / 1000
V.saisies(Q["c2"], round(eco, 6))
V.ok([num(r) for r in Q["c2"]["refusees"]] == [round(eco * 1000), round(C2["Ph"] * C2["h"] * C2["j"] / 1000, 2), round((C2["Ph"] - C2["Pd"]) * C2["h"] / 1000, 3)],
     "c2 : refusées, Wh, halogène seule, un seul jour")
V.ok(5 < C2["Pd"] < 12 and 30 < C2["Ph"] < 60, "c2 : puissances réalistes (DEL de 7 W, halogène de 42 W)")
e3 = MF.C3["P"] * 24 * 365 / 1000
V.vf(Q["c3"], e3 < MF.C3["seuil"])
V.ok(f"${fr(e3)}$ kWh" in Q["c3"]["explication"] and f"{fr(e3 * 1000, 0)}$ Wh" in FIG["c3_corrige"], "c3 : 17 520 Wh, soit 17,5 kWh")
V.ok(dans_cours("Dans $E = P \\times t$, on associe W et s (joules), W et h (Wh) ou kW et h (kWh).", "$1$ Wh $= 3\\,600$ J"), "cours : associations d'unités")
V.cle(Q["c4"], [c == "$P$ en watts et $t$ en secondes." for c in Q["c4"]["choix"]])
P5, m5 = MF.C5["P"], MF.C5["min"]
eJ, ekWh = P5 * m5 * 60, P5 / 1000 * m5 / 60
c5c = Q["c5"]["choix"]
V.cle(Q["c5"], [f"= {fr(eJ, 0)}$ J" in c5c[0], f"\\times {m5} = {fr(P5 * m5, 0)}$ J" in c5c[1] and proche(P5 * m5, eJ),
                f"= {fr(ekWh, 2)}$ kWh" in c5c[2], f"0{{,}}{m5} = {fr(P5 / 1000 * m5 / 100, 3)}$ kWh" in c5c[3] and proche(m5 / 100, m5 / 60),
                proche(ekWh * 3.6e6, eJ) and f"$= {fr(eJ, 0)}$ J" in c5c[4]])
V.ok(dans_cours("$$1 \\text{ kWh} = 3{,}6 \\times 10^{6} \\text{ J}$$"), "cours : 1 kWh = 3,6 × 10⁶ J")

# ================================================================== épreuve
V.titre("Épreuve : la piscine de Mathéo")
X = MF.X
V.ok(all(t in EXO["contexte"] for t in (f"${X['h']}$ h par jour", f"${X['jours']}$ jours", f"${fr(X['prix'], 2)}$ €")), "contexte : durée, saison, prix")
V.ok(all(f"${fr(p, 0)}$ W" in FIG["x_contexte"] for p in (X["P1"], X["P2"])) and FIG["x_contexte"].count("$230$ V") == 2, "contexte : les deux plaques")
V.ok(500 < X["P1"] < 1500 and 2000 < X["P2"] < 5000 and X["P2"] / X["U"] < 16, "réalisme : pompe de filtration ≈ 1 kW, pompe à chaleur ≈ 3,5 kW sur 16 A")
V.cle(Q["x1"], [c.startswith("C’est sa puissance nominale") for c in Q["x1"]["choix"]])
V.vf(Q["x2"], X["P2"] / X["U"] > X["P1"] / X["U"])
V.ok(proche(X["P1"] / X["U"], 4) and proche(X["P2"] / X["U"], 15), "x2 : 4 A et 15 A")
e1 = X["P1"] / 1000 * X["h"]
V.saisies(Q["x3"], round(e1, 6))
V.ok([num(r) for r in Q["x3"]["refusees"]] == [X["P1"] * X["h"], X["P1"] / X["h"], round(e1 * 100)], "x3 : refusées, Wh, P ÷ t, virgule oubliée")
cout = e1 * X["jours"] * X["prix"]
V.cle(Q["x4"], [c == f"Environ ${round(cout)}$ €." for c in Q["x4"]["choix"]])
V.ok(Q["x4"]["choix"][1:] == [f"Environ ${fr(e1 * X['prix'], 2)}$ €.", f"Environ ${round(e1 * X['jours'])}$ €.", f"Environ ${fr(X['P1'] * X['jours'] * X['prix'], 0)}$ €."],
     "x4 : distracteurs, un jour, kWh non multipliés par le prix, watts")
V.cle(Q["x5"], [c.startswith("Réduire la durée") for c in Q["x5"]["choix"]])
V.ok(f"{fr(X['P1'] / 1000 * X['h_reduit'], 2)}$ kWh" in Q["x5"]["explication"], "x5 : 5,52 kWh par jour avec 6 h")
e2 = X["Pv"] / 1000 * X["hv"]
c6 = Q["x6"]["choix"]
V.cle(Q["x6"], ["consomme plus" in c6[0] and e2 > e1, f"${fr(e2)}$ kWh" in c6[1], f"${fr(e1 - e2, 2)}$ kWh" in c6[2],
                "$€." in c6[3] and False, "dépasserait $85$ €" in c6[4] and (e1 - e2) * X["jours"] * X["prix"] > 85])
e7 = X["P2"] / 1000 * X["min2"] / 60
V.saisies(Q["x7"], round(e7, 6))
V.ok([num(r) for r in Q["x7"]["refusees"]] == [round(X["P2"] / 1000 * X["min2"], 1), round(X["P2"] / 1000 * X["min2"] / 100, 3), round(e7 * 1000)],
     "x7 : refusées, minutes, 0,18 h, Wh")
V.cle(Q["x8"], [c == f"${fr(e7 * 3.6, 3)} \\times 10^{{6}}$ J" for c in Q["x8"]["choix"]])
V.ok(proche(X["P2"] * X["min2"] * 60, e7 * 3.6e6, 1e-3) and Q["x8"]["choix"][1:] == [f"${fr(e7 * 3600, 0)}$ J", f"${fr(X['P2'] * X['min2'], 0)}$ J", f"${fr(e7, 3)} \\times 10^{{3}}$ J"],
     "x8 : 3 450 W × 1 080 s = même énergie ; distracteurs ×3 600, minutes, ×1 000")

V.fin()
