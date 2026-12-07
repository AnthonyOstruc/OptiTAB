# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Angles et droites parallèles » (5e, notion 273).

Chaque arc qui porte une mesure est recalculé sur les coordonnées des figures (DONNEES) et chaque mesure écrite
près d'un arc est celle de l'arc ; les points nommés sont relus dans le code des figures et les angles cités
(\widehat{…}) sont recalculés, puis remplacés par leur mesure dans toutes les égalités des corrigés ; lecture des
rapporteurs simulée (graduation qui part de 0 sur le premier côté, piège = l'autre graduation) ; position des
angles (haut/bas de chaque droite, gauche/droite de la sécante) calculée pour décider « alternes-internes »,
« correspondants », « opposés par le sommet » ; données absentes du cours, des exercices et de la fiche ; aucun
objet nommé A à D dans une question à boutons lettrés ; jamais « brevet » avant la 3e.

    python verif_quiz.py
"""
import math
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
DEG = re.compile(r"\^\{?\\circ\}?")
CHAP = re.compile(r"\\widehat\{([A-Za-z]{3})\}")
NUM = r"(-?[\d.]+)"


def py(tex):
    s_ = DEG.sub("", tex.replace("$", "")).replace("−", "-").replace("{,}", ".")
    for a_, b_ in ((BS + "times", "*"), (BS + "neq", "!="), (BS + ",", ""), (BS + "left(", "("), (BS + "right)", ")")):
        s_ = s_.replace(a_, b_)
    return s_.strip().rstrip(".")


def val(tex):
    e_ = re.sub(r"\d+(?:\.\d+)?", lambda m_: f"Fr('{m_.group(0)}')", py(tex))
    return eval(e_, {"Fr": Fr})


def formules(s_):
    return re.findall(r"\$([^$]+)\$", s_)


def nombre(s_, k=0):
    return val(formules(s_)[k])


def degres(s_):
    return [int(m_) for m_ in re.findall(r"\$(\d+)\^\{?\\circ\}?\$", s_)]


def relation(tex):
    morceaux = re.split(r"(!=|<|>|=)", py(tex))
    v_ = [val(m_) for m_ in morceaux[0::2]]
    ops = morceaux[1::2]
    test = {"=": lambda u, w: u == w, "<": lambda u, w: u < w, ">": lambda u, w: u > w, "!=": lambda u, w: u != w}
    return all(test[o_](v_[i], v_[i + 1]) for i, o_ in enumerate(ops))


def chiffrees(texte, noms=None):
    """Égalités chiffrées ; avec noms, chaque \\widehat{XYZ} connu est remplacé par sa mesure recalculée."""
    for m_ in formules(texte):
        if noms:
            m_ = CHAP.sub(lambda c_: str(noms[c_.group(1)]) if c_.group(1) in noms else c_.group(0), m_)
        nu = re.sub(r"\\(times|neq|left|right|circ)", "", m_)
        if re.search(r"(=|<|>|neq)", m_) and py(m_)[:1] not in ("=", "<", ">", "*", "/") and not re.search(r"[a-zA-Z]", nu):
            yield m_


# ================================================================ géométrie relue dans les figures
def direc(o, p):
    return math.degrees(math.atan2(p[1] - o[1], p[0] - o[0])) % 360


def ecart(a, b):
    d_ = abs(a - b) % 360
    return min(d_, 360 - d_)


def points(code):
    """Points nommés : le point dessiné (disque) s'il y en a un, sinon la position du nom (au bout d'une demi-droite)."""
    pts, dot = {}, None
    for l_ in code.splitlines():
        m_ = re.match(r"\\fill\[otNavy\] \(%s,%s\) circle" % (NUM, NUM), l_)
        if m_:
            dot = (float(m_.group(1)), float(m_.group(2)))
            continue
        m_ = re.match(r"\\node\[lab,[^\]]*\] at \(%s,%s\) \{\$([A-Za-z])\$\}" % (NUM, NUM), l_)
        if m_:
            pts[m_.group(3)] = dot if dot else (float(m_.group(1)), float(m_.group(2)))
        dot = None
    return pts


def noeuds(code, txt):
    return [(float(a_), float(b_)) for a_, b_ in re.findall(r"\\node\[lab,[^\]]*\] at \(%s,%s\) \{%s\}" % (NUM, NUM, re.escape(txt)), code)]


def angle(pts, nom):
    x_, s_, y_ = (pts[c_] for c_ in nom)
    return ecart(direc(s_, x_), direc(s_, y_))


def mesures(pts, noms):
    out = {}
    for n_ in noms:
        v_ = angle(pts, n_)
        out[n_] = round(v_) if abs(v_ - round(v_)) < 0.1 else round(v_, 2)
    return out


def noms_cites(*textes):
    return sorted({m_ for t_ in textes for m_ in CHAP.findall(t_)})


def dans_angle(pts, nom, p):
    """Le point p (un « ? », un numéro) est-il dans l'angle nommé ?"""
    x_, s_, y_ = (pts[c_] for c_ in nom)
    a1, a2, a3 = direc(s_, x_), direc(s_, y_), direc(s_, p)
    return abs(ecart(a1, a3) + ecart(a3, a2) - ecart(a1, a2)) < 0.01


def secteur_de(phi, tl, ts):
    """Position d'une direction phi autour d'un point d'une droite (direction tl) coupée par la sécante (direction ts,
    vers le haut) : hd (haut-droite), hg, bg, bd."""
    rel, s_ = (phi - tl) % 360, (ts - tl) % 360
    assert 0 < s_ < 180
    if 0 < rel < s_:
        return "hd"
    if s_ < rel < 180:
        return "hg"
    if 180 < rel < 180 + s_:
        return "bg"
    return "bd"


def mesure_secteur(pos, tl, ts):
    s_ = (ts - tl) % 360
    return round(s_ if pos in ("hd", "bg") else 180 - s_, 1)


def bissectrice(arc):
    o, p, q_, _ = arc
    a1 = direc(o, p)
    return (a1 + ((direc(o, q_) - a1) % 360) / 2) % 360


def alt_int(haut, bas):
    """Angle sur la droite du haut, angle sur la droite du bas : entre les deux droites, de part et d'autre de (s)."""
    return haut[0] == "b" and bas[0] == "h" and haut[1] != bas[1]


def corresp(p1, p2):
    return p1 == p2


OPP = {"hd": "bg", "bg": "hd", "hg": "bd", "bd": "hg"}


def rayons(code):
    return [direc((0, 0), (float(a_), float(b_))) for a_, b_ in
            re.findall(r"\\draw\[geoTrait,line width=1\.1pt\] \(0,0\) -- \(%s,%s\);" % (NUM, NUM), code)]


def lecture(code):
    """Rapporteur : graduation extérieure = t, intérieure = 180 − t (figures/figures.py, rapporteur) ; retourné =
    symétrie d'axe horizontal. On lit sur la graduation qui vaut 0 sur le premier côté ; le piège est l'autre."""
    tx, ty = rayons(code)
    if r"\begin{scope}[yscale=-1]" in code:
        tx, ty = (-tx) % 360, (-ty) % 360
    ext, intr = (lambda t: t), (lambda t: 180 - t)
    zero = ext if round(ext(tx)) % 360 == 0 else intr
    autre = intr if zero is ext else ext
    assert round(zero(tx)) % 360 == 0
    return round(zero(ty), 2), round(autre(ty), 2), zero is ext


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
                     r"quatrième|cinquième|dernière) (affirmation|proposition|réponse|égalité|écriture|ligne|"
                     r"expression|phrase|valeur|formule|calcul|situation|colonne|graphique|mesure|étape)", re.I)
V.ok(not [q_["id"] for q_ in V.QUESTIONS if rang_re.search(q_["explication"] + q_["enonce"] + " ".join(q_.get("choix", [])))],
     "aucun choix cité par son rang (les choix sont mélangés à l'affichage)")


def lettres_ad(texte):
    """Une lettre A à D dans une formule (point, angle, droite) ou un objet nommé A à D."""
    maths = " ".join(re.sub(r"\\[a-zA-Z]+", "", m_) for m_ in formules(texte))
    return re.search(r"[A-D]", maths) or re.search(r"\b(formule|graphique|tarif|point|figure|schéma|courbe|situation|angle|"
                                                    r"droite) [A-D]\b", texte)


lettres = [q_["id"] for q_ in V.QUESTIONS if q_["type"] in ("qcm", "associer")
           and lettres_ad(q_["enonce"] + " " + " ".join(q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", [])))]
V.ok(not lettres, f"aucun point ni objet nommé A à D dans une question à boutons lettrés {lettres}")
V.ok(not [q_["id"] for q_ in V.QUESTIONS for e_ in q_.get("etapes", []) if not e_.endswith(".$")],
     "étapes d'ordre : le point final est dans la formule")
grilles = [tuple(sorted(q_["bonnes"])) for q_ in V.QUESTIONS if q_["type"] == "multi"]
V.ok(len(grilles) == len(set(grilles)), f"questions à cocher : grilles de réponses toutes différentes {grilles}")
types = {q_["type"] for q_ in V.QUESTIONS}
V.ok(types == {"qcm", "vf", "saisie", "ordre", "multi", "associer"}, f"les six types de questions sont présents {sorted(types)}")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_268.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_188.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V")
P5 = V.QUIZ["parties"]
V.ok(len(P5) == 5 and all(f"## {r_}. {p_}" in cours for r_, p_ in zip(romains, P5)) and "## VI." not in cours,
     "parties = titres du cours (I à V)")
QZ = V.QUIZ["quiz"][:2]
V.ok(len(V.QUIZ["quiz"]) == 3 and [bl["parties"] for bl in QZ] == [P5[0:2], P5[2:5]],
     "5e : 2 quiz de cours (2 + 3 parties) puis l'épreuve")
V.ok([bl["duree"] for bl in QZ] == [6, 6], "durées : 6 min par quiz")
for bl in QZ:
    V.ok([q_["niveau"][0] for q_ in bl["questions"]] == list("DDEEA"), f"« {bl['titre']} » : niveaux D, D, E, E, A")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == P5, "l'épreuve porte sur les cinq parties")
ordre_p = [P5.index(q_["partie"]) for q_ in EXO["questions"]]
V.ok(len(EXO["questions"]) == 8 and set(ordre_p) == set(range(5)) and ordre_p == sorted(ordre_p),
     f"l'épreuve a 8 questions qui suivent l'ordre du cours et couvrent les cinq parties {ordre_p}")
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


def nrm(s_, dollars):
    s_ = s_.replace(BS + ",", "").replace("’", "'")
    if not dollars:
        s_ = s_.replace("$", "")
    return re.sub(r"\s+", "", s_).lower()


def dans(d_, texte):
    if re.fullmatch(r"[^\W\d_]+", d_):      # un mot seul : cherché comme mot entier
        return re.search(r"\b%s\b" % re.escape(d_.lower()), texte.lower()) is not None
    dol = d_.startswith("$") and d_.endswith("$")
    return nrm(d_, dol) in nrm(texte, dol)


DONNEES = ["Malo", "Léo", "Léna", "Noa", "Noé", "Tilleuls", "Écoles", "Saules", "quartier", "avenue", "piéton"]
absentes = [d for d in DONNEES if not dans(d, enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if dans(d, tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = ["rampe", "poteaux", "Tom", "escalier"]
V.ok(all(dans(d, tout) for d in deja), f"exemples et contextes des sources relevés {[d for d in deja if not dans(d, tout)]}")
V.ok(not [d for d in deja if dans(d, enonces)], f"aucun des {len(deja)} exemples et contextes des sources n'est repris (rampe, poteaux…)")
deg_src = {int(m_) for m_ in re.findall(r"(\d+)\s*(?:\^\{?\\circ\}?|°)", tout)}
deg_q = {int(m_) for m_ in re.findall(r"(\d+)\s*\^\{?\\circ\}?", enonces)} - {90, 180}
V.ok(len(deg_src) >= 30 and not (deg_q & deg_src),
     f"aucune des {len(deg_q)} mesures des énoncés (hors 90° et 180°) n'est prise dans les {len(deg_src)} mesures des sources {sorted(deg_q & deg_src)}")

# ================================================================ angles dessinés
V.titre("Angles dessinés")
fausses_a, na = [], 0
for n_, d_ in FM.DONNEES.items():
    for o, p, q_, v_ in d_["angles"]:
        na += 1
        sw = (direc(o, q_) - direc(o, p)) % 360
        if abs(sw - v_) > 0.01:
            fausses_a.append((n_, v_, round(sw, 3)))
V.ok(not fausses_a and na >= 45, f"les {na} arcs mesurés ont exactement la mesure annoncée (à 0,01° près) {fausses_a}")
lab_re = re.compile(r"\\node\[lab,[^\]]*anchor=center\] at \([^)]*\) \{(?:\\textcolor\{[^}]*\}\{)?\$(\d+)\^\{\\circ\}\$")
mauvaises, nl = [], 0
for n_, code in FIG.items():
    vals = {v_ for *_, v_ in FM.DONNEES[n_]["angles"]}
    for m_ in lab_re.findall(code):
        nl += 1
        if int(m_) not in vals:
            mauvaises.append((n_, m_))
V.ok(not mauvaises and nl >= 40, f"les {nl} mesures écrites près d'un arc sont celles de l'arc dessiné {mauvaises}")

# --- égalités chiffrées (angles nommés remplacés par leur mesure recalculée)
V.titre("Égalités et inégalités des corrigés et des figures")
PLAN = points(FIG["x_contexte"])
SOURCE_NOMS = {"a3": "a3_enonce", "a5": "a5_enonce", "b1": "b1_enonce"}
fausses, nb_ = [], 0
for q_ in V.QUESTIONS:
    textes = [q_["explication"]] + q_.get("etapes", [])
    if q_["type"] == "multi":
        textes += [q_["choix"][i] for i in q_["bonnes"]]
    elif q_["type"] == "qcm":
        textes.append(q_["choix"][q_["bonne"]])
    pts = PLAN if q_["id"].startswith("x") else points(FIG[SOURCE_NOMS[q_["id"]]]) if q_["id"] in SOURCE_NOMS else {}
    noms = mesures(pts, [n_ for n_ in noms_cites(*textes) if all(c_ in pts for c_ in n_)])
    for m_ in chiffrees(" ".join(textes), noms):
        nb_ += 1
        if not relation(m_):
            fausses.append((q_["id"], m_))
V.ok(not fausses and nb_ >= 35, f"les {nb_} égalités et inégalités chiffrées des corrigés sont justes (angles nommés recalculés) {fausses}")
fausses_f, nf = [], 0
for n_, tex in FIG.items():
    pts = points(tex)
    noms = mesures(pts, [m_ for m_ in noms_cites(tex) if all(c_ in pts for c_ in m_)])
    for m_ in chiffrees(tex, noms):
        nf += 1
        if not relation(m_):
            fausses_f.append((n_, m_))
V.ok(not fausses_f and nf >= 15, f"les {nf} égalités et inégalités chiffrées des figures sont justes {fausses_f}")

# ================================================================ quiz 1
V.titre("Quiz 1 : nommer, mesurer, calculer")
q = Q["a1"]
arc1 = FM.DONNEES["a1_enonce"]["angles"][0]
P1 = points(FIG["a1_enonce"])
som = [k_ for k_, v_ in P1.items() if math.dist(v_, arc1[0]) < 1e-3]
cotes = {k_ for k_, v_ in P1.items() if k_ not in som and min(ecart(direc(arc1[0], v_), direc(arc1[0], arc1[1])),
                                                                ecart(direc(arc1[0], v_), direc(arc1[0], arc1[2]))) < 0.5}
V.ok(som == ["L"] and cotes == {"K", "M"}, f"a1 : l'arc est en L, entre [LK) et [LM) ({som}, {sorted(cotes)})")
V.cle(q, [(lambda n_: n_[1] == som[0] and {n_[0], n_[2]} == cotes)(CHAP.findall(ch)[0]) for ch in q["choix"]])
V.ok(sorted(CHAP.findall(" ".join(q["choix"]))) == sorted(["KLM", "LKM", "KML", "LMK"]), "a1 : leurres = sommet K ou M")

q = Q["a2"]
lu, piege, ext = lecture(FIG["a2_enonce"])
V.ok(lu == FM.VALEURS["a2"] == 49 and piege == 131 and not ext and FM.DONNEES["a2_enonce"]["angles"][0][3] == lu,
     "a2 : [Ox) sur le 0 intérieur : on lit 49° ; 131° sur l'autre graduation ; arc de 49°")
V.vf(q, lu == nombre(q["enonce"], 1))
V.ok(nombre(q["enonce"], 1) == piege, "a2 : Malo lit 131°, la graduation extérieure")
V.ok(lu < 90 and "aigu" in q["explication"], "a2 : l'angle est aigu")

q = Q["a3"]
P3 = points(FIG["a3_enonce"])
M3 = mesures(P3, ["ROS", "SOT", "ROT"])
V.ok(M3["ROT"] == 90 and M3["ROS"] == 37 and r"$\widehat{ROS} = 37^\circ$" in q["enonce"] and "droit" in q["enonce"]
     and r"(0.24,0) -- (0.24,0.24) -- (0,0.24)" in FIG["a3_enonce"], "a3 : ROT droit (codé) et ROS = 37° sur la figure")
V.saisies(q, sp.Integer(M3["SOT"]))
V.ok(dans_angle(P3, "SOT", noeuds(FIG["a3_enonce"], "?")[0]), "a3 : le « ? » est dans l'angle SOT")
V.ok(sorted(int(r_) for r_ in q["refusees"]) == sorted([180 - 37, 37, 90 + 37]), "a3 : refusées 143 (180 − 37), 37, 127 (90 + 37)")

q = Q["a4"]
d4 = [degres(ch) for ch in q["choix"]]
juste4 = [sum(d4[0]) == 180, sum(d4[1]) == 90, 180 - d4[2][0] == d4[2][1],
          False,                       # « adjacents » = position ; contre-exemple du corrigé : 30° et 20°
          90 - d4[4][0] == d4[4][1]]
V.cle(q, juste4)
V.ok(30 + 20 != 90 and r"$30^\circ$ et $20^\circ$" in q["explication"] and sum(d4[0]) == 170 and 180 - 29 == 151,
     "a4 : 119 + 51 = 170 ; contre-exemple 30° et 20° ; supplément de 29° = 151°")

q = Q["a5"]
P5p = points(FIG["a5_enonce"])
M5 = mesures(P5p, ["EOH", "EOF", "FOG", "GOH", "EOG", "FOH"])
V.ok(M5["EOH"] == 180 and M5["FOG"] == 90 and M5["EOF"] == FM.VALEURS["a5"] == 54 and r"$\widehat{EOF} = 54^\circ$" in q["enonce"],
     f"a5 : E, O, H alignés ; FOG droit ; EOF = 54° ({M5})")
att5 = [M5["GOH"], M5["EOG"], M5["FOH"], 90 - M5["GOH"]]
V.ok(q["droite"] == [f"${v_}^\\circ$" for v_ in att5] and len(set(att5)) == 4,
     f"a5 : mesures recalculées sur la figure {att5}, un seul appariement")
V.ok(CHAP.findall(" ".join(q["gauche"])) == ["GOH", "EOG", "FOH", "GOH"], "a5 : angles dans l'ordre des mesures")

# ================================================================ quiz 2
V.titre("Quiz 2 : opposés par le sommet, sécante, parallèles")
q = Q["b1"]
PB1 = points(FIG["b1_enonce"])
MB1 = mesures(PB1, ["IOK", "JOL", "IOJ", "KOL", "IOL"])
V.ok(MB1["IOJ"] == MB1["KOL"] == 180 and MB1["IOK"] == 47 and r"$\widehat{IOK} = 47^\circ$" in q["enonce"],
     "b1 : (IJ) et (KL) se coupent en O ; IOK = 47°")
V.cle(q, [degres(ch)[0] == MB1["JOL"] for ch in q["choix"]])
V.ok(sorted(degres(" ".join(q["choix"]))) == sorted([47, 180 - 47, 90 - 47, 2 * 47]) and MB1["IOL"] == 133,
     "b1 : leurres 133 (voisin, double arc IOL), 43 (complément), 94 (double)")
V.ok(dans_angle(PB1, "JOL", noeuds(FIG["b1_enonce"], "?")[0]) and FIG["b1_enonce"].count(r"{$47^{\circ}$}") == 1,
     "b1 : le « ? » est dans JOL ; la mesure cherchée n'est pas écrite")

q = Q["b2"]
PB2 = points(FIG["b2_enonce"])
td, te = FM.DONNEES["b2_enonce"]["secantes"][0][:2]
ts2 = direc(PB2["B"], PB2["A"])
pos1 = secteur_de(direc(PB2["A"], noeuds(FIG["b2_enonce"], "1")[0]), td, ts2)
pos2 = secteur_de(direc(PB2["B"], noeuds(FIG["b2_enonce"], "2")[0]), te, ts2)
V.ok(PB2["A"][1] > PB2["B"][1] and td != te and "ne sont pas parallèles" in q["enonce"],
     f"b2 : (d) en haut par A, (e) en bas par B ; directions {td}° et {te}° : pas parallèles")
V.vf(q, alt_int(pos1, pos2))
V.ok((pos1, pos2) == ("bg", "hd"), f"b2 : angle 1 sous (d) à gauche de (s), angle 2 sur (e) à droite ({pos1}, {pos2})")

q = Q["b3"]
PB3 = points(FIG["b3_enonce"])
ts3 = direc(PB3["B"], PB3["A"])
arcA3 = [a_ for a_ in FM.DONNEES["b3_enonce"]["angles"] if math.dist(a_[0], PB3["A"]) < 1e-2][0]
posA3 = secteur_de(bissectrice(arcA3), 0, ts3)
posQ3 = secteur_de(direc(PB3["B"], noeuds(FIG["b3_enonce"], "?")[0]), 0, ts3)
V.ok(FM.DONNEES["b3_enonce"]["paralleles"] and abs(PB3["A"][1] - 2.143) < 1e-3 and "parallèles" in q["enonce"]
     and arcA3[3] == 59 and posA3 == "hd" and mesure_secteur("hd", 0, ts3) == 59,
     f"b3 : (d) ∥ (e) horizontales ; 59° en A au-dessus de (d), à droite de (s)")
V.saisies(q, sp.Integer(round(mesure_secteur(posQ3, 0, ts3))))
V.ok(posQ3 == "bd" and corresp(posA3, "hd") and sorted(int(r_) for r_ in q["refusees"]) == sorted([59, 90 - 59, 90 + 59]),
     f"b3 : le « ? » est sous (e), à droite de (s) ({posQ3}) ; refusées 59, 31, 149")

q = Q["b4"]
PB4 = points(FIG["b4_enonce"])
ts4 = direc(PB4["V"], PB4["U"])
arcs4 = {k_: [a_ for a_ in FM.DONNEES["b4_enonce"]["angles"] if math.dist(a_[0], PB4[k_]) < 1e-2][0] for k_ in "UV"}
posU, posV = (secteur_de(bissectrice(arcs4[k_]), 0, ts4) for k_ in "UV")
V.ok(PB4["U"][1] > PB4["V"][1] and alt_int(posU, posV) and arcs4["U"][3] == arcs4["V"][3] == FM.VALEURS["b4"] == 74,
     f"b4 : angles de 74° en U ({posU}) et en V ({posV}) : alternes-internes de même mesure")
V.ok(abs(mesure_secteur(posU, 0, ts4) - 74) < 0.01 and abs(mesure_secteur(posV, 0, ts4) - 74) < 0.01,
     "b4 : la figure est juste : avec (d) ∥ (e), ces deux angles mesurent bien 74°")
V.ok([e_.split(" ")[0] for e_ in q["etapes"]] == ["Repérer", "On", "Or,", "Donc"] and r"$74^\circ = 74^\circ.$" in q["etapes"][2]
     and r"$(d) \parallel (e).$" in q["etapes"][3], "b4 : position, données, propriété, conclusion (d) ∥ (e)")

q = Q["b5"]
PB5 = points(FIG["b5_enonce"])
ts5 = direc(PB5["B"], PB5["A"])
arcA5 = FM.DONNEES["b5_enonce"]["angles"][0]
posA5 = secteur_de(bissectrice(arcA5), 0, ts5)
posn = {k_: secteur_de(direc(PB5["B"], noeuds(FIG["b5_enonce"], str(k_))[0]), 0, ts5) for k_ in (1, 2, 3, 4)}
mes = {k_: round(mesure_secteur(p_, 0, ts5)) for k_, p_ in posn.items()}
V.ok(arcA5[3] == 69 and posA5 == "hd" and sorted(posn.values()) == sorted(OPP) and math.dist(arcA5[0], PB5["A"]) < 1e-2,
     f"b5 : 69° en A ({posA5}) ; les numéros 1 à 4 occupent les quatre secteurs en B {posn}")
juste5 = [corresp(posA5, posn[1]) and mes[1] == arcA5[3], mes[1] + mes[2] == 180, mes[2] == 69, mes[3] == 69,
          alt_int(posA5, posn[4])]
V.cle(q, juste5)
V.ok(mes == {1: 69, 2: 111, 3: 69, 4: 111} and OPP[posn[1]] == posn[3], f"b5 : mesures en B {mes} ; 3 opposé à 1")

# ================================================================ épreuve
V.titre("Épreuve : les angles du quartier")
TS = direc(PLAN["Q"], PLAN["P"])
V.ok(abs(TS - FM.VALEURS["plan"]) < 0.01 and PLAN["N"][1] == PLAN["P"][1] == PLAN["M"][1] and PLAN["U"][1] == PLAN["Q"][1] == PLAN["V"][1],
     "plan : (d) par N, P, M et (e) par U, Q, V horizontales (parallèles) ; avenue à 66°")
NOMS_X = noms_cites(*[q_["enonce"] + q_["explication"] + " ".join(q_.get("choix", [])) for q_ in EXO["questions"]])
MX = mesures(PLAN, sorted(set(NOMS_X) | {"RPQ", "QPT", "PQU", "MPT", "NPR", "PQV", "NPQ", "MPQ"}))
V.ok(MX["RPQ"] == 180 and ecart(direc(PLAN["P"], PLAN["R"]), TS) < 0.1, "plan : R sur l'avenue, au-delà de P")


def pos_plan(nom):
    """Position d'un angle nommé du plan : secteur de sa bissectrice autour de son sommet."""
    x_, s_, y_ = (PLAN[c_] for c_ in nom)
    a1, a2 = direc(s_, x_), direc(s_, y_)
    sw = (a2 - a1) % 360
    b_ = (a1 + sw / 2) % 360 if sw < 180 else (a2 + (360 - sw) / 2) % 360
    return secteur_de(b_, 0, TS)


q = EQ["x1"]
lu1, piege1, ext1 = lecture(FIG["x1_enonce"])
V.ok(lu1 == MX["MPQ"] == 114 and piege1 == 66 and ext1, "x1 : rapporteur retourné, [PM) sur le 0 extérieur : 114° ; piège 66°")
V.cle(q, [degres(ch)[0] == lu1 for ch in q["choix"]])
V.ok(sorted(degres(" ".join(q["choix"]))) == sorted([114, 66, 114 - 10, 114 + 20]), "x1 : leurres 66 (autre graduation), 104 (une dizaine de moins), 134 (un nombre écrit de trop)")
q = EQ["x2"]
V.ok(degres(q["enonce"]) == [MX["MPQ"], MX["NPQ"]], "x2 : 114° et 66° sont les mesures du plan")
V.vf(q, MX["NPQ"] == 66 and MX["MPQ"] + MX["NPQ"] == 180)
q = EQ["x3"]
V.ok(MX["QPT"] == 90 and r"$\widehat{QPT} = 90^\circ$" in q["enonce"], "x3 : chemin perpendiculaire à l'avenue (QPT = 90°)")
V.saisies(q, sp.Integer(MX["MPT"]))
V.ok(MX["MPT"] == MX["MPQ"] - 90 == 24 and sorted(int(r_) for r_ in q["refusees"]) == sorted([66, 114, 114 + 90, 66 + 90]),
     "x3 : 114 − 90 = 24 ; refusées 66, 114, 204, 156")
q = EQ["x4"]
V.cle(q, [degres(ch)[0] == MX["NPR"] for ch in q["choix"]])
V.ok(MX["NPR"] == MX["MPQ"] and OPP[pos_plan("NPR")] == pos_plan("MPQ"), "x4 : NPR et MPQ opposés par le sommet, 114°")
q = EQ["x5"]
V.vf(q, alt_int(pos_plan("MPQ"), pos_plan("PQV")))
V.ok((pos_plan("MPQ"), pos_plan("PQV")) == ("bd", "hd"), "x5 : MPQ et PQV sont du même côté de (s) : pas alternes-internes")
q = EQ["x6"]
V.ok(r"$\widehat{MPQ} = 114^\circ$" in q["enonce"] and "parallèles" in q["enonce"], "x6 : rues parallèles, MPQ = 114°")
V.saisies(q, sp.Integer(MX["PQV"]))
V.ok(MX["PQU"] == MX["MPQ"] and alt_int(pos_plan("MPQ"), pos_plan("PQU")) and MX["PQV"] == 180 - MX["PQU"] == 66,
     "x6 : PQU = MPQ (alternes-internes), PQV = 180 − 114 = 66")
q = EQ["x7"]
huit = {round(mesure_secteur(p_, 0, TS)) for p_ in OPP}
juste7 = [alt_int(pos_plan("NPQ"), pos_plan("PQV")), MX["MPQ"] == MX["PQV"], corresp(pos_plan("RPM"), pos_plan("PQV")),
          huit == set(degres(q["choix"][3])), OPP[pos_plan("NPQ")] == pos_plan("MPQ")]
V.cle(q, juste7)
V.ok(huit == {66, 114} and degres(q["enonce"]) == [66, 114], "x7 : aux deux carrefours, deux mesures seulement : 66° et 114°")
q = EQ["x8"]
d8 = FM.DONNEES["x8_enonce"]
P8 = points(FIG["x8_enonce"])
tg = d8["secantes"][0][1]
arcQ8 = [a_ for a_ in d8["angles"] if math.dist(a_[0], P8["Q"]) < 1e-2][0]
arcK8 = [a_ for a_ in d8["angles"] if math.dist(a_[0], P8["K"]) < 1e-2][0]
ts8 = direc(P8["K"], P8["Q"])
pQ8, pK8 = secteur_de(bissectrice(arcQ8), 0, ts8), secteur_de(bissectrice(arcK8), tg, ts8)
parallele8 = arcQ8[3] == arcK8[3]
V.ok(abs(ts8 - TS) < 0.1 and tg == FM.VALEURS["plan"] - FM.VALEURS["x8"] == 3 and corresp(pQ8, pK8) and (arcQ8[3], arcK8[3]) == (66, 63),
     f"x8 : (g) à 3° ; angles correspondants ({pQ8}, {pK8}) : 66° en Q, 63° en K")
juste8 = [corresp(pQ8, pK8) and not parallele8,
          False,                       # une impression visuelle ne prouve rien
          False,                       # presque égaux ≠ égaux
          False]                       # avec des droites parallèles, ils sont égaux
V.cle(q, juste8)
V.ok(r"$66^\circ \neq 63^\circ$" in q["choix"][0] and "correspondants" in q["choix"][0], "x8 : le bon choix cite les correspondants et 66° ≠ 63°")

# ================================================================ figures
V.titre("Figures")
ENONCES = {"a1_enonce", "a2_enonce", "a3_enonce", "a5_enonce", "b1_enonce", "b2_enonce", "b3_enonce", "b4_enonce", "b5_enonce",
           "x1_enonce", "x8_enonce"}
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte"] + list(ENONCES)),
     f"{len(FIG)} figures : un corrigé par question, {len(ENONCES)} figures d'énoncé et le contexte")
V.ok({q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")} == ENONCES, "figures d'énoncé : a1, a2, a3, a5, b1 à b5, x1, x8")
V.ok(all("otGreen" not in FIG[k] for k in ENONCES | {"x_contexte"}), "énoncés et contexte : pas de vert")
def montre(n_, *vals):
    return [v_ for v_ in vals if "$%d^{%scirc}$" % (v_, BS) in FIG[n_] or re.search(r"\{%d\}" % v_, FIG[n_])]


cachees = (montre("a3_enonce", 53) + montre("a5_enonce", 36, 144, 126) + montre("b3_enonce", 121) + montre("b5_enonce", 111)
           + montre("x1_enonce", 114) + montre("a2_enonce", 49, 131))
V.ok(montre("a3_enonce", 37) == [37] and montre("b1_enonce", 47) == [47] and not cachees and "^{" + BS + "circ}" not in FIG["x_contexte"],
     "les figures des énoncés et du contexte ne donnent pas la réponse")
attendus = {"a1_corrige": ["sommet $L$", r"$\widehat{KLM}$"], "a2_corrige": [r"on lit $49^{\circ}$", r"$131^{\circ}$ : graduation extérieure"],
            "a3_corrige": [r"$90^{\circ} - 37^{\circ} = 53^{\circ}$"], "a4_corrige": [r"$119^{\circ} + 51^{\circ} = 170^{\circ}$"],
            "a5_corrige": [r"$180^{\circ} - 54^{\circ} - 90^{\circ} = 36^{\circ}$"],
            "b1_corrige": [r"même mesure, $47^{\circ}$", r"$180^{\circ} - 47^{\circ} = 133^{\circ}$"],
            "b3_corrige": [r"$180^{\circ} - 59^{\circ} = 121^{\circ}$"], "b4_corrige": ["alternes-internes de même mesure"],
            "x1_corrige": [r"on y lit $114^{\circ}$"], "x8_corrige": [r"$66^{\circ} \neq 63^{\circ}$"]}
manque = [(n_, t) for n_, ts in attendus.items() for t in ts if t not in FIG[n_]]
V.ok(not manque, f"valeurs écrites dans les figures {manque}")

V.fin()
