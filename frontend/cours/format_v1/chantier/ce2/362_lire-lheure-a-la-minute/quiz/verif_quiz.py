# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Lire l’heure à la minute » (CE2, notion 362).

Aiguilles relues dans le code TikZ et lues comme un élève ; heures dites en mots traduites sur 24 h ; ordre de la journée ; heures absentes des sources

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
# ---------------------------------------------------------------- outils propres au quiz 362
scan_relations(20)
HO = FM.HORLOGES
MOTS = {"une": 1, "un": 1, "deux": 2, "trois": 3, "quatre": 4, "cinq": 5, "six": 6, "sept": 7, "huit": 8, "neuf": 9, "dix": 10,
        "onze": 11, "douze": 12, "quinze": 15, "vingt": 20, "vingt-cinq": 25, "trente": 30, "trente-cinq": 35}


def heures(t_):
    r"""Heures écrites en chiffres : « $11$ h $20$ » -> (11, 20)."""
    return [(int(a_), int(b_)) for a_, b_ in re.findall(r"\$(\d+)\$ h \$(\d+)\.?\$", t_)]


def en_mots(t_):
    """Heure dite en mots, sur 24 h : « dix heures moins vingt-cinq » -> (9, 35) ; « sept heures dix du soir » -> (19, 10)."""
    m_ = re.search(r"([\w-]+) heures?(?: (et quart|et demie|moins le quart|moins ([\w-]+)|([\w-]+)))?( du soir| de l'après-midi)?",
                   t_.lower())
    h_ = MOTS[m_.group(1)]
    suite = m_.group(2) or ""
    if suite == "et quart":
        mi = 15
    elif suite == "et demie":
        mi = 30
    elif suite == "moins le quart":
        h_, mi = h_ - 1, 45
    elif m_.group(3):
        h_, mi = h_ - 1, 60 - MOTS[m_.group(3)]
    elif m_.group(4) and m_.group(4) in MOTS:
        mi = MOTS[m_.group(4)]
    else:
        mi = 0
    if m_.group(5):
        h_ += 12
    return (h_, mi)


def aiguilles(code):
    """Aiguilles relues dans le code TikZ : traits pleins à bout rond partant d'un centre ; renvoie, par cadran,
    (angle petite aiguille, angle grande aiguille) en degrés depuis le 12, dans le sens des aiguilles d'une montre."""
    out = []
    for l_ in code.splitlines():
        m_ = re.match(r"\\draw\[otNavy,line width=([\d.]+)pt,line cap=round\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\);", l_.strip())
        if not m_:
            continue
        ep, x0, y0, x1, y1 = float(m_.group(1)), *map(float, m_.groups()[1:])
        ang = (90 - math.degrees(math.atan2(y1 - y0, x1 - x0))) % 360
        out.append((ep, ang, math.hypot(x1 - x0, y1 - y0)))
    cad = []
    for i_ in range(0, len(out), 2):
        (e1, a1, l1), (e2, a2, l2) = out[i_], out[i_ + 1]
        assert e1 > e2 and l1 < l2, "petite aiguille courte et épaisse, grande aiguille longue et fine"
        cad.append((a1, a2))
    return cad


def lire(code):
    """Lecture d'élève : minutes par la grande aiguille, heures par la petite (le nombre déjà dépassé)."""
    res = []
    for ah, am in aiguilles(code):
        mi = round(am / 6) % 60
        h_ = round((ah - mi / 2) / 30) % 12 or 12
        assert abs(am - 6 * mi) < .3 and abs((ah - 30 * (h_ % 12) - mi / 2 + 180) % 360 - 180) < .3, "aiguilles cohérentes"
        res.append((h_, mi))
    return res


V.ok(heures(r"$11$ h $20$ et $5$ h $03$") == [(11, 20), (5, 3)] and en_mots("Dix heures moins vingt-cinq") == (9, 35)
     and en_mots("neuf heures moins dix du soir") == (20, 50) and en_mots("six heures et quart") == (6, 15)
     and en_mots("Sept heures dix du soir") == (19, 10) and en_mots("cinq heures moins vingt-cinq de l'après-midi") == (16, 35)
     and en_mots("dix heures moins le quart") == (9, 45), "lecteurs d'heures en chiffres et en mots (et quart, moins le quart, moins vingt-cinq, du soir)")
cadrans = {n_: lire(FIG[n_]) for n_ in FIG if HO.get(n_) and "angles" in HO[n_][0]}
V.ok(all(cadrans[n_] == [(c_["h"] % 12 or 12, c_["m"]) for c_ in HO[n_]] for n_ in cadrans),
     f"les {sum(map(len, cadrans.values()))} cadrans tracés : heure relue sur les aiguilles du dessin = heure voulue")
ecarts = [min((a_ - b_) % 360, (b_ - a_) % 360) for n_ in cadrans if n_.endswith("_enonce") for a_, b_ in aiguilles(FIG[n_])]
V.ok(min(ecarts) >= 30, f"aiguilles des énoncés bien séparées (écart minimal {min(ecarts):.0f}°) : aucune ne cache l'autre")

# ================================================================ quiz 1
V.titre("Quiz 1 : lire les aiguilles")
q = Q["o1"]
(h1, m1), = cadrans["o1_enonce"]
ah1, am1 = aiguilles(FIG["o1_enonce"])[0]
V.cle(q, [heures(c_) == [(h1, m1)] for c_ in q["choix"]])
pieges1 = {(round(am1 / 30) % 12 or 12, round(ah1 / 6)), (h1, round(am1 / 30)), (h1 + 1, m1)}
V.ok({h_ for c_ in q["choix"] for h_ in heures(c_)} - {(h1, m1)} == pieges1,
     f"o1 : {h1} h {m1} ; pièges : aiguilles inversées, nombre lu comme minutes, heure suivante {sorted(pieges1)}")
V.ok(cadrans["o1_corrige"] == [(h1, m1)] and f"{m1 // 5} \\times 5 = {m1}" in " ".join(textes(FIG["o1_corrige"])), "o1 : corrigé relu")

q = Q["o2"]
V.vf(q, heures(q["enonce"]) == cadrans["o2_enonce"])
(h2, m2), = cadrans["o2_enonce"]
V.ok(m2 % 5 != 0 and cadrans["o2_corrige"] == [(h2, m2)], f"o2 : {h2} h {m2} (petites graduations)")

q = Q["o3"]
l3 = [c_["lettre"] for c_ in HO["o3_enonce"]]
app = [[cadrans["o3_enonce"][i_] == heures(d_)[0] for d_ in q["droite"]] for i_ in range(4)]
V.ok([g_[-1] for g_ in q["gauche"]] == l3 == list("KLMN") and all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1,
     f"o3 : horloges {dict(zip(l3, cadrans['o3_enonce']))} ; appariement unique")
aN = aiguilles(FIG["o3_enonce"])[3][0]
V.ok(cadrans["o3_enonce"][2][0] == cadrans["o3_enonce"][3][0] and 150 < aN < 180 and cadrans["o3_corrige"] == cadrans["o3_enonce"],
     f"o3 : M et N ont la même heure ; la petite aiguille de N ({aN:.1f}°) n'a pas atteint le 6 (180°)")

q = Q["o4"]
(h4, m4), = heures(q["enonce"])
gr4, pt4 = nombres(q["enonce"])[2:4]
ah4 = 30 * h4 + m4 / 2
V.vf(q, 5 * gr4 == m4 and abs(ah4 - 30 * pt4) < abs(ah4 - 30 * (pt4 + 1)))
V.ok(cadrans["o4_corrige"] == [(h4, m4)] and abs(HO["o4_corrige"][0]["fausse"] - 30 * pt4) < 5,
     f"o4 : à {h4} h {m4}, petite aiguille à {ah4}° : plus près du {pt4 + 1} ({30 * (pt4 + 1)}°) ; aiguille fausse en orange juste après le {pt4}")

q = Q["o5"]
(h5, m5), = cadrans["o5_enonce"]
ah5, am5 = aiguilles(FIG["o5_enonce"])[0]


def juste_o5(c_):
    n_ = nombres(c_)
    if "graduations après" in c_:
        return abs(am5 - (30 * n_[0] + 6 * 3)) < .1
    if "plus près" in c_:
        return abs(ah5 - 30 * n_[0]) < abs(ah5 - 30 * n_[1])
    return heures(c_) == [(h5, m5)]


V.cle(q, [juste_o5(c_) for c_ in q["choix"]])
V.ok(cadrans["o5_corrige"] == [(h5, m5)] and m5 > 50, f"o5 : {h5} h {m5}, petite aiguille à {ah5:.1f}°, presque sur le {h5 + 1}")

# ================================================================ quiz 2
V.titre("Quiz 2 : dire l'heure, matin et soir")
q = Q["p1"]
V.vf(q, en_mots(q["enonce"]) == heures(q["enonce"])[0])
V.ok(cadrans["p1_corrige"] == heures(q["enonce"]), "p1 : six heures et quart = 6 h 15 ; cadran du corrigé relu")

q = Q["p2"]
V.cle(q, [en_mots(c_) == heures(q["enonce"])[0] for c_ in q["choix"]])
h2_, m2_ = heures(q["enonce"])[0]
V.ok({en_mots(c_) for c_ in q["choix"]} >= {(h2_ - 1, m2_), (h2_, 25)} and cadrans["p2_corrige"] == [(h2_, m2_)],
     f"p2 : pièges partir de {h2_} heures ({h2_ - 1} h {m2_}), retirer {m2_} au lieu de {60 - m2_}")

q = Q["p3"]
t3 = [heures(e_)[0] if heures(e_) else en_mots(e_) for e_ in q["etapes"]]
naif = [heures(e_)[0] if heures(e_) else en_mots(e_.replace(" du soir", "")) for e_ in q["etapes"]]
V.ok(t3 == sorted(t3) and len(set(t3)) == 4 and naif != sorted(naif), f"p3 : {t3} dans l'ordre ; sans « du soir », l'ordre serait faux")
V.ok([heures(l_[2])[0] for l_ in FM.TABLEAUX["p3_corrige"][1:]] == t3, "p3 : tableau du corrigé = heures traduites")

q = Q["p4"]
V.vf(q, en_mots(q["enonce"]) == heures(q["enonce"])[0])
V.ok(heures(q["enonce"])[0][0] == en_mots(q["enonce"])[0] - 2 and HO["p4_corrige"][0]["h"] == en_mots(q["enonce"])[0],
     "p4 : 17 h 10 = 10 ajouté au lieu de 12 ; corrigé : 19 h 10")

q = Q["p5"]
h5_, m5_ = en_mots(q["enonce"])
V.saisies(q, sp.Integer(m5_))
V.ok(nombres(q["enonce"])[0] == h5_ and q["refusees"] == [str(60 - m5_)] and cadrans["p5_corrige"] == [(h5_ - 12, m5_)]
     and f"{h5_}:{m5_}" in " ".join(textes(FIG["p5_corrige"])),
     f"p5 : {h5_} h {m5_} ; refusée : {60 - m5_} (les minutes qui manquent) ; horloge et affichage du corrigé relus")

# ================================================================ données
V.titre("Données")
DON = [r"L'horloge indique $1$ h $33$", r"Pour placer $7$ h $50$", r"Comment dit-on $9$ h $35$", r"Le réveil sonne à $6$ h $50$",
       r"Sept heures dix du soir", r"cinq heures moins vingt-cinq"]
DEJA = ["9 h 25", "10 h 07", "7 × 5 = 35", "35 + 2 = 37", "2 h 40", "7 h 45", "5 h 50", "21 h 05", "13 h 25", "4 h 50"]
controle_donnees(DON, DEJA, "10 heures des sources : 9 h 25, 10 h 07, 2 h 40, 21 h 05, 13 h 25…")
src_h = {(int(a_), int(b_)) for a_, b_ in re.findall(r"(\d+)\s*[h:]\s*(\d+)", tout.replace("$", ""))}
q_h = set(heures(enonces)) | {t_ for n_ in ("o1_enonce", "o2_enonce", "o3_enonce", "o5_enonce") for t_ in cadrans[n_]} \
    | {en_mots(e_) for e_ in Q["p3"]["etapes"] if not heures(e_)} | {en_mots(Q["p5"]["enonce"]), en_mots(Q["p4"]["enonce"])}
V.ok(not (q_h & src_h), f"les {len(q_h)} heures des énoncés (écrites, dites ou montrées) sont absentes des sources")
controle_nombres()
interdits_enonces({"o1_enonce": ["20"], "o2_enonce": ["33"], "o3_enonce": ["47", "58"], "o5_enonce": ["53"], "p5_enonce": ["35"]})

# ================================================================ figures
fin_figures()
V.fin()
