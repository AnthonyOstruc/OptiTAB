# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Multiplier en colonnes par deux chiffres » (CE2, notion 345).

chaque ligne refaite, chaque somme refaite, encadrements recalculés ;
pièges recalculés (chiffre des dizaines pris pour des unités, 0 oublié, une seule ligne, bornes non multipliées).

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
# ---------------------------------------------------------------- outils propres au quiz 345
scan_relations(40)
TB = FM.TABLEAUX
FO = FM.FORMES


def produit(f_):
    a_, b_ = f_.split(r"\times")
    return entier(a_), entier(b_)


def lignes2(a_, b_):
    return [a_ * (b_ % 10), a_ * (b_ // 10 * 10)]


def pose2_ok(nom, a_, b_):
    p_ = FO[nom]["poses2"][0]
    return p_ == {"termes": [a_, b_], "lignes": lignes2(a_, b_), "total": a_ * b_} and sum(lignes2(a_, b_)) == a_ * b_


poses = [p_ for d_ in FO.values() for p_ in d_.get("poses2", [])]
V.ok(len(poses) == 7 and all(p_["lignes"] == lignes2(*p_["termes"]) and p_["total"] == p_["termes"][0] * p_["termes"][1] == sum(p_["lignes"])
                             and p_["lignes"][1] % 10 == 0 for p_ in poses),
     f"les {len(poses)} multiplications posées : ligne des unités, ligne des dizaines (terminée par 0), somme = produit")

# ================================================================ quiz 1
V.titre("Quiz 1 : les deux lignes")
q = Q["y1"]
a1, b1 = produit(formules(q["enonce"])[0])
V.cle(q, [val(formules(c_)[0]) == a1 * b1 for c_ in q["choix"]])
V.ok([val(formules(c_)[0]) for c_ in q["choix"][1:]] == [a1 * 1 + a1 * 2, a1 * 2 + 10, (a1 + 2) * 10]
     and FO["y1_corrige"]["arbre"] == {"nombre": a1, "facteur": b1, "parties": [b1 % 10, b1 // 10 * 10], "produits": lignes2(a1, b1), "total": a1 * b1},
     f"y1 : {a1} × {b1} = {a1} × 2 + {a1} × 10 = {a1 * b1} ; pièges : le 1 lu comme une unité, 10 ajouté, mauvais groupement")

q = Q["y2"]
f2 = formules(q["enonce"])
a2, b2 = produit(f2[0])
V.vf(q, relation(f2[1]) and produit(f2[1].split("=")[0]) == (a2, b2 % 10))
V.ok(pose2_ok("y2_corrige", a2, b2), f"y2 : {a2} × {b2} : ligne des unités {a2} × {b2 % 10} = {a2 * (b2 % 10)}, total {a2 * b2}")

q = Q["y3"]
P3 = [produit(formules(g_)[0]) for g_ in q["gauche"]]
app = [[a_ * (b_ // 10 * 10) == entier(d_) for d_ in q["droite"]] for a_, b_ in P3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1
     and all(nombres(l_[1]) == [b_ // 10, b_ // 10 * 10] and relation(formules(l_[2])[0]) and val(formules(l_[2])[0].split("=")[1]) == a_ * (b_ // 10 * 10)
             for l_, (a_, b_) in zip(TB["y3_corrige"][1:], P3)),
     f"y3 : lignes des dizaines {[a_ * (b_ // 10 * 10) for a_, b_ in P3]} ; chiffres échangés (13/31, 23/32) : appariement unique")

q = Q["y4"]
a4, b4 = produit(formules(q["enonce"])[0])
dit4 = entier(formules(q["enonce"])[1])
V.vf(q, dit4 == lignes2(a4, b4)[1])
V.ok(dit4 == a4 * (b4 // 10) and pose2_ok("y4_corrige", a4, b4), f"y4 : ligne des dizaines {lignes2(a4, b4)[1]} ; Inès écrit {dit4} (0 oublié) ; {a4} × {b4} = {a4 * b4}")

q = Q["y5"]
a5, b5 = produit(formules(q["enonce"])[0])
L5 = lignes2(a5, b5)
c5 = q["choix"]
f51 = formules(c5[1])[0]
V.cle(q, [entier(c5[0]) == L5[0], relation(f51) and val(f51.split("=")[1]) == L5[1], "repart sans les retenues" in c5[2],
          entier(c5[3]) == L5[1], entier(c5[4]) == a5 * b5])
V.ok(entier(c5[3]) == L5[1] // 10 and entier(c5[4]) == L5[0] + L5[1] // 10 and pose2_ok("y5_corrige", a5, b5),
     f"y5 : {L5[0]} + {L5[1]} = {a5 * b5} ; pièges : 0 oublié ({L5[1] // 10}), somme fausse {L5[0] + L5[1] // 10}")

# ================================================================ quiz 2
V.titre("Quiz 2 : additionner, vérifier, résoudre")
q = Q["z1"]
f6 = formules(q["enonce"])[0]
a6, b6 = produit(f6.split("=")[0])
V.vf(q, relation(f6) and nombres(f6)[2:4] == lignes2(a6, b6))
V.ok(pose2_ok("z1_corrige", a6, b6), f"z1 : {a6} × {b6} = {' + '.join(map(str, lignes2(a6, b6)))} = {a6 * b6}")

q = Q["z2"]
a7, b7 = produit(formules(q["enonce"])[0])
lo7, hi7 = a7 * (b7 // 10 * 10), a7 * (b7 // 10 * 10 + 10)
B7 = [nombres(c_) for c_ in q["choix"]]
V.cle(q, [b_ == [lo7, hi7] for b_ in B7])
V.ok([b_[0] <= a7 * b7 <= b_[1] for b_ in B7] == [b_ == [lo7, hi7] for b_ in B7]
     and sorted(map(tuple, B7)) == sorted([(lo7, hi7), (lo7 // 10, hi7 // 10), (hi7, hi7 + a7 * 10), (400, 500)])
     and FO["z2_corrige"] == {"bornes": (lo7, hi7), "point": a7 * b7},
     f"z2 : {lo7} < {a7} × {b7} = {a7 * b7} < {hi7} ; seul ce choix contient le produit")

q = Q["z3"]
a8, b8 = produit(formules(q["enonce"])[0])
E8 = q["etapes"]
F8 = [formules(e_)[0] for e_ in E8[:3]]
L8 = lignes2(a8, b8)
V.ok(all(relation(f_) for f_ in F8) and produit(F8[0].split("=")[0]) == (a8, b8 % 10) and produit(F8[1].split("=")[0]) == (a8, b8 // 10 * 10)
     and nombres(F8[2]) == L8 + [a8 * b8] and nombres(E8[3]) == [lo_ for lo_ in (a8 * 20, a8 * 30)] and a8 * 20 <= a8 * b8 <= a8 * 30
     and pose2_ok("z3_corrige", a8, b8),
     f"z3 : {L8[0]} + {L8[1]} = {a8 * b8}, entre {a8 * 20} et {a8 * 30} ; étapes enchaînées")

q = Q["z4"]
a9, b9 = produit(formules(q["enonce"])[0])
l9, m9, dit9 = nombres(q["enonce"])[2:5]
V.vf(q, dit9 == a9 * b9)
V.ok(l9 == lignes2(a9, b9)[0] and m9 == lignes2(a9, b9)[1] // 10 and dit9 == l9 + m9 and pose2_ok("z4_corrige", a9, b9),
     f"z4 : {a9} × {b9} = {a9 * b9} ; Noé : {l9} + {m9} = {dit9} (ligne des dizaines sans son 0)")

q = Q["z5"]
r10, s10 = nombres(q["enonce"])[:2]
L10 = lignes2(s10, r10)
V.saisies(q, sp.Integer(r10 * s10))
V.ok([int(x_) for x_ in q["refusees"]] == [L10[0] + L10[1] // 10, L10[0]] and pose2_ok("z5_corrige", s10, r10),
     f"z5 : {s10} × {r10} = {L10[0]} + {L10[1]} = {r10 * s10} ; refusées : 0 oublié, une seule ligne")

# ================================================================ données
V.titre("Données")
DON = [r"$143 \times 12$", r"$312 \times 23$", r"$13 \times 23$", r"$13 \times 32$", r"$31 \times 32$", r"$31 \times 23$", r"$32 \times 14$",
       r"$127 \times 35$", r"$23 \times 21$", r"$53 \times 18$", r"$203 \times 24$", r"$62 \times 13$", r"$24$ rangées de $37$ sièges"]
DEJA = ["234 × 16", "234 × 6", "215 × 30", "36 × 14", "125 × 24", "213 × 12", "52 × 13"]
controle_donnees(DON, DEJA, "234 × 16, 234 × 6, 215 × 30, 36 × 14, 125 × 24, 213 × 12, 52 × 13")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
