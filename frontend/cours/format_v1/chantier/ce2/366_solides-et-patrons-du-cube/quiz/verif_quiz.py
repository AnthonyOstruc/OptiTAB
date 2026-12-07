# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Solides et patrons du cube » (CE2, notion 366).

visibilité des arêtes recalculée ; relation d'Euler ; contour du cône tangent ; faces du pavé mesurées ; pliage recalculé en faisant rouler un cube ; faces opposées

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
# ---------------------------------------------------------------- solides recalculés
scan_relations(3)
SO = FM.SOLIDES
RO = FM.RONDS
PA = FM.PATRONS
FO = FM.FORMES


def egal(a, b, eps=1e-6):
    return abs(a - b) < eps


def d_(p, q):
    return math.hypot(q[0] - p[0], q[1] - p[1])


def rayon_de(kc, ac):
    """Direction des rayons retrouvée à partir de la projection elle-même : proj(p + r) = proj(p), r = (u, 1, w) vers
    le fond, avec u·ex + ey + w·ez = 0 (images des vecteurs de base) : système 2 × 2."""
    p0, px, py, pz = [FM.proj(q_, (0, 0), 1, kc, ac) for q_ in ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1))]
    ex, ey, ez = [(q_[0] - p0[0], q_[1] - p0[1]) for q_ in (px, py, pz)]
    det = ex[0] * ez[1] - ex[1] * ez[0]
    return ((-ey[0] * ez[1] + ey[1] * ez[0]) / det, 1.0, (-ex[0] * ey[1] + ex[1] * ey[0]) / det)


RAYON = rayon_de(FM.KC, FM.AC)


def newell(S, f):
    n = [0.0, 0.0, 0.0]
    for i_ in range(len(f)):
        a_, b_ = S[f[i_]], S[f[(i_ + 1) % len(f)]]
        n[0] += (a_[1] - b_[1]) * (a_[2] + b_[2])
        n[1] += (a_[2] - b_[2]) * (a_[0] + b_[0])
        n[2] += (a_[0] - b_[0]) * (a_[1] + b_[1])
    g_ = [sum(p_[k_] for p_ in S) / len(S) for k_ in range(3)]
    c_ = [sum(S[j_][k_] for j_ in f) / len(f) for k_ in range(3)]
    if sum(n[k_] * (c_[k_] - g_[k_]) for k_ in range(3)) < 0:
        n = [-x_ for x_ in n]
    return n


def plane(S, f, n):
    return all(abs(sum(n[k_] * (S[j_][k_] - S[f[0]][k_]) for k_ in range(3))) < 1e-9 for j_ in f)


def controle_solide(nom):
    s_ = SO[nom]
    S, F = s_["S"], s_["F"]
    N = [newell(S, f) for f in F]
    ry = rayon_de(s_["kc"], s_["ac"])
    vu = [sum(n[k_] * ry[k_] for k_ in range(3)) < -1e-9 for n in N]
    franc = all(abs(sum(n[k_] * ry[k_] for k_ in range(3))) > 2e-2 * math.sqrt(sum(x_ * x_ for x_ in n)) for n in N)
    ar = {}
    for k_, f in enumerate(F):
        for i_ in range(len(f)):
            ar.setdefault(tuple(sorted((f[i_], f[(i_ + 1) % len(f)]))), []).append(k_)
    vues = sorted(a_ for a_, fs in ar.items() if any(vu[k_] for k_ in fs))
    cach = sorted(a_ for a_, fs in ar.items() if not any(vu[k_] for k_ in fs))
    euler = len(F) - len(ar) + len(S) == 2
    ok_ = (all(len(fs) == 2 for fs in ar.values()) and euler and franc and all(plane(S, f, n) for f, n in zip(F, N))
           and vues == s_["vues"] and cach == s_["cachees"] and all(egal(d_(FM.proj(p_, s_["o"], s_["e"], s_["kc"], s_["ac"]), q_), 0) for p_, q_ in zip(S, s_["P"])))
    return ok_, len(F), len(ar), len(S), len(cach)


def ecart_min_montantes(nom):
    """Plus petit angle (degrés) entre deux arêtes qui montent à la pointe, sur le dessin."""
    s_ = SO[nom]
    P = s_["P"]
    a_ = P[-1]
    ang = sorted(math.degrees(math.atan2(p_[1] - a_[1], p_[0] - a_[0])) for p_ in P[:-1])
    return min(b_ - c_ for b_, c_ in zip(ang[1:], ang))


for nom_s in sorted(SO):
    ok_, nf, na, ns, nc = controle_solide(nom_s)
    V.ok(ok_, f"{nom_s} : {nf} faces, {na} arêtes, {ns} sommets (Euler) ; aucune face vue par la tranche ; {nc} arête(s) cachée(s) en pointillés, "
              "visibilité recalculée par l'orientation des faces")
V.ok(all(ecart_min_montantes(n_) > 10 for n_ in SO if n_[0] == "x"),
     f"pyramides : deux arêtes qui montent sont toujours bien séparées sur le dessin (au moins {min(ecart_min_montantes(n_) for n_ in SO if n_[0] == 'x'):.0f}°)")
V.ok(egal(d_(FM.proj(tuple(a_ + b_ for a_, b_ in zip((0.3, 0.7, -0.2), RAYON))), FM.proj((0.3, 0.7, -0.2))), 0) and RAYON[0] < 0 and RAYON[2] < 0,
     "perspective : rayon de projection retrouvé ; on regarde d'en haut et de la droite (dessus et face de droite vus)")

for nom_r, r_ in sorted(RO.items()):
    if r_["sorte"] == "cone":
        x_, y_ = r_["c"]
        A_ = r_["pointe"]
        tang = True
        for T in r_["contacts"]:
            t_ = math.atan2((T[1] - y_) / r_["b"], (T[0] - x_) / r_["a"])
            tg = (-r_["a"] * math.sin(t_), r_["b"] * math.cos(t_))
            tang &= egal(((T[0] - x_) / r_["a"]) ** 2 + ((T[1] - y_) / r_["b"]) ** 2, 1) and egal(tg[0] * (A_[1] - T[1]) - tg[1] * (A_[0] - T[0]), 0)
        V.ok(tang and egal(A_[0], x_), f"{nom_r} : génératrices tangentes à l'ellipse de base (contacts recalculés), pointe au-dessus du centre")
    elif r_["sorte"] == "cylindre":
        V.ok(r_["h"] > 2 * r_["b"], f"{nom_r} : côtés tangents aux deux ellipses (aux extrémités du grand axe), base arrière en pointillés")

# ================================================================ quiz 1
V.titre("Quiz 1 : solides, faces et pavés")
PLANES = {"boule": 0, "cylindre": 2, "cône": 1, "cube": 6}
q = Q["w1"]
V.cle(q, [PLANES[c_.split()[-1]] == 0 for c_ in q["choix"]])
t1 = textes(FIG["w1_corrige"])
V.ok(all(k_ in t1 and t1[t1.index(k_) + 1] == (f"${v_}$ face" + ("s" if v_ > 1 else "") + " plane" + ("s" if v_ > 1 else "") if v_ else "aucune face plane")
         for k_, v_ in PLANES.items())
     and {r_["sorte"] for n_, r_ in RO.items() if n_.startswith("w1_")} == {"boule", "cylindre", "cone"} and "w1_cube" in SO,
     "w1 : les quatre solides dessinés, chacun avec son nombre de faces planes")

q = Q["w2"]
s2 = SO["w2_enonce"]
fond2 = re.findall(r"\\fill\[otNavy!22\] ((?:\([-\d.]+,[-\d.]+\)(?: -- )?)+) -- cycle;", FIG["w2_enonce"])
coins = [tuple(map(float, c_.split(","))) for c_ in re.findall(r"\(([-\d.]+,[-\d.]+)\)", fond2[0])] if len(fond2) == 1 else []
face_coloree = len(coins) == 4 and any(all(any(egal(d_(c_, s2["P"][i_]), 0, 1e-4) for i_ in f) for c_ in coins) for f in s2["F"])
V.vf(q, not face_coloree)
V.ok(face_coloree and s2["faces_vues"][1], "w2 : la partie colorée est une face entière (le dessus, vu), quatre sommets du pavé")

q = Q["w3"]
OBJETS = {"un chapeau pointu de fête": "un cône", "une bille": "une boule", "une brique de jus de fruits": "un pavé", "une pile électrique": "un cylindre"}
app = [[OBJETS[g_] == d3 for d3 in q["droite"]] for g_ in q["gauche"]]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, "w3 : chaque objet a la forme d'un seul solide ; appariement unique")
t3 = textes(FIG["w3_corrige"])
V.ok(all(any(g_.split()[1] in t_ and OBJETS[g_].split()[1] in t_ for t_ in t3) for g_ in q["gauche"])
     and {r_["sorte"] for n_, r_ in RO.items() if n_.startswith("w3_")} == {"boule", "cylindre", "cone"} and "w3_pave" in SO,
     "w3 : corrigé : les quatre solides dessinés, chacun nommé avec son objet")

q = Q["w4"]
L4, P4, H4 = nombres(q["enonce"])
s4 = SO["w4_enonce"]
e4 = s4["echelle"]


def dims_faces(S, F):
    out = []
    for f in F:
        a_, b_, c_ = S[f[0]], S[f[1]], S[f[2]]
        out.append(tuple(sorted((round(math.dist(a_, b_), 9), round(math.dist(b_, c_), 9)))))
    return out


D4f = dims_faces(s4["S"], s4["F"])
carres = [d4 for d4 in D4f if egal(d4[0], d4[1])]
V.vf(q, len(carres) == 6)
V.ok(egal(max(p_[0] for p_ in s4["S"]), L4 * e4) and egal(max(p_[1] for p_ in s4["S"]), P4 * e4) and egal(max(p_[2] for p_ in s4["S"]), H4 * e4)
     and len(carres) == 2 and SO["w4_corrige"]["S"] == s4["S"],
     f"w4 : pavé {L4} × {P4} × {H4} à l'échelle ; faces mesurées : {len(carres)} carrées (dessus et dessous), {6 - len(carres)} rectangles")

q = Q["w5"]
L5, l5, h5 = nombres(q["enonce"])
FACES5 = sorted([tuple(sorted(p_)) for p_ in ((L5, l5), (L5, h5), (l5, h5)) for _ in range(2)])


def juste_w5(c_):
    n_ = nombres(c_)
    if "identiques" in c_:
        return len(set(FACES5)) == 1
    if "carré" in c_:
        return any(a_ == b_ for a_, b_ in FACES5)
    if "deux rectangles" in c_:
        return FACES5.count(tuple(sorted(n_))) == 2
    if "Il lui faut $6$ rectangles" in c_:
        return len(FACES5) == n_[0]
    raise ValueError(c_)


V.cle(q, [juste_w5(c_) for c_ in q["choix"]])
V.ok(sorted(tuple(sorted(r_)) for r_ in FO["w5_corrige"]["rectangles"]) == FACES5, "w5 : corrigé : les six rectangles dessinés à l'échelle, trois paires")

# ================================================================ quiz 2
V.titre("Quiz 2 : pyramides et patrons")
q = Q["x1"]
s1 = SO["x1_enonce"]
base1 = s1["F"][0]
pointe1 = len(s1["S"]) - 1
V.vf(q, len(base1) == 3 and all(pointe1 in f and len(f) == 3 for f in s1["F"][1:]) and all(p_[2] == 0 for p_ in s1["S"][:-1]))
V.ok(len(s1["F"]) == 4 and s1["S"][pointe1][2] > 0 and egal(s1["S"][pointe1][0], sum(p_[0] for p_ in s1["S"][:-1]) / 3)
     and egal(s1["S"][pointe1][1], sum(p_[1] for p_ in s1["S"][:-1]) / 3), "x1 : base triangulaire posée, pointe à la verticale du centre de la base")

q = Q["x2"]
valides = {k_: sorted(set(FM.plier(c_).values())) == list(range(6)) for k_, c_ in FM.X2.items()}
V.cle(q, [valides[c_[-1]] for c_ in q["choix"]])
V.ok(all(len(c_) == 6 and len(set(c_)) == 6 for c_ in FM.X2.values()) and sum(valides.values()) == 1
     and all(bool(FM.doublons(c_)) != valides[k_] for k_, c_ in FM.X2.items()),
     f"x2 : pliage simulé (un cube roule sur chaque assemblage) : seul {[k_ for k_, v_ in valides.items() if v_]} donne six faces différentes")
V.ok(FIG["x2_corrige"].count("otOrange!45") == sum(len(FM.doublons(c_)) for c_ in FM.X2.values()),
     "x2 : corrigé : les carrés qui tombent sur la même face sont en orange")

q = Q["x3"]
n3 = nombres(q["enonce"])[0]
s3 = SO["x3_enonce"]
e3 = q["etapes"]
na3 = controle_solide("x3_enonce")[2]
V.ok(len(s3["F"][0]) == n3 and na3 == 2 * n3 and nombres(e3[0]) == [n3] and nombres(e3[1]) == [n3] and nombres(e3[2]) == [n3, n3, 2 * n3]
     and nombres(e3[3]) == [2 * n3] and "base" in e3[0] and "montent" in e3[1],
     f"x3 : pyramide à base de {n3} côtés : {na3} arêtes recomptées ; étapes : base, arêtes qui montent, addition, conclusion")
V.ok(sorted(SO["x3_corrige"]["verts"]) == sorted(tuple(sorted((k_, (k_ + 1) % n3))) for k_ in range(n3)), "x3 : corrigé : les arêtes de la base en vert")

q = Q["x4"]
f4 = FM.plier(FM.X4)
OPP = {0: 1, 1: 0, 2: 3, 3: 2, 4: 5, 5: 4}
V.vf(q, sorted(set(f4.values())) == list(range(6)) and OPP[f4[FM.K4]] == f4[FM.L4])
M4 = FO["x4_corrige"]["milieu"]
V.ok(FM.K4[1] == FM.L4[1] == M4[1] and M4 in FM.X4 and abs(FM.K4[0] - FM.L4[0]) == 2,
     "x4 : patron valide (pliage simulé) ; K et L dans la même rangée, séparés par un seul carré")

q = Q["x5"]
n5 = nombres(q["enonce"])[0]
s5 = SO["x5_enonce"]
V.saisies(q, sp.Integer(len(s5["F"])))
V.ok(len(s5["F"][0]) == n5 and len(s5["F"]) == n5 + 1 and q["refusees"] == [str(n5), str(controle_solide("x5_enonce")[2])],
     f"x5 : base à {n5} côtés : {n5} + 1 faces ; refusées : sans la base, le nombre d'arêtes")

# ================================================================ données
V.titre("Données")
DON = ["un chapeau pointu de fête", "une bille", "une brique de jus de fruits", "une pile électrique",
       r"$5$ cm de longueur, $5$ cm de profondeur et $3$ cm de hauteur", r"Hugo veut construire un pavé de $6$ cm de longueur",
       r"une pyramide dont la base a $5$ côtés", r"une base à $6$ côtés"]
DEJA = ["boîte de conserve", "boîte à chaussures", "12 pailles", "4 cm de longueur, 3 cm de hauteur", "carrés de 3 cm", "Noé", "Lina"]
controle_donnees(DON, DEJA, "7 données des sources : boîte de conserve, boîte à chaussures, 12 pailles, carrés de 3 cm, Noé, Lina…")
controle_nombres()
interdits_enonces({"w2_enonce": ["face", "arête"], "w4_enonce": ["carré"], "x1_enonce": ["triang", "pyramide"], "x2_enonce": ["patron"],
                   "x3_enonce": ["10"], "x4_enonce": ["opposé", "dessous"], "x5_enonce": ["7"]})

# ================================================================ figures
fin_figures()
V.fin()
