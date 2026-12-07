# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Les états physiques de la matière » (physique-chimie 5e, notion 549).

Les figures gardent leurs données (D) et ce qu'elles dessinent (GEOM) : surface libre horizontale dans le verre penché,
à la hauteur qui conserve l'aire d'eau ; lecture de la seringue sur les graduations dessinées ; tige solidaire du
piston ; particules comptées (même nombre avant et après compression), liquide serré sans chevauchement ; cube d'air
et bouteille de plongée à l'échelle ; compression 2 400 ÷ 12 ; masse de l'air (pesées et 2 400 L × 1,2 g/L). Toutes les
égalités chiffrées des énoncés, choix, corrigés et figures sont recalculées. Données absentes du cours, des exercices
et de la fiche ; aucun objet nommé A à D dans une question à boutons lettrés ; jamais « brevet » avant la 3e.

    python verif_quiz.py
"""
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
D, GEOM = FM.D, FM.GEOM
EXO = V.QUIZ["quiz"][2]
EQ = {q_["id"]: q_ for q_ in EXO["questions"]}
BS = chr(92)
R = FM.R


def formules(s_):
    return re.findall(r"\$([^$]+)\$", s_)


def calc(tex):
    """Valeur d'une expression purement chiffrée (+, −, ×, ÷, parenthèses), sinon None."""
    t_ = tex.replace("{,}", ".").replace("~", "").replace(BS + ",", "").replace(BS + "times", "*").replace(BS + "div", "/")
    t_ = t_.replace("−", "-").strip()
    if not t_ or not re.fullmatch(r"[\d.\s+\-*/()]+", t_):
        return None
    return eval(re.sub(r"\d+(?:\.\d+)?", lambda m_: f"Fr('{m_.group(0)}')", t_), {"Fr": Fr})


def egalites(texte):
    """Formules à au moins deux membres chiffrés : (formule, tous égaux ?)."""
    for m_ in formules(texte):
        if "=" in m_:
            vals = [v_ for v_ in (calc(p_) for p_ in m_.split("=")) if v_ is not None]
            if len(vals) >= 2:
                yield m_, all(v_ == vals[0] for v_ in vals)


def textes_fig(nom):
    return re.findall(r"\{((?:[^{}]|\{[^{}]*\}|\{(?:[^{}]|\{[^{}]*\})*\})*)\};", FIG.get(nom, ""))


def dmin(pts):
    return min(math.dist(a_, b_) for i_, a_ in enumerate(pts) for b_ in pts[i_ + 1:])


def voisin(pts):
    """Distance de chaque particule à sa plus proche voisine."""
    return [min(math.dist(a_, b_) for j_, b_ in enumerate(pts) if j_ != i_) for i_, a_ in enumerate(pts)]


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q_["explication"] for q_ in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q_["explication"]) and "\n2. **" in q_["explication"] and "\n3. **" in q_["explication"]
         for q_ in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure)" in q_["explication"] for q_ in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all(q_.get("figure_corrige") in FIG for q_ in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
V.ok(all("::: resultat\nVraies : " in q_["explication"] for q_ in V.QUESTIONS if q_["type"] == "multi"),
     "questions à cocher : le résultat nomme les affirmations vraies par leur contenu (« Vraies : … »)")
rang_re = re.compile(r"(la|le) (1re|1er|2e|3e|4e|5e)( |,|\.)|choix [A-E]\b|(première|deuxième|seconde|troisième|"
                     r"quatrième|cinquième|dernière) (affirmation|proposition|réponse|égalité|écriture|ligne|"
                     r"expression|phrase|valeur|formule|calcul|situation|colonne|graphique|mesure|étape)", re.I)
V.ok(not [q_["id"] for q_ in V.QUESTIONS if rang_re.search(q_["explication"] + q_["enonce"] + " ".join(q_.get("choix", [])))],
     "aucun choix cité par son rang (les choix sont mélangés à l'affichage)")
_LETTRE_AD = re.compile(r"(?<![\w'’\\°])[A-D](?![\w'’])")


def lettres_ad(t_):
    return _LETTRE_AD.findall(re.sub(r"\\(?:text\w*|mathrm|mathbf|widehat|overrightarrow)\b", " ", t_.replace("$", " ")))


lettres = []
for q_ in V.QUESTIONS:
    if q_["type"] in ("qcm", "associer"):
        t_ = [q_["enonce"], q_["explication"]] + q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", [])
        t_ += textes_fig(q_.get("figure") or "") + textes_fig(q_["figure_corrige"])
        if any(lettres_ad(x_) for x_ in t_):
            lettres.append(q_["id"])
V.ok(not lettres, f"aucun point ni objet nommé A à D dans les questions à boutons lettrés (énoncé, choix, corrigé, figures) {lettres}")
grilles = [tuple(sorted(q_["bonnes"])) for q_ in V.QUESTIONS if q_["type"] == "multi"]
V.ok(len(grilles) == len(set(grilles)), f"questions à cocher : grilles de réponses toutes différentes {grilles}")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_551.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_489.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI")
P6 = V.QUIZ["parties"]
V.ok(len(P6) == 6 and all(f"## {r_}. {p_}" in cours for r_, p_ in zip(romains, P6)) and "## VII." not in cours,
     "parties = titres du cours (I à VI)")
QZ = V.QUIZ["quiz"][:2]
V.ok(len(V.QUIZ["quiz"]) == 3 and [bl["parties"] for bl in QZ] == [P6[0:3], P6[3:6]],
     "5e : 2 quiz de cours (3 + 3 parties) puis l'épreuve")
V.ok([bl["duree"] for bl in QZ] == [6, 6], "durées : 6 min par quiz")
for bl in QZ:
    V.ok([q_["niveau"][0] for q_ in bl["questions"]] == list("DDEEA"), f"« {bl['titre']} » : niveaux D, D, E, E, A")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == P6, "l'épreuve porte sur les six parties")
ordre_p = [P6.index(q_["partie"]) for q_ in EXO["questions"]]
V.ok(len(EXO["questions"]) == 8 and set(ordre_p) == set(range(6)) and ordre_p == sorted(ordre_p),
     f"l'épreuve a 8 questions qui suivent l'ordre du cours et couvrent les six parties {ordre_p}")
V.ok([q_["niveau"][0] for q_ in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] == 25 and EXO.get("contexte_figure") == "x_contexte", "épreuve : 25 min, figure de contexte")
V.ok("{" not in EXO["titre"] and "$" not in EXO["titre"], "titre de l'épreuve en texte simple")
vfs = [q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf"]
V.ok(vfs.count(True) == 2 and vfs.count(False) == 2, f"vrai-faux : 2 vrais et 2 faux ({vfs})")
tout_quiz = " ".join(str(v_) for q_ in V.QUESTIONS for v_ in q_.values()) + EXO["contexte"] + EXO["titre"] + EXO["intro"] + \
    " ".join(bl["titre"] + bl["intro"] for bl in QZ)
V.ok("brevet" not in tout_quiz.lower(), "jamais « brevet » avant la 3e")
V.ok(not [q_["id"] for q_ in V.QUESTIONS if q_["type"] == "saisie" and q_.get("nature") != "nombre"], "saisies : nature « nombre »")

# --- données absentes des sources
enonces = " ".join(q_["enonce"] + " " + " ".join(q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", []) + q_.get("etapes", []))
                   for q_ in V.QUESTIONS) + " " + EXO["contexte"]


def nrm(s_, dollars):
    s_ = s_.replace(BS + ",", "").replace("’", "'")
    if not dollars:
        s_ = s_.replace("$", "")
    return re.sub(r"\s+", "", s_).lower()


def dans(d_, texte):
    if re.fullmatch(r"[^\W\d_]+( [^\W\d_]+)*", d_):
        return re.search(r"\b%s\b" % re.escape(d_.lower()), texte.lower()) is not None
    dol = d_.startswith("$") and d_.endswith("$")
    return nrm(d_, dol) in nrm(texte, dol)


DONNEES = ["Mia", "Jade", "Zoé", "Ilyes", "Nolan", "Lucas", "Ambre", "Malik", "Sofia", "Samir", "pompe à vélo", "semoule", "théière",
           "tirelire", "miel", "rosée", "chocolat chaud", "café moulu", "plongée", "talc", "plombs", "masque", "$2~400$", "$14{,}6$",
           "$17{,}5$"]
absentes = [d for d in DONNEES if not dans(d, enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if dans(d, tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = ["Léo", "Emma", "Clara", "caillou", "sablier", "bouilloire", "plage", "pneu", "gazinière", "saladier", "glacière", "football",
        "gomme", "clou", "farine", "niveau à bulle"]
V.ok(all(dans(d, tout) for d in deja), f"exemples et contextes des sources relevés {[d for d in deja if not dans(d, tout)]}")
V.ok(not [d for d in deja if dans(d, enonces)], f"aucun des {len(deja)} contextes des sources n'est repris (bouilloire, sablier, plage…)")

# ================================================================ égalités chiffrées
V.titre("Égalités chiffrées (énoncés, choix, corrigés, figures)")
textes = [(q_["id"], " ".join([q_["enonce"], q_["explication"]] + q_.get("choix", []) + q_.get("etapes", [])
                              + q_.get("gauche", []) + q_.get("droite", []))) for q_ in V.QUESTIONS]
textes += [(k_, " ".join(textes_fig(k_))) for k_ in FIG]
vues = [(i_, m_) for i_, t_ in textes for m_, juste in egalites(t_)]
fausses = [(i_, m_) for i_, t_ in textes for m_, juste in egalites(t_) if not juste]
V.ok(len(vues) >= 10 and not fausses, f"{len(vues)} égalités chiffrées recalculées, aucune fausse {fausses}")

# ================================================================ quiz 1
V.titre("Quiz 1 : solides, liquides et gaz")
q = Q["a1"]
V.cle(q, [True, False, False, False])
g1 = GEOM["a1"]
(bgx, bgy), (bdx, bdy), (hdx, hdy), (hgx, hgy) = g1["coins"]
V.ok(abs(g1["aire"] - g1["cible"]) < 1e-6 and bdy < g1["lvl"] < min(hdy, hgy) and abs(bgy) < 1e-9 and bdy > 0,
     f"a1 : verre penché posé sur son coin ; surface à {g1['lvl']:.3f} cm, entre le coin bas ({bdy:.2f}) et le bord le plus bas "
     f"({min(hdy, hgy):.2f}) ; aire d'eau conservée {g1['aire']:.4f} = {g1['cible']:.4f} cm²")
ligne = re.findall(r"\\draw\[blue!55!black,line width=0\.8pt\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\);", FIG["a1_corrige"])
V.ok(len(ligne) == 2 and all(y1_ == y2_ for _, y1_, _, y2_ in ligne) and abs(float(ligne[1][1]) - g1["lvl"]) < 1e-3,
     "a1 : surfaces libres tracées horizontales (verre droit et verre penché)")
V.ok("\\clip" not in FIG["a1_enonce"] and "{?}" in FIG["a1_enonce"], "a1 : énoncé sans l'eau du verre penché (« ? »)")
q = Q["a2"]
V.vf(q, False)
ge, gc = GEOM["a2e"], GEOM["a2c"]
V.ok(gc["piston"] < ge["piston"] and abs((ge["poignee"] - ge["piston"]) - (gc["poignee"] - gc["piston"])) < 1e-9 and gc["poignee"] > gc["fin"],
     "a2 : le piston avance ; la tige suit le piston ; la poignée reste hors du corps de pompe")
q = Q["a3"]
d3, g3 = D["a3"], GEOM["a3e"]
lu3 = round((g3["piston"] - g3["x0"]) / g3["k"], 6)
V.saisies(q, sp.Integer(round(lu3)))
V.ok(lu3 == d3["v"] == 35 and g3["traits"] == list(range(5, 61, 5)) and g3["nombres"] == list(range(10, 61, 10)) and g3 == GEOM["a3c"],
     f"a3 : piston dessiné face à {lu3} mL ; traits tous les 5 mL, nombres tous les 10 mL")
V.ok("{35}" not in FIG["a3_enonce"] and str(d3["v0"] - d3["v"]) in q["refusees"] and "31" in q["refusees"],
     "a3 : énoncé sans la valeur ; pièges 50 − 35 = 15 et « 1 mL par trait » (31) refusés")
V.ok(d3["v"] * d3["k"] + 0.1 + d3["tige"] > d3["vmax"] * d3["k"] + 0.1 and d3["v0"] > d3["v"], "a3 : poignée hors de la seringue ; volume diminué")
q = Q["a4"]
V.cle(q, [True, False, True, True, False])
q = Q["a5"]
cles5 = [("pièce", "solide a une forme propre"), ("$250$ mL", "liquide a un volume propre"), ("miel", "n’a pas de forme propre"),
         ("odeur", "gaz occupe tout")]
V.ok(all(o_ in g_ and p_ in d_ for (o_, p_), g_, d_ in zip(cles5, q["gauche"], q["droite"]))
     and all(sum(p_ in d_ for d_ in q["droite"]) == 1 for _, p_ in cles5),
     "a5 : chaque observation a une seule propriété (solide, volume propre, pas de forme propre, gaz)")

# ================================================================ quiz 2
V.titre("Quiz 2 : les particules et l'eau dans la nature")
q = Q["b1"]
V.cle(q, [True, False, False, False])
pts1 = GEOM["b1"]["pts"]
cx, cy, RR = GEOM["b1"]["c"]
vs = voisin(pts1)
V.ok(len(pts1) >= 18 and all(math.dist(p_, (cx, cy)) + R <= RR for p_ in pts1) and dmin(pts1) >= 1.9 * R and max(vs) <= 2.3 * R,
     f"b1 : {len(pts1)} particules dans la loupe, sans chevauchement, chacune au contact d'une voisine (liquide serré)")
q = Q["b2"]
V.vf(q, True)
q = Q["b3"]
g3 = GEOM["b3"]
V.saisies(q, sp.Integer(D["b3"]["n"]))
V.ok(g3["n1"] == g3["n2"] == D["b3"]["n"] == 10 and g3["L2"] * 2 == g3["L1"] and FIG["b3_enonce"].count("ball color") == 10
     and FIG["b3_corrige"].count("ball color") == 20, "b3 : 10 particules avant et après ; volume divisé par 2 ; énoncé sans la réponse")
V.ok(dmin(g3["pts2"]) >= 1.9 * R, "b3 : particules comprimées sans chevauchement")
q = Q["b4"]
mots4 = ["s’évapore", "monte", "nuage", "pluie"]
V.ok(all(m_ in e_ for m_, e_ in zip(mots4, q["etapes"])) and "Stealth" not in FIG["b4_enonce"],
     "b4 : évaporation, montée de la vapeur, nuage, pluie ; énoncé sans flèche ni numéro")
q = Q["b5"]
V.cle(q, [True, False, True, False, True])

# ================================================================ épreuve
V.titre("Épreuve : le baptême de plongée de Samir")
X = D["x"]
q = EQ["x1"]
V.cle(q, [True, False, False, False])
q = EQ["x2"]
V.vf(q, X["vair"] <= X["vb"])
q = EQ["x3"]
V.saisies(q, sp.Rational(X["vair"], X["vb"]))
V.ok(X["vair"] // X["vb"] == 200 and str(X["vair"] - X["vb"]) in q["refusees"] and str(X["vair"] * X["vb"]) in q["refusees"],
     "x3 : 2 400 ÷ 12 = 200 ; pièges 2 400 − 12 et 2 400 × 12 refusés")
g2 = GEOM["x2"]
e_ = D["echelle"]
v_cube = (g2["a"] / e_) ** 3
v_bloc = math.pi * (g2["w"] / 2 / e_) ** 2 * (g2["h"] / e_) * 1000
V.ok(abs(v_cube - X["vair"] / 1000) < 0.01 and 12 <= v_bloc <= 16,
     f"x2 : à l'échelle, cube de {v_cube:.3f} m³ = 2 400 L ; bouteille de {v_bloc:.1f} L hors tout (12 L intérieurs)")
q = EQ["x4"]
V.cle(q, [True, False, False, False])
q = EQ["x5"]
V.cle(q, [True, False, False, False])
g5 = GEOM["x5"]
V.ok(g5["n1"] == g5["n2"] == 8 and sum(voisin(g5["p2"])) < sum(voisin(g5["p1"])) and dmin(g5["p2"]) >= 1.9 * R,
     "x5 : les mêmes 8 particules, plus rapprochées dans la bouteille, sans chevauchement")
q = EQ["x6"]
V.cle(q, [True, True, False, True, False])
q = EQ["x7"]
V.vf(q, True)
q = EQ["x8"]
m8 = Fr(str(X["pleine"])) - Fr(str(X["vide"]))
V.saisies(q, sp.Rational(m8.numerator, m8.denominator))
V.ok(m8 == Fr(29, 10) and abs(X["vair"] * X["g_par_L"] / 1000 - float(m8)) <= 0.05 and "32,1" in q["refusees"],
     f"x8 : 17,5 − 14,6 = 2,9 kg ≈ 2 400 L × 1,2 g/L = {X['vair'] * X['g_par_L'] / 1000:.2f} kg ; somme 32,1 refusée")
V.ok(all(t_ in FIG["x_contexte"] for t_ in ("14{,}6", "17{,}5", "$12$ L")) and "2{,}9" not in FIG["x_contexte"],
     "contexte : les deux pesées et la bouteille de 12 L, sans la masse de l'air")

# ================================================================ figures
V.titre("Figures")
ENONCES = {f"{k_}_enonce" for k_ in ("a1", "a2", "a3", "a4", "a5", "b1", "b2", "b3", "b4", "b5")}
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte"] + list(ENONCES)),
     f"{len(FIG)} figures : un corrigé par question, {len(ENONCES)} figures d'énoncé et le contexte")
V.ok({q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")} == ENONCES, "figures d'énoncé : a1 à a5 et b1 à b5")
V.ok(all("otGreen" not in FIG[k_] and "legV" not in FIG[k_] and "flV" not in FIG[k_] for k_ in ENONCES | {"x_contexte"}),
     "énoncés et contexte : aucun trait ni texte vert")
V.ok("{?}" in FIG["b1_enonce"] and "ball color" not in FIG["b1_enonce"] and "{?}" in FIG["b3_enonce"]
     and "horizontale" not in FIG["a4_enonce"] and "liquide" not in FIG["b2_enonce"] and "solide" not in FIG["a5_enonce"],
     "les figures des énoncés ne donnent pas la réponse")

V.fin()
