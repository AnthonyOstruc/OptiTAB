# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Doubles, moitiés et faits utiles » (CE1, notion 382).

matériel recompté ; doubles et moitiés en morceaux ; parts recomptées ; erreurs des élèves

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
PP = V.QUIZ["parties"]
V.ok(all(f"## {k_}. {p_}\n" in cours + "\n" for k_, p_ in enumerate(PP, start=1)) and f"## {len(PP) + 1}." not in cours,
     f"parties = titres du cours du CE1 (1 à {len(PP)})")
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
# ---------------------------------------------------------------- outils propres au quiz 382
scan_relations(16)
FO = FM.FORMES


def moitie_en_morceaux(n_):
    """Moitié refaite morceau par morceau (dizaines/centaines, puis unités) ; None si un morceau est impair."""
    gros, petit = n_ - n_ % 10, n_ % 10
    if gros % 2 or petit % 2:
        return None
    return gros // 2 + petit // 2


def double_en_morceaux(n_):
    return 2 * (n_ - n_ % 10) + 2 * (n_ % 10)


def valeur(t_):
    """« $47 + 47$ », « $2 \\times 47$ », « $94 - 2$ », « le double de $47$ » -> valeur (sans eval)."""
    if t_.startswith("le double de"):
        return 2 * nombres(t_)[0]
    e_ = t_.strip("$").replace(r"\times", "*").replace(" ", "")
    m_ = re.fullmatch(r"(\d+)([+*-])(\d+)", e_)
    a_, op_, b_ = int(m_.group(1)), m_.group(2), int(m_.group(3))
    return a_ + b_ if op_ == "+" else (a_ * b_ if op_ == "*" else a_ - b_)


# ================================================================ quiz 1
V.titre("Quiz 1 : le double, la moitié")
q = Q["g1"]
n1 = nombres(q["enonce"])[0]
c1 = [nombres(c_)[0] for c_ in q["choix"]]
V.cle(q, [c_ == double_en_morceaux(n1) for c_ in c1])
V.ok(double_en_morceaux(n1) == n1 + n1 and c1[1:] == [n1 + 2, 2 * (n1 - n1 % 10) + n1 % 10, (n1 - n1 % 10) + 2 * (n1 % 10)]
     and FO["g1_enonce"]["materiel"] == {"C": 0, "D": n1 // 10, "U": n1 % 10} and FO["g1_corrige"]["materiel"] == {"C": 0, "D": 2 * (n1 // 10), "U": 2 * (n1 % 10)},
     f"g1 : double de {n1} = {2 * n1} ; pièges : + 2, dizaines seules doublées, unités seules doublées ; matériel recompté")

q = Q["g2"]
n2, m2 = nombres(q["enonce"])
V.vf(q, m2 + m2 == n2)
V.ok(moitie_en_morceaux(n2) == n2 // 2 and FO["g2_enonce"] == {"total": n2, "moities": ["?", "?"]} and FO["g2_corrige"] == {"total": n2, "moities": [n2 // 2] * 2},
     f"g2 : moitié de {n2} = {n2 // 2} ({m2} + {m2} = {2 * m2})")

q = Q["g3"]
g3 = [nombres(g_)[0] for g_ in q["gauche"]]
d3 = [nombres(d_)[0] for d_ in q["droite"]]
app = [[d_ + d_ == g_ for d_ in d3] for g_ in g3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and all(moitie_en_morceaux(g_) == g_ // 2 for g_ in g3)
     and FO["g3_enonce"]["lignes"] == [[g_, "?"] for g_ in g3] and FO["g3_corrige"]["lignes"] == [[g_, g_ // 2] for g_ in g3],
     f"g3 : moitiés {dict(zip(g3, d3))} vérifiées par le double ; appariement unique")

q = Q["g4"]
n4, dit4 = nombres(q["enonce"])
V.vf(q, 2 * n4 == dit4)
V.ok(dit4 == int(str(2 * (n4 // 10)) + str(2 * (n4 % 10))) and FO["g4_enonce"]["materiel"] == {"C": 0, "D": n4 // 10, "U": n4 % 10}
     and FO["g4_corrige"]["materiel"] == {"C": 0, "D": 2 * (n4 // 10), "U": 2 * (n4 % 10)} and 10 * 2 * (n4 // 10) + 2 * (n4 % 10) == 2 * n4,
     f"g4 : double de {n4} = {2 * (n4 // 10) * 10} + {2 * (n4 % 10)} = {2 * n4} ; Malo colle les morceaux : {dit4}")

q = Q["g5"]
n5, m5 = nombres(q["enonce"])
vals5 = [valeur(c_) for c_ in q["choix"]]
V.cle(q, [v_ == n5 for v_ in vals5])
V.ok(m5 + m5 == n5 and FO["g5_enonce"] == {"total": n5, "moities": ["$%d$" % m5] * 2} and FO["g5_corrige"] == {"total": n5, "moities": [m5, m5]},
     f"g5 : moitié de {n5} = {m5} vérifiée par le double ; valeurs des calculs {vals5}")

# ================================================================ quiz 2
V.titre("Quiz 2 : moitiés de nombres ronds, faits utiles")
q = Q["h1"]
n6, dit6 = nombres(q["enonce"])
V.vf(q, dit6 + dit6 == n6)
V.ok(dit6 == n6 - 2 and FO["h1_enonce"]["materiel"] == {"C": 0, "D": n6 // 10, "U": 0} and FO["h1_corrige"]["parts"] == [n6 // 20] * 2,
     f"h1 : moitié de {n6} = {n6 // 2} ({n6 // 20} barres de chaque côté), pas {dit6} = {n6} − 2")

q = Q["h2"]
n7 = nombres(q["enonce"])[0]
c7 = [nombres(c_)[0] for c_ in q["choix"]]
V.cle(q, [c_ + c_ == n7 for c_ in c7])
V.ok(c7[1:] == [n7 - 2, 50 + (n7 - 100), (n7 - 100) // 2] and FO["h2_enonce"]["materiel"] == {"C": n7 // 100, "D": n7 // 10 % 10, "U": 0}
     and FO["h2_corrige"]["parts"] == [n7 // 20] * 2,
     f"h2 : {n7} = {n7 // 10} barres ; {n7 // 20} de chaque côté : {n7 // 2} ; pièges : − 2, un seul morceau partagé, la moitié de {n7 - 100} seule")

q = Q["h3"]
n8 = nombres(q["enonce"])[0]
e8 = [nombres(e_) for e_ in q["etapes"]]
a8, b8 = n8 - n8 % 100, n8 % 100
V.ok(e8 == [[n8, a8, b8], [a8 // 2, b8 // 2], [a8 // 2, b8 // 2, n8 // 2], [n8 // 2, n8 // 2, n8]]
     and FO["h3_corrige"] == {"total": n8, "morceaux": [a8, b8], "moities": [[a8 // 2, b8 // 2]] * 2} and FO["h3_enonce"]["moities"] == ["?", "?"],
     f"h3 : {n8} = {a8} + {b8} ; moitiés {a8 // 2} + {b8 // 2} = {n8 // 2} ; vérification {n8 // 2} + {n8 // 2} = {n8}")

q = Q["h4"]
n9 = nombres(q["enonce"])[0]
V.vf(q, n9 % 2 == 0)
V.ok(FO["h4_enonce"] == {"billes": n9} and FO["h4_corrige"] == {"parts": [n9 // 2] * 2, "reste": n9 % 2},
     f"h4 : {n9} billes : {n9 // 2} + {n9 // 2}, reste {n9 % 2}")

q = Q["h5"]
n10, enf10 = nombres(q["enonce"])
V.saisies(q, sp.Integer(n10 // enf10))
V.ok(enf10 == 2 and n10 % 2 == 1 and q["refusees"] == [str(n10 // 2 + 1), str(n10 - 2), str(2 * n10)]
     and FO["h5_enonce"] == {"bonbons": n10} and FO["h5_corrige"] == {"parts": [n10 // 2] * 2, "reste": 1}
     and 2 * (n10 // 2) + 1 == n10,
     f"h5 : {n10} bonbons : {n10 // 2} chacun, reste 1 ; refusées : une part de trop, − 2, le double")

# ================================================================ données
V.titre("Données")
DON = ["Quel est le double de $43$", "La moitié de $62$ est $31$", "Associer chaque nombre à sa moitié", "Malo double $36$", "Pour vérifier que la moitié de $94$",
       "La moitié de $60$ est $58$", "Quelle est la moitié de $140$", "Pour trouver la moitié de $260$", "partager $34$ billes", "Ana partage $27$ bonbons"]
DEJA = ["34 = 30 + 4. Double de 30 : 60", "840 = 800 + 40", "La moitié de 40 est 20 ; de 80, 40", "La moitié de 80 n’est pas 78", "50 + 50 = 100",
        "Donne les doubles de 12, 15, 25 et 45", "Trouve la moitié de 560 en coupant 560 en morceaux", "Donne les moitiés de 26, 50, 70 et 90",
        "Aya propose 244 pour la moitié de 486"]
controle_donnees(DON, DEJA, "9 exemples des sources : double de 34, moitié de 840, moitiés de 40 et 80, 50 + 50, doubles de 12 à 45, moitié de 560, moitiés de 26 à 90, moitié de 486")
controle_nombres()
interdits_enonces({"g1_enonce": ["86"], "g2_enonce": ["31"], "g3_enonce": ["23", "32", "24", "42"], "g4_enonce": ["72"], "g5_enonce": ["80", "14"],
                   "h1_enonce": ["30"], "h2_enonce": ["70"], "h3_enonce": ["130", "100", "30"], "h4_enonce": ["17"], "h5_enonce": ["13", "26"]})

# ================================================================ figures
fin_figures()
V.fin()
