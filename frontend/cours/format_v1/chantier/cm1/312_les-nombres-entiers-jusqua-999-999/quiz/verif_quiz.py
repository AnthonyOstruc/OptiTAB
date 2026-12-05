# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Les nombres entiers jusqu’à 999 999 » (CM1, notion 312).

Nombres relus dans les tableaux ; lectures en lettres ; décompositions recalculées ; chiffre et nombre de centaines ;
comparaisons et rangement ; encadrement ; pas des droites graduées ; données absentes des sources.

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
# ---------------------------------------------------------------- outils propres au quiz 312
FO = FM.FORMES
TB = FM.TABLEAUX
NU = FM.NUMERATIONS
GR = FM.GRADUEES
LE = FM.LECTURES
scan_relations(30)

UN = ["zéro", "un", "deux", "trois", "quatre", "cinq", "six", "sept", "huit", "neuf", "dix", "onze", "douze", "treize",
      "quatorze", "quinze", "seize"]
DIZ = {2: "vingt", 3: "trente", 4: "quarante", 5: "cinquante", 6: "soixante"}


def fr99(n_, final=True):
    if n_ < 17:
        return UN[n_]
    if n_ < 20:
        return "dix-" + UN[n_ - 10]
    d_, u_ = divmod(n_, 10)
    if d_ in (7, 9):
        base = "soixante" if d_ == 7 else "quatre-vingt"
        r_ = n_ - (60 if d_ == 7 else 80)
        return base + ("-et-" if r_ == 11 and d_ == 7 else "-") + fr99(r_)
    if d_ == 8:
        return "quatre-vingt" + ("s" if final else "") if u_ == 0 else "quatre-vingt-" + UN[u_]
    return DIZ[d_] + ("" if u_ == 0 else ("-et-un" if u_ == 1 else "-" + UN[u_]))


def fr999(n_, final=True):
    c_, r_ = divmod(n_, 100)
    if c_ == 0:
        return fr99(r_, final)
    tete = "cent" if c_ == 1 else UN[c_] + "-cent" + ("s" if r_ == 0 and final else "")
    return tete if r_ == 0 else tete + "-" + fr99(r_, final)


def fr(n_):
    """Nombre en lettres, orthographe rectifiée (traits d'union partout)."""
    m_, r_ = divmod(n_, 1000)
    if m_ == 0:
        return fr999(r_)
    tete = "mille" if m_ == 1 else fr999(m_, final=False) + "-mille"
    return tete if r_ == 0 else tete + "-" + fr999(r_)


UNITES = {"milliers": 1000, "centaines": 100, "dizaines": 10, "unités": 1}


def ecriture(t_):
    """Valeur d'une écriture « $a$ milliers, $b$ centaines et $c$ dizaines » ou d'une expression calculée."""
    morceaux = re.findall(r"\$([^$]+)\$ (milliers|centaines|dizaines|unités)", t_)
    if morceaux:
        return sum(entier(a_) * UNITES[u_] for a_, u_ in morceaux)
    return valeur(t_)


def graduation(nom):
    g_ = GR[nom]
    (ka, ta), (kb, tb) = sorted(g_["bas"].items())
    va, vb = entier(ta), entier(tb)
    pas = Fr(vb - va, kb - ka)
    return {l_: va + (k_ - ka) * pas for k_, l_ in g_["points"].items()}, pas, (ka, va)


# ================================================================ quiz 1
V.titre("Quiz 1 : lire, écrire, décomposer")
q = Q["w1"]
mots = guillemets(q["enonce"])[0]
V.cle(q, [fr(entier(c_)) == mots for c_ in q["choix"]])
V.ok(NU["w1_corrige"] == ["406080"] and "-".join(x_.replace(BS + BS, "-") for x_ in LE["w1_corrige"]) == fr(406080)
     and fr(46080) == "quarante-six-mille-quatre-vingts", "w1 : tableau 406 080 ; lectures des classes = nombre en lettres ; piège 46 080 recalculé")

q = Q["w2"]
n2 = entier(formules(q["enonce"])[0])
lu = guillemets(q["enonce"])[0]
V.vf(q, fr(n2) == lu)
V.ok(lu == fr(7509) and NU["w2_corrige"] == [str(n2)] and "-".join(x_.replace(BS + BS, "-") for x_ in LE["w2_corrige"]) == fr(n2),
     "w2 : « sept-mille-cinq-cent-neuf » est 7 509 (zéro sauté) ; lecture juste écrite sous les classes")

q = Q["w3"]
v3 = [ecriture(g_) for g_ in q["gauche"]]
app = [[v_ == entier(d_) for d_ in q["droite"]] for v_ in v3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, f"w3 : écritures recalculées {v3}, appariement unique")
V.ok([entier(l_[1]) for l_ in TB["w3_corrige"][1:]] == v3, "w3 : tableau du corrigé recalculé")

q = Q["w4"]
f4 = formules(q["enonce"])
n4 = entier(f4[0])
V.vf(q, str(n4)[-3] == f4[1] and n4 // 100 == entier(f4[2]))
V.ok(NU["w4_corrige"] == [str(n4)] and n4 % 100 == 59, "w4 : chiffre des centaines 8 ; 4 638 centaines complètes et 59 unités")

q = Q["w5"]
cible = entier(formules(q["enonce"])[0])
v5 = [ecriture(c_) for c_ in q["choix"]]
V.cle(q, [v_ == cible for v_ in v5])
V.ok([entier(l_[1]) for l_ in TB["w5_corrige"][1:]] == v5, f"w5 : écritures recalculées {v5} ; tableau du corrigé conforme")

# ================================================================ quiz 2
V.titre("Quiz 2 : comparer, encadrer, graduer")
q = Q["x1"]
V.vf(q, relation(formules(q["enonce"])[0]))
V.ok(NU["x1_corrige"] == ["99870", "100005"], "x1 : 5 chiffres contre 6 dans le tableau")

q = Q["x2"]
v2 = entier(formules(q["enonce"])[0])
bornes = [[entier(f_) for f_ in formules(c_)] for c_ in q["choix"]]
V.cle(q, [b_ - a_ == 100 and a_ % 100 == 0 and a_ < v2 < b_ for a_, b_ in bornes])
V.ok([b_ - a_ for a_, b_ in bornes[1:]] == [1000, 10, 100] and FO["x2_corrige"]["point"] * 10 + FO["x2_corrige"]["a"] == v2,
     "x2 : pièges = deux milliers, deux dizaines, mauvaise centaine ; point placé à 73 468 sur la graduation de 10 en 10")

q = Q["x3"]
v3_ = [entier(e_) for e_ in q["etapes"]]
V.ok(v3_ == sorted(v3_) and len(set(v3_)) == 5 and NU["x3_corrige"] == [str(v_) for v_ in v3_],
     "x3 : ordre croissant recalculé ; tableau du corrigé rangé de même")

q = Q["x4"]
pts4, pas4, (ka4, va4) = graduation("x4_enonce")
a4 = entier(formules(q["enonce"])[0])
V.vf(q, pts4["A"] == a4)
V.ok(pas4 == 2000 and pts4["A"] == 394000 and va4 + 7 * 1000 == a4 and graduation("x4_corrige")[0] == pts4,
     "x4 : pas 10 000 ÷ 5 = 2 000 ; A = 394 000 ; piège = pas de 1 000 (387 000)")

q = Q["x5"]
pts5, pas5, (ka5, va5) = graduation("x5_enonce")
V.saisies(q, sp.Integer(pts5["B"]))
V.ok(pas5 == 200 and [int(r_) for r_ in q["refusees"]] == [va5 + 8 * 100, va5 + 8 * 1000] and graduation("x5_corrige")[0] == pts5,
     "x5 : pas 600 ÷ 3 = 200 ; B = 121 600 ; refusées = pas de 100 ou de 1 000")

interdits_enonces({"x4_enonce": ["394000", "387000"], "x5_enonce": ["121600"]})

# ================================================================ données
V.titre("Données")
DON = ["quatre-cent-six-mille-quatre-vingts", r"$70\,509$", r"$463\,859$", r"$36\,270$", r"$99\,870$", r"$73\,468$", r"$387\,000$"]
DEJA = [r"$240\,300$", r"$307\,052$", r"$368\,514$", r"$85\,999$", r"$27\,436$", r"$41\,000$"]
controle_donnees(DON, DEJA, "240 300, 307 052, 368 514, 85 999, 27 436, 41 000")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
