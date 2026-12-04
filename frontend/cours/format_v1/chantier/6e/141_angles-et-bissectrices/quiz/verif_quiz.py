# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Angles et bissectrices » (6e, notion 141).

Chaque angle annoncé sur une figure est remesuré sur les coordonnées dessinées ; lectures au rapporteur recalculées
sur les deux graduations (et côtés posés à l'écart des nombres du rapporteur) ; nommage d'un angle (sommet au
milieu) ; comparaison par superposition ; natures ; angles opposés par le sommet, adjacents, supplémentaires,
tour complet ; bissectrices ; construction au rapporteur exécutée dans tous les ordres (un seul convient) ;
appariements uniques ; données absentes du cours, des exercices et de la fiche ; figures d'énoncé sans la réponse ;
jamais « brevet ».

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
EPS = 1e-9


def direction(o, p):
    return math.degrees(math.atan2(p[1] - o[1], p[0] - o[0])) % 360


def mesure(o, p, q):
    """Angle de [op) à [oq) dans le sens direct (degrés)."""
    return (direction(o, q) - direction(o, p)) % 360


def ecart(a, b):
    """Angle géométrique entre deux demi-droites de directions a et b (entre 0 et 180)."""
    d = abs(a - b) % 360
    return min(d, 360 - d)


def egal(a, b):
    return abs(a - b) < 1e-7


def degres(s_):
    return [int(m_) for m_ in re.findall(r"(\d+)\^" + BS + BS + r"circ", s_)]


def nature(m_):
    return "aigu" if 0 < m_ < 90 else "droit" if egal(m_, 90) else "obtus" if 90 < m_ < 180 else "plat" if egal(m_, 180) else "?"


def chapeau(c_):
    m_ = re.fullmatch(r"\$" + BS + BS + r"widehat\{(\w+)\}\$", c_)
    return m_.group(1) if m_ else None


def nom_de(g, p):
    noms = [k for k, v in g["pts"].items() if k and egal(v[0], p[0]) and egal(v[1], p[1])]
    return noms[0] if noms else None


def angles_de(nom):
    return [(o, p, q, v) for o, p, q, v in GEO[nom]["angles"]]


# ================================================================ figures : angles remesurés
V.titre("Angles dessinés")
tous = [(n_, a_) for n_ in GEO for a_ in GEO[n_]["angles"]]
faux = [(n_, a_[3], round(mesure(*a_[:3]), 6)) for n_, a_ in tous if not egal(mesure(*a_[:3]), a_[3])]
V.ok(not faux and len(tous) >= 40, f"les {len(tous)} angles annoncés sur les figures sont dessinés à leur vraie mesure "
     f"(remesurés sur les coordonnées) {faux}")
lect = [(n_, l_) for n_ in GEO for l_ in GEO[n_]["lectures"]]
V.ok(lect and all(l_[2] == (l_[1] if l_[0] == 0 else 180 - l_[1]) and l_[0] in (0, 180) for _, l_ in lect),
     f"{len(lect)} lectures au rapporteur recalculées : graduation extérieure si le côté est sur le 0 de droite, intérieure sinon")
RAPP = [n_ for n_ in GEO if GEO[n_]["lectures"] or n_ == "a3_enonce"]
proches = []
for n_ in RAPP:
    dirs = [d_ for d_ in GEO[n_]["demi"].values()] + ([GEO[n_]["faux"]] if "faux" in GEO[n_] else [])
    for d_ in dirs:
        if d_ % 180 == 0:
            continue
        if min(abs(d_ - 20 * k) for k in range(10)) < 8:
            proches.append((n_, d_))
V.ok(not proches, f"rapporteurs ({len(RAPP)} figures) : chaque côté passe à au moins 8° des nombres écrits (aucun nombre barré) {proches}")
# nombres de degrés écrits sur les figures : mesures dessinées ou nombres du texte de la question
etr = []
for n_, code in FIG.items():
    q_ = (Q.get(n_.split("_")[0]) or EQ.get(n_.split("_")[0]))
    permis = {a_[3] for a_ in GEO.get(n_, {}).get("angles", [])} | set(degres(q_["enonce"] + q_["explication"] + " ".join(q_.get("choix", []))))
    permis |= {45, 90, 180, 360}
    etr += [(n_, d_) for t_ in textes(code) for d_ in degres(t_) if d_ not in permis]
V.ok(not etr, f"chaque mesure écrite sur une figure est une mesure dessinée ou un nombre de la question {etr}")

# ================================================================ quiz 1
V.titre("Quiz 1 : nommer, comparer, mesurer")
g1 = GEO["a1_enonce"]
o1, p1, q1, v1 = g1["angles"][0]
som1, cotes1 = nom_de(g1, o1), {nom_de(g1, p1), nom_de(g1, q1)}


def nomme(c_, g, sommet, cotes, n_angles=1):
    h_ = chapeau(c_)
    if h_ is None:
        return False
    if len(h_) == 1:
        return h_ == sommet and n_angles == 1
    return len(h_) == 3 and h_[1] == sommet and {h_[0], h_[2]} == cotes


V.cle(Q["a1"], [nomme(c_, g1, som1, cotes1) for c_ in Q["a1"]["choix"]])
V.ok(som1 == "I" and cotes1 == {"N", "P"} and GEO["a1_corrige"]["angles"] == g1["angles"],
     "a1 : l'angle marqué a pour sommet I et ses côtés passent par N et P (même figure dans le corrigé) ; "
     "seul NIP met le sommet au milieu")

g2 = GEO["a2_enonce"]
mH, mJ = [mesure(*a_[:3]) for a_ in g2["angles"]]
V.vf(Q["a2"], egal(mH, mJ))
V.ok(g2["cotes"]["H"] > 2 * g2["cotes"]["J"] and [a_[0] for a_ in g2["angles"]] == [g2["pts"]["H"], g2["pts"]["J"]]
     and GEO["a2_corrige"]["angles"] == g2["angles"],
     f"a2 : Ĥ et Ĵ mesurent {mH:.0f}° tous les deux ; côtés de Ĥ plus de deux fois plus longs ; calque superposable")

g3 = GEO["a3_corrige"]
zero3, dir3, lu3 = g3["lectures"][0]
V.saisies(Q["a3"], sp.Integer(lu3))
V.ok(zero3 == GEO["a3_enonce"]["demi"]["a"] == 180 and dir3 == GEO["a3_enonce"]["demi"]["b"]
     and egal(mesure(*g3["angles"][0][:3]), lu3) and nature(lu3) == "obtus" and str(dir3) == Q["a3"]["refusees"][0]
     and str(180 + dir3) in Q["a3"]["refusees"],
     f"a3 : [Ea) sur le 0 de la graduation intérieure, [Eb) dans la direction {dir3}° : on lit {lu3} (obtus) ; "
     f"l'autre graduation donne {dir3} (refusé)")

att4 = [nature(degres(m_)[0]) for m_ in Q["a4"]["gauche"]]
V.ok(att4 == Q["a4"]["droite"] and appariements([[a_ == d__ for d__ in Q["a4"]["droite"]] for a_ in att4]) == 1,
     "a4 : 88° aigu, 94° obtus, 180° plat, 90° droit ; une seule façon d'associer")
V.ok(sorted((v_, nature(v_)) for _, _, _, v_ in GEO["a4_corrige"]["angles"]) == sorted(GEO["a4_corrige"]["natures"])
     and sorted(v_ for *_, v_ in GEO["a4_corrige"]["angles"]) == sorted(degres(" ".join(Q["a4"]["gauche"]))),
     "a4 : les quatre angles du corrigé sont dessinés à leur mesure, avec leur nature")

g5 = GEO["a5_enonce"]
mP, mQ = [mesure(*a_[:3]) for a_ in g5["angles"]]
V.cle(Q["a5"], [90 < mQ < 180, mP < 45, mP < mQ, mP > mQ, mQ < 90])
cq = GEO["a5_corrige"]["calque"]
V.ok(g5["cotes"]["P"] > 2 * g5["cotes"]["Q"] and egal(mesure(cq[0], cq[1], cq[2]), mP) and mesure(cq[0], cq[1], cq[2]) < mQ,
     f"a5 : P̂ = {mP:.0f}° (côtés longs), Q̂ = {mQ:.0f}° (côtés courts) ; le calque de P̂ posé sur Q̂ reste à l'intérieur")

# ================================================================ quiz 2
V.titre("Quiz 2 : construire, angles associés, bissectrice")
tout1 = degres(Q["b1"]["enonce"])[0]
V.cle(Q["b1"], [egal(degres(c_)[0], tout1 / 2) for c_ in Q["b1"]["choix"]])
gb1 = GEO["b1_corrige"]
d1 = gb1["demi"]
V.ok(egal(d1["c"], (d1["a"] + d1["b"]) / 2) and egal(ecart(d1["a"], d1["b"]), tout1)
     and sorted(v_ for *_, v_ in gb1["angles"]) == [tout1 // 2, tout1 // 2, tout1],
     f"b1 : [Kc) dessinée sur la bissectrice de {tout1}° ; deux angles de {tout1 // 2}°")

d2 = degres(Q["b2"]["enonce"])
V.vf(Q["b2"], d2[0] == d2[1])
gb2 = GEO["b2_corrige"]
m2 = sorted(round(mesure(*a_[:3]), 6) for a_ in gb2["angles"])
V.ok(m2 == [d2[0], d2[0], 180 - d2[0], 180 - d2[0]] and sum(m2) == 360 and d2[1] == 180 - d2[0],
     f"b2 : les angles opposés mesurent {d2[0]}° ; {d2[1]}° = 180 − {d2[0]} est l'angle voisin ; tour complet 360°")

gb3 = GEO["b3_enonce"]
P3 = gb3["pts"]
al3 = egal(ecart(direction(P3["I"], P3["M"]), direction(P3["I"], P3["N"])), 180)
pin = ecart(direction(P3["I"], P3["P"]), direction(P3["I"], P3["N"]))
V.saisies(Q["b3"], sp.Integer(round(pin)))
V.ok(al3 and egal(ecart(direction(P3["I"], P3["M"]), direction(P3["I"], P3["P"])), degres(Q["b3"]["enonce"])[0])
     and egal(pin, 180 - degres(Q["b3"]["enonce"])[0])
     and Q["b3"]["refusees"][:2] == [str(degres(Q["b3"]["enonce"])[0]), str(90 - degres(Q["b3"]["enonce"])[0])],
     f"b3 : M, I, N alignés (I entre M et N) ; PIN remesuré = 180 − 57 = {pin:.0f}° ; refusées : 57 et 90 − 57")

ETAPES = [
    (r"Tracer la demi-droite \$\[D(\w)\)\.\$", lambda m_: (set(), {"[D%s)" % m_.group(1)})),
    (r"Poser le rapporteur : centre sur \$D\$, zéro sur \$\[D(\w)\)\.\$", lambda m_: ({"[D%s)" % m_.group(1)}, {"rapporteur"})),
    (r"Sur la graduation qui part de ce zéro, marquer une croix à \$(\d+)\^" + BS + BS + r"circ\.\$", lambda m_: ({"rapporteur"}, {"croix"})),
    (r"Par la croix, tracer la demi-droite \$\[D(\w)\)\.\$", lambda m_: ({"croix"}, {"[D%s)" % m_.group(1)})),
    (r"Contrôler que l'angle est obtus : \$(\d+)\^" + BS + BS + r"circ > 90\^" + BS + BS + r"circ\.\$",
     lambda m_: ({"[Ds)"}, {"contrôle"})),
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
V.ok(ordres == [(0, 1, 2, 3, 4)], f"b4 : construction exécutée dans les 120 ordres possibles : un seul convient, celui de la liste {ordres}")
m4 = degres(Q["b4"]["enonce"])[0]
gb4 = GEO["b4_corrige"]
V.ok(gb4["lectures"] == [(0, m4, m4)] and gb4["croix"][0][0] == m4 and gb4["demi"] == {"r": 0, "s": m4}
     and nature(m4) == "obtus" and all(degres(Q["b4"]["etapes"][k])[0] == m4 for k in (2, 4))
     and str(180 - m4) + "^" + BS + "circ" in Q["b4"]["explication"],
     f"b4 : [Dr) sur le 0 de droite, croix à {m4} sur la graduation extérieure ; {m4}° obtus ; l'autre graduation donnerait {180 - m4}°")

gb5 = GEO["b5_enonce"]
P5_ = gb5["pts"]
D5 = {k: direction(P5_["O"], P5_[k]) for k in "PQRT"}
A5 = lambda a, b: ecart(D5[a], D5[b])  # noqa: E731
oppose = lambda a, b, c, d: {c, d} == {k for k in "PQRT" if any(egal(ecart(D5[k], D5[x]), 180) for x in (a, b))}  # noqa: E731
V.ok(egal(A5("P", "R"), 180) and egal(A5("Q", "T"), 180) and egal(A5("P", "Q"), degres(Q["b5"]["enonce"])[0]),
     "b5 : (PR) et (QT) sont bien deux droites qui se coupent en O ; POQ dessiné à 52°")
V.cle(Q["b5"], [egal(A5("R", "T"), 52), egal(A5("Q", "R"), 128),
                egal(A5("P", "Q") + A5("Q", "R"), A5("P", "R")) and egal(A5("P", "R"), 180),
                oppose("P", "Q", "Q", "R"), egal(A5("T", "P"), 52)])
V.ok(oppose("P", "Q", "R", "T") and not oppose("P", "Q", "Q", "R"), "b5 : ROT est l'angle opposé à POQ ; QOR ne l'est pas (côté commun)")

# ================================================================ épreuve
V.titre("Épreuve : les pizzas")
gx1 = GEO["x1_enonce"]
nb_coupes = len(gx1["coupes"])
V.cle(EQ["x1"], [nomme(c_, gx1, "O", set(gx1["part"]), n_angles=nb_coupes) for c_ in EQ["x1"]["choix"]])
V.ok(nb_coupes >= 3 and all(egal(ecart(direction(gx1["pts"]["O"], gx1["pts"][k]), a_), 0) for k, a_ in (("J", 20), ("K", 85)))
     and "JOK" not in FIG["x1_enonce"],
     f"x1 : {nb_coupes} coupes partent de O, donc plusieurs angles de sommet O ; la part colorée va de J à K")

gx2 = GEO["x2_corrige"]
V.vf(EQ["x2"], all(egal(mesure(*a_[:3]), 180) for a_ in gx2["angles"]) and egal(ecart(*gx2["coupes"]), 180))

gx3 = GEO["x3_enonce"]
(a1_, b1_), (a2_, b2_) = gx3["parts"]["1"], gx3["parts"]["2"]
m31, m32 = b1_ - a1_, b2_ - a2_
V.cle(EQ["x3"], [m31 > m32, m32 > m31, m31 == m32, False])
V.ok(a1_ == a2_ and GEO["x3_corrige"]["parts"] == gx3["parts"]
     and sorted(v_ for *_, v_ in GEO["x3_corrige"]["angles"]) == sorted([m31, m32]),
     f"x3 : pointes et un bord communs ; l'autre bord de la part 1 ({m31}°) dépasse celui de la part 2 ({m32}°)")

m_x4 = degres(EQ["x4"]["enonce"])[0]


def trace_x4(c_):
    v_ = int(re.search(r"\$(\d+)\$", c_).group(1))
    return v_ if "qui part de $0$" in c_ else 180 - v_


V.cle(EQ["x4"], [trace_x4(c_) == m_x4 for c_ in EQ["x4"]["choix"]])
gx4 = GEO["x4_corrige"]
V.ok(gx4["lectures"] == [(0, m_x4, m_x4)] and gx4["croix"][0][0] == m_x4 and gx4["faux"] == 180 - m_x4,
     f"x4 : croix à {m_x4} sur la graduation qui part de 0 sur [Ou) ; l'autre graduation (en orange) donnerait {180 - m_x4}°")

n5 = int(re.search(r"en \$(\d+)\$ parts", EQ["x5"]["enonce"]).group(1))
V.saisies(EQ["x5"], sp.Rational(360, n5))
c5 = sorted(GEO["x5_corrige"]["coupes"])
V.ok(len(c5) == n5 and all(egal(c5[k + 1] - c5[k], 360 / n5) for k in range(n5 - 1)) and egal(360 - c5[-1] + c5[0], 360 / n5)
     and EQ["x5"]["refusees"][0] == str(180 // n5),
     f"x5 : {n5} coupes régulières dessinées ; 360 ÷ {n5} = {360 // n5} ; refusé : 180 ÷ {n5}")

gx6 = GEO["x6_enonce"]
P6_ = gx6["pts"]
D6 = {k: direction(P6_["O"], P6_[k]) for k in "CLDN"}
A6 = lambda a, b: ecart(D6[a], D6[b])  # noqa: E731
V.ok(egal(A6("C", "L"), 180) and egal(A6("D", "N"), 180) and egal(A6("C", "D"), degres(EQ["x6"]["enonce"])[0]),
     "x6 : deux coupes droites par O (C, O, L et D, O, N alignés) ; COD dessiné à 76°")
tour6 = A6("C", "D") + A6("D", "L") + A6("L", "N") + A6("N", "C")
V.cle(EQ["x6"], [egal(A6("L", "N"), 76), egal(A6("D", "L"), 104), egal(tour6, 360),
                 bool({"C", "D"} & {"L", "N"}), egal(A6("N", "C"), 76)])

d7 = degres(EQ["x7"]["enonce"])[0]
V.saisies(EQ["x7"], sp.Rational(d7, 4))
gx7 = GEO["x7_corrige"]["demi"]
V.ok(egal(gx7["coupe1"], (gx7["bord1"] + gx7["bord2"]) / 2) and egal(gx7["coupe2"], (gx7["bord1"] + gx7["coupe1"]) / 2)
     and egal(gx7["bord2"] - gx7["bord1"], d7) and EQ["x7"]["refusees"][0] == str(d7 // 2),
     f"x7 : deux bissectrices successives dessinées : {d7} → {d7 // 2} → {d7 // 4} ; refusé : {d7 // 2} (une seule coupe)")

p8 = degres(EQ["x8"]["enonce"])
reste8 = 360 - sum(p8)
V.vf(EQ["x8"], nature(reste8) == "obtus")
gx8 = GEO["x8_corrige"]
V.ok(sorted(v_ for *_, v_ in gx8["angles"]) == sorted(p8 + [reste8]) and egal(sum(mesure(*a_[:3]) for a_ in gx8["angles"]), 360),
     f"x8 : {' + '.join(map(str, p8))} = {sum(p8)} ; il reste {reste8}° ({nature(reste8)}) ; les quatre parts font le tour")

# ================================================================ données
V.titre("Données")
DON = [r"$88^\circ$", r"$94^\circ$", r"$156^\circ$", r"$62^\circ$", r"$118^\circ$", r"$57^\circ$", r"$149^\circ$", r"$\widehat{POQ} = 52^\circ$",
       r"$128^\circ$", r"$71^\circ$", r"$20$ parts", r"$76^\circ$", r"$104^\circ$", r"$136^\circ$", r"$96^\circ$", r"$122^\circ$",
       r"$83^\circ$"]
DEJA = [r"$132^\circ$", r"$48^\circ$", r"$64^\circ$", r"$72^\circ$", r"$63^\circ$", r"$116^\circ$", r"$138^\circ$", r"$166^\circ$",
        r"$134^\circ$", r"$67^\circ$"]
controle_donnees(DON, DEJA, "132°, 48°, 64°, 72°, 63°, 116°, 138°, 166°, 134°, 67°")
SRC_NB = set(re.findall(r"(?<![\d,{])\d+(?![\d}])", tout)) - {n_ for n_ in re.findall(r"\d{4}", tout)}
txt_q = " ".join(str(v_) for q_ in V.QUESTIONS for k_, v_ in q_.items() if k_ not in ("figure", "figure_corrige", "id"))
NB_Q = set(re.findall(r"(?<![\d,{])\d+(?![\d}])", txt_q))
INHERENTS = {str(k) for k in range(13)} | {"90", "180", "360"}
pris = sorted(NB_Q - INHERENTS & SRC_NB, key=int)
V.ok(not pris, f"les {len(NB_Q - INHERENTS)} nombres des questions (données, résultats, distracteurs) n'apparaissent nulle part "
     f"dans le cours, les exercices et la fiche {pris}")
LETTRES = ["horloge", "aiguille", "éventail"]
V.ok(not [m_ for m_ in LETTRES if m_ in txt_q.lower()], "situations des exercices non reprises (horloge, aiguilles, éventail)")

# ================================================================ figures
fin_figures()
ENONCES = [n_ for n_ in FIG if n_.endswith("_enonce")]
V.ok(all("otGreen" not in FIG[n_] for n_ in ENONCES), f"les {len(ENONCES)} figures d'énoncé sont sans vert (aucun élément de réponse)")
rep_en = []
for n_ in ENONCES:
    q_ = Q.get(n_.split("_")[0]) or EQ.get(n_.split("_")[0])
    rep_en += [(n_, d_) for t_ in textes(FIG[n_]) for d_ in degres(t_) if d_ not in degres(q_["enonce"])]
V.ok(not rep_en, f"figures d'énoncé : seules les mesures données dans l'énoncé y sont écrites {rep_en}")
V.ok(all("otGreen" in FIG[n_] for n_ in FIG if n_.endswith("_corrige")), "chaque corrigé est complété en vert foncé")
V.fin()
