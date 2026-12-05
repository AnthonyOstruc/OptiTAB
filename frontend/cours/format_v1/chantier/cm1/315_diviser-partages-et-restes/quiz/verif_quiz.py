# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Diviser : partages et restes » (CM1, notion 315).

Divisions refaites étape par étape ; quotients et restes ; reste plus petit que le diviseur ; pièges recalculés ;
diviseurs, moitiés, contraintes ; données absentes des sources.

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
# ---------------------------------------------------------------- outils propres au quiz 315
FO = FM.FORMES
TB = FM.TABLEAUX
scan_relations(40)


def etapes_division(a_, d_):
    """Division posée refaite indépendamment : nombres partiels successifs (partager, multiplier, soustraire, abaisser)."""
    ch_ = [int(c_) for c_ in str(a_)]
    p_, i_ = 0, 0
    while i_ < len(ch_) and p_ * 10 + ch_[i_] < d_ and i_ < len(ch_) - 1:
        p_, i_ = p_ * 10 + ch_[i_], i_ + 1
    p_, i_ = p_ * 10 + ch_[i_], i_ + 1
    out = []
    while True:
        q_ = p_ // d_
        out.append((p_, q_ * d_, p_ - q_ * d_))
        if i_ == len(ch_):
            break
        p_, i_ = (p_ - q_ * d_) * 10 + ch_[i_], i_ + 1
    return out


def controle_posee(nom, a_, d_):
    f_ = FO[nom]
    q_, r_ = divmod(a_, d_)
    return (f_["q"], f_["r"], [tuple(e_) for e_ in f_["etapes"]]) == (q_, r_, etapes_division(a_, d_))


# ================================================================ quiz 1
V.titre("Quiz 1 : partager, quotient et reste, poser")
q = Q["c1"]
n1, t1 = nombres(q["enonce"])
c1 = [entier(c_) for c_ in q["choix"]]
V.cle(q, [c_ * t1 == n1 for c_ in c1])
V.ok(c1[1:] == [n1 - t1, n1 + t1, n1 * t1] and FO["c1_corrige"]["pots"] == [t1] * 4,
     "c1 : pièges = soustraction, addition, multiplication ; pots de 6 dans le schéma")

q = Q["c2"]
f2 = formules(q["enonce"])
V.ok(relation(f2[0]) is True, "c2 : l'égalité de l'énoncé est juste")
n2, d2_ = entier(f2[1]), entier(f2[2])
V.vf(q, divmod(n2, d2_) == (entier(f2[3]), entier(f2[4])))
V.ok(FO["c2_corrige"] == {"groupes": n2 // d2_, "taille": d2_, "reste": n2 % d2_}, "c2 : 9 groupes de 5 et 2 jetons dans le schéma")

q = Q["c3"]
g3 = [nombres(g_) for g_ in q["gauche"]]
d3 = [nombres(d_) for d_ in q["droite"]]
app = [[list(divmod(a_, b_)) == dd_ for dd_ in d3] for a_, b_ in g3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, "c3 : quotients et restes recalculés, appariement unique")
V.ok([[nombres(colle(l_[1]))[0], nombres(l_[1])[-1]] for l_ in TB["c3_corrige"][1:]] == [[a_, divmod(a_, b_)[1]] for a_, b_ in g3],
     "c3 : tableau du corrigé conforme")

q = Q["c4"]
f4 = formules(q["enonce"])
a4, d4, q4, r4 = [entier(x_) for x_ in f4]
V.vf(q, divmod(a4, d4) == (q4, r4))
V.ok(controle_posee("c4_corrige", a4, d4) and "0" in str(q4)[1:], "c4 : division posée refaite ; zéro au quotient")

q = Q["c5"]
n5, d5 = nombres(q["enonce"])
q5, r5 = divmod(n5, d5)
verdicts = [nombres(q["choix"][0]) == [q5], nombres(q["choix"][1]) == [r5], nombres(q["choix"][2]) == [q5, r5],
            r5 == 0, relation(formules(q["choix"][4])[0]) is True]
V.cle(q, verdicts)
V.ok(d5 * 25 + 7 == n5 and controle_posee("c5_corrige", n5, d5), "c5 : piège 6 × 25 + 7 juste mais inachevé ; division posée refaite")

# ================================================================ quiz 2
V.titre("Quiz 2 : diviseurs, moitiés, lire la question")
q = Q["d1"]
dv, n_d1 = nombres(q["enonce"])
V.vf(q, n_d1 % dv == 0)
V.ok(controle_posee("d1_corrige", n_d1, dv) and n_d1 % 10 not in (0, 5, 7), "d1 : 119 = 7 × 17 refait ; unités sans critère")

q = Q["d2"]
(n2d,) = nombres(q["enonce"])
c2d = [entier(c_) for c_ in q["choix"]]
V.cle(q, [4 * c_ == n2d for c_ in c2d])
V.ok(c2d[1:] == [n2d // 2, n2d - 4, n2d * 4] and FO["d2_corrige"]["vals"] == [n2d, n2d // 2, n2d // 4],
     "d2 : pièges = une seule moitié, moins 4, fois 4 ; moitiés successives dans le schéma")

q = Q["d3"]
a3_, d3_ = [entier(x_) for x_ in formules(q["enonce"])]
e3 = etapes_division(a3_, d3_)
rel3 = [formules(e_) for e_ in q["etapes"][1:4]]
V.ok([(entier(r_[-1].split("=")[0]) if len(r_) == 1 else entier(r_[1].split("=")[0])) for r_ in rel3] == [p_ for p_, _m, _r in e3],
     f"d3 : nombres partiels dans l'ordre de la division posée {[p_ for p_, _m, _r in e3]}")
V.ok(600 * d3_ < a3_ < 700 * d3_ and controle_posee("d3_corrige", a3_, d3_), "d3 : estimation entre 600 et 700 ; division posée refaite")

q = Q["d4"]
n4, t4, s4 = nombres(q["enonce"])
V.vf(q, -(-n4 // t4) == s4)
V.ok(n4 // t4 == s4 and FO["d4_corrige"]["pleins"] == s4 and FO["d4_corrige"]["reste"] == n4 % t4,
     "d4 : 19 sachets pleins, 20 nécessaires")

q = Q["d5"]
b_cr, b_fe, s_cr, s_fe = nombres(q["enonce"])
V.saisies(q, sp.Integer(min(s_cr // b_cr, s_fe // b_fe)))
V.ok([int(x_) for x_ in q["refusees"]] == [max(s_cr // b_cr, s_fe // b_fe), s_cr // b_cr + s_fe // b_fe]
     and [l_[0] for l_ in TB["d5_corrige"][1:]] == ["crayons", "feuilles"],
     "d5 : refusées = plus grande limite, somme des limites ; tableau des limites")

interdits_enonces({})

# ================================================================ données
V.titre("Données")
DON = [r"$132$", r"$41 = 6 \times 5 + 11$", r"$61$ divisé", r"$2\,842$", r"$157$", r"$119$", r"$356$", r"$4\,153$", r"$230$", r"$81$"]
DEJA = [r"$1\,847$", r"$146$", r"$254$", r"$384$", r"$4\,069$", r"$27\,436$"]
controle_donnees(DON, DEJA, "1 847, 146, 254, 384, 4 069, 27 436")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
