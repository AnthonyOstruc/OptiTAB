# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Solides : faces, arêtes et sommets » (CE1, notion 398).

Faces, arêtes et sommets recomptés sur les sommets en 3D, relation d'Euler, arêtes cachées retrouvées par le calcul
des faces vues, tangence des génératrices du cône, erreurs des élèves (faces cachées oubliées, tirets non comptés,
sommet caché oublié, cylindre pris pour une boule, cône à deux bases).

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
# ---------------------------------------------------------------- outils propres au quiz 398
scan_relations(0)
SO, FL, CX, TG, OB = FM.SOLIDES, FM.FLECHES, FM.CROIX, FM.TIGES, FM.OBJETS


def lg(p, q):
    return math.hypot(q[0] - p[0], q[1] - p[1])


def compte(sol):
    """(faces, arêtes, sommets) recomptés sur le polyèdre en 3D."""
    return len(sol["faces"]), len(sol["aretes"]), len(sol["S3"])


V.ok(not any(re.search(r"\$[A-D]\$", c_) for q_ in V.QUESTIONS if q_["type"] in ("qcm", "associer")
             for c_ in q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", [])),
     "qcm et associer : aucun nom A, B, C ou D, que le site donne déjà aux boutons")

# ---------------------------------------------------------------- les solides dessinés
POLY = [(n_, s_) for n_, L_ in SO.items() for s_ in L_ if "faces" in s_]
err = [n_ for n_, s_ in POLY if compte(s_)[0] - compte(s_)[1] + compte(s_)[2] != 2
       or compte(s_) != {"pavé droit": (6, 12, 8), "pyramide": (5, 8, 5)}[s_["genre"]]
       or any(len(v_) != 2 for v_ in s_["voisines"].values())]
V.ok(not err and len(POLY) == 14, f"{len(POLY)} polyèdres : pavés (6 faces, 12 arêtes, 8 sommets), pyramides (5, 8, 5), relation d'Euler, chaque arête entre deux faces {err}")
err = []
for n_, s_ in POLY:
    cach = set(s_["cachees"])
    commun = set.intersection(*[set(e_) for e_ in cach]) if cach else set()
    if s_["genre"] == "pavé droit" and not (len(cach) == 3 and commun == {4} and [i_ for i_, v_ in enumerate(s_["vues"]) if v_] == [0, 3, 5]):
        err.append(n_)
    if s_["genre"] == "pyramide" and not (len(cach) == 3 and commun == {3} and [i_ for i_, v_ in enumerate(s_["vues"]) if v_] == [1, 2]):
        err.append(n_)
V.ok(not err, f"faces vues calculées (devant, dessus, droite ; pyramide : devant, droite) ; les 3 arêtes cachées en tirets partent du sommet caché {err}")
CONES = [s_ for L_ in SO.values() for s_ in L_ if s_["genre"] == "cône" and "S" in s_]
V.ok(len(CONES) == 6 and all(abs(c_["h"] * (c_["T"][0][1] - c_["c"][1]) / c_["ry"] ** 2 - 1) < 1e-9 and abs(c_["T"][0][1] - c_["T"][1][1]) < 1e-9 for c_ in CONES),
     "cônes : génératrices tangentes à l'ellipse de base (contact à ry²/h au-dessus du centre), symétriques")

# ================================================================ quiz 1
V.titre("Quiz 1 : solides à faces plates, solides ronds")
PLATS = {"cube", "pavé droit", "pyramide"}
q = Q["q1"]
g1 = {L_: [s_["genre"] for s_ in SO["q1_enonce"]][i_] for i_, L_ in enumerate("EFGH")}
V.cle(q, [g1[re.search(r"\$(\w)\$", c_)[1]] in PLATS for c_ in q["choix"]])
V.ok(g1 == OB["q1_enonce"] == OB["q1_corrige"] == {"E": "cylindre", "F": "pavé droit", "G": "cône", "H": "boule"} and [s_["genre"] for s_ in SO["q1_corrige"]] == list(g1.values()),
     f"q1 : solides dessinés dans l'ordre {list(g1.values())} ; un seul n'a que des faces plates")

q = Q["q2"]
py = SO["q2_enonce"][0]


def plane(S3, f):
    if len(f) == 3:
        return True
    n_ = FM._cross(FM._sub(S3[f[1]], S3[f[0]]), FM._sub(S3[f[2]], S3[f[0]]))
    return all(abs(FM._dot(n_, FM._sub(S3[j_], S3[f[0]]))) < 1e-9 for j_ in f)


V.vf(q, py["genre"] == "pyramide" and all(plane(py["S3"], f_) for f_ in py["faces"]))
V.ok(compte(py) == (5, 8, 5) and sum(len(f_) == 3 for f_ in py["faces"]) == 4 and "$4$ triangles" in " ".join(textes(FIG["q2_corrige"])),
     "q2 : 4 triangles et 1 carré, tous plans ; la pointe est le sommet où arrivent 4 arêtes")

q = Q["q3"]
o3 = OB["q3_enonce"]
NOMS = {"une boule": "boule", "un cylindre": "cylindre", "un cône": "cône", "un pavé droit": "pavé droit"}
dessin3 = {o_: s_["genre"] for o_, s_ in zip(q["gauche"], SO["q3_enonce"])}
app = [[NOMS[d_] == dessin3[g_] for d_ in q["droite"]] for g_ in q["gauche"]]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and list(o3) == q["gauche"] and [NOMS[v_] for v_ in o3.values()] == list(dessin3.values()),
     f"q3 : objets dessinés avec la forme de leur solide {dessin3} ; appariement unique")

q = Q["q4"]
ROULE = {"boule": "dans tous les sens", "cylindre": "tout droit", "cône": "en rond"}
g4 = [s_["genre"] for s_ in SO["q4_enonce"]]
V.vf(q, ROULE["cylindre"] == ROULE["boule"])
V.ok(g4 == ["cylindre", "boule"] and SO["q4_enonce"][0].get("couche") and FIG["q4_corrige"].count("Stealth") >= 9,
     "q4 : un cylindre couché et une boule ; au corrigé, la double flèche du cylindre et les huit flèches de la boule")

q = Q["q5"]
co = SO["q5_enonce"][0]


def phrase_q5(c_):
    if "deux bases" in c_:
        return co["bases"] == 2
    if "base plate" in c_:
        return co["bases"] == 1
    if "pointe" in c_:
        return "S" in co
    if "rouler" in c_:
        return co["genre"] in ROULE
    if "que des faces plates" in c_:
        return co["genre"] in PLATS
    raise ValueError(c_)


V.cle(q, [phrase_q5(c_) for c_ in q["choix"]])
V.ok(co["genre"] == "cône" and co["bases"] == 1, f"q5 : cône à une base ; phrases {[phrase_q5(c_) for c_ in q['choix']]}")

# ================================================================ quiz 2
V.titre("Quiz 2 : faces, arêtes, sommets ; compter ; ce qu'on ne voit pas")
q = Q["r1"]
p1_ = SO["r1_enonce"][0]
P1_ = p1_["P"]
tip = FL["r1_enonce"][1]
vise = [e_ for e_ in p1_["aretes"] if lg(tip, ((P1_[e_[0]][0] + P1_[e_[1]][0]) / 2, (P1_[e_[0]][1] + P1_[e_[1]][1]) / 2 - .07)) < 1e-9]
V.vf(q, len(vise) == 1 and len(p1_["voisines"][vise[0]]) == 2 and min(lg(tip, p_) for p_ in P1_) > .5)
V.ok(vise == [(0, 1)] and sorted(p1_["voisines"][(0, 1)]) == [0, 2] and not p1_["vues"][2],
     "r1 : la flèche vise le milieu de l'arête du bas, loin des sommets ; ses deux faces : devant (vue) et dessous (cachée)")

q = Q["r2"]
p2_ = SO["r2_enonce"][0]
V.cle(q, [nombres(c_)[0] == compte(p2_)[0] for c_ in q["choix"]])
fausses2 = sorted(nombres(c_)[0] for c_ in q["choix"] if nombres(c_)[0] != compte(p2_)[0])
V.ok(fausses2 == sorted([sum(p2_["vues"]), compte(p2_)[1], compte(p2_)[0] - 2]),
     f"r2 : 6 faces recomptées ; pièges : les {sum(p2_['vues'])} faces vues, les {compte(p2_)[1]} arêtes, les 4 faces du tour")

q = Q["r3"]
p3_ = SO["r3_enonce"][0]
V.ok(nombres(q["etapes"][3]) == [compte(p3_)[2]] and CX["r3_corrige"] == SO["r3_corrige"][0]["P"] and len(CX["r3_corrige"]) == 8
     and "même cachés" in q["etapes"][2] and "croix" in q["etapes"][0],
     "r3 : 8 sommets recomptés ; une croix sur chacun au corrigé, sommet caché compris ; marquer, continuer, s'arrêter, compter")
V.ok(all(not re.search(r"\$\.", e_) and e_.endswith(".") for e_ in q["etapes"]), "r3 : étapes terminées par un point, jamais « $. »")

q = Q["r4"]
p4_ = SO["r4_enonce"][0]
V.vf(q, not set(p4_["cachees"]) <= set(p4_["aretes"]))
V.ok(len(p4_["cachees"]) == 3 and compte(p4_)[1] - len(p4_["cachees"]) == 9 and FIG["r4_corrige"].count("dash pattern") == 3,
     "r4 : les 3 tirets sont des arêtes du pavé (cachées) ; 9 traits pleins + 3 tirets = 12 arêtes")

q = Q["r5"]
t5e, t5c = TG["r5_enonce"], TG["r5_corrige"]
V.saisies(q, sp.Integer(len(t5c["tiges"]) - len(t5e["tiges"])))
V.ok(len(t5c["tiges"]) == 12 == len(t5c["aretes"]) and t5e["tiges"] == t5e["bas"] and len(t5e["tiges"]) == nombres(q["enonce"])[0] == 4
     and len(t5c["boules"]) == 8 and q["refusees"] == [str(len(t5c["tiges"])), str(len(t5e["tiges"])), str(len(t5c["tiges"]) + len(t5e["tiges"]))],
     "r5 : une tige par arête (12) ; 4 déjà posées en bas ; pièges : 12, 4, 12 + 4")

# ================================================================ données
V.titre("Données")
DON = ["Quel solide n'a que des faces plates", "La pyramide n'a que des faces plates, même si elle a une pointe",
       "Associer chaque objet au solide qu'il rappelle", "Le cylindre roule dans tous les sens, comme la boule",
       "Cocher les phrases justes sur ce cône", "La flèche montre une arête du pavé droit",
       "Sur combien de faces différentes peut-on la poser", "Ranger les étapes pour compter les sommets de ce pavé droit",
       "les traits en tirets ne sont pas des arêtes", r"On a déjà mis en place les $4$ tiges du carré du bas"]
DEJA = ["Le **cube**, le **pavé droit** et la **pyramide** n’ont que des faces plates.",
        "La **boule** roule dans tous les sens. Le **cylindre** et le **cône** ont aussi une base plate en forme de disque.",
        "Une **face** est une surface plate du solide. On peut poser le solide sur une face.",
        "Une **arête** est un bord : là où deux faces se touchent.",
        "Un **sommet** est un coin : là où des arêtes se rejoignent.",
        "Je compte les faces de devant, puis celles qui sont cachées. Je marque ce que j’ai déjà compté pour ne pas compter deux fois.",
        "Comme le cube, il a 6 faces, 12 arêtes et 8 sommets, mais ses faces sont des rectangles.",
        "4 faces triangulaires + 1 base carrée = 5 faces. Elle a 8 arêtes et 5 sommets.",
        "Sur un dessin, les arêtes cachées sont en **tirets**. Elles existent quand même : je les compte. Avec un vrai solide, je le tourne pour tout voir.",
        "Un dé est un cube, une boîte à chaussures est un pavé droit, une boîte de conserve est un cylindre, une balle est une boule."]
controle_donnees(DON, DEJA, "10 phrases des sources : les solides à faces plates, la boule qui roule, la face, l'arête, le sommet, compter en marquant, le pavé, la pyramide, les tirets, les objets du quotidien")
controle_nombres()
interdits_enonces({"q1_enonce": ["cylindre", "pavé", "cône", "boule"], "q2_enonce": ["face", "plate", "sommet"],
                   "q3_enonce": ["boule", "cylindre", "cône", "pavé"], "q4_enonce": ["roule", "sens"], "q5_enonce": ["base", "pointe", "disque"],
                   "r1_enonce": ["arête", "face"], "r2_enonce": ["6", "face"], "r3_enonce": ["8", "sommet"], "r4_enonce": ["12", "arête"],
                   "r5_enonce": ["8", "12", "tige"]})

# ================================================================ figures
fin_figures()
V.fin()
