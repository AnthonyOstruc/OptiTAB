# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Parallélogrammes et aires » (5e, notion 276).

Les figures gardent les coordonnées réelles de leurs points (DONNEES, et X pour le cerf-volant de l'épreuve) :
côtés, angles, milieux des diagonales, parallélismes, perpendiculaires, hauteurs et aires sont recalculés ;
le trapèze du corrigé de a4 sert de contre-exemple. Aires de disques avec sympy (π exact), arrondis et
conversions. Dans les égalités des corrigés et des figures, les longueurs (deux points) sont remplacées par leurs
valeurs recalculées. Données absentes du cours, des exercices et de la fiche ; aucun objet nommé A à D dans une
question à boutons lettrés ; jamais « brevet » avant la 3e.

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
    try:
        return relation_(tex)
    except SyntaxError:
        return False


def relation_(tex):
    morceaux = re.split(r"(!=|<|>|=)", py(tex))
    v_ = [val(m_) for m_ in morceaux[0::2]]
    ops = morceaux[1::2]
    test = {"=": lambda u, w: u == w, "<": lambda u, w: u < w, ">": lambda u, w: u > w, "!=": lambda u, w: u != w}
    return all(test[o_](v_[i], v_[i + 1]) for i, o_ in enumerate(ops))


def dec(s_):
    return float(s_.replace(",", ".").replace(" ", ""))


# ================================================================ géométrie
def dist(p, q_):
    return math.hypot(q_[0] - p[0], q_[1] - p[1])


def ang(p, o, q_):
    a_ = math.degrees(math.atan2(p[1] - o[1], p[0] - o[0]) - math.atan2(q_[1] - o[1], q_[0] - o[0])) % 360
    return min(a_, 360 - a_)


def aire(*pts):
    return abs(sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1] for i in range(len(pts))) / 2)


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


def est_para(a_, b_, c_, d_):
    """ABCD (dans cet ordre) est un parallélogramme : diagonales de même milieu."""
    return egal_pt(milieu(a_, c_), milieu(b_, d_))


def net(v_):
    for nd in range(0, 4):
        if abs(v_ * 10 ** nd - round(v_ * 10 ** nd)) < 1e-6:
            return str(round(v_, nd)) if nd else str(round(v_))
    return "%.6f" % v_


def nom(tok):
    return tok.replace("_", "").replace("{", "").replace("}", "")


def remplace(m_, pts):
    """Longueurs (deux points) remplacées par leurs valeurs recalculées sur la figure."""
    def longueur(c_):
        a_, b_ = nom(c_.group(1)), nom(c_.group(2))
        if a_ in pts and b_ in pts:
            return net(dist(pts[a_], pts[b_]))
        return c_.group(0)
    return re.sub(r"(?<![\\A-Za-z{(\[])(%s)(%s)(?![A-Za-z_'{])" % (TOK, TOK), longueur, m_)


def chiffrees(texte, pts=None):
    for m_ in formules(texte):
        if pts:
            m_ = remplace(m_, pts)
        nu = re.sub(r"\\(d?frac|times|div|left|right|neq|circ)", "", m_)
        if re.search(r"(=|<|>|neq)", m_) and py(m_)[:1] not in ("=", "<", ">", "*", "/") and not re.search(r"[a-zA-Z]", nu):
            yield m_


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q_["explication"] for q_ in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q_["explication"]) and "\n2. **" in q_["explication"] and "\n3. **" in q_["explication"]
         for q_ in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure)" in q_["explication"] for q_ in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all("on obtient" in q_["explication"] for q_ in V.QUESTIONS), "chaque corrigé conclut par « on obtient »")
V.ok(all(q_.get("figure_corrige") in FIG for q_ in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
V.ok(all("::: resultat\nVraies : " in q_["explication"] for q_ in V.QUESTIONS if q_["type"] == "multi"),
     "questions à cocher : le résultat nomme les affirmations vraies par leur contenu (« Vraies : … »)")
rang_re = re.compile(r"(la|le) (1re|1er|2e|3e|4e|5e)( |,|\.)|choix [A-E]\b|(première|deuxième|seconde|troisième|"
                     r"quatrième|cinquième|dernière) (affirmation|proposition|réponse|égalité|écriture|ligne|"
                     r"expression|phrase|valeur|formule|calcul|situation|colonne|graphique|mesure|étape|information)", re.I)
V.ok(not [q_["id"] for q_ in V.QUESTIONS if rang_re.search(q_["explication"] + q_["enonce"] + " ".join(q_.get("choix", [])))],
     "aucun choix cité par son rang (les choix sont mélangés à l'affichage)")
V.ok(not [q_["id"] for q_ in V.QUESTIONS if re.search(r"(?<!d)\\frac", q_["explication"] + q_["enonce"])], "fractions en \\dfrac")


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
cours = (dossier / "cours_271.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_191.txt").read_text(encoding="utf-8")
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
    if re.fullmatch(r"[^\W\d_]+([ -][^\W\d_]+)?", d_):
        return re.search(r"\b%s\b" % re.escape(d_.lower()), texte.lower()) is not None
    dol = d_.startswith("$") and d_.endswith("$")
    # pas de chiffre juste avant : « 7,5 cm » n'est pas pris dans « 17,5 cm »
    return re.search(r"(?<![0-9{},])" + re.escape(nrm(d_, dol)), nrm(texte, dol)) is not None


DONNEES = ["Théo", "Nina", "Yanis", "Lou", "Inès", "plaque", "pizza", "vitrail", "cerf-volant", "galon", "baguette",
           "$7{,}5$ cm", "$4{,}2$ cm", "$11{,}4$ cm", "$3{,}8$ cm", "$8{,}5$ cm", "$6{,}4$ cm", "$3{,}6$ cm",
           "$96$ cm", "$52$ cm", "$32$ cm", "$72^\\circ$", "$64^\\circ$"]
absentes = [d for d in DONNEES if not dans(d, enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if dans(d, tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = ["Lucas", "Lina", "RSTU", "KLMN", "terrasse", "stade", "massif", "fontaine"]
V.ok(all(dans(d, tout) for d in deja), f"exemples et contextes des sources relevés {[d for d in deja if not dans(d, tout)]}")
V.ok(not [d for d in deja if dans(d, enonces)], f"aucun des {len(deja)} contextes des sources n'est repris (prénoms, RSTU, KLMN, terrasse…)")
deg_src = {int(m_) for m_ in re.findall(r"(\d+)\s*(?:\^\{?\\circ\}?|°)", tout)}
deg_q = {int(m_) for m_ in re.findall(r"(\d+)\s*\^\{?\\circ\}?", enonces)} - {45, 90, 180}
V.ok(deg_src and deg_q and not (deg_q & deg_src),
     f"les mesures d'angles des énoncés {sorted(deg_q)} ne sont pas prises dans celles des sources {sorted(deg_src)}")

# ================================================================ quiz 1
V.titre("Quiz 1 : propriétés et démonstration")
p1 = D["a1_corrige"]["points"]
J, K, L, M = (p1[k_] for k_ in "JKLM")
V.ok(est_para(J, K, L, M) and proche(dist(J, K), 7.5) and proche(dist(K, L), 4.2), "a1 : JKLM parallélogramme, JK = 7,5 cm, KL = 4,2 cm")
q = Q["a1"]
V.cle(q, [proche(dist(L, M), float(nombre(ch))) for ch in q["choix"]])
V.ok([float(nombre(ch)) for ch in q["choix"][1:]] == [4.2, 7.5 + 4.2, 7.5 - 4.2], "a1 : leurres = côté voisin, somme, différence")

p2 = D["a2_corrige"]["points"]
Qa, R2, S2, T2 = (p2[k_] for k_ in "QRST")
aQ, aR, aS, aT = ang(R2, Qa, T2), ang(S2, R2, Qa), ang(T2, S2, R2), ang(Qa, T2, S2)
V.ok(est_para(Qa, R2, S2, T2) and proche(aQ, 72) and proche(aS, 72) and proche(aR, 108) and proche(aT, 108),
     "a2 : QRST parallélogramme ; Q = S = 72°, R = T = 108° (coordonnées)")
V.vf(Q["a2"], proche(aR, 72))

p3 = D["a3_corrige"]["points"]
P3_, Q3, R3, S3, O3 = (p3[k_] for k_ in "PQRSO")
V.ok(est_para(P3_, Q3, R3, S3) and egal_pt(O3, milieu(P3_, R3)) and egal_pt(O3, milieu(Q3, S3)) and proche(dist(P3_, R3), 11.4)
     and proche(dist(O3, Q3), 3.8), "a3 : PQRS parallélogramme, PR = 11,4 cm, OQ = 3,8 cm, O milieu des deux diagonales")
q = Q["a3"]
V.saisies(q, sp.Rational(round(dist(Q3, S3) * 1000), 1000))
V.ok(sorted(dec(x_) for x_ in q["refusees"]) == sorted([3.8, 11.4 / 2, 11.4]), "a3 : refusées = moitié, moitié de PR, PR")

p4 = D["a4_corrige"]["points"]
g, h, i_, j = (p4[k_] for k_ in "ghij")
trap = paral(g, h, i_, j) and not paral(h, i_, j, g) and proche(dist(g, j), dist(h, i_)) and proche(dist(g, i_), dist(h, j))
V.ok(trap and not est_para(g, h, i_, j), "a4 : contre-exemple = trapèze (deux côtés opposés égaux, diagonales égales), pas un parallélogramme")
V.cle(Q["a4"], [True, not trap, True, True, not trap])

p5 = D["a5_corrige"]["points"]
T5, U5, V5, W5 = (p5[k_] for k_ in "TUVW")
per5 = sum(dist(a_, b_) for a_, b_ in ((T5, U5), (U5, V5), (V5, W5), (W5, T5)))
V.ok(est_para(T5, U5, V5, W5) and proche(ang(U5, T5, W5), 64) and proche(dist(T5, U5), 9) and proche(dist(U5, V5), 5),
     "a5 : TUVW parallélogramme, T = 64°, TU = 9 cm, UV = 5 cm")
calc5 = [ang(W5, V5, U5), ang(T5, W5, V5), dist(V5, W5), per5]
V.ok(all(proche(c_, float(nombre(d_))) for c_, d_ in zip(calc5, Q["a5"]["droite"])), f"a5 : V, W, VW et périmètre recalculés {[net(c_) for c_ in calc5]}")

# ================================================================ quiz 2
V.titre("Quiz 2 : constructions, figures particulières, aires")
pb1 = D["b1_corrige"]["points"]
p_, q1, r1, s1, h1 = (pb1[k_] for k_ in "pqrsh")
V.ok(est_para(p_, q1, r1, s1) and proche(dist(p_, q1), 8.5) and proche(dist(p_, s1), 5) and proche(dist(s1, h1), 4)
     and perp(s1, h1, p_, q1) and proche(h1[1], p_[1]), "b1 : base 8,5 cm, côté oblique 5 cm, hauteur 4 cm perpendiculaire à la base")
A_b1 = aire(p_, q1, r1, s1)
q = Q["b1"]
V.cle(q, [proche(A_b1, float(nombre(ch))) for ch in q["choix"]])
V.ok([float(nombre(ch)) for ch in q["choix"][1:]] == [8.5 * 5, A_b1 / 2, 2 * (8.5 + 5)], "b1 : leurres = côté × côté, moitié, périmètre")

pb2 = D["b2_corrige"]["points"]
L2, M2, N2, P2_, O2 = (pb2[k_] for k_ in "LMNPO")
cotes2 = [dist(a_, b_) for a_, b_ in ((L2, M2), (M2, N2), (N2, P2_), (P2_, L2))]
V.ok(est_para(L2, M2, N2, P2_) and perp(L2, N2, M2, P2_) and proche(dist(L2, N2), 6.4) and proche(dist(M2, P2_), 3.6)
     and max(cotes2) - min(cotes2) < 1e-9, "b2 : diagonales perpendiculaires de 6,4 cm et 3,6 cm ; quatre côtés égaux (losange)")
V.vf(Q["b2"], proche(dist(L2, N2), dist(M2, P2_)))

r3 = sp.Rational(D["b3_corrige"]["points"]["r"])
A_b3 = sp.pi * r3 ** 2
q = Q["b3"]
V.saisies(q, sp.Integer(round(float(A_b3))))
V.ok(r3 == 16 and sorted(int(x_) for x_ in q["refusees"]) == sorted([round(float(sp.pi * 32 ** 2)), round(float(2 * sp.pi * 16)), round(float(sp.pi * 16))]),
     "b3 : rayon 15 ; refusées = diamètre au carré, longueur du cercle, carré oublié")

pb4 = D["b4_corrige"]["points"]
E4, F4, G4, H4, O4 = (pb4[k_] for k_ in "EFGHO")
V.ok(est_para(E4, F4, G4, H4) and egal_pt(O4, milieu(E4, G4)) and egal_pt(O4, milieu(F4, H4)) and proche(dist(O4, H4), dist(O4, F4)),
     "b4 : H symétrique de F par rapport au milieu O de [EG] ; EFGH parallélogramme")
V.ok([e_.split(" ")[0] for e_ in Q["b4"]["etapes"]] == ["Tracer", "Placer", "Placer", "Tracer"] and "[EG]" in Q["b4"]["etapes"][0]
     and "milieu" in Q["b4"]["etapes"][1] and "OH = OF" in Q["b4"]["etapes"][2], "b4 : diagonale, milieu, report, côtés (ordre unique)")

B5 = D["b5_corrige"]
c5, rr5 = sp.Rational(B5["sq"][1][0]), sp.Rational(B5["r"])
A_car, A_demi = c5 ** 2, sp.pi * rr5 ** 2 / 2
tot5 = A_car + A_demi
juste5 = [A_car == 36, rr5 == 3, abs(float(A_demi) - 14.1) < 0.05, abs(float(tot5) - 64.3) < 0.05, abs(float(tot5) / 100 - 5.01) < 0.005]
V.cle(Q["b5"], juste5)
V.ok(abs(float(A_car + sp.pi * rr5 ** 2) - 64.3) < 0.05 and abs(float(tot5) / 10 - 5.01) < 0.005 and abs(float(tot5) - 50.1) < 0.05
     and c5 == 2 * rr5, "b5 : leurres = disque entier (64,3) et conversion par 10 (5,01) ; total ≈ 50,1 dm² ; diamètre = côté")

# ================================================================ épreuve
V.titre("Épreuve : le cerf-volant d'Inès")
P_, Q_, R_, S_, O_ = (X[k_] for k_ in "PQRSO")
cotes = [dist(a_, b_) for a_, b_ in ((P_, Q_), (Q_, R_), (R_, S_), (S_, P_))]
V.ok(proche(dist(P_, R_), 96) and proche(dist(Q_, S_), 40) and perp(P_, R_, Q_, S_) and egal_pt(O_, milieu(P_, R_))
     and egal_pt(O_, milieu(Q_, S_)) and all(proche(c_, 52) for c_ in cotes), "toile : PR = 96, QS = 40, perpendiculaires, même milieu O, côtés de 52 cm")
q = EQ["x1"]
V.cle(q, [proche(dist(O_, P_), float(nombre(ch))) for ch in q["choix"]])
V.vf(EQ["x2"], est_para(P_, Q_, R_, S_))
q = EQ["x3"]
dt = lambda p, o: (2 * o[0] - p[0], 2 * o[1] - p[1])  # noqa: E731
cands3 = [dt(Q_, O_), dt(P_, Q_), milieu(P_, R_), dt(R_, O_)]
V.cle(q, [egal_pt(c_, S_) for c_ in cands3])
V.ok(egal_pt(cands3[3], P_), "x3 : le symétrique de R par rapport à O est P (leurre)")
carre = proche(dist(P_, R_), dist(Q_, S_))
V.vf(EQ["x4"], perp(P_, R_, Q_, S_) and est_para(P_, Q_, R_, S_) and not carre)
A_toile = aire(P_, Q_, R_, S_)
q = EQ["x5"]
V.saisies(q, sp.Integer(round(A_toile)))
V.ok(proche(A_toile, 2 * 96 * 20 / 2) and proche(A_toile, 1920) and sorted(int(x_) for x_ in q["refusees"]) == sorted([96 * 40, 960, 52 * 52]),
     "x5 : aire = 2 × 96 × 20 ÷ 2 = 1 920 cm² ; refusées = 96 × 40, un triangle, côté × côté")
q = EQ["x6"]
V.cle(q, [proche(A_toile / 10000, float(nombre(ch))) for ch in q["choix"]])
q = EQ["x7"]
reste = sp.Integer(1920) - sp.pi * sp.Rational(X["r"]) ** 2
V.saisies(q, sp.Rational(round(float(reste) * 10), 10))
ref7 = sorted(dec(x_) for x_ in q["refusees"])
V.ok(ref7 == sorted([round(float(1920 - sp.pi * 144), 1), round(float(1920 - 12 * sp.pi), 1), round(float(36 * sp.pi), 1)]),
     "x7 : refusées = diamètre au lieu du rayon, longueur du cercle retirée, aire du disque seule")
dmin = min(abs((b_[0] - a_[0]) * (O_[1] - a_[1]) - (b_[1] - a_[1]) * (O_[0] - a_[0])) / dist(a_, b_)
           for a_, b_ in ((P_, Q_), (Q_, R_), (R_, S_), (S_, P_)))
V.ok(dmin > X["r"], f"x7 : le disque de rayon 6 cm tient dans la toile (distance de O aux côtés : {dmin:.2f} cm)")
q = EQ["x8"]
juste8 = [proche(96 * 40, A_toile), proche(sum(cotes), 208), proche(dist(P_, R_) + dist(Q_, S_), 136),
          float(sp.pi * 36) > A_toile / 2, abs(float(2 * sp.pi * 6) - 37.7) < 0.05]
V.cle(q, juste8)

# ================================================================ égalités des corrigés et des figures
V.titre("Égalités des corrigés et des figures")
PLAN = {k_: X[k_] for k_ in "PQRSO"}


def points_de(qid):
    return PLAN if qid.startswith("x") else D[f"{qid}_corrige"].get("points", {})


fausses, nb_ = [], 0
for q_ in V.QUESTIONS:
    textes = [q_["explication"]] + q_.get("etapes", [])
    if q_["type"] == "multi":
        textes += [q_["choix"][i] for i in q_["bonnes"]]
    elif q_["type"] == "qcm":
        textes.append(q_["choix"][q_["bonne"]])
    for m_ in chiffrees(" ".join(textes), points_de(q_["id"])):
        nb_ += 1
        if not relation(m_):
            fausses.append((q_["id"], m_))
V.ok(not fausses and nb_ >= 20, f"les {nb_} égalités des corrigés sont justes (longueurs recalculées) {fausses}")
fausses_f, nf = [], 0
for n_, tex in FIG.items():
    pts = PLAN if n_.startswith("x") else D[n_].get("points")
    for m_ in chiffrees(tex, pts):
        nf += 1
        if not relation(m_):
            fausses_f.append((n_, m_))
V.ok(not fausses_f and nf >= 8, f"les {nf} égalités des figures sont justes {fausses_f}")
approx = {"b3": (float(sp.pi * 256), "804{,}25"), "x7": (float(sp.pi * 36), "113{,}1"), "b5": (float(sp.pi * 9 / 2), "14{,}1")}
V.ok(all(abs(v_ - float(t_.replace("{,}", "."))) < 0.06 and t_ in (Q.get(k_) or EQ.get(k_))["explication"] for k_, (v_, t_) in approx.items()),
     "valeurs approchées des disques (804,25 ; 113,1 ; 14,1) recalculées avec π")

# ================================================================ figures
V.titre("Figures")
ENONCES = {f"{k_}_enonce" for k_ in ("a1", "a2", "a3", "a4", "a5", "b1", "b2", "b3", "b4", "b5")}
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte"] + list(ENONCES)),
     f"{len(FIG)} figures : un corrigé par question, {len(ENONCES)} figures d'énoncé et le contexte")
V.ok({q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")} == ENONCES, "figures d'énoncé : a1 à a5 et b1 à b5")
verts_styles = re.compile(r"\\draw\[(rep|repTir|hautV|constr|compas)[,\]]")
V.ok(all("otGreen" not in FIG[k_] and not verts_styles.search(FIG[k_]) for k_ in ENONCES | {"x_contexte"}),
     "énoncés et contexte : aucun trait ni texte vert")
V.ok(FIG["a1_enonce"].count("7,5") == 1 and "108" not in FIG["a2_enonce"] and "7{,}6" not in FIG["a3_enonce"]
     and "116" not in FIG["a5_enonce"] and "28" not in FIG["a5_enonce"] and "34" not in FIG["b1_enonce"]
     and "losange" not in FIG["b2_enonce"] and "804" not in FIG["b3_enonce"] and "16 cm" not in FIG["b3_enonce"]
     and "{$H$}" not in FIG["b4_enonce"] and "14{,}1" not in FIG["b5_enonce"] and "48" not in FIG["x_contexte"]
     and "920" not in FIG["x_contexte"], "les figures des énoncés et du contexte ne donnent pas la réponse")

V.fin()
