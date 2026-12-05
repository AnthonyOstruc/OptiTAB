# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Mesurer et comparer des longueurs » (CE2, notion 356).

chaque segment relu sur sa règle ; chaque échange d'unités et chaque calcul refaits en millimètres ; 
 pièges recalculés : unité oubliée, centimètres et millimètres inversés ou ajoutés, arrivée lue sans retirer le départ, comparaison sans unité commune, partie coupée prise pour le reste, seconde coupe oubliée.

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
# ---------------------------------------------------------------- outils propres au quiz 356
scan_relations(20)
RG = FM.REGLES
BA = FM.BARRES
FACTEUR = {"mm": 1, "cm": 10, "dm": 100, "m": 1000, "km": 1000000}      # en millimètres


def entiers(t_):
    r"""Entiers d'un texte, les milliers « 3\,000 » recollés."""
    return [int(n_) for n_ in re.findall(r"\d+", re.sub(r"(\d)\\,(\d)", r"\1\2", t_))]


def mesures(t_):
    r"""Longueurs d'un texte, en millimètres : « $4$ cm et $3$ mm » -> [43] ; « $34$ mm » -> [34] ; « $3\,000$ m » -> [3000000]."""
    t_ = re.sub(r"(\d)\\,(\d)", r"\1\2", t_)
    t_ = re.sub(r"\$(\d+)\$ (mm|cm|dm|km|m)\b", r"\1 \2", t_)
    out, prec = [], None
    for m_ in re.finditer(r"(\d+) (mm|cm|dm|km|m)\b( et )?", t_):
        v_ = int(m_.group(1)) * FACTEUR[m_.group(2)]
        if prec is not None:
            out[-1] += v_
        else:
            out.append(v_)
        prec = True if m_.group(3) else None
    return out


V.ok(mesures(r"$4$ cm et $3$ mm, puis $3\,000$ m, puis $58$ mm") == [43, 3000000, 58], "lecteur de longueurs : « 4 cm et 3 mm » = 43 mm")

# ================================================================ quiz 1
V.titre("Quiz 1 : choisir une unité, mesurer et tracer")
q = Q["c1"]
lg1 = FM.FOURMI["c1_corrige"]
UNITE = {"le millimètre": "mm", "le décimètre": "dm", "le mètre": "m", "le kilomètre": "km"}
# l'unité adaptée : la plus grande unité qui reste plus petite que la longueur mesurée
adaptee = max((u_ for u_ in UNITE.values() if FACTEUR[u_] <= lg1), key=lambda u_: FACTEUR[u_])
V.cle(q, [UNITE[c_] == adaptee for c_ in q["choix"]])
V.ok(lg1 < FACTEUR["cm"] and "centimètre" not in " ".join(q["choix"]) and RG["c1_corrige"]["n"] * 10 > lg1,
     f"c1 : une fourmi d'environ {lg1} mm, moins d'un centimètre : le millimètre ; le centimètre n'est pas proposé (pas d'ambiguïté)")

q = Q["c2"]
phrase = re.search(r"« (.*?) »", q["enonce"]).group(1)
V.vf(q, bool(mesures(phrase)))
n2 = entiers(phrase)[0]
V.ok(FM.CRAYONS["c2_corrige"] == [n2 * FACTEUR["cm"], n2 * FACTEUR["mm"]],
     f"c2 : « {phrase} » sans unité ; les deux crayons dessinés à la même échelle : {n2} cm et {n2} mm")

q = Q["c3"]
S3 = RG["c3_enonce"]["segs"]
app = [[mesures(d_)[0] == b - a for d_ in q["droite"]] for _l, a, b in S3]
V.ok([l_ for l_, _a, _b in S3] == [g_[-1] for g_ in q["gauche"]] and all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1
     and all(a == 0 for _l, a, _b in S3) and RG["c3_corrige"]["segs"] == S3 and RG["c3_enonce"]["n"] * 10 > max(b for _l, _a, b in S3),
     f"c3 : segments relus sur la règle : {[(l_, b - a) for l_, a, b in S3]} mm ; appariement unique")
V.ok([b for _l, _a, b in S3] == sorted((b for _l, _a, b in S3), reverse=True)
     and sorted(mesures(" ".join(q["droite"]))) == sorted(b for _l, _a, b in S3)
     and any(str(b % 10) + str(b // 10) == str(b2) for _l, _a, b in S3 for _l2, _a2, b2 in S3),
     "c3 : segments rangés du plus long (en haut) au plus court ; piège : 43 mm et 34 mm (centimètres et millimètres inversés)")

q = Q["c4"]
dep, arr, lg4 = entiers(q["enonce"])
V.vf(q, arr - dep == lg4)
V.ok(RG["c4_corrige"]["segs"] == [("", dep, arr)], f"c4 : {arr} - {dep} = {arr - dep} mm (le départ n'est pas au zéro)")

q = Q["c5"]
lg5, = mesures(q["enonce"])
ORD = {"premier": 1, "deuxième": 2, "troisième": 3, "quatrième": 4, "cinquième": 5, "sixième": 6, "septième": 7, "huitième": 8, "neuvième": 9}


def juste5(c_):
    if "trait $0$" in c_:
        return True
    m_ = re.search(r"au (\w+) millimètre après le repère \$(\d+)\$ cm", c_)
    if m_:
        return 10 * int(m_.group(2)) + ORD[m_.group(1)] == lg5
    if "mesure" in c_:
        return mesures(c_)[0] == lg5
    raise ValueError(c_)


V.cle(q, [juste5(c_) for c_ in q["choix"]])
cm5, mm5 = divmod(lg5, 10)
V.ok(RG["c5_corrige"]["segs"] == [("", 0, lg5)] and (cm5 + mm5) in [mesures(c_)[0] for c_ in q["choix"] if "mesure" in c_],
     f"c5 : {cm5} cm et {mm5} mm = {lg5} mm ; pièges : {cm5} + {mm5} = {cm5 + mm5}, centimètres et millimètres inversés")

# ================================================================ quiz 2
V.titre("Quiz 2 : échanger, comparer et calculer")
q = Q["d1"]
a1, b1 = mesures(q["enonce"])
V.vf(q, a1 == b1)
V.ok(BA["d1_corrige"]["n"] == entiers(q["enonce"])[0] and BA["d1_corrige"]["petites"] == FACTEUR["dm"] // FACTEUR["cm"],
     f"d1 : {entiers(q['enonce'])[0]} dm = {a1 // 10} cm : chaque décimètre de la bande compte 10 cm")

q = Q["d2"]
km2, = mesures(q["enonce"])
V.cle(q, [mesures(c_)[0] == km2 for c_ in q["choix"]])
V.ok(sorted(entiers(" ".join(q["choix"]))) == [km2 // 1000000 * k_ for k_ in (1, 10, 100, 1000)]
     and FM.GRAD["d2_corrige"][-1] == (km2 // 1000000, km2 // 1000),
     f"d2 : {km2 // 1000000} km = {km2 // 1000} m ; pièges : multiplié par 100, par 10, unité non changée")

q = Q["d3"]
E3 = q["etapes"]
L1, L2 = mesures(q["enonce"])
V.ok("unité commune" in E3[0] and mesures(E3[1]) == [L1 - L1 % 1000, L1 - L1 % 1000] and entiers(E3[2])[-1] * 10 == L1
     and ">" in E3[3] and L1 > L2 and entiers(E3[3])[:2] == [L1 // 10, L2 // 10] and BA["d3_corrige"] == [[100, 100, 35], [218]]
     and sum(BA["d3_corrige"][0]) * 10 == L1 and BA["d3_corrige"][1][0] * 10 == L2,
     f"d3 : 2 m et 35 cm = {L1 // 10} cm > {L2 // 10} cm ; étapes : unité commune, échange, ajout, comparaison ; barres à l'échelle")

q = Q["d4"]
phrase = re.search(r"« (.*?) »", q["enonce"]).group(1)
x4, y4 = mesures(phrase)[:2]
V.vf(q, x4 < y4)
V.ok(entiers(phrase)[:2] == [6, 58] and entiers(phrase)[0] < entiers(phrase)[1] and x4 > y4
     and RG["d4_corrige"]["segs"] == [("", 0, x4), ("", 0, y4)],
     f"d4 : {x4} mm > {y4} mm, alors que 6 < 58 : Hugo compare sans unité commune")

q = Q["d5"]
tot, c1_, c2_ = mesures(q["enonce"])
reste = tot - c1_ - c2_
V.saisies(q, sp.Integer(reste // 10))
V.ok([int(r_) for r_ in q["refusees"]] == [(c1_ + c2_) // 10, (tot - c1_) // 10] and BA["d5_enonce"] == [c1_ // 10, c2_ // 10, reste // 10]
     and BA["d5_corrige"] == BA["d5_enonce"] and sum(BA["d5_enonce"]) * 10 == tot,
     f"d5 : {tot // 10} - {c1_ // 10} - {c2_ // 10} = {reste // 10} cm ; refusées : partie coupée, seconde coupe oubliée")

# ================================================================ couverture et vrai-faux
V.titre("Couverture")
VF = [q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf"]
V.ok(VF.count(True) >= 2 and VF.count(False) >= 2, f"vrai-faux : {VF.count(True)} vrais et {VF.count(False)} faux")

# ================================================================ données
V.titre("Données")
DON = [r"la longueur d'une fourmi", r"Mon crayon mesure $14$", r"commence au repère $15$ mm d'une règle et finit au repère $41$ mm",
       r"segment de $7$ cm et $4$ mm", r"$8$ dm, c'est $80$ cm", r"Combien de mètres font $3$ km",
       r"$2$ m et $35$ cm avec $218$ cm", r"$6$ cm, c'est plus court que $58$ mm", r"On en coupe $64$ cm, puis encore $47$ cm"]
DEJA = ["4 cm et 6 mm", "57 − 20 = 37", "6 cm et 3 mm", "2 dm font 20 cm", "3 m font 300 cm", "6 cm et 2 mm", "1 m et 50 cm",
        "5 cm et 7 mm", "5 cm et 4 mm", "248 cm", "3 km et 250 m"]
controle_donnees(DON, DEJA, "11 longueurs des sources : 4 cm et 6 mm, 57 − 20, 6 cm et 3 mm, 3 m = 300 cm…")
controle_nombres()
interdits_enonces({"c3_enonce": ["43", "34", "27", "18", "mm"], "d5_enonce": ["89", "111", "136"]})

# ================================================================ figures
fin_figures()
V.fin()
