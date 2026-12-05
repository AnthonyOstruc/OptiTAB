# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Circuits électriques : intensité et tension » (physique-chimie 3e, notion 528).

Chaque clé est recalculée ou relue dans le cours : sens conventionnel du courant, série (une seule boucle),
symboles normalisés, comptage des nœuds, branche principale et court-circuit, branchement de l'ampèremètre,
conversions A ↔ mA, loi des nœuds, tension d'un fil, additivité en série, égalité en dérivation, prise de terre,
seuils de danger, disjoncteur différentiel, calibre, choix d'un fusible. Réalisme des valeurs (robot, aquarium).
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


COURS = norm((DOSSIER / "cours_530.txt").read_text(encoding="utf-8"))
SOURCES = norm("".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_530.txt", "exercices.txt", "fiche_468.txt")))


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


pos, fr, nb = MF.f, MF.fr, MF.nb


def num(t):
    return float(t.replace(",", "."))


def proche(a, b):
    return abs(a - b) < 1e-9


ENONCES = {"a3", "a4", "a5", "b3", "c2"}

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
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == ENONCES, f"schémas d'énoncé seulement là où il y a un circuit ou des symboles à voir : {sorted(ENONCES)}")
V.ok(all(q["figure"] == q["id"] + "_enonce" and "(figure)" in q["enonce"] for q in V.QUESTIONS if q.get("figure")), "chaque énoncé à schéma y renvoie")
V.ok(not any("(figure)" in q["enonce"] for q in V.QUESTIONS if not q.get("figure")), "aucun énoncé sans schéma n'y renvoie")
V.ok(all("otGreen" not in FIG[q["figure"]] and "green" not in FIG[q["figure"]] for q in V.QUESTIONS if q.get("figure")),
     "schémas d'énoncé sans vert (aucune réponse)")
V.ok("(figure)" in EXO["contexte"] and "otGreen" not in FIG["x_contexte"] and "green" not in FIG["x_contexte"], "contexte : renvoie au schéma, sans vert")
V.ok(all("otGreen" in FIG[q["id"] + "_corrige"] for q in V.QUESTIONS), "chaque schéma de correction porte la réponse en vert")
V.ok("green" not in MF.PREAMBULE_EXTRA.replace("otGreenDark", ""), "styles : écran du multimètre et légendes sans vert (vert réservé aux réponses)")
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
for mot in ("robot", "Lina", "aquarium", "USB", "ventilateur", "buanderie", "lave-linge", "Symbole",
            "0{,}07", "95", "210", "0{,}4", "0{,}52", "0{,}21", "0{,}17", "0{,}14", "0{,}35", "150", "0{,}09", "0{,}65",
            "$40$ mA", "0{,}78", "0{,}13", "40{,}74", "7{,}5", "3{,}9", "2{,}2", "1{,}4", "13{,}6", "6{,}1", "$5$ V", "$30$ V",
            "7{,}2", "0{,}37", "0{,}754", "$14$ mA", "0{,}014", "14{,}74", "1{,}9", "5{,}3", "9{,}1", "0{,}63", "1{,}25"):
    V.ok(absent(mot), f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(not absent("0{,}40") and not absent("230") and not absent("guirlande"), "contrôle du balayage : « 0,40 », « 230 », « guirlande » bien trouvés")

# ================================================================== quiz 1
V.titre("Quiz 1 : le circuit, en série et en dérivation")
V.ok(dans_cours("à l’extérieur du générateur, le courant circule de la borne $+$ vers la borne $-$",
                "le trait long et fin est la borne $+$, le trait court et épais la borne $-$"), "cours : sens du courant, bornes de la pile")
V.cle(Q["a1"], [c == "De la borne $+$ vers la borne $-$." for c in Q["a1"]["choix"]])
pile_h = "\\begin{scope}[shift={(0.000,0.900)},rotate=90.0]"
V.ok(pile_h in FIG["a1_corrige"] and all(a in FIG["a1_corrige"] for a in ("(1.100,1.800) -- (1.500,1.800)", "(2.600,0.500) -- (2.600,0.100)", "(1.500,0.000) -- (1.100,0.000)")),
     "a1 : pile borne + en haut ; courant vers la droite en haut, vers le bas dans la lampe, vers la gauche en bas")
V.ok(dans_cours("si un dipôle est retiré ou grillé, la boucle est ouverte : plus aucun dipôle ne fonctionne"), "cours : en série, un dipôle grillé ouvre la boucle")
V.vf(Q["a2"], False)
V.ok("en série" in Q["a2"]["enonce"] and FIG["a2_corrige"].count("dash pattern") >= 1 and FIG["a2_corrige"].count("circle (0.25)") == 3,
     "a2 : trois lampes en série, la deuxième dessinée grillée")
V.ok([k for k, _ in MF.A3] == ["DEL", "K", "R", "L"] and Q["a3"]["droite"] == [n for _, n in MF.A3]
     and Q["a3"]["gauche"] == [f"Symbole {i}" for i in range(1, 5)], "a3 : symboles 1 à 4 = DEL, interrupteur ouvert, résistance, lampe")
V.ok(all(n not in FIG["a3_enonce"] for n in ("DEL", "interrupteur", "résistance", "lampe")) and "Stealth[length=1.4mm]" in FIG["a3_enonce"],
     "a3 : énoncé sans les noms, DEL avec ses flèches de lumière")
V.ok(dans_cours("Les points où se rejoignent au moins trois fils sont des **nœuds**"), "cours : définition d'un nœud")
nb_branches = 3
V.saisies(Q["a4"], 2 * (nb_branches - 1))
V.ok([int(r) for r in Q["a4"]["refusees"]] == [nb_branches - 1, nb_branches, 2 * (nb_branches - 1) + 4], "a4 : refusées, haut seulement, une par lampe, nœuds + 4 coins")
V.ok("circle (0.055)" not in FIG["a4_enonce"] and FIG["a4_corrige"].count(f"\\fill[{MF.VD}]") == 4, "a4 : nœuds non pointés dans l'énoncé, 4 nœuds verts dans la correction")
V.ok("circle (0.055)" not in FIG["a5_enonce"], "a5 : nœuds non pointés dans l'énoncé")
V.ok("\\begin{scope}[shift={(0.900,2.000)},rotate=0.0]" in FIG["a5_enonce"] and "(1.800,2.000) -- (4.400,2.000)" in FIG["a5_enonce"]
     and "\\begin{scope}[shift={(2.600,1.000)},rotate=-90.0]" in FIG["a5_enonce"] and "\\begin{scope}[shift={(4.400,1.000)},rotate=-90.0]" in FIG["a5_enonce"],
     "a5 : L1 sur le fil principal avant le nœud ; L2 et M entre les mêmes fils (dérivation)")
c5a = Q["a5"]["choix"]
V.cle(Q["a5"], ["dévisse $L_2$, le moteur s’arrête" in c5a[0] and False, "$L_1$ est dans la branche principale" in c5a[1],
                "bornes de $L_2$ par un fil, le moteur continue" in c5a[2] and False, "dévisse $L_1$, $L_2$ s’éteint et le moteur s’arrête" in c5a[3],
                "deux nœuds" in c5a[4]])
V.ok(dans_cours("Un **court-circuit** se produit quand les deux bornes d’un dipôle sont reliées par un fil"), "cours : court-circuit")

# ================================================================== quiz 2
V.titre("Quiz 2 : intensité et loi des nœuds")
V.ok(dans_cours("Insérer l’ampèremètre **en série**", "Relier sa borne **COM** du côté de la borne $-$ du générateur"), "cours : ampèremètre en série, COM vers −")
V.cle(Q["b1"], [c.startswith("En série") for c in Q["b1"]["choix"]])
V.ok("\\begin{scope}[shift={(1.300,1.800)},rotate=0.0]" in FIG["b1_corrige"] and "{COM}" in FIG["b1_corrige"], "b1 : ampèremètre sur le fil, en série, borne COM côté moteur puis borne −")
en_mA = {t.replace("$", "").replace("{,}", ","): v * 1000 for t, v in MF.B2}
V.ok(Q["b2"]["etapes"] == sorted(en_mA, key=en_mA.get), "b2 : ordre croissant après conversion en mA")
ordre_enonce = [t.replace("$", "").replace("{,}", ",") for t, _ in MF.B2]
V.ok(all(f"${t.split(' ')[0].replace(',', '{,}')}$ {t.split(' ')[1]}" in Q["b2"]["enonce"] for t in ordre_enonce)
     and ordre_enonce not in (Q["b2"]["etapes"], Q["b2"]["etapes"][::-1]), "b2 : énoncé dans un autre ordre que la réponse")
V.ok(all(f"${nb(v)}$" in FIG["b2_corrige"] for v in en_mA.values()), "b2 : conversions dans le tableau")
I, I1, I2 = MF.B3["I"], MF.B3["I1"], MF.B3["I2"]
V.saisies(Q["b3"], round(I - I1 - I2, 2))
V.ok([num(r) for r in Q["b3"]["refusees"]] == [round(I + I1 + I2, 2), round(I - I1, 2), round(I - I2, 2)], "b3 : refusées, tout additionné, une branche oubliée (×2)")
V.ok(all(f"${fr(x, 2)}$ A" in FIG["b3_enonce"] for x in (I, I1, I2)) and "$I_3 = $ ?" in FIG["b3_enonce"] and f"${fr(I - I1 - I2, 2)}$ A" in FIG["b3_corrige"],
     "b3 : intensités sur le schéma, I3 inconnue dans l'énoncé, 0,14 A dans la correction")
V.ok(dans_cours("la somme des intensités des courants qui arrivent à un nœud est égale à la somme des intensités des courants qui en repartent"), "cours : loi des nœuds")
V.vf(Q["b4"], proche(MF.B4["I1"] + MF.B4["I2_mA"] / 1000, MF.B4["I"]))
pomp, chauf, ecl = (v for _, v in MF.B5)
tot = pomp + chauf + ecl
c5b = Q["b5"]["choix"]
V.cle(Q["b5"], ["même intensité" in c5b[0] and len({pomp, chauf, ecl}) == 1, f"${fr(tot, 2)}$ A" in c5b[1] and proche(tot, 0.78),
                f"${fr(pomp + chauf + 40, 2)}$ A" in c5b[2] and False, f"${fr(tot - chauf, 2)}$ A" in c5b[3],
                "plus grande que celle de chacun" in c5b[4] and tot > max(pomp, chauf, ecl)])
V.ok(f"$40$ mA" in Q["b5"]["enonce"] and proche(ecl, 0.04) and all(0.03 < v * 230 / 230 < 1 for v in (pomp, chauf, ecl)),
     "b5 : 40 mA = 0,04 A ; intensités réalistes sur 230 V (≈ 21 W, 150 W, 9 W)")

# ================================================================== quiz 3
V.titre("Quiz 3 : tension et sécurité")
V.ok(dans_cours("La tension aux bornes d’un fil de connexion ou d’un interrupteur fermé est nulle."), "cours : tension d'un fil nulle")
V.cle(Q["c1"], [c == "$0$ V." for c in Q["c1"]["choix"]])
V.ok("\\begin{scope}[shift={(1.300,-0.750)},rotate=0.0]" in FIG["c1_corrige"] and "(0.700,0.000) -- (0.700,-0.750)" in FIG["c1_corrige"]
     and "(1.900,-0.750) -- (1.900,0.000)" in FIG["c1_corrige"], "c1 : voltmètre en dérivation aux bornes d'un fil")
UG, UM, U1 = MF.C2["UG"], MF.C2["UM"], MF.C2["U1"]
V.ok(dans_cours("la tension aux bornes du générateur est égale à la **somme** des tensions aux bornes des récepteurs"), "cours : additivité en série")
V.saisies(Q["c2"], round(UG - UM - U1, 1))
V.ok([num(r) for r in Q["c2"]["refusees"]] == [round(UG + UM + U1, 1), round(UG - UM, 1), round(UM + U1, 1)], "c2 : refusées, tout additionné, L1 oubliée, somme des récepteurs connus")
V.ok(all(f"{fr(x)}$ V" in FIG["c2_enonce"] for x in (UG, UM, U1)) and "$U_2 = $ ?" in FIG["c2_enonce"], "c2 : tensions sur le schéma, U2 inconnue")
V.ok(dans_cours("les dipôles branchés en dérivation ont **la même tension** à leurs bornes"), "cours : égalité des tensions en dérivation")
V.vf(Q["c3"], False)
V.ok(FIG["c3_corrige"].count(f"${MF.C3['U']}$ V") == 3, "c3 : 5 V aux bornes de la pile, de la lampe et du ventilateur")
V.ok(dans_cours("La **prise de terre** évacue le courant vers le sol si la carcasse métallique d’un appareil est touchée par un fil"), "cours : prise de terre")
V.cle(Q["c4"], [c.startswith("Évacuer le courant vers le sol") for c in Q["c4"]["choix"]])
V.ok(dans_cours("dès $25$ V environ dans un lieu humide", "Le **disjoncteur différentiel** coupe le courant en cas de fuite vers la terre, par exemple à travers une personne",
                "Débrancher un appareil avant de l’ouvrir ou de le nettoyer", "Remplacer tout câble dont la gaine est abîmée"), "cours : seuils et protections")
c5c = Q["c5"]["choix"]
V.cle(Q["c5"], ["sans la débrancher" in c5c[0] and False, f"${MF.C5['U']}$ V" in c5c[1] and MF.C5["U"] > MF.C5["humide"],
                "Le fusible protège" in c5c[2] and False, "disjoncteur différentiel coupe" in c5c[3], "gaine est abîmée doit être remplacé" in c5c[4]])
k5 = 0.09
V.ok(f"({pos(MF.C5['U'] * k5)},0) circle (0.08)" in FIG["c5_corrige"] and f"({pos(25 * k5)},0.14) rectangle" in FIG["c5_corrige"], "c5 : 30 V au-delà du seuil de 25 V, à l'échelle")

# ================================================================== épreuve
V.titre("Épreuve : le robot de Lina")
X = MF.X
Im, Itm = X["IM"], X["Itemoin_mA"] / 1000
V.ok(all(t in EXO["contexte"] for t in (f"${fr(X['U'])}$ V", f"${fr(Im, 2)}$ A", f"${X['Itemoin_mA']}$ mA", f"${fr(X['Udel'])}$ V", "en dérivation", "branche principale")),
     "contexte : 7,2 V, 0,37 A, 14 mA, 1,9 V, montage")
V.ok(all(a in FIG["x_contexte"] for a in ("\\begin{scope}[shift={(0.700,2.400)},rotate=0.0]", "\\begin{scope}[shift={(5.000,1.800)},rotate=-90.0]",
                                          "\\begin{scope}[shift={(5.000,0.600)},rotate=-90.0]")),
     "contexte : K sur le fil principal ; R puis DEL en série dans la branche témoin, DEL dans le sens passant (vers le bas)")
V.ok(0.5 < X["U"] * Im < 5 and 1.6 < X["Udel"] < 2.2 and 200 < (X["U"] - X["Udel"]) / Itm < 600, "réalisme : moteurs ≈ 2,7 W, DEL rouge 1,9 V, R ≈ 380 Ω")
V.ok(dans_cours("ne laisse passer le courant que dans un sens", "Branchée à l’envers, elle reste éteinte"), "cours : sens passant de la DEL")
V.cle(Q["x1"], [c.startswith("Elle reste éteinte") for c in Q["x1"]["choix"]])
V.ok("\\begin{scope}[shift={(2.400,0.800)},rotate=90.0]" in FIG["x1_corrige"] and "otOrange!85!black" not in FIG["x1_corrige"], "x1 : DEL dessinée contre le courant, éteinte")
V.vf(Q["x2"], True)
V.ok("circle (0.05)" in FIG["x2_corrige"] and "{fil\\\\coupé}" in FIG["x2_corrige"], "x2 : branche de M1 ouverte sur le schéma")
cal = {"10 A": 10000, "200 mA": 200, "20 mA": 20}
best = min((c for c in X["calibres"] if cal[c] >= X["Itemoin_mA"]), key=cal.get)
V.cle(Q["x3"], [c == "$" + best.replace(" ", "$ ") for c in Q["x3"]["choix"]])
V.ok(dans_cours("on choisit le plus petit calibre supérieur à la valeur mesurée"), "cours : choix du calibre")
Itot = 2 * Im + Itm
V.saisies(Q["x4"], round(Itot, 3))
V.ok([num(r) for r in Q["x4"]["refusees"]] == [round(2 * Im + X["Itemoin_mA"], 2), round(2 * Im, 2), round(Im + Itm, 3)], "x4 : refusées, mA non converti, témoin oublié, un seul moteur")
V.ok(f"$I = {fr(Itot, 3)}$ A" in FIG["x4_corrige"] and FIG["x4_corrige"].count(f"${fr(Im, 2)}$ A") >= 2, "x4 : intensités sur le schéma")
V.cle(Q["x5"], [c == f"${fr(X['U'])}$ V" for c in Q["x5"]["choix"]])
V.ok([c for c in Q["x5"]["choix"][1:]] == [f"${fr(X['U'] / 2)}$ V", f"${fr(X['U'] / 3)}$ V", "$0$ V"], "x5 : distracteurs (partage en 2, en 3, zéro)")
UR = X["U"] - X["Udel"]
V.saisies(Q["x6"], round(UR, 1))
V.ok([num(r) for r in Q["x6"]["refusees"]] == [round(X["U"] + X["Udel"], 1), X["Udel"], X["U"]], "x6 : refusées, somme, tension de la DEL, tension de la batterie")
V.ok(f"$U_R = {fr(UR)}$ V" in FIG["x6_corrige"], "x6 : 5,3 V sur le schéma")
c7 = Q["x7"]["choix"]
V.cle(Q["x7"], ["mains sèches est sans danger" in c7[0] and X["U"] < 25, "mains mouillées" in c7[1] and False, "Relier les deux bornes" in c7[2] and False,
                "gaine du câble" in c7[3], "débrancher de la prise" in c7[4]])
V.ok(dans_cours("Si le générateur lui-même est court-circuité, l’intensité devient très grande"), "cours : générateur en court-circuit")
fus = X["fusibles"]
bon = min(f for f in fus if f > Itot)
V.cle(Q["x8"], [c == f"${fr(bon, 2)}$ A" for c in Q["x8"]["choix"]])
V.ok(bon == 1.25 and min(fus) < Itot and all(f / Itot > 5 for f in fus if f > bon), "x8 : 0,63 A fondrait, 4 A et 10 A plus de 5 fois l'intensité normale")
KF = MF.KF
V.ok(all(f"({pos(v * KF)},0) -- ({pos(v * KF)},-0.62)" in FIG["x8_corrige"] for v in fus[:2])
     and f"({pos(Itot * KF)},0) -- ({pos(Itot * KF)},0.55)" in FIG["x8_corrige"], "x8 : fusibles et intensité normale à l'échelle")

V.fin()
