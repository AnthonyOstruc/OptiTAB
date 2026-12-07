# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Les changements d'état » (physique-chimie 5e, notion 550).

Les figures gardent leurs données (D) et ce qu'elles dessinent (GEOM) : palier de l'acide stéarique lu sur la courbe
dessinée ; courbe de chauffage de la neige recalculée à partir d'un chauffage régulier (capacités thermiques de la glace
et de l'eau liquide, chaleur de fusion), avec deux paliers (0 °C et 90 °C) et la même courbe deux fois plus rapide pour
un réchaud deux fois plus fort ; proportionnalité 100 mL → 109 cm³ (gel et fusion) ; masse conservée dans le pot fermé ;
modèle particulaire de la dissolution sans chevauchement. Toutes les égalités chiffrées des énoncés, choix, corrigés et
figures sont recalculées. Données absentes du cours, des exercices et de la fiche ; aucun objet nommé A à D dans une
question à boutons lettrés ; jamais « brevet » avant la 3e.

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


def paliers(pts):
    """Segments horizontaux d'une courbe : (début, fin, température)."""
    return [(a_[0], b_[0], a_[1]) for a_, b_ in zip(pts, pts[1:]) if a_[1] == b_[1]]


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
V.ok({q_["type"] for q_ in V.QUESTIONS} == {"qcm", "vf", "saisie", "multi", "associer", "ordre"}, "les six types de questions sont présents")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_552.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_490.txt").read_text(encoding="utf-8")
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
    if re.fullmatch(r"[^\W\d_]+([ '’-][^\W\d_]+)*", d_):
        return re.search(r"\b%s\b" % re.escape(d_.lower()), texte.lower()) is not None
    dol = d_.startswith("$") and d_.endswith("$")
    return nrm(d_, dol) in nrm(texte, dol)


DONNEES = ["Inès", "Nina", "Yanis", "Hugo", "Elsa", "Noé", "Clémence", "Romane", "Théo", "Maëlle", "Lila", "bougie", "étagère",
           "acide stéarique", "hydroalcoolique", "araignée", "volcan", "glace carbonique", "marmite", "torchon", "pépites",
           "bain-marie", "pichet", "tente", "réchaud", "gourde", "chaussettes", "chocolat chaud", "$327$", "$600$", "$350$",
           "$3~000$"]
absentes = [d for d in DONNEES if not dans(d, enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if dans(d, tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = ["flaque", "miroir", "beurre", "linge", "sèche-cheveux", "pâtes", "verglas", "mont Blanc", "café", "serviette",
        "bouilloire", "Tom", "jus de citron", "ventilateur", "$162$", "$150$"]
V.ok(all(dans(d, tout) for d in deja), f"exemples et contextes des sources relevés {[d for d in deja if not dans(d, tout)]}")
V.ok(not [d for d in deja if dans(d, enonces)], f"aucun des {len(deja)} contextes des sources n'est repris (flaque, linge, pâtes…)")

# ================================================================ égalités chiffrées
V.titre("Égalités chiffrées (énoncés, choix, corrigés, figures)")
textes = [(q_["id"], " ".join([q_["enonce"], q_["explication"]] + q_.get("choix", []) + q_.get("etapes", [])
                              + q_.get("gauche", []) + q_.get("droite", []))) for q_ in V.QUESTIONS]
textes += [(k_, " ".join(textes_fig(k_))) for k_ in FIG]
vues = [(i_, m_) for i_, t_ in textes for m_, juste in egalites(t_)]
fausses = [(i_, m_) for i_, t_ in textes for m_, juste in egalites(t_) if not juste]
V.ok(len(vues) >= 8 and not fausses, f"{len(vues)} égalités chiffrées recalculées, aucune fausse {fausses}")

# ================================================================ quiz 1
V.titre("Quiz 1 : nommer et repérer les changements d'état")
q = Q["a1"]
V.cle(q, [True, False, False, False])
V.ok("fusion" not in FIG["a1_enonce"] and "fusion" in FIG["a1_corrige"], "a1 : énoncé sans le nom du changement d'état")
q = Q["a2"]
V.vf(q, True)
q = Q["a3"]
pal3 = paliers(D["a3"]["pts"])
V.ok(len(pal3) == 1 and pal3[0] == (GEOM["a3"]["debut"], GEOM["a3"]["fin"], GEOM["a3"]["theta"]) == (4, 14, 70),
     f"a3 : un seul palier, de 4 à 14 min, à 70 °C (corps pur) {pal3}")
V.saisies(q, sp.Integer(pal3[0][1] - pal3[0][0]))
V.ok(all(str(v_) in q["refusees"] for v_ in (pal3[0][0], pal3[0][1], pal3[0][2])), "a3 : pièges « début », « fin » et « température » refusés")
t3 = [t_ for t_, _ in D["a3"]["pts"]]
V.ok(t3 == sorted(t3) and all(b_[1] <= a_[1] for a_, b_ in zip(D["a3"]["pts"], D["a3"]["pts"][1:])),
     "a3 : refroidissement, la température ne remonte jamais")
V.ok("otGreenDark" not in FIG["a3_enonce"] and "dashed" not in FIG["a3_enonce"], "a3 : énoncé sans repère du palier")
q = Q["a4"]
cles4 = [("hydroalcoolique", "Vaporisation"), ("givre", "Condensation"), ("lave", "Solidification"), ("carbonique", "Sublimation")]
V.ok(all(o_ in g_ and n_ in d_ for (o_, n_), g_, d_ in zip(cles4, q["gauche"], q["droite"])),
     "a4 : gel → vaporisation, givre → condensation, lave → solidification, glace carbonique → sublimation")
V.ok(not any(n_.lower() in FIG["a4_enonce"] for _, n_ in cles4) and all(n_.lower() in FIG["a4_corrige"] for _, n_ in cles4),
     "a4 : énoncé sans les noms, corrigé avec les quatre noms")
q = Q["a5"]
V.cle(q, [True, False, True, False, True])

# ================================================================ quiz 2
V.titre("Quiz 2 : masse, volume et test de l'eau")
q = Q["b1"]
V.cle(q, [True, False, False, False])
m1 = D["b1"]["m"]
V.ok(FIG["b1_enonce"].count(f"${m1}$ g") == 1 and "{?}" in FIG["b1_enonce"] and FIG["b1_corrige"].count(f"${m1}$ g") == 3,
     f"b1 : énoncé « {m1} g » puis « ? » ; corrigé : {m1} g avant et après (pot fermé)")
q = Q["b2"]
V.vf(q, False)
V.ok(all(t_ not in FIG["b2_enonce"] for t_ in ("blanc", "bleu", FM.BLEU_CU, "fill=white,draw=otInk!45")),
     "b2 : énoncé sans les couleurs du test (flacon opaque, coupelle vide)")
V.ok(FM.BLEU_CU in FIG["b2_corrige"] and "blanc" in FIG["b2_corrige"], "b2 : corrigé blanc puis bleu")
q = Q["b3"]
eau_l, glace_v = D["gel"]
V.saisies(q, sp.Rational(D["b3"]["glace"] * eau_l, glace_v))
V.ok(Fr(D["b3"]["glace"] * eau_l, glace_v) == D["b3"]["eau"] == 300 and str(D["b3"]["glace"]) in q["refusees"]
     and str(D["b3"]["glace"] - (glace_v - eau_l)) in q["refusees"],
     "b3 : 327 × 100 ÷ 109 = 300 mL ; pièges 327 (volume inchangé) et 327 − 9 refusés")
V.ok("300" not in FIG["b3_enonce"] and "{?}" not in FIG["b3_enonce"] and "? mL" in FIG["b3_enonce"], "b3 : énoncé sans la réponse")
q = Q["b4"]
V.ok([e_.split()[0] for e_ in q["etapes"]] == ["Déposer", "Ajouter", "Observer", "Conclure"],
     "b4 : poudre, gouttes, observation, conclusion")
V.ok(all(t_ not in FIG["b4_enonce"] for t_ in ("num", "bleu", FM.BLEU_CU, "Stealth")) and FIG["b4_corrige"].count("otGreenDark] at") == 4,
     "b4 : énoncé sans ordre ni résultat ; corrigé numéroté de 1 à 4")
q = Q["b5"]
V.cle(q, [False, True, False, True, False])

# ================================================================ épreuve
V.titre("Épreuve : le camping de Lila")
X = D["x"]
pts, pts2 = X["pts"], X["pts2"]
t1 = X["m"] * X["c_glace"] * (0 - X["t0"]) / X["P"]
t2 = t1 + X["m"] * X["Lf"] / X["P"]
t3 = t2 + X["m"] * X["c_eau"] * (X["teb"] - 0) / X["P"]
att = [(0, X["t0"]), (t1, 0), (t2, 0), (t3, X["teb"])]
V.ok(all(abs(a_[0] - b_[0]) <= 0.05 and a_[1] == b_[1] for a_, b_ in zip(att, pts)) and pts[4][1] == X["teb"],
     f"contexte : chauffage régulier de {X['m']} g de neige ; paliers calculés à {t1:.2f}–{t2:.2f} min (0 °C) puis dès "
     f"{t3:.2f} min ({X['teb']} °C), dessinés à {pts[1][0]}–{pts[2][0]} puis {pts[3][0]} min")
pente_g = (pts[1][1] - pts[0][1]) / (pts[1][0] - pts[0][0])
pente_e = (pts[3][1] - pts[2][1]) / (pts[3][0] - pts[2][0])
V.ok(abs(pente_g / pente_e - X["c_eau"] / X["c_glace"]) < 0.03,
     f"contexte : la glace chauffe {pente_g / pente_e:.2f} fois plus vite que l'eau liquide (capacités : {X['c_eau'] / X['c_glace']:.2f})")
V.ok(all(abs(a_[0] - b_[0] / 2) <= 0.05 and a_[1] == b_[1] for a_, b_ in zip(pts2[:4], pts)) and pts2[4] == pts[4],
     "x7 : réchaud deux fois plus fort : mêmes paliers, atteints deux fois plus tôt")
V.ok("$90$" not in FIG["x_contexte"] and "otGreenDark" not in FIG["x_contexte"], "contexte : la température d'ébullition n'est pas écrite")
q = EQ["x1"]
V.cle(q, [True, False, False, False])
q = EQ["x2"]
V.vf(q, False)
q = EQ["x3"]
pal = paliers(pts)
V.ok([p_[2] for p_ in pal] == [0, X["teb"]], f"x3 : deux paliers, à 0 °C puis à {X['teb']} °C")
V.saisies(q, sp.Integer(pal[1][2]))
V.ok("100" in q["refusees"], "x3 : piège « 100 °C » (niveau de la mer) refusé")
q = EQ["x4"]
V.cle(q, [True, False, False, False])
q = EQ["x5"]
V.saisies(q, sp.Rational(D["x5"]["eau"] * glace_v, eau_l))
V.ok(Fr(D["x5"]["eau"] * glace_v, eau_l) == D["x5"]["glace"] == 545 and "509" in q["refusees"] and str(D["x5"]["eau"]) in q["refusees"],
     "x5 : 500 × 109 ÷ 100 = 545 cm³ ; pièges 500 et 509 refusés")
q = EQ["x6"]
V.cle(q, [True, True, False, True, False])
q = EQ["x7"]
V.vf(q, True)
q = EQ["x8"]
V.cle(q, [True, False, False, False])
g8 = GEOM["x8"]
cx8, cy8, rr8 = g8["c"]
V.ok(g8["n"] >= 15 and g8["sucre"] >= 3 and dmin(g8["pts"]) >= 1.9 * R and all(math.dist(p_, (cx8, cy8)) + R <= rr8 for p_ in g8["pts"]),
     f"x8 : loupe de {g8['n']} particules dont {g8['sucre']} de sucre, dispersées, sans chevauchement")

# ================================================================ figures
V.titre("Figures")
ENONCES = {f"{k_}_enonce" for k_ in ("a1", "a2", "a3", "a4", "a5", "b1", "b2", "b3", "b4", "b5")}
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte"] + list(ENONCES)),
     f"{len(FIG)} figures : un corrigé par question, {len(ENONCES)} figures d'énoncé et le contexte")
V.ok({q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")} == ENONCES, "figures d'énoncé : a1 à a5 et b1 à b5")
V.ok(all("otGreen" not in FIG[k_] and "legV" not in FIG[k_] and "flV" not in FIG[k_] for k_ in ENONCES | {"x_contexte"}),
     "énoncés et contexte : aucun trait ni texte vert")
V.ok("évaporation" not in FIG["a2_enonce"] and "ébullition" not in FIG["a5_enonce"] and "gouttelettes" not in FIG["b5_enonce"],
     "les figures des énoncés ne donnent pas la réponse")

V.fin()
