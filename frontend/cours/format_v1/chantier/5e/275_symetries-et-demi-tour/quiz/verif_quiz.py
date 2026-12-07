# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Symétries et demi-tour » (5e, notion 275).

Les figures gardent les coordonnées de leurs points (DONNEES, et X pour le logo de l'épreuve) : chaque image est
recalculée par la transformation (symétrie d'axe vertical, horizontal, en diagonale ou quelconque ; demi-tour),
puis les chemins sur quadrillage, distances, milieux, perpendiculaires, angles, aires, périmètres et sens de
lecture sont vérifiés. Axes et centres de symétrie sont testés sur les motifs (ensembles de pièces). Dans les
égalités des corrigés et des figures, les longueurs (deux points) et les angles (\widehat{…}) sont remplacés par
leurs valeurs recalculées. Données absentes du cours, des exercices et de la fiche ; aucun objet nommé A à D dans
une question à boutons lettrés ; jamais « brevet » avant la 3e.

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
X = FM.X
EXO = V.QUIZ["quiz"][2]
EQ = {q_["id"]: q_ for q_ in EXO["questions"]}
BS = chr(92)
FRAC = re.compile(r"\\d?frac\{([^{}]*)\}\{([^{}]*)\}")
DEG = re.compile(r"\^\{?\\circ\}?")
TOK = r"[A-Z](?:_\{?\d\}?|')?"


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
    return abs(sens(*pts))


def sens(*pts):
    return sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1] for i in range(len(pts))) / 2


def milieu(p, q_):
    return ((p[0] + q_[0]) / 2, (p[1] + q_[1]) / 2)


def perp(a_, b_, c_, d_):
    return abs((b_[0] - a_[0]) * (d_[0] - c_[0]) + (b_[1] - a_[1]) * (d_[1] - c_[1])) < 1e-9


def paral(a_, b_, c_, d_):
    return abs((b_[0] - a_[0]) * (d_[1] - c_[1]) - (b_[1] - a_[1]) * (d_[0] - c_[0])) < 1e-9


def proche(u, w, eps=1e-6):
    return abs(u - w) < eps


def egal_pt(p, q_):
    return dist(p, q_) < 1e-9


def dt(p, o):
    return (2 * o[0] - p[0], 2 * o[1] - p[1])


def refl(p, a_, b_):
    ux, uy = b_[0] - a_[0], b_[1] - a_[1]
    t_ = ((p[0] - a_[0]) * ux + (p[1] - a_[1]) * uy) / (ux * ux + uy * uy)
    h_ = (a_[0] + t_ * ux, a_[1] + t_ * uy)
    return (2 * h_[0] - p[0], 2 * h_[1] - p[1])


def cote(p, a_, b_):
    return (b_[0] - a_[0]) * (p[1] - a_[1]) - (b_[1] - a_[1]) * (p[0] - a_[0])


def piece(pts):
    return frozenset((round(x_, 6) + 0.0, round(y_, 6) + 0.0) for x_, y_ in pts)


def motif(pieces):
    return frozenset(piece(p_) for p_ in pieces)


def image(pieces, t_):
    return motif([[t_(p) for p in p_] for p_ in pieces])


def net(v_):
    for nd in range(0, 4):
        if abs(v_ * 10 ** nd - round(v_ * 10 ** nd)) < 1e-6:
            return str(round(v_, nd)) if nd else str(round(v_))
    return "%.6f" % v_


def nom(tok):
    return tok.replace("_", "").replace("{", "").replace("}", "")


def remplace(m_, pts, ech=1):
    """Angles (\\widehat{…}) et longueurs (deux points) remplacés par leurs valeurs recalculées sur la figure."""
    def chapeau(c_):
        t_ = [nom(x_) for x_ in re.findall(TOK, c_.group(1))]
        if len(t_) == 3 and all(x_ in pts for x_ in t_):
            return net(ang(pts[t_[0]], pts[t_[1]], pts[t_[2]]))
        return c_.group(0)
    m_ = re.sub(r"\\widehat\{([^{}]*)\}", chapeau, m_)

    def longueur(c_):
        a_, b_ = nom(c_.group(1)), nom(c_.group(2))
        if a_ in pts and b_ in pts:
            return net(dist(pts[a_], pts[b_]) * ech)
        return c_.group(0)
    return re.sub(r"(?<![\\A-Za-z{(\[])(%s)(%s)(?![A-Za-z_'{])" % (TOK, TOK), longueur, m_)


def chiffrees(texte, pts=None, ech=1):
    for m_ in formules(texte):
        if pts:
            m_ = remplace(m_, pts, ech)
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
    """Lettre A, B, C ou D seule (point, objet), avec ou sans $ : elle se confondrait avec les boutons lettrés."""
    t_ = texte.replace(BS + "mathcal{A}", "")
    maths = " ".join(re.sub(r"\\[a-zA-Z]+", "", m_) for m_ in formules(t_))
    hors = re.sub(r"\$[^$]+\$", " ", t_)
    return re.search(r"[A-D]", maths) or re.search(r"(?<![A-Za-zÀ-ÿ'’])[A-D](?![A-Za-zÀ-ÿ'’])", hors)


lettres = []
for q_ in V.QUESTIONS:
    if q_["type"] in ("qcm", "associer"):
        t_ = " ".join([q_["enonce"], q_["explication"]] + q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", []))
        t_ += " ".join(re.findall(r"\{(\$[^{}]*\$)\}", FIG.get(q_.get("figure") or "", "") + FIG[q_["figure_corrige"]]))
        if lettres_ad(t_):
            lettres.append(q_["id"])
V.ok(not lettres, f"aucun point ni objet nommé A à D dans les questions à boutons lettrés (énoncé, choix, corrigé, figures) {lettres}")
V.ok(not [q_["id"] for q_ in V.QUESTIONS for e_ in q_.get("etapes", []) if not e_.endswith(".$")],
     "étapes d'ordre : le point final est dans la formule")
grilles = [tuple(sorted(q_["bonnes"])) for q_ in V.QUESTIONS if q_["type"] == "multi"]
V.ok(len(grilles) == len(set(grilles)), f"questions à cocher : grilles de réponses toutes différentes {grilles}")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_270.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_190.txt").read_text(encoding="utf-8")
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
V.ok(not [q_["id"] for q_ in V.QUESTIONS if q_["type"] == "saisie" and q_.get("nature") != "nombre"], "saisies : nature « nombre »")

# --- données absentes des sources
enonces = " ".join(q_["enonce"] + " " + " ".join(q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", []) + q_.get("etapes", []))
                   for q_ in V.QUESTIONS) + " " + EXO["contexte"]


def nrm(s_, dollars):
    s_ = s_.replace(BS + ",", "").replace("’", "'")
    if not dollars:
        s_ = s_.replace("$", "")
    return re.sub(r"\s+", "", s_).lower()


def dans(d_, texte):
    if re.fullmatch(r"[^\W\d_]+( [^\W\d_]+)?", d_):
        return re.search(r"\b%s\b" % re.escape(d_.lower()), texte.lower()) is not None
    dol = d_.startswith("$") and d_.endswith("$")
    return nrm(d_, dol) in nrm(texte, dol)


DONNEES = ["Zoé", "Ilan", "Lina", "Sacha", "Malik", "Jade", "Nora", "grande roue", "nacelle", "logo", "club", "perce",
           "$12{,}5$ m", "$5{,}4$ cm", "$2{,}6$ cm", "$38^\\circ$"]
absentes = [d for d in DONNEES if not dans(d, enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if dans(d, tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = ["Léo", "drapeau", "carreleur", "NON", "TOT", "pentagone"]
V.ok(all(dans(d, tout) for d in deja), f"exemples et contextes des sources relevés {[d for d in deja if not dans(d, tout)]}")
V.ok(not [d for d in deja if dans(d, enonces)], f"aucun des {len(deja)} contextes des sources n'est repris (drapeau, carreleur, lettres…)")
deg_src = {int(m_) for m_ in re.findall(r"(\d+)\s*(?:\^\{?\\circ\}?|°)", tout)}
deg_q = {int(m_) for m_ in re.findall(r"(\d+)\s*\^\{?\\circ\}?", enonces)} - {45, 60, 90, 180}
V.ok(deg_src and deg_q and not (deg_q & deg_src),
     f"les mesures d'angles des énoncés {sorted(deg_q)} ne sont pas prises dans celles des sources {sorted(deg_src)}")

# ================================================================ égalités des corrigés et des figures
V.titre("Égalités des corrigés et des figures")
ECH = {"a3": FM.A3["echelle"]}
PLAN = {k_: X[k_] for k_ in X if k_ != "x_d"}


def points_de(qid):
    return PLAN if qid.startswith("x") else D[f"{qid}_corrige"].get("points", {})


fausses, nb_ = [], 0
for q_ in V.QUESTIONS:
    textes = [q_["explication"]] + q_.get("etapes", [])
    if q_["type"] == "multi":
        textes += [q_["choix"][i] for i in q_["bonnes"]]
    elif q_["type"] == "qcm":
        textes.append(q_["choix"][q_["bonne"]])
    for m_ in chiffrees(" ".join(textes), points_de(q_["id"]), ECH.get(q_["id"], 1)):
        nb_ += 1
        if not relation(m_):
            fausses.append((q_["id"], m_))
V.ok(not fausses and nb_ >= 30, f"les {nb_} égalités des corrigés sont justes (longueurs et angles recalculés) {fausses}")
fausses_f, nf = [], 0
for n_, tex in FIG.items():
    pts = PLAN if n_.startswith("x") else D[n_].get("points")
    for m_ in chiffrees(tex, pts, ECH.get(n_[:2], 1)):
        nf += 1
        if not relation(m_):
            fausses_f.append((n_, m_))
V.ok(not fausses_f and nf >= 8, f"les {nf} égalités des figures sont justes {fausses_f}")

# ================================================================ quiz 1
V.titre("Quiz 1 : symétrie axiale et demi-tour")
q = Q["a1"]
p1 = D["a1_corrige"]["points"]
y_d = D["a1_corrige"]["axe_y"]
U, U2 = p1["U"], p1["U'"]
V.ok(egal_pt(U2, (U[0], 2 * y_d - U[1])) and U[1] - y_d == 3 and "$3$ carreaux au-dessus" in q["enonce"],
     "a1 : U à 3 carreaux au-dessus de (d) ; U' recalculé par la symétrie d'axe horizontal")
candidats = [(U[0], y_d - 3), (U[0], y_d - 6), (U[0], U[1] - 3), (U[0] + 3, U[1])]
V.cle(q, [egal_pt(c_, U2) for c_ in candidats])
V.ok(egal_pt(candidats[2], (U[0], y_d)), "a1 : le leurre « 3 carreaux sous U » tombe sur l'axe")
q = Q["a2"]
p2 = D["a2_corrige"]["points"]
E, O, E2 = p2["E"], p2["O"], p2["E'"]
chemin = (O[0] - E[0], O[1] - E[1])
V.ok(chemin == (4, 2) and "$4$ carreaux vers la droite, puis $2$ vers le haut" in q["enonce"], "a2 : de E à O, 4 à droite et 2 vers le haut")
ilan = (O[0] - 4, O[1] - 2)
V.ok(egal_pt(ilan, E) and egal_pt(E2, dt(E, O)) and egal_pt(milieu(E, E2), O), "a2 : le chemin d'Ilan ramène en E ; E' = demi-tour de E")
V.vf(q, egal_pt(ilan, E2))
q = Q["a3"]
p3 = D["a3_corrige"]["points"]
r3, ech3 = D["a3_corrige"]["r"], FM.A3["echelle"]
J, O3, J2 = p3["J"], p3["O"], p3["J'"]
V.ok(proche(dist(O3, J) * ech3, 12.5) and egal_pt(J2, dt(J, O3)) and proche(dist(O3, J), r3), "a3 : OJ = 12,5 m (échelle 1 pour 5 m) ; J' = demi-tour de J")
V.saisies(q, sp.Rational(round(dist(J, J2) * ech3 * 100), 100))
V.ok([float(x_.replace(",", ".")) for x_ in q["refusees"]] == [12.5, 6.25, 50], "a3 : refusées 12,5 (OJ), 6,25, 50")
q = Q["a4"]
p4 = D["a4_corrige"]["points"]
d1, d2, G, G2, M, N, H = (p4[k_] for k_ in ("d1", "d2", "G", "G'", "M", "N", "H"))
V.ok(proche(cote(M, d1, d2), 0) and proche(cote(N, d1, d2), 0) and egal_pt(G2, refl(G, d1, d2)), "a4 : M et N sur (d) ; G' recalculé par la symétrie d'axe (d)")
juste4 = [egal_pt(milieu(G, G2), H) and perp(G, G2, d1, d2), perp(G, G2, d1, d2), cote(G, d1, d2) * cote(G2, d1, d2) > 0,
          proche(dist(M, G2), dist(M, G)) and proche(dist(N, G2), dist(N, G)), egal_pt(G2, milieu(M, N))]
V.cle(q, juste4)
q = Q["a5"]
p5 = D["a5_corrige"]["points"]
M5, O5 = p5["M"], p5["O"]
x_d5, y_h5 = FM.A5["x_d"], FM.A5["y_h"]
images5 = [(2 * x_d5 - M5[0], M5[1]), (M5[0], 2 * y_h5 - M5[1]), dt(M5, O5), refl(M5, (0, 0), (1, 1))]
V.ok(all(egal_pt(images5[i], p5[k_]) for i, k_ in enumerate(("M1", "M2", "M3", "M4"))) and O5 == (x_d5, y_h5) and O5[0] == O5[1],
     "a5 : M1 à M4 recalculés (axes (d), (h), demi-tour, diagonale) ; (d), (h) et (Δ) passent par O")


def vecteur(t_):
    dr = re.search(r"\$(\d+)\$ (?:carreaux )?à droite", t_)
    so = re.search(r"\$(\d+)\$ (?:carreaux )?sous", t_)
    return (int(dr.group(1)) if dr else 0, -int(so.group(1)) if so else 0)


vec5 = [vecteur(t_) for t_ in q["droite"]]
V.ok(vec5 == [(im[0] - M5[0], im[1] - M5[1]) for im in images5] and len(set(vec5)) == 4,
     f"a5 : chaque position annoncée est celle de l'image recalculée, et les quatre sont différentes {vec5}")
V.ok(["(d)" in q["gauche"][0], "(h)" in q["gauche"][1], "demi-tour" in q["gauche"][2], BS + "Delta" in q["gauche"][3]] == [True] * 4,
     "a5 : chaque ligne de gauche nomme sa transformation")

# ================================================================ quiz 2
V.titre("Quiz 2 : propriétés, axes et centres, comparaison")
q = Q["b1"]
pb1 = D["b1_corrige"]["points"]
V.ok(all(egal_pt(pb1[k_ + "'"], dt(pb1[k_], pb1["O"])) for k_ in "GHI") and proche(ang(pb1["G"], pb1["H"], pb1["I"]), 38),
     "b1 : G'H'I' = demi-tour de GHI ; angle GHI = 38° sur la figure")
a_im = ang(pb1["G'"], pb1["H'"], pb1["I'"])
V.cle(q, [proche(a_im, int(re.search(r"\d+", ch).group(0))) for ch in q["choix"]])
V.ok({int(re.search(r"\d+", ch).group(0)) for ch in q["choix"]} == {38, 180 - 38, 180 + 38, 2 * 38}, "b1 : leurres 142, 218 et 76")
q = Q["b2"]
pb2 = D["b2_corrige"]["points"]
los = [pb2[k_] for k_ in "KLMN"]
cotes = [dist(los[i], los[(i + 1) % 4]) for i in range(4)]
Ol = milieu(pb2["K"], pb2["M"])
pieces_l = [los]
V.ok(max(cotes) - min(cotes) < 1e-9 and egal_pt(Ol, milieu(pb2["L"], pb2["N"])) and not proche(dist(pb2["K"], pb2["M"]), dist(pb2["L"], pb2["N"])),
     "b2 : quatre côtés égaux, diagonales de même milieu, losange non carré")
ax_KM = image(pieces_l, lambda p: refl(p, pb2["K"], pb2["M"])) == motif(pieces_l)
ax_LN = image(pieces_l, lambda p: refl(p, pb2["L"], pb2["N"])) == motif(pieces_l)
ctr = image(pieces_l, lambda p: dt(p, Ol)) == motif(pieces_l)
m1, m2 = milieu(los[0], los[1]), milieu(los[2], los[3])
faux_axe = image(pieces_l, lambda p: refl(p, m1, m2)) == motif(pieces_l)
V.vf(q, ax_KM and ax_LN and ctr)
V.ok(not faux_axe, "b2 : la droite qui joint les milieux de deux côtés opposés n'est pas un axe (erreur fréquente)")
q = Q["b3"]
pb3 = D["b3_corrige"]["points"]
rect_im = [pb3[k_ + "'"] for k_ in "EFGH"]
V.ok(all(egal_pt(pb3[k_ + "'"], dt(pb3[k_], pb3["O"])) for k_ in "EFGH") and proche(dist(pb3["E"], pb3["F"]), 5.4)
     and proche(dist(pb3["F"], pb3["G"]), 2.6) and perp(pb3["E"], pb3["F"], pb3["F"], pb3["G"]), "b3 : rectangle 5,4 cm × 2,6 cm ; image recalculée")
per = sum(dist(rect_im[i], rect_im[(i + 1) % 4]) for i in range(4))
V.saisies(q, sp.Rational(round(per * 100), 100))
V.ok(sorted(float(x_.replace(",", ".")) for x_ in q["refusees"]) == sorted([round(5.4 * 2.6, 2), 5.4 + 2.6, 2 * per]), "b3 : refusées aire, demi-périmètre, double")
q = Q["b4"]
pb4 = D["b4_corrige"]["points"]
mil = [milieu(pb4[k_], pb4[k_ + "'"]) for k_ in "PQR"]
V.ok(egal_pt(mil[0], mil[1]) and egal_pt(mil[0], mil[2]) and egal_pt(mil[0], pb4["O"]) and sens(pb4["P"], pb4["Q"], pb4["R"]) * sens(pb4["P'"], pb4["Q'"], pb4["R'"]) > 0,
     "b4 : [PP'], [QQ'], [RR'] ont le même milieu, et P'Q'R' n'est pas retourné")
V.ok([e_.split(" ")[0] for e_ in q["etapes"]] == ["Relier", "Construire", "Constater", "Conclure"], "b4 : segments, milieux, constat, conclusion (ordre unique)")
q = Q["b5"]
B5 = FM.B5
Ob = B5["O"]
tout5 = [B5["rectangle"], B5["haut"], B5["bas"]]
sd = lambda p: (2 * B5["x_d"] - p[0], p[1])  # noqa: E731
sh = lambda p: (p[0], 2 * B5["y_h"] - p[1])  # noqa: E731
sO = lambda p: dt(p, Ob)  # noqa: E731
rect = [B5["rectangle"]]
sans_bas = [B5["rectangle"], B5["haut"]]
juste5 = [image(tout5, sO) == motif(tout5), image(tout5, sd) == motif(tout5), image(tout5, sh) == motif(tout5),
          image(rect, sd) == motif(rect) and image(rect, sh) == motif(rect), image(sans_bas, sO) == motif(sans_bas)]
V.cle(q, juste5)
axes5 = [a_ for a_ in range(0, 180) if image(tout5, lambda p, a_=a_: refl(p, Ob, (Ob[0] + math.cos(math.radians(a_)), Ob[1] + math.sin(math.radians(a_))))) == motif(tout5)]
V.ok(not axes5 and Ob == milieu(B5["rectangle"][0], B5["rectangle"][2]), "b5 : aucune droite par O (0° à 179°) n'est un axe du motif ; O centre du rectangle")

# ================================================================ épreuve
V.titre("Épreuve : le logo de Malik")
E_, F_, G_, O_ = X["E"], X["F"], X["G"], X["O"]
xd = X["x_d"]
T0 = [E_, F_, G_]
T1 = [X["E1"], X["F1"], X["G1"]]
T2 = [X["E2"], X["F2"], X["G2"]]
V.ok(dist(E_, F_) == 3 and dist(E_, G_) == 4 and dist(F_, G_) == 5 and perp(E_, F_, E_, G_) and O_[0] == xd,
     "logo : EF = 3, EG = 4, FG = 5 (carreaux de 1 cm), rectangle en E ; O sur (d)")
V.ok(all(egal_pt(T1[i], (2 * xd - T0[i][0], T0[i][1])) and egal_pt(T2[i], dt(T0[i], O_)) for i in range(3)),
     "E1F1G1 et E2F2G2 recalculés (symétrie d'axe (d), demi-tour de centre O)")
q = EQ["x1"]
GG1 = dist(G_, X["G1"])
V.cle(q, [proche(GG1, float(nombre(ch))) for ch in q["choix"]])
V.ok(xd - G_[0] == 5 and GG1 == 10, "x1 : G à 5 carreaux de (d) ; GG1 = 10")
q = EQ["x2"]
V.ok((O_[0] - E_[0], E_[1] - O_[1]) == (5, 2), "x2 : de E à O, 5 vers la droite et 2 vers le bas")
V.vf(q, (X["E2"][0] - E_[0], E_[1] - X["E2"][1]) == (10, 4))
q = EQ["x3"]
V.saisies(q, sp.Integer(round(G_[1] - X["G2"][1])))
V.ok(G_[1] - O_[1] == 6 and X["G2"][0] - G_[0] == 10, "x3 : G → O : 6 vers le bas (refusées 6 et 10 = moitié et horizontal)")
q = EQ["x4"]
A2_ = aire(*T2)
V.cle(q, [proche(A2_, float(nombre(ch))) for ch in q["choix"]])
V.ok(proche(A2_, aire(*T0)) and A2_ == 6, "x4 : aire de E2F2G2 = 6 cm² (coordonnées), égale à celle de EFG")
q = EQ["x5"]
per2 = sum(dist(T2[i], T2[(i + 1) % 3]) for i in range(3))
V.saisies(q, sp.Integer(round(per2)))
V.ok(per2 == 12, "x5 : périmètre 3 + 4 + 5 = 12 cm (coordonnées)")
q = EQ["x6"]
logo = [T0, T1, T2]
s_EG = lambda p: refl(p, E_, G_)  # noqa: E731
cands = [[dt(p, O_) for p in T1], [dt(p, O_) for p in T0], [dt(p, O_) for p in T2], [s_EG(p) for p in T0]]
juste6 = [piece(c_) not in motif(logo) and image(logo + [c_], lambda p: dt(p, O_)) == motif(logo + [c_]) for c_ in cands]
V.cle(q, juste6)
T3 = [X["E3"], X["F3"], X["G3"]]
V.ok(piece(cands[0]) == piece(T3) and image(logo, lambda p: dt(p, O_)) != motif(logo), "x6 : le logo à trois triangles n'a pas O pour centre ; le 4e est E3F3G3")
logo4 = logo + [T3]
V.ok(image(logo4, lambda p: (2 * xd - p[0], p[1])) == motif(logo4) and image(logo4, lambda p: (p[0], 2 * O_[1] - p[1])) == motif(logo4),
     "x6 : avec E3F3G3, le logo a aussi les axes (d) et (h)")
q = EQ["x7"]
mils = [milieu(T1[i], T2[i]) for i in range(3)]
demi = egal_pt(mils[0], mils[1]) and egal_pt(mils[0], mils[2])
V.vf(q, demi)
V.ok(egal_pt(mils[0], mils[2]) and not egal_pt(mils[0], mils[1]), "x7 : [E1E2] et [G1G2] ont le même milieu, pas [F1F2]")
V.ok(all(egal_pt(T2[i], (T1[i][0], 2 * O_[1] - T1[i][1])) for i in range(3)), "x7 : E2F2G2 = symétrique de E1F1G1 par rapport à (h) : y = 6")
q = EQ["x8"]
juste8 = [sens(*T1) * sens(*T0) < 0 and sens(*T2) * sens(*T0) > 0, paral(F_, G_, X["F1"], X["G1"]), paral(F_, G_, X["F2"], X["G2"]),
          True, False]
fixes_axe = [(xd, y_) for y_ in range(0, 13)]
V.ok(all(egal_pt((2 * xd - p[0], p[1]), p) for p in fixes_axe) and egal_pt(dt(O_, O_), O_) and not egal_pt(dt(E_, O_), E_),
     "x8 : tous les points de (d) sont fixes par la symétrie ; par le demi-tour, O est fixe et pas les autres")
V.cle(q, juste8)
V.ok(sens(*T0) > 0, "x8 : EFG se lit dans le sens inverse des aiguilles d'une montre")

# ================================================================ figures
V.titre("Figures")
ENONCES = {f"{k_}_enonce" for k_ in ("a1", "a2", "a3", "a4", "a5", "b1", "b2", "b3", "b4", "b5")}
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte"] + list(ENONCES)),
     f"{len(FIG)} figures : un corrigé par question, {len(ENONCES)} figures d'énoncé et le contexte")
V.ok({q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")} == ENONCES, "figures d'énoncé : a1 à a5 et b1 à b5")
verts_styles = re.compile(r"\\draw\[(image|imagev|constr|axev|pasv|matv|vect|arc)[,\]]")
V.ok(all("otGreen" not in FIG[k_] and not verts_styles.search(FIG[k_]) for k_ in ENONCES | {"x_contexte"}),
     "énoncés et contexte : aucun trait ni texte vert")
sans = lambda k_: re.sub(r"\(.*?\)|anchor=[\d.]+", "", FIG[k_])  # noqa: E731
V.ok("U'" not in FIG["a1_enonce"] and "E'" not in FIG["a2_enonce"] and "J'" not in FIG["a3_enonce"] and "25" not in sans("a3_enonce")
     and "M_" not in FIG["a5_enonce"] and FIG["b1_enonce"].count("38^") == 1 and "axe" not in FIG["b2_enonce"].replace("axe/", "")
     and "16" not in sans("b3_enonce") and "I = J" not in FIG["b4_enonce"] and "E_" not in FIG["x_contexte"],
     "les figures des énoncés et du contexte ne donnent pas la réponse")

V.fin()
