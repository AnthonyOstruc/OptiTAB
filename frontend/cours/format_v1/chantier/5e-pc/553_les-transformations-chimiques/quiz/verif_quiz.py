# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Les transformations chimiques » (physique-chimie 5e, notion 553).

Les figures gardent leurs données (D) : bilan de la combustion du carbone écrit réactifs à gauche (carbone, dioxygène)
et produit à droite (dioxyde de carbone), masse de coquille consommée = différence des pesées, classement des six
situations (3 transformations chimiques), débit de charbon de la forge × durée, charbon qui brûle plus vivement dans le
dioxygène que dans l'air, eau de chaux limpide dans l'énoncé et troublée dans le corrigé. Toutes les égalités chiffrées
des énoncés, choix, corrigés et figures sont recalculées. Données absentes du cours, des exercices et de la fiche ;
aucun objet nommé A à D dans une question à boutons lettrés ; jamais « brevet » avant la 3e.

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
NL = BS * 2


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
cours = (dossier / "cours_555.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_493.txt").read_text(encoding="utf-8")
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


DONNEES = ["Clara", "Malik", "Romain", "Sacha", "Gabriel", "Valentin", "Agathe", "Ethan", "Jade", "Lucas", "Maëlys", "Armand",
           "forge", "soufflet", "cheminée", "seau", "marteau", "coquille", "bicarbonate", "banane", "vélo", "clôture", "jaune",
           "$3{,}2$", "$1{,}4$", "$2{,}5$", "$7$"]
absentes = [d for d in DONNEES if not dans(d, enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if dans(d, tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
SITU = ["artifice", "flaque", "grenadine", "pizza", "sorbet", "allumette"]
fig_b3 = " ".join(textes_fig("b3_enonce"))
V.ok(all(dans(d, fig_b3) for d in SITU) and not [d for d in SITU if dans(d, tout)],
     f"b3 : les six situations de la figure sont absentes des sources {[d for d in SITU if dans(d, tout)]}")
deja = ["Léa", "Noé", "Inès", "Paul", "Tom", "Lucie", "bouilloire", "gâteau", "cachet", "portail", "cire", "bougie"]
V.ok(all(dans(d, tout) for d in deja), f"exemples et contextes des sources relevés {[d for d in deja if not dans(d, tout)]}")
V.ok(not [d for d in deja if dans(d, enonces + fig_b3)], f"aucun des {len(deja)} contextes des sources n'est repris (bouilloire, gâteau, cachet…)")

# ================================================================ égalités chiffrées
V.titre("Égalités chiffrées (énoncés, choix, corrigés, figures)")
textes = [(q_["id"], " ".join([q_["enonce"], q_["explication"]] + q_.get("choix", []) + q_.get("etapes", [])
                              + q_.get("gauche", []) + q_.get("droite", []))) for q_ in V.QUESTIONS]
textes += [(k_, " ".join(textes_fig(k_))) for k_ in FIG]
vues = [(i_, m_) for i_, t_ in textes for m_, juste in egalites(t_)]
fausses = [(i_, m_) for i_, t_ in textes for m_, juste in egalites(t_) if not juste]
V.ok(len(vues) >= 4 and not fausses, f"{len(vues)} égalités chiffrées recalculées, aucune fausse {fausses}")

# ================================================================ bilan
V.titre("Bilan de la combustion du carbone")
(REA, PRO) = D["bilan"]
V.ok(REA == ("carbone", "dioxygène") and PRO == ("dioxyde de carbone",), "réactifs : carbone et dioxygène ; produit : dioxyde de carbone")
V.ok(FM.BILAN_T[0] == f"carbone{NL}$+$ dioxygène" and FM.BILAN_T[1] == f"dioxyde{NL}de carbone",
     "cadres du bilan : réactifs à gauche, produit à droite")
for k_ in ("a2_corrige", "x4_corrige"):
    f_ = FIG[k_]
    V.ok(-1 < f_.find("réactifs") < f_.find("produit") and f_.find(FM.BILAN_T[0]) < f_.find(FM.BILAN_T[1]),
         f"{k_} : cadre des réactifs dessiné avant (à gauche de) celui du produit")
bil_ok = "carbone $+$ dioxygène $" + BS + "to$ dioxyde de carbone"
V.ok(bil_ok in EQ["x4"]["choix"][3] and bil_ok in Q["b5"]["explication"] + Q["a2"]["explication"] + EQ["x4"]["explication"],
     "le bilan juste est écrit en toutes lettres dans l'épreuve et dans les corrigés")

# ================================================================ quiz 1
V.titre("Quiz 1 : signes, réactifs, produits et combustion")
q = Q["a1"]
V.cle(q, [True, False, False, False])
V.ok("nouvelle substance" not in FIG["a1_enonce"] and "nouvelle substance" in FIG["a1_corrige"] and FIG["a1_enonce"].count(FM.JAUNE_S) >= 2,
     "a1 : un solide jaune au fond du tube ; énoncé sans la conclusion, corrigé avec")
q = Q["a2"]
V.vf(q, False)
V.ok("dioxyde de carbone $+$ dioxygène $" + BS + "to$ carbone" in q["enonce"], "a2 : le bilan proposé est écrit à l'envers (piège)")
q = Q["a3"]
d3 = D["a3"]
m3 = Fr(str(d3["avant"])) - Fr(str(d3["apres"]))
V.saisies(q, rat(m3))
V.ok(m3 == Fr("1.8") and GEOM["a3"] == 1.8 and all(t_ in q["refusees"] for t_ in ("3,2", "1,4", "4,6")),
     "a3 : 3,2 − 1,4 = 1,8 g ; pièges « avant », « après » et « somme » refusés")
V.ok("1{,}8" not in FIG["a3_enonce"] and FIG["a3_enonce"].count("3{,}2$ g") == 1 and FIG["a3_enonce"].count("1{,}4$ g") == 1,
     "a3 : énoncé avec les deux pesées et sans la réponse")
q = Q["a4"]
V.ok([e_.split()[0] for e_ in q["etapes"]] == ["Mettre", "Verser", "Faire", "Observer"], "a4 : bicarbonate, vinaigre et bouchon, barbotage, observation")
V.ok(all(f"{{{n}}};" in FIG["a4_corrige"] for n in range(1, 5)) and "trouble" in FIG["a4_corrige"] and "trouble" not in FIG["a4_enonce"],
     "a4 : corrigé = montage numéroté 1 à 4, eau de chaux troublée ; énoncé = matériel seul")
q = Q["a5"]
V.cle(q, [False, True, True, False, True])
V.ok("yellow!85!orange" not in FIG["a5_enonce"] and "vivement" in FIG["a5_corrige"] and "rougeoie" in FIG["a5_corrige"],
     "a5 : énoncé sans la différence de vivacité ; corrigé : faible dans l'air, vive dans le dioxygène")

# ================================================================ quiz 2
V.titre("Quiz 2 : classer les situations, vie courante et pièges")
q = Q["b1"]
V.cle(q, [True, False, False, False])
V.ok("nouvelle substance" not in FIG["b1_enonce"] and "nouvelle substance" in FIG["b1_corrige"], "b1 : énoncé sans la réponse")
q = Q["b2"]
V.vf(q, True)
V.ok(FM.ROUILLE in FIG["b2_enonce"] and "rouille" not in FIG["b2_enonce"] and "rouille" in FIG["b2_corrige"],
     "b2 : chaîne orange dans l'énoncé, le mot « rouille » seulement dans le corrigé")
q = Q["b3"]
n3 = sum(1 for _, c_ in D["b3"] if c_)
V.saisies(q, sp.Integer(n3))
V.ok(n3 == 3 == GEOM["b3"] and len(D["b3"]) == 6 and all(t_ in q["refusees"] for t_ in ("6", "4", "5")),
     "b3 : 3 transformations chimiques sur 6 situations ; « toutes » refusé")
V.ok([t_ for t_, c_ in D["b3"] if c_] == ["un feu d’artifice qui éclate", "une pâte à pizza qui dore au four", "une allumette qui s’enflamme"],
     "b3 : feu d'artifice, pâte qui dore, allumette = chimiques ; flaque, grenadine, sorbet = non")
V.ok(FIG["b3_corrige"].count("chimique}") == 3 and FIG["b3_corrige"].count("changement d’état}") == 2 and FIG["b3_corrige"].count("mélange}") == 1,
     "b3 : corrigé = 3 « chimique », 2 « changement d'état », 1 « mélange »")
q = Q["b4"]
cles4 = [("eau de chaux", "dioxyde de carbone"), ("sulfate de cuivre", "De l’eau"), ("casserole", "vapeur d’eau"), ("clôture", "rouille")]
V.ok(all(o_ in g_ and n_ in d_ for (o_, n_), g_, d_ in zip(cles4, q["gauche"], q["droite"])),
     "b4 : eau de chaux → dioxyde de carbone, sulfate de cuivre → eau, bulles sur le feu → vapeur, tache orange → rouille")
V.ok("chaux" in FIG["b4_enonce"] and FM.BLEU_CU in FIG["b4_enonce"] and not any(t_ in FIG["b4_enonce"] for t_ in ("rouille", "vapeur", "dioxyde")),
     "b4 : énoncé sans les réponses")
q = Q["b5"]
V.cle(q, [False, True, False, True, False])
V.ok("trouble" in FIG["b5_corrige"] and "trouble" not in FIG["b5_enonce"] and FIG["b5_enonce"].count(FM.TROUBLE) == 0,
     "b5 : eau de chaux limpide dans l'énoncé, troublée dans le corrigé")

# ================================================================ épreuve
V.titre("Épreuve : la forge d'Armand")
X = D["x"]
q = EQ["x1"]
V.cle(q, [True, False, False, False])
q = EQ["x2"]
V.cle(q, [True, False, False, False])
V.ok("eau de chaux" in q["choix"][0] and "sulfate de cuivre" in q["choix"][1], "x2 : eau de chaux pour le dioxyde de carbone (le sulfate de cuivre détecte l'eau)")
q = EQ["x3"]
m3x = Fr(str(X["debit"])) * X["duree"]
V.saisies(q, rat(m3x))
V.ok(m3x == Fr("17.5") and GEOM["x3"] == 17.5 and "$2{,}5$ kg" in EXO["contexte"] and f"${X['duree']}$ h" in q["enonce"]
     and all(t_ in q["refusees"] for t_ in ("9,5", "2,5", "2,8")),
     "x3 : 2,5 kg/h × 7 h = 17,5 kg ; pièges « somme », « débit seul » et « 7 ÷ 2,5 » refusés")
q = EQ["x4"]
V.cle(q, [True, True, False, True, False])
q = EQ["x5"]
V.vf(q, True)
q = EQ["x6"]
V.cle(q, [True, False, False, False])
V.ok("charbon" in q["choix"][0] and "non}" in FIG["x6_corrige"] and FIG["x6_corrige"].count("oui}") == 3,
     "x6 : seule la combustion du charbon ne peut pas être inversée")
q = EQ["x7"]
cles7 = [("fond", "brûle"), ("réactif", "produit"), ("devient", "trouble"), ("disparu", "transformée")]
V.ok(all(o_ in g_ and n_ in d_ for (o_, n_), g_, d_ in zip(cles7, q["gauche"], q["droite"])),
     "x7 : « fond » → brûle, « réactif » → produit, « devient » → se trouble, « disparu » → transformée")
q = EQ["x8"]
V.vf(q, False)
V.ok("lampe" in FIG["x8_corrige"] and "filament" in q["explication"], "x8 : contre-exemple de la lampe à filament (briller sans se transformer)")
V.ok(not any(t_ in FIG["x_contexte"] for t_ in ("dioxyde", "trouble", "vapeur", "rouille")), "contexte : aucune réponse dans la figure")

# ================================================================ figures
V.titre("Figures")
ENONCES = {f"{k_}_enonce" for k_ in ("a1", "a2", "a3", "a4", "a5", "b1", "b2", "b3", "b4", "b5")}
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte"] + list(ENONCES)),
     f"{len(FIG)} figures : un corrigé par question, {len(ENONCES)} figures d'énoncé et le contexte")
V.ok({q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")} == ENONCES, "figures d'énoncé : a1 à a5 et b1 à b5")
V.ok(all("otGreen" not in FIG[k_] and "legV" not in FIG[k_] and "flV" not in FIG[k_] for k_ in ENONCES | {"x_contexte"}),
     "énoncés et contexte : aucun trait ni texte vert")

V.fin()
