# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Rangs, suites et motifs » (CE1, notion 373).

rangs recalculés depuis la tête ; devant + moi + derrière ; motif minimal recalculé ; rang lointain ; règles des suites ; rang et valeur ; erreurs des élèves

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
# ---------------------------------------------------------------- outils propres au quiz 373
scan_relations(12)
FO = FM.FORMES
rg = FM.rg


def personnes(nom, tag):
    """Enfants relus dans le code de la figure (commentaires « % personne: »)."""
    return len(re.findall(r"^%% personne:%s$" % re.escape(tag), FIG[nom], re.M))


def motif(seq):
    """Plus petit groupe qui, répété, redonne toute la frise (recalculé ici, indépendamment des figures)."""
    for k in range(1, len(seq) + 1):
        if all(seq[i] == seq[i % k] for i in range(len(seq))):
            return seq[:k]


def rang_depuis_tete(n, tete, i):
    return n - i if tete == "droite" else i + 1


def rangs(t_):
    return [int(r_) for r_ in re.findall(r"(\d+)(?:e|er)\b", t_)]


# ================================================================ quiz 1
IDS_AD = ['i3', 'i5']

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

V.titre("Quiz 1 : rangs et motifs")
q = Q["i1"]
f1 = FO["i1_enonce"]
iz = [i for i, nm in f1["noms"].items() if nm in q["enonce"]][0]
r1 = rang_depuis_tete(f1["n"], f1["tete"], iz)
V.cle(q, [nombres(c_)[0] == r1 for c_ in q["choix"]])
V.ok([nombres(c_)[0] for c_ in q["choix"][1:]] == [iz + 1, r1 - 1, f1["n"]] and personnes("i1_enonce", "F:") == f1["n"] and f1["tete"] == "droite"
     and "vers la droite" in q["enonce"] and rg(r1) in " ".join(textes(FIG["i1_corrige"])),
     f"i1 : {f1['n']} enfants, tête à droite ; Zoé {iz + 1}e depuis la gauche = {r1}e depuis la tête ; pièges : mauvais bout, enfants devant, total")

q = Q["i2"]
f2 = FO["i2_enonce"]
im = [i for i, nm in f2["noms"].items() if nm in q["enonce"]][0]
r2 = rang_depuis_tete(f2["n"], f2["tete"], im)
dit_r, dit_dev = nombres(q["enonce"])
V.vf(q, dit_r == r2 and dit_dev == r2 - 1)
V.ok(personnes("i2_enonce", "F:") == f2["n"] == 10 and r2 == 8 and "$%d$ personnes devant" % (r2 - 1) in " ".join(textes(FIG["i2_corrige"])),
     f"i2 : Malo {r2}e depuis la tête (à gauche) : {r2 - 1} personnes devant, recompté sur la figure")

q = Q["i3"]
fr3 = FO["i3_enonce"]["frises"]
m3 = [motif(fr3[g_.split()[-1]]) for g_ in q["gauche"]]
d3 = [d_.replace(" ", "") for d_ in q["droite"]]
app = [[m_ == d_ for d_ in d3] for m_ in m3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and FO["i3_corrige"]["frises"] == fr3
     and all(len(s_) % len(m_) == 0 and len(s_) // len(m_) >= 3 for s_, m_ in zip(fr3.values(), m3)),
     f"i3 : motifs recalculés {dict(zip(fr3, m3))} ; appariement unique ; chaque frise montre au moins 3 motifs entiers")

q = Q["i4"]
dev4, der4, dit4 = nombres(q["enonce"])
V.vf(q, dev4 + 1 + der4 == dit4)
V.ok(FO["i4_enonce"] == {"devant": dev4, "derriere": der4} and personnes("i4_corrige", "T:") == dev4 + 1 + der4 and dev4 + der4 == dit4,
     f"i4 : {dev4} + 1 + {der4} = {dev4 + 1 + der4} enfants dessinés ; l'énoncé donne {dit4} = {dev4} + {der4} (Inès oubliée)")

q = Q["i5"]
s5 = FO["i5_enonce"]["frise"]
m5 = motif(s5)


def element(k):
    return m5[(k - 1) % len(m5)]


def juge(c_):
    r_ = re.fullmatch(r"Le (\d+)e est un ([RST])\.", c_)
    if r_:
        return element(int(r_.group(1))) == r_.group(2)
    r_ = re.fullmatch(r"Le motif a \$(\d+)\$ éléments\.", c_)
    if r_:
        return len(m5) == int(r_.group(1))
    r_ = re.fullmatch(r"Le motif est ([RST ]+)\.", c_)
    return r_.group(1).replace(" ", "") == m5


juste5 = [juge(c_) for c_ in q["choix"]]
V.cle(q, juste5)
V.ok(m5 == "RSST" and len(s5) == 2 * len(m5) and FO["i5_corrige"]["frise"] == "".join(element(k) for k in range(1, 14)) and element(10) == "S",
     f"i5 : motif recalculé {m5} ; 10e = {element(10)}, 12e = {element(12)}, 13e = {element(13)} ; phrases {juste5}")

# ================================================================ quiz 2
V.titre("Quiz 2 : suites de nombres")
q = Q["j1"]
c1 = FO["j1_enonce"]["cartes"]
ec1 = {b_ - a_ for a_, b_ in zip(c1, c1[1:])}
dit1 = nombres(q["enonce"])[-1]
V.vf(q, ec1 == {dit1})
V.ok(c1 == nombres(q["enonce"])[:4] and len(ec1) == 1 and len(range(c1[0] + 1, c1[1])) == dit1,
     f"j1 : écarts {ec1} ; l'énoncé dit {dit1} = nombre d'entiers entre {c1[0]} et {c1[1]} (piège)")

q = Q["j2"]
c2 = FO["j2_enonce"]["cartes"]
k2 = c2.index(None)
p2 = c2[1] - c2[0]
cache = c2[k2 - 1] + p2
V.cle(q, [nombres(c_)[0] == cache for c_ in q["choix"]])
V.ok(c2[-1] - c2[-2] == p2 and cache + p2 == c2[k2 + 1] and FO["j2_corrige"]["cartes"][k2] == cache
     and [nombres(c_)[0] for c_ in q["choix"][1:]] == [c2[k2 - 1] + 1, c2[k2 + 1] - 1, c2[k2 - 1] + 2],
     f"j2 : pas {p2} vérifié au début et à la fin ; nombre caché {cache} ; pièges : +1, nombre suivant − 1, +2")

q = Q["j3"]
c3 = FO["j3_enonce"]["cartes"]
connus = nombres(q["enonce"])
suivant = 2 * connus[-1]
et3 = q["etapes"]
V.ok(c3[:-1] == connus and c3[-1] is None and all(b_ == 2 * a_ for a_, b_ in zip(connus, connus[1:])) and connus[1] - connus[0] != connus[2] - connus[1]
     and FO["j3_corrige"]["cartes"][-1] == suivant and "$%d$." % suivant in q["explication"].split(":::")[1]
     and "$%d + %d = %d$" % (connus[-1], connus[1] - connus[0], connus[-1] + connus[1] - connus[0]) in q["explication"].split("::: attention")[1]
     and "1er nombre au 2e" in et3[0] and "Vérifier" in et3[1] and "règle" in et3[2] and "Appliquer" in et3[3],
     f"j3 : {connus} : on double ({connus[1] - connus[0]} puis {connus[2] - connus[1]} : « + {connus[1] - connus[0]} » ne se vérifie pas) ; suivant {suivant}")

q = Q["j4"]
c4 = FO["j4_enonce"]["cartes"]
k4 = int(re.search(r"au rang (\d+)", q["enonce"]).group(1))
V.vf(q, c4[k4 - 1] == nombres(q["enonce"])[-1])
V.ok(c4 == nombres(q["enonce"])[:6] and len({b_ - a_ for a_, b_ in zip(c4, c4[1:])}) == 1 and c4[k4 - 1] != k4
     and rg(k4) in " ".join(textes(FIG["j4_corrige"])),
     f"j4 : rang {k4} → valeur {c4[k4 - 1]} (et non {k4}) ; rangs écrits sous les cartes du corrigé")

q = Q["j5"]
d5 = nombres(q["enonce"])[:4]
p5 = d5[1] - d5[0]
k5 = rangs(q["enonce"])[-1]
v5 = d5[0] + (k5 - 1) * p5
V.saisies(q, sp.Integer(v5))
V.ok(len({b_ - a_ for a_, b_ in zip(d5, d5[1:])}) == 1 and FO["j5_corrige"]["cartes"] == [d5[0] + i_ * p5 for i_ in range(k5)]
     and FO["j5_enonce"]["cartes"] == d5 and FO["j5_enonce"]["rang_cherche"] == k5 and q["refusees"] == [str(d5[0] + k5 * p5), str(k5)],
     f"j5 : pas {p5}, {k5}e nombre = {d5[0]} + {k5 - 1} bonds de {p5} = {v5} ; refusées : un bond de trop, le rang")

# ================================================================ données
V.titre("Données")
DON = ["Quel est le rang de Zoé", "Malo est 8e dans cette file", "Associer chaque frise à son motif", "Inès a $6$ personnes devant elle",
       "Le 12e est un T", "Dans la suite $30$, $34$, $38$, $42$", "Quel nombre est caché", "qui suit $5$, $10$, $20$, $40$",
       "$6$, $12$, $18$, $24$, $30$, $36$", "commence par $13$, $18$, $23$, $28$"]
DEJA = ["Le 5e a 4 personnes devant lui", "4 + 1 + 3 = 8", "3, 6, 12, 24", "2, 3, 5, 8, 12", "Quelle lettre est au rang 39",
        "Sami écrit 165 après 165", "Avec 9 personnes devant"]
controle_donnees(DON, DEJA, "7 exemples des sources : le 5e, 4 + 1 + 3, on double depuis 3, les pas qui grandissent, rang 39, l'erreur de Sami, 9 devant")
controle_nombres()
interdits_enonces({"i1_enonce": ["5", "3", "rang"], "i2_enonce": ["7", "devant"], "i3_enonce": ["motif"], "i4_enonce": ["12", "11"],
                   "i5_enonce": ["12", "13", "motif"], "j1_enonce": ["4", "+"], "j2_enonce": ["18"], "j3_enonce": ["80", "double"],
                   "j4_enonce": ["textsuperscript", "rang"], "j5_enonce": ["58", "33"]})

# ================================================================ figures
fin_figures()
V.fin()
