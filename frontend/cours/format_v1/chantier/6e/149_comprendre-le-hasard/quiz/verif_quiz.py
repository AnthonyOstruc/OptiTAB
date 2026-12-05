# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Comprendre le hasard » (6e, notion 149).

Issues et évènements recomptés sur les objets dessinés (jetons du bocal, faces du dé, cartons, bonbons, cartes,
secteurs de la roue, jetons de la boîte) ; probabilités calculées en fractions exactes (issues favorables sur issues
de même chance) ; écritures fraction / décimal / pourcentage converties ; probabilités entre 0 et 1 ; comparaisons et
rangements testés dans tous les ordres ; jeu équitable ; fréquences recalculées et comparées à la probabilité ; écart
observé comparé à l'écart attendu ; jetons à ajouter cherchés parmi toutes les valeurs ; points des échelles à
l'abscisse exacte ; numéros de la roue loin des rayons ; appariements uniques ; données absentes du cours, des
exercices et de la fiche ; figures d'énoncé sans la réponse ; jamais « brevet ».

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
FM = V.FIGM
TAB = FM.TABLEAUX
NUM = r"(?<![\d{},])\d+(?:\{,\}\d+)?(?![\d{])"


def nb(t_):
    return Fr(t_.replace("{,}", ".").replace(",", ".").replace("\\,", ""))


def entiers(s_):
    r"""Nombres écrits entre dollars ($24$, $1\,080$) : jamais le « 6 » de « 6e »."""
    return [Fr(m_.replace("\\,", "")) for m_ in re.findall(r"\$(\d+(?:\\,\d{3})*)", s_)]


def ent(c_):
    n_ = entiers(c_)
    return n_[0] if n_ else None


def rat(f_):
    f_ = Fr(f_)
    return sp.Rational(f_.numerator, f_.denominator)


def refusees(q_):
    return [Fr(r_.replace(",", ".")) if "/" not in r_ else Fr(r_) for r_ in q_["refusees"]]


def val(c_):
    """Valeur exacte d'un nombre écrit en LaTeX : décimal, fraction ou pourcentage."""
    pc = "%" in c_
    t_ = c_.replace(BS + "," + BS + "%", "").replace(BS + "%", "")
    v_ = Fr(valeur(t_))
    return v_ / 100 if pc else v_


# ================================================================ quiz 1
V.titre("Quiz 1 : issues, évènements et probabilités")
J1 = FM.JETONS["a1_enonce"]
cible1 = {int(n_) for n_ in re.search(r"issues \$(\d+)\$ et \$(\d+)\$", Q["a1"]["enonce"]).groups()}
EVT1 = {"pair": lambda n_: n_ % 2 == 0, "plus grand que $8$": lambda n_: n_ > 8, "multiple de $4$": lambda n_: n_ % 4 == 0,
        "deux chiffres": lambda n_: n_ >= 10}


def evt1(c_):
    k_ = [k_ for k_ in EVT1 if k_ in c_]
    return EVT1[k_[0]] if len(k_) == 1 else None


ens1 = [{n_ for n_ in J1 if evt1(c_)(n_)} for c_ in Q["a1"]["choix"]]
V.cle(Q["a1"], [e_ == cible1 for e_ in ens1])
V.ok([int(n_) for n_ in entiers(Q["a1"]["enonce"])[:5]] == J1 == FM.JETONS["a1_corrige"] and all(e_ & cible1 or e_ & {11} for e_ in ens1),
     f"a1 : jetons du bocal {J1} ; évènements recomptés {[sorted(e_) for e_ in ens1]} : un seul est réalisé exactement par 8 et 14")

p6, p1 = Fr(1, 6), Fr(1, 6)   # dé équilibré : à chaque lancer, chaque face a 1 chance sur 6, quels que soient les lancers d'avant
V.vf(Q["a2"], p6 < p1)
pips = lambda nom_: FIG[nom_].count(r"\fill[otNavy]")
V.ok(FM.DES["a2_enonce"] == [6, 6, 6, None] and pips("a2_enonce") == 18 and FM.DES["a2_corrige"] == [1, 2, 3, 4, 5, 6]
     and pips("a2_corrige") == 21 and FIG["a2_corrige"].count(r"\dfrac{1}{6}") == 6 and "trois fois" in Q["a2"]["enonce"],
     "a2 : trois dés montrant 6 (18 points dessinés) puis le lancer inconnu ; corrigé : les six faces (21 points), 1/6 chacune")

a3n, a3d = entiers(Q["a3"]["enonce"])[:2]
V.saisies(Q["a3"], rat(Fr(a3n, a3d) * 100))
V.ok(refusees(Q["a3"]) == [a3n, a3d, Fr(a3n, a3d)] and FM.CASES["a3_enonce"] == [(20, 3)] and FM.CASES["a3_corrige"] == [(20, 3), (100, 15)]
     and Fr(15, 100) == Fr(a3n, a3d), "a3 : 3/20 = 15/100 (bande de 20 cases puis grille de 100 cases, 15 coloriées) ; refusées 3, 20 et 0,15")

MOT = FM.CARTONS["a4_enonce"]
VOY = set("AEIOUY")


def proba_a4(g_):
    if "lettre de l'alphabet" in g_:
        return Fr(sum(l_.isalpha() for l_ in MOT), len(MOT))
    if "voyelle" in g_:
        return Fr(sum(l_ in VOY for l_ in MOT), len(MOT))
    return Fr(MOT.count(re.search(r"lettre ([A-Z])$", g_).group(1)), len(MOT))


P4 = [proba_a4(g_) for g_ in Q["a4"]["gauche"]]
appl4 = [[p_ == val(d_) for d_ in Q["a4"]["droite"]] for p_ in P4]
V.ok(appariements(appl4) == 1 and all(appl4[i][i] for i in range(4)) and "".join(MOT) == "CHAMEAU" and "CHAMEAU" in Q["a4"]["enonce"],
     f"a4 : probabilités recomptées sur les {len(MOT)} cartons {[str(p_) for p_ in P4]} : une seule façon d'associer")
V.ok(len(set(MOT)) == 6 != len(MOT) and [p_ for p_, _ in FM.ECHELLES["a4_corrige"]] == P4 and "sept cartons" in Q["a4"]["enonce"],
     "a4 : piège : 6 lettres différentes pour 7 cartons (A deux fois) ; échelle du corrigé : points à 0, 1/7, 4/7 et 1")

v5 = [val(c_) for c_ in Q["a5"]["choix"]]
V.cle(Q["a5"], [0 <= v_ <= 1 for v_ in v5])
V.ok(sorted(p_ for p_, _ in FM.ECHELLES["a5_corrige"]) == sorted(v5) and v5[2] == 1 and max(v5) > 1,
     f"a5 : valeurs {[str(v_) for v_ in v5]} placées sur l'échelle du corrigé ; 9/9 = 1 (certain) ; 7/5 et 1,2 au-delà de 1")

# ================================================================ quiz 2
V.titre("Quiz 2 : calculer, comparer et observer")
SAC = FM.BONBONS["b1_enonce"]
nf, nc, nm = entiers(Q["b1"]["enonce"])[1:4]
pc_ = Fr(SAC.count("C"), len(SAC))
V.cle(Q["b1"], [val(c_) == pc_ for c_ in Q["b1"]["choix"]])
V.ok((SAC.count("F"), SAC.count("C"), SAC.count("M")) == (nf, nc, nm) and len(SAC) == ent(Q["b1"]["enonce"])
     and sorted(val(c_) for c_ in Q["b1"]["choix"]) == sorted([pc_, Fr(1, 3), Fr(nc, len(SAC) - nc), Fr(nm, len(SAC))]),
     "b1 : 7 F, 3 C, 5 M dessinés ; 3/15 = 1/5 ; distracteurs 1/3 (trois parfums), 3/12 (citron sur les autres), 5/15 (menthe)")

lim_j = int(re.search(r"plus petit que \$(\d+)\$", Q["b2"]["enonce"]).group(1))
lim_m = int(re.search(r"plus grand que \$(\d+)\$", Q["b2"]["enonce"]).group(1))
C2 = FM.CARTES["b2_enonce"]
Jd, Mk = [k_ for k_ in C2 if k_ < lim_j], [k_ for k_ in C2 if k_ > lim_m]
V.vf(Q["b2"], Fr(len(Jd), len(C2)) == Fr(len(Mk), len(C2)))
V.ok(Jd == [1, 2, 3, 4] and Mk == [7, 8, 9, 10] and [k_ for k_ in C2 if k_ not in Jd + Mk] == [5, 6] and C2 == list(range(1, 11)),
     "b2 : Jade 1 à 4, Malik 7 à 10 (4 cartes chacun, bornes 5 et 6 exclues), 5 et 6 : on rejoue")

n3, k3 = entiers(Q["b3"]["enonce"])[:2]
f3 = Fr(k3, n3)
V.saisies(Q["b3"], rat(f3))
V.ok(refusees(Q["b3"]) == [k3, Fr(k3, 100), Fr(36), Fr(k3, 10)] and FM.CASES["b3_corrige"] == [(25, 9), (100, 36)] and Fr(36, 100) == f3
     and [ent(l_[1]) for l_ in TAB["b3_enonce"][1:]] == [k3, n3 - k3, n3],
     "b3 : 9/25 = 36/100 = 0,36 (grilles de 25 et de 100 cases) ; refusées 9, 0,09, 36 et 0,9 ; tableau 9 + 16 = 25")

T4 = {l_[0]: Fr(ent(l_[1]), ent(l_[2])) for l_ in TAB["b4_enonce"][1:]}
G4 = {l_[0]: ent(l_[1]) for l_ in TAB["b4_enonce"][1:]}
et4 = [re.fullmatch(r"La boîte ([A-D]) : \$(\d+)\$ gagnants sur \$(\d+)\$ jetons\.", e_).groups() for e_ in Q["b4"]["etapes"]]
ord4 = [b_ for b_, _, _ in et4]
perms4 = [p_ for p_ in itertools.permutations(ord4) if all(T4[p_[i]] < T4[p_[i + 1]] for i in range(3))]
V.ok(perms4 == [tuple(ord4)] and all(T4[b_] == Fr(int(g_), int(t_)) for b_, g_, t_ in et4),
     f"b4 : probabilités {[(b_, str(T4[b_])) for b_ in ord4]} ; un seul rangement croissant parmi les 24, celui de la liste")
V.ok(max(G4, key=G4.get) == ord4[0] and [ent(l_[2]) for l_ in TAB["b4_corrige"][1:]] == [T4[l_[0]] * 20 for l_ in TAB["b4_corrige"][1:]]
     and [ent(l_[3]) for l_ in TAB["b4_corrige"][1:]] == [ord4.index(l_[0]) + 1 for l_ in TAB["b4_corrige"][1:]],
     "b4 : piège : la boîte au plus grand nombre de gagnants (D, 13) est la moins favorable ; colonnes « sur 20 » et « rang » recalculées")

R5 = FM.ROUES["b5_enonce"]
cnt5 = {int(n_.strip("$")): ent(c_) for n_, c_ in zip(TAB["b5_enonce"][0][1:], TAB["b5_enonce"][1][1:])}
tours5 = ent(Q["b5"]["enonce"].split("tourner")[1])
p5 = Fr(1, R5["n"])
f5 = Fr(cnt5[4], tours5)
ch5 = Q["b5"]["choix"]
V.cle(Q["b5"], [val(re.search(r"\$(\\dfrac\{\d+\}\{\d+\})\$", ch5[0]).group(1)) == p5, val(re.findall(r"\$([\d{},]+)\$", ch5[1])[-1]) == f5,
                val(re.findall(r"\$([\d{},]+)\$", ch5[2])[-1]) == p5, False, p5 > p5])
V.ok(sum(cnt5.values()) == tours5 == 20 and R5["n"] == 4 and [val(c_) for c_ in TAB["b5_corrige"][2][1:]] == [Fr(cnt5[k_], tours5) for k_ in range(1, 5)],
     "b5 : 4 + 5 + 3 + 8 = 20 tours ; fréquences du corrigé recalculées (0,2 ; 0,25 ; 0,15 ; 0,4) ; probabilité 1/4 pour chaque numéro, "
     "qui ne dépend ni des tours passés ni de la fréquence (« forcément truquée » et « plus de chances » faux)")

# ================================================================ épreuve
V.titre("Épreuve : la roue de la fête")
ctx = EXO["contexte"]
R = FM.ROUES["x1_enonce"]
N = R["n"]
ISS = list(range(1, N + 1))
G = [k_ for k_ in ISS if k_ % 4 == 0]
B = FM.BOITES["x4_enonce"]
V.ok(N == ent(ctx) == 12 and "multiple de $4$" in ctx and B["jetons"] == 20 and len(B["etoiles"]) == 7
     and "$20$ jetons" in ctx and "dont $7$" in ctx and FM.BOITES["x8_enonce"] == B
     and all(FM.ROUES[n_]["n"] == N for n_ in ("x2_enonce", "x3_enonce", "x5_enonce", "x6_enonce")),
     "épreuve : roue de 12 secteurs égaux et boîte de 20 jetons dont 7 à étoile, comme dans le contexte")
V.ok(all(m_ > .05 for m_ in FM.MARGES.values()) and [k_ for k_, _, _ in R["secteurs"]] == ISS
     and abs(R["secteurs"][0][1] + R["secteurs"][0][2] - 180) < 1e-9,
     f"roues : chaque numéro est à plus de {min(FM.MARGES.values()):.2f} cm des bords de son secteur ; la flèche vise le milieu du secteur 1")

V.cle(EQ["x1"], [[int(n_) for n_ in entiers(c_)] == G for c_ in EQ["x1"]["choix"]])
V.ok(FM.ROUES["x1_corrige"]["verts"] == G and 16 not in ISS and [d_ for d_ in ISS if 4 % d_ == 0] == [1, 2, 4],
     "x1 : issues gagnantes 4, 8, 12 (vertes) ; 16 n'est pas une issue ; 1, 2, 4 sont les diviseurs de 4")

V.vf(EQ["x2"], all(k_ < 13 for k_ in ISS))
V.ok(FM.ROUES["x2_corrige"]["verts"] == ISS, "x2 : les 12 secteurs sont verts dans le corrigé : 12/12 = 1")

lim3 = int(re.search(r"plus grand que \$(\d+)\$", EQ["x3"]["enonce"]).group(1))
f3x = [k_ for k_ in ISS if k_ > lim3]
V.saisies(EQ["x3"], rat(Fr(len(f3x), N)))
V.ok(refusees(EQ["x3"]) == [Fr(len(f3x) + 1, N), Fr(len(f3x), N - len(f3x)), Fr(len(f3x) - 1, N)]
     and FM.ROUES["x3_corrige"]["verts"] == f3x and FM.ROUES["x3_corrige"]["oranges"] == [lim3],
     "x3 : 4 issues sur 12 = 1/3 ; refusées 5/12 (en comptant 8), 4/8 (sur les défavorables), 3/12")

pr, pb = Fr(len(G), N), Fr(len(B["etoiles"]), B["jetons"])
c4 = EQ["x4"]["choix"]
ok0 = "La boîte" in c4[0] and val(r"\dfrac{7}{20}") == pb == val("0{,}35") and val(r"\dfrac{3}{12}") == pr == val("0{,}25") and pb > pr
V.cle(EQ["x4"], [ok0, False, pr > pb, pr == pb])
V.ok(Fr(7, 40) < pr < pb and "$\\dfrac{7}{40}$" in EQ["x4"]["explication"] and r"\dfrac{7}{20}" in c4[0],
     "x4 : roue 3/12 = 0,25 < boîte 7/20 = 0,35 ; la raison « 7 > 3 » est fausse : avec 40 jetons, 7/40 < 10/40 = 1/4")

EV5 = {"sept": lambda k_: k_ == 7, "multiple de quatre": lambda k_: k_ % 4 == 0, "nombre pair": lambda k_: k_ % 2 == 0,
       "plus petit que douze": lambda k_: k_ < 12}
pr5 = [Fr(sum(next(f_ for m_, f_ in EV5.items() if m_ in e_)(k_) for k_ in ISS), N) for e_ in EQ["x5"]["etapes"]]
V.ok(all(a_ < b_ for a_, b_ in zip(pr5, pr5[1:])) and len(set(pr5)) == 4 and [ent(l_[1]) for l_ in TAB["x5_corrige"][1:]] == [p_ * N for p_ in pr5],
     f"x5 : probabilités recomptées {[str(p_) for p_ in pr5]} : strictement croissantes, un seul rangement ; tableau du corrigé dans cet ordre")

V.vf(EQ["x6"], pr == Fr(1, 2))
V.ok(FM.ROUES["x6_corrige"]["verts"] == G and N - len(G) == 9, "x6 : 3 secteurs gagnants, 9 perdants : 1/4, pas 1/2")

t7, g7 = entiers(EQ["x7"]["enonce"])[:2]
prev7, f7_ = t7 * pr, Fr(g7, t7)
c7 = EQ["x7"]["choix"]
ecart_attendu = math.sqrt(t7 * pr * (1 - pr))
V.cle(EQ["x7"], [ent(c7[0]) == prev7, val(re.findall(r"\$([\d{},]+)\$", c7[1])[-1]) == f7_, abs(g7 - prev7) < 2 * ecart_attendu,
                 False, val(re.findall(r"\$([\d{},]+)\$", c7[4])[-1]) == pr])
V.ok(prev7 == 100 and f7_ == Fr(28, 100) and [ent(l_[1]) for l_ in TAB["x7_enonce"]] == [t7, g7]
     and FM.PARTS["x7_corrige"] == [(prev7, t7), (g7, t7)],
     f"x7 : prévu 400 × 1/4 = 100 ; fréquence 112/400 = 0,28 ; écart 12, moins de 2 fois l'écart habituel ({ecart_attendu:.1f}) : rien ne prouve une roue truquée")

sol8 = [x_ for x_ in range(0, 60) if Fr(len(B["etoiles"]) + x_, B["jetons"] + x_) == Fr(1, 2)]
V.saisies(EQ["x8"], rat(sol8[0]))
autres = B["jetons"] - len(B["etoiles"])
V.ok(sol8 == [6] and refusees(EQ["x8"]) == [B["jetons"] // 2 - len(B["etoiles"]), autres, B["jetons"] // 2]
     and [[ent(c_) for c_ in l_] for l_ in TAB["x8_corrige"][1:]] == [[a_, 7 + a_, autres, 20 + a_] for a_ in (0, 3, 6)],
     "x8 : une seule valeur entre 0 et 59 donne 1/2 : 6 jetons (13 sur 26) ; refusées 3, 13 et 10 ; tableau des essais recalculé")

# ================================================================ données
V.titre("Données")
DON = [r"bocal", r"Sacha", r"bulletin météo", r"neige", r"CHAMEAU", r"bonbons", r"Jade", r"Malik", r"punaise", r"Nina",
       r"fête du collège", r"Enzo", r"étoile", r"$12$ secteurs"]
DEJA = [r"kermesse", r"Léo", r"Lina", r"billes", r"Vingt cartes", r"pièce de monnaie", r"huit secteurs", r"$70\,\%$"]
controle_donnees(DON, DEJA, "kermesse, Léo, Lina, billes, vingt cartes, pièce de monnaie, roue de huit secteurs, 70 %")
txt_q = " ".join(str(v_) for q_ in V.QUESTIONS for k_, v_ in q_.items() if k_ not in ("figure", "figure_corrige", "id")) + ctx
SRC_NB = set(re.findall(NUM, tout)) - set(re.findall(r"\d{4}", tout))
NB_Q = set(re.findall(NUM, txt_q)) - set(re.findall(r"\d{4}", txt_q))
NB_Q = {n for n in NB_Q if "{,}" not in n}   # entiers seulement : les probabilités décimales (0,25…) sont des résultats
INHERENTS = {str(k) for k in range(46)} | {"100"}   # petits nombres ; 100 : base d'un pourcentage
pris = sorted(NB_Q - INHERENTS & SRC_NB)
V.ok(not pris, f"les nombres au-delà de 45 des questions ({sorted(NB_Q - INHERENTS)}) sont absents des sources {pris}")
COMPO_SRC = [(3, 5), (5, 8), (6, 10), (2, 5), (3, 10), (3, 8), (1, 8), (4, 8)]
MES = [(int(g_), int(t_)) for _, g_, t_ in et4] + [(nc, len(SAC)), (k3, n3), (g7, t7), (len(B["etoiles"]), B["jetons"])]
V.ok(not [m_ for m_ in MES if m_ in COMPO_SRC] and not [m_ for m_ in MES if Fr(*m_) in (Fr(3, 8), Fr(1, 8), Fr(3, 5), Fr(5, 8), Fr(2, 5), Fr(3, 10))],
     "compositions (gagnants sur total, bonbons, lancers, tours, jetons) différentes de celles du cours et des exercices")

# ================================================================ figures
fin_figures()
ENONCES = [n_ for n_ in FIG if n_.endswith("_enonce")]
V.ok(all("otGreen" not in FIG[n_] and "otOrange" not in FIG[n_] for n_ in ENONCES),
     f"les {len(ENONCES)} figures d'énoncé sont sans vert ni orange (aucun élément de réponse)")
V.ok(not FM.ROUES["x1_enonce"]["verts"] and "dfrac" not in FIG["a3_enonce"] + FIG["b1_enonce"] + FIG["b3_enonce"] + FIG["a4_enonce"]
     and "15" not in "".join(textes(FIG["a3_enonce"])) and "0{,}36" not in FIG["b3_enonce"] and "rang" not in FIG["b4_enonce"],
     "énoncés : ni issue gagnante coloriée, ni probabilité, ni pourcentage, ni fréquence, ni rang écrits")
V.ok(all("otGreen" in FIG[n_] for n_ in FIG if n_.endswith("_corrige")), "chaque corrigé est complété en vert foncé")
V.fin()
