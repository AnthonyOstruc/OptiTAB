# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Développer, réduire et démontrer » (5e, notion 269).

Nature des expressions recalculée (dernière opération) ; développements, factorisations, réductions et programmes
comparés avec sympy ; valeurs recalculées ; affirmations « pour tout x » prouvées par le calcul littéral ou réfutées
par un contre-exemple ; toutes les égalités et inégalités chiffrées des corrigés, des étapes, des choix justes et des
figures recalculées ; valeurs des figures relues (VALEURS) ; appariement unique ; données absentes du cours, des
exercices et de la fiche ; jamais « brevet » avant la 3e.

    python verif_quiz.py
"""
import itertools
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import sympy as sp
from sympy.parsing.sympy_parser import (convert_xor, implicit_multiplication_application, parse_expr, rationalize,
                                        standard_transformations)

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
EXO = V.QUIZ["quiz"][2]
EQ = {q_["id"]: q_ for q_ in EXO["questions"]}
BS = chr(92)
x, y, a, p, q_s, n = sp.symbols("x y a p q n")
TR = standard_transformations + (implicit_multiplication_application, convert_xor, rationalize)


def py(tex):
    s_ = tex.replace("$", "").replace("−", "-")
    for a_, b_ in ((BS + "left(", "("), (BS + "right)", ")"), (BS + "times", "*"), (BS + "div", "/"), ("{,}", "."),
                   (BS + ",", ""), (BS + "neq", "!="), (BS + "ldots", ""), ("^", "**")):
        s_ = s_.replace(a_, b_)
    return s_.strip().rstrip(".")


def val(tex):
    e_ = re.sub(r"\d+(?:\.\d+)?", lambda m_: f"Fr('{m_.group(0)}')", py(tex))
    return eval(e_, {"Fr": Fr})


def formule(s_):
    return re.search(r"\$([^$]+)\$", s_).group(1)


def nombre(s_):
    return val(formule(s_))


def relation(tex):
    morceaux = re.split(r"(!=|<|>|=)", py(tex))
    v_ = [val(m_) for m_ in morceaux[0::2]]
    ops = morceaux[1::2]
    test = {"=": lambda u, w: u == w, "<": lambda u, w: u < w, ">": lambda u, w: u > w, "!=": lambda u, w: u != w}
    return all(test[o_](v_[i], v_[i + 1]) for i, o_ in enumerate(ops))


def expr(tex):
    """Expression littérale en LaTeX → sympy développé (multiplications sous-entendues, décimaux exacts)."""
    s_ = tex.replace("$", "").replace("−", "-")
    for a_, b_ in ((BS + "left(", "("), (BS + "right)", ")"), (BS + "times", "*"), (BS + "div", "/"), ("{,}", "."), (BS + ",", "")):
        s_ = s_.replace(a_, b_)
    s_ = s_.strip().rstrip(".")
    if "=" in s_:
        s_ = s_.split("=")[-1]
    return sp.expand(parse_expr(s_, local_dict={"x": x, "y": y, "a": a, "p": p, "q": q_s, "n": n}, transformations=TR))


NATURES = {"+": "une somme", "-": "une différence", "×": "un produit", "÷": "un quotient"}


def derniere_op(tex):
    """Dernière opération effectuée (priorités) : la plus à droite des + et − hors parenthèses, sinon × ou ÷."""
    s_ = tex.replace("$", "").replace(BS + "times", "×").replace(BS + "div", "÷").replace(" ", "")
    prof, add, mul = 0, None, None
    for i, c_ in enumerate(s_):
        if c_ == "(":
            prof += 1
        elif c_ == ")":
            prof -= 1
        elif prof == 0 and c_ in "+-" and i > 0:
            add = c_
        elif prof == 0 and c_ in "×÷":
            mul = c_
    return add or mul or "×"      # produit sous-entendu : 7(2 + x), 7x


def chiffrees(texte):
    for m_ in re.findall(r"\$([^$]+)\$", texte):
        nu = re.sub(r"\\(d?frac|times|div|left|right|neq|ldots)", "", m_)
        if re.search(r"(=|<|>|neq)", m_) and py(m_)[:1] not in ("=", "<", ">", "*", "/") and not re.search(r"[a-zA-Z]", nu):
            yield m_


def pour_tout_entier(f_, bornes=range(0, 60)):
    return all(f_(k) for k in bornes)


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
                     r"expression|phrase|valeur|formule|calcul)", re.I)
V.ok(not [q_["id"] for q_ in V.QUESTIONS if rang_re.search(q_["explication"] + q_["enonce"] + " ".join(q_.get("choix", [])))],
     "aucun choix cité par son rang (les choix sont mélangés à l'affichage)")
V.ok(not [q_["id"] for q_ in V.QUESTIONS for e_ in q_.get("etapes", []) if not e_.endswith(".$")],
     "étapes d'ordre : le point final est dans la formule")
grilles = [tuple(sorted(q_["bonnes"])) for q_ in V.QUESTIONS if q_["type"] == "multi"]
V.ok(len(grilles) == len(set(grilles)), f"questions à cocher : grilles de réponses toutes différentes {grilles}")
types = {q_["type"] for q_ in V.QUESTIONS}
V.ok(types == {"qcm", "vf", "saisie", "ordre", "multi", "associer"}, f"les six types de questions sont présents {sorted(types)}")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_264.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_184.txt").read_text(encoding="utf-8")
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


def nrm(s_, dollars):
    s_ = s_.replace(BS + ",", "").replace("’", "'")
    if not dollars:
        s_ = s_.replace("$", "")
    return re.sub(r"\s+", "", s_).lower()


def dans(d_, texte):
    if re.fullmatch(r"[^\W\d_]+", d_):      # un mot seul : cherché comme mot entier
        return re.search(r"\b%s" % re.escape(d_.lower()), texte.lower()) is not None
    dol = d_.startswith("$") and d_.endswith("$")
    return nrm(d_, dol) in nrm(texte, dol)


DONNEES = [r"7(2 + x)", r"(7 + x) \div 2", r"3 \times (20 + 7)", r"7x + 21", r"16 \times 98", r"8(x + 5)", r"6y + 4 + 2y - 1",
           r"7a - a", r"3x + 8 = 7x", r"4(x + 3) - x - 12", "impairs", "tatami", "judo", r"6(x + 4) = 10x",
           r"(x + 4) + 6 + (x + 4) + 6", "échauffement", r"2x + 20"]
absentes = [d for d in DONNEES if not dans(d, enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if dans(d, tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = [r"3(x + 5)", r"2x + 3 = 5x", r"5x + 20", r"8 \times 103", r"12 \times 99", r"45 \times 7", r"2(x + 4) + 3x",
        r"4(x + 3) = 4x + 3", "jardin", r"5(x + 3) + 2x", "consécutifs"]
V.ok(all(dans(d, tout) for d in deja), f"exemples et contextes des sources relevés {[d for d in deja if not dans(d, tout)]}")
V.ok(not [d for d in deja if dans(d, enonces)],
     "aucun n'est repris (3(x + 5), 2x + 3 = 5x, 5x + 20, 8 × 103, 12 × 99, 45 × 7, 2(x + 4) + 3x, 4(x + 3) = 4x + 3, "
     "jardin, 5(x + 3) + 2x, entiers consécutifs)")

# --- égalités chiffrées
V.titre("Égalités et inégalités des corrigés et des figures")
fausses, nb = [], 0
for q_ in V.QUESTIONS:
    textes = [q_["explication"]] + q_.get("etapes", [])
    if q_["type"] == "multi":
        textes += [q_["choix"][i] for i in q_["bonnes"]]
    elif q_["type"] == "qcm":
        textes.append(q_["choix"][q_["bonne"]])
    for m_ in chiffrees(" ".join(textes)):
        nb += 1
        if not relation(m_):
            fausses.append((q_["id"], m_))
V.ok(not fausses and nb >= 35, f"les {nb} égalités et inégalités chiffrées des corrigés sont justes {fausses}")
fausses_f, nf = [], 0
for n_, tex in FIG.items():
    for m_ in chiffrees(tex):
        nf += 1
        if not relation(m_):
            fausses_f.append((n_, m_))
V.ok(not fausses_f and nf >= 25, f"les {nf} égalités et inégalités chiffrées des figures sont justes {fausses_f}")

# ================================================================ quiz 1
V.titre("Quiz 1 : somme ou produit, distributivité")
q = Q["a1"]
A1 = FM.VALEURS["a1"]
V.ok([formule(g_) for g_ in q["gauche"]] == [e_ for e_, nat, o_ in A1] and [d_.lower() for d_ in q["droite"]] == [nat for e_, nat, o_ in A1],
     "a1 : le tableau de la figure reprend les quatre expressions et leurs natures")
natures = [NATURES[derniere_op(g_)] for g_ in q["gauche"]]
V.ok(natures == [d_.lower() for d_ in q["droite"]] and len(set(natures)) == 4,
     f"a1 : natures recalculées par la dernière opération {natures}, un seul appariement")
V.ok([NATURES[o_.replace(BS + "times", "×").replace(BS + "div", "÷")] for e_, nat, o_ in A1] == natures, "a1 : la colonne « en dernier » de la figure est juste")
k2, u2, w2 = FM.VALEURS["a2"]
V.vf(Q["a2"], k2 * (u2 + w2) == k2 * u2 + k2 * w2)
V.ok(k2 * (u2 + w2) == 81, "a2 : les deux membres valent 81")
q = Q["a3"]
k3, b3_ = FM.VALEURS["a3"]
V.cle(q, [expr(c_) == k3 * x + k3 * b3_ for c_ in q["choix"]])
V.ok(len({expr(c_) for c_ in q["choix"]}) == 4 and expr(q["choix"][1]) == 7 * x + 147, "a3 : leurres 7(x + 21) = 7x + 147, 7 × 3x = 21x, 3(7x + 1)")
q = Q["a4"]
f4, g4 = FM.VALEURS["a4"]
V.saisies(q, sp.Integer(f4 * g4))
V.ok(f4 * (100 - 2) == f4 * g4 == 1568 and f4 * 100 - 2 == 1598 and f4 * 100 + f4 * 2 == 1632, "a4 : 1 600 − 32 = 1 568 ; refusées 1 598, 1 632, 1 600")
q = Q["a5"]
h5, l5 = FM.VALEURS["a5"]
V.cle(q, [expr(c_) == sp.expand(h5 * (x + l5)) for c_ in q["choix"]])
V.ok("otGreen" not in FIG["a5_enonce"] and "40" not in FIG["a5_enonce"], "a5 : la figure de l'énoncé ne donne pas l'aire")

# ================================================================ quiz 2
V.titre("Quiz 2 : réduire, tester, démontrer")
q = Q["b1"]
c1, d1, e1, f1 = FM.VALEURS["b1"]
V.cle(q, [expr(c_) == expr(r"6y + 4 + 2y - 1") for c_ in q["choix"]])
V.ok(expr(r"6y + 4 + 2y - 1") == (c1 + e1) * y + d1 - f1 and len({expr(c_) for c_ in q["choix"]}) == 4, "b1 : 8y + 3 ; leurres 11y, 8y + 5, 4y + 3")
V.vf(Q["b2"], expr("7a - a") == 6 * a)
q = Q["b3"]
B3 = FM.VALEURS["b3"]
V.cle(q, [3 * nombre(c_) + 8 == 7 * nombre(c_) for c_ in q["choix"]])
V.ok(sorted(nombre(c_) for c_ in q["choix"]) == B3, "b3 : le tableau de la figure teste les quatre valeurs proposées")
q = Q["b4"]
s4, k4, m4 = FM.VALEURS["b4"]
prog = sp.expand(k4 * (x + s4) - x - m4)
V.ok(prog == 3 * x, "b4 : le programme donne 3x, le triple")
V.ok(all(expr(e_.split(":")[1]) == prog for e_ in q["etapes"]), "b4 : chaque étape de la démonstration est égale à 3x")
V.ok(FM.B4[1:] == ["Ajouter $3$", "Multiplier par $4$", r"Soustraire le nombre\\de départ", "Soustraire $12$"], "b4 : le programme de la figure")
q = Q["b5"]
juste5 = [sp.expand(5 * p + 5 * q_s - 5 * (p + q_s)) == 0,
          pour_tout_entier(lambda k: all(((2 * k + 1) + (2 * j + 1)) % 2 == 1 for j in range(20))),
          expr("4(x + 1)") == 4 * x + 4, sp.expand(x + x - x ** 2) == 0,
          pour_tout_entier(lambda k: (3 * 2 * k) % 2 == 0)]
V.cle(q, juste5)
V.ok(FM.VALEURS["b5"] == juste5 and (3 + 5) % 2 == 0 and 3 + 3 != 3 ** 2 and 2 + 2 == 2 ** 2,
     "b5 : contre-exemples 3 + 5 = 8 et x = 3 (6 ≠ 9) ; x = 2 donne un faux ami (4 = 4)")

# ================================================================ épreuve
V.titre("Épreuve : le tatami du club de judo")
LARG, ECH = FM.VALEURS["larg"], FM.VALEURS["ech"]
aire = LARG * (x + ECH)
V.ok((LARG, ECH) == (6, 4) and expr(r"6(x + 4)") == sp.expand(aire), "contexte : 6 m de large, zone d'échauffement de 4 m ; aire 6(x + 4)")
q = EQ["x1"]
V.cle(q, [c_.lower().startswith(NATURES[derniere_op("6(x + 4)")]) for c_ in q["choix"]])
V.vf(EQ["x2"], sp.expand(aire) == expr("6x + 4"))
V.ok(sp.expand(aire) == 6 * x + 24 and aire.subs(x, 1) == 30, "x2 : 6(x + 4) = 6x + 24 ; pour x = 1 : 30 et non 10")
q = EQ["x3"]
x3 = FM.VALEURS["x3"]
V.saisies(q, aire.subs(x, x3))
V.ok(aire.subs(x, x3) == 90 and LARG * x3 + ECH == 70 and LARG + x3 + ECH == 21 and 2 * (x3 + ECH) + 2 * LARG == 42,
     "x3 : 90 m² ; refusées 70 (6 × 11 + 4), 21 (somme des longueurs), 42 (périmètre)")
q = EQ["x4"]
per = expr(r"(x + 4) + 6 + (x + 4) + 6")
V.ok(per == 2 * x + 20 == sp.expand(2 * (x + ECH) + 2 * LARG), "x4 : périmètre 2x + 20")
V.ok(all(expr(e_.split(":")[1]) == per for e_ in q["etapes"]), "x4 : chaque étape est égale au périmètre")
x5 = FM.VALEURS["x5"]
V.vf(EQ["x5"], aire.subs(x, x5) == 10 * x5)
V.ok((aire.subs(x, x5), 10 * x5) == (54, 50), "x5 : 54 et 50")
q = EQ["x6"]
x6a, x6b = FM.VALEURS["x6"]
contre = aire.subs(x, x6b) != 10 * x6b
V.ok(aire.subs(x, x6a) == 10 * x6a == 60 and contre and [int(v_) for v_ in re.findall(r"(\d+)\$", q["choix"][0])] == [1, 30, 10]
     and (aire.subs(x, x6b), 10 * x6b) == (30, 10), "x6 : vraie pour 6 (60), contre-exemple x = 1 : 30 et 10")
V.cle(q, [contre, not contre, False, False])
q = EQ["x7"]
juste7 = [sp.expand(2 * x + 20 - 22 * x) == 0, sp.expand(aire) == expr("6x + 24"),
          pour_tout_entier(lambda k: (2 * k + 20) % 2 == 0), pour_tout_entier(lambda k: (6 * k + 24) % 6 == 0),
          pour_tout_entier(lambda k: (2 * k + 20) % 4 == 0)]
V.cle(q, juste7)
V.ok(FM.VALEURS["x7"] == juste7 and 2 * 2 + 20 != 22 * 2 and (2 * 1 + 20) % 4 != 0, "x7 : contre-exemples x = 2 (24 ≠ 44) et x = 1 (22)")
q = EQ["x8"]
d8 = FM.VALEURS["x8"]
hausse = sp.expand(LARG * (x + d8 + ECH) - aire)
V.ok(hausse == 18 and not hausse.free_symbols, "x8 : 6(x + 7) − 6(x + 4) = 18, indépendant de x")
V.saisies(q, hausse)
V.ok(LARG * (d8 + ECH) == 42 and d8 * d8 == 9, "x8 : refusées 3, 42 (6 × 7), 9")

# ================================================================ figures
V.titre("Figures")
ENONCES = {"a5_enonce", "b4_enonce"}
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte"] + list(ENONCES)),
     f"{len(FIG)} figures : un corrigé par question, {len(ENONCES)} figures d'énoncé et le contexte")
V.ok({q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")} == ENONCES, "figures d'énoncé : a5 et b4")
V.ok("otGreen" not in FIG["x_contexte"] and "24" not in FIG["x_contexte"], "contexte : pas de vert, aucune aire écrite")
V.ok("$3x$" not in FIG["b4_enonce"] and "x + 3" not in FIG["b4_enonce"], "b4 : la figure de l'énoncé ne donne pas la réponse")
attendus = {"a1_corrige": ["une somme", "un produit", "une différence", "un quotient"], "a2_corrige": [r"$60 + 21 = 81$", r"$3 \times 27 = 81$"],
            "a3_corrige": [r"$= 7(x + 3)$"], "a4_corrige": [r"$16 \times 98 = 1\,600 - 32 = 1\,568$"], "a5_corrige": ["$8x$", "$40$"],
            "b1_corrige": [r"$6y + 4 + 2y - 1 = 8y + 3$"], "b2_corrige": ["$6a$"], "b3_corrige": [r"$7 \times 2 = 14$"],
            "b4_corrige": [r"$= 3x$"], "b5_corrige": [r"$3 + 5 = 8$"], "x1_corrige": [r"\textbf{produit}"],
            "x2_corrige": [r"$6(x + 4) = 6x + 24$"], "x3_corrige": [r"6 \times 15 = 90"], "x4_corrige": [r"$P = 2x + 20$"],
            "x5_corrige": [r"$54 \neq 50$"], "x6_corrige": [r"$10 \times 1 = 10$", r"$6 \times 5 = 30$"], "x7_corrige": [r"$x = 1$ : $22$"],
            "x8_corrige": [r"$6 \times 3 = 18$"]}
manque = [(n_, t) for n_, ts in attendus.items() for t in ts if t not in FIG[n_]]
V.ok(not manque, f"valeurs écrites dans les figures {manque}")

V.fin()
