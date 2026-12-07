# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Additionner avec une stratégie » (CE1, notion 374).

additions recalculées ; sauts relus sur les figures ; morceaux ; détours ; compléments ; erreurs des élèves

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
# ---------------------------------------------------------------- outils propres au quiz 374
scan_relations(30)
FO = FM.FORMES


def ecart(lab):
    """« $+30$ » -> 30 ; « $-1$ » -> -1 ; « ? » -> None."""
    m_ = re.fullmatch(r"\$([+-])(\d+)\$", lab)
    return None if not m_ else (1 if m_.group(1) == "+" else -1) * int(m_.group(2))


# chaque saut écrit sur une droite vide = écart entre ses deux nombres, et va dans le bon sens
sauts_faux = [(n_, a_, b_, l_) for n_, f_ in FO.items() for a_, b_, l_ in f_.get("sauts", []) if l_ != "?" and ecart(l_) != b_ - a_]
nb_sauts = sum(len(f_.get("sauts", [])) for f_ in FO.values())
V.ok(not sauts_faux and nb_sauts >= 20, f"les {nb_sauts} sauts des droites vides valent l'écart entre leurs deux nombres {sauts_faux}")


def morceaux(n_):
    return [c_ * r_ for c_, r_ in zip((n_ // 100, n_ // 10 % 10, n_ % 10), (100, 10, 1)) if c_]


def suite_sauts(nom, depart):
    """Nombres atteints en suivant les sauts de la figure depuis depart."""
    pts, s_ = [depart], {a_: (b_, l_) for a_, b_, l_ in FO[nom]["sauts"]}
    while pts[-1] in s_:
        pts.append(s_[pts[-1]][0])
    return pts


def complement_chiffres(n_):
    """Erreur d'élève : compléter chaque chiffre (dizaines, unités) à 10."""
    return 10 * (10 - n_ // 10 % 10) + (10 - n_ % 10)


# ================================================================ quiz 1
V.titre("Quiz 1 : dizaines, centaines, morceaux")
q = Q["k1"]
a1, b1 = nombres(q["enonce"])
V.cle(q, [nombres(c_)[0] == a1 + b1 for c_ in q["choix"]])
V.ok([nombres(c_)[0] for c_ in q["choix"][1:]] == [a1 + b1 // 10, a1 + 100 * (b1 // 10), a1 + b1 - 10] and suite_sauts("k1_corrige", a1)[-1] == a1 + b1
     and FO["k1_enonce"]["valeurs"][a1 + b1] == "?" and (a1 + b1) % 10 == a1 % 10,
     f"k1 : {a1} + {b1} = {a1 + b1} ; pièges : aux unités, aux centaines, une dizaine de moins")

q = Q["k2"]
b2, a2, r2 = nombres(q["enonce"])
V.vf(q, a2 + b2 == r2)
V.ok(str(a2 + b2)[1:] == str(a2)[1:] and suite_sauts("k2_corrige", a2)[-1] == a2 + b2 and FO["k2_enonce"]["valeurs"][a2 + b2] == "?",
     f"k2 : {a2} + {b2} = {a2 + b2} : seul le chiffre des centaines change")

q = Q["k3"]
g3 = [tuple(nombres(g_)) for g_ in q["gauche"]]
d3 = [nombres(d_)[0] for d_ in q["droite"]]
app = [[a_ + b_ == d_ for d_ in d3] for a_, b_ in g3]
chaines_ok = all(suite_sauts("k3_corrige", a_)[-1] == a_ + b_ for a_, b_ in g3 if a_ == 421) and \
    [b_ - a_ for a_, b_, _l in FO["k3_corrige"]["sauts"]] == [m_ for a_, b_ in g3 for m_ in morceaux(b_)]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and chaines_ok and len({tuple(sorted(str(b_))) for _a, b_ in g3}) == 1
     and [b_ - a_ for a_, b_, _l in FO["k3_enonce"]["sauts"]] == morceaux(g3[0][1]),
     f"k3 : sommes recalculées {[a_ + b_ for a_, b_ in g3]} ; appariement unique ; sauts du corrigé = morceaux de chaque nombre ajouté")

q = Q["k4"]
a4, b4, s1, s2, r4 = nombres(q["enonce"])
V.vf(q, a4 + b4 == r4)
V.ok(a4 + s1 + s2 == r4 and morceaux(b4)[:2] == [s1, s2] and suite_sauts("k4_enonce", a4)[-1] == r4 and suite_sauts("k4_corrige", a4)[-1] == a4 + b4
     and [b_ - a_ for a_, b_, _l in FO["k4_corrige"]["sauts"]] == morceaux(b4),
     f"k4 : {a4} + {b4} = {a4 + b4} ; Léo : {a4} + {s1} + {s2} = {r4} (saut de {b4 - s1 - s2} oublié)")

q = Q["k5"]
c5 = [tuple(nombres(c_)) for c_ in q["choix"]]
V.cle(q, [a_ + b_ == c_ for a_, b_, c_ in c5])
erreurs5 = [(a_, b_, c_) for a_, b_, c_ in c5 if a_ + b_ != c_]
V.ok(all(c_ == a_ + int(str(b_)[0]) for a_, b_, c_ in erreurs5) and FO["k5_enonce"]["calculs"] == c5
     and all(r"il faut $%d$" % (a_ + b_) in FIG["k5_corrige"] for a_, b_, _c in erreurs5),
     f"k5 : calculs faux {erreurs5} = chiffre ajouté aux unités ; corrigé : les bons résultats écrits")

# ================================================================ quiz 2
V.titre("Quiz 2 : détours et compléments")
q = Q["l1"]
a6, n6, a6b, d6, r6b, m6, r6 = nombres(q["enonce"])
V.vf(q, a6 + n6 == r6 and a6b + d6 == r6b and r6b - m6 == r6 and d6 - m6 == n6)
V.ok(suite_sauts("l1_corrige", a6)[-1] == a6 + n6 and [ecart(l_) for _a, _b, l_ in FO["l1_corrige"]["sauts"]] == [10, -1],
     f"l1 : {a6} + {n6} = {a6} + 10 − 1 = {a6 + n6} (saut au-dessus, puis au-dessous)")

q = Q["l2"]
a7, but7 = nombres(q["enonce"])
c7 = but7 - a7
rond7 = (a7 // 10 + 1) * 10
V.cle(q, [nombres(c_)[0] == c7 for c_ in q["choix"]])
V.ok([nombres(c_)[0] for c_ in q["choix"][1:]] == [but7 - rond7, complement_chiffres(a7), rond7 - a7]
     and [b_ - a_ for a_, b_, _l in FO["l2_corrige"]["sauts"]] == [rond7 - a7, but7 - rond7],
     f"l2 : {a7} → {rond7} → {but7} : {rond7 - a7} + {but7 - rond7} = {c7} ; pièges : un saut oublié, chiffres complétés à 10 ({complement_chiffres(a7)})")

q = Q["l3"]
e8 = q["etapes"]
a8, n8 = nombres(q["enonce"])
V.ok(nombres(e8[0]) == [n8, n8 + 1, 1] and nombres(e8[1]) == [a8, n8 + 1, a8 + n8 + 1] and nombres(e8[2]) == [1, a8 + n8 + 1, 1, a8 + n8]
     and nombres(e8[3]) == [a8, n8, a8 + n8] and suite_sauts("l3_corrige", a8)[-1] == a8 + n8 and str(a8 + n8 + 2) in q["explication"].split("::: attention")[1],
     f"l3 : {a8} + {n8} = {a8} + {n8 + 1} − 1 = {a8 + n8} ; chaque étape recalculée ; piège {a8 + n8 + 2}")

q = Q["l4"]
a9, but9, dit9 = nombres(q["enonce"])
V.vf(q, but9 - a9 == dit9)
V.ok(complement_chiffres(a9) == dit9 and [b_ - a_ for a_, b_, _l in FO["l4_corrige"]["sauts"]] == [(a9 // 10 + 1) * 10 - a9, but9 - (a9 // 10 + 1) * 10],
     f"l4 : {a9} → {but9} : il manque {but9 - a9} ; {dit9} = chaque chiffre complété à 10")

q = Q["l5"]
d10, l10, m10 = nombres(q["enonce"])
V.saisies(q, sp.Integer(d10 + l10 + m10))
V.ok(FO["l5_enonce"] == {"depart": d10, "lundi": l10, "mardi": m10} and suite_sauts("l5_corrige", d10)[-1] == d10 + l10 + m10
     and q["refusees"] == [str(d10 + l10 + 2 + m10), str(d10 + l10)] and (l10 + 1) % 10 == 0,
     f"l5 : {d10} + {l10} (détour + {l10 + 1} − 1) + {m10} = {d10 + l10 + m10} ; refusées : 1 ajouté au lieu de retiré, mardi oublié")

# ================================================================ données
V.titre("Données")
DON = ["Combien font $563 + 30$", "Ajouter $200$ à $463$", "$412 + 127$", "Pour calculer $254 + 135$", "$608 + 300 = 908$",
       "Pour calculer $437 + 9$", "à $364$ pour aller à $400$", "$517 + 39$", "de $473$ à $500$", "Une bibliothèque a $286$ livres"]
DEJA = ["352 + 40", "467 + 10 = 477", "380 + 50", "215 + 300 = 515", "143 + 125", "246 + 10 = 256", "47 + … = 50", "Calcule 168 + 9"]
controle_donnees(DON, DEJA, "8 exemples des sources : 352 + 40, 467 + 10, 380 + 50, 215 + 300, 143 + 125, 246 + 9, 47 + … = 50, 168 + 9")
controle_nombres()
interdits_enonces({"k1_enonce": ["593"], "k2_enonce": ["663"], "k3_enonce": ["539", "512"], "k4_enonce": ["389", "5"], "k5_enonce": ["716", "456"],
                   "l1_enonce": ["446"], "l2_enonce": ["36", "370"], "l3_enonce": ["556", "40"], "l4_enonce": ["27", "480"], "l5_enonce": ["615", "315"]})

# ================================================================ figures
fin_figures()
V.fin()
