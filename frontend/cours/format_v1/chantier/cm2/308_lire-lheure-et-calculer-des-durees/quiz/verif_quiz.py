# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Lire l’heure et calculer des durées » (CM2, notion 308).

Angles des aiguilles recalculés ; heures et durées recalculées en secondes ; sauts des frises ; conversions et
comparaisons ; regroupement des secondes ; ordre des étapes ; données absentes des sources.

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

# ---------------------------------------------------------------- heures et durées recalculées en secondes
UNITE = {"h": 3600, "min": 60, "s": 1}


def duree(t_):
    r"""« $1$ h $45$ min », « $4,500$ s », « Une heure et demie » -> secondes."""
    if "heure et demie" in t_:
        return 5400
    t2 = colle(t_.replace("$", "").replace(BS + ",", ""))
    return sum(int(n_) * UNITE[u_] for n_, u_ in re.findall(r"(\d+)\s*(h|min|s)(?![a-zé])", t2))


def instant(t_):
    """« $14$ h $25$ » ou « $15$ h » -> secondes depuis minuit."""
    n_ = nombres(t_)
    return n_[0] * 3600 + (n_[1] * 60 if len(n_) > 1 else 0)


def controle_frise(nom_, debut, fin):
    """Instants de la frise (minuit franchi : on ajoute un jour), sauts égaux aux écarts, bornes = début et fin."""
    F_ = FO[nom_]
    t_ = []
    for i_ in F_["instants"]:
        x_ = instant(i_)
        while t_ and x_ < t_[-1]:
            x_ += 86400
        t_.append(x_)
    sauts = [duree(s_) for s_ in F_["sauts"]]
    return all(t_[i_ + 1] - t_[i_] == sauts[i_] for i_ in range(len(sauts))) and (t_[0], t_[-1]) == (debut, fin)


FO = FM.FORMES
TB = FM.TABLEAUX
scan_relations(15)

# ================================================================ quiz 1
V.titre("Quiz 1 : lire l'heure, convertir, comparer")
q = Q["o1"]
H1 = FO["o1_enonce"]
A = H1["angles"]
lu = [int(A["h"] // 30), int(A["m"] // 6), round(A["s"] / 6)]
V.cle(q, [nombres(c_) == lu for c_ in q["choix"]])
h_, m_, s_ = H1["heure"]
V.ok(abs(A["h"] - (30 * h_ + m_ / 2 + s_ / 120)) < 1e-9 and abs(A["m"] - (6 * m_ + s_ / 10)) < 1e-9 and A["s"] == 6 * s_
     and FO["o1_corrige"]["angles"] == A, f"o1 : angles des aiguilles recalculés pour {h_} h {m_} min {s_} s ; heure relue {lu}")
L1 = H1["longueurs"]
V.ok(L1["h"] < L1["m"] and max(L1.values()) < H1["r_nombres"] - .12 and 120 < A["h"] < 150 and abs(A["m"] - 210) < 2,
     "o1 : petite aiguille la plus courte, entre le 4 et le 5 ; grande aiguille sur le 7 ; aucune aiguille ne touche un nombre")
V.ok([nombres(c_) for c_ in q["choix"][1:]] == [[5, 35, 15], [7, 20, 15], [4, 7, 3]],
     "o1 : pièges = heure arrondie au 5, aiguilles échangées, nombres lus sans compter de 5 en 5")

q = Q["o2"]
h12, m12, h24, m24 = nombres(q["enonce"])
V.vf(q, h12 + 12 == h24 and m12 == m24)
V.ok(FO["o2_corrige"]["marque"] == h24 + m24 / 60, "o2 : la marque verte de la frise est à 21 h 15")

q = Q["o3"]
G3 = [duree(g_) // 60 for g_ in q["gauche"]]
D3 = [nombres(d_)[0] for d_ in q["droite"]]
app = [[g_ == d_ for d_ in D3] for g_ in G3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, f"o3 : conversions recalculées {G3}, appariement unique")
V.ok(all(valeur(l_[1]) == int(l_[2].strip("$")) == duree(l_[0]) // 60 for l_ in TB["o3_corrige"][1:]), "o3 : chaque calcul du tableau est juste")
V.ok(98 in G3 and 138 not in D3, "o3 : 1 h 38 min = 98 min (le piège 138 n'est pas proposé)")

q = Q["o4"]
n4 = nombres(q["enonce"])[0]
V.vf(q, n4 == duree(q["enonce"].split("c'est")[1]))
P4 = FO["o4_corrige"]["parts"]
V.ok(sum(P4) == n4 and P4[:2] == [60, 60] and P4[2] < 60 and duree(r"$1$ min $40$ s") == 100, "o4 : 140 = 60 + 60 + 20 ; 1 min 40 s = 100 s")

q = Q["o5"]
ref = duree(q["enonce"])
V.cle(q, [duree(c_) > ref for c_ in q["choix"]])
V.ok(ref == 4800 and all(duree(c_) % 60 == 0 for c_ in q["choix"]) and len({duree(c_) for c_ in q["choix"]}) == 5,
     f"o5 : en minutes {[duree(c_) // 60 for c_ in q['choix']]} comparés à 80")
V.ok([duree(l_[0]) // 60 for l_ in TB["o5_corrige"][1:]] == [duree(c_) // 60 for c_ in q["choix"]], "o5 : le tableau convertit chaque choix, dans l'ordre")

# ================================================================ quiz 2
V.titre("Quiz 2 : durées, fins, débuts, minuit")
q = Q["p1"]
f_ = formules(q["enonce"])
deb, fin = instant(" ".join(f_[0:2])), instant(" ".join(f_[2:4]))
V.cle(q, [duree(c_) == fin - deb for c_ in q["choix"]])
V.ok(controle_frise("p1_corrige", deb, fin) and fin - deb == 6300, "p1 : frise : 35 min + 1 h + 10 min = 1 h 45 min, sauts recalculés")
V.ok(duree(q["choix"][1]) == (16 - 14) * 3600 + (25 - 10) * 60, "p1 : piège = soustraire séparément heures et minutes (2 h 15 min)")

q = Q["p2"]
f_ = formules(q["enonce"])
deb, d2, fin = instant(" ".join(f_[0:2])), duree(f_[2] + " min"), instant(" ".join(f_[3:5]))
V.vf(q, deb + d2 == fin)
V.ok(controle_frise("p2_corrige", deb, fin), "p2 : frise : 11 h 42 + 18 min = 12 h, puis 17 min")

q = Q["p3"]
f_ = formules(q["enonce"])
fin3, d3 = instant(" ".join(f_[0:2])), duree(f_[2] + " h " + f_[3] + " min")
deb3 = fin3 - d3
e_ = q["etapes"]
chaine = [instant(" ".join(formules(e_[1])[-2:])), instant(formules(e_[2])[-1]), instant(" ".join(formules(e_[3])[-2:]))]
V.ok(chaine == [fin3 - 3600, fin3 - 3600 - 300, deb3] and duree(e_[0].split(",", 1)[1]) == d3 and deb3 == 13 * 3600 + 25 * 60,
     "p3 : chaque étape recule depuis l'instant précédent : 14 h 05, 14 h, 13 h 25 ; découpage 1 h + 5 min + 35 min = 1 h 40 min")
V.ok(controle_frise("p3_corrige", deb3, fin3) and FO["p3_corrige"]["recule"], "p3 : frise vers l'arrière, sauts recalculés")
V.ok([x_.split()[0] for x_ in e_] == ["Découper", "Reculer", "Reculer", "Reculer", "Contrôler"] and "heure ronde" in e_[2],
     "p3 : découper, reculer trois fois en partant de l'instant atteint, contrôler : un seul ordre")

q = Q["p4"]
f_ = formules(q["enonce"])
dep, d4 = instant(" ".join(f_[0:2])), duree(f_[2] + " h " + f_[3] + " min")
arr = dep + d4
jour = "samedi" if arr < 86400 else "dimanche"
annonce = q["enonce"].split("arrive le ")[1].split()[0]
V.vf(q, jour == annonce and arr % 86400 == instant(" ".join(f_[4:6])))
V.ok(arr % 86400 == 15 * 60 and jour == "dimanche" and controle_frise("p4_corrige", dep, arr) and FO["p4_corrige"]["instants"][2] == "$0$ h",
     "p4 : 21 h 40 + 2 h 35 min = 0 h 15 le dimanche (minuit franchi) ; frise recalculée")

q = Q["p5"]
D5 = [duree(x_) for x_ in re.findall(r"\$\d+\$ min \$\d+\$ s", q["enonce"])]
tot = sum(D5)
V.saisies(q, sp.Integer(tot % 60))
V.ok(len(D5) == 3 and tot // 60 == nombres(q["enonce"].split("totale")[1])[0] and [int(r_) for r_ in q["refusees"]] == [sum(d_ % 60 for d_ in D5)],
     f"p5 : total {tot} s = {tot // 60} min {tot % 60} s ; refusée = secondes non regroupées (124)")
T5 = TB["p5_corrige"]
V.ok([int(l_[2].strip("$")) for l_ in T5[1:4]] == [d_ % 60 for d_ in D5] and int(T5[4][2].strip("$")) == 124
     and [int(T5[5][1].strip("$")), int(T5[5][2].strip("$"))] == [tot // 60, tot % 60], "p5 : tableau d'addition et de regroupement recalculé")

interdits_enonces({"o1_enonce": ["35", "15"]})

# ================================================================ données
V.titre("Données")
DON = [r"$4$ h $35$ min $15$ s", r"$9$ h $15$", r"$2$ h $25$ min", r"$5\,040$ s", r"$14$ h $25$", r"$11$ h $42$", r"$15$ h $05$",
       r"$21$ h $40$", r"$3$ min $42$ s"]
DEJA = [r"07:05:09", r"$23$ h $40$", r"$9$ h $50$", r"$14$ h $10$", r"13 h 15 min 30 s", r"1 h 50 min"]
controle_donnees(DON, DEJA, "07:05:09, 23 h 40, 9 h 50, 14 h 10, 13 h 15 min 30 s, 1 h 50 min")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
