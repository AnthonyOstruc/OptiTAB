# -*- coding: utf-8 -*-
r"""Vérifications du quiz « La proportionnalité » (CM1, notion 330).

Vérifications : chaque prix recalculé par la valeur d'une unité, appariement unique, contre-exemples
recalculés (part fixe, offre), conversions refaites, tableaux et barres des schémas relus, données différentes des sources.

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
# ---------------------------------------------------------------- outils propres au quiz 330
scan_relations(30)
TB = FM.TABLES
FO = FM.FORMES


def proportionnel(haut, bas):
    """Deux lignes de nombres : True si un même coefficient fait passer de chaque nombre du haut à celui du bas."""
    k_ = Fr(bas[0]) / Fr(haut[0])
    return all(Fr(b_) == k_ * Fr(h_) for h_, b_ in zip(haut, bas))


def lu(t_):
    return [valeur(x_) for x_ in t_]


def fr_nb(t_):
    """« 6,30 » -> Fraction."""
    return Fr(t_.replace(",", "."))


# ================================================================ quiz 1
V.titre("Quiz 1 : reconnaître et calculer")
q = Q["l1"]
h1, b1 = TB["l1_enonce"]
roues = 3 * int(h1[2])
V.cle(q, [valeur(c_) == roues for c_ in q["choix"]])
V.ok(h1 == ["1", "2", "5"] and b1[:2] == ["3", "6"] and b1[2] == "?" and proportionnel(h1[:2], b1[:2]) and int(nombres(q["enonce"])[0]) == 3,
     "l1 : tableau d'énoncé 1, 2, 5 tricycles / 3, 6, ? roues (3 roues par tricycle)")
V.ok(TB["l1_corrige"] == [h1, b1[:2] + [str(roues)]] and proportionnel(*TB["l1_corrige"]) and [valeur(c_) for c_ in q["choix"][1:]] == [6 + 3, 5 * 2, 5 + 3],
     f"l1 : corrigé {roues} roues (×5 sur les deux lignes) ; pièges 9 (+3 roues), 10 (2 roues), 8 (5 + 3)")

q = Q["l2"]
n2, p2, m2_, r2 = nombres(q["enonce"])
V.vf(q, Fr(p2, n2) * m2_ == r2)
V.ok(FO["l2_enonce"] == {"crayons": n2, "groupes": [n2]} and FO["l2_corrige"] == {"crayons": n2, "groupes": [m2_, n2 - m2_]} and m2_ * 2 == n2,
     f"l2 : {n2} crayons dessinés ; corrigé en 2 groupes de {m2_} (la moitié)")

q = Q["l3"]
n3, p3 = nombres(q["enonce"])
u3 = Fr(p3, n3)
gv = [nombres(g_)[0] for g_ in q["gauche"]]
dv = [nombres(d_)[0] for d_ in q["droite"]]
app = [[u3 * g_ == d_ for d_ in dv] for g_ in gv]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1,
     f"l3 : prix d'un ticket {u3} euro ; {gv} tickets -> {[u3 * g_ for g_ in gv]} euros, appariement unique")
L3 = FM.TABLEAUX["l3_corrige"]
V.ok([int(norm(l_[0])) for l_ in L3[2:]] == gv and all(val(formules(l_[2])[0].split(" = ")[-1]) == d_ for l_, d_ in zip(L3[2:], dv))
     and [l_[1] for l_ in L3[2:5]] == ["double", "moitié", "triple"] and [gv[0] / n3, gv[1] / n3, gv[2] / n3] == [2, .5, 3]
     and gv[3] == n3 + gv[1], "l3 : tableau du corrigé : double, moitié, triple et 4 + 2 tickets, prix recalculés")

q = Q["l4"]
n4, p4, m4_ = nombres(q["enonce"])[:3]
V.vf(q, Fr(p4, n4) * m4_ == 9)
V.ok(TB["l4_corrige"] == [[str(n4), str(m4_)], [str(p4), str(Fr(p4, n4) * m4_)]] and proportionnel(*TB["l4_corrige"]) and p4 + 5 == 9,
     f"l4 : {m4_} cartes = {Fr(p4, n4) * m4_} euros (×2), et non {p4} + 5 = 9")

q = Q["l5"]
carte, film = nombres(q["choix"][3])[:2]
prix_films = [carte + film * k_ for k_ in (1, 2)]
V.cle(q, [False, True, True, proportionnel([1, 2], prix_films), True])
V.ok(TB["l5_oeufs"] == [["1", "2", "3"], ["6", "12", "18"]] and proportionnel(*TB["l5_oeufs"])
     and TB["l5_cinema"] == [["1", "2"], [str(p_) for p_ in prix_films]] and not proportionnel(*TB["l5_cinema"]),
     f"l5 : œufs 6, 12, 18 proportionnels ; cinéma {prix_films} euros pour 1 et 2 films : pas le double")

# ================================================================ quiz 2
V.titre("Quiz 2 : contre-exemples et unités")
q = Q["m1"]
t1 = " ".join(textes(FIG["m1_enonce"]))
carte1, seance1 = nombres(t1)
prix1 = [carte1 + seance1 * k_ for k_ in (1, 2)]
V.vf(q, not proportionnel([1, 2], prix1))
B1 = FO["m1_corrige"]
V.ok([b_["parts"] for b_ in B1] == [[carte1, seance1], [carte1, seance1, seance1]] and all(b_["u"] == B1[0]["u"] for b_ in B1)
     and prix1 == [12, 16], f"m1 : barres à l'échelle {[b_['parts'] for b_ in B1]} ; {prix1} euros, et 12 × 2 = 24 ≠ 16")

q = Q["m2"]
n_r, long_r = nombres(q["enonce"])[:2]
couvrir = nombres(q["enonce"])[2] * 100
fois = Fr(couvrir, long_r)
V.cle(q, [nombres(c_)[0] == n_r * fois for c_ in q["choix"]])
V.ok(FO["m2_enonce"]["regles"] == n_r and FO["m2_corrige"]["regles"] == n_r * fois and FO["m2_corrige"]["groupes"] == fois
     and [nombres(c_)[0] for c_ in q["choix"][1:]] == [fois, n_r * 3, long_r // n_r],
     f"m2 : 3 m = {couvrir} cm = {fois} × {long_r} cm ; {n_r * fois} règles dessinées en {fois} groupes ; pièges {fois}, 9, 20")

q = Q["m3"]
g3, p3_, kg3 = nombres(q["enonce"])
f3 = Fr(kg3 * 1000, g3)
E3 = q["etapes"]
V.ok(E3[0].startswith("Nommer") and "même unité" in E3[1] and "combien de fois" in E3[2] and "même lien" in E3[3] and E3[4].startswith("Vérifier")
     and val(formules(E3[3])[0].split(" = ")[-1]) == p3_ * f3 and relation(formules(E3[2])[-1]) and val(formules(E3[2])[-1].split(" = ")[-1]) == kg3 * 1000,
     "m3 : étapes : grandeurs, conversion, coefficient, calcul, contrôle du sens")
B3 = FO["m3_corrige"]
V.ok([b_["parts"] for b_ in B3] == [[g3] * int(f3), [p3_] * int(f3)] and abs(B3[0]["u"] * g3 - B3[1]["u"] * p3_) < 1e-9
     and p3_ * f3 == 12 and f3 == 4, f"m3 : {kg3} kg = {kg3 * 1000} g = {f3} × {g3} g ; barres de {int(f3)} parts égales ; {p3_ * f3} euros")

q = Q["m5"]
f5 = formules(q["enonce"])
kg5, e5, g5 = fr_nb(f5[0].replace("{,}", ",")), fr_nb(f5[1].replace("{,}", ",")), int(f5[2])
k5 = kg5 * 1000 / g5
centimes = e5 * 100
rep5 = centimes / k5
V.saisies(q, sp.Integer(int(rep5)))
B5 = FO["m5_corrige"]
V.ok(k5 == 3 and [b_["parts"] for b_ in B5] == [[g5] * 3, [int(centimes / k5)] * 3] and centimes == 630
     and [fr_nb(r_) for r_ in q["refusees"]] == [centimes * k5, rep5 / 100, centimes] and "en centimes" in q["enonce"],
     f"m5 : {kg5} kg = {kg5 * 1000} g = {k5} × {g5} g ; {centimes} centimes ÷ 3 = {centimes / k5} ; refusées : ×3 (1 890), réponse en euros (2,1), prix entier (630)")

q = Q["m4"]
h4, b4 = TB["m4_enonce"]
V.vf(q, proportionnel(h4, b4))
V.ok(proportionnel(h4[:2], b4[:2]) and not proportionnel(h4, b4) and TB["m4_corrige"] == [h4, b4, [str(Fr(b4[0]) / Fr(h4[0]) * int(x_)) for x_ in h4]],
     "m4 : le double 1 -> 2 marche, mais 6 croissants coûtent 5 euros et non 6 : contre-exemple")

interdits_enonces({"l1_enonce": ["15"], "l2_enonce": ["3"], "m1_enonce": ["12", "16", "24"], "m2_enonce": ["15", "300"],
                   "m4_enonce": ["contre-exemple", "proportionnel"]})

# ================================================================ données
V.titre("Données")
DON = [r"tricycle", r"crayons", r"tickets de bus", r"cartes postales", r"boîtes de $6$ œufs", r"paires de chaussettes", r"escalade",
       r"règles plates", r"fraises", r"croissants", r"raisin", r"$6{,}30$"]
DEJA = [r"cahiers", r"étiquettes", r"baguettes", r"cerises", r"piscine", r"pommes", r"train miniature", r"petits pains", r"guirlande",
        r"1,80"]
controle_donnees(DON, DEJA, "cahiers, étiquettes, baguettes, cerises, piscine, pommes, train, petits pains, guirlande, 1,80 euro")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
