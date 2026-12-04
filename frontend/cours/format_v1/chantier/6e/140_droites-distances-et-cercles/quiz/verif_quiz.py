# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Droites, distances et cercles » (6e, notion 140).

Positions des droites recalculées à partir des coordonnées dessinées (parallèles : produit vectoriel nul ;
perpendiculaires : produit scalaire nul ; angle droit codé au point d'intersection réel) ; propriétés appliquées
par un raisonnement automatique (une perpendiculaire change la direction, une parallèle la garde) à partir des
seules données de l'énoncé ou des seuls codages ; notations relues (droite, segment, demi-droite, longueur) ;
longueurs mesurées sur les figures à l'échelle ; milieu ; inégalité AC + CB ≥ AB ; intersections de deux cercles
recalculées ; programme de construction exécuté dans tous les ordres (un seul convient) ; cercle et disque ;
appariements uniques ; données absentes du cours, des exercices et de la fiche ; figures d'énoncé sans la
réponse ; jamais « brevet ».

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
GEO = FM.GEO
EPS = 1e-9
NOMBRE = r"(\d+(?:\{,\}\d+)?)"


def nb(t_):
    return Fr(t_.replace(BS + ",", "").replace("{,}", "."))


def longueurs(s_):
    r"""Nombres suivis d'une unité de longueur : « $3{,}8\ \text{cm}$ » -> 3,8."""
    return [nb(m_.group(1)) for m_ in re.finditer(NOMBRE + r"\\ \\text\{(?:cm|m)\}", s_)]


def nommees(s_):
    r"""Longueurs nommées : « $IJ = 8{,}3\ \text{cm}$ » -> {"IJ": 8,3}."""
    return {m_.group(1): nb(m_.group(2)) for m_ in re.finditer(r"([A-Z]{2}) = " + NOMBRE + r"\\ \\text\{(?:cm|m)\}", s_)}


def dist(p, q):
    return math.hypot(q[0] - p[0], q[1] - p[1])


def vect(sg):
    return (sg[1][0] - sg[0][0], sg[1][1] - sg[0][1])


def para(s1, s2):
    u, v = vect(s1), vect(s2)
    return abs(u[0] * v[1] - u[1] * v[0]) / (math.hypot(*u) * math.hypot(*v)) < EPS


def perp(s1, s2):
    u, v = vect(s1), vect(s2)
    return abs(u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v)) < EPS


def sur_droite(p, sg):
    u = vect(sg)
    w = (p[0] - sg[0][0], p[1] - sg[0][1])
    return abs(u[0] * w[1] - u[1] * w[0]) / math.hypot(*u) < 1e-7


def sur_segment(p, sg, strict=True):
    if not sur_droite(p, sg):
        return False
    u = vect(sg)
    t_ = ((p[0] - sg[0][0]) * u[0] + (p[1] - sg[0][1]) * u[1]) / (u[0] ** 2 + u[1] ** 2)
    return (EPS < t_ < 1 - EPS) if strict else (-EPS <= t_ <= 1 + EPS)


def dist_droite(p, sg):
    u = vect(sg)
    w = (p[0] - sg[0][0], p[1] - sg[0][1])
    return abs(u[0] * w[1] - u[1] * w[0]) / math.hypot(*u)


def intersection(s1, s2):
    (x1, y1), (x2, y2) = s1
    (x3, y3), (x4, y4) = s2
    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    a_, b_ = x1 * y2 - y1 * x2, x3 * y4 - y3 * x4
    return ((a_ * (x3 - x4) - (x1 - x2) * b_) / den, (a_ * (y3 - y4) - (y1 - y2) * b_) / den)


def proche(p, q, tol=1e-7):
    return dist(p, q) < tol


def raisonnement(relations):
    """relations : (x, y, "perp" | "para"). Directions comptées modulo 2 : une perpendiculaire change la direction,
    une parallèle la garde (propriétés 1 à 3 du cours). Renvoie lien(x, y) -> "para", "perp" ou None (rien ne se déduit)."""
    parent = {}

    def racine(x):
        parent.setdefault(x, (x, 0))
        p_, d_ = parent[x]
        if p_ == x:
            return x, 0
        r_, d2 = racine(p_)
        parent[x] = (r_, d_ ^ d2)
        return r_, d_ ^ d2

    for x, y, t_ in relations:
        (rx, dx), (ry, dy) = racine(x), racine(y)
        if rx != ry:
            parent[rx] = (ry, dx ^ dy ^ (t_ == "perp"))

    def lien(x, y):
        (rx, dx), (ry, dy) = racine(x), racine(y)
        return None if rx != ry else ("perp" if dx ^ dy else "para")
    return lien


DROITE = r"\((\w'?|\\Delta)\)"
REL = re.compile(r"\$" + DROITE + r" (\\perp|\\mathbin\{//\}) " + DROITE + r"\$")


def rels(s_):
    return [(m_.group(1).replace(BS, ""), m_.group(3).replace(BS, ""), "perp" if "perp" in m_.group(2) else "para")
            for m_ in REL.finditer(s_)]


def codes_justes(nom):
    """Chaque angle droit codé (ou déduit) est au point d'intersection des deux droites et elles y sont perpendiculaires."""
    g = GEO[nom]
    mal = []
    for n1, n2, b_ in g["droits"] + g.get("deduits", []):
        s1, s2 = g["droites"][n1], g["droites"][n2]
        if not (perp(s1, s2) and sur_droite(b_, s1) and sur_droite(b_, s2)):
            mal.append((n1, n2))
    return mal


# ================================================================ quiz 1
V.titre("Quiz 1 : notations, perpendiculaires et parallèles")
g1 = GEO["a1_enonce"]
W1, T1 = g1["pts"]["W"], g1["pts"]["T"]
r1 = g1["droites"]["rayon"]
origine = [n_ for n_, p_ in g1["pts"].items() if proche(p_, r1[0])]
V.ok(origine == ["W"] and sur_segment(T1, r1) and dist(r1[0], r1[1]) > dist(W1, T1) + 1 and GEO["a1_corrige"]["droites"]["rayon"] == r1,
     "a1 : le tracé commence au point W (seul point à une extrémité), passe par T et continue au-delà jusqu'au bord de la figure")
V.cle(Q["a1"], [c_ == "$[%s%s)$" % (origine[0], "T") for c_ in Q["a1"]["choix"]])
V.ok(Q["a1"]["choix"][1:] == ["$[TW)$", "$(WT)$", "$[WT]$"], "a1 : distracteurs = origine échangée, droite, segment")
V.ok(not [t_ for t_ in textes(FIG["a1_enonce"]) if t_ not in ("$T$", "$W$")], "a1 : l'énoncé ne nomme que les points (ni « origine », ni notation)")

g2 = GEO["a2_enonce"]
d_, d2 = g2["droites"]["d"], g2["droites"]["d'"]
I2 = intersection(d_, d2)
xmax = max(p_[0] for s_ in (d_, d2) for p_ in s_)
V.vf(Q["a2"], para(d_, d2))
V.ok(not para(d_, d2) and I2[0] > xmax + .5 and proche(GEO["a2_corrige"]["pts"]["I"], I2)
     and dist_droite(d_[1], d2) < dist_droite(d_[0], d2),
     f"a2 : (d) et (d') ne sont pas parallèles (l'écart diminue), elles se coupent en I d'abscisse {I2[0]:.2f} cm, "
     f"au-delà de la fin du dessin de l'énoncé ({xmax} cm) ; I placé au bon endroit dans le corrigé")

lien3 = raisonnement(rels(Q["a3"]["enonce"]))
cand3 = re.findall(r"\$\((\w)\)\$", Q["a3"]["enonce"].split("Parmi")[1])
cible = re.search(r"parallèles à \$\((\w)\)\$", Q["a3"]["enonce"]).group(1)
paralleles = [c_ for c_ in cand3 if c_ != cible and lien3(c_, cible) == "para"]
V.saisies(Q["a3"], sp.Integer(len(paralleles)))
V.ok(paralleles == ["a", "c"] and lien3("e", "b") == "perp" and len(rels(Q["a3"]["enonce"])) == 4,
     "a3 : (a) // (b) (deux perpendiculaires à (d)), (c) // (b) (parallèles à une même droite), (e) ⊥ (b) : 2 droites")
g3 = GEO["a3_corrige"]
D3 = g3["droites"]
V.ok(all(para(D3[x_], D3[y_]) == (lien3(x_, y_) == "para") and perp(D3[x_], D3[y_]) == (lien3(x_, y_) == "perp")
         for x_ in "abcde" for y_ in "abcde" if x_ != y_)
     and sorted((a_, b_) for a_, b_, _ in g3["droits"]) == sorted((a_, b_) for a_, b_, t_ in rels(Q["a3"]["enonce"]) if t_ == "perp")
     and not codes_justes("a3_corrige"),
     "a3 : figure du corrigé conforme aux données (positions de toutes les droites deux à deux) ; angles droits codés = "
     "les trois perpendicularités de l'énoncé, chacun au point d'intersection réel")

NOTE = {"(": "la droite passant par $%s$ et $%s$", "[]": "le segment d'extrémités $%s$ et $%s$",
        "[)": "la demi-droite d'origine $%s$ passant par $%s$", "": "la longueur du segment $[%s%s]$"}


def notation(e_):
    m_ = re.fullmatch(r"\$([\[(]?)(\w)(\w)([\])]?)\$", e_)
    o_, x_, y_, f_ = m_.groups()
    cle_ = "(" if o_ == "(" else (o_ + f_)
    return NOTE[cle_] % (x_, y_)


att4 = [notation(g_) for g_ in Q["a4"]["gauche"]]
V.ok(att4 == Q["a4"]["droite"] and appariements([[a_ == d__ for d__ in Q["a4"]["droite"]] for a_ in att4]) == 1,
     "a4 : (HJ) droite, [HJ] segment, [JH) demi-droite d'origine J (le crochet du côté de l'origine), HJ longueur ; un seul appariement")
g4 = GEO["a4_corrige"]["droites"]
V.ok(g4["droite"][0][0] < 1.3 < 4.1 < g4["droite"][1][0] and (g4["segment"][0][0], g4["segment"][1][0]) == (1.3, 4.1)
     and g4["demi"][0][0] == 4.1 and g4["demi"][1][0] < 1.3,
     "a4 : figure — droite au-delà de H et de J, segment limité en H et J, demi-droite partant de J et dépassant H")

g5 = GEO["a5_enonce"]
lien5 = raisonnement([(a_, b_, "perp") for a_, b_, _ in g5["droits"]])
att5 = []
for c_ in Q["a5"]["choix"]:
    (x_, y_, t_), = rels(c_)
    att5.append(lien5(x_, y_) == t_)
V.cle(Q["a5"], att5)
D5 = g5["droites"]
V.ok(not codes_justes("a5_enonce") and not codes_justes("a5_corrige") and lien5("e", "d'") is None and not para(D5["e"], D5["d'"])
     and GEO["a5_corrige"]["deduits"] == [("f", "d", (D5["d"][0][0], D5["f"][0][1]))] and lien5("f", "d") == "perp"
     and len(g5["droits"]) == 3,
     "a5 : 3 angles droits codés, chacun au point d'intersection réel ; déduit des seuls codages : (d) // (d'), (f) ⊥ (d), "
     "(f) // (Δ) ; rien sur (e) (non codée, et réellement inclinée) ; angle vert du corrigé = (f) ⊥ (d) déduit")
V.ok(sum(1 for t_ in textes(FIG["a5_enonce"]) if t_.startswith("$(")) == 5 and "otGreen" not in FIG["a5_enonce"],
     "a5 : énoncé = 5 droites nommées et leurs codages, sans angle déduit")

# ================================================================ quiz 2
V.titre("Quiz 2 : distances, cercles et programmes")
r_b1 = longueurs(Q["b1"]["enonce"])[0]
V.cle(Q["b1"], [longueurs(c_)[0] == 2 * r_b1 for c_ in Q["b1"]["choix"]])
V.ok([longueurs(c_)[0] for c_ in Q["b1"]["choix"][1:]] == [r_b1 / 2, r_b1, 3 * r_b1],
     "b1 : 7,6 cm = 2 × 3,8 ; distracteurs = rayon divisé par 2, rayon, triple du rayon")
gb1 = GEO["b1_corrige"]
V.ok(abs(gb1["cercles"][0][1] - float(r_b1) * gb1["s"]) < EPS and proche(gb1["pts"]["O"], ((gb1["pts"]["A"][0] + gb1["pts"]["B"][0]) / 2, 0))
     and abs(dist(gb1["pts"]["A"], gb1["pts"]["B"]) - 2 * float(r_b1) * gb1["s"]) < EPS,
     "b1 : cercle dessiné de rayon 3,8 cm à l'échelle 1/2, diamètre [AB] passant par le centre O")

L2 = nommees(Q["b2"]["enonce"])
V.vf(Q["b2"], L2["IL"] + L2["LJ"] == L2["IJ"])
gb2 = GEO["b2_corrige"]
P2 = gb2["pts"]
V.ok(L2 == {"IJ": Fr("8.3"), "IL": Fr("3.6"), "LJ": Fr("4.7")}
     and all(abs(dist(P2[n_[0]], P2[n_[1]]) - float(v_) * gb2["s"]) < EPS for n_, v_ in L2.items())
     and sur_segment(P2["L"], (P2["I"], P2["J"])),
     "b2 : 3,6 + 4,7 = 8,3 = IJ, donc L ∈ [IJ] ; longueurs du corrigé à l'échelle et L sur le segment")

UV = longueurs(Q["b3"]["enonce"])[0]
V.saisies(Q["b3"], sp.Rational(UV.numerator, UV.denominator) / 2)
gb3 = GEO["b3_corrige"]
P3 = gb3["pts"]
V.ok(abs(dist(P3["U"], P3["V"]) - float(UV) * gb3["s"]) < EPS and proche(P3["M"], ((P3["U"][0] + P3["V"][0]) / 2, 0))
     and [Fr(r_.replace(",", ".")) for r_ in Q["b3"]["refusees"][:2]] == [UV, 2 * UV],
     "b3 : UM = 11,8 ÷ 2 = 5,9 cm ; M au milieu du segment dessiné à l'échelle ; refusées = UV, 2 × UV, 6,9 et 5,4")

ETAPES = [
    (r"Tracer un segment \$\[(\w)(\w)\]\$ de \$" + NOMBRE + r"\\ \\text\{cm\}\.\$",
     lambda m_: (set(), {m_.group(1), m_.group(2), "(%s%s)" % (m_.group(1), m_.group(2)), "[%s%s]" % (m_.group(1), m_.group(2))})),
    (r"Tracer la perpendiculaire \$\((\w)\)\$ à \$\((\w\w)\)\$ passant par \$(\w)\.\$",
     lambda m_: ({"(%s)" % m_.group(2), m_.group(3)}, {"(%s)" % m_.group(1)})),
    (r"Placer sur \$\((\w)\)\$ un point \$(\w)\$ tel que \$(\w)(\w) = " + NOMBRE + r"\\ \\text\{cm\}\.\$",
     lambda m_: ({"(%s)" % m_.group(1), m_.group(3)}, {m_.group(2)})),
    (r"Placer le milieu \$(\w)\$ du segment \$\[(\w)(\w)\]\.\$",
     lambda m_: ({m_.group(2), m_.group(3)}, {m_.group(1)})),
    (r"Tracer le cercle de centre \$(\w)\$ passant par \$(\w)\.\$",
     lambda m_: ({m_.group(1), m_.group(2)}, {"cercle"})),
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
V.ok(ordres == [(0, 1, 2, 3, 4)], f"b4 : programme exécuté dans les 120 ordres possibles : un seul convient, celui de la liste {ordres}")
gb4 = GEO["b4_corrige"]
P4, s4 = gb4["pts"], gb4["s"]
KL_, LN_ = longueurs(Q["b4"]["etapes"][0])[0], longueurs(Q["b4"]["etapes"][2])[0]
I4 = ((P4["K"][0] + P4["N"][0]) / 2, (P4["K"][1] + P4["N"][1]) / 2)
V.ok(abs(dist(P4["K"], P4["L"]) - float(KL_) * s4) < EPS and abs(dist(P4["L"], P4["N"]) - float(LN_) * s4) < EPS
     and perp((P4["K"], P4["L"]), (P4["L"], P4["N"])) and sur_droite(P4["N"], gb4["droites"]["d"]) and proche(P4["I"], I4)
     and proche(gb4["cercles"][0][0], I4) and abs(gb4["cercles"][0][1] - dist(I4, P4["K"])) < EPS and not codes_justes("b4_corrige")
     and all(f"{{{k}}};" in FIG["b4_corrige"] for k in "12345"),
     "b4 : figure = programme exécuté à l'échelle (KL = 5,4 cm, perpendiculaire en L codée, LN = 3,2 cm, I milieu de [KN], "
     "cercle de centre I passant par K) ; étapes numérotées de 1 à 5")

L5 = longueurs(Q["b5"]["enonce"])
GH5, rG, rH = L5
n5 = 2 if abs(rG - rH) < GH5 < rG + rH else (1 if GH5 in (rG + rH, abs(rG - rH)) else 0)
att_b5 = []
for c_ in Q["b5"]["choix"]:
    m_ = re.search(r"cercle de centre \$(\w)\$ et de rayon \$" + NOMBRE, c_)
    if m_:
        att_b5.append((m_.group(1), nb(m_.group(2))) in (("G", rG), ("H", rH)))
    elif "deux points" in c_:
        att_b5.append(n5 == 2)
    elif "segment" in c_:
        att_b5.append(rG + rH == GH5)
    elif "milieu" in c_:
        att_b5.append(GH5 / 2 == rG == rH)
V.cle(Q["b5"], att_b5)
gb5 = GEO["b5_corrige"]
P5, s5 = gb5["pts"], gb5["s"]
arcs = [tuple(float(v_) for v_ in m_.groups()) for m_ in re.finditer(
    r"\(([-\d.]+),([-\d.]+)\) arc\[start angle=([-\d.]+),end angle=([-\d.]+),radius=([\d.]+)\]", FIG["b5_corrige"])]
centres = [(x_ - r_ * math.cos(math.radians(a0)), y_ - r_ * math.sin(math.radians(a0)), a0, a1, r_) for x_, y_, a0, a1, r_ in arcs]


def dans_arc(p_, c_):
    a_ = math.degrees(math.atan2(p_[1] - c_[1], p_[0] - c_[0]))
    a_ = a_ if a_ >= c_[2] - 1e-6 else a_ + 360
    return c_[2] <= a_ <= c_[3] and abs(dist(p_, c_[:2]) - c_[4]) < 1e-3


V.ok(n5 == 2 and all(abs(dist(P5["G"], P5[n_]) - float(rG) * s5) < EPS and abs(dist(P5["H"], P5[n_]) - float(rH) * s5) < EPS for n_ in "YZ")
     and abs(dist(P5["G"], P5["H"]) - float(GH5) * s5) < EPS and len(centres) == 2
     and all(dans_arc(P5[n_], c_) for n_ in "YZ" for c_ in centres)
     and {(round(c_[0], 3), round(c_[1], 3)) for c_ in centres} == {(0.0, 0.0), (round(P5["H"][0], 3), 0.0)},
     "b5 : |4,2 − 2,9| < 6,4 < 4,2 + 2,9, donc deux points ; Y et Z à 4,2 cm de G et 2,9 cm de H à l'échelle, "
     "chacun sur les deux arcs dessinés (arcs centrés en G et en H)")
V.ok(set(GEO["b5_enonce"]["pts"]) == {"G", "H"} and "otGreen" not in FIG["b5_enonce"], "b5 : l'énoncé ne montre que [GH] et sa longueur")

# ================================================================ épreuve
V.titre("Épreuve : le jardin réaménagé")
m1 = re.search(r"part du portail \$(\w)\$ et s'arrête au kiosque \$(\w)\$", EQ["x1"]["enonce"])
V.cle(EQ["x1"], [c_ == "$[%s%s]$" % m1.groups() for c_ in EQ["x1"]["choix"]])
gx1 = GEO["x1_corrige"]
V.ok(gx1["droites"]["allee"] == (gx1["pts"]["A"], gx1["pts"]["K"]), "x1 : une allée limitée en A et en K est le segment [AK] (corrigé : trait de A à K)")

inst = re.search(r"« (.*?) »", EQ["x2"]["enonce"]).group(1)
V.vf(EQ["x2"], "centre" in inst and ("rayon" in inst or "passant par" in inst))
V.ok("rayon" not in inst and "passant" not in inst, "x2 : l'instruction donne le centre mais ni rayon ni point du cercle : elle ne suffit pas")

gx3 = GEO["x3_enonce"]
P6, s6 = gx3["pts"], gx3["s"]
dd = gx3["droites"]["d"]
L6 = {n_: dist(P6["B"], P6[n_]) / s6 for n_ in "HRT"}
V.ok(all(sur_droite(P6[n_], dd) for n_ in "HRT") and perp(gx3["droites"]["BH"], dd) and not codes_justes("x3_enonce")
     and [round(L6[n_], 9) for n_ in "HRT"] == [2.6, 3.3, 4.6] and abs(dist_droite(P6["B"], dd) / s6 - 2.6) < EPS,
     "x3 : H, R et T sur l'allée (d) ; [BH] perpendiculaire à (d), angle droit codé en H ; BH, BR, BT dessinés à l'échelle "
     "(2,6 ; 3,3 ; 4,6 m)")
V.cle(EQ["x3"], [abs(float(longueurs(c_)[0]) - dist_droite(P6["B"], dd) / s6) < EPS for c_ in EQ["x3"]["choix"]])
V.ok(longueurs(EQ["x3"]["choix"][3])[0] == (Fr("2.6") + Fr("3.3") + Fr("4.6")) / 3 and GEO["x3_corrige"]["pts"] == P6,
     "x3 : distracteurs = les deux chemins obliques et la moyenne des trois (3,5 m) ; corrigé sur la même figure")

ex4 = EQ["x4"]["enonce"]
m4 = re.search(r"\$\((\w)\)\$ et \$\((\w)\)\$ sont parallèles et l'allée \$\((\w)\)\$ est perpendiculaire à \$\((\w)\)\$", ex4)
a4_, b4_, c4_, a4b = m4.groups()
lien4 = raisonnement([(a4_, b4_, "para"), (c4_, a4b, "perp")])
PROP = {"Deux droites perpendiculaires à une même droite sont parallèles": ({"perp"}, "para"),
        "Si deux droites sont parallèles, toute perpendiculaire à l'une est perpendiculaire à l'autre": ({"para", "perp"}, "perp"),
        "Deux droites parallèles à une même droite sont parallèles": ({"para"}, "para")}
V.ok(all(p_ in cours or p_.replace("Si deux", "si deux") in cours for p_ in PROP) and EQ["x4"]["choix"][3] not in cours,
     "x4 : les trois propriétés proposées sont celles du cours, mot pour mot ; la quatrième est fausse (absente du cours)")
V.cle(EQ["x4"], [PROP.get(c_) == ({"para", "perp"}, lien4(c4_, b4_)) for c_ in EQ["x4"]["choix"]])
gx4 = GEO["x4_corrige"]
V.ok(lien4(c4_, b4_) == "perp" and para(gx4["droites"]["a"], gx4["droites"]["b"]) and not codes_justes("x4_corrige")
     and [(x_, y_) for x_, y_, _ in gx4["droits"]] == [("c", "a")] and [(x_, y_) for x_, y_, _ in gx4["deduits"]] == [("c", "b")],
     "x4 : données (a) // (b) et (c) ⊥ (a) → (c) ⊥ (b) ; seule la propriété « parallèles + perpendiculaire → perpendiculaire » "
     "convient ; figure : angle donné codé en bleu, angle déduit en vert, chacun à l'intersection réelle")

gx5 = GEO["x5_enonce"]
P7 = gx5["pts"]
R7 = gx5["cercles"][0][1]
sur_c = {n_ for n_, p_ in P7.items() if abs(dist(P7["O"], p_) - R7) < EPS}


def nature(e_):
    m_ = re.fullmatch(r"\$\[(\w)(\w)\]\$", e_)
    if not m_:
        n_ = re.search(r"\$(\w)\$", e_).group(1)
        return "un point du disque qui n'est pas sur le cercle" if dist(P7["O"], P7[n_]) < R7 - .3 else "?"
    x_, y_ = m_.groups()
    if x_ == "O" and y_ in sur_c:
        return "un rayon"
    if {x_, y_} <= sur_c:
        return "un diamètre" if sur_segment(P7["O"], (P7[x_], P7[y_])) else (
            "une corde qui n'est pas un diamètre" if dist_droite(P7["O"], (P7[x_], P7[y_])) > .3 else "?")
    return "?"


att7 = [nature(g_) for g_ in EQ["x5"]["gauche"]]
segs7 = [gx5["droites"][k] for k in ("OC", "DE", "CG")]
V.ok(att7 == EQ["x5"]["droite"] and appariements([[a_ == d__ for d__ in EQ["x5"]["droite"]] for a_ in att7]) == 1
     and sur_c == {"C", "G", "D", "E"} and min(dist_droite(P7["M"], s_) for s_ in segs7) > .3,
     "x5 : C, G, D, E sur le cercle ; [OC] va du centre au cercle (rayon) ; [DE] passe par O (diamètre) ; [CG] à plus de "
     "3 mm de O (corde, pas diamètre) ; M à l'intérieur, loin de tous les traits ; un seul appariement")
V.ok(not [t_ for t_ in textes(FIG["x5_enonce"]) if not re.fullmatch(r"\$\w\$", t_)] and "otGreen" not in FIG["x5_enonce"],
     "x5 : l'énoncé ne porte que les noms des points (ni « rayon », ni « corde », ni « diamètre »)")

ex6 = EQ["x6"]["enonce"]
r6, *d6 = longueurs(ex6)
noms6 = re.findall(r"\$(\w)\$", ex6.split("massifs de fleurs")[1].split("sont")[0])
D6 = dict(zip(noms6, d6))
arrose = {n_: v_ <= r6 for n_, v_ in D6.items()}
au_bord = {n_: v_ == r6 for n_, v_ in D6.items()}
att6 = []
for c_ in EQ["x6"]["choix"]:
    m_ = re.fullmatch(r"Le massif \$(\w)\$ est arrosé", c_)
    if m_:
        att6.append(arrose[m_.group(1)])
    else:
        m_ = re.fullmatch(r"\$(\w)\$ est sur le cercle de centre \$J\$ et de rayon \$" + NOMBRE + r"\\ \\text\{m\}\$", c_)
        att6.append(au_bord[m_.group(1)] and nb(m_.group(2)) == r6)
V.cle(EQ["x6"], att6)
gx6 = GEO["x6_corrige"]
P8, s8 = gx6["pts"], gx6["s"]
V.ok(noms6 == ["P", "Q", "V"] and d6 == [Fr("6.2"), 7, Fr("7.5")]
     and all(abs(dist(P8["J"], P8[n_]) - float(v_) * s8) < EPS for n_, v_ in D6.items())
     and abs(gx6["cercles"][0][1] - float(r6) * s8) < EPS and dist(P8["J"], P8["V"]) - gx6["cercles"][0][1] > .15,
     "x6 : P à 6,2 m (dedans), Q à 7 m (sur le cercle, donc arrosé), V à 7,5 m (dehors, à plus de 1,5 mm du cercle) ; "
     "distances et rayon à l'échelle")

L9 = nommees(EQ["x7"]["enonce"])
FS9 = L9["FK"] + L9["KS"]
FI9 = FS9 / 2
KI9 = abs(L9["FK"] - FI9)
V.saisies(EQ["x7"], sp.Rational(KI9.numerator, KI9.denominator))
gx7 = GEO["x7_corrige"]
P9, s9 = gx7["pts"], gx7["s"]
V.ok(FI9 < L9["FK"] and [Fr(r_.replace(",", ".")) for r_ in EQ["x7"]["refusees"][:2]] == [FI9, FS9]
     and abs(P9["K"][0] - float(L9["FK"]) * s9) < EPS and abs(P9["S"][0] - float(FS9) * s9) < EPS
     and abs(P9["I"][0] - float(FI9) * s9) < EPS and "I" not in GEO["x7_enonce"]["pts"]
     and GEO["x7_enonce"]["pts"] == {k: v for k, v in P9.items() if k != "I"},
     "x7 : FS = 15 + 10,6 = 25,6 ; FI = 12,8 < 15, donc I entre F et K ; KI = 15 − 12,8 = 2,2 m ; refusées = FI et FS ; "
     "points à l'échelle, I absent de l'énoncé")

ex8 = EQ["x8"]["enonce"]
rK = nb(re.search(NOMBRE + r"\\ \\text\{m\}\$ du kiosque", ex8).group(1))
rF = nb(re.search(NOMBRE + r"\\ \\text\{m\}\$ de la fontaine", ex8).group(1))
FK8 = nommees(ex8)["FK"]
V.vf(EQ["x8"], not (abs(rK - rF) <= FK8 <= rK + rF))
gx8 = GEO["x8_corrige"]
s10 = gx8["s"]
V.ok(FK8 == L9["FK"] and rK + rF < FK8 and abs(dist(gx8["pts"]["K"], gx8["pts"]["F"]) - float(FK8) * s10) < EPS
     and [round(c_[1] / s10, 9) for c_ in gx8["cercles"]] == [float(rK), float(rF)],
     "x8 : FK = 15 m (même jardin qu'en x7) ; 5,5 + 8,5 = 14 < 15 : les deux cercles n'ont aucun point commun ; arcs à l'échelle")

# ================================================================ données
V.titre("Données")
DON = [r"$3{,}8\ \text{cm}$", r"$IJ = 8{,}3\ \text{cm}$", r"$IL = 3{,}6\ \text{cm}$", r"$LJ = 4{,}7\ \text{cm}$",
       r"$11{,}8\ \text{cm}$", r"$5{,}4\ \text{cm}.$", r"$LN = 3{,}2\ \text{cm}.$", r"$6{,}4\ \text{cm}$", r"$4{,}2\ \text{cm}$",
       r"$2{,}9\ \text{cm}$", r"$2{,}6\ \text{m}$", r"$3{,}3\ \text{m}$", r"$4{,}6\ \text{m}$", r"$6{,}2\ \text{m}$",
       r"$7{,}5\ \text{m}$", r"$FK = 15\ \text{m}$", r"$KS = 10{,}6\ \text{m}$", r"$5{,}5\ \text{m}$", r"$8{,}5\ \text{m}$"]
DEJA = [r"$AB = 6{,}8$ cm", r"$7{,}4$ cm", r"$RI = 2{,}8$ cm", r"$AC = 2{,}5$ cm", r"$DB = 4{,}4$ cm", r"$OG = 3{,}1$ cm",
        r"$AB = 12$ m", r"$BC = 8$ m", r"$ST = 3$ cm", r"$AB = 5$ cm"]
controle_donnees(DON, DEJA, "milieu de 6,8 cm ; segment de 7,4 cm ; RI = 2,8 cm ; AC = 2,5 cm ; DB = 4,4 cm ; OG = 3,1 cm ; "
                 "enclos de 12 m sur 8 m ; ST = 3 cm ; AB = 5 cm")


def clair(s_):
    t_ = s_.replace(NB, " ").replace("$", "").replace("{,}", ",").replace(BS + "text{", "").replace(BS + " ", " ").replace(BS + ",", " ")
    return re.sub(r"\s+", " ", t_)


SRC = clair(tout)
VALEURS = ["3,8", "7,6", "8,3", "3,6", "4,7", "11,8", "5,9", "5,4", "3,2", "6,4", "4,2", "2,9", "7,1", "2,6", "3,3", "4,6",
           "3,5", "6,2", "7,5", "10,6", "25,6", "12,8", "2,2", "5,5", "8,5", "15 m", "7 m", "14"]
pris = [v_ for v_ in VALEURS if re.search(r"(?<![\d,])" + r"\s*".join(map(re.escape, v_.split())) + r"(?![\d,])", SRC)]
V.ok(not pris, f"les {len(VALEURS)} nombres des questions (données, résultats, distracteurs) n'apparaissent nulle part "
     f"dans le cours, les exercices et la fiche, même sans unité {pris}")
LETTRES = ["[RS]", "chèvre", "nageur", "trésor", "pirate"]
V.ok(not [m_ for m_ in LETTRES if m_ in " ".join(str(v_) for q_ in V.QUESTIONS for v_ in q_.values())],
     "situations des exercices non reprises (segment [RS], chèvre, nageur, carte au trésor, pirates)")

# ================================================================ figures
fin_figures()
ENONCES = [n_ for n_ in FIG if n_.endswith("_enonce")]
V.ok(all("otGreen" not in FIG[n_] and "otOrange" not in FIG[n_] for n_ in ENONCES),
     f"les {len(ENONCES)} figures d'énoncé sont sans vert ni orange (aucun élément de réponse)")
V.ok(all("otGreen" in FIG[n_] for n_ in FIG if n_.endswith("_corrige")), "chaque corrigé est complété en vert foncé")
V.ok(not [n_ for n_ in GEO if codes_justes(n_)], "tous les angles droits codés ou déduits sont à une intersection réelle, entre deux droites perpendiculaires")
V.fin()
