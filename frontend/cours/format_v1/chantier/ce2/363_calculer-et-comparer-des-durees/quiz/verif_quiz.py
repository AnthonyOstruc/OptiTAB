# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Calculer et comparer des durées » (CE2, notion 363).

Chaque frise relue (instants écrits = instants calculés, bond = écart entre ses instants) ; durées converties en minutes ; pièges recalculés ; heures et durées absentes des sources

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
# ---------------------------------------------------------------- outils propres au quiz 363
scan_relations(20)
FR = FM.FRISES


def instants(t_, seul=False):
    r"""Instants écrits : « $7$ h $36$ » -> 456 ; « jusqu'à $21$ h. » -> 1260 ; jamais une durée (suivie de « min »)."""
    t_ = t_.replace(".$", "$")
    out = []
    for m_ in re.finditer(r"\$(\d+)\$ h(?: \$(\d+)\$)?( min)?", t_):
        if m_.group(3):
            continue
        if m_.group(2) is None and not seul and re.match(r"\s*:", t_[m_.end():]) is None and not re.search(r"(à|jusqu'à|de)\s*$", t_[:m_.start()]):
            continue
        out.append(60 * int(m_.group(1)) + int(m_.group(2) or 0))
    return out


def durees(t_):
    r"""Durées écrites, en minutes : « $1$ h $50$ min » -> 110 ; « $35$ min » -> 35 ; « $2$ h » seul (durée) -> 120."""
    t_ = t_.replace(".$", "$")
    out = []
    for m_ in re.finditer(r"\$(\d+)\$ h \$(\d+)\$ min|\$(\d+)\$ min|\$(\d+)\$ h(?! \$)", t_):
        if m_.group(1):
            out.append(60 * int(m_.group(1)) + int(m_.group(2)))
        elif m_.group(3):
            out.append(int(m_.group(3)))
        elif not re.search(r"(à|jusqu'à|de)\s*$", t_[:m_.start()]):
            out.append(60 * int(m_.group(4)))
    return out


V.ok(instants(r"part à $7$ h $36$ et dure $1$ h $50$ min, jusqu'à $21$ h.") == [456, 1260]
     and durees(r"part à $7$ h $36$ et dure $1$ h $50$ min, puis $2$ h, puis $35$ min jusqu'à $21$ h.") == [110, 120, 35],
     "lecteurs d'instants et de durées (h et min, heure entière, durée en heures)")
ok_fr = []
for n_, f_ in FR.items():
    lus = [instants(tx, True) for t_, tx in f_["instants"] if re.search(r"\d", tx)]
    attendus = [[t_] for t_, tx in f_["instants"] if re.search(r"\d", tx)]
    bonds = [durees(tx) == [abs(b_ - a_)] for a_, b_, tx in f_["bonds"] if re.search(r"\d", tx)]
    tot = f_["total"]
    ok_fr.append(lus == attendus and all(bonds) and (tot is None or not re.search(r"\d", tot[2]) or durees(tot[2]) == [abs(tot[1] - tot[0])]))
V.ok(all(ok_fr) and len(FR) == 8, f"les {len(FR)} frises : instants écrits = instants calculés, chaque bond = écart entre ses deux instants")
V.ok(all(all(a_ < b_ for (a_, x_), (b_, y_) in zip(f_["instants"], f_["instants"][1:])) for f_ in FR.values()),
     "sur chaque frise, le temps avance dans le sens de la flèche")


# ================================================================ quiz 1
V.titre("Quiz 1 : heures, minutes et durées")
q = Q["q1"]
V.cle(q, [bool(durees(c_)) and not instants(c_) for c_ in q["choix"]])
T1 = FM.TABLEAUX["q1_corrige"][1:]
V.ok([l_[1] for l_ in T1] == ["un instant"] * 3 + ["une durée"] and all(bool(instants(l_[0])) == (l_[1] == "un instant") for l_ in T1),
     "q1 : tableau du corrigé : trois instants, une durée")

q = Q["q2"]
d2 = durees(q["enonce"])
V.vf(q, d2[0] == d2[1])
h2, m2 = nombres(q["enonce"])[:2]
V.ok(FM.BARRES["q2_corrige"] == [60] * h2 + [m2] and sum(FM.BARRES["q2_corrige"]) == d2[0] and 230 == 100 * h2 + m2,
     f"q2 : {h2} × 60 + {m2} = {60 * h2 + m2} ; piège 230 (cent minutes par heure)")

q = Q["q3"]
g3 = [instants(g_) for g_ in q["gauche"]]
d3 = [durees(d_)[0] for d_ in q["droite"]]
app = [[b_ - a_ == d_ for d_ in d3] for a_, b_ in g3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and all(a_ // 60 != b_ // 60 for a_, b_ in g3),
     f"q3 : durées {[b_ - a_ for a_, b_ in g3]} min ; appariement unique ; chaque intervalle passe par une heure entière")
T3 = FM.TABLEAUX["q3_corrige"][1:]
V.ok([sum(nombres(l_[1])) for l_ in T3] == d3 and [durees(l_[2])[0] for l_ in T3] == d3
     and [nombres(l_[1])[0] for l_ in T3] == [60 - a_ % 60 for a_, b_ in g3], "q3 : tableau des bonds relu (premier bond : jusqu'à l'heure entière)")

q = Q["q4"]
a4, b4 = instants(q["enonce"])
V.vf(q, b4 - a4 == 60)
V.ok(b4 // 60 == a4 // 60 + 1 and [durees(tx)[0] for a_, b_, tx in FR["q4_corrige"]["bonds"]] == [60 - a4 % 60, b4 % 60],
     f"q4 : l'heure change mais il ne passe que {b4 - a4} min")

q = Q["q5"]
a5, b5 = instants(q["enonce"])
d5 = b5 - a5


def juste_q5(c_):
    if "car on passe" in c_:
        return durees(c_)[0] == d5
    if "plus longtemps que" in c_:
        return d5 > durees(c_)[0]
    if "moins d'une heure et demie" in c_:
        return d5 < 90
    return durees(c_) == [d5]


V.cle(q, [juste_q5(c_) for c_ in q["choix"]])
V.ok(durees(q["choix"][3])[0] == 60 * (b5 // 60 - a5 // 60) != d5 and [x_[0] for x_ in FR["q5_corrige"]["instants"]] == [a5, (a5 // 60 + 1) * 60, b5 // 60 * 60, b5],
     f"q5 : {d5} min ; piège : {b5 // 60 - a5 // 60} h comptées sur les seuls nombres d'heures ; frise par les heures entières")

# ================================================================ quiz 2
V.titre("Quiz 2 : arrivée et départ")
q = Q["r1"]
f1, dit1 = instants(q["enonce"])
d1, = durees(q["enonce"])
V.vf(q, f1 - d1 == dit1)
V.ok(f1 % 60 < d1 and [x_[0] for x_ in FR["r1_corrige"]["instants"]] == [f1 - d1, f1 // 60 * 60, f1],
     "r1 : on ne peut pas retirer les minutes directement : on recule jusqu'à l'heure entière")

q = Q["r2"]
a2, = instants(q["enonce"])
d2_, = durees(q["enonce"])
V.cle(q, [instants(c_, True) == [a2 + d2_] for c_ in q["choix"]])
h2s = (a2 // 60 + 1) * 60
pieges2 = {h2s + d2_, a2 + d2_ - 60, a2 + d2_ + 60}
V.ok({instants(c_, True)[0] for c_ in q["choix"]} - {a2 + d2_} == pieges2 and [x_[0] for x_ in FR["r2_corrige"]["instants"]] == [a2, h2s, a2 + d2_],
     f"r2 : fin {a2 + d2_} min ; pièges : bond compté deux fois, heure non changée, heure de trop")

q = Q["r3"]
a3, = instants(q["enonce"])
d3_, = durees(q["enonce"])
e3 = q["etapes"]
i2, = instants(e3[1])
n3 = nombres(e3[2])
n4 = nombres(e3[3])
V.ok("arrivée" in e3[0] and "avance" in e3[0] and i2 == a3 + d3_ // 60 * 60 and n3 == [60 - i2 % 60, i2 // 60 + 1]
     and n4[0] == d3_ % 60 - n3[0] and instants(e3[3]) == [a3 + d3_] and [x_[0] for x_ in FR["r3_corrige"]["instants"]] == [a3, i2, n3[1] * 60, a3 + d3_],
     f"r3 : {a3} + {d3_} = {a3 + d3_} min ; étapes : avancer, heures entières, heure suivante, reste")

q = Q["r4"]
f4, dit4 = instants(q["enonce"])
d4, = durees(q["enonce"])
V.vf(q, f4 - d4 == dit4)
V.ok(dit4 == f4 - d4 % 60 and d4 >= 60 and [x_[0] for x_ in FR["r4_corrige"]["instants"]] == [f4 - d4, f4 - d4 % 60, f4 // 60 * 60, f4],
     f"r4 : départ {f4 - d4} min ; l'énoncé recule seulement des {d4 % 60} min ({dit4})")

q = Q["r5"]
p5, m5 = instants(q["enonce"])
v5, = durees(q["enonce"])
V.saisies(q, sp.Integer(m5 - p5 + v5))
naif5 = int(f"{m5 // 60}{m5 % 60:02d}") - int(f"{p5 // 60}{p5 % 60:02d}")
V.ok(q["refusees"] == [str(naif5 + v5), str(m5 - p5 + v5 // 60 * 100)] and FR["r5_corrige"]["total"][2] == r"$%d$ min" % (m5 - p5 + v5),
     f"r5 : {m5 - p5} + {v5} = {m5 - p5 + v5} min ; refusées : soustraction des écritures ({naif5 + v5}), cent minutes par heure ({m5 - p5 + v5 // 60 * 100})")
V.ok([x_[0] for x_ in FR["r5_enonce"]["instants"][:2]] == [p5, m5] and "?" in FR["r5_enonce"]["instants"][2][1],
     "r5 : la frise de l'énoncé porte le départ et l'arrivée de l'énoncé, la fin reste à trouver")

# ================================================================ données
V.titre("Données")
DON = [r"La partie de cartes dure $35$ min", r"Un atelier commence à $17$ h $50$", r"séance de piscine finit à $15$ h $15$",
       r"Un car part à $18$ h $40$", r"Le car de la classe part à $8$ h $35$", r"Un trajet en train va de $5$ h $45$"]
DEJA = ["14 h 35", "1 h 40 min", "2 h 15 min", "95 min", "8 h 50 à 9 h 10", "1 h 25 min", "11 h 10", "13 h 48", "9 h 20", "10 h 05"]
controle_donnees(DON, DEJA, "10 données des sources : 14 h 35, 1 h 40 min, 2 h 15 min, 95 min, 8 h 50 à 9 h 10…")
src_h = {(int(a_), int(b_)) for a_, b_ in re.findall(r"(\d+)\s*h\s*(\d+)", tout.replace("$", ""))}
q_h = {(int(a_), int(b_)) for a_, b_ in re.findall(r"\$(\d+)\$ h \$(\d+)", enonces)}
V.ok(not (q_h & src_h), f"les {len(q_h)} heures et durées « h min » des énoncés sont absentes des sources {sorted(q_h & src_h)}")
controle_nombres()
interdits_enonces({"r5_enonce": ["50", "120", "170", "11"]})

# ================================================================ figures
fin_figures()
V.fin()
