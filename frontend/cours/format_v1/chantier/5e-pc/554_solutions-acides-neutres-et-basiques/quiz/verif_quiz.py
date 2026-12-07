# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Solutions acides, neutres et basiques » (physique-chimie 5e, notion 554).

Les figures gardent leurs données (D) : nature de chaque solution recalculée à partir de son pH (acide < 7, neutre = 7,
basique > 7), repères placés à leur valeur exacte sur l'échelle, nombre de solutions acides, classement par pH croissant,
écart à 7, proportionnalité de la dilution de l'eau de Javel, papier pH (valeur entière) d'accord avec le pH-mètre (au
dixième), chou rouge rouge en milieu acide, pH d'un acide dilué entre sa valeur et 7. Toutes les égalités chiffrées des
énoncés, choix, corrigés et figures sont recalculées. Données absentes du cours, des exercices et de la fiche ; aucun
objet nommé A à D dans une question à boutons lettrés ; jamais « brevet » avant la 3e.

    python verif_quiz.py
"""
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


def rat(v_):
    f_ = Fr(str(v_))
    return sp.Rational(f_.numerator, f_.denominator)


def nature(ph):
    return "acide" if ph < 7 else ("neutre" if ph == 7 else "basique")


def repere(nom_fig, ph):
    """Le repère d'un pH est tracé à son abscisse exacte (ph × U) sur l'échelle."""
    return f"({ph * FM.U:.3f}," in FIG[nom_fig]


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
cours = (dossier / "cours_556.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_494.txt").read_text(encoding="utf-8")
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


DONNEES = ["Yanis", "Chloé", "Timéo", "Elsa", "Gaspard", "Nathan", "Maya", "Adam", "Anaïs", "Robin", "Élise", "Nolan",
           "tisane", "café", "ananas", "pamplemousse", "eau gazeuse", "bicarbonate", "four", "WC", "bassine", "garage",
           "fête de la science", "$6{,}2$", "$5{,}1$", "$12{,}4$", "$3{,}1$", "$2{,}4$", "$25$", "$20$", "$6{,}9$", "$3{,}4$",
           "$5{,}7$", "$8{,}3$", "$13{,}2$"]
absentes = [d for d in DONNEES if not dans(d, enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if dans(d, tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
fig_a3 = " ".join(textes_fig("a3_enonce"))
A3 = [f"${FM.frd(v)}$" for v in D["a3"]]
V.ok(all(dans(d, fig_a3) for d in A3) and not [d for d in A3 if dans(d, tout)],
     f"a3 : les six pH du tableau sont absents des sources {[d for d in A3 if dans(d, tout)]}")
deja = ["Zoé", "Léo", "Inès", "Sam", "piscine", "émail", "jardin", "tomate", "citronnade", "coraux", "brasserie"]
V.ok(all(dans(d, tout) for d in deja), f"exemples et contextes des sources relevés {[d for d in deja if not dans(d, tout)]}")
V.ok(not [d for d in deja if dans(d, enonces)], f"aucun des {len(deja)} contextes des sources n'est repris (piscine, émail, jardin…)")

# ================================================================ égalités chiffrées
V.titre("Égalités chiffrées (énoncés, choix, corrigés, figures)")
textes = [(q_["id"], " ".join([q_["enonce"], q_["explication"]] + q_.get("choix", []) + q_.get("etapes", [])
                              + q_.get("gauche", []) + q_.get("droite", []))) for q_ in V.QUESTIONS]
textes += [(k_, " ".join(textes_fig(k_))) for k_ in FIG]
vues = [(i_, m_) for i_, t_ in textes for m_, juste in egalites(t_)]
fausses = [(i_, m_) for i_, t_ in textes for m_, juste in egalites(t_) if not juste]
V.ok(len(vues) >= 6 and not fausses, f"{len(vues)} égalités chiffrées recalculées, aucune fausse {fausses}")

# ================================================================ quiz 1
V.titre("Quiz 1 : le pH, l'échelle et la mesure")
q = Q["a1"]
v1 = D["a1"]
V.cle(q, [6 < v1 < 7, v1 == 7, v1 < 3, False])
V.ok(f"${FM.fr(v1)}$" in FIG["a1_enonce"] and "acide" not in FIG["a1_enonce"] and repere("a1_corrige", v1) and "légèrement acide" in FIG["a1_corrige"],
     "a1 : afficheur à 6,2 dans l'énoncé ; repère à 6,2 sur l'échelle et « légèrement acide » dans le corrigé")
q = Q["a2"]
V.vf(q, all(v < 7 for v in D["a2"].values()))
V.ok(all(repere("a2_enonce", v) and repere("a2_corrige", v) for v in D["a2"].values()) and [nature(v) for v in D["a2"].values()] == ["acide", "basique"]
     and not any(t_ in FIG["a2_enonce"] for t_ in ("acide", "basique")),
     "a2 : café (5,1) acide, eau de chaux (12,4) basique, repères exacts ; énoncé sans les natures")
q = Q["a3"]
n3 = sum(1 for v in D["a3"] if v < 7)
V.saisies(q, sp.Integer(n3))
V.ok(n3 == 3 == GEOM["a3"] and [nature(v) for v in D["a3"]].count("neutre") == 1 and any(6.5 < v < 7 for v in D["a3"]) and any(7 < v < 7.5 for v in D["a3"])
     and all(t_ in q["refusees"] for t_ in (str(n3 + 1), str(n3 - 1), str(len(D["a3"])))),
     "a3 : 3 acides sur 6 ; pièges 6,8 (acide près de 7), 7,0 (neutre) et 7,3 (basique près de 7) ; 4, 2 et 6 refusés")
V.ok(FIG["a3_corrige"].count("acide}") == n3 and "acide" not in FIG["a3_enonce"], "a3 : corrigé avec les trois « acide », énoncé sans les natures")
q = Q["a4"]
et4 = q["etapes"]
V.ok([e_.split()[0] for e_ in et4] == ["Rincer", "Plonger", "Attendre", "Rincer"] and "avant" in et4[0] and "ranger" in et4[3],
     "a4 : rincer (avant), plonger, attendre une valeur stable, rincer et ranger : étapes distinctes")
V.ok(all(f"{{{n}}};" in FIG["a4_corrige"] for n in range(1, 5)) and f"${FM.fr(D['a4'])}$" in FIG["a4_corrige"] and D["a4"] < 7,
     "a4 : corrigé numéroté 1 à 4, afficheur stable à 3,6 (jus d'ananas acide)")
q = Q["a5"]
d5 = D["a5"]
V.cle(q, [d5["papier"] < 7 and d5["phmetre"] < 7, d5["papier"] != round(d5["phmetre"]), True, False, True])
V.ok(round(d5["phmetre"]) == d5["papier"] and FM.CHOU["acide"] in FIG["a5_enonce"] and FM._c.PH_COL[d5["papier"]] in FIG["a5_enonce"],
     "a5 : papier pH (3) = pH-mètre (3,1) arrondi à l'unité ; chou rouge rouge (acide)")

# ================================================================ quiz 2
V.titre("Quiz 2 : dilution, sécurité et pièges")
q = Q["b1"]
V.cle(q, [True, False, False, False])
V.ok(D["b1"] < 7 and repere("b1_corrige", D["b1"]) and "?" in FIG["b1_enonce"] and "dépasser" in FIG["b1_corrige"],
     "b1 : citron pur 2,4 ; après dilution « ? » dans l'énoncé ; corrigé : vers 7 sans le dépasser")
q = Q["b2"]
V.vf(q, True)
V.ok("red!80!black" in FIG["b2_enonce"] and "corrosif" in FIG["b2_corrige"], "b2 : pictogramme « corrosif » (losange rouge) dessiné")
q = Q["b3"]
B = D["b3"]
V.saisies(q, sp.Integer(B["par_L"] * B["V"]))
V.ok(GEOM["b3"] == 500 == B["par_L"] * B["V"] and all(t_ in q["refusees"] for t_ in ("45", "0,8", "250")),
     "b3 : 25 mL/L × 20 L = 500 mL ; pièges « somme », « 20 ÷ 25 » et « moitié » refusés")
V.ok("$500$" not in FIG["b3_enonce"] and "dans l’eau" in FIG["b3_corrige"], "b3 : énoncé sans la réponse ; corrigé : la Javel versée dans l'eau")
q = Q["b4"]
cles4 = [("reste", "emballage d’origine"), ("mélangeant", "Ne jamais mélanger"), ("avalé", "$15$"), ("ne connaît pas", "étiquette")]
V.ok(all(o_ in g_ and n_ in d_ for (o_, n_), g_, d_ in zip(cles4, q["gauche"], q["droite"])),
     "b4 : reste → emballage d'origine, mélange → jamais, ingestion → le 15, produit inconnu → étiquette")
q = Q["b5"]
V.cle(q, [False, 6 < D["b5"] < 7, False, True, False])
V.ok("goûte" in FIG["b5_corrige"] and "acide" not in FIG["b5_enonce"], "b5 : énoncé sans la réponse ; corrigé : on ne goûte jamais")

# ================================================================ épreuve
V.titre("Épreuve : le stand du pH")
XV = D["x"]
V.ok(all(f"{n} ${FM.fr(v)}$" in EXO["contexte"] for n, v in XV.items()), "contexte : les quatre pH mesurés sont donnés")
q = EQ["x1"]
V.cle(q, [XV["eau gazeuse"] < 7, False, False, False])
V.ok(repere("x1_corrige", XV["eau gazeuse"]), "x1 : repère à 5,7 sur l'échelle")
q = EQ["x2"]
ordre = sorted(XV, key=XV.get)
lus = [[t_.strip().rstrip(".").lower() for t_ in c_.split(",")] for c_ in q["choix"]]
V.cle(q, [l_ == ordre for l_ in lus])
V.ok(all(repere("x2_corrige", v) for v in XV.values()), "x2 : les quatre repères à leur valeur exacte ; ordre par pH croissant")
q = EQ["x3"]
e3 = Fr(str(XV["nettoyant pour four"])) - 7
V.saisies(q, rat(e3))
V.ok(e3 == Fr("6.2") and GEOM["x3"] == 6.2 and all(t_ in q["refusees"] for t_ in ("13,2", "20,2", "3,6")) and 7 - Fr(str(XV["jus de pomme"])) == Fr("3.6"),
     "x3 : 13,2 − 7 = 6,2 ; pièges « le pH », « somme » et « écart du jus » refusés")
q = EQ["x4"]
V.cle(q, [True, True, False, True, round(XV["jus de pomme"]) == XV["jus de pomme"]])
q = EQ["x5"]
V.vf(q, XV["jus de pomme"] < 7)
V.ok(repere("x5_corrige", XV["jus de pomme"]) and repere("x5_corrige", 7), "x5 : zone du jus dilué entre 3,4 et 7")
q = EQ["x6"]
V.cle(q, [True, False, False, False])
q = EQ["x7"]
cles7 = [("eau gazeuse", "acide"), ("sans danger", "corrosif"), ("deviendrait basique", "sans le dépasser"), ("trempe", "goutte")]
V.ok(all(o_ in g_ and n_ in d_ for (o_, n_), g_, d_ in zip(cles7, q["gauche"], q["droite"])),
     "x7 : eau gazeuse → acide, « sans danger » → corrosif, dilution → vers 7, papier trempé → une goutte")
q = EQ["x8"]
bi, ne = XV["solution de bicarbonate"], XV["nettoyant pour four"]
V.vf(q, False)
V.ok(bi > 7 and ne > 7 and bi - 7 < ne - 7 and repere("x8_corrige", bi) and repere("x8_corrige", ne),
     "x8 : tous deux basiques, mais 8,3 − 7 = 1,3 contre 13,2 − 7 = 6,2")
V.ok("red!80!black" in FIG["x_contexte"] and not any(t_ in FIG["x_contexte"] for t_ in ("acide", "basique", "neutre")),
     "contexte : nettoyant avec le pictogramme « corrosif », aucune nature écrite")

# ================================================================ figures
V.titre("Figures")
ENONCES = {f"{k_}_enonce" for k_ in ("a1", "a2", "a3", "a4", "a5", "b1", "b2", "b3", "b4", "b5")}
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte"] + list(ENONCES)),
     f"{len(FIG)} figures : un corrigé par question, {len(ENONCES)} figures d'énoncé et le contexte")
V.ok({q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")} == ENONCES, "figures d'énoncé : a1 à a5 et b1 à b5")
V.ok(all("otGreen" not in FIG[k_] and "legV" not in FIG[k_] and "flV" not in FIG[k_] for k_ in ENONCES | {"x_contexte"}),
     "énoncés et contexte : aucun trait ni texte vert de réponse")

V.fin()
