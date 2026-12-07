# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Opérations et priorités » (5e, notion 261).

Toutes les expressions des énoncés, des choix et des corrigés sont recalculées en fractions exactes (lecture des
formules LaTeX par l'analyseur de Python, qui suit les mêmes priorités que le cours) ; la nature d'une expression est
lue au sommet de son arbre ; les phrases (« le produit de … par la somme de … ») sont traduites en arbres par un
analyseur qui suit le vocabulaire du cours ; appariements uniques ; valeurs des figures relues (VALEURS) ; données
absentes du cours, des exercices et de la fiche ; jamais « brevet » avant la 3e.

    python verif_quiz.py
"""
import ast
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
OPS = {ast.Add: "+", ast.Sub: "-", ast.Mult: "*", ast.Div: "/"}
NATURE = {"+": "somme", "-": "différence", "*": "produit", "/": "quotient"}


def py(tex):
    r"""Formule LaTeX → texte Python (nombres en fractions exactes)."""
    s_ = tex.replace("$", "").replace("−", "-")
    for a_, b_ in ((BS + "left[", "("), (BS + "right]", ")"), (BS + "left(", "("), (BS + "right)", ")"),
                   (BS + "times", "*"), (BS + "div", "/"), ("÷", "/"), ("×", "*"), ("{,}", "."), (BS + ",", ""),
                   ("[", "("), ("]", ")")):
        s_ = s_.replace(a_, b_)
    s_ = re.sub(BS + BS + r"dfrac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", s_)
    return s_.strip().rstrip(".")


def arbre_tex(tex):
    """Arbre (op, a, b) d'une formule LaTeX, nombres en texte."""
    def conv(n_):
        if isinstance(n_, ast.BinOp):
            return (OPS[type(n_.op)], conv(n_.left), conv(n_.right))
        assert isinstance(n_, ast.Constant), ast.dump(n_)
        return str(n_.value)
    return conv(ast.parse(py(tex), mode="eval").body)


def val(tex):
    e_ = re.sub(r"\d+(?:\.\d+)?", lambda m_: f"Fr('{m_.group(0)}')", py(tex))
    return eval(e_, {"Fr": Fr})


def evalue(t_):
    if isinstance(t_, str):
        return Fr(t_)
    op, a_, b_ = t_
    a_, b_ = evalue(a_), evalue(b_)
    return {"+": a_ + b_, "-": a_ - b_, "*": a_ * b_, "/": a_ / b_}[op]


def egalites(tex):
    """Tous les membres d'une chaîne « A = B = C » ont la même valeur."""
    membres = [m_ for m_ in py(tex).split("=") if m_.strip()]
    vals = [val(m_) for m_ in membres]
    return len(set(vals)) == 1, vals


def formules(texte):
    return [m_ for m_ in re.findall(r"\$([^$]+)\$", texte) if re.search(r"\d", m_)]


PHRASE_OPS = {"produit": ("*", (" par ",)), "quotient": ("/", (" par ",)), "somme": ("+", (" et de ", " et du ")),
              "différence": ("-", (" et de ", " et du "))}


def phrase(s_):
    """« le produit de $5$ par la somme de $3$ et de $8$ » → ('*', '5', ('+', '3', '8')) ; None si ambigu."""
    s_ = s_.strip()
    m_ = re.fullmatch(r"\$(\d+)\$", s_)
    if m_:
        return m_.group(1)
    m_ = re.fullmatch(r"(?:le|la) (produit|quotient|somme|différence) (de|du) (.*)", s_)
    if not m_:
        return None
    op, seps = PHRASE_OPS[m_.group(1)]
    reste = ("le " if m_.group(2) == "du" else "") + m_.group(3)
    lectures = []
    for sep in seps:
        for k_ in [i_ for i_ in range(len(reste)) if reste.startswith(sep, i_)]:
            a_ = phrase(reste[:k_])
            b_ = phrase(("le " if sep.endswith("du ") else "") + reste[k_ + len(sep):])
            if a_ and b_:
                lectures.append((op, a_, b_))
    return lectures[0] if len(lectures) == 1 else None


def nombre(s_):
    return Fr(re.search(r"\$(\d+(?:\{,\}\d+)?)\$", s_).group(1).replace("{,}", "."))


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
                     r"quatrième|cinquième|dernière) (affirmation|proposition|réponse|saisie|égalité|écriture|ligne|"
                     r"expression|phrase|valeur)", re.I)
V.ok(not [q_["id"] for q_ in V.QUESTIONS if rang_re.search(q_["explication"] + q_["enonce"] + " ".join(q_.get("choix", [])))],
     "aucun choix cité par son rang (les choix sont mélangés à l'affichage)")
V.ok(not [q_["id"] for q_ in V.QUESTIONS for e_ in q_.get("etapes", []) if not e_.endswith(".$")],
     "étapes d'ordre : le point final est dans la formule")
grilles = [tuple(sorted(q_["bonnes"])) for q_ in V.QUESTIONS if q_["type"] == "multi"]
V.ok(len(grilles) == len(set(grilles)), f"questions à cocher : grilles de réponses toutes différentes {grilles}")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_256.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_176.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI", "VII")
P7 = V.QUIZ["parties"]
V.ok(len(P7) == 7 and all(f"## {r_}. {p_}" in cours for r_, p_ in zip(romains, P7)) and "## VIII." not in cours,
     "parties = titres du cours (I à VII)")
QZ = V.QUIZ["quiz"][:2]
V.ok(len(V.QUIZ["quiz"]) == 3 and [bl["parties"] for bl in QZ] == [P7[0:3], P7[3:7]],
     "5e : 2 quiz de cours (3 + 4 parties) puis l'épreuve")
V.ok([bl["duree"] for bl in QZ] == [6, 6], "durées : 6 min par quiz")
for bl in QZ:
    V.ok([q_["niveau"][0] for q_ in bl["questions"]] == list("DDEEA"), f"« {bl['titre']} » : niveaux D, D, E, E, A")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == P7, "l'épreuve porte sur les sept parties")
ordre_p = [P7.index(q_["partie"]) for q_ in EXO["questions"]]
V.ok(len(EXO["questions"]) == 8 and set(ordre_p) == set(range(7)) and ordre_p == sorted(ordre_p),
     f"l'épreuve a 8 questions qui suivent l'ordre du cours et couvrent les sept parties {ordre_p}")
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
DONNEES = [r"14 - 6 \div 2", r"20 - 4 \times 3", r"45 - 15 \div 5 \times 2", r"(2 + 5) \times 2", r"36 - 4 \times 6",
           r"5 \times (3 + 8)", r"(8 - 3) \times 5", r"25 \times 13 \times 4", r"12 \times 98", r"48 + 36", r"$165$",
           r"$30$ élèves", r"12 \times 1{,}5", r"38{,}40", r"(12 + 20)", r"(32 - 8) \times 2", r"$99$ tickets", r"1{,}20",
           r"45 + 63", r"12 + 15", r"crêpe", r"Noé", r"kermesse", r"sucre glace", r"maillot"]
nrm = lambda s_: re.sub(r"\s+", "", s_.replace("$", "").replace(BS + ",", "").replace("’", "'"))  # noqa: E731
absentes = [d for d in DONNEES if nrm(d) not in nrm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if nrm(d).lower() in nrm(tout).lower()]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = [r"2 \times (9 - 4) + 6", r"18 - 6 \div 3", r"7{,}56 \div 0{,}6", r"46 \times 99", r"91{,}2 \div 24"]
V.ok(all(nrm(d) in nrm(tout) for d in deja) and not [d for d in deja if nrm(d) in nrm(enonces)],
     "exemples relevés dans les sources (2 × (9 − 4) + 6, 18 − 6 ÷ 3, 7,56 ÷ 0,6, 46 × 99, 91,2 ÷ 24) : aucun n'est repris")

# --- toutes les égalités écrites dans les corrigés et les étapes sont justes
V.titre("Égalités des corrigés")
fausses = []
for q_ in V.QUESTIONS:
    for m_ in formules(q_["explication"] + " ".join(q_.get("etapes", []))):
        if "=" in m_ and not re.search(r"[<>]", m_) and not re.search(r"[a-zA-Z]{2,}|\?", m_.replace(BS + "times", "").replace(BS + "div", "")
                                       .replace(BS + "left", "").replace(BS + "right", "").replace(BS + "dfrac", "")):
            m2 = m_.replace("B = ", "").replace("G = ", "")
            juste, vals = egalites(m2)
            if not juste:
                fausses.append((q_["id"], m_, vals))
V.ok(not fausses, f"toutes les égalités chiffrées des corrigés sont justes {fausses}")

# ================================================================ quiz 1
V.titre("Quiz 1 : vocabulaire, priorités, parenthèses")
q = Q["a1"]
t_ = arbre_tex(re.search(r"\$([^$]+)\$", q["enonce"]).group(1))
V.cle(q, [NATURE[t_[0]] in c_.lower() for c_ in q["choix"]])
V.ok(evalue(t_) == 11 and FM.VALEURS["a1"] == 11, "a1 : 14 − 6 ÷ 2 = 11, une différence ; arbre de la figure = 11")
q = Q["a2"]
g_, d_ = q["enonce"].split("=")
V.vf(q, val(g_) == val(d_))
V.ok(val(g_) == 8 and val(r"(20 - 4) \times 3") == 48 and FM.VALEURS["a2"] == (8, 48), "a2 : 20 − 4 × 3 = 8 ; (20 − 4) × 3 = 48 (figure)")
q = Q["a3"]
E3 = r"45 - 15 \div 5 \times 2"
V.saisies(q, sp.Rational(val(E3)))
V.ok(val(E3) == 39 and val(r"(45 - 15) \div 5 \times 2") == 12 and val(r"45 - 15 \div (5 \times 2)") == Fr("43.5")
     and val(r"(45 - 15) \div (5 \times 2)") == 3 and FM.VALEURS["a3"] == 39,
     "a3 : 39 ; refusées 12, 43,5 et 3 = parenthèses mal placées")
q = Q["a4"]
E4 = r"3 \times \left[20 - (2 + 5) \times 2\right]"
chaine = [val(re.search(r"d’où \$([^$]+)\$", e_).group(1)) for e_ in q["etapes"][:3]]
V.ok(val(E4) == 18 and chaine == [18, 18, 18] and q["etapes"][-1].endswith("= 18.$") and FM.VALEURS["a4"] == 18,
     "a4 : chaque étape garde la valeur 18 et la dernière donne 18")
V.ok([arbre_tex(re.search(r"d’où \$([^$]+)\$", e_).group(1)) for e_ in q["etapes"][:3]]
     == [("*", "3", ("-", "20", ("*", "7", "2"))), ("*", "3", ("-", "20", "14")), ("*", "3", "6")],
     "a4 : les étapes calculent d'abord la parenthèse, puis le produit, puis la différence dans les crochets")
q = Q["a5"]
G = val(r"(36 - 4 \times 6) \div (2 + 1)")
SANS = val(r"36 - 4 \times 6 \div 2 + 1")
V.cle(q, [val(r"12 \div 3") == G, G == 28 and val(r"36 - 24 \div 3") == 28, G == 4, SANS == 25,
          arbre_tex(r"(36 - 4 \times 6) \div (2 + 1)")[0] == "*"])
V.ok(G == 4 and SANS == 25 and val(r"36 - 24 \div 3") == 28 and FM.VALEURS["a5"] == (4, 25), "a5 : G = 4 (quotient) ; sans parenthèses 25 ; 28 leurre")

# ================================================================ quiz 2
V.titre("Quiz 2 : arbres, calcul mental, calculatrice, problème")
q = Q["b1"]
lu = [phrase(g_[0].lower() + g_[1:]) for g_ in q["gauche"]]
ar = [arbre_tex(d_) for d_ in q["droite"]]
V.ok(all(lu) and lu == ar, f"b1 : chaque phrase se traduit en l'expression associée {lu}")
appl = [[lu[i] == ar[j] for j in range(4)] for i in range(4)]
V.ok(sum(all(appl[i][p[i]] for i in range(4)) for p in itertools.permutations(range(4))) == 1 and len({evalue(a_) for a_ in ar}) == 4,
     "b1 : un seul appariement possible ; les quatre expressions ont des valeurs différentes")
q = Q["b2"]
g_, d_ = re.search(r"\$([^$]+)\$", q["enonce"]).group(1).split("=")
V.vf(q, val(g_) == val(d_))
q = Q["b3"]
V.saisies(q, sp.Integer(12 * 98))
V.ok(12 * 98 == 1176 and 1200 - 2 == 1198 and 1200 + 2 == 1202 and 12 * 102 == 1224, "b3 : 1 176 ; refusées 1 198 (−2), 1 202 (+2), 1 224 (12 × 102)")
q = Q["b4"]
F4 = Fr(48 + 36, 4 * 3)
V.cle(q, [val(c_) == F4 for c_ in q["choix"]])
V.ok(F4 == 7 and [val(c_) for c_ in q["choix"][1:]] == [75, 63, 51], "b4 : 7 ; les autres saisies donnent 75, 63 et 51 (corrigé)")
q = Q["b5"]
COUT = 165 + 30 * Fr("7.5")
V.cle(q, [val(r"165 + 30 \times 7{,}5") == COUT, val(r"(165 + 30) \times 7{,}5") == COUT, COUT == 390,
          Fr("7.5") == COUT / 30, Fr(13) == COUT / 30])
V.ok(COUT == 390 and COUT / 30 == 13 and Fr(165, 30) == Fr("5.5"), "b5 : 390 € ; 13 € par élève ; logo 5,50 € par élève")

# ================================================================ épreuve
V.titre("Épreuve : le stand de crêpes de Noé")
SUCRE, CHOCO, ING = Fr("1.5"), Fr(2), Fr("38.4")
V.ok(all(nrm(t) in nrm(EXO["contexte"]) for t in (r"1{,}50", r"$2$ €", r"38{,}40")), "contexte : prix et dépense annoncés")
q = EQ["x1"]
t_ = arbre_tex(r"12 \times 1{,}5 + 9 \times 2")
V.cle(q, [NATURE[t_[0]] in c_.lower() for c_ in q["choix"]])
V.ok(FM.VALEURS["x1"] == 12 * SUCRE + 9 * CHOCO == 36, "x1 : recette du matin 36 € (arbre de la figure)")
V.vf(EQ["x2"], 12 * SUCRE + 9 * CHOCO == 36)
V.ok((12 * SUCRE + 9) * 2 == 54, "x2 : de gauche à droite on trouverait 54 (erreur fréquente)")
q = EQ["x3"]
B = val(r"\left[(12 + 20) \times 1{,}5 + (9 + 15) \times 2\right] - 38{,}4")
V.cle(q, [val(c_) == B for c_ in q["choix"]])
V.ok(B == (32 * SUCRE + 24 * CHOCO) - ING == Fr("57.6") and val(r"12 + 20 \times 1{,}5 + 9 + 15 \times 2 - 38{,}4") == Fr("42.6")
     and B + ING == 96 and 96 + ING == Fr("134.4"), "x3 : B = 57,6 ; leurres 96 (dépense oubliée), 42,6 (sans parenthèses), 134,4")
q = EQ["x4"]
V.vf(q, arbre_tex(r"(32 - 8) \times 2")[0] == "-")
V.ok(32 - 8 == 9 + 15 and FM.VALEURS["x4"] == (48, 16), "x4 : 32 − 8 = 24 crêpes au chocolat vendues (cohérent avec x3) ; figure 48 et 16")
V.saisies(EQ["x5"], sp.Integer(99 * 3))
V.ok(100 * 3 - 3 == 297 and 300 - 1 == 299, "x5 : 297 ; 299 refusé")
q = EQ["x6"]
N6 = max(n_ for n_ in range(100) if n_ * Fr("1.2") <= 20)
V.cle(q, [nombre(c_) == N6 for c_ in q["choix"]])
V.ok(N6 == 16 and 20 - 16 * Fr("1.2") == Fr("0.8") and 17 * Fr("1.2") == Fr("20.4") and Fr(200) / 12 > 16,
     "x6 : 16 sachets, il reste 0,80 € ; 17 coûteraient 20,40 €")
q = EQ["x7"]
M7 = Fr(45 + 63, 12 + 15)
V.cle(q, [val(r"45 + 63 \div 12 + 15") == M7, val(r"(45 + 63) \div (12 + 15)") == M7, M7 == 4,
          val(r"45 + 63 \div 12 + 15") == 4, round(110 / 30, 1) == 3.7 and abs(Fr("3.7") - M7) < 1])
V.ok(val(r"45 + 63 \div 12 + 15") == Fr("65.25"), "x7 : sans parenthèses, 65,25")
q = EQ["x8"]
N8 = min(n_ for n_ in range(200) if n_ * CHOCO - ING >= 60)
V.cle(q, [nombre(c_) == N8 for c_ in q["choix"]])
V.ok(N8 == 50 and (60 + ING) / 2 == Fr("49.2") and 49 * 2 < 60 + ING and Fr(60, 2) == 30 and int((60 - ING) / 2) == 10,
     "x8 : 50 crêpes ; 49,2 ; 49 trop peu ; leurres 30 (dépense oubliée) et 11 (dépense retirée, arrondie au-dessus)")
V.ok((60 - ING) / 2 == Fr("10.8"), "x8 : 10,8 arrondi au-dessus donne le leurre 11")

# ================================================================ figures
V.titre("Figures")
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte"]),
     f"{len(FIG)} figures : un corrigé par question et le contexte")
attendus = {"b2_corrige": [r"1\,300"], "b3_corrige": [r"1\,176", "24"], "b4_corrige": ["63", "{7}"],
            "b5_corrige": ["390", "13"], "x3_corrige": [r"57{,}6", r"48 + 48"], "x5_corrige": ["297"],
            "x6_corrige": [r"19{,}2", r"20{,}4", "$16$"], "x7_corrige": ["65,25", "{4}", r"3{,}7"],
            "x8_corrige": [r"98{,}4", r"49{,}2", "$50$"], "x2_corrige": ["36", "54"],
            "x_contexte": [r"1{,}50", r"38{,}40", "Noé"]}
manque = [(n_, t) for n_, ts in attendus.items() for t in ts if t not in FIG[n_]]
V.ok(not manque, f"valeurs écrites dans les figures {manque}")
V.ok(all(t not in FIG["x_contexte"] for t in ("$57", "$36", "otGreenDark")), "contexte : aucune réponse, pas de vert")

V.fin()
