# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Symétrie axiale » (6e, notion 145).

Symétriques recalculés indépendamment (projection orthogonale) et contrôlés par la médiatrice (segment perpendiculaire
à l'axe, milieu sur l'axe) ; longueurs remesurées à l'échelle ; codages (mêmes traits = mêmes longueurs, angles
droits à 90°) ; angles, alignement, périmètres et aires recalculés sur les images ; axes de symétrie cherchés parmi
toutes les droites candidates (sommets, milieux, centre) et testés sur les sommets et les côtés ; pliage d'un
rectangle le long d'une diagonale ; étapes exécutées dans tous les ordres (un seul convient) ; appariements uniques ;
données absentes du cours, des exercices et de la fiche ; figures d'énoncé sans la réponse ; jamais « brevet ».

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
    u, w = vec(*l_), vec(l_[0], m)
    return abs(u[0] * w[1] - u[1] * w[0]) / math.hypot(*u) < EPS


def sym_v(p, a, b):
    """Symétrique recalculé indépendamment : par le projeté orthogonal H de p sur (ab), puis p' = 2H - p."""
    ux, uy = b[0] - a[0], b[1] - a[1]
    L = math.hypot(ux, uy)
    ux, uy = ux / L, uy / L
    d_ = (p[0] - a[0]) * ux + (p[1] - a[1]) * uy
    h = (a[0] + d_ * ux, a[1] + d_ * uy)
    return (2 * h[0] - p[0], 2 * h[1] - p[1])


def est_axe(poly, a, b):
    """(ab) est un axe de symétrie du polygone : les sommets et les côtés s'échangent."""
    n_ = len(poly)
    img = [sym_v(p, a, b) for p in poly]
    idx = []
    for q in img:
        k = [i for i, p in enumerate(poly) if proche(p, q, 1e-6)]
        if len(k) != 1:
            return False
        idx.append(k[0])
    cotes = {frozenset((i, (i + 1) % n_)) for i in range(n_)}
    return {frozenset((idx[i], idx[(i + 1) % n_])) for i in range(n_)} == cotes


def cle_droite(a, b):
    """Clé d'une droite : direction (mod 180°) et distance signée à l'origine, arrondies."""
    t = math.atan2(b[1] - a[1], b[0] - a[0]) % math.pi
    if abs(t - math.pi) < 1e-7:
        t = 0.0
    n = (-math.sin(t), math.cos(t))
    return (round(t, 6), round(a[0] * n[0] + a[1] * n[1], 6))


def axes_de(poly):
    """Tous les axes de symétrie, cherchés parmi les droites qui passent par deux points remarquables."""
    n_ = len(poly)
    rem = list(poly) + [mil(poly[i], poly[(i + 1) % n_]) for i in range(n_)] + \
        [(sum(p[0] for p in poly) / n_, sum(p[1] for p in poly) / n_)]
    trouves = {}
    for a, b in itertools.combinations(rem, 2):
        if dist(a, b) > 1e-6 and est_axe(poly, a, b):
            trouves[cle_droite(a, b)] = (a, b)
    return trouves


def aire(poly):
    return abs(sum(poly[i][0] * poly[(i + 1) % len(poly)][1] - poly[(i + 1) % len(poly)][0] * poly[i][1] for i in range(len(poly)))) / 2


def oriente(poly):
    return sum(poly[i][0] * poly[(i + 1) % len(poly)][1] - poly[(i + 1) % len(poly)][0] * poly[i][1] for i in range(len(poly)))


def geom(o, p, q):
    a1 = math.degrees(math.atan2(p[1] - o[1], p[0] - o[0]))
    a2 = math.degrees(math.atan2(q[1] - o[1], q[0] - o[0]))
    d = abs(a1 - a2) % 360
    return min(d, 360 - d)


def alignes(p, q, r):
    return abs((q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])) < 1e-9


# ================================================================ figures : symétriques, longueurs, codages
V.titre("Figures : symétriques, longueurs, codages")
ims = [(n_, im) for n_ in GEO for im in GEO[n_].get("images", [])]
faux = [(n_, im[0]) for n_, im in ims if not proche(im[2], sym_v(im[1], im[3], im[4]))]
V.ok(not faux and len(ims) >= 25, f"les {len(ims)} symétriques dessinés coïncident avec le calcul indépendant (projection sur l'axe) {faux}")
faux = [(n_, im[0]) for n_, im in ims if not proche(im[1], im[2])
        and not (perp((im[3], im[4]), im[1], im[2]) and passe((im[3], im[4]), mil(im[1], im[2])))]
V.ok(not faux, f"pour chacun, l'axe est la médiatrice du segment point-image (perpendiculaire, milieu sur l'axe) {faux}")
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
V.ok(not fautes and nt >= 10, f"codages : les {nt} segments marqués du même nombre de traits ont la même longueur {fautes}")
dr = [(n_, d_) for n_ in GEO for d_ in GEO[n_]["droits"]]
V.ok(len(dr) >= 8 and all(perp((d_[1], d_[0]), d_[1], d_[2]) for _, d_ in dr), f"les {len(dr)} angles droits codés mesurent bien 90°")
ang = [(n_, a_) for n_ in GEO for a_ in GEO[n_]["angles"]]
V.ok(len(ang) == 3 and all(egal(geom(a_[0], a_[1], a_[2]), a_[3], 1e-6) for _, a_ in ang), f"les {len(ang)} angles annoncés sont dessinés à leur vraie mesure")

# ================================================================ quiz 1
V.titre("Quiz 1 : figures symétriques et symétrique d'un point")
g1 = GEO["a1_corrige"]
P1, I1 = g1["figs"][0]
ax1 = g1["axe"]
glisse = [(p[0], p[1] + 1.3) for p in P1]
tr = [(p[0] + 3.6, p[1]) for p in P1]
gA2 = GEO["a2_enonce"]
V.cle(Q["a1"], [all(proche(sym_v(p, *ax1), q) for p, q in zip(P1, I1)),
                all(any(proche(p, q) for q in I1) for p in tr),
                proche(gA2["pts"]["V"], sym_v(gA2["pts"]["U"], *gA2["axe"])),
                all(any(proche(p, q) for q in I1) for p in glisse)])
V.ok(egal(aire(P1), aire(I1)) and oriente(P1) * oriente(I1) < 0 and egal(aire(tr), aire(P1)) and oriente(tr) * oriente(P1) > 0,
     "a1 : l'image a la même aire mais un sens de parcours inversé (retournée) ; la copie glissée garde son sens et ne coïncide pas")
U2, V2 = gA2["pts"]["U"], gA2["pts"]["V"]
ax2 = gA2["axe"]
V.ok(nombres(Q["a2"]["enonce"]) == [Fr("2.3")] and egal(abs(U2[0]) / gA2["s"], 2.3) and egal(abs(V2[0]) / gA2["s"], 2.3)
     and U2[0] * V2[0] < 0, "a2 : U et V à 2,3 cm de (d), de part et d'autre (remesuré)")
V.vf(Q["a2"], proche(V2, sym_v(U2, *ax2)))
V.ok(not perp(ax2, U2, V2), "a2 : [UV] n'est pas perpendiculaire à (d)")
g3 = GEO["a3_enonce"]
P3 = g3["pts"]
NN3 = nombres(Q["a3"]["enonce"])[0]
V.ok(proche(P3["N'"], sym_v(P3["N"], *g3["axe"])) and proche(P3["J"], mil(P3["N"], P3["N'"])) and passe(g3["axe"], P3["J"])
     and egal(dist(P3["N"], P3["N'"]) / g3["s"], float(NN3)), "a3 : J milieu de [NN'] sur (d) ; NN' = 7,4 cm (remesuré)")
V.ok(egal(dist(P3["J"], P3["N'"]) / g3["s"], float(NN3 / 2)), "a3 : JN' remesuré")
V.saisies(Q["a3"], rat(NN3 / 2))

ETAPES = {
    "Tracer à l'équerre la perpendiculaire à $(d)$ passant par $T.$": (set(), {"perp"}),
    "Placer le point $Z$ où cette perpendiculaire coupe $(d).$": ({"perp"}, {"Z"}),
    "Prendre au compas l'écartement $ZT.$": ({"Z"}, {"ecart"}),
    "Reporter cet écartement depuis $Z$, sur la perpendiculaire, de l'autre côté de $(d)$ : c'est le point $T'.$": ({"ecart", "perp"}, {"T'"}),
    "Coder l'angle droit et les longueurs égales $ZT$ et $ZT'.$": ({"T'"}, {"code"}),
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
V.ok(proche(P4["T'"], sym_v(P4["T"], *g4["axe"])) and passe(g4["axe"], P4["Z"]) and all(passe(g4["perp"], P4[k]) for k in ("T", "Z", "T'"))
     and egal(dist(P4["Z"], P4["T"]), g4["arc"][1]) and egal(dist(P4["Z"], P4["T'"]), g4["arc"][1]) and P4["T"][1] * P4["T'"][1] < 0,
     "a4 : Z sur (d) et sur la perpendiculaire ; l'arc de centre Z et de rayon ZT passe par T', de l'autre côté")

g5 = GEO["a5_enonce"]
c5 = g5["grille"]
O5, Pp = g5["pts"]["O"], g5["pts"]["P"]
P5 = ((Pp[0] - O5[0]) / c5, (Pp[1] - O5[1]) / c5)
P5i = sym_v(P5, (0, 0), (1, 1))
M5 = mil(P5, P5i)
V.ok(proche(P5, (5, 1)) and proche(P5i, (1, 5)) and proche(M5, (3, 3)) and proche(vec(P5, M5), (-2, 2)),
     "a5 : P (5 ; 1) a pour symétrique P' (1 ; 5) ; le milieu (3 ; 3) est à 2 diagonales de P")
V.cle(Q["a5"], [proche(P5i, (1, 5)), proche(P5i, (-5, 1)), abs(abs(P5i[0] - P5[0]) - abs(P5i[1] - P5[1])) < EPS and perp(((0, 0), (1, 1)), P5, P5i),
                abs(M5[0] - M5[1]) < EPS, egal(P5[1], P5i[1])])
P5c = GEO["a5_corrige"]["pts"]
V.ok(proche(P5c["P'"], (1 * c5, 5 * c5)) and proche(P5c["M"], (3 * c5, 3 * c5)), "a5 : schéma : P' et le milieu M placés sur les nœuds du quadrillage")

# ================================================================ quiz 2
V.titre("Quiz 2 : propriétés et axes de symétrie")
gb1 = GEO["b1_corrige"]
Pb1 = gb1["pts"]
a_im = geom(Pb1["K'"], Pb1["J'"], Pb1["L'"])
V.ok(egal(a_im, 47, 1e-6) and egal(geom(Pb1["K"], Pb1["J"], Pb1["L"]), 47, 1e-6), f"b1 : angle en K' remesuré sur l'image : {a_im:.6f}°")
V.cle(Q["b1"], [round(a_im) == int(nombres(c_)[0]) for c_ in Q["b1"]["choix"]])
V.ok([int(nombres(c_)[0]) for c_ in Q["b1"]["choix"][1:]] == [180 - 47, 90 - 47, 2 * 47], "b1 : distracteurs 133 (supplémentaire), 43 (complémentaire), 94 (double)")
gb2 = GEO["b2_corrige"]
A0, A1 = gb2["alignes"]
V.ok(alignes(*A0) and GEO["b2_enonce"]["alignes"][0] == A0, "b2 : X, Y et Z alignés sur la figure de l'énoncé")
V.vf(Q["b2"], alignes(*A1))
V.ok(egal(dist(A1[0], A1[1]) + dist(A1[1], A1[2]), dist(A1[0], A1[2])), "b2 : Y' est entre X' et Z', comme Y entre X et Z")
gb3 = GEO["b3_enonce"]
Pb3, sb3 = gb3["pts"], gb3["s"]
cot = [dist(Pb3[a + "'"], Pb3[b + "'"]) / sb3 for a, b in ("UV", "VW", "UW")]
don3 = nombres(Q["b3"]["enonce"])
V.ok(all(egal(c_, float(d_)) for c_, d_ in zip(cot, don3)), f"b3 : côtés de U'V'W' remesurés sur l'image : {', '.join(f'{c_:.4f}' for c_ in cot)}")
V.saisies(Q["b3"], rat(sum(don3)))
V.ok([nb(r_) for r_ in Q["b3"]["refusees"]] == [2 * sum(don3), don3[0] + don3[1]], "b3 : refusées 27,4 (deux triangles), 10,1 (un côté oublié)")
gb4 = GEO["b4_corrige"]
compte = {nom_: len(axes_de(pts)) for nom_, pts, ax in gb4["cas"]}
V.ok(compte == {"carré": 4, "losange": 2, "triangle équilatéral": 3, "parallélogramme": 0},
     f"b4 : axes cherchés parmi toutes les droites candidates : {compte}")
V.ok(all(len(ax) == len(axes_de(pts)) and all(cle_droite(*l_) in axes_de(pts) for l_ in ax) for _, pts, ax in gb4["cas"]),
     "b4 : les axes dessinés en vert sont exactement les axes trouvés")
ordre_g = ["carré", "losange", "triangle équilatéral", "parallélogramme"]
val_d = [4, 2, 3, 0]
appl = [[compte[ordre_g[i]] == val_d[j] for j in range(4)] for i in range(4)]
V.ok(appariements(appl) == 1 and all(appl[i][i] for i in range(4)) and [g_.split()[1] if g_.startswith("Un ") else g_ for g_ in Q["b4"]["gauche"]][0] == "carré",
     "b4 : une seule façon d'associer, celle de la liste")
gb5 = GEO["b5_enonce"]
R5, D5 = gb5["rect"], gb5["droites"]
V.cle(Q["b5"], [est_axe(R5, *D5[k]) for k in ("d1", "d2", "d3", "d4")])
Hs = GEO["b5_corrige"]["pts"]["H*"]
V.ok(not any(proche(Hs, p) for p in R5) and len(axes_de(R5)) == 2 and not egal(dist(R5[0], R5[1]), dist(R5[1], R5[2])),
     "b5 : rectangle non carré : 2 axes en tout ; plié le long de (GJ), H ne retombe sur aucun sommet")

# ================================================================ épreuve
V.titre("Épreuve : le jardin symétrique")
ctx = EXO["contexte"]
FD, LP, lP, RB, GK, HK = nombres(ctx)
gx1 = GEO["x1_corrige"]
Px1 = gx1["pts"]
T1, T2 = [Px1["G"], Px1["H"], Px1["K"]], [Px1["G"], Px1["H"], Px1["K'"]]
memes = all(egal(dist(T1[i], T1[(i + 1) % 3]), dist(T2[i], T2[(i + 1) % 3])) for i in range(3))
inverse = oriente(T1) * oriente(T2) < 0
V.cle(EQ["x1"], [memes and inverse, memes and not inverse, aire(T2) < aire(T1) - EPS, egal(aire(T2), 4 * aire(T1))])
gx2 = GEO["x2_corrige"]
F_, F2 = gx2["pts"]["F"], gx2["pts"]["F'"]
V.vf(EQ["x2"], perp(gx2["axe"], F_, F2) and F_[0] * F2[0] < 0 and proche(F2, sym_v(F_, *gx2["axe"])))
V.ok(egal(abs(F_[0]) / gx2["s"], float(FD)), "x2 : F à 2,8 cm de (d) sur le plan")
gx3 = GEO["x3_corrige"]
FF = dist(gx3["pts"]["F"], gx3["pts"]["F'"]) / gx3["s"]
V.ok(egal(FF, float(2 * FD)), f"x3 : FF' remesuré = {FF:.4f} cm")
V.saisies(EQ["x3"], rat(2 * FD))
gx4 = GEO["x4_corrige"]
pel, img = gx4["figs"][0]
A4 = aire(img) / gx4["s"] ** 2
V.ok(egal(A4, float(LP * lP)) and egal(aire(pel), aire(img)), f"x4 : aire de la pelouse symétrique remesurée = {A4:.4f} cm²")
V.saisies(EQ["x4"], rat(LP * lP))
V.ok([nb(r_) for r_ in EQ["x4"]["refusees"]] == [2 * (LP + lP), 2 * LP * lP, LP + lP], "x4 : refusées 13,4 (périmètre), 19,8 (doublée), 6,7 (somme)")
gx5 = GEO["x5_corrige"]
(O_, r1), (O2, r2) = gx5["cercles"]
V.ok(egal(r1 / gx5["s"], float(RB)), "x5 : bassin de rayon 1,3 cm sur le plan")
V.cle(EQ["x5"], [proche(O2, sym_v(O_, *gx5["axe"])) and egal(r2, r1), proche(O2, O_), egal(r2, 2 * r1), False])
gx6 = GEO["x6_corrige"]
nom6, los6, ax6 = gx6["cas"][0]
a6 = axes_de(los6)
V.vf(EQ["x6"], len(a6) == 4)
V.ok(len(a6) == 2 and all(cle_droite(*l_) in a6 for l_ in ax6) and not any(est_axe(los6, *l_) for l_ in gx6["faux"])
     and not egal(dist(los6[0], los6[2]), dist(los6[1], los6[3])),
     "x6 : losange non carré : 2 axes, ses diagonales (dont (d)) ; les droites orange ne sont pas des axes")
gx7 = GEO["x7_corrige"]
k7 = gx7["kite"]
per7 = sum(dist(k7[i], k7[(i + 1) % 4]) for i in range(4)) / gx7["s"]
V.ok(egal(per7, float(2 * (GK + HK))), f"x7 : périmètre de GKHK' remesuré = {per7:.4f} cm")
V.saisies(EQ["x7"], rat(2 * (GK + HK)))
V.ok([nb(r_) for r_ in EQ["x7"]["refusees"]] == [GK + HK, 2 * GK + HK], "x7 : refusées 9,8 (massif de gauche seul), 14,9 (un côté oublié)")
gx8 = GEO["x8_corrige"]
k8, P8, s8 = gx8["kite"], gx8["pts"], gx8["s"]
a8 = axes_de(k8)
cotes8 = [dist(k8[i], k8[(i + 1) % 4]) for i in range(4)]
V.cle(EQ["x8"], [est_axe(k8, *gx8["axe"]), est_axe(k8, P8["K"], P8["K'"]), len(a8) == 1, max(cotes8) - min(cotes8) < EPS,
                 egal(dist(P8["G"], P8["K'"]) / s8, float(GK)) and egal(dist(P8["H"], P8["K'"]) / s8, float(HK))])
V.ok(not proche(P8["G*"], P8["H"]) and passe(gx8["axe"], P8["G*"]), "x8 : plié le long de (KK'), G arrive sur (d) mais pas sur H")
V.ok(egal(dist(P8["G"], P8["K"]) / s8, float(GK)) and egal(dist(P8["H"], P8["K"]) / s8, float(HK)) and passe(gx8["axe"], P8["G"])
     and passe(gx8["axe"], P8["H"]), "plan : [GH] sur l'allée, GK = 5,1 cm et HK = 4,7 cm (remesurés)")

# ================================================================ données
V.titre("Données")
DON = [r"$2{,}3\ \text{cm}$", r"$NN' = 7{,}4\ \text{cm}$", r"$\widehat{JKL} = 47^\circ$", r"$UV = 4{,}3\ \text{cm}$",
       r"$VW = 5{,}8\ \text{cm}$", r"$UW = 3{,}6\ \text{cm}$", r"$2{,}8\ \text{cm}$ de $(d)$", r"$4{,}5\ \text{cm}$ sur $2{,}2\ \text{cm}$",
       r"rayon $1{,}3\ \text{cm}$", r"$GK = 5{,}1\ \text{cm}$", r"$HK = 4{,}7\ \text{cm}$",
       r"$5$ carreaux à droite et $1$ carreau au-dessus de $O$"]
DEJA = [r"$P$ est à $3$ cm de $(d)$", r"$PP' = 3 + 3 = 6$ cm", r"$RS = 4$ cm", r"$ST = 6$ cm", r"$\widehat{RST} = 56^\circ$",
        r"$AB = 3$ cm", r"$AC = 4$ cm", r"rayon $1{,}5$ cm", r"$2{,}5$ cm de $(d)$"]
controle_donnees(DON, DEJA, "P à 3 cm de (d), PP' = 6 cm, RS = 4, ST = 6, angle de 56°, AB = 3, AC = 4, rayon 1,5 cm, 2,5 cm de (d)")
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
V.ok(not (seg_q & seg_src), f"segments des questions ({', '.join(sorted(seg_q))}) absents des sources {sorted(seg_q & seg_src)}")
tri_src = set(re.findall(r"\$([A-Z]{3,4})\$", tout))
tri_q = set(re.findall(r"\$([A-Z]{3,4})\$", txt_q))
V.ok(not (tri_q & tri_src), f"triangles et quadrilatères des questions ({', '.join(sorted(tri_q))}) absents des sources {sorted(tri_q & tri_src)}")
pris_mots = [m_ for m_ in ("billard", "sapin", "Lucas", "Inès", "mathcal", "bande") if m_ in txt_q]
V.ok(not pris_mots, f"situations et personnages des exercices non repris {pris_mots}")

# ================================================================ figures
fin_figures()
ENONCES = [n_ for n_ in FIG if n_.endswith("_enonce")]
V.ok(all("otGreen" not in FIG[n_] and "otOrange" not in FIG[n_] for n_ in ENONCES),
     f"les {len(ENONCES)} figures d'énoncé sont sans vert ni orange (aucun élément de réponse)")
V.ok("P'" not in FIG["a5_enonce"] and "U'" not in FIG["a2_enonce"] and "3{,}7" not in FIG["a3_enonce"] and "X'" not in FIG["b2_enonce"]
     and "13{,}7" not in FIG["b3_enonce"],
     "énoncés : ni symétrique cherché, ni longueur cherchée, ni angle de l'image")
V.ok(FIG["b1_enonce"].count("^\\circ") == 1, "b1 : un seul angle annoncé dans l'énoncé (celui de JKL)")
V.ok(all("otGreen" in FIG[n_] for n_ in FIG if n_.endswith("_corrige")), "chaque corrigé est complété en vert foncé")
V.fin()
