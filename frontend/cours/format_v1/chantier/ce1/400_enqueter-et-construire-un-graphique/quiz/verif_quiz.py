# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Enquêter et construire un graphique » (CE1, notion 400).

marques recomptées sur les relevés
effectifs et totaux recalculés
hauteurs des barres recomptées case par case
écarts recalculés
catégorie à zéro gardée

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
# ---------------------------------------------------------------- outils propres au quiz 400
from collections import Counter

scan_relations(0)
MA, EF, DI, RE, BU = FM.MARQUES, FM.EFFECTIFS, FM.DIAGS, FM.RELEVES, FM.BULLES


def hauteurs(nom):
    return {nm: b["cases"] for nm, b in DI[nom]["bars"].items()}


V.ok(not any(re.search(r"\$[A-D]\$", c_) for q_ in V.QUESTIONS if q_["type"] in ("qcm", "associer")
             for c_ in q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", [])),
     "qcm et associer : aucun nom A, B, C ou D, que le site donne déjà aux boutons")

# ================================================================ quiz 1
V.titre("Quiz 1 : poser la question, noter les réponses")
q = Q["u1"]


def bonne_question(c_):
    """La même question à choix : « Quel … » (une seule chose demandée) avec une liste de choix « … ou … »."""
    return c_.startswith("Quel ") and " ou " in c_ and ":" in c_


V.cle(q, [bonne_question(c_) for c_ in q["choix"]])
V.ok(BU["u1_enonce"] == [r"\textbf{?}"] and BU["u1_corrige"][0].replace(r"\\ ", " ") == q["choix"][q["bonne"]],
     "u1 : la bulle du corrigé reprend la bonne question ; l'énoncé ne montre qu'un point d'interrogation")

q = Q["u2"]
rep2 = BU["u2_enonce"][0].split(" et ")
V.vf(q, len(rep2) == 1)
V.ok(rep2 == ["chat", "chien"] and BU["u2_corrige"] == BU["u2_enonce"], "u2 : la bulle donne deux animaux pour un seul élève")

q = Q["u3"]
C3 = Counter(RE["u3_enonce"])
app = [[C3[g_] == nombres(d_)[0] for d_ in q["droite"]] for g_ in q["gauche"]]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and MA["u3_corrige"] == dict(C3)
     and sum(C3.values()) == len(RE["u3_enonce"]) == 10 and "u3_enonce" not in MA,
     f"u3 : marques recomptées sur les {len(RE['u3_enonce'])} étiquettes {dict(C3)} ; appariement unique ; total {sum(C3.values())}")
V.ok(all(("marques" in d_) == (nombres(d_)[0] > 1) for d_ in q["droite"]), "u3 : « marque » au singulier pour 1, au pluriel sinon")

q = Q["u4"]
M4 = MA["u4_enonce"]
V.vf(q, sum(M4.values()) == nombres(q["enonce"])[0])
V.ok(MA["u4_corrige"] == M4 and len(M4) == 3 != sum(M4.values()),
     f"u4 : marques {M4}, total {sum(M4.values())} ; piège : {len(M4)} lignes")

q = Q["u5"]
M5 = MA["u5_enonce"]


def juste_u5(c_):
    if m_ := re.fullmatch(r"Le (\w+) a \$(\d+)\$ marques\.", c_):
        return M5[m_[1]] == int(m_[2])
    if m_ := re.fullmatch(r"\$(\d+)\$ élèves ont répondu\.", c_):
        return sum(M5.values()) == int(m_[1])
    if m_ := re.fullmatch(r"Personne n'a choisi le (\w+)\.", c_):
        return M5[m_[1]] == 0
    if m_ := re.fullmatch(r"Le (\w+) a plus de marques que le (\w+)\.", c_):
        return M5[m_[1]] > M5[m_[2]]
    if m_ := re.fullmatch(r"Il faut effacer la ligne du (\w+)\.", c_):
        return False  # cours : un choix sans réponse garde sa ligne, avec 0
    raise ValueError(c_)


V.cle(q, [juste_u5(c_) for c_ in q["choix"]])
V.ok(MA["u5_corrige"] == M5 and M5["fromage"] == 0 and "fromage" in MA["u5_corrige"],
     f"u5 : phrases relues sur les marques {M5} ; la ligne à 0 est gardée au corrigé")

# ================================================================ quiz 2
V.titre("Quiz 2 : effectifs et diagramme en barres")
q = Q["v1"]
E1 = EF["v1_enonce"]["lignes"]
V.vf(q, sum(E1.values()) == nombres(q["enonce"])[0])
V.ok(not EF["v1_enonce"]["total"] and EF["v1_corrige"]["total"] and EF["v1_corrige"]["lignes"] == E1 and max(E1.values()) != sum(E1.values()),
     f"v1 : total {sum(E1.values())} recalculé ; l'énoncé n'a pas de ligne Total ; piège : le plus grand effectif {max(E1.values())}")

q = Q["v2"]
H2 = hauteurs("v2_enonce")
V.cle(q, [nombres(c_)[0] == H2["cache-cache"] for c_ in q["choix"]])
V.ok(hauteurs("v2_corrige") == H2 and sorted(nombres(c_)[0] for c_ in q["choix"]) == sorted([H2["cache-cache"], H2["cache-cache"] + 1, H2["marelle"], H2["billes"]]),
     f"v2 : hauteurs recomptées case par case {H2} ; pièges : un de trop, la marelle, la plus haute barre")

q = Q["v3"]
C3v = Counter(RE["v3_enonce"])
V.ok(MA["v3_corrige"] == dict(C3v) == EF["v3_corrige"]["lignes"] == hauteurs("v3_corrige") and sum(C3v.values()) == len(RE["v3_enonce"])
     and set(hauteurs("v3_enonce").values()) == {0} and [c_ for c_, _ in DI["v3_enonce"]["cats"]] == list(C3v),
     f"v3 : relevé {dict(C3v)} = marques = effectifs = hauteurs des barres ; diagramme vide à l'énoncé")
V.ok(["marque" in q["etapes"][0], "effectif" in q["etapes"][1], "cases" in q["etapes"][2], "total" in q["etapes"][3]] == [True] * 4,
     "v3 : marques, puis effectifs, puis barres, puis contrôle du total")
V.ok(all(not re.search(r"\$\.", e_) and e_.endswith(".") for e_ in q["etapes"]), "v3 : étapes terminées par un point, jamais « $. »")

q = Q["v4"]
H4 = hauteurs("v4_enonce")
ec4 = H4["guitare"] - H4["piano"]
V.vf(q, ec4 == nombres(q["enonce"])[0])
V.ok(hauteurs("v4_corrige") == H4 and ec4 == 3 and H4["piano"] == nombres(q["enonce"])[0],
     f"v4 : guitare {H4['guitare']} − piano {H4['piano']} = {ec4} ; piège : la hauteur du piano prise pour l'écart")

q = Q["v5"]
H5 = hauteurs("v5_enonce")
V.saisies(q, sp.Integer(sum(H5.values())))
V.ok(hauteurs("v5_corrige") == H5 and H5["eau"] == 0 and "eau" in H5
     and q["refusees"] == [str(max(H5.values())), str(len(H5)), str(sum(1 for v_ in H5.values() if v_))],
     f"v5 : total {sum(H5.values())} recompté ; l'eau (0) écrite sous l'axe sans barre ; pièges : la plus haute barre, le nombre de choix, le nombre de barres")

V.ok(all(max(hauteurs(n_).values()) < DI[n_]["ymax"] for n_ in DI),
     "diagrammes : l'axe gradué dépasse la plus haute barre")

# ================================================================ données
V.titre("Données")
DON = ["quelle question faut-il poser à chaque élève", "Un élève répond « chat et chien »",
       "Associer chaque animal à son nombre de marques", r"Dans ce tableau de marques, il y a $9$ réponses en tout",
       "une enquête sur le goûter préféré", r"$22$ enfants ont répondu à l'enquête",
       "combien d'enfants ont choisi le cache-cache", "Ranger les étapes pour passer des réponses au diagramme en barres",
       r"la guitare a $5$ réponses de plus que le piano", "Sur ce diagramme des boissons préférées"]
DEJA = ["Je pose **la même question** à chaque personne, avec quelques choix. Chaque personne donne **une seule réponse**.",
        "je lui demande de choisir. Sinon, le total ne correspondrait plus au nombre de personnes interrogées.",
        "Le **relevé** garde toutes les réponses, une par personne.",
        "Pour chaque réponse, je trace **une marque** dans la ligne du bon choix.",
        "L’**effectif** d’un choix, c’est le nombre de personnes qui l’ont choisi.",
        "Rouge 3, Bleu 5, Vert 2 : 3 + 5 + 2 = 10. Dix personnes ont répondu : le compte est juste.",
        "Une barre par choix. Je colorie **une case par personne**, en partant du bas.",
        "Je lis la hauteur sur l’axe gradué à gauche : chaque trait correspond à une personne de plus.",
        "Bleu 5, Vert 2 : l’écart est 5 − 2 = 3 réponses.",
        "Le tableau et le diagramme doivent donner **les mêmes nombres** et **le même total**."]
controle_donnees(DON, DEJA, "10 phrases des sources : la même question, choisir une réponse, le relevé, une marque par réponse, l'effectif, le contrôle du total, une case par personne, lire sur l'axe, l'écart, mêmes nombres dans le tableau et le diagramme")
controle_nombres()
interdits_enonces({"u1_enonce": ["préfères", "chat"], "u2_enonce": ["seule", "choisir"], "u3_enonce": ["4", "Marques"],
                   "u4_enonce": ["9", "Total"], "u5_enonce": ["15", "Total", "Nombre"], "v1_enonce": ["22", "Total"],
                   "v2_enonce": ["niveau", "cases"], "v3_enonce": ["Effectif", "Marques"], "v4_enonce": ["écart"],
                   "v5_enonce": ["20", "total"]})

# ================================================================ figures
fin_figures()
V.fin()
