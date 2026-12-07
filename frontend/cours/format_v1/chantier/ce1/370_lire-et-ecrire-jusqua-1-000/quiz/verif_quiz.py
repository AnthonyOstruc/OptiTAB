# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Lire et écrire jusqu’à 1 000 » (CE1, notion 370).

Vérifie : pièces recomptées dans le code des figures ; valeurs recalculées rang par rang ; écriture en lettres recalculée par un outil indépendant ; erreurs des élèves retrouvées.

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
PP = V.QUIZ["parties"]
V.ok(all(f"## {k_}. {p_}\n" in cours + "\n" for k_, p_ in enumerate(PP, start=1)) and f"## {len(PP) + 1}." not in cours,
     f"parties = titres du cours du CE1 (1 à {len(PP)})")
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
# ---------------------------------------------------------------- outils propres au quiz 370
scan_relations(10)
TB = FM.TABLEAUX
FO = FM.FORMES
UN = ("zéro un deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize dix-sept dix-huit "
      "dix-neuf").split()
DIZ = {2: "vingt", 3: "trente", 4: "quarante", 5: "cinquante", 6: "soixante", 8: "quatre-vingt"}


def moins_cent(k):
    if k < 20:
        return UN[k]
    d_, u_ = divmod(k, 10)
    if d_ in (7, 9):
        return {71: "soixante-et-onze"}.get(k, ("soixante-" if d_ == 7 else "quatre-vingt-") + UN[10 + u_])
    if u_ == 0:
        return DIZ[d_] + ("s" if d_ == 8 else "")
    return DIZ[d_] + ("-et-un" if u_ == 1 and d_ != 8 else "-" + UN[u_])


def lettres(n_):
    """Écriture en lettres (orthographe rectifiée de 1990 : traits d'union partout), de 1 à 1 000."""
    if n_ == 1000:
        return "mille"
    c_, r_ = divmod(n_, 100)
    mots = []
    if c_:
        mots.append("cent" if c_ == 1 else UN[c_] + "-cent" + ("s" if r_ == 0 else ""))
    if r_:
        mots.append(moins_cent(r_))
    return "-".join(mots)


V.ok(lettres(80) == "quatre-vingts" and lettres(200) == "deux-cents" and lettres(205) == "deux-cent-cinq" and lettres(83) == "quatre-vingt-trois"
     and lettres(368) == "trois-cent-soixante-huit" and lettres(71) == "soixante-et-onze" and lettres(1000) == "mille",
     "outil : écriture en lettres testée sur les exemples du cours (quatre-vingts, deux-cents, deux-cent-cinq, trois-cent-soixante-huit)")


def pieces(nom, tag=""):
    """Pièces relues dans le code de la figure (commentaires « % piece: »), rang par rang : centaines, dizaines, unités."""
    return {r_: len(re.findall(r"^%% piece:%s%s$" % (re.escape(tag), r_), FIG[nom], re.M)) for r_ in "CDU"}


def cubes_par_piece(nom):
    """Nombre de petits cubes de chaque pièce dessinée (commentaires « % cubes: »), dans l'ordre du dessin."""
    return [int(c_) for c_ in re.findall(r"^% cubes:(\d+)$", FIG[nom], re.M)]


def valeur_m(m_):
    return 100 * m_["C"] + 10 * m_["D"] + m_["U"]


def chiffres3(n_):
    return [n_ // 100 % 10, n_ // 10 % 10, n_ % 10]


# ================================================================ quiz 1
V.titre("Quiz 1 : plaques, barres et tableau")
q = Q["c1"]
F1 = FO["c1_enonce"]
k1 = F1["plaque"] // F1["barre"]
V.cle(q, [nombres(c_)[0] == k1 for c_ in q["choix"]])
cp = cubes_par_piece("c1_enonce")
V.ok(cp == [100, 10, 1] and pieces("c1_corrige") == {"C": 1, "D": 10, "U": 0} and sum(cubes_par_piece("c1_corrige")[1:]) == cp[0]
     and F1["plaque"] in [nombres(c_)[0] for c_ in q["choix"]],
     f"c1 : pièces dessinées de {cp} petits cubes ; plaque = {k1} barres ; corrigé : les 10 barres font bien {cp[0]} cubes ; piège {F1['plaque']}")

q = Q["c2"]
m2 = pieces("c2_enonce")
V.vf(q, valeur_m(m2) == nombres(q["enonce"])[0])
V.ok(m2 == pieces("c2_corrige") == {"C": 0, "D": 2, "U": 7} and m2["D"] + m2["U"] == nombres(q["enonce"])[0],
     f"c2 : pièces recomptées {m2} : {valeur_m(m2)} petits cubes ; le {nombres(q['enonce'])[0]} de l'énoncé compte les pièces")

q = Q["c3"]
v3 = {k_: valeur_m(pieces("c3_enonce", k_ + ":")) for k_ in "KLMN"}
dv = [nombres(d_)[0] for d_ in q["droite"]]
app = [[v3[g_[-1]] == d_ for d_ in dv] for g_ in q["gauche"]]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and all(pieces("c3_corrige", k_ + ":") == pieces("c3_enonce", k_ + ":") for k_ in "KLMN")
     and all(sorted(str(v_)) == ["1", "2", "3"] for v_ in v3.values()),
     f"c3 : pièces recomptées collection par collection {v3} ; mêmes chiffres 1, 2, 3 dans les quatre ; appariement unique")

q = Q["c4"]
T4 = TB["c4_enonce"]
n4 = nombres(q["enonce"])[0]
ch4 = [int(nombres(c_)[0]) for c_ in T4[1][1:]]
pos7 = ch4.index(nombres(q["enonce"])[1])
V.vf(q, ch4[pos7] * (100, 10, 1)[pos7] == nombres(q["enonce"])[2])
V.ok(ch4 == chiffres3(n4) and ch4.count(7) == 1 and [nombres(c_)[0] for c_ in TB["c4_corrige"][2][1:]] == [500, 70, 4],
     f"c4 : tableau de {n4} relu {ch4} ; le 7 est au rang des dizaines : {7 * 10}")

q = Q["c5"]
n5 = nombres(q["enonce"])[0]
ch5 = [int(nombres(c_)[0]) for c_ in TB["c5_enonce"][1][1:]]
val5 = [c_ * r_ for c_, r_ in zip(ch5, (100, 10, 1))]
juste5 = [val5[0] == 600 and ch5[0] == 6, val5[1] == 4, val5[0] == val5[2], ch5[2] == 6 and val5[2] == 6,
          relation(formules(q["choix"][4])[0]) and sum(val5) == n5]
V.cle(q, juste5)
V.ok(ch5 == chiffres3(n5) and ch5[0] == ch5[2] and [nombres(c_)[0] for c_ in TB["c5_corrige"][2][1:]] == val5,
     f"c5 : {n5} relu {ch5}, valeurs {val5} ; chaque phrase recalculée {juste5}")

# ================================================================ quiz 2
V.titre("Quiz 2 : le zéro, les mots et 1 000")
q = Q["d1"]
m_d1 = pieces("d1_enonce")
V.vf(q, valeur_m(m_d1) == nombres(q["enonce"])[0])
V.ok(m_d1 == {"C": 5, "D": 0, "U": 3} and pieces("d1_corrige") == m_d1 and TB["d1_corrige"][1] == ["$%d$" % c_ for c_ in chiffres3(valeur_m(m_d1))]
     and int(str(m_d1["C"]) + str(m_d1["U"])) == nombres(q["enonce"])[0],
     f"d1 : pièces recomptées {m_d1} : {valeur_m(m_d1)} ; le {nombres(q['enonce'])[0]} de l'énoncé oublie le zéro")

q = Q["d2"]
n_d2 = nombres(q["enonce"])[0]
V.cle(q, [c_ == lettres(n_d2) for c_ in q["choix"]])
V.ok(len(set(q["choix"])) == 4 and q["choix"][3] == lettres(208) and TB["d2_enonce"][1] == ["$%d$" % c_ for c_ in chiffres3(n_d2)]
     and "-".join(m_ for m_, c_ in FO["d2_corrige"]["mots"]) == lettres(n_d2),
     f"d2 : {n_d2} s'écrit « {lettres(n_d2)} » (outil indépendant) ; pièges : s de cent, s de vingt oublié, {lettres(208)}")

q = Q["d3"]
n_d3 = nombres(q["enonce"])[0]
e3 = q["etapes"]
c3_, r3_ = divmod(n_d3, 100)
V.ok(e3[1].endswith(UN[c3_] + "-cent.") and e3[2].endswith(moins_cent(r3_) + ".") and e3[3].endswith(lettres(n_d3) + ".")
     and "-".join(m_ for m_, c_ in FO["d3_corrige"]["mots"]) == lettres(n_d3) and e3[0].startswith("Couper"),
     f"d3 : {n_d3} = « {UN[c3_]}-cent » + « {moins_cent(r3_)} » = « {lettres(n_d3)} » ; étapes dans l'ordre de lecture")

q = Q["d4"]
a4, b4 = nombres(q["enonce"])[-2:]
V.vf(q, a4 + 1 == b4)
S4 = FO["d4_enonce"]["suite"]
V.ok(S4[:3] == [a4 - 2, a4 - 1, a4] and S4[3] is None and FO["d4_corrige"]["suite"] == [a4 - 2, a4 - 1, a4, a4 + 1] and "700" not in " ".join(textes(FIG["d4_enonce"])),
     f"d4 : suite de 1 en 1 {S4[:3]} puis {a4 + 1} ; la case cherchée est vide dans l'énoncé")

q = Q["d5"]
m_d5 = pieces("d5_enonce")
plaques = m_d5["C"] + m_d5["D"] // 10
manque = (1000 - valeur_m(m_d5)) // 100
V.saisies(q, sp.Integer(manque))
V.ok(m_d5 == {"C": nombres(q["enonce"])[0], "D": nombres(q["enonce"])[1], "U": 0} and valeur_m(m_d5) % 100 == 0 and plaques + manque == 10
     and q["refusees"] == [str(10 - m_d5["C"]), str(1000 - valeur_m(m_d5))]
     and FIG["d5_corrige"].count("dash pattern=on 3pt off 2pt") == manque and pieces("d5_corrige") == m_d5,
     f"d5 : pièces recomptées {m_d5} = {valeur_m(m_d5)} cubes = {plaques} plaques ; il en manque {manque} (dessinées en pointillés) ; "
     "refusées : barres oubliées, cubes au lieu de plaques")

# ================================================================ données
V.titre("Données")
DON = ["Combien de barres faut-il pour faire une plaque", "Il y a $9$ petits cubes en tout", "Associer chaque collection à son nombre",
       "Dans $574$", "le nombre $646$", "Ce matériel représente le nombre $53$", "Comment s'écrit $280$", "On écrit $485$ en lettres",
       "juste après $699$", "Hugo a $6$ plaques et $10$ barres"]
DEJA = ["3 plaques, pas de barre, 4 cubes", "333", "trois-cent-quatre", "Deux-cent-cinq", "Après 399 vient 400", "125, 225, 325",
        "Noé écrit 45", "Zoé écrit 640"]
controle_donnees(DON, DEJA, "8 données des sources : 368 en matériel, 333, 304, 205, 399, la suite de 125, Noé, Zoé")
controle_nombres()
interdits_enonces({"c1_enonce": ["10", "100"], "c2_enonce": ["27", "20"], "c3_enonce": ["132", "213", "123", "231"], "c4_enonce": ["70", "574"],
                   "c5_enonce": ["600", "40", "646"], "d1_enonce": ["503", "0"], "d2_enonce": ["deux", "vingt"],
                   "d3_enonce": ["quatre", "cinq"], "d4_enonce": ["700"], "d5_enonce": ["3", "7"]})

# ================================================================ figures
fin_figures()
V.fin()
