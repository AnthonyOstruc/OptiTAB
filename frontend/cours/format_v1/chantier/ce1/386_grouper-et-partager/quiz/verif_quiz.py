# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Grouper et partager » (CE1, notion 386).

groupes et reste recalculés (groupes × taille + reste = total, reste plus petit qu'un groupe) ; figures relues ; erreurs des élèves retrouvées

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
# ---------------------------------------------------------------- outils propres au quiz 386
scan_relations(20)
FO = FM.FORMES


def obj_ok(id_, total, taille):
    """Objets rangés : énoncé sans groupes ; corrigé = mêmes objets, groupes complets et reste recalculés
    (groupes × taille + reste = total, reste plus petit qu'un groupe)."""
    e_, c_ = FO[id_ + "_enonce"], FO[id_ + "_corrige"]
    g_, r_ = divmod(total, taille)
    return (e_["total"] == total and set(e_) <= {"total", "par_ligne", "boite"}
            and c_ == {**e_, "groupe": taille, "groupes": g_, "reste": r_} and g_ * taille + r_ == total and r_ < taille)


def phrase_p5(c_, taille, total):
    if c_ == "On cherche le nombre de groupes.":
        return True
    m_ = re.fullmatch(r"On obtient \$(\d+)\$ groupes\.", c_)
    if m_:
        return int(m_[1]) * taille == total
    m_ = re.fullmatch(r"On le vérifie avec \$(\d+) \\times (\d+) = (\d+)\$\.", c_)
    if m_:
        a_, b_, r_ = map(int, m_.groups())
        return a_ * b_ == r_ and b_ == taille and r_ == total
    m_ = re.fullmatch(r"Chaque groupe a \$(\d+)\$ élèves\.", c_)
    if m_:
        return int(m_[1]) == taille
    raise ValueError(c_)


# ================================================================ quiz 1
V.titre("Quiz 1 : partager, grouper")
q = Q["p1"]
t1, n1 = nombres(q["enonce"])
c1 = [nombres(c_)[0] for c_ in q["choix"]]
V.cle(q, [c_ * n1 == t1 for c_ in c1])
V.ok(t1 % n1 == 0 and c1[1:] == [n1, t1 - n1, t1 + n1] and FO["p1_enonce"] == {"total": t1, "parts": n1, "contenu": None}
     and FO["p1_corrige"] == {"total": t1, "parts": n1, "contenu": [t1 // n1] * n1},
     f"p1 : {t1} partagé en {n1} : {t1 // n1} chacun ; assiettes relues")

q = Q["p2"]
t2, g2 = nombres(q["enonce"])
taille_connue = bool(re.search(r"dans des boîtes de \$\d+\$", q["enonce"]))
cherche = re.search(r"On cherche le nombre de (\w+)\.", q["enonce"])[1]
V.vf(q, taille_connue and cherche == "boîtes")
V.ok(obj_ok("p2", t2, g2) and FO["p2_enonce"]["boite"] == g2 and FO["p2_corrige"]["reste"] == 0,
     f"p2 : taille connue ({g2}) : on cherche le nombre de boîtes, {t2 // g2}")

q = Q["p3"]
g3 = [nombres(g_) for g_ in q["gauche"]]
d3 = [nombres(d_)[0] for d_ in q["droite"]]
app = [[d_ * g_ == t_ for d_ in d3] for t_, g_ in g3]
V.ok(all(t_ % g_ == 0 for t_, g_ in g3) and all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1
     and FO["p3_enonce"] == {"lignes": g3, "groupes": None} and FO["p3_corrige"] == {"lignes": g3, "groupes": [t_ // g_ for t_, g_ in g3]},
     f"p3 : groupes {[t_ // g_ for t_, g_ in g3]} ; appariement unique ; tableau relu")

q = Q["p4"]
n4 = nombres(q["enonce"])
t4, a4, piles4 = n4[0], n4[1], n4[2:]
V.vf(q, len(set(piles4)) == 1 and sum(piles4) == t4)
V.ok(len(piles4) == a4 and sum(piles4) == t4 and t4 % a4 == 0 and FO["p4_enonce"] == {"piles": piles4, "juste": None}
     and FO["p4_corrige"] == {"piles": piles4, "juste": t4 // a4},
     f"p4 : piles {piles4}, total {sum(piles4)} = {t4}, mais pas égales ; équitable : {t4 // a4} chacun")

q = Q["p5"]
g5, t5 = nombres(q["enonce"])
V.cle(q, [phrase_p5(c_, g5, t5) for c_ in q["choix"]])
V.ok(obj_ok("p5", t5, g5) and FO["p5_corrige"]["reste"] == 0,
     f"p5 : {t5} en groupes de {g5} : {t5 // g5} groupes ; phrases recalculées {[phrase_p5(c_, g5, t5) for c_ in q['choix']]}")

# ================================================================ quiz 2
V.titre("Quiz 2 : le reste, les paquets de dix, vérifier")
q = Q["r1"]
g6, t6, b6, r6 = nombres(q["enonce"])
V.vf(q, (b6, r6) == divmod(t6, g6))
V.ok(obj_ok("r1", t6, g6), f"r1 : {t6} = {t6 // g6} × {g6} + {t6 % g6}")

q = Q["r2"]
t7, g7 = nombres(q["enonce"])
b7, r7 = divmod(t7, g7)
c7 = [nombres(c_)[0] for c_ in q["choix"]]
V.cle(q, [c_ == r7 for c_ in c7])
V.ok(c7[1:] == [b7, (b7 + 1) * g7 - t7, t7 - (b7 - 1) * g7] and obj_ok("r2", t7, g7),
     f"r2 : {t7} = {b7} × {g7} + {r7} ; pièges : le nombre de sachets, un sachet de trop, un sachet de moins")

q = Q["r3"]
t8, g8, b8, r8 = nombres(q["enonce"])
e8 = [nombres(e_) for e_ in q["etapes"]]
V.ok(b8 * g8 + r8 == t8 and r8 < g8 and e8 == [[b8, g8, b8 * g8], [b8 * g8, r8, t8], [t8], [b8, r8]] and obj_ok("r3", t8, g8),
     f"r3 : {b8} × {g8} = {b8 * g8}, + {r8} = {t8} : le rangement est juste")

q = Q["r4"]
t9, g9, b9, r9 = nombres(q["enonce"])
V.vf(q, (b9, r9) == divmod(t9, g9))
V.ok(g9 == 10 and (r9, b9) == divmod(t9, 10) and FO["r4_enonce"] == {"total": t9, "taille": 10}
     and FO["r4_corrige"] == {"total": t9, "taille": 10, "pleins": t9 // 10, "reste": t9 % 10, "en_tout": t9 // 10},
     f"r4 : {t9} = {t9 // 10} × 10 + {t9 % 10} ; l'affirmation inverse les chiffres")

q = Q["r5"]
t10, g10 = nombres(q["enonce"])
p10, r10 = divmod(t10, g10)
V.saisies(q, sp.Integer(p10 + (1 if r10 else 0)))
V.ok(g10 == 10 and r10 > 0 and q["refusees"] == [str(p10), str(r10), str(t10)] and FO["r5_enonce"] == {"total": t10, "taille": 10}
     and FO["r5_corrige"] == {"total": t10, "taille": 10, "pleins": p10, "reste": r10, "en_tout": p10 + 1},
     f"r5 : {p10} filets pleins + 1 pour les {r10} ballons = {p10 + 1} ; refusées : le filet de plus oublié, le reste, le total")

# ================================================================ données
V.titre("Données")
DON = ["équitablement $15$ billes", "On range $30$ œufs", "Associer chaque rangement à son nombre de groupes", "Tom partage $24$ cartes",
       "avec $28$ élèves", "bouquets de $5$ avec $23$ fleurs", "On range $29$ billes", "Lou range $38$ cartes", "On range $64$ cartes",
       "On range $57$ ballons"]
DEJA = ["Chaque enfant reçoit **5 objets**, car 5 × 4 = 20.", "J’obtiens **4 groupes**, car 4 × 5 = 20.",
        "17 objets en groupes de 5 : 3 groupes complets, et il **reste 2** objets.", "17 = 3 × 5 + 2.",
        "3 paquets de 10 et il reste 5 : 35 = 3 × 10 + 5.", "4 pages pour 35 photos", "Avec 40 photos, il faut exactement 4 pages",
        "On range 41 œufs dans des boîtes de 6.", "On range 189 images dans des pages de 10 places.", "On partage équitablement 27 billes dans 4 sachets"]
controle_donnees(DON, DEJA, "10 exemples des sources : 20 objets pour 4, 20 en groupes de 5, 17 en groupes de 5, 35 photos, 40 photos, les exercices (œufs, images, billes)")
controle_nombres()
interdits_enonces({"p1_enonce": ["5", "12", "18"], "p2_enonce": ["6"], "p3_enonce": ["8", "7", "6", "9"], "p4_enonce": ["chacun"],
                   "p5_enonce": ["7"], "r1_enonce": ["reste", "20"], "r2_enonce": ["1", "7", "28"], "r3_enonce": ["35", "reste"],
                   "r4_enonce": ["6", "4"], "r5_enonce": ["6", "50", "7"]})

# ================================================================ figures
fin_figures()
V.fin()
