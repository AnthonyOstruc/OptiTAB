# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Égalités, régularités et programmes » (CM2, notion 311).

Égalités recalculées et nombres manquants cherchés ; symboles ; suites prolongées et rangs ; programmes exécutés
et remontés ; robot simulé case par case ; motif recompté ; données absentes des sources.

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
# ---------------------------------------------------------------- outils propres au quiz 311
FO = FM.FORMES
TB = FM.TABLEAUX
scan_relations(30)
CASE_ = BS + "square"


def resout(eg):
    """Nombres entiers de 0 à 1 000 qui rendent juste l'égalité à case « $… \\square … = … $ »."""
    g_, d_ = eg.strip("$").split("=")
    return [k for k in range(0, 1001) if valeur("$" + g_.replace(CASE_, "(%d)" % k) + "$") == valeur("$" + d_.replace(CASE_, "(%d)" % k) + "$")]


OPS = {"multiplier par": lambda x, n: x * n, "ajouter": lambda x, n: x + n, "retirer": lambda x, n: x - n,
       "diviser par": lambda x, n: Fr(x, n)}


def programme(t_):
    return [(o_, int(n_)) for o_, n_ in re.findall(r"(multiplier par|ajouter|retirer|diviser par) \$(\d+)\$", t_)]


def executer(prog, x):
    for o_, n_ in prog:
        x = OPS[o_](x, n_)
    return x


DIRS = {"le haut": 90, "la droite": 0, "le bas": 270, "la gauche": 180}


def deplace(case, ang, instr):
    x, y = "ABCDE".index(case[0]), int(case[1])
    for t_ in instr:
        if "quart de tour à droite" in t_:
            ang = (ang - 90) % 360
        elif "quart de tour à gauche" in t_:
            ang = (ang + 90) % 360
        elif "demi-tour" in t_:
            ang = (ang + 180) % 360
        else:
            n_ = nombres(t_)[0] * (1 if t_.startswith("avancer") else -1)
            x += n_ * round(math.cos(math.radians(ang)))
            y += n_ * round(math.sin(math.radians(ang)))
    return "ABCDE"[x] + str(y), ang


# ================================================================ quiz 1
V.titre("Quiz 1 : égalités, symboles, suites")
q = Q["u1"]
eg1 = formules(q["enonce"])[0]
sol1 = resout(eg1)
V.ok(len(sol1) == 1, f"u1 : une seule valeur rend l'égalité juste {sol1}")
V.cle(q, [nombres(c_)[0] == sol1[0] for c_ in q["choix"]])
g1 = valeur("$" + eg1.split("=")[0] + "$")
a1_, b1_, c1_ = nombres(eg1)
V.ok([nombres(c_)[0] for c_ in q["choix"][1:]] == [g1, g1 + c1_, b1_ + c1_] and FO["u1_corrige"]["haut"] == [a1_, b1_]
     and sum(FO["u1_corrige"]["bas"]) == sum(FO["u1_corrige"]["haut"]) and FO["u1_corrige"]["bas"][0] == sol1[0],
     "u1 : pièges = le résultat 46, 46 + 15, 19 + 15 ; barres de même longueur (46 = 31 + 15)")

q = Q["u2"]
e2 = formules(q["enonce"])
tri = BS + "triangle"
n2 = e2[0].split("=")[0].count(tri)
tot2 = nombres(e2[0].split("=")[1])[0]
v2 = Fr(tot2, n2)
V.vf(q, v2.denominator == 1 and valeur("$" + e2[1].split("=")[0].replace(tri, str(v2)) + "$") == valeur("$" + e2[1].split("=")[1] + "$"))
V.ok(FO["u2_corrige"] == {"parts": n2, "total": tot2, "valeur": int(v2)}, "u2 : trois parts égales de 8 dans la figure")

q = Q["u3"]
sol3 = [resout(g_) for g_ in q["gauche"]]
V.ok(all(len(s_) == 1 for s_ in sol3), f"u3 : chaque égalité a une seule solution {sol3}")
app = [[s_[0] == nombres(d_)[0] for d_ in q["droite"]] for s_ in sol3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1, "u3 : appariement unique (43, 7, 9, 13)")
T3 = TB["u3_corrige"]
V.ok([nombres(l_[2])[0] for l_ in T3[1:]] == [s_[0] for s_ in sol3] and resout("$(3 " + BS + "times " + CASE_ + ") = 31$") == [],
     "u3 : tableau du corrigé = solutions ; piège : diviser 31 par 3 d'abord ne tombe pas juste")

q = Q["u4"]
d4, n4 = nombres(q["enonce"])[:2]
R4 = FO["u4_corrige"]["rangees"]
V.ok(R4[0] == [d4 + 3 * i_ for i_ in range(4)] and R4[1] == [d4 * 2 ** i_ for i_ in range(4)] and R4[0][1] == R4[1][1] == n4,
     "u4 : « ajouter 3 » et « doubler » donnent le même début 3 ; 6 (suites recalculées)")
V.vf(q, len({R4[0][2], R4[1][2]}) == 1)

q = Q["u5"]
t5 = nombres(q["enonce"])
ec = {b_ - a_ for a_, b_ in zip(t5, t5[1:])}
r5 = ec.pop() if len(ec) == 1 else None
suite5 = [t5[0] + i_ * r5 for i_ in range(200)]
c5 = q["choix"]
verites = [r5 == nombres(c5[0])[0], suite5[4] == nombres(c5[1])[-1] and nombres(c5[1])[0] == suite5[3], suite5[5] == nombres(c5[2])[0],
           all(v_ % 2 == 1 for v_ in suite5), nombres(c5[4])[0] in suite5]
V.cle(q, verites)
V.ok(FO["u5_corrige"]["rangees"][0] == suite5[:7] and suite5[5] == 27, "u5 : suite du corrigé recalculée ; sixième terme 27 (piège 28)")

# ================================================================ quiz 2
V.titre("Quiz 2 : rangs lointains, programmes")
q = Q["v1"]
a1, r1, n1, c1 = nombres(q["enonce"])[:4]
V.vf(q, a1 + (n1 - 1) * r1 == c1)
V.ok(FO["v1_corrige"]["rangees"][0] == [a1, a1 + r1, a1 + 2 * r1, None, a1 + (n1 - 1) * r1] and a1 + n1 * r1 == 64,
     "v1 : 9 ajouts de 6 (piège : 10 ajouts donnent 64)")

q = Q["v2"]
P2 = programme(q["enonce"])
x2 = nombres(q["enonce"])[-1]
out2 = executer(P2, x2)
V.cle(q, [nombres(c_)[0] == out2 for c_ in q["choix"]])
V.ok(P2 == [("multiplier par", 3), ("ajouter", 7)] and nombres(q["choix"][1])[0] == executer(P2[::-1], x2)
     and FO["v2_corrige"]["chaines"][0][0] == [x2, executer(P2[:1], x2), out2], "v2 : 8 → 24 → 31 ; piège = ordre inversé (45)")

q = Q["v3"]
P3 = programme(q["enonce"])
s3 = nombres(q["enonce"].split("obtenu")[1])[0]
dep3 = [x_ for x_ in range(0, 200) if executer(P3, x_) == s3]
e_ = q["etapes"]
V.ok(dep3 == [9] and P3 == [("ajouter", 5), ("multiplier par", 3)], "v3 : une seule entrée donne 42 : 9")
V.ok([x_.split()[0] for x_ in e_] == ["Repérer", "La", "Défaire", "Vérifier", "Conclure"] and "multiplier" in e_[0]
     and nombres(e_[1])[-1] == s3 // 3 and nombres(e_[2])[-1] == dep3[0] and nombres(e_[4])[0] == dep3[0],
     "v3 : repérer la dernière instruction, la défaire (÷ 3), défaire + 5, vérifier, conclure : nombres recalculés")
V.ok(FO["v3_corrige"]["chaines"][0][0] == [9, 14, 42] and FO["v3_corrige"]["chaines"][1][0] == [42, 14, 9] and (s3 - 5) % 3 != 0,
     "v3 : chaîne aller 9 → 14 → 42, retour 42 → 14 → 9 ; piège : 42 - 5 = 37 ne se divise pas par 3")

q = Q["v4"]
dep4 = re.search(r"est en ([A-E][1-5])", q["enonce"])[1]
reg4 = DIRS[re.search(r"regarde vers (le haut|la droite|le bas|la gauche)", q["enonce"])[1]]
ins4 = q["enonce"].split("exécute : ")[1].split(". Il arrive")[0].split(" ; ")
fin4 = deplace(dep4, reg4, ins4)
ann = re.search(r"arrive en ([A-E][1-5]) et regarde vers (le haut|la droite|le bas|la gauche)", q["enonce"])
V.vf(q, fin4 == (ann[1], DIRS[ann[2]]))
et4 = FO["v4_corrige"]["etapes"]
V.ok(fin4[0] == ann[1] and fin4[1] == 0 and [(c_[0] + str(c_[1]), a_) for c_, a_ in et4] == [deplace(dep4, reg4, ins4[:k + 1]) for k in range(3)],
     "v4 : simulation case par case : C2 (regard à droite), E2, D2 ; la case annoncée est juste, le regard non (piège)")
tri4 = re.findall(r"\\fill\[otNavy\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\) -- cycle;", FIG["v4_enonce"])
V.ok(len(tri4) == 1 and abs(float(tri4[0][0]) - 2.5 * FM.C4) < 1e-3 and abs(float(tri4[0][1]) - (1.5 * FM.C4 + .2)) < 1e-3,
     "v4 : robot de l'énoncé en C2, pointe vers le haut")

q = Q["v5"]
M5 = FO["v5_enonce"]["motifs"]
V.ok(M5 == [2 * n_ + 1 for n_ in (1, 2, 3)] and FIG["v5_enonce"].count(r"\filldraw[fill=") == sum(M5),
     "v5 : motifs recomptés dans la figure : 3, 5, 7 carreaux (2 × n + 1)")
c5_ = nombres(q["enonce"])[-1]
V.saisies(q, sp.Integer((c5_ - 1) // 2))
V.ok((c5_ - 1) % 2 == 0 and [int(r_) for r_ in q["refusees"]] == [c5_ - 1, (c5_ + 1) // 2], "v5 : étape 20 ; refusées = coin non partagé (40), coin oublié (21)")

interdits_enonces({"v4_enonce": ["D2", "E2", "droite", "gauche"], "v5_enonce": ["41", "20"]})

# ================================================================ données
V.titre("Données")
DON = [r"$27 + 19 = \square + 15$", r"$\triangle + \triangle + \triangle = 24$", r"$7$ ; $11$ ; $15$ ; $19$", r"commence à $4$",
       r"$29 + 14 = \square + 30$", "motif en L", r"ajouter $5$, puis multiplier par $3$"]
DEJA = [r"$347=20+327$", r"$24\times5=120$", r"$18\div2=9$", r"$5+99\times3=302$", r"$27-17=10$", "E4"]
controle_donnees(DON, DEJA, "347=20+327, 24×5=120, 18÷2=9, 5+99×3=302, 27-17=10, E4")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
