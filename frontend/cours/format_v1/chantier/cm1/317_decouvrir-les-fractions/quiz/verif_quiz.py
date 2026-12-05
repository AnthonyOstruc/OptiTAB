# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Découvrir les fractions » (CM1, notion 317).

Fractions lues sur les figures ; parts recomptées et formes comparées ; décompositions et encadrements recalculés ;
ordre unique ; fractions de quantités recalculées ; données absentes des sources.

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
# ---------------------------------------------------------------- outils propres au quiz 317
scan_relations(30)
BD = FM.BANDES
TB = FM.TABLEAUX


def colorees(b_):
    """(parts, parts colorées) d'une bande enregistrée."""
    return b_[0], len(b_[1])


def nd(c_):
    r"""« $\dfrac{14}{5}$ » -> (14, 5), sans simplifier."""
    m_ = re.fullmatch(r"\$\\dfrac\{(\d+)\}\{(\d+)\}\$", c_.strip())
    return int(m_.group(1)), int(m_.group(2))


def forme(cels):
    """Forme d'un ensemble de carreaux, à rotation et symétrie près."""
    vus = []
    pts = list(cels)
    for _ in range(4):
        pts = [(y_, -x_) for x_, y_ in pts]
        for p_ in (pts, [(-x_, y_) for x_, y_ in pts]):
            mx, my = min(x_ for x_, _ in p_), min(y_ for _, y_ in p_)
            vus.append(tuple(sorted((x_ - mx, y_ - my) for x_, y_ in p_)))
    return min(vus)


def connexe(cels):
    cels = set(cels)
    pile, vus = [next(iter(cels))], set()
    while pile:
        c_ = pile.pop()
        if c_ in vus:
            continue
        vus.add(c_)
        pile += [(c_[0] + dx, c_[1] + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) if (c_[0] + dx, c_[1] + dy) in cels]
    return vus == cels


# ================================================================ quiz 1
V.titre("Quiz 1 : lire, parts égales, au-delà de 1")
q = Q["g1"]
n1, k1 = FM.G1
V.cle(q, [nd(c_) == (k1, n1) for c_ in q["choix"]])
V.ok([nd(c_) for c_ in q["choix"][1:]] == [(n1, k1), (n1 - k1, n1), (k1, n1 - k1)],
     "g1 : pièges = fraction renversée (6/4), partie blanche (2/6), colorées sur blanches (4/2)")
V.ok(FM.DISQUES["g1_enonce"] == [(n1, k1)] == FM.DISQUES["g1_corrige"], "g1 : disque de 6 parts égales, 4 colorées (énoncé = corrigé)")

q = Q["g2"]
P2 = FM.PARTS["g2_enonce"]
tous = sorted((c_, l_) for c_ in range(FM.G2_NC) for l_ in range(FM.G2_NL))
aires = [len(v_) for v_ in P2.values()]
V.vf(q, len(P2) == 3 and len(set(aires)) == 1 and sorted(sum(P2.values(), [])) == tous)
V.ok(P2 == FM.PARTS["g2_corrige"] and all(connexe(v_) for v_ in P2.values()) and len({forme(v_) for v_ in P2.values()}) >= 2
     and FM.PARTS["g2_enonce_coloree"] == FM.PARTS["g2_corrige_coloree"] == "B",
     "g2 : 3 parts d'un seul tenant, 4 carreaux chacune, pas toutes de même forme, la même part colorée (énoncé = corrigé)")

q = Q["g3"]
gv = [val(formules(g_)[0]) for g_ in q["gauche"]]
dr = [entier(d_) for d_ in q["droite"]]
app = [[g_ == v_ for v_ in dr] for g_ in gv]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, f"g3 : fractions calculées {gv}, appariement unique")
V.ok([nd(l_[0]) for l_ in TB["g3_corrige"][1:]] == FM.G3 and [entier(l_[2]) for l_ in TB["g3_corrige"][1:]] == dr
     and all(relation(l_[1].strip("$")) for l_ in TB["g3_corrige"][1:4]), "g3 : tableau du corrigé (paquets complets) conforme")

q = Q["g4"]
e4, r4, d4 = FM.G4
f4 = formules(q["enonce"])[0]
V.vf(q, relation(f4))
V.ok(val(f4.split("=")[0]) == Fr(e4 * d4 + r4, d4) and val(f4.split("=")[1]) == Fr(e4 + r4, d4)
     and [colorees(b_) for b_ in BD["g4_corrige"]] == [(d4, d4)] * e4 + [(d4, r4)],
     "g4 : 4 bandes de 3 tiers pleines + 1 tiers = 13 tiers ; Malo a ajouté 4 + 1 au numérateur")

q = Q["g5"]
V.cle(q, [relation(c_.strip("$")) for c_ in q["choix"]])
T5 = TB["g5_corrige"]
V.ok([l_[0] for l_ in T5[1:]] == q["choix"] == FM.G5 and [l_[2] == "oui" for l_ in T5[1:]] == [relation(c_.strip("$")) for c_ in q["choix"]]
     and all(relation(l_[1].strip("$")) for l_ in T5[1:]), "g5 : tableau = affirmations, calculs justes, verdicts conformes")

# ================================================================ quiz 2
V.titre("Quiz 2 : encadrer, une fraction d'une quantité")
q = Q["h1"]
d1, p1, u1 = FM.H1
DR = FM.DROITES
V.vf(q, Fr(p1, d1) == val(formules(q["enonce"])[-1]))
V.ok(all(DR[n_]["den"] == d1 and DR[n_]["kmax"] == u1 * d1 and DR[n_]["points"] == [(p1, "$A$")]
         and DR[n_]["bas"] == {e_ * d1: "$%d$" % e_ for e_ in range(u1 + 1)} for n_ in ("h1_enonce", "h1_corrige")),
     "h1 : graduation de 0 à 3 en cinquièmes (5 intervalles, 6 traits par unité), A au 12e pas (énoncé = corrigé)")

q = Q["h2"]
n2, a2, dd2 = FM.H2
c2 = [entier(c_) for c_ in q["choix"]]
V.cle(q, [c_ == n2 // dd2 * a2 for c_ in c2])
V.ok(nombres(q["enonce"])[:1] == [n2] and "\\dfrac{2}{3}" in q["enonce"] and c2[1:] == [n2 // dd2, n2 // 2, n2 // 2 * 3],
     "h2 : pièges = un seul tiers (6), la moitié (9), fraction renversée 3/2 (27)")
V.ok(FM.BILLES["h2_corrige"] == {"groupes": dd2, "par_groupe": n2 // dd2, "verts": a2}, "h2 : 3 groupes de 6 billes, 2 groupes en vert")

q = Q["h3"]
vh = [val(e_.strip("$")) for e_ in q["etapes"]]
V.ok(vh == sorted(vh) and len(set(vh)) == 5 and [math.floor(v_) for v_ in vh] == [0, 1, 2, 3, 4],
     f"h3 : ordre croissant unique, une fraction par intervalle entre deux entiers {vh}")
num = [nd(e_)[0] for e_ in q["etapes"]]
den = [nd(e_)[1] for e_ in q["etapes"]]
V.ok(num != sorted(num) and den != sorted(den, reverse=True), "h3 : ni les numérateurs ni les dénominateurs seuls ne donnent l'ordre")
V.ok([nd(l_[0]) for l_ in TB["h3_corrige"][1:]] == [nd(e_) for e_ in q["etapes"]] == FM.H3
     and all(relation(l_[1].strip("$")) and relation(l_[2].strip("$")) for l_ in TB["h3_corrige"][1:]),
     "h3 : tableau du corrigé (paquets complets, encadrements stricts) conforme")

q = Q["h4"]
n4, e4b = FM.H4
f4b = formules(q["enonce"])
V.vf(q, val(f4b[-1]) == Fr(n4, e4b))
V.ok(nombres(q["enonce"])[:2] == [n4, e4b] and FM.CREPES["h4_corrige"] == {"entieres": [2, 2, 2], "coupees": 2, "parts": 3, "verts": 4}
     and FM.DISQUES["h4_corrige"] == [(3, 1), (3, 1)] and 3 * 2 + 2 == n4,
     "h4 : 8 = 3 × 2 + 2 ; 2 crêpes entières chacun, 2 crêpes en tiers (1 tiers de chacune pour l'enfant 1)")

q = Q["h5"]
n5, (a5, d5), (b5, e5) = FM.H5
reste = n5 - n5 // d5 * a5 - n5 // e5 * b5
V.saisies(q, sp.Integer(reste))
V.ok(nombres(q["enonce"]) == [n5, n5] and "\\dfrac{2}{5}" in q["enonce"] and "le quart" in q["enonce"] and reste == 14
     and [int(x_) for x_ in q["refusees"]] == [n5 - reste, n5 - n5 // d5 * a5, n5 - n5 // e5 * b5],
     "h5 : 16 + 10 = 26 images données, reste 14 ; refusées = images données, oubli du cousin, oubli de la sœur")
V.ok([colorees(b_) for b_ in BD["h5_corrige"]] == [(d5, a5), (e5, b5)], "h5 : bande en 5 parts de 8 (2 vertes), bande en 4 parts de 10 (1 verte)")

interdits_enonces({"g1_enonce": ["4", "6", "frac"], "g2_enonce": ["4", "frac", "tiers"], "h1_enonce": ["12", "frac", "5"]})
V.ok(not textes(FIG["g1_enonce"]) and not textes(FIG["g2_enonce"]), "g1, g2 : figures d'énoncé sans aucun texte")

# ================================================================ données
V.titre("Données")
DON = [r"$\dfrac{4}{6}$", r"$\dfrac{18}{6}$", r"$\dfrac{20}{5}$", r"$\dfrac{10}{10}$", r"$\dfrac{0}{3}$", r"Malo écrit",
       r"$\dfrac{19}{6}", r"$\dfrac{7}{8}$", r"$\dfrac{10}{3}", r"$\dfrac{6}{6}$", r"$\dfrac{13}{8}$", r"$\dfrac{12}{5}$",
       r"$18$ billes", r"$\dfrac{9}{10}$", r"$\dfrac{10}{6}$", r"$\dfrac{17}{8}$", r"$\dfrac{7}{2}$", r"$\dfrac{14}{3}$",
       r"$8$ crêpes", r"$40$ images"]
DEJA = [r"\dfrac{5}{6}", r"\dfrac{13}{5}", r"\dfrac{17}{6}", r"\dfrac{14}{5}", r"\dfrac{11}{4}", r"\dfrac{23}{4}",
        r"\dfrac{9}{8}", r"\dfrac{12}{4}", r"galettes", r"Inès", r"Noé"]
controle_donnees(DON, DEJA, "5/6, 13/5, 17/6, 14/5, 11/4, 23/4, 9/8, 12/4, galettes, Inès, Noé")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
