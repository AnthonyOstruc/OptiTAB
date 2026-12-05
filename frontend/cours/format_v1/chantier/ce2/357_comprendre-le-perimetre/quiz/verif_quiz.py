# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Comprendre le périmètre » (CE2, notion 357).

chaque figure relue côté par côté (carrés à côtés égaux, rectangles à côtés opposés égaux) et son contour recalculé ; 
 échanges d'unités refaits ; pièges recalculés : deux côtés voisins seulement, côté intérieur compté, unités mélangées, demi-tour, périmètre pris pour le côté.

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
# ---------------------------------------------------------------- outils propres au quiz 357
scan_relations(25)
FO = FM.FORMES


def entiers(t_):
    return [int(n_) for n_ in re.findall(r"\d+", t_)]


def mm(t_):
    """Première longueur d'un texte, en millimètres."""
    m_ = re.search(r"\$(\d+)\$ (mm|cm|m)\b", t_)
    return int(m_.group(1)) * {"mm": 1, "cm": 10, "m": 1000}[m_.group(2)]


def perim(cotes):
    return round(sum(cotes), 3)


V.ok(all(t_ != "carré" or len(set(c_)) == 1 for f_ in FO.values() for _l, t_, c_ in f_)
     and all(t_ != "rectangle" or (c_[0] == c_[2] and c_[1] == c_[3]) for f_ in FO.values() for _l, t_, c_ in f_),
     "toutes les figures dessinées : carrés à quatre côtés égaux, rectangles à côtés opposés égaux")

# ================================================================ quiz 1
V.titre("Quiz 1 : le tour des figures")
q = Q["e1"]
V.cle(q, [c_ == "La longueur de tout son contour" for c_ in q["choix"]])
V.ok(len(FO["e1_corrige"][0][2]) == 6, "e1 : le contour de la figure en L est tracé en entier (6 côtés), flèches de parcours")

q = Q["e2"]
L2, H2, a2 = entiers(q["enonce"])
V.vf(q, 2 * (L2 + H2) == a2)
V.ok(a2 == L2 + H2 and FO["e2_corrige"][0][2] == [L2, H2, L2, H2],
     f"e2 : {L2} + {H2} + {L2} + {H2} = {2 * (L2 + H2)} ; piège : deux côtés voisins ({a2})")

q = Q["e3"]
F3 = FO["e3_enonce"]
app = [[mm(d_) == 10 * perim(c_) for d_ in q["droite"]] for _l, _t, c_ in F3]
V.ok([l_ for l_, _t, _c in F3] == [g_[-1] for g_ in q["gauche"]] and all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1
     and F3 == FO["e3_corrige"] and sum(t_ == "carré" for _l, t_, _c in F3) == 1,
     f"e3 : périmètres relus sur les figures : {[(l_, perim(c_)) for l_, _t, c_ in F3]} ; appariement unique")
V.ok(all(mm(d_) != 10 * c_[0] * (1 if t_ == "carré" else 0) for d_ in q["droite"] for _l, t_, c_ in F3 if t_ == "carré"),
     "e3 : le côté du carré seul n'est pas proposé comme périmètre")

q = Q["e4"]
a4, b4, c4, p4 = entiers(q["enonce"])
V.vf(q, a4 + b4 + c4 == p4)
V.ok(sorted(FO["e4_corrige"][0][2]) == sorted([a4, b4, c4]) and a4 < b4 + c4,
     f"e4 : triangle tracé à l'échelle, côtés {a4}, {b4}, {c4} ; {a4} + {b4} + {c4} = {a4 + b4 + c4}")

q = Q["e5"]
C5 = FO["e5_enonce"][0][2]
cote_int = FM.INTERIEUR["e5_enonce"]
P5 = perim(C5)


def juste5(c_):
    if "côté commun" in c_:
        return "ne fait pas partie" in c_
    if "côtés" in c_:
        return entiers(c_)[0] == len(C5)
    if "périmètre" in c_:
        return entiers(c_)[0] == P5
    raise ValueError(c_)


V.cle(q, [juste5(c_) for c_ in q["choix"]])
pieges = sorted(entiers(c_)[0] for c_ in q["choix"] if "périmètre" in c_ and entiers(c_)[0] != P5)
V.ok(C5 == [4, 4, 3, 3, 4] and pieges == sorted([P5 + cote_int, 4 * 4 + (4 + 3 + 3)]) and FO["e5_corrige"] == FO["e5_enonce"],
     f"e5 : contour à {len(C5)} côtés, {P5} cm ; pièges : deux périmètres ajoutés ({4 * 4 + 10}), côté intérieur compté ({P5 + cote_int})")

# ================================================================ quiz 2
V.titre("Quiz 2 : unités et formes")
q = Q["f1"]
L1, H1, a1 = entiers(q["enonce"])
p1 = 2 * (10 * L1 + H1)
V.vf(q, p1 == 10 * a1)
V.ok(a1 == 2 * (L1 + H1) and FO["f1_corrige"][0][2] == [L1, H1 / 10, L1, H1 / 10],
     f"f1 : {10 * L1} + {H1} + {10 * L1} + {H1} = {p1} mm ; piège : unités mélangées ({a1})")

q = Q["f2"]
c2 = [mm(t_) for t_ in re.findall(r"\$\d+\$ (?:cm|mm)", q["enonce"])]
p2 = sum(c2)
V.cle(q, [mm(c_) == p2 for c_ in q["choix"]])
brut = sum(entiers(q["enonce"]))
V.ok(sorted(round(x_ * 10) for x_ in FO["f2_corrige"][0][2]) == sorted(c2)
     and sorted(mm(c_) for c_ in q["choix"]) == sorted([p2, brut, 10 * brut, p2 // 10]),
     f"f2 : {c2} -> {p2} mm ; pièges : {brut} mm, {brut} cm, {p2 // 10} mm")

q = Q["f3"]
E3 = q["etapes"]
lg3, la3 = [mm(t_) // 10 for t_ in re.findall(r"\$\d+\$ (?:m|cm)\b", q["enonce"])]
V.ok("unité commune" in E3[0] and entiers(E3[1]) == [1, lg3] and entiers(E3[2]) == [lg3, la3, lg3, la3, 2 * (lg3 + la3)]
     and entiers(E3[3]) == [2 * (lg3 + la3)] and FO["f3_corrige"][0][2] == [lg3, la3, lg3, la3],
     f"f3 : 1 m = {lg3} cm ; {lg3} + {la3} + {lg3} + {la3} = {2 * (lg3 + la3)} cm ; étapes : unité, échange, addition, unité")

q = Q["f4"]
L4, H4, s4 = entiers(q["enonce"])
V.vf(q, 2 * (L4 + H4) == 4 * s4)
V.ok([c_ for _l, _t, c_ in FO["f4_corrige"]] == [[L4, H4, L4, H4], [s4] * 4] and L4 != H4,
     f"f4 : rectangle {2 * (L4 + H4)} cm, carré {4 * s4} cm : même périmètre, formes différentes")

q = Q["f5"]
L5, H5 = entiers(q["enonce"])
p5 = 2 * (L5 + H5)
V.saisies(q, sp.Integer(p5 // 4))
V.ok(p5 % 4 == 0 and [int(r_) for r_ in q["refusees"]] == [p5, p5 // 2] and FO["f5_enonce"] == FO["f5_corrige"]
     and [c_ for _l, _t, c_ in FO["f5_enonce"]] == [[L5, H5, L5, H5], [p5 // 4] * 4],
     f"f5 : rectangle {p5} cm ; côté du carré {p5 // 4} cm ; refusées : périmètre, demi-tour")

# ================================================================ couverture et vrai-faux
V.titre("Couverture")
VF = [q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf"]
V.ok(VF.count(True) >= 2 and VF.count(False) >= 2, f"vrai-faux : {VF.count(True)} vrais et {VF.count(False)} faux")

# ================================================================ données
V.titre("Données")
DON = [r"rectangle mesure $11$ cm sur $4$ cm", r"côtés de $10$ cm, $6$ cm et $7$ cm",
       r"carré de $4$ cm de côté et d'un toit en triangle de côtés $4$ cm, $3$ cm et $3$ cm",
       r"deux côtés de $9$ cm et deux côtés de $12$ mm", r"côtés de $4$ cm, $35$ mm et $25$ mm", r"$1$ m sur $30$ cm",
       r"$16$ cm sur $4$ cm et un carré de $10$ cm de côté", r"rectangle de $12$ cm sur $10$ cm"]
DEJA = ["4 + 2 + 4 + 2 = 12", "9 + 4 + 9 + 4 = 26", "7 + 3 + 7 + 3 = 20", "8 + 8 + 8 + 8 = 32", "15 + 10 + 15 + 10 = 50",
        "8 + 7 + 6 = 21", "50 + 20 + 50 + 20 = 140", "10 + 6 + 10 + 6 = 32", "6 + 6 + 6 + 6 = 24", "70 + 30 + 70 + 30 = 200",
        "3 + 3 + 3 + 3 = 12", "9 + 9 + 9 + 9 = 36", "60 + 15 + 60 + 15 = 150"]
controle_donnees(DON, DEJA, "13 calculs des sources : 4 + 2 + 4 + 2, 9 + 4 + 9 + 4, carrés de 3, 6, 8 et 9 cm…")
controle_nombres()
interdits_enonces({"e3_enonce": ["22", "18", "14", "8 cm"], "e5_enonce": ["18", "26", "22"], "f5_enonce": ["11", "44", "22"]})

# ================================================================ figures
fin_figures()
V.fin()
