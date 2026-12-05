# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Tables, facteurs et multiples » (CE2, notion 339).

objets recomptés groupe par groupe, produits et facteurs manquants recalculés, méthodes refaites,
pièges recalculés (un objet au lieu d'un groupe, multiple et facteur inversés, zéro et un, double au lieu de moitié)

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
# ---------------------------------------------------------------- outils propres au quiz 339
scan_relations(40)
TB = FM.TABLEAUX
FO = FM.FORMES


def produit(f_):
    """« 4 \\times 6 » -> (4, 6)."""
    a_, b_ = f_.split(r"\times")
    return entier(a_), entier(b_)


# ================================================================ quiz 1
V.titre("Quiz 1 : groupes égaux et tables")
q = Q["m1"]
nr, nc = nombres(q["enonce"])[:2]


def evalue(c_):
    f_ = formules(c_)[0]
    return val(f_), f_


V.cle(q, [evalue(c_)[0] == nr * nc and r"\times" in c_ and sorted(produit(formules(c_)[0])) == sorted((nr, nc)) for c_ in q["choix"]])
V.ok(FO["m1_enonce"]["grille"] == FO["m1_corrige"]["grille"] == (nr, nc)
     and sorted(evalue(c_)[0] for c_ in q["choix"]) == sorted([nr * nc, nr + nc, 3 * nc, nr * 10]),
     f"m1 : {nr} rangées de {nc} œufs dessinées ({nr * nc}) ; pièges : {nr + nc} (somme), {3 * nc} (une rangée oubliée), {nr * 10}")

q = Q["m2"]
f2 = formules(q["enonce"])
termes2 = [entier(t_) for t_ in f2[0].split("+")]
a2, b2 = produit(f2[1])
V.vf(q, len(set(termes2)) == 1 and a2 == len(termes2) and b2 == termes2[0])
V.ok(FO["m2_corrige"]["paquets"] == [termes2[0]] * len(termes2), f"m2 : {len(termes2)} paquets de {termes2[0]} dessinés : {a2 * b2}")

q = Q["m3"]


def manquant(g_):
    f_ = formules(g_)[0]
    gauche, p_ = f_.split("=")
    x_, y_ = [m_.strip() for m_ in gauche.split(r"\times")]
    connu = entier(y_ if "ldots" in x_ else x_)
    return Fr(entier(p_), connu)


M3 = [manquant(g_) for g_ in q["gauche"]]
app = [[m_ == entier(d_) for d_ in q["droite"]] for m_ in M3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and all(m_.denominator == 1 for m_ in M3)
     and [entier(l_[1]) for l_ in TB["m3_corrige"][1:]] == M3 and all(relation(formules(l_[2])[0]) for l_ in TB["m3_corrige"][1:]),
     f"m3 : facteurs manquants {[int(m_) for m_ in M3]} ; contrôles du tableau justes ; appariement unique")

q = Q["m4"]
f4 = formules(q["enonce"])
a4, b4 = produit(f4[0])
a4b, b4b = produit(f4[1].split("=")[0])
dit4 = entier(f4[-1])
V.vf(q, a4 * b4 == dit4)
V.ok(a4b == a4 and b4b == b4 - 1 and entier(f4[1].split("=")[1]) == a4 * b4b and dit4 == a4 * b4b + 1
     and FO["m4_corrige"]["rangees"] == [a4] * b4 and FO["m4_corrige"]["vertes"] == [b4 - 1],
     f"m4 : {a4} × {b4} = {a4 * b4b} + {a4} = {a4 * b4} ; Léa ajoute 1 : {dit4} ; {b4} rangées de {a4}, la dernière en vert")

q = Q["m5"]
a5, b5 = produit(formules(q["enonce"])[0])


def methode(c_):
    fs = formules(c_)
    base = val(fs[0].split("=")[1])
    ajout = val(fs[1].split("=")[0]) if len(fs) > 1 else None
    return relation(fs[0]) and ("=" not in fs[1] or relation(fs[1])) and (base + ajout if "ajoute" in c_ else base - ajout) == a5 * b5


V.cle(q, [methode(c_) for c_ in q["choix"]])
pieges = sorted(val(formules(c_)[0].split("=")[1]) + (1 if "ajoute" in c_ else -1) for c_ in q["choix"][3:])
V.ok(pieges == [a5 * (b5 - 1) + 1, a5 * (b5 + 1) - 1] and FO["m5_corrige"]["bande"] == {"cases": b5 + 1, "valeur": a5, "enlevees": 1},
     f"m5 : {a5} × {b5} = {a5 * b5} par trois chemins ; pièges {pieges} (un objet au lieu d'un groupe) ; bande de {b5 + 1} groupes de {a5}")

# ================================================================ quiz 2
V.titre("Quiz 2 : multiples, zéro, un, dix et pairs")
q = Q["n1"]
m1_, d1_ = nombres(q["enonce"])
V.vf(q, m1_ % d1_ == 0)
V.ok(FO["n1_corrige"]["paquets"] == [d1_] * (m1_ // d1_) and FO["n1_corrige"]["cumuls"] == list(range(d1_, m1_ + 1, d1_)),
     f"n1 : {m1_ // d1_} paquets de {d1_} dessinés, comptés {FO['n1_corrige']['cumuls']}")

q = Q["n2"]
N2 = [entier(c_) for c_ in q["choix"]]
V.cle(q, [n_ % 2 == 0 for n_ in N2])
V.ok(sorted(str(n_) for n_ in N2) == sorted("".join(p_) for p_ in [("3", "5", "8"), ("5", "8", "3"), ("8", "3", "5"), ("8", "5", "3")])
     and [(entier(l_[0]), entier(l_[1]), l_[2]) for l_ in TB["n2_corrige"][1:]] == [(n_, n_ % 10, "pair" if n_ % 2 == 0 else "impair") for n_ in N2]
     and 2 * 179 == 358, f"n2 : chiffres des unités {[n_ % 10 for n_ in N2]} ; seul {[n_ for n_ in N2 if n_ % 2 == 0]} est pair ; tableau recalculé")

q = Q["n3"]
V3 = [val(formules(e_)[0]) for e_ in q["etapes"]]
V.ok(V3 == sorted(V3) and len(set(V3)) == 5 and [val(l_[1]) for l_ in TB["n3_corrige"][1:]] == V3
     and [l_[0] for l_ in TB["n3_corrige"][1:]] == q["etapes"] and {produit(formules(e_)[0])[0] for e_ in q["etapes"]} == {0, 1, 10},
     f"n3 : valeurs {V3} strictement croissantes ; facteurs 0, 1 et 10")

q = Q["n4"]
f9 = formules(q["enonce"])
a9, b9 = produit(f9[0].split("=")[0])
p9 = entier(f9[0].split("=")[1])
x9, y9 = entier(f9[1]), entier(f9[2])
V.vf(q, x9 % y9 == 0)
V.ok(a9 * b9 == p9 == y9 and x9 == a9 and FO["n4_corrige"]["paquets"] == [a9] * b9,
     f"n4 : {p9} = {a9} × {b9} est un multiple de {a9} ; {a9} n'est pas un multiple de {p9} ; {b9} paquets de {a9} dessinés")

q = Q["n5"]
n5 = nombres(q["enonce"])[0]
V.saisies(q, sp.Integer(n5 // 2))
V.ok(n5 % 2 == 0 and [int(r_) for r_ in q["refusees"]] == [2 * n5, n5, n5 - 2] and FO["n5_corrige"]["paquets"] == [2] * (n5 // 2),
     f"n5 : {n5} pair : {n5 // 2} paires dessinées ; refusées : double, nombre de chaussettes, {n5} - 2")

# ================================================================ données
V.titre("Données")
interdits_enonces({"m1_enonce": ["24", "4", "6"]})
DON = [r"rangées de $6$ œufs", r"$8 + 8 + 8 + 8 + 8$", r"$4 \times \ldots = 32$", r"$\ldots \times 7 = 42$", r"Léa retrouve",
       r"$7 \times 9$ sans la table", r"$32$ est un multiple de $4$", r"$358$", r"$0 \times 38$", r"Comme $5 \times 9 = 45$", r"$46$ chaussettes"]
DEJA = ["6 × … = 42", r"$8\times9$", "Retrouver 6 × 9", "0 × 83", "1 × 47", r"$6\times8=48$", "Montrer que 54 est pair"]
controle_donnees(DON, DEJA, "6 × … = 42, 8 × 9, 6 × 9, 0 × 83, 1 × 47, 6 × 8 = 48, 54 pair")
controle_nombres(("56", "63"), "56 et 63 : produits des tables de 7, forcément présents dans les tables du cours")

# ================================================================ figures
fin_figures()
V.fin()
