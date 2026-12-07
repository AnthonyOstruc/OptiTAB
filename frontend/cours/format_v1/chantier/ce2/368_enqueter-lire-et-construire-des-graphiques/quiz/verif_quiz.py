# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Enquêter, lire et construire des graphiques » (CE2, notion 368).

Vérifie : critères d'une bonne question relus dans les cartes ; croix et ronds recomptés dans le code des figures ; totaux recalculés ; cases croisées ; hauteurs des barres relues et rapportées à l'échelle ; erreurs des élèves retrouvées.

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
# ---------------------------------------------------------------- croix, ronds, cases et barres recomptés
scan_relations(10)
TB = FM.TABLEAUX
FO = FM.FORMES


def cellule(t_):
    return int(nombres(t_)[-1])


def ronds_dessines(nom):
    """Ronds relus dans le code de la figure, regroupés par ligne (ordonnée), de haut en bas."""
    par_y = {}
    for x_, y_ in re.findall(r"\(([-0-9.]+),([-0-9.]+)\) circle \(0?\.12\)", FIG[nom]):
        par_y.setdefault(round(float(y_), 4), []).append(float(x_))
    return [len(par_y[y_]) for y_ in sorted(par_y, reverse=True)]


def hauteurs(nom):
    """Hauteurs des barres (rectangles d'origine 0) relues dans le code, rapportées à l'échelle du diagramme."""
    k_ = FO[nom]["k"]
    return [round(float(m_[1]) / k_, 6) for m_ in re.findall(r"\(([-0-9.]+),0\) rectangle \([-0-9.]+,([0-9.]+)\);", FIG[nom])]


def axe_ok(nom):
    """Nombres écrits le long de l'axe : 0, lab, 2 lab… jusqu'en haut ; le plus grand effectif tient sous le haut de l'axe."""
    F_ = FO[nom]
    lus = [int(t_.strip("$")) for t_ in textes(FIG[nom]) if re.fullmatch(r"\$\d+\$", t_)]
    graduations = list(range(0, F_["ymax"] + 1, F_["lab"]))
    return all(g_ in lus for g_ in graduations) and max(F_["vals"]) <= F_["ymax"] and F_["ymax"] % F_["pas"] == 0


# ================================================================ quiz 1
V.titre("Quiz 1 : enquêter, trier et compter")
q = Q["a1"]
F1 = FO["a1_enonce"]


def bien_posee(t_):
    """Une bonne question d'enquête : des choix (« … ou … »), une seule question, au singulier (une seule réponse)."""
    return " ou " in t_ and t_.count("?") == 1 and not t_.startswith("Quels ")


b1_ = {k_: bien_posee(t_) for k_, t_ in F1.items()}
V.cle(q, [b1_[c_[-1]] for c_ in q["choix"]])
V.ok(sum(b1_.values()) == 1 and " ou " not in F1["M"] and F1["N"].count("?") == 2 and F1["L"].startswith("Quels ")
     and FO["a1_corrige"] == F1 and FIG["a1_corrige"].count("draw=%s" % FM.V6) == 1,
     f"a1 : critères relus dans le texte des cartes : seule {[k_ for k_, v_ in b1_.items() if v_]} propose des choix et une seule réponse ; "
     "M sans choix, L au pluriel, N deux questions ; corrigé : une seule carte verte")

q = Q["a2"]
T2 = TB["a2_enonce"]
croix = {l_[0]: sum(c_ == FM.CROIX for c_ in l_[1:]) for l_ in T2[1:]}
V.vf(q, all(n_ == 1 for n_ in croix.values()))
V.ok([e_ for e_, n_ in croix.items() if n_ != 1] == ["Tom"] and croix["Tom"] == 2 and TB["a2_corrige"] == T2
     and FIG["a2_corrige"].count(r"\fill[%s]" % FM.FOND_O) == len(T2[0]) - 1 and "otOrange" not in FIG["a2_enonce"],
     f"a2 : croix recomptées ligne par ligne {croix} : seul Tom a deux réponses ; corrigé : sa ligne seule en orange")

q = Q["a3"]
n3 = ronds_dessines("a3_enonce")
v3 = dict(zip([a_ for a_, n_ in FO["a3_enonce"]["lignes"]], n3))
rep3 = [v3["natation"], v3["judo"], v3["danse"], sum(n3)]
dv = [nombres(d_)[0] for d_ in q["droite"]]
app = [[r_ == d_ for d_ in dv] for r_ in rep3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and ronds_dessines("a3_corrige") == n3
     and n3 == [n_ for a_, n_ in FO["a3_enonce"]["lignes"]],
     f"a3 : ronds recomptés dans le dessin {v3}, total {sum(n3)} ; appariement unique")

q = Q["a4"]
T4 = TB["a4_enonce"]
tot4 = sum(cellule(l_[1]) for l_ in T4[1:])
V.vf(q, tot4 == nombres(q["enonce"])[0])
V.ok(TB["a4_corrige"][:-1] == T4 and cellule(TB["a4_corrige"][-1][1]) == tot4 and len(T4) - 1 != tot4,
     f"a4 : somme des effectifs {tot4} = élèves interrogés ; le piège « nombre de lignes » donne {len(T4) - 1}")

q = Q["a5"]
n5 = ronds_dessines("a5_enonce")
v5 = dict(zip([a_ for a_, n_ in FO["a5_enonce"]["lignes"]], n5))
interroges = nombres(q["enonce"])[0]
juste5 = [max(v5, key=v5.get) == "guitare" and list(v5.values()).count(max(n5)) == 1,
          v5["piano"] - v5["flûte"] == nombres(q["choix"][1])[0],
          sum(n5) == interroges,
          interroges - sum(n5) == 1,
          v5["tambour"] - v5["flûte"] == nombres(q["choix"][4])[0]]
V.cle(q, juste5)
V.ok(ronds_dessines("a5_corrige") == n5 and n5 == [n_ for a_, n_ in FO["a5_enonce"]["lignes"]],
     f"a5 : ronds recomptés {v5}, total {sum(n5)} pour {interroges} élèves ; chaque phrase recalculée {juste5}")

# ================================================================ quiz 2
V.titre("Quiz 2 : lire un tableau et un diagramme")
q = Q["b1"]
T1 = TB["b1_enonce"]
case = {(l_[0], c_): cellule(l_[j_]) for l_ in T1[1:] for j_, c_ in enumerate(T1[0]) if j_}
V.vf(q, case[("BD", "jeudi")] == nombres(q["enonce"])[0])
V.ok(TB["b1_corrige"] == T1 and list(case.values()).count(case[("BD", "jeudi")]) == 1,
     f"b1 : case ligne BD × colonne jeudi = {case[('BD', 'jeudi')]} (nombre présent une seule fois dans le tableau)")

q = Q["b2"]
T2b = TB["b2_enonce"]
cantine = sum(cellule(l_[1]) for l_ in T2b[1:])
garcons = sum(cellule(c_) for c_ in T2b[1][1:])
V.cle(q, [nombres(c_)[0] == cantine for c_ in q["choix"]])
V.ok([nombres(c_)[0] for c_ in q["choix"][1:]] == [garcons, cellule(T2b[2][1]), sum(cellule(c_) for l_ in T2b[1:] for c_ in l_[1:])]
     and cellule(TB["b2_corrige"][-1][1]) == cantine and TB["b2_corrige"][:-1] == T2b,
     f"b2 : colonne cantine {cantine} ; pièges : ligne des garçons {garcons}, une seule case, tous les élèves")

q = Q["b3"]
T3 = TB["b3_enonce"]
v3b = [cellule(l_[1]) for l_ in T3[1:]]
F3 = FO["b3_corrige"]
e3 = q["etapes"]
V.ok(hauteurs("b3_corrige") == v3b == F3["vals"] and F3["ymax"] == max(v3b) and F3["pas"] == nombres(e3[1])[0] == nombres(e3[2])[0]
     and nombres(e3[1])[-1] == max(v3b) and T3[1 + v3b.index(max(v3b))][0] in e3[0] and axe_ok("b3_corrige")
     and F3["ymax"] // F3["pas"] == 8 and e3[3].startswith("Tracer"),
     f"b3 : barres relues {hauteurs('b3_corrige')} = tableau ; échelle {F3['pas']}, axe jusqu'à {F3['ymax']} = plus grand effectif ; étapes dans l'ordre logique")

q = Q["b4"]
F4 = FO["b4_enonce"]
h4 = dict(zip(F4["cats"], hauteurs("b4_enonce")))
rang = h4["Théâtre"] / F4["pas"]
V.vf(q, h4["Théâtre"] == nombres(q["enonce"])[0])
V.ok(rang == 4 and h4["Théâtre"] == 20 and axe_ok("b4_enonce") and hauteurs("b4_corrige") == F4["vals"] and F4["cats"][0] == "Théâtre",
     f"b4 : barre Théâtre relue à {h4['Théâtre']} = graduation n° {rang:g} (une graduation vaut {F4['pas']}) ; lecture directe, rien ne la croise")

q = Q["b5"]
F5 = FO["b5_enonce"]
h5 = dict(zip(F5["cats"], hauteurs("b5_enonce")))
ecart = h5["Comètes"] - h5["Éclairs"]
V.saisies(q, sp.Integer(int(ecart)))
milieu = h5["Éclairs"] % F5["pas"] == F5["pas"] / 2
V.ok(milieu and h5["Comètes"] % F5["pas"] == 0 and axe_ok("b5_enonce") and hauteurs("b5_corrige") == F5["vals"]
     and q["refusees"] == [str(int(h5["Comètes"] - (h5["Éclairs"] + 5))), str(int(h5["Comètes"] - (h5["Éclairs"] - 5))), str(int(h5["Comètes"] + h5["Éclairs"]))]
     and F5["cats"][0] == "Éclairs" and h5["Comètes"] > h5["Éclairs"],
     f"b5 : barres relues {h5} ; Éclairs au milieu entre deux graduations ; écart {ecart:g} ; refusées : Éclairs lu 30, lu 20, somme ; "
     "les pointillés de lecture ne traversent aucune barre")

# ================================================================ données
V.titre("Données")
DON = ["jeux de la cour", "son goûter préféré", "natation", "Léon", "saison préférée", "Margot", "instrument préféré",
       "BD ont été empruntées", "mangent à la cantine", "La barre Théâtre s'arrête à la quatrième graduation", "Comètes", "Éclairs"]
DEJA = ["le chat a 3 voix de plus que le lapin", "Riz", "CE2 monte jusqu’à 45", "frères et sœurs", "Dessin", "pomme", "voiture", "couleur préférée"]
controle_donnees(DON, DEJA, "8 données des sources : le chat et le lapin, le riz, la barre CE2 à 45, les frères et sœurs, le dessin, "
                            "la pomme, la voiture, la couleur préférée")
controle_nombres()
interdits_enonces({"a1_enonce": ["choix", "réponse"], "a2_enonce": ["deux"], "a3_enonce": ["8", "5", "7", "20"], "a4_enonce": ["18", "total"],
                   "a5_enonce": ["21", "8", "3"], "b1_enonce": ["total"], "b2_enonce": ["27", "total"], "b3_enonce": ["2"],
                   "b4_enonce": ["4"], "b5_enonce": ["15", "25"]})

# ================================================================ figures
fin_figures()
V.fin()
