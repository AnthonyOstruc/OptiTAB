# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Multiplier en décomposant » (CE2, notion 342).

chaque produit refait, chaque partie recalculée, encadrements recalculés, coupure testée dans la table ;
pièges recalculés (unités non multipliées, bornes non multipliées, coupure hors de la table, partie oubliée).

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
# ---------------------------------------------------------------- outils propres au quiz 342
scan_relations(40)
TB = FM.TABLEAUX
FO = FM.FORMES


def produit(f_):
    a_, b_ = f_.split(r"\times")
    return entier(a_), entier(b_)


def dans_la_table(p_):
    """Une partie se multiplie avec la table si c'est un chiffre ou un nombre de dizaines entières."""
    return p_ <= 10 or p_ % 10 == 0


def arbre_ok(nom, a_, m_, devant=False):
    d_, u_ = a_ // 10 * 10, a_ % 10
    return FO[nom]["arbre"] == {"nombre": a_, "facteur": m_, "parties": [d_, u_], "produits": [d_ * m_, u_ * m_],
                                "total": a_ * m_, "devant": devant}


arbres = {n_: d_["arbre"] for n_, d_ in FO.items() if "arbre" in d_}
V.ok(len(arbres) == 6 and all(sum(a_["parties"]) == a_["nombre"] and a_["total"] == a_["nombre"] * a_["facteur"]
                              and all(dans_la_table(p_) for p_ in a_["parties"]) for a_ in arbres.values()),
     f"les {len(arbres)} arbres : parties = dizaines + unités, chaque partie multipliée, total = produit")

# ================================================================ quiz 1
V.titre("Quiz 1 : décomposer pour multiplier")
q = Q["s1"]
c1, r1, g1, d1 = nombres(q["enonce"])[:4]
V.cle(q, [val(formules(c_)[0]) == c1 * r1 for c_ in q["choix"]])
V.ok(g1 + d1 == c1 and [val(formules(c_)[0]) for c_ in q["choix"][1:]] == [g1 * r1 + d1, g1 * r1 * d1, g1 + d1 + r1]
     and FO["s1_enonce"] == FO["s1_corrige"] == {"grille": (c1, r1), "coupe": g1},
     f"s1 : {c1} × {r1} = {g1} × {r1} + {d1} × {r1} = {c1 * r1} ; pièges : {d1} non multiplié, tout multiplié, tout additionné")

q = Q["s2"]
f2 = formules(q["enonce"])[0]
a2, m2 = produit(f2.split("=")[0])
V.vf(q, relation(f2))
V.ok(arbre_ok("s2_corrige", a2, m2), f"s2 : {a2} × {m2} = {a2 // 10 * 10 * m2} + {a2 % 10 * m2} = {a2 * m2}")

q = Q["s3"]
P3 = [produit(formules(g_)[0]) for g_ in q["gauche"]]
app = [[a_ * b_ == entier(d_) for d_ in q["droite"]] for a_, b_ in P3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1
     and all(produit(formules(l_[0])[0]) == (a_, b_) and nombres(l_[1]) == [a_ // 10 * 10 * b_, a_ % 10 * b_] and entier(l_[2]) == a_ * b_
             for l_, (a_, b_) in zip(TB["s3_corrige"][1:], P3)),
     f"s3 : produits {[a_ * b_ for a_, b_ in P3]} ; dizaines et unités multipliées puis réunies ; appariement unique")

q = Q["s4"]
f4 = formules(q["enonce"])
a4, m4 = produit(f4[0])
dit4 = entier(f4[2])
V.vf(q, a4 * m4 == dit4)
V.ok(dit4 == val(f4[1]) == a4 // 10 * 10 * m4 + a4 % 10 and arbre_ok("s4_corrige", a4, m4),
     f"s4 : {a4} × {m4} = {a4 * m4} ; Léo n'a pas multiplié les unités : {dit4}")

q = Q["s5"]
m5, a5 = produit(formules(q["enonce"])[0])
c5 = q["choix"]
f53 = formules(c5[3])[0]
V.cle(q, [relation(formules(c5[0])[0]), relation(formules(c5[1])[0]), entier(c5[2]) == m5 * a5, relation(f53),
          "ne peut pas" not in c5[4]])
V.ok(val(f53.split("=")[1]) == m5 * (a5 // 10 * 10) + a5 % 10 and arbre_ok("s5_corrige", a5, m5, devant=True),
     f"s5 : {m5} × {a5} = {a5} × {m5} = {m5 * a5} ; piège : unités non multipliées ({val(f53.split('=')[1])}) ; petit facteur devant, on décompose quand même")

# ================================================================ quiz 2
V.titre("Quiz 2 : choisir, vérifier, résoudre")
q = Q["t1"]
f6 = formules(q["enonce"])
a6, m6 = produit(f6[0])
V.vf(q, relation(f6[1]) and relation(f6[2]) and produit(f6[1].split("=")[0]) == (a6 // 10, m6) and a6 % 10 == 0)
V.ok(FO["t1_corrige"]["barres"] == [a6 // 10] * m6, f"t1 : {a6} × {m6} : {a6 // 10} × {m6} = {a6 // 10 * m6} dizaines, soit {a6 * m6} ; {m6} rangées de {a6 // 10} barres")

q = Q["t2"]
a7, m7 = produit(formules(q["enonce"])[0])
lo7, hi7 = a7 // 10 * 10, a7 // 10 * 10 + 10
B7 = [nombres(c_) for c_ in q["choix"]]
V.cle(q, [b_ == [lo7 * m7, hi7 * m7] for b_ in B7])
V.ok([b_[0] <= a7 * m7 <= b_[1] for b_ in B7] == [b_ == [lo7 * m7, hi7 * m7] for b_ in B7]
     and sorted(map(tuple, B7)) == sorted([(lo7 * m7, hi7 * m7), ((lo7 - 10) * m7, lo7 * m7), (lo7 * m7 * 10, hi7 * m7 * 10), (lo7, hi7)])
     and FO["t2_corrige"] == {"bornes": (lo7 * m7, hi7 * m7), "point": a7 * m7, "droite": (55, 95)} and 55 < lo7 * m7 < hi7 * m7 < 95,
     f"t2 : {lo7} < {a7} < {hi7}, donc {lo7 * m7} < {a7} × {m7} = {a7 * m7} < {hi7 * m7} ; seul ce choix contient le produit ; point placé sur la droite")

q = Q["t3"]
n8, g8 = nombres(q["enonce"])[:2]
E8 = q["etapes"]
fin8 = formules(E8[3])[0]
V.ok(nombres(E8[0]) == [n8, g8] and produit(formules(E8[1])[0]) == (n8, g8) and nombres(E8[2]) == [g8, g8 // 10 * 10, g8 % 10, n8]
     and relation(fin8) and val(fin8.split("=")[1]) == n8 * g8 and nombres(fin8)[:2] == [n8 * 10, n8 * 5]
     and arbre_ok("t3_corrige", g8, n8, devant=True),
     f"t3 : {n8} × {g8} = {n8} × 10 + {n8} × 5 = {n8 * g8} ; étapes repérer, écrire, décomposer, réunir")

q = Q["t4"]
f9 = formules(q["enonce"])
a9, m9 = produit(f9[0])
coupe9 = [entier(x_) for x_ in f9[1].split("=")[1].split("+")]
V.vf(q, all(dans_la_table(p_) for p_ in coupe9))
V.ok(relation(f9[1]) and sum(coupe9) == a9 and not dans_la_table(coupe9[1]) and arbre_ok("t4_corrige", a9, m9),
     f"t4 : {a9} = {coupe9[0]} + {coupe9[1]} est juste mais {coupe9[1]} × {m9} n'est pas dans la table ; {a9 // 10 * 10} + {a9 % 10} : {a9 * m9}")

q = Q["t5"]
c10, b10, s10 = nombres(q["enonce"])[:3]
V.saisies(q, sp.Integer(c10 * b10 + s10))
V.ok([int(r_) for r_ in q["refusees"]] == [c10 * (b10 // 10 * 10) + b10 % 10, c10 * b10]
     and arbre_ok("t5_corrige", b10, c10, devant=True) and FO["t5_enonce"] == {"caisses": [b10] * c10, "seules": s10},
     f"t5 : {c10} × {b10} + {s10} = {c10 * b10 + s10} ; refusées : unités non multipliées, bouteilles seules oubliées")

# ================================================================ données
V.titre("Données")
interdits_enonces({"s1_enonce": ["52", "40", "12"], "t5_enonce": ["237", "234", "186", "180", "54"]})
DON = [r"$13$ colonnes de $4$ jetons", r"$32 \times 3$", r"$33 \times 5$", r"$14 \times 8$", r"$44 \times 2$", r"$31 \times 3$",
       r"$38 \times 2$", r"$5 \times 29$", r"$60 \times 5$", r"$27 \times 3$", r"$6$ cartons de $15$ livres", r"$39 \times 4$",
       r"$9$ caisses de $26$ bouteilles"]
DEJA = ["24 × 6", "23 × 4", "52 × 3", "35 × 4", "5 × 26", "18 × 7", "37 × 4"]
controle_donnees(DON, DEJA, "24 × 6, 23 × 4, 52 × 3, 35 × 4, 5 × 26, 18 × 7, 37 × 4")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
