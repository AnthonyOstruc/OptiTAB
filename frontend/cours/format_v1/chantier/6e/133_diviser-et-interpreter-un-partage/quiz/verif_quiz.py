# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Diviser et interpréter un partage » (6e, notion 133).

Divisions euclidiennes et décimales recalculées ; divisions posées des figures refaites chiffre par chiffre (même
méthode que le cours : premier nombre qui contient le diviseur, soustraction, chiffre abaissé, zéro au quotient) ;
objets comptés dans les figures (tulipes, jetons, œufs, places des bancs) ; diviseurs et critères ; abscisses de la
demi-droite des quotients ; appariements et rangement uniques ; données absentes du cours, des exercices et de la
fiche ; figures d'énoncé sans la réponse ; jamais « brevet » avant la 3e.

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
POINTS = getattr(V.FIGM, "POINTS", {})
EXO = V.QUIZ["quiz"][-1]
EQ = {q["id"]: q for q in EXO["questions"]}
BS = chr(92)


def norm(s_):
    s_ = s_.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace(BS + "tfrac", BS + "frac").replace("$", "").replace("’", "'")
    for p_ in (BS + ",", BS + ";", BS + " ", BS + "displaystyle", BS + "left", BS + "right"):
        s_ = s_.replace(p_, "")
    return re.sub(r"\s+", "", s_)


def textes(code):
    return [s_.replace("\\strut ", "") for s_ in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


def valeur(s_):
    r"""Expression LaTeX simple (décimaux à virgule, \frac{a}{b}, +, -, \times, parenthèses) en fraction exacte."""
    e_ = norm(s_).replace(BS + "times", "*").replace(BS + "div", "/").replace(BS + "cdot", "*")
    e_ = re.sub(BS + BS + r"frac\{([^{}]+)\}\{([^{}]+)\}", r"(Fr(\1)/Fr(\2))", e_)
    e_ = re.sub(r"(\d+)\{,\}(\d+)", r"Fr('\1.\2')", e_)
    e_ = re.sub(r"(?<![\w'.])(\d+)(?![\w'.])", r"Fr(\1)", e_)
    return eval(e_, {"Fr": Fr})


def appariements(applicable):
    m = len(applicable)
    return sum(all(applicable[i][p[i]] for i in range(m)) for p in itertools.permutations(range(m)))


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
V.ok(not [q_["id"] for q_ in V.QUESTIONS for e_ in q_.get("etapes", []) if not (e_.endswith(".$") or re.fullmatch(r"\$[^$]+\$", e_))],
     "étapes d'ordre : phrases terminées par un point dans la formule (pas de point seul en début de ligne) ; nombres seuls sans point")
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
QZ = V.QUIZ["quiz"][:-1]
V.ok(len(QZ) == 2 and QZ[0]["parties"] + QZ[1]["parties"] == PP and QZ[0]["parties"] and QZ[1]["parties"],
     f"2 quiz de cours ({len(QZ[0]['parties'])} + {len(QZ[1]['parties'])} parties, dans l'ordre du cours) puis l'épreuve")
V.ok(all(4 <= bl["duree"] <= 8 for bl in QZ), "durées : 4 à 8 min par quiz")
for bl in QZ:
    types = [q_["type"] for q_ in bl["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {bl['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q_["niveau"][0] for q_ in bl["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {bl['titre']} » : Découverte → Entraînement → Approfondissement")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == PP, "l'épreuve porte sur toutes les parties")
V.ok(6 <= len(EXO["questions"]) <= 10 and {q_["partie"] for q_ in EXO["questions"]} == set(PP),
     f"l'épreuve a {len(EXO['questions'])} questions qui couvrent toutes les parties")
nivx = [q_["niveau"][0] for q_ in EXO["questions"]]
V.ok(nivx == sorted(nivx, key="DEA".index) and set(nivx) == set("DEA"), "épreuve : Découverte → Entraînement → Approfondissement")
V.ok(EXO["duree"] <= 20 and not EXO.get("contexte_figure"), "épreuve : 20 min au plus ; pas de figure de contexte")
V.ok("{" not in EXO["titre"] and "^" not in EXO["titre"] and "$" not in EXO["titre"], "titre de l'épreuve en texte simple")
vfs = [q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf"]
V.ok(vfs.count(True) >= 2 and vfs.count(False) >= 2, "vrai-faux : réponses vraies et fausses mêlées")
tout_quiz = " ".join(str(v_) for q_ in V.QUESTIONS for v_ in q_.values()) + EXO["contexte"] + EXO["titre"] + EXO["intro"] + \
    " ".join(bl["titre"] + bl["intro"] for bl in QZ)
V.ok("brevet" not in tout_quiz.lower(), "jamais « brevet » avant la 3e")
enonces = " ".join(q_["enonce"] + " " + " ".join(q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", []) + q_.get("etapes", []))
                   for q_ in V.QUESTIONS) + " " + EXO["contexte"]


def controle_donnees(donnees, deja, libelle):
    absentes = [d for d in donnees if norm(d) not in norm(enonces)]
    V.ok(not absentes, f"les {len(donnees)} données contrôlées figurent bien dans les énoncés {absentes}")
    reprises = [d for d in donnees if norm(d) in norm(tout)]
    V.ok(not reprises, f"aucune des {len(donnees)} données des énoncés n'est reprise des sources {reprises}")
    manq = [d for d in deja if norm(d) not in norm(tout)]
    V.ok(not manq and not [d for d in deja if norm(d) in norm(enonces)],
         f"exemples relevés dans les sources ({libelle}) : aucun n'est repris {manq}")


def fin_figures():
    V.titre("Figures")
    larg = [nom for nom, code in FIG.items() for s_ in textes(code) if "\\lt" in s_ or "\\gt" in s_]
    V.ok(not larg, f"aucune commande \\lt ou \\gt dans les figures {larg}")
    attendues = sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + [q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")])
    V.ok(sorted(FIG) == attendues, f"{len(FIG)} figures : un corrigé par question (+ figures d'énoncé)")
NB = chr(0xa0)
FM = V.FIGM

# --- données absentes des sources
controle_donnees([r"$36$ tulipes", r"$4$ vases", r"$58$ jetons", r"58 = 7 \times 7 + 9", r"$946$ par $26$", r"$89$ œufs",
                  r"89 = 6 \times 14 + 5", r"$315$", r"$322$", r"$329$", r"$17$ € entre $5$ enfants", r"$7\,390$", r"nombre $28$",
                  r"17 \div 8", r"11 \div 5", r"9 \div 4", r"7 \div 3", r"12 \div 5", r"$230$ pages", r"$237$", r"$1\,442$",
                  r"bancs de $6$ places", r"$22$ L", r"$8$ carafes", r"38 \div 4", r"$210$", r"$6{,}67$"],
                 [r"$35$ billes", r"29 = 6 \times 4 + 5", r"$102$ personnes", r"13 \div 4", r"1\,845 \div 9", r"$150$ cahiers",
                  r"$214$ élèves", r"$47$ billes", r"$84$ salades", r"$250$ photos", r"875 \div 23", r"$157$ cartes"],
                 "35 billes, 29 jetons, 102 personnes, 13 ÷ 4, 1 845 ÷ 9, 150 cahiers, 214 élèves, 47 billes, 84 salades, 250 photos, 875 ÷ 23, 157 cartes")


def posee(dividende, diviseur):
    """Division posée comme dans le cours : lignes (texte, rang du dernier chiffre, soustraction ?), quotient, reste."""
    ch = dividende.replace("o", "0").replace(",", "")
    nd = len(dividende.split(",")[1]) if "," in dividende else 0
    n_, d_ = len(ch), int(diviseur)
    k = 1
    while int(ch[:k]) < d_ and k < n_:
        k += 1
    cur, txt, p_ = int(ch[:k]), ch[:k], n_ - k
    lignes, qd, prem = [], [], True
    while True:
        q_ = cur // d_
        qd.append((p_, q_))
        if q_ == 0 and p_ > 0:
            txt += ch[n_ - p_]
            cur = int(txt)
            p_ -= 1
            continue
        if not prem:
            lignes.append((txt, p_, False))
        prem = False
        lignes.append((str(q_ * d_), p_, True))
        r_ = cur - q_ * d_
        if p_ == 0:
            lignes.append((str(r_), 0, False))
            break
        txt = str(r_) + ch[n_ - p_]
        cur = int(txt)
        p_ -= 1
    ent = "".join(str(q_) for p_, q_ in qd if p_ >= nd) or "0"
    dec = "".join(str(q_) for p_, q_ in qd if p_ < nd)
    return lignes, ent + ("," + dec if dec else ""), r_


def controle_pose(nom, quotient_attendu, reste_attendu):
    div_, dv_, q_fig, lignes_fig = FM.OPS[nom]
    lignes, q_, r_ = posee(div_, dv_)
    if r_ and "," in div_:
        q_ += r"\ldots"
    V.ok(lignes == lignes_fig and q_ == q_fig and q_.replace(r"\ldots", "") == quotient_attendu and r_ == reste_attendu,
         f"{nom} : division posée {div_.replace('o', '0')} ÷ {dv_} relue ligne par ligne (quotient {q_}, reste {r_})")


# ================================================================ quiz 1
V.titre("Quiz 1 : deux sens, division euclidienne, interpréter")
V.cle(Q["a1"], [c_.startswith(r"$9$ tulipes par") for c_ in Q["a1"]["choix"]])
V.ok(36 // 4 == 9 and 36 % 4 == 0 and FM.BOITES["a1_enonce"] == [36, 4] and FIG["a1_enonce"].count("circle (.075)") == 36
     and FIG["a1_enonce"].count("line width=.8pt,fill=otSky]") == 4, "a1 : 36 tulipes et 4 vases dessinés dans l'énoncé")
V.ok(FIG["a1_corrige"].count("circle (.075)") == 36 and FM.BOITES["a1_corrige"] == [9] * 4 and FIG["a1_corrige"].count("line width=.8pt,fill=otSky]") == 4,
     "a1 : 4 vases de 9 tulipes dans le corrigé")
V.vf(Q["a2"], 9 < 7)
V.ok(7 * 7 + 9 == 58 and divmod(58, 7) == (8, 2) and FM.PAQUETS["a2_enonce"] == (7, 9) and FM.PAQUETS["a2_corrige"] == (8, 2)
     and FIG["a2_enonce"].count("circle (.065)") == 58 and FIG["a2_corrige"].count("circle (.065)") == 58,
     "a2 : égalité juste mais reste 9 > 7 ; 58 jetons dessinés (7 paquets + 9, puis 8 paquets + 2)")
V.saisies(Q["a3"], sp.Integer(946 % 26))
controle_pose("a3_corrige", "36", 10)
V.ok(26 * 36 + 10 == 946 and [26 * k for k in range(1, 5)] == [26, 52, 78, 104], "a3 : 946 = 26 × 36 + 10 ; multiples 26, 52, 78, 104")
q, r = divmod(89, 6)
rep = [q, q + 1, r, 6 - r]
D_ = [valeur(d_) for d_ in Q["a4"]["droite"]]
V.ok((q, r) == (14, 5) and rep == D_ and appariements([[a_ == d_ for d_ in D_] for a_ in rep]) == 1,
     "a4 : 14 boîtes pleines, 15 boîtes, 5 œufs, 1 place vide ; un seul appariement")
V.ok(FM.BOITES["a4_corrige"] == [6] * 14 + [5] and FIG["a4_corrige"].count("ellipse (.1 and .115)") == 89
     and FIG["a4_corrige"].count("circle (.1)") == 1, "a4 : 15 boîtes dessinées, 89 œufs et 1 place vide")
choix = [valeur(c_) for c_ in Q["a5"]["choix"]]
V.cle(Q["a5"], [c_ // 15 == 21 for c_ in choix])
V.ok(sorted(choix) == [a_ for a_, _, _ in FM.A5_LIGNES] and all(m1 == 15 * (a_ // 15) and m2 == m1 + 15 and m1 <= a_ < m2 for a_, m1, m2 in FM.A5_LIGNES),
     "a5 : tableau des encadrements entre multiples consécutifs de 15")

# ================================================================ quiz 2
V.titre("Quiz 2 : après la virgule, multiples, problèmes")
V.cle(Q["b1"], [valeur(c_.replace(NB, " ").replace(" €", "")) == Fr(17, 5) for c_ in Q["b1"]["choix"]])
controle_pose("b1_corrige", "3,4", 0)
V.vf(Q["b2"], 7390 % 2 == 0 and 7390 % 5 == 0 and 7390 % 10 == 0)
div28 = [d_ for d_ in range(1, 29) if 28 % d_ == 0]
V.saisies(Q["b3"], sp.Integer(len(div28)))
V.ok(FM.B3_DIV == div28 and all(FM.B3_DIV[i] * FM.B3_DIV[5 - i] == 28 for i in range(3)) and all(28 % k for k in (3, 5, 6)),
     "b3 : diviseurs 1, 2, 4, 7, 14, 28 ; paires reliées de produit 28 ; 3, 5, 6 ne divisent pas")
et = [valeur(e_) for e_ in Q["b4"]["etapes"]]
V.ok(et == sorted(et) and len(set(et)) == 5, "b4 : 17/8 < 11/5 < 9/4 < 7/3 < 12/5 (étapes dans l'ordre croissant, toutes différentes)")
V.ok(len(FM.QUOTIENTS) == 5 and all(abs(x_ - float((v_ - 2) * Fr(FM.B4_U))) < 1e-9 and "(%s,0) circle" % f"{x_:.4f}".rstrip("0").rstrip(".") in FIG["b4_corrige"]
                                    for v_, x_ in FM.QUOTIENTS.values()) and sorted(v_ for v_, _ in FM.QUOTIENTS.values()) == et,
     "b4 : points placés à leur abscisse sur la demi-droite (2 à 2,5)")
q, r = divmod(230, 12)
V.cle(Q["b5"], [q == 19, r == 2, q + (1 if r else 0) == 20, q + (1 if r else 0) == 19, r == 0])
V.ok(abs(FM.B5[1] - FM.B5[0] * r / 12) < 1e-12 and FIG["b5_corrige"].count("--") >= 19, "b5 : 19 jours pleins, 20e jour rempli à 2/12 dans la figure")

# ================================================================ épreuve
V.titre("Épreuve : le grand concert des chorales")
ctx = EXO["contexte"].replace(NB, " ")
V.ok(r"$237$ choristes" in ctx and "Sept chorales" in ctx, "contexte : 7 chorales, 237 choristes")
V.vf(EQ["x1"], True)
V.ok(r"237 \div 8" in EQ["x1"]["explication"] and r"$237 \div 8$" in FIG["x1_corrige"], "x1 : le calcul 237 ÷ 8 (on cherche le nombre de rangées)")
V.ok(r"faire\\des groupes" in FIG["x1_corrige"] and r"$8$ choristes" in FIG["x1_corrige"], "x1 : tableau des deux sens, ligne « faire des groupes » en vert")


def egalite(c_):
    m_ = re.fullmatch(r"\$(\d+) = (\d+) \\times (\d+) ([+-]) (\d+)\$", c_)
    a_, b_, q_, s_, r_ = int(m_[1]), int(m_[2]), int(m_[3]), m_[4], int(m_[5])
    return a_ == b_ * q_ + (r_ if s_ == "+" else -r_) and b_ == 8 and s_ == "+" and r_ < b_ and a_ == 237


V.cle(EQ["x2"], [egalite(c_) for c_ in EQ["x2"]["choix"]])
V.ok(all(eval(c_.strip("$").split("=")[1].replace(BS + "times", "*")) == 237 for c_ in EQ["x2"]["choix"]), "x2 : les quatre égalités proposées sont justes (le piège est le reste)")
V.ok("(4.68,0) circle" in FIG["x2_corrige"] and (237 - 224) * .36 == 4.68, "x2 : 237 placé entre 8 × 29 et 8 × 30")
V.saisies(EQ["x3"], sp.Integer(1442 // 7))
controle_pose("x3_corrige", "206", 0)
q, r = divmod(237, 6)
V.cle(EQ["x4"], [valeur(c_) == q + (1 if r else 0) for c_ in EQ["x4"]["choix"]])
V.ok((q, r) == (39, 3) and Fr(237, 6) == Fr("39.5") and FM.BOITES["x4_corrige"] == [6, 6, 6, 6, 3]
     and FIG["x4_corrige"].count("circle (.055)") == 30, "x4 : 39 bancs complets + 1 banc de 3 ; leurre 39,5 = 237 ÷ 6")
V.saisies(EQ["x5"], sp.Rational(22, 8))
controle_pose("x5_corrige", "2,75", 0)
q, r = divmod(38, 4)
rep = [q, q + 1, r, Fr(38, 4)]
D_ = [valeur(d_) for d_ in EQ["x6"]["droite"]]
V.ok(rep == D_ and appariements([[a_ == d_ for d_ in D_] for a_ in rep]) == 1, "x6 : 9, 10, 2 et 9,5 ; un seul appariement")
choix = [valeur(c_) for c_ in EQ["x7"]["choix"]]
V.cle(EQ["x7"], [210 % c_ == 0 for c_ in choix])
V.ok(sorted(choix) == FM.X7_PILES, "x7 : le tableau reprend les cinq tailles de piles")
V.vf(EQ["x8"], 3 * Fr("6.67") <= 20)
controle_pose("x8_corrige", "6,66", 2)
V.ok(3 * Fr("6.67") == Fr("20.01") and 3 * Fr("6.66") == Fr("19.98"), "x8 : 3 × 6,67 = 20,01 ; 3 × 6,66 = 19,98")

fin_figures()
V.ok(not [n_ for n_ in ("a1_enonce", "a2_enonce") if "otGreen" in FIG[n_]] and "$9$" not in FIG["a1_enonce"] and "$8$ paquets" not in FIG["a2_enonce"],
     "figures d'énoncé : sans vert et sans la réponse")
V.fin()
