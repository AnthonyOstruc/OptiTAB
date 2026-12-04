# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Les fractions comme nombres » (6e, notion 132).

Fractions exactes partout : lecture de figures (cases coloriées, aires des parts, abscisses relues dans les données
des demi-droites), quotients, nombres mixtes, fractions égales, écritures décimales, fractions d'une quantité,
division posée 1 ÷ 6 relue ligne par ligne ; appariements et rangement uniques ; données absentes du cours, des
exercices et de la fiche ; figures d'énoncé sans la réponse ; jamais « brevet » avant la 3e.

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
V.ok(not [q_["id"] for q_ in V.QUESTIONS for e_ in q_.get("etapes", []) if not (e_.endswith(".$") or re.fullmatch(r"\$[^$]+\$", e_))],
     "étapes d'ordre : phrases terminées par un point dans la formule (pas de point seul en début de ligne) ; nombres seuls sans point")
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
NB = chr(0xa0)
FM = V.FIGM

# --- données absentes des sources
controle_donnees([r"\dfrac{3}{8}", r"\dfrac{8}{5}", r"\dfrac{13}{5}", r"\dfrac{11}{5}", r"\dfrac{16}{5}", r"\dfrac{11}{6}", r"\dfrac{3}{10}",
                  r"\dfrac{9}{30}", r"\dfrac{9}{25}", r"\dfrac{4}{9}", r"\dfrac{3}{20}", r"\dfrac{7}{20}", r"0{,}21", r"600", r"\dfrac{7}{12}",
                  r"\dfrac{29}{12}", r"\dfrac{11}{3}", r"\dfrac{10}{12}", r"\dfrac{19}{4}", r"\dfrac{19}{20}", r"\dfrac{7}{15}", r"0{,}17",
                  r"\dfrac{1}{6}"],
                 [r"\dfrac{2}{5}", r"\dfrac{7}{10}", r"\dfrac{11}{4}", r"\dfrac{13}{3}", r"\dfrac{6}{9}", r"\dfrac{37}{100}", r"\dfrac{7}{8}",
                  r"\dfrac{2}{7}", r"\dfrac{12}{4}", r"\dfrac{7}{5}", r"\dfrac{5}{9}"],
                 "2/5, 7/10, 11/4, 13/3, 6/9, 37/100, 7/8, 2/7, 12/4, 7/5, 5/9")

# ================================================================ quiz 1
V.titre("Quiz 1 : partager, quotient, demi-droite")
n_col = len(FM.A1_COL)
V.cle(Q["a1"], [valeur(c_) == Fr(n_col, 8) for c_ in Q["a1"]["choix"]])
V.ok(n_col == 3 and valeur(Q["a1"]["choix"][1]) == Fr(n_col, 8 - n_col) and all(0 <= i < 4 and 0 <= j < 2 for i, j in FM.A1_COL),
     "a1 : 3 cases coloriées sur 8 (lues dans la figure) ; leurre 3/5 = coloriées / blanches")
code = FIG["a2_enonce"]
V.ok(r"(0,0) rectangle (1.5,3)" in code and r"(0,0) rectangle (3,3)" in code and r"(1.5,1) -- (3,1)" in code and r"(1.5,2) -- (3,2)" in code,
     "a2 : carré de côté 3, moitié gauche coloriée, moitié droite coupée en 3 bandes de 1")
part_col = Fr(15, 10) * 3 / 9
V.vf(Q["a2"], part_col == Fr(1, 4))
V.ok(part_col == Fr(1, 2) and Fr(15, 10) * 1 / 9 == Fr(1, 6), "a2 : partie coloriée 1/2, bandes 1/6 : 4 parts inégales")
den, k = FM.DROITES["a3"]
V.saisies(Q["a3"], sp.Rational(k, den))
V.ok((den, k) == (7, 10) and "(4.000,0.000) circle" in FIG["a3_enonce"], "a3 : M à 10 intervalles de 1/7 (abscisse 4 cm pour une unité de 2,8 cm)")
q = Q["a4"]
G = [valeur(g_) for g_ in q["gauche"]]
D_ = [valeur(d_) for d_ in q["droite"]]
V.ok(G == D_ and appariements([[g_ == d_ for d_ in D_] for g_ in G]) == 1, "a4 : 8/5, 13/5, 11/5, 16/5 en nombres mixtes ; un seul appariement")
V.ok(all(valeur(d_) - int(valeur(d_)) < 1 for d_ in q["droite"]), "a4 : chaque nombre mixte a une partie fractionnaire plus petite que 1")
r_ = Fr(11, 6)
V.cle(Q["a5"], [6 * r_ == 11, Fr(11) / 6 == r_, Fr(1, 6) * 11 == r_, 11 * r_ == 6, r_ * 11 == 6])
V.ok(11 * Fr(6, 11) == 6, "a5 : 11 × … = 6 se complète par 6/11")

# ================================================================ quiz 2
V.titre("Quiz 2 : fractions égales, décimaux, quantités")
V.cle(Q["b1"], [valeur(c_) == Fr(3, 10) for c_ in Q["b1"]["choix"]])
V.vf(Q["b2"], Fr(9, 25) == Fr("0.36"))
V.ok(Fr(9 * 4, 25 * 4) == Fr(36, 100), "b2 : 9/25 = 36/100")
V.saisies(Q["b3"], sp.Integer(36 * 4 // 9))
V.ok(Fr(4, 9) * 36 == 16 and 36 % 9 == 0, "b3 : 36 ÷ 9 × 4 = 16")
et = [valeur(e_) for e_ in Q["b4"]["etapes"]]
V.ok(et == sorted(et) and len(set(et)) == 5, "b4 : 3/20 < 0,21 < 1/4 < 1/3 < 7/20 (étapes données dans l'ordre croissant, toutes différentes)")
lea, tom = Fr(600, 4), Fr(600, 3)
V.cle(Q["b5"], [lea == 150, tom == 200, lea + tom > 300, 600 - lea - tom == 300, tom < lea])
V.ok(600 - lea - tom == 250 and Fr(600, 12) == 50 and lea == 3 * 50 and tom == 4 * 50, "b5 : reste 250 g ; parts de 50 g (3 pour Léa, 4 pour Tom)")

# ================================================================ épreuve
V.titre("Épreuve : les gâteaux de la fête")
ctx = EXO["contexte"].replace(NB, " ")
V.ok(all(t_ in ctx for t_ in (r"$30$ élèves", r"$3$ gâteaux identiques", r"$12$ parts égales", r"$29$ parts")), "contexte : 30 élèves, 3 gâteaux de 12 parts, 29 parts mangées")
reste = 3 * 12 - 29
V.cle(EQ["x1"], [valeur(c_) == Fr(reste, 12) for c_ in EQ["x1"]["choix"]])
V.vf(EQ["x2"], Fr(29, 12) > 2)
V.ok(29 == 12 * 2 + 5 and Fr(29, 12) < 3, "x2 : 29/12 = 2 + 5/12, entre 2 et 3")
V.saisies(EQ["x3"], sp.Rational(5, 3))
V.ok(3 * Fr(5, 3) == 5, "x3 : 3 × 5/3 = 5")
den, k = FM.DROITES["x4"]
V.cle(EQ["x4"], [valeur(c_) == Fr(k, den) for c_ in EQ["x4"]["choix"]])
V.ok((den, k) == (3, 11) and "(4.950,0.000) circle" in FIG["x4_enonce"] and Fr(12, 3) == 4, "x4 : P à 11 intervalles de 1/3 ; leurre 12/3 = 4")
V.cle(EQ["x5"], [valeur(c_) == Fr(10, 12) for c_ in EQ["x5"]["choix"]])
q = EQ["x6"]
G = [valeur(g_) for g_ in q["gauche"]]
D_ = [valeur(d_) for d_ in q["droite"]]
V.ok(G == D_ and appariements([[g_ == d_ for d_ in D_] for g_ in G]) == 1, "x6 : 4,75 ; 3,8 ; 1,9 ; 0,95 ; un seul appariement")
V.saisies(EQ["x7"], sp.Integer(30 // 15 * 7))
V.ok(Fr(7, 15) * 30 == 14, "x7 : 7/15 de 30 = 14")
V.vf(EQ["x8"], Fr(1, 6) == Fr("0.17"))
V.ok(6 * Fr("0.17") == Fr("1.02"), "x8 : 6 × 0,17 = 1,02 ≠ 1")
# division posée 1 ÷ 6 de la figure
lignes, reste_, qd = [], 1, []
for i, p_ in enumerate((2, 1, 0)):
    cur = reste_ * 10
    qd.append(cur // 6)
    sub = qd[-1] * 6
    if i:
        lignes.append((str(cur), p_, False))
    lignes.append((str(sub), p_, True))
    reste_ = cur - sub
lignes.append((str(reste_), 0, False))
V.ok(FM.DIV_X8[0] == "1,ooo" and FM.DIV_X8[1] == "6" and lignes == FM.DIV_X8[3] and FM.DIV_X8[2] == "0," + "".join(map(str, qd)) + r"\ldots"
     and reste_ == 4, "x8 : division posée 1 ÷ 6 relue ligne par ligne (0,166…, le reste 4 revient)")

fin_figures()
V.ok(not [n_ for n_ in ("a1_enonce", "a2_enonce", "a3_enonce", "x4_enonce") if "otGreen" in FIG[n_]]
     and "10}{7}" not in FIG["a3_enonce"] and "11}{3}" not in FIG["x4_enonce"], "figures d'énoncé : sans vert et sans la réponse")
V.ok(FIG["a5_corrige"].count(r"$\dfrac{11}{6}$") == 6 and FIG["x3_corrige"].count(r"$\dfrac{5}{3}$") == 3, "a5, x3 : 6 parts de 11/6, 3 parts de 5/3")
V.ok(all(t_ in FIG["b5_corrige"] for t_ in (r"Léa\\$150$ g", r"Tom\\$200$ g", r"reste\\$250$ g", r"$300$ g")), "b5 : parts de Léa, de Tom, reste et moitié")
V.ok(all(t_ in FIG["x6_corrige"] for t_ in EQ["x6"]["droite"]) and all(t_ in FIG["a4_corrige"] for t_ in Q["a4"]["droite"]), "a4, x6 : résultats des tableaux")
V.fin()
