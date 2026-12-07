# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Lire les tableaux et les graphiques » (CE1, notion 401).

cases relues au croisement de la ligne et de la colonne
totaux d'une ligne ou d'une colonne recalculés
écarts recalculés
plus haute barre recherchée
hauteurs recomptées case par case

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
# ---------------------------------------------------------------- outils propres au quiz 401
scan_relations(0)
TA, DI = FM.TABS, FM.DIAGS


def case(nom, ligne_, col_):
    """La case au croisement d'une ligne et d'une colonne (titres comparés sans majuscule)."""
    T_ = TA[nom]
    l_ = [t_ for t_ in T_["lignes"] if t_.lower() == ligne_.lower()]
    c_ = [t_ for t_ in T_["cols"] if t_.lower() == col_.lower()]
    assert len(l_) == 1 and len(c_) == 1, (nom, ligne_, col_)
    return T_["v"][(l_[0], c_[0])]


def colonne(nom, col_):
    return [case(nom, l_, col_) for l_ in TA[nom]["lignes"]]


def rangee(nom, ligne_):
    return [case(nom, ligne_, c_) for c_ in TA[nom]["cols"]]


def hauteurs(nom):
    return {nm: b["cases"] for nm, b in DI[nom]["bars"].items()}


def memes_donnees(n_):
    return TA[n_ + "_enonce"]["v"] == TA[n_ + "_corrige"]["v"] and not (TA[n_ + "_enonce"]["lig"] or TA[n_ + "_enonce"]["col"] or TA[n_ + "_enonce"]["verts"])


V.ok(not any(re.search(r"\$[A-D]\$", c_) for q_ in V.QUESTIONS if q_["type"] in ("qcm", "associer")
             for c_ in q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", [])),
     "qcm et associer : aucun nom A, B, C ou D, que le site donne déjà aux boutons")
V.ok(all(memes_donnees(n_) for n_ in ("w1", "w2", "w3", "w4", "w5", "x1", "x3")),
     "tableaux : mêmes nombres à l'énoncé et au corrigé ; aucune teinte ni case verte à l'énoncé")
V.ok(all(hauteurs(n_ + "_enonce") == hauteurs(n_ + "_corrige") for n_ in ("x2", "x4", "x5"))
     and all(max(hauteurs(n_).values()) < DI[n_]["ymax"] for n_ in DI),
     "diagrammes : mêmes barres à l'énoncé et au corrigé ; l'axe gradué dépasse la plus haute barre")

# ================================================================ quiz 1
V.titre("Quiz 1 : lire une case du tableau")
q = Q["w1"]
b1 = case("w1_enonce", "Piscine", "Après-midi")
V.cle(q, [nombres(c_)[0] == b1 for c_ in q["choix"]])
V.ok(sorted(nombres(c_)[0] for c_ in q["choix"]) == sorted([b1, case("w1_enonce", "Piscine", "Matin"), case("w1_enonce", "Peinture", "Après-midi"), case("w1_enonce", "Peinture", "Matin")])
     and TA["w1_corrige"]["verts"] == [("Piscine", "Après-midi")],
     f"w1 : case Piscine × Après-midi = {b1} ; pièges : mauvaise colonne, mauvaise ligne, les deux")

q = Q["w2"]
b2 = case("w2_enonce", "Vélo", "Samedi")
V.vf(q, b2 == nombres(q["enonce"])[0])
V.ok(case("w2_enonce", "Roller", "Samedi") == nombres(q["enonce"])[0] != b2,
     f"w2 : case Vélo × Samedi = {b2} ; le nombre de l'énoncé est celui de la ligne Roller")

q = Q["w3"]


def lit_w3(g_):
    m_ = re.fullmatch(r"(\w+) au (\w+)", g_)
    return case("w3_enonce", m_[1], m_[2])


app = [[lit_w3(g_) == nombres(d_)[0] for d_ in q["droite"]] for g_ in q["gauche"]]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and len(set(TA["w3_enonce"]["v"].values())) == 4,
     f"w3 : quatre cases relues au croisement {TA['w3_enonce']['v']} ; appariement unique")

q = Q["w4"]
b4 = case("w4_enonce", "Noix", "Mardi")
V.vf(q, b4 == 0)
V.ok(b4 == 0 and [v_ for v_ in rangee("w4_enonce", "Noix") if v_] == [9, 2] and 0 not in [v_ for (l_, c_), v_ in TA["w4_enonce"]["v"].items() if (l_, c_) != ("Noix", "Mardi")],
     "w4 : la seule case à 0 est Noix × Mardi ; voisines de la ligne : 9 et 2")

q = Q["w5"]
N5 = "w5_enonce"


def juste_w5(c_):
    if m_ := re.fullmatch(r"\$(\d+)\$ élèves de (CE\d) font du (\w+)\.", c_):
        return case(N5, m_[3], m_[2]) == int(m_[1])
    if m_ := re.fullmatch(r"En (CE\d), le (\w+) a le plus d'élèves\.", c_):
        col_ = colonne(N5, m_[1])
        return case(N5, m_[2], m_[1]) == max(col_) and col_.count(max(col_)) == 1
    if m_ := re.fullmatch(r"Le nombre \$(\d+)\$ est sur la ligne « (\w+) »\.", c_):
        return int(m_[1]) in rangee(N5, m_[2])
    if m_ := re.fullmatch(r"Le tableau a \$(\d+)\$ lignes et \$(\d+)\$ colonnes de nombres\.", c_):
        return (len(TA[N5]["lignes"]), len(TA[N5]["cols"])) == (int(m_[1]), int(m_[2]))
    raise ValueError(c_)


V.cle(q, [juste_w5(c_) for c_ in q["choix"]])
V.ok(case(N5, "Chant", "CE2") == 5 and (len(TA[N5]["lignes"]), len(TA[N5]["cols"])) == (3, 2),
     "w5 : phrases relues dans le tableau ; pièges : 5 est le chant en CE2 ; lignes et colonnes inversées")

# ================================================================ quiz 2
V.titre("Quiz 2 : totaux, écarts, diagrammes en barres")
q = Q["x1"]
s1 = sum(colonne("x1_enonce", "Samedi"))
V.vf(q, s1 == nombres(q["enonce"])[0])
V.ok(sum(rangee("x1_enonce", "Grande roue")) == 15 != s1, f"x1 : total de la colonne Samedi {s1} ; piège : la ligne Grande roue, 15")

q = Q["x2"]
H2 = hauteurs("x2_enonce")
plus_haut = max(H2, key=H2.get)
V.cle(q, [re.sub(r"^(la |le |l')", "", c_) == plus_haut for c_ in q["choix"]])
V.ok(sorted(H2.values()).count(max(H2.values())) == 1 and all(re.sub(r"^(la |le |l')", "", c_) in H2 for c_ in q["choix"]),
     f"x2 : hauteurs recomptées case par case {H2} ; une seule barre la plus haute : {plus_haut}")

q = Q["x3"]
e3 = q["etapes"]
sa, di = case("x3_enonce", "Vanille", "Samedi"), case("x3_enonce", "Vanille", "Dimanche")
V.ok(nombres(e3[1]) == [sa, di] and nombres(e3[3]) == [di - sa] and "Soustraire" in e3[2] and "Repérer" in e3[0],
     f"x3 : ligne Vanille {sa} puis {di} ; écart {di - sa} ; repérer, lire, soustraire, répondre")
V.ok(all(not re.search(r"\$\.", e_) and e_.endswith(".") for e_ in e3), "x3 : étapes terminées par un point, jamais « $. »")

q = Q["x4"]
H4 = hauteurs("x4_enonce")
V.vf(q, sum(H4.values()) == nombres(q["enonce"])[0])
V.ok(sum(H4.values()) - min(H4.values()) == nombres(q["enonce"])[0] and min(H4, key=H4.get) == "musée",
     f"x4 : total {sum(H4.values())} ; piège : {nombres(q['enonce'])[0]}, la plus petite barre (musée) oubliée")

q = Q["x5"]
H5 = hauteurs("x5_enonce")
V.saisies(q, sp.Integer(H5["carotte"] - H5["haricot"]))
V.ok(q["refusees"] == [str(H5["haricot"]), str(H5["carotte"] + H5["haricot"]), str(H5["carotte"])],
     f"x5 : carotte {H5['carotte']} − haricot {H5['haricot']} ; pièges : la hauteur du haricot, la somme, la hauteur de la carotte")

# ================================================================ données
V.titre("Données")
DON = ["combien d'enfants font de la piscine l'après-midi", "la ligne « Vélo » et la colonne « Samedi »",
       "Associer chaque groupe d'oiseaux à son nombre", "on n'a ramassé aucune noix le mardi",
       "Voici les élèves inscrits aux ateliers", r"Le samedi, $12$ tickets ont été vendus en tout",
       "quel fruit a eu le plus de votes", "combien de glaces à la vanille de plus ont été vendues le dimanche",
       r"$15$ élèves ont voté en tout", "combien de votes la carotte a-t-elle de plus que le haricot"]
DEJA = ["Un tableau à double entrée a des **lignes** et des **colonnes**. Chaque case est au croisement d’une ligne et d’une colonne.",
        "Je pose un doigt sur la ligne, un autre sur la colonne, et je les fais glisser jusqu’à la case où ils se rencontrent.",
        "Avant de lire, je repère bien les deux titres : celui de la ligne (à gauche) et celui de la colonne (en haut). Une erreur de ligne donne un autre nombre.",
        "Toute la colonne Jeudi : 6 fruits et 4 gâteaux, soit 6 + 4 = **10 goûters**.",
        "Je lis les deux nombres à comparer, puis je calcule l’écart en soustrayant le plus petit du plus grand.",
        "Fruit : 6 le jeudi, 9 le vendredi. 9 − 6 = **3 de plus** le vendredi.",
        "Chaque barre correspond à un choix. Son **nom** est écrit sous la barre.",
        "Je lis la hauteur d’une barre sur l’axe gradué : ici, **une graduation = un vote**.",
        "J’ajoute les hauteurs : 5 + 2 + 4 = **11 votes**.",
        "Sans les noms sous les barres, on ne sait pas à quel choix correspond chaque barre : le graphique ne se lit pas."]
controle_donnees(DON, DEJA, "10 phrases des sources : lignes et colonnes, les deux doigts, les deux titres, le total d'une colonne, comparer, l'écart, le nom sous la barre, la graduation, le total des votes, les barres sans noms")
controle_nombres()
interdits_enonces({"w1_enonce": ["ligne", "colonne"], "w2_enonce": ["ligne", "colonne"], "w3_enonce": ["au lac", "au parc"],
                   "w4_enonce": ["aucune"], "w5_enonce": ["lignes", "colonnes"], "x1_enonce": ["12", "colonne"],
                   "x2_enonce": ["plus haute", "votes"], "x3_enonce": ["5", "de plus"], "x4_enonce": ["17", "15"],
                   "x5_enonce": ["de plus", "13"]})

# ================================================================ figures
fin_figures()
V.fin()
