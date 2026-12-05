# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Les angles » (CM2, notion 303).

Ouvertures des figures recalculées par les coordonnées de leurs côtés ; sommet = lettre du milieu ; ordre
strict des angles ; angle des aiguilles ; angles du triangle (somme 180°) ; sommes, doubles et moitiés en
degrés recalculés ; appariement unique ; pièges expliqués ; données absentes des sources.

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

# ---------------------------------------------------------------- degrés : « 60^\circ » est lu comme 60
_relation_sans_degres = relation


def relation(e_):
    return _relation_sans_degres(e_.replace("^{" + BS + "circ}", "").replace("^" + BS + "circ", ""))


def ouv(o, p, q):
    """Ouverture (degrés) de l'angle de sommet o, de [op) à [oq), recalculée par les coordonnées."""
    a = math.degrees(math.atan2(q[1] - o[1], q[0] - o[0]) - math.atan2(p[1] - o[1], p[0] - o[0])) % 360
    return min(a, 360 - a)


def sommet(nom_):
    r"""« \widehat{TRS} » -> lettre du milieu, ensemble des lettres."""
    l_ = re.search(r"widehat\{(\w)(\w)(\w)\}", nom_)
    return l_[2], {l_[1], l_[2], l_[3]}


def degres(t_):
    return int(re.search(r"(\d+)\^", t_)[1])


AG = FM.ANG
scan_relations(12)

# ================================================================ quiz 1
V.titre("Quiz 1 : nommer et classer")
q = Q["e1"]
A1 = AG["e1_corrige"]
pts = A1["points"]
V.cle(q, [sommet(c_)[0] == A1["sommet"] and sommet(c_)[1] == set(pts) for c_ in q["choix"]])
V.ok(abs(ouv(pts["R"], pts["T"], pts["S"]) - 55) < 1e-6 and AG["e1_enonce"] == A1 and [sommet(c_)[0] for c_ in q["choix"][1:]] == ["T", "S", "T"],
     "e1 : sommet R relu sur la figure (côtés vers T et S) ; pièges = sommet T ou S")

q = Q["e2"]
n1, n2 = re.findall(r"\\widehat\{\w+\}", q["enonce"])
V.vf(q, sommet(n1) == sommet(n2))
V.ok(AG["e2_corrige"]["sommet"] == "L" and sommet(n1)[0] == "L" and sommet(r"\widehat{LKM}")[0] == "K", "e2 : même sommet L, mêmes côtés ; LKM aurait pour sommet K")

q = Q["e3"]
A3 = AG["e3_corrige"]
vals = {n_: ouv(o_, p_, q_) for n_, (o_, p_, q_, _) in A3.items()}
lu = [re.sub(r"\W", "", e_) for e_ in q["etapes"]]
V.ok(all(abs(vals[n_] - v_) < 1e-6 for n_, (_, _, _, v_) in A3.items()) and AG["e3_enonce"].keys() == A3.keys(),
     "e3 : ouvertures recalculées par les coordonnées des côtés (énoncé = corrigé)")
V.ok(lu == sorted(vals, key=vals.get) and all(vals[a_] + 20 <= vals[b_] for a_, b_ in zip(lu, lu[1:])),
     "e3 : ordre B, E, C, A, D strict, au moins 20° d'écart entre deux angles voisins (lisible à l'œil)")
lg = {n_: math.dist(o_, p_) for n_, (o_, p_, q_, _) in A3.items()}
V.ok(max(lg, key=lg.get) == "B" == lu[0] and [n_ for n_ in lu if vals[n_] < 90 - 1e-6] == ["B", "E"] and [n_ for n_ in lu if vals[n_] > 90 + 1e-6] == ["A", "D"]
     and abs(vals["C"] - 90) < 1e-6, "e3 : B a les côtés les plus longs et la plus petite ouverture ; B, E aigus ; C droit ; A, D obtus")

q = Q["e4"]
A4 = AG["e4_corrige"]
a_aig = (A4["heures"] - A4["minutes"]) % 360
V.vf(q, 90 < min(a_aig, 360 - a_aig) < 180)
V.ok(A4["minutes"] == 90 and A4["heures"] == 90 + (12 - 10) * 30 and a_aig == 60 and A4["neuf"] - A4["minutes"] == 90,
     "e4 : à 10 h, petite aiguille à 2 heures du 12 (60°) ; de 12 à 9 : 90°")

q = Q["e5"]
Ta, Tb, Tc = AG["e5_corrige"]["triangle"]
angs = [ouv(Ta, Tb, Tc), ouv(Tb, Tc, Ta), ouv(Tc, Ta, Tb)]
ob = max(angs)
autres = sorted(angs)[:2]
V.ok(abs(sum(angs) - 180) < 1e-6 and ob > 90 and all(a_ < 90 for a_ in autres), f"e5 : triangle dessiné : angles {[round(a_) for a_ in angs]}, un obtus, deux aigus")
V.cle(q, [all(a_ < 90 for a_ in autres), ob + 90 < 180, ob + 90 <= 180, ob > 90, ob > 90])

# ================================================================ quiz 2
V.titre("Quiz 2 : comparer, reproduire, additionner, partager")
q = Q["f1"]
F1 = AG["f1_corrige"]
oa, ob_ = ouv(*F1["A"]), ouv(*F1["B"])
V.vf(q, oa > ob_ + 1e-9)
V.ok(abs(oa - 50) < 1e-6 and abs(ob_ - 50) < 1e-6 and math.dist(F1["A"][0], F1["A"][1]) > math.dist(F1["B"][0], F1["B"][1]) and AG["f1_enonce"] == F1,
     "f1 : A et B ouverts de 50° tous les deux, côtés de A plus longs")

q = Q["f2"]
gab = degres(q["enonce"])
G2 = [2 * gab, 3 * gab, Fr(90, 2), 90 + gab]
D2 = [degres(d_) for d_ in q["droite"]]
app = [[g_ == d_ for d_ in D2] for g_ in G2]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, "f2 : mesures recalculées (60, 90, 45, 120), appariement unique")
T2 = FM.TABLEAUX["f2_corrige"]
V.ok([valeur(l_[1]) for l_ in T2[1:]] == G2 and [degres(l_[2]) for l_ in T2[1:]] == G2 and AG["f2_corrige"] == {"gabarit": gab, "reports": 3},
     "f2 : tableau relu ; la figure montre 3 reports de 30° qui font un angle droit")

q = Q["f3"]
F3 = AG["f3_corrige"]
V.ok(abs(ouv(*F3["modele"]) - ouv(*F3["copie"])) < 1e-6 and [e_.split()[0] for e_ in q["etapes"]] == ["Décalquer", "Poser", "Placer", "Marquer", "Tracer"],
     "f3 : la copie en O a la même ouverture que le modèle (55°) ; étapes : décalquer, poser, placer, marquer, tracer")

q = Q["f4"]
F4 = AG["f4_corrige"]
tot = ouv(*F4["angle"])
O4, M4 = F4["pli"]
V.vf(q, tot / 2 < 90)
V.ok(abs(tot - degres(q["enonce"])) < 1e-6 and abs(ouv(O4, F4["angle"][1], M4) - tot / 2) < 1e-6 and abs(ouv(O4, M4, F4["angle"][2]) - tot / 2) < 1e-6,
     "f4 : angle de 150° dessiné, le pli le partage en 75° + 75°")

q = Q["f5"]
parts = AG["f5_corrige"]["parts"]
V.saisies(q, sp.Integer(sum(parts)))
V.ok(parts == [90, degres(q["enonce"]), degres(q["enonce"])] and [int(r_) for r_ in q["refusees"]] == [90 + parts[1], parts[1] + parts[2]],
     "f5 : un droit et deux reports de 20° ; refusées = un seul report (110), droit oublié (40)")

interdits_enonces({"e1_enonce": ["widehat", "sommet"], "e3_enonce": ["aigu", "obtus", "droit"], "f1_enonce": ["50", "même"]})

# ================================================================ données
V.titre("Données")
DON = [r"$\widehat{TRS}$", r"$\widehat{KLM}$", r"$10\ \text{h}$",r"$150^\circ$", r"$20^\circ$", r"$30^\circ$. Associer"]
DEJA = [r"$\widehat{MON}$", r"$\widehat{ABC}$", r"$135^\circ$", r"enseigne", r"$3$ h"]
controle_donnees(DON, DEJA, "MON, ABC, 135°, enseigne, 3 h")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
