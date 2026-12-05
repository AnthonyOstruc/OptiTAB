# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Organiser et lire des données » (CM1, notion 331).

Vérifications : bâtons recomptés, totaux recalculés par lignes et par colonnes, hauteurs des barres et des points relues
dans les schémas, écarts recalculés, mesures absentes entre deux points, données différentes des sources.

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
# ---------------------------------------------------------------- outils propres au quiz 331
scan_relations(25)
TB = FM.TABLEAUX
FO = FM.FORMES


def batons_dessines(nom, coul):
    """Bâtons d'une couleur relus dans le code : traits verticaux + traits barrés (un barré = un 5e bâton)."""
    return len(re.findall(r"\\draw\[%s,line width=1.1pt\]" % re.escape(coul), FIG[nom]))


def cellule(t_):
    return int(nombres(t_)[-1])


def hauteurs(nom):
    """Hauteurs des barres relues dans le code de la figure (rectangles d'origine 0), en unités du diagramme."""
    k_ = FO[nom]["k"]
    return [round(float(h_) / k_, 6) for h_ in re.findall(r"rectangle \([-0-9.]+,([0-9.]+)\);", FIG[nom])]


# ================================================================ quiz 1
V.titre("Quiz 1 : recueillir et lire des tableaux")
q = Q["n1"]
rel = dict(FO["n1_enonce"]["releve"])
V.cle(q, [nombres(c_)[0] == rel["chat"] for c_ in q["choix"]])
n_traits = batons_dessines("n1_enonce", "otNavy")
V.ok(n_traits == sum(rel.values()) and batons_dessines("n1_corrige", "otGreenDark") == rel["chat"]
     and [nombres(c_)[0] for c_ in q["choix"][1:]] == [rel["chat"] % 5, 4 * (rel["chat"] // 5) + rel["chat"] % 5, 15],
     f"n1 : {n_traits} bâtons dessinés pour {rel} ; chat = {rel['chat']} ; pièges 3 (bâtons seuls), 11 (4 par paquet), 15")

q = Q["n2"]
L2 = TB["n2_enonce"]
tot2 = sum(cellule(l_[1]) for l_ in L2[1:])
V.vf(q, tot2 == nombres(q["enonce"])[0])
V.ok(TB["n2_corrige"][:-1] == L2 and relation(formules(TB["n2_corrige"][-1][1])[0]) and L2[-1][0] == "autre",
     f"n2 : {tot2} = somme des effectifs, « autre » compris ; ligne total du corrigé recalculée")

q = Q["n3"]
L3 = TB["n3_enonce"]
v3 = {l_[0]: [cellule(c_) for c_ in l_[1:]] for l_ in L3[1:]}
col = {c_: [v3[g_][j] for g_ in v3] for j, c_ in enumerate(L3[0][1:])}
rep3 = [v3["Lutins"][0], sum(col["jardinage"]), sum(v3["Castors"]), sum(map(sum, v3.values()))]
dv = [nombres(d_)[0] for d_ in q["droite"]]
app = [[r_ == d_ for d_ in dv] for r_ in rep3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, f"n3 : réponses recalculées {rep3}, appariement unique")
C3_ = TB["n3_corrige"]
V.ok([[cellule(c_) for c_ in l_[1:]] for l_ in C3_[1:]] == [v3["Lutins"] + [sum(v3["Lutins"])], v3["Castors"] + [sum(v3["Castors"])],
                                                             [sum(col["cuisine"]), sum(col["jardinage"]), rep3[3]]]
     and sum(v3["Lutins"]) + sum(v3["Castors"]) == sum(col["cuisine"]) + sum(col["jardinage"]) == rep3[3],
     "n3 : totaux du corrigé recalculés par lignes et par colonnes (même total général)")

q = Q["n4"]
L4 = TB["n4_enonce"]
v4 = {l_[0]: [cellule(c_) for c_ in l_[1:]] for l_ in L4[1:]}
ballon = sum(v4[c_][0] for c_ in v4)
V.vf(q, ballon == nombres(q["enonce"])[0])
V.ok(nombres(q["enonce"])[0] == v4["CE2"][0] and cellule(TB["n4_corrige"][-1][1]) == ballon and relation(formules(TB["n4_corrige"][-1][1])[0])
     and cellule(TB["n4_corrige"][-1][2]) == v4["CE2"][1] + v4["CM1"][1],
     f"n4 : 14 = case CE2–ballon seulement ; colonne ballon : {ballon}")

q = Q["n5"]
L5 = TB["n5_enonce"]
v5 = {l_[0]: l_[1] for l_ in L5[1:]}
n5_tot = nombres(q["enonce"])[0]
autre = n5_tot - sum(cellule(v5[c_]) for c_ in ("bleu", "rouge", "vert"))
b5, r5, g5 = (cellule(v5[c_]) for c_ in ("bleu", "rouge", "vert"))
V.cle(q, [autre == nombres(q["choix"][0])[0], False, b5 + r5 + g5 + autre == nombres(q["choix"][2])[0], b5 - g5 == nombres(q["choix"][3])[0], r5 > g5])
V.ok(v5["autre"] == "?" and cellule(TB["n5_corrige"][4][1]) == autre and relation(formules(TB["n5_corrige"][4][1])[0])
     and cellule(TB["n5_corrige"][5][1]) == n5_tot, f"n5 : « autre » = {n5_tot} - {b5 + r5 + g5} = {autre} ; total {n5_tot}")

# ================================================================ quiz 2
V.titre("Quiz 2 : barres, points et courbes")
q = Q["o1"]
F1 = FO["o1_enonce"]
h1 = dict(zip(F1["cats"], hauteurs("o1_enonce")))
V.vf(q, h1["jeudi"] - h1["mercredi"] == nombres(q["enonce"])[0])
V.ok(list(h1.values()) == F1["vals"] and F1["pas"] == F1["lab"] == 5 and hauteurs("o1_corrige") == F1["vals"],
     f"o1 : hauteurs relues {h1} (un intervalle = 5) ; jeudi - mercredi = {h1['jeudi'] - h1['mercredi']}")

q = Q["o2"]
F2 = FO["o2_enonce"]
y3 = F2["series"][0][F2["xlabs"].index("3")]
V.cle(q, [nombres(c_)[0] == y3 for c_ in q["choix"]])
pts2 = [float(m_) / F2["ky"] for m_ in re.findall(r"\\fill\[otNavy\] \([0-9.]+,([0-9.]+)\) circle", FIG["o2_enonce"])]
V.ok([round(p_, 6) for p_ in pts2] == F2["series"][0] and y3 % 10 == 0 and [nombres(c_)[0] for c_ in q["choix"][1:]] == [F2["series"][0][-1], 3, y3 - 10],
     f"o2 : points relus {pts2} ; semaine 3 : {y3} cm, sur une ligne numérotée ; pièges : dernier point, numéro de semaine, ligne voisine")

q = Q["o3"]
F3 = FO["o3_enonce"]
a3, b3 = (se[F3["xlabs"].index("3")] for se in F3["series"])
E3 = q["etapes"]
V.ok(E3[0].startswith("Lire la légende") and "jour $3$" in E3[1] and nombres(E3[2])[1:3] == [a3, b3]
     and val(formules(E3[3])[0].split(" = ")[-1]) == a3 - b3 and relation(formules(E3[3])[0]) and nombres(E3[4])[0] == a3 - b3
     and a3 % 4 == 0 and b3 % 4 == 0, f"o3 : jour 3 relu : A {a3} °C, B {b3} °C (lignes numérotées), écart {a3 - b3} ; étapes dans l'ordre")
V.ok(F3["series"] == [list(FM.O3["A"]), list(FM.O3["B"])] and all(a_ != b_ for a_, b_ in zip(*F3["series"]))
     and "dash pattern" in FIG["o3_enonce"] and "bassin A" in FIG["o3_enonce"] and "bassin B" in FIG["o3_enonce"],
     "o3 : deux courbes distinctes (trait plein et ronds / tirets et carrés), légende présente, jamais au même point")

q = Q["o4"]
F4 = FO["o4_enonce"]
mois = F4["xlabs"]
jour4 = nombres(q["enonce"])[0]
V.vf(q, jour4 == 1)   # mesures faites le premier jour du mois seulement : rien le 15
V.ok(mois == ["mars", "avril", "mai", "juin"] and (F4["series"][0][1] + F4["series"][0][2]) / 2 == nombres(q["enonce"])[1]
     and "premier jour de chaque mois" in q["enonce"] and "--" not in " ".join(re.findall(r"\\draw\[otNavy,line width=1.1pt\][^;]*;", FIG["o4_enonce"])),
     "o4 : points seuls, un par mois ; 30 cm = milieu de 35 et 25, non mesuré le 15 avril")

q = Q["o5"]
F5 = FO["o5_enonce"]
h5 = hauteurs("o5_enonce")
tot5 = sum(h5)
V.saisies(q, sp.Integer(int(tot5)))
V.ok(h5 == F5["vals"] and F5["pas"] == 2 and F5["lab"] == 4 and [int(r_) for r_ in q["refusees"]] == [int(tot5 // 2), len(h5), int(max(h5))],
     f"o5 : hauteurs relues {h5} (intervalle 2, nombres de 4 en 4) ; total {tot5} ; refusées : intervalle lu 1, nombre de barres, plus grande barre")

interdits_enonces({"n1_enonce": ["13"], "n2_enonce": ["25", "total"], "n3_enonce": ["22", "21", "41", "total"],
                   "n4_enonce": ["22", "total"], "n5_enonce": ["5"], "o1_enonce": [], "o2_enonce": [], "o3_enonce": [],
                   "o4_enonce": [], "o5_enonce": ["38"]})

# ================================================================ données
V.titre("Données")
DON = [r"Inès", r"animal préféré", r"Lutins", r"Castors", r"récréation", r"Lina", r"kayak", r"tournesol", r"bassins", r"mare",
       r"mascotte", r"couleur préférée"]
DEJA = [r"pied", r"Menu A", r"bibliothèque", r"Pomme", r"chiot", r"plante", r"Rive", r"cartons", r"Dessin", r"tickets"]
controle_donnees(DON, DEJA, "pied, menus, bibliothèque, fruits, chiot, plante, villes, cartons, dessin, tickets")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
