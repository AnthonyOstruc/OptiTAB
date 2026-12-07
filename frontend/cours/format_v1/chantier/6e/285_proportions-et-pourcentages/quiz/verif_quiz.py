# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Proportions et pourcentages » (6e, notion 285).

Tous les calculs sont refaits en fractions exactes : pourcentages lus sur une grille ou une bande, proportions
« partie sur tout », passages fraction ↔ pourcentage ↔ décimal, pourcentage d'une quantité (par 10 % et 5 %),
remises et prix payés, comparaisons de groupes de tailles différentes, pourcentage d'un pourcentage (le tout change).
Chaque égalité écrite dans les corrigés et dans les schémas est recalculée (t % = t/100) ; les distracteurs et les
réponses refusées sont expliqués par l'erreur qu'ils représentent ; ordres uniques, appariements uniques ; cases,
points et parts des figures recomptés ; données absentes du cours, des exercices et de la fiche ; figures d'énoncé
sans la réponse ; jamais « brevet ».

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
NUM = r"(?<![\d{},])\d+(?:\{,\}\d+)?(?![\d{])"
REL = r"(=|<|>|\\neq)"


def rat(f_):
    f_ = Fr(f_)
    return sp.Rational(f_.numerator, f_.denominator)


def sans_unites(e_):
    return re.sub(r"\\ \\text\{[^{}]*\}(\^2|\^\{2\})?", "", e_)


def val(e_):
    """Valeur exacte ; « t % » vaut t/100."""
    e_ = norm(sans_unites(e_)).rstrip(".")
    e_ = re.sub(r"(\d+(?:\{,\}\d+)?)\\%", r"(\1\\div 100)", e_)
    return valeur(e_)


def relation(e_):
    """Chaîne d'égalités ou d'inégalités d'une formule : True / False, ou None si la formule n'est pas un calcul."""
    if "ldots" in e_ or "?" in e_:
        return None
    morceaux = re.split(REL, sans_unites(e_).rstrip(". "))
    if len(morceaux) < 3:
        return None
    if not morceaux[0].strip():
        morceaux = morceaux[2:]
    try:
        vs = [val(m_) for m_ in morceaux[0::2]]
    except Exception:
        return None
    ops = morceaux[1::2]
    test = {"=": lambda a, b: a == b, "<": lambda a, b: a < b, ">": lambda a, b: a > b, BS + "neq": lambda a, b: a != b}
    return all(test[o_](a, b) for o_, a, b in zip(ops, vs, vs[1:]))


def formules(t_):
    return re.findall(r"\$([^$]+)\$", t_)


def pct(t_):
    r"""« $43\,\%$ » -> 43 (en fraction exacte)."""
    return val(t_) * 100


# ================================================================ égalités des corrigés et des schémas
V.titre("Égalités et inégalités écrites")
fausses, n_rel = [], 0
for q_ in V.QUESTIONS:
    corps = q_["explication"].split("::: attention")[0]
    for e_ in formules(corps) + [f_ for s_ in q_.get("etapes", []) for f_ in formules(s_)]:
        r_ = relation(e_)
        if r_ is not None:
            n_rel += 1
            if not r_:
                fausses.append((q_["id"], e_))
AFFIRMATIONS = {c_.strip("$") for q_ in V.QUESTIONS if q_["type"] == "multi" for c_ in q_["choix"]}
for nom_, code_ in FIG.items():
    for t_ in textes(code_):
        for e_ in formules(t_):
            r_ = None if e_ in AFFIRMATIONS else relation(e_)
            if r_ is not None:
                n_rel += 1
                if not r_:
                    fausses.append((nom_, e_))
V.ok(not fausses and n_rel > 120, f"les {n_rel} égalités et inégalités des corrigés et des schémas sont justes {fausses}")
V.ok(val(r"$12{,}5\,\%$") == Fr(1, 8) and val(r"$43\,\%$") == Fr(43, 100) and relation(r"0{,}4 = 4\,\%") is False,
     "contrôle du calculateur : 12,5 % = 1/8, 43 % = 0,43, et 0,4 = 4 % est bien détecté comme faux")

# ================================================================ quiz 1
IDS_AD = ['x4']

# ---------------------------------------------------------------- aucun choix nommé A, B, C ou D (lettres des boutons du site)
_LETTRE_AD = re.compile(r"(?<![\w'’\\°])[A-D](?![\w'’])")


def _lettres_ad(t_):
    return _LETTRE_AD.findall(re.sub(r"\\(?:text\w*|mathrm|mathbf|widehat|overrightarrow)\b", " ", t_.replace("$", " ")))


def _textes_ad(code):
    """Textes des nœuds TikZ « ... at (x,y) {texte}; » d'une figure."""
    return re.findall(r"\] at \([^()]*\) \{(.*)\};", code)


V.ok(not any(_lettres_ad(c_) for q_ in V.QUESTIONS if q_["type"] in ("qcm", "associer")
             for c_ in q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", [])),
     "qcm et associer : aucun choix ne contient une lettre A, B, C ou D seule (le site donne déjà ces lettres aux boutons)")
for _id in IDS_AD:
    V.ok(not any(_lettres_ad(t_) for t_ in [Q[_id]["enonce"], Q[_id]["explication"]] + _textes_ad(FIG.get(_id + "_enonce", "")) + _textes_ad(FIG.get(_id + "_corrige", ""))),
         f"{_id} : aucun point ni objet nommé A, B, C ou D, ni dans l'énoncé, ni dans le corrigé, ni dans les figures")

V.titre("Quiz 1 : pour cent et proportions")
G = FM.GRILLES
q = Q["a1"]
V.cle(q, [pct(c_) == FM.A1 for c_ in q["choix"]])
V.ok(sorted(pct(c_) for c_ in q["choix"]) == sorted([Fr(FM.A1), Fr(100 - FM.A1), Fr(FM.A1, 10), Fr(FM.A1, 100)]),
     "a1 : distracteurs = part blanche (57 %), 4,3 % et 0,43 % (confusions d'écriture)")
ga, gc = G["a1_enonce"][0], G["a1_corrige"][0]
V.ok(ga[:2] == (10, 10) and len(ga[2]) == FM.A1 and set(ga[2].values()) == {FM.FILL_N} and gc[:2] == (10, 10)
     and sorted(gc[2]) == sorted(ga[2]) and set(gc[2].values()) == {FM.FILL_V}
     and sorted(ga[2]) == sorted([(c_, l_) for c_ in range(4) for l_ in range(10)] + [(4, 0), (4, 1), (4, 2)]),
     "a1 : grille de 10 × 10, 43 cases (4 colonnes + 3), mêmes cases en vert dans le corrigé")

q = Q["a2"]
n2, k2 = FM.A2
V.vf(q, Fr(k2, n2) == Fr(52, 100))
V.ok(f"${n2}$ cases" in q["enonce"] and f"${k2}$ sont" in q["enonce"] and G["a2_enonce"][0][:2] == (5, 5)
     and len(G["a2_enonce"][0][2]) == k2 and sorted(G["a2_corrige"][0][2]) == sorted(G["a2_enonce"][0][2]),
     "a2 : 25 cases, 13 coloriées (énoncé = figure = corrigé)")

q = Q["a3"]
n3, f3 = FM.A3
V.saisies(q, rat(Fr(f3, n3) * 100))
V.ok([Fr(r_.replace(",", ".")) for r_ in q["refusees"]] == [f3, Fr(n3 - f3, n3) * 100, round(Fr(n3, f3) * 100), Fr(f3, n3) * 10],
     "a3 : refusées = l'effectif (26), les garçons (35), le tout sur la partie (≈ 154), 6,5 (virgule mal placée)")
V.ok(FM.POINTS6["a3_enonce"] == (n3, f3) and FM.POINTS6["a3_corrige"] == (n3, f3) and f"${n3}$ choristes" in q["enonce"]
     and f"${f3}$ sont" in q["enonce"], "a3 : 40 points dont 26 remplis (énoncé = figure)")

q = Q["a4"]
app = [[val(g_) == val(d_) for d_ in q["droite"]] for g_ in q["gauche"]]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, "a4 : chaque pourcentage a sa fraction, appariement unique")
V.ok(all(re.fullmatch(r"\$\\dfrac\{(\d+)\}\{(\d+)\}\$", d_) and math.gcd(*map(int, re.findall(r"\d+", d_))) == 1 for d_ in q["droite"])
     and [(Fr(p_), f_) for p_, f_ in FM.A4] == [(pct(g_), val(d_)) for g_, d_ in zip(q["gauche"], q["droite"])],
     "a4 : fractions irréductibles ; tableau du corrigé = énoncé")
V.ok(Fr(1, 4) not in {val(d_) for d_ in q["droite"]} and Fr(4, 100) in {val(g_) for g_ in q["gauche"]},
     "a4 : piège 4 % ≠ 1/4 présent (4 % = 1/25)")

q = Q["a5"]
tot5 = FM.A5_TOUT
eff = dict(zip(("f", "g", "m"), FM.A5.values()))
ver5 = [Fr(eff["f"], tot5) == Fr(68, 100), Fr(eff["g"], tot5) == Fr(8, 100), Fr(eff["f"], tot5) == Fr(25, 17),
        Fr(eff["m"], tot5) == Fr(24, 100), Fr(eff["f"] + eff["g"], tot5) == 1]
V.cle(q, ver5)
V.ok(eff == {"f": 17, "g": 8, "m": 6} and tot5 == 25 and all(f"${v_}$" in q["enonce"] for v_ in (25, 17, 8, 6))
     and FM.TABLEAUX["a5_enonce"][1:] == [[k_, f"${v_}$"] for k_, v_ in FM.A5.items()] + [["tout le club", "$25$"]],
     "a5 : effectifs de l'énoncé = tableau de la figure")

# ================================================================ quiz 2
V.titre("Quiz 2 : appliquer et comparer")
BA = FM.BANDES
q = Q["b1"]
t1, p1 = FM.B1
r1 = Fr(t1 * p1, 100)
V.cle(q, [val(c_) == r1 for c_ in q["choix"]])
V.ok(sorted(val(c_) for c_ in q["choix"]) == sorted([r1, t1 - r1, Fr(t1 - p1), r1 / 10]),
     "b1 : distracteurs = places vides (70 %), 260 − 30, 7,8 (division par 1 000)")
V.ok([(n_, sorted(c_)) for n_, c_, _L in BA["b1_enonce"]] == [(10, [0, 1, 2])] and [(n_, sorted(c_)) for n_, c_, _L in BA["b1_corrige"]] == [(10, [0, 1, 2])],
     "b1 : bande en 10 parts de 10 %, 3 parts = 30 %")

q = Q["b2"]
pr2, rm2 = FM.B2
V.vf(q, pr2 - Fr(pr2 * rm2, 100) == 9)
V.ok(pr2 - Fr(pr2 * rm2, 100) == 27 and Fr(pr2 * rm2, 100) == 9 and [(n_, sorted(c_.items())) for n_, c_, _L in BA["b2_corrige"]]
     == [(4, [(0, "otOrange!22"), (1, FM.FILL_V2), (2, FM.FILL_V2), (3, FM.FILL_V2)])],
     "b2 : remise 9 € (le piège), prix payé 27 € ; bande en quarts, la remise en orange")

q = Q["b3"]
m3, p3 = FM.B3
V.saisies(q, rat(Fr(m3 * p3, 100)))
V.ok([Fr(r_.replace(",", ".")) for r_ in q["refusees"]] == [Fr(m3 * p3, 1000), m3 - Fr(m3 * p3, 100), m3 - p3, Fr(m3, 10)],
     "b3 : refusées = 5,4 (virgule), 360 − 54, 360 − 15, 10 % seulement")
V.ok([(n_, len(c_)) for n_, c_, _L in BA["b3_enonce"]] == [(10, 0)] and [(n_, sorted(c_)) for n_, c_, _L in BA["b3_corrige"]] == [(20, [0, 1, 2])],
     "b3 : bande vierge dans l'énoncé ; 3 parts de 5 % en vert dans le corrigé")

q = Q["b4"]
eq4 = [re.search(r"Équipe ([A-D]) : \$(\d+)\$ victoires sur \$(\d+)\$ matchs", e_).groups() for e_ in q["etapes"]]
parts4 = [Fr(int(v_), int(m_)) for _e, v_, m_ in eq4]
V.ok(parts4 == sorted(parts4, reverse=True) and len(set(parts4)) == 4, "b4 : étapes de la plus grande part à la plus petite, parts toutes différentes")
V.ok({e_: (int(v_), int(m_)) for e_, v_, m_ in eq4} == FM.B4 and sorted(FM.B4, key=lambda k_: -FM.B4[k_][0]) != [e_ for e_, _v, _m in eq4],
     "b4 : données = tableau de la figure ; le rangement par nombre de victoires serait faux (piège)")
V.ok([l_[0] for l_ in FM.TABLEAUX["b4_corrige"][1:]] == [e_ for e_, _v, _m in eq4], "b4 : tableau du corrigé dans l'ordre de la réponse")

q = Q["b5"]
t5, dp5, p5 = FM.B5
veg = Fr(dp5 * p5, 100)
ver5 = [Fr(dp5, t5) == Fr(1, 2), veg == 132, veg == 264, Fr(veg, t5) == Fr(p5, 100), Fr(veg, t5) == Fr(30, 100)]
V.cle(q, ver5)
V.ok(Fr(t5 * p5, 100) == 264 and veg == 132 and f"${t5}$ élèves" in q["enonce"] and f"${dp5}$ demi" in q["enonce"],
     "b5 : 264 = 60 % des 440 élèves (mauvais tout) ; 132 = 60 % des 220 demi-pensionnaires")
V.ok([(n_, sorted(k_ for k_, c_ in c_.items() if c_ == FM.FILL_V), len(c_)) for n_, c_, _L in BA["b5_corrige"]] == [(10, [0, 1, 2], 5)],
     "b5 : bande de 440 en 10 parts de 44 : 5 parts de demi-pensionnaires, 3 parts de végétariens (132 = 30 %)")

# ================================================================ épreuve
V.titre("Épreuve : la journée du cross")
q = EQ["x1"]
V.cle(q, [pct(c_) == FM.X1 * 100 for c_ in q["choix"]])
V.ok(sorted(pct(c_) for c_ in q["choix"]) == sorted([FM.X1 * 100, Fr(FM.X1.numerator), 100 - FM.X1 * 100, Fr(2 * FM.X1.numerator)]),
     "x1 : distracteurs = le numérateur (19), le reste (5 %), 19 × 2")
V.ok([(n_, len(c_)) for n_, c_, _L in BA["x1_enonce"]] == [(20, 19)] == [(n_, len(c_)) for n_, c_, _L in BA["x1_corrige"]],
     "x1 : parcours en 20 parts, 19 parcourues")

q = EQ["x2"]
n2, k2 = FM.X2
V.vf(q, Fr(k2, n2) == Fr(92, 100))
V.ok([(n_, len(c_)) for n_, c_, _L in BA["x2_enonce"]] == [(25, 23)] and f"${k2}$ des ${n2}$" in q["enonce"], "x2 : 23 élèves sur 25 (énoncé = figure)")

q = EQ["x3"]
p3_, r3 = FM.X3
paye = p3_ - Fr(p3_ * r3, 100)
V.saisies(q, rat(paye))
V.ok([Fr(r_.replace(",", ".")) for r_ in q["refusees"]] == [Fr(p3_ * r3, 100), Fr(p3_ - r3), p3_ - Fr(p3_, 10), p3_ + Fr(p3_ * r3, 100)]
     and set(q["acceptees"]) >= {"27,2", "27,20"},
     "x3 : refusées = la remise (4,8), 32 − 15, seulement 10 % de remise (28,8), remise ajoutée (36,8) ; 27,20 accepté")

q = EQ["x4"]
V.ok(q["gauche"] == list(FM.X4), "x4 : classes de l'énoncé = lignes du tableau")
app = [[Fr(FM.X4[g_][1], FM.X4[g_][0]) * 100 == pct(d_) for d_ in q["droite"]] for g_ in q["gauche"]]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, "x4 : pourcentages recalculés (qualifiés ÷ coureurs), appariement unique")
V.ok(FM.TABLEAUX["x4_enonce"][1:] == [[k_, f"${c_}$", f"${q_}$"] for k_, (c_, q_) in FM.X4.items()]
     and max(FM.X4, key=lambda k_: FM.X4[k_][1]) != max(FM.X4, key=lambda k_: Fr(FM.X4[k_][1], FM.X4[k_][0])),
     "x4 : tableau = données ; la classe qui a le plus de qualifiés n'est pas celle qui a le plus grand pourcentage")

q = EQ["x5"]
T5, p5x, demi = FM.X5
s6 = Fr(T5 * p5x, 100)
fil = s6 * demi
V.ok((s6, fil, Fr(fil, T5)) == (128, 64, Fr(20, 100)), "x5 : 128 élèves de 6e, 64 filles, 64/320 = 20 %")
et = [norm(s_) for s_ in q["etapes"]]
V.ok("128" in et[0] and "128" in et[1] and "64" in et[1] and "64}{320}" in et[2] and "64}{320}" in et[3] and "20}{100}" in et[3]
     and "20" + BS + "%" in et[4], "x5 : chaque étape utilise le résultat de la précédente (ordre unique)")
V.ok([(n_, sorted(k_ for k_, c_ in c_.items() if c_ == FM.FILL_V), len(c_)) for n_, c_, _L in BA["x5_corrige"]] == [(10, [0, 1], 4)],
     "x5 : bande de 320 en 10 parts de 32 : 4 parts d'élèves de 6e, 2 parts de filles")

q = EQ["x6"]
(e1, q1), (e2, q2) = FM.X6.values()
v1, v2 = Fr(e1 * q1, 100), Fr(e2 * q2, 100)
V.vf(q, Fr(v1 + v2, e1 + e2) == Fr(q1 + q2, 200))
V.ok((v1, v2, Fr(v1 + v2, e1 + e2)) == (6, 12, Fr(45, 100)) and Fr(q1 + q2, 200) == Fr(1, 2), "x6 : 6 + 12 = 18 sur 40 = 45 % ; la moyenne des pourcentages donne 50 %")

q = EQ["x7"]
ver7 = [relation(c_.strip("$")) for c_ in q["choix"]]
V.cle(q, ver7)
V.ok([a_ for a_, _m in FM.X7_LIGNES] == q["choix"] and FM.X7_VERDICTS == ver7 and all(relation(m_.strip("$")) for _a, m_ in FM.X7_LIGNES)
     and [l_[2] == "juste" for l_ in FM.TABLEAUX["x7_corrige"][1:]] == ver7, "x7 : tableau du corrigé = choix, conversions justes, verdicts recalculés")
V.ok(FM.DROITES["x7_enonce"]["points"] == [], "x7 : droite graduée de repère sans aucun point placé")

q = EQ["x8"]
T8, p8a, p8b = FM.X8
c5 = Fr(T8 * p8a, 100)
r8 = Fr(c5 * p8b, 100)
V.saisies(q, rat(r8))
V.ok([Fr(r_) for r_ in q["refusees"]] == [Fr(T8 * p8b, 100), c5, Fr(T8 * (p8a + p8b), 100), Fr(p8b)],
     "x8 : refusées = 35 % des 320 (mauvais tout), les 80 élèves de 5e, 60 % de 320 (pourcentages additionnés), 35")
V.ok([(n_, sorted(c_)) for n_, c_, _L in BA["x8_corrige"]] == [(4, [0]), (20, list(range(7)))], "x8 : un quart de 320, puis 7 parts de 5 % sur 80")

# ================================================================ données
V.titre("Données")
DON = [r"chorale", r"$40$ choristes", r"cavaliers", r"équitation", r"$260$ places", r"smoothie", r"$360$ g", r"handball",
       r"$440$ élèves", r"$220$ demi-pensionnaires", r"végétarien", r"Zoé", r"Ilan", r"cross annuel", r"sweat", r"\dfrac{19}{20}",
       r"\dfrac{3}{25}", r"\dfrac{1}{20}", r"$43\,\%$", r"$13$ sont coloriées", r"sac à dos", r"$36$ €"]
DEJA = [r"Lina en a réussi", r"Hugo dit", r"Léa trouve", r"Pull à $60$ €", r"Veste à $80$ €", r"téléviseur", r"déchets",
        r"clubs de natation", r"classe de $30$ élèves, $40\,\%$ sont demi-pensionnaires", r"Clubs de $40$"]
DON = [d_.replace("$36$ €", r"$36\ \text{€}$").replace("$360$ g", r"$360\ \text{g}$") for d_ in DON]
controle_donnees(DON, DEJA, "Lina, Hugo, Léa, pull, veste, téléviseur, déchets, clubs de natation, demi-pensionnaires d'une classe de 30, clubs de 40 et 10")
SRC_NB = set(re.findall(NUM, tout)) - set(re.findall(r"\d{4}", tout))
NB_Q = {n_ for n_ in set(re.findall(NUM, enonces)) if "{,}" not in n_}
REPERES = {"50", "60", "70", "75", "80", "90", "100"}
INHERENTS = {str(k_) for k_ in range(46)} | REPERES
pris = sorted(NB_Q - INHERENTS & SRC_NB, key=int)
V.ok(not pris, f"les nombres au-delà de 45 des énoncés ({sorted(NB_Q - INHERENTS, key=int)}) sont absents des sources {pris} "
               f"(pourcentages repères {sorted(REPERES, key=int)} admis)")
V.ok(all(re.search(n_ + r"\\,\\%", enonces) for n_ in NB_Q & REPERES - {"100"}),
     "les repères au-delà de 45 n'apparaissent que comme pourcentages")

# ================================================================ figures
fin_figures()
ENONCES = [n_ for n_ in FIG if n_.endswith("_enonce")]
V.ok(all("otGreen" not in FIG[n_] and "otOrange" not in FIG[n_] for n_ in ENONCES),
     f"les {len(ENONCES)} figures d'énoncé sont sans vert ni orange (aucun élément de réponse)")
INTERDITS = {"a1_enonce": ["43", "57"], "a2_enonce": ["52", "4"], "a3_enonce": ["65", "35", r"\dfrac{13}{20}"],
             "a5_enonce": ["68", "32", "24"], "b1_enonce": ["78", "26"], "b2_enonce": ["27", "9"], "b3_enonce": ["54", "36", "18"],
             "b4_enonce": ["80", "70", "44"], "b5_enonce": ["132", "30", "50"], "x1_enonce": ["95", "5"], "x2_enonce": ["92", "4"],
             "x3_enonce": ["27{,}2", "4{,}8", "3{,}2"], "x4_enonce": ["%"], "x5_enonce": ["128", "64", "20"],
             "x6_enonce": ["18", "45", "$6$", "$12$"], "x7_enonce": ["40", "12{,}5", "juste", "faux"], "x8_enonce": ["80", "28"]}


def present(code, i_):
    tx = " ".join(textes(code))
    if re.fullmatch(r"[\d{},]+", i_):
        return i_ in re.findall(NUM, tx)
    if i_.startswith(BS):
        return norm(i_) in norm(tx)
    return i_ in tx


trouves = [(n_, i_) for n_, l_ in INTERDITS.items() for i_ in l_ if present(FIG[n_], i_)]
V.ok(not trouves and sorted(INTERDITS) == sorted(ENONCES), f"énoncés : aucun résultat demandé écrit dans les schémas {sorted(set(trouves))}")
V.ok(all("otGreen" in FIG[n_] for n_ in FIG if n_.endswith("_corrige")), "chaque corrigé est complété en vert foncé")
V.fin()
