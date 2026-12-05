# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Les grands nombres entiers » (CM2, notion 291).

Chaque nombre est relu en lettres par un lecteur de nombres (orthographe du cours : cent, vingt, mille, millions),
chaque décomposition et chaque échange sont recalculés, les comparaisons, rangements, encadrements et graduations
sont refaits ; les distracteurs et les réponses refusées sont expliqués par l'erreur qu'ils représentent ;
appariement unique ; chiffres des tableaux de numération et points des graduations relus sur les figures ;
données absentes du cours, des exercices et de la fiche ; figures d'énoncé sans la réponse ; jamais « brevet ».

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


# ================================================================ nombres en lettres (orthographe traditionnelle, traits d'union sous cent)
_UN = ["zéro", "un", "deux", "trois", "quatre", "cinq", "six", "sept", "huit", "neuf", "dix", "onze", "douze", "treize", "quatorze",
       "quinze", "seize", "dix-sept", "dix-huit", "dix-neuf"]
_DIZ = {2: "vingt", 3: "trente", 4: "quarante", 5: "cinquante", 6: "soixante"}


def _l99(n):
    if n < 20:
        return _UN[n]
    d, u = divmod(n, 10)
    if d == 7:
        return "soixante et onze" if u == 1 else "soixante-" + _UN[10 + u]
    if d == 9:
        return "quatre-vingt-" + _UN[10 + u]
    if d == 8:
        return "quatre-vingts" if u == 0 else "quatre-vingt-" + _UN[u]
    return _DIZ[d] + ("" if u == 0 else " et un" if u == 1 else "-" + _UN[u])


def l999(n, fin=True):
    """Nombre de 1 à 999 ; fin = False devant « mille » (cent et vingt restent sans s)."""
    c, r = divmod(n, 100)
    p = []
    if c:
        p.append(("" if c == 1 else _UN[c] + " ") + ("cents" if c > 1 and r == 0 and fin else "cent"))
    if r:
        w_ = _l99(r)
        p.append(w_[:-1] if (w_ == "quatre-vingts" and not fin) else w_)
    return " ".join(p)


def lettres(n):
    """Entier de 0 à 999 999 999 écrit en lettres."""
    if n == 0:
        return "zéro"
    m, reste = divmod(n, 10 ** 6)
    k, u = divmod(reste, 1000)
    p = []
    if m:
        p.append(l999(m) + (" million" if m == 1 else " millions"))
    if k:
        p.append("mille" if k == 1 else l999(k, False) + " mille")
    if u:
        p.append(l999(u))
    return " ".join(p)


def classes_lettres(n):
    """Lecture classe par classe : [millions, milliers, unités simples] ('' si la classe est vide)."""
    m, reste = divmod(n, 10 ** 6)
    k, u = divmod(reste, 1000)
    return [(l999(m) + (" million" if m == 1 else " millions")) if m else "", ("mille" if k == 1 else l999(k, False) + " mille") if k else "",
            l999(u) if u else ""]


def entier(t_):
    r"""« $58\,213\,964$ » ou « 58 213 » -> 58213964."""
    return int(re.sub(r"[^\d]", "", norm(t_)))


V.titre("Contrôle de l'écriture en lettres")
V.ok(lettres(80) == "quatre-vingts" and lettres(80000) == "quatre-vingt mille" and lettres(200) == "deux cents" and lettres(203) == "deux cent trois"
     and lettres(200000) == "deux cent mille" and lettres(80000000) == "quatre-vingts millions" and lettres(71) == "soixante et onze"
     and lettres(24306081) == "vingt-quatre millions trois cent six mille quatre-vingt-un" and lettres(9000052) == "neuf millions cinquante-deux",
     "le lecteur de nombres retrouve les exemples et les règles du cours (cent, vingt, mille, millions)")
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


NU = FM.NUMERATIONS

# ================================================================ égalités des corrigés et des schémas
V.titre("Égalités et inégalités écrites")
fausses, n_rel = [], 0
AFFIRMATIONS = {c_.strip("$") for q_ in V.QUESTIONS if q_["type"] == "multi" for c_ in q_["choix"]}
for q_ in V.QUESTIONS:
    for e_ in formules(q_["explication"].split("::: attention")[0]):
        r_ = relation(e_)
        if r_ is not None:
            n_rel += 1
            if not r_:
                fausses.append((q_["id"], e_))
for nom_, code_ in FIG.items():
    for t_ in textes(code_):
        for e_ in formules(t_):
            r_ = None if e_ in AFFIRMATIONS else relation(e_)
            if r_ is not None:
                n_rel += 1
                if not r_:
                    fausses.append((nom_, e_))
V.ok(not fausses and n_rel >= 30, f"les {n_rel} égalités et inégalités des corrigés et des schémas sont justes {fausses}")

# ================================================================ quiz 1
V.titre("Quiz 1 : lire, écrire, décomposer")
q = Q["c1"]
mots = guillemets(q["enonce"])[0]
V.ok(lettres(FM.C1) == mots, f"c1 : « {mots} » = {FM.C1} (relu en lettres)")
V.cle(q, [entier(c_) == FM.C1 for c_ in q["choix"]])
V.ok(sorted(entier(c_) for c_ in q["choix"]) == sorted([FM.C1, 3400017, 30417, 30400170]) and lettres(30417) == "trente mille quatre cent dix-sept",
     "c1 : distracteurs = zéro des millions oublié, classes collées (30 417), dix-sept décalé d'un rang")
V.ok(NU["c1_enonce"] == [""] and NU["c1_corrige"] == [str(FM.C1)]
     and [t_.replace("\\\\", " ") for t_ in FM.LECTURES["c1_corrige"]] == classes_lettres(FM.C1),
     "c1 : tableau vide dans l'énoncé ; chiffres et lecture de chaque classe justes dans le corrigé")

q = Q["c2"]
n2 = entier(formules(q["enonce"])[0])
V.vf(q, lettres(n2) == guillemets(q["enonce"])[0])
V.ok(n2 == FM.C2 and NU["c2_enonce"] == NU["c2_corrige"] == [str(FM.C2)]
     and [t_.replace("\\\\", " ") for t_ in FM.LECTURES["c2_corrige"]] == classes_lettres(FM.C2),
     "c2 : nombre de l'énoncé = tableau ; lecture de chaque classe juste dans le corrigé")

q = Q["c3"]
V.saisies(q, sp.Integer(FM.C3 // 1000))
V.ok([int(r_) for r_ in q["refusees"]] == [FM.C3 // 1000 % 10, FM.C3 // 1000 % 1000, FM.C3 // 10 ** 6, FM.C3 % 1000]
     and entier(formules(q["enonce"])[0]) == FM.C3, "c3 : refusées = chiffre des milliers, classe des milliers, nombre de millions, unités simples")
V.ok(NU["c3_enonce"] == NU["c3_corrige"] == [str(FM.C3)] and "cache=3" not in FIG["c3_enonce"] and "otMuted!30" in FIG["c3_corrige"],
     "c3 : même nombre dans l'énoncé et le corrigé ; les trois derniers chiffres cachés dans le corrigé seulement")

q = Q["c4"]
m4, k4, u4 = FM.C4
tot4 = m4 * 10 ** 6 + k4 * 1000 + u4
V.vf(q, tot4 == 51030026)
V.ok(tot4 == 6030026 and int(f"{m4}{k4}{u4:03d}") == 51030026 and NU["c4_corrige"] == [str(m4 * 10 ** 6), str(k4 * 1000), str(u4), str(tot4)],
     "c4 : 6 030 026 ; le nombre de Léonie colle les morceaux (5 | 1030 | 026) ; tableau du corrigé = addition juste")

q = Q["c5"]
app = [[val(g_.strip("$")) == entier(d_) for d_ in q["droite"]] for g_ in q["gauche"]]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, "c5 : décompositions recalculées, appariement unique")
V.ok([entier(d_) for d_ in q["droite"]] == FM.C5 and NU["c5_corrige"] == [str(n_) for n_ in FM.C5]
     and len({re.sub("0", "", str(n_)) for n_ in FM.C5}) == 1, "c5 : mêmes chiffres non nuls 8, 3, 7 partout : seuls les rangs distinguent les nombres")

# ================================================================ quiz 2
V.titre("Quiz 2 : comparer, encadrer, graduer")
q = Q["d1"]
V.cle(q, [entier(c_) == max(FM.D1) for c_ in q["choix"]])
V.ok(sorted(entier(c_) for c_ in q["choix"]) == sorted(FM.D1) and [entier(e_) for e_ in formules(q["enonce"])] == FM.D1 == [int(x_) for x_ in NU["d1_corrige"]],
     "d1 : choix = nombres de l'énoncé = lignes du tableau")
s1_, s2_ = str(sorted(FM.D1)[-1]), str(sorted(FM.D1)[-2])
V.ok(len(str(min(FM.D1))) == 6 and str(min(FM.D1))[:2] == "79" and next(i_ for i_, (a_, b_) in enumerate(zip(s1_, s2_)) if a_ != b_) == 3,
     "d1 : le piège 798 500 (moins de chiffres) ; les deux plus grands se départagent aux milliers (colonne encadrée)")

q = Q["d2"]
a2_, b2_ = FM.D2_SACHA
bi = FM.D2 // 100000 * 100000
V.vf(q, (a2_, b2_) == (bi, bi + 100000))
V.ok(a2_ < FM.D2 < b2_ and (a2_, b2_) == (FM.D2 // 10 ** 6 * 10 ** 6, FM.D2 // 10 ** 6 * 10 ** 6 + 10 ** 6) and [entier(e_) for e_ in formules(q["enonce"])[0].split("<")] == [a2_, FM.D2, b2_]
     and NU["d2_corrige"] == [str(bi), str(FM.D2), str(bi + 100000)], "d2 : l'encadrement de Sacha est juste, mais au million ; bornes à la centaine de mille recalculées")

q = Q["d3"]
vals = [entier(e_) for e_ in q["etapes"]]
V.ok(vals == sorted(vals) and len(set(vals)) == 4 and sorted(vals) == sorted(FM.D3.values()), "d3 : étapes dans l'ordre croissant, nombres du tableau")
V.ok(sorted(FM.D3.values(), key=lambda v_: str(v_)) != vals and NU["d3_corrige"] == [str(v_) for v_ in vals]
     and FM.TABLEAUX["d3_enonce"][1:] == [[k_, "$%s$" % FM.nbl(v_)] for k_, v_ in FM.D3.items()],
     "d3 : ranger d'après le premier chiffre serait faux (piège) ; tableau de l'énoncé et tableau rangé du corrigé")

q = Q["d4"]
a4_, b4_ = FM.D4
V.vf(q, b4_ - a4_ - 1 == 1)
V.ok([entier(e_) for e_ in formules(q["enonce"])] == [a4_, b4_] and FM.GRADUEES["d4_corrige"]["n"] == 2, "d4 : bornes de l'énoncé ; trois entiers consécutifs sur la graduation")

q = Q["d5"]
(ka, va), (kb, vb) = FM.D5["a"], FM.D5["b"]
pas = Fr(vb - va, kb - ka)
E5, F5 = va + FM.D5["E"] * pas, va + FM.D5["F"] * pas
ver5 = [pas == 250000, pas == 200000, E5 == 14500000, F5 == 15600000, vb + pas == 15250000]
V.cle(q, ver5)
V.ok(Fr(vb - va, kb - ka + 1) == 200000 and vb + (FM.D5["F"] - kb) * Fr(vb - va, kb - ka + 1) == 15600000 and F5 == 15750000,
     "d5 : 200 000 et 15 600 000 = erreur « on divise par le nombre de traits » ; F repère 15 750 000")
G5 = FM.GRADUEES
V.ok(G5["d5_enonce"]["points"] == G5["d5_corrige"]["points"] == {FM.D5["E"]: "E", FM.D5["F"]: "F"}
     and G5["d5_enonce"]["bas"] == {ka: "$%s$" % FM.nbl(va), kb: "$%s$" % FM.nbl(vb)}, "d5 : points E et F et nombres connus identiques dans l'énoncé et le corrigé")

# ================================================================ données
V.titre("Données")
DON = [r"Léonie", r"Sacha", r"vidéos", r"stades", r"trente millions quatre cent mille dix-sept", r"$607\,040\,009$", r"$58\,213\,964$",
       r"$1\,030$ milliers", r"$4\,926\,000$", r"$998\,700$", r"$4\,999\,999$", r"$15\,250\,000$", r"$7\,098\,050$"]
DEJA = [r"Adam", r"imprimerie", r"brochures", r"compteur", r"$406\,072\,018$", r"$24\,306\,081$", r"$8\,246\,315$", r"$1\,008$ milliers",
        r"$7\,802\,540$", r"neuf millions cinquante-deux"]
controle_donnees(DON, DEJA, "Adam, imprimerie, brochures, compteur, 406 072 018, 24 306 081, 8 246 315, 1 008 milliers, 7 802 540, 9 000 052")
controle_nombres()

# ================================================================ figures
fin_figures()
INTERDITS = {"c1_enonce": ["3", "4", "1", "7"], "c2_enonce": ["six", "quarante", "neuf"], "c3_enonce": ["58213", "milliers $", "cache"],
             "c4_enonce": ["6", "6\\,030\\,026"], "d3_enonce": ["croissant", "<"], "d5_enonce": ["250", "14\\,500\\,000", "15\\,750\\,000"]}


def present(code, i_):
    tx = " ".join(textes(code))
    if re.fullmatch(r"\d+", i_):
        return i_ in re.findall(r"\d+", tx)
    return i_ in tx


trouves = [(n_, i_) for n_, l_ in INTERDITS.items() for i_ in l_ if present(FIG[n_], i_)]
V.ok(not trouves and sorted(INTERDITS) == sorted(n_ for n_ in FIG if n_.endswith("_enonce")),
     f"énoncés : aucun résultat demandé écrit dans les schémas {sorted(set(trouves))}")
V.fin()
