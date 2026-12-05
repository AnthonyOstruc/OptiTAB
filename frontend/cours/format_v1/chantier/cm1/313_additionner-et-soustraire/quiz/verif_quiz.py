# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Additionner et soustraire » (CM1, notion 313).

Opérations recalculées ; retenues et quantités après échanges refaites ; bandes proportionnelles ; choix de
l'opération ; parenthèses et calcul de tête ; compléments ; histoire en étapes ; données absentes des sources.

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
# ---------------------------------------------------------------- outils propres au quiz 313
FO = FM.FORMES
TB = FM.TABLEAUX
scan_relations(40)


def chiffres_(n_, k_):
    return [int(c_) for c_ in str(n_).zfill(k_)]


def echanges_(a_, b_):
    """Quantités après échanges, recalculées indépendamment : on emprunte au premier rang non vide à gauche."""
    k_ = len(str(a_))
    A, B = chiffres_(a_, k_), chiffres_(b_, k_)
    h_ = A[:]
    for j_ in reversed(range(k_)):
        if h_[j_] < B[j_]:
            g_ = max(i_ for i_ in range(j_) if h_[i_] > 0)
            h_[g_] -= 1
            for z_ in range(g_ + 1, j_):
                h_[z_] = 9
            h_[j_] += 10
    assert sum(v_ * 10 ** (k_ - 1 - i_) for i_, v_ in enumerate(h_)) == a_ and all(x_ >= y_ for x_, y_ in zip(h_, B))
    return h_


def retenues_(a_, b_):
    k_ = max(len(str(a_)), len(str(b_)))
    A, B = chiffres_(a_, k_), chiffres_(b_, k_)
    c_, n_ = 0, 0
    for j_ in reversed(range(k_)):
        c_ = (A[j_] + B[j_] + c_) // 10
        n_ += c_
    return n_


def petit_du_grand(a_, b_):
    k_ = len(str(a_))
    return int("".join(str(abs(x_ - y_)) for x_, y_ in zip(chiffres_(a_, k_), chiffres_(b_, k_))))


def sans_rendre(a_, b_):
    """Échanger sans retirer l'unité au rang de gauche."""
    k_ = len(str(a_))
    return int("".join(str(x_ - y_ + (10 if x_ < y_ else 0)) for x_, y_ in zip(chiffres_(a_, k_), chiffres_(b_, k_))))


def quantites(t_):
    return [entier(f_) for f_ in formules(t_)]


# ================================================================ quiz 1
V.titre("Quiz 1 : choisir l'opération, poser les calculs")
q = Q["y1"]
grand, ecart = nombres(q["enonce"])
v1 = [entier(c_) for c_ in q["choix"]]
V.cle(q, [v_ == grand - ecart for v_ in v1])
V.ok(v1[1:] == [grand + ecart, petit_du_grand(grand, ecart), sans_rendre(grand, ecart)],
     f"y1 : pièges recalculés = addition {grand + ecart}, petit chiffre ôté du grand, échange sans rendre")
L_, W_ = FO["y1_corrige"]["longueurs"], FO["y1_corrige"]["valeurs"]
V.ok(W_ == [grand, grand - ecart, ecart] and all(abs(l_ / w_ - L_[0] / W_[0]) < 1e-9 for l_, w_ in zip(L_, W_)),
     "y1 : bandes proportionnelles (Inès, Tom, écart)")

q = Q["y2"]
f2 = formules(q["enonce"])
a2, b2 = [entier(m_) for m_ in f2[0].split("+")]
V.vf(q, a2 + b2 == entier(f2[1]) and retenues_(a2, b2) == 4 and "quatre retenues" in q["enonce"])
V.ok(FO["y2_corrige"]["resultat"] == a2 + b2 and sum(FO["y2_corrige"]["retenues"]) == retenues_(a2, b2) == 4,
     "y2 : addition posée recalculée, quatre retenues dans le schéma")

q = Q["y3"]
op3 = [[entier(m_) for m_ in f_.split("-")] for g_ in q["gauche"] for f_ in formules(g_)]
dr3 = [quantites(d_) for d_ in q["droite"]]
app = [[echanges_(a_, b_) == d_ for d_ in dr3] for a_, b_ in op3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, "y3 : quantités après échanges recalculées, appariement unique")
V.ok(all(sum(v_ * 10 ** (3 - i_) for i_, v_ in enumerate(d_)) == a_ for d_, (a_, _b) in zip(dr3, op3)),
     "y3 : chaque écriture garde la valeur du nombre du haut")
V.ok([[entier(c_) for c_ in l_[1:]] for l_ in TB["y3_corrige"][1:]] == dr3, "y3 : tableau du corrigé conforme")

q = Q["y4"]
f4 = formules(q["enonce"])
a4, b4 = [entier(m_) for m_ in f4[0].split("-")]
d4 = [entier(m_) for m_ in f4[2:6]]
V.ok(entier(f4[1]) == a4, "y4 : le nombre remplacé est bien le nombre du haut")
V.vf(q, sum(v_ * 10 ** (3 - i_) for i_, v_ in enumerate(d4)) == a4)
V.ok(FO["y4_corrige"]["haut"] == echanges_(a4, b4) == [4, 9, 9, 10] and FO["y4_corrige"]["resultat"] == a4 - b4 == 2626
     and sum(v_ * 10 ** (3 - i_) for i_, v_ in enumerate(d4)) == 5110,
     "y4 : 5 000 = 4 M 9 C 9 D 10 U ; l'écriture proposée vaut 5 110 ; différence 2 626")

q = Q["y5"]
# opération attendue de chaque situation : reste -> soustraction ; « de plus que » et on cherche le plus petit ->
# soustraction ; réunir (« en tout ») -> addition ; « de moins que » et on cherche le plus grand -> addition.
SIT = [("-", "reste"), ("-", "de plus que"), ("+", "en tout"), ("+", "de moins que"), ("-", "reste")]
V.ok(all(m_ in c_ for (_o, m_), c_ in zip(SIT, q["choix"])), "y5 : mots-clés des situations relevés")
V.cle(q, [o_ == "-" for o_, _m in SIT])
calc5 = []
for (o_, _m), c_ in zip(SIT, q["choix"]):
    a_, b_ = nombres(c_)
    calc5.append(r"$%d %s %d = %d$" % (a_, o_, b_, a_ - b_ if o_ == "-" else a_ + b_))
V.ok([l_[1] for l_ in TB["y5_corrige"][1:]] == calc5, f"y5 : calculs du tableau = situations de l'énoncé {calc5}")

# ================================================================ quiz 2
V.titre("Quiz 2 : calculer de tête, vérifier, enchaîner")
q = Q["z1"]
n1 = nombres(q["enonce"])
V.vf(q, n1[0] + n1[1] == n1[4] and n1[0] + n1[2] - n1[3] == n1[4] and n1[2] - n1[3] == n1[1])
V.ok(FO["z1_corrige"]["vals"] == [n1[0], n1[0] + n1[2], n1[0] + n1[1]], "z1 : sauts 548 → 588 → 587 dans le schéma")

q = Q["z2"]
d2, cible = nombres(q["enonce"])
v2 = [entier(c_) for c_ in q["choix"]]
V.cle(q, [d2 + v_ == cible for v_ in v2])
V.ok(v2[1:] == [int("".join(str(10 - int(c_)) for c_ in str(d2))), cible - (d2 + 2), v2[0] - 100],
     "z2 : pièges = chaque chiffre complété à 10, premier saut oublié, centaine de moins")
ch2 = FO["z2_corrige"]
V.ok(ch2["vals"][0] == d2 and ch2["vals"][-1] == cible and sum(b_ - a_ for a_, b_ in zip(ch2["vals"], ch2["vals"][1:])) == v2[0]
     and [entier(o_) for o_ in ch2["ops"]] == [b_ - a_ for a_, b_ in zip(ch2["vals"], ch2["vals"][1:])],
     "z2 : sauts du schéma = 2 + 60 + 700")

q = Q["z3"]
v3 = [val(formules(e_)[0]) for e_ in q["etapes"]]
V.ok(v3 == sorted(v3) and len(set(v3)) == 5, f"z3 : résultats recalculés et rangés {[int(x_) for x_ in v3]}")
V.ok(val("800 - 370 - 130") == v3[0] != v3[-1], "z3 : sans parenthèses, 800 − 370 − 130 donne 300, pas 560")
V.ok([[norm(l_[0]), entier(l_[1])] for l_ in TB["z3_corrige"][1:]] == [[norm(e_), int(x_)] for e_, x_ in zip(q["etapes"], v3)],
     "z3 : tableau du corrigé rangé de même")

q = Q["z4"]
f4 = formules(q["enonce"])
a4, b4 = [entier(m_) for m_ in f4[0].split("-")]
lea = entier(f4[1])
V.vf(q, a4 - b4 == lea)
V.ok(lea + b4 - a4 == 100 and FO["z4_enonce"]["resultat"] == lea and FO["z4_enonce"]["haut"] == chiffres_(a4, 4)
     and FO["z4_corrige"]["haut"] == echanges_(a4, b4) == [6, 11, 10, 15] and FO["z4_corrige"]["resultat"] == a4 - b4,
     "z4 : calcul de Léa recopié tel quel ; 100 de trop ; échanges 6 M 11 C 10 D 15 U ; différence 4 346")

q = Q["z5"]
dep, desc, mont = nombres(q["enonce"])
V.saisies(q, sp.Integer(dep - desc + mont))
V.ok([int(r_) for r_ in q["refusees"]] == [dep + desc + mont, dep - desc - mont]
     and FO["z5_corrige"]["vals"] == [dep, dep - desc, dep - desc + mont],
     "z5 : refusées = tout additionner, tout soustraire ; étapes du schéma")

interdits_enonces({"z4_enonce": ["4346"]})

# ================================================================ données
V.titre("Données")
DON = [r"$231$", r"$27\,586$", r"$3\,050 - 1\,784$", r"$2\,374$", r"$326$", r"$548 + 39$", r"$238$", r"$612 - 297$",
       r"$7\,215 - 2\,869$", r"$638$"]
DEJA = [r"$486$", r"$4\,876$", r"$5\,003$", r"$643-198$", r"$1\,200$", r"$12\,480$"]
controle_donnees(DON, DEJA, "486, 4 876, 5 003, 643 − 198, 1 200, 12 480")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
