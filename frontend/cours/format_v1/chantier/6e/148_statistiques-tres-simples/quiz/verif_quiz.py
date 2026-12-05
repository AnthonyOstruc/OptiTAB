# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Statistiques très simples » (6e, notion 148).

Diagrammes en barres relus sur leur graduation écrite (hauteur de chaque barre, valeur posée sur une ligne de la
graduation, départ à 0, régularité, titre) ; diagrammes circulaires : somme des angles 360°, angle droit codé pour
chaque quart, effectifs recalculés à partir des angles (entiers), étiquettes posées loin des rayons ; courbes : points
posés sur la graduation, hausses de chaque intervalle, plus forte hausse unique, « doublé » et « triplé » recalculés ;
tableaux relus case par case et totaux ; proportions comparées en fractions exactes ; défauts d'un axe retrouvés sur
la graduation ; appariements uniques ; cohérence des données de l'épreuve d'une question à l'autre ; données absentes
du cours, des exercices et de la fiche ; figures d'énoncé sans la réponse ; jamais « brevet ».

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
TAB, DIA, SEC, COU, PARTS, PLACES = FM.TABLEAUX, FM.DIAGRAMMES, FM.SECTEURS, FM.COURBES, FM.PARTS, FM.PLACES
NUM = r"(?<![\d{},])\d+(?:\{,\}\d+)?(?![\d{])"


def nb(t_):
    return Fr(t_.replace("{,}", ".").replace(",", ".").replace("\\,", ""))


def entiers(s_):
    r"""Nombres écrits entre dollars ($24$, $1\,080$) : jamais le « 6 » de « 6e »."""
    return [Fr(m_.replace("\\,", "")) for m_ in re.findall(r"\$(\d+(?:\\,\d{3})*)", s_)]


def ent(c_):
    n_ = entiers(c_)
    return n_[0] if n_ else None


def rat(f_):
    f_ = Fr(f_)
    return sp.Rational(f_.numerator, f_.denominator)


def refusees(q_):
    return [nb(r_) for r_ in q_["refusees"]]


def hauteur_lue(grads, v):
    for (a, ya), (b, yb) in zip(grads, grads[1:]):
        if a <= v <= b:
            return ya + (yb - ya) * (v - a) / (b - a)
    return None


def barres_ok(d_):
    return all(abs(hauteur_lue(d_["grads"], v) - y) < 1e-9 for _, v, y in d_["barres"])


def sur_lignes(d_):
    """Chaque barre s'arrête sur une ligne de la graduation (nombre écrit ou ligne intermédiaire) : valeur lisible."""
    ys = [y for _, y in d_["grads"]] + d_["mineures"]
    return all(any(abs(y - z) < 1e-9 for z in ys) for _, _, y in d_["barres"])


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


def pas_lignes(d_):
    """Valeur d'une ligne : écart entre deux lignes voisines (nombres écrits et lignes intermédiaires réunis)."""
    g_ = d_["grads"]
    k_ = (g_[1][0] - g_[0][0]) / (g_[1][1] - g_[0][1])
    ys = sorted({round(y, 9) for _, y in g_} | {round(y, 9) for y in d_["mineures"]})
    ecarts = {round((b - a) * k_, 6) for a, b in zip(ys, ys[1:])}
    return ecarts.pop() if len(ecarts) == 1 else None


def valeurs(nom):
    return {c_: v for c_, v, _ in DIA[nom][0]["barres"]}


def secteurs_ok(nom):
    s_ = SEC[nom]
    angles = [a_ for _, a_, _, _ in s_]
    contigus = all(abs(s_[i][3] - s_[i + 1][2]) < 1e-9 for i in range(len(s_) - 1))
    quarts = [i for i, a_ in enumerate(angles) if a_ == 90]
    return sum(angles) == 360 and contigus and sorted(SEC[nom + "_droits"]) == quarts


def angle(nom, lab):
    return next(a_ for l_, a_, _, _ in SEC[nom] if l_ == lab)


def courbe_ok(nom):
    c_ = COU[nom]
    ys = [y for _, y in c_["grads"]] + c_["mineures"]
    sur = all(any(abs(y - z) < 1e-9 for z in ys) for _, y in c_["pts"])
    reg = len({round(y / v, 9) for v, y in c_["grads"] if v}) == 1 and c_["grads"][0][0] == 0
    return sur and reg and all(abs(y - v * c_["sy"]) < 1e-9 for (_, y), v in zip(c_["pts"], c_["vals"]))


def hausses(nom):
    v_ = COU[nom]["vals"]
    return [b - a for a, b in zip(v_, v_[1:])]


# ================================================================ quiz 1
V.titre("Quiz 1 : barres, disques et courbes")
d1 = DIA["a1_enonce"][0]
v1 = valeurs("a1_enonce")
grand, petit = [s_ for s_ in FM.SPORTS if s_ in Q["a1"]["enonce"]]
fois1 = Fr(v1[grand], v1[petit])
V.cle(Q["a1"], [ent(c_) == fois1 for c_ in Q["a1"]["choix"]])
V.ok(barres_ok(d1) and sur_lignes(d1) and defauts_diag(d1) == set() and pas_lignes(d1) == 4 and fois1 == 3,
     "a1 : barres relues sur la graduation de 4 en 4 (départ 0, régulière, titrée) ; basket 24, tennis 8 ; 24 ÷ 8 = 3")
V.ok(sorted(ent(c_) for c_ in Q["a1"]["choix"]) == sorted([fois1, v1[grand] - v1[petit], 2, pas_lignes(d1)]),
     "a1 : distracteurs = la différence (16), le pas (4) et 2")

V.vf(Q["a2"], 4 * angle("a2_enonce", "gâteau") == 360)
V.ok(secteurs_ok("a2_enonce") and SEC["a2_enonce"] == SEC["a2_corrige"] and "circ" not in FIG["a2_enonce"],
     "a2 : angles 150 + 90 + 75 + 45 = 360 ; seul le secteur de 90° porte l'angle droit codé ; énoncé sans angle écrit")

tot3 = ent(Q["a3"]["enonce"])
eff3 = {l_: Fr(tot3 * a_, 360) for l_, a_, _, _ in SEC["a3_enonce"]}
V.saisies(Q["a3"], rat(eff3["théâtre"]))
V.ok(secteurs_ok("a3_enonce") and all(e_.denominator == 1 for e_ in eff3.values()) and sum(eff3.values()) == tot3
     and all(re.search(r"(?<![\d.])%d(?![\d])" % e_, Q["a3"]["explication"]) for e_ in eff3.values()),
     f"a3 : effectifs recalculés à partir des angles {dict((k_, int(v_)) for k_, v_ in eff3.items())} : entiers, somme {tot3}, tous écrits dans le corrigé")
V.ok(refusees(Q["a3"]) == [angle("a3_enonce", "théâtre"), tot3 / 2] and "$%d^\\circ$" % angle("a3_enonce", "théâtre") in FIG["a3_enonce"],
     "a3 : refusées 120 (l'angle pris pour un effectif) et 36 (la moitié) ; les angles sont écrits sur l'énoncé")

MOIS_LONGS = ["avril", "mai", "juin", "juillet", "août"]
c4 = COU["a4_enonce"]
V.ok(all(m_.startswith(e_.rstrip(".")) for m_, e_ in zip(MOIS_LONGS, c4["etiq"])) and courbe_ok("a4_enonce") and c4["vals"] == COU["a4_corrige"]["vals"],
     "a4 : chaque point est posé sur une ligne de la graduation (valeur lisible), graduation régulière qui part de 0")
h4 = hausses("a4_enonce")
hmax = max(h4)


def comportement(d_):
    if d_ > 0:
        return "La plus forte hausse" if d_ == hmax else "Une petite hausse"
    return "Ni hausse ni baisse" if d_ == 0 else "Une baisse"


per4 = [tuple(MOIS_LONGS.index(m_) for m_ in re.findall(r"(avril|mai|juin|juillet|août)", g_)) for g_ in Q["a4"]["gauche"]]
appl4 = [[comportement(h4[a_]) == d_ and b_ == a_ + 1 for d_ in Q["a4"]["droite"]] for a_, b_ in per4]
V.ok(appariements(appl4) == 1 and all(appl4[i][i] for i in range(4)) and h4.count(hmax) == 1 and 0 < [d_ for d_ in h4 if d_ > 0 and d_ != hmax][0] < hmax / 2,
     f"a4 : variations recalculées {h4} : une petite hausse, la plus forte (unique), ni hausse ni baisse, une baisse ; une seule façon d'associer")

c5 = COU["a5_enonce"]
sem5 = [int(e_) for e_ in c5["etiq"]]
H5 = dict(zip(sem5, c5["vals"]))
ch5 = [[int(n_) for n_ in entiers(c_)] for c_ in Q["a5"]["choix"]]
d5 = {(a_, b_): H5[b_] - H5[a_] for a_, b_ in zip(sem5, sem5[1:])}
V.cle(Q["a5"], [H5[ch5[0][1]] - H5[ch5[0][0]] == ch5[0][2],
                max(d5, key=d5.get) == tuple(ch5[1]) and list(d5.values()).count(max(d5.values())) == 1,
                H5[ch5[2][1]] == ch5[2][2] * H5[ch5[2][0]],
                ch5[3][0] in H5 and H5[ch5[3][0]] == ch5[3][1],
                H5[ch5[4][1]] < H5[ch5[4][0]]])
V.ok(courbe_ok("a5_enonce") and ch5[3][0] not in H5 and ch5[3][1] == (H5[2] + H5[4]) / 2,
     "a5 : points sur la graduation ; semaine 3 non mesurée ; le piège 12 cm est le milieu de 8 et 16 (on ne peut qu'estimer)")

# ================================================================ quiz 2
V.titre("Quiz 2 : tableaux, proportions et esprit critique")
t1 = TAB["b1_enonce"]
lig1 = next(l_ for l_ in t1[1:] if l_[0] in Q["b1"]["enonce"])
tot1 = sum(ent(c_) for c_ in lig1[1:])
col_juin = sum(ent(l_[1]) for l_ in t1[1:])
V.cle(Q["b1"], [ent(c_) == tot1 for c_ in Q["b1"]["choix"]])
V.ok(lig1[0] == "tomates" and sorted(ent(c_) for c_ in Q["b1"]["choix"]) == sorted([tot1, ent(lig1[2]), col_juin, ent(lig1[1])])
     and t1 == TAB["b1_corrige"], "b1 : ligne des tomates 14 + 23 = 37 ; distracteurs : une seule case (23, 14), la colonne de juin (29)")

p2 = re.findall(r"(6e [EF]), \$(\d+)\$ élèves sur \$(\d+)\$", Q["b2"]["enonce"].replace("En 6e", "6e").replace("en 6e", "6e"))
prop2 = {k_: Fr(int(a_), int(b_)) for k_, a_, b_ in p2}
V.vf(Q["b2"], prop2["6e F"] > prop2["6e E"])
V.ok(len(prop2) == 2 and PARTS["b2_corrige"] == [(9, 18), (10, 25)] and prop2["6e E"] == Fr(1, 2) and 10 > 9,
     "b2 : 9/18 = 1/2 et 10/25 = 2/5 comparés en fractions exactes ; la 6e F a plus d'inscrits mais une plus petite part")

d3 = DIA["b3_enonce"][0]
v3 = [v for _, v, _ in d3["barres"]]
V.saisies(Q["b3"], rat(sum(v3)))
V.ok(barres_ok(d3) and sur_lignes(d3) and pas_lignes(d3) == 5 and defauts_diag(d3) == set()
     and refusees(Q["b3"]) == [sum(Fr(v_, 5) for v_ in v3), sum(v3) - min(v3)],
     "b3 : une ligne vaut 5 vélos ; refusées 20 (les lignes comptées) et 90 (un jour oublié)")
V.ok([ent(l_[1]) for l_ in TAB["b3_corrige"][1:]] == v3 + [sum(v3)], "b3 : tableau du corrigé = valeurs lues sur le diagramme, total 100")

REPR = [("Comparer", "barres"), ("partage", "circulaire"), ("semaine après semaine", "courbe"), ("exactes", "tableau")]
appl_b4 = [[any(m_ in g_ and r_ in d_.lower() for m_, r_ in REPR) for d_ in Q["b4"]["droite"]] for g_ in Q["b4"]["gauche"]]
V.ok(appariements(appl_b4) == 1 and all(appl_b4[i][i] for i in range(4)),
     "b4 : comparer → barres ; partager un total → disque ; suivre le temps → courbe ; valeurs exactes → tableau : une seule façon d'associer")

d5b = DIA["b5_enonce"][0]
v5b = valeurs("b5_enonce")
haut = {c_: y for c_, _, y in d5b["barres"]}
ch5b = Q["b5"]["choix"]
juste = DIA["b5_corrige"][1]
hj = {c_: y for c_, _, y in juste["barres"]}
V.cle(Q["b5"], [abs(haut["2025"] / haut["2024"] - 2) < 1e-9, v5b["2025"] - v5b["2024"] == ent(ch5b[1]), d5b["grads"][0][0] != 0,
                v5b["2025"] == 2 * v5b["2024"], abs(hj["2025"] / hj["2024"] - 2) < 1e-9])
V.ok(defauts_diag(d5b) == {"zéro"} and barres_ok(d5b) and sur_lignes(d5b) and defauts_diag(juste) == set() and barres_ok(juste)
     and DIA["b5_corrige"][0]["grads"] == d5b["grads"] and [b_[:2] for b_ in juste["barres"]] == [b_[:2] for b_ in d5b["barres"]],
     "b5 : axe à partir de 40 (barres de 6 et 12 au-dessus) ; corrigé : même diagramme puis axe à partir de 0, hauteurs proportionnelles (46 et 52)")

# ================================================================ épreuve
V.titre("Épreuve : la course solidaire")
dx1 = DIA["x1_enonce"][0]
vx = valeurs("x1_enonce")
cherche = next(n_ for n_ in FM.NIVEAUX if "coureurs de " + n_ in EQ["x1"]["enonce"])
V.cle(EQ["x1"], [ent(c_) == vx[cherche] for c_ in EQ["x1"]["choix"]])
grads_x1 = [v for v, _ in dx1["grads"]]
V.ok(barres_ok(dx1) and sur_lignes(dx1) and pas_lignes(dx1) == 6 and vx[cherche] not in grads_x1 and defauts_diag(dx1) == set()
     and sorted(ent(c_) for c_ in EQ["x1"]["choix"]) == sorted([vx[cherche], vx[cherche] / 6, vx[cherche] - 6, vx[cherche] + 6]),
     "x1 : la barre de la 4e s'arrête sur une ligne sans nombre (30, entre 24 et 36) ; distracteurs 5 (lignes comptées), 24 et 36")

tailles = {l_: a_ for l_, a_, _, _ in SEC["x2_enonce"]}
V.vf(EQ["x2"], 2 * tailles["M"] == 360)
totx = sum(vx.values())
V.ok(secteurs_ok("x2_enonce") and all((totx * a_) % 360 == 0 for a_ in tailles.values()) and "circ" not in FIG["x2_enonce"],
     f"x2 : angles 180 + 90 + 60 + 30 = 360 ; pour {totx} coureurs, chaque taille donne un nombre entier de tee-shirts ; énoncé sans angle écrit")

V.saisies(EQ["x3"], rat(totx))
V.ok(DIA["x3_enonce"] == DIA["x1_enonce"] and refusees(EQ["x3"]) == [sum(Fr(v_, 6) for v_ in vx.values()), max(vx.values())]
     and [ent(l_[1]) for l_ in TAB["x3_corrige"][1:]] == list(vx.values()) + [totx],
     "x3 : même diagramme que x1 ; refusées 30 (les lignes comptées) et 60 (une seule barre) ; tableau du corrigé recompté")

c4x = COU["x4_enonce"]
h4x = hausses("x4_enonce")
ann = c4x["etiq"]
imax = h4x.index(max(h4x))
V.cle(EQ["x4"], [[int(n_) for n_ in re.findall(r"\$(\d{4})\$", c_)] == [int(ann[imax]), int(ann[imax + 1])] for c_ in EQ["x4"]["choix"]])
V.ok(courbe_ok("x4_enonce") and h4x.count(max(h4x)) == 1 and c4x["vals"][-1] == totx and ann[-1] == "2025",
     f"x4 : points sur la graduation ; hausses {h4x}, la plus forte unique (2022 → 2023) ; 2025 : {totx} coureurs, comme le diagramme")

tx5 = TAB["x5_enonce"]
dons = {l_[0]: ent(l_[1]) for l_ in tx5[1:-1]}
ordre5 = [re.match(r"La (\de)\.", e_).group(1) for e_ in EQ["x5"]["etapes"]]
V.ok(ordre5 == sorted(dons, key=dons.get, reverse=True) and len(set(dons.values())) == 4,
     f"x5 : niveaux rangés par dons décroissants {[int(dons[n_]) for n_ in ordre5]} : aucun ex aequo, un seul rangement")
V.ok(sum(dons.values()) == ent(tx5[-1][1]) == 1080 and ordre5 != FM.NIVEAUX and TAB["x5_corrige"][1:5] == [l_ + [r_] for l_, r_ in zip(tx5[1:5], ["1", "3", "4", "2"])],
     "x5 : total 1 080 € vérifié ; l'ordre des classes n'est pas l'ordre des dons ; colonne des rangs du corrigé recalculée")

p6 = dict((k_, Fr(int(a_), int(b_))) for k_, a_, b_ in re.findall(r"(6e|3e), \$(\d+)\$ élèves sur \$(\d+)\$", EQ["x6"]["enonce"].replace("En 6e", "6e")))
brut6 = [(k_, int(a_)) for k_, a_, _ in re.findall(r"(6e|3e), \$(\d+)\$ élèves sur \$(\d+)\$", EQ["x6"]["enonce"].replace("En 6e", "6e"))]
V.vf(EQ["x6"], p6["6e"] > p6["3e"])
V.ok(dict(brut6) == {"6e": vx["6e"], "3e": vx["3e"]} and vx["6e"] > vx["3e"] and PARTS["x6_corrige"] == [(54, 90), (60, 140)],
     "x6 : coureurs de 6e et de 3e = barres du diagramme (60 et 54) ; la 6e a plus de coureurs, mais 60/140 < 1/2 < 54/90")

c7 = COU["x7_enonce"]
v7 = c7["vals"]
ch7 = EQ["x7"]["choix"]
V.cle(EQ["x7"], [v7[-1] - v7[0] == ent(ch7[0]), v7[-1] > 2 * v7[0], all(d_ >= 0 for d_ in hausses("x7_enonce")), v7[-1] == 3 * v7[0],
                 "2026" in c7["etiq"]])
V.ok(c7 == COU["x4_enonce"] and 2 * v7[0] < v7[-1] < 3 * v7[0] and "\\dash pattern" not in FIG["x7_enonce"]
     and "(0,2.56) -- (5.25,2.56)" in FIG["x7_corrige"] and abs(160 * c7["sy"] - 2.56) < 1e-9,
     "x7 : même courbe que x4 ; 160 < 180 < 240 : plus que doublé, pas triplé ; pointillés du corrigé à la hauteur du double, 160")

tot8 = ent(EQ["x8"]["enonce"])
part8 = {l_: Fr(tot8 * a_, 360) for l_, a_, _, _ in SEC["x8_enonce"]}
V.saisies(EQ["x8"], rat(part8["refuge"]))
V.ok(secteurs_ok("x8_enonce") and tot8 == sum(dons.values()) and all(p_.denominator == 1 for p_ in part8.values())
     and refusees(EQ["x8"]) == [angle("x8_enonce", "refuge"), part8["épicerie"], part8["frais"]],
     "x8 : 1 080 € = total des dons du tableau ; parts 540, 360 et 180 entières ; refusées 120 (l'angle), 540 et 180 (les autres parts)")

# ================================================================ données
V.titre("Données")
DON = [r"basket", r"goûter préféré", r"ateliers du midi", r"baigneurs", r"tournesol", r"potager du collège",
       r"club d'échecs", r"vélos garés", r"masse d'un chiot", r"club de football", r"course solidaire", r"tee-shirts",
       r"refuge pour animaux", r"épicerie solidaire"]
DEJA = [r"moineaux", r"platanes", r"banquise", r"cigognes", r"Club A", r"vélos électriques", r"animal de compagnie",
        r"fruit préféré", r"Car scolaire", r"déchets triés"]
controle_donnees(DON, DEJA, "moineaux, platanes, banquise, cigognes, Club A, vélos électriques, animal de compagnie, "
                            "fruit préféré, car scolaire, déchets triés")
ctx = EXO["contexte"]
txt_q = " ".join(str(v_) for q_ in V.QUESTIONS for k_, v_ in q_.items() if k_ not in ("figure", "figure_corrige", "id")) + ctx
SRC_NB = set(re.findall(NUM, tout)) - set(re.findall(r"\d{4}", tout))
NB_Q = set(re.findall(NUM, txt_q)) - set(re.findall(r"\d{4}", txt_q))
ANGLES = {"60", "90", "120", "150", "180", "270", "360"}   # angles d'un disque : 360 et ses parts usuelles
INHERENTS = {str(k) for k in range(46)} | ANGLES | {"100"}  # 100 : un total rond (vélos de la semaine, hausse des coureurs)
pris = sorted(NB_Q - INHERENTS & SRC_NB)
V.ok(pris == ["80"], f"nombres au-delà de 45 des questions présents dans les sources : {pris} seulement (80 coureurs en 2021, "
                     "sans rapport avec les 80 arbres d'un exercice)")
SERIES_SRC = [[15, 25, 40, 10, 5], [35, 20, 15, 25, 10], [40, 20, 10, 10], [12, 18, 22, 21], [12, 5, 8], [10, 6, 9],
              [24, 12, 20, 15, 27, 18], [12, 6, 3, 3], [180, 90, 45, 45]]
MES = [FM.V_SPORTS, FM.VELOS, list(vx.values()), FM.BAIGNEURS, FM.TOURNESOL, FM.PARTICIPANTS,
       [a_ for _, a_ in FM.GOUTER], [a_ for _, a_ in FM.ATELIERS], [a_ for _, a_ in FM.TAILLES], [a_ for _, a_ in FM.DONS]]
V.ok(not any(s_[i:i + 3] == v_[j:j + 3] for s_ in SERIES_SRC for v_ in MES for i in range(len(s_) - 2) for j in range(len(v_) - 2)),
     "séries de données (barres, courbes, angles des disques) différentes de celles du cours et des exercices (aucune suite de 3 valeurs commune)")
V.ok(all(sum(a_ for _, a_ in p_) == 360 for p_ in (FM.GOUTER, FM.ATELIERS, FM.TAILLES, FM.DONS))
     and sorted(a_ for _, a_ in FM.GOUTER) != [45, 45, 90, 180], "angles des disques : somme 360, jamais le partage 180 / 90 / 45 / 45 des exercices")

# ================================================================ figures
fin_figures()
ENONCES = [n_ for n_ in FIG if n_.endswith("_enonce")]
V.ok(all("otGreen" not in FIG[n_] and "otOrange" not in FIG[n_] for n_ in ENONCES),
     f"les {len(ENONCES)} figures d'énoncé sont sans vert ni orange (aucun élément de réponse)")
V.ok("$24$" not in FIG["a3_enonce"] and "$100$" not in FIG["b3_enonce"] and "$180$" not in FIG["x3_enonce"]
     and "$360$" not in FIG["x8_enonce"] and "$37$" not in FIG["b1_enonce"] and "fois" not in FIG["a1_enonce"]
     and "+" not in "".join(textes(FIG["x4_enonce"]) + textes(FIG["a4_enonce"])),
     "énoncés : ni effectif cherché, ni total, ni hausse écrite")
V.ok(all("otGreen" in FIG[n_] for n_ in FIG if n_.endswith("_corrige")), "chaque corrigé est complété en vert foncé")
V.ok(all(m_ == "dehors" or m_ >= .04 for p_ in PLACES.values() for m_ in p_.values()),
     "disques : chaque étiquette est dans son secteur, à distance des deux rayons et de l'arc, ou juste à l'extérieur du disque")
V.fin()
