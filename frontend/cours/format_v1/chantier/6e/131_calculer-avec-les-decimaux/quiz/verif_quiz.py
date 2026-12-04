# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Calculer avec les décimaux » (6e, notion 131).

Tous les calculs refaits en fractions exactes (sommes, différences, produits, quotients, calculs de tête, problèmes
d'achat) ; opérations posées des figures relues chiffre par chiffre (retenues des additions et des soustractions,
produits partiels, étapes des divisions, chiffres qui avancent ou reculent dans le tableau de numération) ;
appariements et rangements uniques ; données absentes du cours, des exercices et de la fiche ; jamais « brevet »
avant la 3e.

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
def d(s_):
    """« 2,90 » ou « 30,oo » (zéros ajoutés) → fraction exacte."""
    return Fr(s_.replace("o", "0").replace(",", "."))


def val(s_):
    """Choix LaTeX éventuellement suivi de « € » → fraction exacte."""
    return valeur(s_.replace("€", "").strip())


def egalite(s_):
    g_, d_ = norm(s_).split("=")
    return valeur(g_) == valeur(d_)


# --- données absentes des sources
controle_donnees([r"24{,}7", r"8{,}56", r"4{,}9 \times 100", r"108", r"6{,}9", r"1{,}4 \times 0{,}6", r"2{,}5 \times 0{,}8",
                  r"0{,}6 \times 0{,}4", r"3{,}2 \times 1{,}1", r"1{,}5 \times 0{,}06", r"8{,}52", r"4{,}6 \times 5", r"7{,}8 \div 4",
                  r"8{,}8 \times 0{,}25", r"1{,}45", r"5{,}58", r"2{,}90", r"3{,}70", r"2{,}65"],
                 [r"15{,}8 + 7{,}46", r"30 - 12{,}45", r"2{,}54 \times 100", r"38{,}6 \div 10", r"52 \times 0{,}1", r"6{,}4 \times 0{,}01",
                  r"0{,}7 \times 0{,}4", r"3{,}6 \times 1{,}5", r"4{,}25 \times 3{,}6", r"9{,}45 \div 7", r"6{,}3 \div 4", r"8{,}2 \times 5",
                  r"26{,}3 + 9{,}9", r"7{,}4 \times 9", r"5{,}3 \times 11", r"1{,}8 \times 2{,}5"],
                 "15,8 + 7,46 ; 30 − 12,45 ; 2,54 × 100 ; 38,6 ÷ 10 ; 52 × 0,1 ; 6,4 × 0,01 ; 0,7 × 0,4 ; 3,6 × 1,5 ; 4,25 × 3,6 ; "
                 "9,45 ÷ 7 ; 6,3 ÷ 4 ; 8,2 × 5 ; 26,3 + 9,9 ; 7,4 × 9 ; 5,3 × 11 ; 1,8 × 2,5")

# ================================================================ quiz 1
V.titre("Quiz 1 : additionner, multiplier")
q = Q["a1"]
V.cle(q, [val(c_) == d("24,7") + d("8,56") for c_ in q["choix"]])
V.ok(d("24,7") + d("8,56") == d("33,26") and Fr(247 + 856, 100) == val(q["choix"][2]) and Fr(32) + Fr(7 + 56, 100) == val(q["choix"][1])
     and abs(Fr(25 + 9) - d("33,26")) < 1,
     "a1 : 33,26 ; leurres 11,03 (alignés à droite) et 32,63 (entiers et « après la virgule » séparés) ; ordre de grandeur 34")
V.vf(Q["a2"], d("4,9") * 100 == valeur(Q["a2"]["enonce"].split("=")[1].strip(". ")))
V.ok(d("4,9") * 100 == 490 and d("4,900") == d("4,9"), "a2 : 4,9 × 100 = 490 ; 4,900 = 4,9")
V.saisies(Q["a3"], sp.Rational(108, 1000))
V.ok("$1\\,000$ feuilles" in Q["a3"]["enonce"] and "$108$ mm" in Q["a3"]["enonce"].replace(chr(0xa0), " "), "a3 : 108 mm pour 1 000 feuilles")
q = Q["a4"]
G = [valeur(g_) for g_ in q["gauche"]]
D_ = [valeur(d_) for d_ in q["droite"]]
V.ok(G == D_ and appariements([[g_ == d_ for d_ in D_] for g_ in G]) == 1, "a4 : 0,69 ; 0,069 ; 0,006 9 ; 69 ; un seul appariement")
V.cle(Q["a5"], [egalite(c_) for c_ in Q["a5"]["choix"]])
V.ok(d("0,6") * d("0,4") == d("0,24") and d("1,5") * d("0,06") == d("0,09") and d("2,5") * d("0,8") == 2,
     "a5 : 0,24 (et non 2,4), 0,09 (et non 0,9), 2,00 = 2")

# ================================================================ quiz 2
V.titre("Quiz 2 : diviser, calculer de tête, résoudre")
V.cle(Q["b1"], [val(c_) == d("8,52") / 4 for c_ in Q["b1"]["choix"]])
V.vf(Q["b2"], d("4,6") * 5 == 23)
V.ok(d("4,6") * 10 / 2 == 23 and 4 * 5 + d("0,6") * 5 == 23, "b2 : 46 ÷ 2 = 23 ; 20 + 3 = 23")
V.saisies(Q["b3"], sp.Rational(195, 100))
V.ok(d("1,9") * 4 == d("7,6") and d("1,95") * 4 == d("7,8"), "b3 : 1,9 × 4 = 7,6 (pas exact) ; 1,95 × 4 = 7,8")
et = [valeur(e_) for e_ in Q["b4"]["etapes"]]
V.ok(et == sorted(et) and len(set(et)) == 5 and et == [d("0,88"), d("2,2"), d("4,4"), d("18,7"), 44],
     "b4 : 0,88 < 2,2 < 4,4 < 18,7 < 44 (étapes données dans l'ordre croissant, toutes différentes)")
tot = 6 * d("1,45")
V.cle(Q["b5"], [tot == d("8,70"), 10 - tot == d("1,30"), 6 * d("1,5") == 9 and abs(9 - tot) < 1, 6 + d("1,45") == tot, 7 * d("1,45") <= 10])
V.ok(6 + d("1,45") == d("7,45") and 7 * d("1,45") == d("10,15"), "b5 : leurres 7,45 (addition) et 7 roses = 10,15 € > 10 €")

# ================================================================ épreuve
V.titre("Épreuve : le goûter de la classe")
ctx = EXO["contexte"].replace(chr(0xa0), " ")
V.ok(all(t_ in ctx for t_ in (r"$30$ €", r"$3$ bouteilles de jus coûte $5{,}58$ €", r"$2{,}90$ € le kg", r"$100$ gobelets coûte $3{,}70$ €",
                               r"madeleines coûte $2{,}65$ €")), "contexte : budget 30 €, pack 5,58 €, clémentines 2,90 €/kg, gobelets 3,70 €, madeleines 2,65 €")
JUS, CLEM, GOB, MAD = d("5,58"), d("2,90"), d("3,70"), d("2,65")
V.cle(EQ["x1"], [val(c_) == GOB + MAD for c_ in EQ["x1"]["choix"]])
V.ok(GOB + MAD == d("6,35") and Fr(3 + 2) + Fr(7 + 65, 100) == val(EQ["x1"]["choix"][1]), "x1 : 6,35 ; leurre 5,72")
V.vf(EQ["x2"], GOB * 10 == 37)
V.saisies(EQ["x3"], sp.Rational(435, 100))
V.ok(CLEM * d("1,5") == d("4,35") and Fr(435, 1000) == d("0,435"), "x3 : 2,90 × 1,5 = 4,35 ; leurre 0,435 (zéro retiré trop tôt)")
V.cle(EQ["x4"], [val(c_) == JUS / 3 for c_ in EQ["x4"]["choix"]])
V.ok(JUS / 3 == d("1,86") and d("1,86") * 3 == JUS, "x4 : 5,58 ÷ 3 = 1,86 ; 1,86 × 3 = 5,58")
V.cle(EQ["x5"], [valeur(c_) == GOB / 100 for c_ in EQ["x5"]["choix"]])
V.ok(GOB / 100 == d("0,037"), "x5 : un gobelet coûte 0,037 €")
q = EQ["x6"]
G = [valeur(g_) for g_ in q["gauche"]]
D_ = [valeur(d_) for d_ in q["droite"]]
V.ok(G == D_ and appariements([[g_ == d_ for d_ in D_] for g_ in G]) == 1, "x6 : 23,85 ; 27,9 ; 40,7 ; 0,725 ; un seul appariement")
V.ok(MAD * 10 - MAD == d("23,85") and GOB * 10 + GOB == d("40,7") and JUS * 10 / 2 == d("27,9") and CLEM / 2 / 2 == d("0,725"),
     "x6 : astuces ×9, ×11, ×5 et ×0,25 refaites")
dep = JUS + CLEM * d("1,5") + GOB + 2 * MAD
V.saisies(EQ["x7"], sp.Rational(1893, 100))
V.ok(dep == d("18,93") and JUS + CLEM * d("1,5") + GOB + MAD == d("16,28") and 6 + 4 + 4 + 5 == 19,
     "x7 : 5,58 + 4,35 + 3,70 + 5,30 = 18,93 ; leurre 16,28 (un seul sachet) ; ordre de grandeur 19")
V.vf(EQ["x8"], 30 - dep == d("12,07"))
V.ok(30 - dep == d("11,07") and d("12,07") + dep == 31, "x8 : il reste 11,07 € ; 12,07 + 18,93 = 31")

# ================================================================ opérations posées des figures
V.titre("Opérations posées (chiffre par chiffre)")
OPS = V.FIGM.OPS


def rangs(s_, D):
    """Chiffres d'un nombre (zéros ajoutés compris) par rang, ramené à D chiffres après la virgule."""
    n_ = int(d(s_) * 10 ** D)
    return {r_: (n_ // 10 ** (r_ + D)) % 10 for r_ in range(-D, 6)}


def chiffres_apres(s_):
    return len(s_.split(",")[1]) if "," in s_ else 0


def retenues_addition(termes):
    D = max(chiffres_apres(t_) for t_ in termes)
    R = [rangs(t_, D) for t_ in termes]
    ret, c_ = [], 0
    for r_ in range(-D, 5):
        s_ = sum(x_[r_] for x_ in R) + c_
        c_ = s_ // 10
        if c_:
            ret.append(r_ + 1)
    return sorted(ret)


def retenues_soustraction(a_, b_):
    D = max(chiffres_apres(a_), chiffres_apres(b_))
    A, B = rangs(a_, D), rangs(b_, D)
    ret, c_ = [], 0
    for r_ in range(-D, 5):
        if A[r_] < B[r_] + c_:
            ret.append(r_)
            c_ = 1
        else:
            c_ = 0
    return sorted(ret)


def ecrit(n_, nd):
    """Entier n_ écrit avec nd chiffres après la virgule (« 4350 », 3 → « 4,350 »)."""
    s_ = str(n_).rjust(nd + 1, "0")
    return s_[:len(s_) - nd] + ("," + s_[len(s_) - nd:] if nd else "")


def division_posee(dividende, diviseur):
    ent = dividende.split(",")[0]
    ch = dividende.replace(",", "").replace("o", "0")
    n_ = len(ch)
    lignes, qs = [], []
    cur = int(ch[0])
    for i in range(n_):
        p_ = n_ - 1 - i
        qd = cur // diviseur
        qs.append(str(qd))
        lignes.append((str(qd * diviseur), p_, True))
        rest = cur - qd * diviseur
        if i < n_ - 1:
            txt = str(rest) + ch[i + 1]
            lignes.append((txt, p_ - 1, False))
            cur = int(txt)
        else:
            lignes.append((str(rest), p_, False))
    q_ = "".join(qs)
    return lignes, q_[:len(ent)] + "," + q_[len(ent):]


for nom, (genre, donnees, res, extra) in OPS.items():
    if genre == "addition":
        V.ok(sum(d(t_) for t_ in donnees) == d(res) and retenues_addition(donnees) == extra,
             f"{nom} : {' + '.join(donnees)} = {res}, retenues aux rangs {extra}")
    elif genre == "soustraction":
        V.ok(d(donnees[0]) - d(donnees[1]) == d(res) and retenues_soustraction(*donnees) == extra,
             f"{nom} : {donnees[0]} − {donnees[1]} = {res}, retenues aux rangs {extra}")
    elif genre == "multiplication":
        a_, b_ = donnees
        A, B = int(a_.replace(",", "")), b_.replace(",", "")
        partiels = [str(A * int(c_)) + "o" * j_ for j_, c_ in enumerate(reversed(B))]
        nd = chiffres_apres(a_) + chiffres_apres(b_)
        V.ok(partiels == extra and ecrit(A * int(B), nd) == res and d(a_) * d(b_) == d(res),
             f"{nom} : {a_} × {b_} : produits partiels {extra}, {nd} chiffres après la virgule, {res}")
    elif genre == "division":
        lignes, q_ = division_posee(donnees[0], int(donnees[1]))
        V.ok(lignes == extra and q_ == res and d(donnees[0]) / int(donnees[1]) == d(res),
             f"{nom} : {donnees[0]} ÷ {donnees[1]} = {res}, les {len(extra)} lignes de la division posée")
    elif genre == "glisse":
        V.ok(d(donnees[0]) * Fr(10) ** extra == d(res), f"{nom} : {donnees[0]} × 10^{extra} = {res}, chiffres décalés de {abs(extra)} rang(s)")
V.ok(sorted(OPS) == sorted(["a1_corrige", "a2_corrige", "a3_corrige", "b1_corrige", "b3_corrige", "x1_corrige", "x2_corrige",
                            "x3_corrige", "x4_corrige", "x5_corrige", "x8_corrige"]), f"{len(OPS)} opérations posées relues")

fin_figures()
V.ok(all(t_ in FIG["a4_corrige"] for t_ in Q["a4"]["droite"]) and all(t_ in FIG["x6_corrige"] for t_ in EQ["x6"]["droite"]),
     "a4, x6 : les résultats du tableau sont ceux de l'énoncé")
V.ok(all(t_ in FIG["a5_corrige"] for t_ in (r"$84 \to 0{,}84$", r"$200 \to 2{,}00 = 2$", r"$352 \to 3{,}52$", r"$24 \to 0{,}24$",
                                            r"$90 \to 0{,}090$", r"$1 + 2 = 3$")), "a5 : produits sans virgule et virgules placées")
V.ok(all(t_ in FIG["b4_corrige"] for t_ in (r"$0{,}88$", r"$2{,}2$", r"$4{,}4$", r"$18{,}7$", r"$44$")), "b4 : résultats rangés")
V.ok(all(t_ in FIG["x7_corrige"] for t_ in (r"$5{,}58$ €", r"$4{,}35$ €", r"$3{,}70$ €", r"$5{,}30$ €", r"$18{,}93$ €", r"$6 + 4 + 4 + 5 = 19$")),
     "x7 : liste des achats et total")
V.ok("otGreen" not in FIG["b5_enonce"] and "8{,}70" not in FIG["b5_enonce"] and "1{,}30" not in FIG["b5_enonce"]
     and "8{,}70" in FIG["b5_corrige"] and "1{,}30" in FIG["b5_corrige"], "b5 : la figure de l'énoncé ne donne pas la réponse ; le corrigé la complète")
w_ = .88
V.ok(abs(6 * w_ / (10 * w_ / 1.45) - float(tot / 10)) < 1e-9, "b5 : schéma à l'échelle (6 × 1,45 € sur un billet de 10 €)")
V.fin()
