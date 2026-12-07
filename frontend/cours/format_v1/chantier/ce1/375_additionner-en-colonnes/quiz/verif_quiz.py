# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Additionner en colonnes » (CE1, notion 375).

additions refaites colonne par colonne ; retenues et alignement relus sur les figures ; erreurs des élèves : retenues oubliées, 10 dans une colonne, nombres alignés à gauche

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
# ---------------------------------------------------------------- outils propres au quiz 375
scan_relations(40)
FO = FM.FORMES


def colonnes(termes, oublis=()):
    """Addition en colonnes refaite ici, rang par rang depuis les unités ; oublis = rangs dont on « oublie » la retenue
    (erreurs d'élève). Renvoie (résultat, retenues {rang qui reçoit : valeur})."""
    res, c_, ret, p = 0, 0, {}, 0
    while p < 6:
        tot = c_ + sum(t_ // 10 ** p % 10 for t_ in termes)
        res += tot % 10 * 10 ** p
        c_ = 0 if p in oublis else tot // 10
        if c_:
            ret[p + 1] = c_
        p += 1
    return res, ret


def ret_figure(f_):
    """Retenues d'une figure, converties en rangs (0 = unités)."""
    return {f_["ncol"] - 1 - j: v_ for j, v_ in f_["retenues"].items()}


def aligne(f_):
    """Chaque chiffre d'un terme est dans la colonne de son rang (unités sous unités)."""
    n = f_["ncol"]
    return all(f_["colonnes"].get((i, n - 1 - p)) == int(d_) for i, t_ in enumerate(f_["termes"]) for p, d_ in enumerate(reversed(str(t_))))


# toutes les additions posées des corrigés : résultat et retenues recalculés
poses = [(n_, f_) for n_, f_ in FO.items() if "ncol" in f_] + [("%s_%d" % (n_, k), g_) for n_, f_ in FO.items() for k, g_ in enumerate(f_.get("additions", []))]
mauvaises = [n_ for n_, f_ in poses if f_["resultat"] is not None and "_corrige" in n_
             and (f_["resultat"] != sum(f_["termes"]) or ret_figure(f_) != colonnes(f_["termes"])[1] or not aligne(f_))]
V.ok(not mauvaises and len([1 for n_, _f in poses if "_corrige" in n_]) >= 10,
     f"les additions posées des corrigés : chiffres alignés, résultat et retenues recalculés colonne par colonne {mauvaises}")

# ================================================================ quiz 1
V.titre("Quiz 1 : poser et retenir")
q = Q["m1"]
K, L = FO["m1_enonce"]["K"], FO["m1_enonce"]["L"]
okK, okL = aligne(K), aligne(L)
V.cle(q, [okL and not okK, okK and not okL, okK and okL, not okK and not okL])
V.ok(K["termes"] == L["termes"] == nombres(q["enonce"]) and K["colonnes"][(1, 1)] == 2 and L["colonnes"][(1, 2)] == 2 and K["colonnes"][(0, 1)] == 1,
     f"m1 : pose K : le 2 de 62 sous le 1 (dizaines) ; pose L : sous le 7 (unités) ; alignement relu sur la figure")

q = Q["m2"]
dit2 = re.search(r"commence par la colonne des (\w+)", q["enonce"]).group(1)
V.vf(q, dit2 == "unités")
a2, b2 = nombres(q["enonce"])
V.ok(FO["m2_corrige"]["resultat"] == a2 + b2 == 697 and not colonnes([a2, b2])[1] and "unités" in " ".join(textes(FIG["m2_corrige"])),
     f"m2 : on calcule de droite à gauche (méthode du cours) ; {a2} + {b2} = {a2 + b2}")

q = Q["m3"]
LIB = {(): "aucune retenue", (1,): "une retenue, sur les dizaines", (2,): "une retenue, sur les centaines", (1, 2): "deux retenues"}
g3 = [tuple(nombres(g_)) for g_ in q["gauche"]]
cl3 = [LIB[tuple(sorted(colonnes(list(t_))[1]))] for t_ in g3]
app = [[c_ == d_ for d_ in q["droite"]] for c_ in cl3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and [tuple(f_["termes"]) for f_ in FO["m3_enonce"]["additions"]] == g3
     and all(ret_figure(f_) == colonnes(f_["termes"])[1] for f_ in FO["m3_corrige"]["additions"]),
     f"m3 : retenues recalculées {dict(zip(q['gauche'], cl3))} ; appariement unique")

q = Q["m4"]
a4, b4, u4, e4, r4 = nombres(q["enonce"])
V.vf(q, a4 % 10 + b4 % 10 == u4 and u4 % 10 == e4 and u4 // 10 == r4 and "dizaines" in q["enonce"])
V.ok(FO["m4_corrige"]["resultat"] == a4 + b4 and colonnes([a4, b4])[1] == {1: 1, 2: 1},
     f"m4 : {a4 % 10} + {b4 % 10} = {u4} : on écrit {u4 % 10}, on retient {u4 // 10} ; {a4} + {b4} = {a4 + b4}")

q = Q["m5"]
t5 = FO["m5_enonce"]["termes"]
lina = FO["m5_enonce"]["resultat"]
vrai5, ret5 = colonnes(t5)
sans5 = colonnes(t5, oublis=range(6))[0]
arr5 = sum(round(t_, -1) for t_ in t5)
d5 = nombres(q["choix"][3])
juste5 = [lina == sans5 != vrai5, nombres(q["choix"][1])[0] == vrai5, len(ret5) == 1,
          d5[1:3] == [t_ // 10 % 10 for t_ in t5] and d5[0] == ret5.get(1, 0) and sum(d5[:3]) == d5[3],
          abs(lina - arr5) <= 30]
V.cle(q, juste5)
V.ok(nombres(q["choix"][4])[0] == lina and "$%d + %d = %d$" % (round(t5[0], -1), round(t5[1], -1), arr5) in q["explication"],
     f"m5 : {t5[0]} + {t5[1]} = {vrai5} ({len(ret5)} retenues) ; Lina {lina} = sans retenue ; arrondi {arr5} ; phrases {juste5}")

# ================================================================ quiz 2
V.titre("Quiz 2 : trois nombres et 1 000")
q = Q["n1"]
c1 = FO["n1_corrige"]["colonnes"]
V.vf(q, c1[(1, 2)] == 3 and c1[(0, 2)] == 4)
V.ok(FO["n1_enonce"]["cartes"] == FO["n1_corrige"]["termes"] == [nombres(q["enonce"])[i_] for i_ in range(3)] and c1[(1, 1)] == 5 and c1[(0, 1)] == 1,
     f"n1 : {FO['n1_corrige']['termes']} posés : le 3 de 53 et le 4 de 214 dans la colonne des unités ; résultat {FO['n1_corrige']['resultat']}")

q = Q["n2"]
t2 = nombres(q["enonce"])
V.cle(q, [nombres(c_)[0] == sum(t2) for c_ in q["choix"]])
V.ok([nombres(c_)[0] for c_ in q["choix"][1:]] == [colonnes(t2, {0})[0], colonnes(t2, {1})[0], colonnes(t2, {0, 1})[0]] and FO["n2_enonce"]["termes"] == t2,
     f"n2 : {' + '.join(map(str, t2))} = {sum(t2)} ; pièges : retenue des unités, des dizaines, les deux oubliées")

q = Q["n3"]
t3 = nombres(q["enonce"])
e3 = [nombres(e_) for e_ in q["etapes"]]
somme_col = [sum(t_ // 10 ** p % 10 for t_ in t3) + colonnes(t3)[1].get(p, 0) for p in range(3)]
V.ok(e3[0][:3] == [t3[0] % 10, t3[1] % 10, somme_col[0]] and e3[1][-2:] == [somme_col[1], 0] and e3[2][-2:] == [somme_col[2], 0]
     and e3[3] == [t3[0], t3[1], sum(t3)] and sum(t3) == 1000 and FO["n3_corrige"]["ncol"] == 4 and len(colonnes(t3)[1]) == 3,
     f"n3 : colonnes {somme_col} : trois fois 10, trois retenues ; {t3[0]} + {t3[1]} = {sum(t3)}")

q = Q["n4"]
a6, b6, u6, dit6 = nombres(q["enonce"])
V.vf(q, (a6 % 10 + b6 % 10) % 10 == dit6)
V.ok(a6 % 10 + b6 % 10 == u6 == 10 and FO["n4_corrige"]["resultat"] == a6 + b6 == 700,
     f"n4 : {a6 % 10} + {b6 % 10} = 10 : on écrit 0, on retient 1 ; {a6} + {b6} = {a6 + b6}")

q = Q["n5"]
t7 = nombres(q["enonce"])
V.saisies(q, sp.Integer(sum(t7)))
V.ok(q["refusees"] == [str(colonnes(t7, range(6))[0]), str(colonnes(t7, {1})[0])] and FO["n5_enonce"] == {"stock": t7[0], "recus": t7[1]}
     and FO["n5_corrige"]["resultat"] == sum(t7) == 1000,
     f"n5 : {t7[0]} + {t7[1]} = {sum(t7)} ; refusées : sans retenue {colonnes(t7, range(6))[0]}, retenue des dizaines oubliée {colonnes(t7, {1})[0]}")

# ================================================================ données
V.titre("Données")
DON = ["Pour calculer $517 + 62$", "Pour calculer $523 + 174$", "$467 + 258$", "Dans $376 + 158$", "l'addition posée de Lina",
       "Pour poser $214 + 53 + 312$", "Combien font $136 + 58 + 225$", "Pour calculer $275 + 725$", "Dans $438 + 262$", "a $485$ cahiers"]
DEJA = ["dans 234 + 41", "2 + 1 = 3 ; 5 + 4 = 9", "Donc 268 + 155", "125 + 46 + 231", "254 + 146 = 400", "563 + 437", "Pose l’addition 405 + 78", "642 + 358"]
controle_donnees(DON, DEJA, "8 exemples des sources : 234 + 41, 2 + 1 et 5 + 4, 268 + 155, 125 + 46 + 231, 254 + 146, 563 + 437, 405 + 78, 642 + 358")
controle_nombres()
interdits_enonces({"m1_enonce": ["579"], "m2_enonce": ["697"], "m3_enonce": ["577", "383", "537", "725"], "m4_enonce": ["534", "14"],
                   "m5_enonce": ["743"], "n1_enonce": ["579"], "n2_enonce": ["419"], "n3_enonce": ["1000"], "n4_enonce": ["700"], "n5_enonce": ["1000"]})

# ================================================================ figures
fin_figures()
V.fin()
