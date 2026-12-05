# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Multiplier par 4 et par 8 » (CE2, notion 343).

chaque chaîne de doubles refaite, nombre de doubles compté, produits recalculés, vérification par décomposition refaite ;
pièges recalculés (un double de moins, nombre de départ ajouté, dizaines oubliées, double de trop).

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
# ---------------------------------------------------------------- outils propres au quiz 343
scan_relations(40)
TB = FM.TABLEAUX
FO = FM.FORMES


def produit(f_):
    a_, b_ = f_.split(r"\times")
    return entier(a_), entier(b_)


def doubles(n_, k):
    return [n_ * 2 ** i for i in range(k + 1)]


def chaine_ok(nom, n_, m_):
    k = {2: 1, 4: 2, 8: 3}[m_]
    return FO[nom]["chaine"] == doubles(n_, k)


chaines = {n_: d_["chaine"] for n_, d_ in FO.items() if "chaine" in d_}
V.ok(len(chaines) == 8 and all(all(b_ == 2 * a_ for a_, b_ in zip(c_, c_[1:])) for c_ in chaines.values()),
     f"les {len(chaines)} chaînes : chaque case est le double de la précédente (et « × 2 » sur chaque flèche)")

# ================================================================ quiz 1
V.titre("Quiz 1 : doubler pour multiplier par 4")
q = Q["u1"]
n1, a1, b1, c1 = nombres(q["enonce"])[:4]
V.cle(q, [entier(c_) * n1 == c1 for c_ in q["choix"]])
V.ok([n1, a1, b1, c1] == [n1, n1, 2 * n1, 4 * n1] and FO["u1_corrige"] == {"groupes": [1, 2, 4], "par_sachet": n1}
     and sorted(entier(c_) for c_ in q["choix"]) == [2, 3, 4, 8],
     f"u1 : {n1}, {2 * n1}, {4 * n1} : deux doubles = 4 fois ; pièges 2 (un par double), 3, 8 ; sachets 1, 2, 4 dessinés")

q = Q["u2"]
f2 = formules(q["enonce"])
n2 = nombres(q["enonce"])[-2]
V.vf(q, all(relation(f_) for f_ in f2[:3]) and [val(f_.split("=")[1]) for f_ in f2[:3]] == doubles(n2, 3)[1:]
     and "huit" in q["enonce"] and val(f2[-1]) == 8 * n2)
V.ok(chaine_ok("u2_corrige", n2, 8), f"u2 : {n2} → {doubles(n2, 3)} : trois doubles, 8 × {n2} = {8 * n2}")

q = Q["u3"]
P3 = [produit(formules(g_)[0]) for g_ in q["gauche"]]
app = [[a_ * b_ == entier(d_) for d_ in q["droite"]] for a_, b_ in P3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and all(b_ == 4 for _a, b_ in P3)
     and all(nombres(l_[1]) == doubles(a_, 2) and entier(l_[2]) == 4 * a_ for l_, (a_, _b) in zip(TB["u3_corrige"][1:], P3)),
     f"u3 : {[doubles(a_, 2) for a_, _b in P3]} ; appariement unique (le piège 84 = 42 × 2 est le résultat d'un autre produit)")

q = Q["u4"]
f4 = formules(q["enonce"])
n4, m4 = produit(f4[0])
dit4 = val(f4[2].split("=")[1])
V.vf(q, n4 * m4 == dit4)
V.ok(relation(f4[1]) and relation(f4[2]) and dit4 == 3 * n4 and chaine_ok("u4_corrige", n4, m4),
     f"u4 : {n4} × 4 = {4 * n4} ; Hugo : {2 * n4} + {n4} = {dit4}, seulement 3 fois")

q = Q["u5"]
n5, m5 = produit(formules(q["enonce"])[0])
c5 = q["choix"]
f50 = formules(c5[0])
V.cle(q, [relation(f50[0]) and val(f50[1]) == n5 * m5 and val(f50[0].split("=")[1]) == 2 * n5,
          entier(c5[1]) == n5 * m5, 2 * n5 > entier(c5[2]), entier(c5[3]) == n5 * m5, "trois" in c5[4] and m5 == 8])
V.ok(entier(c5[3]) == 3 * n5 and chaine_ok("u5_corrige", n5, m5), f"u5 : {n5} → {2 * n5} → {4 * n5} ; pièges : 3 fois ({3 * n5}), trois doubles")

# ================================================================ quiz 2
V.titre("Quiz 2 : par 8, contrôler et résoudre")
q = Q["v1"]
n6, m6 = produit(formules(q["enonce"])[0])
V.vf(q, [entier(f_) for f_ in formules(q["enonce"])[1:]] == doubles(n6, 3)[1:] and m6 == 8)
V.ok(chaine_ok("v1_corrige", n6, m6), f"v1 : {doubles(n6, 3)} : {n6} × 8 = {8 * n6}")

q = Q["v2"]
f7_ = formules(q["enonce"])
n7, m7 = produit(f7_[0])
deja7 = [entier(x_) for x_ in f7_[1:]]
C7 = q["choix"]


def complete(c_):
    """Le choix mène-t-il de la chaîne déjà écrite au produit n7 × 8 ?"""
    if "Rien" in c_:
        return deja7[-1] == n7 * m7
    if "deux fois" in c_:
        return deja7[-1] * 4 == n7 * m7
    f_ = formules(c_)
    return relation(f_[-1]) and val(f_[-1].split("=")[1]) == n7 * m7 and "Doubler" in c_


V.cle(q, [complete(c_) for c_ in C7])
V.ok(deja7 == doubles(n7, 2) and val(formules(C7[2])[-1].split("=")[1]) == 5 * n7 and chaine_ok("v2_corrige", n7, m7),
     f"v2 : Léa est à {deja7[-1]} = 4 × {n7} ; il manque un double : {n7 * m7} ; pièges : 5 fois ({5 * n7}), 16 fois")

q = Q["v3"]
n8, m8 = produit(formules(q["enonce"])[0])
E8 = q["etapes"]
fv = formules(E8[3])
V.ok([val(e_.strip("$").split("=")[0]) for e_ in E8[:3]] == [2 * x_ for x_ in doubles(n8, 2)]
     and all(relation(e_.strip("$")) for e_ in E8[:3]) and val(E8[2].strip("$").split("=")[1]) == n8 * m8
     and relation(fv[0].split("=")[0] + "=" + str(n8 * m8)) and nombres(fv[0])[:4] == [n8 // 10 * 10, m8, n8 % 10, m8] and entier(fv[1]) == n8 * m8
     and chaine_ok("v3_corrige", n8, m8),
     f"v3 : {doubles(n8, 3)} ; vérification ({n8 // 10 * 10} × 8) + ({n8 % 10} × 8) = {n8 * m8}")

q = Q["v4"]
f9 = formules(q["enonce"])
n9, m9 = produit(f9[1].split("=")[0])
V.vf(q, relation(f9[0]) and relation(f9[1]))
V.ok(relation(f9[0]) and produit(f9[0].split("=")[0]) == (n9 // 10, m9) and n9 % 10 == 0 and val(f9[1].split("=")[1]) * 10 == n9 * m9
     and chaine_ok("v4_corrige", n9, m9), f"v4 : {n9} × {m9} = {n9 // 10 * m9} dizaines = {n9 * m9} ; l'énoncé oublie les dizaines")

q = Q["v5"]
g10, n10 = nombres(q["enonce"])[:2]
V.saisies(q, sp.Integer(g10 * n10))
V.ok([int(r_) for r_ in q["refusees"]] == [4 * n10, g10 + n10] and chaine_ok("v5_corrige", n10, g10)
     and FO["v5_enonce"] == {"seaux": [n10] * g10} and (n10 // 10 * 10) * g10 + (n10 % 10) * g10 == g10 * n10,
     f"v5 : {n10} → {doubles(n10, 3)} : {g10} × {n10} = {g10 * n10} ; refusées : 4 seaux seulement, addition")

# ================================================================ données
V.titre("Données")
interdits_enonces({"v5_enonce": ["312", "156", "78"]})
DON = [r"Un sachet contient $7$ jetons", r"huit sachets de $4$ jetons", r"$21 \times 4$", r"$33 \times 4$", r"$38 \times 4$", r"$42 \times 4$",
       r"$31 \times 4$", r"$55 \times 4$", r"$41 \times 8$", r"$29 \times 8$", r"$57 \times 8$", r"$70 \times 4$", r"$8$ seaux de $39$ roses"]
DEJA = ["45 × 4", "16 × 4", "19 × 4", "27 × 8", "14 × 8", "15 × 8", "40 × 8"]
controle_donnees(DON, DEJA, "45 × 4, 16 × 4, 19 × 4, 27 × 8, 14 × 8, 15 × 8, 40 × 8")
controle_nombres(("56",), "56 = 7 × 8, fait de la table utilisé dans la vérification")

# ================================================================ figures
fin_figures()
V.fin()
