# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Solides et patrons » (CM2, notion 307).

Faces vues et arêtes cachées recalculées ; aucune coïncidence de perspective ; sommets comptés et relation
d'Euler ; patrons pliés en trois dimensions ; faces opposées ; assemblages et vues recalculés ; reconstruction
unique à partir des vues ; ordre des étapes ; données absentes des sources.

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
VP = (-FM.CF, 1.0, -FM.SF)   # direction de projection de la perspective cavalière


def sous(a, b):
    return [a[i] - b[i] for i in range(3)]


def vect(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def scal(a, b):
    return sum(a[i] * b[i] for i in range(3))


def aretes(F):
    A = {}
    for k_, f_ in enumerate(F):
        for i in range(len(f_)):
            A.setdefault(tuple(sorted((f_[i], f_[(i + 1) % len(f_)]))), []).append(k_)
    return A


def cachees(S3, F):
    """Faces vues recalculées (normale sortante par produit vectoriel) ; arêtes cachées = leurs deux faces cachées."""
    g = [sum(p[k] for p in S3) / len(S3) for k in range(3)]
    vis = []
    for f_ in F:
        n = vect(sous(S3[f_[1]], S3[f_[0]]), sous(S3[f_[2]], S3[f_[0]]))
        c = [sum(S3[i][k] for i in f_) / len(f_) for k in range(3)]
        if scal(n, sous(c, g)) < 0:
            n = [-v for v in n]
        vis.append(scal(n, VP) < 0)
    return sorted(e for e, fs in aretes(F).items() if not any(vis[j] for j in fs))


def d_seg(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)))
    return math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy)


def nature(S3, F):
    """pyramide (un sommet commun à toutes les faces sauf une) ou prisme (deux bases à k côtés et k faces à 4 côtés)."""
    for v in range(len(S3)):
        hors = [f_ for f_ in F if v not in f_]
        if len(hors) == 1 and all(len(f_) == 3 for f_ in F if v in f_):
            return "pyramide", len(hors[0])
    k = [len(f_) for f_ in F]
    for b_ in set(k):
        if k.count(b_) >= 2 and len(F) == b_ + 2 and all(n_ == 4 for n_ in k if n_ != b_ or b_ == 4):
            return ("cube" if b_ == 4 and len({round(math.dist(S3[e[0]], S3[e[1]]), 6) for e in aretes(F)}) == 1 else "prisme"), b_
    return "autre", 0


SO = FM.SOLIDES
FO = FM.FORMES
scan_relations(12)

V.titre("Perspective : faces vues, arêtes cachées, coïncidences")
mauvais, proches = [], []
for nom_, (S3, F, vis, cach, vues, a_, o_) in SO.items():
    if cachees(S3, F) != cach or len(S3) - len(aretes(F)) + len(F) != 2:
        mauvais.append(nom_)
    P = [FM.P3(p, a_, o_) for p in S3]
    dm = min(d_seg(P[i], P[e[0]], P[e[1]]) for i in range(len(P)) for e in aretes(F) if i not in e)
    dv = min(math.dist(P[i], P[j]) for i in range(len(P)) for j in range(i))
    if dm < .15 or dv < .25:
        proches.append((nom_, round(dm, 3), round(dv, 3)))
V.ok(not mauvais, f"{len(SO)} solides : arêtes cachées (en pointillés) recalculées par les normales ; relation d'Euler S - A + F = 2 {mauvais}")
V.ok(not proches, f"aucune coïncidence de perspective : chaque sommet à plus de 1,5 mm des autres arêtes, sommets distincts {proches}")

# ================================================================ quiz 1
V.titre("Quiz 1 : solides, sommets, patrons du cube")
q = Q["m1"]
C1 = FO["m1_corrige"]
R1, H1, b1 = C1["R"], C1["H"], C1["b"]
xt, yt = C1["contact"]
V.vf(q, C1["faces_planes"] == 1 and C1["surface_courbe"])
V.ok(abs((xt / R1) ** 2 + (yt / b1) ** 2 - 1) < 1e-9 and abs(xt / R1 ** 2 * xt + yt / b1 ** 2 * (yt - H1)) < 1e-9,
     "m1 : génératrices du contour tangentes à l'ellipse de la base (point de contact recalculé)")

q = Q["m2"]
S3, F = SO["m2_enonce"][:2]
nat = nature(S3, F)
MAP = {"Une pyramide": "pyramide", "Un prisme droit": "prisme", "Un cône": "cône", "Un pavé droit": "pavé"}
V.cle(q, [MAP[c_] == nat[0] for c_ in q["choix"]])
V.ok(nat == ("pyramide", 6) and SO["m2_corrige"][:2] == SO["m2_enonce"][:2], "m2 : sommet commun à six triangles, une base à six côtés : pyramide à base hexagonale")

q = Q["m3"]
CLE = {"Le cube": "cube", "La pyramide à base triangulaire": "tri", "La pyramide à base pentagonale": "penta",
       "Le prisme droit à bases pentagonales": "prisme"}
NAT = {"cube": ("cube", 4), "tri": ("pyramide", 3), "penta": ("pyramide", 5), "prisme": ("prisme", 5)}
V.ok(all(nature(*SO["m3_enonce_" + c_][:2]) == NAT[c_] for c_ in NAT), "m3 : natures recalculées (cube, pyramides à base triangulaire et pentagonale, prisme à bases pentagonales)")
som = [len(SO["m3_enonce_" + CLE[g_]][0]) for g_ in q["gauche"]]
app = [[s_ == nombres(d_)[0] for d_ in q["droite"]] for s_ in som]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, f"m3 : sommets comptés {som}, appariement unique")
V.ok(all(FO["m3_corrige"][c_]["sommets"] == FO["m3_enonce"][c_]["sommets"] == FO["m3_enonce"][c_]["attendu"] for c_ in NAT),
     "m3 : la figure du corrigé marque tous les sommets, cachés compris")

q = Q["m4"]
cases4 = FO["m4_enonce"]["cases"]
sup = FM.superposees(cases4)
V.vf(q, not sup)
bloc = any({(x_ + 1, y_), (x_, y_ + 1), (x_ + 1, y_ + 1)} <= set(cases4) for x_, y_ in cases4)
cinq = any(all((x_ + i_ * dx_, y_ + i_ * dy_) in cases4 for i_ in range(5)) for x_, y_ in cases4 for dx_, dy_ in ((1, 0), (0, 1)))
V.ok(len(cases4) == 6 and sup == {(0, 1), (3, 1)} and not bloc and not cinq and FO["m4_corrige"]["superposees"] == sorted(sup),
     "m4 : patron plié en 3D : les deux carrés du haut se superposent ; ni bande, ni carré de quatre (piège nouveau)")

q = Q["m5"]
L5 = FO["m5_enonce"]["cases"]
cen = FM.centres_plies(list(L5))
pos = {l_: cen[c_] for c_, l_ in L5.items()}
V.ok(len(set(cen.values())) == 6, "m5 : le patron se plie en un cube : six faces différentes")


def opposees(x_, y_):
    return abs(math.dist(pos[x_], pos[y_]) - 1) < 1e-9


V.cle(q, [opposees(*re.findall(r"\$([A-F])\$", c_)) for c_ in q["choix"]])
V.ok(abs(math.dist(pos["A"], pos["F"]) - math.sqrt(2) / 2) < 1e-9 and abs(math.dist(pos["C"], pos["D"]) - math.sqrt(2) / 2) < 1e-9,
     "m5 : A et F, éloignées sur le patron, sont voisines sur le cube (piège) ; C et D aussi")

# ================================================================ quiz 2
V.titre("Quiz 2 : patron d'un pavé, assemblages, vues")
q = Q["n1"]
L_, l_, h_, a_, b_ = nombres(q["enonce"])[:5]
pieces = FO["n1_corrige"]["pieces"]
cherche = sorted((a_, b_))
nb = sum(sorted((p_[3], p_[4])) == cherche for p_ in pieces)
V.cle(q, [nombres(c_)[0] == nb for c_ in q["choix"]])
dims = sorted(tuple(sorted((p_[3], p_[4]))) for p_ in pieces)
attendu = sorted([tuple(sorted(d_)) for d_ in ((L_, l_), (L_, h_), (l_, h_))] * 2)


def contact(p_, r_):
    (_, x1, y1, w1, h1), (_, x2, y2, w2, h2) = p_, r_
    if x1 + w1 == x2 or x2 + w2 == x1:
        return max(0, min(y1 + h1, y2 + h2) - max(y1, y2))
    if y1 + h1 == y2 or y2 + h2 == y1:
        return max(0, min(x1 + w1, x2 + w2) - max(x1, x2))
    return 0


chev = [(p_[0], r_[0]) for i_, p_ in enumerate(pieces) for r_ in pieces[:i_]
        if min(p_[1] + p_[3], r_[1] + r_[3]) > max(p_[1], r_[1]) and min(p_[2] + p_[4], r_[2] + r_[4]) > max(p_[2], r_[2])]
liens = [(p_[0], r_[0], contact(p_, r_)) for i_, p_ in enumerate(pieces) for r_ in pieces[:i_] if contact(p_, r_)]
V.ok(dims == attendu and not chev and len(liens) == 5, f"n1 : patron 6 x 3 x 2 : trois paires de rectangles, sans chevauchement, 5 charnières {liens}")
PC = {p_[0]: p_ for p_ in pieces}


def cote_entier(p_, r_, c_):
    """La charnière occupe un côté entier de chacune des deux pièces (bords qui se rejoignent de même longueur)."""
    (_, x1, y1, w1, h1), (_, x2, y2, w2, h2) = p_, r_
    verticale = x1 + w1 == x2 or x2 + w2 == x1
    return c_ == h1 == h2 if verticale else c_ == w1 == w2


V.ok(all(cote_entier(PC[a_], PC[b_], c_) for a_, b_, c_ in liens) and all(c_ in (L_, l_, h_) for _, _, c_ in liens),
     "n1 : chaque charnière occupe un côté entier des deux pièces et mesure une arête du pavé")
V.ok(nb == 2 and "4" in [c_.strip("$") for c_ in q["choix"]], "n1 : 2 rectangles de 6 sur 2 ; piège 4 (toutes les faces du tour pareilles)")

q = Q["n2"]
L2, l2, h2 = nombres(q["enonce"])[:3]
faces2 = [(L2, l2), (L2, l2), (L2, h2), (L2, h2), (l2, h2), (l2, h2)]
V.vf(q, sum(x_ == y_ for x_, y_ in faces2) == 2)
S3, F = FO["n2_corrige"]["S3"], FO["n2_corrige"]["F"]
bout = [S3[i_] for i_ in F[3]]
V.ok(FO["n2_corrige"]["dims"] == (L2, l2, h2) and all(p_[0] == L2 for p_ in bout)
     and {round(math.dist(bout[i_], bout[(i_ + 1) % 4]), 6) for i_ in range(4)} == {2.0}, "n2 : la face verte est un bout du pavé, un carré de 2 cm")

q = Q["n3"]
H = FM.ASSEMBLAGES["n3_enonce"]
tot = sum(map(sum, H))
etages = [sum(h_ >= k_ for r_ in H for h_ in r_) for k_ in range(1, max(map(max, H)) + 1)]
f4, f5 = formules(q["etapes"][3])[0], formules(q["etapes"][4])[0]
V.ok(nombres(f4) == [h_ for r_ in H for h_ in r_ if h_] + [tot] and nombres(f5) == etages + [tot] and tot == 9,
     f"n3 : assemblage recompté : piles {[h_ for r_ in H for h_ in r_ if h_]}, étages {etages}, total {tot}")
V.ok(FM.ASSEMBLAGES["n3_corrige"] == H and FM.VUES["n3_corrige"]["dessus"] == H, "n3 : plan des hauteurs du corrigé = hauteurs dessinées")
crees = {0: {"piles"}, 1: {"vue"}, 2: {"hauteurs"}, 3: {"total"}, 4: {"contrôle"}}
besoins = {0: set(), 1: {"piles"}, 2: {"vue"}, 3: {"hauteurs"}, 4: {"total"}}
deps = [(a_, b_) for b_ in besoins for a_ in crees if besoins[b_] & crees[a_]]
V.ok(all((i_, i_ + 1) in deps for i_ in range(4)) and [e_.split()[0] for e_ in q["etapes"]] == ["Repérer", "Dessiner", "Écrire", "Additionner", "Contrôler"]
     and "pile repérée" in q["etapes"][1] and "chaque case" in q["etapes"][2] and "nombres écrits" in q["etapes"][3],
     "n3 : chaque étape utilise le résultat de la précédente : un seul ordre possible")

q = Q["n4"]
H4 = FM.ASSEMBLAGES["n4_enonce"]
vraie = [max(r_[c_] for r_ in H4) for c_ in range(len(H4[0]))]
prop = FM.VUES["n4_enonce"]["propose"]
V.vf(q, prop == vraie)
V.ok(prop == H4[0] and FM.VUES["n4_corrige"]["face"] == vraie == [3, 2, 2] and FM.ASSEMBLAGES["n4_corrige"] == H4,
     "n4 : vue de face recalculée (3, 2, 2) ; le dessin proposé est la rangée de devant (1, 2, 1)")

q = Q["n5"]
V5 = FO["n5_enonce"]
places = [(r_, c_) for r_, l_ in enumerate(V5["dessus"]) for c_, v_ in enumerate(l_) if v_]
sols = []
for hs in itertools.product(range(1, 7), repeat=len(places)):
    H_ = [[0] * len(V5["dessus"][0]) for _ in V5["dessus"]]
    for (r_, c_), h_ in zip(places, hs):
        H_[r_][c_] = h_
    if [max(r_[c_] for r_ in H_) for c_ in range(len(H_[0]))] == V5["face"] and [max(r_) for r_ in H_] == V5["droite"]:
        sols.append(H_)
V.ok(len(sols) == 1 and sols[0] == FM.ASSEMBLAGES["n5_corrige"] == FM.VUES["n5_corrige"]["dessus"],
     f"n5 : une seule reconstruction possible à partir des trois vues {sols}")
V.saisies(q, sp.Integer(sum(map(sum, sols[0]))))
V.ok([int(r_) for r_ in q["refusees"]] == [sum(V5["face"]), sum(V5["droite"])], "n5 : refusées = somme de la vue de face (5), somme de la vue de droite (4)")

interdits_enonces({"m2_enonce": ["pyramide", "hexagone"], "m3_enonce": ["sommets", "8", "4", "6", "10"], "m4_enonce": ["cube"],
                   "m5_enonce": ["opposée"], "n3_enonce": ["9"], "n4_enonce": ["vue de face", "3"], "n5_enonce": ["6", "hauteurs"]})

# ================================================================ données
V.titre("Données")
DON = [r"$6\ \text{cm}$ de long", r"$7\ \text{cm}$ de long", r"pyramide à base pentagonale", r"prisme droit à bases pentagonales",
       r"Un cône a une face plane", r"trois vues", r"$10$ sommets"]
DEJA = [r"boîte de conserve", r"tente canadienne", r"$12\times3=36$", r"$6+6=12$", r"$4+3+4+3=14$", r"septième carré"]
controle_donnees(DON, DEJA, "boîte de conserve, tente canadienne, 12 x 3 = 36, 6 + 6 = 12, 4 + 3 + 4 + 3 = 14, septième carré")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
