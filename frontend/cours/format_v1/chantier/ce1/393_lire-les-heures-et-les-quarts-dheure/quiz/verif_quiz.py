# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Lire les heures et les quarts d’heure » (CE1, notion 393).

Aiguilles relues sur le dessin (angles) = heure voulue, heures écrites relues (et quart, et demie, moins le quart,
pile, après-midi, soir), passage sur 24 heures recalculé, données et nombres des sources.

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
# ---------------------------------------------------------------- outils propres au quiz 393
scan_relations(0)
HO, FO = FM.HORLOGES, FM.FORMES


def dite(t_):
    r"""Heure écrite : « $4$ h et quart » → (4, 15) ; « $5$ h moins le quart » → (4, 45) ; « $1$ h $04$ » → (1, 4) ;
    « $9$ h » ou « $3$ h pile » → (9, 0) ; « … de l'après-midi » ou « du soir » → + 12."""
    m_ = re.search(r"\$(\d+)\$ h(?: (et quart|et demie|moins le quart|pile)| \$(\d+)\$)?( de l'après-midi| du soir)?", t_)
    h_, mi = int(m_[1]), 0
    if m_[2] == "et quart":
        mi = 15
    elif m_[2] == "et demie":
        mi = 30
    elif m_[2] == "moins le quart":
        h_, mi = h_ - 1, 45
    elif m_[3]:
        mi = int(m_[3])
    if m_[4]:
        h_ += 12
    return h_, mi


def aiguilles(code):
    """Aiguilles relues dans le code TikZ : (angle petite, angle grande) par cadran, en degrés depuis le 12."""
    out = []
    for l_ in code.splitlines():
        m_ = re.match(r"\\draw\[otNavy,line width=([\d.]+)pt,line cap=round\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\);", l_.strip())
        if not m_:
            continue
        ep, x0, y0, x1, y1 = float(m_.group(1)), *map(float, m_.groups()[1:])
        out.append((ep, (90 - math.degrees(math.atan2(y1 - y0, x1 - x0))) % 360, math.hypot(x1 - x0, y1 - y0)))
    cad = []
    for i_ in range(0, len(out), 2):
        (e1, a1, l1), (e2, a2, l2) = out[i_], out[i_ + 1]
        assert e1 > e2 and l1 < l2, "petite aiguille courte et épaisse, grande aiguille longue et fine"
        cad.append((a1, a2))
    return cad


def lire(code):
    """Lecture d'élève : minutes par la grande aiguille, heures par la petite (le nombre déjà dépassé)."""
    res = []
    for ah, am in aiguilles(code):
        mi = round(am / 6) % 60
        h_ = round((ah - mi / 2) / 30) % 12 or 12
        assert abs(am - 6 * mi) < .3 and abs((ah - 30 * (h_ % 12) - mi / 2 + 180) % 360 - 180) < .3, "aiguilles cohérentes"
        res.append((h_, mi))
    return res


def hm(nom, i_=0):
    return HO[nom][i_]["h"], HO[nom][i_]["m"]


V.ok(dite("$4$ h et quart") == (4, 15) and dite("$5$ h moins le quart") == (4, 45) and dite("$1$ h $04$") == (1, 4) and dite("$9$ h") == (9, 0)
     and dite("$3$ h pile") == (3, 0) and dite("$4$ h moins le quart de l'après-midi") == (15, 45) and dite("$9$ h du soir") == (21, 0),
     "lecteur d'heures écrites (et quart, et demie, moins le quart, pile, après-midi, soir)")
cadrans = {n_: lire(FIG[n_]) for n_ in FIG if HO.get(n_)}
V.ok(all(cadrans[n_] == [(c_["h"] % 12 or 12, c_["m"]) for c_ in HO[n_]] for n_ in cadrans) and len(cadrans) == 18,
     f"les {sum(map(len, cadrans.values()))} cadrans tracés : heure relue sur les aiguilles du dessin = heure voulue")
ecarts = [min((a_ - b_) % 360, (b_ - a_) % 360) for n_ in cadrans if n_.endswith("_enonce") for a_, b_ in aiguilles(FIG[n_])]
V.ok(min(ecarts) >= 30, f"aiguilles des énoncés bien séparées (écart minimal {min(ecarts):.0f}°) : aucune ne cache l'autre")

# ================================================================ quiz 1
# ---------------------------------------------------------------- aucun objet nommé A, B, C ou D (lettres des boutons du site)
_LETTRE_AD = re.compile(r"(?<![\w'’\\])[A-D](?![\w'’])")


def _lettres_ad(t_):
    return _LETTRE_AD.findall(re.sub(r"\\(?:text\w*|mathrm|mathbf)\b", " ", t_.replace("$", " ")))


V.ok(not any(_lettres_ad(c_) for q_ in V.QUESTIONS if q_["type"] in ("qcm", "associer")
             for c_ in q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", []) + [q_["enonce"], q_["explication"]]),
     "qcm et associer : aucun objet nommé A, B, C ou D, ni dans les choix ni dans l'énoncé ou le corrigé (le site donne déjà ces lettres aux boutons)")
_NOMS_FIG = [n_ for q_ in V.QUESTIONS if q_["type"] in ("qcm", "associer") for n_ in (q_.get("figure"), q_.get("figure_corrige")) if n_]
V.ok(not any(_lettres_ad(t_) for n_ in _NOMS_FIG for t_ in textes(FIG[n_])),
     f"qcm et associer : aucune lettre A, B, C ou D écrite dans les figures ({len(_NOMS_FIG)} figures relues)")

V.titre("Quiz 1 : les aiguilles et les quarts d'heure")
q = Q["g1"]
h1, m1 = hm("g1_enonce")
c1 = [dite(c_) for c_ in q["choix"]]
V.cle(q, [c_ == (h1, m1) for c_ in c1])
V.ok(m1 == 0 and c1[1:] == [(12, 5 * h1), (12, 0), (h1, 12)] and hm("g1_corrige") == (h1, m1),
     f"g1 : {h1} h pile ; pièges : aiguilles inversées (12 h {5 * h1}), grande seule, 12 pris pour des minutes")

q = Q["g2"]
pos2, h2_ = nombres(q["enonce"])
V.vf(q, hm("g2_enonce") == (h2_, 0) and pos2 == 12)
V.ok(hm("g2_corrige") == hm("g2_enonce"), f"g2 : grande sur le 12, petite sur le {hm('g2_enonce')[0]}")

q = Q["g3"]
l3 = [hm("g3_enonce", i_) for i_ in range(4)]
d3 = [dite(d_) if "$" in d_.split("h")[0] else None for d_ in q["droite"]]
app = [[d_ == l_ for d_ in d3] for l_ in l3]
V.ok([HO["g3_enonce"][i_]["lettre"] for i_ in range(4)] == list("EFGH") and q["gauche"] == ["Horloge %s" % L_ for L_ in "EFGH"]
     and all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and l3 == FM.G3,
     f"g3 : horloges relues {l3} ; appariement unique")

q = Q["g4"]
pos4 = nombres(q["enonce"])[0]
V.vf(q, hm("g4_enonce") == dite(q["enonce"].split(":")[1]))
V.ok(hm("g4_enonce")[1] == 5 * pos4 and dite(q["enonce"].split(":")[1])[1] == pos4,
     f"g4 : grande sur le {pos4} : {5 * pos4} minutes, et non {pos4}")

q = Q["g5"]
h5, m5 = hm("g5_enonce")


def phrase_g5(t_):
    n_ = nombres(t_)
    if t_.startswith("Il est"):
        return dite(t_) == (h5, m5)
    if "grande aiguille est sur" in t_:
        return 5 * n_[0] == m5
    if "au milieu entre" in t_:
        return m5 == 30 and n_ == [h5, h5 + 1]
    if "exactement sur" in t_:
        return m5 == 0 and n_[0] == h5
    raise ValueError(t_)


V.cle(q, [phrase_g5(c_) for c_ in q["choix"]])
V.ok(dite(q["choix"][4]) == (m5 // 5, 5 * h5), f"g5 : {h5} h {m5} ; phrases recalculées {[phrase_g5(c_) for c_ in q['choix']]} ; piège : aiguilles inversées")

# ================================================================ quiz 2
V.titre("Quiz 2 : moins le quart, sur 24 heures, dessiner")
q = Q["h1"]
V.vf(q, dite(q["enonce"]) == hm("h1_enonce"))
V.ok(hm("h1_enonce") == (7, 45) and hm("h1_corrige") == (7, 45), "h1 : 7 h 45 = 8 h moins le quart")

q = Q["h2"]
hs7 = dite(q["enonce"])
c7 = [dite(c_)[0] for c_ in q["choix"]]
V.cle(q, [c_ == hs7[0] for c_ in c7])
V.ok(hm("h2_enonce") == (hs7[0] - 12, 0) and c7[1:] == [hs7[0] - 12, hs7[0] - 2, 24 - hs7[0]] and FO["h2_corrige"] == ["%d:00" % hs7[0]],
     f"h2 : {hs7[0] - 12} h du soir = {hs7[0]} h ; pièges : sans ajouter 12, 19 h, 12 − 9")

q = Q["h3"]
h8, m8 = dite(q["enonce"])
e8 = [nombres(e_) for e_ in q["etapes"]]
V.ok(e8 == [[m8], [m8 // 5], [h8, h8 + 1], [h8]] and "h3_enonce" not in HO and hm("h3_corrige") == (h8, m8)
     and q["etapes"][3].endswith("et demie.") and m8 == 30,
     f"h3 : {h8} h {m8} : grande sur le {m8 // 5}, petite entre {h8} et {h8 + 1} ; cadran vide dans l'énoncé")

q = Q["h4"]
aff9 = int(re.search(r"« (\d+):00 »", q["enonce"])[1])
dit9 = dite(q["enonce"])
V.vf(q, dit9 == (aff9, 0))
V.ok(hm("h4_corrige") == (aff9 - 12, 0) and "h4_enonce" not in HO and FO["h4_enonce"] == ["%d:00" % aff9] and dit9[0] - 12 != aff9 - 12,
     f"h4 : {aff9}:00 = {aff9 - 12} h de l'après-midi, et non {dit9[0] - 12} h")

q = Q["h5"]
h10, m10 = dite(q["enonce"])
V.saisies(q, sp.Integer(h10))
V.ok(q["refusees"] == [str(h10 + 1), str(h10 - 12 + 1), str(h10 - 12)] and hm("h5_enonce") == (h10 - 12, m10) and m10 == 45
     and FO["h5_corrige"] == ["%d:%02d" % (h10, m10)],
     f"h5 : {h10 - 11} h moins le quart de l'après-midi = {h10} h {m10} ; pièges : heure suivante, sans ajouter 12")

# ================================================================ données
V.titre("Données")
DON = ["Quelle heure indique l'horloge", r"il est $3$ h pile", "Associer chaque horloge à l'heure qu'elle indique", r"il est $1$ h $04$",
       "l'horloge de la cantine", r"Il est $8$ h moins le quart", r"Il est $9$ h du soir", r"pour dessiner $2$ h $30$",
       "L'horloge numérique affiche « 15:00 »", r"Il est $4$ h moins le quart de l'après-midi"]
DEJA = ["La **petite aiguille** (orange) montre les **heures**.", "Quand la grande aiguille est sur le **12**, c’est une **heure pile**",
        "le 1 vaut 5 minutes, le 2 vaut 10 minutes, le 3 vaut 15 minutes.", "À 5 h 30, elle est **au milieu** entre 5 et 6.",
        "À 1 h 45, il manque 15 minutes pour arriver à 2 h.", "3 h de l’après-midi, c’est **15 h** ; 7 h du soir, c’est **19 h**.",
        "**15:30**, c’est 15 h 30.", "Ne pas lire 3 minutes quand la grande est sur le 3 : c’est 15 minutes.",
        "Il est 10 h 45 du matin.", "Le film commence à 18 h 15."]
controle_donnees(DON, DEJA, "10 exemples des sources : les aiguilles, l'heure pile, compter de 5 en 5, 5 h 30, 1 h 45, 15 h et 19 h, 15:30, l'erreur du 3, 10 h 45, le film")
controle_nombres()
interdits_enonces({"g1_enonce": ["h"], "g2_enonce": ["pile"], "g3_enonce": ["quart", "demie"], "g4_enonce": ["20", "minutes"],
                   "g5_enonce": ["demie", "30"], "h1_enonce": ["moins", "45"], "h2_enonce": ["21", ":"], "h3_enonce": ["30", "demie"],
                   "h4_enonce": ["3", "3 h", "après-midi :"], "h5_enonce": ["15", ":"]})

# ================================================================ figures
fin_figures()
V.fin()
