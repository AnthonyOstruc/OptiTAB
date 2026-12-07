# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Reconnaître des fractions égales » (CE2, notion 352).

chaque bande relue part par part (parts égales, nombre de parts et de parts coloriées) ; chaque recoupage
et chaque regroupement refait ; chaque égalité de fractions recalculée ; pièges recalculés : parts inégales, partie
blanche, numérateur gardé, seules les parts coloriées coupées.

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
# ---------------------------------------------------------------- outils propres au quiz 352
scan_relations(35)
BD = FM.BANDES
PA = FM.PARTS
GR = FM.GROUPES
NOMS = {2: "moitié", 3: "tiers", 4: "quart", 5: "cinquième", 6: "sixième", 8: "huitième", 10: "dixième", 12: "douzième"}


def fr2(t_):
    r"""Fractions \dfrac{a}{b} d'un texte, dans l'ordre : [(a, b), …]."""
    return [(int(a_), int(b_)) for a_, b_ in re.findall(r"\\dfrac\{(\d+)\}\{(\d+)\}", t_)]


def lue(b_):
    """(parts coloriées, parts) d'une bande à parts égales ; les parts coloriées sont les premières."""
    n_, cs, _L = b_
    assert sorted(cs) == list(range(len(cs))), "parts coloriées non contiguës"
    return len(cs), n_


def egales(largeurs):
    return max(largeurs) - min(largeurs) < 1e-3


def meme_longueur(nom):
    return len({b_[2] for b_ in BD[nom]}) == 1


def etiquettes(nom):
    return fr2(" ".join(textes(FIG[nom])))


# ================================================================ quiz 1
IDS_AD = ['u1']

# ---------------------------------------------------------------- aucun choix nommé A, B, C ou D (lettres des boutons du site)
_LETTRE_AD = re.compile(r"(?<![\w'’\\°])[A-D](?![\w'’])")


def _lettres_ad(t_):
    return _LETTRE_AD.findall(re.sub(r"\\(?:text\w*|mathrm|mathbf|widehat|overrightarrow)\b", " ", t_.replace("$", " ")))


def _textes_ad(code):
    """Textes des nœuds TikZ « ... at (x,y) {texte}; » d'une figure."""
    return re.findall(r"\] at \([^()]*\) \{(.*)\};", code)


V.ok(not any(_lettres_ad(c_) for q_ in V.QUESTIONS if q_["type"] in ("qcm", "associer")
             for c_ in q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", [])),
     "qcm et associer : aucun choix ne contient une lettre A, B, C ou D seule (le site donne déjà ces lettres aux boutons)")
for _id in IDS_AD:
    V.ok(not any(_lettres_ad(t_) for t_ in [Q[_id]["enonce"], Q[_id]["explication"]] + _textes_ad(FIG.get(_id + "_enonce", "")) + _textes_ad(FIG.get(_id + "_corrige", ""))),
         f"{_id} : aucun point ni objet nommé A, B, C ou D, ni dans l'énoncé, ni dans le corrigé, ni dans les figures")

V.titre("Quiz 1 : lire et recouper")
q = Q["u1"]
cible = fr2(q["enonce"])[0]
larg_A, col_A = PA["u1_enonce"][0]
LU1 = {"E": None, **dict(zip("FGH", BD["u1_enonce"]))}


def montre(lettre):
    if lettre == "E":
        return egales(larg_A) and (len(col_A), len(larg_A)) == cible
    return lue(LU1[lettre]) == cible


V.cle(q, [montre(re.search(r"bande ([E-H])$", c_).group(1)) for c_ in q["choix"]])
V.ok(not egales(larg_A) and len(larg_A) == 4 and len(col_A) == 1 and abs(larg_A[col_A[0]] / sum(larg_A) - .25) > .05
     and abs(sum(larg_A) - BD["u1_enonce"][0][2]) < 1e-3 and meme_longueur("u1_enonce")
     and [lue(b_) for b_ in BD["u1_enonce"]] == [lue(b_) for b_ in BD["u1_corrige"]] == [(1, 4), (1, 5), (3, 4)]
     and PA["u1_enonce"] == PA["u1_corrige"] and etiquettes("u1_corrige") == [(1, 4), (1, 5), (3, 4)],
     "u1 : E = 4 morceaux inégaux (le colorié n'est pas un quart) ; F = 1/4, G = 1/5, H = 3/4 ; même longueur ; énoncé = corrigé")

q = Q["u2"]
a2, b2 = nombres(q["enonce"])[:2]
V.vf(q, Fr(1, a2) < Fr(1, b2))
V.ok([lue(b_) for b_ in BD["u2_corrige"]] == [(1, a2), (1, b2)] and meme_longueur("u2_corrige") and "huitième" in q["enonce"]
     and "quart" in q["enonce"] and a2 > b2, f"u2 : bandes identiques en {a2} et en {b2} parts ; 1/{a2} < 1/{b2}")

q = Q["u3"]
G3 = [fr2(t_)[0] + (nombres(t_)[-1],) for t_ in q["gauche"]]
D3 = [fr2(t_)[0] for t_ in q["droite"]]
app = [[d_ == (k_ * c_, n_ * c_) for d_ in D3] for k_, n_, c_ in G3]
egal = [[Fr(*d_) == Fr(k_, n_) for d_ in D3] for k_, n_, c_ in G3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and appariements(egal) == 1 and G3 == FM.U3
     and all(NOMS[n_] in t_ for (k_, n_, c_), t_ in zip(G3, q["gauche"])),
     f"u3 : {[(f'{k_}/{n_}', f'{k_ * c_}/{n_ * c_}') for k_, n_, c_ in G3]} ; appariement unique, même par la valeur")
V.ok([lue(b_) for b_ in BD["u3_corrige"]] == [x_ for k_, n_, c_ in G3 for x_ in ((k_, n_), (k_ * c_, n_ * c_))]
     and meme_longueur("u3_corrige") and GR["u3_corrige"] == [(n_ * c_, c_) for k_, n_, c_ in G3]
     and etiquettes("u3_corrige") == [x_ for k_, n_, c_ in G3 for x_ in ((k_, n_), (k_ * c_, n_ * c_))],
     "u3 : chaque bande de départ au-dessus de sa bande recoupée (anciennes parts en traits épais), même longueur")

q = Q["u4"]
(k4, n4), (dk4, dn4) = fr2(q["enonce"])
c4 = nombres(q["enonce"])[0]
larg4, col4 = PA["u4_enonce"][0]
V.vf(q, egales(larg4) and Fr(dk4, dn4) == Fr(k4, n4))
V.ok((len(col4), len(larg4)) == (dk4, dn4) == (k4 * c4, k4 * c4 + n4 - k4) and not egales(larg4) and PA["u4_enonce"] == PA["u4_corrige"]
     and abs(sum(larg4[i_] for i_ in col4) / sum(larg4) - Fr(k4, n4)) < 1e-3 and abs(sum(larg4) - BD["u4_enonce"][0][2]) < 1e-3
     and lue(BD["u4_enonce"][0]) == (k4, n4) and lue(BD["u4_corrige"][0]) == (k4 * c4, n4 * c4) and Fr(k4 * c4, n4 * c4) == Fr(k4, n4)
     and GR["u4_corrige"] == [(n4 * c4, c4)] and Fr(dk4, dn4) != Fr(k4, n4),
     f"u4 : Sacha a {len(larg4)} parts inégales, {len(col4)} coloriées ({dk4}/{dn4}) ; toutes coupées : {k4}/{n4} = {k4 * c4}/{n4 * c4}")

q = Q["u5"]
c5 = nombres(q["enonce"])[0]
(k5, n5), (k5b, n5b) = [lue(b_) for b_ in BD["u5_corrige"]]
VER5 = {"Le nombre de parts de la bande": n5b == c5 * n5,
        "Le nombre de parts coloriées": k5b == c5 * k5,
        "reste la même": Fr(k5b, n5b) == Fr(k5, n5),
        "La longueur coloriée est multipliée": Fr(k5b, n5b) == c5 * Fr(k5, n5),
        "Le numérateur ne change pas": k5b == k5}


def juste5(c_):
    cles = [k_ for k_ in VER5 if k_ in c_]
    assert len(cles) == 1, c_
    return VER5[cles[0]]


V.cle(q, [juste5(c_) for c_ in q["choix"]])
V.ok((k5, n5) == FM.U5[:2] and c5 == FM.U5[2] and meme_longueur("u5_corrige") and GR["u5_corrige"] == [(n5b, c5)]
     and etiquettes("u5_corrige") == [(k5, n5), (k5b, n5b)],
     f"u5 : exemple {k5}/{n5} -> {k5b}/{n5b} ; parts et parts coloriées × {c5}, longueur coloriée inchangée")

# ================================================================ quiz 2
V.titre("Quiz 2 : regrouper, l'unité et les pièges")
q = Q["v1"]
n1, k1, g1 = nombres(q["enonce"])[:3]
(a1, b1), = fr2(q["enonce"])
V.vf(q, n1 % g1 == 0 and k1 % g1 == 0 and (k1 // g1, n1 // g1) == (a1, b1) and Fr(k1, n1) == Fr(a1, b1))
V.ok([lue(b_) for b_ in BD["v1_corrige"]] == [(k1, n1), (k1 // g1, n1 // g1)] and GR["v1_corrige"] == [(n1, g1)] and meme_longueur("v1_corrige"),
     f"v1 : {n1} parts en {n1 // g1} groupes de {g1}, {k1} coloriées = {k1 // g1} groupe ; {k1}/{n1} = {a1}/{b1}")

q = Q["v2"]
C2 = [fr2(c_)[0] for c_ in q["choix"]]
V.cle(q, [Fr(*c_) == 1 for c_ in C2])
V.ok([lue(b_) for b_ in BD["v2_corrige"]] == C2 and meme_longueur("v2_corrige") and sum(Fr(*c_) == 1 for c_ in C2) == 1
     and Fr(*C2[3]) == Fr(1, 2), "v2 : une seule fraction égale à 1 (toutes les parts) ; pièges : une part, une part blanche, la moitié")

q = Q["v3"]
E3 = q["etapes"]
n3, k3 = nombres(q["enonce"])[:2]
g3 = nombres(E3[1])[0]
(a3, b3), (c3, d3) = fr2(E3[3])
V.ok(nombres(E3[0])[:2] == [n3, k3] and nombres(E3[1]) == [g3, n3 // g3] and nombres(E3[2]) == [k3, k3 // g3]
     and n3 % g3 == 0 and k3 % g3 == 0 and (a3, b3) == (k3, n3) and (c3, d3) == (k3 // g3, n3 // g3) and d3 == 4
     and "quarts" in q["enonce"] and relation(formules(E3[3])[0])
     and [lue(b_) for b_ in BD["v3_corrige"]] == [(k3, n3), (c3, d3)] and GR["v3_corrige"] == [(n3, g3)] and meme_longueur("v3_corrige"),
     f"v3 : groupes de {g3} : {n3} parts -> {n3 // g3} quarts, {k3} coloriées -> {k3 // g3} ; {k3}/{n3} = {c3}/{d3}")

q = Q["v4"]
(a4, b4), (c4b, d4) = fr2(q["enonce"])
V.vf(q, Fr(a4, b4) == Fr(c4b, d4))
V.ok(a4 == c4b and b4 != d4 and Fr(c4b, d4) < Fr(a4, b4) and [lue(b_) for b_ in BD["v4_corrige"]] == [(a4, b4), (c4b, d4)]
     and meme_longueur("v4_corrige"), f"v4 : même numérateur {a4}, mais {c4b}/{d4} < {a4}/{b4} (bandes identiques)")

q = Q["v5"]
(a5, b5), = fr2(q["enonce"])
d5 = 10
r5 = Fr(a5, b5) * d5
V.saisies(q, sp.Integer(int(r5)))
DR = FM.DROITES
V.ok(r5.denominator == 1 and "quarts" in q["enonce"] and "dixièmes" in q["enonce"] and b5 == 4
     and [int(r_) for r_ in q["refusees"]] == [a5, a5 + d5 - b5] and a5 + d5 - b5 > d5 / 2
     and DR["v5_enonce_a"]["den"] == DR["v5_corrige_a"]["den"] == b5 and DR["v5_enonce_b"]["den"] == DR["v5_corrige_b"]["den"] == d5
     and DR["v5_enonce_a"]["points"] == DR["v5_corrige_a"]["points"] == [(a5, "A")] and DR["v5_enonce_b"]["points"] == []
     and DR["v5_corrige_b"]["points"] == [(int(r5), "B")] and len({DR[n_]["U"] for n_ in DR if n_.startswith("v5")}) == 1
     and DR["v5_enonce_a"]["kmax"] == b5 and DR["v5_enonce_b"]["kmax"] == d5,
     f"v5 : {a5}/{b5} = {int(r5)}/{d5} (même unité, même endroit) ; refusées : numérateur gardé ({a5}), 6 ajoutés en haut ({a5 + d5 - b5})")

# ================================================================ données
V.titre("Données")
DON = [r"l'une en $8$ parts égales, l'autre en $4$ parts égales", r"$\dfrac{2}{4}$, chaque quart coupé en $3$",
       r"$\dfrac{3}{3}$, chaque tiers coupé en $2$", r"Sacha coupe en $3$ parts égales seulement", r"$12$ parts égales, dont $2$ coloriées",
       r"$\dfrac{7}{7}$", r"$12$ parts égales, dont $6$ coloriées", r"$\dfrac{2}{3}$ de la première et $\dfrac{2}{6}$",
       r"graduée en quarts, la seconde en dixièmes"]
DEJA = [r"\dfrac{2}{3}=\dfrac{4}{6}", r"\dfrac{1}{5}=\dfrac{2}{10}", r"\dfrac{1}{4}=\dfrac{2}{8}", r"\dfrac{10}{12}=\dfrac{5}{6}",
        r"\dfrac{6}{6}=1", r"\dfrac{1}{2}=\dfrac{2}{4}", r"\dfrac{1}{2}=\dfrac{5}{10}", r"\dfrac{1}{2}=\dfrac{4}{8}",
        r"\dfrac{3}{4}=\dfrac{6}{8}", r"\dfrac{1}{4}=\dfrac{3}{12}", r"\dfrac{2}{3}=\dfrac{6}{9}", r"\dfrac{3}{4}=\dfrac{9}{12}",
        r"\dfrac{6}{12}=\dfrac{1}{2}", r"\dfrac{2}{5}=\dfrac{4}{10}", r"\dfrac{8}{12}=\dfrac{2}{3}", r"\dfrac{2}{4}=\dfrac{4}{8}"]
controle_donnees(DON, DEJA, "2/3 = 4/6, 1/5 = 2/10, 1/2 = 2/4, 3/4 = 6/8, 6/12 = 1/2… : 16 égalités des sources")
controle_nombres()
interdits_enonces({"u1_enonce": ["dfrac", "inégales"], "u4_enonce": ["dfrac", "juste"], "v5_enonce": ["B", "dfrac"]})

# ================================================================ figures
fin_figures()
V.fin()
