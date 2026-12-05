# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Quadrilatères » (6e, notion 143).

Contours relus sur les figures (côtés = sommets voisins du contour dessiné, diagonales = sommets opposés) ; longueurs
et angles remesurés sur les coordonnées dessinées (échelles comprises) ; codages contrôlés (mêmes traits = mêmes
longueurs, angles droits codés à 90°) ; natures déduites des seuls codages ; propriétés du rectangle et du losange
recalculées (côtés opposés, angles opposés, périmètres) ; symétriques par pliage recalculés et axes testés sur les
quatre sommets ; carré sur quadrillage reconstruit ; arcs de compas qui se coupent ou non ; étapes exécutées dans
tous les ordres (un seul convient) ; appariements uniques ; données absentes du cours, des exercices et de la fiche ;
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
FM = V.FIGM
GEO = FM.GEO
EPS = 1e-7
NUM = r"(?<![\d{},])\d+(?:\{,\}\d+)?(?![\d{])"


def direction(o, p):
    return math.degrees(math.atan2(p[1] - o[1], p[0] - o[0])) % 360


def mesure(o, p, q):
    return (direction(o, q) - direction(o, p)) % 360


def geom(o, p, q):
    """Angle géométrique (entre 0 et 180) de sommet o."""
    d = abs(direction(o, p) - direction(o, q)) % 360
    return min(d, 360 - d)


def dist(p, q):
    return math.hypot(q[0] - p[0], q[1] - p[1])


def egal(a, b, e=EPS):
    return abs(a - b) < e


def proche(p, q, e=EPS):
    return dist(p, q) < e


def degres(s_):
    return [int(m_) for m_ in re.findall(r"(\d+)\^" + BS + BS + r"circ", s_)]


def nb(t_):
    return Fr(t_.replace("{,}", ".").replace(",", "."))


def nombres(s_):
    return [nb(m_) for m_ in re.findall(r"\d+(?:\{,\}\d+)?", s_)]


def parallele(a, b, c, d):
    return abs((b[0] - a[0]) * (d[1] - c[1]) - (b[1] - a[1]) * (d[0] - c[0])) < 1e-9


def reflet_v(p, a, b):
    """Symétrique recalculé indépendamment : par le projeté orthogonal."""
    ux, uy = b[0] - a[0], b[1] - a[1]
    L = math.hypot(ux, uy)
    ux, uy = ux / L, uy / L
    d_ = (p[0] - a[0]) * ux + (p[1] - a[1]) * uy
    h = (a[0] + d_ * ux, a[1] + d_ * uy)
    return (2 * h[0] - p[0], 2 * h[1] - p[1])


def convexe_simple(pts):
    """Contour dessiné sans croisement (quadrilatère convexe parcouru dans un sens)."""
    sg = []
    for i in range(4):
        a, b, c = pts[i], pts[(i + 1) % 4], pts[(i + 2) % 4]
        sg.append((b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0]))
    return all(x > 0 for x in sg) or all(x < 0 for x in sg)


def cotes_de(nom4):
    """Paires de sommets voisins dans un nom de quadrilatère (contour fermé)."""
    return {frozenset((nom4[i], nom4[(i + 1) % 4])) for i in range(4)}


def nom_valide(nom4, contour):
    return len(set(nom4)) == 4 and set(nom4) == set(contour) and cotes_de(nom4) == cotes_de(contour)


def nature(pts):
    """Nature d'un quadrilatère convexe d'après ses mesures : ensemble des noms qui lui conviennent."""
    ang = [geom(pts[i], pts[i - 1], pts[(i + 1) % 4]) for i in range(4)]
    cot = [dist(pts[i], pts[(i + 1) % 4]) for i in range(4)]
    out = set()
    if all(egal(a_, 90, 1e-6) for a_ in ang):
        out.add("rectangle")
    if max(cot) - min(cot) < 1e-6:
        out.add("losange")
    if {"rectangle", "losange"} <= out:
        out.add("carré")
    if parallele(pts[0], pts[1], pts[3], pts[2]) or parallele(pts[1], pts[2], pts[0], pts[3]):
        out.add("trapèze")
    return out


# ================================================================ figures : mesures, codages, contours
V.titre("Figures : longueurs, angles, codages")
tous = [(n_, a_) for n_ in GEO for a_ in GEO[n_]["angles"]]
faux = [(n_, a_[3], round(mesure(*a_[:3]), 4)) for n_, a_ in tous if not egal(mesure(*a_[:3]), a_[3])]
V.ok(not faux and len(tous) >= 1, f"les {len(tous)} angles annoncés avec leur mesure exacte sont dessinés à leur vraie mesure {faux}")
segs = [(n_, sg) for n_ in GEO for sg in GEO[n_]["segs"]]
faux = [(n_, sg[2]) for n_, sg in segs if not egal(dist(sg[0], sg[1]), float(sg[2]) * GEO[n_]["s"])]
V.ok(not faux and len(segs) >= 20, f"les {len(segs)} longueurs annoncées sont dessinées à l'échelle de leur figure {faux}")
fautes = []
for n_ in GEO:
    par_n = {}
    for p, q, k in GEO[n_]["ticks"]:
        # figure à plusieurs quadrilatères séparés : les codages se comparent dans un même quadrilatère
        grp = next((i_ for i_, c_ in enumerate(GEO[n_].get("cas", []) + [(None, c5[1]) for c5 in GEO[n_].get("cas5", [])])
                    if p in c_[1] and q in c_[1]), -1)
        par_n.setdefault((grp, k), []).append(dist(p, q))
    fautes += [n_ for k, L in par_n.items() if max(L) - min(L) > EPS]
V.ok(not fautes, f"codages : dans chaque quadrilatère, les côtés marqués du même nombre de traits ont la même longueur {fautes}")
dr = [(n_, d_) for n_ in GEO for d_ in GEO[n_]["droits"]]
V.ok(len(dr) >= 40 and all(egal(geom(d_[1], d_[0], d_[2]), 90) for _, d_ in dr), f"les {len(dr)} angles droits codés mesurent bien 90°")
cont = [(n_, c_) for n_ in GEO for c_ in GEO[n_].get("contours", [])]
V.ok(len(cont) >= 15 and all(convexe_simple([GEO[n_]["pts"][k] for k in c_]) for n_, c_ in cont),
     f"les {len(cont)} quadrilatères nommés sont dessinés sans croisement, dans l'ordre de leur nom")
# rectangles nommés : quatre angles droits ; losanges : quatre côtés égaux (mesurés)
rect = {"DEFG": "b1_corrige", "BCDE": "b2_enonce", "QRST": "b4_corrige", "KLMN": "x2_corrige", "LMNP": "b3_corrige"}
V.ok(all("rectangle" in nature([GEO[f_]["pts"][k] for k in n_]) for n_, f_ in rect.items()),
     "rectangles et carrés nommés (DEFG, BCDE, QRST, KLMN, LMNP) : quatre angles droits remesurés")
los = {"JKLM": "a3_corrige", "GHKL": "b5_corrige", "WXYZ": "x6_corrige"}
V.ok(all("losange" in nature([GEO[f_]["pts"][k] for k in n_]) for n_, f_ in los.items()),
     "losanges nommés (JKLM, GHKL, WXYZ) : quatre côtés égaux remesurés")

# ================================================================ quiz 1
V.titre("Quiz 1 : vocabulaire et quadrilatères particuliers")
ga1 = GEO["a1_enonce"]
cont1 = "".join(ga1["contours"][0])
V.cle(Q["a1"], [nom_valide(norm(c_), cont1) for c_ in Q["a1"]["choix"]])
diag1 = {frozenset((cont1[i], cont1[i + 2])) for i in range(2)}
V.ok(diag1 == {frozenset("MP"), frozenset("NQ")} and all(any(frozenset(n_[i:i + 2]) in diag1 for i in range(3)) or frozenset((n_[3], n_[0])) in diag1
                                                         for n_ in (norm(c_) for c_ in Q["a1"]["choix"][1:])),
     "a1 : chaque mauvais nom fait passer le contour par une diagonale ([MP] ou [NQ]), comme dit au corrigé")

ga2 = GEO["a2_corrige"]
c2 = "".join(ga2["contours"][0])
V.vf(Q["a2"], frozenset("TU") in cotes_de(c2) and frozenset("VW") in cotes_de(c2) and not set("TU") & set("VW"))

ga3 = GEO["a3_corrige"]
P3 = [ga3["pts"][k] for k in "JKLM"]
c3 = Fr("4.7")
V.ok(ga3["segs"][0][2] == 4.7 and "losange" in nature(P3) and "rectangle" not in nature(P3),
     "a3 : JKLM dessiné losange (quatre côtés égaux, pas d'angle droit), JK = 4,7 cm à l'échelle")
V.saisies(Q["a3"], sp.Rational(4) * sp.Rational(str(c3)))
V.ok([nb(r_) for r_ in Q["a3"]["refusees"]] == [2 * c3, 3 * c3, c3, c3 * c3],
     "a3 : refusées = 2 côtés, 3 côtés, un côté, côté × côté")


def lire_description(t_):
    """Ce que dit le codage décrit : (angles droits, côtés égaux, une seule paire de côtés parallèles)."""
    droits = "angles droits" in t_ and not t_.startswith("Quatre côtés codés égaux, aucun angle droit")
    egaux = "côtés codés égaux" in t_ or "côtés égaux codés" in t_
    trap = "parallèles, les deux autres non" in t_
    return droits, egaux, trap


def possibles(desc):
    droits, egaux, trap = desc
    out = set()
    if droits:
        out |= {"rectangle", "trapèze"}
    if egaux:
        out |= {"losange", "trapèze"}
    if droits and egaux:
        out.add("carré")
    if trap:
        out.add("trapèze")
    return out


app4 = [[d_ in possibles(lire_description(g_)) for d_ in Q["a4"]["droite"]] for g_ in Q["a4"]["gauche"]]
V.ok(appariements(app4) == 1 and all(app4[i][i] for i in range(4)),
     "a4 : une seule façon d'associer (le trapèze n'accepte que le trapèze, le carré se déduit en dernier)")
ga4 = GEO["a4_corrige"]
V.ok([nature(p_) >= {n_} and (n_ != "losange" or "rectangle" not in nature(p_)) and (n_ != "rectangle" or "losange" not in nature(p_))
      and (n_ != "trapèze" or not ({"rectangle", "losange"} & nature(p_))) for n_, p_ in ga4["cas"]] == [True] * 4,
     "a4 : les quatre figures du corrigé ont exactement leur nature (rectangle non losange, losange non rectangle, carré, "
     "trapèze avec une seule paire de côtés parallèles)")
nd4 = {n_: sum(1 for d_ in ga4["droits"] if d_[1] in p_) for n_, p_ in ga4["cas"]}
V.ok(nd4 == {"rectangle": 4, "losange": 0, "carré": 4, "trapèze": 0}, f"a4 : angles droits codés dans le corrigé {nd4}")

ga5 = GEO["a5_enonce"]
rect5 = []
for num, pts, droits, egaux in ga5["cas5"]:
    codes = sum(1 for d_ in ga5["droits"] if d_[1] in pts)
    rect5.append(codes == 4)
V.cle(Q["a5"], rect5)
c5 = {num: pts for num, pts, *_ in ga5["cas5"]}
V.ok("carré" in nature(c5[1]) and nature(c5[2]) >= {"rectangle"} and "rectangle" not in nature(c5[3])
     and egal(geom(c5[3][0], c5[3][3], c5[3][1]), 87, 1e-6) and nature(c5[4]) >= {"losange"} and "rectangle" not in nature(c5[4])
     and "rectangle" not in nature(c5[5]),
     "a5 : figure 1 carré tourné, figure 2 rectangle, figure 3 sans angle droit (87° et 93°), figure 4 losange, "
     "figure 5 trapèze rectangle (deux angles droits)")
V.ok([sum(1 for d_ in ga5["droits"] if d_[1] in c5[k]) for k in range(1, 6)] == [4, 4, 0, 0, 2]
     and all(egal(dist(c5[4][i], c5[4][(i + 1) % 4]), dist(c5[4][0], c5[4][1])) for i in range(4)),
     "a5 : codages de l'énoncé : 4, 4, 0, 0 et 2 angles droits ; losange de la figure 4 aux côtés codés égaux")

# ================================================================ quiz 2
V.titre("Quiz 2 : propriétés, constructions et programmes")
gb1 = GEO["b1_corrige"]
P1 = gb1["pts"]
opp = [a_ for a_ in cotes_de("DEFG") if not a_ & frozenset("DE")]
V.ok(opp == [frozenset("FG")] and egal(dist(P1["F"], P1["G"]), dist(P1["D"], P1["E"])), "b1 : [FG] est le côté opposé à [DE], de même longueur")
de1 = nombres(Q["b1"]["enonce"])
V.cle(Q["b1"], [nombres(c_)[0] == de1[0] for c_ in Q["b1"]["choix"]])
V.ok(sorted(nombres(c_)[0] for c_ in Q["b1"]["choix"][1:]) == sorted([de1[1], de1[0] + de1[1], de1[0] - de1[1]]),
     "b1 : distracteurs = côté consécutif, somme et différence")

gb2 = GEO["b2_corrige"]
P2 = gb2["pts"]
C2 = reflet_v(P2["C"], P2["B"], P2["D"])
V.ok(proche(C2, gb2["image"][1], 1e-9) and C2[1] > P2["E"][1], "b2 : C' dessiné = symétrique de C par rapport à (BD), recalculé ; il sort du rectangle")
V.vf(Q["b2"], proche(C2, P2["E"], 1e-6))
ax2 = gb2["axes"]
img_ok = all(sorted(map(lambda p: tuple(round(v, 9) for v in reflet_v(p, *ax_)), (P2[k] for k in "BCDE")))
             == sorted(tuple(round(v, 9) for v in P2[k]) for k in "BCDE") for ax_ in ax2)
V.ok(img_ok, "b2 : les deux droites vertes du corrigé renvoient bien les quatre sommets sur des sommets (vrais axes)")

gb3 = GEO["b3_corrige"]
gr = gb3["grille"]
e3 = nombres(Q["b3"]["enonce"])
V.ok((gr["M"][0] - gr["L"][0], gr["M"][1] - gr["L"][1]) == (int(e3[0]), int(e3[1])) and GEO["b3_enonce"]["grille"]["M"] == gr["M"],
     "b3 : sur le quadrillage, de L à M : 4 carreaux à droite et 1 vers le haut, comme dans l'énoncé")
dxy = (gr["M"][0] - gr["L"][0], gr["M"][1] - gr["L"][1])
N_ind = (gr["M"][0] - dxy[1], gr["M"][1] + dxy[0])  # quart de tour direct, recalculé
V.saisies(Q["b3"], sp.Integer(N_ind[1] - gr["M"][1]))
V.ok(N_ind == gr["N"] and (gr["P"][0] + dxy[1], gr["P"][1] - dxy[0]) == gr["L"] and "carré" in nature([GEO["b3_corrige"]["pts"][k] for k in "LMNP"]),
     "b3 : N et P du corrigé = déplacements tournés d'un quart de tour ; on revient en L ; LMNP carré remesuré")
V.ok(sorted(int(r_) for r_ in Q["b3"]["refusees"]) == [1, 3, 5] and "N" not in GEO["b3_enonce"]["pts"],
     "b3 : refusées 1 (même déplacement), 3 et 5 ; N absent de la figure d'énoncé")

ETAPES = [
    (r"Tracer le segment \$\[QR\]\$ de \$6\{,\}7\\ \\text\{cm\}\.\$", lambda m_: (set(), {"QR"})),
    (r"Tracer les perpendiculaires à \$\(QR\)\$ en \$Q\$ et en \$R\.\$", lambda m_: ({"QR"}, {"perp"})),
    (r"Placer \$T\$ sur la perpendiculaire en \$Q\$, à \$3\{,\}4\\ \\text\{cm\}\$ de \$Q\.\$", lambda m_: ({"perp"}, {"T"})),
    (r"Placer \$S\$ sur la perpendiculaire en \$R\$, du même côté de \$\(QR\)\$ que \$T\$, à \$3\{,\}4\\ \\text\{cm\}\$ de \$R\.\$",
     lambda m_: ({"perp", "T"}, {"S"})),
    (r"Tracer le segment \$\[TS\]\.\$", lambda m_: ({"T", "S"}, {"TS"})),
]


def besoin(e_):
    for rx, f_ in ETAPES:
        m_ = re.fullmatch(rx, e_)
        if m_:
            return f_(m_)
    raise ValueError(e_)


BES = [besoin(e_) for e_ in Q["b4"]["etapes"]]


def executable(ordre):
    fait = set()
    for i in ordre:
        u_, p_ = BES[i]
        if not u_ <= fait:
            return False
        fait |= p_
    return True


ordres = [o_ for o_ in itertools.permutations(range(5)) if executable(o_)]
V.ok(ordres == [(0, 1, 2, 3, 4)], f"b4 : étapes exécutées dans les 120 ordres possibles : un seul convient, celui de la liste {ordres}")
gb4 = GEO["b4_corrige"]
P4 = gb4["pts"]
V.ok("rectangle" in nature([P4[k] for k in "QRST"]) and egal(dist(P4["Q"], P4["R"]), 6.7 * gb4["s"]) and egal(dist(P4["Q"], P4["T"]), 3.4 * gb4["s"])
     and P4["T"][1] > 0 and P4["S"][1] > 0, "b4 : QRST obtenu est un rectangle de 6,7 cm sur 3,4 cm, T et S du même côté de (QR)")

gb5 = GEO["b5_enonce"]
P5 = gb5["pts"]
GK, R5, RF = Fr("7.2"), Fr("4.6"), Fr("3.5")
s5 = gb5["s"]
V.ok(all(egal(dist(P5[k], P5[c]), float(R5) * s5) for k in "HL" for c in "GK") and egal(dist(P5["G"], P5["K"]), float(GK) * s5)
     and P5["H"][1] > 0 > P5["L"][1], "b5 : H et L à 4,6 cm de G et de K (à l'échelle), de part et d'autre de (GK)")
angH = geom(P5["H"], P5["G"], P5["K"])
diag5 = {frozenset(("G", "K")), frozenset(("H", "L"))} == {frozenset((c_[i], c_[i + 2])) for c_ in ["GHKL"] for i in range(2)}
V.cle(Q["b5"], [all(egal(dist(P5[a], P5[b]), float(R5) * s5) for a, b in ("GH", "HK", "KL", "LG")),
                "losange" in nature([P5[k] for k in "GHKL"]), diag5, "carré" in nature([P5[k] for k in "GHKL"]), 2 * RF > GK])
V.ok(round(angH) == 103 and 2 * R5 > GK and 2 * RF < GK and GEO["b5_corrige"]["faux"] == float(RF) * s5,
     f"b5 : angle en H remesuré ≈ {angH:.2f}° (pas droit) ; 4,6 + 4,6 > 7,2 mais 3,5 + 3,5 = 7 < 7,2 (arcs orange disjoints)")

# ================================================================ épreuve
V.titre("Épreuve : le massif et son parterre")
KL, LM = Fr("6.4"), Fr("4.4")
V.ok(norm(r"$KL = 6{,}4\ \text{m}$") in norm(EXO["contexte"]) and norm(r"$LM = 4{,}4\ \text{m}$") in norm(EXO["contexte"]),
     "contexte : KL = 6,4 m et LM = 4,4 m")
cx = "KLMN"
diagx = {frozenset((cx[i], cx[i + 2])) for i in range(2)}
V.cle(EQ["x1"], [frozenset(norm(c_).strip("[]")) in diagx for c_ in EQ["x1"]["choix"]])
gx = GEO["x2_corrige"]
PX = gx["pts"]
sx = gx["s"]
V.vf(EQ["x2"], egal(dist(PX["M"], PX["N"]), float(KL) * sx) and egal(dist(PX["N"], PX["K"]), float(LM) * sx)
     and nombres(EQ["x2"]["enonce"]) == [KL, LM])
V.saisies(EQ["x3"], sp.Rational(str(2 * (KL + LM))))
V.ok([nb(r_) for r_ in EQ["x3"]["refusees"]] == [KL + LM, KL * LM, 4 * LM, 4 * KL],
     "x3 : refusées = deux côtés seulement, l'aire, 4 × 4,4 et 4 × 6,4")
gx4 = GEO["x4_corrige"]
P4x = gx4["pts"]
som = [P4x[k] for k in "KLMN"]


def axe(a, b):
    im = sorted(tuple(round(v, 9) for v in reflet_v(p, a, b)) for p in som)
    return im == sorted(tuple(round(v, 9) for v in p) for p in som)


DROITES = {k: (P4x[k[0]], P4x[k[1]]) for k in ("WY", "XZ", "KM", "LN")}
vrais = {k for k, (a, b) in DROITES.items() if axe(a, b)}


def axes_du_choix(c_):
    return {d_ for d_ in DROITES if f"({d_[0]}{d_[1]})" in norm(c_)}


V.cle(EQ["x4"], [axes_du_choix(c_) == vrais for c_ in EQ["x4"]["choix"]])
L2 = reflet_v(P4x["L"], P4x["K"], P4x["M"])
V.ok(vrais == {"WY", "XZ"} and proche(L2, gx4["image"][1], 1e-9) and not proche(L2, P4x["N"], 1e-6)
     and all(proche(P4x[m_], ((P4x[a][0] + P4x[b][0]) / 2, (P4x[a][1] + P4x[b][1]) / 2)) for m_, a, b in ("WKL", "XLM", "YMN", "ZNK")),
     "x4 : W, X, Y, Z milieux ; axes trouvés en renvoyant les quatre sommets : (WY) et (XZ) seulement ; L' recalculé ≠ N")
gx5 = GEO["x5_corrige"]
P5x = gx5["pts"]
V.ok(Q and EQ["x5"]["choix"][EQ["x5"]["bonne"]].startswith("Tracer les perpendiculaires à $(KL)$")
     and egal(geom(P5x["K"], P5x["L"], P5x["N"]), 90) and egal(geom(P5x["L"], P5x["K"], P5x["M"]), 90)
     and not egal(geom(gx5["faux"][0], P5x["K"], gx5["faux"][1]), 90),
     "x5 : la bonne instruction trace les perpendiculaires ; le segment orange de 4,4 cm sans direction n'est pas perpendiculaire")
gx6 = GEO["x6_corrige"]
P6x = gx6["pts"]
reel = {k: (P6x[k][0] / sx, P6x[k][1] / sx) for k in P6x}
cotes6 = [dist(reel[a], reel[b]) for a, b in ("WX", "XY", "YZ", "ZW")]
angW = geom(reel["W"], reel["Z"], reel["X"])
V.cle(EQ["x6"], [max(cotes6) - min(cotes6) < 1e-9, "losange" in nature([reel[k] for k in "WXYZ"]),
                 {frozenset("WY"), frozenset("XZ")} == {frozenset(("WXYZ"[i], "WXYZ"[i + 2])) for i in range(2)},
                 "carré" in nature([reel[k] for k in "WXYZ"]), egal(cotes6[0], 3.2, 1e-9)])
V.ok(egal(dist(reel["K"], reel["W"]), 3.2, 1e-9) and egal(dist(reel["K"], reel["Z"]), 2.2, 1e-9) and cotes6[0] > 3.2 and round(angW) == 111,
     f"x6 : KW = 3,2 m et KZ = 2,2 m (moitiés), WX ≈ {cotes6[0]:.3f} m > 3,2 m ; angle en W ≈ {angW:.3f}° (pas droit)")
gx7 = GEO["x7_corrige"]
P7x = gx7["pts"]
aW, aY, aX = geom(P7x["W"], P7x["Z"], P7x["X"]), geom(P7x["Y"], P7x["X"], P7x["Z"]), geom(P7x["X"], P7x["Y"], P7x["W"])
V.ok(round(aW) == degres(EQ["x7"]["enonce"])[0] and egal(aW, aY, 1e-9) and egal(aX, 180 - aW, 1e-9),
     f"x7 : sur le plan, angle en W remesuré {aW:.3f}° (arrondi 111, donné) ; angle opposé en Y identique ; angles en X et Z : {aX:.3f}°")
V.saisies(EQ["x7"], sp.Integer(round(aY)))
V.ok([nb(r_) for r_ in EQ["x7"]["refusees"]] == [180 - 111, 360 - 111, 90, Fr(111, 2)], "x7 : refusées 69 (angle voisin), 249, 90, 55,5")
gx8 = GEO["x8_corrige"]
P8x = gx8["pts"]
r8 = nombres(EQ["x8"]["enonce"])
V.ok(r8 == [KL, KL / 2] and egal(dist(P8x["Z"], P8x["X"]), float(KL) * sx), "x8 : diagonale [XZ] de 6,4 cm (= KL) et rayon 3,2 cm")
V.vf(EQ["x8"], 2 * r8[1] > r8[0])
rWX = math.hypot(float(KL) / 2, float(LM) / 2)
V.ok(egal(dist(P8x["Z"], P8x["W"]), rWX * sx) and egal(dist(P8x["X"], P8x["Y"]), rWX * sx) and 2 * rWX > float(KL)
     and egal(gx8["compas"][0][1] * 2, dist(P8x["Z"], P8x["X"])),
     "x8 : arcs orange de rayon 3,2 tangents au milieu de [XZ] ; arcs verts de rayon WX qui se coupent en W et Y")

# ================================================================ données
V.titre("Données")
DON = [r"$JK = 4{,}7\ \text{cm}$", r"$DE = 5{,}8\ \text{cm}$", r"$EF = 3{,}3\ \text{cm}$", r"$6{,}7\ \text{cm}$ sur $3{,}4\ \text{cm}$",
       r"$[GK]$ de $7{,}2\ \text{cm}$", r"rayon $4{,}6\ \text{cm}$", r"$KL = 6{,}4\ \text{m}$", r"$LM = 4{,}4\ \text{m}$",
       r"$\widehat{ZWX} = 111^\circ$"]
DEJA = [r"$PQ = 7$ cm", r"$QR = 4$ cm", r"$5$ cm sur $3$ cm", r"diagonale $[AC]$ de $6$ cm", r"côté $4$ cm", r"$AB = 6$ cm"]
controle_donnees(DON, DEJA, "PQ = 7 cm, QR = 4 cm, 5 cm sur 3 cm, diagonale de 6 cm, carré de côté 4 cm, AB = 6 cm")
SRC_NB = set(re.findall(NUM, tout)) - set(re.findall(r"\d{4}", tout))
txt_q = " ".join(str(v_) for q_ in V.QUESTIONS for k_, v_ in q_.items() if k_ not in ("figure", "figure_corrige", "id")) + EXO["contexte"]
txt_q = re.sub(r"(\d),(\d)", r"\1{,}\2", txt_q)
NB_Q = set(re.findall(NUM, txt_q))
INHERENTS = {str(k) for k in range(13)} | {"60", "90", "180", "360"}
pris = sorted(NB_Q - INHERENTS & SRC_NB)
V.ok(not pris, f"les {len(NB_Q - INHERENTS)} nombres des questions (données, résultats, distracteurs) n'apparaissent nulle part "
     f"dans le cours, les exercices et la fiche {pris}")
noms_src = set(re.findall(r"\$([A-Z]{4})\$", tout))
noms_q = set(re.findall(r"\$([A-Z]{4})\$", txt_q))
V.ok(not (noms_q & noms_src), f"noms de quadrilatères différents de ceux des sources {sorted(noms_q & noms_src)}")
V.ok("Léa" not in txt_q, "situations des exercices non reprises (tracé de Léa)")

# ================================================================ figures
fin_figures()
ENONCES = [n_ for n_ in FIG if n_.endswith("_enonce")]
V.ok(all("otGreen" not in FIG[n_] and "otOrange" not in FIG[n_] for n_ in ENONCES),
     f"les {len(ENONCES)} figures d'énoncé sont sans vert ni orange (aucun élément de réponse)")
V.ok("Stealth" not in FIG["a1_enonce"] and "dash pattern" not in FIG["a1_enonce"] and "rectangle" not in FIG["a5_enonce"]
     and "losange" not in FIG["a5_enonce"] and "C'" not in FIG["b2_enonce"] and "103" not in FIG["b5_enonce"]
     and "{$N$}" not in FIG["b3_enonce"], "énoncés : ni sens du contour, ni verdict, ni pliage, ni angle, ni point N")
V.ok(all("otGreen" in FIG[n_] for n_ in FIG if n_.endswith("_corrige")), "chaque corrigé est complété en vert foncé")
V.fin()
