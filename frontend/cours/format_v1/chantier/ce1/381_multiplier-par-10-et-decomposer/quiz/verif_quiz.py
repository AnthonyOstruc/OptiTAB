# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Multiplier par 10 et décomposer » (CE1, notion 381).

matériel recompté ; chiffres glissés d'un rang ; morceaux 10 groupes + reste ; erreurs des élèves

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
# ---------------------------------------------------------------- outils propres au quiz 381
scan_relations(16)
FO = FM.FORMES


def cdu(n_):
    t_ = str(n_)
    return [""] * (3 - len(t_)) + ["$%s$" % c_ for c_ in t_]


def glisse(n_):
    """Fois 10 refait chiffre par chiffre : chaque chiffre monte d'un rang, un 0 vient aux unités."""
    rangs = {k_: int(c_) for k_, c_ in enumerate(reversed(str(n_)))}
    return sum(c_ * 10 ** (k_ + 1) for k_, c_ in rangs.items())


def groupes_ok(nom, G, T, corr):
    f_ = FO[nom]
    return f_["groupes"] == G and f_["par"] == T and f_["coupe"] == 10 and (not corr or f_["morceaux"] == [10 * T, (G - 10) * T])


# ================================================================ quiz 1
V.titre("Quiz 1 : fois 10")
q = Q["m1"]
n1 = nombres(q["enonce"])[0]
c1 = [nombres(c_)[0] for c_ in q["choix"]]
V.cle(q, [c_ == glisse(n1) for c_ in c1])
V.ok(glisse(n1) == n1 * 10 and c1[1:] == [n1 + 10, int(str(n1)[0] + "0" + str(n1)[1]), n1]
     and FO["m1_enonce"]["materiel"] == {"C": 0, "D": n1 // 10, "U": n1 % 10} and FO["m1_corrige"]["materiel"] == {"C": n1 // 10, "D": n1 % 10, "U": 0},
     f"m1 : {n1} = {n1 // 10} barres et {n1 % 10} cubes ; fois 10 : {n1 // 10} plaques et {n1 % 10} barres = {glisse(n1)} ; pièges : + 10, 0 au milieu, rien")

q = Q["m2"]
n2, dix2, ch2 = nombres(q["enonce"])
V.vf(q, str(glisse(n2))[0] == str(ch2) and len(str(glisse(n2))) == 3)
V.ok(dix2 == 10 and FO["m2_enonce"]["lignes"] == [cdu(n2)] and FO["m2_corrige"]["lignes"] == [cdu(n2), cdu(n2 * 10)] and str(n2)[0] == str(ch2),
     f"m2 : {n2} × 10 = {glisse(n2)} : le {ch2} passe des dizaines aux centaines (tableaux relus)")

q = Q["m3"]
g3 = [nombres(g_) for g_ in q["gauche"]]
d3 = [nombres(d_)[0] for d_ in q["droite"]]
app = [[d_ == glisse(a_) for d_ in d3] for a_, _b in g3]
V.ok(all(b_ == 10 for _a, b_ in g3) and all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1
     and FO["m3_enonce"]["depart"] == [a_ for a_, _b in g3] and FO["m3_enonce"]["lignes"] == [cdu(a_) for a_, _b in g3]
     and FO["m3_corrige"]["lignes"] == [cdu(10 * a_) for a_, _b in g3],
     f"m3 : {dict(zip(q['gauche'], d3))} ; appariement unique ; tableaux relus")

q = Q["m4"]
a4, b4, r4, a4b, b4b, dit4 = nombres(q["enonce"])
V.vf(q, a4b * b4b == dit4)
V.ok(b4 == b4b == 10 and a4 * 10 == r4 and a4b == a4 + 1 and dit4 == r4 + 1
     and FO["m4_enonce"]["materiel"] == {"C": a4 // 10, "D": a4 % 10, "U": 0} and FO["m4_corrige"]["materiel"] == {"C": a4b // 10, "D": a4b % 10, "U": 0},
     f"m4 : {a4b} × 10 = {r4} + 10 = {a4b * 10} (pas {dit4}) ; matériel recompté")

q = Q["m5"]
n5 = nombres(q["enonce"])[0]
p5 = str(glisse(n5))
aff5 = [nombres(q["choix"][0])[-1] == int(p5), p5[1] == "7" and str(n5)[1] == "7", nombres(q["choix"][2])[-1] == int(p5),
        p5[2] == "0", p5[1] == "5"]
V.cle(q, aff5)
V.ok(FO["m5_enonce"]["materiel"] == {"C": 0, "D": n5 // 10, "U": n5 % 10} and FO["m5_corrige"]["lignes"] == [cdu(n5), cdu(10 * n5)]
     and nombres(q["choix"][2])[-1] == n5 + 10,
     f"m5 : {n5} × 10 = {p5} ; affirmations {aff5}")

# ================================================================ quiz 2
V.titre("Quiz 2 : 10 groupes et le reste")
q = Q["n1"]
G6, T6, d6, T6b, r6, T6c = nombres(q["enonce"])
V.vf(q, d6 * T6 + r6 * T6 == G6 * T6)
V.ok(d6 == 10 and T6 == T6b == T6c and r6 == G6 - 10 and groupes_ok("n1_enonce", G6, T6, False) and groupes_ok("n1_corrige", G6, T6, True),
     f"n1 : {G6} × {T6} = {10 * T6} + {r6 * T6} = {G6 * T6} ; points recomptés")

q = Q["n2"]
G7, T7, d7 = nombres(q["enonce"])
c7 = [nombres(c_)[0] for c_ in q["choix"]]
V.cle(q, [c_ == (G7 - 10) * T7 for c_ in c7])
V.ok(d7 == 10 and c7[1:] == [G7 - 10, 10 * T7, G7 - 10 + T7] and groupes_ok("n2_enonce", G7, T7, False) and groupes_ok("n2_corrige", G7, T7, True),
     f"n2 : le reste de {G7} groupes de {T7} : {G7 - 10} × {T7} = {(G7 - 10) * T7} ; pièges : le nombre de groupes, le morceau des 10, une somme")

q = Q["n3"]
a8, b8 = nombres(q["enonce"])
e8 = [nombres(e_) for e_ in q["etapes"]]
V.ok(e8 == [[a8, 10, a8 - 10], [10, b8, 10 * b8, a8 - 10, b8, (a8 - 10) * b8], [10 * b8, (a8 - 10) * b8, a8 * b8], [a8, b8, a8 * b8]]
     and FO["n3_enonce"] == {"sachets": [b8] * a8, "rangees": [10, a8 - 10]} and FO["n3_corrige"] == FO["n3_enonce"],
     f"n3 : {a8} × {b8} = {10 * b8} + {(a8 - 10) * b8} = {a8 * b8} ; sachets recomptés")

q = Q["n4"]
G9, T9, d9, T9b, p9, p9b, aj9, r9 = nombres(q["enonce"])
V.vf(q, G9 * T9 == r9)
V.ok(d9 == 10 and T9 == T9b and p9 == 10 * T9 == p9b and aj9 == G9 - 10 and r9 == p9 + aj9
     and groupes_ok("n4_enonce", G9, T9, False) and groupes_ok("n4_corrige", G9, T9, True),
     f"n4 : {G9} × {T9} = {p9} + {(G9 - 10) * T9} = {G9 * T9} ; Lou ajoute {aj9} groupes au lieu de {(G9 - 10) * T9} points : {r9}")

q = Q["n5"]
B10, F10 = nombres(q["enonce"])
V.saisies(q, sp.Integer(B10 * F10))
V.ok(q["refusees"] == [str(10 * F10), str(10 * F10 + B10 - 10), str(B10 + F10)]
     and FO["n5_enonce"] == {"boites": [F10] * B10, "rangees": [10, B10 - 10]} and FO["n5_corrige"] == FO["n5_enonce"],
     f"n5 : {B10} × {F10} = {10 * F10} + {(B10 - 10) * F10} = {B10 * F10} ; refusées : sans le reste, + {B10 - 10} groupes, la somme")

# ================================================================ données
V.titre("Données")
DON = ["Combien font $34 \\times 10$", "Quand on multiplie $61$ par $10$", "Associer chaque calcul à son résultat", "Je sais que $41 \\times 10 = 410$",
       "Cocher ce qui est vrai pour", "Pour calculer $14 \\times 3$", "On coupe $13$ groupes de $5$", "Pour calculer $12 \\times 3$ avec les deux morceaux",
       "Lou calcule $15 \\times 3$", "$13$ boîtes de $6$ feutres"]
DEJA = ["43, c’est 4 barres et 3 cubes", "52 × 10 = 520 et 80 × 10 = 800", "520 + 10 = 530", "10 × 2 = 20 et 6 × 2 = 12", "15 × 2 : 10 groupes de 2 font 20",
        "11 × 9 : 10 × 9 = 90", "Calcule 37 × 10", "Calcule 13 × 4 et 16 × 3", "Calcule 7 × 15 en séparant 15 en 10 et 5"]
controle_donnees(DON, DEJA, "9 exemples des sources : 43 × 10, 52 et 80 × 10, 53 × 10, 16 × 2, 15 × 2, 11 × 9, 37 × 10, 13 × 4 et 16 × 3, 7 × 15")
controle_nombres()
interdits_enonces({"m1_enonce": ["340"], "m2_enonce": ["610"], "m3_enonce": ["190", "910", "900"], "m4_enonce": ["420", "411"], "m5_enonce": ["570"],
                   "n1_enonce": ["42", "30", "12"], "n2_enonce": ["15", "50"], "n3_enonce": ["36", "30", "6"], "n4_enonce": ["45", "15"],
                   "n5_enonce": ["78", "60", "18"]})

# ================================================================ figures
fin_figures()
V.fin()
