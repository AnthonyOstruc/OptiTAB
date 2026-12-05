# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Organiser deux étapes additives » (CE2, notion 348).

chaque étape refaite, résultat intermédiaire et final distingués, schémas relus (largeurs proportionnelles, écart et total recalculés) ;
pièges recalculés : s'arrêter au résultat intermédiaire, comparaison lue à l'envers, ordre des actions oublié, une seule coupe retirée.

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
# ---------------------------------------------------------------- outils propres au quiz 348
scan_relations(40)
TB = FM.TABLEAUX
FO = FM.FORMES


def ct_ok(nom, a_, b_):
    """Comparaison puis total : valeurs, écart, total, largeurs proportionnelles (la plus grande = toute la barre)."""
    d_ = FO[nom]
    L_ = d_["L"]
    g_ = max(a_, b_)
    return (d_["valeurs"] == [a_, b_] and d_["ecart"] == abs(a_ - b_) and d_["total"] == a_ + b_
            and all(abs(w_ - v_ * L_ / g_) < 1e-3 for w_, v_ in zip(d_["largeurs"], (a_, b_))))


def ch_ok(nom, depart, ops):
    d_ = FO[nom]
    return d_["ops"] == list(ops) and d_["valeurs"] == [depart, depart + ops[0], depart + ops[0] + ops[1]]


V.ok(len([d_ for d_ in FO.values() if "total" in d_]) == 6 and len([d_ for d_ in FO.values() if "ops" in d_]) == 3,
     "6 schémas « comparer puis réunir » et 3 chaînes d'actions successives")

# ================================================================ quiz 1
V.titre("Quiz 1 : comparer puis réunir")
q = Q["h1"]
a1, e1 = nombres(q["enonce"])[:2]
V.cle(q, ["de Max" in c_ for c_ in q["choix"]])
V.ok(ct_ok("h1_corrige", a1, a1 + e1) and "de plus" in q["enonce"],
     f"h1 : étape 1 {a1} + {e1} = {a1 + e1} (Max) ; étape 2 {a1} + {a1 + e1} = {2 * a1 + e1}")

q = Q["h2"]
a2, e2, b2, t2 = nombres(q["enonce"])[:4]
V.vf(q, b2 == a2 + e2 and t2 == a2 + b2)
V.ok(ct_ok("h2_corrige", a2, a2 + e2), f"h2 : {a2} + {e2} = {a2 + e2} ; {a2} + {a2 + e2} = {2 * a2 + e2}")

q = Q["h3"]
A3 = nombres(q["enonce"])[0]


def rep3(g_):
    e_ = nombres(g_)[0]
    bob = A3 + e_ if "de plus" in g_ else A3 - e_
    return bob if "pour Bob" in g_ else A3 + bob


R3 = [rep3(g_) for g_ in q["gauche"]]
app = [[r_ == entier(d_) for d_ in q["droite"]] for r_ in R3]
lig = TB["h3_corrige"]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and len(set(R3)) == 4
     and all(relation(c_.strip("$")) for l_ in lig[1:] for c_ in l_[1:])
     and [val(l_[1].strip("$").split("=")[0]) for l_ in lig[1:]] == [R3[2], R3[3]]
     and [val(l_[2].strip("$").split("=")[0]) for l_ in lig[1:]] == [R3[0], R3[1]],
     f"h3 : {R3} ; étape 1 (Bob) et étape 2 (à eux deux) distinguées ; tableau recalculé ; appariement unique")

q = Q["h4"]
a4, e4 = nombres(q["enonce"])[:2]
f4 = formules(q["enonce"])
dit4 = nombres(q["enonce"])[-1]
V.vf(q, dit4 == a4 + (a4 + e4))
V.ok(relation(f4[2]) and val(f4[2].split("=")[0]) == a4 + e4 == dit4 and ct_ok("h4_corrige", a4, a4 + e4),
     f"h4 : Nina s'arrête à l'étape 1 ({a4 + e4}) ; à eux deux : {2 * a4 + e4}")

q = Q["h5"]
a5, e5 = nombres(q["enonce"])[:2]
b5 = a5 - e5


def juste5(c_):
    f_ = formules(c_)
    if "vérifie" in c_:
        return relation(f_[0]) and val(f_[0].split("=")[0]) == b5
    if "Tim a" in c_:
        return relation(f_[0]) and val(f_[0].split("=")[0]) == b5
    if len(f_) == 1 and not relation(f_[0]):
        return entier(f_[0]) == a5 + b5
    return relation(f_[0]) and val(f_[0].split("=")[0]) == a5 + b5


V.cle(q, [juste5(c_) for c_ in q["choix"]])
V.ok("de moins" in q["enonce"] and ct_ok("h5_corrige", a5, b5)
     and any(val(formules(c_)[0].split("=")[0]) == a5 + e5 for c_ in q["choix"] if "Tim a" in c_)
     and any(formules(c_) == [str(b5)] for c_ in q["choix"]),
     f"h5 : Tim {a5} - {e5} = {b5} ; ensemble {a5 + b5} ; pièges : écart ajouté ({a5 + e5}), étape 1 prise pour le total ({b5})")

# ================================================================ quiz 2
V.titre("Quiz 2 : actions successives et vérification")
q = Q["k1"]
d6, c6, v6, r6 = nombres(q["enonce"])[:4]
V.vf(q, d6 + c6 - v6 == r6)
V.ok(v6 > d6 and ch_ok("k1_corrige", d6, [c6, -v6]), f"k1 : {d6} + {c6} = {d6 + c6}, puis {d6 + c6} - {v6} = {r6} ; la vente dépasse le départ")

q = Q["k2"]
G7, e7 = nombres(q["enonce"])[:2]
C7 = [entier(c_) for c_ in q["choix"]]
V.cle(q, [c_ == G7 + (G7 - e7) for c_ in C7])
V.ok(sorted(C7) == sorted([2 * G7 - e7, 2 * G7 + e7, G7 + e7, G7 - e7]) and ct_ok("k2_corrige", G7, G7 - e7),
     f"k2 : Léo {G7} - {e7} = {G7 - e7} ; ensemble {2 * G7 - e7} ; pièges : comparaison à l'envers ({G7 + e7}, {2 * G7 + e7}), étape 1 seule")

q = Q["k3"]
d8, a8, u8 = nombres(q["enonce"])[:3]
E8 = q["etapes"]
f81, f82 = formules(E8[1])[0], formules(E8[2])[0]
V.ok(not nombres(E8[0]) and relation(f81) and val(f81.split("=")[0]) == d8 + a8 and relation(f82)
     and val(f82.split("=")[0]) == d8 + a8 - u8 and nombres(E8[3]) == [d8 + a8 - u8] and ch_ok("k3_corrige", d8, [a8, -u8]),
     f"k3 : {d8} + {a8} = {d8 + a8}, puis - {u8} = {d8 + a8 - u8} ; étapes enchaînées dans l'ordre")

q = Q["k4"]
a9, e9, dit9 = nombres(q["enonce"])[:3]
V.vf(q, dit9 == a9 + (a9 + e9))
V.ok(dit9 == a9 + (a9 - e9) and "de moins" in q["enonce"] and ct_ok("k4_corrige", a9, a9 + e9),
     f"k4 : Maé {a9} + {e9} = {a9 + e9} ; ensemble {2 * a9 + e9} ; {dit9} = comparaison lue à l'envers")

q = Q["k5"]
L10, c10, c11 = nombres(q["enonce"])[:3]
V.saisies(q, sp.Integer(L10 - c10 - c11))
V.ok([int(r_) for r_ in q["refusees"]] == [L10 - c10, c10 + c11] and ch_ok("k5_corrige", L10, [-c10, -c11]),
     f"k5 : {L10} - {c10} = {L10 - c10}, puis - {c11} = {L10 - c10 - c11} ; refusées : une seule coupe, les morceaux coupés")

V.ok(sum(q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf") == 2
     and sum(not q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf") == 2, "vrai-faux : 2 vrais et 2 faux")

# ================================================================ données
V.titre("Données")
DON = [r"$154$ perles", r"$213$ timbres", r"$179$ billes", r"$245$ cartes", r"$184$ images", r"$280$ croissants",
       r"$157$ cartes", r"$520$ litres", r"$136$ points", r"$760$ cm"]
DEJA = ["138 + 27 = 165", "64 + 18 = 82", "52 − 15 = 37", "680 + 145 = 825", "500 + 120 = 620", "35 − 12 = 23",
        "600 − 150 = 450", "95 − 12 = 83", "150 + 220 = 370"]
controle_donnees(DON, DEJA, "138 + 27, 64 + 18, 52 − 15, 680 + 145, 500 + 120, 35 − 12, 600 − 150, 95 − 12, 150 + 220")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
