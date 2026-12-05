# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Soustraire en colonnes » (CE2, notion 337).

chaque soustraction posée refaite colonne par colonne, échanges recalculés (à travers les zéros),
additions de contrôle refaites, pièges recalculés (chiffres inversés, groupe ouvert sans diminuer, estimations)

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
# ---------------------------------------------------------------- outils propres au quiz 337
scan_relations(40)
TB = FM.TABLEAUX
FO = FM.FORMES


def chiffre(n_, r_):
    return n_ // 10 ** r_ % 10


def groupes(a_, b_):
    """Groupes du premier terme après les échanges, rang par rang (0 = unités) : on ouvre le premier groupe disponible
    à gauche ; les rangs vides traversés reçoivent dix groupes et en donnent un (il leur en reste neuf)."""
    g_ = [chiffre(a_, r_) for r_ in range(len(str(a_)))]
    for r_ in range(len(g_)):
        if g_[r_] < chiffre(b_, r_):
            k_ = next(j_ for j_ in range(r_ + 1, len(g_)) if g_[j_] > 0)
            g_[k_] -= 1
            for j_ in range(r_ + 1, k_):
                g_[j_] = 9
            g_[r_] += 10
    assert sum(v_ * 10 ** r_ for r_, v_ in enumerate(g_)) == a_
    return g_


def echanges(a_, b_):
    g_ = groupes(a_, b_)
    return {r_: v_ for r_, v_ in enumerate(g_) if v_ != chiffre(a_, r_)}


def posee(a_, b_):
    """Différence écrite colonne par colonne après les échanges (chaque chiffre entre 0 et 9)."""
    d_ = [v_ - chiffre(b_, r_) for r_, v_ in enumerate(groupes(a_, b_))]
    assert all(0 <= x_ <= 9 for x_ in d_)
    return sum(x_ * 10 ** r_ for r_, x_ in enumerate(d_))


def inverse(a_, b_):
    """Résultat obtenu en retirant le petit chiffre du grand dans chaque colonne, sans échange."""
    return sum(abs(chiffre(a_, r_) - chiffre(b_, r_)) * 10 ** r_ for r_ in range(len(str(a_))))


def sans_diminuer(a_, b_):
    """Résultat obtenu en ouvrant les groupes sans diminuer le rang qui les donne."""
    return sum((chiffre(a_, r_) - chiffre(b_, r_)) % 10 * 10 ** r_ for r_ in range(len(str(a_))))


def retenues(termes):
    ret, r_, c_ = {}, 0, 0
    while any(t_ // 10 ** r_ for t_ in termes) or c_:
        c_ = (sum(t_ // 10 ** r_ % 10 for t_ in termes) + c_) // 10
        if c_:
            ret[r_ + 1] = c_
        r_ += 1
    return ret


def termes(f_, signe):
    return [entier(x_) for x_ in f_.split(signe)]


# toutes les opérations posées des figures sont refaites
poses = [(nom, p_) for nom, d_ in FO.items() for p_ in d_.get("poses", [])]
subs = [p_ for _n, p_ in poses if p_["signe"] == "-"]
adds = [p_ for _n, p_ in poses if p_["signe"] == "+"]
V.ok(len(subs) == 11 and all(p_["resultat"] == posee(*p_["termes"]) == p_["termes"][0] - p_["termes"][1]
                             and p_["retenues"] == echanges(*p_["termes"]) and p_["barres"] == sorted(echanges(*p_["termes"]))
                             for p_ in subs),
     f"les {len(subs)} soustractions posées des figures : différences refaites colonne par colonne, échanges (chiffres barrés "
     "et nouveaux groupes) recalculés")
V.ok(len(adds) == 3 and all(p_["resultat"] == sum(p_["termes"]) and p_["retenues"] == retenues(p_["termes"]) for p_ in adds),
     f"les {len(adds)} additions de contrôle des figures : sommes et retenues recalculées")

# ================================================================ quiz 1
V.titre("Quiz 1 : poser et échanger")
q = Q["i1"]
a1, b1 = termes(formules(q["enonce"])[0], "-")
d1 = nombres(formules(q["enonce"])[2])[0]
r1 = len(str(b1)) - 1 - str(b1).index(str(d1))
V.cle(q, [nombres(c_)[0] == chiffre(a1, r1) for c_ in q["choix"]])
V.ok(sorted(nombres(c_)[0] for c_ in q["choix"]) == sorted(int(c_) for c_ in str(a1)) and len(set(str(a1))) == 4 and len(set(str(b1))) == 3
     and FO["i1_corrige"]["poses"][0]["termes"] == [a1, b1] and not echanges(a1, b1),
     f"i1 : {a1} - {b1} : le {d1} (rang {r1}) sous le chiffre {chiffre(a1, r1)} ; choix = les quatre chiffres de {a1} ; différence {a1 - b1}")

q = Q["i2"]
a2, b2 = termes(formules(q["enonce"])[0], "-")
dit2 = entier(formules(q["enonce"])[1])
V.vf(q, not echanges(a2, b2) and a2 - b2 == dit2)
V.ok(FO["i2_corrige"]["poses"][0]["termes"] == [a2, b2], f"i2 : {a2} - {b2} = {a2 - b2}, aucun échange")

q = Q["i3"]
P3 = [termes(formules(g_)[0], "-") for g_ in q["gauche"]]
app = [[a_ - b_ == entier(d_) for d_ in q["droite"]] for a_, b_ in P3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1
     and [p_["termes"] for p_ in FO["i3_corrige"]["poses"]] == P3 and all(echanges(*p_) for p_ in P3)
     and any(chiffre(a_, 1) == 0 and len(echanges(a_, b_)) >= 3 for a_, b_ in P3),
     f"i3 : différences {[a_ - b_ for a_, b_ in P3]}, chacune avec échange (dont un à travers un zéro) ; posées dans le corrigé ; appariement unique")
V.ok(sans_diminuer(5384, 2591) == 3893 and r"$3\,893$" in q["explication"] and [5384, 2591] in P3,
     "i3 : piège 3 893 = groupes ouverts sans diminuer le rang qui les donne")

q = Q["i4"]
a4, b4 = termes(formules(q["enonce"])[0], "-")
dit4 = entier(formules(q["enonce"])[1])
V.vf(q, a4 - b4 == dit4)
V.ok(dit4 == inverse(a4, b4) and echanges(a4, b4) == {0: 12, 1: 3, 2: 13, 3: 6} and FO["i4_corrige"]["poses"][0]["termes"] == [a4, b4],
     f"i4 : {a4} - {b4} = {a4 - b4} ; {dit4} = chiffres inversés dans chaque colonne")

q = Q["i5"]
a5, b5 = termes(formules(q["enonce"])[0], "-")
G5 = groupes(a5, b5)
c5 = q["choix"]
f5 = formules(c5[2])[0]
V.cle(q, [entier(c5[0]) == a5 - b5,
          "un millier" in c5[1] and chiffre(a5, 0) < chiffre(b5, 0) and chiffre(a5, 1) == chiffre(a5, 2) == 0,
          relation(f5) and nombres(f5) == [G5[0], chiffre(b5, 0), G5[0] - chiffre(b5, 0)],
          entier(c5[3]) == a5 - b5,
          nombres(c5[4])[-1] == G5[3]])
V.ok(G5 == [15, 9, 9, 5] and entier(c5[3]) == a5 - b5 + 1000 and FO["i5_corrige"]["poses"][0]["termes"] == [a5, b5],
     f"i5 : {a5} - {b5} = {a5 - b5}, groupes après échanges {G5[::-1]} (M, C, D, U) ; piège {entier(c5[3])} (millier non diminué)")

# ================================================================ quiz 2
V.titre("Quiz 2 : vérifier et estimer")
q = Q["j1"]
fj = formules(q["enonce"])
a6, b6 = termes(fj[0].split("=")[0], "-")
d6 = entier(fj[0].split("=")[1])
s6 = termes(fj[1], "+")
V.vf(q, s6 == [d6, b6] and sum(s6) == entier(fj[2]) == a6)
V.ok([p_["termes"] for p_ in FO["j1_corrige"]["poses"]] == [[a6, b6], [d6, b6]] and a6 - b6 == d6,
     f"j1 : {a6} - {b6} = {d6} ; contrôle {d6} + {b6} = {d6 + b6}")

q = Q["j2"]
a7, b7 = termes(formules(q["enonce"])[0], "-")
est = round(a7, -2) - round(b7, -2)
V.cle(q, [entier(c_) == est for c_ in q["choix"]])
V.ok(abs(a7 - b7 - est) <= 100 and [entier(l_[1]) for l_ in TB["j2_corrige"][1:]] == [round(a7, -2), round(b7, -2), est]
     and sorted(entier(c_) for c_ in q["choix"]) == sorted([est, a7 // 1000 * 1000 - b7 // 1000 * 1000, est // 10, round(a7, -2) + round(b7, -2)]),
     f"j2 : arrondis {round(a7, -2)} et {round(b7, -2)} : {est} ; exact {a7 - b7} ; pièges : milliers inférieurs, rang décalé, somme")

q = Q["j3"]
fe = formules(q["enonce"])[0]
a8, b8 = termes(fe.split("=")[0], "-")
d8 = entier(fe.split("=")[1])
E3 = q["etapes"]
t8 = [d8, b8]
R8 = retenues(t8)
cols = [[chiffre(t_, r_) for t_ in t8] + ([R8[r_]] if r_ in R8 else []) for r_ in range(4)]
V.ok(a8 - b8 == d8 and termes(formules(E3[0])[0], "+") == t8
     and all(relation(formules(E3[r_ + 1])[0]) and nombres(formules(E3[r_ + 1])[0])[:-1] == cols[r_] for r_ in range(4))
     and sum(t8) == a8 and entier(formules(E3[4])[1]) == a8 and R8 == {1: 1, 2: 1, 3: 1},
     f"j3 : contrôle {d8} + {b8} : colonnes {cols}, retenues {R8} : {sum(t8)} = premier terme ; étapes dans l'ordre du calcul")

q = Q["j4"]
fj4 = formules(q["enonce"])
a9, b9 = termes(fj4[0], "-")
dit9 = entier(fj4[1])
s9 = termes(fj4[2], "+")
V.vf(q, sum(s9) == entier(fj4[3]))
V.ok(s9 == [dit9, b9] and entier(fj4[3]) == a9 and dit9 == a9 - b9 + 1000 and sum(s9) == a9 + 1000
     and [p_["termes"] for p_ in FO["j4_corrige"]["poses"]] == [s9, [a9, b9]] and groupes(a9, b9) == [13, 9, 10, 5],
     f"j4 : {a9} - {b9} = {a9 - b9} ; Malo {dit9} (millier non diminué) ; contrôle {dit9} + {b9} = {sum(s9)}, pas {a9}")

q = Q["j5"]
a10, b10 = nombres(q["enonce"])[:2]
V.saisies(q, sp.Integer(a10 - b10))
V.ok([int(r_) for r_ in q["refusees"]] == [inverse(a10, b10), a10 - b10 + 1000, a10 + b10]
     and echanges(a10, b10) == {0: 10, 1: 14, 2: 9, 3: 2} and FO["j5_corrige"]["poses"][0]["termes"] == [a10, b10]
     and abs(round(a10, -3) - round(b10, -2) - (a10 - b10)) <= 100
     and (round(b10, -2) - b10) + (round(a10, -3) - round(b10, -2)) + (a10 - round(a10, -3)) == a10 - b10,
     f"j5 : {a10} - {b10} = {a10 - b10} ; refusées : chiffres inversés, millier non diminué, addition ; bonds 14 + 1 700 + 50")

# ================================================================ données
V.titre("Données")
DON = [r"$5\,786 - 243$", r"$6\,947$", r"$3\,652$", r"$5\,384$", r"$7\,206$", r"$4\,513$", r"$7\,342$", r"$6\,005$",
       r"$5\,274$", r"$7\,912$", r"$3\,402$", r"$6\,103$", r"$3\,050$"]
DEJA = [r"2 764 − 1 321", r"5 003 − 2 768", r"4 000 − 1 257", r"5 041 − 368", r"2 500 − 740", r"$8\,000-3\,486$"]
controle_donnees(DON, DEJA, "2 764 − 1 321, 5 003 − 2 768, 4 000 − 1 257, 5 041 − 368, 2 500 − 740, 8 000 − 3 486")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
