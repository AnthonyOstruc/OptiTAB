# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Actions mécaniques et forces » (physique-chimie 3e, notion 524).

Chaque clé est recalculée : contact ou à distance d'après « l'acteur touche-t-il le receveur ? », effet d'une
action d'après la situation, valeur = longueur × échelle et rangement des forces, nombre de forces = traits du
diagramme objet-interaction, actions réciproques (même valeur, sens opposés, deux objets différents, jamais
compensées), forces qui se compensent (immobile ou rectiligne uniforme, direction par direction), force inconnue
d'un équilibre à trois forces, poussée d'Archimède = poids d'un objet qui flotte, longueur d'une flèche, choix
du bon schéma (point d'application, sens, longueur).
Réalisme : laisse, sac, balançoire, parasol, sangle, calèche, planche de natation, voilier de 2,4 t et frottements.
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


COURS = norm((DOSSIER / "cours_526.txt").read_text(encoding="utf-8"))
SOURCES = norm("".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_526.txt", "exercices.txt", "fiche_464.txt")))


def absent(tok):
    """Donnée absente des sources (un nombre n'est pas confondu avec un autre : 90 ≠ 90 000, 200 ≠ 7 200)."""
    motif = re.escape(tok)
    if tok[0].isdigit():
        motif = r"(?<![0-9}])(?<!\\,)" + motif
    if tok[-1].isdigit():
        motif += r"(?![0-9]|\{,\}[0-9]|\\,[0-9])"
    return re.search(motif, SOURCES) is None


def dans_cours(*morceaux):
    return all(norm(m) in COURS for m in morceaux)


def fr(x, nd=1):
    return f"{x:.{nd}f}".replace(".", "{,}")


def pos(x):
    return f"{x:.3f}"


def nb(x):
    """Écriture d'un nombre dans les textes ($3{,}6$, $5$)."""
    return fr(x) if x % 1 else str(int(x))


TOUCHE = {"air", "vent", "corde", "eau", "sangle", "ficelle", "mur", "câble"}   # acteurs au contact du système
A_DISTANCE = {"Terre"}


def nature(acteur):
    return "distance" if acteur in A_DISTANCE else ("contact" if acteur in TOUCHE else "?")


ENONCES = {"a5", "b2", "c5", "x8"}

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
V.ok(all(q["figure"] == q["id"] + "_enonce" and "(figure)" in q["enonce"] for q in V.QUESTIONS if q.get("figure")), "chaque énoncé à schéma y renvoie")
V.ok(not any("(figure)" in q["enonce"] for q in V.QUESTIONS if not q.get("figure")), "aucun énoncé sans schéma n'y renvoie")
V.ok(all("otGreen" not in FIG[q["figure"]] and "green" not in FIG[q["figure"]] for q in V.QUESTIONS if q.get("figure")),
     "schémas d'énoncé sans vert (aucune réponse, aucune force verte)")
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
for mot in ("ping-pong", "planche à voile", "pétanque", "billard", "archer", "chien", "parasol", "balançoire", "déménageur", "sangle",
            "oiseau", "tableau", "clou", "quille", "barque", "rame", "camion", "ascenseur", "calèche", "planche de natation", "glaçon",
            "voilier", "24\\,000", "750", "8\\,000", "16\\,000", "140", "600", "2{,}4", "250", "21", "24", "75", "85", "130", "200",
            "3{,}4", "65", "0{,}8", "15", "35"):
    V.ok(absent(mot), f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(not absent("Archimède") and not absent("90\\,000") and not absent("4{,}5"), "contrôle du balayage : « Archimède », « 90 000 », « 4,5 » bien trouvés")

# ================================================================== quiz 1
V.titre("Quiz 1 : actions mécaniques et forces")
V.ok(dans_cours("Une action est **à distance** lorsque l’acteur agit sans toucher le receveur",
                "L’action de l’air (frottements, vent, poussée de l’air) est une action **de contact**"), "cours : contact, distance, l'air touche")
V.cle(Q["a1"], [nature(re.search(r"L’action de (?:la |l’)(\w+)", c).group(1)) == "distance" for c in Q["a1"]["choix"]])
V.ok("ne touchent plus" in Q["a1"]["explication"] and "la raquette ne la touche plus" in FIG["a1_corrige"], "a1 : raquette et table ne touchent plus la balle")
V.vf(Q["a2"], nature("vent") == "distance")
V.ok(dans_cours("le mettre en mouvement ou l’arrêter", "modifier sa trajectoire ou sa vitesse", "le déformer"), "cours : effets d'une action")


def effet(sit):
    if "démarre" in sit:
        return "Mettre en mouvement."
    if "arrête" in sit:
        return "Arrêter."
    if "autre direction" in sit:
        return "Modifier la trajectoire."
    if "se courbe" in sit:
        return "Déformer."
    return "?"


ef = [effet(g) for g in Q["a3"]["gauche"]]
V.ok(ef == Q["a3"]["droite"], f"a3 : effets déduits des situations {ef}")
V.ok(all(t in FIG["a3_corrige"] for t in ("mettre en mouvement", "arrêter", "modifier la trajectoire", "déformer")), "a3 : tableau du schéma")
V.ok(dans_cours("longueur $= \\dfrac{\\text{valeur}}{\\text{échelle}}$", "Multiplier par la valeur que représente $1$ cm"), "cours : longueur et valeur d'une flèche")
val = {n: L * e for n, L, e in MF.A4}
rang = sorted(val, key=val.get)
V.ok(rang == Q["a4"]["etapes"], f"a4 : ordre recalculé {[round(val[n]) for n in rang]} N")
for n, L, e in MF.A4:
    V.ok(f"${nb(L)}$ cm avec $1$ cm pour ${e}$ N" in Q["a4"]["enonce"] and f"$= {round(L * e)}$ N" in FIG["a4_corrige"],
         f"a4 : {n.lower()}, {nb(L)} cm × {e} N = {round(L * e)} N (énoncé et schéma)")
ordre_enonce = sorted(MF.A4, key=lambda t: Q["a4"]["enonce"].index(f"${nb(t[1])}$ cm"))
V.ok([t[0] for t in ordre_enonce] != rang, "a4 : l'énoncé ne cite pas les forces dans l'ordre de la réponse")
V.ok(max(MF.A4, key=lambda t: t[1])[0] == rang[0], "a4 : piège, la flèche la plus longue représente la force la plus faible")
V.ok(30 <= val["Le poids du sac de courses"] <= 150 and 40 <= val["La laisse du chien"] <= 200 and 100 <= val["Le vent sur le parasol"] <= 400,
     "réalisme : sac de 9 kg, laisse, vent sur un parasol")
F5 = MF.A5["L_cm"] * MF.A5["ech"]
(ax, ay), (mx, my) = MF.A5["attache"], MF.A5["mains"]
ang = math.degrees(math.atan2(my - ay, mx - ax))
V.ok(5 < ang < 85 and f"mesure ${MF.A5['L_cm']}$ cm, à l’échelle $1$ cm pour ${MF.A5['ech']}$ N" in Q["a5"]["enonce"],
     f"a5 : sangle inclinée ({ang:.0f}°), données de l'énoncé = schéma")
V.cle(Q["a5"], [True, abs(ang - 90) < 1, f"${F5}$ N" in Q["a5"]["choix"][2], nature("sangle") == "distance", True])
V.ok(f"= {F5}$ N" in FIG["a5_corrige"] and 80 <= F5 <= 250, f"a5 : {F5} N sur le schéma ; réalisme")

# ================================================================== quiz 2
V.titre("Quiz 2 : diagramme objet-interaction et actions réciproques")
V.ok(dans_cours("**trait plein** pour une interaction de contact, **trait en pointillés** pour une interaction à distance"), "cours : traits pleins et pointillés")
V.cle(Q["b1"], [c == ("Par un trait en pointillés." if nature("Terre") == "distance" else "Par un trait plein.") for c in Q["b1"]["choix"]])
V.ok("oiseau) -- (Terre);" in FIG["b1_corrige"] and f"{MF.VD},line width=1.1pt,dashed] (oiseau) -- (Terre)" in FIG["b1_corrige"], "b1 : pointillés verts oiseau-Terre")
contacts_tableau = ["ficelle", "mur"]
n2 = len(contacts_tableau) + len(A_DISTANCE)
V.saisies(Q["b2"], n2)
V.ok(FIG["b2_corrige"].count("(tableau) --") == n2 and "(ficelle) -- (clou)" in FIG["b2_corrige"], "b2 : trois traits partent du tableau ; le clou n'est relié qu'à la ficelle")
V.ok(dans_cours("la **même direction**", "des **sens opposés**", "la **même valeur**", "elles ne se compensent jamais"), "cours : actions réciproques")
V.vf(Q["b3"], True)
V.ok("$\\vec{F}_{B/Q}$" in FIG["b3_corrige"] and "$\\vec{F}_{Q/B}$" in FIG["b3_corrige"] and FIG["b3_corrige"].count("(1.800,0.500) -- ") == 2
     and "(3.000,0.500)" in FIG["b3_corrige"] and "(0.600,0.500)" in FIG["b3_corrige"], "b3 : deux flèches de 1,2 cm, opposées, au point de contact")
V.cle(Q["b4"], [c.startswith("L’action de l’eau sur les rames") for c in Q["b4"]["choix"]])
V.cle(Q["b5"], [True, False, True, False, True])
V.ok("(2.800,0.480) -- (4.100,0.480)" in FIG["b5_corrige"] and "(2.800,0.480) -- (1.500,0.480)" in FIG["b5_corrige"], "b5 : flèches de même longueur au contact")

# ================================================================== quiz 3
V.titre("Quiz 3 : forces qui se compensent et poussée d'Archimède")
V.ok(dans_cours("Lorsque les forces qui s’exercent sur un objet **se compensent**, l’objet est **immobile** ou en **mouvement rectiligne uniforme**"),
     "cours : forces qui se compensent")
V.cle(Q["c1"], [c == "Elles se compensent." for c in Q["c1"]["choix"]])
V.ok("(1.200,1.600) -- (1.200,3.000)" in FIG["c1_corrige"] and "(1.200,0.800) -- (1.200,-0.600)" in FIG["c1_corrige"], "c1 : T et P de même longueur (1,4 cm)")
f2 = MF.C2["L_cm"] * MF.C2["ech"]
V.ok(f"${fr(MF.C2['L_cm'])}$ cm, à l’échelle $1$ cm pour ${MF.C2['ech']}$ N" in Q["c2"]["enonce"] and 300 <= f2 <= 1000,
     f"c2 : données de l'énoncé = schéma ; réalisme, frottements d'une calèche {f2:.0f} N")
V.saisies(Q["c2"], f2)
V.ok({"2,4", "250"} <= set(Q["c2"]["refusees"]), "c2 : refusées, la longueur seule et l'échelle seule")
V.ok("(1.900,0.800) -- (4.300,0.800)" in FIG["c2_corrige"] and "(0.350,0.000) -- (-2.050,0.000)" in FIG["c2_corrige"], "c2 : deux flèches de 2,4 cm")
V.ok(dans_cours("Pour avancer à vitesse constante, il ne faut pas une force « vers l’avant » plus grande que les autres"), "cours : vitesse constante, pas de force motrice plus grande")
V.vf(Q["c3"], False)
P4, A4_ = MF.C4["P"], MF.C4["A"]
V.ok(f"poids de ${P4}$ N" in Q["c4"]["enonce"] and f"poussée d’Archimède de ${A4_}$ N" in Q["c4"]["enonce"] and 15 <= A4_ <= 40 and P4 <= 5,
     "c4 : données ; réalisme, planche de 2 à 3 L et de 300 g")
V.saisies(Q["c4"], A4_ - P4)
V.ok(str(A4_ + P4) in Q["c4"]["refusees"], "c4 : refusée, la somme 27")
k4 = MF.C4["ech"]
V.ok(f"(1.000,0.000) -- (1.000,{pos(A4_ / k4)})" in FIG["c4_corrige"] and f"(1.600,0.120) -- (1.600,{pos(0.12 - (A4_ - P4) / k4)})" in FIG["c4_corrige"]
     and f"(1.000,0.000) -- (1.000,{pos(-P4 / k4)})" in FIG["c4_corrige"], "c4 : trois flèches à l'échelle 1 cm pour 8 N")
V.ok(dans_cours("**poussée d’Archimède**", "Le poids est l’action de la Terre (à distance) ; la poussée d’Archimède est l’action du fluide (de contact)"),
     "cours : poussée d'Archimède, action de contact du fluide")
V.cle(Q["c5"], [nature("eau") == "contact", nature("Terre") == "contact", True, True, False])
V.ok("(1.050,1.680) -- (1.050,2.980)" in FIG["c5_enonce"] and "(1.050,1.680) -- (1.050,0.380)" in FIG["c5_enonce"], "c5 : A et P de même longueur, en G")

# ================================================================== épreuve
V.titre("Épreuve : le voilier remorqué")
X = MF.X
V.ok(f"${X['F']}$ N" in EXO["contexte"] and "$24\\,000$ N" in EXO["contexte"] and X["P"] == 24000, "contexte : 750 N et 24 000 N")
V.ok(1500 <= X["P"] / 10 <= 4000 and 300 <= X["F"] <= 2000, "réalisme : voilier de 2,4 t, remorqué au port à faible vitesse")
V.ok("dynamomètre : $750$ N" in FIG["x_contexte"] and "sens du mouvement" in FIG["x_contexte"], "contexte : schéma, dynamomètre et sens du mouvement")
V.cle(Q["x1"], [c == "L’action de la Terre." for c in Q["x1"]["choix"]])
V.vf(Q["x2"], "horizontale" in EXO["contexte"])
contacts = [a for a in ("corde", "eau", "Terre") if nature(a) == "contact"]
V.saisies(Q["x3"], len(contacts))
V.ok(FIG["x3_corrige"].count(f"{MF.VD},line width=1.1pt] (voilier)") == len(contacts), "x3 : deux traits pleins verts sur le diagramme")
V.cle(Q["x4"], [c == f"Oui : ${X['F']}$ N, horizontale, vers l’arrière." for c in Q["x4"]["choix"]])
V.saisies(Q["x5"], X["F"])
V.cle(Q["x6"], [True, False, True, False, True])
Lh = X["F"] / X["ech_h"]
V.ok(f"flèches de ${fr(Lh)}$ cm" in FIG["x5_corrige"] and abs(Lh - 1.5) < 1e-9, "x5 : flèches de 1,5 cm à l'échelle 1 cm pour 500 N")
L7 = X["P"] / X["ech"]
V.saisies(Q["x7"], L7)
V.ok("(1.750,0.050) -- (1.750,3.050)" in FIG["x7_corrige"] and "(1.750,0.050) -- (1.750,-2.950)" in FIG["x7_corrige"], "x7 : A et P de 3 cm, depuis G")
bons = [l for l in "ABC" if MF.X8[l] == L7]
V.ok(bons == ["B"] and MF.X8["A"] * X["ech"] == 16000 and MF.X8["C"] < 0, "x8 : seul B est juste (A : 16 000 N ; C : vers le haut)")
V.cle(Q["x8"], [c == f"Le schéma {bons[0]}." for c in Q["x8"]["choix"]])
V.ok("$16\\,000$ N" in Q["x8"]["explication"] and "$16\\,000$ N" in FIG["x8_corrige"], "x8 : 16 000 N dans la correction et sur le schéma")

V.fin()
