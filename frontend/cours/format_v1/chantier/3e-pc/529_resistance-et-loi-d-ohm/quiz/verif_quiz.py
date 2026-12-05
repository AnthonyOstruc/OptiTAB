# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Résistance et loi d'Ohm » (physique-chimie 3e, notion 529).

Chaque clé est recalculée ou relue dans le cours : unité et conversions (kΩ → Ω), comparaison de résistances,
effet d'une résistance en série (intensité la même partout, la résistance ne « consomme » pas le courant),
loi d'Ohm et ses trois écritures (mA → A, kΩ → Ω), caractéristiques (droite par l'origine, pente), effet Joule
(électrique → thermique, effet utile ou perte), thermistance et photorésistance (I = U ÷ R sous tension fixe),
modèle de thermistance du cours pour le réfrigérateur. Épreuve : gilet chauffant (loi d'Ohm, additivité, seuil).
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


COURS = norm((DOSSIER / "cours_531.txt").read_text(encoding="utf-8"))
SOURCES = norm("".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_531.txt", "exercices.txt", "fiche_469.txt")))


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
    return float(t.replace(",", ".").replace(" ", ""))


def proche(a, b, tol=1e-9):
    return abs(a - b) < tol


ENONCES = {"a5", "b5", "c5"}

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
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == ENONCES, f"schémas d'énoncé seulement là où il y a un circuit, un graphique ou un tableau à lire : {sorted(ENONCES)}")
V.ok(all(q["figure"] == q["id"] + "_enonce" and "(figure)" in q["enonce"] for q in V.QUESTIONS if q.get("figure")), "chaque énoncé à schéma y renvoie")
V.ok(not any("(figure)" in q["enonce"] for q in V.QUESTIONS if not q.get("figure")), "aucun énoncé sans schéma n'y renvoie")
V.ok(all("otGreen" not in FIG[q["figure"]] and "green" not in FIG[q["figure"]] for q in V.QUESTIONS if q.get("figure")),
     "schémas d'énoncé sans vert (aucune réponse)")
V.ok("(figure" in EXO["contexte"] and "otGreen" not in FIG["x_contexte"] and "green" not in FIG["x_contexte"], "contexte : renvoie au schéma, sans vert")
V.ok(all("otGreen" in FIG[q["id"] + "_corrige"] for q in V.QUESTIONS), "chaque schéma de correction porte la réponse en vert")
V.ok("green" not in MF.PREAMBULE_EXTRA.replace("otGreenDark", ""), "styles : écrans et légendes sans vert (vert réservé aux réponses)")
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
for mot in ("6{,}8", "0{,}82", "1\\,500", "680", "1{,}1", "0{,}42", "0{,}27", "ventilateur", "Chloé", "68", "0{,}025", "1{,}7", "1\\,700",
            "150", "6{,}3", "42", "0{,}042", "120", "0{,}065", "7{,}8", "9{,}9", "550", "0{,}018", "4{,}2", "0{,}014", "2{,}5", "0{,}004",
            "125", "0{,}04", "$15$ k", "4{,}5", "0{,}3", "3{,}3", "33{,}6", "27{,}3", "22{,}3", "18{,}3", "27\\,300", "22\\,300", "réfrigérateur",
            "Yanis", "gilet", "7{,}4", "1{,}85", "3{,}6", "0{,}9", "3{,}8", "7{,}5", "32", "0{,}48", "0{,}44", "0{,}52"):
    V.ok(absent(mot), f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(not absent("47") and not absent("2{,}2") and not absent("couveuse"), "contrôle du balayage : « 47 », « 2,2 », « couveuse » bien trouvés")

# ================================================================== quiz 1
V.titre("Quiz 1 : la résistance et son effet dans un circuit")
V.ok(dans_cours("exprimée en **ohms** (symbole $\\Omega$)", "$1$ k$\\Omega$ (kiloohm) $= 1\\,000$ $\\Omega$"), "cours : l'ohm, 1 kΩ = 1 000 Ω")
V.cle(Q["a1"], [c.startswith("L’ohm") for c in Q["a1"]["choix"]])
V.ok(dans_cours("On place donc en série une **résistance de protection**, qui limite l’intensité."), "cours : résistance de protection d'une DEL")
V.vf(Q["a2"], True)
V.ok(all(t in FIG["a2_corrige"] for t in ("résistance de", "{DEL}")) and "otGreen" in FIG["a2_corrige"], "a2 : résistance et DEL en série sur le schéma")
V.saisies(Q["a3"], MF.A3["kohm"] * 1000)
V.ok([num(r) for r in Q["a3"]["refusees"]] == [MF.A3["kohm"], MF.A3["kohm"] / 1000, MF.A3["kohm"] * 10, MF.A3["kohm"] * 100],
     "a3 : refusées, non converti, divisé par 1 000, ×10, ×100")
V.ok(f"${nb(MF.A3['kohm'] * 1000)}$ $\\Omega$" in FIG["a3_corrige"], "a3 : 6 800 Ω sur le schéma")
V.ok(Q["a4"]["etapes"] == [t for t, _ in sorted(MF.A4, key=lambda c: c[1])], "a4 : ordre croissant après conversion en Ω")
V.ok(all(proche(num(t.rsplit(" ", 1)[0]) * (1000 if "k" in t else 1), v) for t, v in MF.A4), "a4 : conversions justes")
ordre_enonce = [t for t, _ in MF.A4]
V.ok(ordre_enonce not in (Q["a4"]["etapes"], Q["a4"]["etapes"][::-1])
     and all(f"${t.split(' ')[0].replace(',', '{,}')}$ k$\\Omega$" in Q["a4"]["enonce"] for t in ordre_enonce if "k" in t)
     and "$680$ $\\Omega$" in Q["a4"]["enonce"] and "$1\\,500$ $\\Omega$" in Q["a4"]["enonce"], "a4 : énoncé dans un autre ordre que la réponse")
V.ok(all(f"${nb(v)}$" in FIG["a4_corrige"] for _, v in MF.A4), "a4 : conversions dans le tableau")
V.ok(dans_cours("Dans un circuit en série, ajouter une résistance fait **diminuer l’intensité** du courant. Plus la résistance est grande, plus l’intensité est faible.",
                "il est donc indifférent de placer la résistance avant ou après la lampe", "Une résistance ne « mange » pas une partie du courant"),
     "cours : effet d'une résistance en série, place indifférente, rien n'est consommé")
c5a = Q["a5"]["choix"]
I0, I1 = MF.A5["I0"], MF.A5["I1"]
V.cle(Q["a5"], ["moins vite" in c5a[0] and I1 < I0, f"${fr(I0 - I1, 2)}$ A" in c5a[1] and False, f"aussi ${fr(I1, 2)}$ A" in c5a[2],
                f"inférieure à ${fr(I1, 2)}$ A" in c5a[3] and "plus grande" in c5a[3], "changerait l’intensité" in c5a[4] and False])
V.ok(f"${fr(I0, 2)}$ A" in Q["a5"]["enonce"] and f"${fr(I1, 2)}$ A" in Q["a5"]["enonce"] and "\\begin{scope}[shift={(0.700,1.800)},rotate=0.0]" in FIG["a5_enonce"]
     and "\\begin{scope}[shift={(2.200,1.800)},rotate=0.0]" in FIG["a5_enonce"] and "\\begin{scope}[shift={(3.000,0.900)},rotate=-90.0]" in FIG["a5_enonce"],
     "a5 : pile, ampèremètre, résistance et moteur dans une seule boucle")

# ================================================================== quiz 2
V.titre("Quiz 2 : la loi d'Ohm")
V.ok(dans_cours("$$U = R \\times I$$", "avec $U$ en volts (V), $R$ en ohms ($\\Omega$) et $I$ en ampères (A)"), "cours : loi d'Ohm et unités")
V.cle(Q["b1"], [c == "$U = R \\times I$" for c in Q["b1"]["choix"]])
V.ok("$U = R \\times I$" in FIG["b1_corrige"], "b1 : la formule encadrée")
R2, i2 = MF.B2["R"], MF.B2["I_mA"]
V.vf(Q["b2"], proche(R2 * i2 / 1000, 1700))
V.ok(proche(R2 * i2 / 1000, 1.7) and f"$U = {R2} \\times {fr(i2 / 1000, 3)} = {fr(R2 * i2 / 1000)}$ V" in FIG["b2_corrige"], "b2 : 68 × 0,025 = 1,7 V sur le schéma")
V.ok(dans_cours("Avec $I = 20$ mA, il faut écrire $I = 0{,}020$ A dans la loi d’Ohm."), "cours : intensité en ampères")
R3, U3 = MF.B3["R"], MF.B3["U"]
V.saisies(Q["b3"], round(U3 / R3 * 1000, 6))
V.ok([num(r) for r in Q["b3"]["refusees"]] == [round(U3 / R3, 3), round(U3 * R3, 1), round(R3 / U3, 1)], "b3 : refusées, en A, produit, R ÷ U")
res4 = [MF.cas_b4(c) for c in MF.B4]
V.ok(Q["b4"]["droite"] == [r[1] for r in res4], "b4 : résultats recalculés dans l'ordre des données")
V.ok([round(r[2], 6) for r in res4] == [7.8, 0.018, 300, 10], "b4 : 7,8 V ; 0,018 A ; 300 Ω ; 10 V")
V.ok(Q["b4"]["gauche"] == [r[0].replace(", ", " et ") for r in res4], "b4 : données de l'énoncé = données du schéma")
V.ok(len({r[1] for r in res4}) == 4, "b4 : quatre résultats différents")
V.ok(dans_cours("Plus la résistance est grande, plus la droite est pentue.",
                "La loi d’Ohm ne s’applique qu’aux conducteurs ohmiques, dont la caractéristique est une droite passant par l’origine."),
     "cours : pente et conducteurs ohmiques")
B5 = MF.B5
c5b = Q["b5"]["choix"]
u_l = [MF.u_lampe(i) / i for i in (0.01, 0.03, 0.05)]
V.cle(Q["b5"], ["dipôle 2 obéit" in c5b[0] and proche(u_l[0], u_l[2]), "dipôle 1 est un conducteur ohmique" in c5b[1],
                "$2{,}5$ V" in c5b[2] and proche(2.5 / B5["R1"], 0.2), f"$U = {nb(B5['R1'] * B5['lect'])}$ V" in c5b[3] and proche(B5["R1"] * B5["lect"], 5),
                "plus pentue" in c5b[4]])
V.ok(u_l[0] < u_l[1] < u_l[2] and MF.u_lampe(B5["imax"]) < B5["umax"] and B5["R1"] * B5["imax"] < B5["umax"],
     "b5 : lampe à résistance croissante, courbes dans le graphique")
V.ok(f"(0,0) -- ({pos(B5['imax'] * B5['kx'])},{pos(B5['R1'] * B5['imax'] * B5['ky'])})" in FIG["b5_enonce"], "b5 : droite U = 125 I tracée à l'échelle")
V.ok(f"({pos(B5['lect'] * B5['kx'])},{pos(B5['R1'] * B5['lect'] * B5['ky'])}) circle" in FIG["b5_corrige"] and "\\dashed" not in FIG["b5_enonce"]
     and "rappel" not in FIG["b5_enonce"], "b5 : lecture (0,04 A ; 5 V) seulement dans la correction")

# ================================================================== quiz 3
V.titre("Quiz 3 : effet Joule et capteurs")
V.ok(dans_cours("une partie de l’énergie électrique est convertie en énergie thermique. C’est l’**effet Joule**."), "cours : effet Joule")
V.cle(Q["c1"], [c == "En énergie thermique." for c in Q["c1"]["choix"]])
V.ok("red!70!black" in FIG["c1_corrige"] and "blue!65!black" in FIG["c1_corrige"], "c1 : électrique en bleu, thermique en rouge")
V.ok(dans_cours("Dans les câbles, les ordinateurs ou les chargeurs, l’effet Joule est une perte d’énergie.",
                "Le radiateur électrique, le grille-pain, la bouilloire"), "cours : effet recherché ou perte")
V.cle(Q["c2"], [c.startswith("Le chargeur") for c in Q["c2"]["choix"]])
V.ok(dans_cours("pour la plupart d’entre elles, elle diminue quand la température augmente",
                "Sous une tension fixe, l’intensité varie en sens contraire de la résistance"), "cours : thermistance, sens de variation")
V.vf(Q["c3"], True)
U4, R4 = MF.C4["U"], MF.C4["R_k"] * 1000
V.saisies(Q["c4"], round(U4 / R4 * 1000, 6))
V.ok([num(r) for r in Q["c4"]["refusees"]] == [round(U4 / R4 * 1e6, 6), round(U4 / R4, 6), U4 * R4], "c4 : refusées, ×1 000 de trop, en A, produit")
V.ok("\\begin{scope}[shift={(3.000,0.900)},rotate=-90.0]" in FIG["c4_corrige"] and "ecran" in FIG["c4_corrige"], "c4 : photorésistance dans la boucle")
V.ok(dans_cours("en convertissant les k$\\Omega$ en $\\Omega$"), "cours : convertir les kΩ")
U5 = MF.C5["U"]
r = {t: MF.r_ctn(t) for t in MF.C5["temps"]}
V.ok(all(f"${fr(r[t])}$ k$\\Omega$" in FIG["c5_enonce"] for t in r) and "(mA)" not in FIG["c5_enonce"], "c5 : résistances du modèle dans l'énoncé, sans les intensités")
V.ok([fr(r[t]) for t in (0, 4, 8, 12)] == ["33{,}6", "27{,}3", "22{,}3", "18{,}3"], "c5 : 33,6 ; 27,3 ; 22,3 ; 18,3 kΩ")
c5c = Q["c5"]["choix"]
I4 = U5 / (round(r[4], 1) * 1000) * 1000
I8 = U5 / (round(r[8], 1) * 1000) * 1000
V.cle(Q["c5"], ["monte" in c5c[0] and r[0] > r[4] > r[8] > r[12], f"${fr(I4, 2)}$ mA" in c5c[1],
                "plus petite à $0$ °C" in c5c[2] and r[0] < r[12], "\\approx 0{,}12$ A" in c5c[3] and False,
                f"${fr(I8, 2)}$ mA" in c5c[4] and 8 > MF.C5["seuil"]])
V.ok(all(f"${fr(U5 / r[t], 2)}$" in FIG["c5_corrige"] for t in r), "c5 : intensités en mA dans la correction")

# ================================================================== épreuve
V.titre("Épreuve : le gilet chauffant de Yanis")
X = MF.X
U, Re, Id = X["U"], X["Re"], X["I_doux"]
V.ok(all(t in EXO["contexte"] for t in (f"${fr(U)}$ V", f"${fr(Re)}$ $\\Omega$", f"${fr(Id)}$ A", f"${fr(X['Uc'])}$ V", f"${fr(X['Rc_k'])}$ k$\\Omega$",
                                         f"${X['theta']}$ °C", f"${fr(X['seuil_mA'], 2)}$ mA", "en série")), "contexte : toutes les données")
V.ok(5 < U * U / Re < 20 and 0 < (U - Re * Id) / Id < 10 and abs(MF.r_ctn(X["theta"]) - X["Rc_k"]) < 0.3,
     "réalisme : ≈ 14 W en fort, R' ≈ 4,2 Ω, thermistance proche du modèle du cours à 32 °C")
V.ok(dans_cours("Retirer la résistance du circuit : on ne la mesure jamais quand le circuit est alimenté."), "cours : mesure hors circuit")
V.cle(Q["x1"], [c.startswith("Débrancher l’élément") for c in Q["x1"]["choix"]])
V.vf(Q["x2"], Id > U / Re)
V.ok(fr(U / Re, 2) not in FIG["x2_corrige"], "x2 : la correction ne donne pas la réponse de x3")
V.saisies(Q["x3"], round(U / Re, 6))
V.ok([num(r) for r in Q["x3"]["refusees"]] == [round(U * Re, 1), round(Re / U, 2), round(U - Re, 1)], "x3 : refusées, produit, R ÷ U, différence")
Ue = Re * Id
V.cle(Q["x4"], [c == f"${fr(Ue)}$ V" for c in Q["x4"]["choix"]])
V.ok([c for c in Q["x4"]["choix"][1:]] == [f"${fr(U)}$ V", f"${fr(U - Ue)}$ V", f"${fr(Re + Id)}$ V"], "x4 : distracteurs, batterie, tension de R', somme")
V.ok("legV,anchor=west] at (2.600,0.000) {$U = 3{,}6$ V}" in FIG["x4_corrige"], "x4 : 3,6 V en vert")
V.cle(Q["x5"], [c.startswith("Électrique → thermique") for c in Q["x5"]["choix"]])
V.ok(dans_cours("Une résistance qui chauffe ne « perd » pas de courant : l’intensité est la même à son entrée et à sa sortie.",
                "Un fil de cuivre de quelques mètres a une résistance très faible"), "cours : le courant ne se perd pas, fils peu résistants")
c6 = Q["x6"]["choix"]
V.cle(Q["x6"], ["$R'$ chauffe" in c6[0], "plus faible qu’à l’entrée" in c6[1] and False, "fils de connexion chauffent" in c6[2],
                "n’existe que" in c6[3] and False, "cède sous forme thermique" in c6[4]])
Ic = X["Uc"] / (X["Rc_k"] * 1000)
V.saisies(Q["x7"], round(Ic * 1000, 6))
V.ok([num(r) for r in Q["x7"]["refusees"]] == [round(Ic * 1e6, 6), round(Ic, 6), X["Uc"] * X["Rc_k"] * 1000], "x7 : refusées, ×1 000 de trop, en A, produit")
V.ok(Ic * 1000 < X["seuil_mA"] < X["I_apres_mA"], "x7-x8 : 0,44 mA sous le seuil, 0,52 mA au-dessus")
V.cle(Q["x8"], [c.startswith("La température a augmenté : la résistance de la thermistance a diminué, et le chauffage se coupe") for c in Q["x8"]["choix"]])
V.ok(f"${fr(Ic * 1000, 2)}$ mA" in Q["x8"]["enonce"] and f"${fr(X['I_apres_mA'], 2)}$ mA" in Q["x8"]["enonce"], "x8 : 0,44 et 0,52 mA dans l'énoncé")
xm = lambda v: (v - 0.40) * MF.KM  # noqa: E731
V.ok(all(f"({pos(xm(v))},0) -- ({pos(xm(v))},{h})" in FIG["x8_corrige"] for v, h in ((Ic * 1000, "0.45"), (X["seuil_mA"], "0.95"), (X["I_apres_mA"], "0.45"))),
     "x8 : avant, seuil et après à l'échelle")

V.fin()
