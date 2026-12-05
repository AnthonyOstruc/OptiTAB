# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Les nombres décimaux jusqu'aux millièmes » (CM2, notion 296).

Chaque valeur est recalculée en fraction exacte (échanges, rangs relus chiffre par chiffre, écritures
décomposées, comparaisons, rangement, suite au pas de 0,01, pas de la graduation, arrondis à l'unité) ; les pièges
et les réponses refusées sont expliqués par l'erreur qu'ils représentent ; ordre unique, appariement unique ;
données absentes du cours, des exercices et de la fiche ; figure d'énoncé sans la réponse ; jamais « brevet ».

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

scan_relations(30)
RG = FM.RANGS


def dec(t_):
    r"""« 7{,}105 » ou « 7,105 » -> Fraction exacte."""
    return Fr(norm(t_).replace("{,}", ".").replace(",", "."))


def lu(chiffres):
    """Ligne du tableau de rangs (U, d, c, m ; '' si vide) -> valeur exacte."""
    return sum(int(c_) * Fr(1, 10 ** j_) for j_, c_ in enumerate(chiffres) if c_)


def arrondi(x_):
    return math.floor(x_ + Fr(1, 2))


DECI = r"(?<![\d{},])\d+(?:\{,\}|,)\d+(?![\d{])"

# ================================================================ quiz 1
V.titre("Quiz 1 : rangs, écritures et zéros")
q = Q["m1"]
V.cle(q, [entier(c_) == Fr(1, 10) / Fr(1, 1000) for c_ in q["choix"]])
V.ok([entier(c_) for c_ in q["choix"][1:]] == [10, 1000, 1], "m1 : pièges = centièmes (10), millièmes dans une unité (1 000), un seul (1)")
E1 = FM.ECHANGES["m1_corrige"]
V.ok([n_ for n_, _ in E1] == [1, 10, 100] and all(Fr(n_, d_) == Fr(1, 10) for (n_, _), d_ in zip(E1, (10, 100, 1000))),
     "m1 : chaîne 1 dixième = 10 centièmes = 100 millièmes (valeurs recalculées)")

q = Q["m2"]
V.vf(q, dec("7,6") == dec("7,600"))
V.ok([lu(l_) for l_ in RG["m2_corrige"]] == [dec("7,6")] * 3 and [sum(1 for c_ in l_ if c_) for l_ in RG["m2_corrige"]] == [2, 3, 4],
     "m2 : tableau 7,6 / 7,60 / 7,600 relu, trois fois la même valeur")

q = Q["m3"]
V.saisies(q, sp.Rational(8036, 1000), tol=1e-9)
V.ok([dec(r_) for r_ in q["refusees"][:2]] == [8 + Fr(36, 100), 8 + Fr(36, 10000)] and entier(q["refusees"][2]) == 836
     and dec(q["refusees"][3]) == 8 + Fr(36, 100),
     "m3 : refusées = trente-six centièmes (8,36 et 8,360), dix-millièmes (8,0036), sans virgule (836)")
V.ok(RG["m3_corrige"] == [["8", "0", "3", "6"]] and lu(RG["m3_corrige"][0]) == 8 + Fr(36, 1000), "m3 : rangs 8 | 0 3 6 relus = 8 + 36/1 000")

q = Q["m4"]
x4 = dec("6,218")
V.vf(q, math.floor(x4 * 10) == 2)
V.ok(math.floor(x4 * 10) == 62 and RG["m4_corrige"] == [["6", "2", "1", "8"]] and lu(RG["m4_corrige"][0]) == x4,
     "m4 : 6,218 contient 62 dixièmes complets ; le chiffre des dixièmes est 2")

q = Q["m5"]
V.cle(q, [valeur(c_) == dec("5,072") for c_ in q["choix"]])
V.ok(lu(RG["m5_corrige"][0]) == dec("5,072") and valeur(q["choix"][1]) == dec("5,72") and valeur(q["choix"][4]) == dec("50,72"),
     "m5 : rangs relus ; les deux pièges valent 5,72 et 50,72")

# ================================================================ quiz 2
V.titre("Quiz 2 : comparer, graduer et arrondir")
q = Q["n1"]
V.vf(q, dec("6,47") < dec("6,407"))
V.ok([lu(l_) for l_ in RG["n1_corrige"]] == [dec("6,47"), dec("6,407")] and 47 < 407 and dec("6,47") > dec("6,407"),
     "n1 : tableau 6,470 / 6,407 relu ; 47 < 407 mais 6,47 > 6,407")

q = Q["n2"]
G2 = [dec(g_) for g_ in q["gauche"]]
D2 = [entier(d_) for d_ in q["droite"]]
app = [[arrondi(g_) == d_ for d_ in D2] for g_ in G2]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, "n2 : arrondis recalculés (règle du chiffre des dixièmes), appariement unique")
V.ok([math.floor(g_) for g_ in G2] == [7, 7, 8, 5] and arrondi(dec("7,49")) == 7 and math.ceil(dec("7,49")) == 8,
     "n2 : 7,49 (piège : le 9 des centièmes ne compte pas) et 7,5 (cas limite) distinguent bien la règle")
T2 = FM.TABLEAUX["n2_corrige"]
V.ok([(dec(l_[0]), entier(l_[2])) for l_ in T2[1:]] == list(zip(G2, D2))
     and all(int(formules(l_[1])[0]) == int(dec(l_[0]) * 10) % 10 for l_ in T2[1:]),
     "n2 : tableau relu (nombre, chiffre des dixièmes, arrondi)")

q = Q["n3"]
v3 = [dec(e_) for e_ in q["etapes"]]
V.ok(all(a_ < b_ for a_, b_ in zip(v3, v3[1:])), "n3 : ordre croissant strict, donc unique")
V.ok([lu(l_) for l_ in RG["n3_corrige"]] == v3 and all(len(l_) == 4 and all(l_) for l_ in RG["n3_corrige"]),
     "n3 : tableau complété à trois décimales, valeurs relues dans l'ordre")
V.ok(sorted(v3, key=lambda x_: len(str(x_))) != v3, "n3 : le piège « ranger par nombre de chiffres » ne donne pas l'ordre juste")

q = Q["n4"]
V.vf(q, dec("3,97") + 3 * dec("0,01") == 4)
S4 = [dec(s_) for s_ in FM.SUITES["n4_corrige"]]
V.ok(S4[0] == dec("3,97") and all(b_ - a_ == dec("0,01") for a_, b_ in zip(S4, S4[1:])) and len(S4) == 4 and S4[-1] == 4,
     "n4 : suite de pas 0,01 relue : 3,97 ; 3,98 ; 3,99 ; 4 (le troisième nombre écrit est 4)")
V.ok(dec("3,100") < dec("3,99"), "n4 : le piège 3,100 vaut 3,1, plus petit que 3,99")

q = Q["n5"]
GR = FM.GRADUEES["n5_enonce"]
a5, b5 = dec(GR["bas"][0]), dec(GR["bas"][GR["n"]])
k5 = [k_ for k_, l_ in GR["points"].items() if "M" in l_][0]
pas5 = (b5 - a5) / GR["n"]
V.saisies(q, sp.Rational(int((a5 + k5 * pas5) * 1000), 1000), tol=1e-9)
V.ok((a5, b5, GR["n"], k5) == (dec("8,4"), dec("8,5"), 5, 3) and pas5 == dec("0,02") and a5 + k5 * pas5 == dec("8,46"),
     "n5 : graduation relue (8,4 → 8,5 en 5 intervalles, M au 3e trait) ; pas 0,02 ; M = 8,46")
V.ok([dec(r_) for r_ in q["refusees"][:3]] == [a5 + k5 * dec("0,01"), a5 + k5 * dec("0,001"), a5 + k5 * dec("0,1")]
     and entier(q["refusees"][3]) == 846, "n5 : refusées = pas supposé 0,01 / 0,001 / 0,1, ou sans virgule")
interdits_enonces({"n5_enonce": ["46", "8{,}46", "0{,}02", "8{,}42", "8{,}44", "8{,}48"]})

# ================================================================ données
V.titre("Données")
DON = [r"huit unités et trente-six millièmes", r"$6{,}218$", r"$5{,}072$", r"$6{,}407$", r"$7{,}105$", r"$3{,}97$", r"$8{,}61$",
       r"$5{,}93$", r"$7{,}49$"]
DEJA = [r"Nino", r"podium", r"sachets", r"borne"]
controle_donnees(DON, DEJA, "Nino, podium, sachets, borne")
src_dec = {norm(d_).replace("{,}", ",").replace(",", "{,}") for d_ in re.findall(DECI, tout)}
en_dec = {norm(d_).replace("{,}", ",").replace(",", "{,}") for d_ in re.findall(DECI, enonces)}
pris = sorted(en_dec & src_dec - {"0{,}01"})
V.ok(not pris, f"aucun des {len(en_dec)} décimaux des énoncés n'est écrit dans le cours, les exercices ou la fiche (pas 0,01 admis) {pris}")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
