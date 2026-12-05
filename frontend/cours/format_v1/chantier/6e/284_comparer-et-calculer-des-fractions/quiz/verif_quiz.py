# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Comparer et calculer des fractions » (6e, notion 284).

Tous les calculs sont refaits en fractions exactes : égalités à compléter, simplifications, comparaisons et
encadrements, sommes et différences, produits par un entier, fraction d'une quantité, problèmes (tout, parties, reste,
tiers de ce qui reste, tout retrouvé à partir d'une partie). Chaque égalité ou inégalité écrite dans les corrigés et
dans les schémas est recalculée ; les distracteurs sont expliqués par l'erreur qu'ils représentent ; ordres uniques,
appariements uniques ; parts des bandes, tablettes, pizzas, palissade et cake recomptées sur les figures ; données
absentes du cours, des exercices et de la fiche ; figures d'énoncé sans la réponse ; jamais « brevet ».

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
    return valeur("$" + sans_unites(e_) + "$")


def relation(e_):
    """Chaîne d'égalités ou d'inégalités d'une formule : True / False, ou None si la formule n'est pas un calcul."""
    if "ldots" in e_ or "?" in e_:
        return None
    morceaux = re.split(REL, sans_unites(e_))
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


def irreductible(t_):
    m_ = re.fullmatch(r"\$\\dfrac\{(\d+)\}\{(\d+)\}\$", t_)
    return m_ is not None and math.gcd(int(m_.group(1)), int(m_.group(2))) == 1


# ================================================================ égalités des corrigés et des schémas
V.titre("Égalités et inégalités écrites")
fausses, n_rel = [], 0
for q_ in V.QUESTIONS:
    corps = q_["explication"].split("::: attention")[0]
    for e_ in formules(corps):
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
V.ok(not fausses and n_rel > 150, f"les {n_rel} égalités et inégalités des corrigés et des schémas sont justes {fausses}")

# ================================================================ quiz 1
V.titre("Quiz 1 : fractions égales et comparaisons")
q = Q["a1"]
f1, d1 = FM.A1
n1 = f1 * d1
V.ok(norm(r"\dfrac{7}{8} = \dfrac{\ldots}{24}") in norm(q["enonce"]) and (f1, d1) == (Fr(7, 8), 24), "a1 : énoncé = données de la figure (7/8 = …/24)")
V.cle(q, [val(c_) == n1 for c_ in q["choix"]])
V.ok(sorted(val(c_) for c_ in q["choix"]) == sorted([n1, f1.numerator + d1 - f1.denominator, f1.numerator, d1 // f1.denominator]),
     "a1 : distracteurs = ajouter 16 (23), garder le numérateur (7), 24 ÷ 8 (3)")
BA = FM.BANDES
V.ok([(n_, len(c_), L_) for n_, c_, L_ in BA["a1_enonce"]] == [(8, 7, 4.8), (24, 0, 4.8)]
     and [(n_, sorted(c_), L_) for n_, c_, L_ in BA["a1_corrige"]] == [(8, list(range(7)), 4.8), (24, list(range(21)), 4.8)],
     "a1 : bandes de même longueur ; 7 huitièmes coloriés ; 21 vingt-quatrièmes en vert dans le corrigé")

q = Q["a2"]
nbc = {qui: c_ * l_ for qui, (c_, l_) in FM.A2.items()}
V.ok(nbc == {"Lina": 12, "Noé": 20} and "$12$ carrés" in q["enonce"] and "$20$ carrés" in q["enonce"] and f"${FM.A2_MANGES}$ carrés" in q["enonce"],
     "a2 : tablettes de 12 et 20 carrés, 5 carrés mangés (énoncé = figure)")
V.vf(q, Fr(FM.A2_MANGES, nbc["Noé"]) > Fr(FM.A2_MANGES, nbc["Lina"]))
G = FM.GRILLES
V.ok(len({(W_, H_) for *_r, W_, H_ in G["a2_enonce"]}) == 1 and all(not c_ for _a, _b, c_, *_r in G["a2_enonce"])
     and [len(c_) for _a, _b, c_, *_r in G["a2_corrige"]] == [5, 5],
     "a2 : deux tablettes de même taille ; rien de mangé dans l'énoncé ; 5 carrés en vert dans chaque tablette du corrigé")

q = Q["a3"]
ent, parts, n7 = FM.A3
V.saisies(q, rat(ent + Fr(parts, n7)))
V.ok(q["reponses"][0] == "27/7" and [Fr(r_) for r_ in q["refusees"]] == [Fr(ent + parts, n7), Fr(ent * parts, n7), Fr(ent * n7, n7), Fr(ent + parts + n7, n7)],
     "a3 : réponse de dénominateur 7 ; refusées = 3 + 6, 3 × 6, oubli des 6/7, 3 + 6 + 7 (en septièmes)")
V.ok(FM.DISQUES["a3_enonce"] == [(7, 7)] * 3 + [(7, 6)] and FM.DISQUES["a3_corrige"] == FM.DISQUES["a3_enonce"],
     "a3 : 3 pizzas entières et 6 parts sur 7 dessinées (énoncé et corrigé)")

q = Q["a4"]
vals = [val(e_) for e_ in q["etapes"]]
V.ok(vals == sorted(vals) and len(set(vals)) == len(vals), "a4 : étapes dans l'ordre croissant, valeurs toutes différentes (un seul rangement juste)")
V.ok(sorted(val(e_) for e_ in formules(q["enonce"])) == sorted(vals) == sorted(FM.A4), "a4 : mêmes fractions dans l'énoncé, les étapes et la figure")
dr = FM.DROITES
V.ok(dr["a4_enonce"]["points"] == [] and dr["a4_enonce"]["den"] == 18
     and [Fr(k_, 18) for k_, _t in dr["a4_corrige"]["points"]] == sorted(FM.A4)
     and all(val(t_) == Fr(k_, 18) for k_, t_ in dr["a4_corrige"]["points"]),
     "a4 : demi-droite en dix-huitièmes vide dans l'énoncé ; points du corrigé aux bonnes abscisses, étiquettes justes")

q = Q["a5"]
verites = [relation(c_.strip("$")) for c_ in q["choix"]]
V.cle(q, verites)
V.ok([a_ for a_, _m in FM.A5_LIGNES] == q["choix"] and FM.A5_VERDICTS == verites
     and all(relation(m_.strip("$")) for _a, m_ in FM.A5_LIGNES), "a5 : tableau du corrigé = choix, verdicts recalculés, repères justes")
V.ok(sum(verites) == 3 and {val(f_) > 1 for f_ in ("$\\dfrac{12}{11}$", "$\\dfrac{23}{9}$", "$\\dfrac{17}{6}$")} == {True},
     "a5 : trois méthodes mobilisées (comparer à 1 ou à 1/2, même numérateur, encadrer entre deux entiers)")

# ================================================================ quiz 2
V.titre("Quiz 2 : calculer avec des fractions")
q = Q["b1"]
nb1, sa, di = FM.B1
s1 = Fr(sa, nb1) + Fr(di, nb1)
V.cle(q, [val(c_) == s1 for c_ in q["choix"]])
V.ok(sorted(val(c_) for c_ in q["choix"]) == sorted([s1, Fr(sa + di, 2 * nb1), Fr(sa * di, nb1), Fr(di - sa, nb1)]),
     "b1 : distracteurs = dénominateurs additionnés (9/22), numérateurs multipliés (20/11), différence (1/11)")
V.ok(G["b1_enonce"] == [(11, 1, {}, 4.84, 1.3)] and sorted(G["b1_corrige"][0][2]) == [(i_, 0) for i_ in range(sa + di)],
     "b1 : palissade de 11 planches vierge dans l'énoncé ; 9 planches peintes dans le corrigé")

q = Q["b2"]
prix, a2_, b2_ = FM.B2
V.vf(q, Fr(a2_, b2_) * prix == 12)
V.ok([(n_, sorted(c_)) for n_, c_, _L in BA["b2_enonce"]] == [(7, [0, 1, 2])], "b2 : bande de 7 parts, 3 coloriées (3/7)")

q = Q["b3"]
nv, q3 = FM.B3
V.saisies(q, rat(nv * q3))
V.ok([Fr(r_) for r_ in q["refusees"]] == [Fr(nv * q3.numerator, nv * q3.denominator), Fr(nv + q3.numerator, q3.denominator), Fr(nv * q3.numerator), q3],
     "b3 : refusées = dénominateur multiplié aussi (un seul verre), 12 + 3, 36 L, un verre")
V.ok([(n_, len(c_)) for n_, c_, _L in BA["b3_corrige"]] == [(20, 20), (20, nv * q3.numerator - 20)], "b3 : 36 vingtièmes = 20 + 16 sur les bandes")

q = Q["b4"]
V.ok([val(g_) for g_ in q["gauche"]] == [a_ + b_ if o_ == "+" else a_ - b_ for a_, o_, b_ in FM.B4], "b4 : calculs de l'énoncé = ceux du tableau corrigé")
app = [[val(g_) == val(d_) for d_ in q["droite"]] for g_ in q["gauche"]]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, "b4 : chaque calcul a son résultat, appariement unique")
V.ok(all(irreductible(d_) for d_ in q["droite"]), "b4 : résultats écrits sous forme irréductible")
V.ok(all(max(a_.denominator, b_.denominator) % min(a_.denominator, b_.denominator) == 0 for a_, _o, b_ in FM.B4),
     "b4 : un dénominateur est toujours multiple de l'autre (programme de 6e)")

q = Q["b5"]
aire = FM.B5["long"] * FM.B5["larg"]
t5, s5 = FM.B5["tomates"], FM.B5["salades"]
f5 = 1 - t5 - s5
ver5 = [t5 + s5 == Fr(3, 5), f5 * aire == 16, s5 > t5, t5 + s5 == Fr(8, 24), t5 * aire == 14]
V.cle(q, ver5)
V.ok(norm(r"\dfrac{7}{20}") in norm(q["enonce"]) and norm(r"\dfrac{1}{4}") in norm(q["enonce"]) and "$8$ m" in q["enonce"].replace("\\ \\text{m}$", "$ m")
     and Fr(8, 24) == Fr(7 + 1, 20 + 4), "b5 : énoncé = données de la figure ; 8/24 = numérateurs et dénominateurs additionnés")
V.ok(G["b5_corrige"][0][0] == 20 and sorted(G["b5_corrige"][0][2].values()).count(FM.FILL_V) == 7
     and sorted(G["b5_corrige"][0][2].values()).count(FM.FILL_V2) == 5, "b5 : potager en 20 bandes de 2 m² : 7 tomates, 5 salades, 8 fraises")

# ================================================================ épreuve
V.titre("Épreuve : la kermesse du collège")
q = EQ["x1"]
np_, vend, nc, nl = FM.X1
V.cle(q, [val(c_) == Fr(vend, np_) for c_ in q["choix"]])
V.ok(irreductible(q["choix"][q["bonne"]]) and sorted(val(c_) for c_ in q["choix"]) == sorted([Fr(vend, np_), Fr(np_ - vend, np_), Fr(np_, vend), Fr(vend - 2, np_ - 2)]),
     "x1 : réponse irréductible ; distracteurs = part restante, fraction renversée, « enlever 2 en haut et en bas »")
V.ok(nc * nl == np_ and len(G["x1_enonce"][0][2]) == vend and len(G["x1_corrige"][0][2]) == vend and vend % nl == 0,
     "x1 : cake de 18 parts, 15 vendues (énoncé), regroupées en colonnes de 3 (corrigé)")

q = EQ["x2"]
V.vf(q, FM.X2["pêche"] > FM.X2["maquillage"])
V.ok([n_ for n_, c_, _L in BA["x2_enonce"]] == [10, 20] and all(not c_ for _n, c_, _L in BA["x2_enonce"])
     and [len(c_) for _n, c_, _L in BA["x2_corrige"]] == [7, 13], "x2 : bandes en dixièmes et vingtièmes, vierges dans l'énoncé, 7 et 13 parts dans le corrigé")

q = EQ["x3"]
tot3, f3 = FM.X3
V.saisies(q, rat(tot3 * f3))
V.ok([Fr(r_) for r_ in q["refusees"]] == [Fr(tot3, f3.denominator), Fr(tot3 * f3.numerator), Fr(tot3 - f3.numerator), Fr(f3.denominator - f3.numerator)],
     "x3 : refusées = un quinzième seulement, 45 × 4, 45 − 4, 15 − 4")

q = EQ["x4"]
restes = {j_: 1 - m_ - a_ for j_, (m_, a_) in FM.X4.items()}
V.ok(q["gauche"] == list(FM.X4), "x4 : jeux de l'énoncé = lignes du tableau")
app = [[restes[g_] == val(d_) for d_ in q["droite"]] for g_ in q["gauche"]]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, "x4 : restes recalculés (1 − matin − après-midi), appariement unique")
V.ok(all(irreductible(d_) for d_ in q["droite"]) and all(max(m_.denominator, a_.denominator) % min(m_.denominator, a_.denominator) == 0 for m_, a_ in FM.X4.values()),
     "x4 : restes irréductibles ; un dénominateur multiple de l'autre pour chaque jeu")
utilises = {val(c_) for c_ in q["droite"]} & {m_ + a_ for m_, a_ in FM.X4.values()}
V.ok(not utilises, "x4 : aucune fraction utilisée ne figure parmi les réponses (piège « utilisé / reste »)")

q = EQ["x5"]
T5 = FM.X5["total"]
jx, lv = T5 * FM.X5["jeux"], T5 * FM.X5["livres"]
pe = T5 - jx - lv
V.ok((jx, lv, pe) == (16, 20, 12) and all(relation(e_) for s_ in q["etapes"] for e_ in formules(s_) if relation(e_) is not None),
     "x5 : 16 jeux, 20 livres, 12 peluches ; calculs des étapes justes")
et = [norm(s_) for s_ in q["etapes"]]
V.ok("48" in et[0] and "9}{12}" in et[1] and "9}{12}" in et[2] and "3}{12}" in et[2] and "times3" in et[3] and "12peluches" in et[3]
     and "+12=48" in et[4], "x5 : chaque étape utilise le résultat de la précédente (ordre unique)")

q = EQ["x6"]
tot6, g1, g2 = FM.X6
v1 = tot6 * g1
r1 = tot6 - v1
v2 = r1 * g2
r2 = r1 - v2
V.vf(q, r2 == 9)
V.ok((v1, r1, v2, r2) == (15, 21, 7, 14) and tot6 * (1 - g1 - g2) == 9, "x6 : 15 vendues, 21 restent, 7 vendues, 14 restent ; le piège 5/12 + 1/3 donne 9")

q = EQ["x7"]
a7, b7 = FM.X7_BORNES
V.cle(q, [a7 < val(c_) < b7 for c_ in q["choix"]])
V.ok([val(c_) for c_ in q["choix"]] == FM.X7 and FM.TABLEAUX["x7_corrige"][1:] and
     [l_[2] == "oui" for l_ in FM.TABLEAUX["x7_corrige"][1:]] == [a7 < f_ < b7 for f_ in FM.X7], "x7 : tableau du corrigé = choix, verdicts recalculés")

q = EQ["x8"]
reste8 = 1 - FM.X8["gâteaux"] - FM.X8["tombola"]
tot8 = FM.X8["jeux"] / reste8
V.saisies(q, rat(tot8))
V.ok(tot8 == 420 and [Fr(r_.replace(",", ".")) for r_ in q["refusees"]] == [FM.X8["jeux"] * reste8, 84 * 3, 84 * 15, 84 * 2],
     "x8 : le tout = 84 ÷ 3 × 15 = 420 ; refusées = 3/15 de 84, 84 × 3, 84 × 15, 84 × 2")

# ================================================================ données
V.titre("Données")
DON = [r"\dfrac{7}{8}", r"Lina", r"Noé", r"$20$ carrés", r"\dfrac{6}{7}", r"\dfrac{11}{18}", r"\dfrac{19}{18}", r"\dfrac{7}{18}",
       r"\dfrac{7}{9}", r"\dfrac{12}{11}", r"\dfrac{6}{13}", r"\dfrac{23}{9}", r"\dfrac{11}{20}", r"\dfrac{17}{6}", r"\dfrac{4}{11}",
       r"palissade", r"Lou", r"Nina", r"\dfrac{3}{20}", r"\dfrac{5}{18}", r"\dfrac{11}{10}", r"\dfrac{3}{11}", r"\dfrac{9}{14}",
       r"\dfrac{7}{20}", r"potager", r"Maëlys", r"Hugo", r"kermesse", r"\dfrac{13}{20}", r"\dfrac{4}{15}", r"\dfrac{5}{16}",
       r"$48$ lots", r"$36$ parts", r"\dfrac{13}{9}", r"\dfrac{19}{12}", r"\dfrac{7}{15}", r"tablettes de chocolat", r"pizzas"]
DEJA = [r"\dfrac{24}{36}", r"\dfrac{12}{18}", r"\dfrac{15}{25}", r"\dfrac{14}{21}", r"\dfrac{10}{15}", r"\dfrac{7}{12}", r"\dfrac{17}{5}",
        r"\dfrac{11}{4}", r"\dfrac{3}{8}", r"\dfrac{5}{9}", r"\dfrac{10}{35}", r"Tom écrit", r"Léo écrit", r"Inès dit", r"randonnée",
        r"réservoir", r"serre", r"bouteilles"]
controle_donnees(DON, DEJA, "24/36, 12/18, 15/25, 14/21, 10/15, 7/12, 17/5, 11/4, 3/8, 5/9, 10/35, Tom, Léo, Inès, randonnée, réservoirs, serres, bouteilles")
txt_q = " ".join(str(v_) for q_ in V.QUESTIONS for k_, v_ in q_.items() if k_ not in ("figure", "figure_corrige", "id")) + EXO["contexte"]
SRC_NB = set(re.findall(NUM, tout)) - set(re.findall(r"\d{4}", tout))
NB_Q = {n_ for n_ in set(re.findall(NUM, txt_q)) - set(re.findall(r"\d{4}", txt_q)) if "{,}" not in n_}
INHERENTS = {str(k_) for k_ in range(46)}
pris = sorted(NB_Q - INHERENTS & SRC_NB)
V.ok(not pris, f"les nombres au-delà de 45 des questions ({sorted(NB_Q - INHERENTS)}) sont absents des sources {pris}")
CALC_SRC = [(Fr(2, 7), Fr(3, 7)), (Fr(1, 2), Fr(1, 4)), (Fr(5, 6), Fr(1, 3)), (Fr(3, 4), Fr(3, 8)), (Fr(2, 3), Fr(1, 6)), (Fr(1, 2), Fr(1, 3))]
NOS_CALC = [(a_, b_) for a_, _o, b_ in FM.B4] + list(FM.X4.values()) + [(Fr(4, 11), Fr(5, 11)), (Fr(7, 20), Fr(1, 4)), (Fr(1, 3), Fr(5, 12)),
                                                                     (Fr(7, 15), Fr(1, 3))]
V.ok(not set(NOS_CALC) & set(CALC_SRC) and not {(b_, a_) for a_, b_ in NOS_CALC} & set(CALC_SRC),
     "sommes et différences différentes de celles du cours et des exercices (2/7 + 3/7, 1/2 + 1/4, 5/6 − 1/3, 3/4 + 3/8, 2/3 + 1/6, 1/2 + 1/3)")

# ================================================================ figures
fin_figures()
ENONCES = [n_ for n_ in FIG if n_.endswith("_enonce")]
V.ok(all("otGreen" not in FIG[n_] and "otOrange" not in FIG[n_] for n_ in ENONCES),
     f"les {len(ENONCES)} figures d'énoncé sont sans vert ni orange (aucun élément de réponse)")
INTERDITS = {"a1_enonce": ["21"], "a3_enonce": ["27", r"\dfrac{27}{7}"], "b1_enonce": ["9", r"\dfrac{9}{11}"], "b2_enonce": ["12", "4"],
             "b3_enonce": ["36", r"\dfrac{9}{5}", "1{,}8"], "x1_enonce": [r"\dfrac{5}{6}", "5"], "x2_enonce": ["14", r"\dfrac{14}{20}"],
             "x3_enonce": ["12", "3"], "x4_enonce": [r"\dfrac{1}{6}", r"\dfrac{1}{10}", r"\dfrac{5}{16}", r"\dfrac{2}{9}"],
             "x5_enonce": ["16", "20", "12"], "x6_enonce": ["21", "14", "15", "7"], "x8_enonce": ["420", "28"],
             "a5_enonce": ["juste", "faux"], "b5_enonce": ["14", "10", "16"], "a2_enonce": [r"\dfrac{5}{12}", r"\dfrac{5}{20}"]}


def present(code, i_):
    tx = " ".join(textes(code))
    if re.fullmatch(r"[\d{},]+", i_):
        return i_ in re.findall(NUM, tx)
    if i_.startswith(BS):
        return norm(i_) in norm(tx)
    return i_ in tx


trouves = [(n_, i_) for n_, l_ in INTERDITS.items() for i_ in l_ if present(FIG[n_], i_)]
V.ok(not trouves, f"énoncés : aucun résultat demandé écrit dans les schémas {sorted(set(trouves))}")
V.ok(all("otGreen" in FIG[n_] for n_ in FIG if n_.endswith("_corrige")), "chaque corrigé est complété en vert foncé")
V.fin()
