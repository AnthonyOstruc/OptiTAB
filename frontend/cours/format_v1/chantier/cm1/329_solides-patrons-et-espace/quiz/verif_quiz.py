# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Solides, patrons et espace » (CM1, notion 329).

Vérifications : faces, arêtes et sommets recomptés sur les solides dessinés, arêtes cachées recalculées,
tangence des génératrices du cône, patrons testés par roulement d'un cube (six faces distinctes),
adresse et trajet exécutés pas à pas, cubes cachés et cubes à ajouter recomptés.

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
# ---------------------------------------------------------------- outils propres au quiz 329
scan_relations(10)
SO, CO, PA, PL, CU = FM.SOLIDES, FM.CONES, FM.PATRONS, FM.PLANS, FM.CUBES


def ent(t_):
    return [int(x_) for x_ in re.findall(r"(?<![\d{},])\d+(?![\d{])", t_)]


def recalcul(nom):
    """Faces vues et arêtes cachées recalculées ici (normales sortantes, œil dans la direction u)."""
    D = SO[nom]
    S, F, u = D["S"], D["F"], D["V"]["u"]
    g = [sum(p[k_] for p in S) / len(S) for k_ in range(3)]
    vues = []
    for f in F:
        a, b, c = S[f[0]], S[f[1]], S[f[2]]
        n = [(b[1] - a[1]) * (c[2] - a[2]) - (b[2] - a[2]) * (c[1] - a[1]), (b[2] - a[2]) * (c[0] - a[0]) - (b[0] - a[0]) * (c[2] - a[2]),
             (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])]
        m = [sum(S[i][k_] for i in f) / len(f) for k_ in range(3)]
        if sum(n[k_] * (m[k_] - g[k_]) for k_ in range(3)) < 0:
            n = [-x for x in n]
        vues.append(sum(n[k_] * u[k_] for k_ in range(3)) > 1e-9)
    ar = {}
    for k_, f in enumerate(F):
        for i in range(len(f)):
            ar.setdefault(tuple(sorted((f[i], f[(i + 1) % len(f)]))), []).append(k_)
    return vues, {e: any(vues[k_] for k_ in fs) for e, fs in ar.items()}


def sans_coincidence(nom):
    """Aucun sommet projeté sur une arête qui ne le contient pas, aucun couple de sommets confondus."""
    P = SO[nom]["P"]
    ar = SO[nom]["aretes"]
    for i, p in enumerate(P):
        for j, q in enumerate(P):
            if i < j and FM.dist(p, q) < .15:
                return False
        for a, b in ar:
            if i in (a, b):
                continue
            A, B = P[a], P[b]
            L = FM.dist(A, B)
            t_ = ((p[0] - A[0]) * (B[0] - A[0]) + (p[1] - A[1]) * (B[1] - A[1])) / L ** 2
            if 0 < t_ < 1 and abs((B[0] - A[0]) * (p[1] - A[1]) - (B[1] - A[1]) * (p[0] - A[0])) / L < .08:
                return False
    return True


def controle_solide(nom, faces, aretes, sommets):
    vues, ar = recalcul(nom)
    D = SO[nom]
    return (len(D["F"]) == faces and len(ar) == aretes and len(D["S"]) == sommets and vues == D["vues"] and ar == D["aretes"]
            and sans_coincidence(nom))


# ================================================================ quiz 1
V.titre("Quiz 1 : reconnaître et décrire les solides")
q = Q["j1"]
D1 = SO["j1_enonce"]
tri = all(len(f) == 3 for f in D1["F"])
base1 = [f for f in D1["F"] if all(abs(D1["S"][i][2]) < 1e-9 for i in f)]
apex = [i for i in range(len(D1["S"])) if base1 and i not in base1[0]]
V.cle(q, [c_ == "une pyramide" for c_ in q["choix"]] if tri and apex else [False] * 4)
V.ok(controle_solide("j1_enonce", 4, 6, 4) and sum(not v for v in D1["aretes"].values()) == 1 and len(base1) == 1 and len(apex) == 1
     and D1["S"][apex[0]][2] > 0 and all(apex[0] in f for f in D1["F"] if f is not base1[0]),
     "j1 : pyramide à base triangulaire (4 faces triangulaires, 6 arêtes, 4 sommets) ; 1 arête cachée recalculée ; aucun sommet sur une arête étrangère")

q = Q["j2"]
G2 = SO["j2_corrige"]["groupes"]
a2, l2 = ent(q["enonce"])
V.vf(q, sum(len(v) for v in G2.values()) * a2 == l2)
V.ok(controle_solide("j2_corrige", 6, 12, 8) and sorted(len(v) for v in G2.values()) == [4, 4, 4],
     "j2 : cube dessiné : 12 arêtes en 3 groupes de 4 arêtes parallèles ; 12 × 7 = 84")

q = Q["j3"]
nat = {}
for n_ in ("j3_pave", "j3_prisme"):
    F_ = SO[n_]["F"]
    nat[n_] = sorted(len(f) for f in F_)
V.ok(nat["j3_pave"] == [4] * 6 and nat["j3_prisme"] == [3, 3, 4, 4, 4] and CO["j3_cone"]["residu"] < 1e-6 and "j3_boule" in FM.BOULES
     and controle_solide("j3_pave", 6, 12, 8) and controle_solide("j3_prisme", 5, 9, 6),
     "j3 : pavé (6 faces rectangulaires), prisme (2 triangles + 3 rectangles), cône aux génératrices tangentes, boule")
app = [[i_ == j_ for j_ in range(4)] for i_ in range(4)]
V.ok([d_.split(" ", 1)[1] for d_ in q["droite"]] == ["pavé", "boule", "cône", "prisme droit"] and appariements(app) == 1,
     "j3 : les quatre solides du corrigé dans l'ordre des objets, appariement unique")

q = Q["j4"]
C4 = CO["j4_enonce"]
V.vf(q, False if C4["residu"] < 1e-6 else True)
deux_pi = 2 * math.pi
dans_arc = (C4["tb"] - C4["arriere"][0]) % deux_pi < (C4["arriere"][1] - C4["arriere"][0]) % deux_pi
V.ok(C4["residu"] < 1e-6 and not C4["base_vue"] and dans_arc,
     "j4 : cône : génératrices de contour tangentes à la base (résidu nul), arc arrière de la base en pointillés")

q = Q["j5"]
D5 = SO["j5_enonce"]
nf, na, ns = len(D5["F"]), len(D5["aretes"]), len(D5["S"])
lat = [f for f in D5["F"] if len(f) == 4]
bases = [f for f in D5["F"] if len(f) == 5]
sup = len(bases) == 2 and all(abs(D5["S"][bases[1][k_]][0] - D5["S"][bases[0][k_]][0]) < 1e-9
                              and abs(D5["S"][bases[1][k_]][1] - D5["S"][bases[0][k_]][1]) < 1e-9 for k_ in range(5))
V.cle(q, [nf == ent(q["choix"][0])[0], len(lat) == 0, na == ent(q["choix"][2])[0], ns == ent(q["choix"][3])[0], sup])
V.ok(controle_solide("j5_enonce", 7, 15, 10) and len(lat) == 5 and sum(not v for v in D5["aretes"].values()) == 3,
     "j5 : prisme à bases pentagonales : 7 faces, 15 arêtes, 10 sommets ; 3 arêtes cachées recalculées")

# ================================================================ quiz 2
V.titre("Quiz 2 : patrons, cubes et déplacements")


def plier(cases):
    """Roulement d'un cube sur les cases : face posée sur chaque case (recalcul indépendant)."""
    haut_bas = {}
    etat = {cases[0]: (0, 1, 2, 3, 4, 5)}   # bas, haut, nord, sud, est, ouest
    pile = [cases[0]]
    while pile:
        c_ = pile.pop()
        b, h, n, s_, e, o = etat[c_]
        for (di, dj), nv in (((1, 0), (e, o, n, s_, h, b)), ((-1, 0), (o, e, n, s_, b, h)),
                             ((0, 1), (n, s_, h, b, e, o)), ((0, -1), (s_, n, b, h, e, o))):
            v_ = (c_[0] + di, c_[1] + dj)
            if v_ in cases and v_ not in etat:
                etat[v_] = nv
                pile.append(v_)
    return {c_: etat[c_][0] for c_ in cases if c_ in etat}


q = Q["k1"]
P1 = PA["k1_enonce"]
f1 = plier(P1["cases"])
V.vf(q, len(P1["cases"]) == 6 and len(set(f1.values())) == 6 and len(P1["communs"]) == 5)
V.ok(f1 == P1["faces"] and PA["k1_corrige"]["faces"] == f1,
     f"k1 : roulement recalculé : six faces différentes {sorted(f1.values())} ; lettres du corrigé = paires de faces opposées")

q = Q["k2"]
et = PL["k2_enonce"]["etoile"]
V.cle(q, [c_ == et for c_ in q["choix"]])
nl2 = PL["k2_enonce"]["nl"]
V.ok("%s%d" % (et[0], nl2 + 1 - int(et[1])) in q["choix"] and "%s%s" % ("ABCDE"[4 - "ABCDE".index(et[0])], et[1]) in q["choix"],
     "k2 : pièges : lignes comptées depuis le haut (D3), colonnes comptées depuis la droite (B2)")

q = Q["k3"]
P3 = PA["k3_corrige"]
f3 = plier(P3["cases"])
V.ok(len(set(f3.values())) == 6 and len(P3["communs"]) == 5 and FIG["k3_corrige"].count("dash pattern=on 3pt off 2pt") == 5,
     "k3 : patron valable (roulement : 6 faces) ; 5 côtés communs, tous en pointillés de pli")
V.ok(q["etapes"][0].startswith("Tracer") and "Découper" in q["etapes"][1] and "plis" in q["etapes"][2] and "fermer" in q["etapes"][3]
     and q["etapes"][4].startswith("Fixer"), "k3 : ordre : tracer, découper, plier, fermer, fixer")

q = Q["k4"]
dep = re.search(r"en ([A-E]\d)", q["enonce"]).group(1)
reg0 = re.search(r"regarde vers l'(\w+)", q["enonce"]).group(1)
n1, n2 = ent(q["enonce"].split("Il arrive")[0])[-2:]
arr_ann = re.search(r"arrive en ([A-E]\d)", q["enonce"]).group(1)
reg_ann = re.search(r"regarde vers le (\w+)\.$", q["enonce"]).group(1)
dirs = {"est": (1, 0), "nord": (0, 1), "ouest": (-1, 0), "sud": (0, -1)}
gauche = {"est": "nord", "nord": "ouest", "ouest": "sud", "sud": "est"}
i_, j_ = "ABCDE".index(dep[0]), int(dep[1])
i_, j_ = i_ + n1 * dirs[reg0][0], j_ + n1 * dirs[reg0][1]
reg = gauche[reg0]
i_, j_ = i_ + n2 * dirs[reg][0], j_ + n2 * dirs[reg][1]
arr = "%s%d" % ("ABCDE"[i_], j_)
V.vf(q, arr == arr_ann and reg == reg_ann)
V.ok(arr == arr_ann == PL["k4_corrige"]["arrivee"] and reg == PL["k4_corrige"]["regard_final"] == "nord",
     f"k4 : programme exécuté pas à pas : {dep} → {arr}, regard {reg} (l'énoncé annonce {reg_ann})")

q = Q["k5"]
K5 = CU["k5_enonce"]
cub = K5["cubes"]
L5, l5, h5 = ent(q["enonce"])[:3]
total = L5 * l5 * h5
V.saisies(q, sp.Integer(total - len(cub)))
# cubes visibles : rendu point par point dans l'ordre du peintre
polys = K5["polys"]


def dedans(p, P):
    c_ = False
    for k_ in range(len(P)):
        a, b = P[k_], P[(k_ + 1) % len(P)]
        if (a[1] > p[1]) != (b[1] > p[1]) and p[0] < a[0] + (p[1] - a[1]) * (b[0] - a[0]) / (b[1] - a[1]):
            c_ = not c_
    return c_


xs = [p[0] for _, P in polys for p in P]
ys = [p[1] for _, P in polys for p in P]
vus = set()
pas = .02
x_ = min(xs)
while x_ < max(xs):
    y_ = min(ys)
    while y_ < max(ys):
        for cq, P in reversed(polys):
            if dedans((x_, y_), P):
                vus.add(cq)
                break
        y_ += pas
    x_ += pas
caches = sorted(set(cub) - vus)
V.ok(len(cub) == 11 and len(vus) == 8 and q["refusees"] == [str(total - len(vus)), str(total), str(len(cub))]
     and sorted(CU["k5_corrige"]["ajoutes"]) == sorted(set((i, j, k) for i in range(L5) for j in range(l5) for k in range(h5)) - set(cub)),
     f"k5 : 11 cubes dont {len(caches)} cachés {caches} (rendu recalculé) ; refusées : oubli des cachés (10), pavé entier (18), assemblage (11)")

interdits_enonces({"j1_enonce": [], "j4_enonce": [], "j5_enonce": [], "k1_enonce": [], "k2_enonce": ["D2"],
                   "k4_enonce": ["E3", "nord", "sud"], "k5_enonce": ["7", "11"]})

# ================================================================ données
V.titre("Données")
DON = [r"arête $7$ cm", r"$84$ cm", r"boîte à chaussures", r"bille", r"chapeau pointu", r"tente canadienne", r"pentagone",
       r"D2", r"B1", r"pavé de $3$ cubes de long"]
DEJA = [r"canette", r"ballon", r"cornet", r"$3$ cm", r"B5", r"A1", r"$27$"]
controle_donnees(DON, DEJA, "canette, ballon, cornet, 3 cm, B5, A1, 27")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
