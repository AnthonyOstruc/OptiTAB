# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Calculer par compensation » (CE2, notion 338).

chaque détour refait (nombre rond, écart, sens de la correction), droites à l'échelle,
pièges recalculés (correction à l'envers ou oubliée, familles 8 et 9 confondues)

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
# ---------------------------------------------------------------- outils propres au quiz 338
scan_relations(40)
TB = FM.TABLEAUX
FO = FM.FORMES


def dizaine_sup(b_):
    """Dizaine entière juste au-dessus de b_ (le nombre rond du détour)."""
    return -(-b_ // 10) * 10


def plan(op, a_, b_):
    """Détour attendu : bond (dizaine entière, signé), correction (signée), résultat."""
    d_ = dizaine_sup(b_)
    if op == "+":
        return {"depart": a_, "bond": d_, "correction": -(d_ - b_), "resultat": a_ + b_}
    return {"depart": a_, "bond": -d_, "correction": d_ - b_, "resultat": a_ - b_}


def termes(f_, signe):
    return [entier(x_) for x_ in f_.split(signe)]


def figure_ok(nom, op, a_, b_):
    return FO[nom]["detours"] == [plan(op, a_, b_)]


# chaque droite est à l'échelle : positions proportionnelles aux nombres
echelle = []
for nom, d_ in FO.items():
    if "x" in d_:
        xs = sorted(d_["x"].items())
        (v0, x0), (v1, x1) = xs[0], xs[-1]
        echelle.append(all(abs((x_ - x0) * (v1 - v0) - (v_ - v0) * (x1 - x0)) < 1e-9 for v_, x_ in xs) and x0 == 0)
V.ok(len(echelle) == 8 and all(echelle), f"les {len(echelle)} droites des détours sont à l'échelle (positions proportionnelles aux nombres)")
zooms = [d_["zoom"] for d_ in FO.values() if "zoom" in d_]
V.ok(len(zooms) == 8 and all(len({round(z_[v_ + 1] - z_[v_], 9) for v_ in list(z_)[:-1]}) == 1 for z_ in zooms if len(z_) > 1)
     and all(sorted(z_) == list(range(min(p_["resultat"], p_["depart"] + p_["bond"]), max(p_["resultat"], p_["depart"] + p_["bond"]) + 1))
             for d_ in FO.values() if "zoom" in d_ for z_, p_ in [(d_["zoom"], d_["detours"][0])]),
     "les 8 vues « de près » : une graduation par unité, régulières, du point du détour au résultat")
V.ok(all(p_["resultat"] == p_["depart"] + p_["bond"] + p_["correction"] and p_["bond"] % 10 == 0 and 1 <= abs(p_["correction"]) <= 2
         and (p_["bond"] > 0) != (p_["correction"] > 0) for d_ in FO.values() for p_ in d_.get("detours", [])),
     "chaque détour : bond d'une dizaine entière, petite correction de sens contraire, résultat = départ + bond + correction")

# ================================================================ quiz 1
V.titre("Quiz 1 : un détour pour ajouter")
q = Q["k1"]
a1, b1 = termes(formules(q["enonce"])[0], "+")


def valeur_plan(c_):
    n_ = nombres(c_)
    v_ = re.findall(r"(ajoute|retire)", c_)
    return n_[0], sum(x_ if s_ == "ajoute" else -x_ for x_, s_ in zip(n_, v_))


V.cle(q, [valeur_plan(c_) == (dizaine_sup(b1), b1) for c_ in q["choix"]])
V.ok(figure_ok("k1_corrige", "+", a1, b1) and sorted(valeur_plan(c_)[1] for c_ in q["choix"]) == sorted([b1, b1 + 2, b1 - 10, 11]),
     f"k1 : {a1} + {b1} = {a1} + {dizaine_sup(b1)} - {dizaine_sup(b1) - b1} = {a1 + b1} ; les autres plans ajoutent {b1 + 2}, {b1 - 10} ou 11")

q = Q["k2"]
f2 = formules(q["enonce"])
a2, b2 = termes(f2[0], "+")
V.vf(q, entier(f2[1]) == dizaine_sup(b2) and entier(f2[2]) == dizaine_sup(b2) - b2 and a2 + b2 == entier(f2[3]))
V.ok(figure_ok("k2_corrige", "+", a2, b2), f"k2 : {a2} + {b2} = {a2} + {dizaine_sup(b2)} - 1 = {a2 + b2}")

q = Q["k3"]
P3 = [termes(formules(g_)[0], "+") for g_ in q["gauche"]]
app = [[a_ + b_ == entier(d_) for d_ in q["droite"]] for a_, b_ in P3]
fam = sorted(b_ % 10 for _a, b_ in P3)
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and fam == [8, 8, 9, 9]
     and [[entier(l_[0].split("+")[0]), entier(l_[0].split("+")[1])] for l_ in TB["k3_corrige"][1:]] == P3
     and [nombres(l_[1]) for l_ in TB["k3_corrige"][1:]] == [[dizaine_sup(b_), dizaine_sup(b_) - b_] for _a, b_ in P3]
     and [entier(l_[2]) for l_ in TB["k3_corrige"][1:]] == [a_ + b_ for a_, b_ in P3],
     f"k3 : sommes {[a_ + b_ for a_, b_ in P3]} (deux de la famille 8, deux de la famille 9) ; tableau des détours recalculé ; appariement unique")
V.ok(r"$1\,456$" in q["explication"] and 1437 + 20 - 1 == 1456 and [1437, 18] in P3, "k3 : piège 1 456 = famille 9 appliquée à 18")

q = Q["k4"]
a4, b4 = termes(formules(q["enonce"])[0], "+")
dit4 = entier(formules(q["enonce"])[-1])
V.vf(q, a4 + b4 == dit4)
V.ok(dit4 == a4 + dizaine_sup(b4) + (dizaine_sup(b4) - b4) and dit4 - (a4 + b4) == 4 and figure_ok("k4_corrige", "+", a4, b4),
     f"k4 : {a4} + {b4} = {a4 + b4} ; Zoé corrige dans le mauvais sens : {dit4}")

q = Q["k5"]
a5, b5 = termes(formules(q["enonce"])[0], "+")
m5 = a5 + dizaine_sup(b5)
c5 = q["choix"]
V.cle(q, [entier(c5[0]) == m5, entier(c5[1]) == a5 + b5, entier(c5[2]) % 1000 == 0 and a5 < entier(c5[2]) <= m5,
          entier(c5[3]) == a5 + b5, nombres(c5[4])[-1] == (a5 + b5) // 1000])
V.ok(entier(c5[3]) == m5 + 1 and (a5 + b5) // 1000 != a5 // 1000 and figure_ok("k5_corrige", "+", a5, b5) and 4000 in FO["k5_corrige"]["x"],
     f"k5 : {a5} + {b5} : détour par {m5}, millier franchi, résultat {a5 + b5} ; piège {entier(c5[3])} (correction à l'envers)")

# ================================================================ quiz 2
V.titre("Quiz 2 : retirer et choisir")
q = Q["l1"]
f6 = formules(q["enonce"])
a6, b6 = termes(f6[0], "-")
V.vf(q, entier(f6[1]) == dizaine_sup(b6) and entier(f6[2]) == dizaine_sup(b6) - b6 and a6 - b6 == entier(f6[3]))
V.ok(figure_ok("l1_corrige", "-", a6, b6), f"l1 : {a6} - {b6} = {a6} - {dizaine_sup(b6)} + 1 = {a6 - b6}")

q = Q["l2"]
C2 = [termes(formules(c_)[0], "+") for c_ in q["choix"]]
V.cle(q, [b_ % 10 in (8, 9) for _a, b_ in C2])
V.ok(len({a_ for a_, _b in C2}) == 1 and sorted(b_ % 10 for _a, b_ in C2) == [0, 0, 0, 9]
     and [termes(formules(l_[0])[0], "+") for l_ in TB["l2_corrige"][1:]] == C2
     and [("détour" in l_[1]) for l_ in TB["l2_corrige"][1:]] == [b_ % 10 != 0 for _a, b_ in C2]
     and nombres(TB["l2_corrige"][1][1]) == [dizaine_sup(C2[0][1]), dizaine_sup(C2[0][1]) - C2[0][1]],
     f"l2 : seul {C2[0][1]} est proche d'une dizaine entière sans en être une ; tableau des méthodes recalculé")

q = Q["l3"]
a8, b8 = termes(formules(q["enonce"])[0], "-")
E8 = q["etapes"]
r1, r2, r3 = [formules(e_)[-1] for e_ in E8[1:]]
V.ok(nombres(E8[0]) == [b8, dizaine_sup(b8)] and all(relation(r_) for r_ in (r1, r2, r3))
     and nombres(r1) == [a8, dizaine_sup(b8), a8 - dizaine_sup(b8)]
     and nombres(r2) == [a8 - dizaine_sup(b8), dizaine_sup(b8) - b8, a8 - b8]
     and nombres(r3) == [a8 - b8, b8, a8] and figure_ok("l3_corrige", "-", a8, b8),
     f"l3 : {a8} - {b8} : remplacer par {dizaine_sup(b8)}, retirer, rendre {dizaine_sup(b8) - b8}, vérifier : {a8 - b8} ; étapes enchaînées")

q = Q["l4"]
f9 = formules(q["enonce"])
a9, b9 = termes(f9[0], "-")
dit9 = entier(f9[-1])
V.vf(q, a9 - b9 == dit9)
V.ok(dit9 == a9 - dizaine_sup(b9) - (dizaine_sup(b9) - b9) and figure_ok("l4_corrige", "-", a9, b9) and dit9 + b9 == a9 - 2,
     f"l4 : {a9} - {b9} = {a9 - b9} ; Sam retire l'écart au lieu de le rendre : {dit9}")

q = Q["l5"]
a10, b10 = nombres(q["enonce"])[:2]
d10 = dizaine_sup(b10)
V.saisies(q, sp.Integer(a10 - b10))
V.ok([int(r_) for r_ in q["refusees"]] == [a10 - d10 - (d10 - b10), a10 - d10, a10 + b10] and figure_ok("l5_corrige", "-", a10, b10),
     f"l5 : {a10} - {b10} = {a10 - b10} ; refusées : correction à l'envers, correction oubliée, addition")

# ================================================================ données
V.titre("Données")
DON = [r"$63 + 19$", r"$146 + 29$", r"$1\,437$", r"$2\,563$", r"$3\,615$", r"$4\,708$", r"$2\,456$", r"$3\,987$",
       r"$635 - 19$", r"$1\,374$", r"$5\,213$", r"$4\,082$", r"$2\,431$"]
DEJA = ["248 + 28 = 276", "1 506 − 30 = 1 476", "732 − 20 = 712", "604 − 9 = 595", r"$2\,798+18$", r"$2\,594+18$", r"$3\,995+29$",
        r"$5\,010-19$"]
controle_donnees(DON, DEJA, "248 + 28, 1 506 − 30, 732 − 20, 604 − 9, 2 798 + 18, 2 594 + 18, 3 995 + 29, 5 010 − 19")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
