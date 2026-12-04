# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Périmètres » (6e, notion 136).

Périmètres recalculés en fractions exactes avec π ≈ 3,14 (carré, rectangle, demi-périmètre, disque, demi-cercle,
quart de cercle, demi-disque, quart de disque, figures composées) ; rangement contrôlé aussi avec la vraie valeur
de π ; figures mesurées sur le dessin (côtés, rayons, longueur des arcs du contour, rouleaux) ; appariements
uniques ; données absentes du cours, des exercices et de la fiche ; figures d'énoncé sans la réponse ; jamais
« brevet » avant la 3e.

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
PI = Fr("3.14")

# --- données absentes des sources
controle_donnees([r"$6{,}3$ cm", r"$23$ m sur $6$ m", r"$62$ cm", r"$19$ cm", r"rayon $11$ cm", r"diamètre $11$ cm",
                  r"rayon $2$ cm", r"diamètre $2$ cm", r"$AB = 13$ cm", r"diamètre $15$ cm", r"rayon $8$ cm",
                  r"côté $5$ m", r"rayon $5$ m", r"$5\ \text{cm}$ sur $2\ \text{cm}", r"diamètre $4{,}6\ \text{cm}",
                  r"diamètre $6{,}2\ \text{cm}", r"côté $4{,}2\ \text{cm}", r"rayon $4{,}8\ \text{cm}", r"$24$ m sur $13$ m",
                  r"rayon $4{,}5$ m", r"$54$ m", r"diamètre $16$ m", r"rayon $7$ m", r"côté $6$ m", r"rayon $2$ m",
                  r"rouleaux de $8$ m", r"diamètre de $18$ m", r"côté $2$ cm"],
                 [r"$3{,}5$ cm", r"$12$ m sur $7{,}5$ m", r"Périmètre $30$ cm", r"longueur $16$ m", r"Rayon $2{,}5$ cm",
                  r"Diamètre $12$ m", r"Diamètre $6$ cm", r"Rayon $3$ cm", r"$1{,}2$ m sur $1{,}5$ m", r"rayon de $3$ m",
                  r"Rayon $4$ cm", r"$8{,}5$ cm", r"côté $7$ cm", r"$46$ m", r"$34$ cm", r"diamètre de $70$ cm", r"$85$ m",
                  r"$30$ m sur $20$ m"],
                 "carré 3,5 ; rectangle 12 × 7,5 ; P 30 ; P 50 et L 16 ; rayon 2,5 ; diamètre 12 ; demi-disque 6 ; quart 3 ; "
                 "fenêtre ; bassin ; fiche rayon 4 et 8,5 ; exercices carré 7, P 46, P 34, roue 70, piste 85, enclos 30 × 20")


def nombre(c_):
    r"""Premier nombre écrit en formule (« Environ $28{,}26$ m » -> 28,26)."""
    return valeur("$" + re.search(r"\$([^$]+)\$", c_.replace(NB, " "))[1] + "$")


def calc(c_):
    """Calcul écrit en formule, π remplacé par 3,14."""
    return valeur(c_.replace(BS + "pi", "3{,}14"))


def ok_poly(nom, attendu):
    s_, pts, ann = FM.POLYS[nom]
    mes = [math.dist(pts[i], pts[(i + 1) % len(pts)]) / s_ for i in range(len(pts))]
    return ann == [Fr(a_) for a_ in attendu] and all(abs(m_ - float(a_)) < 1e-6 for m_, a_ in zip(mes, ann))


def ok_cercles(nom, rayons):
    return [r_ for s_, R_, r_ in FM.CERCLES[nom]] == [Fr(r_) for r_ in rayons] and all(abs(R_ / s_ - float(r_)) < 1e-6 for s_, R_, r_ in FM.CERCLES[nom])


def ok_contour(nom, tol=.001):
    """Longueurs du contour mesurées sur le dessin (arcs avec la vraie valeur de π) ≈ longueurs annoncées (π ≈ 3,14)."""
    s_, mor, ann = FM.CONTOURS[nom]
    return len(mor) == len(ann) and all(abs(l_ / s_ - float(a_)) < tol * max(1, float(a_)) for (n_, l_), a_ in zip(mor, ann))


# ================================================================ quiz 1
V.titre("Quiz 1 : carré, rectangle et disque")
V.cle(Q["a1"], [nombre(c_) == 4 * Fr("6.3") for c_ in Q["a1"]["choix"]])
V.ok(ok_poly("a1_corrige", ["6.3"] * 4) and Fr("6.3") ** 2 == Fr("39.69"), "a1 : carré de 6,3 cm dessiné à l'échelle ; 39,69 = aire (distracteur)")
V.vf(Q["a2"], 2 * 23 + 6 == 2 * (23 + 6))
V.ok(ok_poly("a2_corrige", [23, 6, 23, 6]) and 2 * (23 + 6) == 58 and 2 * 23 + 6 == 52, "a2 : rectangle 23 × 6 à l'échelle ; 58 m et non 52 m")
V.saisies(Q["a3"], sp.Integer(62 // 2 - 19))
V.ok(ok_poly("a3_corrige", [19, 12, 19, 12]) and 2 * (19 + 12) == 62 and 62 - 19 == 43 and 62 - 2 * 19 == 24,
     "a3 : rectangle 19 × 12 à l'échelle, périmètre 62 ; refusées 43 et 24 = calculs incomplets")
G = []
for g_ in Q["a4"]["gauche"]:
    v_ = nombre(g_)
    G.append(PI * (2 * v_ if "rayon" in g_ else v_))
D_ = [nombre(d_) for d_ in Q["a4"]["droite"]]
V.ok(appariements([[g_ == d_ for d_ in D_] for g_ in G]) == 1 and G == D_, "a4 : 69,08 ; 34,54 ; 12,56 ; 6,28 cm (π ≈ 3,14) ; un seul appariement")
V.ok(all(t_ in FIG["a4_corrige"] for t_ in (r"$3{,}14 \times 22 = 69{,}08$", r"$3{,}14 \times 11 = 34{,}54$", r"$3{,}14 \times 4 = 12{,}56$",
                                            r"$3{,}14 \times 2 = 6{,}28$")), "a4 : tableau de la figure avec les mêmes calculs")
V.cle(Q["a5"], [Fr(13, 2) == Fr("6.5"), PI * 13 == Fr("40.82"), PI * 26 == 2 * PI * 13, PI * 13 == Fr("20.41"), math.pi * 13 == 40.82])
V.ok(ok_cercles("a5_enonce", ["6.5"]) and ok_cercles("a5_corrige", ["6.5"]) and PI * Fr("6.5") == Fr("20.41"),
     "a5 : cercle de rayon 6,5 cm à l'échelle ; 20,41 = 3,14 × rayon (distracteur)")

# ================================================================ quiz 2
V.titre("Quiz 2 : arcs et figures composées")
V.cle(Q["b1"], [nombre(c_) == PI * 15 / 2 for c_ in Q["b1"]["choix"]])
V.ok(sorted(nombre(c_) for c_ in Q["b1"]["choix"]) == sorted([PI * 15 / 2, PI * 15, PI * 15 / 2 + 15, PI * 15 * 2]) and ok_cercles("b1_corrige", ["7.5"])
     and ok_contour("b1_corrige"), "b1 : distracteurs = cercle entier, demi-disque, double ; demi-cercle dessiné à l'échelle")
V.vf(Q["b2"], 2 * PI * 8 / 4 + 8 + 8 == Fr("12.56"))
V.ok(2 * PI * 8 / 4 == Fr("12.56") and 2 * PI * 8 / 4 + 16 == Fr("28.56") and ok_contour("b2_corrige"), "b2 : arc 12,56 cm ; périmètre 28,56 cm ; quart de disque à l'échelle")
P3 = 4 * 5 + 2 * PI * 5 / 4
V.saisies(Q["b3"], sp.Rational(P3.numerator, P3.denominator))
V.ok(ok_contour("b3_enonce") and ok_contour("b3_corrige") and P3 + 5 == Fr("32.85") and P3 + 10 == Fr("37.85"),
     "b3 : contour = 4 segments de 5 m + arc 7,85 m (dessin mesuré) ; 32,85 = avec le côté commun")
PER4 = [2 * (5 + 2), PI * Fr("4.6"), PI * Fr("6.2") / 2 + Fr("6.2"), 4 * Fr("4.2"), 2 * PI * Fr("4.8") / 4 + 2 * Fr("4.8")]
VRAI4 = [14, math.pi * 4.6, math.pi * 3.1 + 6.2, 16.8, math.pi * 2.4 + 9.6]
V.ok([e_.replace(NB, " ").split(" ")[0] for e_ in Q["b4"]["etapes"]] == ["Rectangle", "Disque", "Demi-disque", "Carré", "Quart"]
     and [nombres_ for nombres_ in [re.findall(r"\$([\d{},]+)" + BS + BS, e_) for e_ in Q["b4"]["etapes"]]]
     == [["5", "2"], ["4{,}6"], ["6{,}2"], ["4{,}2"], ["4{,}8"]],
     "b4 : étapes = rectangle 5 × 2, disque D 4,6, demi-disque D 6,2, carré 4,2, quart de disque R 4,8")
V.ok(PER4 == sorted(PER4) and len(set(PER4)) == 5 and VRAI4 == sorted(VRAI4)
     and PER4 == [14, Fr("14.444"), Fr("15.934"), Fr("16.8"), Fr("17.136")],
     "b4 : 14 < 14,444 < 15,934 < 16,8 < 17,136 (même ordre avec la vraie valeur de π)")
V.ok([t_ for t_ in textes(FIG["b4_corrige"]) if t_ in (r"$14$", r"$14{,}444$", r"$15{,}934$", r"$16{,}8$", r"$17{,}136$")]
     == [r"$14$", r"$14{,}444$", r"$15{,}934$", r"$16{,}8$", r"$17{,}136$"], "b4 : tableau de la figure rangé dans le même ordre")
P5 = 4 * (PI * 2 / 2)
V.cle(Q["b5"], [True, P5 == Fr("12.56"), P5 == 2 * (PI * 2), False, P5 == Fr("20.56")])
V.ok(P5 + 4 * 2 == Fr("20.56") and ok_contour("b5_enonce") and ok_contour("b5_corrige"), "b5 : 4 demi-cercles de diamètre 2 cm ; 20,56 = avec les côtés du carré")

# ================================================================ épreuve
V.titre("Épreuve : le jardin public")
V.vf(EQ["x1"], 2 * (24 + 13) == 74)
V.ok(ok_poly("x1_corrige", [24, 13, 24, 13]) and 24 * 13 == 312, "x1 : pelouse 24 × 13 à l'échelle ; 312 = aire")
V.cle(EQ["x2"], [calc(c_) == 2 * PI * Fr("4.5") for c_ in EQ["x2"]["choix"]])
V.ok(ok_cercles("x2_corrige", ["4.5"]), "x2 : massif de rayon 4,5 m à l'échelle")
V.saisies(EQ["x3"], sp.Rational(27, 2))
V.ok(ok_poly("x3_corrige", ["13.5"] * 4) and 4 * Fr("13.5") == 54, "x3 : carré de 13,5 m à l'échelle ; 4 × 13,5 = 54")
V.cle(EQ["x4"], [nombre(c_) == PI * 9 for c_ in EQ["x4"]["choix"]])
s4, blocs, P4 = FM.ROULEAUX["x4_corrige"]
V.ok(ok_cercles("x4_corrige", ["4.5"]) and [round(b_ / s4, 6) for b_ in blocs] == [9, 9, 9] and abs(P4 / s4 - float(PI * 9)) < 1e-9
     and PI * Fr("4.5") == Fr("14.13") and abs(PI * Fr("4.5") ** 2 - Fr("63.59")) < Fr(1, 100),
     "x4 : tour déroulé de 28,26 m = 3 diamètres de 9 m + 1,26 m ; distracteurs 14,13 (rayon) et 63,59")
G = []
for g_ in EQ["x5"]["gauche"]:
    v_ = nombre(g_)
    if "demi" in g_:
        G.append(PI * v_ / 2 + (v_ if "disque" in g_ else 0))
    else:
        G.append(2 * PI * v_ / 4 + (2 * v_ if "disque" in g_ else 0))
D_ = [nombre(d_) for d_ in EQ["x5"]["droite"]]
V.ok(appariements([[g_ == d_ for d_ in D_] for g_ in G]) == 1 and G == D_, "x5 : 25,12 ; 41,12 ; 10,99 ; 24,99 m ; un seul appariement")
V.ok([n_ for n_, l_ in FM.CONTOURS["x5_corrige"][1]] == ["demi-cercle", "demi-disque", "quart de cercle", "quart de disque"]
     and all(abs(l_ / FM.CONTOURS["x5_corrige"][0] - float(g_)) < .02 for (n_, l_), g_ in zip(FM.CONTOURS["x5_corrige"][1], G)),
     "x5 : les quatre contours dessinés à l'échelle (arc seul ou arc + segments)")
arc6 = 2 * PI * 2 / 4
P6 = 6 + 6 + 4 + 4 + arc6
V.cle(EQ["x6"], [arc6 == Fr("3.14"), P6 == Fr("23.14"), 24 - P6 < 1, P6 == 24, P6 == Fr("20.86")])
V.ok(ok_contour("x6_enonce") and ok_contour("x6_corrige") and 24 - arc6 == Fr("20.86"), "x6 : contour 6, 4, arc 3,14, 4, 6 (dessin mesuré) ; 20,86 = arc retiré")
V.saisies(EQ["x7"], sp.Integer(math.ceil(Fr(74, 8))))
k7, L7, r7, n7 = FM.ROULEAUX["x7_corrige"]
V.ok((L7, r7, n7) == (2 * (24 + 13), 8, 10) and (n7 - 1) * r7 < L7 <= n7 * r7 and Fr(24 * 13, 8) == 39,
     "x7 : 9 rouleaux = 72 m < 74 m ≤ 80 m = 10 rouleaux ; 39 = aire ÷ 8")
V.vf(EQ["x8"], PI * 18 == 2 * (PI * 9) == Fr("56.52"))
V.ok(ok_cercles("x8_corrige", ["4.5", "9"]), "x8 : cercles de diamètres 9 m et 18 m à la même échelle")

fin_figures()
en_ = ["a5_enonce", "b3_enonce", "b5_enonce", "x6_enonce"]
V.ok(all("otGreen" not in FIG[n_] for n_ in en_), "figures d'énoncé sans vert")
V.ok("6{,}5" not in FIG["a5_enonce"] and "40{,}82" not in FIG["a5_enonce"] and "27{,}85" not in FIG["b3_enonce"]
     and "7{,}85" not in FIG["b3_enonce"] and "12{,}56" not in FIG["b5_enonce"] and "23{,}14" not in FIG["x6_enonce"]
     and "3{,}14" not in FIG["x6_enonce"] and "$4$ m" not in FIG["x6_enonce"], "figures d'énoncé sans la réponse")
V.fin()
