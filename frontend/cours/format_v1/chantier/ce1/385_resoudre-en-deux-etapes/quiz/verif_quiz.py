# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Résoudre en deux étapes » (CE1, notion 385).

chaque étape recalculée depuis l'énoncé ; milieux et fins relus dans les figures ; erreurs des élèves retrouvées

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
# ---------------------------------------------------------------- outils propres au quiz 385
scan_relations(20)
FO = FM.FORMES
VERBES = {"gagne": "+", "reçoit": "+", "perd": "-", "donne": "-", "vend": "-"}


def histoire(t_):
    """Départ et changements relus dans l'énoncé : le signe vient du verbe (gagner, recevoir : + ; perdre, donner,
    vendre : −)."""
    ch_ = re.findall(r"en (\w+) \$(\d+)\$", t_)
    return nombres(t_)[0], [[VERBES[v_], int(n_)] for v_, n_ in ch_]


def deroule(d_, ops):
    vals = [d_]
    for s_, n_ in ops:
        vals.append(vals[-1] + n_ if s_ == "+" else vals[-1] - n_)
    return vals


def chaine_ok(id_, d_, ops):
    return (len(ops) == 2 and FO[id_ + "_enonce"] == {"depart": d_, "ops": ops, "valeurs": [d_, None, None]}
            and FO[id_ + "_corrige"] == {"depart": d_, "ops": ops, "valeurs": deroule(d_, ops)})


def phrase5(c_, vals, ops):
    """Vérité d'une phrase du c5, recalculée : une étape juste part du bon nombre, fait le bon changement et donne le
    bon résultat."""
    m_ = re.fullmatch(r"Étape (\d) : \$(\d+) ([+-]) (\d+) = (\d+)\$ autocollants\.", c_)
    if m_:
        k_, a_, s_, b_, r_ = int(m_[1]), int(m_[2]), m_[3], int(m_[4]), int(m_[5])
        assert r_ == (a_ + b_ if s_ == "+" else a_ - b_), c_
        return a_ == vals[k_ - 1] and [s_, b_] == ops[k_ - 1] and r_ == vals[k_]
    m_ = re.fullmatch(r"À la fin, Noé a \$(\d+)\$ autocollants\.", c_)
    if m_:
        return int(m_[1]) == vals[2]
    raise ValueError(c_)


# ================================================================ quiz 1
# ---------------------------------------------------------------- aucun objet nommé A, B, C ou D (lettres des boutons du site)
_LETTRE_AD = re.compile(r"(?<![\w'’\\])[A-D](?![\w'’])")


def _lettres_ad(t_):
    return _LETTRE_AD.findall(re.sub(r"\\(?:text\w*|mathrm|mathbf)\b", " ", t_.replace("$", " ")))


V.ok(not any(_lettres_ad(c_) for q_ in V.QUESTIONS if q_["type"] in ("qcm", "associer")
             for c_ in q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", []) + [q_["enonce"], q_["explication"]]),
     "qcm et associer : aucun objet nommé A, B, C ou D, ni dans les choix ni dans l'énoncé ou le corrigé (le site donne déjà ces lettres aux boutons)")
_NOMS_FIG = [n_ for q_ in V.QUESTIONS if q_["type"] in ("qcm", "associer") for n_ in (q_.get("figure"), q_.get("figure_corrige")) if n_]
V.ok(not any(_lettres_ad(t_) for n_ in _NOMS_FIG for t_ in textes(FIG[n_])),
     f"qcm et associer : aucune lettre A, B, C ou D écrite dans les figures ({len(_NOMS_FIG)} figures relues)")

V.titre("Quiz 1 : deux changements, le nombre du milieu, la fin")
q = Q["c1"]
d1_, ops1 = histoire(q["enonce"])
v1 = deroule(d1_, ops1)
c1 = [nombres(c_)[0] for c_ in q["choix"]]
V.cle(q, [c_ == v1[2] for c_ in c1])
V.ok(chaine_ok("c1", d1_, ops1) and ops1 == [["+", 19], ["-", 23]] and c1[1:] == [v1[1], d1_ - ops1[0][1], d1_ - ops1[1][1]],
     f"c1 : {d1_} → {v1[1]} → {v1[2]} ; pièges : le milieu, les calculs faits sur le départ")

q = Q["c2"]
d2_, ops2 = histoire(q["enonce"])
v2 = deroule(d2_, ops2)
dit2 = nombres(q["enonce"])[-1]
V.vf(q, v2[2] == dit2)
V.ok(chaine_ok("c2", d2_, ops2) and ops2 == [["-", 16], ["+", 30]], f"c2 : {d2_} → {v2[1]} → {v2[2]} ; affirmé : {dit2}")

q = Q["c3"]
h3 = FO["c3_enonce"]
d3 = [nombres(d_)[0] for d_ in q["droite"]]
fins3 = [deroule(h3[L_]["depart"], h3[L_]["ops"])[2] for L_ in "EFGH"]
mil3 = [deroule(h3[L_]["depart"], h3[L_]["ops"])[1] for L_ in "EFGH"]
app = [[d_ == f_ for d_ in d3] for f_ in fins3]
V.ok(q["gauche"] == ["Histoire %s" % L_ for L_ in "EFGH"] and all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1
     and all(h3[L_]["valeurs"] == [h3[L_]["depart"], None, None] for L_ in "EFGH")
     and all(FO["c3_corrige"][L_] == {**h3[L_], "valeurs": deroule(h3[L_]["depart"], h3[L_]["ops"])} for L_ in "EFGH")
     and not set(mil3) & set(d3),
     f"c3 : milieux {mil3}, fins {fins3} ; appariement unique ; aucun milieu parmi les réponses")

q = Q["c4"]
d4_, ops4 = histoire(q["enonce"])
v4 = deroule(d4_, ops4)
a4, b4 = map(int, re.search(r"calcule \$(\d+) \+ (\d+)\$", q["enonce"]).groups())
V.vf(q, a4 == v4[1] and ops4[1] == ["+", b4])
V.ok(chaine_ok("c4", d4_, ops4) and a4 == d4_ and ops4 == [["-", 24], ["+", 15]],
     f"c4 : étape 2 = {v4[1]} + {b4} = {v4[2]} ; l'affirmation repart du départ {a4}")

q = Q["c5"]
d5_, ops5 = histoire(q["enonce"])
v5 = deroule(d5_, ops5)
V.cle(q, [phrase5(c_, v5, ops5) for c_ in q["choix"]])
V.ok(chaine_ok("c5", d5_, ops5) and ops5 == [["+", 14], ["-", 25]],
     f"c5 : {d5_} → {v5[1]} → {v5[2]} ; phrases recalculées {[phrase5(c_, v5, ops5) for c_ in q['choix']]}")

# ================================================================ quiz 2
V.titre("Quiz 2 : des parties dans un tout, des achats")
q = Q["d1"]
t6, r6, b6, dit6 = nombres(q["enonce"])
v6 = t6 - (r6 + b6)
V.vf(q, dit6 == v6)
V.ok(dit6 == t6 - r6 and FO["d1_enonce"] == {"tout": t6, "parties": [r6, b6, None]} and FO["d1_corrige"] == {"tout": t6, "parties": [r6, b6, v6]},
     f"d1 : {r6} + {b6} = {r6 + b6}, puis {t6} − {r6 + b6} = {v6} ; l'affirmation oublie les bleus ({t6} − {r6})")

q = Q["d2"]
t7, l7, m7 = nombres(q["enonce"])
v7 = t7 - (l7 + m7)
c7 = [nombres(c_)[0] for c_ in q["choix"]]
V.cle(q, [c_ == v7 for c_ in c7])
V.ok(c7[1:] == [l7 + m7, t7 - l7, t7 - m7] and FO["d2_enonce"] == {"tout": t7, "parties": [l7, m7, None]}
     and FO["d2_corrige"] == {"tout": t7, "parties": [l7, m7, v7]},
     f"d2 : {l7} + {m7} = {l7 + m7}, puis {t7} − {l7 + m7} = {v7} ; pièges : l'étape 1, une seule partie enlevée")

q = Q["d3"]
n8, p8, a8, b8 = nombres(q["enonce"])
g8, s8 = n8 * p8, n8 * p8 + a8
e8 = [nombres(e_) for e_ in q["etapes"]]
V.ok(e8 == [[n8, p8, g8], [g8, a8, s8], [b8, s8, b8 - s8], [s8, b8 - s8, b8]] and r"\times" in q["etapes"][0]
     and FO["d3_enonce"] == {"n": n8, "prix": p8, "autre": ["règle", a8], "billet": b8} and FO["d3_corrige"] == {**FO["d3_enonce"], "groupe": g8},
     f"d3 : {n8} × {p8} = {g8}, {g8} + {a8} = {s8}, {b8} − {s8} = {b8 - s8} : chaque étape utilise la précédente")

q = Q["d4"]
n9, p9, a9, dit9 = nombres(q["enonce"])
V.vf(q, n9 * p9 + a9 == dit9)
V.ok(FO["d4_enonce"] == {"n": n9, "prix": p9, "autre": ["jus", a9], "billet": None} and FO["d4_corrige"] == {**FO["d4_enonce"], "groupe": n9 * p9},
     f"d4 : {n9} × {p9} = {n9 * p9}, puis {n9 * p9} + {a9} = {n9 * p9 + a9}")

q = Q["d5"]
n10, p10, b10 = nombres(q["enonce"])
V.saisies(q, sp.Integer(b10 - n10 * p10))
V.ok(q["refusees"] == [str(n10 * p10), str(b10 - n10 - p10), str(b10 - p10)]
     and FO["d5_enonce"] == {"n": n10, "prix": p10, "autre": None, "billet": b10} and FO["d5_corrige"] == {**FO["d5_enonce"], "groupe": n10 * p10},
     f"d5 : {n10} × {p10} = {n10 * p10}, puis {b10} − {n10 * p10} = {b10 - n10 * p10} ; refusées : l'étape 1, les nombres dans le désordre")

# ================================================================ données
V.titre("Données")
DON = ["Sami a $36$ billes", "Yanis a $44$ cartes", "Associer chaque histoire à son nombre de la fin", "Un fleuriste a $60$ roses",
       "Noé a $32$ autocollants", "Une boîte a $100$ feutres", "Un album a $90$ pages", "J'achète $3$ cahiers à $4$ €",
       "J'achète $5$ glaces à $3$ €", "Une classe achète $4$ ballons"]
DEJA = ["J’ai 50 images. J’en gagne 25, puis j’en perds 30.", "50 + 25 = 75 : après le gain, j’ai 75 images.",
        "75 − 30 = 45 : à la fin, j’ai **45 images**.", "300 perles : 140 rouges, 70 bleues, les autres vertes.",
        "140 + 70 = 210, puis 300 − 210 = **90** perles vertes.", "3 livres à 6 € : 3 × 6 = 18 €.", "50 − 22 = 28 € de monnaie",
        "Il y a 125 livres. On en apporte 38, puis on en prête 47.", "Tu achètes 7 jeux à 4 € chacun et tu donnes 50 €.", "Il y a 260 places."]
controle_donnees(DON, DEJA, "10 exemples des sources : les 50 images, 75 puis 45, les 300 perles, les 3 livres, la monnaie sur 50 €, les exercices (livres, jeux, places)")
controle_nombres()
interdits_enonces({"c1_enonce": ["55", "32"], "c2_enonce": ["28", "58"], "c3_enonce": ["35", "28", "43", "30", "27", "34", "57", "23"],
                   "c4_enonce": ["36", "51"], "c5_enonce": ["46", "21"], "d1_enonce": ["63", "37", "65"], "d2_enonce": ["55", "35"],
                   "d3_enonce": ["12", "15", "5"], "d4_enonce": ["15", "19"], "d5_enonce": ["36", "14"]})

# ================================================================ figures
fin_figures()
V.fin()
