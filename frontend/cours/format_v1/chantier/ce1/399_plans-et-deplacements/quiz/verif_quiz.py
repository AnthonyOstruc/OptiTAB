# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Plans et déplacements » (CE1, notion 399).

Pièces voisines recalculées sur les murs communs, distances près / loin recalculées sur le plan, trajets simulés
case par case avec le regard du pion, ordre des instructions unique, erreurs des élèves (droite du plan au lieu de
la droite du pion, tourner pris pour avancer, repère oublié, dernier pas oublié).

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
# ---------------------------------------------------------------- outils propres au quiz 399
scan_relations(0)
ZO, VU, FO, PI, TR, GR, ET = FM.ZONES, FM.VUES, FM.FORMES, FM.PIONS, FM.TRAJETS, FM.GRILLES, FM.ETOILES
PRES, LOIN = 1.5, 2.5
SENS = {"droite": 0, "haut": 90, "gauche": 180, "bas": 270}


def lg(p, q):
    return math.hypot(q[0] - p[0], q[1] - p[1])


def voisines(Z, a, b):
    """Deux zones rectangulaires ont un mur commun de longueur non nulle."""
    ra, rb = Z[a]["r"], Z[b]["r"]
    if abs(ra[2] - rb[0]) < 1e-9 or abs(rb[2] - ra[0]) < 1e-9:
        return min(ra[3], rb[3]) - max(ra[1], rb[1]) > 1e-9
    if abs(ra[3] - rb[1]) < 1e-9 or abs(rb[3] - ra[1]) < 1e-9:
        return min(ra[2], rb[2]) - max(ra[0], rb[0]) > 1e-9
    return False


def executer(depart_, a, instructions, grille=None):
    """Simule le pion : « avance de n » change de case dans le sens du regard ; « tourne à droite / gauche » change le
    regard d'un quart de tour, sur place. Renvoie (case, regard, cases visitées) ou None s'il sort de la grille."""
    x, y = depart_
    vus = [(x, y)]
    for ins in instructions:
        if "avance" in ins.lower():
            u = (round(math.cos(math.radians(a))), round(math.sin(math.radians(a))))
            for _ in range(nombres(ins)[0]):
                x, y = x + u[0], y + u[1]
                vus.append((x, y))
                if grille and not (0 <= x < grille[0] and 0 <= y < grille[1]):
                    return None
        elif "droite" in ins:
            a = (a - 90) % 360
        elif "gauche" in ins:
            a = (a + 90) % 360
        else:
            raise ValueError(ins)
    return (x, y), a % 360, vus


V.ok(not any(re.search(r"\$[A-D]\$", c_) for q_ in V.QUESTIONS if q_["type"] in ("qcm", "associer")
             for c_ in q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", [])),
     "qcm et associer : aucun nom A, B, C ou D, que le site donne déjà aux boutons")

# ================================================================ quiz 1
V.titre("Quiz 1 : le plan, près ou loin")
q = Q["s1"]
Z1 = ZO["s1_enonce"]
entre = [n_ for n_ in Z1 if n_ not in ("cuisine", "chambre") and voisines(Z1, n_, "cuisine") and voisines(Z1, n_, "chambre")]
def piece(c_):
    return re.sub(r"^(la |le |l')", "", c_)


V.cle(q, [piece(c_) in entre for c_ in q["choix"]])
V.ok(entre == ["salle de bain"] and all(piece(c_) in Z1 for c_ in q["choix"])
     and ZO["s1_corrige"] == Z1 and not voisines(Z1, "cuisine", "chambre"),
     f"s1 : pièces voisines recalculées sur les murs communs ; entre la cuisine et la chambre : {entre} ; tous les choix sont des pièces du plan")

q = Q["s2"]
v2 = VU["s2_corrige"]
V.vf(q, v2["objet"].endswith("ronde") and v2["dessus"]["forme"] == "disque")
V.ok(abs(2 * v2["dessus"]["r"] - v2["plateau"]) < 1e-9 and "dessus" not in VU["s2_enonce"],
     "s2 : le disque du corrigé a le diamètre du plateau ; l'énoncé ne montre que la vue de côté")

q = Q["s3"]
F3 = FO["s3_enonce"]
OBJ = {"une assiette": "disque", "un dé": "carré", "une règle": "rectangle", "une part de pizza": "secteur"}
app = [[OBJ[g_] == F3[re.search(r"\$(\w)\$", d_)[1]] for d_ in q["droite"]] for g_ in q["gauche"]]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and FO["s3_corrige"] == F3 and len(set(F3.values())) == 4,
     f"s3 : formes vues de dessus {F3} ; appariement unique")

q = Q["s4"]
Z4 = ZO["s4_enonce"]
d_fe, d_po = lg(Z4["frigo"]["c"], Z4["fenêtre"]["c"]), lg(Z4["frigo"]["c"], Z4["porte"]["c"])
V.vf(q, d_fe < PRES and d_po < PRES)
V.ok(d_fe < PRES < LOIN < d_po, f"s4 : frigo à {d_fe:.2f} de la fenêtre (près), à {d_po:.2f} de la porte (loin)")

q = Q["s5"]
Z5 = ZO["s5_enonce"]


def phrase_s5(c_):
    m_ = re.fullmatch(r"L[ae] (.+?) est (près|loin) d[eu] ?(?:la |l')?(.+)\.", c_)
    a_ = m_[1]
    b_ = {"banc": "banc"}.get(m_[3], m_[3])
    d_ = lg(Z5[a_]["c"], Z5[b_]["c"])
    assert d_ < PRES or d_ > LOIN, (c_, d_)
    return (d_ < PRES) == (m_[2] == "près")


V.cle(q, [phrase_s5(c_) for c_ in q["choix"]])
dist5 = sorted(round(lg(Z5[a_]["c"], Z5[b_]["c"]), 2) for a_, b_ in (("banc", "fontaine"), ("toboggan", "entrée"), ("bac à sable", "entrée"), ("fontaine", "entrée"), ("toboggan", "banc")))
V.ok(ZO["s5_corrige"] == Z5, f"s5 : distances recalculées sur le plan {dist5} (près < {PRES}, loin > {LOIN}) ; phrases {[phrase_s5(c_) for c_ in q['choix']]}")

# ================================================================ quiz 2
V.titre("Quiz 2 : le pion et son regard, les trajets")
q = Q["t1"]
p1e, p1c = PI["t1_enonce"][0], PI["t1_corrige"][0]
case1, a1, _ = executer(p1e["case"], p1e["a"], ["tourne à droite"])
V.vf(q, case1 == (p1e["case"][0] + 1, p1e["case"][1]))
V.ok(p1e["a"] == SENS["gauche"] and case1 == p1e["case"] == p1c["case"] and a1 == p1c["a"] == SENS["haut"],
     "t1 : regard vers la gauche ; après un quart de tour à droite, même case, regard vers le haut (pion du corrigé)")

q = Q["t2"]
p2e, p2c = PI["t2_enonce"][0], PI["t2_corrige"][0]
_, a2, _ = executer(p2e["case"], p2e["a"], ["tourne à gauche"])


def sens_t2(c_):
    if c_.startswith("toujours"):
        return p2e["a"]
    return SENS[re.search(r"vers (?:la |le )(\w+)", c_)[1]]


V.cle(q, [sens_t2(c_) == a2 for c_ in q["choix"]])
V.ok(p2e["a"] == SENS["bas"] and a2 == p2c["a"] == SENS["droite"] and sens_t2(q["choix"][1]) == (p2e["a"] - 90) % 360,
     "t2 : regard vers le bas puis quart de tour à gauche : vers la droite du plan ; piège : la gauche du plan (sa droite)")

q = Q["t3"]
p3 = PI["t3_enonce"][0]
g3, e3 = GR["t3_enonce"], ET["t3_enonce"]
V.ok("haut" in q["etapes"][0] and p3["a"] == SENS["haut"], "t3 : départ en D, regard vers le haut")
arrivees = [list(perm_) for perm_ in itertools.permutations(q["etapes"][1:]) if (r_ := executer(p3["case"], p3["a"], perm_, g3)) and r_[0] == e3]
V.ok(arrivees == [q["etapes"][1:]] and TR["t3_corrige"] == [(0, 0), (0, 3), (2, 3)] and executer(p3["case"], p3["a"], q["etapes"][1:])[2][-1] == e3,
     f"t3 : sur les {math.factorial(3)} ordres des instructions, un seul mène à l'étoile {e3} ; trajet du corrigé conforme")
V.ok(all(not re.search(r"\$\.", e_) and e_.endswith(".") for e_ in q["etapes"]), "t3 : étapes terminées par un point, jamais « $. »")

q = Q["t4"]
p4e, p4c = PI["t4_enonce"][0], PI["t4_corrige"][0]
case4, a4, _ = executer(p4e["case"], p4e["a"], ["tourne à gauche", "tourne à gauche"])
V.vf(q, a4 == SENS["gauche"])
V.ok(p4e["a"] == SENS["droite"] and case4 == p4e["case"] == p4c["case"] and a4 == p4c["a"], "t4 : deux quarts de tour à gauche : demi-tour sur la même case")

q = Q["t5"]
p5 = PI["t5_enonce"][0]
ins5 = [m_.strip() for m_ in q["enonce"].split(" : ", 1)[1].split(". ")[0].split(",")]
fin5, a5, vus5 = executer(p5["case"], p5["a"], ins5, GR["t5_enonce"])
V.saisies(q, sp.Integer(fin5[1] - p5["case"][1]))
n5 = [nombres(i_)[0] for i_ in ins5 if "avance" in i_]
V.ok(len(ins5) == 5 and fin5 == PI["t5_corrige"][1]["case"] and a5 == PI["t5_corrige"][1]["a"] == SENS["bas"]
     and TR["t5_corrige"] == [(0, 0), (0, 4), (2, 4), (2, 3)] and q["refusees"] == [str(n5[0]), str(n5[0] + n5[2]), str(sum(n5))],
     f"t5 : trajet simulé case par case, arrivée {fin5} en regardant vers le bas ; pièges : {n5[0]} (dernier pas oublié), {n5[0] + n5[2]} (pas ajouté), {sum(n5)} (tout additionné)")

# ================================================================ données
V.titre("Données")
DON = ["quelle pièce est entre la cuisine et la chambre", "cette table ronde, vue de dessus, est dessinée par un disque",
       "Associer chaque objet à son dessin vu de dessus", "le frigo est près de la fenêtre, donc il est aussi près de la porte",
       "Sur ce plan du parc, cocher les phrases justes", "« Tourne à droite » le fait aller sur la case de droite",
       "Le pion regarde vers le bas. Il tourne à gauche", "du programme qui mène le pion de $D$ à l'étoile",
       "puis encore « tourne à gauche »", r"avance de $4$, tourne à droite, avance de $2$, tourne à droite, avance de $1$"]
DEJA = ["Un **plan** montre les lieux **vus de dessus**, en gardant seulement l’essentiel.",
        "Je lis le nom de chaque zone ou la **légende**. Je regarde ensuite qui est à côté de qui.",
        "L’armoire est loin de la porte, mais elle est près du mur du fond.",
        "La flèche du pion montre **où il regarde**. C’est ce regard qui compte pour avancer et pour tourner.",
        "le pion va tout droit, dans le sens de son regard, de 3 cases.",
        "Il ne change pas de case, seul son regard change.",
        "Quand le pion regarde vers le bas, sa droite est à gauche sur le plan. Je me mets à sa place.",
        "Le pion arrive 2 cases au-dessus et 3 cases à droite de D.",
        "J’écris d’abord le départ et le regard, puis les instructions une par une",
        "Pour vérifier, je refais le trajet pas à pas, ou je le fais suivre par un camarade."]
controle_donnees(DON, DEJA, "10 phrases des sources : le plan vu de dessus, la légende, l'armoire et deux repères, le regard du pion, avancer, tourner sur place, la droite du pion, le trajet exemple, écrire un programme, vérifier")
controle_nombres()
interdits_enonces({"s1_enonce": ["entre", "touche"], "s2_enonce": ["dessus", "disque"], "s3_enonce": ["assiette", "dé", "règle", "pizza"],
                   "s4_enonce": ["près", "loin"], "s5_enonce": ["près", "loin"], "t1_enonce": ["haut", "tourne"], "t2_enonce": ["droite", "gauche"],
                   "t3_enonce": ["3", "2", "avance"], "t4_enonce": ["gauche", "demi"], "t5_enonce": ["3", "4", "avance"]})

# ================================================================ figures
fin_figures()
V.fin()
