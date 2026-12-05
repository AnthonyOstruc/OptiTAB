# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Multiplier en colonnes par un chiffre » (CE2, notion 344).

chaque produit refait, chaque retenue recalculée rang par rang (multiplier, puis ajouter la retenue) ;
pièges recalculés (retenue ajoutée avant de multiplier, retenues oubliées, millier oublié, dernière retenue oubliée).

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
# ---------------------------------------------------------------- outils propres au quiz 344
scan_relations(40)
TB = FM.TABLEAUX
FO = FM.FORMES


def produit(f_):
    a_, b_ = f_.split(r"\times")
    return entier(a_), entier(b_)


def rangs_mul(a_, m_):
    """Calcul rang par rang : [(chiffre, chiffre × m, retenue reçue, total, chiffre écrit, retenue donnée)]."""
    out, c_ = [], 0
    n_ = len(str(a_))
    for r_ in range(n_):
        d_ = a_ // 10 ** r_ % 10
        t_ = d_ * m_ + c_
        out.append((d_, d_ * m_, c_, t_, t_ if r_ == n_ - 1 else t_ % 10, t_ // 10))
        c_ = t_ // 10
    return out


def ret_attendues(a_, m_):
    return {r_ + 1: l_[5] for r_, l_ in enumerate(rangs_mul(a_, m_)) if l_[5] and r_ + 1 < len(str(a_))}


def pose_ok(nom, a_, m_, k=0):
    p_ = FO[nom]["poses"][k]
    ecrit = int("".join(str(l_[4]) for l_ in reversed(rangs_mul(a_, m_))))
    return p_["termes"] == [a_, m_] and p_["resultat"] == a_ * m_ == ecrit and p_["retenues"] == ret_attendues(a_, m_) and p_["signe"] == r"\times"


poses = [(n_, p_) for n_, d_ in FO.items() for p_ in d_.get("poses", [])]
V.ok(len(poses) == 12 and all(p_["resultat"] == p_["termes"][0] * p_["termes"][1] and p_["retenues"] == ret_attendues(*p_["termes"]) for _n, p_ in poses),
     f"les {len(poses)} multiplications posées : produit refait rang par rang (multiplier, puis ajouter la retenue), retenues recalculées")


def sans_retenue(a_, m_):
    """Piège : on écrit le chiffre des unités de chaque produit partiel, sans jamais retenir."""
    return int("".join(str(a_ // 10 ** r_ % 10 * m_ % 10) for r_ in reversed(range(len(str(a_))))))


def millier_oublie(a_, m_):
    return a_ * m_ % 10 ** len(str(a_))


# ================================================================ quiz 1
V.titre("Quiz 1 : poser et retenir")
q = Q["w1"]
t1 = nombres(q["enonce"])
V.cle(q, [val(formules(c_)[0]) == sum(t1) for c_ in q["choix"]])
V.ok(len(set(t1)) == 1 and pose_ok("w1_corrige", t1[0], len(t1)) and not ret_attendues(t1[0], len(t1)),
     f"w1 : {' + '.join(map(str, t1))} = {t1[0]} × {len(t1)} = {sum(t1)} ; pièges × 2, + 3, × 4 ; posée sans retenue")

q = Q["w2"]
a2, m2 = produit(formules(q["enonce"])[0])
V.vf(q, "unités" in q["enonce"] and "commence par les unités" in q["enonce"])
V.ok(pose_ok("w2_corrige", a2, m2) and FO["w2_corrige"]["poses"][0]["termes"][1] < 10, f"w2 : {a2} × {m2} = {a2 * m2}, facteur à un chiffre sous les unités")

q = Q["w3"]
P3 = [produit(formules(g_)[0]) for g_ in q["gauche"]]
app = [[a_ * b_ == entier(d_) for d_ in q["droite"]] for a_, b_ in P3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and all(pose_ok("w3_corrige", a_, b_, k) for k, (a_, b_) in enumerate(P3))
     and all(ret_attendues(a_, b_) for a_, b_ in P3) and all(sans_retenue(a_, b_) != a_ * b_ for a_, b_ in P3),
     f"w3 : {[a_ * b_ for a_, b_ in P3]} ; chaque produit a au moins une retenue ; appariement unique")
V.ok(sans_retenue(119, 6) == 664, "w3 : erreur fréquente recalculée : 119 × 6 sans retenue donne 664")

q = Q["w4"]
f4 = formules(q["enonce"])
a4, m4 = produit(f4[0])
l4 = rangs_mul(a4, m4)
r4 = entier(f4[1])
V.vf(q, val(f4[2].split("=")[0]) == l4[1][3])
V.ok(r4 == l4[0][5] and relation(f4[2]) and val(f4[2].split("=")[0]) == (l4[1][0] + r4) * m4 and l4[1][3] == l4[1][1] + r4
     and pose_ok("w4_corrige", a4, m4),
     f"w4 : dizaines {l4[1][0]} × {m4} + {r4} = {l4[1][3]} ; Sam : ({l4[1][0]} + {r4}) × {m4} = {(l4[1][0] + r4) * m4} ; {a4} × {m4} = {a4 * m4}")

q = Q["w5"]
a5, m5 = produit(formules(q["enonce"])[0])
l5 = rangs_mul(a5, m5)
c5 = q["choix"]
f51 = formules(c5[1])[0]
V.cle(q, [nombres(c5[0]) == [l5[0][4], l5[0][5]], relation(f51) and val(f51.split("=")[0]) == l5[1][3] and nombres(f51)[:3] == [l5[1][0], m5, l5[1][2]],
          entier(c5[2]) == a5 * m5, entier(c5[3]) == a5 * m5, entier(c5[4]) == l5[1][4]])
V.ok(entier(c5[3]) == sans_retenue(a5, m5) and entier(c5[4]) == l5[1][3] and pose_ok("w5_corrige", a5, m5),
     f"w5 : {a5} × {m5} = {a5 * m5} ; pièges : sans retenue {sans_retenue(a5, m5)}, {l5[1][3]} écrit en entier aux dizaines")

# ================================================================ quiz 2
V.titre("Quiz 2 : zéros, milliers et vérification")
q = Q["x1"]
f6 = formules(q["enonce"])[0]
a6, m6 = produit(f6.split("=")[0])
V.vf(q, relation(f6))
V.ok("0" in str(a6) and ret_attendues(a6, m6).get(1) and pose_ok("x1_corrige", a6, m6) and a6 * m6 - ret_attendues(a6, m6)[1] * 10 == 905,
     f"x1 : {a6} × {m6} = {a6 * m6} ; le zéro des dizaines reçoit la retenue ; sans elle : 905")

q = Q["x2"]
a7, m7 = produit(formules(q["enonce"])[0])
C7 = [entier(c_) for c_ in q["choix"]]
V.cle(q, [c_ == a7 * m7 for c_ in C7])
V.ok(sorted(C7) == sorted([a7 * m7, millier_oublie(a7, m7), a7 * m7 - 200, int("".join(str(a7 // 10 ** r_ % 10 * m7) for r_ in reversed(range(3))))])
     and a7 * m7 >= 1000 and pose_ok("x2_corrige", a7, m7),
     f"x2 : {a7} × {m7} = {a7 * m7} ; pièges : millier oublié {millier_oublie(a7, m7)}, retenue oubliée {a7 * m7 - 200}, produits partiels juxtaposés")

q = Q["x3"]
a8, m8 = produit(formules(q["enonce"])[0])
E8 = q["etapes"]
parts8 = [entier(x_) for x_ in E8[0].strip("$").split("=")[1].split("+")]
V.ok(relation(E8[0].strip("$")) and parts8 == [a8 // 100 * 100, a8 // 10 % 10 * 10, a8 % 10]
     and val(E8[1].strip("$")) == val(E8[2].strip("$")) == entier(E8[3]) == a8 * m8
     and nombres(E8[1]) == [x_ for p_ in parts8 for x_ in (p_, m8)] and nombres(E8[2]) == [p_ * m8 for p_ in parts8]
     and FO["x3_corrige"]["rangs"] == [(p_, m8) for p_ in parts8] and [entier(l_[2]) for l_ in TB["x3_corrige"][1:]] == [p_ * m8 for p_ in parts8] + [a8 * m8],
     f"x3 : {a8} = {' + '.join(map(str, parts8))} ; {' + '.join(str(p_ * m8) for p_ in parts8)} = {a8 * m8} ; étapes enchaînées")

q = Q["x4"]
a9, m9 = produit(formules(q["enonce"])[0])
dit9 = nombres(q["enonce"])[-1]
V.vf(q, dit9 == a9 * m9)
V.ok(dit9 == a9 * m9 - 100 * ret_attendues(a9, m9)[2] and 600 <= dit9 <= 900 and pose_ok("x4_corrige", a9, m9),
     f"x4 : {a9} × {m9} = {a9 * m9} ; Tom oublie la retenue des centaines : {dit9} (encadrement 600-900 insuffisant)")

q = Q["x5"]
b10, n10 = nombres(q["enonce"])[:2]
V.saisies(q, sp.Integer(b10 * n10))
V.ok([int(r_) for r_ in q["refusees"]] == [sans_retenue(n10, b10), millier_oublie(n10, b10)] and pose_ok("x5_corrige", n10, b10)
     and FO["x5_enonce"] == {"boites": [n10] * b10} and 100 * b10 <= n10 * b10 <= 200 * b10,
     f"x5 : {n10} × {b10} = {n10 * b10} ; refusées : sans retenue {sans_retenue(n10, b10)}, millier oublié {millier_oublie(n10, b10)}")

# ================================================================ données
V.titre("Données")
interdits_enonces({"x5_enonce": ["1155", "1 155", "725", "155"]})
DON = [r"$132 + 132 + 132$", r"$243 \times 2$", r"$127 \times 3$", r"$154 \times 5$", r"$238 \times 2$", r"$119 \times 6$", r"$147 \times 3$",
       r"$268 \times 3$", r"$305 \times 3$", r"$452 \times 4$", r"$258 \times 3$", r"$236 \times 3$", r"$7$ boîtes de $165$ perles"]
DEJA = ["246 × 3", "214 × 4", "158 × 3", "325 × 4", "209 × 4", "406 × 3", "312 × 3"]
controle_donnees(DON, DEJA, "246 × 3, 214 × 4, 158 × 3, 325 × 4, 209 × 4, 406 × 3, 312 × 3")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
