# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Distinguer « de plus » et « fois plus » » (CE2, notion 350).

chaque calcul refait, bandes relues (nombre de bandes égales, supplément, écart) ;
pièges recalculés : « fois plus » pris pour un ajout, « de plus » pris pour une multiplication, « fois moins » pris pour un retrait, écart pris pour un nombre de groupes, arrêt à l'étape intermédiaire.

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
# ---------------------------------------------------------------- outils propres au quiz 350
scan_relations(30)
TB = FM.TABLEAUX
FO = FM.FORMES


def lignes(nom):
    """Bandes d'une figure : {nom de la ligne : [valeurs des morceaux]}."""
    return {n_: v_ for n_, v_ in FO[nom]["lignes"]}


# ================================================================ quiz 1
V.titre("Quiz 1 : ajouter ou multiplier")
q = Q["p1"]
a1, e1 = nombres(q["enonce"])[:2]
C1 = [entier(c_) for c_ in q["choix"]]
V.cle(q, [c_ == a1 + e1 for c_ in C1])
V.ok(sorted(C1) == sorted([a1 + e1, a1 * e1, a1 - e1, e1]) and "de plus" in q["enonce"]
     and lignes("p1_corrige") == {"Ana": [a1], "Jade": [a1, e1]},
     f"p1 : {a1} + {e1} = {a1 + e1} ; pièges : {a1 * e1} (multiplié), {a1 - e1} (retiré), {e1} (l'écart seul) ; cubes recomptés")

q = Q["p2"]
r2, k2, d2 = nombres(q["enonce"])[:3]
V.vf(q, d2 == k2 * r2)
V.ok("fois plus" in q["enonce"] and lignes("p2_corrige") == {"gomme": [r2], "cartable": [r2] * k2},
     f"p2 : {k2} × {r2} = {k2 * r2} € ; {k2} bandes égales à la référence")

q = Q["p3"]
R3 = nombres(q["enonce"])[0]


def rep3(g_):
    n_ = nombres(g_)[0]
    return R3 + n_ if "de plus" in g_ else n_ * R3


V3 = [rep3(g_) for g_ in q["gauche"]]
app = [[v_ == entier(d_) for d_ in q["droite"]] for v_ in V3]
lig = TB["p3_corrige"][1:]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and len(set(V3)) == 4
     and all(relation(c_.strip("$")) for l_ in lig for c_ in l_[1:])
     and sorted(val(c_.strip("$").split("=")[0]) for l_ in lig for c_ in l_[1:]) == sorted(V3),
     f"p3 : {V3} ; même nombre ajouté (de plus) ou multiplié (fois autant) ; tableau recalculé ; appariement unique")

q = Q["p4"]
r4, k4, d4 = nombres(q["enonce"])[:3]
V.vf(q, d4 == k4 * r4)
V.ok(d4 == r4 + k4 and lignes("p4_corrige") == {"petit": [r4], "grand": [r4] * k4},
     f"p4 : {k4} × {r4} = {k4 * r4} L ; Paul ajoute ({r4} + {k4} = {d4})")

q = Q["p5"]
r5, k5 = nombres(q["enonce"])[:2]


def juste5(c_):
    f_ = formules(c_)
    if "autant que" in c_:
        return entier(f_[0]) == k5
    if "pomme pèse" in c_:
        return False
    return relation(f_[0]) and val(f_[0].split("=")[0]) == k5 * r5 if r"\times" in f_[0] else \
        (relation(f_[0]) and entier(f_[0].split("=")[1]) == r5 if r"\div" in f_[0] else entier(f_[0].split("=")[1]) == k5 * r5)


V.cle(q, [juste5(c_) for c_ in q["choix"]])
V.ok(any(val(formules(c_)[0].split("=")[0]) == r5 + k5 for c_ in q["choix"] if "+" in c_)
     and lignes("p5_corrige") == {"pomme": [r5], "melon": [r5] * k5},
     f"p5 : {k5} × {r5} = {k5 * r5} g ; contrôle {k5 * r5} ÷ {k5} = {r5} ; pièges : {r5} + {k5}, comparaison inversée")

# ================================================================ quiz 2
V.titre("Quiz 2 : la petite quantité et le contrôle")
q = Q["r1"]
g6, k6, d6 = nombres(q["enonce"])[:3]
V.vf(q, g6 == k6 * d6)
V.ok(g6 % k6 == 0 and lignes("r1_corrige") == {"boîte": [g6 // k6] * k6, "trousse": [g6 // k6]},
     f"r1 : {g6} ÷ {k6} = {g6 // k6} ; {k6} bandes égales")

q = Q["r2"]
g7, k7 = nombres(q["enonce"])[:2]
C7 = [entier(c_) for c_ in q["choix"]]
V.cle(q, [c_ * k7 == g7 for c_ in C7])
V.ok(sorted(C7) == sorted([g7 // k7, g7 - k7, g7 * k7, g7 + k7]) and "fois moins" in q["enonce"]
     and lignes("r2_corrige") == {"Léo": [g7 // k7] * k7, "Zoé": [g7 // k7]},
     f"r2 : {g7} ÷ {k7} = {g7 // k7} ; pièges : {g7 - k7} (retrait), {g7 * k7} (multiplié), {g7 + k7} (ajout)")

q = Q["r3"]
g8, e8 = nombres(q["enonce"])[:2]
E8 = q["etapes"]
f82, f83 = formules(E8[2])[0], formules(E8[3])[0]
V.ok(nombres(E8[0]) == [e8] and nombres(E8[1]) == [e8] and relation(f82) and val(f82.split("=")[0]) == g8 - e8
     and relation(f83) and val(f83.split("=")[0]) == g8 and lignes("r3_corrige") == {"Max": [g8], "Léa": [g8 - e8, e8]},
     f"r3 : {g8} - {e8} = {g8 - e8} ; contrôle {g8 - e8} + {e8} = {g8} ; écart en pointillés")

q = Q["r4"]
a9, b9, e9 = nombres(q["enonce"])[:3]
V.vf(q, b9 - a9 == e9 and b9 == e9 * a9)
V.ok(b9 - a9 == e9 and b9 % a9 == 0 and b9 // a9 != e9 and lignes("r4_corrige") == {"Hugo": [a9, e9], "Mia": [a9] * (b9 // a9)},
     f"r4 : {b9} - {a9} = {e9} de plus (juste), mais {b9 // a9} fois autant, pas {e9}")

q = Q["r5"]
s10, k10, e10 = nombres(q["enonce"])[:3]
lea = s10 // k10
V.saisies(q, sp.Integer(lea + e10))
V.ok(s10 % k10 == 0 and [int(r_) for r_ in q["refusees"]] == [s10 - k10 + e10, lea]
     and lignes("r5_corrige") == {"Sam": [lea] * k10, "Léa": [lea], "Tom": [lea, e10]},
     f"r5 : {s10} ÷ {k10} = {lea}, puis {lea} + {e10} = {lea + e10} ; refusées : « fois moins » retiré ({s10 - k10 + e10}), Léa seule ({lea})")

V.ok(all(abs(FO[n_]["u"] * max(sum(v_) for _, v_ in FO[n_]["lignes"])) < 5.2 for n_ in FO), "bandes à l'échelle, toutes plus courtes que 5,2 cm")
V.ok(sum(q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf") == 2
     and sum(not q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf") == 2, "vrai-faux : 2 vrais et 2 faux")

# ================================================================ données
V.titre("Données")
DON = [r"Ana a $5$ perles", r"$2$ €. Un cartable", r"Léo a $9$ jetons", r"$6$ litres", r"$120$ g", r"$42$ crayons",
       r"Léo a $30$ images", r"Max a $41$ cartes", r"Hugo a $9$ cartes", r"Sam a $36$ billes"]
DEJA = ["6 + 3 = 9", "3 × 6 = 18", "4 × 9 = 36", "3 × 200 = 600", "60 ÷ 5 = 12", "24 ÷ 4 = 6", "28 − 7 = 21", "20 − 4 = 16",
        "24 − 8 = 16", "5 × 4 = 20"]
controle_donnees(DON, DEJA, "6 + 3, 3 × 6, 4 × 9, 3 × 200, 60 ÷ 5, 24 ÷ 4, 28 − 7, 20 − 4, 24 − 8, 5 × 4")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
