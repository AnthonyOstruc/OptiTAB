# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Solides et patrons » (6e, notion 146).

Solides dessinés relus en 3D : faces planes, solide convexe, nombres de faces, d'arêtes et de sommets recomptés,
nature (prisme, pyramide, pavé) reconnue sur les sommets ; projection cavalière recalculée ; arêtes cachées
retrouvées par lancer de rayons vers l'observateur (méthode indépendante du dessin) ; aucun sommet dessiné sur une
arête qui ne le contient pas ; patrons de cube repliés par roulement du cube (validité, faces opposées, coins qui se
rejoignent, carrés superposés) ; patrons de pavé relus sur leurs rectangles (côtés collés de même longueur, aires,
longueur de la bande, hauteur du patron) ; étapes rangées dans tous les ordres ; appariements uniques ; données
absentes du cours, des exercices et de la fiche ; figures d'énoncé sans la réponse ; jamais « brevet ».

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
POINTS = getattr(V.FIGM, "POINTS", {})
EXO = V.QUIZ["quiz"][-1]
EQ = {q["id"]: q for q in EXO["questions"]}
BS = chr(92)


def norm(s_):
    s_ = s_.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace(BS + "tfrac", BS + "frac").replace("$", "").replace("’", "'")
    for p_ in (BS + ",", BS + ";", BS + " ", BS + "displaystyle", BS + "left", BS + "right"):
        s_ = s_.replace(p_, "")
    return re.sub(r"\s+", "", s_)


def textes(code):
    return [s_.replace("\\strut ", "") for s_ in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


def valeur(s_):
    r"""Expression LaTeX simple (décimaux à virgule, \frac{a}{b}, +, -, \times, parenthèses) en fraction exacte."""
    e_ = norm(s_).replace(BS + "times", "*").replace(BS + "div", "/").replace(BS + "cdot", "*")
    e_ = re.sub(BS + BS + r"frac\{([^{}]+)\}\{([^{}]+)\}", r"(Fr(\1)/Fr(\2))", e_)
    e_ = re.sub(r"(\d+)\{,\}(\d+)", r"Fr('\1.\2')", e_)
    e_ = re.sub(r"(?<![\w'.])(\d+)(?![\w'.])", r"Fr(\1)", e_)
    return eval(e_, {"Fr": Fr})


def appariements(applicable):
    m = len(applicable)
    return sum(all(applicable[i][p[i]] for i in range(m)) for p in itertools.permutations(range(m)))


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
QZ = V.QUIZ["quiz"][:-1]
V.ok(len(QZ) == 2 and QZ[0]["parties"] + QZ[1]["parties"] == PP and QZ[0]["parties"] and QZ[1]["parties"],
     f"2 quiz de cours ({len(QZ[0]['parties'])} + {len(QZ[1]['parties'])} parties, dans l'ordre du cours) puis l'épreuve")
V.ok(all(4 <= bl["duree"] <= 8 for bl in QZ), "durées : 4 à 8 min par quiz")
for bl in QZ:
    types = [q_["type"] for q_ in bl["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {bl['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q_["niveau"][0] for q_ in bl["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {bl['titre']} » : Découverte → Entraînement → Approfondissement")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == PP, "l'épreuve porte sur toutes les parties")
V.ok(6 <= len(EXO["questions"]) <= 10 and {q_["partie"] for q_ in EXO["questions"]} == set(PP),
     f"l'épreuve a {len(EXO['questions'])} questions qui couvrent toutes les parties")
nivx = [q_["niveau"][0] for q_ in EXO["questions"]]
V.ok(nivx == sorted(nivx, key="DEA".index) and set(nivx) == set("DEA"), "épreuve : Découverte → Entraînement → Approfondissement")
V.ok(EXO["duree"] <= 20 and not EXO.get("contexte_figure"), "épreuve : 20 min au plus ; pas de figure de contexte")
V.ok("{" not in EXO["titre"] and "^" not in EXO["titre"] and "$" not in EXO["titre"], "titre de l'épreuve en texte simple")
vfs = [q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf"]
V.ok(vfs.count(True) >= 2 and vfs.count(False) >= 2, "vrai-faux : réponses vraies et fausses mêlées")
tout_quiz = " ".join(str(v_) for q_ in V.QUESTIONS for v_ in q_.values()) + EXO["contexte"] + EXO["titre"] + EXO["intro"] + \
    " ".join(bl["titre"] + bl["intro"] for bl in QZ)
V.ok("brevet" not in tout_quiz.lower(), "jamais « brevet » avant la 3e")
enonces = " ".join(q_["enonce"] + " " + " ".join(q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", []) + q_.get("etapes", []))
                   for q_ in V.QUESTIONS) + " " + EXO["contexte"]


def controle_donnees(donnees, deja, libelle):
    absentes = [d for d in donnees if norm(d) not in norm(enonces)]
    V.ok(not absentes, f"les {len(donnees)} données contrôlées figurent bien dans les énoncés {absentes}")
    reprises = [d for d in donnees if norm(d) in norm(tout)]
    V.ok(not reprises, f"aucune des {len(donnees)} données des énoncés n'est reprise des sources {reprises}")
    manq = [d for d in deja if norm(d) not in norm(tout)]
    V.ok(not manq and not [d for d in deja if norm(d) in norm(enonces)],
         f"exemples relevés dans les sources ({libelle}) : aucun n'est repris {manq}")


def fin_figures():
    V.titre("Figures")
    larg = [nom for nom, code in FIG.items() for s_ in textes(code) if "\\lt" in s_ or "\\gt" in s_]
    V.ok(not larg, f"aucune commande \\lt ou \\gt dans les figures {larg}")
    attendues = sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + [q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")])
    V.ok(sorted(FIG) == attendues, f"{len(FIG)} figures : un corrigé par question (+ figures d'énoncé)")
FM = V.FIGM
GEO = FM.GEO
EPS = 1e-7
NUM = r"(?<![\d{},])\d+(?:\{,\}\d+)?(?![\d{])"
K45 = math.sqrt(2) / 4          # perspective cavalière : 45°, coefficient 0,5
VERS_OEIL = (K45, K45, -1.0)     # direction de l'observateur


def nb(t_):
    return Fr(t_.replace("{,}", ".").replace(",", "."))


def rat(f_):
    f_ = Fr(f_)
    return sp.Rational(f_.numerator, f_.denominator)


def sub(a, b):
    return tuple(a[i] - b[i] for i in range(3))


def croix(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def scal(a, b):
    return sum(a[i] * b[i] for i in range(3))


def norme(a):
    return math.sqrt(scal(a, a))


def proj(P, o, k):
    return (o[0] + k * (P[0] + K45 * P[2]), o[1] + k * (P[1] + K45 * P[2]))


def d_seg(p, a, b):
    ux, uy = b[0] - a[0], b[1] - a[1]
    t = max(0.0, min(1.0, ((p[0] - a[0]) * ux + (p[1] - a[1]) * uy) / (ux * ux + uy * uy)))
    return math.hypot(p[0] - a[0] - t * ux, p[1] - a[1] - t * uy)


def aretes(faces):
    A = {}
    for i, fc in enumerate(faces):
        for j in range(len(fc)):
            A.setdefault(frozenset((fc[j], fc[(j + 1) % len(fc)])), []).append(i)
    return A


def normale_ext(V, fc):
    g = tuple(sum(v[i] for v in V) / len(V) for i in range(3))
    n = croix(sub(V[fc[1]], V[fc[0]]), sub(V[fc[2]], V[fc[0]]))
    return n if scal(n, sub(V[fc[0]], g)) > 0 else tuple(-x for x in n)


def dans_face(X, V, fc, n):
    """X (dans le plan de la face convexe) est à l'intérieur ou sur le bord : même côté de chaque côté,
    quel que soit le sens de parcours des sommets."""
    signes = [scal(croix(sub(V[fc[(j + 1) % len(fc)]], V[fc[j]]), sub(X, V[fc[j]])), n) for j in range(len(fc))]
    return all(s_ >= -1e-9 for s_ in signes) or all(s_ <= 1e-9 for s_ in signes)


def cachee_par_rayon(V, faces, e):
    """Arête cachée : un rayon lancé de son milieu vers l'observateur traverse une autre face."""
    a, b = (V[i] for i in e)
    M = tuple((a[i] + b[i]) / 2 for i in range(3))
    for fc in faces:
        if set(e) <= set(fc):
            continue
        n = normale_ext(V, fc)
        den = scal(n, VERS_OEIL)
        if abs(den) < 1e-12:
            continue
        s_ = scal(n, sub(V[fc[0]], M)) / den
        if s_ > 1e-7:
            X = tuple(M[i] + s_ * VERS_OEIL[i] for i in range(3))
            if dans_face(X, V, fc, n):
                return True
    return False


def plane(V, fc):
    n = croix(sub(V[fc[1]], V[fc[0]]), sub(V[fc[2]], V[fc[0]]))
    return all(abs(scal(n, sub(V[j], V[fc[0]]))) < 1e-9 * norme(n) for j in fc)


def convexe(V, faces):
    for fc in faces:
        n = normale_ext(V, fc)
        if any(scal(n, sub(v, V[fc[0]])) > 1e-9 * norme(n) for v in V):
            return False
    return True


def rectangle(V, fc):
    return len(fc) == 4 and all(abs(scal(sub(V[fc[(j + 1) % 4]], V[fc[j]]), sub(V[fc[(j + 3) % 4]], V[fc[j]]))) < 1e-9
                                for j in range(4))


def nature(so):
    """('prisme', n) / ('pyramide', n) / ('pavé', 4) d'après les sommets et les faces."""
    V, faces = so["V"], so["faces"]
    F, A, S = len(faces), len(aretes(faces)), len(V)
    for i, f1 in enumerate(faces):
        for j, f2 in enumerate(faces):
            if i < j and len(f1) == len(f2) and not set(f1) & set(f2) and len(f1) + len(f2) == S:
                t = sub(V[f2[0]], V[f1[0]])
                if all(min(norme(sub(sub(V[q], V[p]), t)) for q in f2) < 1e-9 for p in f1) and \
                        all(rectangle(V, fc) for k_, fc in enumerate(faces) if k_ not in (i, j)) and \
                        all(abs(scal(t, sub(V[f1[(m + 1) % len(f1)]], V[f1[m]]))) < 1e-9 for m in range(len(f1))):
                    n_ = len(f1)
                    if n_ == 4 and all(rectangle(V, fc) for fc in faces):
                        return ("pavé", 4, F, A, S)
                    return ("prisme", n_, F, A, S)
    for v in range(S):
        if sum(v in fc for fc in faces) == F - 1 and all(len(fc) == 3 for fc in faces if v in fc):
            return ("pyramide", F - 1, F, A, S)
    return ("?", 0, F, A, S)


def regulier(pts):
    n_ = len(pts)
    c = [norme(sub(pts[(i + 1) % n_], pts[i])) for i in range(n_)]
    return max(c) - min(c) < 1e-9


# ---------------------------------------------------------------- roulement du cube (méthode indépendante du pliage)
def rouler(cases):
    """Fait rouler un cube unité sur les cases du patron ; renvoie pour chaque case la face posée (4 sommets)
    et pour chaque coin de la grille le sommet du cube qui s'y pose."""
    cases = [tuple(c) for c in cases]
    a0, b0 = cases[0]
    pos = {i: (a0 + (i & 1), b0 + ((i >> 1) & 1), (i >> 2) & 1) for i in range(8)}
    face, coins = {}, {}
    vus = {cases[0]}

    def poser(c, pos_):
        face[c] = frozenset(i for i, p in pos_.items() if p[2] == 0)
        for i, p in pos_.items():
            if p[2] == 0:
                coins.setdefault((p[0], p[1]), set()).add(i)

    poser(cases[0], pos)
    pile = [(cases[0], pos)]
    while pile:
        (a, b), P = pile.pop()
        for (da, db) in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            c2 = (a + da, b + db)
            if c2 not in cases or c2 in vus:
                continue
            if da == 1:
                Q2 = {i: (a + 1 + z, y, a + 1 - x) for i, (x, y, z) in P.items()}
            elif da == -1:
                Q2 = {i: (a - z, y, x - a) for i, (x, y, z) in P.items()}
            elif db == 1:
                Q2 = {i: (x, b + 1 + z, b + 1 - y) for i, (x, y, z) in P.items()}
            else:
                Q2 = {i: (x, b - z, y - b) for i, (x, y, z) in P.items()}
            vus.add(c2)
            poser(c2, Q2)
            pile.append((c2, Q2))
    return face, coins


def est_patron(cases):
    face, _ = rouler(cases)
    return len(face) == 6 and len(set(face.values())) == 6


def opposee(cases, c):
    face, _ = rouler(cases)
    return [d for d in face if not face[d] & face[c]]


def coin_sommets(cases):
    """Coin de grille → sommet du cube (un coin ne reçoit qu'un sommet si le patron est valide)."""
    _, coins = rouler(cases)
    return {p: next(iter(s_)) for p, s_ in coins.items() if len(s_) == 1}


def superposes(cases):
    face, _ = rouler(cases)
    return {c for c in face for d in face if c != d and face[c] == face[d]}


def bloc4(cases):
    s_ = set(map(tuple, cases))
    return any({(x + 1, y), (x, y + 1), (x + 1, y + 1)} <= s_ for x, y in s_)


def cinq(cases):
    s_ = set(map(tuple, cases))
    return any(all((x + i, y) in s_ for i in range(5)) or all((x, y + i) in s_ for i in range(5)) for x, y in s_)


def forme(cases):
    def nm(c):
        mx, my = min(x for x, y in c), min(y for x, y in c)
        return tuple(sorted((x - mx, y - my) for x, y in c))
    out = []
    for t in range(8):
        cc = []
        for x, y in cases:
            for _ in range(t % 4):
                x, y = -y, x
            if t >= 4:
                x = -x
            cc.append((x, y))
        out.append(nm(cc))
    return min(out)


# ================================================================ solides dessinés
V.titre("Solides dessinés en perspective cavalière")
SOL = [(n_, so) for n_ in GEO for so in GEO[n_].get("solides", [])]
V.ok(len(SOL) == 15, f"{len(SOL)} solides dessinés relus en 3D")
V.ok(all(all(plane(so["V"], fc) for fc in so["faces"]) and convexe(so["V"], so["faces"]) for _, so in SOL),
     "toutes les faces sont planes et chaque solide est convexe")
V.ok(all(all(math.dist(so["P"][i], proj(v, so["o"], so["k"])) < 1e-9 for i, v in enumerate(so["V"])) for _, so in SOL),
     "projection cavalière recalculée (fuyantes à 45°, coefficient 0,5) : chaque sommet est à sa place")
faux = []
nca = 0
for n_, so in SOL:
    for e, fs in aretes(so["faces"]).items():
        cachee = cachee_par_rayon(so["V"], so["faces"], tuple(e))
        nca += cachee
        if so["aretes_vues"][tuple(sorted(e))] == cachee:
            faux.append((n_, so["nom"], tuple(sorted(e))))
V.ok(not faux and nca >= 40, f"arêtes cachées retrouvées par lancer de rayons vers l'observateur : {nca} arêtes en pointillés, "
     f"toutes conformes au dessin {faux}")
degen = []
for n_, so in SOL:
    P, A = so["P"], aretes(so["faces"])
    dmin = min(d_seg(p, P[min(e)], P[max(e)]) for i, p in enumerate(P) for e in A if i not in e)
    pmin = min(math.dist(P[i], P[j]) for i in range(len(P)) for j in range(i + 1, len(P)))
    if dmin < .12 or pmin < .2:
        degen.append((n_, so["nom"], round(dmin, 3), round(pmin, 3)))
V.ok(not degen, f"aucune coïncidence de perspective : chaque sommet à plus de 1,2 mm des arêtes qui ne le contiennent pas {degen}")
NAT = {so["nom"]: nature(so) for _, so in SOL}
attendu = {"prisme droit à base pentagonale": ("prisme", 5), "pyramide à base hexagonale": ("pyramide", 6),
           "pyramide à base triangulaire": ("pyramide", 3), "pyramide à base carrée": ("pyramide", 4),
           "prisme droit à base triangulaire": ("prisme", 3), "pyramide à base pentagonale": ("pyramide", 5), "cube": ("pavé", 4),
           "prisme droit à base octogonale": ("prisme", 8), "pavé droit": ("pavé", 4),
           "étui : prisme droit à base triangulaire": ("prisme", 3)}
V.ok(all(NAT[n_][:2] == attendu[n_] for n_ in NAT), f"nature reconnue sur les sommets : {sorted({k_: v_[:2] for k_, v_ in NAT.items()}.items())}")
V.ok(all(NAT[n_][2] - NAT[n_][3] + NAT[n_][4] == 2 for n_ in NAT), "faces − arêtes + sommets = 2 pour chacun")
bases_reg = []
for _, so in SOL:
    t_, n_ = NAT[so["nom"]][:2]
    fcs = [fc for fc in so["faces"] if len(fc) == n_] if t_ != "pavé" else []
    if t_ in ("prisme", "pyramide") and not all(regulier([so["V"][j] for j in fc]) for fc in fcs[:1]):
        bases_reg.append(so["nom"])
V.ok(not bases_reg, f"bases des prismes et des pyramides : polygones réguliers {bases_reg}")
cube_ = [so for _, so in SOL if so["nom"] == "cube"][0]
V.ok(len({round(norme(sub(cube_["V"][min(e)], cube_["V"][max(e)])), 9) for e in aretes(cube_["faces"])}) == 1, "le cube a ses 12 arêtes égales")

# ================================================================ quiz 1
V.titre("Quiz 1 : solides, faces, arêtes, sommets")
s1 = GEO["a1_enonce"]["solides"][0]
n1 = nature(s1)
V.cle(Q["a1"], [n1[0] == "prisme", n1[0] == "pyramide", n1[0] == "pavé", False])
V.ok(n1[:2] == ("prisme", 5) and GEO["a1_corrige"]["solides"][0]["V"] == s1["V"], "a1 : prisme droit à base pentagonale, le même dans l'énoncé et le corrigé")
cyl = GEO["a2_enonce"].get("cylindre")
V.vf(Q["a2"], cyl is None)
V.ok(cyl is not None and "arc (0:180" in FIG["a2_enonce"] and "dash pattern" in FIG["a2_enonce"].split("arc (0:180")[0].split("\n")[-1],
     "a2 : un cylindre (surface courbe) ; moitié arrière du fond en pointillés, génératrices tangentes aux ellipses")
s3 = GEO["a3_enonce"]["solides"][0]
n3 = nature(s3)
V.ok(n3[:2] == ("pyramide", 6), "a3 : pyramide à base hexagonale")
V.saisies(Q["a3"], n3[3])
V.ok([nb(r_) for r_ in Q["a3"]["refusees"]] == [6, n3[2]] and n3[2] == n3[4] == 7, "a3 : refusées 6 (base seule), 7 (faces ou sommets)")
noms4 = {re.sub(r"^(La|Le) ", "", e_).rstrip(".").lower(): e_ for e_ in Q["a4"]["etapes"]}
nb_ar = {so["nom"]: NAT[so["nom"]][3] for so in GEO["a4_corrige"]["solides"]}
V.ok(sorted(noms4) == sorted(nb_ar), f"a4 : les 5 solides des étapes sont ceux du corrigé {sorted(nb_ar)}")
ordre4 = [re.sub(r"^(La|Le) ", "", e_).rstrip(".").lower() for e_ in Q["a4"]["etapes"]]
comptes = [nb_ar[n_] for n_ in ordre4]
perms = [p_ for p_ in itertools.permutations(range(5)) if all(comptes[p_[i]] < comptes[p_[i + 1]] for i in range(4))]
V.ok(perms == [(0, 1, 2, 3, 4)], f"a4 : arêtes recomptées {comptes} ; un seul rangement croissant parmi les 120, celui de la liste")
V.ok(all(f"${nb_ar[n_]}$ arêtes" in FIG["a4_corrige"] for n_ in nb_ar), "a4 : le corrigé affiche les nombres recomptés")
s5 = GEO["a5_enonce"]["solides"][0]
t5, n5, F5, A5, S5 = nature(s5)
V.ok((t5, n5) == ("prisme", 8), "a5 : prisme droit à base octogonale")
V.cle(Q["a5"], [F5 == 10, S5 == 16, A5 == 16, A5 == 24, F5 == 9])
V.ok((F5, S5, A5) == (10, 16, 24) and "$10 + 16 - 24 = 2$" in FIG["a5_corrige"], f"a5 : {F5} faces, {S5} sommets, {A5} arêtes (recomptés)")

# ================================================================ quiz 2
V.titre("Quiz 2 : patrons du cube et du pavé droit")
pb1 = GEO["b1_enonce"]["patrons"][0]
lettre = {v_.strip("$"): c for c, v_ in pb1["textes"].items()}
V.ok(est_patron(pb1["cases"]), "b1 : la figure est bien un patron de cube (roulement du cube)")
op_q = opposee(pb1["cases"], lettre["Q"])
V.cle(Q["b1"], [[lettre[x_]] == op_q for x_ in ("S", "R", "U", "P")])
pb2 = GEO["b2_corrige"]["rects"][0]["R"]
cotes_b2 = sorted((w_, h_) for _, _, _, w_, h_ in pb2)
V.vf(Q["b2"], len(pb2) == 5)
fond = [r_ for r_ in pb2 if r_[0] == "fond"][0]


def collees(R):
    """Paires de rectangles qui se touchent : le côté commun a la même longueur des deux côtés."""
    bon = True
    for i, a in enumerate(R):
        for b in R[i + 1:]:
            ax0, ay0, ax1, ay1 = a[1], a[2], a[1] + a[3], a[2] + a[4]
            bx0, by0, bx1, by1 = b[1], b[2], b[1] + b[3], b[2] + b[4]
            if abs(ax1 - bx0) < EPS or abs(bx1 - ax0) < EPS:
                lo, hi = max(ay0, by0), min(ay1, by1)
                if hi - lo > EPS:
                    bon &= abs(a[4] - b[4]) < EPS and abs(ay0 - by0) < EPS
            if abs(ay1 - by0) < EPS or abs(by1 - ay0) < EPS:
                lo, hi = max(ax0, bx0), min(ax1, bx1)
                if hi - lo > EPS:
                    bon &= abs(a[3] - b[3]) < EPS and abs(ax0 - bx0) < EPS
    return bon


V.ok(collees(pb2) and sum(1 for r_ in pb2 if r_[0] != "fond") == 4, "b2 : le fond et 4 côtés, collés le long de côtés de même longueur")
rb3 = GEO["b3_corrige"]["rects"][0]["R"]
aire3 = sum(Fr(w_) * Fr(h_) for _, _, _, w_, h_ in rb3)
so3 = GEO["b3_enonce"]["solides"][0]
dims3 = sorted({round(norme(sub(so3["V"][min(e)], so3["V"][max(e)])), 9) for e in aretes(so3["faces"])})
faces3 = sorted(tuple(sorted((w_, h_))) for _, _, _, w_, h_ in rb3)
att3 = sorted([tuple(sorted(p_)) for p_ in itertools.combinations(dims3, 2)] * 2)
V.ok(dims3 == [3, 7, 11] and faces3 == att3 and collees(rb3), "b3 : pavé 11 × 7 × 3 ; le patron a ses 6 faces deux à deux, côtés collés de même longueur")
d3 = GEO["b3_enonce"]["dims"]
V.ok(abs(math.dist(*d3["L"]) / .34 - 11) < 1e-9 and abs(math.dist(*d3["h"]) / .34 - 3) < 1e-9 and abs(math.dist(*d3["l"]) / .34 - 3.5) < 1e-9,
     "b3 : longueur et hauteur en vraie grandeur sur la face avant, largeur fuyante réduite de moitié")
V.saisies(Q["b3"], rat(aire3))
V.ok([nb(r_) for r_ in Q["b3"]["refusees"]] == [aire3 / 2, 11 * 7 * 3], "b3 : refusées 131 (chaque face une fois), 231 (volume)")
app = []
for n_ in (1, 2, 3, 4):
    c_ = [p_["cases"] for p_ in GEO["b4_enonce"]["patrons"] if p_["nom"] == f"figure {n_}"][0]
    ok_, bl, ci = est_patron(c_), bloc4(c_), cinq(c_)
    app.append([bl and not ok_, ok_, not ok_ and not bl and not ci, ci and not ok_])
V.ok(appariements(app) == 1 and all(app[i][i] for i in range(4)), f"b4 : un seul appariement possible, celui du quiz {app}")
pc4 = {p_["nom"]: p_ for p_ in GEO["b4_corrige"]["patrons"]}
c3 = pc4["figure 3"]["cases"]
V.ok(set(k_ for k_, v_ in pc4["figure 3"]["fills"].items() if "Orange" in v_) == superposes(c3) and len(superposes(c3)) == 2,
     "b4 : les 2 carrés coloriés de la figure 3 sont ceux qui se superposent au roulement")
rb5 = GEO["b5_corrige"]["rects"][0]["R"]
bande = [r_ for r_ in rb5 if r_[2] == 0]
larg5 = sum(r_[3] for r_ in bande)
haut5 = max(r_[2] + r_[4] for r_ in rb5) - min(r_[2] for r_ in rb5)
aire5 = sum(r_[3] * r_[4] for r_ in rb5)
dessus5 = [r_ for r_ in rb5 if r_[0] == "dessus"][0]
V.ok(collees(rb5) and len(bande) == 4 and all(r_[4] == 3 for r_ in bande), "b5 : bande de 4 faces de 3 cm de haut, côtés collés de même longueur")
V.cle(Q["b5"], [larg5 == 22, haut5 == 11, aire5 == 122, aire5 == 61, (dessus5[3], dessus5[4]) == (7, 3)])
V.ok(GEO["b5_corrige"]["cotes"] == {"largeur": larg5, "hauteur": haut5}, f"b5 : cotes du corrigé recalculées ({larg5} cm, {haut5} cm)")

# ================================================================ épreuve
V.titre("Épreuve : l'atelier des emballages")
ex1 = GEO["x1_corrige"]["solides"][0]
t1 = nature(ex1)
L1 = sorted({round(norme(sub(ex1["V"][min(e)], ex1["V"][max(e)])), 9) for e in aretes(ex1["faces"])})
V.ok(t1[:2] == ("prisme", 3) and L1 == [5.5, 21], f"étui : prisme droit à base triangulaire, arêtes de {L1} cm")
V.cle(EQ["x1"], [t1[0] == "prisme", t1[0] == "pyramide", False, all(len(fc) == 4 for fc in ex1["faces"])])
tri = [fc for fc in ex1["faces"] if len(fc) == 3]
V.vf(EQ["x2"], t1[2] == 5 and len(tri) == 2 and sum(rectangle(ex1["V"], fc) for fc in ex1["faces"]) == 3)
ruban = sum(Fr(str(round(norme(sub(ex1["V"][min(e)], ex1["V"][max(e)])), 9))) for e in aretes(ex1["faces"]))
V.saisies(EQ["x3"], rat(ruban))
V.ok([nb(r_) for r_ in EQ["x3"]["refusees"]] == [ruban - 3 * Fr("5.5"), 9 * 21], "x3 : refusées 79,5 (base du fond oubliée), 189 (9 arêtes de 21 cm)")
px4 = GEO["x4_enonce"]["patrons"][0]["cases"]
L4 = GEO["x4_enonce"]["lettres"]
cs = coin_sommets(px4)
V.ok(est_patron(px4) and all(p_ in cs for p_ in L4.values()), "x4 : patron de cube (roulement) ; les 5 points nommés sont des coins du patron")
V.cle(EQ["x4"], [cs[L4[x_]] == cs[L4["R"]] for x_ in ("T", "N", "P", "M")])
V.ok(L4["N"] == (2, 1) and sum((L4["N"][0] - 1 + i, L4["N"][1] - 1 + j) in set(px4) for i in (0, 1) for j in (0, 1)) == 3
     and abs(math.dist(L4["N"], L4["R"]) - math.dist(L4["N"], L4["T"])) < EPS,
     "x4 : N est un coin rentrant (3 carrés autour) et NR = NT")
px5 = GEO["x5_corrige"]["patrons"][0]["cases"]
V.ok(est_patron(px5) and forme(px5) != forme(px4), "x5 : le corrigé montre un autre patron de cube valide")
V.saisies(EQ["x5"], 6 * 7 * 7)
V.ok([nb(r_) for r_ in EQ["x5"]["refusees"]] == [49, 4 * 49, 7 ** 3], "x5 : refusées 49 (une face), 196 (4 faces), 343 (volume)")
px6 = GEO["x6_enonce"]["patrons"][0]["cases"]
V.vf(EQ["x6"], est_patron(px6))
V.ok(not bloc4(px6) and not cinq(px6) and len(px6) == 6, "x6 : ni bloc de 4 carrés ni 5 carrés alignés")
V.ok(set(k_ for k_, v_ in GEO["x6_corrige"]["patrons"][0]["fills"].items() if "Orange" in v_) == superposes(px6),
     "x6 : les carrés orange du corrigé sont ceux qui se superposent au roulement")
rb7 = GEO["x7_corrige"]["rects"][0]["R"]
aire7 = sum(r_[3] * r_[4] for r_ in rb7)
fond7 = [r_ for r_ in rb7 if r_[0] == "fond"][0]
grands = [r_ for r_ in rb7 if r_[0] in ("devant", "derrière")]
V.ok(collees(rb7) and (fond7[3], fond7[4]) == (13, 9) and all((r_[3], r_[4]) == (13, 5) for r_ in grands),
     "x7 : barquette 13 × 9 × 5 sans couvercle, côtés collés de même longueur")
V.cle(EQ["x7"], [len(rb7) == 5, aire7 == 337, aire7 == 454, (fond7[3], fond7[4]) == (13, 9), all((r_[3], r_[4]) == (13, 9) for r_ in grands)])
V.ok(aire7 + 13 * 9 == 454, "x7 : 454 = l'aire avec un couvercle")
rb8 = GEO["x8_corrige"]["rects"][0]["R"]
larg8 = sum(r_[3] for r_ in rb8)
V.ok(larg8 == 2 * (13 + 9) and all(r_[4] == 5 for r_ in rb8) and GEO["x8_corrige"]["bande"] == (larg8, 5), f"x8 : bande de {larg8} cm sur 5 cm")
V.saisies(EQ["x8"], larg8 * 5)
V.ok([nb(r_) for r_ in EQ["x8"]["refusees"]] == [(13 + 9) * 5, aire7], "x8 : refusées 110 (un grand et un petit côté), 337 (tout le patron)")

# ================================================================ données
V.titre("Données")
DON = [r"long de $21\ \text{cm}$", r"triangles équilatéraux de $5{,}5\ \text{cm}$ de côté", r"boîte cubique de $7\ \text{cm}$ d'arête",
       r"$13\ \text{cm}$ de long, $9\ \text{cm}$ de large et $5\ \text{cm}$ de haut",
       r"$11\ \text{cm}$ de long, $7\ \text{cm}$ de large et $3\ \text{cm}$ de haut",
       r"$7\ \text{cm}$ de long, $4\ \text{cm}$ de large et $3\ \text{cm}$ de haut"]
DEJA = [r"Pavé de $5$ cm × $3$ cm × $2$ cm", r"Pour $8$ cm × $5$ cm × $3$ cm", r"$30$ cm de haut, $20$ cm de large, $8$ cm d'épaisseur",
        r"de longueur $4$ cm, de largeur $2$ cm et de hauteur $3$ cm", r"cube d'arête $3$ cm"]
controle_donnees(DON, DEJA, "pavés 5 × 3 × 2, 8 × 5 × 3, 30 × 20 × 8, 4 × 2 × 3, cube de 3 cm")
SRC_NB = set(re.findall(NUM, tout)) - set(re.findall(r"\d{4}", tout))
txt_q = " ".join(str(v_) for q_ in V.QUESTIONS for k_, v_ in q_.items() if k_ not in ("figure", "figure_corrige", "id")) + EXO["contexte"]
txt_q = re.sub(r"(\d),(\d)", r"\1{,}\2", txt_q)
NB_Q = set(re.findall(NUM, txt_q))
INHERENTS = {str(k) for k in range(13)} | {"16", "24"}
pris = sorted(NB_Q - INHERENTS & SRC_NB)
V.ok(not pris, f"les {len(NB_Q - INHERENTS)} nombres des questions (données, résultats, distracteurs) n'apparaissent nulle part "
     f"dans le cours, les exercices et la fiche ; 16 et 24 = sommets et arêtes du prisme à base octogonale {pris}")
SRC_PAT = [[(1, 0), (1, 1), (1, 2), (1, 3), (0, 2), (2, 2)], [(0, 1), (1, 1), (2, 1), (3, 1), (0, 2), (3, 0)],
           [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2)], [(0, 0), (1, 0), (0, 1), (1, 1), (2, 1), (3, 1)],
           [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (2, 0)], [(0, 0), (1, 0), (0, 1), (1, 1), (2, 1), (2, 2)],
           [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (2, 1)], [(0, 0), (1, 0), (2, 0), (3, 0), (0, 1), (3, 1)]]
src_f = {forme(c_) for c_ in SRC_PAT}
src_txt = (dossier / "figures" / "figures.py").read_text(encoding="utf-8").replace(" ", "")
V.ok(all(str(c_).replace(" ", "") in src_txt for c_ in SRC_PAT), "les 8 patrons du cours et des exercices sont bien relevés dans leurs figures")
nos = [p_["cases"] for n_ in GEO for p_ in GEO[n_].get("patrons", [])]
V.ok(not [c_ for c_ in nos if forme(c_) in src_f], f"les {len({forme(c_) for c_ in nos})} formes de patrons du quiz (à rotation et retournement près) "
     f"sont toutes différentes de celles du cours et des exercices")
pris_mots = [m_ for m_ in ("Noah", "Léa", "dé ", "céréales", "peint", "papier cadeau") if m_ in txt_q]
V.ok(not pris_mots, f"situations et personnages des exercices non repris {pris_mots}")

# ================================================================ figures
fin_figures()
ENONCES = [n_ for n_ in FIG if n_.endswith("_enonce")]
V.ok(all("otGreen" not in FIG[n_] and "otOrange" not in FIG[n_] for n_ in ENONCES),
     f"les {len(ENONCES)} figures d'énoncé sont sans vert ni orange (aucun élément de réponse)")
V.ok("22" not in FIG["b5_enonce"] and "11" not in FIG["b5_enonce"] and "262" not in FIG["b3_enonce"] and "arêtes" not in FIG["a3_enonce"]
     and not re.search(r"\$[A-Z]'?\$", FIG["x6_enonce"]),
     "énoncés : ni longueur de bande, ni hauteur, ni aire, ni nombre d'arêtes")
V.ok(all("otGreen" in FIG[n_] for n_ in FIG if n_.endswith("_corrige")), "chaque corrigé est complété en vert foncé")
V.fin()
