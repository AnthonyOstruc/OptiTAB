# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Lettres, formules et motifs » (5e, notion 268).

Expressions littérales comparées avec sympy (traductions, écritures sans ×, formules de motif, de prix, de
périmètre, programmes de calcul) ; valeurs recalculées en fractions exactes ; formules de tableur évaluées et
recopiées ; allumettes comptées sur le dessin ; toutes les égalités et inégalités chiffrées des corrigés, des étapes,
des choix justes et des figures recalculées ; valeurs des figures relues (VALEURS) ; appariement unique ; données
absentes du cours, des exercices et de la fiche ; jamais « brevet » avant la 3e.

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
x, y, b, m, n, l = sp.symbols("x y b m n l")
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
    """« a < b = c » : True si chaque relation de la chaîne est juste."""
    morceaux = re.split(r"(!=|<|>|=)", py(tex))
    v_ = [val(m_) for m_ in morceaux[0::2]]
    ops = morceaux[1::2]
    test = {"=": lambda u, w: u == w, "<": lambda u, w: u < w, ">": lambda u, w: u > w, "!=": lambda u, w: u != w}
    return all(test[o_](v_[i], v_[i + 1]) for i, o_ in enumerate(ops))


def expr(tex):
    """Expression littérale en LaTeX → sympy (multiplications sous-entendues, ℓ → l, décimaux exacts)."""
    s_ = tex.replace("$", "").replace("−", "-").replace(BS + "ell", " l ")
    for a_, b_ in ((BS + "left(", "("), (BS + "right)", ")"), (BS + "times", "*"), (BS + "div", "/"), ("{,}", "."), (BS + ",", "")):
        s_ = s_.replace(a_, b_)
    s_ = s_.strip().rstrip(".")
    if "=" in s_:
        s_ = s_.split("=")[-1]
    return sp.expand(parse_expr(s_, local_dict={"x": x, "y": y, "b": b, "m": m, "n": n, "l": l}, transformations=TR))


def tab(form, cellules):
    """Valeur d'une formule de tableur (« =1,5*(A2-6) ») ; cellules = {"A2": 10, …}."""
    assert form.startswith("=")
    s_ = re.sub(r"[A-Z]\d+", lambda m_: "(%s)" % cellules[m_.group(0)], form[1:].replace(",", "."))
    assert re.fullmatch(r"[\d.()+\-*/ ]+", s_), form
    return eval(re.sub(r"\d+(?:\.\d+)?", lambda m_: f"Fr('{m_.group(0)}')", s_), {"Fr": Fr})


def tab_valide(form):
    """Une formule de tableur est valide si deux opérandes ne sont jamais collés (pas de « 4A2 »)."""
    return form.startswith("=") and not re.search(r"\d[A-Z]|\)[A-Z\d(]|[A-Z]\d+\(", form[1:])


def recopie(form, k):
    return re.sub(r"([A-Z])(\d+)", lambda m_: m_.group(1) + str(int(m_.group(2)) + k), form)


def code(s_):
    return re.findall(r"`([^`]+)`", s_)


def chiffrees(texte):
    for m_ in re.findall(r"\$([^$]+)\$", texte):
        nu = re.sub(r"\\(d?frac|times|div|left|right|neq|ldots)", "", m_)
        if re.search(r"(=|<|>|neq)", m_) and py(m_)[:1] not in ("=", "<", ">", "*", "/") and not re.search(r"[a-zA-Z]", nu):
            yield m_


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
cours = (dossier / "cours_263.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_183.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI")
P6 = V.QUIZ["parties"]
V.ok(len(P6) == 6 and all(f"## {r_}. {p_}" in cours for r_, p_ in zip(romains, P6)) and "## VII." not in cours,
     "parties = titres du cours (I à VI)")
QZ = V.QUIZ["quiz"][:2]
V.ok(len(V.QUIZ["quiz"]) == 3 and [bl["parties"] for bl in QZ] == [P6[0:3], P6[3:6]],
     "5e : 2 quiz de cours (3 + 3 parties) puis l'épreuve")
V.ok([bl["duree"] for bl in QZ] == [6, 6], "durées : 6 min par quiz")
for bl in QZ:
    V.ok([q_["niveau"][0] for q_ in bl["questions"]] == list("DDEEA"), f"« {bl['titre']} » : niveaux D, D, E, E, A")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == P6, "l'épreuve porte sur les six parties")
ordre_p = [P6.index(q_["partie"]) for q_ in EXO["questions"]]
V.ok(len(EXO["questions"]) == 8 and set(ordre_p) == set(range(6)) and ordre_p == sorted(ordre_p),
     f"l'épreuve a 8 questions qui suivent l'ordre du cours et couvrent les six parties {ordre_p}")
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


DONNEES = [r"2 \times (b + 6)", "sextuple", r"m \times 9 \times m", r"2 \times x \times 7 \times x", "maisons", "tennis",
           r"25 + 6n", r"3y^2 - 4y + 2", r"5x - 4 = 3x + 6", r"7(x - 3) + 2", "=A2*A2-2*A2", "=4*A3-1", "crêpe", "Inès",
           "nappe", r"2n - (9 + 0{,}5n)", r"2n = 9 + 0{,}5n", "=1,5*(A2-6)", "Hugo", "$46$"]
absentes = [d for d in DONNEES if not dans(d, enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if dans(d, tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = [r"5a^2 - 2a + 1", r"4x - 3 = 2x + 5", r"15 + 4n", r"3n + 1", "=3*A2+1", r"5(x + 4)", "escalade", "piscine", "potager",
        "carreleur", "cantine", r"3x + 5 = x^2 + 1", "=3*A2+4"]
V.ok(all(dans(d, tout) for d in deja), f"exemples et contextes des sources relevés {[d for d in deja if not dans(d, tout)]}")
V.ok(not [d for d in deja if dans(d, enonces)],
     "aucun n'est repris (5a² − 2a + 1, 4x − 3 = 2x + 5, 15 + 4n, 3n + 1, =3*A2+1, 5(x + 4), escalade, piscine, potager, "
     "carreleur, cantine, 3x + 5 = x² + 1, =3*A2+4)")

# --- toutes les égalités et inégalités chiffrées des corrigés, des étapes, des choix justes et des figures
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
V.ok(not fausses and nb >= 60, f"les {nb} égalités et inégalités chiffrées des corrigés sont justes {fausses}")
fausses_f, nf = [], 0
for n_, tex in FIG.items():
    for m_ in chiffrees(tex):
        nf += 1
        if not relation(m_):
            fausses_f.append((n_, m_))
V.ok(not fausses_f and nf >= 20, f"les {nf} égalités et inégalités chiffrées des figures sont justes {fausses_f}")
mal = [(q_["id"], c_) for q_ in V.QUESTIONS for c_ in code(q_["explication"] + " ".join(q_.get("choix", []) + [q_["enonce"]]))
       if c_.startswith("=") and not tab_valide(c_) and c_ != "=4A2-1"]
V.ok(not mal, f"formules de tableur bien écrites (seule « =4A2-1 » est volontairement fausse) {mal}")

# ================================================================ quiz 1
V.titre("Quiz 1 : écrire avec des lettres, produire une formule")
q = Q["a1"]
A1 = FM.VALEURS["a1"]
SENS = [b + 6, 6 * b, 2 * (b + 6), 2 * b + 6]     # somme ; sextuple ; double de la somme ; double de b augmenté de 6
V.ok([p_ for p_, e_ in A1] == q["gauche"] and ["$%s$" % e_ for p_, e_ in A1] == q["droite"], "a1 : la figure reprend les quatre paires")
G = [sp.expand(s_) for s_ in SENS]
D = [expr(d_) for d_ in q["droite"]]
V.ok(G == D, "a1 : chaque phrase est traduite par l'expression placée en face")
V.ok(len({e_.subs(b, 10) for e_ in D}) == 4 and sum(all(D[p_[i]] == G[i] for i in range(4)) for p_ in itertools.permutations(range(4))) == 1,
     "a1 : quatre expressions différentes (pour b = 10 : 16, 60, 32, 26), un seul appariement")
V.vf(Q["a2"], sp.expand(m * 9 * m) == expr(r"9m^2"))
q = Q["a3"]
V.cle(q, [expr(c_) == sp.expand(2 * x * 7 * x) for c_ in q["choix"]])
V.ok(len({expr(c_) for c_ in q["choix"]}) == 4, "a3 : leurres 27x² (2 et 7 collés), 9x² (2 + 7), 14x (x × x lu x)")
q = Q["a4"]
N15 = FM.VALEURS["a4"]
compte = [sum(1 for lg in FM.maisons(k, 1.0, 0) if lg.startswith(BS + "draw[allum")) for k in (1, 2, 3)]
V.ok(compte == [6, 11, 16] and all(c_ == 5 * k + 1 for c_, k in zip(compte, (1, 2, 3))),
     f"a4 : allumettes comptées sur le dessin {compte} = 5n + 1")
V.saisies(q, sp.Integer(5 * N15 + 1))
V.ok(N15 == 15 and 6 * N15 == 90 and 5 * N15 == 75 and Fr(16, 3) * N15 == 80, "a4 : 76 ; refusées 90 (6 par maison), 75 (mur oublié), 80 (proportionnalité)")
q = Q["a5"]
fixe, u5 = FM.VALEURS["a5"]
prix = lambda k: fixe + u5 * k  # noqa: E731
V.cle(q, [expr(formule(q["choix"][0])) == fixe + u5 * n, prix(14) == 109, expr(formule(q["choix"][2])) == fixe + u5 * n, prix(28) == 2 * prix(14),
          prix(10) == 85])
V.ok((fixe, u5) == (25, 6) and prix(28) == 193 and 2 * prix(14) == 218, "a5 : 193 € pour 28 séances, et non 218 €")

# ================================================================ quiz 2
V.titre("Quiz 2 : calculer, programmes et tableur")
q = Q["b1"]
a_, b_, c_, y0 = FM.VALEURS["b1"]
E1 = expr(r"3y^2 - 4y + 2")
V.ok(E1 == a_ * y ** 2 - b_ * y + c_, "b1 : l'expression de l'énoncé est celle de la figure")
V.saisies(q, E1.subs(y, y0))
V.ok(E1.subs(y, y0) == 57 and (a_ * y0) ** 2 - b_ * y0 + c_ == 207 and a_ * 2 * y0 - b_ * y0 + c_ == 12 and a_ * y0 ** 2 - (b_ * y0 + c_) == 53,
     "b1 : 57 ; refusées 207 ((3 × 5)²), 12 (y² lu 2y), 53 (soustraction mal faite)")
x2v = FM.VALEURS["b2"]
gauche, droite = (expr(s_) for s_ in r"5x - 4 = 3x + 6".split("="))
V.vf(Q["b2"], gauche.subs(x, x2v) == droite.subs(x, x2v))
V.ok((gauche.subs(x, 4), droite.subs(x, 4)) == (16, 18) and gauche.subs(x, 5) == droite.subs(x, 5) == 21, "b2 : 16 ≠ 18 ; vraie pour x = 5")
q = Q["b3"]
s3, f3, a3 = FM.VALEURS["b3"]
V.ok(FM.B3[1:] == [r"Soustraire $%d$" % s3, r"Multiplier par $%d$" % f3, r"Ajouter $%d$" % a3], "b3 : le programme de la figure")
prog = sp.expand((x - s3) * f3 + a3)
V.cle(q, [expr(c_) == prog for c_ in q["choix"]])
V.ok(len({expr(c_) for c_ in q["choix"]}) == 4 and prog.subs(x, 5) == 16, "b3 : 7(x − 3) + 2 ; contrôle avec 5 : 16")
q = Q["b4"]
F4 = code(q["enonce"])[0]
A4v = FM.VALEURS["b4"]
V.ok(F4 == "=A2*A2-2*A2" and FM.FIGURES["b4_enonce"].count(F4) == 1 and "$%d$" % A4v in FM.FIGURES["b4_enonce"], "b4 : formule et valeur de la figure")
V.saisies(q, sp.Integer(int(tab(F4, {"A2": A4v}))))
V.ok(tab(F4, {"A2": A4v}) == 35 and (A4v + A4v) - 2 * A4v == 0 and (A4v * A4v - 2) * A4v == 329 and A4v * A4v - 2 == 47,
     "b4 : 35 ; refusées 0 (A2*A2 lu comme un double), 329 (priorités), 47")
q = Q["b5"]
B5 = FM.VALEURS["b5"]
F5 = "=4*A2-1"
cel = {"A%d" % (i + 2): v_ for i, v_ in enumerate(B5)}
V.ok(F5 in q["enonce"] and F5 in FM.FIGURES["b5_enonce"] and all("$%d$" % v_ in FM.FIGURES["b5_enonce"] for v_ in B5), "b5 : formule et valeurs de la figure")
V.cle(q, [all(tab(F5, {"A2": v_}) == expr(r"4x - 1").subs(x, v_) for v_ in B5), code(q["choix"][1])[0] == recopie(F5, 1),
          tab(recopie(F5, 2), cel) == 19, tab_valide(code(q["choix"][3])[0]), expr(r"4(x - 1)") == expr(r"4x - 1")])
V.ok(cel["A4"] == 5 and [int(tab(recopie(F5, i), cel)) for i in range(5)] == [11, 15, 19, 23, 27], "b5 : la colonne B affiche 11, 15, 19, 23, 27")

# ================================================================ épreuve
V.titre("Épreuve : le stand de crêpes d'Inès")
LOC, PATE, VENTE = FM.VALEURS["loc"], FM.VALEURS["pate"], FM.VALEURS["vente"]
V.ok((LOC, PATE, VENTE) == (9, Fr(1, 2), 2) and all(t_ in FIG["x_contexte"] for t_ in ("$9$", r"$0{,}5$", "$2$")),
     "contexte : crêpière 9 €, pâte 0,5 € par crêpe, vente 2 € (figure)")
cout = LOC + sp.Rational(1, 2) * n
benef = sp.expand(VENTE * n - cout)
q = EQ["x1"]
V.cle(q, [expr(c_) == cout for c_ in q["choix"]])
V.ok(len({expr(c_) for c_ in q["choix"]}) == 4 and cout.subs(n, 10) == 14 and (LOC + PATE) * 10 == 95, "x1 : 14 € pour 10 crêpes, et non 95 €")
V.vf(EQ["x2"], "n2" == "2n")
V.ok(expr(r"n \times 2") == expr("2n"), "x2 : n × 2 = 2n")
q = EQ["x3"]
V.cle(q, [expr(c_) == 2 * 3 * l + 2 * l for c_ in q["choix"]])
V.ok(len({expr(c_) for c_ in q["choix"]}) == 4 and expr(q["choix"][1]) * 2 == 8 * l, "x3 : P = 2 × 3ℓ + 2ℓ ; 3ℓ + ℓ est le demi-tour")
q = EQ["x4"]
n4 = FM.VALEURS["x4"]
V.ok(expr(r"2n - (9 + 0{,}5n)") == benef and benef.subs(n, n4) == 51, "x4 : l'expression de l'énoncé est le bénéfice ; 51 € pour 40 crêpes")
V.ok([val(e_.split(":")[1].split("=")[0]) for e_ in q["etapes"]] == [51] * 4, "x4 : chaque étape vaut bien 51")
V.ok(2 * n4 - LOC + PATE * n4 == 91, "x4 : parenthèse oubliée : 91")
n5 = FM.VALEURS["x5"]
V.vf(EQ["x5"], VENTE * n5 == LOC + PATE * n5)
V.ok(VENTE * 10 != LOC + PATE * 10, "x5 : fausse pour n = 10 (20 et 14)")
q = EQ["x6"]
et6, s6, k6, n6 = FM.VALEURS["x6"]
prog6 = sp.Rational(k6.numerator, k6.denominator) * (n - s6)
V.ok(sp.expand(prog6) == benef, "x6 : le programme 1,5(n − 6) donne bien le bénéfice 2n − (9 + 0,5n)")
V.saisies(q, prog6.subs(n, n6))
V.ok(prog6.subs(n, n6) == 36 and n6 - s6 * k6 == 21 and k6 * n6 == 45 and k6 * n6 - s6 == 39, "x6 : 36 ; refusées 21, 45, 39")
q = EQ["x7"]
X7 = FM.VALEURS["x7"]
F7 = code(q["choix"][0])[0]
V.cle(q, [all(tab(F7, {"A2": v_}) == benef.subs(n, v_) for v_ in X7),
          all(tab(code(q["choix"][1])[0], {"A2": v_}) == benef.subs(n, v_) for v_ in X7),
          code(q["choix"][2])[0] == recopie(F7, 3), benef.subs(n, 10) == 6, benef.subs(n, 20) == 30])
V.ok(F7 in FIG["x7_corrige"] and F7 not in FIG["x7_enonce"] and all("$%d$" % v_ in FIG["x7_enonce"] for v_ in X7),
     "x7 : la feuille de l'énoncé ne donne pas la formule ; le corrigé l'affiche")
q = EQ["x8"]
X8 = FM.VALEURS["x8"]
seuil = min(v_ for v_ in X8 if benef.subs(n, v_) >= 60)
V.cle(q, [nombre(c_) == seuil for c_ in q["choix"]])
V.ok(seuil == 46 and [benef.subs(n, v_) for v_ in X8] == [54, 57, 60, 63] and sorted(nombre(c_) for c_ in q["choix"]) == X8,
     "x8 : 54, 57, 60, 63 : au moins 60 € dès 46 crêpes ; les choix sont les nombres du tableau")

# ================================================================ figures
V.titre("Figures")
ENONCES = {"a4_enonce", "b3_enonce", "b4_enonce", "b5_enonce", "x6_enonce", "x7_enonce", "x8_enonce"}
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte"] + list(ENONCES)),
     f"{len(FIG)} figures : un corrigé par question, {len(ENONCES)} figures d'énoncé et le contexte")
V.ok({q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")} == ENONCES, "figures d'énoncé : a4, b3, b4, b5, x6, x7, x8")
V.ok("otGreen" not in FIG["x_contexte"], "contexte : pas de vert")
V.ok("$35$" not in FIG["b4_enonce"] and "$19$" not in FIG["b5_enonce"] and "$x - 3$" not in FIG["b3_enonce"]
     and "$60$" not in FIG["x8_enonce"] and "n - 6" not in FIG["x6_enonce"], "les figures d'énoncé ne donnent pas la réponse")
attendus = {"a1_corrige": [r"$2 \times (b + 6)$", r"$2 \times b + 6$"], "a2_corrige": [r"$9m^2$"], "a3_corrige": [r"$14x^2$"],
            "a4_corrige": [r"$1 + 5 \times 3 = 16$", r"$5 \times 15 + 1 = 76$"], "a5_corrige": ["$109$ €", "$193$ €", "$85$ €"],
            "b1_corrige": ["$= 57$"], "b2_corrige": [r"$16 \neq 18$"], "b3_corrige": [r"$7(x - 3) + 2$"], "b4_corrige": ["$35$"],
            "b5_corrige": ["$19$", "=4*A4-1"], "x1_corrige": [r"$9 + 0{,}5 \times n$"], "x2_corrige": ["$2n$"],
            "x3_corrige": [r"$P = 2 \times 3\ell + 2\ell$"], "x4_corrige": ["$51$"], "x5_corrige": ["$12 = 12$"],
            "x6_corrige": [r"$1{,}5(n - 6)$", "$36$"], "x7_corrige": ["$6$", "$21$", "=1,5*(A2-6)"], "x8_corrige": ["$60$", "$46$"]}
manque = [(n_, t) for n_, ts in attendus.items() for t in ts if t not in FIG[n_]]
V.ok(not manque, f"valeurs écrites dans les figures {manque}")

V.fin()
