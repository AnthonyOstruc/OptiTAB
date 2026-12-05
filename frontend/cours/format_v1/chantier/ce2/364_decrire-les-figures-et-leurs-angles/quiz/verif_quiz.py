# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Décrire les figures et leurs angles » (CE2, notion 364).

Géométrie recalculée par les coordonnées : côtés, ouvertures, codes exacts, nature des figures, diagonales, disques tangents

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
# ---------------------------------------------------------------- géométrie recalculée par les coordonnées
scan_relations(5)
GE = FM.GEO
FO = FM.FORMES


def ouv(o, p, q):
    """Ouverture (degrés) de l'angle de sommet o, entre [op) et [oq)."""
    a = math.degrees(math.atan2(q[1] - o[1], q[0] - o[0]) - math.atan2(p[1] - o[1], p[0] - o[0])) % 360
    return min(a, 360 - a)


def egal(a, b, eps=1e-6):
    return abs(a - b) < eps


def d_(p, q):
    return math.hypot(q[0] - p[0], q[1] - p[1])


def angles_poly(P):
    n = len(P)
    return [ouv(P[i], P[i - 1], P[(i + 1) % n]) for i in range(n)]


def cotes(P):
    return [d_(P[i], P[(i + 1) % len(P)]) for i in range(len(P))]


def croisent(a, b, c, d):
    def o(p, q, r):
        return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    return o(a, b, c) * o(a, b, d) < 0 and o(c, d, a) * o(c, d, b) < 0


def simple(P):
    n = len(P)
    return not any(croisent(P[i], P[(i + 1) % n], P[j], P[(j + 1) % n]) for i in range(n) for j in range(i + 2, n) if (j + 1) % n != i)


def nature(P):
    """Familles (définitions du cours, inclusives) : carré, rectangle, losange, triangle rectangle."""
    A, C = angles_poly(P), cotes(P)
    if len(P) == 3:
        return {"un triangle rectangle"} if any(egal(a_, 90) for a_ in A) else set()
    f = set()
    if all(egal(a_, 90) for a_ in A):
        f.add("un rectangle")
    if all(egal(c_, C[0]) for c_ in C):
        f.add("un losange")
    if {"un rectangle", "un losange"} <= f:
        f.add("un carré")
    return f


V.ok(all(egal(ouv(b_, a_, c_), 90) for g_ in GE.values() for a_, b_, c_ in g_["droits"]), "chaque petit carré code un angle vraiment droit (recalculé)")


def groupes_ticks(nom_, g_):
    """Codes de longueur regroupés par figure (la figure s3 en contient quatre)."""
    if nom_.startswith("s3_"):
        return [[t_ for t_ in g_["ticks"] if t_[0] in FO[nom_][l_] and t_[1] in FO[nom_][l_]] for l_ in "KLMN"]
    return [g_["ticks"]]


V.ok(all(len({round(d_(p_, q_), 6) for p_, q_, n_ in grp if n_ == k_}) <= 1 for n_g, g_ in GE.items() for grp in groupes_ticks(n_g, g_) for k_ in (1, 2))
     and sum(len(grp) for grp in groupes_ticks("s3_enonce", GE["s3_enonce"])) == len(GE["s3_enonce"]["ticks"]),
     "dans chaque figure, les côtés marqués du même code ont vraiment la même longueur")

# ================================================================ quiz 1
V.titre("Quiz 1 : polygones, angles et quadrilatères")
q = Q["s1"]
P1 = FO["s1_enonce"]["sommets"]
NOMS = {3: "Un triangle", 4: "Un quadrilatère", 5: "Un pentagone", 6: "Un hexagone", 8: "Un octogone"}
V.cle(q, [c_ == NOMS[len(P1)] for c_ in q["choix"]])
A1 = angles_poly(P1)
V.ok(simple(P1) and FO["s1_corrige"]["sommets"] == P1 and len([t_ for t_ in textes(FIG["s1_corrige"]) if re.fullmatch(r"\$\d\$", t_)]) == len(P1)
     and sum(egal(a_, 90) for a_ in A1) == 6, f"s1 : contour fermé de {len(P1)} côtés sans croisement (L tourné) ; côtés numérotés sur le corrigé")

q = Q["s2"]
oK = ouv(*FO["s2_enonce"]["K"])
oL = ouv(*FO["s2_enonce"]["L"])
lK = d_(FO["s2_enonce"]["K"][0], FO["s2_enonce"]["K"][1])
lL = d_(FO["s2_enonce"]["L"][0], FO["s2_enonce"]["L"][1])
V.vf(q, oK > oL)
cK, cL = FO["s2_corrige"]["K"], FO["s2_corrige"]["L"]
V.ok(lK > 1.8 * lL and egal(ouv(*cK), oK) and egal(ouv(*cL), oL) and cK[0] == cL[0] and egal(math.atan2(cK[1][1], cK[1][0]), math.atan2(cL[1][1], cL[1][0])),
     f"s2 : K {oK:.0f}° à longs côtés, L {oL:.0f}° à côtés courts ; corrigé : même sommet, un côté commun")

q = Q["s3"]
F3 = FO["s3_enonce"]
lettres = [g_[-1] for g_ in q["gauche"]]
app = [[d3 in nature(F3[l_]) for d3 in q["droite"]] for l_ in lettres]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1,
     f"s3 : natures recalculées {[sorted(nature(F3[l_])) for l_ in lettres]} ; appariement unique")
g3 = GE["s3_enonce"]
V.ok(len(g3["droits"]) == 4 + 4 + 1 and len([t_ for t_ in g3["ticks"] if t_[2] == 1]) == 4 + 2 + 4
     and not any(egal(a_, 90) for a_ in angles_poly(F3["M"])) and len({round(c_, 6) for c_ in cotes(F3["L"])}) == 2,
     "s3 : codes complets et exacts (K, L : 4 angles droits ; K, M : 4 côtés égaux ; L : côtés opposés ; N : 1 angle droit ; M sans angle droit)")

q = Q["s4"]
G_, g1, g2 = FO["s4_enonce"]["G"]
oG = ouv(G_, g1, g2)
V.vf(q, oG < 90)
o_, e1, e2 = FO["s4_enonce"]["equerre"]
V.ok(o_ == G_ and egal(ouv(o_, e1, e2), 90) and egal(math.atan2(e1[1], e1[0]), math.atan2(g1[1], g1[0]))
     and ouv(G_, g1, e2) < oG and egal(ouv(G_, g1, e2) + ouv(G_, e2, g2), oG),
     f"s4 : angle G de {oG:.0f}° ; équerre : coin en G, un bord sur un côté, l'autre bord à l'intérieur de l'angle ; l'autre côté reste dehors")

q = Q["s5"]
P5 = FO["s5_enonce"]["sommets"]
N5 = nature(P5)
C5 = cotes(P5)


def juste_s5(c_):
    if "quadrilatère" in c_:
        return len(P5) == 4
    if "opposés" in c_:
        return egal(C5[0], C5[2]) and egal(C5[1], C5[3])
    return re.sub(r"C'est (.*)\.", r"\1", c_) in N5


V.cle(q, [juste_s5(c_) for c_ in q["choix"]])
V.ok(len(GE["s5_enonce"]["droits"]) == 4 and {t_[2] for t_ in GE["s5_enonce"]["ticks"]} == {1, 2} and not egal(C5[0], C5[1]),
     "s5 : 4 angles droits codés, un trait sur les grands côtés, deux sur les petits ; côtés voisins différents")

# ================================================================ quiz 2
V.titre("Quiz 2 : triangle rectangle, diagonales et cercle")
q = Q["t1"]
I_, J_, K_ = FO["t1_enonce"]["sommets"]
V.vf(q, egal(ouv(J_, I_, K_), 90))
V.ok(GE["t1_enonce"]["droits"] == [(I_, J_, K_)] and not egal(ouv(I_, J_, K_), 90) and not egal(ouv(K_, I_, J_), 90),
     "t1 : angle droit recalculé en J, et seulement en J ; code placé en J")

q = Q["t2"]
P2 = FO["t2_enonce"]["sommets"]
nom2 = "MNPQ"


def diagonale(c_):
    a_, b_ = re.search(r"\[(\w)(\w)\]", c_).groups()
    i_, j_ = nom2.index(a_), nom2.index(b_)
    return (i_ - j_) % 4 == 2


V.cle(q, [diagonale(c_) for c_ in q["choix"]])
V.ok(simple(P2) and croisent(P2[0], P2[2], P2[1], P2[3]) and FO["t2_corrige"]["sommets"] == P2,
     "t2 : quadrilatère convexe ; les deux diagonales se croisent à l'intérieur")

q = Q["t3"]
X_, Y_, Z_ = FO["t3_corrige"]["sommets"]
e3 = q["etapes"]
V.ok(egal(ouv(X_, Y_, Z_), 90) and GE["t3_corrige"]["droits"] == [(Y_, X_, Z_)] and "[XY]" in e3[0] and "$X$" in e3[1] and "[XZ]" in e3[2]
     and "angle droit en $X$" in e3[3], "t3 : triangle construit rectangle en X (recalculé) ; étapes : [XY], équerre en X, [XZ], joindre et coder")

q = Q["t4"]
r4, d4 = nombres(q["enonce"])
V.vf(q, 2 * r4 == d4)
c4 = FO["t4_enonce"]
T4, S4 = FO["t4_corrige"]["diametre"]
V.ok(egal(d_(c4["centre"], c4["rayon"][1]), c4["r"]) and egal(d_(T4, S4), 2 * c4["r"]) and egal(d_(T4, c4["centre"]) + d_(c4["centre"], S4), d_(T4, S4)),
     "t4 : le rayon tracé va du centre au cercle ; le diamètre du corrigé passe par le centre et vaut deux rayons")

q = Q["t5"]
L5 = nombres(q["enonce"])[0]
F5 = FO["t5_enonce"]
x0, y0, W5, H5 = F5["boite"]
(c1, r1), (c2, r2), (c3, r3) = F5["disques"]
V.saisies(q, sp.Integer(L5 // 3 // 2))
V.ok(egal(c1[0] - r1, x0) and egal(c3[0] + r3, x0 + W5) and egal(d_(c1, c2), 2 * r1) and egal(d_(c2, c3), 2 * r1) and egal(H5, 2 * r1)
     and egal(W5 / F5["echelle"], L5) and q["refusees"] == [str(L5 // 3), str(L5 // 2)] and L5 % 6 == 0,
     f"t5 : disques tangents entre eux et aux bords, à l'échelle ; {L5} = 3 × {L5 // 3} ; rayon {L5 // 6} ; refusées : diamètre, moitié de la boîte")

# ================================================================ données
V.titre("Données")
DON = [r"L'angle K est plus ouvert que l'angle L", r"la figure UVWX", r"Le triangle IJK est rectangle en J", r"quadrilatère MNPQ",
       r"triangle XYZ rectangle en X", r"cercle de centre R a un rayon de $6$ cm", r"boîte de $24$ cm"]
DEJA = ["ABCD", "RST", "DEF", "EFGH", "rayon de 3 cm", "rayon de 5 cm", "AB de 4 cm", "AB de 6 cm", "DE de 5 cm", "AC de 3 cm"]
controle_donnees(DON, DEJA, "10 données des sources : ABCD, RST, DEF, EFGH, rayon de 3 cm, rayon de 5 cm…")
controle_nombres()
interdits_enonces({"s1_enonce": ["6", "hexagone"], "s2_enonce": ["40", "75"], "s3_enonce": ["carré", "rectangle", "losange"],
                   "s4_enonce": ["obtus", "aigu", "115"], "s5_enonce": ["rectangle"], "t1_enonce": ["rectangle"], "t2_enonce": ["diagonale"],
                   "t4_enonce": ["12"], "t5_enonce": ["4", "8"]})

# ================================================================ figures
fin_figures()
V.fin()
