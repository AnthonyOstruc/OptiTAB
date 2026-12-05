# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Échanger et décomposer les nombres » (CE2, notion 334).

Vérifications : pièces recomptées dans les schémas, groupes lus dans les énoncés, échanges refaits par programme,
groupes entiers et reste recalculés, nombre de lots recalculé.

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
# ---------------------------------------------------------------- outils propres au quiz 334
scan_relations(12)
TB = FM.TABLEAUX
FO = FM.FORMES
RANGS = (1000, 100, 10, 1)
NOMS = ("millier", "centaine", "dizaine", "unité")


def pieces(nom):
    return [len(re.findall(r"^%% piece:%s$" % r_, FIG[nom], re.M)) for r_ in "MCDU"]


def groupes(t_):
    """« $3$ milliers, $14$ centaines et $5$ unités » -> [3, 14, 0, 5]."""
    g_ = [0, 0, 0, 0]
    for v_, mot in re.findall(r"\$(\d+)\$ (millier|centaine|dizaine|unité)", t_):
        g_[NOMS.index(mot)] += int(v_)
    return g_


def valeur_g(g_):
    return sum(v_ * r_ for v_, r_ in zip(g_, RANGS))


def echanges(g_):
    """Échanges successifs (dizaines, puis centaines, puis milliers) : liste des états après chaque échange utile."""
    etats, g_ = [], list(g_)
    for j in (3, 2, 1):
        if g_[j] >= 10:
            g_[j - 1] += g_[j] // 10
            g_[j] %= 10
            etats.append(list(g_))
    return etats


def chiffres(n_):
    return [n_ // 1000 % 10, n_ // 100 % 10, n_ // 10 % 10, n_ % 10]


def ligne(etat):
    return ["$%d$" % v_ for v_ in etat]


# ================================================================ quiz 1
V.titre("Quiz 1 : échanger et regrouper")
q = Q["c1"]
PIECE = {"une plaque de cent": 100, "un gros cube de mille": 1000, "une barre de dix": 10, "un petit cube": 1}
nb1 = pieces("c1_enonce")
V.cle(q, [PIECE[c_] == nb1[2] * 10 for c_ in q["choix"]])
V.ok(nb1 == [0, 0, 10, 0] and pieces("c1_corrige") == [0, 1, 10, 0] and nombres(q["enonce"]) == [10],
     "c1 : 10 barres dessinées = 100 petits cubes = une plaque (une seule pièce) ; corrigé : 10 barres accolées et la plaque")

q = Q["c2"]
m2 = FO["c2_enonce"]["materiel"]
apres = [m2[0] - 1, m2[1] + 10, m2[2], m2[3]]
V.vf(q, valeur_g(m2) == valeur_g(apres) == entier(formules(q["enonce"])[-1]))
V.ok(m2 == pieces("c2_enonce") == groupes(q["enonce"].split(". ")[0].replace("gros cube", "millier").replace("plaques", "centaines")
                                          .replace("petits cubes", "unités")) == [1, 2, 0, 4]
     and TB["c2_corrige"][1][1:] == ligne(m2) and TB["c2_corrige"][2][1:] == ligne(apres),
     f"c2 : matériel {m2} dessiné et décrit ; après ouverture {apres} : {valeur_g(m2)} = {valeur_g(apres)}")

q = Q["c3"]
G3 = [groupes(g_) for g_ in q["gauche"]]
app = [[valeur_g(g_) == entier(d_) for d_ in q["droite"]] for g_ in G3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and all(max(g_) >= 10 for g_ in G3),
     f"c3 : collections {G3} → {[valeur_g(g_) for g_ in G3]} ; chacune demande un échange ; appariement unique")
V.ok([entier(l_[2]) for l_ in TB["c3_corrige"][1:]] == [valeur_g(g_) for g_ in G3]
     and all(relation(formules(l_[1])[0] + " = " + norm(l_[2])) for l_ in TB["c3_corrige"][1:])
     and [groupes(re.sub(r"(\d+) ([MCDU])", lambda m_: "$%s$ %s" % (m_.group(1), NOMS["MCDU".index(m_.group(2))]), l_[0]))
          for l_ in TB["c3_corrige"][1:]] == G3,
     "c3 : tableau du corrigé (groupes abrégés, somme des valeurs, nombre) recalculé")

q = Q["c4"]
g4 = groupes(q["enonce"])
dit4 = entier(formules(q["enonce"])[-1])
V.vf(q, valeur_g(g4) == dit4)
V.ok(g4 == [4, 12, 6, 3] and valeur_g(g4) == 5263 and dit4 == int("".join(str(v_ % 10) for v_ in g4))
     and TB["c4_corrige"][1][1:] == ligne(g4) and TB["c4_corrige"][2][1:] == ligne(echanges(g4)[-1]),
     f"c4 : {g4} vaut {valeur_g(g4)} ; {dit4} = retenue oubliée (on garde le 2 de 12) ; tableau avant / après recalculé")

q = Q["c5"]
g5 = groupes(q["enonce"])
v5 = valeur_g(g5)
E5 = echanges(g5)
fin5 = E5[-1]
c5 = q["choix"]
V.cle(q, [entier(c5[0]) == v5, g5[1] >= 10 and nombres(c5[1]) == [10, 1], entier(c5[2]) == v5,
          nombres(c5[3]) == [fin5[2]], nombres(c5[4]) == [fin5[3]]])
V.ok(fin5 == chiffres(v5) and entier(c5[2]) == int("".join(str(v_ % 10) for v_ in g5))
     and [l_[1:] for l_ in TB["c5_corrige"][1:]] == [ligne(e_) for e_ in [g5] + E5],
     f"c5 : {g5} → {E5} → {v5} ; piège {entier(c5[2])} (échanges oubliés) ; tableau des deux échanges recalculé")

interdits_enonces({"c1_enonce": ["plaque", "centaine", "100"], "c2_enonce": ["1204", "plaques", "après"]})

# ================================================================ quiz 2
V.titre("Quiz 2 : décompositions et groupes entiers")
q = Q["d1"]
n1, c1_, d1_ = nombres(q["enonce"])
V.vf(q, c1_ * 100 + d1_ * 10 == n1)
V.ok(FO["d1_corrige"]["nombre"] == n1 and [(a_, b_) for a_, b_, _t in FO["d1_corrige"]["accolades"]] == [(0, 1), (2, 2)]
     and n1 // 100 == c1_ and n1 % 100 == d1_ * 10, f"d1 : {n1} = {c1_} centaines et {d1_} dizaines (accolades sous M-C et sous D)")

q = Q["d2"]
n2 = nombres(q["enonce"])[0]
V.cle(q, [entier(c_) == n2 // 100 for c_ in q["choix"]])
V.ok(sorted(entier(c_) for c_ in q["choix"]) == sorted([n2 // 100, chiffres(n2)[1], n2 // 10, n2 % 100])
     and FO["d2_corrige"]["nombre"] == n2,
     f"d2 : {n2} : {n2 // 100} centaines entières, reste {n2 % 100} ; pièges : chiffre {chiffres(n2)[1]}, {n2 // 10} dizaines, reste")

q = Q["d3"]
besoin = nombres(q["enonce"])[0]
lots = -(-besoin // 100)
E3 = [nombres(e_) for e_ in q["etapes"]]
V.ok(E3[0] == [besoin // 100, besoin // 100 * 100] and relation(formules(q["etapes"][1])[0]) and E3[1][-1] == besoin % 100
     and E3[2] == [lots] and E3[3] == [lots, lots * 100] and relation(formules(q["etapes"][4])[0])
     and E3[4][-1] == lots * 100 - besoin and FO["d3_corrige"] == {"besoin": besoin, "lots": (lots - 1, lots)},
     f"d3 : besoin {besoin} : {besoin // 100} lots ne suffisent pas, {lots} lots, reste {lots * 100 - besoin} ; étapes recalculées")

q = Q["d4"]
n4, c4_, d4_ = nombres(q["enonce"])
V.vf(q, c4_ * 100 + d4_ * 10 == n4)
V.ok(n4 // 100 == c4_ and n4 % 100 == d4_ and chiffres(n4)[2] == 0 and FO["d4_corrige"]["nombre"] == n4,
     f"d4 : {n4} = {c4_} centaines et {d4_} unités (zéro des dizaines) ; {c4_} centaines et {d4_} dizaines = {c4_ * 100 + d4_ * 10}")

q = Q["d5"]
n5, taille5 = nombres(q["enonce"])[:2]
V.saisies(q, sp.Integer(n5 // taille5))
V.ok(taille5 == 10 and [int(r_) for r_ in q["refusees"]] == [chiffres(n5)[2], n5 // 100, n5 // 10 + 1]
     and FO["d5_corrige"]["nombre"] == n5,
     f"d5 : {n5} perles, sachets de {taille5} : {n5 // 10} sachets, reste {n5 % 10} ; refusées : chiffre des dizaines, centaines, un de trop")

# ================================================================ données
V.titre("Données")
DON = [r"$1\,204$", r"$4$ milliers, $12$ centaines", r"$4\,263$", r"$13$ centaines, $11$ dizaines", r"$6\,340$", r"$5\,382$",
       r"$2\,730$", r"$3\,507$", r"$6\,072$", r"$21$ dizaines"]
DEJA = [r"$4\,735$", r"$3\,447$", r"$1\,465$", r"$6\,082$", r"$7\,462$", r"$5\,018$", r"$2\,648$", r"$3\,405$", r"$8\,093$"]
controle_donnees(DON, DEJA, "4 735, 3 447, 1 465, 6 082, 7 462, 5 018, 2 648, 3 405, 8 093")
controle_nombres(("82",), "82 = reste de 5 382 dans les choix de d2, imposé par le nombre")

# ================================================================ figures
fin_figures()
V.fin()
