# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Inconnues et équations simples » (5e, notion 270).

Équations lues et résolues avec sympy ; solutions testées dans chaque membre ; essais recalculés ; mises en
équation comparées au modèle de la situation ; opérations inverses et remontées de programmes recalculées ;
toutes les égalités chiffrées des corrigés, des choix justes et des figures recalculées ; valeurs des figures et
panneau des prix relus (VALEURS) ; appariements uniques ; données absentes du cours, des exercices et de la fiche ;
jamais « brevet » avant la 3e.

    python verif_quiz.py
"""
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
x, y, n, b, p, c, g = sp.symbols("x y n b p c g")
LOC = {"x": x, "y": y, "n": n, "b": b, "p": p, "c": c, "g": g}
TR = standard_transformations + (implicit_multiplication_application, convert_xor, rationalize)
FRAC = re.compile(r"\\d?frac\{([^{}]*)\}\{([^{}]*)\}")


def py(tex):
    s_ = tex.replace("$", "").replace("−", "-")
    s_ = FRAC.sub(r"((\1)/(\2))", s_)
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


def ex(s_):
    return parse_expr(s_, local_dict=LOC, transformations=TR)


def membres(tex):
    """Équation LaTeX → (membre de gauche, membre de droite) sympy."""
    gauche, droite = py(tex).split("=")
    return ex(gauche), ex(droite)


def modele(tex):
    """Équation → gauche − droite développé."""
    g_, d_ = membres(tex)
    return sp.expand(g_ - d_)


def solutions(tex):
    g_, d_ = membres(tex)
    return sp.solve(sp.Eq(g_, d_), list((g_ - d_).free_symbols)[0])


def resultat(tex):
    """« x = 6{,}3 » ou « 6{,}3 » → nombre exact (dernier membre)."""
    return sp.nsimplify(ex(py(tex).split("=")[-1]), rational=True)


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
                     r"expression|phrase|valeur|formule|calcul|équation)", re.I)
V.ok(not [q_["id"] for q_ in V.QUESTIONS if rang_re.search(q_["explication"] + q_["enonce"] + " ".join(q_.get("choix", [])))],
     "aucun choix cité par son rang (les choix sont mélangés à l'affichage)")
V.ok(not [q_["id"] for q_ in V.QUESTIONS for e_ in q_.get("etapes", []) if not e_.endswith(".$")],
     "étapes d'ordre : le point final est dans la formule")
grilles = [tuple(sorted(q_["bonnes"])) for q_ in V.QUESTIONS if q_["type"] == "multi"]
V.ok(len(grilles) == len(set(grilles)), f"questions à cocher : grilles de réponses toutes différentes {grilles}")
types = {q_["type"] for q_ in V.QUESTIONS}
V.ok(types == {"qcm", "vf", "saisie", "ordre", "multi", "associer"}, f"les six types de questions sont présents {sorted(types)}")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_265.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_185.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III")
P3 = V.QUIZ["parties"]
V.ok(len(P3) == 3 and all(f"## {r_}. {p_}" in cours for r_, p_ in zip(romains, P3)) and "## IV." not in cours,
     "parties = titres du cours (I à III)")
QZ = V.QUIZ["quiz"][:2]
V.ok(len(V.QUIZ["quiz"]) == 3 and [bl["parties"] for bl in QZ] == [P3[0:1], P3[1:3]],
     "5e : 2 quiz de cours (1 + 2 parties) puis l'épreuve")
V.ok([bl["duree"] for bl in QZ] == [6, 6], "durées : 6 min par quiz")
for bl in QZ:
    V.ok([q_["niveau"][0] for q_ in bl["questions"]] == list("DDEEA"), f"« {bl['titre']} » : niveaux D, D, E, E, A")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == P3, "l'épreuve porte sur les trois parties")
ordre_p = [P3.index(q_["partie"]) for q_ in EXO["questions"]]
V.ok(len(EXO["questions"]) == 8 and set(ordre_p) == set(range(3)) and ordre_p == sorted(ordre_p),
     f"l'épreuve a 8 questions qui suivent l'ordre du cours et couvrent les trois parties {ordre_p}")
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


DONNEES = [r"4y - 7 = 2y + 3", r"7 + 9 = 16", r"4x + 3 = 7x - 9", r"n \times (n + 1) = 56", r"x^2 = 3x", r"5x = 53",
           r"\frac{x}{3} + 4 = 2x - 1", r"x + 2{,}7 = 9", r"\frac{x}{7} = 1{,}5", r"x - 8 = 14", r"8x = 14", r"\frac{x}{8} = 14",
           r"x + 8 = 14", "fleuriste", "roses", "Mila", "classeurs", "trousse", r"21{,}60", "kermesse", "tombola", "pop-corn",
           "crêpes", "chamboule-tout", "maquillage", "gâteaux", r"45p = 36", r"1{,}5c = 72", r"x - 28 = 95", "Malo", "Yanis", "Sacha"]
absentes = [d for d in DONNEES if not dans(d, enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if dans(d, tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = [r"x + 8 = 20", r"5x - 3 = 2x + 9", r"3n = 21", r"5 + 8 = 13", r"x + 5 = 12", r"3x = 12", r"x + 3{,}6 = 10", r"x - 6 = 11",
        r"4x = 7", r"\frac{x}{3} = 1", r"3x + 4 = 5x - 2", r"7x = 28", r"x + 9 = 15", "Noé", "cahiers", "billes", "savon", "ruban",
        "étagères", "stylos"]
V.ok(all(dans(d, tout) for d in deja), f"exemples et contextes des sources relevés {[d for d in deja if not dans(d, tout)]}")
V.ok(not [d for d in deja if dans(d, enonces)],
     f"aucun des {len(deja)} exemples et contextes des sources n'est repris (x + 8 = 20, 5x − 3 = 2x + 9, Noé, cahiers, billes…)")

# --- égalités chiffrées
V.titre("Égalités et inégalités des corrigés et des figures")
fausses, nb_ = [], 0
for q_ in V.QUESTIONS:
    textes = [q_["explication"]] + q_.get("etapes", [])
    if q_["type"] == "multi":
        textes += [q_["choix"][i] for i in q_["bonnes"]]
    elif q_["type"] == "qcm":
        textes.append(q_["choix"][q_["bonne"]])
    for m_ in chiffrees(" ".join(textes)):
        nb_ += 1
        if not relation(m_):
            fausses.append((q_["id"], m_))
V.ok(not fausses and nb_ >= 50, f"les {nb_} égalités et inégalités chiffrées des corrigés sont justes {fausses}")
fausses_f, nf = [], 0
for n_, tex in FIG.items():
    for m_ in chiffrees(tex):
        nf += 1
        if not relation(m_):
            fausses_f.append((n_, m_))
V.ok(not fausses_f and nf >= 35, f"les {nf} égalités et inégalités chiffrées des figures sont justes {fausses_f}")

# ================================================================ quiz 1
V.titre("Quiz 1 : équation, inconnue, solution")
q = Q["a1"]
a_, b_, c_, d_, s_ = FM.VALEURS["a1"]
e1 = formule(q["enonce"])
V.ok(e1 == r"%dy - %d = %dy + %d" % (a_, b_, c_, d_) and solutions(e1) == [s_], f"a1 : $4y - 7 = 2y + 3$ a pour seule solution {s_}")
gm, dm = e1.split(" = ")
V.ok([formule(g_) for g_ in q["gauche"]] == [gm, dm, "y", str(s_)], "a1 : membre de gauche, membre de droite, inconnue, solution (dans cet ordre)")
V.ok([d.lower() for d in q["droite"]] == ["le membre de gauche", "le membre de droite", "l’inconnue", "la solution"]
     and membres(e1)[0].subs(y, s_) == membres(e1)[1].subs(y, s_) == 13, "a1 : appariement unique ; les deux membres valent 13 pour y = 5")
q = Q["a2"]
e2 = formule(q["enonce"])
V.vf(q, bool(re.search(r"[a-z]", e2)))
V.ok(relation(e2) and FM.VALEURS["a2"] == (7, 9), "a2 : 7 + 9 = 16 est une égalité vraie, sans inconnue")
q = Q["a3"]
e3 = formule(q["enonce"])
V.cle(q, [membres(e3)[0].subs(x, nombre(ch)) == membres(e3)[1].subs(x, nombre(ch)) for ch in q["choix"]])
V.ok(solutions(e3) == [4] and FM.VALEURS["a3"][4] == sorted(nombre(ch) for ch in q["choix"]), "a3 : seule solution 4 ; le tableau teste les quatre choix")
q = Q["a4"]
sol4 = [k for k in range(0, 100) if k * (k + 1) == FM.VALEURS["a4"]]
V.ok(sol4 == [7] and "56" in q["enonce"], "a4 : un seul entier n avec n(n + 1) = 56")
V.saisies(q, sp.Integer(sol4[0]))
V.ok(8 * 9 == 72 and 56 // 2 == 28 and 6 * 7 == 42, "a4 : refusées 8 (72), 28 (moitié de 56), 6 (42)")
q = Q["a5"]
juste5 = [membres(formule(ch))[0].subs(x, 3) == membres(formule(ch))[1].subs(x, 3) for ch in q["choix"]]
V.cle(q, juste5)
V.ok([(e, u, w) for e, u, w in FM.VALEURS["a5"]] == [(ch, membres(formule(ch))[0].subs(x, 3), membres(formule(ch))[1].subs(x, 3)) for ch in q["choix"]],
     "a5 : le tableau de la figure reprend les cinq équations et leurs membres pour x = 3")

# ================================================================ quiz 2
V.titre("Quiz 2 : opérations inverses, problèmes")
q = Q["b1"]
e_b1 = formule(q["enonce"])
s_b1 = solutions(e_b1)
V.ok(len(s_b1) == 1 and s_b1[0] == sp.Rational(63, 10) and FM.VALEURS["b1"] == (Fr("2.7"), 9), "b1 : x + 2,7 = 9 donne 6,3 ; balance de l'énoncé")
V.cle(q, [resultat(formule(ch)) == s_b1[0] for ch in q["choix"]])
V.ok(sorted(resultat(formule(ch)) for ch in q["choix"]) == sorted([s_b1[0], sp.Rational(117, 10), sp.Rational(73, 10), sp.Rational(67, 10)]),
     "b1 : leurres 11,7 (addition), 7,3 et 6,7")
q = Q["b2"]
e_b2 = re.findall(r"\$([^$]+)\$", q["enonce"])
V.vf(q, solutions(e_b2[1]) == [nombre("$" + e_b2[0] + "$")])
V.ok(solutions(e_b2[1]) == [sp.Rational(21, 2)] and FM.VALEURS["b2"] == (7, Fr("1.5")), "b2 : x/7 = 1,5 donne 10,5")
q = Q["b3"]
sols3 = [solutions(formule(g_))[0] for g_ in q["gauche"]]
V.ok(sols3 == [nombre(d) for d in q["droite"]] and len(set(sols3)) == 4, f"b3 : solutions recalculées {sols3}, un seul appariement")
V.ok(FM.VALEURS["b3"] == (8, 14), "b3 : le tableau de la figure (8 et 14)")
q = Q["b4"]
r4, t4 = FM.VALEURS["b4"]
eq4 = formule(q["etapes"][1]).rstrip(".")
V.ok(solutions(eq4) == [14] and t4 / r4 == 14 and str(t4) in q["enonce"] and str(r4) in q["enonce"],
     "b4 : 9b = 126 donne 14 bouquets")
V.ok(q["etapes"][0].startswith("Choisir") and q["etapes"][1].startswith("Traduire") and q["etapes"][2].startswith("Résoudre")
     and q["etapes"][3].startswith("Vérifier"), "b4 : les étapes de la méthode du cours, dans l'ordre")
q = Q["b5"]
nb5, tr5, tot5 = FM.VALEURS["b5"]
m5 = sp.expand(nb5 * x + sp.nsimplify(tr5) - sp.nsimplify(tot5))
sol5 = sp.solve(m5, x)[0]
juste_b5 = [modele(formule(q["choix"][0])) == m5, modele(formule(q["choix"][1])) == m5, nombre(q["choix"][2]) == sol5,
            nombre(q["choix"][3].split("coûtent")[1]) == tot5 - tr5, nombre(q["choix"][4]) == sol5]
V.cle(q, juste_b5)
V.ok(sol5 == 4 and (tot5 + tr5) / 4 == Fr("6.8"), "b5 : un classeur coûte 4 € ; leurre 6,80 € = (21,60 + 5,60) ÷ 4")

# ================================================================ épreuve
V.titre("Épreuve : la kermesse de la 5e B")
ST = dict(FM.VALEURS["stands"])
V.ok(list(ST) == ["tombola", "pop-corn", "crêpes", "chamboule-tout", "maquillage", "gâteaux"]
     and [k for k, v in ST.items() if v.startswith("?")] == ["pop-corn", "maquillage"],
     "panneau : six stands ; les deux prix inconnus sont ceux du pop-corn et du maquillage")
q = EQ["x1"]
pt, r1 = FM.VALEURS["x1"]
V.ok(ST["tombola"].startswith("$%d$ €" % pt) and "$%d$ €" % r1 in q["enonce"], "x1 : 2 € le ticket, 86 € de recette")
m1 = sp.expand(pt * n - r1)
V.cle(q, [modele(formule(ch)) == m1 for ch in q["choix"]])
V.ok(solutions(formule(q["choix"][0])) == [43], "x1 : 43 tickets")
q = EQ["x2"]
c2, r2, p2 = FM.VALEURS["x2"]
V.ok("$%d$ cornets" % c2 in q["enonce"] and "$%d$ €" % r2 in q["enonce"] and modele(re.findall(r"\$([^$]+)\$", q["enonce"])[3]) == c2 * p - r2,
     "x2 : 45 cornets, 36 € : 45p = 36")
V.vf(q, c2 * p2 == r2)
q = EQ["x3"]
pc, r3 = FM.VALEURS["x3"]
V.ok(ST["crêpes"].startswith(r"$1{,}50$ €") and pc == Fr("1.5") and modele(r"1{,}5c = 72") == sp.nsimplify(pc) * c - r3, "x3 : 1,50 € la crêpe, 72 €")
V.saisies(q, sp.Integer(r3 / pc))
V.ok(r3 * pc == 108 and r3 - pc == Fr("70.5") and r3 + pc == Fr("73.5"), "x3 : refusées 108 (72 × 1,5), 70,5 et 73,5")
q = EQ["x4"]
bp, r4b = FM.VALEURS["x4"]
V.ok(ST["chamboule-tout"] == r"$1$ € la partie de $%d$ balles" % bp, "x4 : 1 € la partie de 3 balles : 64 € = 64 parties")
s4 = solutions(r"\frac{b}{%d} = %d" % (bp, r4b))
V.ok(s4 == [192], "x4 : b/3 = 64 donne 192 balles")
V.cle(q, [nombre(ch) == s4[0] for ch in q["choix"]])
V.ok(sorted(nombre(ch) for ch in q["choix"]) == sorted([Fr(192), Fr(67), Fr(61), Fr(64, 3)]), "x4 : leurres 67, 61, 64/3")
q = EQ["x5"]
d5, r5, faux5 = FM.VALEURS["x5"]
e5 = re.findall(r"\$([^$]+)\$", q["enonce"])[3]
V.ok(e5 == r"x - %d = %d" % (d5, r5) and solutions(e5) == [123], "x5 : x − 28 = 95 donne 123")
V.vf(q, membres(e5)[0].subs(x, faux5) == r5)
q = EQ["x6"]
n6, p6, t6 = FM.VALEURS["x6"]
s6 = sp.solve(n6 * x + p6 - t6, x)
V.ok(ST["maquillage"].startswith("?") and s6 == [7], "x6 : 5x + 3 = 38 donne 7 € ; prix inconnu sur le panneau")
V.saisies(q, s6[0])
V.ok((t6 - p6) == 35 and Fr(t6, n6) == Fr("7.6") and Fr(t6 + p6, n6) == Fr("8.2"), "x6 : refusées 35, 7,6 (38 ÷ 5), 8,2")
q = EQ["x7"]
pg, r7 = FM.VALEURS["x7"]
V.ok(ST["gâteaux"].startswith(r"$2{,}50$ €") and pg == Fr("2.5"), "x7 : 2,50 € la part")
s7 = r7 / pg
juste7 = [modele(formule(q["choix"][0])) == sp.nsimplify(pg) * g - r7, resultat(formule(q["choix"][1])) == s7,
          resultat(formule(q["choix"][2])) == s7, relation(formule(q["choix"][3])) and Fr(re.search(r"times (\d+) =", q["choix"][3]).group(1)) == s7,
          "parts" in q["choix"][4] and nombre(q["choix"][4]) == s7]
V.cle(q, juste7)
V.ok(s7 == 26 and "€" in q["choix"][4], "x7 : 26 parts ; « 26 € de gâteaux » confond les parts et les euros")
q = EQ["x8"]
k8, a8, r8 = FM.VALEURS["x8"]
prog = lambda v: v * k8 + a8  # noqa: E731
V.cle(q, [prog(nombre(ch)) == r8 for ch in q["choix"]])
V.ok(sorted(nombre(ch) for ch in q["choix"]) == sorted([Fr(r8 - a8, k8), Fr(r8 + a8, k8), Fr(r8, k8) - a8, Fr(r8 - a8)]),
     "x8 : 11 ; leurres 14,2 ((63 + 8) ÷ 5), 4,6 (ordre du programme), 55 (division oubliée)")

# ================================================================ figures
V.titre("Figures")
ENONCES = {"b1_enonce", "b4_enonce"}
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte"] + list(ENONCES)),
     f"{len(FIG)} figures : un corrigé par question, {len(ENONCES)} figures d'énoncé et le contexte")
V.ok({q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")} == ENONCES, "figures d'énoncé : b1 et b4")
V.ok(all("otGreen" not in FIG[k] for k in ENONCES | {"x_contexte"}), "énoncés et contexte : pas de vert")
V.ok("6{,}3" not in FIG["b1_enonce"] and "14" not in FIG["b4_enonce"], "b1 et b4 : les figures des énoncés ne donnent pas la réponse")
V.ok("0{,}8" not in FIG["x_contexte"] and "$7$" not in FIG["x_contexte"], "contexte : les deux prix cherchés ne sont pas écrits")
attendus = {"a1_corrige": ["membre", r"$5$ est la solution"], "a2_corrige": ["une égalité"], "a3_corrige": [r"$4 \times 4 + 3 = 19$", r"$7 \times 4 - 9 = 19$"],
            "a4_corrige": [r"$7 \times 8 = 56$"], "a5_corrige": [r"et non « $53$ »"], "b1_corrige": [r"$x = 9 - 2{,}7 = 6{,}3$"],
            "b2_corrige": [r"$x = 1{,}5 \times 7 = 10{,}5$"], "b3_corrige": ["$112$", "$1{,}75$", "$22$", "$6$"],
            "b4_corrige": [r"$14$ bouquets"], "b5_corrige": [r"$16 \div 4 = 4$"], "x1_corrige": [r"$2n = 86$"],
            "x2_corrige": [r"$45 \times 0{,}80 = 36$"], "x3_corrige": [r"$c = 72 \div 1{,}5 = 48$"], "x4_corrige": [r"$b = 64 \times 3 = 192$"],
            "x5_corrige": [r"$x = 95 + 28 = 123$"], "x6_corrige": [r"$35 \div 5 = 7$"], "x7_corrige": [r"$g = 65 \div 2{,}5 = 26$"],
            "x8_corrige": [r"$55 \div 5 = 11$", r"$11 \times 5 + 8 = 63$"]}
manque = [(n_, t) for n_, ts in attendus.items() for t in ts if t not in FIG[n_]]
V.ok(not manque, f"valeurs écrites dans les figures {manque}")

V.fin()
