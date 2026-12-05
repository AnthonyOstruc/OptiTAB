# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Longueurs, masses, contenances et périmètres » (CM2, notion 301).

Chaque égalité est recalculée avec ses unités (mesures converties avant le calcul) ; plages de vraisemblance ;
tableau de conversion relu colonne par colonne ; masses converties et rangées ; lecture de la règle cassée ;
périmètres recalculés à partir des sommets, pointillé intérieur ; pièges et réponses refusées expliqués ; données
absentes du cours, des exercices et de la fiche ; jamais « brevet ».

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

# ---------------------------------------------------------------- égalités avec unités : chaque mesure est convertie
UNITES = {"mm": Fr(1, 1000), "cm": Fr(1, 100), "dm": Fr(1, 10), "m": Fr(1), "dam": Fr(10), "hm": Fr(100), "km": Fr(1000),
          "mg": Fr(1, 1000), "cg": Fr(1, 100), "dg": Fr(1, 10), "g": Fr(1), "dag": Fr(10), "hg": Fr(100), "kg": Fr(1000), "t": Fr(10 ** 6),
          "mL": Fr(1, 1000), "cL": Fr(1, 100), "dL": Fr(1, 10), "L": Fr(1), "daL": Fr(10), "hL": Fr(100)}
FAMILLE = {u_: ("m" if u_.endswith("m") else ("L" if u_.endswith("L") else "g")) for u_ in UNITES}
U_RE = re.compile(r"(\d+(?:\\,\d{3})*(?:\{,\}\d+)?)\\ \\text\{([^{}]*)\}")
_relation_sans_unite = relation


def relation(e_):
    """Si une formule mélange plusieurs unités (d'une même grandeur), chaque mesure est convertie avant le calcul."""
    us = {u_ for _, u_ in U_RE.findall(e_)}
    if len(us) > 1:
        if len({FAMILLE.get(u_, u_) for u_ in us}) > 1 or not us <= set(UNITES):
            return False
        e_ = U_RE.sub(lambda m_: r"(%s \times \frac{%d}{%d})" % (m_[1], UNITES[m_[2]].numerator, UNITES[m_[2]].denominator), e_)
    return _relation_sans_unite(e_)


def mesure(t_):
    r"""« $4{,}6\ \text{dm}$ » ou « $4{,}6$ dm » -> (valeur dans l'unité de base, famille)."""
    m_ = re.fullmatch(r"\$([\d{},\\]+)(?:\\ \\text\{(\w+)\}\$|\$ (\w+))", t_.strip())
    u_ = m_[2] or m_[3]
    return valeur("$" + m_[1] + "$") * UNITES[u_], FAMILLE[u_]


scan_relations(40)
V.ok(relation(r"4{,}6\ \text{m} = 460\ \text{cm}") and not relation(r"46\ \text{mm} = 46\ \text{cm}") and relation(r"25\ \text{cL} = 250\ \text{mL}"),
     "contrôle du contrôle : les égalités entre unités différentes sont converties (4,6 m = 460 cm juste, 46 mm = 46 cm faux)")

# ================================================================ quiz 1
V.titre("Quiz 1 : estimer et convertir")
PLAUSIBLE = {"vélo d'enfant": (Fr(5), Fr(20)), "trousse": (Fr(15, 100), Fr(30, 100))}   # kg ; m
q = Q["a1"]
v1, _ = mesure(formules(q["enonce"])[0].join("$$"))
lo, hi = PLAUSIBLE["vélo d'enfant"]
V.vf(q, lo * 1000 <= v1 <= hi * 1000)
V.ok(FM.BARRES["a1_corrige"] == 12 and textes(FIG["a1_corrige"]).count(r"$1\ \text{kg}$") == 12 and v1 == 12 * 1000,
     "a1 : 12 paquets de 1 kg dessinés, 12 kg ; 12 g et 12 t hors de la plage plausible")
V.ok(not lo * 1000 <= 12 <= hi * 1000 and not lo * 1000 <= 12 * 10 ** 6 <= hi * 1000, "a1 : 12 g et 12 t sont invraisemblables pour un vélo")

q = Q["a2"]
v2, _ = mesure(formules(q["enonce"])[0].join("$$"))
lo, hi = PLAUSIBLE["trousse"]
V.vf(q, lo <= v2 <= hi)
n7, r30, t21 = FM.BARRES["a2_corrige"]
V.ok(v2 == n7 * r30 * Fr(1, 100) and lo <= Fr(210, 1000) <= hi and t21 == 21 and Fr(210, 1000) == Fr(21, 100),
     "a2 : 210 cm = 7 règles de 30 cm (2,1 m) ; 210 mm = 21 cm, dans la plage d'une trousse")

q = Q["a3"]
G3 = [mesure(g_)[0] for g_ in q["gauche"]]
D3 = [mesure(d_)[0] for d_ in q["droite"]]
app = [[g_ == d_ for d_ in D3] for g_ in G3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and len(set(G3)) == 4, "a3 : conversions recalculées, appariement unique")
rangs, L3, coupe = FM.CONV["a3_corrige"]
ic = rangs.index(coupe)
ok3 = []
for e_, ch_, lec_ in L3:
    lu = sum(int(c_) * Fr(10) ** (ic - j_) for j_, c_ in enumerate(ch_) if c_)
    v_, _ = mesure(e_)
    unite = e_.split()[-1]
    pos = [j_ for j_, c_ in enumerate(ch_) if c_]
    entier_ = re.sub(r"\D", "", e_.split("{,}")[0])
    ok3.append(lu == v_ * 100 and valeur(lec_) == lu and rangs[pos[0] + len(entier_) - 1] == unite)
V.ok(all(ok3) and [valeur(l_) for _, _, l_ in L3] == [d_ * 100 for d_ in D3],
     "a3 : tableau relu (chiffre des unités dans la colonne de l'unité, lecture jusqu'aux cm = résultat associé)")

q = Q["a4"]
v4 = [mesure(e_)[0] for e_ in q["etapes"]]
V.ok(all(a_ < b_ for a_, b_ in zip(v4, v4[1:])), "a4 : 870 < 910 < 970 < 1 020 < 1 100 g : ordre strict, donc unique")
T4 = FM.TABLEAUX["a4_corrige"]
V.ok([mesure(l_[0])[0] for l_ in T4[1:]] == v4 and all(valeur(l_[2]) == mesure(l_[0])[0] for l_ in T4[1:])
     and all(l_[1] == "déjà en g" or valeur(l_[1]) == valeur(l_[2]) for l_ in T4[1:]),
     "a4 : tableau relu (chaque calcul donne la masse en grammes, lignes dans l'ordre)")

q = Q["a5"]
f5 = [mesure(f_.join("$$"))[0] for f_ in formules(q["enonce"])]
reste = f5[0] - f5[1] - f5[2]
V.saisies(q, sp.Integer(reste * 1000))
V.ok([int(r_) for r_ in q["refusees"]] == [900 - 25 - 160, 900 - 250, int(reste * 100)],
     "a5 : refusées = 25 cL lus comme 25 mL (715), gobelet oublié (650), réponse en cL (49)")
V.ok(FM.BARRES["a5_corrige"] == [(250, "verre"), (160, "gobelet"), (490, "reste")] and 250 + 160 + 490 == 900,
     "a5 : barre relue (250 + 160 + 490 = 900 mL)")

# ================================================================ quiz 2
V.titre("Quiz 2 : règle, périmètre et problèmes")
q = Q["b1"]
bord, bout, deb, fin = FM.REGLES["b1_corrige"]
V.cle(q, [mesure(c_)[0] * 1000 == fin - deb for c_ in q["choix"]])
V.ok([mesure(c_)[0] * 1000 for c_ in q["choix"][1:]] == [fin, fin + deb, fin - 30] and 27 < bord < 29 < 30 < deb < fin < bout
     and FM.REGLES["b1_enonce"] == FM.REGLES["b1_corrige"],
     "b1 : pièges = fin seule (81), somme (115), depuis le bord cassé (81 − 30) ; règle cassée avant la graduation 3")

q = Q["b2"]
(L2, l2), c2 = FM.CONTOURS["b2_corrige"]["rectangle"], FM.CONTOURS["b2_corrige"]["carre"]
V.vf(q, 2 * L2 + 2 * l2 == 4 * c2)
V.ok(nombres(q["enonce"]) == [L2, l2, c2], "b2 : dimensions de la figure = celles de l'énoncé (11, 5 ; 8)")


def cotes(S_):
    return [abs(S_[(i_ + 1) % len(S_)][0] - S_[i_][0]) + abs(S_[(i_ + 1) % len(S_)][1] - S_[i_][1]) for i_ in range(len(S_))]


def sur_bord(p_, S_):
    for i_ in range(len(S_)):
        (x1, y1), (x2, y2) = S_[i_], S_[(i_ + 1) % len(S_)]
        if min(x1, x2) <= p_[0] <= max(x1, x2) and min(y1, y2) <= p_[1] <= max(y1, y2) and (x1 == x2 == p_[0] or y1 == y2 == p_[1]):
            return True
    return False


q = Q["b3"]
C3 = FM.CONTOURS["b3_corrige"]
S3, (pa, pb) = C3["sommets"], C3["pointille"]
per = sum(cotes(S3))
lp = abs(pb[0] - pa[0]) + abs(pb[1] - pa[1])
milieu_p = (Fr(pa[0] + pb[0], 2), Fr(pa[1] + pb[1], 2))
V.ok(all(S3[i_][0] == S3[(i_ + 1) % 6][0] or S3[i_][1] == S3[(i_ + 1) % 6][1] for i_ in range(6)) and sur_bord(pa, S3) and sur_bord(pb, S3)
     and not sur_bord(milieu_p, S3) and FM.CONTOURS["b3_enonce"] == C3, "b3 : figure en L relue (côtés horizontaux ou verticaux, pointillé intérieur d'un bord à l'autre)")
V.cle(q, [nombres(q["choix"][0])[0] == per, sur_bord(milieu_p, S3), len(S3) == 6, nombres(q["choix"][3])[0] == per,
          sum(nombres(q["choix"][4])) == per and len(nombres(q["choix"][4])) == len(S3)])
V.ok(per == 34 and per + lp == 39 and nombres(q["choix"][4]) == cotes(S3) and 2 * (11 + 6) == per,
     "b3 : périmètre 34 cm (= 2 × (11 + 6)), piège 39 cm avec le pointillé ; le calcul suit les côtés dans l'ordre")
et3 = [nombres(t_)[0] for t_ in textes(FIG["b3_enonce"]) if "cm" in t_]
V.ok(sorted(et3) == sorted(cotes(S3) + [lp]), "b3 : les étiquettes de l'énoncé sont les six côtés et le pointillé")

q = Q["b4"]
C4 = FM.CONTOURS["b4_corrige"]
(L4, l4), (p0, p1) = C4["rectangle"], C4["portillon"]
V.vf(q, 2 * L4 + 2 * l4 - (p1 - p0) == 50)
V.ok(2 * L4 + 2 * l4 == 50 and p1 - p0 == 2 and 0 < p0 < p1 < L4 and nombres(q["enonce"])[:3] == [L4, l4, 2],
     "b4 : périmètre 50 m, portillon de 2 m sur un côté, 48 m de grillage")

q = Q["b5"]
tot, por, n5, util, r5 = FM.CHAINES["b5_corrige"]
V.saisies(q, sp.Integer(tot // por))
V.ok([int(r_) for r_ in q["refusees"]] == [n5 + 1, 300 // por, util] and (n5 + 1) * por > tot >= util and r5 == tot - util < por,
     "b5 : refusées = portion incomplète comptée (43), 3 kg pris pour 300 g (4), grammes utilisés (2 940) ; reste 60 g < 70 g")
V.ok(mesure(formules(q["enonce"])[0].join("$$"))[0] == tot and mesure(formules(q["enonce"])[1].join("$$"))[0] == por,
     "b5 : 3 kg = 3 000 g et portions de 70 g relus dans l'énoncé")

interdits_enonces({"b1_enonce": ["47", "34", "81", "51"], "b3_enonce": ["34", "39"]})

# ================================================================ données
V.titre("Données")
DON = [r"vélo d'enfant", r"trousse", r"$4{,}6\ \text{dm}$", r"$8{,}7\ \text{hg}$", r"carafe", r"gobelet", r"règle est cassée",
       r"$11\ \text{cm}$ sur $5\ \text{cm}$", r"portillon", r"de riz"]
DEJA = [r"crayon", r"pomme", r"couloir", r"sangle", r"citerne", r"ruban", r"caisse", r"jardin", r"$57-12=45$"]
controle_donnees(DON, DEJA, "crayon, pomme, couloir, sangle, citerne, ruban, caisse, jardin, 57 − 12 = 45")
DECI = r"(?<![\d{},])\d+(?:\{,\}|,)\d+(?![\d{])"
src_dec = {norm(d_).replace("{,}", ",").replace(",", "{,}") for d_ in re.findall(DECI, tout)}
en_dec = {norm(d_).replace("{,}", ",").replace(",", "{,}") for d_ in re.findall(DECI, enonces)}
pris = sorted(en_dec & src_dec)
V.ok(not pris, f"aucun des {len(en_dec)} décimaux des énoncés n'est écrit dans le cours, les exercices ou la fiche {pris}")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
