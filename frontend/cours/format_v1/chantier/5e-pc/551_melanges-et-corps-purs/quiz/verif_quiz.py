# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Mélanges et corps purs » (physique-chimie 5e, notion 551).

Les figures gardent leurs données (D) : pesées du filtre (résidu = différence), évaporation à sec (masse de sel
proportionnelle au volume), résidu sec ramené à 1 L, palier du distillat à 100 °C, absence de palier de l'eau salée
(ébullition commencée au-dessus de 100 °C, température qui monte). Toutes les égalités chiffrées des énoncés, choix,
corrigés et figures sont recalculées. Données absentes du cours, des exercices et de la fiche ; aucun objet nommé A à D dans une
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
cours = (dossier / "cours_553.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_491.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI", "VII")
P6 = V.QUIZ["parties"]
V.ok(len(P6) == 7 and all(f"## {r_}. {p_}" in cours for r_, p_ in zip(romains, P6)) and "## VIII." not in cours,
     "parties = titres du cours (I à VII)")
QZ = V.QUIZ["quiz"][:2]
V.ok(len(V.QUIZ["quiz"]) == 3 and [bl["parties"] for bl in QZ] == [P6[0:3], P6[3:7]],
     "5e : 2 quiz de cours (3 + 4 parties) puis l'épreuve")
V.ok([bl["duree"] for bl in QZ] == [6, 6], "durées : 6 min par quiz")
for bl in QZ:
    V.ok([q_["niveau"][0] for q_ in bl["questions"]] == list("DDEEA"), f"« {bl['titre']} » : niveaux D, D, E, E, A")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == P6, "l'épreuve porte sur les sept parties")
ordre_p = [P6.index(q_["partie"]) for q_ in EXO["questions"]]
V.ok(len(EXO["questions"]) == 8 and set(ordre_p) == set(range(7)) and ordre_p == sorted(ordre_p),
     f"l'épreuve a 8 questions qui suivent l'ordre du cours et couvrent les sept parties {ordre_p}")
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


DONNEES = ["Pablo", "lingot", "Gaspard", "colorant", "Capucine", "vase", "Malo", "terreuse", "Salomé", "déminéralisée",
           "eau de source", "Maxence", "gros sel", "Jeanne", "Bastien", "Louna", "riz", "colza", "encre", "shampoing", "Yasmine",
           "Rayan", "Léon", "mare", "club", "$250$", "$150$", "$400$", "$30$", "$1{,}3$", "$2{,}1$"]
absentes = [d for d in DONNEES if not dans(d, enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if dans(d, tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = ["Lina", "Noé", "Inès", "Tom", "vinaigrette", "granit", "dentifrice", "menthe", "marais salants", "café", "repasser",
        "station", "$35$", "$1{,}5$", "$32$", "$98$"]
V.ok(all(dans(d, tout) for d in deja), f"exemples et contextes des sources relevés {[d for d in deja if not dans(d, tout)]}")
V.ok(not [d for d in deja if dans(d, enonces)], f"aucun des {len(deja)} contextes des sources n'est repris (vinaigrette, marais salants, station…)")

# ================================================================ égalités chiffrées
V.titre("Égalités chiffrées (énoncés, choix, corrigés, figures)")
textes = [(q_["id"], " ".join([q_["enonce"], q_["explication"]] + q_.get("choix", []) + q_.get("etapes", [])
                              + q_.get("gauche", []) + q_.get("droite", []))) for q_ in V.QUESTIONS]
textes += [(k_, " ".join(textes_fig(k_))) for k_ in FIG]
vues = [(i_, m_) for i_, t_ in textes for m_, juste in egalites(t_)]
fausses = [(i_, m_) for i_, t_ in textes for m_, juste in egalites(t_) if not juste]
V.ok(len(vues) >= 7 and not fausses, f"{len(vues)} égalités chiffrées recalculées, aucune fausse {fausses}")


# ================================================================ quiz 1
V.titre("Quiz 1 : corps purs, mélanges et filtration")
q = Q["a1"]
V.cle(q, [True, False, False, False])
V.ok(not any(t_ in FIG["a1_enonce"] for t_ in ("corps pur", "mélange")), "a1 : énoncé sans la réponse")
q = Q["a2"]
V.vf(q, True)
V.ok("homogène" not in FIG["a2_enonce"], "a2 : énoncé sans la réponse")
q = Q["a3"]
d3 = D["a3"]
r3 = Fr(str(d3["total"])) - Fr(str(d3["filtre"]))
V.saisies(q, sp.Rational(r3.numerator, r3.denominator))
V.ok(r3 == Fr(4, 5) and GEOM["a3"] == 0.8 and all(t_ in q["refusees"] for t_ in ("2,1", "1,3", "3,4")),
     "a3 : 2,1 − 1,3 = 0,8 g ; pièges « total », « filtre » et « somme » refusés")
q = Q["a4"]
cles4 = [("papier filtre", "résidu"), ("recueilli", "filtrat"), ("fond du bocal", "dépôt"), ("suspension", "trouble")]
V.ok(all(o_ in g_ and n_ in d_ for (o_, n_), g_, d_ in zip(cles4, q["gauche"], q["droite"])),
     "a4 : filtre → résidu, liquide recueilli → filtrat, fond du bocal → dépôt, grains en suspension → trouble")
V.ok(not any(re.search(r"\b%s\b" % n_, FIG["a4_enonce"]) for _, n_ in cles4) and all(n_ in FIG["a4_corrige"] for _, n_ in cles4),
     "a4 : énoncé sans les noms, corrigé avec les quatre noms")
q = Q["a5"]
V.cle(q, [True, True, False, True, False])
V.ok("mélange" not in FIG["a5_enonce"] and FIG["a5_enonce"].count("fill=white,draw=otInk!50") > 10,
     "a5 : résidu dessiné dans la seule coupelle d'eau de source ; énoncé sans la réponse")

# ================================================================ quiz 2
V.titre("Quiz 2 : évaporer, distiller, reconnaître un corps pur")
q = Q["b1"]
V.cle(q, [True, False, False, False])
V.ok("évaporation" not in FIG["b1_enonce"] and "évaporation" in FIG["b1_corrige"], "b1 : énoncé sans la réponse")
q = Q["b2"]
V.vf(q, False)
B2 = D["b2"]["pts"]
V.ok(not paliers(B2) and all(b_[1] > a_[1] for a_, b_ in zip(B2, B2[1:])) and B2[1][1] > 100,
     "b2 : eau salée : ébullition commencée au-dessus de 100 °C, température qui monte toujours (pas de palier)")
V.ok("otGreenDark" not in FIG["b2_enonce"] and "palier" not in FIG["b2_enonce"], "b2 : énoncé sans repère ni conclusion")
q = Q["b3"]
G3 = D["b3"]
m3 = Fr(G3["v"] * G3["c"], 1000)
V.saisies(q, sp.Rational(m3.numerator, m3.denominator))
V.ok(m3 == 12 == GEOM["b3"] and all(t_ in q["refusees"] for t_ in ("30", "75", "120")),
     "b3 : 0,4 L × 30 g/L = 12 g ; pièges 30 (pour 1 L), 30 ÷ 0,4 et 30 × 4 refusés")
V.ok("$12$" not in FIG["b3_enonce"] and "? g" in FIG["b3_enonce"], "b3 : énoncé sans la réponse")
q = Q["b4"]
cles_b4 = [("riz", "filtration"), ("sulfate", "évaporation"), ("encre", "distillation"), ("colza", "ampoule")]
V.ok(all(o_ in g_ and n_ in d_ for (o_, n_), g_, d_ in zip(cles_b4, q["gauche"], q["droite"])),
     "b4 : riz → filtration, sulfate de cuivre → évaporation, encre → distillation, eau et huile → ampoule à décanter")
V.ok(not any(n_ in FIG["b4_enonce"] for _, n_ in cles_b4[:2] + cles_b4[2:3]) and "ampoule" not in FIG["b4_enonce"],
     "b4 : énoncé sans les techniques")
q = Q["b5"]
V.cle(q, [False, True, True, False, False])
V.ok("salé" not in FIG["b5_enonce"].replace("salée", ""), "b5 : énoncé sans la réponse")

# ================================================================ épreuve
V.titre("Épreuve : l'eau de la mare du collège")
X = D["x"]
q = EQ["x1"]
V.cle(q, [True, False, False, False])
q = EQ["x2"]
V.vf(q, False)
q = EQ["x3"]
V.ok([e_.split()[0] for e_ in q["etapes"]] == ["Laisser", "Verser", "Filtrer", "Faire"], "x3 : repos, transvasement, filtration, évaporation")
q = EQ["x4"]
m4 = Fr(X["m"] * 1000, X["v"])
V.saisies(q, sp.Rational(m4.numerator, m4.denominator))
V.ok(m4 == 600 and all(t_ in q["refusees"] for t_ in ("150", "37,5", "400")),
     "x4 : 150 mg × (1 000 ÷ 250) = 600 mg ; pièges 150, 150 ÷ 4 et 250 + 150 refusés")
q = EQ["x5"]
V.cle(q, [True, False, False, False])
pal = paliers(X["pts"])
V.ok(len(pal) == 1 and pal[0][2] == 100 and X["pts"][0][1] < 100, f"x5 : un seul palier, à 100 °C, après la montée en température {pal}")
V.ok("$100$" not in FIG["x_contexte"] and "otGreenDark" not in FIG["x_contexte"], "contexte : la température du palier n'est pas écrite")
q = EQ["x6"]
V.cle(q, [True, False, True, True, False])
q = EQ["x7"]
V.cle(q, [True, False, False, False])
q = EQ["x8"]
V.vf(q, True)

# ================================================================ figures
V.titre("Figures")
ENONCES = {f"{k_}_enonce" for k_ in ("a1", "a2", "a3", "a4", "a5", "b1", "b2", "b3", "b4", "b5")}
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte"] + list(ENONCES)),
     f"{len(FIG)} figures : un corrigé par question, {len(ENONCES)} figures d'énoncé et le contexte")
V.ok({q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")} == ENONCES, "figures d'énoncé : a1 à a5 et b1 à b5")
V.ok(all("otGreen" not in FIG[k_] and "legV" not in FIG[k_] and "flV" not in FIG[k_] for k_ in ENONCES | {"x_contexte"}),
     "énoncés et contexte : aucun trait ni texte vert")

V.fin()
