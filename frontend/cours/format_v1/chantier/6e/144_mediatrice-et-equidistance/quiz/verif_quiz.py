# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Médiatrice et équidistance » (6e, notion 144).

Médiatrices dessinées remesurées (perpendiculaires au segment, par son milieu) ; codages contrôlés (mêmes traits =
mêmes longueurs, angles droits codés à 90°) ; longueurs remesurées sur les coordonnées (échelles comprises) ; arcs
de compas qui se coupent ou non selon l'écartement ; droites candidates testées (angle droit et milieu) ; distances
aux extrémités recalculées (équidistance, côté de la médiatrice) ; triangles isocèles et périmètres recalculés ;
intersection médiatrice-chemin recalculée ; étapes exécutées dans tous les ordres (un seul convient) ; appariements
uniques (lieux testés sur des points échantillons) ; données absentes du cours, des exercices et de la fiche ;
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


def dist(p, q):
    return math.hypot(q[0] - p[0], q[1] - p[1])


def egal(a, b, e=EPS):
    return abs(a - b) < e


def proche(p, q, e=EPS):
    return dist(p, q) < e


def nb(t_):
    return Fr(t_.replace("{,}", ".").replace(",", "."))


def nombres(s_):
    return [nb(m_) for m_ in re.findall(r"\d+(?:\{,\}\d+)?", s_)]


def rat(f_):
    return sp.Rational(f_.numerator, f_.denominator)


def mil(p, q):
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


def vec(p, q):
    return (q[0] - p[0], q[1] - p[1])


def perp(l_, p, q):
    u, v = vec(*l_), vec(p, q)
    return abs(u[0] * v[0] + u[1] * v[1]) < 1e-9 * math.hypot(*u) * math.hypot(*v)


def passe(l_, m):
    """Le point m est sur la droite qui porte l_ (distance à la droite nulle)."""
    u, w = vec(*l_), vec(l_[0], m)
    return abs(u[0] * w[1] - u[1] * w[0]) / math.hypot(*u) < EPS


def est_mediatrice(l_, p, q):
    return perp(l_, p, q) and passe(l_, mil(p, q))


def n_inter(r_, d_):
    """Nombre de points communs à deux cercles de même rayon r_ dont les centres sont à d_ l'un de l'autre."""
    return 0 if 2 * r_ < d_ else (1 if 2 * r_ == d_ else 2)


# ================================================================ figures : mesures, codages, médiatrices, arcs
V.titre("Figures : longueurs, codages, médiatrices, arcs")
segs = [(n_, sg) for n_ in GEO for sg in GEO[n_]["segs"]]
faux = [(n_, sg[2]) for n_, sg in segs if not egal(dist(sg[0], sg[1]), float(sg[2]) * GEO[n_]["s"])]
V.ok(not faux and len(segs) >= 30, f"les {len(segs)} longueurs annoncées sont dessinées à l'échelle de leur figure {faux}")
fautes = []
for n_ in GEO:
    par_n = {}
    for p, q, k in GEO[n_]["ticks"]:
        par_n.setdefault(k, []).append(dist(p, q))
    fautes += [n_ for k, L in par_n.items() if max(L) - min(L) > EPS]
nt = sum(len(GEO[n_]["ticks"]) for n_ in GEO)
V.ok(not fautes and nt >= 40, f"codages : dans chaque figure, les {nt} segments marqués du même nombre de traits ont la même longueur {fautes}")
dr = [(n_, d_) for n_ in GEO for d_ in GEO[n_]["droits"]]
V.ok(len(dr) >= 20 and all(perp((d_[1], d_[0]), d_[1], d_[2]) for _, d_ in dr), f"les {len(dr)} angles droits codés mesurent bien 90°")
meds = [(n_, m_) for n_ in GEO for m_ in GEO[n_]["meds"]]
V.ok(len(meds) >= 15 and all(est_mediatrice((m_[2], m_[3]), m_[0], m_[1]) for _, m_ in meds),
     f"les {len(meds)} médiatrices dessinées sont perpendiculaires au segment et passent par son milieu (remesuré)")
cps = [(n_, c_) for n_ in GEO for c_ in GEO[n_].get("compas", [])]
V.ok(len(cps) >= 4 and all(c_[3] == n_inter(c_[2], dist(c_[0], c_[1])) for _, c_ in cps),
     f"les {len(cps)} paires d'arcs de compas : deux points communs si l'écartement dépasse la moitié, aucun sinon")

# ================================================================ quiz 1
V.titre("Quiz 1 : la médiatrice et sa construction")
g1 = GEO["a1_enonce"]
X1, Y1 = g1["pts"]["X"], g1["pts"]["Y"]
D1 = g1["droites"]
v1 = [est_mediatrice(D1[k], X1, Y1) for k in ("d1", "d2", "d3")]
V.cle(Q["a1"], v1 + [not any(v1)])
M1 = mil(X1, Y1)
V.ok(perp(D1["d1"], X1, Y1) and not passe(D1["d1"], M1) and passe(D1["d2"], M1) and not perp(D1["d2"], X1, Y1),
     "a1 : (d1) perpendiculaire loin du milieu ; (d2) par le milieu mais penchée (remesuré)")
V.ok({tuple(d_[2]) for d_ in g1["droits"]} == {tuple(D1["d1"][1]), tuple(D1["d3"][1])} and len(g1["ticks"]) == 2
     and all(proche(t_[0], X1) or proche(t_[1], Y1) for t_ in g1["ticks"]),
     "a1 : angles droits codés sur (d1) et (d3) seulement ; petits traits sur les deux moitiés de [XY]")

g2 = GEO["a2_enonce"]
P2, s2 = g2["pts"], g2["s"]
d2 = g2["droites"]["d"]
V.ok(nombres(Q["a2"]["enonce"]) == [Fr("2.6"), Fr("3.1")] and egal(dist(P2["L"], P2["K"]) / s2, 2.6) and egal(dist(P2["K"], P2["M"]) / s2, 3.1),
     "a2 : LK = 2,6 cm et KM = 3,1 cm (énoncé = figure)")
V.ok(perp(d2, P2["L"], P2["M"]) and passe(d2, P2["K"]) and not passe(d2, mil(P2["L"], P2["M"])),
     "a2 : (d) perpendiculaire à [LM] en K, qui n'est pas le milieu")
V.vf(Q["a2"], est_mediatrice(d2, P2["L"], P2["M"]))
I2 = GEO["a2_corrige"]["pts"]["I"]
V.ok(egal(dist(P2["L"], I2) / s2, 2.85) and (Fr("2.6") + Fr("3.1")) / 2 == Fr("2.85") and "2{,}85" in Q["a2"]["explication"]
     and "5{,}7" in Q["a2"]["explication"], "a2 : vrai milieu à 2,85 cm de L (5,7 ÷ 2), dessiné et cité")

g3 = GEO["a3_enonce"]
P3, s3 = g3["pts"], g3["s"]
IG3 = nombres(Q["a3"]["enonce"])[0]
V.ok(proche(P3["I"], mil(P3["F"], P3["G"])) and est_mediatrice((g3["meds"][0][2], g3["meds"][0][3]), P3["F"], P3["G"])
     and egal(dist(P3["I"], P3["G"]) / s3, float(IG3)), "a3 : (d) médiatrice de [FG], I milieu, IG = 4,7 cm (remesuré)")
FG3 = dist(P3["F"], P3["G"]) / s3
V.ok(egal(FG3, 2 * float(IG3)), f"a3 : FG remesuré = {FG3:.4f} cm")
V.saisies(Q["a3"], rat(2 * IG3))

ETAPES = {
    "Régler le compas sur un écartement plus grand que la moitié de $ST.$": (set(), {"ecart"}),
    "Tracer deux arcs de centre $S$, de part et d'autre de $[ST].$": ({"ecart"}, {"arcsS"}),
    "Sans changer l'écartement, tracer deux arcs de centre $T$ qui coupent les premiers arcs en $H$ et en $K.$": ({"ecart", "arcsS"}, {"H", "K"}),
    "Tracer la droite $(HK).$": ({"H", "K"}, {"droite"}),
    "Coder l'angle droit et le milieu de $[ST].$": ({"droite"}, {"code"}),
}
BES = [ETAPES[e_] for e_ in Q["a4"]["etapes"]]


def executable(ordre):
    fait = set()
    for i in ordre:
        u_, p_ = BES[i]
        if not u_ <= fait:
            return False
        fait |= p_
    return True


ordres = [o_ for o_ in itertools.permutations(range(5)) if executable(o_)]
V.ok(ordres == [(0, 1, 2, 3, 4)], f"a4 : étapes exécutées dans les 120 ordres possibles : un seul convient, celui de la liste {ordres}")
g4 = GEO["a4_corrige"]
P4 = g4["pts"]
S4, T4, r4 = g4["compas"][0][:3]
V.ok(r4 > dist(S4, T4) / 2 and all(egal(dist(P4[k], P4[c]), r4) for k in "HK" for c in "ST")
     and all(passe((g4["meds"][0][2], g4["meds"][0][3]), P4[k]) for k in "HK"),
     "a4 : H et K à la même distance (l'écartement) de S et de T ; la droite (HK) est la médiatrice dessinée")

ch5 = [nombres(c_)[0] for c_ in Q["a5"]["choix"]]
NP5 = nombres(Q["a5"]["enonce"])[0]
V.cle(Q["a5"], [r_ > NP5 / 2 for r_ in ch5])
V.ok([n_inter(r_, NP5) for r_ in ch5] == [0, 1, 2, 2, 2] and ch5[-1] > NP5,
     "a5 : 2,9 cm : aucun point ; 3,3 cm : un seul (le milieu) ; 3,9, 5,1 et 7,3 cm : deux points (7,3 dépasse même [NP])")
g5 = GEO["a5_corrige"]
V.ok([(round(c_[2] / g5["s"], 6), c_[3]) for c_ in g5["compas"]] == [(2.9, 0), (3.9, 2)] and egal(dist(*GEO["a5_enonce"]["segs"][0][:2]) / g5["s"], 6.6),
     "a5 : schéma : arcs orange de 2,9 cm sans point commun, arcs verts de 3,9 cm qui se coupent (même échelle que [NP])")
V.ok("6{,}6 \\div 2 = 3{,}3" in Q["a5"]["explication"], "a5 : la moitié 6,6 ÷ 2 = 3,3 est calculée dans le corrigé")

# ================================================================ quiz 2
V.titre("Quiz 2 : équidistance, triangle isocèle et problèmes")
c1 = [nombres(c_) for c_ in Q["b1"]["choix"][:3]]
v1b = [a_ == b_ for a_, b_ in c1]
V.cle(Q["b1"], v1b + [not any(v1b)])
gb1 = GEO["b1_corrige"]
Pb1, sb1 = gb1["pts"], gb1["s"]
mb1 = (gb1["meds"][0][2], gb1["meds"][0][3])
V.ok(c1[2] == [Fr("2.3"), Fr("3.2")] and passe(mb1, Pb1["R"]) and not passe(mb1, Pb1["T"])
     and egal(dist(Pb1["T"], Pb1["E"]) / sb1, 3.9) and egal(dist(Pb1["T"], Pb1["G"]) / sb1, 4.1),
     "b1 : R (4,1 et 4,1) est sur la médiatrice dessinée ; T (3,9 et 4,1) n'y est pas ; W : 2,3 et 3,2, chiffres échangés")

gb2 = GEO["b2_enonce"]
Pb2 = gb2["pts"]
V.vf(Q["b2"], egal(dist(Pb2["J"], Pb2["L"]), dist(Pb2["J"], Pb2["N"])))
mb2 = GEO["b2_corrige"]["meds"][0]
V.ok(not gb2["meds"] and passe((mb2[2], mb2[3]), Pb2["J"]) and not perp((Pb2["L"], Pb2["N"]), (0, 0), (1, 0)),
     "b2 : énoncé sans médiatrice ; la médiatrice de [LN] passe bien par J ; base penchée (pas de lecture « à l'œil »)")

gb3 = GEO["b3_enonce"]
Pb3, sb3 = gb3["pts"], gb3["s"]
HW3, PER3 = nombres(Q["b3"]["enonce"])
YH3 = dist(Pb3["Y"], Pb3["H"]) / sb3
per_mes = (dist(Pb3["Y"], Pb3["H"]) + dist(Pb3["Y"], Pb3["W"]) + dist(Pb3["H"], Pb3["W"])) / sb3
V.ok(passe((gb3["meds"][0][2], gb3["meds"][0][3]), Pb3["Y"]) and egal(dist(Pb3["H"], Pb3["W"]) / sb3, float(HW3))
     and egal(per_mes, float(PER3)) and egal(YH3, float((PER3 - HW3) / 2)),
     f"b3 : Y sur la médiatrice de [HW] ; HW = 4,8 cm ; périmètre remesuré {per_mes:.4f} cm ; YH remesuré {YH3:.4f} cm")
V.saisies(Q["b3"], rat((PER3 - HW3) / 2))
V.ok([nb(r_) for r_ in Q["b3"]["refusees"]] == [PER3 / 2, PER3 - HW3, HW3], "b3 : refusées 8,8 (périmètre ÷ 2), 12,8 (sans partager), 4,8 (la base)")

gb4 = GEO["b4_corrige"]
Pb4 = gb4["pts"]
C4, F4, I4 = Pb4["C"], Pb4["F"], Pb4["I"]
r4b = gb4["cercles"][0][1]
yc = gb4["berge"][0][1]
V.ok(egal(r4b / gb4["s"], 2.9) and proche(I4, mil(C4, F4)), "b4 : cercle de rayon 2,9 cm à l'échelle ; I milieu de [CF]")
ml4 = (gb4["meds"][0][2], gb4["meds"][0][3])
h4 = math.sqrt(r4b ** 2 - I4[0] ** 2)
ech = {
    "med": [(I4[0], t_) for t_ in (-2.0, -1.0, -h4, -.4, 0.0, .4, h4, 1.0, 2.0, yc)],
    "cercle": [(C4[0] + r4b * math.cos(math.radians(a_)), C4[1] + r4b * math.sin(math.radians(a_))) for a_ in range(0, 360, 10)]
              + [(I4[0], h4), (I4[0], -h4)],
    "berge": [(x_ / 2, yc) for x_ in range(-4, 7)] + [(I4[0], yc)],
    "milieu": [I4],
}
TOUS = [p for v_ in ech.values() for p in v_]
conds = [lambda p: egal(dist(p, C4), dist(p, F4), 1e-9),
         lambda p: egal(dist(p, C4), r4b, 1e-9),
         lambda p: egal(p[1], yc, 1e-9),
         lambda p: egal(p[1], 0, 1e-9) and -1e-9 <= p[0] <= F4[0] + 1e-9 and egal(dist(p, C4), dist(p, F4), 1e-9)]
membres = [lambda p: passe(ml4, p), lambda p: egal(dist(p, C4), r4b, 1e-9), lambda p: egal(p[1], yc, 1e-9), lambda p: proche(p, I4, 1e-9)]
lieux = ["med", "cercle", "berge", "milieu"]
appl = [[all(conds[i](p) for p in ech[lieux[j]]) and all(membres[j](p) for p in TOUS if conds[i](p)) for j in range(4)] for i in range(4)]
V.ok(appariements(appl) == 1 and all(appl[i][i] for i in range(4)),
     "b4 : conditions testées sur des points de chaque lieu (médiatrice, cercle, berge, milieu) : une seule façon d'associer, celle de la liste")
V.ok(appl[0][3] is False and all(conds[0](p) for p in ech["milieu"]),
     "b4 : le milieu vérifie « à égale distance », mais ce n'est pas l'ensemble de ces points (piège)")

gb5 = GEO["b5_enonce"]
Pb5 = gb5["pts"]
proch = {k: dist(Pb5[k], Pb5["V"]) < dist(Pb5[k], Pb5["Z"]) - EPS for k in "KLNPS"}
V.cle(Q["b5"], [proch[norm(c_)] for c_ in Q["b5"]["choix"]])
V.ok(egal(dist(Pb5["N"], Pb5["V"]), dist(Pb5["N"], Pb5["Z"])) and dist(Pb5["L"], Pb5["V"]) > dist(Pb5["S"], Pb5["V"])
     and passe((gb5["meds"][0][2], gb5["meds"][0][3]), Pb5["N"]),
     f"b5 : N sur (d) ; L loin de V ({dist(Pb5['L'], Pb5['V']):.2f}) mais plus près de V que de Z ({dist(Pb5['L'], Pb5['Z']):.2f}) ; "
     f"S plus près de V que L ({dist(Pb5['S'], Pb5['V']):.2f}) et pourtant du côté de Z")

# ================================================================ épreuve
V.titre("Épreuve : une aire de jeux entre deux écoles")
DE = nombres(EXO["contexte"])[0]
gx = GEO["x4_corrige"]
Px, sx = gx["pts"], gx["s"]
Dx, Ex, Jx, Ox = Px["D"], Px["E"], Px["J"], Px["O"]
chx = gx["chemin"]
V.ok(egal(dist(Dx, Ex) / sx, float(DE)), "plan : DE = 7,2 cm à l'échelle")
cand1 = [(Ox, (Ox[0], 1.0)), (Dx, Ex), (Dx, (Dx[0], 1.0))]
V.cle(EQ["x1"], [est_mediatrice(l_, Dx, Ex) for l_ in cand1] + [False])
r2 = nombres(EQ["x2"]["enonce"])[0]
V.vf(EQ["x2"], r2 > DE / 2)
c2x = GEO["x2_corrige"]["compas"][0]
V.ok(egal(c2x[2] / sx, float(r2)) and c2x[3] == 2, "x2 : arcs de 4,3 cm à l'échelle du plan, deux points communs")
V.saisies(EQ["x3"], rat(DE / 2))
V.ok([nb(r_) for r_ in EQ["x3"]["refusees"]] == [Fr("3.1"), DE, 2 * DE], "x3 : refusées 3,1 (chiffre par chiffre), 7,2, 14,4")
A_, B_ = chx
t_ = (Ox[0] - A_[0]) / (B_[0] - A_[0])
Jc = (A_[0] + t_ * (B_[0] - A_[0]), A_[1] + t_ * (B_[1] - A_[1]))
V.ok(proche(Jc, Jx), "x4 : J recalculé = intersection de la médiatrice de [DE] et du chemin (p)")
u_ = vec(A_, B_)
k_ = ((Dx[0] - A_[0]) * u_[0] + (Dx[1] - A_[1]) * u_[1]) / (u_[0] ** 2 + u_[1] ** 2)
Hd = (A_[0] + k_ * u_[0], A_[1] + k_ * u_[1])


def sur_ch(p):
    return passe(chx, p)


def equi(p):
    return egal(dist(p, Dx), dist(p, Ex))


V.cle(EQ["x4"], [sur_ch(p) and equi(p) for p in (Jx, Ox, A_, Hd)])
V.ok(equi(Ox) and not sur_ch(Ox) and sur_ch(Hd) and not equi(Hd), "x4 : le milieu est équidistant mais hors du chemin ; le point du chemin le plus proche de D ne l'est pas")
JD = nombres(EQ["x5"]["enonce"])[0]
JDm, JEm = dist(Jx, Dx) / sx, dist(Jx, Ex) / sx
V.ok(egal(JDm, float(JD)) and egal(JEm, float(JD)), f"x5 : sur le plan, JD = {JDm:.4f} cm et JE = {JEm:.4f} cm (remesurés)")
V.saisies(EQ["x5"], rat(JD))
V.vf(EQ["x6"], egal(JDm, JEm) and egal(JEm, float(DE)))
V.ok(egal(JDm, JEm) and not egal(JDm, float(DE)), "x6 : isocèle en J (JD = JE), pas équilatéral (DE différent)")
PER = 2 * JD + DE
V.ok(egal((dist(Jx, Dx) + dist(Jx, Ex) + dist(Dx, Ex)) / sx, float(PER)), "x7 : périmètre remesuré sur le plan = 19,4 cm")
V.saisies(EQ["x7"], rat(PER))
V.ok([nb(r_) for r_ in EQ["x7"]["refusees"]] == [JD + DE, 2 * JD, PER - Fr("1.1"), PER + Fr("1.1")],
     "x7 : refusées 13,3 (un côté oublié), 12,2 (la base oubliée), 18,3 et 20,5 (retenue mal posée)")
r8 = nombres(EQ["x8"]["enonce"])[0]
n8 = n_inter(r8, DE)
V.cle(EQ["x8"], [True, True, n8 == 0, DE / 2 == r8, n8 == 2])
g8 = GEO["x8_corrige"]
D8 = g8["pts"]["D"]
m8 = (g8["meds"][0][2], g8["meds"][0][3])
V.ok(egal(g8["cercles"][0][1] / g8["s"], float(r8)) and g8["cercles"][0][1] < abs(m8[0][0] - D8[0]) and r8 < DE / 2,
     "x8 : le cercle de centre D et de rayon 3,3 cm n'atteint pas la médiatrice (à 3,6 cm de D) : aucun point")
V.ok(all(t_ in EXO["contexte"] for t_ in ("$D$", "$E$", "$(p)$", "$J$")) and all("J" in q_["enonce"] for q_ in EXO["questions"][3:7]),
     "épreuve : le contexte nomme les écoles D et E, le chemin (p) et l'aire de jeux J, reprise par les questions")

# ================================================================ données
V.titre("Données")
DON = [r"$7{,}2\ \text{cm}$", r"$4{,}3\ \text{cm}$", r"$JD = 6{,}1\ \text{cm}$", r"$3{,}3\ \text{cm}$ de $D$", r"$LK = 2{,}6\ \text{cm}$",
       r"$KM = 3{,}1\ \text{cm}$", r"$IG = 4{,}7\ \text{cm}$", r"$[NP]$ de $6{,}6\ \text{cm}$", r"$RE = 4{,}1\ \text{cm}$",
       r"$TE = 3{,}9\ \text{cm}$", r"$WE = 2{,}3\ \text{cm}$", r"$HW = 4{,}8\ \text{cm}$", r"$17{,}6\ \text{cm}$", r"$2{,}9\ \text{cm}$ de $C$"]
DEJA = [r"$[RS]$ de $5$ cm", r"$6{,}8 \div 2 = 3{,}4$", r"$TU = 3{,}8$ cm", r"$RU = RV = 4$ cm", r"$SU = 3$ cm",
        r"$[KL]$ mesure $6$ cm", r"$MA = 5$ cm", r"$NB = 4{,}2$ cm", r"$AB = 6$ cm"]
controle_donnees(DON, DEJA, "[RS] de 5 cm, 6,8 ÷ 2, TU = 3,8, RU = RV = 4, SU = 3, [KL] de 6 cm, MA = 5, NB = 4,2, AB = 6")
SRC_NB = set(re.findall(NUM, tout)) - set(re.findall(r"\d{4}", tout))
txt_q = " ".join(str(v_) for q_ in V.QUESTIONS for k_, v_ in q_.items() if k_ not in ("figure", "figure_corrige", "id")) + EXO["contexte"]
txt_q = re.sub(r"(\d),(\d)", r"\1{,}\2", txt_q)
NB_Q = set(re.findall(NUM, txt_q))
INHERENTS = {str(k) for k in range(13)} | {"60", "90", "180", "360"}
pris = sorted(NB_Q - INHERENTS & SRC_NB)
V.ok(not pris, f"les {len(NB_Q - INHERENTS)} nombres des questions (données, résultats, distracteurs) n'apparaissent nulle part "
     f"dans le cours, les exercices et la fiche {pris}")
seg_src = set(re.findall(r"\[([A-Z]{2})\]", tout))
seg_q = set(re.findall(r"\[([A-Z]{2})\]", txt_q))
V.ok(not (seg_q & seg_src), f"les {len(seg_q)} segments des questions ont des noms absents des sources {sorted(seg_q & seg_src)}")
tri_src = set(re.findall(r"\$([A-Z]{3})\$", tout))
tri_q = set(re.findall(r"\$([A-Z]{3})\$", txt_q))
V.ok(not (tri_q & tri_src), f"triangles des questions ({', '.join(sorted(tri_q))}) absents des sources {sorted(tri_q & tri_src)}")
pris_mots = [m_ for m_ in ("Tom", "Léo", "Inès", "Sarah", "borne", "mairie", "ruisseau", "abri", "fontaine", "square", "cerf-volant", "(PQ)")
             if m_ in txt_q]
V.ok(not pris_mots, f"situations et personnages des exercices et du cours non repris {pris_mots}")

# ================================================================ figures
fin_figures()
ENONCES = [n_ for n_ in FIG if n_.endswith("_enonce")]
V.ok(all("otGreen" not in FIG[n_] and "otOrange" not in FIG[n_] for n_ in ENONCES),
     f"les {len(ENONCES)} figures d'énoncé sont sans vert ni orange (aucun élément de réponse)")
V.ok("dash pattern" not in FIG["a1_enonce"] and "médiatrice" not in FIG["a2_enonce"] and "9{,}4" not in FIG["a3_enonce"]
     and "6{,}4" not in FIG["b3_enonce"] and "opacity" not in FIG["b5_enonce"] and "arc[" not in FIG["a5_enonce"],
     "énoncés : ni verdict, ni vraie médiatrice, ni longueur cherchée, ni demi-plan, ni arcs")
V.ok(all("otGreen" in FIG[n_] for n_ in FIG if n_.endswith("_corrige")), "chaque corrigé est complété en vert foncé")
V.fin()
