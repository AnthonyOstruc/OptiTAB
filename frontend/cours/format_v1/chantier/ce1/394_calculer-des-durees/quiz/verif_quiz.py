# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Calculer des durées » (CE1, notion 394).

Frises relues (échelle, graduations, horaires, bonds égaux aux écarts), conversions heures-minutes, comparaisons,
fin et début recalculés, erreurs des élèves (horaire pris pour une durée, 1 h = 100 min, recul), données et nombres des sources.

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
# ---------------------------------------------------------------- outils propres au quiz 394
scan_relations(0)
FR, BA, HO, CA = FM.FRISES, FM.BARRES, FM.HORLOGES, FM.CARTES


def T(h_, m_=0):
    return 60 * h_ + m_


def horaire(t_):
    """« $14$ h $10$ » ou « $14$ h » → minutes depuis minuit."""
    m_ = re.search(r"\$(\d+)\$ h(?: \$(\d+)\$)?", t_)
    return T(int(m_[1]), int(m_[2] or 0))


def duree(t_):
    """« une demi-heure », « $1$ h », « $1$ h $5$ min », « $40$ min » → minutes."""
    if "demi-heure" in t_:
        return 30
    m_ = re.fullmatch(r"(?:\$(\d+)\$ h)? ?(?:\$(\d+)\$ min)?", t_.strip())
    return 60 * int(m_[1] or 0) + int(m_[2] or 0)


def bonds(nom):
    return [(ta, tb) for ta, tb, _t, _xa, _xb in FR[nom]["bonds"]]


V.ok(duree("une demi-heure") == 30 and duree("$1$ h") == 60 and duree("$1$ h $5$ min") == 65 and duree("$40$ min") == 40
     and horaire("$14$ h $10$") == T(14, 10) and horaire("$9$ h") == T(9), "lecteurs d'horaires et de durées écrits")

# ---- toutes les frises : échelle, graduations, horaires écrits, bonds
err = []
for n_, R_ in FR.items():
    tx_ = " ".join(textes(FIG[n_]))
    if any(t_ % 5 for t_ in R_["grad"]) or any(b_ - a_ != 5 for a_, b_ in zip(R_["grad"], R_["grad"][1:])):
        err.append((n_, "graduations"))
    for t_, lab, x_ in R_["inst"]:
        if abs(x_ - (t_ - R_["t0"]) * R_["e"]) > 1e-9 or t_ not in R_["grad"] or lab not in tx_:
            err.append((n_, lab))
        if lab not in ("$0$",) and "h" in lab and horaire(lab) != t_ and not (n_ == "i3_enonce"):
            err.append((n_, "horaire", lab))
    for ta, tb, lab, xa, xb in R_["bonds"]:
        if nombres(lab)[0] != abs(tb - ta) or abs(xb - xa - (tb - ta) * R_["e"]) > 1e-9 or lab not in tx_ or ta not in R_["grad"] or tb not in R_["grad"]:
            err.append((n_, "bond", lab))
V.ok(not err and len(FR) == 11,
     f"les {len(FR)} frises : à l'échelle, graduées de 5 en 5 min, horaires à leur place, chaque bond égal à l'écart de ses deux horaires {err}")
err = [(n_, b_) for n_, L_ in BA.items() for b_ in L_ if any(m_ <= 0 for m_ in b_)]
V.ok(not err and len(BA) == 5, f"les barres de minutes ({sum(map(len, BA.values()))}) : cellules à l'échelle, une largeur par minute {err}")


def aiguilles(code):
    out = []
    for l_ in code.splitlines():
        m_ = re.match(r"\\draw\[otNavy,line width=([\d.]+)pt,line cap=round\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\);", l_.strip())
        if m_:
            x0, y0, x1, y1 = map(float, m_.groups()[1:])
            out.append((90 - math.degrees(math.atan2(y1 - y0, x1 - x0))) % 360)
    return out


ah, am = aiguilles(FIG["i1_enonce"])
V.ok(HO["i1_enonce"] == HO["i1_corrige"] == [{"h": 8, "m": 0}] and abs(ah - 240) < .3 and abs(am) < .3 and aiguilles(FIG["i1_corrige"]) == [ah, am],
     "i1 : horloge de l'horaire relue sur le dessin (petite sur le 8, grande sur le 12)")

# ================================================================ quiz 1
V.titre("Quiz 1 : horaire, durée et minutes")
q = Q["i1"]
nat = ["durée" if " dure " in c_ else ("horaire" if re.search(r" à \$\d+\$ h", c_) else None) for c_ in q["choix"]]
V.cle(q, [n_ == "durée" for n_ in nat])
V.ok(nat.count("horaire") == 3 and nombres(q["choix"][0])[0] == nombres(q["choix"][2])[-1],
     f"i1 : {nat} ; piège : le même nombre {nombres(q['choix'][0])[0]} dans un horaire")

q = Q["i2"]
V.vf(q, 3 * (60 // 4) == nombres(q["enonce"])[0])
V.ok(BA["i2_enonce"] == BA["i2_corrige"] == [[15] * 4] and sum(BA["i2_enonce"][0]) == 60, "i2 : l'heure en 4 quarts de 15 min ; 3 quarts = 45 min")

q = Q["i3"]
g3 = [duree(g_) for g_ in q["gauche"]]
d3 = [duree(d_) for d_ in q["droite"]]
app = [[g_ == d_ for d_ in d3] for g_ in g3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and [sum(b_) for b_ in BA["i3_corrige"]] == g3
     and [(t_, l_) for t_, l_, _x in FR["i3_enonce"]["inst"]] == [(0, "$0$"), (60, "$1$ h"), (120, "$2$ h")],
     f"i3 : {g3} minutes ; appariement unique ; barres du corrigé de même longueur ; règle 0, 1 h, 2 h")
V.ok(all(60 + int(re.search(r"\$(\d+)\$ min", g_)[1]) + 40 not in d3 for g_ in q["gauche"][2:]) and 150 not in d3,
     "i3 : le piège « 1 h = 100 min » (105, 150) ne figure pas parmi les réponses")

q = Q["i4"]
hd4, hf4 = [t_ for t_, _l, _x in FR["i4_enonce"]["inst"]]
dit4 = re.search(r"il dure (.*)\.", q["enonce"])[1]
V.vf(q, horaire(dit4) == hf4 - hd4)
V.ok(horaire(q["enonce"].split(" à ")[0]) == hd4 and horaire(q["enonce"].split(" à ")[1]) == hf4 and bonds("i4_corrige") == [(hd4, hf4)]
     and horaire(dit4) == hf4,
     f"i4 : de {hd4 // 60} h à {hf4 // 60} h {hf4 % 60} : {hf4 - hd4} min ; « {hf4 // 60} h {hf4 % 60} » est l'horaire de fin")

q = Q["i5"]
d5 = duree(re.search(r"dure (\$.*?min)\.", q["enonce"])[1])


def phrase_i5(t_):
    if "minutes." in t_:
        return nombres(t_)[0] == d5
    if "plus d'une heure et demie" in t_:
        return d5 > 90
    if "moins de $2$ heures" in t_:
        return d5 < 120
    if "moins d'une heure" in t_:
        return d5 < 60
    raise ValueError(t_)


V.cle(q, [phrase_i5(c_) for c_ in q["choix"]])
V.ok(BA["i5_corrige"] == [[60, d5 - 60]] and CA["i5_enonce"] == [r"durée : $1$ h $40$ min"] and nombres(q["choix"][2])[0] == 100 + d5 - 60,
     f"i5 : {d5} min ; phrases recalculées {[phrase_i5(c_) for c_ in q['choix']]} ; piège 140 = une heure comptée pour 100")

# ================================================================ quiz 2
V.titre("Quiz 2 : frise, fin, début et comparaison")
q = Q["j1"]
a6, b6 = [horaire(x_) for x_ in q["enonce"].split(",")[0].split(" à ")]
V.vf(q, b6 - a6 == nombres(q["enonce"])[-1])
V.ok([t_ for t_, _l, _x in FR["j1_enonce"]["inst"]] == [a6, b6] and bonds("j1_corrige") == [(a6 + 5 * k, a6 + 5 * k + 5) for k in range(4)] and b6 % 60 == 0,
     f"j1 : de {a6 // 60} h {a6 % 60} à {b6 // 60} h : 4 bonds de 5 min = {b6 - a6} min")

q = Q["j2"]
dep7 = horaire(q["enonce"])
du7 = nombres(q["enonce"].split("dure")[1])[0]
c7 = [horaire(c_) for c_ in q["choix"]]
V.cle(q, [c_ == dep7 + du7 for c_ in c7])
V.ok(c7[1:] == [dep7 - du7, dep7 + 60, dep7 + 20] and bonds("j2_corrige") == [(dep7, dep7 + du7)] and (dep7 + du7) // 60 == dep7 // 60,
     f"j2 : {dep7 // 60} h {dep7 % 60} + {du7} min = {(dep7 + du7) // 60} h {(dep7 + du7) % 60} ; pièges : recul, une heure, 20 min")

q = Q["j3"]
a8, b8 = [horaire(x_) for x_ in q["enonce"].split("de ")[-1].split(" à ")]
r8 = -(-a8 // 60) * 60
e8 = [nombres(e_) for e_ in q["etapes"]]
V.ok(e8 == [[r8 // 60], [a8 // 60, a8 % 60, r8 // 60, r8 - a8], [r8 // 60, b8 // 60, b8 % 60, b8 - r8], [b8 - a8]]
     and bonds("j3_corrige") == [(a8, r8), (r8, b8)] and [t_ for t_, _l, _x in FR["j3_enonce"]["inst"]] == [a8, b8],
     f"j3 : {r8 - a8} + {b8 - r8} = {b8 - a8} min ; étapes enchaînées, bonds du corrigé conformes")
V.ok(int("%d%02d" % divmod(b8, 60)) - int("%d%02d" % divmod(a8, 60)) == 75, "j3 : le piège des horaires soustraits donne 75")

q = Q["j4"]
d9a = duree(re.search(r"de (\$1\$ h \$\d+\$ min)", q["enonce"])[1])
d9b = nombres(q["enonce"])[-1]
V.vf(q, d9a > d9b)
V.ok(BA["j4_corrige"] == [[60, d9a - 60], [d9b]] and CA["j4_enonce"] == [r"$1$ h $15$ min", r"$90$ min"] and 100 + d9a - 60 > d9b,
     f"j4 : {d9a} min < {d9b} min ; lu « 115 » (piège des 100 minutes), on conclurait à tort")

q = Q["j5"]
du10 = nombres(q["enonce"])[0]
fin10 = horaire(q["enonce"].split("finit à")[1])
deb10 = fin10 - du10
V.saisies(q, sp.Integer(deb10 % 60))
V.ok(deb10 // 60 == 15 and q["refusees"] == [str((fin10 + du10) % 60), str(int("%d%02d" % divmod(fin10, 60)) - du10)[-2:], str(du10)]
     and bonds("j5_corrige") == [(fin10, fin10 // 60 * 60), (fin10 // 60 * 60, deb10)] and q["unite"] == "min",
     f"j5 : {fin10 // 60} h {fin10 % 60} − {du10} min = {deb10 // 60} h {deb10 % 60} ; pièges : avancer, horaires soustraits (15 h 70), la durée")

# ================================================================ données
V.titre("Données")
DON = ["Quelle phrase donne une durée", r"Trois quarts d'heure, c'est $45$ minutes", "Associer chaque durée à son nombre de minutes",
       r"Le cours de danse va de $17$ h à $17$ h $45$", r"Un film dure $1$ h $40$ min", r"De $10$ h $40$ à $11$ h",
       r"Un jeu commence à $14$ h $10$", r"la durée de $8$ h $50$ à $9$ h $25$", r"Une sieste de $1$ h $15$ min",
       r"Un spectacle dure $40$ min et finit à $16$ h $10$"]
DEJA = ["Un **horaire** dit **quand** : 8 h. Une **durée** dit **combien de temps** : 20 min.",
        "**1 h = 60 min.** Une heure, c’est quatre quarts d’heure de 15 minutes.", "Trois quarts d’heure : **45 min**.",
        "Du début, je fais un bond jusqu’à l’**heure ronde**, puis un bond jusqu’à la **fin**.",
        "De 13 h 45 à 14 h : 15 min. De 14 h à 14 h 20 : 20 min. J’ajoute : 15 + 20 = **35 min**.",
        "Un jeu commence à 11 h 10 et dure 20 min. J’avance de 20 min : il finit à **11 h 30**.",
        "Un spectacle d’une heure finit à 19 h. Je **recule** d’une heure : il a commencé à **18 h**.",
        "1 h 20 min, c’est 60 min et encore 20 min : **80 min**.",
        "Une heure ne vaut pas 100 minutes. Je ne soustrais jamais deux horaires comme deux nombres : je fais des bonds.",
        "Un film dure une heure et se termine à 17 h 30."]
controle_donnees(DON, DEJA, "10 exemples des sources : horaire et durée, 1 h = 60 min, trois quarts d'heure, la méthode des bonds, 13 h 45 → 14 h 20, le jeu de 11 h 10, le spectacle de 19 h, 1 h 20 min, le piège des 100 minutes, le film de 17 h 30")
controle_nombres()
interdits_enonces({"i1_enonce": ["40", "dure", "horaire"], "i2_enonce": ["45", "15", "60"], "i3_enonce": ["30", "60", "65", "110"],
                   "i4_enonce": ["min", "dure"], "i5_enonce": ["100", "140", "60"], "j1_enonce": ["20", "min"], "j2_enonce": ["40", "30"],
                   "j3_enonce": ["35", "10", "min"], "j4_enonce": ["75", "115", "<", ">"], "j5_enonce": ["30", "50", "70", "40"]})

# ================================================================ figures
fin_figures()
V.fin()
