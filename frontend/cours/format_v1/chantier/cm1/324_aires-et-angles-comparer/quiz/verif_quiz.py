# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Aires et angles : comparer » (CM1, notion 324).

Aire conservée par le découpage, rangées recomptées, aires recalculées et appariement unique, périmètres et aires
recalculés, carreaux de la flaque recomptés d'après le dessin, sommets et côtés relus, angles mesurés dans les figures,
angles droits du pentagone recalculés, données absentes des sources.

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
BS = chr(92)


def norm(s_):
    s_ = s_.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace(BS + "tfrac", BS + "frac").replace("$", "").replace("’", "'")
    for p_ in (BS + ",", BS + ";", BS + " ", BS + "displaystyle", BS + "left", BS + "right"):
        s_ = s_.replace(p_, "")
    return re.sub(r"\s+", "", s_)


def textes(code):
    return [s_.replace("\\strut ", "") for s_ in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


def valeur(s_):
    r"""Expression LaTeX simple (décimaux à virgule, \frac{a}{b}, +, -, \times, \div, parenthèses) en fraction exacte."""
    e_ = norm(s_).replace(BS + "times", "*").replace(BS + "div", "/").replace(BS + "cdot", "*")
    e_ = re.sub(BS + BS + r"frac\{([^{}]+)\}\{([^{}]+)\}", r"(Fr(\1)/Fr(\2))", e_)
    e_ = re.sub(r"(\d+)\{,\}(\d+)", r"Fr('\1.\2')", e_)
    e_ = re.sub(r"(?<![\w'.])(\d+)(?![\w'.])", r"Fr(\1)", e_)
    return eval(e_, {"Fr": Fr})


def appariements(applicable):
    m = len(applicable)
    return sum(all(applicable[i][p[i]] for i in range(m)) for p in itertools.permutations(range(m)))


def colle(t_):
    r"""Grands nombres recollés : « 24\,306\,081 » -> « 24306081 » (pour relever les nombres entiers)."""
    return re.sub(r"(?<=\d)\\,(?=\d{3})", "", t_)


NUM = r"(?<![\d{},])\d+(?:\{,\}\d+)?(?![\d{])"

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
V.ok(not [q_["id"] for q_ in V.QUESTIONS for e_ in q_.get("etapes", []) if not (e_.endswith(".$") or re.fullmatch(r"\$[^$]+\$", e_)
                                                                                         or (e_.endswith(".") and not e_.endswith("$.")))],
     "étapes d'ordre : phrases terminées par un point, dans la formule si elle finit la phrase (jamais de point seul en début de ligne)")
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
QZ = V.QUIZ["quiz"]
V.ok(len(QZ) == 2 and QZ[0]["parties"] + QZ[1]["parties"] == PP and QZ[0]["parties"] and QZ[1]["parties"]
     and not any(bl.get("exercice") for bl in QZ), f"2 quiz de cours ({len(QZ[0]['parties'])} + {len(QZ[1]['parties'])} parties, "
                                                     "dans l'ordre du cours), sans épreuve de synthèse (CM2 → CE1)")
V.ok(all(4 <= bl["duree"] <= 8 for bl in QZ), "durées : 4 à 8 min par quiz")
for bl in QZ:
    types = [q_["type"] for q_ in bl["questions"]]
    V.ok(len(types) == 5 and types.count("vf") >= 1 and len(set(types)) >= 4, f"« {bl['titre']} » : 5 questions de 4 types au moins, dont un vrai-faux")
    niv = [q_["niveau"][0] for q_ in bl["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {bl['titre']} » : Découverte → Entraînement → Approfondissement")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
vfs = [q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf"]
V.ok(vfs.count(True) >= 2 and vfs.count(False) >= 2, f"vrai-faux : {vfs.count(True)} vrais et {vfs.count(False)} faux (2 et 2 au moins)")
tout_quiz = " ".join(str(v_) for q_ in V.QUESTIONS for v_ in q_.values()) + " ".join(bl["titre"] + bl["intro"] for bl in QZ)
V.ok("brevet" not in tout_quiz.lower(), "jamais « brevet » avant la 3e")
enonces = " ".join(q_["enonce"] + " " + " ".join(q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", []) + q_.get("etapes", []))
                   for q_ in V.QUESTIONS)


def controle_donnees(donnees, deja, libelle):
    absentes = [d for d in donnees if norm(d) not in norm(enonces)]
    V.ok(not absentes, f"les {len(donnees)} données contrôlées figurent bien dans les énoncés {absentes}")
    reprises = [d for d in donnees if norm(d) in norm(tout)]
    V.ok(not reprises, f"aucune des {len(donnees)} données des énoncés n'est reprise des sources {reprises}")
    manq = [d for d in deja if norm(d) not in norm(tout)]
    V.ok(not manq and not [d for d in deja if norm(d) in norm(enonces)],
         f"exemples relevés dans les sources ({libelle}) : aucun n'est repris {manq}")


def controle_nombres(inherents=(), libelle=""):
    """Les entiers des énoncés au-delà de 45 (grands nombres recollés) sont absents du cours, des exercices et de la fiche."""
    src = set(re.findall(NUM, colle(tout)))
    nq = {n_ for n_ in set(re.findall(NUM, colle(enonces))) if "{" not in n_ and int(n_) > 45}
    inh = {n_ for n_ in nq if re.fullmatch(r"[1-9]0*", n_)} | set(inherents)
    pris = sorted(nq - inh & src, key=int)
    V.ok(not pris, f"les {len(nq)} entiers au-delà de 45 des énoncés sont absents des sources {pris}"
                   + (f" ({libelle})" if libelle else " (nombres ronds à un seul chiffre non nul admis)"))


def fin_figures():
    V.titre("Figures")
    larg = [nom for nom, code in FIG.items() for s_ in textes(code) if "\\lt" in s_ or "\\gt" in s_]
    V.ok(not larg, f"aucune commande \\lt ou \\gt dans les figures {larg}")
    attendues = sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + [q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")])
    V.ok(sorted(FIG) == attendues, f"{len(FIG)} figures : un corrigé par question (+ figures d'énoncé)")
    ENONCES = [n_ for n_ in FIG if n_.endswith("_enonce")]
    V.ok(all("otGreen" not in FIG[n_] and "otOrange" not in FIG[n_] for n_ in ENONCES),
         f"les {len(ENONCES)} figures d'énoncé sont sans vert ni orange (aucun élément de réponse)")
    V.ok(all("otGreen" in FIG[n_] for n_ in FIG if n_.endswith("_corrige")), "chaque corrigé est complété en vert foncé")


# ================================================================ outils de calcul des vérifications (école)
FM = V.FIGM
REL = r"(=|<|>|\\neq)"


def val(e_):
    return valeur("$" + re.sub(r"\\ \\text\{[^{}]*\}", "", e_).rstrip(". ") + "$")


def relation(e_):
    """Chaîne d'égalités ou d'inégalités d'une formule : True / False, ou None si la formule n'est pas un calcul."""
    if "ldots" in e_ or "?" in e_:
        return None
    morceaux = re.split(REL, e_.rstrip(". "))
    if len(morceaux) < 3:
        return None
    try:
        vs = [val(m_) for m_ in morceaux[0::2]]
    except Exception:
        return None
    test = {"=": lambda a, b: a == b, "<": lambda a, b: a < b, ">": lambda a, b: a > b, BS + "neq": lambda a, b: a != b}
    return all(test[o_](a, b) for o_, a, b in zip(morceaux[1::2], vs, vs[1:]))


def formules(t_):
    return re.findall(r"\$([^$]+)\$", t_)


def guillemets(t_):
    return re.findall(r"« ([^»]+) »", t_)


def entier(t_):
    r"""« $58\,213\,964$ » ou « 58 213 » -> 58213964."""
    return int(re.sub(r"[^\d]", "", norm(t_)))


def nombres(t_):
    """Entiers d'un texte, grands nombres recollés, dans l'ordre."""
    return [int(n_) for n_ in re.findall(r"(?<![\d{},])\d+(?![\d{])", colle(t_))]


def diviseurs(n_):
    return [d_ for d_ in range(1, n_ + 1) if n_ % d_ == 0]


def scan_relations(minimum=20):
    """Chaque égalité ou inégalité des corrigés (hors erreur fréquente), des étapes et des schémas est recalculée."""
    V.titre("Égalités et inégalités écrites")
    fausses, n_rel = [], 0
    affirmations = {c_.strip("$") for q_ in V.QUESTIONS if q_["type"] == "multi" for c_ in q_["choix"]}
    for q_ in V.QUESTIONS:
        for e_ in formules(q_["explication"].split("::: attention")[0]) + [f_ for s_ in q_.get("etapes", []) for f_ in formules(s_)]:
            r_ = relation(e_)
            if r_ is not None:
                n_rel += 1
                if not r_:
                    fausses.append((q_["id"], e_))
    for nom_, code_ in FIG.items():
        for t_ in textes(code_):
            for e_ in formules(t_):
                r_ = None if e_ in affirmations else relation(e_)
                if r_ is not None:
                    n_rel += 1
                    if not r_:
                        fausses.append((nom_, e_))
    V.ok(not fausses and n_rel >= minimum, f"les {n_rel} égalités et inégalités des corrigés et des schémas sont justes {fausses}")


def interdits_enonces(interdits):
    """Aucun résultat demandé écrit dans les figures d'énoncé (nombres comparés en entier, mots en sous-chaîne)."""
    def present(code, i_):
        tx = " ".join(textes(code))
        if re.fullmatch(r"\d+", i_):
            return int(i_) in nombres(tx)
        return i_ in tx
    trouves = [(n_, i_) for n_, l_ in interdits.items() for i_ in l_ if present(FIG[n_], i_)]
    V.ok(not trouves and sorted(interdits) == sorted(n_ for n_ in FIG if n_.endswith("_enonce")),
         f"énoncés : aucun résultat demandé écrit dans les schémas {sorted(set(trouves))}")
# ---------------------------------------------------------------- outils propres au quiz 324
scan_relations(24)
TB = FM.TABLEAUX
GE = FM.GEO
AN = FM.ANG


def aire_poly(pts):
    """Aire d'un polygone (formule des lacets), en carreaux."""
    n_ = len(pts)
    return abs(sum(Fr(pts[i][0]) * pts[(i + 1) % n_][1] - Fr(pts[(i + 1) % n_][0]) * pts[i][1] for i in range(n_))) / 2


def angles_poly(pts):
    """Angles intérieurs (degrés) d'un polygone convexe donné dans le sens direct."""
    n_ = len(pts)
    out = []
    for i in range(n_):
        a, b, c = pts[i - 1], pts[i], pts[(i + 1) % n_]
        u, v = (a[0] - b[0], a[1] - b[1]), (c[0] - b[0], c[1] - b[1])
        out.append(math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / math.hypot(*u) / math.hypot(*v))))
    return out


def surface(t_):
    """« $7$ carreaux et $2$ demi-carreaux » -> 8 ; « $10$ demi-carreaux » -> 5."""
    m_ = re.fullmatch(r"(?:\$(\d+)\$ carreaux et )?\$(\d+)\$ demi-carreaux?", t_)
    return Fr(int(m_.group(1) or 0)) + Fr(int(m_.group(2)), 2)


# ================================================================ quiz 1
V.titre("Quiz 1 : des aires")
q = Q["w1"]
Q1 = FM.QUAD["w1_corrige"]
avant, apres = aire_poly(Q1["avant"]), aire_poly(Q1["apres"])
V.cle(q, [avant == apres, apres > avant, apres < avant, False])
reste = [(2, 1), (5, 1), (6, 3), (2, 3)]
V.ok(Q1["tri2"] == [(x_ + Q1["depl"][0], y_ + Q1["depl"][1]) for x_, y_ in Q1["tri"]]
     and aire_poly(reste) + aire_poly(Q1["tri"]) == avant and aire_poly(reste) + aire_poly(Q1["tri2"]) == apres == 8,
     f"w1 : figure grise {avant} carreaux = reste {aire_poly(reste)} + triangle {aire_poly(Q1['tri'])} ; rectangle {apres} carreaux (triangle seulement déplacé)")
V.ok(Q1["apres"] == [(2, 1), (6, 1), (6, 3), (2, 3)] and FM.W1_AVANT == Q1["avant"],
     "w1 : le rectangle obtenu a 2 rangées de 4 carreaux (4 + 4 = 8) ; même figure grise dans l'énoncé")

q = Q["w2"]
r2, c2, u2, a2 = [val(f_) for f_ in formules(q["enonce"])]
G2 = FM.GRILLES["w2_corrige"][0]
V.vf(q, r2 * c2 * u2 * u2 == a2)
V.ok((G2[0], G2[1]) == (c2, r2) and len(G2[2]) == r2 * c2 == 24, f"w2 : quadrillage du corrigé : {G2[1]} rangées de {G2[0]} carreaux, {len(G2[2])} carreaux grisés")

q = Q["w3"]
gv = [surface(g_) for g_ in q["gauche"]]
dv = [val(formules(d_)[0]) for d_ in q["droite"]]
app = [[g_ == d_ for d_ in dv] for g_ in gv]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and all(d_.endswith(" cm²") for d_ in q["droite"]),
     f"w3 : aires recalculées {[str(g_) for g_ in gv]} cm², appariement unique")
V.ok([Fr(int(val(formules(l_[0])[0]))) + Fr(int(val(formules(l_[1])[0])), 2) for l_ in TB["w3_corrige"][1:]] == gv
     and [val(formules(l_[2])[0].split(" = ")[-1]) for l_ in TB["w3_corrige"][1:]] == gv
     and TB["w3_corrige"][0][2] == "aire en cm²", "w3 : tableau du corrigé : surfaces, calculs et aires de l'énoncé")

q = Q["w4"]
n4 = [int(val(f_)) for f_ in formules(q["enonce"])]
R4 = [(n4[1], n4[2]), (n4[3], n4[4])]
per = [2 * (L_ + l_) for L_, l_ in R4]
air = [L_ * l_ for L_, l_ in R4]
V.vf(q, air[0] == air[1])
V.ok(per[0] == per[1] == 14 and air == [10, 12] and FM.RECTS["w4_corrige"] == R4,
     f"w4 : périmètres {per} égaux, aires {air} différentes ; rectangles du corrigé {FM.RECTS['w4_corrige']}")

q = Q["w5"]
F5 = FM.FLAQUES["w5_corrige"]
fl = F5["flaque"]
ell = lambda x_, y_: ((x_ - fl["cx"]) / fl["a"]) ** 2 + ((y_ - fl["cy"]) / fl["b"]) ** 2
cases = [(c_, l_) for c_ in range(fl["nc"]) for l_ in range(fl["nl"])]
din = [k_ for k_ in cases if all(ell(k_[0] + i_, k_[1] + j_) < 1 for i_ in (0, 1) for j_ in (0, 1))]
dto = [k_ for k_ in cases if ell(min(max(fl["cx"], k_[0]), k_[0] + 1), min(max(fl["cy"], k_[1]), k_[1] + 1)) < 1]
n5 = [int(val(f_)) for f_ in formules(q["enonce"])]
V.ok(n5[1:] == [len(din), len(dto)] == [8, 26] and F5["dedans"] == din and F5["touches"] == dto and set(din) <= set(dto),
     f"w5 : carreaux recomptés d'après l'ellipse dessinée : {len(din)} entièrement dedans, {len(dto)} touchés (énoncé {n5[1:]})")
fn = lambda x_, y_: math.hypot((x_ - fl["cx"]) / fl["a"], (y_ - fl["cy"]) / fl["b"])
marge = min(min(abs(max(fn(x_, y_) for x_ in (c_, c_ + 1) for y_ in (l_, l_ + 1)) - 1),
                abs(fn(min(max(fl["cx"], c_), c_ + 1), min(max(fl["cy"], l_), l_ + 1)) - 1))
            for c_ in range(fl["nc"]) for l_ in range(fl["nl"]))
V.ok(marge > .1 and fl["a"] < min(fl["cx"], fl["nc"] - fl["cx"]) and fl["b"] < min(fl["cy"], fl["nl"] - fl["cy"]),
     f"w5 : aucun carreau douteux (écart au bord {marge:.2f} > 0,1 en distance relative) ; la flaque tient dans le quadrillage")
mi, ma = len(din), len(dto)
c5 = [[int(val(f_)) for f_ in formules(c_)] for c_ in q["choix"]]
V.cle(q, [c5[0] == [mi], False, False, c5[3] == [ma], c5[4] == [mi, ma]])
V.ok(c5 == [[mi], [mi], [ma], [ma], [mi, ma]] and "exactement" in q["choix"][1] and "dépasse" in q["choix"][2],
     "w5 : aire au moins 8, au plus 26 ; « exactement 8 » et « dépasse 26 » sont faux")

# ================================================================ quiz 2
V.titre("Quiz 2 : des angles")
q = Q["x1"]
nm1 = re.search(r"widehat\{(\w+)\}", q["enonce"]).group(1)
A1 = AN["x1_enonce"]
o1, p1, q1, v1 = GE["x1_enonce"]["angles"][0]
V.vf(q, len(nm1) == 3 and nm1[1] == A1["sommet"] and {nm1[0], nm1[2]} == set(A1["points"]) - {A1["sommet"]})
V.ok(o1 == A1["points"]["H"] and {p1, q1} == {A1["points"]["K"], A1["points"]["G"]} and AN["x1_corrige"] == A1,
     f"x1 : angle marqué de sommet H ({v1}°), côtés par K et G ; même figure au corrigé")

q = Q["x2"]
A2 = AN["x2_enonce"]
o2, p2, q2, v2 = GE["x2_enonce"]["angles"][0]
V.cle(q, [v2 > 90, v2 < 90, v2 == 90, False])
J2, E1, E2 = AN["x2_corrige"]["equerre"]
V.ok(v2 == A2["mesure"] == 118 and FM.direc(J2, E1) == FM.direc(o2, p2) and abs(FM.direc(J2, E2) - FM.direc(J2, E1) - 90) < 1e-9
     and FM.direc(o2, q2) - FM.direc(J2, E1) > 90 + 15,
     "x2 : équerre du corrigé : coin sur J, un bord sur le côté horizontal ; l'autre côté (118°) sort du coin")

q = Q["x3"]
A3 = AN["x3_enonce"]
rang = sorted(A3, key=lambda n_: A3[n_][3])
V.ok(q["etapes"] == [r"$\widehat{%s}$" % n_ for n_ in rang] and len(set(A3[n_][3] for n_ in A3)) == 4,
     f"x3 : ouvertures mesurées {[(n_, A3[n_][3]) for n_ in rang]} : ordre unique")
ec = [A3[b_][3] - A3[a_][3] for a_, b_ in zip(rang, rang[1:])]
V.ok(min(ec) >= 20 and max(A3, key=lambda n_: A3[n_][4]) == rang[0] and min(A3, key=lambda n_: A3[n_][4]) == rang[-1],
     f"x3 : écarts {ec} (au moins 20°) ; piège : le moins ouvert a les plus longs côtés, le plus ouvert les plus courts")
nat = lambda v_: "aigu" if v_ < 90 else ("droit" if v_ == 90 else "obtus")
V.ok(all(FM.NATURE[n_][0] == nat(A3[n_][3]) for n_ in A3) and AN["x3_corrige"] == A3
     and sorted(v_[3] for v_ in GE["x3_enonce"]["angles"]) == sorted(A3[n_][3] for n_ in A3),
     "x3 : natures écrites au corrigé (aigu, droit, obtus) d'après les mesures ; mêmes angles à l'énoncé et au corrigé")

q = Q["x4"]
nm4 = re.search(r"widehat\{(\w+)\}", q["enonce"]).group(1)
dit = set(re.findall(r"\[\w\w\)", q["enonce"]))
vrais = {"[%s%s)" % (nm4[1], nm4[0]), "[%s%s)" % (nm4[1], nm4[2])}
V.vf(q, dit == vrais)
V.ok(AN["x4_corrige"]["sommet"] == nm4[1] and GE["x4_corrige"]["angles"][0][0] == AN["x4_corrige"]["points"]["P"]
     and vrais == {"[PV)", "[PQ)"} and all(v_ in q["explication"] for v_ in vrais),
     f"x4 : sommet {nm4[1]} ; vrais côtés {sorted(vrais)} ; énoncé {sorted(dit)}")

q = Q["x5"]
P5 = FM.PENTAS["x5_enonce"]
an5 = angles_poly(P5)
droits = [i_ for i_, a_ in enumerate(an5) if abs(a_ - 90) < 1e-9]
V.saisies(q, sp.Integer(len(droits)))
V.ok(min(abs(a_ - 90) for a_ in an5 if abs(a_ - 90) > 1e-9) >= 30 and abs(sum(an5) - 540) < 1e-6 and max(an5) < 180,
     f"x5 : angles du pentagone {[round(a_) for a_ in an5]} (convexe, somme 540°) ; les autres sont loin de 90°")
axes = [i_ for i_ in droits if P5[i_ - 1][0] == P5[i_][0] or P5[i_ - 1][1] == P5[i_][1]]
V.ok([int(r_) for r_ in q["refusees"]] == [len(axes), len(P5), 4] and len(GE["x5_corrige"]["droits"]) == len(droits) == 3
     and FM.PENTAS["x5_corrige"] == P5,
     "x5 : 3 angles droits codés au corrigé ; refusées = droits « bien posés » seulement (2), tous les angles (5), comme un rectangle (4)")

interdits_enonces({"w1_enonce": ["8"], "w5_enonce": ["8", "26"], "x1_enonce": ["KHG", "GHK"], "x2_enonce": ["obtus", "aigu", "droit"],
                   "x3_enonce": ["aigu", "droit", "obtus"], "x5_enonce": ["3", "droit"]})

# ================================================================ données
V.titre("Données")
DON = [r"flaque", r"$24$ cm²", r"$6{,}5$ cm²", r"$\widehat{KHG}$", r"$\widehat{J}$", r"$\widehat{VPQ}$", r"$\widehat{f}$",
       r"pentagone", r"$3$ carreaux et $8$ demi-carreaux", r"$4$ carreaux sur $3$"]
DEJA = [r"\widehat{DEF}", r"\widehat{ABC}", r"\widehat{MON}", r"\widehat{x}", r"\widehat{w}", r"7{,}5", r"4{,}5", r"13\times2",
        r"4+4+4"]
controle_donnees(DON, DEJA, "DEF, ABC, MON, x, w, 7,5, 4,5, 13 × 2, 4 + 4 + 4")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
