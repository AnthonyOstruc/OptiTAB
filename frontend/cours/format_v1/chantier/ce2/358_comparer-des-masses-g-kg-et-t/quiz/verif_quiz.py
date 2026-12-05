# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Comparer des masses : g, kg et t » (CE2, notion 358).

chaque balance relue (côté le plus bas = plus lourd, équilibre = même masse) ; chaque échange et chaque calcul refaits en grammes ; 
 pièges recalculés : kilogrammes non échangés, zéros mal placés, taille prise pour la masse, kilogramme oublié dans un retrait.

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
# ---------------------------------------------------------------- outils propres au quiz 358
scan_relations(20)
BA = FM.BALANCES
FACT = {"g": 1, "kg": 1000, "t": 1000000}


def grammes(t_):
    r"""Masses d'un texte, en grammes : « $4$ kg et $60$ g » -> [4060] ; « $2\,900$ g » -> [2900] ; « $2$ t » -> [2000000]."""
    t_ = re.sub(r"(\d)\\,(\d)", r"\1\2", t_)
    t_ = re.sub(r"\$(\d+)\$ (kg|g|t)\b", r"\1 \2", t_)
    out, suite = [], False
    for m_ in re.finditer(r"(\d+) (kg|g|t)\b( et (?=\d))?", t_):
        v_ = int(m_.group(1)) * FACT[m_.group(2)]
        if suite:
            out[-1] += v_
        else:
            out.append(v_)
        suite = bool(m_.group(3))
    return out


def masse_cote(c_):
    return sum(c_[1]) if c_[0] == "masses" else c_[2]


V.ok(grammes(r"$4$ kg et $60$ g, puis $2\,900$ g, puis $2$ t") == [4060, 2900, 2000000], "lecteur de masses : « 4 kg et 60 g » = 4 060 g")
V.ok(all(b_["sens"] == (masse_cote(b_["g"]) > masse_cote(b_["d"])) - (masse_cote(b_["g"]) < masse_cote(b_["d"])) for b_ in BA.values()),
     f"les {len(BA)} balances penchent du côté le plus lourd, et sont à niveau quand les masses sont égales")

# ================================================================ quiz 1
V.titre("Quiz 1 : la balance et les unités")
q = Q["g1"]
B1 = BA["g1_enonce"]
lourd = (B1["g"] if B1["sens"] > 0 else B1["d"])[1]
V.cle(q, [c_.endswith(lourd) for c_ in q["choix"]])
V.ok(B1["sens"] != 0 and BA["g1_corrige"] == B1 and "brique de lait" in " ".join(q["choix"]) and B1["d"][1] == "lait",
     f"g1 : le plateau le plus bas porte « {lourd} » ; choix « même masse » et « on ne peut pas » faux car la balance penche")

q = Q["g2"]
B2 = BA["g2_enonce"]
V.vf(q, B2["sens"] == 0 and grammes(q["enonce"])[0] == sum(B2["d"][1]))
V.ok(B2["d"][1] == [500, 200, 100, 20] and BA["g2_corrige"] == B2, f"g2 : équilibre ; {' + '.join(map(str, B2['d'][1]))} = {sum(B2['d'][1])} g")

q = Q["g3"]
app = [[grammes(g_) == grammes(d_) for d_ in q["droite"]] for g_ in q["gauche"]]
UNITES = ["g", "kg", "t"]


def unite(t_):
    return re.findall(r"\$ (kg|g|t)\b", t_)[0]


V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1
     and all(UNITES.index(unite(d_)) == UNITES.index(unite(g_)) - 1 for g_, d_ in zip(q["gauche"], q["droite"])),
     f"g3 : {[grammes(g_)[0] for g_ in q['gauche']]} g ; chaque écriture est dans l'unité juste plus petite ; appariement unique")
T3 = FM.TABLEAUX["g3_corrige"][1:]
V.ok([l_[0] for l_ in T3] == q["gauche"] and all(grammes(l_[1])[0] == grammes(d_)[0] for l_, d_ in zip(T3, q["droite"])),
     "g3 : le tableau du corrigé refait chaque échange")

q = Q["g4"]
phrase = re.search(r"« (.*?) »", q["enonce"]).group(1)
vrai4, dit4 = re.split(r" font ", phrase)
V.vf(q, grammes(vrai4) == grammes(dit4))
T4 = FM.TABLEAUX["g4_corrige"]
V.ok(T4[1][1:] == list(str(grammes(vrai4)[0])) and T4[2][1:] == list(str(grammes(dit4)[0])) and grammes(dit4)[0] == 2700
     and grammes(vrai4)[0] == 2007,
     f"g4 : {grammes(vrai4)[0]} g, pas {grammes(dit4)[0]} g ; tableau m c d u relu chiffre par chiffre")

q = Q["g5"]
B5 = BA["g5_enonce"]
tot5 = sum(B5["d"][1])


def juste5(c_):
    v_ = grammes(c_)[0]
    if "moins de" in c_:
        return tot5 < v_
    if "plus de" in c_:
        return tot5 > v_
    return v_ == tot5


V.cle(q, [juste5(c_) for c_ in q["choix"]])
brut5 = sum(m_ // 1000 if m_ >= 1000 else m_ for m_ in B5["d"][1])
V.ok(B5["sens"] == 0 and B5["g"][2] == tot5 and brut5 in [grammes(c_)[0] for c_ in q["choix"]] and BA["g5_corrige"] == B5,
     f"g5 : {tot5} g = 2 kg et 320 g < 3 kg ; piège : kilogrammes non échangés ({brut5})")

# ================================================================ quiz 2
V.titre("Quiz 2 : comparer et estimer")
q = Q["h1"]
a1, b1 = grammes(q["enonce"])
V.vf(q, a1 > b1)
V.ok(BA["h1_corrige"]["sens"] == 1 and masse_cote(BA["h1_corrige"]["g"]) == a1 and masse_cote(BA["h1_corrige"]["d"]) == b1,
     f"h1 : {a1} g > {b1} g ; la balance du corrigé penche du côté des 3 kg")

q = Q["h2"]
V.cle(q, [40 <= grammes(c_)[0] <= 80 for c_ in q["choix"]])
V.ok(sum("60" in c_ for c_ in q["choix"]) == 3, "h2 : un œuf pèse environ 60 g ; pièges : même nombre, mauvaise unité (60 kg, 60 t), et 6 kg")

q = Q["h3"]
v3 = [grammes(e_)[0] for e_ in q["etapes"]]
T3b = FM.TABLEAUX["h3_corrige"][1:]
V.ok(v3 == sorted(v3) and len(set(v3)) == 4 and [grammes(l_[2])[0] for l_ in T3b] == v3 and [grammes(l_[1])[0] for l_ in T3b] == v3
     and 1090 in v3 and 1900 in v3,
     f"h3 : {v3} g, rangées du plus léger au plus lourd ; piège : 1 kg et 90 g n'est pas 1 900 g")

q = Q["h4"]
a4, b4 = grammes(q["enonce"])
V.vf(q, a4 > b4)
B4 = BA["h4_corrige"]
V.ok(B4["sens"] == -1 and B4["g"][2] == a4 and B4["d"][2] == b4 and B4["g"][3] > 1.8 * B4["d"][3],
     f"h4 : {b4} g > {a4} g ; l'oreiller est dessiné bien plus gros que le pot, la balance penche vers le pot")

q = Q["h5"]
tot, ret = grammes(q["enonce"])
V.saisies(q, sp.Integer(tot - ret))
V.ok([int(r_) for r_ in q["refusees"]] == [tot - ret % 1000, tot + ret] and FM.BARRES["h5_enonce"] == [ret, tot - ret] == FM.BARRES["h5_corrige"],
     f"h5 : {tot} - {ret} = {tot - ret} g ; refusées : kilogramme oublié ({tot - ret % 1000}), addition ({tot + ret})")

# ================================================================ couverture et vrai-faux
V.titre("Couverture")
VF = [q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf"]
V.ok(VF.count(True) >= 2 and VF.count(False) >= 2, f"vrai-faux : {VF.count(True)} vrais et {VF.count(False)} faux")

# ================================================================ données
V.titre("Données")
DON = [r"Rayan dit : « $2$ kg et $7$ g font $2\,700$ g", r"L'ananas pèse $820$ g", r"$4$ kg et $60$ g",
       r"$3$ kg, c'est plus lourd que $2\,900$ g", r"un œuf de poule", r"Une boule de pâte de $1\,009$ g", r"Un chou de $1\,900$ g",
       r"Un grand oreiller pèse $800$ g et un petit pot de miel pèse $1$ kg et $100$ g",
       r"Un cageot contient $3$ kg de pommes de terre. On en retire $1$ kg et $400$ g"]
DEJA = ["500 + 100 + 50 = 650", "200 + 100 + 50 = 350", "3 420 g", "1 kg et 5 g", "2 kg et 350 g", "1 000 − 400 = 600",
        "6 450 g", "2 kg et 75 g", "1 250 g", "1 kg et 8 g", "750 g"]
controle_donnees(DON, DEJA, "11 masses des sources : 500 + 100 + 50, 3 420 g, 1 kg et 5 g, 2 kg et 350 g…")
controle_nombres()
interdits_enonces({"g1_enonce": ["1500", "1000", "g"], "g2_enonce": ["820"], "g5_enonce": ["2320", "320", "322"], "h5_enonce": ["1600", "1 600"]})

# ================================================================ figures
fin_figures()
V.fin()
