# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Multiples, diviseurs et partages » (5e, notion 262).

Divisions euclidiennes (quotient, reste plus petit que le diviseur), diviseurs, critères de divisibilité, nombres
premiers, diviseurs et multiples communs recalculés par le programme (sympy) ; égalités chiffrées des corrigés
recalculées ; valeurs des figures relues (VALEURS) ; appariements uniques ; données absentes du cours, des exercices
et de la fiche ; jamais « brevet » avant la 3e.

    python verif_quiz.py
"""
import itertools
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import sympy as sp
from sympy import divisors, isprime

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
EXO = V.QUIZ["quiz"][2]
EQ = {q_["id"]: q_ for q_ in EXO["questions"]}
BS = chr(92)


def py(tex):
    s_ = tex.replace("$", "").replace("−", "-")
    for a_, b_ in ((BS + "times", "*"), (BS + "div", "/"), ("{,}", "."), (BS + ",", "")):
        s_ = s_.replace(a_, b_)
    return s_.strip().rstrip(".")


def val(tex):
    e_ = re.sub(r"\d+(?:\.\d+)?", lambda m_: f"Fr('{m_.group(0)}')", py(tex))
    return eval(e_, {"Fr": Fr})


def euclide(tex):
    """« $a = b \\times q + r$ » → (a, b, q, r, juste, euclidienne)."""
    m_ = re.fullmatch(r"\$?(\d+) = (\d+) \\times (\d+) ([+-]) (\d+)\$?", tex.strip())
    a_, b_, q_, s_, r_ = int(m_.group(1)), int(m_.group(2)), int(m_.group(3)), m_.group(4), int(m_.group(5))
    r_ = r_ if s_ == "+" else -r_
    return a_, b_, q_, r_, a_ == b_ * q_ + r_, 0 <= r_ < b_


def entier(s_):
    return int(re.search(r"\$(\d+)\$", s_).group(1))


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q_["explication"] for q_ in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q_["explication"]) and "\n2. **" in q_["explication"] and "\n3. **" in q_["explication"]
         for q_ in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure)" in q_["explication"] for q_ in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all(q_.get("figure_corrige") in FIG for q_ in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
V.ok(all("::: resultat\nVraies : " in q_["explication"] for q_ in V.QUESTIONS if q_["type"] == "multi"),
     "questions à cocher : le résultat nomme les affirmations vraies par leur contenu (« Vraies : … »)")
rang_re = re.compile(r"(la|le) (1re|1er|2e|3e|4e|5e)( |,|\.)|choix [A-E]\b|(première|deuxième|seconde|troisième|"
                     r"quatrième|cinquième|dernière) (affirmation|proposition|réponse|égalité|écriture|ligne|"
                     r"expression|phrase|valeur)", re.I)
V.ok(not [q_["id"] for q_ in V.QUESTIONS if rang_re.search(q_["explication"] + q_["enonce"] + " ".join(q_.get("choix", [])))],
     "aucun choix cité par son rang (les choix sont mélangés à l'affichage)")
V.ok(not [q_["id"] for q_ in V.QUESTIONS for e_ in q_.get("etapes", []) if not e_.endswith(".$")],
     "étapes d'ordre : le point final est dans la formule")
grilles = [tuple(sorted(q_["bonnes"])) for q_ in V.QUESTIONS if q_["type"] == "multi"]
V.ok(len(grilles) == len(set(grilles)), f"questions à cocher : grilles de réponses toutes différentes {grilles}")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_257.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_177.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V")
P5 = V.QUIZ["parties"]
V.ok(len(P5) == 5 and all(f"## {r_}. {p_}" in cours for r_, p_ in zip(romains, P5)) and "## VI." not in cours,
     "parties = titres du cours (I à V)")
QZ = V.QUIZ["quiz"][:2]
V.ok(len(V.QUIZ["quiz"]) == 3 and [bl["parties"] for bl in QZ] == [P5[0:2], P5[2:5]],
     "5e : 2 quiz de cours (2 + 3 parties) puis l'épreuve")
V.ok([bl["duree"] for bl in QZ] == [6, 6], "durées : 6 min par quiz")
for bl in QZ:
    V.ok([q_["niveau"][0] for q_ in bl["questions"]] == list("DDEEA"), f"« {bl['titre']} » : niveaux D, D, E, E, A")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == P5, "l'épreuve porte sur les cinq parties")
ordre_p = [P5.index(q_["partie"]) for q_ in EXO["questions"]]
V.ok(len(EXO["questions"]) == 8 and set(ordre_p) == set(range(5)) and ordre_p == sorted(ordre_p),
     f"l'épreuve a 8 questions qui suivent l'ordre du cours et couvrent les cinq parties {ordre_p}")
V.ok([q_["niveau"][0] for q_ in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] == 25 and EXO.get("contexte_figure") == "x_contexte", "épreuve : 25 min, figure de contexte")
V.ok("{" not in EXO["titre"] and "$" not in EXO["titre"], "titre de l'épreuve en texte simple")
vfs = [q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf"]
V.ok(vfs.count(True) == 2 and vfs.count(False) == 2, f"vrai-faux : 2 vrais et 2 faux ({vfs})")
tout_quiz = " ".join(str(v_) for q_ in V.QUESTIONS for v_ in q_.values()) + EXO["contexte"] + EXO["titre"] + EXO["intro"] + \
    " ".join(bl["titre"] + bl["intro"] for bl in QZ)
V.ok("brevet" not in tout_quiz.lower(), "jamais « brevet » avant la 3e")

# --- données absentes des sources
enonces = " ".join(q_["enonce"] + " " + " ".join(q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", []) + q_.get("etapes", []))
                   for q_ in V.QUESTIONS) + " " + EXO["contexte"]
DONNEES = [r"$59$ crayons", r"pots de $8$", r"$78$", r"$317$", r"diviseurs de $40$", r"$108 = 12 \times 9$", r"$216$",
           r"$83$", r"52\square6", r"$69$", r"$61$", r"$67$", r"$73$", r"$45$ tulipes", r"$75$ roses", r"$154$",
           r"$90$ bouteilles", r"$132$", r"$39$", r"$33$", r"$53$", r"$65$", r"toutes les $18$ min", "basket", "Lina", "dossard"]
nrm = lambda s_: re.sub(r"\s+", "", s_.replace(BS + ",", "").replace("’", "'"))  # noqa: E731
absentes = [d for d in DONNEES if nrm(d) not in nrm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if nrm(d).lower() in nrm(tout).lower()]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = [r"$158$", r"$347$", r"$84$", r"$126$", r"$91$", r"$97$", r"$38$ œufs", r"diviseurs de $36$", r"$1\,548$"]
V.ok(all(nrm(d) in nrm(tout) for d in deja) and not [d for d in deja if nrm(d) in nrm(enonces)],
     "exemples relevés dans les sources (158, 347, 84 et 126, 91, 97, 38 œufs, diviseurs de 36, 1 548) : aucun n'est repris")

# --- toutes les égalités chiffrées des corrigés
V.titre("Égalités des corrigés")
fausses, nb = [], 0
for q_ in V.QUESTIONS:
    for m_ in re.findall(r"\$([^$]+)\$", q_["explication"] + " ".join(q_.get("etapes", []))):
        if "=" in m_ and not re.search(r"[a-zA-Z<>]", m_.replace(BS + "times", "").replace(BS + "div", "").replace(BS + "leqslant", "")):
            membres = [val(x_) for x_ in py(m_.replace(BS + "leqslant", "=")).split("=")]
            nb += 1
            if len(set(membres)) != 1:
                fausses.append((q_["id"], m_))
V.ok(not fausses and nb >= 30, f"les {nb} égalités chiffrées des corrigés sont justes {fausses}")
V.ok(5 * 30 <= 154 < 5 * 31, "x1 : encadrement 150 ≤ 154 < 155 du corrigé")

# ================================================================ quiz 1
V.titre("Quiz 1 : division euclidienne, multiples et diviseurs")
q = Q["a1"]
E = [euclide(c_) for c_ in q["choix"]]
V.cle(q, [e_[4] and e_[5] and e_[1] == 8 and e_[0] == 59 for e_ in E])
V.ok(divmod(59, 8) == (7, 3) and all(e_[4] for e_ in E) and FM.VALEURS["a1"] == (59, 7, 3),
     "a1 : 59 = 8 × 7 + 3 ; les leurres sont des égalités justes mais pas la division euclidienne par 8")
V.vf(Q["a2"], 78 % 6 == 0)
V.ok(78 == 6 * 13, "a2 : 78 = 6 × 13")
q = Q["a3"]
V.saisies(q, sp.Integer(317 % 8))
V.ok(divmod(317, 8) == (39, 5) and Fr(317, 8) == Fr("39.625") and 317 == 8 * 38 + 13, "a3 : 317 = 8 × 39 + 5 ; refusées 39, 13 (8 × 38 + 13), 39,625")
q = Q["a4"]
V.ok(FM.VALEURS["a4"] == list(divisors(40)) and [int(x_) for x_ in re.findall(r"\$(\d+)", q["etapes"][-1])[1:]] == list(divisors(40)),
     "a4 : diviseurs de 40 = 1, 2, 4, 5, 8, 10, 20, 40 (étape finale et figure)")
V.ok(40 % 3 and 40 % 6 and 40 % 7 and 40 == 5 * 8 == 4 * 10 == 2 * 20, "a4 : 3, 6, 7 ne divisent pas 40 ; paires justes")
q = Q["a5"]
V.cle(q, [108 % 12 == 0, 12 % 108 == 0, 108 % 9 == 0, 216 % 108 == 0, 108 % 5 == 0])
V.ok(FM.VALEURS["a5"] == (108, 216, (21, 3)), "a5 : figure 12 × 9 = 108, 216 = 108 × 2, 108 = 5 × 21 + 3")

# ================================================================ quiz 2
V.titre("Quiz 2 : critères, nombres premiers, partages")
q = Q["b1"]


def critere(texte, n_):
    s_ = str(n_)
    if "deux derniers" in texte:
        return int(s_[-2:]) % 4 == 0
    if "somme" in texte:
        return sum(map(int, s_)) % 9 == 0
    if "$0$ ou $5$" in texte:
        return s_[-1] in "05"
    return s_[-1] == "0"


div_g = [entier(g_) for g_ in q["gauche"]]
ok_crit = [all(critere(d_, n_) == (n_ % k_ == 0) for n_ in range(1, 3000)) for d_, k_ in zip(q["droite"], div_g)]
V.ok(all(ok_crit), "b1 : chaque critère associé reconnaît exactement les multiples (testé de 1 à 2 999)")
appl = [[all(critere(q["droite"][j], n_) == (n_ % div_g[i] == 0) for n_ in range(1, 3000)) for j in range(4)] for i in range(4)]
V.ok(sum(all(appl[i][p[i]] for i in range(4)) for p in itertools.permutations(range(4))) == 1, "b1 : un seul appariement possible")
V.ok(FM.VALEURS["b1"] == (0, 0, 0, 0, 16, 18), "b1 : exemples de la figure (2 316, 4 743, 1 265, 3 870) bien divisibles")
V.vf(Q["b2"], isprime(83))
V.ok(FM.VALEURS["b2"] == (1, 2, 3, (11, 6)) and 81 == 9 * 9, "b2 : 83 impair, 83 = 3 × 27 + 2, 83 = 7 × 11 + 6 ; leurre 81")
q = Q["b3"]
V.saisies(q, sp.Integer(FM.VALEURS["b3"][0]))
V.ok(FM.VALEURS["b3"] == [5] and 5256 == 9 * 584 and 5 + 2 + 6 == 13, "b3 : seul le chiffre 5 convient ; 5 256 = 9 × 584")
q = Q["b4"]
V.cle(q, [not isprime(entier(c_)) for c_ in q["choix"]])
V.ok(69 == 3 * 23 and FM.VALEURS["b4"] == [61, 67, 73] and all(n_ % 7 for n_ in (61, 67, 73)), "b4 : 69 = 3 × 23 ; 61, 67, 73 premiers")
q = Q["b5"]
com = sorted(set(divisors(45)) & set(divisors(75)))
V.cle(q, [45 % 10 == 0 and 75 % 10 == 0, 5 in com, max(com) == 15, (45 // 5, 75 // 5) == (15, 9), (45 // 15, 75 // 15) == (3, 5)])
V.ok(com == [1, 3, 5, 15] and FM.VALEURS["b5"][2] == com and math.gcd(45, 75) == 15, "b5 : diviseurs communs 1, 3, 5, 15 (figure)")

# ================================================================ épreuve
V.titre("Épreuve : le tournoi de basket de Lina")
q = EQ["x1"]
E = [euclide(c_) for c_ in q["choix"]]
V.cle(q, [e_[4] and e_[5] and e_[1] == 5 and e_[0] == 154 for e_ in E])
V.ok(divmod(154, 5) == (30, 4) and all(e_[4] for e_ in E), "x1 : 154 = 5 × 30 + 4 ; leurres justes mais non euclidiens par 5")
V.vf(EQ["x2"], 154 % 8 == 0)
V.ok(divmod(154, 8) == (19, 2), "x2 : 154 = 8 × 19 + 2")
q = EQ["x3"]
V.saisies(q, sp.Integer(len(divisors(90))))
V.ok(FM.VALEURS["x3"] == ([(1, 90), (2, 45), (3, 30), (5, 18), (6, 15), (9, 10)], 12) and all(90 % k_ for k_ in (4, 7, 8)),
     "x3 : 6 paires, 12 diviseurs ; 4, 7, 8 ne divisent pas 90")
q = EQ["x4"]
V.cle(q, [132 % entier(c_) == 0 for c_ in q["choix"]])
V.ok(FM.VALEURS["x4"] == [4] and 132 == 4 * 33, "x4 : 132 = 4 × 33, seul diviseur parmi 4, 5, 9, 10")
V.vf(EQ["x5"], isprime(39))
V.ok(FM.VALEURS["x5"] == [1, 3, 13, 39], "x5 : diviseurs de 39 = 1, 3, 13, 39 (figure)")
q = EQ["x6"]
V.cle(q, [isprime(1), isprime(53), isprime(33), all(p_ % 2 for p_ in sp.primerange(3, 10000)), 65 == 5 * 13 and not isprime(65)])
V.ok(FM.VALEURS["x6"] == {1: [1], 33: [1, 3, 11, 33], 53: [1, 53], 65: [1, 5, 13, 65]}, "x6 : diviseurs des dossards (figure)")
q = EQ["x7"]
G = math.gcd(90, 132)
V.cle(q, [entier(c_) == G for c_ in q["choix"]])
V.ok(G == 6 and FM.VALEURS["x7"][2] == [1, 2, 3, 6] and (90 // 6, 132 // 6) == (15, 22) and 132 % 12 == 0 and 90 % 12 == 6
     and 90 % 18 == 0 and 132 % 18, "x7 : 6 sacs de 15 bouteilles et 22 barres ; 12 et 18 ne divisent qu'un des deux nombres")
q = EQ["x8"]
L8 = math.lcm(12, 18)
V.saisies(q, sp.Integer(L8))
V.ok(L8 == 36 and FM.VALEURS["x8"] == [36, 72] and 30 % 12 and 30 % 18 and math.gcd(12, 18) == 6 and 12 * 18 == 216,
     "x8 : 36 min (14 h 36) ; refusées 30 (somme), 216 (produit), 6 (diviseur commun)")

# ================================================================ figures
V.titre("Figures")
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte"]),
     f"{len(FIG)} figures : un corrigé par question et le contexte")
attendus = {"a1_corrige": [r"$59 = 8 \times 7 + 3$"], "a2_corrige": [r"$78 = 6 \times 13 + 0$"],
            "a3_corrige": [r"$317 = 8 \times 39 + 5$"], "x1_corrige": [r"$154 = 5 \times 30 + 4$"],
            "x2_corrige": [r"$154 = 8 \times 19 + 2$"], "x7_corrige": [r"$132 \div 6 = 22$"],
            "x8_corrige": ["14 h 36", "15 h 12"], "x_contexte": ["$154$", "$90$", "$132$", "Lina"]}
manque = [(n_, t) for n_, ts in attendus.items() for t in ts if t not in FIG[n_]]
V.ok(not manque, f"valeurs écrites dans les figures {manque}")
V.ok(all(t not in FIG["x_contexte"] for t in ("$30$", "$36", "$6$", "otGreenDark")), "contexte : aucune réponse, pas de vert")

V.fin()
