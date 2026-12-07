# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Euros, centimes et prix à virgule » (CE1, notion 392).

pièces relues et ajoutées, prix écrits avec deux chiffres de centimes, conversions en centimes, comparaisons, totaux et monnaie recalculés, pièges retrouvés (pièces comptées au lieu de leur valeur, zéro des centimes oublié, euros oubliés, dépense prise pour le reste)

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
PP = V.QUIZ["parties"]
V.ok(all(f"## {k_}. {p_}\n" in cours + "\n" for k_, p_ in enumerate(PP, start=1)) and f"## {len(PP) + 1}." not in cours,
     f"parties = titres du cours du CE1 (1 à {len(PP)})")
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
# ---------------------------------------------------------------- outils propres au quiz 392
scan_relations(0)
FO, PI, SA = FM.FORMES, FM.PIECES, FM.SAUTS


def prix(t_):
    r"""Tous les prix « $a{,}bc$ € » ou « $a$ € » d'un texte, en centimes."""
    return [100 * int(a_) + int(b_ or 0) for a_, b_ in re.findall(r"\$(\d+)(?:\{,\}(\d\d))?\$ €", t_)]


def somme_txt(t_):
    """« $4$ € et $7$ centimes » → (4, 7)."""
    m_ = re.fullmatch(r"\$(\d+)\$ € et \$(\d+)\$ centimes", t_)
    return int(m_[1]), int(m_[2])


# ================================================================ quiz 1
V.titre("Quiz 1 : pièces, billets et prix à virgule")
q = Q["e1"]
t1 = sum(PI["e1_enonce"])
c1 = [(nombres(c_)[0], c_.endswith("€")) for c_ in q["choix"]]
V.cle(q, [n_ == t1 and not eu_ for n_, eu_ in c1])
V.ok(PI["e1_enonce"] == PI["e1_corrige"] == FM.E1 and [n_ for n_, _e in c1[1:]] == [len(FM.E1), t1 - min(FM.E1), t1] and c1[3][1],
     f"e1 : pièces {FM.E1} : {t1} centimes ; pièges : nombre de pièces, 2 c oubliés, euros au lieu de centimes")

q = Q["e2"]
v2, e2 = nombres(q["enonce"])
k2 = {"Deux": 2, "Trois": 3}[q["enonce"].split()[0]]
V.vf(q, k2 * v2 == 100 * e2)
V.ok(PI["e2_enonce"] == PI["e2_corrige"] == [v2] * k2 + [100 * e2], f"e2 : {k2} × {v2} c = {k2 * v2} c ; {e2} € = {100 * e2} c")

q = Q["e3"]
g3 = [somme_txt(g_) for g_ in q["gauche"]]
d3 = prix(" ".join(q["droite"]))
app = [[100 * e_ + c_ == d_ for d_ in d3] for e_, c_ in g3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and g3 == FM.E3
     and all(re.fullmatch(r"\$\d\{,\}\d\d\$ €", d_) for d_ in q["droite"]) and FO["e3_corrige"] == [(e_, "%02d" % c_) for e_, c_ in g3]
     and FO["e3_enonce"] == [],
     f"e3 : {d3} centimes ; deux chiffres de centimes partout ; appariement unique ; cases du corrigé conformes")

q = Q["e4"]
e4, c4 = nombres(q["enonce"])[:2]
ecrit4 = re.search(r"\$(\d+)\{,\}(\d+)\$ €", q["enonce"])
V.vf(q, int(ecrit4[1]) == e4 and len(ecrit4[2]) == 2 and int(ecrit4[2]) == c4)
V.ok(sum(PI["e4_enonce"]) == 100 * e4 + c4 and PI["e4_corrige"] == PI["e4_enonce"] and FO["e4_corrige"] == [(e4, "%02d" % c4)]
     and int(ecrit4[2]) * 10 != c4,
     f"e4 : pièces {PI['e4_enonce']} = {e4} € et {c4} c, écrit {e4},{c4:02d} € ; « {ecrit4[1]},{ecrit4[2]} € » vaudrait {e4} € et {int(ecrit4[2]) * 10} c")

q = Q["e5"]
p5 = prix(q["enonce"])[0]


def phrase_e5(t_):
    n_ = nombres(t_)
    if "centimes en plus" in t_:
        return n_[0] == p5 % 100
    if t_.startswith("Il y a") and t_.endswith("euros."):
        return n_[0] == p5 // 100
    if t_.startswith("C'est") and "€ et" in t_:
        return 100 * n_[0] + n_[1] == p5
    if "vaut" in t_:
        return n_[0] == p5
    if "moins de" in t_:
        return p5 < 100 * n_[0]
    raise ValueError(t_)


V.cle(q, [phrase_e5(c_) for c_ in q["choix"]])
V.ok(FO["e5_enonce"] == FO["e5_corrige"] == [(p5 // 100, "%02d" % (p5 % 100))], f"e5 : {p5} centimes ; phrases recalculées {[phrase_e5(c_) for c_ in q['choix']]}")

# ================================================================ quiz 2
V.titre("Quiz 2 : en centimes, comparer et calculer")
q = Q["f1"]
p6 = prix(q["enonce"])[0]
n6 = nombres(q["enonce"].split("c'est")[1])[0]
V.vf(q, p6 == n6)
V.ok(FO["f1_enonce"] == FO["f1_corrige"] == [(p6 // 100, "%02d" % (p6 % 100))], f"f1 : {p6 // 100} € et {p6 % 100} c = {p6} centimes")

q = Q["f2"]
c7 = [prix(c_)[0] for c_ in q["choix"]]
V.cle(q, [c_ == min(c7) for c_ in c7])
V.ok(sorted(c7) == sorted(FO["f2_enonce"]["prix"]) and FO["f2_enonce"] == FO["f2_corrige"] and len(set(c7)) == 4 and min(c7) < 100,
     f"f2 : en centimes {c7} ; le plus petit {min(c7)}")

q = Q["f3"]
pr8, bi8 = prix(q["enonce"])
e8 = [nombres(e_) for e_ in q["etapes"]]
r8 = bi8 - pr8
cent8 = -(-pr8 // 100) * 100
V.ok(e8[0] == [pr8, bi8] and e8[1] == [pr8, cent8, cent8 - pr8] and e8[2] == [cent8, bi8, bi8 - cent8]
     and e8[3][:3] == [cent8 - pr8, bi8 - cent8, r8] and prix(q["etapes"][3]) == [r8] and SA["f3_corrige"] == [pr8, cent8, bi8]
     and PI["f3_enonce"] == [bi8],
     f"f3 : de {pr8} à {cent8} puis à {bi8} : {cent8 - pr8} + {bi8 - cent8} = {r8} centimes rendus ; étapes enchaînées")

q = Q["f4"]
ar9, p9a, p9b = prix(q["enonce"])
V.vf(q, p9a + p9b <= ar9)
V.ok(PI["f4_enonce"] == PI["f4_corrige"] == [ar9] and p9a + p9b - ar9 == 20, f"f4 : {p9a} + {p9b} = {p9a + p9b} c > {ar9} c")

q = Q["f5"]
ar10, p10a, p10b = prix(q["enonce"])
t10 = p10a + p10b
V.saisies(q, sp.Integer(ar10 - t10))
V.ok(q["refusees"] == [str(t10), str(ar10 - p10a), str(ar10 + t10)] and q["unite"] == "centimes" and SA["f5_corrige"] == [t10, 200, ar10]
     and PI["f5_enonce"] == [ar10],
     f"f5 : {ar10} − ({p10a} + {p10b}) = {ar10 - t10} centimes ; pièges : dépense, un seul achat, addition")

# ================================================================ données
V.titre("Données")
DON = ["Combien valent ensemble ces pièces", r"Deux pièces de $50$ centimes valent autant", "Associer chaque somme à son prix écrit avec une virgule",
       r"$6$ € et $5$ centimes s'écrit", r"Une étiquette affiche $3{,}60$ €", r"$2{,}15$ €, c'est $215$ centimes",
       "Quelle étiquette affiche le prix le plus petit", r"Un jouet coûte $3{,}70$ €", r"un cahier à $1{,}40$ €", r"une pomme à $0{,}60$ €"]
DEJA = ["**1 € = 100 centimes.** 100 pièces de 1 centime valent autant qu’une pièce de 1 €.",
        "50 centimes, c’est une pièce de 50 c, ou deux pièces de 20 c et une de 10 c", "2 € et 20 c et 10 c : 2 € et 30 centimes. On écrit **2,30 €**.",
        "3 € et 5 centimes s’écrit **3,05 €**, pas 3,5 €", "Dans 3,05 €, il y a 3 € = 300 centimes, plus 5 centimes : en tout **305 centimes**.",
        "60 centimes valent moins que 2 € : 60 c, c’est moins que 200 c.", "2,30 € et 0,60 € : 230 + 60 = 290 centimes, soit **2,90 €**.",
        "Je paie 6,50 € avec un billet de 10 €", "Un objet coûte 3,80 €. Tu donnes un billet de 5 €.", "Un cahier coûte 1,25 € et un crayon coûte 0,75 €."]
controle_donnees(DON, DEJA, "10 exemples des sources : 100 pièces de 1 c, 50 centimes de deux façons, 2,30 €, 3,05 €, 305 centimes, 60 c et 2 €, 2,30 € + 0,60 €, la monnaie sur 10 €, l'objet à 3,80 €, le cahier et le crayon")
controle_nombres()
interdits_enonces({"e1_enonce": ["82", "centimes"], "e2_enonce": ["autant", "+"], "e3_enonce": ["4", "7"], "e4_enonce": ["6", "{,}"],
                   "e5_enonce": ["360", "300"], "f1_enonce": ["215", "200"], "f2_enonce": ["<", "centimes"], "f3_enonce": ["130", "400"],
                   "f4_enonce": ["220", "manque"], "f5_enonce": ["325", "175"]})

# ================================================================ figures
fin_figures()
V.fin()
