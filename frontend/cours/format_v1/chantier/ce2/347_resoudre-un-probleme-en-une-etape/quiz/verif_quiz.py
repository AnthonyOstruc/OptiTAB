# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Résoudre un problème en une étape » (CE2, notion 347).

chaque calcul refait, chaque schéma relu (tout = somme des morceaux, largeurs proportionnelles, inconnu au bon endroit) ;
pièges recalculés : additionner au lieu de soustraire (et l'inverse), partie plus grande que le tout, « de plus » pris pour une addition, « donné » pris pour une soustraction.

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
# ---------------------------------------------------------------- outils propres au quiz 347
scan_relations(30)
TB = FM.TABLEAUX
FO = FM.FORMES


def tp_ok(nom, tout, parts, inc):
    """Schéma « tout et parties » : tout = somme des morceaux, largeurs proportionnelles, inconnu au bon endroit."""
    d_ = FO[nom]
    L_ = d_["L"]
    return (d_["tout"] == tout == sum(parts) and d_["parties"] == list(parts) and d_["inconnu"] == inc
            and all(abs(w_ - p_ * L_ / tout) < 1e-3 for w_, p_ in zip(d_["largeurs"], parts))
            and abs(sum(d_["largeurs"]) - L_) < 1e-3)


def cmp_ok(nom, grand, petit, inc):
    """Schéma de comparaison : écart = grande - petite, largeurs proportionnelles, inconnu au bon endroit."""
    d_ = FO[nom]
    L_ = d_["largeurs"][0]
    return (d_["grand"] == grand and d_["petit"] == petit and d_["ecart"] == grand - petit > 0 and d_["inconnu"] == inc
            and abs(d_["largeurs"][1] - petit * L_ / grand) < 1e-3 and abs(d_["largeurs"][1] + d_["largeurs"][2] - L_) < 1e-3)


def chiffres_sans_retenue(a_, b_, op):
    """Erreur de calcul posé : chaque rang traité seul, sans retenue (soustraction : petit chiffre ôté du grand)."""
    n_ = max(len(str(a_)), len(str(b_)))
    A_, B_ = str(a_).zfill(n_), str(b_).zfill(n_)
    r_ = "".join(str((int(x_) + int(y_)) % 10) if op == "+" else str(abs(int(x_) - int(y_))) for x_, y_ in zip(A_, B_))
    return int(r_)


V.ok(len([d_ for d_ in FO.values() if "tout" in d_]) == 5 and len([d_ for d_ in FO.values() if "grand" in d_]) == 4,
     "5 schémas « tout et parties » et 4 schémas de comparaison")

# ================================================================ quiz 1
V.titre("Quiz 1 : le tout et les parties")
q = Q["f1"]
a1, b1 = nombres(q["enonce"])[:2]
V.cle(q, ["tout" in c_ for c_ in q["choix"]])
V.ok(tp_ok("f1_corrige", a1 + b1, [a1, b1], "tout") and sum(c_.startswith("Sur le morceau") for c_ in q["choix"]) == 2,
     f"f1 : {a1} + {b1} = {a1 + b1} ; le « ? » sur la barre du tout ; pièges : l'un ou l'autre morceau, un écart")

q = Q["f2"]
T2, p2, d2 = nombres(q["enonce"])[:3]
f2 = formules(q["enonce"])[-1]
V.vf(q, T2 - p2 == d2 and relation(f2) and val(f2.split("=")[0]) == T2 - p2)
V.ok(tp_ok("f2_corrige", T2, [p2, T2 - p2], 1), f"f2 : {T2} - {p2} = {T2 - p2} ; le « ? » sur le morceau des adultes")

q = Q["f3"]
P3 = [nombres(g_)[:2] for g_ in q["gauche"]]
R3 = [a_ - b_ if "dont" in g_ else a_ + b_ for g_, (a_, b_) in zip(q["gauche"], P3)]
app = [[r_ == entier(d_) for d_ in q["droite"]] for r_ in R3]
lig3 = TB["f3_corrige"][1:]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1
     and sorted(tuple(p_) for p_ in P3) == sorted([tuple(P3[0])] * 2 + [tuple(P3[1])] * 2)
     and sum("dont" in g_ for g_ in q["gauche"]) == 2
     and all(relation(formules(l_[2])[0]) and val(formules(l_[2])[0].split("=")[0]) == r_
             and (l_[1] == "une partie") == ("dont" in g_) and nombres(l_[0]) == p_
             for l_, g_, p_, r_ in zip(lig3, q["gauche"], P3, R3)),
     f"f3 : {R3} ; mêmes nombres additionnés (le tout) ou soustraits (une partie) ; tableau du corrigé recalculé ; appariement unique")

q = Q["f4"]
T4, p4, d4 = nombres(q["enonce"])[:3]
V.vf(q, d4 == T4 - p4)
V.ok(d4 == T4 + p4 > T4 and relation(formules(q["enonce"])[-1]) and tp_ok("f4_corrige", T4, [p4, T4 - p4], 1),
     f"f4 : Hugo additionne ({T4} + {p4} = {d4}, plus que le tout) ; vraie partie : {T4} - {p4} = {T4 - p4}")

q = Q["f5"]
T5, p5 = nombres(q["enonce"])[:2]


def juste5(c_):
    f_ = formules(c_)
    if "calcule" in c_:
        return val(f_[0]) == T5 - p5
    if "dépasse" in c_:
        return T5 - p5 > entier(f_[0])
    if "morceau" in c_:
        return FO["f5_corrige"]["inconnu"] != "tout"
    return entier(f_[0]) == T5 and "le tout" in c_


V.cle(q, [juste5(c_) for c_ in q["choix"]])
V.ok(tp_ok("f5_corrige", T5, [p5, T5 - p5], 1) and any(val(formules(c_)[0]) == T5 + p5 for c_ in q["choix"] if "calcule" in c_),
     f"f5 : {T5} - {p5} = {T5 - p5} adultes ; pièges : {T5} + {p5}, une partie plus grande que le tout")

# ================================================================ quiz 2
V.titre("Quiz 2 : départ, écart et contrôle")
q = Q["g1"]
d6, r6, z6 = nombres(q["enonce"])[:3]
V.vf(q, z6 == r6 + d6)
V.ok(z6 == r6 - d6 and relation(formules(q["enonce"])[-1]) and tp_ok("g1_corrige", r6 + d6, [d6, r6], "tout"),
     f"g1 : départ = {r6} + {d6} = {r6 + d6} ; Zoé soustrait ({r6} - {d6} = {z6}), moins que ce qui reste")

q = Q["g2"]
G7, e7 = nombres(q["enonce"])[:2]
C7 = [entier(c_) for c_ in q["choix"]]
V.cle(q, [c_ == G7 - e7 for c_ in C7])
V.ok(sorted(C7) == sorted([G7 - e7, G7 + e7, chiffres_sans_retenue(G7, e7, "-"), e7]) and len(set(C7)) == 4
     and cmp_ok("g2_corrige", G7, G7 - e7, "petit"),
     f"g2 : {G7} - {e7} = {G7 - e7} ; pièges : {G7 + e7} (« de plus » additionné), {chiffres_sans_retenue(G7, e7, '-')} (chiffres inversés), l'écart")

q = Q["g3"]
A8, B8 = nombres(q["enonce"])[:2]
E8 = q["etapes"]
f83 = formules(E8[2])[0]
V.ok(not nombres(E8[0]) and nombres(E8[1]) == [A8, B8] and relation(f83) and val(f83.split("=")[0]) == A8 - B8
     and nombres(E8[3])[0] == A8 - B8 and relation(formules(E8[3])[-1]) and cmp_ok("g3_corrige", A8, B8, "ecart"),
     f"g3 : {A8} - {B8} = {A8 - B8} km ; comprendre, représenter, calculer, répondre ; contrôle {B8} + {A8 - B8} = {A8}")

q = Q["g4"]
P9, G9, e9 = nombres(q["enonce"])[:3]
V.vf(q, G9 - P9 == e9)
V.ok(cmp_ok("g4_corrige", G9, P9, "ecart"), f"g4 : {G9} - {P9} = {G9 - P9}")

q = Q["g5"]
a10, e10 = nombres(q["enonce"])[:2]
V.saisies(q, sp.Integer(a10 + e10))
V.ok([int(r_) for r_ in q["refusees"]] == [a10 - e10, chiffres_sans_retenue(a10, e10, "+")] and "de moins" in q["enonce"]
     and cmp_ok("g5_corrige", a10 + e10, a10, "grand"),
     f"g5 : {a10} + {e10} = {a10 + e10} ; refusées : {a10 - e10} (« de moins » soustrait), {chiffres_sans_retenue(a10, e10, '+')} (retenue oubliée)")

V.ok(sum(q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf") == 2
     and sum(not q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf") == 2, "vrai-faux : 2 vrais et 2 faux")

# ================================================================ données
V.titre("Données")
DON = [r"$236$ poules et $418$ canards", r"$1\,340$ membres, dont $585$ enfants", r"$612$ filles et $286$ garçons",
       r"$530$ places, dont $148$ prises", r"$805$ élèves", r"$1\,420$ personnes, dont $685$ enfants", r"$147$ images",
       r"$560$ billes", r"$635$ km", r"$624$ élèves", r"$236$ m, soit $58$ m de moins"]
DEJA = ["450 + 750 = 1 200", "1 250 − 480 = 770", "1 500 − 620 = 880", "900 − 365 = 535", "1 038 + 275 = 1 313",
        "455 + 185 = 640", "600 − 430 = 170", "650 − 80 = 570", "400 − 150 = 250"]
controle_donnees(DON, DEJA, "450 + 750, 1 250 − 480, 1 500 − 620, 900 − 365, 1 038 + 275, 455 + 185, 600 − 430, 650 − 80, 400 − 150")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
