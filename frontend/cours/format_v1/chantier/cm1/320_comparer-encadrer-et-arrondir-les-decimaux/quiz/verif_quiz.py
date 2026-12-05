# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Comparer, encadrer et arrondir les décimaux » (CM1, notion 320).

Comparaisons recalculées ; encadrements et parties entières recalculés ; rangements contrôlés ; nombres intercalés
comptés ; arrondis recalculés ; étapes enchaînées ; données absentes des sources.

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
# ---------------------------------------------------------------- outils propres au quiz 320
scan_relations(40)
TB = FM.TABLEAUX
GR = FM.GRILLES
RG = FM.RANGS
GD = FM.GRADUEES


def nombre_rangs(tetes, chiffres):
    poids = {"D": Fr(10), "U": Fr(1), "d": Fr(1, 10), "c": Fr(1, 100)}
    return sum(poids[t_] * int(c_) for t_, c_ in zip(tetes, chiffres) if c_.strip() != "")


def place(t_):
    """« entre $a$ et $b$ » -> ('entre', a, b) ; « égal à $c$ » -> ('egal', c, c)."""
    n_ = nombres(t_)
    return ("entre", n_[0], n_[1]) if t_.startswith("entre") else ("egal", n_[0], n_[0])


def convient(v_, p_):
    if p_[0] == "egal":
        return v_ == p_[1]
    return p_[1] < v_ < p_[2] and p_[2] == p_[1] + 1


def arrondi(v_):
    return math.floor(v_ + Fr(1, 2))


# ================================================================ quiz 1
V.titre("Quiz 1 : comparer, ranger, encadrer")
q = Q["m1"]
c1 = [val(c_.strip("$")) for c_ in q["choix"]]
V.cle(q, [c_ == max(c1) for c_ in c1])
V.ok([float(c_) for c_ in c1] == FM.M1 and [nombre_rangs(RG["m1_corrige"]["tetes"], l_) for l_ in RG["m1_corrige"]["lignes"]] == c1,
     "m1 : tableau de rangs des quatre nombres (7,40 ; 7,38 ; 7,09 ; 6,95)")
V.ok(c1[1] * 100 % 100 > c1[0] * 10 % 10 and c1[3] * 100 % 100 == 95, "m1 : pièges = 38 > 4 et 95 centièmes, comparés comme des entiers")

q = Q["m2"]
V.vf(q, relation(formules(q["enonce"])[0]))
V.ok([nombre_rangs(RG["m2_corrige"]["tetes"], l_) for l_ in RG["m2_corrige"]["lignes"]] == [Fr(1320, 100), Fr(1318, 100)],
     "m2 : rangs D U | d c de 13,20 et 13,18")

q = Q["m3"]
gv = [val(g_.strip("$")) for g_ in q["gauche"]]
pl = [place(d_) for d_ in q["droite"]]
app = [[convient(g_, p_) for p_ in pl] for g_ in gv]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, f"m3 : places recalculées {gv}, appariement unique")
V.ok(all(relation(l_[2].strip("$").replace(BS + "leq", "=")) and val(l_[0].strip("$")) == val(l_[1].strip("$")) for l_ in TB["m3_corrige"][1:])
     and "leq" in TB["m3_corrige"][4][2], "m3 : tableau du corrigé (écriture à virgule, encadrements, ≤ pour l'entier) conforme")

q = Q["m4"]
V.vf(q, relation(formules(q["enonce"])[0]))
a4, b4 = FM.M4
V.ok([len(g_[2]) for g_ in GR["m4_corrige"]] == [100, a4 - 100, 100, 10 * b4 - 100], "m4 : grilles : 1 unité + 25 cases contre 1 unité + 30 cases")

q = Q["m5"]
V.cle(q, [relation(c_.strip("$")) for c_ in q["choix"]])
T5 = TB["m5_corrige"]
V.ok([l_[0] for l_ in T5[1:]] == q["choix"] and [l_[1] == "oui" for l_ in T5[1:]] == [relation(c_.strip("$")) for c_ in q["choix"]]
     and all(relation(r_.strip("$")) for r_ in FM.M5_RAISONS)
     and [sorted(val(m_) for m_ in r_.strip("$").split(" < ")) for r_ in FM.M5_RAISONS]
     == [sorted(val(m_) for m_ in c_.strip("$").split(" < ")[:2]) for c_ in q["choix"] if not relation(c_.strip("$"))],
     "m5 : tableau = rangements proposés, verdicts conformes ; note : raison de chaque erreur juste")

# ================================================================ quiz 2
V.titre("Quiz 2 : intercaler, arrondir")
q = Q["n1"]
f1 = [val(f_) for f_ in formules(q["enonce"])]
entre = [Fr(k_, 100) for k_ in range(0, 2000) if f1[0] < Fr(k_, 100) < f1[1]]
V.vf(q, bool(entre))
V.ok(f1 == [Fr(591, 100), Fr(592, 100)] and GD["n1_corrige"]["bas"][1] == r"$5{,}91$" and GD["n1_corrige"]["bas"][2] == r"$5{,}92$",
     "n1 : 591 et 592 centièmes se suivent ; graduation en centièmes de 5,90 à 5,95")

q = Q["n2"]
v2 = val(formules(q["enonce"])[0])
c2 = [val(c_.strip("$")) for c_ in q["choix"]]
V.cle(q, [c_ == arrondi(v2) for c_ in c2])
V.ok(c2[1:] == [math.floor(v2), Fr(146, 10), Fr(147, 10)] and FM.LIBRES["n2_corrige"] == [(6.1, r"$14{,}61$")],
     "n2 : pièges = partie entière, arrondi au dixième (14,6), dixième suivant (14,7) ; point placé à 14,61")

q = Q["n3"]
et = q["etapes"]
V.ok(all(relation(f_) is not False for e_ in et for f_ in formules(e_)) and all(e_.endswith(".$") for e_ in et),
     "n3 : étapes justes, chacune finit par un point dans la formule")
V.ok("est $19.$" in et[0] and "$19 < 19{,}73 < 20.$" in et[1] and "milieu de $19$ et $20$" in et[2] and "19{,}73 > 19{,}5" in et[2]
     and "plus près de $20$" in et[3] and "est $20.$" in et[4] and arrondi(Fr(1973, 100)) == 20,
     "n3 : chaque étape reprend la précédente (ordre unique) ; arrondi recalculé : 20")

q = Q["n4"]
V.vf(q, math.floor(Fr(265, 10)) == 26 and arrondi(Fr(265, 10)) == 27 and nombres(q["enonce"])[:2] == [26, 27])
V.ok(FM.LIBRES["n4_corrige"] == [(5, r"$26{,}5$")], "n4 : 26,5 placé au milieu de 26 et 27")

q = Q["n5"]
bornes = [val(f_) for f_ in formules(q["enonce"])][-2:]
liste = [Fr(k_, 100) for k_ in range(0, 2000) if bornes[0] < Fr(k_, 100) < bornes[1] and k_ % 10 != 0]
V.saisies(q, sp.Integer(len(liste)))
V.ok(len(liste) == 9 and [int(x_) for x_ in q["refusees"]] == [10, 11, 8] and GD["n5_corrige"]["n"] == 10,
     "n5 : de 6,71 à 6,79 : 9 nombres ; refusées = intervalles (10), traits (11), un oubli (8)")

interdits_enonces({})

# ================================================================ données
V.titre("Données")
DON = [r"$7{,}38$", r"$6{,}95$", r"$13{,}2 > 13{,}18$", r"$14{,}06$", r"$\dfrac{93}{10}$", r"$\dfrac{1500}{100}$",
       r"$\dfrac{125}{100} > \dfrac{13}{10}$", r"$8{,}09 < 8{,}9 < 8{,}91$", r"$10{,}5 < 10{,}45 < 11$", r"$5{,}91$",
       r"$14{,}61$", r"$19{,}73$", r"$26{,}5$", r"$6{,}7$ et $6{,}8$"]
DEJA = [r"12{,}34", r"4{,}56", r"\dfrac{83}{10}", r"\dfrac{803}{100}", r"17{,}48", r"8{,}31", r"7{,}83", r"\dfrac{607}{100}",
        r"Maya", r"Lina"]
controle_donnees(DON, DEJA, "12,34, 4,56, 83/10, 803/100, 17,48, 8,31, 7,83, 607/100, Maya, Lina")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
