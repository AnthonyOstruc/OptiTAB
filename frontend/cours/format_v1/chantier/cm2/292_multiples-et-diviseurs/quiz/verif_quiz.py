# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Multiples et diviseurs » (CM2, notion 292).

Chaque partage est refait (quotient et reste), chaque test de divisibilité recalculé, les listes de diviseurs, de
diviseurs communs et de multiples communs sont recalculées ; les distracteurs et les réponses refusées sont expliqués
par l'erreur qu'ils représentent ; ordre unique (chaque étape reprend la précédente), appariement unique ; paquets,
perles, graduations et rythmes relus sur les figures ; données absentes du cours, des exercices et de la fiche ;
figures d'énoncé sans la réponse ; jamais « brevet ».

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

scan_relations(25)


def phrase_vraie(t_):
    """« $a$ est un multiple de $b$ » / « $a$ est un diviseur de $b$ » : vrai ou faux."""
    m_ = re.fullmatch(r"\$(\d+)\$ est un (multiple|diviseur) de \$(\d+)\$\.", t_)
    a_, mot, b_ = int(m_.group(1)), m_.group(2), int(m_.group(3))
    return a_ % b_ == 0 if mot == "multiple" else b_ % a_ == 0


# ================================================================ quiz 1
V.titre("Quiz 1 : multiples, diviseurs et tests")
GR = FM.GROUPES
q = Q["e1"]
g1, t1 = FM.E1
V.cle(q, [phrase_vraie(c_) for c_ in q["choix"]])
V.ok(g1 * t1 == 35 and nombres(q["enonce"])[:2] == [g1 * t1, t1] and GR["e1_enonce"] == GR["e1_corrige"] == (g1, t1, 0),
     "e1 : 35 bonbons = 5 sachets de 7 sans reste (énoncé = figure)")
V.ok(sum(phrase_vraie(c_) for c_ in q["choix"]) == 1 and any("diviseur de $7$" in c_ for c_ in q["choix"]),
     "e1 : une seule phrase juste ; le piège « 35 est un diviseur de 7 » (mots inversés)")

q = Q["e2"]
n2, t2 = FM.E2
V.vf(q, n2 % t2 == 0)
V.ok(divmod(n2, t2) == (6, 2) and GR["e2_enonce"] == GR["e2_corrige"] == (n2 // t2, t2, n2 % t2) and relation(formules(q["enonce"])[2]),
     "e2 : 38 = 6 × 6 + 2 (énoncé, figure : 6 équipes et 2 élèves restants)")

q = Q["e3"]
k3, s3 = FM.E3
rep3 = next(m_ for m_ in range(s3 + 1, s3 + k3 + 1) if m_ % k3 == 0)
V.saisies(q, sp.Integer(rep3))
V.ok([int(r_) for r_ in q["refusees"]] == [s3 + 1, s3 // k3 * k3, s3 + k3, rep3 + k3],
     "e3 : refusées = 61 (le suivant de 60), 56 (multiple avant 60), 67 (60 + 7), 70 (le multiple d'après)")
G3 = FM.GRADUEES["e3_corrige"]
V.ok(G3["n"] == 14 and {k_: entier(t_) for k_, t_ in G3["bas"].items()} == {0: 56, 7: 63, 14: 70} and G3["points"][4] == "$60$",
     "e3 : graduation de 56 à 70 (un trait par unité) : 56, 63, 70 en vert, 60 repéré")

q = Q["e4"]
V.vf(q, FM.E4 % 5 == 0 and FM.E4 % 2 != 0)
V.ok(entier(formules(q["enonce"])[0]) == FM.E4 and FM.TABLEAUX["e4_corrige"][1][2] == ("oui" if FM.E4 % 2 == 0 else "non")
     and FM.TABLEAUX["e4_corrige"][2][2] == ("oui" if FM.E4 % 5 == 0 else "non"), "e4 : tableau des tests = calcul (non pour 2, oui pour 5)")

q = Q["e5"]
ver5 = [1260 % 10 == 0, 846 % 5 == 0, 26 % 6 == 0, 705 % 5 == 0, all(n_ % 5 == 0 for n_ in range(0, 100000, 10))]
V.cle(q, ver5)
T5 = FM.TABLEAUX["e5_corrige"]
V.ok([entier(l_[0]) for l_ in T5[1:]] == FM.E5 and all(l_[1:] == ["oui" if n_ % d_ == 0 else "non" for d_ in (2, 5, 10)] for l_, n_ in zip(T5[1:], FM.E5))
     and 26 % 10 == 6 and 26 % 6 != 0, "e5 : tableau des tests recalculé ; 26 finit par 6 sans être divisible par 6")

# ================================================================ quiz 2
V.titre("Quiz 2 : diviseurs et multiples communs")
q = Q["f1"]
V.vf(q, len(diviseurs(FM.F1)) == 6)
T1 = FM.TABLEAUX["f1_corrige"]
V.ok(all((FM.F1 % k_ == 0) == ("times" in l_[1] and "déjà" not in l_[1]) or k_ * k_ > FM.F1 for k_, l_ in zip(range(1, 8), T1[1:]))
     and all(int(a_) * int(b_) == FM.F1 for l_ in T1[1:] for a_, b_ in re.findall(r"(\d+) \\times (\d+)", l_[1]))
     and [l_[1] for l_ in T1[1:]].count(r"reste $4$") == 1 and "déjà" in T1[7][1] and [k_ for k_ in range(1, 8) if FM.F1 % k_][:3] == [3, 5, 6],
     "f1 : essais 1 à 7 du tableau justes (produit exact ou reste), arrêt quand la paire revient")

q = Q["f2"]
autres = {n_: [d_ for d_ in diviseurs(n_) if d_ not in (1, n_)] for n_ in FM.F2}
app = [[nombres(d_) == autres[entier(g_)] for d_ in q["droite"]] for g_ in q["gauche"]]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, "f2 : listes recalculées, appariement unique")
V.ok(21 % 7 == 0 and 21 % 2 != 0 and [l_[2] for l_ in FM.TABLEAUX["f2_corrige"][1:]] == q["droite"], "f2 : piège 2 ; 7 pour 21 (7 divise 21 mais pas 2) ; tableau = réponse")

q = Q["f3"]
b3, w3 = FM.F3
com3 = [d_ for d_ in diviseurs(b3) if w3 % d_ == 0]
et = q["etapes"]
V.ok(nombres(et[0])[1:] == diviseurs(b3) and nombres(et[1])[1:] == com3 and max(com3) == 15 and nombres(et[2]) == [15, 15]
     and nombres(et[3]) == [b3, 15, b3 // 15, w3, 15, w3 // 15] and all(relation(f_) for f_ in formules(et[4]) if relation(f_) is not None),
     "f3 : diviseurs de 30, diviseurs communs avec 45, le plus grand (15), composition 2 et 3, vérification : tout est recalculé")
V.ok((b3 + w3) % 25 == 0 and b3 % 25 != 0 and FM.PERLES["f3_enonce"] == [(b3, True), (w3, False)] and FM.PERLES["f3_corrige"] == [(b3 // 15, True), (w3 // 15, False)],
     "f3 : piège du total (75 se partage en 25, pas 30) ; 30 perles bleues et 45 blanches dessinées ; collier de 2 + 3")
V.ok(all(n_ in norm(et[i_ + 1]) for i_, n_ in [(0, "15"), (1, "15"), (2, "15")]), "f3 : chaque étape reprend le résultat de la précédente (ordre unique)")

q = Q["f4"]
a4, b4, fin4 = FM.F4
ppcm4 = next(m_ for m_ in range(1, a4 * b4 + 1) if m_ % a4 == 0 and m_ % b4 == 0)
V.vf(q, ppcm4 == 40)
V.ok(ppcm4 == 20 and a4 * b4 == 40 and FM.RYTHMES["f4_corrige"] == (a4, b4, fin4, [20, 40]), "f4 : premier départ commun 20 min ; 40 = 4 × 10 (le piège) ; figure recalculée")

q = Q["f5"]
a5, b5, fin5 = FM.F5
com5 = [m_ for m_ in range(1, fin5 + 1) if m_ % a5 == 0 and m_ % b5 == 0]
V.saisies(q, sp.Integer(len(com5)))
V.ok([int(r_) for r_ in q["refusees"]] == [com5[0], 1, fin5 // a5, fin5 // b5] and FM.RYTHMES["f5_corrige"] == (a5, b5, fin5, com5),
     "f5 : refusées = 24 (la longueur), 1 fois, 12 motifs de 8 cm, 8 motifs de 12 cm ; figure recalculée")

# ================================================================ données
V.titre("Données")
DON = [r"bonbons", r"$38$ élèves", r"$2\,735$", r"$1\,260$", r"$846$", r"$705$", r"Maé", r"perles", r"navette", r"frises", r"$28$ a exactement"]
DEJA = [r"jetons", r"Lina dit", r"Noé cherche", r"calots", r"autocollants", r"baguettes", r"rubans", r"lampes", r"imprimerie", r"Bus toutes les $10$ min"]
controle_donnees(DON, DEJA, "jetons, Lina, Noé, calots, autocollants, baguettes, rubans, lampes, imprimerie, bus et tramway")
controle_nombres()

# ================================================================ figures
fin_figures()
interdits_enonces({"e1_enonce": ["35", "multiple"], "e2_enonce": ["reste", "2"], "f3_enonce": ["15", "colliers"]})
V.ok(not textes(FIG["e1_enonce"]) and not textes(FIG["e2_enonce"]), "e1, e2 : figures d'énoncé sans aucun texte (seulement les objets)")
V.fin()
