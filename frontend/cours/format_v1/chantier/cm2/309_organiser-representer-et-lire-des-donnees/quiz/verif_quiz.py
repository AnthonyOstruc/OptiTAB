# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Organiser, représenter et lire des données » (CM2, notion 309).

Bâtons recomptés ; moitié ; sommes de colonnes ; hauteurs des barres = graduations × pas ; affirmations du choix
multiple ; points des courbes ; ordre des étapes ; parts des disques ; données absentes des sources.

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
# ---------------------------------------------------------------- outils propres au quiz 309
FO = FM.FORMES
TB = FM.TABLEAUX
scan_relations(30)


def segments(code, style):
    return len(re.findall(re.escape(r"\draw[%s]" % style) + r" \(", code))


def barres_lues(nom):
    """Hauteurs des barres relues dans le code (rectangles posés sur l'axe) et ramenées en unités."""
    k_ = FO[nom]["k"]
    return [round(float(h_) / k_, 6) for _, h_ in re.findall(r"\(([-\d.]+),0\) rectangle \([-\d.]+,([-\d.]+)\)", FIG[nom])]


def points_lus(nom, kx, ky, x0=0):
    return [(round(float(a_) / kx + x0, 6), round(float(b_) / ky, 6))
            for a_, b_ in re.findall(r"\\fill\[[^\]]+\] \(([-\d.]+),([-\d.]+)\) circle \(\.065\)", FIG[nom])]


def secteurs(nom):
    return [(c_, float(a_), float(b_)) for c_, a_, b_ in
            re.findall(r"\\fill\[([^\]]+)\] \(0,0\) -- \([-\d.]+,[-\d.]+\) arc\[start angle=([-\d.]+),end angle=([-\d.]+)", FIG[nom])]


# ================================================================ quiz 1
V.titre("Quiz 1 : relevés, tableaux et barres")
q = Q["q1"]
REL1 = dict(FO["q1_enonce"]["releve"])
st1 = "otNavy,line width=1.1pt"
V.ok(segments(FIG["q1_enonce"], st1) == sum(REL1.values()) and FO["q1_corrige"]["releve"] == FO["q1_enonce"]["releve"],
     f"q1 : bâtons recomptés dans la figure ({sum(REL1.values())} traits : paquets de 4 + 1 barre, bâtons seuls)")
pomme = REL1["pomme"]
V.cle(q, [nombres(c_)[0] == pomme for c_ in q["choix"]])
V.ok(segments(FIG["q1_corrige"], "%s,line width=1.1pt" % FM.V6) == pomme and nombres(q["choix"][1])[0] == 4 * (pomme // 5) + pomme % 5
     and {nombres(c_)[0] for c_ in q["choix"][2:]} == {REL1["poire"], REL1["banane"]},
     "q1 : ligne de la pomme en vert (12 traits) ; pièges = paquets comptés 4 (10), lignes voisines (7 et 9)")

q = Q["q2"]
n2, t2 = nombres(q["enonce"])[:2]
V.vf(q, 2 * t2 > n2)
C2 = FO["q2_corrige"]
V.ok(C2 == {"total": n2, "tete": t2} and FIG["q2_corrige"].count("rectangle") == n2 and FIG["q2_corrige"].count("otGreen!35") == t2,
     "q2 : bande de 30 cases, 13 en vert, moitié marquée à 15")

q = Q["q3"]
T3 = FO["q3_enonce"]["tableau"]
zoo = sum(T3[c_]["zoo"] for c_ in T3)
V.saisies(q, sp.Integer(zoo))
V.ok([int(r_) for r_ in q["refusees"]] == [T3["CM1"]["zoo"], sum(T3["CM1"].values())],
     "q3 : refusées = une seule case (11), total de la ligne CM1 (27)")
L3 = TB["q3_corrige"]
V.ok([nombres(x_)[0] for x_ in L3[-1][1:]] == [sum(T3[c_][k_] for c_ in T3) for k_ in ("piscine", "cinéma", "zoo")]
     and [[nombres(x_)[0] for x_ in l_[1:]] for l_ in TB["q3_enonce"][1:]] == [[T3[c_][k_] for k_ in ("piscine", "cinéma", "zoo")] for c_ in T3],
     "q3 : tableau de l'énoncé = données ; ligne des totaux du corrigé recalculée (21, 13, 19)")

q = Q["q4"]
B4 = FO["q4_enonce"]
lus4 = barres_lues("q4_enonce")
V.ok(lus4 == B4["vals"] and all(v_ % B4["pas"] == 0 for v_ in B4["vals"]) and barres_lues("q4_corrige") == B4["vals"],
     f"q4 : hauteurs des barres relues dans le code = {lus4} ; chaque barre s'arrête sur une graduation")
mer = B4["vals"][B4["cats"].index("mer.")]
V.vf(q, mer == nombres(q["enonce"])[-1])
V.ok(mer // B4["pas"] == 7 and B4["pas"] == 4 and "8" in str(B4), "q4 : 7 graduations de 4 (nombres écrits de 8 en 8)")

q = Q["q5"]
B5 = FO["q5_enonce"]
A_, B_, C_ = B5["vals"]
p5 = B5["pas"]
V.ok(barres_lues("q5_enonce") == B5["vals"] and all(v_ % p5 == 0 for v_ in B5["vals"]), f"q5 : hauteurs relues {B5['vals']}, pas de {p5}")
tot5 = A_ + B_ + C_
verites = [C_ - A_ == nombres(q["choix"][0])[0], tot5 == nombres(q["choix"][1])[0], 2 * A_ > tot5,
           B_ // p5 == nombres(q["choix"][3])[0], C_ == nombres(q["choix"][4])[0]]
V.cle(q, verites)
V.ok(C_ // p5 == nombres(q["choix"][4])[0], "q5 : « 9 crêpes » = nombre de graduations de C (piège), et non le nombre de crêpes")

# ================================================================ quiz 2
V.titre("Quiz 2 : courbes, disques, choix du graphique")
q = Q["r1"]


def adaptes(situation):
    a_ = set()
    if re.search(r"minute|mois|heure|semaine", situation):
        a_.add("Une courbe")
    if "comparer" in situation:
        a_.add("Des barres")
    if "part de" in situation:
        a_.add("Un disque")
    if "classe par classe" in situation and "deux" in situation:
        a_.add("Un tableau à double entrée")
    return a_


app = [[d_ in adaptes(g_) for d_ in q["droite"]] for g_ in q["gauche"]]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, "r1 : évolution → courbe, comparaison → barres, parts d'un tout → disque, "
                                                                     "deux critères → tableau : appariement unique")

q = Q["r2"]
X2, Y2 = FO["r2_enonce"]["x"], FO["r2_enonce"]["y"]
V.ok(points_lus("r2_enonce", .9, .25) == [(float(x_), float(y_)) for x_, y_ in zip(X2, Y2)] and FO["r2_corrige"] == FO["r2_enonce"],
     "r2 : points relus dans le code (mois, kg) = données")
m1, m3, gain = nombres(q["enonce"])[:3]
V.vf(q, Y2[X2.index(m3)] - Y2[X2.index(m1)] == gain)
V.ok(Y2[X2.index(m3)] == 8 and Y2 == sorted(Y2), "r2 : piège = lire 8 kg sans enlever la masse de départ")

q = Q["r3"]
rel3 = [(int(h_), int(t_)) for t_, h_ in re.findall(r"\$(\d+)\$ °C à \$(\d+)\$ h", q["enonce"])]
X3, Y3 = FO["r3_corrige"]["x"], FO["r3_corrige"]["y"]
V.ok(rel3 == list(zip(X3, Y3)) and points_lus("r3_corrige", .35, .14, 6) == [(float(x_), float(y_)) for x_, y_ in rel3],
     "r3 : courbe du corrigé = relevés de l'énoncé (points relus dans le code)")
e_ = q["etapes"]
V.ok([x_.split()[0] for x_ in e_] == ["Tracer", "Graduer", "Placer", "Relier", "Lire"], "r3 : axes → graduations → points → tracé → lecture : chaque étape a besoin de la précédente")
im = Y3.index(max(Y3))
V.ok(X3[im] == nombres(e_[4])[0] and Y3[:im + 1] == sorted(Y3[:im + 1]) and Y3[im:] == sorted(Y3[im:], reverse=True)
     and (nombres(e_[2])[0], nombres(e_[2])[1]) in rel3, "r3 : la température monte jusqu'à 14 h puis baisse ; le point cité (14 h, 19 °C) est un relevé")

q = Q["r4"]
n4, a4 = nombres(q["enonce"])[:2]
V.vf(q, n4 % 4 == 0 and n4 // 4 == a4)
S4 = secteurs("r4_corrige")
V.ok(len(S4) == 4 and all(abs(b_ - a_ - 90) < 1e-9 for _, a_, b_ in S4) and [c_ for c_, _, _ in S4].count("otGreen!35") == 1
     and nombres(" ".join(re.findall(r"\{\$(\d+)\$\}", FIG["r4_corrige"]))) == [n4 // 4] * 4 and n4 // 2 == a4,
     "r4 : quatre quarts de 90° marqués 16 ; 32 est la moitié (piège)")

q = Q["r5"]
C5 = FO["r5_enonce"]
n5 = nombres(q["enonce"])
parts = dict(C5["parts"])
V.ok(C5["total"] == n5[1] and n5[0] == 8 == sum(parts.values()), "r5 : 8 parts égales, total 56")
S5 = secteurs("r5_enonce")
V.ok(len(S5) == 4 and [round((b_ - a_) / 45, 6) for _, a_, b_ in S5] == [float(k_) for k_ in parts.values()]
     and abs(sum(b_ - a_ for _, a_, b_ in S5) - 360) < 1e-9, "r5 : secteurs relus dans le code : 2, 2, 3 et 1 huitièmes (45° chacun), tour complet")
une = C5["total"] // 8
V.saisies(q, sp.Integer(parts["judo"] * une))
V.ok(C5["total"] % 8 == 0 and [int(r_) for r_ in q["refusees"]] == [une, parts["judo"]]
     and [c_ for c_, a_, b_ in secteurs("r5_corrige") if c_ == "otGreen!35" and abs(b_ - a_ - 135) < 1e-9],
     "r5 : une part = 56 ÷ 8 = 7 ; judo = 3 parts (135°, en vert) ; refusées = une part (7), nombre de parts (3)")

interdits_enonces({"q1_enonce": ["12"], "q3_enonce": ["19"], "q4_enonce": ["28"], "q5_enonce": ["35", "45", "100"],
                   "r2_enonce": ["pris"], "r5_enonce": ["21", "7"]})

# ================================================================ données
V.titre("Données")
DON = [r"$13$ réponses", r"$56$ élèves", r"$64$ élèves", "crêpes", "chiot", "zoo", "judo", r"$9$ °C à $8$ h"]
DEJA = [r"$6+4+2+4=16$", r"$40\div2=20$", r"$80\div2=40$", r"$18-6=12$"]
controle_donnees(DON, DEJA, "6+4+2+4=16, 40÷2=20, 80÷2=40, 18-6=12")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
