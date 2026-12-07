# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Décomposer et échanger » (CE1, notion 371).

Vérifie : pièces recomptées dans le code des figures ; échanges refaits par un rangement automatique ; nombre de dizaines recalculé ; erreurs des élèves retrouvées.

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
# ---------------------------------------------------------------- outils propres au quiz 371
scan_relations(15)
TB = FM.TABLEAUX
FO = FM.FORMES


def pieces(nom, tag=""):
    """Pièces relues dans le code de la figure (commentaires « % piece: »), rang par rang."""
    return {r_: len(re.findall(r"^%% piece:%s%s$" % (re.escape(tag), r_), FIG[nom], re.M)) for r_ in "CDU"}


def vertes(nom, rang):
    """Pièces d'un rang dessinées en vert (échange montré dans le corrigé)."""
    blocs = re.split(r"^% piece:", FIG[nom], flags=re.M)[1:]
    return sum(1 for b_ in blocs if re.match(r"(\w+:)?%s$" % rang, b_.split("\n")[0]) and r"\fill[otGreen!22]" in b_)


def valeur_m(m_):
    return 100 * m_["C"] + 10 * m_["D"] + m_["U"]


def ranger(m_):
    """Rangement automatique : on échange 10 pièces d'un rang contre 1 du rang à gauche, des unités vers les centaines."""
    m_ = dict(m_)
    etapes = []
    for r_, g_ in (("U", "D"), ("D", "C")):
        while m_[r_] >= 10:
            m_[r_] -= 10
            m_[g_] += 1
            etapes.append(r_)
    return m_, etapes


def chiffres3(n_):
    return [n_ // 100 % 10, n_ // 10 % 10, n_ % 10]


def recopie(m_):
    """Erreur d'élève : recopier les nombres de pièces sans échanger."""
    return int("".join(str(m_[r_]) for r_ in "CDU" if m_[r_]))


# ================================================================ quiz 1
V.titre("Quiz 1 : décomposer et échanger")
q = Q["e1"]
n1 = nombres(q["enonce"])[0]
dec = [c_ * r_ for c_, r_ in zip(chiffres3(n1), (100, 10, 1))]
V.cle(q, [nombres(c_) == dec for c_ in q["choix"]])
V.ok(TB["e1_enonce"][1] == ["$%d$" % c_ for c_ in chiffres3(n1)] and [nombres(c_)[0] for c_ in TB["e1_corrige"][2][1:]] == dec
     and nombres(q["choix"][1]) == chiffres3(n1), f"e1 : {n1} = {' + '.join(map(str, dec))} ; piège : les chiffres additionnés")

q = Q["e2"]
mK, mL = pieces("e2_enonce", "K:"), pieces("e2_enonce", "L:")
V.vf(q, valeur_m(mK) == valeur_m(mL))
V.ok(mK == {"C": 0, "D": 0, "U": 16} and mL == {"C": 0, "D": 1, "U": 6} and ranger(mK)[0] == mL
     and FIG["e2_corrige"].count("otGreen!22") == 10 + 1,
     f"e2 : K = {valeur_m(mK)} cubes ; L = {valeur_m(mL)} ; ranger K donne exactement L ; corrigé : 10 cubes de K en vert")

q = Q["e3"]
g3 = [nombres(g_)[0] for g_ in q["gauche"]]
d3 = [tuple(nombres(d_)) for d_ in q["droite"]]
app = [[divmod(n_, 10) == d_ for d_ in d3] for n_ in g3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and sorted(str(g3[0])) == sorted(str(g3[1]))
     and pieces("e3_corrige", "41:") == {"C": 0, "D": 4, "U": 1} and pieces("e3_corrige", "14:") == {"C": 0, "D": 1, "U": 4},
     f"e3 : paquets de 10 refaits par division : {dict(zip(g3, d3))} ; appariement unique ; 14 et 41 dessinés")

q = Q["e4"]
m4 = pieces("e4_enonce")
r4, et4 = ranger(m4)
V.vf(q, valeur_m(m4) == nombres(q["enonce"])[0])
V.ok(m4 == {"C": 2, "D": 13, "U": 0} and recopie(m4) == nombres(q["enonce"])[0] and r4 == {"C": 3, "D": 3, "U": 0}
     and vertes("e4_corrige", "D") == 10 and pieces("e4_corrige") == m4,
     f"e4 : pièces recomptées {m4} = {valeur_m(m4)} ; rangé {r4} ; {nombres(q['enonce'])[0]} = recopie sans échange ; 10 barres vertes")

q = Q["e5"]
m5 = pieces("e5_enonce")
r5, et5 = ranger(m5)
juste5 = [m5["D"] >= 10, [r5["C"], r5["D"]] == nombres(q["choix"][1]), valeur_m(m5) == nombres(q["choix"][2])[0],
          valeur_m(m5) == nombres(q["choix"][3])[0], r5["C"] == nombres(q["choix"][4])[0]]
V.cle(q, juste5)
V.ok(m5 == {"C": 3, "D": 14, "U": 0} and recopie(m5) == nombres(q["choix"][2])[0] and vertes("e5_corrige", "D") == 10,
     f"e5 : pièces {m5} = {valeur_m(m5)} ; rangé {r5} ; phrases recalculées {juste5}")

# ================================================================ quiz 2
V.titre("Quiz 2 : ouvrir, compter et ranger")
q = Q["f1"]
p1 = pieces("f1_enonce", "P:")
V.vf(q, p1["C"] * 10 == nombres(q["enonce"])[1])
V.ok(p1 == {"C": 3, "D": 0, "U": 0} and pieces("f1_corrige", "B:")["D"] == 30 and pieces("f1_corrige", "P:")["C"] == 3,
     f"f1 : {p1['C']} plaques ouvertes : {pieces('f1_corrige', 'B:')['D']} barres dessinées dans le corrigé")

q = Q["f2"]
n2 = nombres(q["enonce"])[0]
V.cle(q, [nombres(c_)[0] == n2 // 10 for c_ in q["choix"]])
V.ok([nombres(c_)[0] for c_ in q["choix"][1:]] == [chiffres3(n2)[1], chiffres3(n2)[0], n2 % 100] and TB["f2_enonce"][1] == ["$%d$" % c_ for c_ in chiffres3(n2)],
     f"f2 : {n2} contient {n2 // 10} dizaines ; pièges : chiffre des dizaines, des centaines, les deux derniers chiffres")

q = Q["f3"]
m3 = pieces("f3_enonce")
r3, et3 = ranger(m3)
e3 = q["etapes"]
V.ok(m3 == FM.M_F3 and r3 == FM.M_F3R == pieces("f3_corrige") and et3 == ["U", "D"] and "cubes" in e3[0] and "barres" in e3[2]
     and nombres(e3[0])[-1] == m3["U"] - 10 and nombres(e3[1])[-1] == m3["D"] + 1 and nombres(e3[2])[-1] == r3["D"]
     and nombres(e3[3])[-1] == valeur_m(m3) and TB["f3_corrige"][1] == ["$%d$" % r3[r_] for r_ in "CDU"],
     f"f3 : {m3} rangé automatiquement en {r3} (échanges : {et3}) = {valeur_m(m3)} ; chaque étape relue")

q = Q["f4"]
c4 = nombres(q["enonce"])[0]
V.vf(q, c4 // 10 == nombres(q["enonce"])[1])
V.ok(pieces("f4_enonce", "Lucas:")["D"] == nombres(q["enonce"])[1] == chiffres3(c4)[1] and pieces("f4_corrige", "R:")["D"] == c4 // 10
     and FO["f4_enonce"]["cible"] == c4, f"f4 : {c4} sans plaque = {c4 // 10} barres (dessinées) ; Lucas en a {pieces('f4_enonce', 'Lucas:')['D']}")

q = Q["f5"]
m5b = pieces("f5_enonce")
r5b, et5b = ranger(m5b)
V.saisies(q, sp.Integer(valeur_m(m5b)))
V.ok(m5b == FM.M_F5 and r5b == FM.M_F5R == pieces("f5_corrige") and et5b == ["U", "D"] and r5b["D"] == 0
     and q["refusees"] == [str(recopie(m5b)), str(r5b["C"]) + str(r5b["U"])] and TB["f5_corrige"][1] == ["$%d$" % r5b[r_] for r_ in "CDU"],
     f"f5 : {m5b} rangé en {r5b} (deux échanges) = {valeur_m(m5b)} ; refusées : recopie {recopie(m5b)}, zéro oublié")

# ================================================================ données
V.titre("Données")
DON = ["Quelle addition décompose $629$", "Les collections K et L", "Associer chaque nombre d'unités", "Ce matériel fait $213$",
       "Voici $3$ plaques et $14$ barres", "Ces $3$ plaques", "Dans $753$", "Lucas", "Pour faire $260$", "$5$ plaques, $9$ barres et $12$ cubes"]
DEJA = ["352", "13 unités", "11 dizaines", "208 sans plaque", "Dans 467", "5 plaques, 12 barres et 7 cubes", "Mila", "robot"]
controle_donnees(DON, DEJA, "8 données des sources : 352, 13 unités, 11 dizaines, 208, 467, la collection de 627, Mila, le robot")
controle_nombres()
interdits_enonces({"e1_enonce": ["600", "20"], "e2_enonce": ["16", "10"], "e3_enonce": ["14", "41", "dizaine"], "e4_enonce": ["330", "3"],
                   "e5_enonce": ["440", "4"], "f1_enonce": ["30", "10"], "f2_enonce": ["75", "70"], "f3_enonce": ["523", "12"],
                   "f4_enonce": ["26", "20"], "f5_enonce": ["602", "6"]})

# ================================================================ figures
fin_figures()
V.fin()
