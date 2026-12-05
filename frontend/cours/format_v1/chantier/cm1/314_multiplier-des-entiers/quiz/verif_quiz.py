# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Multiplier des entiers » (CM1, notion 314).

Produits recalculés ; retenues et produits partiels refaits ; pièges recalculés ; parenthèses et compensation ;
multiples de 10 ; problème en deux étapes ; données absentes des sources.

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
# ---------------------------------------------------------------- outils propres au quiz 314
FO = FM.FORMES
TB = FM.TABLEAUX
NU = FM.NUMERATIONS
scan_relations(40)


def sans_retenue(a_, b_):
    """Produit posé en oubliant d'ajouter les retenues : on n'écrit que le chiffre des unités de chaque produit,
    sauf au dernier rang."""
    ch_ = [int(c_) for c_ in str(a_)]
    return int(str(ch_[0] * b_) + "".join(str(d_ * b_ % 10) for d_ in ch_[1:]))


def retenues_mult(a_, b_):
    out, c_ = {}, 0
    ch_ = [int(x_) for x_ in reversed(str(a_))]
    for r_, d_ in enumerate(ch_):
        c_ = (d_ * b_ + c_) // 10
        if c_ and r_ + 1 < len(ch_):
            out[r_ + 1] = c_
    return out


def partiels_(a_, b_):
    return [a_ * int(d_) * 10 ** r_ for r_, d_ in enumerate(reversed(str(b_))) if d_ != "0"]


def facteurs(f_):
    return [entier(m_) for m_ in f_.split(BS + "times")]


# ================================================================ quiz 1
V.titre("Quiz 1 : groupes égaux, calcul de tête, retenues")
q = Q["a1"]
k1, g1 = nombres(q["enonce"])
v1 = [entier(c_) for c_ in q["choix"]]
V.cle(q, [v_ == k1 * g1 for v_ in v1])
V.ok(v1[1:] == [k1 + g1, (k1 - 1) * g1, int(str(k1 * (g1 // 10)) + str(k1 * (g1 % 10)))],
     "a1 : pièges = somme, une rangée oubliée, produits partiels collés (21 et 42)")
V.ok(FO["a1_corrige"] == {"groupes": k1, "taille": g1}, "a1 : 7 groupes de 36 dans le schéma")

q = Q["a2"]
f2 = formules(q["enonce"])[0]
V.vf(q, relation(f2))
n2 = facteurs(f2.split("=")[0])[0]
V.ok(NU["a2_corrige"] == [str(n2), str(n2 * 100)] and entier(f2.split("=")[1]) == n2 * 10,
     "a2 : tableau 305 puis 30 500 ; la proposition 3 050 vaut 305 × 10")

q = Q["a3"]
vg = [val(formules(g_)[0]) for g_ in q["gauche"]]
vd = [entier(d_) for d_ in q["droite"]]
app = [[a_ == b_ for b_ in vd] for a_ in vg]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, f"a3 : produits recalculés {[int(x_) for x_ in vg]}, appariement unique")
V.ok([entier(l_[2]) for l_ in TB["a3_corrige"][1:]] == vd, "a3 : tableau du corrigé conforme")

q = Q["a4"]
f4 = formules(q["enonce"])
a4, b4 = facteurs(f4[0])
V.vf(q, a4 * b4 == entier(f4[1]))
V.ok(FO["a4_corrige"]["retenues"] == retenues_mult(a4, b4) == {1: 4, 2: 5} and FO["a4_corrige"]["resultat"] == a4 * b4
     and sans_retenue(a4, b4) == 2892, "a4 : retenues 4 puis 5 ; sans retenues on écrirait 2 892")

q = Q["a5"]
V.cle(q, [relation(formules(c_)[0]) for c_ in q["choix"]])
V.ok(val("7 " + BS + "times 30 - 2") == 208 and 63 * 100 == 6300, "a5 : pièges = parenthèse ignorée (208), deux rangs au lieu d'un")
V.ok([norm(l_[0]) for l_ in TB["a5_corrige"][1:]] == [norm(formules(c_)[0].split("=")[0]) for c_ in q["choix"]],
     "a5 : tableau du corrigé = égalités de l'énoncé")

# ================================================================ quiz 2
V.titre("Quiz 2 : poser, modéliser, multiples")
q = Q["b1"]
f1 = formules(q["enonce"])
p0, p1, p2 = [val(f_) for f_ in f1]
V.vf(q, p1 + p2 == p0)
a1_, b1_ = facteurs(f1[0])
V.ok(FO["b1_corrige"]["partiels"] == partiels_(a1_, b1_) == [1012, 7590] and FO["b1_corrige"]["resultat"] == p0 == 8602
     and p1 + p2 == 1771, "b1 : produits partiels 1 012 et 7 590 ; piège 1 771")

q = Q["b2"]
(v2,) = nombres(q["enonce"])
V.ok("trois fois autant" in q["enonce"], "b2 : « trois fois autant » dans l'énoncé")
c2 = [entier(c_) for c_ in q["choix"]]
V.cle(q, [c_ == 3 * v2 for c_ in c2])
V.ok(c2[1:] == [v2 + 3, sans_retenue(v2, 3), 4 * v2] and FO["b2_corrige"] == {"poney": v2, "groupes": 3},
     "b2 : pièges = trois de plus, retenues oubliées, quatre groupes ; schéma de trois groupes")

q = Q["b3"]
a3_, b3_ = facteurs(formules(q["enonce"])[0])
e3 = [formules(e_) for e_ in q["etapes"]]
V.ok(val(e3[0][0].split("=")[0]) == a3_ * (b3_ % 10) and "0" in e3[1] and val(e3[2][0].split("=")[0]) == a3_ * (b3_ // 100 * 100)
     and val(e3[3][0].split("=")[1]) == a3_ * b3_ and str(b3_)[1] == "0",
     "b3 : unités, dizaines nulles, centaines, addition = 368 × 205 dans cet ordre")
V.ok(FO["b3_corrige"]["partiels"] == partiels_(a3_, b3_) and FO["b3_corrige"]["resultat"] == a3_ * b3_ == 75440,
     "b3 : multiplication posée du corrigé conforme")

q = Q["b4"]
f4b = formules(q["enonce"])
p4 = val(f4b[0])
V.vf(q, p4 % entier(f4b[1]) == 0)
V.ok(FO["b4_corrige"]["resultat"] == p4 == 810 and all(x_ % 10 for x_ in facteurs(f4b[0])),
     "b4 : 135 × 6 = 810 ; aucun facteur ne se termine par 0")

q = Q["b5"]
r5, f5, o5 = nombres(q["enonce"])
V.saisies(q, sp.Integer(r5 * f5 - o5))
V.ok([int(x_) for x_ in q["refusees"]] == [r5 * f5, r5 * f5 + o5] and FO["b5_corrige"]["partiels"] == partiels_(r5, f5) == [266, 760],
     "b5 : refusées = total sans soustraire, total plus les occupés ; produits partiels 266 et 760")

interdits_enonces({})

# ================================================================ données
V.titre("Données")
DON = [r"$305 \times 100$", r"$65 \times 4$", r"$476 \times 7$", r"$7 \times (30 - 2)$", r"$253 \times 34$", r"$185$",
       r"$368 \times 205$", r"$135 \times 6$", r"$645$"]
DEJA = [r"$548\times6$", r"$427\times36$", r"$146$", r"$24\times35$", r"$136\times5$", r"$18\times125$"]
controle_donnees(DON, DEJA, "548 × 6, 427 × 36, 146, 24 × 35, 136 × 5, 18 × 125")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
