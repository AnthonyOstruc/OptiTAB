# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Lire et écrire jusqu’à 10 000 » (CE2, notion 333).

Vérifications : pièces du matériel recomptées dans les schémas, valeurs des chiffres recalculées, décompositions,
écritures en lettres produites par un programme (orthographe rectifiée de 1990), suites recalculées.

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
# ---------------------------------------------------------------- outils propres au quiz 333
scan_relations(8)
TB = FM.TABLEAUX
FO = FM.FORMES
RANGS = (1000, 100, 10, 1)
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


def moins_mille(k, fin):
    c_, r_ = divmod(k, 100)
    mots = []
    if c_:
        mots.append("cent" if c_ == 1 else UN[c_] + "-cent" + ("s" if r_ == 0 and fin else ""))
    if r_:
        mots.append(moins_cent(r_))
    return "-".join(mots)


def lettres(n_):
    """Écriture en lettres (orthographe rectifiée de 1990 : traits d'union partout), de 1 à 10 000."""
    m_, r_ = divmod(n_, 1000)
    mots = []
    if m_:
        mots.append("mille" if m_ == 1 else moins_mille(m_, False) + "-mille")
    if r_:
        mots.append(moins_mille(r_, True))
    return "-".join(mots)


V.ok(lettres(80) == "quatre-vingts" and lettres(1081) == "mille-quatre-vingt-un" and lettres(200) == "deux-cents"
     and lettres(2201) == "deux-mille-deux-cent-un" and lettres(71) == "soixante-et-onze" and lettres(10000) == "dix-mille"
     and lettres(3021) == "trois-mille-vingt-et-un", "outil : écriture en lettres testée (quatre-vingts, deux-cents, -et-un, dix-mille)")


def chiffres(n_):
    return [n_ // 1000 % 10, n_ // 100 % 10, n_ // 10 % 10, n_ % 10]


def pieces(nom):
    return [len(re.findall(r"^%% piece:%s$" % r_, FIG[nom], re.M)) for r_ in "MCDU"]


def decompose(n_, d_):
    """La somme d_ est-elle la décomposition de n_ par rangs (un terme par chiffre non nul, dans l'ordre) ?"""
    termes = [int(t_) for t_ in norm(d_).rstrip(".").split("+")]
    return termes == [c_ * r_ for c_, r_ in zip(chiffres(n_), RANGS) if c_]


def ligne_tab(n_):
    return ["$%d$" % c_ for c_ in chiffres(n_)]


# ================================================================ quiz 1
V.titre("Quiz 1 : groupes et valeur des chiffres")
q = Q["a1"]
m1 = FO["a1_enonce"]["materiel"]
v1 = sum(c_ * r_ for c_, r_ in zip(m1, RANGS))
V.cle(q, [entier(c_) == v1 for c_ in q["choix"]])
V.ok(m1 == pieces("a1_enonce") == pieces("a1_corrige") == [2, 4, 3, 6] and TB["a1_corrige"][1] == ligne_tab(v1)
     and entier(q["choix"][3]) == sum(m1) and sorted(str(entier(c_)) for c_ in q["choix"][:3]) == sorted(["2436", "6342", "2346"]),
     f"a1 : pièces dessinées {m1} (gros cubes, plaques, barres, petits cubes) : {v1} ; pièges : {sum(m1)} pièces, chiffres inversés")

q = Q["a2"]
n2, d2, v2 = nombres(q["enonce"])
V.vf(q, d2 * RANGS[chiffres(n2).index(d2)] == v2)
V.ok(chiffres(n2).count(d2) == 1 and TB["a2_corrige"][1][1:] == ligne_tab(n2)
     and [entier(c_) for c_ in TB["a2_corrige"][2][1:]] == [c_ * r_ for c_, r_ in zip(chiffres(n2), RANGS)],
     f"a2 : {n2} : le {d2} est aux centaines, il vaut {d2 * 100} ; tableau chiffres / valeurs recalculé")

q = Q["a3"]
g3 = [entier(g_) for g_ in q["gauche"]]
app = [[decompose(n_, d_) for d_ in q["droite"]] for n_ in g3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and len({"".join(sorted(str(n_))) for n_ in g3}) == 1,
     f"a3 : {g3} ont les mêmes chiffres ; chaque décomposition par rangs recalculée ; appariement unique")
V.ok([entier(l_[0]) for l_ in TB["a3_corrige"][1:]] == g3
     and all([entier(c_) for c_ in l_[1:]] == [c_ * r_ for c_, r_ in zip(chiffres(entier(l_[0])), RANGS)] for l_ in TB["a3_corrige"][1:]),
     "a3 : tableau du corrigé (valeur de chaque chiffre selon son rang) recalculé")

q = Q["a4"]
m4 = FO["a4_enonce"]["materiel"]
v4 = sum(c_ * r_ for c_, r_ in zip(m4, RANGS))
V.vf(q, v4 == nombres(q["enonce"])[0])
V.ok(m4 == pieces("a4_enonce") == pieces("a4_corrige") == [1, 3, 0, 5] and sum(m4) == nombres(q["enonce"])[0] == 9
     and TB["a4_corrige"][1] == ligne_tab(v4) and v4 == 1305,
     f"a4 : {sum(m4)} pièces dessinées mais {v4} objets (aucune barre : 0 dizaine)")

q = Q["a5"]
n5 = nombres(q["enonce"])[0]
ch5 = chiffres(n5)


def vaut(n_, d_):
    return d_ * RANGS[chiffres(n_).index(d_)]


c5 = q["choix"]
V.cle(q, [nombres(c5[0]) == [ch5[1]], vaut(n5, nombres(c5[1])[0]) == nombres(c5[1])[1], nombres(c5[2]) == [ch5[2]],
          relation(formules(c5[3])[0]) and decompose(n5, formules(c5[3])[0].split("=")[1]),
          vaut(n5, nombres(c5[4])[0]) == nombres(c5[4])[1]])
V.ok(len(set(ch5)) == 4 and TB["a5_corrige"][1][1:] == ligne_tab(n5) and "centaines" in c5[0] and "dizaines" in c5[2],
     f"a5 : {n5} : chiffres {ch5} tous différents (valeur de chacun sans ambiguïté) ; tableau recalculé")

interdits_enonces({"a1_enonce": ["2436", "milliers"], "a4_enonce": ["1305", "objets"]})

# ================================================================ quiz 2
V.titre("Quiz 2 : zéros, lettres et suites")
q = Q["b1"]
mot1, n1 = guillemets(q["enonce"])[0], entier(formules(q["enonce"])[0])
V.vf(q, lettres(n1) == mot1)
V.ok(TB["b1_corrige"][1] == ligne_tab(n1) and FO["b1_corrige"]["mots"] == [("trois-mille", [0]), ("quarante", [2, 3])]
     and lettres(3000) == "trois-mille" and lettres(40) == "quarante",
     f"b1 : « {mot1} » = {n1} ; accolades : trois-mille → M, quarante → D et U ; zéro au rang vide des centaines")

q = Q["b2"]
n_b2 = entier(formules(q["enonce"])[0])
V.cle(q, [c_ == lettres(n_b2) for c_ in q["choix"]])
V.ok(FO["b2_corrige"]["morceaux"] == [(2, lettres(2000)), (300, lettres(300))] and lettres(2000) + "-" + lettres(300) == lettres(n_b2),
     f"b2 : {n_b2} = deux morceaux (2 | 300) : {lettres(n_b2)} ; pièges : cent sans s, mille avec s, deux-mille-trente")

q = Q["b3"]
e3 = [entier(e_) for e_ in q["etapes"]]
V.ok(all(b_ - a_ == 100 for a_, b_ in zip(e3, e3[1:])) and FO["b3_corrige"]["suite"] == e3 and 5000 in e3,
     f"b3 : suite de cent en cent {e3}, passage du millier (4 900 → 5 000)")

q = Q["b4"]
mot4, n4 = guillemets(q["enonce"])[0], entier(formules(q["enonce"])[0])
V.vf(q, lettres(n4) == mot4)
V.ok(lettres(8006) == mot4 and lettres(n4) == "huit-mille-six-cents" and TB["b4_corrige"][1] == ligne_tab(8006)
     and FO["b4_corrige"]["mots"] == [("huit-mille", [0]), ("six", [3])],
     f"b4 : « {mot4} » = 8006 ; {n4} se lit {lettres(n4)}")

q = Q["b5"]
s5 = nombres(q["enonce"])
suiv = s5[-1] + (s5[1] - s5[0])
V.saisies(q, sp.Integer(suiv))
V.ok(s5[1] - s5[0] == s5[2] - s5[1] == 10 and FO["b5_corrige"]["suite"] == s5 + [suiv]
     and [int(r_) for r_ in q["refusees"]] == [s5[-1] + 1, 39100, suiv + 10],
     f"b5 : de dix en dix {s5} → {suiv} (deux échanges) ; refusées : +1, « 39 » suivi de « 100 », un pas de trop")

# ================================================================ données
V.titre("Données")
DON = [r"$7\,385$", r"$6\,213$", r"$3\,621$", r"$4\,708$", r"trois-mille-quarante", r"$2\,300$", r"$4\,700$",
       r"huit-mille-six", r"$3\,970$", r"$2\,436$"]
DEJA = [r"$3\,527$", r"$4\,076$", r"$4\,706$", r"$5\,726$", r"$3\,999$", r"$7\,008$", r"$6\,304$"]
controle_donnees(DON, DEJA, "3 527, 4 076, 4 706, 5 726, 3 999, 7 008, 6 304")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
