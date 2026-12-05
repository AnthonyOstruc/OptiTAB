# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Comprendre et comparer des chances » (CM2, notion 310).

Issues recomptées dans les figures (secteurs, jetons, boules) ; chances « a sur b » recalculées ; comparaisons à la
moitié et sur un même total ; tirage sans remise ; arbres et tableau des couples ; données absentes des sources.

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
# ---------------------------------------------------------------- outils propres au quiz 310
FO = FM.FORMES
TB = FM.TABLEAUX
scan_relations(25)


def evenement(t_):
    """Condition d'un évènement écrit en français -> prédicat sur un numéro."""
    if m_ := re.search(r"multiple de \$(\d+)\$", t_):
        return lambda k, d=int(m_[1]): k % d == 0
    if m_ := re.search(r"plus grand que \$(\d+)\$", t_):
        return lambda k, d=int(m_[1]): k > d
    if m_ := re.search(r"de \$(\d+)\$ à \$(\d+)\$", t_):
        return lambda k, a=int(m_[1]), b=int(m_[2]): a <= k <= b
    if "impair" in t_:
        return lambda k: k % 2 == 1
    if "pair" in t_:
        return lambda k: k % 2 == 0
    m_ = re.fullmatch(r"Obtenir \$(\d+)\$", t_)
    return lambda k, n=int(m_[1]): k == n


def chances(t_):
    """« $a$ chances sur $b$ » -> (a, b)."""
    m_ = re.search(r"\$(\d+)\$ chances? sur \$(\d+)\$", t_)
    return int(m_[1]), int(m_[2])


def secteurs(nom):
    return [(c_, float(x_), float(a_), float(b_)) for c_, x_, a_, b_ in
            re.findall(r"\\fill\[([^\]]+)\] \(([-\d.]+),[-\d.]+\) -- \([-\d.]+,[-\d.]+\) arc\[start angle=([-\d.]+),end angle=([-\d.]+)", FIG[nom])]


def jetons_code(nom, r_):
    return [c_ for c_ in re.findall(r"\\filldraw\[fill=([^,\]]+),draw=otNavy,line width=\.7pt\] \([-\d.]+,[-\d.]+\) circle \(%s\)" % re.escape(r_), FIG[nom])]


# ================================================================ quiz 1
V.titre("Quiz 1 : issues, chances, comparaisons")
q = Q["s1"]
R1 = FO["s1_enonce"]["roues"][0]
iss1 = [int(l_.strip("$")) for l_ in R1["labels"]]
S1 = secteurs("s1_enonce")
V.ok(iss1 == list(range(1, 9)) and len(S1) == 8 and all(abs(b_ - a_ - 45) < 1e-9 for *_, a_, b_ in S1),
     "s1 : 8 secteurs égaux (45° chacun, relus dans le code), numérotés de 1 à 8")
nb1 = [sum(evenement(c_)(k) for k in iss1) for c_ in q["choix"]]
V.cle(q, [n_ == 0 for n_ in nb1])
V.ok(nb1 == [0, 4, 8, 2], "s1 : favorables recomptés : 9 → 0 (impossible), pair → 4, de 1 à 8 → 8 (certain), multiple de 3 → 2")

q = Q["s2"]
J2 = jetons_code("s2_enonce", "0.2")
n2 = nombres(q["enonce"])
V.ok(J2 == FO["s2_enonce"]["sacs"][0] and [J2.count(c_) for c_ in ("white", FM.GRIS, FM.NOIR)] == n2[:3],
     "s2 : jetons recomptés dans la figure : 1 blanc, 2 gris, 5 noirs")
a2, b2 = chances(q["enonce"])
V.vf(q, Fr(J2.count("white"), len(J2)) == Fr(a2, b2))
V.ok(len(J2) == 8 and len({"white", FM.GRIS, FM.NOIR}) == b2, "s2 : 8 jetons ; « 1 sur 3 » compte les couleurs (piège)")

q = Q["s3"]
B3 = FO["s3_enonce"]["boules"]
lab3 = sorted(nombres(" ".join(re.findall(r"\{(\$\d+\$)\}", FIG["s3_enonce"]))))
V.ok(B3 == list(range(1, 13)) and lab3 == B3, "s3 : 12 boules numérotées de 1 à 12 (numéros relus dans la figure)")
cnt3 = [sum(evenement(g_)(k) for k in B3) for g_ in q["gauche"]]
app = [[chances(d_) == (n_, len(B3)) for d_ in q["droite"]] for n_ in cnt3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, f"s3 : favorables recomptés {cnt3} sur 12, appariement unique")
T3 = TB["s3_corrige"]
V.ok([chances(l_[2] .replace("sur", "chances sur")) for l_ in T3[1:]] == [(n_, 12) for n_ in cnt3]
     and [nombres(l_[1]) for l_ in T3[1:]] == [[k for k in B3 if evenement(g_)(k)] for g_ in q["gauche"]],
     "s3 : tableau du corrigé : listes des favorables et chances recalculées")
V.ok(sum(evenement(q["gauche"][2])(k) for k in B3) + 1 == sum(k >= 8 for k in B3), "s3 : piège = compter le 8 dans « plus grand que 8 » (5 au lieu de 4)")

q = Q["s4"]
n4 = nombres(q["enonce"])
S4 = secteurs("s4_enonce")
roues4 = {}
for c_, x_, a_, b_ in S4:
    roues4.setdefault(x_, []).append((c_, b_ - a_))
tot4 = [(len(v_), sum(c_ == FM.GRIS for c_, _ in v_), [d_ for _, d_ in v_]) for _, v_ in sorted(roues4.items())]
V.ok([(t_, g_) for t_, g_, _ in tot4] == [(n4[0], n4[1]), (n4[2], n4[3])] and all(abs(x_ - 360 / t_) < 1e-3 for t_, _, d_ in tot4 for x_ in d_),
     "s4 : secteurs relus dans le code : roue A 7 égaux dont 4 gris, roue B 10 égaux dont 5 gris")
pA, pB = Fr(n4[1], n4[0]), Fr(n4[3], n4[2])
V.vf(q, pA > pB and n4[1] < n4[3])
V.ok(2 * n4[1] > n4[0] and 2 * n4[3] == n4[2], "s4 : A : 4 + 4 = 8 > 7 (plus de la moitié) ; B : 5 + 5 = 10 (la moitié)")

q = Q["s5"]
SAC5 = {s_: (int(a_), int(b_)) for s_, a_, b_ in re.findall(r"sac ([ABC]), \$(\d+)\$ noirs et \$(\d+)\$ blancs", q["enonce"])}
code5 = jetons_code("s5_enonce", "0.15")
V.ok([(l_.count(FM.NOIR), l_.count("white")) for l_ in FO["s5_enonce"]["sacs"]] == list(SAC5.values())
     and len(code5) == sum(a_ + b_ for a_, b_ in SAC5.values()), "s5 : jetons des trois sacs recomptés dans la figure = énoncé")
P5 = {s_: Fr(a_, a_ + b_) for s_, (a_, b_) in SAC5.items()}
c5 = q["choix"]
n51 = nombres(c5[1])
verites = [P5["B"] == Fr(1, 2), Fr(n51[0], n51[1]) == Fr(n51[2], n51[3]), max(P5, key=P5.get) == "C", P5["A"] > P5["C"], P5["A"] > Fr(1, 2)]
V.cle(q, verites)
V.ok(SAC5["C"][0] == max(a_ for a_, _ in SAC5.values()) and max(P5, key=P5.get) == "B" and (n51[0], n51[1]) == (SAC5["A"][0], sum(SAC5["A"]))
     and n51[3] == sum(SAC5["C"]), "s5 : C a le plus de noirs mais le moins de chances (piège) ; A ramené sur 15, le total de C")

# ================================================================ quiz 2
V.titre("Quiz 2 : pas de mémoire, deux étapes")
q = Q["t1"]
n1 = nombres(q["enonce"])
P1 = FO["t1_corrige"]
V.ok(len(P1["passes"]) == n1[1] and n1[0] not in P1["passes"] and P1["faces"] == list(range(1, 7)),
     "t1 : 9 lancers d'avant sans 6 ; six faces")
V.vf(q, Fr(1, len(P1["faces"])) == Fr(*chances(q["enonce"])))

q = Q["t2"]
T2 = FO["t2_corrige"]
nb2, nn2 = nombres(q["enonce"])[:2]
V.ok(T2["avant"].count("white") == nb2 and T2["avant"].count(FM.NOIR) == nn2 and sorted(T2["apres"] + [T2["tire"]]) == sorted(T2["avant"])
     and FO["t2_corrige"]["sacs"] == [T2["avant"], T2["apres"]], "t2 : sac après = sac avant moins le blanc tiré (relu dans la figure)")
reste = (T2["apres"].count("white"), len(T2["apres"]))
V.cle(q, [chances(c_) == reste for c_ in q["choix"]])
V.ok(chances(q["choix"][1]) == (nb2, nb2 + nn2), "t2 : piège = chances du début (3 sur 5), comme avec remise")

q = Q["t3"]
A3 = FO["t3_corrige"]
fav3 = [f_ for f_ in A3["feuilles"] if f_[0] == "P" and int(f_[1].strip("$")) % 2 == 1]
e_ = q["etapes"]
V.ok(len(A3["feuilles"]) == 2 * nombres(q["enonce"])[0] and A3["vert"] == fav3, "t3 : arbre 2 × 3 = 6 chemins ; favorables (P ; 1) et (P ; 3) en vert")
V.ok([x_.split()[0] for x_ in e_] == ["Vérifier", "Tracer", "Compter", "Repérer", "Conclure"]
     and nombres(e_[2])[-1] == len(A3["feuilles"]) and nombres(e_[3]) == [int(f_[1].strip("$")) for f_ in fav3]
     and chances(e_[4]) == (len(fav3), len(A3["feuilles"])), "t3 : vérifier → arbre → total → favorables → conclusion ; nombres des étapes recalculés")

q = Q["t4"]
A4 = FO["t4_corrige"]
fav4 = [f_ for f_ in A4["feuilles"] if f_[0] != f_[1]]
V.ok(len(A4["feuilles"]) == 4 and A4["vert"] == fav4, "t4 : 4 couples ordonnés ; (B ; N) et (N ; B) en vert")
V.vf(q, Fr(len(fav4), len(A4["feuilles"])) == Fr(*chances(q["enonce"])))
V.ok(len({tuple(sorted(f_)) for f_ in A4["feuilles"]}) == 3, "t4 : piège = 3 résultats sans ordre, qui n'ont pas les mêmes chances")

q = Q["t5"]
R5 = FO["t5_enonce"]["roues"][0]
num5 = [int(l_.strip("$")) for l_ in R5["labels"]]
S5 = secteurs("t5_enonce")
V.ok(num5 == [1, 2, 3] and len(S5) == 3 and all(abs(b_ - a_ - 120) < 1e-9 for *_, a_, b_ in S5), "t5 : roue à 3 secteurs égaux (120°), numéros 1, 2, 3")
cible = nombres(q["enonce"])[-1]
couples = [(a_, b_) for a_ in num5 for b_ in num5]
fav5 = [c_ for c_ in couples if sum(c_) == cible]
V.saisies(q, sp.Integer(len(fav5)))
V.ok(len(couples) == nombres(q["enonce"])[1] and [int(r_) for r_ in q["refusees"]] == [len({tuple(sorted(c_)) for c_ in fav5}), 1],
     "t5 : 9 couples ; refusées = ordre oublié (2), une seule case (1)")
T5 = TB["t5_corrige"]
V.ok([[nombres(x_)[0] for x_ in l_[1:]] for l_ in T5[1:]] == [[a_ + b_ for b_ in num5] for a_ in num5], "t5 : tableau des sommes recalculé")

interdits_enonces({"s1_enonce": ["9"], "s2_enonce": ["8", "sur"], "s3_enonce": ["sur"], "s4_enonce": ["sur", "moitié"], "s5_enonce": ["sur"],
                   "t5_enonce": ["somme", "sur"]})

# ================================================================ données
V.titre("Données")
DON = [r"$12$ boules", r"$7$ secteurs égaux", r"$1$ jeton blanc", r"$9$ derniers lancers", r"$3$ secteurs égaux", r"$5$ noirs et $10$ blancs",
       r"$8$ secteurs égaux"]
DEJA = [r"$2+3+5=10$", r"$6\div2=3$", r"$3\times2=6$", r"$4\times4=16$", r"$13+13=26$"]
controle_donnees(DON, DEJA, "2+3+5=10, 6÷2=3, 3×2=6, 4×4=16, 13+13=26")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
