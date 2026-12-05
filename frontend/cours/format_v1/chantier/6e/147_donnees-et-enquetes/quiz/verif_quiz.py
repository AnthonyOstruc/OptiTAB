# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Données et enquêtes » (6e, notion 147).

Tableaux relus case par case : sommes, totaux des lignes et des colonnes, cases effacées retrouvées par soustraction ;
conversions d'unités (cm en mm, s et quart d'heure en min) ; regroupement en catégories recompté valeur par valeur ;
filtrages refaits critère par critère, bornes « au plus » et « moins de » comprises ou exclues ; diagrammes en barres
relus sur leur graduation écrite (hauteur de chaque barre, départ à 0, régularité des écarts, titre d'axe) ; défauts
des questions d'enquête retrouvés sur leur texte ; appariements uniques ; cohérence des données de l'épreuve d'une
question à l'autre ; données absentes du cours, des exercices et de la fiche ; figures d'énoncé sans la réponse ;
jamais « brevet ».

    python verif_quiz.py
"""
import itertools
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG = V.Q, V.FIG
POINTS = getattr(V.FIGM, "POINTS", {})
EXO = V.QUIZ["quiz"][-1]
EQ = {q["id"]: q for q in EXO["questions"]}
BS = chr(92)


def norm(s_):
    s_ = s_.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace(BS + "tfrac", BS + "frac").replace("$", "").replace("’", "'")
    for p_ in (BS + ",", BS + ";", BS + " ", BS + "displaystyle", BS + "left", BS + "right"):
        s_ = s_.replace(p_, "")
    return re.sub(r"\s+", "", s_)


def textes(code):
    return [s_.replace("\\strut ", "") for s_ in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


def valeur(s_):
    r"""Expression LaTeX simple (décimaux à virgule, \frac{a}{b}, +, -, \times, parenthèses) en fraction exacte."""
    e_ = norm(s_).replace(BS + "times", "*").replace(BS + "div", "/").replace(BS + "cdot", "*")
    e_ = re.sub(BS + BS + r"frac\{([^{}]+)\}\{([^{}]+)\}", r"(Fr(\1)/Fr(\2))", e_)
    e_ = re.sub(r"(\d+)\{,\}(\d+)", r"Fr('\1.\2')", e_)
    e_ = re.sub(r"(?<![\w'.])(\d+)(?![\w'.])", r"Fr(\1)", e_)
    return eval(e_, {"Fr": Fr})


def appariements(applicable):
    m = len(applicable)
    return sum(all(applicable[i][p[i]] for i in range(m)) for p in itertools.permutations(range(m)))


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q_["explication"] for q_ in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q_["explication"]) and "\n2. **" in q_["explication"] and "\n3. **" in q_["explication"]
         for q_ in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure" in q_["explication"] or "figure)" in q_["explication"] for q_ in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all(q_.get("figure_corrige") in FIG for q_ in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
V.ok(all("::: resultat\nJustes : " in q_["explication"] for q_ in V.QUESTIONS if q_["type"] == "multi"),
     "questions à cocher : le résultat nomme les affirmations justes par leur contenu (« Justes : … »)")
rang_re = re.compile(r"(la|le) (1re|1er|2e|3e|4e|5e)( |,|\.)|choix [A-E]\b|(première|deuxième|seconde|troisième|"
                     r"quatrième|cinquième|dernière) (affirmation|proposition|réponse|égalité|écriture|ligne|fraction|"
                     r"expression|justification|forme|quantité|valeur|phrase|figure|étiquette|case)|\*\*(Le|La) dernier", re.I)
V.ok(not [q_["id"] for q_ in V.QUESTIONS if rang_re.search(q_["explication"] + q_["enonce"] + " ".join(q_.get("choix", [])))],
     "aucun choix cité par son rang, ni dans les corrigés ni dans les autres choix (les choix sont mélangés à l'affichage)")
V.ok(not [q_["id"] for q_ in V.QUESTIONS for e_ in q_.get("etapes", []) if not (e_.endswith(".$") or re.fullmatch(r"\$[^$]+\$", e_)
                                                                                         or (e_.endswith(".") and not e_.endswith("$.")))],
     "étapes d'ordre : phrases terminées par un point, dans la formule si elle finit la phrase (jamais de point seul en début de ligne)")
V.ok(not [q_["id"] for q_ in V.QUESTIONS for c_ in q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", [])
          if BS + "frac{" in c_], "fractions des choix en \\dfrac (lisibles sur téléphone)")
dossier = Path(__file__).resolve().parents[1]
cours = "".join(p_.read_text(encoding="utf-8") for p_ in sorted(dossier.glob("cours_*.txt")))
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = "".join(p_.read_text(encoding="utf-8") for p_ in sorted(dossier.glob("fiche_*.txt")))
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X")
PP = V.QUIZ["parties"]
V.ok(all(f"## {r_}. {p_}" in cours for r_, p_ in zip(romains, PP)) and f"## {romains[len(PP)]}." not in cours,
     f"parties = titres du cours (I à {romains[len(PP) - 1]})")
QZ = V.QUIZ["quiz"][:-1]
V.ok(len(QZ) == 2 and QZ[0]["parties"] + QZ[1]["parties"] == PP and QZ[0]["parties"] and QZ[1]["parties"],
     f"2 quiz de cours ({len(QZ[0]['parties'])} + {len(QZ[1]['parties'])} parties, dans l'ordre du cours) puis l'épreuve")
V.ok(all(4 <= bl["duree"] <= 8 for bl in QZ), "durées : 4 à 8 min par quiz")
for bl in QZ:
    types = [q_["type"] for q_ in bl["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {bl['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q_["niveau"][0] for q_ in bl["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {bl['titre']} » : Découverte → Entraînement → Approfondissement")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == PP, "l'épreuve porte sur toutes les parties")
V.ok(6 <= len(EXO["questions"]) <= 10 and {q_["partie"] for q_ in EXO["questions"]} == set(PP),
     f"l'épreuve a {len(EXO['questions'])} questions qui couvrent toutes les parties")
nivx = [q_["niveau"][0] for q_ in EXO["questions"]]
V.ok(nivx == sorted(nivx, key="DEA".index) and set(nivx) == set("DEA"), "épreuve : Découverte → Entraînement → Approfondissement")
V.ok(EXO["duree"] <= 20 and not EXO.get("contexte_figure"), "épreuve : 20 min au plus ; pas de figure de contexte")
V.ok("{" not in EXO["titre"] and "^" not in EXO["titre"] and "$" not in EXO["titre"], "titre de l'épreuve en texte simple")
vfs = [q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf"]
V.ok(vfs.count(True) >= 2 and vfs.count(False) >= 2, "vrai-faux : réponses vraies et fausses mêlées")
tout_quiz = " ".join(str(v_) for q_ in V.QUESTIONS for v_ in q_.values()) + EXO["contexte"] + EXO["titre"] + EXO["intro"] + \
    " ".join(bl["titre"] + bl["intro"] for bl in QZ)
V.ok("brevet" not in tout_quiz.lower(), "jamais « brevet » avant la 3e")
enonces = " ".join(q_["enonce"] + " " + " ".join(q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", []) + q_.get("etapes", []))
                   for q_ in V.QUESTIONS) + " " + EXO["contexte"]


def controle_donnees(donnees, deja, libelle):
    absentes = [d for d in donnees if norm(d) not in norm(enonces)]
    V.ok(not absentes, f"les {len(donnees)} données contrôlées figurent bien dans les énoncés {absentes}")
    reprises = [d for d in donnees if norm(d) in norm(tout)]
    V.ok(not reprises, f"aucune des {len(donnees)} données des énoncés n'est reprise des sources {reprises}")
    manq = [d for d in deja if norm(d) not in norm(tout)]
    V.ok(not manq and not [d for d in deja if norm(d) in norm(enonces)],
         f"exemples relevés dans les sources ({libelle}) : aucun n'est repris {manq}")


def fin_figures():
    V.titre("Figures")
    larg = [nom for nom, code in FIG.items() for s_ in textes(code) if "\\lt" in s_ or "\\gt" in s_]
    V.ok(not larg, f"aucune commande \\lt ou \\gt dans les figures {larg}")
    attendues = sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + [q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")])
    V.ok(sorted(FIG) == attendues, f"{len(FIG)} figures : un corrigé par question (+ figures d'énoncé)")
FM = V.FIGM
TAB, DIA = FM.TABLEAUX, FM.DIAGRAMMES
NUM = r"(?<![\d{},])\d+(?:\{,\}\d+)?(?![\d{])"


def nb(t_):
    return Fr(t_.replace("{,}", ".").replace(",", "."))


def nombres(s_):
    return [nb(m_) for m_ in re.findall(r"\d+(?:\{,\}\d+)?", s_)]


def ent(c_):
    """Nombre écrit dans une case (« $12$ » → 12) ; case vide ou « ? » → None."""
    n_ = nombres(c_)
    return n_[0] if n_ else None


def rat(f_):
    f_ = Fr(f_)
    return sp.Rational(f_.numerator, f_.denominator)


def refusees(q_):
    return [nb(r_) for r_ in q_["refusees"]]


def double_entree_ok(t_):
    """Tableau à double entrée complet : chaque ligne et chaque colonne a pour somme son total."""
    M = [[ent(c_) for c_ in l_[1:]] for l_ in t_[1:]]
    lignes_ok = all(sum(l_[:-1]) == l_[-1] for l_ in M)
    cols_ok = all(sum(M[i][j] for i in range(len(M) - 1)) == M[-1][j] for j in range(len(M[0])))
    return lignes_ok and cols_ok


def hauteur_lue(grads, v):
    """Hauteur d'une barre de valeur v lue sur la graduation écrite (règle de trois entre deux graduations voisines)."""
    for (a, ya), (b, yb) in zip(grads, grads[1:]):
        if a <= v <= b:
            return ya + (yb - ya) * (v - a) / (b - a)
    return None


def barres_ok(d_):
    return all(abs(hauteur_lue(d_["grads"], v) - y) < 1e-9 for _, v, y in d_["barres"])


def defauts_diag(d_):
    vals = [v for v, _ in d_["grads"]]
    ys = [y for _, y in d_["grads"]]
    D = set()
    if vals[0] != 0:
        D.add("zéro")
    if len({round((b - a) / (yb - ya), 9) for a, b, ya, yb in zip(vals, vals[1:], ys, ys[1:])}) > 1:
        D.add("irrégulière")
    if not d_["titre"]:
        D.add("titre")
    return D


# ================================================================ quiz 1
V.titre("Quiz 1 : vocabulaire, préparation et recueil")
ROLES = {"Un membre du club de théâtre": "individu", "Les $17$ membres du club": "population",
         "Le nombre de livres lus": "caractère", "La réponse de Jade : $4$ livres": "donnée"}
demande = re.search(r"\*\*(individu|population|caractère|donnée)\*\*", Q["a1"]["enonce"]).group(1)
V.cle(Q["a1"], [ROLES[c_] == demande for c_ in Q["a1"]["choix"]])
V.ok(sorted(ROLES[c_] for c_ in Q["a1"]["choix"]) == ["caractère", "donnée", "individu", "population"],
     "a1 : les quatre choix sont les quatre mots du vocabulaire (population, individu, caractère, donnée)")
t1 = TAB["a1_enonce"]
V.ok(t1 == TAB["a1_corrige"] and ["Jade", "$4$"] in t1 and t1[0][1] == "livres lus" and "$17$ membres" in FIG["a1_enonce"]
     and nombres(Q["a1"]["enonce"])[0] == 17, "a1 : la réponse de Jade (4 livres) est dans le tableau ; 17 membres annoncés")

QUANTITATIF = {"numéro de dossard": False, "nombre de livres lus": True, "hauteur de pluie": True}
V.vf(Q["a2"], QUANTITATIF["numéro de dossard"] if "quantitatif" in Q["a2"]["enonce"] else None)
d2 = FM.DOSSARDS["a2_enonce"]
V.ok(d2 == FM.DOSSARDS["a2_corrige"] and all("$%d$" % n_ in FIG["a2_enonce"] for n_ in d2)
     and "$%d + %d = %d$" % (d2[0], d2[1], d2[0] + d2[1]) in FIG["a2_corrige"] and "$208 + 315$" in Q["a2"]["explication"],
     "a2 : les dossards 208, 315 et 76 sont dessinés ; somme 208 + 315 = 523 recalculée (sans signification)")

rep3 = [ent(l_[1]) for l_ in TAB["a3_enonce"][1:]]
enf3 = nombres(Q["a3"]["enonce"])[0]
deux3 = sum(rep3) - enf3
V.ok(sum(rep3) == 31 and 0 < deux3 <= enf3, f"a3 : {sum(rep3)} réponses pour {enf3} enfants ; {deux3} deuxièmes jeux, au plus un par enfant")
V.saisies(Q["a3"], rat(deux3))
V.ok(refusees(Q["a3"]) == [sum(rep3), enf3, sum(rep3) + enf3] and FM.BANDES["a3_corrige"] == [enf3, deux3],
     "a3 : refusées 31 (les réponses), 23 (les enfants), 54 ; barre de comptage 23 + 8 à l'échelle")


def defauts_question(q_):
    t_ = q_.lower()
    D = set()
    if re.search(r"\b(beaucoup|souvent|peu)\b", t_):
        D.add("floue")
    if t_.startswith("« combien") and not re.search(r"\b(min|minutes|heures|h|km|kg|cm)\b", t_):
        D.add("unité")
    if ":" in t_ and "autre" not in t_:
        D.add("réponses")
    if ":" in t_ and "autre" in t_ and "plusieurs" not in t_ and "une seule" not in t_:
        D.add("plusieurs")
    return D


CLES4 = [("pas claire", "floue"), ("unité", "unité"), ("réponses prévues", "réponses"), ("plusieurs réponses", "plusieurs")]


def cle_defaut(t_):
    k_ = [c_ for m_, c_ in CLES4 if m_ in t_]
    return k_[0] if len(k_) == 1 else None


g4, d4 = Q["a4"]["gauche"], Q["a4"]["droite"]
appl4 = [[defauts_question(g_) == {cle_defaut(d_)} for d_ in d4] for g_ in g4]
V.ok(appariements(appl4) == 1 and all(appl4[i][i] for i in range(4)) and all(len(defauts_question(g_)) == 1 for g_ in g4),
     "a4 : défauts retrouvés sur le texte de chaque question (mot flou, nombre sans unité, liste sans « autre », "
     "liste sans « une seule » ni « plusieurs ») : un seul défaut par question, une seule façon d'associer")
V.ok([a_[0] for a_ in FM.A4[:2]] == g4[:2] and g4[2].endswith(FM.A4[2][0][3:]) and g4[3].startswith(FM.A4[3][0][:-4]),
     "a4 : le schéma reprend les quatre questions, dans l'ordre, avec une version corrigée de chacune")


def en_mm(c_):
    return nombres(c_)[0] * (10 if "cm" in c_ else 1)


MM5 = {l_[0]: en_mm(l_[1]) for l_ in FM.A5[1:]}
BRUT5 = {l_[0]: nombres(l_[1])[0] for l_ in FM.A5[1:]}
tot5 = sum(MM5.values())
c5 = Q["a5"]["choix"]
V.cle(Q["a5"], [MM5["mardi"] == nombres(c5[0])[0], MM5["mercredi"] - MM5["jeudi"] == nombres(c5[1])[0], tot5 == nombres(c5[2])[0],
                min(MM5, key=MM5.get) == "mardi", tot5 == nombres(c5[4])[0]])
V.ok(sum(BRUT5.values()) == Fr("23.8") and min(BRUT5, key=BRUT5.get) == "mardi" and min(MM5, key=MM5.get) == "lundi",
     "a5 : pièges recalculés : 23,8 = somme des nombres du carnet sans conversion ; sans conversion, mardi (0,7) "
     "paraît le moins pluvieux, alors que c'est lundi (4 mm < 7 mm)")
V.ok([ent(l_[2]) for l_ in TAB["a5_corrige"][1:]] == list(MM5.values()) and "en mm" not in FIG["a5_enonce"],
     "a5 : colonne « en mm » du corrigé = conversions recalculées ; énoncé sans cette colonne")

# ================================================================ quiz 2
V.titre("Quiz 2 : organiser, filtrer, présenter et conclure")
tb1 = TAB["b1_enonce"]
ligne1 = next(i for i, l_ in enumerate(tb1) if l_[0] and "du groupe " + l_[0] in Q["b1"]["enonce"])
col1 = next(j for j, c_ in enumerate(tb1[0]) if c_ and "choisi le " + c_ in Q["b1"]["enonce"])
case1 = ent(tb1[ligne1][col1])
V.cle(Q["b1"], [ent(c_) == case1 for c_ in Q["b1"]["choix"]])
V.ok(double_entree_ok(tb1) and tb1[ligne1][0] == "Loutres" and tb1[0][col1] == "judo" and tb1 == TAB["b1_corrige"],
     "b1 : tableau cohérent (lignes et colonnes ont leur total) ; case lue : ligne Loutres, colonne judo")
V.ok(sorted(ent(c_) for c_ in Q["b1"]["choix"]) == sorted([case1, ent(tb1[ligne1][1]), ent(tb1[1][col1]), ent(tb1[-1][col1])]),
     "b1 : distracteurs = autre colonne (12), autre ligne (9), total de la colonne (14)")

borne2, duree2 = nombres(Q["b2"]["enonce"])[:2]
V.vf(Q["b2"], duree2 <= borne2 if "au plus" in Q["b2"]["enonce"] else duree2 < borne2)
D2 = FM.DROITES["b2_corrige"]
x90 = D2["x"][90]
V.ok(abs(x90 - (90 - D2["v0"]) * D2["k"]) < 1e-9 and "\\fill[otGreenDark] (%s,.5) circle (.09)" % FM.f7(x90) in FIG["b2_corrige"]
     and "\\filldraw[fill=white,draw=otOrange!90!black,line width=1.2pt] (%s,1.5) circle (.09)" % FM.f7(x90) in FIG["b2_corrige"],
     "b2 : droite graduée : point plein à 90 pour « au plus », point vide à 90 pour « moins de », à la bonne abscisse")

seg3 = Q["b3"]["enonce"].split("Réponses :")[1].split("On les regroupe")[0]
vals3 = [int(v_) for v_ in nombres(seg3)]
n3 = nombres(Q["b3"]["enonce"])[0]
cat3 = [sum(v_ < 15 for v_ in vals3), sum(15 <= v_ <= 29 for v_ in vals3), sum(v_ >= 30 for v_ in vals3)]
V.ok(vals3 == FM.B3 and len(vals3) == n3 and sum(cat3) == n3, f"b3 : {len(vals3)} réponses relues ; catégories {cat3}, somme {sum(cat3)}")
V.saisies(Q["b3"], rat(cat3[2]))
V.ok(refusees(Q["b3"]) == [sum(v_ > 30 for v_ in vals3), cat3[1], n3] and sum(v_ == 30 for v_ in vals3) == 2,
     "b3 : refusées 4 (en oubliant les deux 30), 5 (autre catégorie), 15 (le total)")
V.ok(FM.CARTES["b3_corrige"] == [(v_, v_ >= 30) for v_ in vals3] and [ent(l_[1]) for l_ in TAB["b3_corrige"][1:]] == cat3 + [n3],
     "b3 : cartes vertes = réponses de 30 min ou plus ; tableau des catégories recompté")

dg = DIA["b4_enonce"]
V.ok(len(dg) == 4 and all([b_[:2] for b_ in d_["barres"]] == [(c_, v_) for c_, v_ in zip(FM.COULEURS, FM.VAL_COUL)] for d_ in dg),
     "b4 : les quatre diagrammes montrent les mêmes données (A 6, B 3, C 5)")
V.ok(all(barres_ok(d_) for d_ in dg + DIA["b4_corrige"]), "b4 : chaque barre a la hauteur lue sur la graduation écrite de son diagramme")
CLES_B4 = [("ne part pas de", {"zéro"}), ("Rien à corriger", set()), ("titre de l'axe", {"titre"}), ("pas régulière", {"irrégulière"})]


def cle_b4(t_):
    k_ = [c_ for m_, c_ in CLES_B4 if m_ in t_]
    return k_[0] if len(k_) == 1 else None


appl_b4 = [[defauts_diag(dg[i]) == cle_b4(d_) for d_ in Q["b4"]["droite"]] for i in range(4)]
V.ok(appariements(appl_b4) == 1 and all(appl_b4[i][i] for i in range(4)),
     "b4 : défauts retrouvés sur chaque graduation (départ, rapport écart de valeur / écart de hauteur, titre) : "
     "un seul défaut par diagramme, une seule façon d'associer")
d_juste = dg[1]
V.ok(len({round(y / v, 9) for _, v, y in d_juste["barres"]}) == 1 and len({round(y / v, 9) for _, v, y in dg[3]["barres"]}) > 1,
     "b4 : diagramme juste : hauteurs proportionnelles aux effectifs ; diagramme irrégulier : elles ne le sont plus")


def km(c_):
    return nombres(c_)[0]


def minutes(c_):
    n_ = [int(v_) for v_ in nombres(c_)]
    return 60 * n_[0] + (n_[1] if len(n_) > 1 else 0)


R5 = TAB["b5_enonce"][1:]
lmax, hmax = nombres(Q["b5"]["enonce"])[:2]
e1 = [r_ for r_ in R5 if km(r_[1]) <= lmax]
e2 = [r_ for r_ in e1 if minutes(r_[2]) < 60 * hmax]
e3 = [r_[0] for r_ in e2 if r_[3] == "oui"]
c5b = Q["b5"]["choix"]
lieu5 = [next((r_[0] for r_ in R5 if r_[0] in c_), None) for c_ in c5b]
V.cle(Q["b5"], [len(e1) == nombres(c5b[0])[0], lieu5[1] in e3, len(e3) == nombres(c5b[2])[0], lieu5[3] in e3, lieu5[4] in e3])
V.ok(lieu5 == [None, "Sapins", None, "Cascade", "Vallon"] and e3 == ["Moulin", "Étangs", "Sapins"] and any(km(r_[1]) == lmax for r_ in e2) and any(minutes(r_[2]) == 60 * hmax for r_ in e1),
     "b5 : filtrage refait critère par critère ; cas limites présents : 12 km (gardé, « au plus ») et 4 h (barré, « moins de »)")
V.ok(FM.GARDEES_B5 == e3 and TAB["b5_corrige"] == TAB["b5_enonce"] and "otGreen" not in FIG["b5_enonce"],
     "b5 : lieux surlignés en vert dans le corrigé = filtrage recalculé ; énoncé sans surlignage")

# ================================================================ épreuve
V.titre("Épreuve : l'enquête du petit-déjeuner")
ctx = EXO["contexte"]
valeurs1 = [v_.strip() for v_ in re.split(r",| ou ", re.search(r"\(([^)]*) : une seule réponse\)", ctx).group(1))]
qualitatif = all(not re.search(r"\d", v_) for v_ in valeurs1)
V.cle(EQ["x1"], [c_ == ("Un caractère qualitatif" if qualitatif else "Un caractère quantitatif") for c_ in EQ["x1"]["choix"]])
V.ok(valeurs1 == FM.BOISSONS and int(re.search(r"\$(\d+)\$", ctx).group(1)) == FM.TOTAL, "x1 : valeurs du caractère relues dans le contexte (des mots) ; 27 élèves")

V.vf(EQ["x2"], all(FM.TOTAL + k_ > FM.TOTAL for k_ in range(1, FM.TOTAL + 1)))
V.ok(FM.BANDES["x2_corrige"] == [27, 5] and "$27 + 5 = 32$" in EQ["x2"]["explication"], "x2 : exemple recalculé : 27 + 5 = 32 réponses")

t3 = TAB["x3_enonce"]
conn3 = [ent(l_[1]) for l_ in t3[1:-1] if ent(l_[1]) is not None]
tot3 = ent(t3[-1][1])
manq3 = tot3 - sum(conn3)
V.ok([l_[0] for l_ in t3[1:-1] if ent(l_[1]) is None] == ["jus de fruits"] and t3[[l_[0] for l_ in t3].index("jus de fruits")][1] == "?",
     "x3 : une seule case effacée, celle du jus de fruits (marquée « ? »)")
V.saisies(EQ["x3"], rat(manq3))
V.ok(refusees(EQ["x3"]) == [sum(conn3), tot3 + sum(conn3)] and [ent(l_[1]) for l_ in TAB["x3_corrige"][1:-1]] == FM.EFF
     and sum(FM.EFF) == tot3 == FM.TOTAL, "x3 : refusées 21 et 48 ; tableau complété = effectifs de la classe, somme 27")

DUR = {"min": 60, "s": 1}


def secondes(c_):
    if "quart d'heure" in c_:
        return 15 * 60
    u_ = (re.search(r"\\text\{(min|s)\}", c_) or re.search(r"\$\s*(min|s)\b", c_)).group(1)
    return nombres(c_)[0] * DUR[u_]


et4 = EQ["x4"]["etapes"]
S4 = [secondes(e_.split(" : ")[1]) for e_ in et4]
perms4 = [p_ for p_ in itertools.permutations(range(4)) if all(S4[p_[i]] < S4[p_[i + 1]] for i in range(3))]
V.ok(perms4 == [(0, 1, 2, 3)], f"x4 : durées converties en secondes {[int(s_) for s_ in S4]} ; un seul rangement croissant parmi les 24, celui de la liste")
brut4 = [nombres(e_)[0] if nombres(e_) else 0 for e_ in et4]
V.ok(max(range(4), key=lambda i: brut4[i]) == 2 and max(range(4), key=lambda i: S4[i]) == 3
     and [(l_[0], ent(l_[1]) * 60) for l_ in TAB["x4_corrige"][1:]] == [(e_.split(" : ")[0], s_) for e_, s_ in zip(et4, S4)],
     "x4 : le plus grand nombre écrit (840, Chloé) n'est pas la plus longue durée (Yanis, un quart d'heure) ; corrigé rangé en minutes")


def lever(c_):
    h_, m_ = [int(v_) for v_ in nombres(c_)]
    return 60 * h_ + m_


R5x = FM.X5[1:]
gardes = [r_[0] for r_ in R5x if lever(r_[1]) < 7 * 60 and r_[2] == "chocolat"]
V.saisies(EQ["x5"], rat(len(gardes)))
V.ok(refusees(EQ["x5"]) == [sum(lever(r_[1]) <= 7 * 60 and r_[2] == "chocolat" for r_ in R5x), sum(lever(r_[1]) < 7 * 60 for r_ in R5x)]
     and sum(r_[2] == "chocolat" for r_ in R5x) == 5 and any(lever(r_[1]) == 7 * 60 for r_ in R5x),
     "x5 : refusées 4 (en gardant 7 h 00 pile), 5 (un seul critère) ; cas limite 7 h 00 présent")
V.ok(gardes == ["Anouk", "Elsa", "Gaspard"] and all(n_ in EQ["x5"]["explication"] for n_ in gardes), "x5 : élèves gardés : Anouk, Elsa, Gaspard")

d6 = DIA["x6_enonce"][0]
h6 = {c_.replace("\\\\", " "): y for c_, _, y in d6["barres"]}
v6 = {c_.replace("\\\\", " "): v for c_, v, _ in d6["barres"]}
rap_h = h6["chocolat"] / h6["eau"]
rap_v = Fr(v6["chocolat"], v6["eau"])
V.vf(EQ["x6"], abs(rap_h - rap_v) < 1e-9)
V.ok(abs(rap_h - 7) < 1e-9 and rap_v == 3 and "sept fois" in EQ["x6"]["enonce"] and defauts_diag(d6) == {"zéro"} and barres_ok(d6),
     "x6 : sur l'axe qui part de 2, la barre du chocolat est 7 fois plus haute que celle de l'eau (relu) ; effectifs : 9 ÷ 3 = 3")
d6c = DIA["x6_corrige"][0]
V.ok(defauts_diag(d6c) == set() and barres_ok(d6c) and len({round(y / v, 9) for _, v, y in d6c["barres"]}) == 1
     and [v for _, v, _ in d6c["barres"]] == FM.EFF == [v for _, v, _ in d6["barres"]],
     "x6 : corrigé : axe qui part de 0, hauteurs proportionnelles ; mêmes effectifs que le tableau de la classe")

eff7 = dict(re.findall(r"(lait|jus de fruits|chocolat|eau|rien) \$(\d+)\$", EQ["x7"]["enonce"]))
eff7 = {k_: int(v_) for k_, v_ in eff7.items()}
tot7 = sum(eff7.values())
c7 = EQ["x7"]["choix"]
faits7 = [max(eff7, key=eff7.get) == "chocolat", 3 * eff7["chocolat"] == tot7, [int(n_) for n_ in re.findall(r"\$(\d+)\$", c7[2])] == [eff7["rien"], tot7],
          2 * eff7["chocolat"] > tot7, 2 * eff7["chocolat"] > tot7]
V.cle(EQ["x7"], [("6e C" in c_) and f_ for c_, f_ in zip(c7, faits7)])   # on ne conclut que sur la population interrogée
V.ok(list(eff7.values()) == FM.EFF and tot7 == FM.TOTAL and list(eff7) == FM.BOISSONS,
     "x7 : effectifs de l'énoncé = tableau de la classe ; somme 27 ; la France n'a pas été interrogée (conclusion abusive)")

t8, t8c = TAB["x8_enonce"], TAB["x8_corrige"]
fav, tav, tg = ent(t8[1][1]), ent(t8[1][3]), ent(t8[3][2])
g_av = tav - fav
rep8 = tg - g_av
V.ok(t8[2][2] == "?" and ent(t8[2][1]) is None and ent(t8[1][2]) is None and ent(t8[2][3]) is None and double_entree_ok(t8c)
     and all(t8[i][j] in ("", "?") or t8[i][j] == t8c[i][j] for i in range(4) for j in range(4)),
     "x8 : cases effacées ; tableau complété du corrigé cohérent (lignes et colonnes) et d'accord avec les cases données")
V.saisies(EQ["x8"], rat(rep8))
V.ok(refusees(EQ["x8"]) == [g_av, ent(t8[3][3]) - tav, tg - fav] and ent(t8c[2][2]) == rep8 and ent(t8c[1][2]) == g_av,
     "x8 : refusées 4 (garçons avant 7 h), 17 (total de la colonne), 7 (13 − 6, une case des filles)")
V.ok(ent(t8[3][3]) == FM.TOTAL and ent(t8c[3][1]) + ent(t8c[3][2]) == FM.TOTAL
     and sum(lever(r_[1]) < 420 for r_ in R5x) <= tav and sum(lever(r_[1]) >= 420 for r_ in R5x) <= ent(t8c[2][3])
     and all(sum(r_[2] == b_ for r_ in R5x) <= e_ for b_, e_ in zip(FM.BOISSONS, FM.EFF)),
     "épreuve : données cohérentes d'une question à l'autre (27 élèves, levers et boissons des huit élèves compatibles avec la classe)")

# ================================================================ données
V.titre("Données")
DON = [r"$17$ membres", r"numéro de dossard", r"$23$ enfants", r"jeux de société", r"pluviomètre", r"$23{,}8\ \text{mm}$",
       r"Castors et Loutres", r"Le phare", r"$15$ élèves combien de minutes ils ont lu", r"club de marche", r"des Sapins",
       r"petit-déjeuner", r"6e C", r"un quart d'heure", r"$840\ \text{s}$", r"Combien de temps dors-tu"]
DEJA = [r"prix au plus $10$ €", r"numéro de casier", r"haricot", r"pointure", r"$480$ élèves", r"« Aimes-tu le sport ? »",
        r"Collège à vélo", r"demi-pensionnaire", r"club de football"]
controle_donnees(DON, DEJA, "prix au plus 10 €, numéro de casier, haricot, pointure, 480 élèves, « Aimes-tu le sport ? », "
                            "Collège à vélo, demi-pensionnaire, club de football")
txt_q = " ".join(str(v_) for q_ in V.QUESTIONS for k_, v_ in q_.items() if k_ not in ("figure", "figure_corrige", "id")) + ctx
SRC_NB = set(re.findall(NUM, tout)) - set(re.findall(r"\d{4}", tout))
NB_Q = set(re.findall(NUM, txt_q)) | {str(v_) for v_ in FM.NUM_A2}
INHERENTS = {str(k) for k in range(46)} | {"50", "60", "13{,}5"}   # petits nombres ; 60 : 1 h = 60 min ; 13,5 : moitié de 27
pris = sorted(NB_Q - INHERENTS & SRC_NB)
V.ok(not pris, f"les {len(NB_Q - INHERENTS)} nombres au-delà de 45 et décimaux des questions sont absents des sources {pris}")
SERIES_SRC = [[9, 4, 8, 6, 1], [5, 12, 8, 25, 15, 10, 7, 30, 18, 12], [34, 12, 14], [28, 15, 17], [14, 11, 3]]
V.ok(not any(s_[:3] == v_[i:i + 3] for s_ in SERIES_SRC for v_ in (FM.EFF, FM.B3, FM.VAL_COUL, rep3) for i in range(len(v_) - 2)),
     "séries de données (effectifs, durées de lecture, voix, jeux) différentes de celles du cours et des exercices")
NOMS_SRC = ["Inès", "Lou", "Sam", "Malo", "Zoé", "Hugo"]
pris_n = [n_ for n_ in NOMS_SRC if re.search(r"\b%s\b" % n_, txt_q + " ".join(FIG.values()))]
V.ok(not pris_n and all(n_ in tout for n_ in NOMS_SRC), f"prénoms des exercices (Inès, Lou, Sam, Malo, Zoé, Hugo) non repris {pris_n}")

# ================================================================ figures
fin_figures()
ENONCES = [n_ for n_ in FIG if n_.endswith("_enonce")]
V.ok(all("otGreen" not in FIG[n_] and "otOrange" not in FIG[n_] for n_ in ENONCES),
     f"les {len(ENONCES)} figures d'énoncé sont sans vert ni orange (aucun élément de réponse)")
V.ok("$6$" not in FIG["x3_enonce"] and "$9$" not in FIG["x8_enonce"] and "$4$" not in FIG["x8_enonce"]
     and "rien à corriger" not in FIG["b4_enonce"] and "individu" not in FIG["a1_enonce"]
     and "qualitatif" not in FIG["a2_enonce"], "énoncés : ni case cherchée, ni conversion, ni verdict, ni mot du vocabulaire attendu")
V.ok(all("otGreen" in FIG[n_] for n_ in FIG if n_.endswith("_corrige")), "chaque corrigé est complété en vert foncé")
V.fin()
