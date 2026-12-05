# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Longueurs et périmètres » (CM1, notion 322).

Unités et préfixes recalculés, conversions recalculées,
comparaisons dans la même unité, lecture de règle, périmètres recalculés, côtés des figures mesurés à l'échelle,
étapes enchaînées, données absentes des sources.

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
# ---------------------------------------------------------------- outils propres au quiz 322
scan_relations(30)
TB = FM.TABLEAUX
RG = FM.RANGS
PL = FM.POLYS
EN_M = {"km": Fr(1000), "hm": Fr(100), "dam": Fr(10), "m": Fr(1), "dm": Fr(1, 10), "cm": Fr(1, 100), "mm": Fr(1, 1000)}


def longueur(t_):
    """« $3{,}07$ m » -> longueur en mètres (Fraction)."""
    m_ = re.fullmatch(r"\$([^$]+)\$ (km|hm|dam|m|dm|cm|mm)", t_.strip())
    return val(m_.group(1)) * EN_M[m_.group(2)]


def cotes_ok(nom):
    """Chaque côté dessiné mesure (longueur réelle) x (échelle) : figure à l'échelle."""
    s_, pts, cotes = PL[nom]
    n_ = len(pts)
    return all(abs(math.hypot(pts[(i_ + 1) % n_][0] - pts[i_][0], pts[(i_ + 1) % n_][1] - pts[i_][1]) - s_ * float(c_)) < 1e-6
               for i_, c_ in enumerate(cotes))


# ================================================================ quiz 1
V.titre("Quiz 1 : unités, conversions, mesure")
q = Q["s1"]
c1 = [longueur(c_) for c_ in q["choix"]]
V.cle(q, [Fr(1) <= c_ <= Fr(3) for c_ in c1])
V.ok([longueur(l_[0]) for l_ in TB["s1_corrige"][1:]] == sorted(c1) and TB["s1_corrige"][2][0] == q["choix"][q["bonne"]],
     "s1 : un lit entre 1 m et 3 m ; tableau de repères rangé du plus court au plus long, le lit sur la ligne de 2 m")

q = Q["s2"]
f2 = [longueur(f_ + " " + u_) for f_, u_ in re.findall(r"(\$[^$]+\$) (km|hm|dam|m|dm|cm|mm)\b", q["enonce"])]
V.vf(q, f2[0] == f2[1])
V.ok(RG["s2_corrige"]["tetes"] == ["km", "hm", "dam", "m"] and RG["s2_corrige"]["lignes"] == [["", "4", "0", "0"]] and EN_M["hm"] == 100,
     "s2 : tableau km | hm | dam | m : 4 en hm, zéros en dam et en m -> 400 m")

q = Q["s3"]
gv = [longueur(g_) for g_ in q["gauche"]]
dv = [longueur(d_) for d_ in q["droite"]]
app = [[g_ == d_ for d_ in dv] for g_ in gv]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, f"s3 : longueurs converties en mètres {gv}, appariement unique")
V.ok([l_[0] for l_ in TB["s3_corrige"][1:]] == q["gauche"]
     and all(relation(formules(l_[1])[0]) and longueur(l_[0]) == longueur("$" + formules(l_[1])[0].split(" = ")[1] + "$ " + l_[1].split()[-1])
             for l_ in TB["s3_corrige"][1:]),
     "s3 : tableau des conversions recalculé (calcul juste, même longueur)")

q = Q["s4"]
a4, b4 = [longueur(f_ + " " + u_) for f_, u_ in re.findall(r"(\$[^$]+\$) (km|hm|dam|m|dm|cm|mm)\b", q["enonce"])]
V.vf(q, a4 < b4)
br = FM.BARRES["s4_corrige"]
V.ok([v_ for v_, _ in br] == [int(a4 * 100), int(b4 * 100)] and all(abs(l_ - v_ * .045) < 1e-9 for v_, l_ in br),
     "s4 : barres à la même échelle (90 cm et 86 cm), départs alignés")

q = Q["s5"]
fA, fB = [val(f_) for f_ in formules(q["enonce"])]
ab = fB - fA
V.cle(q, [longueur(c_) == ab / 100 for c_ in q["choix"]])
V.ok(FM.REGLES["s5_enonce"][1:] == FM.REGLES["s5_corrige"][1:] == (fA, fB)
     and [longueur(c_) for c_ in q["choix"]][1] == fB / 100 and [longueur(c_) for c_ in q["choix"]][3] == (fA + fB) / 100,
     "s5 : règle : A sur 1,7 et B sur 8,2 ; pièges = lecture de B seule, somme des graduations")

# ================================================================ quiz 2
V.titre("Quiz 2 : périmètres")
q = Q["t1"]
n1 = nombres(q["enonce"])
V.vf(q, 4 * n1[0] == n1[1])
V.ok(cotes_ok("t1_corrige") and PL["t1_corrige"][2] == [7] * 4 and len(FM.GEO["t1_corrige"]["ticks"]) == 4 and len(FM.GEO["t1_corrige"]["droits"]) == 4,
     "t1 : carré dessiné à l'échelle, quatre côtés codés égaux, quatre angles droits")

q = Q["t2"]
cot = [val(f_) for f_ in formules(q["enonce"])]
c2 = [val(c_.split("$")[1]) for c_ in q["choix"]]
V.cle(q, [c_ == sum(cot) for c_ in c2])
V.ok(sorted(c2[1:]) == sorted(sum(cot) - c_ for c_ in cot) and cotes_ok("t2_enonce") and cotes_ok("t2_corrige")
     and sorted(PL["t2_corrige"][2]) == sorted(cot),
     "t2 : pièges = deux côtés sur trois ; triangle construit à l'échelle avec les trois longueurs")

q = Q["t3"]
P3, L3 = nombres(q["enonce"])[:2]
l3 = Fr(P3 - 2 * L3, 2)
et = q["etapes"]
V.ok(all(relation(f_) is not False for e_ in et for f_ in formules(e_)) and all(e_.endswith(".") or e_.endswith(".$") for e_ in et),
     "t3 : étapes justes, chacune finit par un point (dans la formule si elle termine la phrase)")
V.ok("$8 + 8 = 16$" in et[1] and "$26 - 16 = 10$" in et[2] and "$10 " + BS + "div 2 = 5$" in et[3] and "26.$" in et[4]
     and "deux longueurs" in et[0] and l3 == 5,
     "t3 : chaque étape reprend la précédente (16, puis 10, puis 5) ; largeur recalculée : 5 cm")
V.ok(cotes_ok("t3_corrige") and PL["t3_corrige"][2] == [L3, l3, L3, l3], "t3 : rectangle 8 cm sur 5 cm dessiné à l'échelle")

q = Q["t4"]
n4 = nombres(q["enonce"])
V.vf(q, 4 * n4[0] == 2 * (n4[1] + n4[2]))
rp = FM.REPORTS["t4_corrige"]["lignes"]
V.ok(rp == [[n4[0]] * 4, [n4[1], n4[2], n4[1], n4[2]]] and [sum(l_) for l_ in rp] == [20, 18],
     "t4 : reports bout à bout : 5 + 5 + 5 + 5 = 20 et 7 + 2 + 7 + 2 = 18")

q = Q["t5"]
L5, l5, p5 = [val(f_) for f_ in formules(q["enonce"])]
rep = 2 * (L5 + l5) - p5
V.saisies(q, sp.Rational(rep.numerator, rep.denominator), tol=1e-9)
V.ok([val(r_.replace(",", "{,}")) for r_ in q["refusees"]] == [2 * (L5 + l5), L5 + l5 - p5, 2 * (L5 + l5) + p5]
     and cotes_ok("t5_enonce") and cotes_ok("t5_corrige"),
     "t5 : refusées = porte oubliée (47), demi-tour (22,1), porte ajoutée (48,4) ; enclos à l'échelle")

interdits_enonces({"s5_enonce": ["6{,}5", "65"], "t2_enonce": ["13{,}8"], "t5_enonce": ["45{,}6", "47"]})

# ================================================================ données
V.titre("Données")
DON = [r"d'un lit", r"$4$ hm mesure $400$ m", r"$3{,}07$ m", r"$307$ mm", r"$0{,}37$ km", r"$37$ dm", r"$0{,}9$ m",
       r"$86$ cm", r"$1{,}7$ cm", r"$8{,}2$ cm", r"$4{,}6$ cm", r"$6{,}2$ cm", r"$14{,}5$ m", r"$1{,}4$ m"]
DEJA = [r"2{,}35", r"12{,}3", r"0{,}41", r"7{,}2", r"0{,}26", r"64-12=52", r"12{,}5", r"0{,}75", r"4{,}3-0{,}7=3{,}6"]
controle_donnees(DON, DEJA, "2,35, 12,3, 0,41, 7,2, 0,26, 64 - 12 = 52, 12,5, 0,75, 4,3 - 0,7 = 3,6")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
