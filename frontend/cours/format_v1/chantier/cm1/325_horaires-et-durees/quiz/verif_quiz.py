# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Horaires et durées » (CM1, notion 325).

Aiguilles relues sur le cadran, conversions et comparaisons recalculées, frises recalculées palier par palier,
changement de jour à minuit, données absentes des sources.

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
# ---------------------------------------------------------------- outils propres au quiz 325
scan_relations(30)
TB = FM.TABLEAUX
FO = FM.FORMES


def instant(t_):
    """« $14$ h $25$ » ou « $7$ h » -> minutes depuis 0 h."""
    n_ = [int(x_) for x_ in re.findall(r"\$(\d+)\.?\$", t_)]
    return n_[0] * 60 + (n_[1] if len(n_) > 1 else 0)


def duree(t_):
    """« $2$ h $25$ min », « $45$ min » ou « $2$ h » -> minutes."""
    h_ = re.search(r"\$(\d+)\$ h", t_)
    m_ = re.search(r"\$(\d+)\$ min", t_)
    return (int(h_.group(1)) * 60 if h_ else 0) + (int(m_.group(1)) if m_ else 0)


def horaires(t_):
    return [instant(m_) for m_ in re.findall(r"\$\d+\$ h \$\d+\.?\$", t_)]


def frise_ok(nom):
    """Chaque palier recalculé : instant + saut = instant suivant (ou moins, en reculant), minuit compris."""
    F_ = FO[nom]
    ins = [instant(i_) for i_ in F_["instants"]]
    if F_["minuit"] is not None:
        ins = [v_ + (1440 if i_ >= F_["minuit"] else 0) for i_, v_ in enumerate(ins)]
    sa = [duree(s_) for s_ in F_["sauts"]]
    return all(b_ - a_ == d_ for a_, b_, d_ in zip(ins, ins[1:], sa)), ins, sa


def aiguilles(nom):
    """Heure relue sur le cadran : minutes = angle de la grande / 6 ; heure = angle de la petite / 30 (partie entière)."""
    A_ = FO[nom]["angles"]
    return int(A_["h"] // 30), A_["m"] / 6, A_["h"]


# ================================================================ quiz 1
V.titre("Quiz 1 : lire et convertir")
q = Q["y1"]
V.cle(q, [" dure " in c_ and not re.search(r" à \$", c_) for c_ in q["choix"]])
V.ok([l_[1] for l_ in TB["y1_corrige"][1:]] == ["durée" if " dure " in c_ else "horaire" for c_ in q["choix"]]
     and [nombres(l_[0]) for l_ in TB["y1_corrige"][1:]] == [nombres(c_) for c_ in q["choix"]],
     "y1 : tableau du corrigé : « dure » = durée, « à … h … » = horaire, mêmes nombres que les choix")

q = Q["y2"]
h2, m2, a2 = aiguilles("y2_enonce")
V.vf(q, (h2 + 12) * 60 + m2 == horaires(q["enonce"])[0])
V.ok(FO["y2_enonce"]["heure"] == FO["y2_corrige"]["heure"] == (16, 10) and m2 == 10 and h2 == 4 and 120 < a2 < 150,
     f"y2 : cadran relu : grande aiguille à {m2:g} min (sur le 2), petite à {a2:g}° (juste après le 4) ; après-midi : 16 h 10")

q = Q["y3"]
gv = [duree(g_) for g_ in q["gauche"]]
dv = [duree(d_) for d_ in q["droite"]]
app = [[g_ == d_ for d_ in dv] for g_ in gv]
cent = [int(re.search(r"\$(\d+)\$ h", g_).group(1)) * 100 + int(re.search(r"\$(\d+)\$ min", g_).group(1)) for g_ in q["gauche"]]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and not set(cent) & set(dv),
     f"y3 : durées converties {gv} min, appariement unique ; « par cent » {cent} : aucune proposée")
V.ok([l_[0] for l_ in TB["y3_corrige"][1:]] == q["gauche"]
     and all(relation(formules(l_[1])[0]) and val(formules(l_[1])[0].split(" = ")[-1]) == g_ for l_, g_ in zip(TB["y3_corrige"][1:], gv)),
     "y3 : tableau du corrigé : chaque calcul recalculé")

q = Q["y4"]
f4 = formules(q["enonce"])
a4, b4 = int(f4[0]) * 60 + int(f4[1]), int(f4[2])
V.vf(q, a4 > b4)
V.ok(FM.BARRES["y4_corrige"] == {"A": [60, a4 - 60], "B": [b4]} and int(f4[0]) * 100 + int(f4[1]) > b4,
     f"y4 : barres à l'échelle 60 + {a4 - 60} = {a4} et {b4} ; piège « par cent » : {int(f4[0]) * 100 + int(f4[1])} > {b4}")

q = Q["y5"]
h5, m5, a5 = aiguilles("y5_corrige")
c5 = [[int(x_) for x_ in formules(c_)] for c_ in q["choix"]]
V.cle(q, [m5 / 5 == c5[0][0], a5 == 30 * c5[1][0], abs(a5 - 30 * c5[2][0]) < abs(a5 - 30 * c5[2][1]), 60 - m5 == 15 and c5[3][0] == h5 + 1,
          c5[4] == [h5 + 12, m5]])
V.ok(FO["y5_corrige"]["heure"] == tuple(int(f_) for f_ in formules(q["enonce"])) == (10, 45) and a5 == 322.5,
     "y5 : 10 h 45 : grande aiguille à 270° (le 9), petite à 322,5° (entre le 10 à 300° et le 11 à 330°) ; le soir : 22 h 45")

# ================================================================ quiz 2
V.titre("Quiz 2 : calculer avec des horaires")
q = Q["z1"]
d1, f1 = horaires(q["enonce"].split("il s'")[0])
V.vf(q, f1 - d1 == duree(q["enonce"].split("s'écoule")[1]))
ok1, ins1, sa1 = frise_ok("z1_corrige")
V.ok(ok1 and ins1[0] == d1 and ins1[-1] == f1 and all(i_ % 60 == 0 for i_ in ins1[1:-1]),
     f"z1 : frise {ins1} recalculée palier par palier ({sa1}), étapes aux heures rondes")

q = Q["z2"]
d2 = horaires(q["enonce"])[0]
du2 = duree(q["enonce"].split("dure")[1])
fin2 = d2 + du2
cv2 = [instant(c_) if int(formules(c_)[1]) < 60 else None for c_ in q["choix"]]
V.cle(q, [c_ == fin2 for c_ in cv2])
ok2, ins2, sa2 = frise_ok("z2_corrige")
V.ok(ok2 and ins2[0] == d2 and ins2[-1] == fin2 and int(formules(q["choix"][1])[1]) == 25 + du2,
     f"z2 : {d2} + {du2} = {fin2} min ; frise {ins2} ; piège « 14 h 70 » = minutes ajoutées sans passer l'heure")

q = Q["z3"]
f_ = [f_ for e_ in q["etapes"] for f_ in formules(e_)]
arr3 = horaires(q["enonce"])[0]
tr3 = duree(q["enonce"].split("dure")[1])
ok3, ins3, sa3 = frise_ok("z3_corrige")
dep3 = horaires(q["etapes"][3])[0]
V.ok(dep3 == arr3 - tr3 and ok3 and FO["z3_corrige"]["recule"] and ins3[0] == dep3 and ins3[-1] == arr3 and sum(sa3) == tr3,
     f"z3 : départ {dep3} = arrivée {arr3} - trajet {tr3} ; frise en reculant {ins3}")
V.ok(q["etapes"][0].startswith("Partir") and q["etapes"][-1].startswith("Contrôler") and all(e_.endswith(".") or e_.endswith(".$") for e_ in q["etapes"]),
     "z3 : étapes dans l'ordre logique (arrivée, paliers, départ, contrôle), chacune terminée par un point")

q = Q["z4"]
d4 = horaires(q["enonce"])[0]
du4 = duree(q["enonce"].split("dure")[1])
V.vf(q, d4 + du4 < 1440)
ok4, ins4, sa4 = frise_ok("z4_corrige")
V.ok(ok4 and ins4 == [d4, 1440, d4 + du4] and FO["z4_corrige"]["minuit"] == 1 and horaires(q["enonce"])[1] == d4 + du4 - 1440,
     f"z4 : {d4} + {du4} = {d4 + du4} min > 1 440 : fin à 00 h 05 le lendemain (frise {ins4})")

q = Q["z5"]
d5, a5_ = horaires(q["enonce"])
t5 = a5_ + 1440 - d5
V.saisies(q, sp.Integer(t5))
ok5, ins5, sa5 = frise_ok("z5_corrige")
V.ok(ok5 and ins5[0] == d5 and ins5[-1] == a5_ + 1440 and [int(r_) for r_ in q["refusees"]] == [30 + 20, t5 - 30, 120],
     f"z5 : {t5} min (frise {ins5}) ; refusées = minutes seules (50), sans la demi-heure d'avant minuit (80), 1 h 20 lu par cent (120)")

interdits_enonces({"y2_enonce": ["16", "10 min"]})

# ================================================================ données
V.titre("Données")
DON = [r"sieste", r"$20$ h $10$", r"$12$ h $40$", r"$16$ h $10$", r"$4$ h $25$ min", r"$1$ h $12$ min", r"$79$ min", r"$10$ h $45$",
       r"$6$ h $50$ à $9$ h $05$", r"judo", r"piscine", r"$23$ h $20$", r"train de nuit"]
DEJA = [r"14 h 50", r"1 h 45", r"8 h 15", r"185", r"7 h 45", r"8 h 52", r"23 h 45", r"23 h 40", r"9 h 10"]
controle_donnees(DON, DEJA, "14 h 50, 1 h 45, 8 h 15, 185, 7 h 45, 8 h 52, 23 h 45, 23 h 40, 9 h 10")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
