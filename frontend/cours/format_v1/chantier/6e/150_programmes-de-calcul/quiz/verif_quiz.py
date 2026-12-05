# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Programmes de calcul » (6e, notion 150).

Chaque programme est relu dans le texte de l'énoncé (« ajouter $3$ », « multiplier par $6$ »…) puis appliqué en
fractions exactes ; chaque case de chaque schéma fléché est recalculée à partir de la précédente (sens du programme)
ou de la suivante (retour avec les opérations inverses) ; nombres de départ retrouvés en remontant puis vérifiés ;
distracteurs expliqués par une erreur précise ; écritures en une ligne évaluées ; ordre des étapes testé dans tous
les rangements ; propriétés « toujours » testées sur des entiers et des décimaux ; contre-exemple ; tarifs traduits
et comparés ; budget ; appariements uniques ; programmes et données absents du cours, des exercices et de la fiche ;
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
POINTS = getattr(V.FIGM, "POINTS", {})
EXO = V.QUIZ["quiz"][-1]
EQ = {q["id"]: q for q in EXO["questions"]}
BS = chr(92)


def norm(s_):
    s_ = s_.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace(BS + "tfrac", BS + "frac").replace("$", "").replace("’", "'")
    for p_ in (BS + ",", BS + ";", BS + " ", BS + "displaystyle", BS + "left", BS + "right"):
        s_ = s_.replace(p_, "")
    return re.sub(r"\s+", "", s_)


def textes(code):
    return [s_.replace("\\strut ", "") for s_ in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


def valeur(s_):
    r"""Expression LaTeX simple (décimaux à virgule, \frac{a}{b}, +, -, \times, parenthèses) en fraction exacte."""
    e_ = norm(s_).replace(BS + "times", "*").replace(BS + "div", "/").replace(BS + "cdot", "*")
    e_ = re.sub(BS + BS + r"frac\{([^{}]+)\}\{([^{}]+)\}", r"(Fr(\1)/Fr(\2))", e_)
    e_ = re.sub(r"(\d+)\{,\}(\d+)", r"Fr('\1.\2')", e_)
    e_ = re.sub(r"(?<![\w'.])(\d+)(?![\w'.])", r"Fr(\1)", e_)
    return eval(e_, {"Fr": Fr})


def appariements(applicable):
    m = len(applicable)
    return sum(all(applicable[i][p[i]] for i in range(m)) for p in itertools.permutations(range(m)))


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
QZ = V.QUIZ["quiz"][:-1]
V.ok(len(QZ) == 2 and QZ[0]["parties"] + QZ[1]["parties"] == PP and QZ[0]["parties"] and QZ[1]["parties"],
     f"2 quiz de cours ({len(QZ[0]['parties'])} + {len(QZ[1]['parties'])} parties, dans l'ordre du cours) puis l'épreuve")
V.ok(all(4 <= bl["duree"] <= 8 for bl in QZ), "durées : 4 à 8 min par quiz")
for bl in QZ:
    types = [q_["type"] for q_ in bl["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {bl['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q_["niveau"][0] for q_ in bl["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {bl['titre']} » : Découverte → Entraînement → Approfondissement")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == PP, "l'épreuve porte sur toutes les parties")
V.ok(6 <= len(EXO["questions"]) <= 10 and {q_["partie"] for q_ in EXO["questions"]} == set(PP),
     f"l'épreuve a {len(EXO['questions'])} questions qui couvrent toutes les parties")
nivx = [q_["niveau"][0] for q_ in EXO["questions"]]
V.ok(nivx == sorted(nivx, key="DEA".index) and set(nivx) == set("DEA"), "épreuve : Découverte → Entraînement → Approfondissement")
V.ok(EXO["duree"] <= 20 and not EXO.get("contexte_figure"), "épreuve : 20 min au plus ; pas de figure de contexte")
V.ok("{" not in EXO["titre"] and "^" not in EXO["titre"] and "$" not in EXO["titre"], "titre de l'épreuve en texte simple")
vfs = [q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf"]
V.ok(vfs.count(True) >= 2 and vfs.count(False) >= 2, "vrai-faux : réponses vraies et fausses mêlées")
tout_quiz = " ".join(str(v_) for q_ in V.QUESTIONS for v_ in q_.values()) + EXO["contexte"] + EXO["titre"] + EXO["intro"] + \
    " ".join(bl["titre"] + bl["intro"] for bl in QZ)
V.ok("brevet" not in tout_quiz.lower(), "jamais « brevet » avant la 3e")
enonces = " ".join(q_["enonce"] + " " + " ".join(q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", []) + q_.get("etapes", []))
                   for q_ in V.QUESTIONS) + " " + EXO["contexte"]


def controle_donnees(donnees, deja, libelle):
    absentes = [d for d in donnees if norm(d) not in norm(enonces)]
    V.ok(not absentes, f"les {len(donnees)} données contrôlées figurent bien dans les énoncés {absentes}")
    reprises = [d for d in donnees if norm(d) in norm(tout)]
    V.ok(not reprises, f"aucune des {len(donnees)} données des énoncés n'est reprise des sources {reprises}")
    manq = [d for d in deja if norm(d) not in norm(tout)]
    V.ok(not manq and not [d for d in deja if norm(d) in norm(enonces)],
         f"exemples relevés dans les sources ({libelle}) : aucun n'est repris {manq}")


def fin_figures():
    V.titre("Figures")
    larg = [nom for nom, code in FIG.items() for s_ in textes(code) if "\\lt" in s_ or "\\gt" in s_]
    V.ok(not larg, f"aucune commande \\lt ou \\gt dans les figures {larg}")
    attendues = sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + [q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")])
    V.ok(sorted(FIG) == attendues, f"{len(FIG)} figures : un corrigé par question (+ figures d'énoncé)")
FM = V.FIGM
TAB = FM.TABLEAUX
FLS = FM.FLECHES
NUM = r"(?<![\d{},])\d+(?:\{,\}\d+)?(?![\d{])"
OPS = {"+": lambda a, b: a + b, "-": lambda a, b: a - b, "x": lambda a, b: a * b, ":": lambda a, b: a / b}
INVO = {"+": "-", "-": "+", "x": ":", ":": "x"}
MOTS = {"ajouter": "+", "soustraire": "-", "multiplier par": "x", "diviser par": ":"}
SIG = {"+": "+", "-": "-", "\\times": "x", "\\div": ":"}
ESSAIS = [Fr(k_, 2) for k_ in range(0, 61)] + [Fr(k_, 10) for k_ in range(1, 30, 3)]


def nb(t_):
    return Fr(t_.replace("{,}", ".").replace(",", ".").replace("\\,", ""))


def rat(f_):
    f_ = Fr(f_)
    return sp.Rational(f_.numerator, f_.denominator)


def entiers(s_):
    return [nb(m_) for m_ in re.findall(r"\$(\d+(?:\{,\}\d+)?)", s_)]


def ent(c_):
    n_ = entiers(c_)
    return n_[0] if n_ else None


def refusees(q_):
    return [nb(r_) for r_ in q_["refusees"]]


def prog(t_):
    """Programme lu dans un texte : « ajouter $3$ … multiplier par $6$ » → [(opération, nombre)]."""
    return [(MOTS[m_.lower()], nb(v_)) for m_, v_ in re.findall(r"(ajouter|soustraire|multiplier par|diviser par) \$([\d{},]+)\$", t_, re.I)]


def appl(n_, p_):
    v_ = Fr(n_)
    for o_, b_ in p_:
        v_ = OPS[o_](v_, b_)
    return v_


def etapes_de(n_, p_):
    v_ = [Fr(n_)]
    for o_, b_ in p_:
        v_.append(OPS[o_](v_[-1], b_))
    return v_


def rem(r_, p_):
    v_ = Fr(r_)
    for o_, b_ in reversed(p_):
        v_ = OPS[INVO[o_]](v_, b_)
    return v_


def lire_case(t_):
    if not t_ or "$" not in t_:
        return None
    return nb(t_.strip("$"))


def lire_op(t_):
    m_ = re.fullmatch(r"\$(\+|-|\\times|\\div) ([\d{},]+)\$", t_)
    return SIG[m_.group(1)], nb(m_.group(2))


def chaine(fl_):
    """Cases d'un schéma fléché recalculées : sens 1, case suivante = opération(case) ; sens -1 (retour),
    case = opération(case suivante). Renvoie (nombre de cases contrôlées, toutes justes)."""
    vals = [lire_case(c_) for c_ in fl_["cases"]]
    ops = [lire_op(o_) for o_ in fl_["ops"]]
    n_, ok_ = 0, True
    for i_, (o_, b_) in enumerate(ops):
        a_, c_ = vals[i_], vals[i_ + 1]
        if a_ is None or c_ is None:
            continue
        n_ += 1
        ok_ &= (OPS[o_](a_, b_) == c_) if fl_["sens"] > 0 else (OPS[o_](c_, b_) == a_)
    return n_, ok_


def prog_fl(fl_):
    return [lire_op(o_) for o_ in fl_["ops"]]


# ================================================================ quiz 1
V.titre("Quiz 1 : appliquer, présenter, ordonner")
p1 = prog(Q["a1"]["enonce"])
n1 = entiers(Q["a1"]["enonce"].split("au nombre")[1])[0]
r1 = appl(n1, p1)
c1 = [ent(c_) for c_ in Q["a1"]["choix"]]
V.cle(Q["a1"], [c_ == r1 for c_ in c1])
pieges1 = {n1 * 7 - Fr(4, 2): "÷ 2 sur le 4 seulement", etapes_de(n1, p1)[2]: "dernière étape oubliée", n1 * 7 / 2: "« − 4 » oublié"}
V.ok(p1 == [("x", 7), ("-", 4), (":", 2)] and n1 == 6 and r1 == 19 and set(c1[1:]) == set(pieges1)
     and prog_fl(FLS["a1_enonce"][0]) == p1 == prog_fl(FLS["a1_corrige"][0])
     and [lire_case(c_) for c_ in FLS["a1_corrige"][0]["cases"]] == etapes_de(n1, p1)
     and FLS["a1_enonce"][0]["cases"] == ["$6$", None, None, None],
     f"a1 : 6 × 7 = 42, − 4 = 38, ÷ 2 = 19 ; pièges {sorted(map(str, pieges1))} ; schéma de l'énoncé à cases vides, corrigé recalculé")

p2 = prog(Q["a2"]["enonce"])
leo = [int(x_) for x_ in re.findall(r"\d+", Q["a2"]["enonce"])]
V.vf(Q["a2"], appl(9, p2) == 27)
V.ok(p2 == [("+", 6), ("x", 3)] and appl(9, p2) == 45 and 9 * 3 == 27 and leo[3:9] == [9, 6, 15, 9, 3, 27]
     and [lire_case(c_) for c_ in FLS["a2_corrige"][0]["cases"]] == etapes_de(9, p2),
     "a2 : (9 + 6) × 3 = 45 ; Léo a calculé 9 × 3 = 27 en repartant du nombre de départ")

p3 = prog(Q["a3"]["enonce"])
T3 = TAB["a3_enonce"]
nbs3 = [lire_case(c_) for c_ in T3[0][1:]]
res3 = [lire_case(c_) for c_ in T3[1][1:]]
r3 = appl(nbs3[-1], p3)
V.saisies(Q["a3"], rat(r3))
V.ok(p3 == [("x", 4), ("-", 5)] and res3[:-1] == [appl(n_, p3) for n_ in nbs3[:-1]] and T3[1][-1] == "?" and r3 == 21
     and lire_case(TAB["a3_corrige"][1][-1]) == r3 and refusees(Q["a3"]) == [nbs3[-1] * 4, (nbs3[-1] - 5) * 4, nbs3[-1] * 4 + 5]
     and (res3[1] + (nbs3[2] - nbs3[1]) * 4) == r3,
     "a3 : 2 → 3 et 5 → 15 recalculés ; 6,5 × 4 − 5 = 21 (et 15 + 1,5 × 4 = 21) ; refusées 26, 6 et 31 expliquées")

progs4 = [prog(g_) for g_ in Q["a4"]["gauche"]]
res4 = [appl(9, p_) for p_ in progs4]
dr4 = [ent(d_) for d_ in Q["a4"]["droite"]]
appl4 = [[r_ == d_ for d_ in dr4] for r_ in res4]
V.ok(appariements(appl4) == 1 and all(appl4[i_][i_] for i_ in range(4)) and len(set(res4)) == 4,
     f"a4 : résultats recalculés {[str(r_) for r_ in res4]} ; un seul appariement possible, celui de la liste")
V.ok([prog_fl(f_) for f_ in FLS["a4_corrige"]] == progs4 == [prog_fl(f_) for f_ in FLS["a4_enonce"]]
     and [lire_case(f_["cases"][-1]) for f_ in FLS["a4_corrige"]] == res4
     and [valeur(re.search(r"\$(.*)=", t_).group(1)) for t_ in FM.UNE_LIGNE_A4] == res4
     and all(f_["cases"][1:] == [None, None] for f_ in FLS["a4_enonce"]) and valeur(r"9 + 3 \times 5") == 24,
     "a4 : écritures en une ligne du corrigé évaluées (parenthèses) ; énoncé sans résultat ; 9 + 3 × 5 = 24 (erreur fréquente)")

eA, eB = Q["a5"]["enonce"].split("Programme B")
pA, pB = prog(eA), prog(eB)
ch5 = Q["a5"]["choix"]
v5 = [appl(4, pA) == 42 and appl(4, pB) == 30,
      all(appl(n_, pA) - appl(n_, pB) == 12 for n_ in ESSAIS),
      all(appl(n_, pA) == appl(n_, pB) for n_ in ESSAIS),
      appl(0, pA) == appl(0, pB),
      all(appl(n_, [("+", 2), ("+", 5)]) == appl(n_, [("+", 5), ("+", 2)]) for n_ in ESSAIS)]
V.cle(Q["a5"], v5)
V.ok(pA == [("+", 2), ("x", 7)] and pB == [("x", 7), ("+", 2)] and entiers(ch5[0])[:3] == [4, 42, 30] and ent(ch5[1]) == 12
     and ent(ch5[3]) == 0 and (appl(0, pA), appl(0, pB)) == (14, 2) and FM.P_A5 == {"A": pA, "B": pB},
     "a5 : A − B = 2 × 7 − 2 = 12 pour tous les nombres essayés ; avec 0 : 14 et 2 ; deux additions : ordre sans effet")

# ================================================================ quiz 2
V.titre("Quiz 2 : remonter, raisonner, traduire")
pb1 = prog(Q["b1"]["enonce"])
rb1 = entiers(Q["b1"]["enonce"].split("donne")[1])[0]
d1 = rem(rb1, pb1)
cb1 = [ent(c_) if "{,}" not in c_ else nb(c_.strip("$")) for c_ in Q["b1"]["choix"]]
V.cle(Q["b1"], [c_ == d1 for c_ in cb1])
pieges_b1 = {rb1 / 4 - 6: "étapes défaites dans l'ordre du programme", (rb1 + 6) / 4: "+ 6 au lieu de − 6", (rb1 - 6) * 4: "× 4 au lieu de ÷ 4"}
V.ok(pb1 == [("x", 4), ("+", 6)] and rb1 == 38 and d1 == 8 and appl(d1, pb1) == rb1 and set(cb1[1:]) == set(pieges_b1)
     and appl(Fr(7, 2), pb1) == 20,
     f"b1 : (38 − 6) ÷ 4 = 8, vérifié ; pièges {sorted(map(str, pieges_b1))} ; 3,5 × 4 + 6 = 20 (corrigé)")

pb2 = prog(Q["b2"]["enonce"])
V.vf(Q["b2"], rem(45, pb2) == 7 and appl(7, pb2) == 45 and Fr(45, 3) == 15 and 15 - 8 == 7)
V.ok(pb2 == [("+", 8), ("x", 3)] and (45 - 8) % 3 != 0, "b2 : 45 ÷ 3 = 15 puis 15 − 8 = 7 ; (7 + 8) × 3 = 45 ; 45 − 8 = 37 ne se partage pas en 3 entiers")

sol3 = [n_ for n_ in range(0, 100) if (n_ + FM.B3_AJOUT) * FM.B3_FOIS == FM.B3_TOTAL]
V.saisies(Q["b3"], rat(sol3[0]))
BB3 = FM.BARRES["b3_enonce"]
V.ok(sol3 == [8] and (FM.B3_AJOUT, FM.B3_FOIS, FM.B3_TOTAL) == (6, 3, 42) and "ajoute $6$" in Q["b3"]["enonce"] and "triple" in Q["b3"]["enonce"]
     and "$42$" in Q["b3"]["enonce"] and [t_ for t_, _, _ in BB3] == ["nombre", "$6$"] * 3
     and refusees(Q["b3"]) == [Fr(42 - 6, 3), Fr(42, 3), 42 - 6],
     "b3 : 3 barres « nombre + 6 » valent 42 ; une barre 14 ; nombre 8 (seul entier de 0 à 99) ; refusées 12, 14 et 36 expliquées")

OFF = {o_: (f_, p_) for o_, f_, p_ in FM.OFFRES_B4}
prix4 = {o_: FM.H_B4 * p_ + f_ for o_, (f_, p_) in OFF.items()}
noms4 = [re.match(r"L'offre (\w+)", e_).group(1) for e_ in Q["b4"]["etapes"]]
lus4 = []
for e_ in Q["b4"]["etapes"]:
    n_ = [int(x_) for x_ in re.findall(r"\$(\d+)", e_)]
    lus4.append((0, n_[0]) if "sans frais" in e_ else (n_[0], n_[1]))
perms4 = [p_ for p_ in itertools.permutations(noms4) if all(prix4[p_[i_]] < prix4[p_[i_ + 1]] for i_ in range(3))]
V.ok(perms4 == [tuple(noms4)] and lus4 == [OFF[o_] for o_ in noms4] and [prix4[o_] for o_ in noms4] == [25, 28, 29, 30]
     and [l_[0] for l_ in TAB["b4_enonce"][1:]] != noms4 and "$5$ heures" in Q["b4"]["enonce"]
     and [ent(l_[3]) for l_ in TAB["b4_corrige"][1:]] == [prix4[l_[0]] for l_ in TAB["b4_corrige"][1:]]
     and [(ent(l_[1]), ent(l_[2])) for l_ in TAB["b4_enonce"][1:]] == [OFF[l_[0]] for l_ in TAB["b4_enonce"][1:]],
     f"b4 : prix pour 5 h {prix4} ; un seul rangement croissant parmi les 24 ; tableau de l'énoncé dans un autre ordre")

pb5 = prog(Q["b5"]["enonce"])
ch5b = Q["b5"]["choix"]
vb5 = [appl(7, pb5) == 14, appl(Fr(5, 2), pb5) == 5, all(appl(n_, pb5) == n_ + 5 for n_ in ESSAIS),
       False,   # des essais ne prouvent pas une propriété (contrôle ci-dessous : les deux essais cités sont exacts)
       all(appl(n_, pb5) == 2 * n_ for n_ in ESSAIS)]
V.cle(Q["b5"], vb5)
BB5 = FM.BARRES["b5_corrige"]
V.ok(pb5 == [("+", 5), ("x", 2), ("-", 10)] and appl(3, pb5) == 6 and appl(10, pb5) == 20 and entiers(ch5b[3])[:4] == [3, 10, 6, 20]
     and "prouve" in ch5b[3] and appl(7, [("+", 5)]) == 12
     and [t_ for t_, _, y_ in BB5 if y_ > 0] == ["nombre", "$5$"] * 2 and [t_ for t_, _, y_ in BB5 if y_ == 0] == ["nombre", "$5$"] * 2,
     "b5 : le résultat est le double pour tous les nombres essayés ; les essais 3 → 6 et 10 → 20 sont exacts mais ne prouvent rien ; barres du corrigé")

# ================================================================ épreuve
V.titre("Épreuve : un programme et une sortie au parc")
ctx = EXO["contexte"]
PX = prog(ctx)
V.ok(PX == [("+", 3), ("x", 6), ("-", 8)] == FM.P_X, "programme du tableau relu dans le contexte : + 3, × 6, − 8")

cx1 = [ent(c_) for c_ in EQ["x1"]["choix"]]
V.cle(EQ["x1"], [c_ == appl(5, PX) for c_ in cx1])
pieges_x1 = {(5 + 3) * 6: "− 8 oublié", valeur(r"5 + 3 \times 6 - 8"): "parenthèses oubliées", 5 * 6 - 8: "+ 3 oublié"}
V.ok(appl(5, PX) == 40 and set(cx1[1:]) == set(pieges_x1) and [lire_case(c_) for c_ in FLS["x1_corrige"][0]["cases"]] == etapes_de(5, PX),
     f"x1 : 5 + 3 = 8, × 6 = 48, − 8 = 40 ; pièges {sorted(pieges_x1)}")

ligne2 = re.search(r"\$(\(5[^$]+)\$", EQ["x2"]["enonce"]).group(1)
V.vf(EQ["x2"], valeur(ligne2) == appl(5, PX))
V.ok(valeur(ligne2) == 40 and valeur(r"5 + 3 \times 6 - 8") == 15, "x2 : (5 + 3) × 6 − 8 = 40 = résultat du programme ; sans parenthèses : 15")

p3x = prog(EQ["x3"]["enonce"])
V.saisies(EQ["x3"], rat(appl(5, p3x)))
V.ok(sorted(p3x) == sorted(PX) and p3x != PX and appl(5, p3x) == 25 and refusees(EQ["x3"]) == [appl(5, PX), etapes_de(5, p3x)[2], etapes_de(5, p3x)[1]]
     and appl(5, PX) - appl(5, p3x) == 3 * 6 - 3,
     "x3 : mêmes étapes, autre ordre : 25 (au lieu de 40, écart 18 − 3 = 15) ; refusées 40, 22 et 30 expliquées")

rx4 = [ent(g_) for g_ in EQ["x4"]["gauche"]]
dx4 = [nb(d_.strip("$")) for d_ in EQ["x4"]["droite"]]
mx4 = [[appl(d_, PX) == r_ for d_ in dx4] for r_ in rx4]
V.ok(appariements(mx4) == 1 and all(mx4[i_][i_] for i_ in range(4)) and [rem(r_, PX) for r_ in rx4] == dx4
     and [lire_case(c_) for c_ in TAB["x4_corrige"][1][1:]] == dx4 and TAB["x4_enonce"][1][1:] == ["?"] * 4
     and [ent(c_) for c_ in TAB["x4_enonce"][0][1:]] == rx4,
     f"x4 : départs retrouvés {[str(d_) for d_ in dx4]} et vérifiés ; un seul appariement ; énoncé sans les départs")

et5 = EQ["x5"]["etapes"]
eq5 = [re.search(r"\$([^$]*) = ([\d{},]+)\.\$", e_) for e_ in et5]
g5 = [valeur(m_.group(1)) for m_ in eq5]
d5 = [nb(m_.group(2)) for m_ in eq5]
deb5 = [int(re.search(r"\d+", m_.group(1)).group(0)) for m_ in eq5]
res5 = entiers(EQ["x5"]["enonce"])[0]


def valide5(p_):
    return (deb5[p_[0]] == res5 and all(deb5[p_[i_ + 1]] == d5[p_[i_]] for i_ in range(2)) and "Vérifier" in et5[p_[3]]
            and deb5[p_[3]] == d5[p_[2]] and d5[p_[3]] == res5)


perms5 = [p_ for p_ in itertools.permutations(range(4)) if valide5(p_)]
inv5 = [prog(re.search(r"« (.*) »", e_).group(1))[0] for e_ in et5[:3]]
ops5 = [lire_op("$" + re.search(r"\d+ (\+|-|\\times|\\div) \d+", m_.group(1)).group(0).split(" ", 1)[1] + "$") for m_ in eq5[:3]]
V.ok(g5 == d5 and perms5 == [(0, 1, 2, 3)] and rem(res5, PX) == 9 and appl(9, PX) == res5 and inv5 == PX[::-1]
     and all(o_ == (INVO[i_[0]], i_[1]) for o_, i_ in zip(ops5, inv5))
     and FLS["x5_enonce"][0]["cases"][0] == "?" and lire_case(FLS["x5_enonce"][0]["cases"][-1]) == res5,
     "x5 : 64 + 8 = 72, 72 ÷ 6 = 12, 12 − 3 = 9 puis vérification ; chaque étape défait la bonne opération par son inverse ; un seul rangement")

hugo = entiers(EQ["x6"]["enonce"])[:6]
contre = [n_ for n_ in ESSAIS if appl(n_, PX).denominator == 1 and appl(n_, PX) % 2 == 1]
V.vf(EQ["x6"], not contre)
V.ok(hugo == [1, 2, 4, 16, 22, 34] and all(appl(n_, PX) == r_ for n_, r_ in zip(hugo[:3], hugo[3:])) and Fr(3, 2) in contre
     and appl(Fr(3, 2), PX) == 19 and all(appl(n_, PX) % 2 == 0 for n_ in range(0, 50))
     and lire_case(TAB["x6_corrige"][0][-1]) == Fr(3, 2) and lire_case(TAB["x6_corrige"][1][-1]) == 19,
     "x6 : 1 → 16, 2 → 22, 4 → 34 (pairs, comme pour tout entier) ; contre-exemple 1,5 → 19")

LIB, PE, PA = FM.LIB, FM.PASS_E, FM.PASS_A
pas_ = lambda n_: n_ * PA + PE
lib_ = lambda n_: n_ * LIB
V.ok(r"$5\ \text{€}$ par attraction" in ctx and r"$14\ \text{€}$ à l'entrée, puis $3\ \text{€}$ par attraction" in ctx
     and (LIB, PE, PA) == (5, 14, 3), "tarifs relus dans le contexte : Liberté 5 € par attraction ; Pass 14 € puis 3 € par attraction")
cx7 = EQ["x7"]["choix"]
m7 = re.search(r"multiplier le nombre d'attractions par \$(\d+)\$, puis ajouter \$(\d+)\$", cx7[0])
vx7 = [all(n_ * int(m7.group(1)) + int(m7.group(2)) == pas_(n_) for n_ in range(0, 40)),
       lib_(4) == entiers(cx7[1])[1] and pas_(4) == entiers(cx7[1])[2],
       lib_(7) == pas_(7),
       all(pas_(n_) > lib_(n_) for n_ in range(1, 40)),
       all((n_ + 14) * 3 == pas_(n_) for n_ in range(0, 40))]
V.cle(EQ["x7"], vx7)
V.ok(min(n_ for n_ in range(1, 40) if pas_(n_) < lib_(n_)) == 8 and [[ent(c_) for c_ in l_[1:]] for l_ in TAB["x7_corrige"][1:]]
     == [[lib_(n_) for n_ in FM.X7_N], [pas_(n_) for n_ in FM.X7_N]],
     "x7 : 4 → 20 € et 26 € ; 7 → 35 € et 35 € ; 10 → 50 € et 44 € ; Pass moins cher à partir de 8 attractions")

bud = entiers(EQ["x8"]["enonce"])[0]
max8 = max(n_ for n_ in range(0, 60) if pas_(n_) <= bud)
V.saisies(EQ["x8"], rat(max8))
V.ok(bud == 47 and max8 == 11 and pas_(11) == 47 and pas_(12) == 50 and refusees(EQ["x8"]) == [max(n_ for n_ in range(60) if lib_(n_) <= bud), bud // 3, (bud + PE) // 3]
     and [lire_case(c_) for c_ in FLS["x8_corrige"][0]["cases"]] == [47, 33, 11],
     "x8 : 47 − 14 = 33, 33 ÷ 3 = 11 ; 11 × 3 + 14 = 47 ; 12 attractions : 50 € ; refusées 9 (Liberté), 15 et 20 expliquées")

# ================================================================ schémas fléchés
V.titre("Schémas fléchés")
nb_cases, tous_ok = 0, True
for nom_, liste_ in FLS.items():
    for fl_ in liste_:
        n_, ok_ = chaine(fl_)
        nb_cases += n_
        tous_ok &= ok_
V.ok(tous_ok and nb_cases >= 40, f"{nb_cases} passages d'une case à la suivante recalculés dans {len(FLS)} schémas fléchés (aller et retour)")
V.ok(all(any(c_ is None or c_ == "?" or c_ == "nombre" for c_ in fl_["cases"]) for n_ in FLS if n_.endswith("_enonce") for fl_ in FLS[n_]),
     "chaque schéma fléché d'énoncé laisse au moins une case à trouver")

# ================================================================ données
V.titre("Données")
DON = [r"Léo", r"Mila", r"Noah", r"Malo", r"Hugo", r"Mme Roux", r"paddles", r"parc de loisirs", r"tarif Liberté", r"attraction",
       r"multiplier par $7$, puis soustraire $4$", r"ajouter $6$, puis multiplier par $3$", r"multiplier par $4$, puis soustraire $5$",
       r"ajouter $2$, puis multiplier par $7$", r"multiplier par $4$, puis ajouter $6$", r"ajouter $8$, puis multiplier par $3$",
       r"ajouter $5$, multiplier par $2$, puis soustraire $10$", r"ajouter $3$ ; multiplier par $6$ ; soustraire $8$"]
DEJA = [r"Sacha", r"Inès", r"Lucas", r"Léa", r"taxi", r"vélos", r"abonnement", r"J'ajoute $4$, je double", r"donne $51$"]
controle_donnees(DON, DEJA, "Sacha, Inès, Lucas, Léa, taxi, vélos, abonnement, programme du cours, 51")
txt_q = " ".join(str(v_) for q_ in V.QUESTIONS for k_, v_ in q_.items() if k_ not in ("figure", "figure_corrige", "id")) + ctx
SRC_NB = set(re.findall(NUM, tout)) - set(re.findall(r"\d{4}", tout))
NB_Q = {n_ for n_ in set(re.findall(NUM, txt_q)) - set(re.findall(r"\d{4}", txt_q)) if "{,}" not in n_}
INHERENTS = {str(k_) for k_ in range(46)} | {"100"}
pris = sorted(NB_Q - INHERENTS & SRC_NB)
V.ok(not pris, f"les nombres au-delà de 45 des questions ({sorted(NB_Q - INHERENTS)}) sont absents des sources {pris}")
PROGS_SRC = [[("x", 3), ("+", 5), ("x", 2)], [("x", 2), ("-", 1)], [("+", 3), ("x", 2)], [("x", 2), ("+", 3)], [("+", 2), ("x", 5)],
             [("x", 5), ("+", 2)], [("x", 2), ("+", 7), ("x", 3)], [("x", 3), ("+", 4)], [("+", 4), ("x", 2)], [("x", 3), ("+", 5)],
             [("x", 4), ("-", 3), ("x", 2)], [("+", 4), ("x", 5)], [("x", 5), ("+", 4)], [("x", 2), ("-", 3)],
             [("+", 6), ("x", 2), ("-", 12), (":", 2)], [("-", 1), ("x", 4)], [("x", 4), ("-", 1)], [("+", 3), ("x", 2), ("-", 5)],
             [("x", 5), ("-", 8), (":", 3)], [("x", 2), ("+", 7)], [("+", 2), ("x", 3)]]
PROGS_SRC = [[(o_, Fr(b_)) for o_, b_ in p_] for p_ in PROGS_SRC]
MES = [p1, p2, p3, pA, pB, pb1, pb2, pb5, PX, p3x, [("+", 6), ("x", 3)]] + progs4
V.ok(not [p_ for p_ in MES if p_ in PROGS_SRC], f"les {len(MES)} programmes du quiz sont différents des {len(PROGS_SRC)} programmes du cours et des exercices")

# ================================================================ figures
fin_figures()
ENONCES = [n_ for n_ in FIG if n_.endswith("_enonce")]
V.ok(all("otGreen" not in FIG[n_] and "otOrange" not in FIG[n_] for n_ in ENONCES),
     f"les {len(ENONCES)} figures d'énoncé sont sans vert ni orange (aucun élément de réponse)")
V.ok("$21$" not in FIG["a3_enonce"] and "$19$" not in FIG["a1_enonce"] and "$8$" not in "".join(textes(FIG["b1_enonce"]))
     and "$25$" not in FIG["x3_enonce"] and "$9$" not in FIG["x5_enonce"] and "$11$" not in FIG["x8_enonce"] and "$14$" not in FIG["b3_enonce"],
     "énoncés : aucun résultat demandé écrit dans les schémas")
V.ok(all("otGreen" in FIG[n_] for n_ in FIG if n_.endswith("_corrige")), "chaque corrigé est complété en vert foncé")
V.fin()
