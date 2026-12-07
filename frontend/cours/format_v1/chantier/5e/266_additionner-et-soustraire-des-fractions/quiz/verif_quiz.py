# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Additionner et soustraire des fractions » (5e, notion 266).

Sommes, différences, entiers écrits en fractions, simplifications, parts restantes et quantités recalculées en
fractions exactes ; toutes les égalités et inégalités chiffrées des corrigés et des étapes recalculées ; valeurs des
figures relues (VALEURS) ; appariement unique ; données absentes du cours, des exercices et de la fiche ; jamais
« brevet » avant la 3e.

    python verif_quiz.py
"""
import itertools
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
EXO = V.QUIZ["quiz"][2]
EQ = {q_["id"]: q_ for q_ in EXO["questions"]}
BS = chr(92)


def py(tex):
    s_ = tex.replace("$", "").replace("−", "-")
    for a_, b_ in ((BS + "left(", "("), (BS + "right)", ")"), (BS + "times", "*"), (BS + "div", "/"), ("{,}", "."),
                   (BS + ",", ""), (BS + "neq", "!="), (BS + "ldots", "")):
        s_ = s_.replace(a_, b_)
    while re.search(r"\\[dt]?frac", s_):
        s_ = re.sub(r"\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", s_)
    return s_.strip().rstrip(".")


def val(tex):
    e_ = re.sub(r"\d+(?:\.\d+)?", lambda m_: f"Fr('{m_.group(0)}')", py(tex))
    return eval(e_, {"Fr": Fr})


def formule(s_):
    return re.search(r"\$([^$]+)\$", s_).group(1)


def nombre(s_):
    return val(formule(s_))


def relation(tex):
    """« a < b = c » : True si chaque relation de la chaîne est juste."""
    morceaux = re.split(r"(!=|<|>|=)", py(tex))
    v_ = [val(m_) for m_ in morceaux[0::2]]
    ops = morceaux[1::2]
    test = {"=": lambda x, y: x == y, "<": lambda x, y: x < y, ">": lambda x, y: x > y, "!=": lambda x, y: x != y}
    return all(test[o_](v_[i], v_[i + 1]) for i, o_ in enumerate(ops))


def op(a, s, b):
    return a + b if s == "+" else a - b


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
                     r"expression|phrase|valeur|fraction|calcul)", re.I)
V.ok(not [q_["id"] for q_ in V.QUESTIONS if rang_re.search(q_["explication"] + q_["enonce"] + " ".join(q_.get("choix", [])))],
     "aucun choix cité par son rang (les choix sont mélangés à l'affichage)")
V.ok(not [q_["id"] for q_ in V.QUESTIONS for e_ in q_.get("etapes", []) if not e_.endswith(".$")],
     "étapes d'ordre : le point final est dans la formule")
grilles = [tuple(sorted(q_["bonnes"])) for q_ in V.QUESTIONS if q_["type"] == "multi"]
V.ok(len(grilles) == len(set(grilles)), f"questions à cocher : grilles de réponses toutes différentes {grilles}")
types = {q_["type"] for q_ in V.QUESTIONS}
V.ok(types == {"qcm", "vf", "saisie", "ordre", "multi", "associer"}, f"les six types de questions sont présents {sorted(types)}")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_261.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_181.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV")
P4 = V.QUIZ["parties"]
V.ok(len(P4) == 4 and all(f"## {r_}. {p_}" in cours for r_, p_ in zip(romains, P4)) and "## V." not in cours,
     "parties = titres du cours (I à IV)")
QZ = V.QUIZ["quiz"][:2]
V.ok(len(V.QUIZ["quiz"]) == 3 and [bl["parties"] for bl in QZ] == [P4[0:2], P4[2:4]],
     "5e : 2 quiz de cours (2 + 2 parties) puis l'épreuve")
V.ok([bl["duree"] for bl in QZ] == [6, 6], "durées : 6 min par quiz")
for bl in QZ:
    V.ok([q_["niveau"][0] for q_ in bl["questions"]] == list("DDEEA"), f"« {bl['titre']} » : niveaux D, D, E, E, A")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == P4, "l'épreuve porte sur les quatre parties")
ordre_p = [P4.index(q_["partie"]) for q_ in EXO["questions"]]
V.ok(len(EXO["questions"]) == 8 and set(ordre_p) == set(range(4)) and ordre_p == sorted(ordre_p),
     f"l'épreuve a 8 questions qui suivent l'ordre du cours et couvrent les quatre parties {ordre_p}")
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
DONNEES = [r"$\dfrac{5}{9} + \dfrac{2}{9}$", r"$1 - \dfrac{5}{8}$", r"$3 + \dfrac{2}{7}$", r"$\dfrac{8}{15} + \dfrac{1}{5}$",
           r"$\dfrac{5}{6} + \dfrac{1}{12}$", r"$\dfrac{2}{3} - \dfrac{1}{9}$", r"$\dfrac{3}{10} + \dfrac{3}{5}$",
           r"$\dfrac{7}{8} - \dfrac{1}{4}$", r"$\dfrac{4}{7} + \dfrac{3}{14}$", r"$\dfrac{5}{12} + \dfrac{4}{12}$",
           r"$\dfrac{11}{10} - \dfrac{3}{10}$", r"$\dfrac{7}{9} - \dfrac{4}{9}$", r"$\dfrac{9}{16} - \dfrac{1}{16}$",
           r"$\dfrac{3}{11} + \dfrac{5}{11}$", r"$\dfrac{7}{12} + \dfrac{1}{6}$", "Malik", "Sofia", "tablette", "triathlon",
           r"$32$ km", r"$\dfrac{1}{16}$", "fresque", "Nils", "panneaux", r"$32$ m²", r"$\dfrac{3}{16}$", r"$\dfrac{3}{4} + \dfrac{5}{16}$",
           r"$96$ €", "pinceaux"]
nrm = lambda s_: re.sub(r"\s+", "", s_.replace(BS + ",", "").replace("’", "'").replace("$", "")  # noqa: E731
                        .replace(BS + "dfrac", BS + "frac").replace(BS + "tfrac", BS + "frac"))
absentes = [d for d in DONNEES if nrm(d) not in nrm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if nrm(d).lower() in nrm(tout).lower()]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = [r"$\dfrac{3}{8} + \dfrac{2}{8}$", r"$1 - \dfrac{4}{9}$", r"$2 + \dfrac{3}{5}$", r"$\dfrac{7}{10} + \dfrac{4}{5}$",
        r"$\dfrac{5}{6} - \dfrac{7}{12}$", r"$\dfrac{1}{4} + \dfrac{3}{8}$", r"$\dfrac{9}{8} = 1 + \dfrac{1}{8}$", "gâteau", "terrain",
        "réservoir", "bouteille", "randonnée"]
V.ok(all(nrm(d).lower() in nrm(tout).lower() for d in deja), "exemples et contextes des sources relevés")
V.ok(not [d for d in deja if nrm(d).lower() in nrm(enonces).lower()],
     "aucun n'est repris (3/8 + 2/8, 1 − 4/9, 2 + 3/5, 7/10 + 4/5, 5/6 − 7/12, 1/4 + 3/8, 9/8, gâteau, terrain, réservoir, bouteille, randonnée)")

# --- toutes les égalités et inégalités chiffrées des corrigés, des étapes et des choix justes
V.titre("Égalités et inégalités des corrigés")
fausses, nb = [], 0
for q_ in V.QUESTIONS:
    textes = [q_["explication"]] + q_.get("etapes", [])
    if q_["type"] == "multi":
        textes += [q_["choix"][i] for i in q_["bonnes"]]
    elif q_["type"] == "qcm":
        textes.append(q_["choix"][q_["bonne"]])
    for m_ in re.findall(r"\$([^$]+)\$", " ".join(textes)):
        nu = re.sub(r"\\(d?frac|times|div|left|right|neq|ldots)", "", m_)
        if re.search(r"(=|<|>|neq)", m_) and m_.strip() not in ("=", "<", ">") and not re.search(r"[a-zA-Z]", nu):
            nb += 1
            if not relation(m_):
                fausses.append((q_["id"], m_))
V.ok(not fausses and nb >= 60, f"les {nb} égalités et inégalités chiffrées des corrigés sont justes {fausses}")

# ================================================================ quiz 1
V.titre("Quiz 1 : même dénominateur, dénominateur multiple")
q = Q["a1"]
a, b, n = FM.VALEURS["a1"]
V.cle(q, [nombre(c_) == Fr(a + b, n) for c_ in q["choix"]])
V.ok(len({nombre(c_) for c_ in q["choix"]}) == 4 and nombre(q["choix"][1]) == Fr(a + b, 2 * n),
     "a1 : 5/9 + 2/9 = 7/9 (figure) ; leurres 7/18 (dénominateurs additionnés), 10/81, 3/9")
a, n = FM.VALEURS["a2"]
V.vf(Q["a2"], 1 - Fr(a, n) == Fr(3, 8))
V.ok((a, n) == (5, 8), "a2 : figure 8/8 − 5/8")
q = Q["a3"]
e, a, n = FM.VALEURS["a3"]
V.saisies(q, sp.Integer(e) + sp.Rational(a, n))
V.ok((e, a, n) == (3, 2, 7) and Fr(e * n + a, n) == Fr(23, 7) and Fr(e + a, n) == Fr(5, 7),
     "a3 : 3 = 21/7 et 21/7 + 2/7 = 23/7 ; refusées 5/7 ((3 + 2)/7), 6/7, 5/10")
q = Q["a4"]
a, n, b, m = FM.VALEURS["a4"]
V.ok(len(q["etapes"]) == 4 and all(relation(formule(e_)) for e_ in q["etapes"]), "a4 : les quatre étapes sont justes")
V.ok(Fr(a, n) + Fr(b, m) == Fr(11, 15) and n % m == 0 and Fr(a + b, n + m) == Fr(9, 20), "a4 : 8/15 + 1/5 = 11/15 ; erreur 9/20")
q = Q["a5"]
A5 = FM.VALEURS["a5"]
V.ok([r"$%s %s %s = %s$" % (r"\dfrac{%d}{%d}" % (x[0], x[1]), x[4], r"\dfrac{%d}{%d}" % (x[2], x[3]), r"\dfrac{%d}{%d}" % x[5])
      for x in A5] == q["choix"], "a5 : le tableau reprend les cinq calculs proposés")
V.cle(q, [op(Fr(x[0], x[1]), x[4], Fr(x[2], x[3])) == Fr(*x[5]) for x in A5])
V.ok(all(max(x[1], x[3]) % min(x[1], x[3]) == 0 for x in A5), "a5 : dans chaque calcul, un dénominateur est multiple de l'autre")
V.ok(Fr(2 - 1, 9 - 3) == Fr(1, 6) and Fr(4 + 3, 7 + 14) == Fr(7, 21), "a5 : les deux calculs faux viennent d'opérations sur les dénominateurs")

# ================================================================ quiz 2
V.titre("Quiz 2 : simplifier, contrôler, partager")
q = Q["b1"]
B1 = FM.VALEURS["b1"]
G = [op(Fr(a, n), s, Fr(b, n)) for a, b, n, s in B1]
D = [nombre(d_) for d_ in q["droite"]]
V.ok([tuple(int(x_) for x_ in re.findall(r"\d+", g_)) for g_ in q["gauche"]] == [(a, n, b, n) for a, b, n, s in B1],
     "b1 : le tableau reprend les quatre calculs")
V.ok(G == D and len(set(D)) == 4 and sum(all(D[p_[i]] == G[i] for i in range(4)) for p_ in itertools.permutations(range(4))) == 1,
     "b1 : résultats 3/4, 4/5, 1/3, 1/2, un seul appariement possible")
V.ok(all(formule(d_) == r"\dfrac{%d}{%d}" % (g_.numerator, g_.denominator) for d_, g_ in zip(q["droite"], G)),
     "b1 : les résultats proposés sont irréductibles")
a, b, n = FM.VALEURS["b2"]
V.vf(Q["b2"], Fr(a, n) + Fr(b, n) == Fr(a + b, 2 * n))
V.ok(Fr(a + b, 2 * n) == Fr(4, 11) < Fr(b, n), "b2 : 8/22 = 4/11 < 5/11 : contrôle de vraisemblance")
q = Q["b3"]
a, n, b, m = FM.VALEURS["b3"]
V.saisies(q, sp.Rational(a, n) + sp.Rational(b, m))
V.ok(Fr(a, n) + Fr(b, m) == Fr(3, 4) and Fr(a + b, n + m) == Fr(8, 18) and Fr(a + b, n) == Fr(8, 12),
     "b3 : 7/12 + 2/12 = 9/12 = 3/4 ; refusées 8/18, 8/12 (= 2/3, numérateur non multiplié)")
q = Q["b4"]
fm, fs = FM.VALEURS["b4"]
V.cle(q, [nombre(c_) == 1 - fm - fs for c_ in q["choix"]])
V.ok((fm, fs) == (Fr(1, 6), Fr(5, 12)) and 1 - Fr(6, 12) == Fr(1, 2) and 1 - Fr(6, 18) == Fr(12, 18),
     "b4 : reste 5/12 ; leurres 7/12 (part mangée), 1/2 et 12/18 (sommes fausses)")
V.ok("otGreen" not in FIG["b4_enonce"] and "frac" not in FIG["b4_enonce"], "b4 : la figure de l'énoncé ne donne pas la réponse")
q = Q["b5"]
d, fn, fv = FM.VALEURS["b5"]
fc = 1 - fn - fv
V.ok((d, fn, fv) == (32, Fr(1, 16), Fr(5, 8)) and fc == Fr(5, 16) and (d * fn, d * fv, d * fc) == (2, 20, 10),
     "b5 : nage 2 km, vélo 20 km, course 10 km")
V.cle(q, [fn + fv == Fr(11, 16), fc == Fr(5, 16), d * fc == 5, d * fv == 20, fn + fv == Fr(6, 24)])

# ================================================================ épreuve
V.titre("Épreuve : la fresque de Nils")
F = FM.VALEURS["fresque"]
AIRE = FM.VALEURS["aire"]
lu, ma, me = Fr(F["lundi"], 16), Fr(F["mardi"], 16), Fr(F["mercredi"], 16)
V.ok((F, AIRE) == ({"lundi": 3, "mardi": 5, "mercredi": 4}, 32) and me == Fr(1, 4), "fresque : 16 panneaux, 32 m² ; lundi 3, mardi 5, mercredi 4 = 1/4")
q = EQ["x1"]
V.cle(q, [nombre(c_) == lu + ma and formule(c_) == r"\dfrac{8}{16}" for c_ in q["choix"]])
V.ok(Fr(3 + 5, 32) == Fr(8, 32) and Fr(3 * 5, 16) == Fr(15, 16), "x1 : leurres 8/32 (dénominateurs additionnés), 15/16 (numérateurs multipliés), 2/16")
V.vf(EQ["x2"], ma - lu == Fr(2, 16))
q = EQ["x3"]
V.saisies(q, sp.Rational(F["lundi"] + F["mardi"] + F["mercredi"], 16))
V.ok(lu + ma + me == Fr(12, 16) and Fr(8 + 1, 16 + 4) == Fr(9, 20) and Fr(8 + 1, 16) == Fr(9, 16),
     "x3 : 12/16 ; refusées 9/20, 9/16 (1/4 écrit 1/16), 4/16 (mercredi seul)")
V.vf(EQ["x4"], Fr(12, 16).denominator == 16)
V.ok(Fr(12, 16) == Fr(3, 4) and 16 % 12 != 0, "x4 : 12/16 = 3/4 bien que 16 ne soit pas un multiple de 12")
q = EQ["x5"]
x5 = FM.VALEURS["x5"]
tot5 = Fr(3, 4) + x5
V.cle(q, [val(formule(c_).split("=")[0]) == tot5 and "impossible" in c_ for c_ in q["choix"]])
V.ok(x5 == Fr(5, 16) and tot5 == Fr(17, 16) == 1 + Fr(1, 16) and tot5 > 1 and Fr(3 + 5, 4 + 16) == Fr(8, 20) and Fr(3 + 5, 16) == Fr(8, 16),
     "x5 : 17/16 = 1 + 1/16 > 1 ; leurres 8/20 et 8/16")
q = EQ["x6"]
pa = Fr(AIRE, 16)
reste = 1 - lu - ma - me
V.ok(pa == 2 and reste == Fr(1, 4), "x6 : panneau de 2 m², reste 1/4")
V.cle(q, [reste == Fr(1, 4), lu * AIRE == 3, ma * AIRE == 10, reste * AIRE == 4, (lu + ma) * AIRE == 16])
V.ok((lu * AIRE, ma * AIRE, me * AIRE, reste * AIRE) == (6, 10, 8, 8) and (lu + ma + me + reste) * AIRE == AIRE,
     "x6 : 6 + 10 + 8 + 8 = 32 m²")
q = EQ["x7"]
V.saisies(q, sp.Rational(1, 4) / 2)
V.ok(reste - reste / 2 == Fr(1, 8) == Fr(2, 16) and Fr(3, 4) + Fr(1, 2) == Fr(5, 4) > 1,
     "x7 : la moitié du reste : il reste 1/8 ; refusées 1/4, 1/2, 5/4 (demi ajouté à la fresque entière)")
q = EQ["x8"]
s8, fp, fq = FM.VALEURS["x8"]
r8 = s8 * (1 - fp - fq)
V.cle(q, [nombre(c_) == r8 for c_ in q["choix"]])
V.ok((s8, fp, fq, r8) == (96, Fr(5, 8), Fr(1, 4), 12) and s8 * fp == 60 and s8 * fq == 24 and s8 - s8 * fp == 36
     and s8 - s8 / 8 == 84, "x8 : reste 12 € ; leurres 84 (dépensé), 36 (pinceaux oubliés), 24 (pinceaux)")

# ================================================================ figures
V.titre("Figures")
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte", "b4_enonce"]),
     f"{len(FIG)} figures : un corrigé par question, une figure d'énoncé et le contexte")
V.ok({q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")} == {"b4_enonce"}, "figure d'énoncé : b4")
V.ok("otGreen" not in FIG["x_contexte"] and "frac" not in FIG["x_contexte"], "contexte : aucune part peinte, pas de vert")
attendus = {"a1_corrige": [r"\dfrac{7}{9}"], "a2_corrige": [r"\dfrac{3}{8}"], "a3_corrige": [r"\dfrac{23}{7}", r"\dfrac{21}{7}"],
            "a4_corrige": [r"\dfrac{11}{15}", r"\dfrac{3}{15}"], "a5_corrige": [r"\dfrac{5}{9}", r"\dfrac{11}{14}"],
            "b1_corrige": [r"\dfrac{3}{4}", r"\dfrac{4}{5}", r"\dfrac{1}{3}", r"\dfrac{1}{2}"], "b2_corrige": [r"\dfrac{8}{11}", r"\dfrac{4}{11}"],
            "b3_corrige": [r"\dfrac{9}{12} = \dfrac{3}{4}"], "b4_corrige": [r"\dfrac{5}{12}"], "b5_corrige": ["$20$ km", "$10$ km", "$2$ km"],
            "x1_corrige": [r"\dfrac{8}{16}"], "x2_corrige": [r"\dfrac{2}{16}"], "x3_corrige": [r"\dfrac{12}{16}"],
            "x4_corrige": [r"\dfrac{3}{4}"], "x5_corrige": [r"\dfrac{17}{16} = 1 + \dfrac{1}{16}"],
            "x6_corrige": ["$6$ m²", "$10$ m²", "$8$ m²"], "x7_corrige": [r"\dfrac{1}{8}"], "x8_corrige": ["$12$ €", "$60$ €", "$24$ €"]}
manque = [(n_, t) for n_, ts in attendus.items() for t in ts if t not in FIG[n_]]
V.ok(not manque, f"valeurs écrites dans les figures {manque}")

V.fin()
