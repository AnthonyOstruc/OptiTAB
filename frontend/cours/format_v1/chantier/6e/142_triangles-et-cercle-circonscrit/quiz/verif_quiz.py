# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Triangles et cercle circonscrit » (6e, notion 142).

Longueurs et angles remesurés sur les coordonnées dessinées (échelles comprises) ; codages contrôlés (mêmes traits =
mêmes longueurs, angles droits codés à 90°) ; natures déduites des seules données ou des seuls codages ; inégalité
triangulaire ; somme des angles ; demi-droites qui se coupent ou non ; médiatrices (perpendiculaires au côté en son
milieu) et centre du cercle circonscrit recalculés ; cercle passant par les trois sommets ; étapes exécutées dans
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


def proche(p, q):
    return dist(p, q) < EPS


def degres(s_):
    return [int(m_) for m_ in re.findall(r"(\d+)\^" + BS + BS + r"circ", s_)]


def nb(t_):
    return Fr(t_.replace("{,}", ".").replace(",", "."))


def nombres(s_):
    return [nb(m_) for m_ in re.findall(r"\d+(?:\{,\}\d+)?", s_)]


def nom_de(g, p):
    noms = [k for k, v in g["pts"].items() if proche(v, p)]
    return noms[0] if noms else None


def inter_demi(o1, p1, o2, p2):
    """Point commun des demi-droites [o1 p1) et [o2 p2) (None s'il n'y en a pas)."""
    u = (p1[0] - o1[0], p1[1] - o1[1])
    v = (p2[0] - o2[0], p2[1] - o2[1])
    det = u[0] * (-v[1]) - u[1] * (-v[0])
    if abs(det) < 1e-12:
        return None
    w = (o2[0] - o1[0], o2[1] - o1[1])
    t_ = (w[0] * (-v[1]) - w[1] * (-v[0])) / det
    s_ = (u[0] * w[1] - u[1] * w[0]) / det
    return (o1[0] + t_ * u[0], o1[1] + t_ * u[1]) if t_ > EPS and s_ > EPS else None


def inter_droites(a, b, c, d):
    u = (b[0] - a[0], b[1] - a[1])
    v = (d[0] - c[0], d[1] - c[1])
    det = u[0] * v[1] - u[1] * v[0]
    w = (c[0] - a[0], c[1] - a[1])
    t_ = (w[0] * v[1] - w[1] * v[0]) / det
    return (a[0] + t_ * u[0], a[1] + t_ * u[1])


def circonscrit(a, b, c):
    """Centre recalculé indépendamment : intersection des médiatrices de [ab] et [ac]."""
    m1, m2 = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), ((a[0] + c[0]) / 2, (a[1] + c[1]) / 2)
    n1, n2 = (m1[0] - (b[1] - a[1]), m1[1] + (b[0] - a[0])), (m2[0] - (c[1] - a[1]), m2[1] + (c[0] - a[0]))
    return inter_droites(m1, n1, m2, n2)


def sur_med(o, p, q):
    return egal(dist(o, p), dist(o, q))


def interieur(o, a, b, c):
    def cote(p, q, r):
        return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    s1, s2, s3 = cote(a, b, o), cote(b, c, o), cote(c, a, o)
    return (s1 > 0 and s2 > 0 and s3 > 0) or (s1 < 0 and s2 < 0 and s3 < 0)


# ================================================================ figures : mesures, codages, médiatrices, cercles
V.titre("Figures : longueurs, angles, codages")
tous = [(n_, a_) for n_ in GEO for a_ in GEO[n_]["angles"]]
faux = [(n_, a_[3], round(mesure(*a_[:3]), 4)) for n_, a_ in tous if not egal(mesure(*a_[:3]), a_[3])]
V.ok(not faux and len(tous) >= 18, f"les {len(tous)} angles annoncés sur les figures sont dessinés à leur vraie mesure {faux}")
segs = [(n_, sg) for n_ in GEO for sg in GEO[n_]["segs"]]
faux = [(n_, sg[2]) for n_, sg in segs if not egal(dist(sg[0], sg[1]), float(sg[2]) * GEO[n_]["s"])]
V.ok(not faux and len(segs) >= 15, f"les {len(segs)} longueurs annoncées sont dessinées à l'échelle de leur figure {faux}")
fautes = []
for n_ in GEO:
    par_n = {}
    for p, q, k in GEO[n_]["ticks"]:
        # figure à plusieurs triangles séparés : les codages se comparent dans un même triangle
        grp = next((i_ for i_, c_ in enumerate(GEO[n_].get("cas", [])) if p in c_[1:] and q in c_[1:]), -1)
        par_n.setdefault((grp, k), []).append(dist(p, q))
    fautes += [n_ for k, L in par_n.items() if max(L) - min(L) > EPS]
V.ok(not fautes, f"codages : dans chaque figure, les segments marqués du même nombre de traits ont la même longueur {fautes}")
dr = [(n_, d_) for n_ in GEO for d_ in GEO[n_]["droits"]]
V.ok(dr and all(egal(geom(d_[1], d_[0], d_[2]), 90) for _, d_ in dr), f"les {len(dr)} angles droits codés mesurent bien 90°")
meds = [(n_, m_) for n_ in GEO for m_ in GEO[n_]["meds"]]
ok_m = all(abs((m_[3][0] - m_[2][0]) * (m_[1][0] - m_[0][0]) + (m_[3][1] - m_[2][1]) * (m_[1][1] - m_[0][1])) < EPS
           and egal(dist(m_[2], m_[0]), dist(m_[2], m_[1])) and egal(dist(m_[3], m_[0]), dist(m_[3], m_[1])) for _, m_ in meds)
V.ok(meds and ok_m, f"les {len(meds)} médiatrices tracées sont perpendiculaires au côté et passent par son milieu "
     "(leurs extrémités sont à égale distance des deux sommets)")
cer = [n_ for n_ in GEO if GEO[n_]["cercles"] and {"A", "B", "C"} <= set(GEO[n_]["pts"])]
ok_c = all(proche(c_, circonscrit(*(GEO[n_]["pts"][k] for k in "ABC"))) and all(egal(r_, dist(c_, GEO[n_]["pts"][k])) for k in "ABC")
           for n_ in cer for c_, r_ in GEO[n_]["cercles"])
V.ok(len(cer) == 4 and ok_c, f"cercles circonscrits ({len(cer)} figures) : centre recalculé par les médiatrices, passent par A, B et C")
cp = [(n_, c_) for n_ in GEO for c_ in GEO[n_].get("compas", [])]
V.ok(cp and all(c_[2] > dist(c_[0], c_[1]) / 2 for _, c_ in cp), "arcs de compas : rayon plus grand que la moitié du côté (ils se coupent)")

# ================================================================ quiz 1
V.titre("Quiz 1 : triangles particuliers et constructions")
g1 = GEO["a1_enonce"]
codes1 = [frozenset((nom_de(g1, p), nom_de(g1, q))) for p, q, k in g1["ticks"]]
droits1 = [nom_de(g1, d_[1]) for d_ in g1["droits"]]


def iso_code(x):
    return sum(1 for c_ in codes1 if x in c_) >= 2


def nature1(c_):
    if "Équilatéral" in c_:
        return len(set(codes1)) == 3
    m_ = re.search(r"(Isocèle|Rectangle) en \$(\w)\$", c_)
    return iso_code(m_.group(2)) if m_.group(1) == "Isocèle" else m_.group(2) in droits1


V.cle(Q["a1"], [nature1(c_) for c_ in Q["a1"]["choix"]])
P1 = g1["pts"]
V.ok(set(codes1) == {frozenset("DE"), frozenset("DF")} and not droits1 and 0 < abs(dist(P1["E"], P1["F"]) - dist(P1["D"], P1["E"])) < .3,
     "a1 : seuls [DE] et [DF] sont codés (isocèle en D) ; [EF] dessiné presque égal mais non codé (le dessin ne prouve rien)")

g2 = GEO["a2_corrige"]
P2 = g2["pts"]
J2 = inter_demi(P2["K"], P2["J"], P2["L"], P2["J"])
V.vf(Q["a2"], inter_demi(P2["K"], P2["J"], *g2["faux"]) is not None)
V.ok(J2 is not None and proche(J2, P2["J"]) and P2["J"][1] > 0 and g2["faux"][1][1] < 0
     and degres(Q["a2"]["enonce"]) == [v_ for *_, v_ in g2["angles"]],
     "a2 : les deux demi-droites tracées du même côté se coupent en J ; tracée de l'autre côté, la seconde ne rencontre pas la première")

AB3, AC3 = nombres(Q["a3"]["enonce"])[:2]
V.saisies(Q["a3"], sp.Rational((AB3 + AC3).numerator, (AB3 + AC3).denominator))
g3 = GEO["a3_corrige"]
P3 = g3["pts"]
V.ok(egal(dist(P3["B"], P3["A"]) + dist(P3["A"], P3["C"]), dist(P3["B"], P3["C"])) and nb(Q["a3"]["refusees"][0]) == AB3 - AC3
     and AC3 + (AB3 - AC3) == AB3,
     "a3 : BC = 8,6 + 4,7 = 13,3 cm, A sur [BC] (dessin à l'échelle) ; refusé 3,9 : triangle aplati aussi, mais [BC] serait le plus petit côté")


def tri(PQ=None, PR=None, QR=None, Q90=False, P90=False):
    """Triangle PQR construit à partir des seules données (taille arbitraire si aucune longueur n'est donnée)."""
    if Q90:
        return {"P": (0.0, float(PQ)), "Q": (0.0, 0.0), "R": (float(QR), 0.0)}
    if P90:
        return {"P": (0.0, 0.0), "Q": (1.0, 0.0), "R": (0.0, 1.0)}
    x_ = float(QR) / 2 if PQ == PR else None
    return {"P": (x_, math.sqrt(float(PQ) ** 2 - x_ ** 2)), "Q": (0.0, 0.0), "R": (float(QR), 0.0)}


G4 = Q["a4"]["gauche"]
V.ok(G4[0] == r"$PQ = PR = 4{,}9\ \text{cm}$ et $QR = 3{,}6\ \text{cm}$" and G4[1] == r"$PQ = QR = PR = 4{,}9\ \text{cm}$"
     and G4[2].startswith(r"$\widehat{PQR} = 90^\circ$, $PQ = 3{,}6") and G4[3] == r"$\widehat{QPR} = 90^\circ$ et $PQ = PR$",
     "a4 : données des quatre triangles relues")
T4 = [tri(Fr("4.9"), Fr("4.9"), Fr("3.6")), tri(Fr("4.9"), Fr("4.9"), Fr("4.9")), tri(Fr("3.6"), None, Fr("4.9"), Q90=True), tri(P90=True)]


def natures(t):
    PQ, PR, QR = dist(t["P"], t["Q"]), dist(t["P"], t["R"]), dist(t["Q"], t["R"])
    return {"isocèle en $P$": egal(PQ, PR), "équilatéral": egal(PQ, PR) and egal(PQ, QR),
            "rectangle en $Q$": egal(geom(t["Q"], t["P"], t["R"]), 90),
            "isocèle rectangle en $P$": egal(PQ, PR) and egal(geom(t["P"], t["Q"], t["R"]), 90)}


app4 = [[natures(t)[d_] for d_ in Q["a4"]["droite"]] for t in T4]
V.ok(all(app4[i][i] for i in range(4)) and appariements(app4) == 1,
     "a4 : chaque triangle a la nature associée ; l'équilatéral et l'isocèle rectangle sont aussi isocèles, mais une seule association complète existe")
c4 = GEO["a4_corrige"]["cas"]
V.ok([leg for leg, *_ in c4] == Q["a4"]["droite"] and all(natures({"P": P_, "Q": Q_, "R": R_})[leg] for leg, P_, Q_, R_ in c4),
     "a4 : les quatre triangles du corrigé ont bien la nature écrite sous chacun")


def existe(c_):
    t_ = sorted(nombres(c_))
    return t_[2] < t_[0] + t_[1]


V.cle(Q["a5"], [existe(c_) for c_ in Q["a5"]["choix"]])
br = GEO["a5_corrige"]["barres"]
V.ok([tuple(Fr(str(v_)) for v_ in b_[0]) == tuple(nombres(c_)) for b_, c_ in zip(br, Q["a5"]["choix"])] == [True] * 5
     and all((b_[2] > b_[3] + EPS) == (b_[4] == "il existe") and (egal(b_[2], b_[3])) == (b_[4] == "aplati") for b_ in br),
     "a5 : barres du corrigé à l'échelle (somme des deux petites longueurs contre la plus grande) ; un aplati, un impossible")

# ================================================================ quiz 2
V.titre("Quiz 2 : angles et cercle circonscrit")
d1 = degres(Q["b1"]["enonce"])
V.cle(Q["b1"], [degres(c_)[0] == 180 - sum(d1) for c_ in Q["b1"]["choix"]])
V.ok(sorted(v_ for *_, v_ in GEO["b1_corrige"]["angles"]) == sorted(d1 + [180 - sum(d1)]),
     "b1 : triangle RST dessiné avec ses trois angles, 43° + 69° + 68° = 180°")

d2 = degres(Q["b2"]["enonce"])
V.vf(Q["b2"], sum(d2) < 180)
gb2 = GEO["b2_corrige"]
V.ok(inter_demi(*gb2["rayons"][0], *gb2["rayons"][1]) is None and sum(d2) == 181,
     "b2 : 94 + 87 = 181 > 180 ; les deux côtés dessinés depuis [BC] ne se coupent pas")

d3 = degres(Q["b3"]["enonce"])[0]
V.saisies(Q["b3"], sp.Rational(180 - d3, 2))
gb3 = GEO["b3_enonce"]
P3_ = gb3["pts"]
V.ok(egal(dist(P3_["L"], P3_["M"]), dist(P3_["L"], P3_["N"])) and egal(geom(P3_["L"], P3_["M"], P3_["N"]), d3)
     and egal(geom(P3_["M"], P3_["L"], P3_["N"]), (180 - d3) / 2) and Q["b3"]["refusees"][0] == str(180 - d3),
     "b3 : LMN dessiné isocèle en L (LM = LN codés) avec 46° ; angles à la base remesurés : 67° ; refusé 134 (les deux ensemble)")

ETAPES = [
    (r"Construire le triangle \$ABC\.\$", lambda m_: (set(), {"triangle"})),
    (r"Tracer au compas les médiatrices de \$\[AB\]\$ et de \$\[BC\]\.\$", lambda m_: ({"triangle"}, {"médiatrices"})),
    (r"Placer leur point d'intersection \$O\.\$", lambda m_: ({"médiatrices"}, {"O"})),
    (r"Tracer le cercle de centre \$O\$ passant par \$A\.\$", lambda m_: ({"O"}, {"cercle"})),
    (r"Vérifier que ce cercle passe aussi par \$B\$ et par \$C\.\$", lambda m_: ({"cercle"}, {"contrôle"})),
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
m4 = gb4["meds"]
O4 = inter_droites(m4[0][2], m4[0][3], m4[1][2], m4[1][3])
V.ok(proche(O4, gb4["pts"]["O"]) and len(gb4["compas"]) == 2,
     "b4 : les deux médiatrices tracées au compas se coupent au centre O du cercle dessiné")

gb5 = GEO["b5_enonce"]
P5 = gb5["pts"]
m5 = gb5["meds"]
O5 = inter_droites(m5[0][2], m5[0][3], m5[1][2], m5[1][3])
R5 = dist(O5, P5["A"])
mil5 = [((P5[a][0] + P5[b][0]) / 2, (P5[a][1] + P5[b][1]) / 2) for a, b in ("AB", "AC", "BC")]
V.cle(Q["b5"], [egal(dist(O5, P5["B"]), R5) and egal(dist(O5, P5["C"]), R5), sur_med(O5, P5["B"], P5["C"]),
                egal(dist(O5, P5["B"]), R5) and egal(dist(O5, P5["C"]), R5), proche(O5, mil5[2]),
                all(egal(dist(O5, m_), R5) for m_ in mil5)])
V.ok(proche(O5, P5["O"]) and {frozenset((nom_de(gb5, p), nom_de(gb5, q))) for p, q, *_ in m5} == {frozenset("AB"), frozenset("AC")}
     and interieur(O5, P5["A"], P5["B"], P5["C"]),
     "b5 : O est bien l'intersection des médiatrices de [AB] et [AC] dessinées ; triangle aux trois angles aigus, O à l'intérieur")

# ================================================================ épreuve
V.titre("Épreuve : trois refuges")
ctx = EXO["contexte"]
L_ctx = re.search(r"AB = AC = (\d+\{,\}\d+)" + BS + BS + r" " + BS + BS + r"text\{km\}", ctx)
AB_ = nb(L_ctx.group(1))
A_ = degres(ctx)[0]
BC_ = 2 * float(AB_) * math.sin(math.radians(A_ / 2))
V.cle(EQ["x1"], [True, A_ == 60, A_ == 90, egal(BC_, float(AB_))])
V.ok(A_ != 60 and not egal(BC_, float(AB_)), f"x1 : AB = AC = {AB_} km ; BC = {BC_:.2f} km ≠ AB, angle en A = {A_}° : isocèle en A seulement")
V.vf(EQ["x2"], all(d_ == (180 - A_) / 2 for d_ in degres(EQ["x2"]["enonce"])))
gx2 = GEO["x2_corrige"]
V.ok(sorted(round(mesure(*a_[:3]), 6) for a_ in gx2["angles"]) == sorted([A_, 63, 63]),
     "x2 : (180 − 54) ÷ 2 = 63 ; les trois angles remesurés sur le dessin")
n_long, n_ang = len(re.findall(r"AB = AC = ", ctx)) * 2, len(degres(ctx))
V.cle(EQ["x3"], [n_long == 2 and n_ang == 1, n_long == 3, n_long == 1 and n_ang == 2, False])
gx3 = GEO["x3_corrige"]
V.ok(egal(geom(gx3["pts"]["A"], gx3["pts"]["B"], gx3["pts"]["C"]), A_) and len(gx3["segs"]) == 2,
     "x3 : deux longueurs (AB, AC) et l'angle de sommet A, compris entre elles ; construction dessinée à l'échelle")
d4 = degres(EQ["x4"]["enonce"])[0]
V.saisies(EQ["x4"], sp.Integer(90 - d4))
gx4 = GEO["x4_corrige"]
V.ok(egal(geom(gx4["pts"]["D"], gx4["pts"]["A"], gx4["pts"]["B"]), 90) and egal(geom(gx4["pts"]["B"], gx4["pts"]["A"], gx4["pts"]["D"]), 90 - d4)
     and EQ["x4"]["refusees"][0] == str(180 - d4),
     "x4 : ABD dessiné rectangle en D ; angle en B remesuré 53° ; refusé 143 (angle droit oublié)")

gx5 = GEO["x5_corrige"]
P5x = gx5["pts"]
Ox = circonscrit(P5x["A"], P5x["B"], P5x["C"])


def equi(p):
    return egal(dist(p, P5x["A"]), dist(p, P5x["B"])) and egal(dist(p, P5x["A"]), dist(p, P5x["C"]))


a_, b_, c_ = dist(P5x["B"], P5x["C"]), dist(P5x["A"], P5x["C"]), dist(P5x["A"], P5x["B"])
inc = ((a_ * P5x["A"][0] + b_ * P5x["B"][0] + c_ * P5x["C"][0]) / (a_ + b_ + c_), (a_ * P5x["A"][1] + b_ * P5x["B"][1] + c_ * P5x["C"][1]) / (a_ + b_ + c_))
V.cle(EQ["x5"], [equi(Ox), equi(((P5x["B"][0] + P5x["C"][0]) / 2, (P5x["B"][1] + P5x["C"][1]) / 2)), equi(inc),
                 equi(((P5x["A"][0] + P5x["B"][0]) / 2, (P5x["A"][1] + P5x["B"][1]) / 2))])
V.ok(proche(Ox, P5x["O"]) and not proche(inc, Ox), "x5 : l'antenne dessinée est le point de concours des médiatrices ; le point des bissectrices est ailleurs")

gx6 = GEO["x6_enonce"]
P6 = gx6["pts"]
O6_ = P6["O"]
R6 = dist(O6_, P6["A"])
V.cle(EQ["x6"], [egal(dist(O6_, P6["B"]), R6) and egal(dist(O6_, P6["C"]), R6),
                 interieur(O6_, P6["A"], P6["B"], P6["C"]) and max(geom(P6[k], *(P6[j] for j in "ABC" if j != k)) for k in "ABC") < 90,
                 egal(dist(O6_, P6["B"]), dist(O6_, P6["C"])), proche(O6_, ((P6["B"][0] + P6["C"][0]) / 2, 0.0)),
                 egal(R6, dist(P6["A"], P6["B"]))])
V.ok(proche(O6_, circonscrit(P6["A"], P6["B"], P6["C"])), f"x6 : O dessiné au centre du cercle circonscrit ; rayon {R6 / gx6['s']:.2f} km < AB = 7,3 km")

d7 = A_ + 60
V.saisies(EQ["x7"], sp.Integer(d7))
gx7 = GEO["x7_corrige"]
P7 = gx7["pts"]


def cote7(p):
    return (P7["B"][0] - P7["A"][0]) * (p[1] - P7["A"][1]) - (P7["B"][1] - P7["A"][1]) * (p[0] - P7["A"][0])


V.ok(egal(dist(P7["A"], P7["E"]), dist(P7["A"], P7["B"])) and egal(dist(P7["B"], P7["E"]), dist(P7["A"], P7["B"]))
     and cote7(P7["E"]) * cote7(P7["C"]) < 0 and egal(geom(P7["A"], P7["C"], P7["E"]), d7) and EQ["x7"]["refusees"][0] == str(60 - A_),
     "x7 : ABE dessiné équilatéral, E de l'autre côté de (AB) que C ; CAE remesuré = 54 + 60 = 114° ; refusé 6 (soustraction)")

L8 = nombres(re.search(r"\$(\d+\{,\}\d+)" + BS + BS + r" " + BS + BS + r"text\{km\}\$", EQ["x8"]["enonce"]).group(1))[0]
V.vf(EQ["x8"], L8 >= 2 * AB_)
gx8 = GEO["x8_corrige"]
V.ok(egal(dist(*gx8["segs"][0][:2]), float(L8) * gx8["s"]) and all(egal(r_, float(AB_) * gx8["s"]) for _, r_ in gx8["cercles"])
     and dist(*gx8["segs"][0][:2]) > sum(r_ for _, r_ in gx8["cercles"]) and L8 - 2 * AB_ == Fr("0.6"),
     "x8 : 15,2 > 7,3 + 7,3 = 14,6 ; arcs de rayon 7,3 km à l'échelle, ils ne se rejoignent pas (il manque 0,6 km)")

# ================================================================ données
V.titre("Données")
DON = [r"$KL = 6{,}1\ \text{cm}$", r"$\widehat{JKL} = 38^\circ$", r"$\widehat{JLK} = 49^\circ$", r"$AB = 8{,}6\ \text{cm}$",
       r"$AC = 4{,}7\ \text{cm}$", r"$PQ = PR = 4{,}9\ \text{cm}$", r"$QR = 3{,}6\ \text{cm}$", r"$3{,}8$ ; $5{,}1$ ; $8{,}4$",
       r"$\widehat{R} = 43^\circ$", r"$\widehat{S} = 69^\circ$", r"$94^\circ$ et $87^\circ$", r"$\widehat{MLN} = 46^\circ$",
       r"$AB = AC = 7{,}3\ \text{km}$", r"$\widehat{BAC} = 54^\circ$", r"$\widehat{DAB} = 37^\circ$", r"$15{,}2\ \text{km}$"]
DEJA = [r"$PQ = 6$ cm", r"$PR = 3{,}5$ cm", r"$UV = 5$ cm", r"$\widehat{VUW} = 45^\circ$", r"$KL = 5{,}5$ cm",
        r"$\widehat{JKL} = 50^\circ$", r"$36^\circ$", r"$28^\circ$"]
controle_donnees(DON, DEJA, "PQ = 6 cm, PR = 3,5 cm, UV = 5 cm, 45°, KL = 5,5 cm, 50°, 36°, 28°")
SRC_NB = set(re.findall(NUM, tout)) - set(re.findall(r"\d{4}", tout))
txt_q = " ".join(str(v_) for q_ in V.QUESTIONS for k_, v_ in q_.items() if k_ not in ("figure", "figure_corrige", "id")) + EXO["contexte"]
txt_q = re.sub(r"(\d),(\d)", r"\1{,}\2", txt_q)
NB_Q = set(re.findall(NUM, txt_q))
INHERENTS = {str(k) for k in range(13)} | {"60", "90", "180", "360"}
pris = sorted(NB_Q - INHERENTS & SRC_NB)
V.ok(not pris, f"les {len(NB_Q - INHERENTS)} nombres des questions (données, résultats, distracteurs) n'apparaissent nulle part "
     f"dans le cours, les exercices et la fiche {pris}")
V.ok(not [m_ for m_ in ("assiette", "ficelle", "Nora") if m_ in txt_q], "situations des exercices non reprises (assiette, ficelle, Nora)")

# ================================================================ figures
fin_figures()
ENONCES = [n_ for n_ in FIG if n_.endswith("_enonce")]
V.ok(all("otGreen" not in FIG[n_] for n_ in ENONCES), f"les {len(ENONCES)} figures d'énoncé sont sans vert (aucun élément de réponse)")
rep_en = []
for n_ in ENONCES:
    q_ = Q.get(n_.split("_")[0]) or EQ.get(n_.split("_")[0])
    rep_en += [(n_, d_) for t_ in textes(FIG[n_]) for d_ in degres(t_) if d_ not in degres(q_["enonce"])]
V.ok(not rep_en and "otOrange" not in FIG["x6_enonce"] + FIG["b5_enonce"] + FIG["a1_enonce"],
     f"figures d'énoncé : seules les mesures données y sont écrites, aucun cercle ni troisième médiatrice {rep_en}")
V.ok(all("circle (" not in FIG[n_].replace("circle (0.055)", "").replace("circle (.055)", "") or n_ not in ("b5_enonce", "x6_enonce")
         for n_ in ENONCES) and not GEO["b5_enonce"]["cercles"] and not GEO["x6_enonce"]["cercles"] and len(GEO["b5_enonce"]["meds"]) == 2,
     "b5 et x6 : énoncés sans le cercle ni la médiatrice de [BC]")
V.ok(all("otGreen" in FIG[n_] for n_ in FIG if n_.endswith("_corrige")), "chaque corrigé est complété en vert foncé")
V.fin()
