# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Instructions, répétitions et chemins » (6e, notion 152).

Chaque script Scratch est exécuté par sa traduction Python (scratch.executer) : valeurs dites, variables, positions
et tracés du lutin ; les distracteurs sont recalculés en exécutant les programmes fautifs (virage du mauvais côté,
virage oublié, « répéter 4 fois »). Les chemins du robot sont simulés case par case sur les quadrillages des figures
(cases grises, arrivée, plus court chemin par parcours en largeur, tour où le robot est bloqué, lettres ramassées).
Les ordres sont testés dans tous les rangements (tracé obtenu comparé au tracé demandé, unité par unité) ;
appariements uniques ; données absentes du cours, des exercices et de la fiche ; figures d'énoncé sans la réponse ;
jamais « brevet ».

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


# ================================================================ outils propres au quiz 152
FM = V.FIGM
SC = FM.SC
NUM = r"(?<![\d{},])\d+(?:\{,\}\d+)?(?![\d{])"
TAB = FM.TABLEAUX
G = FM.GRILLES


def run(cle, entrees=()):
    return SC.executer(FM.SCRIPTS[cle], entrees=list(entrees))


def run_pile(pile, entrees=()):
    return SC.executer({"Lutin": [pile]}, entrees=list(entrees))


def nb(s_):
    return Fr(s_.replace("{,}", "."))


def entiers(s_):
    return [int(x_) if x_.denominator == 1 else x_ for x_ in (nb(m_) for m_ in re.findall(r"(?<![\d])-?\d+(?:\{,\}\d+)?", s_))]


def point(s_):
    m_ = re.search(r"\((-?\d+) ; (-?\d+)\)", s_)
    return (int(m_.group(1)), int(m_.group(2))) if m_ else None


FLE = {"rightarrow": "r", "leftarrow": "l", "uparrow": "u", "downarrow": "d"}


def prog(s_):
    r"""Premier programme de flèches d'un texte : « $3\rightarrow\ 2\uparrow$ » -> « rrruu »."""
    m_ = re.search(r"\$((?:\d*\\(?:right|left|up|down)arrow(?:\\ )?)+)\$", s_)
    return "".join(FLE[f_] * int(n_ or 1) for n_, f_ in re.findall(r"(\d*)\\(rightarrow|leftarrow|uparrow|downarrow)", m_.group(1)))


def sim(g, code, d=None):
    """Chemin case par case ; renvoie (cases, première case interdite ou None)."""
    pts = FM.marcher(code, d or g["D"])
    for p_ in pts:
        if p_ in g.get("G", []) or not (0 <= p_[0] < g["nx"] and 0 <= p_[1] < g["ny"]):
            return pts, p_
    return pts, None


def plus_court(g, a, b):
    vus, file_ = {a: 0}, [a]
    while file_:
        c_ = file_.pop(0)
        for dx, dy in FM.DIRS.values():
            n_ = (c_[0] + dx, c_[1] + dy)
            if 0 <= n_[0] < g["nx"] and 0 <= n_[1] < g["ny"] and n_ not in g.get("G", []) and n_ not in vus:
                vus[n_] = vus[c_] + 1
                file_.append(n_)
    return vus.get(b)


def dessin(segs):
    """Ensemble des segments unité couverts (tracés à angle droit, coordonnées entières)."""
    out = set()
    for (x1, y1), (x2, y2) in segs:
        x1, y1, x2, y2 = (int(round(v_)) for v_ in (x1, y1, x2, y2))
        if x1 != x2 and y1 != y2:
            out.add(((x1, y1), (x2, y2)))
            continue
        n_ = max(abs(x2 - x1), abs(y2 - y1))
        sx, sy = (x2 > x1) - (x2 < x1), (y2 > y1) - (y2 < y1)
        for k_ in range(n_):
            a_, b_ = (x1 + k_ * sx, y1 + k_ * sy), (x1 + (k_ + 1) * sx, y1 + (k_ + 1) * sy)
            out.add(tuple(sorted((a_, b_))))
    return out


def polygone(pts):
    return dessin(list(zip(pts, pts[1:] + pts[:1])))


def lutin_de(r_):
    return r_.lutins["lutin"]


def refusees(q_):
    return [int(x_) for x_ in q_["refusees"]]


# ================================================================ quiz 1
V.titre("Quiz 1 : séquences, chemins et variables")
e1 = Q["a1"]["enonce"]
d1 = int(re.search(r"nombre \$(\d+)\$", e1).group(1))
f1 = int(re.search(r"multiplier par \$(\d+)\$", e1).group(1))
p1 = int(re.search(r"ajouter \$(\d+)\$", e1).group(1))
ba1, ab1 = (d1 + p1) * f1, d1 * f1 + p1
c1 = [entiers(c_)[0] for c_ in Q["a1"]["choix"]]
V.cle(Q["a1"], [c_ == ba1 for c_ in c1])
V.ok("B, puis A" in e1 and ba1 == 56 and set(c1[1:]) == {ab1, d1 + p1 + f1, d1 * f1} and len(set(c1)) == 4
     and (d1, f1, p1) == (FM.A1_DEPART, FM.A1_FOIS, FM.A1_PLUS) and "$%d$" % ba1 not in FIG["a1_enonce"] and "$14$" not in FIG["a1_enonce"],
     f"a1 : B puis A : ({d1} + {p1}) × {f1} = {ba1} ; pièges A puis B ({ab1}), ajout de {f1} ({d1 + p1 + f1}), A seule ({d1 * f1}) ; schéma d'énoncé sans résultat")

g2 = G["a2_enonce"]
code2 = prog(Q["a2"]["enonce"])
ch2, mur2 = sim(g2, code2)
bon2 = FM.deplie(FM.A2_BON)
ch2b, mur2b = sim(g2, bon2)
V.vf(Q["a2"], mur2 is None and ch2[-1] == g2["A"])
def CHEMINS_OK(nom, attendus):
    return [list(c_) for c_ in FM.CHEMINS[nom]] == [list(c_) for c_ in attendus]


V.ok(code2 == FM.deplie(FM.A2_PROG) and mur2 is not None and ch2.index(mur2) == 2 and FM.marcher(code2)[-1] == g2["A"]
     and mur2b is None and ch2b[-1] == g2["A"] and sorted(bon2) == sorted(code2)
     and CHEMINS_OK("a2_corrige", [ch2[:3], ch2b]) and "$2\\uparrow\\ 3\\rightarrow$" in Q["a2"]["explication"],
     "a2 : 3→ 2↑ bute sur une case grise à la deuxième flèche (l'arrivée serait pourtant A) ; 2↑ 3→ (mêmes flèches) arrive en A sans case grise")

r3 = run("a3")
V.saisies(Q["a3"], sp.Rational(r3.dits[0]))
V.ok(r3.dits == [19] and r3.vars == {"a": 12, "b": 19} and refusees(Q["a3"]) == [12 * 2 + 5, 12 + 5, 7 * 2]
     and [l_[2] for l_ in TAB["a3_corrige"][1:]] == ["–", "$14$", "$14$", "$19$"] and "$19$" not in FIG["a3_enonce"],
     "a3 : script exécuté : a = 12, b = 19 (b garde 14 quand a change) ; refusées 29 (b recalculé), 17 (a + 5), 14 (ajout oublié)")

E4 = [nb(re.search(r"\$([\d{},]+)\$", g_).group(1)) for g_ in Q["a4"]["gauche"]]
S4 = [nb(re.search(r"\$([\d{},]+)\$", d_).group(1)) for d_ in Q["a4"]["droite"]]
dits4 = [run("a4", [e_]).dits[0] for e_ in E4]
V.ok(dits4 == S4 and appariements([[dits4[i_] == S4[j_] for j_ in range(4)] for i_ in range(4)]) == 1
     and E4 == [Fr(x_) for x_ in FM.A4_ENTREES] and [e_ * 5 - 3 for e_ in E4] != S4 and Fr(17) == 4 * 5 - 3
     and [nb(l_[2].strip("$")) for l_ in TAB["a4_corrige"][1:]] == S4,
     f"a4 : script exécuté pour chaque réponse {[str(e_) for e_ in E4]} → {[str(s_) for s_ in dits4]} ; un seul appariement ; piège × 5 puis − 3")

g5 = G["a5_enonce"]
vr5 = []
for c_ in Q["a5"]["choix"][:4]:
    ch_, mur_ = sim(g5, prog(c_))
    vr5.append(mur_ is None and ch_[-1] == g5["A"])
pc5 = plus_court(g5, g5["D"], g5["A"])
vr5.append(pc5 == entiers(Q["a5"]["choix"][4])[0])
V.cle(Q["a5"], vr5)
valides5 = [sim(g5, FM.deplie(p_))[0] for p_ in FM.A5_PROGS if sim(g5, FM.deplie(p_))[1] is None]
V.ok(vr5 == [False, False, True, True, True] and pc5 == 9 and all(len(prog(c_)) == 9 for c_ in Q["a5"]["choix"][:4])
     and [FM.deplie(p_) for p_ in FM.A5_PROGS] == [prog(c_) for c_ in Q["a5"]["choix"][:4]]
     and CHEMINS_OK("a5_corrige", valides5) and all(FM.marcher(prog(c_))[-1] == g5["A"] for c_ in Q["a5"]["choix"][:4]),
     "a5 : 4 programmes simulés (tous visent A ; 3↑ 6→ et 6→ 3↑ butent sur une case grise) ; plus court chemin = 9 flèches (parcours en largeur)")

# ================================================================ quiz 2
V.titre("Quiz 2 : lutin, répétitions et corrections")
l1 = lutin_de(run("b1"))
c_b1 = [point(c_) for c_ in Q["b1"]["choix"]]
V.cle(Q["b1"], [c_ == (l1.x, l1.y) for c_ in c_b1])
dep1 = FM.depart(10, -20)
droite1 = lutin_de(run_pile(dep1 + [FM.Avancer(35), FM.TournerD(90), FM.Avancer(25)]))
sans1 = lutin_de(run_pile(dep1 + [FM.Avancer(35), FM.Avancer(25)]))
V.ok((l1.x, l1.y, l1.direction) == (45, 5, 0) and set(c_b1[1:]) == {(droite1.x, droite1.y), (sans1.x, sans1.y), (10 + 25, -20 + 35)}
     and "(45 ; 5)" not in FIG["b1_enonce"] and FM.TRACES["b1_corrige"][:3] == (l1.x, l1.y, l1.direction),
     f"b1 : lutin exécuté → (45 ; 5), tourné vers le haut ; pièges exécutés : virage à droite {(droite1.x, droite1.y)}, sans virage {(sans1.x, sans1.y)}, déplacements échangés (35 ; 15)")

l2 = lutin_de(run("b2"))
long2 = [math.hypot(b_[0] - a_[0], b_[1] - a_[1]) for a_, b_ in l2.segments]
tot2 = entiers(Q["b2"]["enonce"].split("soit")[1])[0]
ferme2 = abs(l2.x) < 1e-6 and abs(l2.y) < 1e-6
V.vf(Q["b2"], len(long2) == 5 and max(long2) - min(long2) < 1e-6 and ferme2 and abs(sum(long2) - tot2) < 1e-6)
V.ok(len(long2) == 5 and all(abs(x_ - 25) < 1e-6 for x_ in long2) and ferme2 and tot2 == 125 and 5 * 72 == 360,
     "b2 : script exécuté : 5 côtés de 25 pas, retour au départ (5 × 72 = 360), 125 pas de tracé")

r3b = run("b3")
V.saisies(Q["b3"], sp.Rational(r3b.dits[0]))
V.ok(r3b.dits == [47] and refusees(Q["b3"]) == [4 * 9, 11 + 9, 11 * 4] and TAB["b3_corrige"][1][1:] == ["$11$", "$20$", "$29$", "$38$", "$47$"],
     "b3 : script exécuté : 11, 20, 29, 38, 47 ; refusées 36 (départ oublié), 20 (un tour), 44 (11 × 4)")


def bloc_de(e_):
    n_ = entiers(e_)[0]
    if e_.startswith("Avancer"):
        return lambda: FM.Avancer(n_)
    return (lambda: FM.TournerG(n_)) if "gauche" in e_ else (lambda: FM.TournerD(n_))


et4 = Q["b4"]["etapes"]
dep4 = point(Q["b4"]["enonce"])
cible4 = dessin(FM.TRACES["b4_enonce"][3])
bons4 = [p_ for p_ in itertools.permutations(range(5))
         if dessin(lutin_de(run_pile(FM.depart(*dep4) + [bloc_de(et4[i_])() for i_ in p_])).segments) == cible4]
V.ok(bons4 == [tuple(range(5))] and dep4 == (-30, -10) and dessin(lutin_de(run("b4")).segments) == cible4
     and cible4 == dessin([((-30, -10), (15, -10)), ((15, -10), (15, 10)), ((15, 10), (30, 10))]),
     f"b4 : les 120 rangements exécutés : un seul donne le tracé demandé ((−30 ; −10) → (15 ; −10) → (15 ; 10) → (30 ; 10))")

lb5, lc5 = lutin_de(run("b5")), lutin_de(run("b5_corr"))
rect5 = polygone([(0, 0), (38, 0), (38, 14), (0, 14)])
corps5 = [FM.Avancer(38), FM.TournerG(90), FM.Avancer(14)]
l4_5 = lutin_de(run_pile(FM.depart() + [FM.Repeter(4, corps5)]))
carre5 = polygone([(-14, 0), (38, 0), (38, 52), (-14, 52)])
vr5b = [dessin(lb5.segments) != rect5, dessin(lc5.segments) == rect5 and (lc5.x, lc5.y) == (0, 0),
        dessin(l4_5.segments) == rect5, (lb5.x, lb5.y) == point(Q["b5"]["choix"][3]), False]
V.cle(Q["b5"], vr5b)
V.ok(vr5b == [True, True, False, True, False] and dessin(l4_5.segments) == carre5 and "$38$ pas sur $14$ pas" in Q["b5"]["enonce"]
     and "(24 ; 52)" not in FIG["b5_enonce"],
     "b5 : scripts exécutés : tracé d'Élio ≠ rectangle, fin en (24 ; 52) ; avec le virage ajouté : rectangle 38 × 14 ; « répéter 4 fois » : carré de 52")

# ================================================================ épreuve
V.titre("Épreuve : le jeu du club de programmation")
ctx = EXO["contexte"]
gx1 = G["x1_enonce"]
chx1, murx1 = sim(gx1, "rr")
V.cle(EQ["x1"], [True, False, False, False])
V.ok(murx1 is None and chx1[-1] in gx1["P"] and EQ["x1"]["choix"][0].startswith("Avance de $2$ cases vers la droite")
     and CHEMINS_OK("x1_corrige", [chx1]) and not FM.CHEMINS["x1_enonce"],
     "x1 : seule consigne précise (nombre de cases et sens) ; exécutée depuis D, elle mène sur une pièce sans case grise")

gx2 = G["x2_enonce"]
codex2 = prog(EQ["x2"]["enonce"])
chx2, murx2 = sim(gx2, codex2)
V.vf(EQ["x2"], murx2 is None and chx2[-1] in gx2["P"])
V.ok(codex2 == FM.deplie(FM.X2_PROG) and murx2 is None and chx2[-1] == gx2["P"][0] and CHEMINS_OK("x2_corrige", [chx2]),
     "x2 : 4→ 2↑ simulé : aucune case grise, arrivée sur la pièce")

rx3 = run("x3", [9])
V.saisies(EQ["x3"], sp.Rational(rx3.dits[0]))
V.ok(rx3.dits == [46] and "répond $9$" in EQ["x3"]["enonce"] and refusees(EQ["x3"]) == [(9 + 10) * 4, 9 * 4, 9 + 4 + 10],
     "x3 : script exécuté avec l'entrée 9 → 46 ; refusées 76 (ordre inversé), 36 (ajout oublié), 23 (somme des nombres)")


def prog_x4(t_):
    if "deux fois à gauche" in t_:
        tours = [FM.TournerG(90), FM.TournerG(90)]
    elif "à gauche" in t_:
        tours = [FM.TournerG(90)]
    elif "à droite" in t_:
        tours = [FM.TournerD(90)]
    else:
        tours = []
    return tours + [FM.Avancer(entiers(t_)[-1])]


dep_x4 = point(EQ["x4"]["enonce"])
arr_x4 = [lutin_de(run_pile(FM.depart(*dep_x4) + prog_x4(g_))) for g_ in EQ["x4"]["gauche"]]
pts_x4 = [(l_.x, l_.y) for l_ in arr_x4]
dr_x4 = [point(d_) for d_ in EQ["x4"]["droite"]]
V.ok(pts_x4 == dr_x4 and appariements([[pts_x4[i_] == dr_x4[j_] for j_ in range(4)] for i_ in range(4)]) == 1
     and dep_x4 == FM.X4_DEPART and FM.TRACES["x4_corrige"] == dr_x4
     and all(lutin_de(run("x4_%d" % (k_ + 1))).x == pts_x4[k_][0] for k_ in range(4)),
     f"x4 : 4 programmes exécutés depuis (10 ; 20) → {pts_x4} ; un seul appariement")

m5 = re.search(r"répéter \$(\d+)\$ fois : (\$[^$]+\$)", EQ["x5"]["enonce"])
tours5, motif5 = int(m5.group(1)), prog(m5.group(2))
gx5 = G["x5_enonce"]
chx5, murx5 = sim(gx5, motif5 * tours5)
vues5 = [gx5["L"][p_] for p_ in chx5 if p_ in gx5["L"]]
et5 = [re.search(r"lettre ([A-Z])", e_).group(1) for e_ in EQ["x5"]["etapes"]]
lecture5 = [gx5["L"][c_] for c_ in sorted((c_ for c_ in gx5["L"] if gx5["L"][c_] in et5), key=lambda c_: (-c_[1], c_[0]))]
recommence5 = [gx5["L"][p_] for t_ in range(tours5) for p_ in FM.marcher(motif5, gx5["D"]) if p_ in gx5["L"]]
V.ok(murx5 is None and vues5 == et5 and len(set(vues5)) == 4 and set(gx5["L"].values()) - set(vues5) == {"F", "R"}
     and lecture5 != et5 and recommence5 != et5 and tours5 == FM.X5_TOURS and motif5 == FM.deplie(FM.X5_MOTIF)
     and CHEMINS_OK("x5_corrige", [chx5]),
     "x5 : robot simulé (3 tours de 2↑ 1→ 1↓ 1→) : B, M, K, V ; F et R hors du chemin ; ordre de lecture et « chaque tour depuis D » donnent autre chose")

rx6 = run("x6")
V.vf(EQ["x6"], rx6.dits[0] == entiers(EQ["x6"]["enonce"])[0])
V.ok(rx6.dits == [24] and entiers(EQ["x6"]["enonce"])[0] == 2 * (4 + 3) == 14,
     "x6 : script exécuté : 24 (4 × 3 = 12 ajouts de 2) ; 14 = 2 × (4 + 3) est l'erreur d'addition des tours")

gx7 = G["x7_enonce"]
m7 = re.search(r"répéter \$(\d+)\$ fois : (\$[^$]+\$)", EQ["x7"]["enonce"])
tours7, motif7 = int(m7.group(1)), prog(m7.group(2))
chx7, murx7 = sim(gx7, motif7 * tours7)
tour_bloque7 = (chx7.index(murx7) - 1) // len(motif7) + 1
sans7 = FM.marcher(motif7 * tours7)[-1] == gx7["A"]
m7b = re.search(r"répéter \$(\d+)\$ fois : (\$[^$]+\$)", EQ["x7"]["choix"][2])
chx7b, murx7b = sim(gx7, prog(m7b.group(2)) * int(m7b.group(1)))
vr7 = [tour_bloque7 == 2, sans7, murx7b is None and chx7b[-1] == gx7["A"], tour_bloque7 == 1, False]
V.cle(EQ["x7"], vr7)
V.ok(vr7 == [True, True, True, False, False] and sorted(prog(m7b.group(2))) == sorted(motif7)
     and CHEMINS_OK("x7_corrige", [chx7[:chx7.index(murx7) + 1], chx7b]),
     "x7 : robot simulé : bloqué au deuxième tour ; sans cases grises il arriverait en A ; 2↑ 3→ répété 2 fois arrive en A")

rx8 = run("x8")
V.saisies(EQ["x8"], sp.Rational(rx8.dits[0]))
V.ok(rx8.dits == [58] and refusees(EQ["x8"]) == [5 + 4 * 6, 5 * 2 + 4 * 6, 4 * 6 * 2] and TAB["x8_corrige"][3][1] == "$58$",
     "x8 : script exécuté : 29 après la répétition, puis 58 ; refusées 29, 34 et 48 expliquées")

V.ok({q_["partie"] for q_ in EXO["questions"]} == set(PP) and [q_["type"] for q_ in EXO["questions"]].count("vf") == 2,
     "épreuve : les six parties du cours")

# ================================================================ données
V.titre("Données")
DON = [r"multiplier par $4$", r"ajouter $6$", r"$3\rightarrow\ 2\uparrow$", r"$1\uparrow\ 6\rightarrow\ 2\uparrow$",
       r"$2\rightarrow\ 3\uparrow\ 4\rightarrow$", r"On répond $3{,}5$", r"$(45 ; 5)$", r"$125$ pas", r"$(-30 ; -10)$",
       r"$38$ pas sur $14$ pas", r"$(24 ; 52)$", r"Élio", r"Inès", r"Bastien", r"$4\rightarrow\ 2\uparrow$", r"$(10 ; 20)$",
       r"$2\uparrow\ 1\rightarrow\ 1\downarrow\ 1\rightarrow$", r"dit $14$", r"pentagone", r"club de programmation"]
DEJA = [r"Lina", r"Tom", r"Ninon", r"Sami", r"tartine", r"$7 \times 4$", r"$2\uparrow\ 5\rightarrow\ 1\uparrow$",
        r"$2\rightarrow\ 3\uparrow\ 1\leftarrow$", r"rectangle de $80$ pas sur $40$ pas", r"carrés de côté $20$"]
controle_donnees(DON, DEJA, "Lina, Tom, Ninon, Sami, tartine, 7 × 4, chemins du cours, rectangle 80 × 40, carrés de côté 20")
txt_q = " ".join(str(v_) for q_ in V.QUESTIONS for k_, v_ in q_.items() if k_ not in ("figure", "figure_corrige", "id")) + ctx
SRC_NB = set(re.findall(NUM, tout)) - set(re.findall(r"\d{4}", tout))
NB_Q = {n_ for n_ in set(re.findall(NUM, txt_q)) - set(re.findall(r"\d{4}", txt_q)) if "{,}" not in n_}
INHERENTS = {str(k_) for k_ in range(46)} | {"90", "360"}
pris = sorted(NB_Q - INHERENTS & SRC_NB)
V.ok(not pris, f"les nombres au-delà de 45 des questions ({sorted(NB_Q - INHERENTS)}) sont absents des sources (sauf 90 et 360 degrés) {pris}")
SRC_PROG = [("*", 3, "+", 4), ("+", 2, "*", 4)]
V.ok(("-", 3, "*", 5) not in SRC_PROG and ("*", 4, "+", 10) not in SRC_PROG and run("a4", [5]).dits != [(5 + 2) * 4 - 3]
     and run("x3", [5]).dits != [5 * 3 + 4], "programmes de calcul différents de ceux du cours et des exercices (réponse × 3 + 4 ; (réponse + 2) × 4 − 3)")

# ================================================================ figures
fin_figures()
ENONCES = [n_ for n_ in FIG if n_.endswith("_enonce")]
V.ok(all("otGreen" not in FIG[n_] and "otOrange" not in FIG[n_] for n_ in ENONCES),
     f"les {len(ENONCES)} figures d'énoncé sont sans vert ni orange (aucun élément de réponse)")
V.ok(all(not FM.CHEMINS[n_] for n_ in FM.CHEMINS if n_.endswith("_enonce")) and not [n_ for n_ in FM.TRACES if n_.endswith("_enonce") and n_ != "b4_enonce"],
     "énoncés : aucun chemin du robot ni tracé du lutin dessiné (sauf le tracé à reproduire du b4)")
V.ok(all("otGreen" in FIG[n_] for n_ in FIG if n_.endswith("_corrige")), "chaque corrigé est complété en vert foncé")
V.ok(all(n_ in FM.TOLERE for n_ in FIG if FM.TOLERE.get(n_)) and sorted(FM.TOLERE) == sorted(
    ["a3_enonce", "a4_enonce", "b1_enonce", "b2_enonce", "b3_enonce", "b4_corrige", "b5_enonce", "x3_enonce", "x6_enonce", "x8_enonce"]),
     "tolérance « texte sur fond coloré » réservée aux 10 figures de blocs Scratch (contrôlées par controle_scratch.py)")
V.fin()
