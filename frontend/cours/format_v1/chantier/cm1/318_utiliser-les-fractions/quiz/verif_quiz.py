# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Utiliser les fractions » (CM1, notion 318).

Abscisses relues sur les graduations ; fractions égales recalculées ; comparaisons et sommes recalculées ;
ordre unique ; fractions de quantités recalculées ; données absentes des sources.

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
# ---------------------------------------------------------------- outils propres au quiz 318
scan_relations(40)
BD = FM.BANDES
TB = FM.TABLEAUX
PO = FM.PORTIONS


def colorees(b_):
    """(parts, parts colorées) d'une bande enregistrée."""
    return b_[0], len(b_[1])


# ================================================================ quiz 1
V.titre("Quiz 1 : repérer, fractions égales, comparer")
q = Q["i1"]
d1, a1, b1, k1 = FM.I1
c1 = [val(c_.strip("$")) for c_ in q["choix"]]
abs_b = Fr(a1) + Fr(k1, d1)
V.cle(q, [c_ == abs_b for c_ in c1])
V.ok(c1[1:] == [Fr(k1, d1), Fr(a1) + Fr(k1 % d1, d1), Fr(k1 % d1, d1)],
     "i1 : pièges = premier trait pris pour 0 (8/5), 3 pas comptés depuis 2 (13/5), entier oublié (3/5)")
V.ok(PO["i1_enonce"] == {"den": d1, "a": a1, "b": b1, "points": [(k1, "$B$")]} and PO["i1_corrige"] == PO["i1_enonce"]
     and abs_b == Fr(18, 5), "i1 : portion de 2 à 4 en cinquièmes, sans zéro, B au 8e pas après 2 (énoncé = corrigé)")

q = Q["i2"]
d2, a2, b2, k2 = FM.I2
V.vf(q, relation(formules(q["enonce"])[0]))
V.ok(PO["i2_corrige"]["points"] == [(k2, r"$\dfrac{17}{6}$")] and Fr(a2) + Fr(k2, d2) == Fr(17, 6) == Fr(b2) - Fr(1, d2),
     "i2 : 17/6 placé 5 pas après 2, un pas avant 3")

q = Q["i3"]
gv = [val(formules(g_)[0]) for g_ in q["gauche"]]
dv = [val(formules(d_)[0]) for d_ in q["droite"]]
app = [[g_ == d_ for d_ in dv] for g_ in gv]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, "i3 : fractions égales recalculées, appariement unique")
V.ok([(nd_[0][0] * nd_[1], nd_[0][1] * nd_[1]) for nd_ in FM.I3] == [tuple(int(x_) for x_ in re.findall(r"\d+", d_)) for d_ in q["droite"]]
     and [val(l_[0].strip("$")) * 1 == val(l_[2].strip("$")) for l_ in TB["i3_corrige"][1:]] == [True] * 4,
     "i3 : on multiplie en haut et en bas par le même nombre (tableau conforme)")

q = Q["i4"]
V.vf(q, relation(formules(q["enonce"])[0]))
V.ok([colorees(b_) for b_ in BD["i4_corrige"]] == [(3, 1), (6, 2), (4, 2)] and len({b_[2] for b_ in BD["i4_corrige"]}) == 1
     and Fr(1, 3) == Fr(2, 6) != Fr(2, 4), "i4 : trois bandes de même longueur : 1/3 = 2/6, mais 2/4 est la moitié")

q = Q["i5"]
V.cle(q, [relation(c_.strip("$")) for c_ in q["choix"]])
T5 = TB["i5_corrige"]
V.ok([l_[0] for l_ in T5[1:]] == q["choix"] == FM.I5 and [l_[2] == "oui" for l_ in T5[1:]] == [relation(c_.strip("$")) for c_ in q["choix"]]
     and all(relation(l_[1].strip("$")) for l_ in T5[1:]), "i5 : tableau = affirmations, comparaisons justes, verdicts conformes")

# ================================================================ quiz 2
V.titre("Quiz 2 : calculer, une fraction d'une quantité")
q = Q["j1"]
V.vf(q, relation(formules(q["enonce"])[0]))
V.ok([colorees(b_) for b_ in BD["j1_corrige"]] == [(9, 6), (18, 6)] and BD["j1_corrige"][0][2] == BD["j1_corrige"][1][2],
     "j1 : 6 neuvièmes contre 6 dix-huitièmes sur deux bandes de même longueur")

q = Q["j2"]
n2, dd2 = FM.J2
c2 = [entier(c_) for c_ in q["choix"]]
V.cle(q, [c_ == n2 // dd2 for c_ in c2])
V.ok(c2[1:] == [dd2, n2 // 3, n2 - dd2] and nombres(q["enonce"]) == [n2] and [colorees(b_) for b_ in BD["j2_corrige"]] == [(dd2, 1)],
     "j2 : pièges = le dénominateur (5), un tiers (15), 45 − 5 (40) ; bande en 5 parts de 9")

q = Q["j3"]
vj = [val(e_.strip("$")) for e_ in q["etapes"]]
V.ok(vj == sorted(vj) and len(set(vj)) == 5 and vj == [Fr(k_, 8) for k_ in (3, 5, 7, 9, 11)], f"j3 : résultats recalculés {vj}, ordre croissant unique")
V.ok(all(val(l_[0].strip("$")) == val(l_[1].strip("$")) == val(l_[2].strip("$")) for l_ in TB["j3_corrige"][1:])
     and [l_[0] for l_ in TB["j3_corrige"][1:]] == q["etapes"], "j3 : tableau des calculs en huitièmes conforme")

q = Q["j4"]
fj = [val(f_) for f_ in formules(q["enonce"])]
V.vf(q, fj[0] + fj[1] == Fr(1, 2))
V.ok(fj == [Fr(1, 3), Fr(1, 6)] and FM.DISQUES["j4_corrige"] == [(6, 3), (6, 2)], "j4 : pizza en 6 : 2 sixièmes (Yanis) + 1 sixième (Lou)")

q = Q["j5"]
n5, (a5, d5), p5 = FM.J5
r1 = n5 - n5 // d5 * a5
reste = r1 - r1 // p5
V.saisies(q, sp.Integer(reste))
V.ok(nombres(q["enonce"]) == [n5] and "dfrac{3}{8}" in q["enonce"] and "cinquième de l'eau qui reste" in q["enonce"]
     and [int(x_) for x_ in q["refusees"]] == [r1, n5 - n5 // d5 * a5 - n5 // p5, r1 // p5],
     "j5 : 40 − 15 = 25, 25 − 5 = 20 ; refusées = arrêt après le jardin, cinquième des 40 L, la part de la voiture")
b5 = BD["j5_corrige"][0]
V.ok(b5[0] == d5 and sorted(b5[1]) == [0, 1, 2, 3] and [b5[1][j_] for j_ in range(4)] == [FM.FILL_V] * 3 + [FM.FILL_V2]
     and r1 // p5 == n5 // d5, "j5 : bande en 8 parts de 5 L : 3 pour le jardin, 1 pour la voiture, 4 restent")

interdits_enonces({"i1_enonce": ["18", "frac", "13", "8"]})

# ================================================================ données
V.titre("Données")
DON = [r"$\dfrac{17}{6} = 3 - \dfrac{1}{6}$", r"$\dfrac{5}{3}$", r"$\dfrac{2}{12}$", r"$\dfrac{20}{8}$", r"$\dfrac{18}{10}$",
       r"Emma écrit", r"$\dfrac{6}{7}$", r"$\dfrac{2}{7}$", r"$\dfrac{11}{10}$", r"$\dfrac{11}{12}$", r"$\dfrac{13}{8}$",
       r"$\dfrac{6}{18}$", r"$45$ kg", r"$\dfrac{3}{2} - \dfrac{1}{8}$", r"Yanis", r"pizza", r"$40$ L"]
DEJA = [r"\dfrac{8}{3}", r"\dfrac{27}{10}", r"\dfrac{28}{8}", r"\dfrac{19}{12}", r"\dfrac{4}{9}+\dfrac{2}{9}", r"tarte",
        r"œufs", r"Nadia", r"\dfrac{48}{20}"]
controle_donnees(DON, DEJA, "8/3, 27/10, 28/8, 19/12, 4/9 + 2/9, tarte, œufs, Nadia, 48/20")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
