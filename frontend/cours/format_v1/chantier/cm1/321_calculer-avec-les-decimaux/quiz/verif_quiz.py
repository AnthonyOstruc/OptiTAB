# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Calculer avec les décimaux » (CM1, notion 321).

Calculs mentaux recalculés, opérations posées recalculées
rang par rang (retenues, échanges), glissements de rangs contrôlés, produit recalculé, étapes enchaînées, monnaie
recalculée, données absentes des sources.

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
# ---------------------------------------------------------------- outils propres au quiz 321
scan_relations(40)
TB = FM.TABLEAUX
RG = FM.RANGS
PO = FM.POSEES
GL = FM.GLISSES
FO = FM.FORMES


def nombre_rangs(tetes, chiffres):
    poids = {"D": Fr(10), "U": Fr(1), "d": Fr(1, 10), "c": Fr(1, 100)}
    return sum(poids[t_] * int(c_) for t_, c_ in zip(tetes, chiffres) if c_.strip() != "")


def dec(t_):
    return val(formules(t_)[0])


def fr(t_):
    """« 7,3 » -> Fraction."""
    return Fr(t_.replace(",", "."))


def retenues_add(a_, b_, n_, nd_):
    """Retenues d'une addition posée, recalculées rang par rang (liste alignée sur les n_ colonnes)."""
    A_ = [int(c_) for c_ in str(int(a_ * 10 ** nd_)).zfill(n_)]
    B_ = [int(c_) for c_ in str(int(b_ * 10 ** nd_)).zfill(n_)]
    out, c_ = [None] * n_, 0
    for j_ in range(n_ - 1, 0, -1):
        c_ = (A_[j_] + B_[j_] + c_) // 10
        if c_:
            out[j_ - 1] = c_
    return out


# ================================================================ quiz 1
V.titre("Quiz 1 : calculer de tête et poser")
q = Q["o1"]
e1 = val(formules(q["enonce"])[0])
c1 = [dec(c_) for c_ in q["choix"]]
V.cle(q, [c_ == e1 for c_ in c1])
V.ok(c1[1:] == [Fr(714, 100) + Fr(5, 100), Fr(714, 100) + 5, Fr(714, 100) + 50]
     and [nombre_rangs(RG["o1_corrige"]["tetes"], l_) for l_ in RG["o1_corrige"]["lignes"]] == [Fr(714, 100), Fr(5, 10), e1],
     "o1 : pièges = 5 ajouté aux centièmes, aux unités, aux dizaines ; tableau de rangs 7,14 + 0,5 = 7,64")

q = Q["o2"]
V.vf(q, relation(formules(q["enonce"])[0]))
p_ = PO["o2_corrige"]
V.ok(p_["haut"] == Fr(34, 10) and p_["bas"] == Fr(46, 10) and p_["op"] == "+" and p_["res"] == 8
     and p_["dessus"] == retenues_add(p_["haut"], p_["bas"], 2, 1) == [1, None],
     "o2 : addition posée 3,4 + 4,6 = 8,0 ; retenue recalculée (10 dixièmes = 1 unité)")

q = Q["o3"]
gv = [val(g_.strip("$")) for g_ in q["gauche"]]
dv = [val(d_.strip("$")) for d_ in q["droite"]]
app = [[g_ == d_ for d_ in dv] for g_ in gv]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, f"o3 : résultats recalculés {gv}, appariement unique")
V.ok([l_[0] for l_ in TB["o3_corrige"][1:]] == q["gauche"] and [l_[2] for l_ in TB["o3_corrige"][1:]] == q["droite"]
     and all(l_[1] == ("dixièmes" if (val(re.split(r" [+-] ", l_[0].strip("$"))[1]) * 10).denominator == 1 else "centièmes")
             for l_ in TB["o3_corrige"][1:]),
     "o3 : tableau du corrigé = calculs, rang du nombre ajouté ou retiré (recalculé), résultats")

q = Q["o4"]
V.vf(q, relation(formules(q["enonce"])[0]))
p_ = PO["o4_corrige"]
V.ok(p_["haut"] == 7 and p_["bas"] == Fr(238, 100) and p_["op"] == "-" and p_["res"] == Fr(462, 100)
     and p_["dessus"] == [6, 9, 10] and 6 * 100 + 9 * 10 + 10 == 700 and all(h_ >= b_ for h_, b_ in zip([6, 9, 10], [2, 3, 8])),
     "o4 : soustraction posée 7,00 - 2,38 ; échanges recalculés (6 unités, 9 dixièmes, 10 centièmes = 7) ; résultat 4,62")

q = Q["o5"]
V.cle(q, [relation(c_.strip("$")) for c_ in q["choix"]])
T5 = TB["o5_corrige"]
V.ok([l_[0] for l_ in T5[1:]] == q["choix"]
     and all(val(l_[1].strip("$")) == val(l_[0].strip("$").split(" = ")[0]) for l_ in T5[1:])
     and [l_[2] == "oui" for l_ in T5[1:]] == [relation(c_.strip("$")) for c_ in q["choix"]],
     "o5 : tableau = calculs proposés, résultats exacts recalculés, verdicts conformes")

# ================================================================ quiz 2
V.titre("Quiz 2 : par 10, par un entier, problèmes")
q = Q["p1"]
V.vf(q, relation(formules(q["enonce"])[0]))
g_ = GL["p1_corrige"]
V.ok(g_["k"] == 1 and fr(g_["depart"]) * 10 == fr(g_["arrivee"]) == 73, "p1 : glisse-nombre : chaque chiffre avance d'un rang, 7,3 -> 73")

q = Q["p2"]
v2 = val(formules(q["enonce"])[0])
c2 = [dec(c_) for c_ in q["choix"]]
V.cle(q, [c_ == v2 for c_ in c2])
g_ = GL["p2_corrige"]
V.ok(g_["k"] == -1 and fr(g_["depart"]) / 10 == fr(g_["arrivee"]) == v2 and c2[1] == Fr(583) and c2[3] == Fr(583, 10),
     "p2 : glisse-nombre : chaque chiffre recule d'un rang ; pièges = chiffres collés (583), zéro ajouté")

q = Q["p3"]
et = q["etapes"]
V.ok(all(relation(f_) is not False for e_ in et for f_ in formules(e_)) and all(e_.endswith(".") or e_.endswith(".$") for e_ in et),
     "p3 : étapes justes, chacune finit par un point (dans la formule si elle termine la phrase)")
V.ok("$435$ centièmes" in et[0] and "435 " + BS + "times 6 = 2" + BS + ",610" in et[1] and "$2" + BS + ",610$ centièmes" in et[2]
     and "26{,}10.$" in et[2] and "26{,}10 = 26{,}1.$" in et[3] and "26{,}1$" in et[4] and Fr(435 * 6, 100) == Fr(261, 10),
     "p3 : chaque étape reprend le résultat de la précédente (ordre unique) ; produit recalculé : 26,1")
p_ = PO["p3_corrige"]
V.ok(p_["a"] == 435 and p_["b"] == 6 and p_["res"] == 2610 and p_["dessus"] == [None, 2, 3, None],
     "p3 : multiplication posée 435 x 6 = 2 610, retenues recalculées (30 -> 3 ; 21 -> 2)")

q = Q["p4"]
f4 = [val(f_) for f_ in formules(q["enonce"])]
V.vf(q, f4[1] - f4[0] == f4[2])
fo = FO["p4_corrige"]
pas = [val(v_) for v_ in fo["vals"]]
V.ok(pas[0] == f4[0] and pas[-1] == f4[1] and [val(o_.strip("$").replace("+" + BS + ",", "")) for o_ in fo["ops"]] == [b_ - a_ for a_, b_ in zip(pas, pas[1:])]
     and sum(b_ - a_ for a_, b_ in zip(pas, pas[1:])) == Fr(415, 100),
     "p4 : chaîne 5,85 -> 6 -> 10, sauts recalculés (0,15 et 4), monnaie 4,15")

q = Q["p5"]
n5, pu, st, billet = [val(f_) for f_ in formules(q["enonce"])]
rendu = billet - (n5 * pu + st)
V.saisies(q, sp.Rational(rendu.numerator, rendu.denominator), tol=1e-9)
V.ok([fr(r_) for r_ in q["refusees"]] == [n5 * pu + st, billet - n5 * pu, billet - (pu + st)],
     "p5 : refusées = total payé (8,05), stylo oublié (15,05), un seul carnet (15,25)")
T = TB["p5_corrige"]
V.ok(all(relation(l_[1].strip("$")) for l_ in T[1:]) and [val(l_[1].strip("$").split(" = ")[1]) for l_ in T[1:]] == [n5 * pu, n5 * pu + st, rendu],
     "p5 : tableau des trois étapes recalculé (4,95 ; 8,05 ; 11,95)")

interdits_enonces({})

# ================================================================ données
V.titre("Données")
DON = [r"$7{,}14 + 0{,}5$", r"$3{,}4 + 4{,}6 = 8$", r"$8{,}54 - 0{,}3$", r"$7 - 2{,}38 = 5{,}38$", r"$4{,}3 + 1{,}85 = 6{,}15$",
       r"$9{,}2 - 4{,}75 = 5{,}55$", r"$6{,}08 + 0{,}4 = 6{,}12$", r"$10 - 2{,}3 = 7{,}7$", r"$7{,}3 \times 10 = 7{,}30$",
       r"$58{,}3 \div 10$", r"$4{,}35 \times 6$", r"$5{,}85$", r"$1{,}65$", r"Nina"]
DEJA = [r"6{,}23", r"5{,}34", r"14{,}25", r"4{,}26", r"63{,}4", r"6{,}24", r"3{,}7" + BS + "times10=37", r"8{,}65", r"10{,}00-3{,}48"]
controle_donnees(DON, DEJA, "6,23, 5,34, 14,25, 4,26, 63,4, 6,24, 3,7 x 10 = 37, 8,65, 10,00 - 3,48")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
