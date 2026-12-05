# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Combiner les opérations » (CE2, notion 349).

chaque étape refaite, objets des dessins recomptés, monnaie et parts recalculées ;
pièges recalculés : additionner tous les nombres, oublier une sorte d'objets, partager une seule boîte, oublier un achat, multiplier ce qui ne se répète pas, ajout « dans chaque » compté une seule fois.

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
# ---------------------------------------------------------------- outils propres au quiz 349
scan_relations(40)
TB = FM.TABLEAUX
FO = FM.FORMES

# ================================================================ quiz 1
V.titre("Quiz 1 : groupes et kits")
q = Q["m1"]
g1, t1, g2, t2 = nombres(q["enonce"])[:4]
tot1 = g1 * t1 + g2 * t2
C1 = [entier(c_) for c_ in q["choix"]]
V.cle(q, [c_ == tot1 for c_ in C1])
V.ok(sorted(C1) == sorted([tot1, g1 + t1 + g2 + t2, g1 * t1, (g1 + g2) * (t1 + t2)]) and len(set(C1)) == 4
     and FO["m1_corrige"] == {"branches": [(g1, t1), (g2, t2)], "produits": [g1 * t1, g2 * t2], "total": tot1},
     f"m1 : {g1} × {t1} + {g2} × {t2} = {tot1} ; pièges : tous les nombres additionnés, une seule sorte, mélange des groupes")

q = Q["m2"]
r1, n1, r2, n2, dit2 = nombres(q["enonce"])[:5]
V.vf(q, r1 * n1 + r2 * n2 == dit2)
V.ok(FO["m2_corrige"] == {"blocs": [(r1, n1), (r2, n2)]}, f"m2 : {r1} × {n1} + {r2} × {n2} = {r1 * n1 + r2 * n2} ; sièges dessinés bloc par bloc")

q = Q["m3"]
P3 = [nombres(g_)[:3] for g_ in q["gauche"]]
R3 = [n_ * (a_ + b_) for n_, a_, b_ in P3]
app = [[r_ == entier(d_) for d_ in q["droite"]] for r_ in R3]
lig = TB["m3_corrige"][1:]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1
     and all(nombres(l_[0]) == [n_] and relation(l_[1].strip("$")) and val(l_[1].strip("$").split("=")[0]) == a_ + b_
             and relation(l_[2].strip("$")) and val(l_[2].strip("$").split("=")[0]) == n_ * (a_ + b_)
             for l_, (n_, a_, b_) in zip(lig, P3)),
     f"m3 : {R3} ; un lot compté puis répété ; tableau recalculé ; appariement unique")

q = Q["m4"]
a4, b4, k4 = nombres(q["enonce"])[:3]
dit4 = nombres(q["enonce"])[-1]
V.vf(q, dit4 == k4 * (a4 + b4))
V.ok(dit4 == k4 * a4 + b4 and all(relation(f_) for f_ in formules(q["enonce"]) if "=" in f_)
     and FO["m4_corrige"] == {"kits": k4, "par_kit": (a4, b4)},
     f"m4 : {k4} × ({a4} + {b4}) = {k4 * (a4 + b4)} ; Léo n'ajoute les {b4} pinceaux qu'une fois ({dit4})")

q = Q["m5"]
k5, a5, b5 = nombres(q["enonce"])[:3]
T5 = k5 * (a5 + b5)


def juste5(c_):
    f_ = formules(c_)
    rel = [x_ for x_ in f_ if relation(x_) is not None]
    if c_.startswith("Une boîte"):
        return relation(rel[0]) and val(rel[0].split("=")[1]) == a5 + b5
    if rel:
        return all(relation(x_) for x_ in rel) and val(rel[-1].split("=")[-1]) == T5
    return entier(f_[-1]) == T5


V.cle(q, [juste5(c_) for c_ in q["choix"]])
V.ok(any(formules(c_)[-1] == str(k5 * a5) for c_ in q["choix"]) and FO["m5_corrige"] == {"kits": k5, "par_kit": (a5, b5)},
     f"m5 : {k5} × ({a5} + {b5}) = {T5} = {k5 * a5} + {k5 * b5} ; pièges : nombres additionnés, une sorte oubliée ({k5 * a5})")

# ================================================================ quiz 2
V.titre("Quiz 2 : monnaie, partages et ordre")
q = Q["n1"]
k6, p6, b6, r6 = nombres(q["enonce"])[:4]
V.vf(q, r6 == b6 - k6 * p6)
d6 = FO["n1_corrige"]
V.ok(d6["billet"] == b6 and d6["parties"] == [k6 * p6, b6 - k6 * p6], f"n1 : {b6} - {k6} × {p6} = {b6 - k6 * p6} € rendus ; billet partagé en achats et monnaie")

q = Q["n2"]
s7, t7, e7 = nombres(q["enonce"])[:3]
C7 = [entier(c_) for c_ in q["choix"]]
V.cle(q, [c_ == s7 * t7 // e7 for c_ in C7])
V.ok(s7 * t7 % e7 == 0 and t7 % e7 == 0 and sorted(C7) == sorted([s7 * t7 // e7, t7 // e7, s7 * t7, s7 + t7 + e7])
     and FO["n2_corrige"] == {"groupes": [s7 * t7 // e7] * e7},
     f"n2 : {s7} × {t7} = {s7 * t7}, puis ÷ {e7} = {s7 * t7 // e7} ; pièges : un seul sachet partagé, rien partagé, tout additionné")

q = Q["n3"]
d8, r8, a8, e8 = nombres(q["enonce"])[:4]
E8 = q["etapes"]
F8 = [formules(e_)[-1] for e_ in E8]
V.ok(all(relation(f_) for f_ in F8)
     and [val(f_.split("=")[0]) for f_ in F8[:3]] == [d8 + r8, d8 + r8 - a8, Fr(d8 + r8 - a8, e8)]
     and (d8 + r8 - a8) % e8 == 0 and nombres(E8[3])[0] == (d8 + r8 - a8) // e8
     and FO["n3_corrige"] == {"valeurs": [d8, d8 + r8, d8 + r8 - a8, (d8 + r8 - a8) // e8], "ops": [("+", r8), ("-", a8), (":", e8)]},
     f"n3 : {d8} + {r8} = {d8 + r8} ; - {a8} = {d8 + r8 - a8} ; ÷ {e8} = {(d8 + r8 - a8) // e8} ; réunir, retirer, partager")

q = Q["n4"]
t9, e9, a9, c9, dit9 = nombres(q["enonce"])[:5]
V.vf(q, c9 == t9 // e9 + a9 and dit9 == t9 + e9 * a9)
V.ok(t9 % e9 == 0 and c9 == t9 // e9 + a9 and dit9 == t9 + a9 and FO["n4_corrige"] == {"kits": e9, "par_kit": (t9 // e9, a9)},
     f"n4 : {t9} ÷ {e9} + {a9} = {c9} par enfant (juste) ; en tout {t9 + e9 * a9}, pas {dit9} (ajout compté une fois)")

q = Q["n5"]
k10, p10, t10, b10 = nombres(q["enonce"])[:4]
V.saisies(q, sp.Integer(b10 - (k10 * p10 + t10)))
d10 = FO["n5_corrige"]
V.ok([int(r_) for r_ in q["refusees"]] == [b10 - k10 * p10, b10 - k10 * (p10 + t10)]
     and d10["billet"] == b10 and d10["parties"] == [k10 * p10, t10, b10 - k10 * p10 - t10],
     f"n5 : {b10} - ({k10} × {p10} + {t10}) = {b10 - k10 * p10 - t10} ; refusées : trousse oubliée, trousse multipliée")

V.ok(all(abs(sum(d_["largeurs"]) - d_["L"]) < 1e-3 and all(abs(w_ - p_ * d_["L"] / d_["billet"]) < 1e-3 for w_, p_ in zip(d_["largeurs"], d_["parties"]))
         for d_ in (FO["n1_corrige"], FO["n5_corrige"])), "billets : morceaux proportionnels aux sommes, ensemble = le billet")
V.ok(sum(q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf") == 2
     and sum(not q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf") == 2, "vrai-faux : 2 vrais et 2 faux")

# ================================================================ données
V.titre("Données")
DON = [r"$3$ bouquets de $7$ roses", r"$5$ rangées de $4$ sièges", r"$3$ colliers de $6$ perles", r"$5$ feutres et $2$ pinceaux",
       r"$9$ biscuits au chocolat", r"$3$ classeurs à $6$ €", r"$5$ sachets de $8$ bonbons", r"$25$ balles",
       r"$24$ billes entre $4$ enfants", r"$4$ cahiers à $2$ €"]
DEJA = ["2 × 7 = 14", "3 × 5 = 15", "3 × 8 = 24", "5 + 2 = 7", "4 + 3 = 7", "5 × 7 = 35", "45 − 9 = 36", "4 × 6 = 24", "2 × 9 = 18"]
controle_donnees(DON, DEJA, "2 × 7, 3 × 5, 3 × 8, 5 + 2, 4 + 3, 5 × 7, 45 − 9, 4 × 6, 2 × 9")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
