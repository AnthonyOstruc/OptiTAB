# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Formes et angles » (CE1, notion 395).

Ouvertures recalculées sur les coordonnées et classées aigu, droit ou obtus avec une marge visible, codages vrais,
côtés, sommets et carrés recomptés, erreurs des élèves (longueur des côtés, figure penchée, côtés égaux sans angle droit).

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
PP = V.QUIZ["parties"]
V.ok(all(f"## {k_}. {p_}\n" in cours + "\n" for k_, p_ in enumerate(PP, start=1)) and f"## {len(PP) + 1}." not in cours,
     f"parties = titres du cours du CE1 (1 à {len(PP)})")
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
# ---------------------------------------------------------------- outils propres au quiz 395
scan_relations(0)
AN, CO, TR, PO, EQ = FM.ANGLES, FM.CODES, FM.TRAITS, FM.POLYS, FM.EQUERRES


def ouv(S, A, B):
    """Ouverture (degrés) de l'angle de sommet S et de côtés vers A et B, recalculée sur les coordonnées."""
    a = math.degrees(math.atan2(A[1] - S[1], A[0] - S[0]) - math.atan2(B[1] - S[1], B[0] - S[0])) % 360
    return min(a, 360 - a)


def sorte(a):
    """Aigu, droit ou obtus, avec une marge visible à l'œil (pas d'angle entre 76° et 104° sauf l'angle droit exact)."""
    if abs(a - 90) < 1e-6:
        return "droit"
    assert abs(a - 90) >= 14, f"angle ambigu à l'œil : {a:.1f}°"
    return "aigu" if a < 90 else "obtus"


def lg(p, q):
    return math.hypot(q[0] - p[0], q[1] - p[1])


def angles_poly(pts):
    n = len(pts)
    return [ouv(pts[i], pts[(i + 1) % n], pts[i - 1]) for i in range(n)]


def un_poly(nom, lettre):
    return next(p_["pts"] for p_ in PO[nom] if p_["lettre"] == lettre)


def est_carre(pts):
    c_ = [lg(pts[i], pts[(i + 1) % 4]) for i in range(4)]
    return len(pts) == 4 and max(c_) - min(c_) < 1e-9 and all(sorte(a_) == "droit" for a_ in angles_poly(pts))


# ---- tous les codages : petits carrés sur de vrais angles droits, petits traits sur de vraies longueurs égales
err = [(n_, S) for n_, L_ in CO.items() for S, P1, P2 in L_ if abs(ouv(S, P1, P2) - 90) > 1e-6]
V.ok(not err and sum(map(len, CO.values())) == 2 + 1 + 2 + 8 + 1 + 8 + 32,
     f"les {sum(map(len, CO.values()))} petits carrés sont posés sur des angles droits exacts (recalculés) {err}")
err = []
for n_, L_ in TR.items():
    for i_, (p, q, k) in enumerate(L_):
        for p2, q2, k2 in L_[i_ + 1:]:
            meme = abs(lg(p, q) - lg(p2, q2)) < 1e-9
            if (k == k2) != meme and any(p in P_["pts"] and p2 in P_["pts"] for P_ in PO[n_]):
                err.append((n_, round(lg(p, q), 3), round(lg(p2, q2), 3)))
V.ok(not err and len(TR) == 6, f"petits traits : même nombre de traits ⇔ même longueur, dans chaque figure codée {err}")
err = []
for n_, L_ in EQ.items():
    for S, a, sens in L_:
        cotes = [v_ for d_ in AN.get(n_, []) if d_["S"] == S for v_ in (d_["A"], d_["B"])]
        cotes += [P_["pts"][(i_ + j_) % len(P_["pts"])] for P_ in PO.get(n_, []) for i_, p_ in enumerate(P_["pts"]) if p_ == S for j_ in (1, -1)]
        if not cotes or min(abs((math.degrees(math.atan2(c_[1] - S[1], c_[0] - S[0])) - a + 180) % 360 - 180) for c_ in cotes) > 1e-6:
            err.append((n_, S))
V.ok(not err and sum(map(len, EQ.values())) == 5, f"les {sum(map(len, EQ.values()))} équerres : coin au sommet, un bord le long d'un côté {err}")

# ================================================================ quiz 1
V.titre("Quiz 1 : l'angle, aigu, droit ou obtus")
q = Q["k1"]
d1 = AN["k1_enonce"][0]
P1_ = (1.7 * math.cos(math.radians(42)), 1.7 * math.sin(math.radians(42)))
a_tot, a_P = ouv(d1["S"], d1["A"], d1["B"]), ouv(d1["S"], d1["A"], P1_)
V.cle(q, [c_.endswith("$M$") for c_ in q["choix"]])
V.ok(d1["S"] == (0.0, 0.0) and 10 < a_P < a_tot - 10 and abs(a_P + ouv(d1["S"], d1["B"], P1_) - a_tot) < 1e-6 and AN["k1_corrige"][0] == d1,
     f"k1 : sommet M ; P dans l'ouverture ({a_P:.0f}° sur {a_tot:.0f}°), loin des côtés ; L et N au bout des côtés")
tx1 = " ".join(textes(FIG["k1_enonce"]))
V.ok(all("$%s$" % L_ in tx1 for L_ in "MLNP") and [nombres(c_) for c_ in q["choix"]] == [[]] * 4, "k1 : les quatre points nommés sur le dessin")

q = Q["k2"]
d2 = AN["k2_enonce"][0]
V.vf(q, sorte(ouv(d2["S"], d2["A"], d2["B"])) == "droit" and CO["k2_enonce"] == [(d2["S"], d2["A"], d2["B"])])
V.ok(EQ["k2_corrige"] == [(d2["S"], 20, 1)] and CO["k2_corrige"] == CO["k2_enonce"], "k2 : angle droit penché, codé ; l'équerre du corrigé colle aux deux côtés")

q = Q["k3"]
s3 = {d_["lettre"]: sorte(ouv(d_["S"], d_["A"], d_["B"])) for d_ in AN["k3_enonce"]}
g3 = [re.search(r"\$(\w)\$", g_)[1] for g_ in q["gauche"]]
app = [[s3[g_] == d_ for d_ in q["droite"]] for g_ in g3]
lon = {d_["lettre"]: lg(d_["S"], d_["A"]) + lg(d_["S"], d_["B"]) for d_ in AN["k3_enonce"]}
V.ok(all(app[i_][i_] for i_ in range(3)) and appariements(app) == 1 and sorted(q["droite"]) == ["aigu", "droit", "obtus"]
     and lon["F"] > 1.8 * lon["E"] and "k3_enonce" not in CO,
     f"k3 : {s3} ; appariement unique ; l'angle aigu a les côtés les plus longs ; aucun codage dans l'énoncé")

q = Q["k4"]
o4 = {d_["lettre"]: ouv(d_["S"], d_["A"], d_["B"]) for d_ in AN["k4_enonce"]}
l4 = {d_["lettre"]: min(lg(d_["S"], d_["A"]), lg(d_["S"], d_["B"])) for d_ in AN["k4_enonce"]}
V.vf(q, o4["A"] > o4["B"])
SB, aR = FM.REPORTS["k4_corrige"]
dB = next(d_ for d_ in AN["k4_corrige"] if d_["lettre"] == "B")
V.ok(l4["A"] > 2.5 * l4["B"] and o4["B"] - o4["A"] >= 30 and abs(ouv(SB, dB["A"], (SB[0] + math.cos(math.radians(aR)), SB[1] + math.sin(math.radians(aR)))) - o4["A"]) < 1e-6,
     f"k4 : ouvertures A {o4['A']:.0f}°, B {o4['B']:.0f}° ; côtés de A bien plus longs ; report de A sur B exact")

q = Q["k5"]
m5 = PO["k5_enonce"][0]["pts"]
s5 = dict(zip("ABCDE", [sorte(a_) for a_ in angles_poly(m5)]))
haut = "ABCDE"[max(range(5), key=lambda i_: m5[i_][1])]
NOMS_ = {"droits": "droit", "droit": "droit", "aigu": "aigu", "obtus": "obtus"}


def phrase_k5(t_):
    L_ = re.findall(r"\$([A-E])\$", t_)
    if t_.startswith("Cette maison a"):
        return list(s5.values()).count("droit") == nombres(t_)[0]
    typ = NOMS_[t_.rstrip(".").split()[-1]]
    return all(s5[x_] == typ for x_ in L_) and ("en haut du toit" not in t_ or L_ == [haut])


V.cle(q, [phrase_k5(c_) for c_ in q["choix"]])
V.ok(s5 == {"A": "droit", "B": "droit", "C": "obtus", "D": "aigu", "E": "obtus"} and PO["k5_corrige"][0]["pts"] == m5 and haut == "D"
     and [S for S, _a, _b in CO["k5_corrige"]] == [m5[0], m5[1]],
     f"k5 : angles recalculés {[round(a_) for a_ in angles_poly(m5)]} ; phrases {[phrase_k5(c_) for c_ in q['choix']]}")

# ================================================================ quiz 2
V.titre("Quiz 2 : carrés, rectangles, triangles et polygones")
q = Q["l1"]
c6 = PO["l1_enonce"][0]["pts"]
cot6 = [lg(c6[i_], c6[(i_ + 1) % 4]) for i_ in range(4)]
rectangle6 = all(sorte(a_) == "droit" for a_ in angles_poly(c6)) and abs(cot6[0] - cot6[2]) < 1e-9 and abs(cot6[1] - cot6[3]) < 1e-9
V.vf(q, est_carre(c6) and rectangle6)
V.ok(len(CO["l1_enonce"]) == 4 and [k_ for _p, _q, k_ in TR["l1_enonce"]] == [1] * 4, "l1 : carré codé (4 angles droits, 4 côtés égaux) ; il est aussi rectangle")

q = Q["l2"]
s7 = {P_["lettre"]: [sorte(a_) for a_ in angles_poly(P_["pts"])] for P_ in PO["l2_enonce"]}
rect7 = [L_ for L_, s_ in s7.items() if "droit" in s_]
V.cle(q, [re.search(r"\$(\w)\$", c_)[1] in rect7 for c_ in q["choix"]])
V.ok(not any(re.search(r"\$[A-D]\$", c_) for q_ in V.QUESTIONS if q_["type"] in ("qcm", "associer") for c_ in q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", [])), "qcm et associer : aucun nom A, B, C ou D, que le site donne déjà aux boutons")
pench = math.degrees(math.atan2(un_poly("l2_enonce", "G")[1][1] - un_poly("l2_enonce", "G")[0][1], un_poly("l2_enonce", "G")[1][0] - un_poly("l2_enonce", "G")[0][0]))
V.ok(rect7 == ["G"] and "obtus" in s7["F"] and set(s7["E"]) == set(s7["H"]) == {"aigu"} and abs(pench) > 15 and "l2_enonce" not in CO,
     f"l2 : {s7} ; seul G a un angle droit, et il est penché ({pench:.0f}°) ; pas de codage dans l'énoncé")

q = Q["l3"]
h8 = PO["l3_enonce"][0]["pts"]
e8 = [nombres(e_) for e_ in q["etapes"]]
tx8 = " ".join(textes(FIG["l3_corrige"]))
V.ok(e8 == [[], [], [], [len(h8), len(h8)]] and len(h8) == 6 and all("$%d$" % k_ in tx8 for k_ in range(1, 7)) and "départ" in tx8
     and all(a_ < 180 for a_ in angles_poly(h8)) and min(lg(h8[i_], h8[(i_ + 1) % 6]) for i_ in range(6)) > 1.2,
     f"l3 : {len(h8)} côtés et {len(h8)} sommets, côtés numérotés 1 à 6 au corrigé ; étapes enchaînées")

q = Q["l4"]
c9 = PO["l4_enonce"][0]["pts"]
rot9 = math.degrees(math.atan2(c9[1][1] - c9[0][1], c9[1][0] - c9[0][0]))
V.vf(q, not est_carre(c9))
V.ok(est_carre(c9) and 10 < rot9 % 90 < 80 and len(CO["l4_enonce"]) == 4 and PO["l4_corrige"][0]["pts"] == c9,
     f"l4 : carré tourné de {rot9:.0f}° : 4 côtés égaux et 4 angles droits recalculés")

q = Q["l5"]
F10 = {P_["lettre"]: P_["pts"] for P_ in PO["l5_enonce"]}
car = [L_ for L_, p_ in F10.items() if est_carre(p_)]
droits = [L_ for L_, p_ in F10.items() if all(sorte(a_) == "droit" for a_ in angles_poly(p_))]
egaux = [L_ for L_, p_ in F10.items() if max(lg(p_[i_], p_[(i_ + 1) % 4]) for i_ in range(4)) - min(lg(p_[i_], p_[(i_ + 1) % 4]) for i_ in range(4)) < 1e-9]
non_penches = [L_ for L_ in car if abs(F10[L_][1][1] - F10[L_][0][1]) < 1e-9]
V.saisies(q, sp.Integer(len(car)))
V.ok(car == ["A", "D"] and q["refusees"] == [str(len(non_penches)), str(len(set(car) | set(egaux))), str(len(droits))]
     and egaux == ["A", "C", "D"] and droits == ["A", "B", "D", "E"],
     f"l5 : carrés {car} ; pièges : oublier le penché ({len(non_penches)}), compter le losange ({len(set(car) | set(egaux))}), compter les rectangles ({len(droits)})")
cod10 = {L_: sum(1 for S, _a, _b in CO["l5_enonce"] if S in F10[L_]) for L_ in F10}
V.ok(cod10 == {L_: 4 if L_ in droits else 0 for L_ in F10} and len(TR["l5_enonce"]) == 20,
     f"l5 : énoncé codé honnêtement : {cod10} petits carrés, des petits traits sur les 20 côtés")

# ================================================================ données
V.titre("Données")
DON = ["Sur ce dessin, quel point est le sommet de l'angle", "Le petit carré dit que cet angle est droit", "Associer chaque angle à son nom",
       "car ses côtés sont plus longs", "Voici une maison dessinée", r"Ce carré a $4$ angles droits : c'est aussi un rectangle",
       "Quel triangle est un triangle rectangle", "pour compter les côtés de ce polygone", "la figure penchée n'est plus un carré",
       "Combien de ces figures sont des carrés"]
DEJA = ["Un angle a un **sommet** et deux **côtés**. Ce qui compte, c’est l’**ouverture** entre les deux côtés.",
        "L’**angle droit** a l’ouverture du coin de l’équerre.", "Moins ouvert que l’équerre : **aigu**.",
        "Allonger les côtés ne change pas l’angle : seule l’ouverture compte.", "Le **carré** a 4 côtés égaux et 4 angles droits.",
        "Un carré est un rectangle particulier.", "S’il a un angle droit, c’est un **triangle rectangle**.",
        "Je marque un départ pour ne compter aucun sommet deux fois.", "Une figure penchée garde ses côtés, ses angles et donc son **nom**.",
        "Une figure aux 4 côtés égaux sans angle droit n’est **pas** un carré."]
controle_donnees(DON, DEJA, "10 phrases des sources : sommet et côtés, angle droit et équerre, aigu, allonger les côtés, le carré, le rectangle particulier, le triangle rectangle, marquer un départ, la figure penchée, côtés égaux sans angle droit")
controle_nombres()
interdits_enonces({"k1_enonce": ["sommet", "côté"], "k2_enonce": ["droit", "équerre"], "k3_enonce": ["aigu", "droit", "obtus"],
                   "k4_enonce": ["grand", "ouverture"], "k5_enonce": ["droit", "aigu", "obtus"], "l1_enonce": ["rectangle"],
                   "l2_enonce": ["rectangle", "droit"], "l3_enonce": ["6", "départ"], "l4_enonce": ["carré"], "l5_enonce": ["carré", "2"]})

# ================================================================ figures
fin_figures()
V.fin()
