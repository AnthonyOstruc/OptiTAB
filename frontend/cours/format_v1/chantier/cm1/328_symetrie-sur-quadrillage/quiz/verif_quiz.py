# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Symétrie sur quadrillage » (CM1, notion 328).

Vérifications : axes de la lettre H comptés en testant toutes les directions, images recalculées par symétrie,
appariement des points numérotés, pliage du parallélogramme simulé, détails sans image relevés,
copie glissée distinguée du symétrique, cases du motif complété comptées.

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
# ---------------------------------------------------------------- outils propres au quiz 328
scan_relations(5)
FO = FM.FORMES
sv, sh = FM.sym_v, FM.sym_h


def ent(t_):
    return [int(x_) for x_ in re.findall(r"(?<![\d{},])\d+(?![\d{])", t_)]


def reflet(p, c, a):
    """Symétrique de p par rapport à la droite passant par c, de direction a (degrés)."""
    u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
    d = (p[0] - c[0], p[1] - c[1])
    k = d[0] * u[0] + d[1] * u[1]
    return (round(c[0] + 2 * k * u[0] - d[0], 6), round(c[1] + 2 * k * u[1] - d[1], 6))


def axes_poly(P):
    """Directions (au demi-degré) des droites passant par l'isobarycentre qui superposent les sommets du polygone."""
    c = (sum(p[0] for p in P) / len(P), sum(p[1] for p in P) / len(P))
    S = {(round(p[0], 6), round(p[1], 6)) for p in P}
    return [k_ / 2 for k_ in range(360) if {reflet(p, c, k_ / 2) for p in P} == S]


def aire(P):
    return abs(sum(P[k_][0] * P[(k_ + 1) % len(P)][1] - P[(k_ + 1) % len(P)][0] * P[k_][1] for k_ in range(len(P)))) / 2


# ================================================================ quiz 1
V.titre("Quiz 1 : axes et images de points")
q = Q["h1"]
ax1 = axes_poly(FO["h1_enonce"]["poly"])
V.cle(q, [c_ == "$%d$" % len(ax1) for c_ in q["choix"]])
V.ok(ax1 == [0.0, 90.0] and FO["h1_corrige"] == FO["h1_enonce"],
     f"h1 : 360 directions testées autour du centre : axes à {ax1}° (horizontal et vertical), pas les diagonales")

q = Q["h2"]
H2 = FO["h2_enonce"]
K_, a2 = H2["K"], H2["axe"]
Kp = sv(K_, a2)
d1, d2, dkk = ent(q["enonce"])
V.vf(q, d1 == a2 - K_[0] and d2 == Kp[0] - a2 and dkk == Kp[0] - K_[0] and Kp[1] == K_[1])
V.ok(Kp[0] <= H2["largeur"] and FO["h2_corrige"]["Kp"] == Kp, f"h2 : K en {K_}, axe x = {a2}, K' en {Kp} ; KK' = {Kp[0] - K_[0]} carreaux")

q = Q["h3"]
H3 = FO["h3_enonce"]
pts, num, a3 = H3["points"], H3["numeros"], H3["axe"]
noms3 = [re.search(r"\$(\w)\$", g_).group(1) for g_ in q["gauche"]]
nums3 = [int(re.search(r"\$(\d)\$", d_).group(1)) for d_ in q["droite"]]
app = [[sv(pts[n_], a3) == num[k_] for k_ in nums3] for n_ in noms3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and sorted(num.values()) == sorted(sv(p, a3) for p in pts.values()),
     f"h3 : images recalculées {[(n_, sv(pts[n_], a3)) for n_ in noms3]} ; appariement unique")
V.ok(all(p[0] < a3 for p in pts.values()) and len({p[1] for p in pts.values()}) < 4 and len({p[0] for p in pts.values()}) == 4,
     "h3 : quatre points à gauche de l'axe, deux sur la même ligne (piège : la distance compte)")

q = Q["h4"]
H4 = FO["h4_corrige"]
g4, d4 = H4["gauche"], H4["droite_part"]
pl = [sv(p, H4["droite"]) for p in g4]
V.vf(q, sorted(pl) == sorted(d4))
V.ok(abs(aire(g4) - aire(d4)) < 1e-9 and abs(aire(g4) + aire(d4) - aire(H4["poly"])) < 1e-9 and H4["pliee"] == pl and not axes_poly(H4["poly"]),
     f"h4 : deux parties d'aire {aire(g4)} carreaux chacune ; partie gauche pliée {pl} ≠ partie droite ; la figure n'a aucun axe")

q = Q["h5"]
H5 = FO["h5_enonce"]
b5 = H5["axe"]
U5, V5, W5 = H5["U"], H5["V"], H5["W"]
Up, Vp, Wp = sh(U5, b5), sh(V5, b5), sh(W5, b5)
du = ent(q["choix"][1])[0]
V.cle(q, [Up[0] == U5[0], Up[1] - b5 == du, Vp == V5, Wp[1] == W5[1], Up != U5 and U5[1] - Up[1] == ent(q["choix"][4])[0]])
V.ok(U5[1] - b5 == 3 and V5[1] == b5 and b5 - W5[1] == 2, f"h5 : U à 3 au-dessus, V sur l'axe, W à 2 au-dessous ; U' {Up}, W' {Wp}")

# ================================================================ quiz 2
V.titre("Quiz 2 : segments, triangles et dessins")
q = Q["i1"]
I1 = FO["i1_enonce"]
a1 = I1["axe"]
V.vf(q, sorted(I1["trace"]) == sorted([sv(I1["L"], a1), sv(I1["N"], a1)]))
V.ok(a1 - I1["L"][0] == 4 and a1 - I1["N"][0] == 2 and FO["i1_corrige"]["trace"] == I1["trace"],
     "i1 : L à 4 carreaux, N à 2 ; le segment tracé joint L' et N'")

q = Q["i2"]
I2 = FO["i2_enonce"]
a_2 = I2["axe"]
cont = I2["contour"]
cont_sym = sorted(cont) == sorted(sv(p, a_2) for p in cont)
manque = [h_ for h_ in I2["hublots"] if sv(h_, a_2) not in I2["hublots"]]
V.cle(q, [len(manque) == 1 and cont_sym, False, cont_sym and not manque, not cont_sym])
V.ok(cont_sym and manque == [(3, 5)] and abs(a_2 - 3) - I2["r"] > 0 and all(p[0] != a_2 for p in I2["hublots"]),
     "i2 : contour de la fusée symétrique (sommets recalculés) ; un hublot à 1 carreau de l'axe sans image")

q = Q["i3"]
I3 = FO["i3_corrige"]
b3 = I3["axe"]
dist3 = {n_: b3 - I3[n_][1] for n_ in "JEU"}
V.ok(dist3 == {"J": 1, "E": 2, "U": 3} and all(sh(I3[n_], b3)[1] <= I3["hauteur"] for n_ in "JEU"),
     f"i3 : distances à l'axe {dist3} ; images dans le quadrillage")
V.ok(q["etapes"][0].startswith("Repérer") and "$J'.$" in q["etapes"][1] and "$E'$" in q["etapes"][2] and q["etapes"][3].startswith("Relier")
     and "pliage" in q["etapes"][4], "i3 : ordre : compter, placer J', placer E' et U', relier, vérifier")
lab = I3["etiquettes"]
T3 = [I3[n_] for n_ in "JEU"]
T3p = [sh(p, b3) for p in T3]


def coupe_case(seg, i, j):
    """Le segment traverse-t-il l'intérieur de la case [i, i+1] x [j, j+1] ?"""
    (x1, y1), (x2, y2) = seg
    for k_ in range(1, 400):
        t_ = k_ / 400
        x_, y_ = x1 + t_ * (x2 - x1), y1 + t_ * (y2 - y1)
        if i + .05 < x_ < i + .95 and j + .05 < y_ < j + .95:
            return True
    return False


cotes3 = [(T[k_], T[(k_ + 1) % 3]) for T in (T3, T3p) for k_ in range(3)]
V.ok(not [n_ for n_, ((i, j), (ip, jp)) in lab.items() for sg in cotes3 if coupe_case(sg, i, j) or coupe_case(sg, ip, jp)],
     "i3 : aucune lettre posée dans une case traversée par un côté d'un des deux triangles")

q = Q["i4"]
I4 = FO["i4_enonce"]
a4 = I4["axe"]
T4 = [I4[n_] for n_ in "XYZ"]
V.vf(q, sorted(I4["copie"]) == sorted(sv(p, a4) for p in T4))
dec4 = {(c_[0] - p[0], c_[1] - p[1]) for c_, p in zip(I4["copie"], T4)}
loin = max(T4, key=lambda p: a4 - p[0])
V.ok(dec4 == {(12, 0)} and loin == I4["X"] and a4 - loin[0] == 5 and I4["copie"][0][0] - a4 == 7 and not axes_poly(T4)
     and max(I4["copie"], key=lambda p: p[0] - a4) != I4["copie"][0],
     "i4 : copie = triangle glissé de 12 carreaux ; X le plus loin de l'axe (5 carreaux) ; sa copie à 7 carreaux et n'est plus la plus loin ; XYZ sans axe propre")
lab4 = FO["i4_corrige"]["etiquettes"]
V.ok(len(set(lab4.values())) == 6 and not [n_ for n_, (i, j) in lab4.items() for sg in FO["i4_corrige"]["segs"] if coupe_case(sg, i, j)],
     "i4 : six lettres dans six cases distinctes, aucune traversée par un côté des trois triangles")

q = Q["i5"]
I5 = FO["i5_corrige"]
mot = I5["motif"]
cases5 = I5["cases"]
V.ok(all(i_ >= I5["a"] and j_ >= I5["b"] for i_, j_ in mot) and len(set(mot)) == ent(q["enonce"])[0],
     "i5 : 7 cases, toutes dans le quart en haut à droite")
comp = set(mot)
comp |= {(2 * I5["a"] - 1 - i_, j_) for i_, j_ in comp}
comp |= {(i_, 2 * I5["b"] - 1 - j_) for i_, j_ in comp}
V.saisies(q, sp.Integer(len(comp)))
trois = set(mot) | {(2 * I5["a"] - 1 - i_, j_) for i_, j_ in mot} | {(i_, 2 * I5["b"] - 1 - j_) for i_, j_ in mot}
V.ok(set(cases5) == comp and q["refusees"] == [str(2 * len(mot)), str(len(trois)), str(len(mot))],
     f"i5 : dessin complété = {len(comp)} cases (corrigé identique) ; refusées : un seul axe (14), motif reflété deux fois (21), motif seul (7)")

interdits_enonces({"h1_enonce": ["axe"], "h2_enonce": ["K'", "10"], "h3_enonce": ["P'", "Q'", "R'", "T'"],
                   "h4_enonce": ["axe", "pli"], "h5_enonce": ["U'", "V'", "W'"], "i1_enonce": ["L'", "N'"],
                   "i2_enonce": ["hublot", "image"], "i4_enonce": ["X'", "glissée"], "i5_enonce": ["28"]})

# ================================================================ données
V.titre("Données")
DON = [r"lettre $H$", r"à $5$ carreaux", r"$KK' = 10$ carreaux", r"[LN]", r"fusée", r"$JEU$", r"$XYZ$", r"$7$ cases"]
DEJA = [r"GHI", r"DEF", r"A′", r"$6+6=12$", r"sapin"]
controle_donnees(DON, DEJA, "GHI, DEF, A′, 6 + 6 = 12, sapin")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
