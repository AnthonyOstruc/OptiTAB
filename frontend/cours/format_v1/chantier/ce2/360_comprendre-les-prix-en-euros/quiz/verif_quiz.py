# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Comprendre les prix en euros » (CE2, notion 360).

chaque somme de pièces refaite ; chaque prix réécrit en centimes ; chaque monnaie recalculée en complétant ; 
 pièges recalculés : euros multipliés par 10 ou 1 000, zéro oublié ou déplacé, pièces ajoutées sans échange, centimes du prix rendus, euro compté en trop.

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
# ---------------------------------------------------------------- outils propres au quiz 360
scan_relations(20)
PI, SA = FM.PIECES, FM.SAUTS
MOTS = {"un": 1, "une": 1, "deux": 2, "trois": 3, "quatre": 4, "cinq": 5, "six": 6, "sept": 7, "huit": 8, "neuf": 9, "dix": 10,
        "trente": 30, "soixante-douze": 72}


def cents(t_):
    r"""Sommes d'un texte, en centimes : « $6{,}04$ € » -> 604 ; « $604$ c » -> 604 ; « $2$ € » -> 200 ; « $1\,335$ c » -> 1335."""
    t_ = re.sub(r"(\d)\\,(\d)", r"\1\2", t_).replace("$", "")
    return [int(m_.group(1)) * (100 if m_.group(3) == "€" else 1) + (int(m_.group(2)) if m_.group(2) else 0)
            for m_ in re.finditer(r"(\d+)(?:\{,\}(\d\d))? (€|c)(?![\w'])", t_)]


def en_mots(t_):
    """« huit euros et trois centimes » ou « sept euros soixante-douze » -> centimes."""
    m_ = re.search(r"(\S+) euros (?:et )?(\S+?)(?: centimes?)?(?= ?»|$)", t_)
    return 100 * MOTS[m_.group(1)] + MOTS[m_.group(2)]


def groupe(t_):
    """« Deux pièces de $1$ €, une de $20$ c… » -> somme en centimes."""
    return sum(MOTS[n_.lower()] * cents(v_)[0] for n_, v_ in re.findall(r"(Une|une|Deux|Trois) (?:pièces? )?de (\$\d+\$ (?:€|c))", t_))


V.ok(cents(r"$6{,}04$ €, $604$ c, $2$ €, $1\,335$ c") == [604, 604, 200, 1335] and en_mots("« sept euros soixante-douze »") == 772
     and en_mots("« huit euros et trois centimes »") == 803 and groupe(r"Deux pièces de $1$ €, une de $20$ c et une de $10$ c") == 230,
     "lecteurs de sommes : écritures en €, en c, en lettres et en pièces")
V.ok(all(PI[n_.replace("enonce", "corrige")] == PI[n_] for n_ in PI if n_.endswith("_enonce") and n_.replace("enonce", "corrige") in PI),
     "les pièces de chaque corrigé sont celles de l'énoncé")

# ================================================================ quiz 1
V.titre("Quiz 1 : euros, centimes et écriture")
q = Q["k1"]
v1 = cents(q["enonce"])[0]
V.cle(q, [cents(c_)[0] == v1 for c_ in q["choix"]])
V.ok(v1 == 400 and {v1 // 10, v1 // 100, v1 * 10} <= {cents(c_)[0] for c_ in q["choix"]} and sum(PI["k1_corrige"]) == v1,
     f"k1 : 4 × 100 = {v1} c ; pièges : × 10, sans échange, × 1 000 ; quatre pièces de 1 € dans le corrigé")

q = Q["k2"]
V.vf(q, sum(PI["k2_enonce"]) == cents(q["enonce"])[0])
V.ok(len(PI["k2_enonce"]) == 4 and "quatre" in q["enonce"], f"k2 : {' + '.join(map(str, PI['k2_enonce']))} = {sum(PI['k2_enonce'])} c")

q = Q["k3"]
app = [[cents(g_)[0] == cents(d_)[0] for d_ in q["droite"]] for g_ in q["gauche"]]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, f"k3 : {[cents(g_)[0] for g_ in q['gauche']]} c ; appariement unique")
chiffres = [sorted(re.sub(r"\D", "", g_)) for g_ in q["gauche"]]
T3 = FM.TABLEAUX["k3_corrige"][1:]
V.ok(chiffres[0] == chiffres[1] and chiffres[2] == chiffres[3] and [l_[0] for l_ in T3] == q["gauche"]
     and all(cents(l_[1])[0] + cents(l_[1])[1] == cents(l_[2])[0] == cents(g_)[0] for l_, g_ in zip(T3, q["gauche"])),
     "k3 : prix deux à deux faits des mêmes chiffres (place du zéro) ; tableau du corrigé relu (euros + centimes = écriture en c)")

q = Q["k4"]
dit4 = en_mots(guillemets(q["enonce"])[0])
ecrit4 = cents(q["enonce"].split("ainsi")[1])[0]
V.vf(q, dit4 == ecrit4)
T4 = FM.TABLEAUX["k4_corrige"]
V.ok(cents(T4[1][0])[0] == dit4 == 803 and cents(T4[2][0])[0] == ecrit4 == 830 and T4[1][2] == "$03$",
     f"k4 : huit euros et trois centimes = {dit4} c, pas {ecrit4} c ; tableau euros | centimes relu")

q = Q["k5"]
tot5 = sum(PI["k5_enonce"])


def juste5(c_):
    return (en_mots(c_) if "euros" in c_ else cents(c_)[0]) == tot5


V.cle(q, [juste5(c_) for c_ in q["choix"]])
brut5 = sum(v_ // 100 if v_ >= 100 else v_ for v_ in PI["k5_enonce"])
inv5 = 100 * (tot5 // 100) + int(str(tot5 % 100).zfill(2)[::-1])
V.ok({brut5, inv5} <= {cents(c_)[0] for c_ in q["choix"] if "euros" not in c_} and PI["k5_enonce"][0] == 500,
     f"k5 : {' + '.join(map(str, PI['k5_enonce']))} = {tot5} c ; pièges : valeurs sans échange ({brut5}), centimes inversés ({inv5})")

# ================================================================ quiz 2
V.titre("Quiz 2 : comparer et rendre la monnaie")
q = Q["l1"]
a1, b1 = cents(q["enonce"])
V.vf(q, a1 < b1)
T1 = FM.TABLEAUX["l1_corrige"][1:]
V.ok([cents(l_[1])[0] for l_ in T1] == [a1, b1] and sorted(re.sub(r"\D", "", e_txt_) for e_txt_ in formules(q["enonce"])) == ["604", "640"],
     f"l1 : {a1} c < {b1} c ; mêmes chiffres, zéro déplacé")

q = Q["l2"]
v2 = cents(q["enonce"])[0]
V.cle(q, [groupe(c_) == v2 for c_ in q["choix"]])
V.ok(sum(PI["l2_corrige"]) == v2 and sorted(PI["l2_corrige"]) == sorted(cents(q["choix"][q["bonne"]])) and len({groupe(c_) for c_ in q["choix"]}) == 4,
     f"l2 : groupes {[groupe(c_) for c_ in q['choix']]} c ; un seul fait {v2} c ; pièces du corrigé = bon groupe")

q = Q["l3"]
v3 = [cents(e_)[0] for e_ in q["etapes"]]
T3b = FM.TABLEAUX["l3_corrige"][1:]
V.ok(v3 == sorted(v3) and len(set(v3)) == 4 and [cents(l_[1])[0] for l_ in T3b] == v3 and [cents(l_[2])[0] for l_ in T3b] == v3
     and 306 in v3 and 360 in v3,
     f"l3 : {v3} c, rangés ; piège : 3,06 € et 3,60 € ; tableau du corrigé relu")

q = Q["l4"]
prix4, paye4, rendu4 = cents(q["enonce"])
V.vf(q, paye4 - prix4 == rendu4)
V.ok(SA["l4_corrige"] == [prix4, paye4] and rendu4 == prix4 % 100,
     f"l4 : {paye4} - {prix4} = {paye4 - prix4} c ; piège : les centimes du prix ({rendu4} c) ; sauts du corrigé {SA['l4_corrige']}")

q = Q["l5"]
prix5, paye5 = cents(q["enonce"])
V.saisies(q, sp.Integer(paye5 - prix5))
faux5 = (paye5 // 100 - prix5 // 100) * 100 + (100 - prix5 % 100)
S5 = SA["l5_corrige"]
V.ok([int(r_) for r_ in q["refusees"]] == [faux5, paye5 + prix5] and S5 == [prix5, -(-prix5 // 100) * 100, paye5] and PI["l5_enonce"] == [paye5],
     f"l5 : {paye5} - {prix5} = {paye5 - prix5} c ; sauts {S5} (euro suivant puis somme payée) ; refusées : euro en trop ({faux5}), addition ({paye5 + prix5})")

# ================================================================ données
V.titre("Données")
DON = [r"Combien de centimes font $4$ €", r"Ces quatre pièces valent ensemble $1$ €", r"huit euros et trois centimes",
       r"Hugo écrit", r"Voici un billet et quatre pièces", r"Une règle à", r"Un jus de fruits coûte", r"Une boîte de crayons coûte"]
DEJA = ["6,12 €", "745 c", "200 + 20 + 20 = 240", "368 + 132 = 500", "2,05 €", "3,09 €", "6,50 €", "508 c", "4,65 €", "7,85 €"]
controle_donnees(DON, DEJA, "10 prix des sources : 6,12 €, 745 c, 200 + 20 + 20 = 240, 2,05 €, 3,09 €, 7,85 €…")
dec_q = sorted({m_.replace("{,}", ",") for m_ in re.findall(r"\d+\{,\}\d+", enonces)})
src_n = re.sub(r"(?<=\d)[\s  ](?=\d{3})", "", tout)
V.ok(not [d_ for d_ in dec_q if re.search(r"(?<![\d,])" + re.escape(d_) + r"(?!\d)", src_n)],
     f"les {len(dec_q)} prix à virgule des énoncés sont absents des sources {dec_q}")
controle_nombres()
interdits_enonces({"k2_enonce": ["100"], "k5_enonce": ["772", "72"], "l5_enonce": ["665", "65"]})

# ================================================================ figures
fin_figures()
V.fin()
