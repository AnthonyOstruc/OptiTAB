# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Construire et comprendre les triangles » (5e, notion 274).

Les figures gardent les coordonnées réelles de leurs points (DONNEES) : angles, longueurs, milieux, pieds de
hauteurs, perpendicularités, centre du cercle circonscrit et aires (formule des coordonnées) sont recalculés, et
chaque arc mesuré est contrôlé. Dans les égalités des corrigés et des figures, les angles (\widehat{…}) et les
longueurs (deux lettres) sont remplacés par leurs valeurs recalculées avant le calcul. Inégalité triangulaire
classée (triangle, aplati, impossible) ; données absentes du cours, des exercices et de la fiche ; aucun objet
nommé A à D dans une question à boutons lettrés ; jamais « brevet » avant la 3e.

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
D = FM.DONNEES
EXO = V.QUIZ["quiz"][2]
EQ = {q_["id"]: q_ for q_ in EXO["questions"]}
BS = chr(92)
FRAC = re.compile(r"\\d?frac\{([^{}]*)\}\{([^{}]*)\}")
DEG = re.compile(r"\^\{?\\circ\}?")


def py(tex):
    s_ = DEG.sub("", tex.replace("$", "")).replace("−", "-").replace("{,}", ".")
    s_ = s_.replace(BS + "mathcal{A} =", "")
    s_ = FRAC.sub(r"((\1)/(\2))", s_)
    for a_, b_ in ((BS + "left(", "("), (BS + "right)", ")"), (BS + "times", "*"), (BS + "div", "/"),
                   (BS + ",", ""), (BS + "neq", "!="), ("^", "**")):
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
    return [int(m_) for m_ in re.findall(r"(\d+)\s*\^\{?\\circ\}?", s_)]


def relation(tex):
    morceaux = re.split(r"(!=|<|>|=)", py(tex))
    v_ = [val(m_) for m_ in morceaux[0::2]]
    ops = morceaux[1::2]
    test = {"=": lambda u, w: u == w, "<": lambda u, w: u < w, ">": lambda u, w: u > w, "!=": lambda u, w: u != w}
    return all(test[o_](v_[i], v_[i + 1]) for i, o_ in enumerate(ops))


# ================================================================ géométrie
def dist(p, q_):
    return math.hypot(q_[0] - p[0], q_[1] - p[1])


def ang(p, o, q_):
    a_ = math.degrees(math.atan2(p[1] - o[1], p[0] - o[0]) - math.atan2(q_[1] - o[1], q_[0] - o[0])) % 360
    return min(a_, 360 - a_)


def aire(*pts):
    return abs(sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1] for i in range(len(pts)))) / 2


def milieu(p, q_):
    return ((p[0] + q_[0]) / 2, (p[1] + q_[1]) / 2)


def perp(a_, b_, c_, d_):
    """(ab) ⟂ (cd) ?"""
    return abs((b_[0] - a_[0]) * (d_[0] - c_[0]) + (b_[1] - a_[1]) * (d_[1] - c_[1])) < 1e-9 * (1 + dist(a_, b_) * dist(c_, d_))


def proche(u, w, eps=1e-6):
    return abs(u - w) < eps


def egal_pt(p, q_):
    return dist(p, q_) < 1e-9


def net(v_):
    """Valeur recalculée écrite comme un nombre : entier ou décimal exact s'il l'est à 10⁻⁶ près."""
    for nd in range(0, 4):
        if abs(v_ * 10 ** nd - round(v_ * 10 ** nd)) < 1e-6:
            return str(round(v_, nd)) if nd else str(round(v_))
    return "%.6f" % v_


def remplace(m_, pts, tris=()):
    """Angles et longueurs nommés remplacés par leurs valeurs recalculées sur la figure."""
    def chapeau(c_):
        n_ = c_.group(1)
        if len(n_) == 3 and all(x_ in pts for x_ in n_):
            return net(ang(pts[n_[0]], pts[n_[1]], pts[n_[2]]))
        if len(n_) == 1:
            for t_ in tris:
                if n_ in t_:
                    a_, b_ = [x_ for x_ in t_ if x_ != n_]
                    return net(ang(pts[a_], pts[n_], pts[b_]))
        return c_.group(0)
    m_ = re.sub(r"\\widehat\{([A-Z]{1,3})\}", chapeau, m_)
    return re.sub(r"(?<![\\A-Za-z])([A-Z])([A-Z])(?![A-Za-z])",
                  lambda c_: net(dist(pts[c_.group(1)], pts[c_.group(2)])) if c_.group(1) in pts and c_.group(2) in pts else c_.group(0), m_)


def chiffrees(texte, pts=None, tris=()):
    for m_ in formules(texte):
        if pts:
            m_ = remplace(m_, pts, tris)
        nu = re.sub(r"\\(d?frac|times|div|left|right|neq|circ|mathcal\{A\})", "", m_)
        if re.search(r"(=|<|>|neq)", m_) and py(m_)[:1] not in ("=", "<", ">", "*", "/") and not re.search(r"[a-zA-Z]", nu):
            yield m_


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
                     r"expression|phrase|valeur|formule|calcul|situation|colonne|graphique|mesure|étape|trio)", re.I)
V.ok(not [q_["id"] for q_ in V.QUESTIONS if rang_re.search(q_["explication"] + q_["enonce"] + " ".join(q_.get("choix", [])))],
     "aucun choix cité par son rang (les choix sont mélangés à l'affichage)")


def lettres_ad(texte):
    maths = " ".join(re.sub(r"\\[a-zA-Z]+", "", m_) for m_ in formules(texte))
    return re.search(r"[A-D]", maths) or re.search(r"\b(formule|graphique|tarif|point|figure|schéma|courbe|situation|angle|"
                                                    r"droite|triangle) [A-D]\b", texte)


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
cours = (dossier / "cours_269.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_189.txt").read_text(encoding="utf-8")
fig_cours = (dossier / "figures" / "figures.py").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI")
P6 = V.QUIZ["parties"]
V.ok(len(P6) == 6 and all(f"## {r_}. {p_}" in cours for r_, p_ in zip(romains, P6)) and "## VII." not in cours,
     "parties = titres du cours (I à VI)")
QZ = V.QUIZ["quiz"][:2]
V.ok(len(V.QUIZ["quiz"]) == 3 and [bl["parties"] for bl in QZ] == [P6[0:3], P6[3:6]],
     "5e : 2 quiz de cours (3 + 3 parties) puis l'épreuve")
V.ok([bl["duree"] for bl in QZ] == [6, 6], "durées : 6 min par quiz")
for bl in QZ:
    V.ok([q_["niveau"][0] for q_ in bl["questions"]] == list("DDEEA"), f"« {bl['titre']} » : niveaux D, D, E, E, A")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == P6, "l'épreuve porte sur les six parties")
ordre_p = [P6.index(q_["partie"]) for q_ in EXO["questions"]]
V.ok(len(EXO["questions"]) == 8 and set(ordre_p) == set(range(6)) and ordre_p == sorted(ordre_p),
     f"l'épreuve a 8 questions qui suivent l'ordre du cours et couvrent les six parties {ordre_p}")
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
    if re.fullmatch(r"[^\W\d_]+", d_):
        return re.search(r"\b%s\b" % re.escape(d_.lower()), texte.lower()) is not None
    dol = d_.startswith("$") and d_.endswith("$")
    return nrm(d_, dol) in nrm(texte, dol)


DONNEES = ["Nina", "baguettes", "Yanis", "Inès", "Elio", "Mia", "Noah", "kermesse", "fanion", "stands",
           "$4{,}6$ cm", "$25$ m", "$29$ m", "$36$ m", "$20$ m", "$26$ cm$^2$"]
absentes = [d for d in DONNEES if not dans(d, enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if dans(d, tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = ["champ", "jardin", "Léa", "Lina", "gazon"]
V.ok(all(dans(d, tout) for d in deja), f"exemples et contextes des sources relevés {[d for d in deja if not dans(d, tout)]}")
V.ok(not [d for d in deja if dans(d, enonces)], f"aucun des {len(deja)} contextes des sources n'est repris (champ, jardin de Léa…)")
deg_src = {int(m_) for m_ in re.findall(r"(\d+)\s*(?:\^\{?\\circ\}?|°)", tout)}
deg_q = {int(m_) for m_ in re.findall(r"(\d+)\s*\^\{?\\circ\}?", enonces)} - {45, 60, 90, 180}
V.ok(len(deg_src) >= 30 and not (deg_q & deg_src),
     f"aucune des {len(deg_q)} mesures d'angles des énoncés (hors 45°, 60°, 90°, 180°) n'est prise dans les {len(deg_src)} des sources {sorted(deg_q & deg_src)}")
TRIO = re.compile(r"\$(\d+(?:\{,\}\d+)?)\$\s*cm,\s*\$(\d+(?:\{,\}\d+)?)\$\s*cm\s*et\s*\$(\d+(?:\{,\}\d+)?)\$\s*cm")
trios_src = {tuple(sorted(float(x_.replace("{,}", ".")) for x_ in t_)) for t_ in TRIO.findall(tout)}
trios_src |= {tuple(sorted(map(float, t_))) for t_ in re.findall(r"\(([\d.]+), ([\d.]+), ([\d.]+), r\"", fig_cours)}
trios_q = {tuple(sorted(float(x_.replace("{,}", ".")) for x_ in t_)) for t_ in TRIO.findall(enonces)}
V.ok(len(trios_src) >= 6 and len(trios_q) == 4 and not (trios_q & trios_src),
     f"les 4 trios de longueurs du quiz sont absents des {len(trios_src)} trios des sources")

# ================================================================ figures : arcs et égalités
V.titre("Figures : angles dessinés et égalités")
fausses_a, na = [], 0
for n_, d_ in D.items():
    for o, p, q_, v_ in d_.get("angles", []):
        na += 1
        if abs(ang(p, o, q_) - v_) > 1e-6:
            fausses_a.append((n_, v_, round(ang(p, o, q_), 4)))
V.ok(not fausses_a and na >= 25, f"les {na} arcs mesurés ont exactement la mesure annoncée {fausses_a}")
lab_re = re.compile(r"\\node\[lab,text=[^\]]*anchor=center\] at \([^)]*\) \{(?:\\textcolor\{[^}]*\}\{)?\$(\d+)\^\{\\circ\}\$")
mauvaises, nl = [], 0
for n_, code in FIG.items():
    vals = {round(v_) for *_, v_ in D[n_].get("angles", [])}
    for m_ in lab_re.findall(code):
        nl += 1
        if int(m_) not in vals:
            mauvaises.append((n_, m_))
V.ok(not mauvaises and nl >= 20, f"les {nl} mesures écrites près d'un arc sont celles d'un arc dessiné {mauvaises}")
TRIS = {"a2": ["RST"], "a3": ["KLM"], "a4": ["UVW", "XYZ"], "a5": ["PQS", "GHI"], "x2": ["STU"]}
PLAN = {**D["x_contexte"]["points"], **D["x5_corrige"]["points"], **D["x6_corrige"]["points"], **D["x4_corrige"]["points"]}


def points_de(qid):
    if qid.startswith("x"):
        return PLAN if qid != "x2" else D["x2_corrige"]["points"]
    return D[f"{qid}_corrige"].get("points", {})


fausses, nb_ = [], 0
for q_ in V.QUESTIONS:
    textes = [q_["explication"]] + q_.get("etapes", [])
    if q_["type"] == "multi":
        textes += [q_["choix"][i] for i in q_["bonnes"]]
    elif q_["type"] == "qcm":
        textes.append(q_["choix"][q_["bonne"]])
    for m_ in chiffrees(" ".join(textes), points_de(q_["id"]), TRIS.get(q_["id"], ())):
        nb_ += 1
        if not relation(m_):
            fausses.append((q_["id"], m_))
V.ok(not fausses and nb_ >= 60, f"les {nb_} égalités et inégalités des corrigés sont justes (angles et longueurs recalculés) {fausses}")
fausses_f, nf = [], 0
for n_, tex in FIG.items():
    for m_ in chiffrees(tex, D[n_].get("points"), TRIS.get(n_[:2], ())):
        nf += 1
        if not relation(m_):
            fausses_f.append((n_, m_))
V.ok(not fausses_f and nf >= 25, f"les {nf} égalités et inégalités des figures sont justes {fausses_f}")

# ================================================================ quiz 1
V.titre("Quiz 1 : existence, angles, constructions")


def classe(t_):
    g_ = max(t_)
    s_ = sum(t_) - g_
    return "triangle" if g_ < s_ else ("aplati" if g_ == s_ else "impossible")


q = Q["a1"]
trios = [tuple(Fr(x_) for x_ in re.findall(r"\$(\d+)\$", ch)) for ch in q["choix"]]
V.cle(q, [classe(t_) == "triangle" for t_ in trios])
V.ok([classe(t_) for t_ in trios] == ["triangle", "impossible", "aplati", "impossible"] and [sorted(t_) for t_ in trios]
     == [sorted(t_) for t_ in FM.VALEURS["a1"]], "a1 : un triangle, un aplati, deux impossibles (dont le piège de la plus petite longueur)")
t4 = trios[3]
V.ok(min(t4) < sum(t4) - min(t4) and classe(t4) == "impossible", "a1 : 3 < 4 + 9 est vrai, mais 9 > 3 + 4")
q = Q["a2"]
p2 = D["a2_enonce"]["points"]
aR, aS, aT = ang(p2["S"], p2["R"], p2["T"]), ang(p2["R"], p2["S"], p2["T"]), ang(p2["R"], p2["T"], p2["S"])
V.ok(proche(aR, 64) and proche(aS, 49) and degres(q["enonce"])[:2] == [64, 49], "a2 : R = 64° et S = 49° sur la figure")
V.vf(q, proche(aT, degres(q["enonce"])[2]))
V.ok(proche(aT, 67) and "?" in FIG["a2_enonce"] and "67" not in re.sub(r"\(.*?\)", "", FIG["a2_enonce"]), "a2 : T = 67° (figure de l'énoncé : « ? »)")
q = Q["a3"]
p3 = D["a3_enonce"]["points"]
V.ok(proche(dist(p3["K"], p3["L"]), dist(p3["K"], p3["M"])) and proche(ang(p3["L"], p3["K"], p3["M"]), 48), "a3 : KL = KM et K = 48° sur la figure")
aL = ang(p3["K"], p3["L"], p3["M"])
V.saisies(q, sp.Integer(round(aL)))
V.ok(proche(aL, 66) and sorted(int(r_) for r_ in q["refusees"]) == sorted([180 - 48, 48, 48 // 2]), "a3 : 66° ; refusées 132, 48, 24")
q = Q["a4"]
p4 = D["a4_corrige"]["points"]
V.ok(proche(dist(p4["U"], p4["V"]), 6) and proche(dist(p4["U"], p4["W"]), 4) and proche(ang(p4["V"], p4["U"], p4["W"]), 43)
     and proche(dist(p4["X"], p4["Y"]), 5) and proche(ang(p4["Y"], p4["X"], p4["Z"]), 61) and proche(ang(p4["X"], p4["Z"], p4["Y"]), 77),
     "a4 : UV = 6, UW = 4, angle U = 43° ; XY = 5, X = 61°, Z = 77° sur la figure")


def compris(angle_, c1, c2):
    commun = set(c1) & set(c2)
    return commun == {angle_[1]}


juste4 = [compris("VUW", "UV", "UW"), compris("VUW", "UV", "VW"), sum(degres(q["choix"][2])) < 180, True,
          proche(ang(p4["X"], p4["Y"], p4["Z"]), degres(q["choix"][4])[-1])]
V.cle(q, juste4)
V.ok(sum(degres(q["choix"][2])) == 183, "a4 : 95 + 88 = 183 > 180")
q = Q["a5"]
p5 = D["a5_corrige"]["points"]
att5 = [60, 45, round(ang(p5["P"], p5["Q"], p5["S"]), 6), round(ang(p5["G"], p5["I"], p5["H"]), 6)]
V.ok(proche(ang(p5["Q"], p5["P"], p5["S"]), 116) and proche(dist(p5["P"], p5["Q"]), dist(p5["P"], p5["S"]))
     and proche(ang(p5["I"], p5["G"], p5["H"]), 27) and proche(ang(p5["G"], p5["H"], p5["I"]), 91), "a5 : PQS isocèle en P (116°) ; GHI : 27° et 91°")
V.ok([float(v_) for v_ in (degres(d_)[0] for d_ in q["droite"])] == [float(v_) for v_ in att5] and len(set(att5)) == 4,
     f"a5 : mesures recalculées sur la figure {att5}, un seul appariement")
V.ok({v_ for *_, v_ in D["a5_corrige"]["angles"]} >= {60, 45}, "a5 : l'équilatéral (trois arcs de 60°) et le rectangle isocèle (45°) sont dessinés")

# ================================================================ quiz 2
V.titre("Quiz 2 : médiatrices, hauteurs, aires, médianes")
q = Q["b1"]
pb1 = D["b1_enonce"]["points"]
V.ok(egal_pt(pb1["I"], milieu(pb1["G"], pb1["H"])) and perp(pb1["I"], pb1["O"], pb1["G"], pb1["H"]) and proche(dist(pb1["O"], pb1["G"]), 4.6),
     "b1 : (d) perpendiculaire à [GH] en son milieu ; OG = 4,6 cm")
OH = dist(pb1["O"], pb1["H"])
V.cle(q, [bool(re.search(r"\d", ch)) and proche(float(nombre(ch)), OH) for ch in q["choix"]])
V.ok(proche(OH, 4.6) and sorted(float(nombre(ch)) for ch in q["choix"][:3]) == [2.3, 4.6, 9.2], "b1 : OH = 4,6 ; leurres 9,2 (double) et 2,3 (moitié)")
q = Q["b2"]
pb2 = D["b2_corrige"]["points"]
V.ok(egal_pt(pb2["P"], milieu(pb2["L"], pb2["M"])) and perp(pb2["K"], pb2["H"], pb2["L"], pb2["M"]) and dist(pb2["H"], pb2["P"]) > 1,
     "b2 : P milieu de [LM] ; H pied de la hauteur, loin de P")
V.vf(q, perp(pb2["K"], pb2["P"], pb2["L"], pb2["M"]))
q = Q["b3"]
pb3 = D["b3_enonce"]["points"]
FG, EG, EH = dist(pb3["F"], pb3["G"]), dist(pb3["E"], pb3["G"]), dist(pb3["E"], pb3["H"])
V.ok(proche(FG, 8) and proche(EG, 5) and proche(EH, 4) and perp(pb3["E"], pb3["H"], pb3["F"], pb3["G"]) and pb3["H"][1] == 0
     and 0 < pb3["H"][0] < 8, "b3 : FG = 8, EG = 5, EH = 4, (EH) ⟂ (FG), H sur [FG]")
V.saisies(q, sp.Integer(round(aire(pb3["E"], pb3["F"], pb3["G"]))))
V.ok(proche(aire(pb3["E"], pb3["F"], pb3["G"]), 16) and sorted(int(r_) for r_ in q["refusees"]) == sorted([8 * 4, 8 * 5 // 2, 8 * 5]),
     "b3 : aire 16 cm² (coordonnées) ; refusées 32, 20, 40")
q = Q["b4"]
pb4 = D["b4_corrige"]["points"]
O4 = pb4["O"]
V.ok(egal_pt(pb4["I"], milieu(pb4["R"], pb4["S"])) and egal_pt(pb4["J"], milieu(pb4["S"], pb4["T"]))
     and perp(pb4["I"], O4, pb4["R"], pb4["S"]) and perp(pb4["J"], O4, pb4["S"], pb4["T"])
     and proche(dist(O4, pb4["R"]), dist(O4, pb4["S"])) and proche(dist(O4, pb4["R"]), dist(O4, pb4["T"])),
     "b4 : I et J milieux, O sur les deux médiatrices, OR = OS = OT")
V.ok([e_.split(" ")[0] for e_ in q["etapes"]] == ["Construire", "Tracer", "Placer", "Tracer"] and "$I$" in q["etapes"][1]
     and "$O$" in q["etapes"][2] and "centre $O$" in q["etapes"][3], "b4 : milieux, perpendiculaires, centre, cercle (ordre unique)")
q = Q["b5"]
pb5 = D["b5_corrige"]["points"]
G5, H5, K5, M5, N5 = (pb5[k_] for k_ in "GHKMN")
V.ok(egal_pt(M5, milieu(H5, K5)) and proche(aire(G5, H5, K5), 26) and "$26$ cm$^2$" in q["enonce"] and perp(G5, N5, H5, K5),
     "b5 : M milieu de [HK] ; aire de GHK = 26 cm² sur la figure ; [GN] hauteur")
Gc = ((G5[0] + H5[0] + K5[0]) / 3, (G5[1] + H5[1] + K5[1]) / 3)
Oc = (H5[0] + K5[0]) / 2, None
centre_circ = FM.centre_circ(G5, H5, K5)
juste5 = [True, perp(G5, M5, H5, K5), proche(aire(G5, H5, M5), aire(G5, M5, K5)), proche(aire(G5, H5, M5), float(nombre(q["choix"][3], 1))),
          dist(Gc, centre_circ) < 1e-6]
V.cle(q, juste5)
V.ok(dist(Gc, centre_circ) > 0.1, "b5 : le centre de gravité n'est pas le centre du cercle circonscrit")

# ================================================================ épreuve
V.titre("Épreuve : le terrain de la kermesse")
P_, Q_, R_, H_, M_, K_, O_ = (PLAN[k_] for k_ in "PQRHMKO")
PQ, PR, QR = dist(P_, Q_), dist(P_, R_), dist(Q_, R_)
PH = dist(P_, H_)
A_ = aire(P_, Q_, R_)
V.ok(proche(PQ, 25) and proche(PR, 29) and proche(QR, 36) and perp(P_, H_, Q_, R_) and proche(PH, 20) and proche(A_, 360)
     and all(f"{v_}$ m" in EXO["contexte"] for v_ in (36, 25, 29, 20)),
     "terrain : PQ = 25, PR = 29, QR = 36, PH = 20 (pied H sur [QR]), aire 360 m² (coordonnées)")
q = EQ["x1"]
V.cle(q, [ch.startswith(r"$25 + 29 = 54$ et $36 <") for ch in q["choix"]])
V.ok(classe((PQ, PR, QR)) == "triangle" and max(PQ, PR, QR) == QR, "x1 : le plus grand côté est QR ; 36 < 54")
q = EQ["x2"]
pf = D["x2_corrige"]["points"]
aS2, aT2 = ang(pf["T"], pf["S"], pf["U"]), ang(pf["S"], pf["T"], pf["U"])
V.ok(proche(dist(pf["S"], pf["T"]), dist(pf["S"], pf["U"])) and proche(aS2, 42), "x2 : fanion isocèle en S, S = 42°")
V.vf(q, proche(aT2, degres(q["enonce"])[1]))
V.ok(proche(aT2, 69), "x2 : T = 69°")
q = EQ["x3"]
p3x = D["x3_corrige"]["points"]
ech = FM.VALEURS["echelle"]
V.ok(proche(dist(p3x["Q"], p3x["P"]), PQ / ech) and proche(dist(p3x["R"], p3x["P"]), PR / ech) and proche(dist(p3x["Q"], p3x["R"]), QR / ech),
     "x3 : le plan est le terrain réduit à 1 cm pour 5 m")
V.saisies(q, sp.Integer(round(PQ / ech)))
V.ok([r_.replace(",", ".") for r_ in q["refusees"]] == [str(QR / ech), str(PR / ech), str(round(PQ * ech))], "x3 : refusées 7,2 (QR), 5,8 (PR), 125 (× 5)")
q = EQ["x4"]
V.ok(proche(dist(O_, P_), dist(O_, Q_)) and proche(dist(O_, P_), dist(O_, R_)) and not egal_pt(O_, M_)
     and not proche(QR ** 2, PQ ** 2 + PR ** 2), "x4 : OP = OQ = OR ; O n'est pas le milieu de [QR] (terrain non rectangle)")
V.cle(q, ["médiatrices" in ch for ch in q["choix"]])
q = EQ["x5"]
V.ok(egal_pt(M_, milieu(Q_, R_)) and proche(dist(Q_, H_), 15) and proche(dist(Q_, M_), 18) and not proche(PQ, PR), "x5 : QH = 15, QM = 18, PQ ≠ PR")
V.vf(q, perp(P_, M_, Q_, R_))
q = EQ["x6"]
RK = dist(R_, K_)
V.ok(perp(R_, K_, P_, Q_) and proche(aire(P_, Q_, R_), PQ * RK / 2), "x6 : [RK] ⟂ (PQ) ; même aire avec la base [PQ]")
V.saisies(q, sp.Rational(round(RK * 10), 10))
V.ok(proche(RK, 28.8) and [float(r_.replace(",", ".")) for r_ in q["refusees"]] == [RK / 2, PH, PR, 2 * RK], "x6 : 28,8 m ; refusées 14,4, 20, 29, 57,6")
q = EQ["x7"]
juste7 = [proche(dist(Q_, M_), 18) and proche(dist(M_, R_), 18), perp(P_, M_, Q_, R_),
          proche(aire(P_, Q_, M_), 180) and proche(aire(P_, M_, R_), 180), proche(aire(P_, Q_, H_), aire(P_, H_, R_)),
          Q_[1] == M_[1] == R_[1]]           # mêmes bases sur (QR), même sommet P : même hauteur [PH]
V.cle(q, juste7)
V.ok(proche(aire(P_, Q_, H_), 150) and proche(aire(P_, H_, R_), 210), "x7 : PQH = 150 m², PHR = 210 m²")
q = EQ["x8"]
pieds = D["x8_corrige"]["pieds"]
aires8 = [aire(P_, pieds[i], pieds[i + 1]) for i in range(4)]
V.ok(egal_pt(pieds[0], Q_) and egal_pt(pieds[-1], R_) and all(proche(a_, 90) for a_ in aires8), f"x8 : quatre stands de 90 m² {aires8}")
V.cle(q, [proche(float(nombre(ch)), aires8[0]) for ch in q["choix"]])
V.ok(sorted(float(nombre(ch)) for ch in q["choix"]) == sorted([A_ / 4, A_ / 2, A_ / 3, A_ / 8]), "x8 : leurres 180 (moitié), 120 (÷ 3), 45")

# ================================================================ figures
V.titre("Figures")
ENONCES = {"a2_enonce", "a3_enonce", "b1_enonce", "b2_enonce", "b3_enonce", "b4_enonce", "b5_enonce", "x2_enonce"}
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte"] + list(ENONCES)),
     f"{len(FIG)} figures : un corrigé par question, {len(ENONCES)} figures d'énoncé et le contexte")
V.ok({q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")} == ENONCES, "figures d'énoncé : a2, a3, b1 à b5, x2")
V.ok(all("otGreen" not in FIG[k] and "rep" not in re.findall(r"\\draw\[(\w+)", FIG[k]) for k in ENONCES | {"x_contexte"}),
     "énoncés et contexte : pas de vert")
V.ok("66" not in re.sub(r"\(.*?\)", "", FIG["a3_enonce"]) and "16" not in re.sub(r"\(.*?\)|anchor=[\d.]+", "", FIG["b3_enonce"])
     and FIG["b1_enonce"].count("4{,}6") == 1 and "13" not in re.sub(r"\(.*?\)", "", FIG["b5_enonce"])
     and "69" not in re.sub(r"\(.*?\)", "", FIG["x2_enonce"]) and not re.search(r"\$O\$|\$H\$|\$M\$", FIG["x_contexte"]),
     "les figures des énoncés et du contexte ne donnent pas la réponse (ni O, ni H, ni M sur le plan)")

V.fin()
