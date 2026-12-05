# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Additionner et soustraire des fractions » (CE2, notion 355).

chaque somme et chaque différence recalculée en fractions exactes ; chaque bande relue part par part (coloriées, retirées, recoupées) ; 
 tablette relue carré par carré ; pièges recalculés : dénominateurs additionnés, parts différentes non recoupées, seconde coupe oubliée, part mangée prise pour le reste.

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
BS = chr(92)


def norm(s_):
    s_ = s_.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace(BS + "tfrac", BS + "frac").replace("$", "").replace("’", "'")
    for p_ in (BS + ",", BS + ";", BS + " ", BS + "displaystyle", BS + "left", BS + "right"):
        s_ = s_.replace(p_, "")
    return re.sub(r"\s+", "", s_)


def textes(code):
    return [s_.replace("\\strut ", "") for s_ in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


def valeur(s_):
    r"""Expression LaTeX simple (décimaux à virgule, \frac{a}{b}, +, -, \times, \div, parenthèses) en fraction exacte."""
    e_ = norm(s_).replace(BS + "times", "*").replace(BS + "div", "/").replace(BS + "cdot", "*")
    e_ = re.sub(BS + BS + r"frac\{([^{}]+)\}\{([^{}]+)\}", r"(Fr(\1)/Fr(\2))", e_)
    e_ = re.sub(r"(\d+)\{,\}(\d+)", r"Fr('\1.\2')", e_)
    e_ = re.sub(r"(?<![\w'.])(\d+)(?![\w'.])", r"Fr(\1)", e_)
    return eval(e_, {"Fr": Fr})


def appariements(applicable):
    m = len(applicable)
    return sum(all(applicable[i][p[i]] for i in range(m)) for p in itertools.permutations(range(m)))


def colle(t_):
    r"""Grands nombres recollés : « 24\,306\,081 » -> « 24306081 » (pour relever les nombres entiers)."""
    return re.sub(r"(?<=\d)\\,(?=\d{3})", "", t_)


NUM = r"(?<![\d{},])\d+(?:\{,\}\d+)?(?![\d{])"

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
QZ = V.QUIZ["quiz"]
V.ok(len(QZ) == 2 and QZ[0]["parties"] + QZ[1]["parties"] == PP and QZ[0]["parties"] and QZ[1]["parties"]
     and not any(bl.get("exercice") for bl in QZ), f"2 quiz de cours ({len(QZ[0]['parties'])} + {len(QZ[1]['parties'])} parties, "
                                                     "dans l'ordre du cours), sans épreuve de synthèse (CM2 → CE1)")
V.ok(all(4 <= bl["duree"] <= 8 for bl in QZ), "durées : 4 à 8 min par quiz")
for bl in QZ:
    types = [q_["type"] for q_ in bl["questions"]]
    V.ok(len(types) == 5 and types.count("vf") >= 1 and len(set(types)) >= 4, f"« {bl['titre']} » : 5 questions de 4 types au moins, dont un vrai-faux")
    niv = [q_["niveau"][0] for q_ in bl["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {bl['titre']} » : Découverte → Entraînement → Approfondissement")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
vfs = [q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf"]
V.ok(vfs.count(True) >= 2 and vfs.count(False) >= 2, f"vrai-faux : {vfs.count(True)} vrais et {vfs.count(False)} faux (2 et 2 au moins)")
tout_quiz = " ".join(str(v_) for q_ in V.QUESTIONS for v_ in q_.values()) + " ".join(bl["titre"] + bl["intro"] for bl in QZ)
V.ok("brevet" not in tout_quiz.lower(), "jamais « brevet » avant la 3e")
enonces = " ".join(q_["enonce"] + " " + " ".join(q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", []) + q_.get("etapes", []))
                   for q_ in V.QUESTIONS)


def controle_donnees(donnees, deja, libelle):
    absentes = [d for d in donnees if norm(d) not in norm(enonces)]
    V.ok(not absentes, f"les {len(donnees)} données contrôlées figurent bien dans les énoncés {absentes}")
    reprises = [d for d in donnees if norm(d) in norm(tout)]
    V.ok(not reprises, f"aucune des {len(donnees)} données des énoncés n'est reprise des sources {reprises}")
    manq = [d for d in deja if norm(d) not in norm(tout)]
    V.ok(not manq and not [d for d in deja if norm(d) in norm(enonces)],
         f"exemples relevés dans les sources ({libelle}) : aucun n'est repris {manq}")


def controle_nombres(inherents=(), libelle=""):
    """Les entiers des énoncés au-delà de 45 (grands nombres recollés) sont absents du cours, des exercices et de la fiche."""
    src = set(re.findall(NUM, colle(tout)))
    nq = {n_ for n_ in set(re.findall(NUM, colle(enonces))) if "{" not in n_ and int(n_) > 45}
    inh = {n_ for n_ in nq if re.fullmatch(r"[1-9]0*", n_)} | set(inherents)
    pris = sorted(nq - inh & src, key=int)
    V.ok(not pris, f"les {len(nq)} entiers au-delà de 45 des énoncés sont absents des sources {pris}"
                   + (f" ({libelle})" if libelle else " (nombres ronds à un seul chiffre non nul admis)"))


def fin_figures():
    V.titre("Figures")
    larg = [nom for nom, code in FIG.items() for s_ in textes(code) if "\\lt" in s_ or "\\gt" in s_]
    V.ok(not larg, f"aucune commande \\lt ou \\gt dans les figures {larg}")
    attendues = sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + [q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")])
    V.ok(sorted(FIG) == attendues, f"{len(FIG)} figures : un corrigé par question (+ figures d'énoncé)")
    ENONCES = [n_ for n_ in FIG if n_.endswith("_enonce")]
    V.ok(all("otGreen" not in FIG[n_] and "otOrange" not in FIG[n_] for n_ in ENONCES),
         f"les {len(ENONCES)} figures d'énoncé sont sans vert ni orange (aucun élément de réponse)")
    V.ok(all("otGreen" in FIG[n_] for n_ in FIG if n_.endswith("_corrige")), "chaque corrigé est complété en vert foncé")


# ================================================================ outils de calcul des vérifications (école)
FM = V.FIGM
REL = r"(=|<|>|\\neq)"


def val(e_):
    return valeur("$" + re.sub(r"\\ \\text\{[^{}]*\}", "", e_).rstrip(". ") + "$")


def relation(e_):
    """Chaîne d'égalités ou d'inégalités d'une formule : True / False, ou None si la formule n'est pas un calcul."""
    if "ldots" in e_ or "?" in e_:
        return None
    morceaux = re.split(REL, e_.rstrip(". "))
    if len(morceaux) < 3:
        return None
    try:
        vs = [val(m_) for m_ in morceaux[0::2]]
    except Exception:
        return None
    test = {"=": lambda a, b: a == b, "<": lambda a, b: a < b, ">": lambda a, b: a > b, BS + "neq": lambda a, b: a != b}
    return all(test[o_](a, b) for o_, a, b in zip(morceaux[1::2], vs, vs[1:]))


def formules(t_):
    return re.findall(r"\$([^$]+)\$", t_)


def guillemets(t_):
    return re.findall(r"« ([^»]+) »", t_)


def entier(t_):
    r"""« $58\,213\,964$ » ou « 58 213 » -> 58213964."""
    return int(re.sub(r"[^\d]", "", norm(t_)))


def nombres(t_):
    """Entiers d'un texte, grands nombres recollés, dans l'ordre."""
    return [int(n_) for n_ in re.findall(r"(?<![\d{},])\d+(?![\d{])", colle(t_))]


def diviseurs(n_):
    return [d_ for d_ in range(1, n_ + 1) if n_ % d_ == 0]


def scan_relations(minimum=20):
    """Chaque égalité ou inégalité des corrigés (hors erreur fréquente), des étapes et des schémas est recalculée."""
    V.titre("Égalités et inégalités écrites")
    fausses, n_rel = [], 0
    affirmations = {c_.strip("$") for q_ in V.QUESTIONS if q_["type"] == "multi" for c_ in q_["choix"]}
    for q_ in V.QUESTIONS:
        for e_ in formules(q_["explication"].split("::: attention")[0]) + [f_ for s_ in q_.get("etapes", []) for f_ in formules(s_)]:
            r_ = relation(e_)
            if r_ is not None:
                n_rel += 1
                if not r_:
                    fausses.append((q_["id"], e_))
    for nom_, code_ in FIG.items():
        for t_ in textes(code_):
            for e_ in formules(t_):
                r_ = None if e_ in affirmations else relation(e_)
                if r_ is not None:
                    n_rel += 1
                    if not r_:
                        fausses.append((nom_, e_))
    V.ok(not fausses and n_rel >= minimum, f"les {n_rel} égalités et inégalités des corrigés et des schémas sont justes {fausses}")


def interdits_enonces(interdits):
    """Aucun résultat demandé écrit dans les figures d'énoncé (nombres comparés en entier, mots en sous-chaîne)."""
    def present(code, i_):
        tx = " ".join(textes(code))
        if re.fullmatch(r"\d+", i_):
            return int(i_) in nombres(tx)
        return i_ in tx
    trouves = [(n_, i_) for n_, l_ in interdits.items() for i_ in l_ if present(FIG[n_], i_)]
    V.ok(not trouves and sorted(interdits) == sorted(n_ for n_ in FIG if n_.endswith("_enonce")),
         f"énoncés : aucun résultat demandé écrit dans les schémas {sorted(set(trouves))}")
# ---------------------------------------------------------------- outils propres au quiz 355
scan_relations(20)
BD = FM.BANDES
GR = FM.GROUPES
RT = FM.RETIRES
GL = FM.GRILLES


def fr2(t_):
    r"""Fractions \dfrac{a}{b} d'un texte, dans l'ordre : [(a, b), …]."""
    return [(int(a_), int(b_)) for a_, b_ in re.findall(r"\\dfrac\{(\d+)\}\{(\d+)\}", t_)]


def calc(t_):
    r"""Valeur exacte d'une suite « \dfrac{a}{b} ± \dfrac{c}{d} ± … » (premier membre seulement)."""
    t_ = t_.split("=")[0]
    v_ = Fr(0)
    for sg, a_, b_ in re.findall(r"([+-]?)\s*\\dfrac\{(\d+)\}\{(\d+)\}", t_):
        v_ += (-1 if sg == "-" else 1) * Fr(int(a_), int(b_))
    return v_


def val1(c_):
    """Valeur de la première fraction d'un choix."""
    a_, b_ = fr2(c_)[0]
    return Fr(a_, b_)


def lues(nom):
    """Pour chaque bande d'une figure : (parts, coloriées non retirées, retirées, regroupement)."""
    return [(n_, sum(1 for f_ in c_.values() if f_ != FM.FILL_R), len(r_), g_)
            for (n_, c_, _l), r_, g_ in zip(BD[nom], RT[nom], GR[nom])]


V.ok(all(len({l_ for _n, _c, l_ in b_}) == 1 for b_ in BD.values()),
     "dans chaque schéma, toutes les bandes ont la même longueur : elles représentent la même unité")

# ================================================================ quiz 1
V.titre("Quiz 1 : réunir et retirer des parts de même taille")
q = Q["a1"]
(a, b), (c, d) = fr2(q["enonce"])
V.cle(q, [val1(c_) == Fr(a, b) + Fr(c, d) for c_ in q["choix"]])
V.ok(b == d and sorted(fr2(" ".join(q["choix"]))) == sorted([(a + c, b), (a + c, b + d), (a * c, b), (a - c, b)])
     and lues("a1_corrige") == [(b, a, 0, 0), (b, c, 0, 0), (b, a + c, 0, 0)],
     f"a1 : {a}/{b} + {c}/{d} = {a + c}/{b} ; pièges : dénominateurs additionnés, produit, différence ; bandes relues")

q = Q["a2"]
(a, b), (c, d), (e, f) = fr2(q["enonce"])
V.vf(q, Fr(a, b) + Fr(c, d) == Fr(e, f))
V.ok(b == d and (e, f) == (a + c, b + d) and Fr(e, f) < Fr(c, d)
     and lues("a2_corrige") == [(b, a, 0, 0), (b, c, 0, 0), (b, a + c, 0, 0), (f, e, 0, 0)],
     f"a2 : {a}/{b} + {c}/{d} = {a + c}/{b}, pas {e}/{f} (dénominateurs additionnés, plus petit que {c}/{d} seul)")

q = Q["a3"]
app = [[calc(g_) == val1(d_) for d_ in q["droite"]] for g_ in q["gauche"]]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1
     and {b_ for t_ in q["gauche"] + q["droite"] for _a, b_ in fr2(t_)} == {9}
     and sum("-" in g_ for g_ in q["gauche"]) == 2,
     f"a3 : {[str(calc(g_)) for g_ in q['gauche']]} ; tout en neuvièmes, 2 réunions et 2 retraits ; appariement unique")
T3 = FM.TABLEAUX["a3_corrige"][1:]
V.ok([calc(l_[0]) for l_ in T3] == [calc(g_) for g_ in q["gauche"]] and [fr2(l_[0])[-1] for l_ in T3] == [fr2(d_)[0] for d_ in q["droite"]],
     "a3 : le tableau du corrigé reprend chaque calcul avec son résultat")

q = Q["a4"]
(p1, d1), (p2, d2), (p3, d3), (p4, d4), (p5, d5), (p6, d6) = fr2(q["enonce"])
V.vf(q, Fr(p1, d1) - Fr(p2, d2) == Fr(p3, d3) and Fr(p4, d4) + Fr(p5, d5) == Fr(p6, d6)
     and (p4, p5, p6) == (p3, p2, p1))
V.ok(lues("a4_corrige") == [(d1, p3, p2, 0)] and RT["a4_corrige"][0] == tuple(range(p3, p1)),
     f"a4 : {p1}/{d1} - {p2}/{d2} = {p3}/{d3} ; on remet la partie retirée : {p3} + {p2} = {p1}")

q = Q["a5"]
(a0, b0), (a1_, b1_), (a2_, b2_) = fr2(q["enonce"])
L0, C1, C2 = Fr(a0, b0), Fr(a1_, b1_), Fr(a2_, b2_)


def juste5(c_):
    v_ = val1(c_)
    if c_.startswith("Après la première coupe"):
        return v_ == L0 - C1
    if c_.startswith("À la fin"):
        return v_ == L0 - C1 - C2
    if c_.startswith("Les deux morceaux"):
        return v_ == C1 + C2
    raise ValueError(c_)


V.cle(q, [juste5(c_) for c_ in q["choix"]])
V.ok(lues("a5_corrige") == [(8, a0, 0, 0), (8, a0 - a1_, a1_, 0), (8, a0 - a1_ - a2_, a1_ + a2_, 0)]
     and (L0 - C1 - C2) + (C1 + C2) == L0 and Fr(5, 16) in [val1(c_) for c_ in q["choix"]] and (a1_ + a2_, b1_ + b2_) == (5, 16),
     f"a5 : {L0} - {C1} = {L0 - C1}, puis - {C2} = {L0 - C1 - C2} ; coupés : {C1 + C2} ; pièges : seconde coupe oubliée, 5/16")

# ================================================================ quiz 2
V.titre("Quiz 2 : recouper et compléter l'unité")
q = Q["b1"]
(a, b), (c, d) = fr2(q["enonce"])
V.vf(q, Fr(a, b) + Fr(c, d) == 1)
V.ok(b == d and [(n_, sorted(c_.values()).count(FM.FILL_N), sorted(c_.values()).count(FM.FILL_V)) for n_, c_, _l in BD["b1_corrige"]] == [(b, a, b - a)],
     f"b1 : {a}/{b} colorié, il manque {b - a}/{b} : la bande relue part par part")

q = Q["b2"]
(a, b), (c, d) = fr2(q["enonce"])
k2 = d // b
V.cle(q, [val1(c_) == Fr(a, b) + Fr(c, d) for c_ in q["choix"]])
V.ok(d % b == 0 and sorted(fr2(" ".join(q["choix"]))) == sorted([(a * k2 + c, d), (a + c, b + d), (a + c, d), (a * k2 + c, 2 * d)])
     and lues("b2_corrige") == [(b, a, 0, 0), (d, a * k2, 0, k2), (d, c, 0, 0), (d, a * k2 + c, 0, 0)],
     f"b2 : {a}/{b} = {a * k2}/{d} (chaque tiers en {k2}) ; somme {a * k2 + c}/{d} ; pièges : tout additionné, sans recouper, dénominateurs additionnés")

q = Q["b3"]
E3 = q["etapes"]
(a, b), (c, d) = fr2(q["enonce"])
k3 = d // b
V.ok(d % b == 0 and "cinquièmes" in E3[0] and "dixièmes" in E3[0] and nombres(E3[1])[0] == k3
     and fr2(E3[1]) == [(a, b), (a * k3, d)] and fr2(E3[2]) == [(a * k3, d), (c, d), (a * k3 - c, d)]
     and fr2(E3[3]) == [(a * k3 - c, d), (c, d), (a * k3, d)] and Fr(a, b) - Fr(c, d) == Fr(a * k3 - c, d),
     f"b3 : {a}/{b} = {a * k3}/{d}, puis {a * k3}/{d} - {c}/{d} = {a * k3 - c}/{d}, vérifié en remettant {c}/{d}")
V.ok(lues("b3_corrige") == [(b, a, 0, 0), (d, a * k3, 0, k3), (d, a * k3 - c, c, 0)] and RT["b3_corrige"][2] == tuple(range(a * k3 - c, a * k3)),
     "b3 : bandes relues : départ, recoupage en traits épais, dixièmes retirés hachurés")

q = Q["b4"]
(a, b), (c, d), (e, f) = fr2(q["enonce"])
k4 = d // b
V.vf(q, Fr(a, b) + Fr(c, d) == Fr(e, f))
V.ok(d % b == 0 and (e, f) == (a + c, b + d) and Fr(e, f) < Fr(a, b)
     and lues("b4_corrige") == [(b, a, 0, 0), (d, a * k4, 0, k4), (d, a * k4 + c, 0, 0), (f, e, 0, 0)],
     f"b4 : {a}/{b} + {c}/{d} = {a * k4 + c}/{d}, pas {e}/{f} (numérateurs et dénominateurs additionnés)")

q = Q["b5"]
nc = nombres(q["enonce"])[0]
(e1, m1), (e2, m2) = fr2(q["enonce"])
mange = Fr(e1, m1) + Fr(e2, m2)
reste = (1 - mange) * nc
V.saisies(q, sp.Integer(int(reste)))
ce_ = GL["b5_corrige"][0][2]
V.ok(reste.denominator == 1 and nc % m1 == 0 and nc % m2 == 0 and [int(r_) for r_ in q["refusees"]] == [int(mange * nc), nc - 2]
     and list(ce_.values()).count(FM.FILL_R) == int(mange * nc) and list(ce_.values()).count(FM.FILL_V) == int(reste)
     and GL["b5_corrige"][0][:2] == GL["b5_enonce"][0][:2] and GL["b5_enonce"][0][0] * GL["b5_enonce"][0][1] == nc,
     f"b5 : {e1}/{m1} + {e2}/{m2} = {int(mange * nc)}/{nc} mangés ; reste {int(reste)}/{nc} ; refusées : part mangée, 1 carré par fraction")

# ================================================================ couverture et vrai-faux
V.titre("Couverture")
VF = [q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf"]
V.ok(VF.count(True) >= 2 and VF.count(False) >= 2, f"vrai-faux : {VF.count(True)} vrais et {VF.count(False)} faux")

# ================================================================ données
V.titre("Données")
DON = [r"$\dfrac{3}{7}+\dfrac{2}{7}$", r"$\dfrac{2}{9}+\dfrac{4}{9}=\dfrac{6}{18}$", r"$\dfrac{4}{9}+\dfrac{3}{9}$",
       r"$\dfrac{8}{9}-\dfrac{3}{9}$", r"$\dfrac{1}{9}+\dfrac{2}{9}+\dfrac{5}{9}$", r"$\dfrac{6}{9}-\dfrac{4}{9}$",
       r"$\dfrac{9}{12}-\dfrac{4}{12}=\dfrac{5}{12}$", r"coupe $\dfrac{3}{8}u$, puis encore $\dfrac{2}{8}u$",
       r"coloriée aux $\dfrac{7}{9}$", r"$\dfrac{1}{3}+\dfrac{5}{9}$", r"$\dfrac{4}{5}-\dfrac{3}{10}$",
       r"$\dfrac{3}{4}+\dfrac{1}{12}=\dfrac{4}{16}$", r"Emma mange $\dfrac{1}{2}$ de la tablette, puis Jade en mange $\dfrac{1}{5}$"]
DEJA = [r"\dfrac{5}{8}+\dfrac{2}{8}=\dfrac{7}{8}", r"\dfrac{1}{3}+\dfrac{1}{6}", r"\dfrac{5}{6}-\dfrac{1}{3}",
        r"\dfrac{1}{4}=\dfrac{3}{12}", r"\dfrac{1}{2}=\dfrac{4}{8}", r"\dfrac{9}{10}-\dfrac{4}{10}=\dfrac{5}{10}",
        r"\dfrac{3}{12}+\dfrac{5}{12}=\dfrac{8}{12}", r"\dfrac{2}{8}+\dfrac{5}{8}=\dfrac{7}{8}", r"\dfrac{8}{8}-\dfrac{3}{8}=\dfrac{5}{8}",
        r"\dfrac{1}{5}+\dfrac{3}{10}", r"\dfrac{1}{4}=\dfrac{2}{8}"]
controle_donnees(DON, DEJA, "11 calculs des sources : 5/8 + 2/8, 1/3 + 1/6, 5/6 - 1/3, 1/4 = 3/12, 1/2 = 4/8…")
controle_nombres()
interdits_enonces({"b5_enonce": ["dfrac", "3", "7", "Emma", "Jade"]})

# ================================================================ figures
fin_figures()
V.fin()
