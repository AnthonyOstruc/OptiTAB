# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Soustraire de tête » (CE1, notion 376).

soustractions recalculées ; chaque saut relu sur la figure et comparé à l'écart entre ses deux nombres ; détours ; vérifications par l'addition ; erreurs des élèves retrouvées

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
# ---------------------------------------------------------------- outils propres au quiz 376
scan_relations(40)
FO = FM.FORMES


def ecart(lab):
    """« $+30$ » -> 30 ; « $-1$ » -> -1 ; « ? » -> None."""
    m_ = re.fullmatch(r"\$([+-])(\d+)\$", lab)
    return None if not m_ else (1 if m_.group(1) == "+" else -1) * int(m_.group(2))


# chaque saut écrit sur une droite vide = écart entre ses deux nombres
sauts_faux = [(n_, a_, b_, l_) for n_, f_ in FO.items() for a_, b_, l_ in f_.get("sauts", []) if l_ != "?" and ecart(l_) != b_ - a_]
nb_sauts = sum(len(f_.get("sauts", [])) for f_ in FO.values())
V.ok(not sauts_faux and nb_sauts >= 25, f"les {nb_sauts} sauts des droites vides valent l'écart entre leurs deux nombres {sauts_faux}")


def suite_sauts(nom, depart):
    """Nombres atteints en suivant les sauts de la figure depuis depart (chaque saut une seule fois)."""
    pts, reste = [depart], list(FO[nom]["sauts"])
    while True:
        k_ = next((i_ for i_, (a_, _b, _l) in enumerate(reste) if a_ == pts[-1]), None)
        if k_ is None:
            return pts
        pts.append(reste.pop(k_)[1])


def ecarts_fig(nom):
    return [b_ - a_ for a_, b_, _l in FO[nom]["sauts"]]


# ================================================================ quiz 1
V.titre("Quiz 1 : dizaines, centaines, passer, détour")
q = Q["o1"]
a1, b1 = nombres(q["enonce"])
V.cle(q, [nombres(c_)[0] == a1 - b1 for c_ in q["choix"]])
V.ok([nombres(c_)[0] for c_ in q["choix"][1:]] == [a1 - b1 // 10, a1 - 100 * (b1 // 10), a1 - b1 + 10] and suite_sauts("o1_corrige", a1)[-1] == a1 - b1
     and FO["o1_enonce"]["valeurs"][a1 - b1] == "?" and (a1 - b1) % 10 == a1 % 10 and ecarts_fig("o1_enonce") == [-b1],
     f"o1 : {a1} − {b1} = {a1 - b1} ; pièges : aux unités, aux centaines, une dizaine de moins")

q = Q["o2"]
a2, b2, r2 = nombres(q["enonce"])
V.vf(q, a2 - b2 == r2)
m2 = FO["o2_enonce"]["materiel"]
V.ok(m2 == {"C": a2 // 100, "D": a2 // 10 % 10, "U": a2 % 10} and FO["o2_corrige"]["materiel"] == m2 and FO["o2_corrige"]["retirees"] == b2 // 100
     and 100 * (m2["C"] - FO["o2_corrige"]["retirees"]) + 10 * m2["D"] + m2["U"] == a2 - b2 and r"il reste $%d$" % (a2 - b2) in FIG["o2_corrige"],
     f"o2 : matériel de {a2} ({m2}) ; {b2 // 100} plaques barrées ; il reste {a2 - b2}")

q = Q["o3"]
g3 = [tuple(nombres(g_)) for g_ in q["gauche"]]
d3 = [nombres(d_)[0] for d_ in q["droite"]]
app = [[a_ - b_ == d_ for d_ in d3] for a_, b_ in g3]


def chemin_v(a_, b_):
    u_ = a_ % 10
    return [a_, a_ - u_, a_ - b_] if 0 < u_ < b_ else [a_, a_ - b_]


attendus3 = [e_ for a_, b_ in g3 for u_, v_ in zip(chemin_v(a_, b_), chemin_v(a_, b_)[1:]) for e_ in [v_ - u_]]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and ecarts_fig("o3_corrige") == attendus3
     and [(a_, b_) for a_, b_, _l in FO["o3_corrige"]["sauts"]] == [p_ for a_, b_ in g3 for p_ in zip(chemin_v(a_, b_), chemin_v(a_, b_)[1:])]
     and all(chemin_v(a_, b_)[-1] == a_ - b_ for a_, b_ in g3) and ecarts_fig("o3_enonce") == [-(g3[0][0] % 10), -(g3[0][1] - g3[0][0] % 10)]
     and sum(1 for a_, b_ in g3 if 0 < a_ % 10 < b_) == 2,
     f"o3 : résultats recalculés {[a_ - b_ for a_, b_ in g3]} ; appariement unique ; deux calculs passent une dizaine ou une centaine en deux sauts {attendus3}")

q = Q["o4"]
a4, n4, a4b, d4, r4b, m4, r4 = nombres(q["enonce"])
V.vf(q, r4 == a4 - n4)
V.ok(a4b == a4 and a4 - d4 == r4b and r4b - m4 == r4 and d4 - 1 == n4 and ecarts_fig("o4_enonce") == [-10, -1] and suite_sauts("o4_enonce", a4)[-1] == r4
     and ecarts_fig("o4_corrige") == [-10, 1] and suite_sauts("o4_corrige", a4)[-1] == a4 - n4 and a4 - r4 == 11,
     f"o4 : {a4} − {n4} = {a4} − 10 + 1 = {a4 - n4} ; l'énoncé retire encore 1 : {r4} ({a4 - r4} retirés)")

q = Q["o5"]
c5 = [tuple(nombres(c_)) for c_ in q["choix"]]
V.cle(q, [a_ - b_ == c_ for a_, b_, c_ in c5])
erreurs5 = [(a_, b_, c_) for a_, b_, c_ in c5 if a_ - b_ != c_]
V.ok(FO["o5_enonce"]["calculs"] == c5 and erreurs5 == [(644, 19, 644 - 20 - 1), (306, 9, 306 + 9)]
     and all(r"il faut $%d$" % (a_ - b_) in FIG["o5_corrige"] for a_, b_, _c in erreurs5) and all(b_ % 10 == 9 for _a, b_, _c in c5),
     f"o5 : calculs faux {erreurs5} : 1 retiré au lieu d'être rajouté, addition au lieu de soustraction ; corrigé : les bons résultats écrits")

# ================================================================ quiz 2
V.titre("Quiz 2 : nombres ronds et vérification")
q = Q["p1"]
a6, b6, r6 = nombres(q["enonce"])
V.vf(q, a6 - b6 == r6)
V.ok(ecarts_fig("p1_corrige") == [-1] * b6 and suite_sauts("p1_corrige", a6)[-1] == a6 - b6 and a6 % 100 == 0 and FO["p1_enonce"]["valeurs"][a6 - b6] == "?",
     f"p1 : depuis {a6}, {b6} pas de 1 en arrière : {a6 - b6}")

q = Q["p2"]
a7, b7 = nombres(q["enonce"])
V.cle(q, [nombres(c_)[0] == a7 - b7 for c_ in q["choix"]])
V.ok([nombres(c_)[0] for c_ in q["choix"][1:]] == [a7 - 100 * (b7 // 10), a7 + b7, a7 - b7 + 10] and ecarts_fig("p2_corrige") == [-10] * (b7 // 10)
     and suite_sauts("p2_corrige", a7)[-1] == a7 - b7,
     f"p2 : {a7} − {b7} = {a7 - b7} en {b7 // 10} sauts de 10 ; pièges : centaines, addition, un saut de moins")

q = Q["p3"]
a8, n8 = nombres(q["enonce"])
e8 = [nombres(e_) for e_ in q["etapes"]]
u8 = a8 % 10
V.ok(e8 == [[a8, u8, a8 - u8], [a8 - u8, n8 - u8, a8 - n8], [a8 - n8, n8, a8], [a8, n8, a8 - n8]] and 0 < u8 < n8
     and ecarts_fig("p3_corrige") == [-u8, -(n8 - u8), n8] and suite_sauts("p3_corrige", a8) == [a8, a8 - u8, a8 - n8, a8],
     f"p3 : {a8} → {a8 - u8} → {a8 - n8} (sous la droite), puis + {n8} → {a8} (au-dessus) ; chaque étape recalculée")

q = Q["p4"]
a9, b9, t9, t9b, b9b, v9 = nombres(q["enonce"])
V.vf(q, a9 - b9 == t9 and t9 + b9 == a9)
V.ok(t9b == t9 and b9b == b9 and t9 + b9 == v9 != a9 and FO["p4_enonce"] == {"calcul": (a9, b9), "trouve": t9, "verification": (t9, b9, v9)}
     and ecarts_fig("p4_corrige") == [-b9, b9] and suite_sauts("p4_corrige", a9) == [a9, a9 - b9, a9],
     f"p4 : Léo trouve {t9}, sa vérification donne {v9} ≠ {a9} ; en réalité {a9} − {b9} = {a9 - b9}")

q = Q["p5"]
d10, r10 = nombres(q["enonce"])
V.saisies(q, sp.Integer(d10 - r10))
rond10 = (r10 // 10 + 1) * 10
V.ok(q["refusees"] == [str(d10 - rond10), str(rond10 - r10), str(d10 + r10)] and FO["p5_enonce"] == {"avant": d10, "apres": r10}
     and ecarts_fig("p5_corrige") == [rond10 - r10, d10 - rond10] and suite_sauts("p5_corrige", r10)[-1] == d10,
     f"p5 : {r10} → {rond10} → {d10} : {rond10 - r10} + {d10 - rond10} = {d10 - r10} perles ; refusées : un saut oublié, somme")

# ================================================================ données
V.titre("Données")
DON = ["Combien font $674 - 40$", "$583 - 200 = 383$", "$902 - 5$", "Pour calculer $463 - 9$", "$644 - 19 = 623$",
       "$900 - 4 = 896$", "Combien font $900 - 30$", "Pour calculer $731 - 6$", "Léo calcule $546 - 30$", "Un bocal contient $305$ perles"]
DEJA = ["486 − 30", "742 − 300 = 442", "263 − 7", "403 − 3 = 400", "800 − 3", "600 − 10 = 590", "256 + 7 = 263", "Calcule 375 − 9"]
controle_donnees(DON, DEJA, "8 exemples des sources : 486 − 30, 742 − 300, 263 − 7, 403 − 5, 800 − 3, 600 − 10, 256 + 7, 375 − 9")
controle_nombres()
interdits_enonces({"o1_enonce": ["634"], "o2_enonce": ["383"], "o3_enonce": ["897", "915", "947"], "o4_enonce": ["454"], "o5_enonce": ["625", "297"],
                   "p1_enonce": ["896"], "p2_enonce": ["870"], "p3_enonce": ["725", "730"], "p4_enonce": ["516"], "p5_enonce": ["7"]})

# ================================================================ figures
fin_figures()
V.fin()
