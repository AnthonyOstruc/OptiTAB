# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Masses et contenances » (CM1, notion 323).

Grandeurs reconnues par leur unité, conversions recalculées,
équilibre de la balance recalculé, graduation lue, contenances rangées, reste recalculé, données absentes des sources.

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
# ---------------------------------------------------------------- outils propres au quiz 323
scan_relations(30)
TB = FM.TABLEAUX
RG = FM.RANGS
MASSE = {"t": Fr(10 ** 6), "kg": Fr(1000), "hg": Fr(100), "dag": Fr(10), "g": Fr(1), "dg": Fr(1, 10), "cg": Fr(1, 100), "mg": Fr(1, 1000)}
CONT = {"hL": Fr(10 ** 4), "daL": Fr(1000), "L": Fr(100), "dL": Fr(10), "cL": Fr(1), "mL": Fr(1, 10)}
UNITES = dict(MASSE, **CONT)


def mesure(t_):
    r"""« $0{,}45$ kg » ou « $42\ \text{cL}$ » -> (valeur dans l'unité de base : g ou cL, « masse » / « contenance »)."""
    m_ = re.search(r"\$([^$]+?)(?:\\ \\text\{(\w+)\})?\$(?: (\w+))?", t_)
    u_ = m_.group(2) or m_.group(3)
    return val(m_.group(1)) * UNITES[u_], ("masse" if u_ in MASSE else "contenance")


def colonnes(nom):
    """Valeur lue dans un tableau d'unités à une ligne (en g ou en cL)."""
    r_ = RG[nom]
    return sum(int(c_) * UNITES[t_] for t_, c_ in zip(r_["tetes"], r_["lignes"][0]) if c_.strip())


# ================================================================ quiz 1
V.titre("Quiz 1 : des masses")
q = Q["u1"]
V.cle(q, [mesure(c_)[1] == "contenance" for c_ in q["choix"]])
V.ok([l_[1] for l_ in TB["u1_corrige"][1:]] == [mesure(c_)[1] for c_ in q["choix"]]
     and all(nombres(l_[0]) == nombres(c_) for l_, c_ in zip(TB["u1_corrige"][1:], q["choix"])),
     "u1 : tableau du corrigé : chaque phrase classée d'après son unité (L : contenance ; kg : masse)")

q = Q["u2"]
a2, b2 = [mesure(f_ + " " + u_)[0] for f_, u_ in re.findall(r"(\$[^$]+\$) (kg|g)\b", q["enonce"])]
V.vf(q, a2 == b2)
V.ok(colonnes("u2_corrige") == a2 and RG["u2_corrige"]["tetes"] == ["kg", "hg", "dag", "g"], "u2 : tableau kg | hg | dag | g : 3 6 0 0 -> 3 600 g")

q = Q["u3"]
gv = [mesure(g_)[0] for g_ in q["gauche"]]
dv = [mesure(d_)[0] for d_ in q["droite"]]
app = [[g_ == d_ for d_ in dv] for g_ in gv]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, f"u3 : masses converties en grammes {gv}, appariement unique")
V.ok([l_[0] for l_ in TB["u3_corrige"][1:]] == q["gauche"]
     and all(relation(formules(l_[1])[0]) and mesure(l_[0])[0] == mesure("$" + formules(l_[1])[0].split(" = ")[1] + "$ " + l_[1].split()[-1])[0]
             for l_ in TB["u3_corrige"][1:]),
     "u3 : tableau des conversions recalculé (calcul juste, même masse)")

q = Q["u4"]
f4 = [val(f_) for f_ in formules(q["enonce"])]
B4 = FM.BALANCES["u4_enonce"]
V.vf(q, sum(f4[:3]) == f4[3])
V.ok(B4["masses"] == [int(v_) for v_ in f4[:3]] and FM.BALANCES["u4_corrige"] == B4 and B4["equilibre"] and sum(B4["masses"]) == 750,
     "u4 : balance en équilibre (énoncé et corrigé) : 500 + 200 + 50 = 750 g")

q = Q["u5"]
plein, vide = [val(f_) for f_ in formules(q["enonce"])]
conf = plein - vide
verites = [mesure(q["choix"][0])[0] == conf, mesure(q["choix"][1])[0] == conf, mesure(q["choix"][2])[0] == conf, vide > conf,
           mesure(q["choix"][4])[0] == plein]
V.cle(q, verites)
V.ok(FM.BARRES["u5_corrige"]["parts"] == [vide, conf] and FM.BARRES["u5_corrige"]["total"] == plein and mesure(q["choix"][1])[0] == plein + vide,
     "u5 : barre pot plein = pot vide + confiture (165 + 415 = 580) ; piège = somme des pesées")

# ================================================================ quiz 2
V.titre("Quiz 2 : des contenances")
q = Q["v1"]
a1, b1 = [mesure(f_ + " " + u_)[0] for f_, u_ in re.findall(r"(\$[^$]+\$) (L|cL)\b", q["enonce"])]
V.vf(q, a1 == b1)
V.ok(colonnes("v1_corrige") == a1 and RG["v1_corrige"]["tetes"] == ["L", "dL", "cL", "mL"], "v1 : tableau L | dL | cL | mL : 2 9 0 -> 290 cL")

q = Q["v2"]
E2 = FM.EPROUVETTES["v2_enonce"]
c2 = [mesure(c_)[0] * 10 for c_ in q["choix"]]
V.cle(q, [c_ == E2["niveau"] for c_ in c2])
k2 = (E2["niveau"] - 300) // E2["pas"]
V.ok(E2 == FM.EPROUVETTES["v2_corrige"] and E2["niveau"] % E2["pas"] == 0 and 100 // E2["pas"] == 5
     and c2[1:] == [300 + 10 * k2, 300 + k2, 400],
     "v2 : verre gradué tous les 20 mL, niveau sur un trait (340) ; pièges = 10 mL par trait, 1 mL par trait, centaine suivante")

q = Q["v3"]
et = [mesure(e_)[0] for e_ in q["etapes"]]
V.ok(all(a_ < b_ for a_, b_ in zip(et, et[1:])) and len(set(et)) == 5, f"v3 : contenances en cL {et} strictement croissantes (ordre unique)")
V.ok([mesure(l_[0])[0] for l_ in TB["v3_corrige"][1:]] == et
     and [val(formules(l_[1])[0].split(" = ")[-1]) for l_ in TB["v3_corrige"][1:]] == et,
     "v3 : tableau du corrigé : chaque contenance convertie en cL (recalculée)")

q = Q["v4"]
T4 = FM.TRANSV["v4_corrige"]
V.vf(q, T4["deborde"] != "B")
V.ok(T4 == {"verse": "A", "recoit": "B", "deborde": "B"}, "v4 : on verse tout A dans B et B déborde : la contenance de B est la plus petite")

q = Q["v5"]
bidon, bout = [mesure(f_ + " " + u_)[0] for f_, u_ in re.findall(r"(\$[^$]+\$) (L|cL)\b", q["enonce"])]
n5, r5 = divmod(int(bidon), int(bout))
V.saisies(q, sp.Integer(r5))
V.ok([int(x_) for x_ in q["refusees"]] == [bout - r5, bidon - bout, n5] and FM.BARRES["v5_corrige"]["parts"] == [bout] * n5 + [r5],
     "v5 : 420 cL = 5 x 75 + 45 ; refusées = manque pour une 6e bouteille (30), une seule bouteille (345), nombre de bouteilles (5)")

interdits_enonces({"u4_enonce": ["750"], "v2_enonce": ["340"]})

# ================================================================ données
V.titre("Données")
DON = [r"aquarium", r"citrouille", r"$3{,}6$ kg", r"$0{,}45$ kg", r"$4\,500$ g", r"$450$ mg", r"$4{,}5$ t", r"melon", r"$580$ g",
       r"$165$ g", r"$2{,}9$ L", r"$0{,}57\ \text{L}$", r"$680\ \text{mL}$", r"$4{,}2$ L", r"$75$ cL"]
DEJA = [r"2{,}4", r"720", r"0{,}33", r"1{,}8", r"170", r"120", r"1{,}5", r"0{,}8", r"6{,}4", r"2{,}3"]
controle_donnees(DON, DEJA, "2,4, 720, 0,33, 1,8, 170, 120, 1,5, 0,8, 6,4, 2,3")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
