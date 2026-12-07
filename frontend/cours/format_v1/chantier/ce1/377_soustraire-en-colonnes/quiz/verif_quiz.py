# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Soustraire en colonnes » (CE1, notion 377).

soustractions refaites colonne par colonne avec les échanges ; échanges, retenues et alignement relus sur les figures ; erreurs des élèves recalculées : bas moins haut, échange non décompté, zéros comptés pour 10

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
# ---------------------------------------------------------------- outils propres au quiz 377
scan_relations(40)
FO = FM.FORMES


def soustraire(a_, b_, oubli=(), zeros10=False):
    """Soustraction en colonnes refaite ici, rang par rang depuis les unités, par « emprunts » : quand le chiffre du
    haut est trop petit, il reçoit 10 et le rang de gauche donne 1 (à travers les zéros : chaque zéro traversé devient
    9). Erreurs d'élève : oubli = rangs dont l'échange n'est pas décompté à gauche ; zeros10 = chaque zéro compté pour
    10 sans rien décompter. Renvoie (résultat, {rang : valeur finale du chiffre du haut qui a changé})."""
    n_ = len(str(a_))
    h_ = [a_ // 10 ** r_ % 10 for r_ in range(n_)]
    d0 = list(h_)
    res = 0
    if zeros10:
        # le mille « ouvert » une seule fois, mais chaque zéro compté pour 10
        h_ = [10 if (v_ == 0 and r_ < n_ - 1) else v_ for r_, v_ in enumerate(h_)]
        h_[-1] -= 1
    for r_ in range(n_):
        bas = b_ // 10 ** r_ % 10
        if h_[r_] < bas:
            h_[r_] += 10
            if r_ not in oubli and not zeros10:
                k_ = r_ + 1
                while h_[k_] == 0:
                    h_[k_] = 9
                    k_ += 1
                h_[k_] -= 1
        res += (h_[r_] - bas) * 10 ** r_
    return res, {r_: h_[r_] for r_ in range(n_) if h_[r_] != d0[r_]}


def inverse(a_, b_):
    """Erreur « bas moins haut » : dans chaque colonne, le plus grand moins le plus petit."""
    return sum(abs(a_ // 10 ** r_ % 10 - b_ // 10 ** r_ % 10) * 10 ** r_ for r_ in range(len(str(a_))))


def retenues(termes):
    ret, c_, r_ = {}, 0, 0
    while r_ < len(str(sum(termes))) - 1:
        c_ = (sum(t_ // 10 ** r_ % 10 for t_ in termes) + c_) // 10
        if c_:
            ret[r_ + 1] = c_
        r_ += 1
    return ret


POSES = [(n_, p_) for n_, f_ in FO.items() for p_ in f_.get("poses", [])]
mal = []
for n_, p_ in POSES:
    t_ = p_["termes"]
    if any(p_["colonnes"].get((i_, r_)) != int(d_) for i_, v_ in enumerate(t_) for r_, d_ in enumerate(reversed(str(v_)))):
        mal.append((n_, "alignement"))
    if p_["signe"] == "-" and len(t_) == 2:
        if p_["resultat"] is not None and p_["resultat"] != t_[0] - t_[1]:
            mal.append((n_, "résultat"))
        if "_corrige" in n_ and p_["echanges"] != soustraire(*t_)[1]:
            mal.append((n_, "échanges"))
        if t_[0] < t_[1]:
            mal.append((n_, "petit nombre en haut"))
    if p_["signe"] == "+":
        if p_["resultat"] != sum(t_) or ("_corrige" in n_ and p_["retenues"] != retenues(t_)):
            mal.append((n_, "addition"))
    if "_enonce" in n_ and (p_["echanges"] or p_["retenues"]):
        mal.append((n_, "échange dans un énoncé"))
nb_ech = sum(len(p_["echanges"]) for _n, p_ in POSES)
V.ok(not mal and len(POSES) >= 20 and nb_ech >= 20,
     f"les {len(POSES)} opérations posées : chiffres alignés par la droite, résultats, échanges ({nb_ech}) et retenues recalculés colonne par colonne {mal}")


def pose_de(nom, k=0):
    return FO[nom]["poses"][k]


# ================================================================ quiz 1
V.titre("Quiz 1 : poser, échanger, zéro au milieu")
q = Q["r1"]
a1, b1, _a1, d1, b1b = nombres(q["enonce"])
p1 = pose_de("r1_corrige")
V.cle(q, [nombres(c_) == [a1 % 10] and c_.startswith("Sous") for c_ in q["choix"]])
V.ok(d1 == b1 % 10 and b1b == b1 and p1["colonnes"][(1, 0)] == d1 and p1["colonnes"][(0, 0)] == a1 % 10 and p1["colonnes"][(1, 1)] == b1 // 10
     and pose_de("r1_enonce")["termes"] == [a1] and FO["r1_enonce"]["carte"] == b1 and p1["resultat"] == a1 - b1 and not soustraire(a1, b1)[1],
     f"r1 : {a1} − {b1} : le {d1} sous le {a1 % 10} (unités) ; {a1} − {b1} = {a1 - b1}")

q = Q["r2"]
a2, b2 = nombres(q["enonce"])
V.vf(q, not soustraire(a2, b2)[1])
V.ok(all(a2 // 10 ** r_ % 10 > b2 // 10 ** r_ % 10 for r_ in range(3)) and pose_de("r2_corrige")["resultat"] == a2 - b2,
     f"r2 : {a2} − {b2} = {a2 - b2} ; chaque chiffre du haut est plus grand : aucun échange")

q = Q["r3"]
LIB = {(): "aucun échange", (0,): "un échange, pour les unités", (1,): "un échange, pour les dizaines", (0, 1): "deux échanges"}


def ouverts(a_, b_):
    """Rangs où il faut échanger (le chiffre du haut, après les échanges précédents, est trop petit)."""
    _r, ech = soustraire(a_, b_)
    return tuple(sorted(r_ for r_ in ech if ech[r_] >= 10))


g3 = [tuple(nombres(g_)) for g_ in q["gauche"]]
cl3 = [LIB[ouverts(*t_)] for t_ in g3]
app = [[c_ == d_ for d_ in q["droite"]] for c_ in cl3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and [p_["termes"] for p_ in FO["r3_enonce"]["poses"]] == [list(t_) for t_ in g3]
     and [p_["resultat"] for p_ in FO["r3_corrige"]["poses"]] == [a_ - b_ for a_, b_ in g3] and all(b_ < a_ for a_, b_ in g3),
     f"r3 : échanges recalculés {dict(zip(q['gauche'], cl3))} ; appariement unique")

q = Q["r4"]
a4, b4, h4, l4, r4 = nombres(q["enonce"])
V.vf(q, False if b4 % 10 > a4 % 10 else (h4, l4) == (a4 % 10, b4 % 10))
V.ok((h4, l4, r4) == (b4 % 10, a4 % 10, b4 % 10 - a4 % 10) and soustraire(a4, b4)[1] == {0: a4 % 10 + 10, 1: a4 // 10 % 10 - 1}
     and pose_de("r4_corrige")["resultat"] == a4 - b4 and r"$%d - %d = %d$" % (a4 % 10 + 10, b4 % 10, a4 % 10 + 10 - b4 % 10) in FIG["r4_corrige"],
     f"r4 : {a4} − {b4} : {a4 % 10} < {b4 % 10}, on ouvre une dizaine : {a4 % 10 + 10} − {b4 % 10} = {a4 % 10 + 10 - b4 % 10} ; résultat {a4 - b4}")

q = Q["r5"]
a5, b5 = nombres(q["enonce"])
res5, ech5 = soustraire(a5, b5)
c5 = [nombres(c_) for c_ in q["choix"]]
V.cle(q, [a5 // 10 % 10 == 0 and a5 % 10 < b5 % 10, c5[1] == [ech5[2], ech5[1]], c5[2] == [ech5[0], ech5[0], b5 % 10, ech5[0] - b5 % 10],
          c5[3] == [0, 0] and ech5.get(1, 0) == 0, c5[4] == [res5]])
V.ok(res5 == a5 - b5 and ech5 == {2: 6, 1: 9, 0: 15} and c5[4] == [inverse(a5, b5)] and pose_de("r5_corrige")["resultat"] == res5,
     f"r5 : {a5} − {b5} = {res5} ; échanges {ech5} ; piège « bas moins haut » {inverse(a5, b5)}")

# ================================================================ quiz 2
V.titre("Quiz 2 : retirer à 1 000, vérifier")
q = Q["s1"]
a6, b6, r6 = nombres(q["enonce"])
V.vf(q, a6 - b6 == r6)
V.ok(a6 == 1000 and r6 == soustraire(a6, b6, zeros10=True)[0] and soustraire(a6, b6)[1] == {3: 0, 2: 9, 1: 9, 0: 10} and pose_de("s1_corrige")["resultat"] == a6 - b6,
     f"s1 : {a6} − {b6} = {a6 - b6} ; {r6} = chaque zéro compté pour 10")

q = Q["s2"]
a7, b7, r7 = nombres(q["enonce"])
V.cle(q, [nombres(c_) == [r7, b7] and "+" in c_ for c_ in q["choix"]])
V.ok(a7 - b7 == r7 and pose_de("s2_enonce")["termes"] == [a7, b7] and pose_de("s2_enonce")["resultat"] == r7
     and pose_de("s2_corrige")["termes"] == [r7, b7] and pose_de("s2_corrige")["signe"] == "+" and pose_de("s2_corrige")["resultat"] == a7,
     f"s2 : {a7} − {b7} = {r7} se vérifie par {r7} + {b7} = {r7 + b7}")

q = Q["s3"]
a8, b8 = nombres(q["enonce"])
e8 = [nombres(e_) for e_ in q["etapes"]]
_r8, ech8 = soustraire(a8, b8)
V.ok(e8[0] == [ech8[2], ech8[1], ech8[0]] and e8[1] == [ech8[0], b8 % 10, ech8[0] - b8 % 10] and e8[2] == [ech8[1], b8 // 10 % 10, ech8[1] - b8 // 10 % 10]
     and e8[3] == [ech8[2], b8 // 100, ech8[2] - b8 // 100] and int("".join(str(e_[-1]) for e_ in e8[:0:-1])) == a8 - b8 and pose_de("s3_corrige")["resultat"] == a8 - b8,
     f"s3 : {a8} − {b8} = {a8 - b8} ; étapes recalculées (le mille ouvert, puis unités, dizaines, centaines)")

q = Q["s4"]
a9, b9, t9, t9b, b9b, v9 = nombres(q["enonce"])
V.vf(q, a9 - b9 != t9)
V.ok(t9 == soustraire(a9, b9, oubli={0})[0] and t9b == t9 and b9b == b9 and t9 + b9 == v9 != a9
     and FO["s4_enonce"] == {"calcul": (a9, b9), "trouve": t9, "verification": (t9, b9, v9)}
     and [(p_["signe"], p_["resultat"]) for p_ in FO["s4_corrige"]["poses"]] == [("-", a9 - b9), ("+", a9)],
     f"s4 : Tom trouve {t9} (échange des unités non décompté), vérification {v9} ≠ {a9} ; en réalité {a9 - b9}")

q = Q["s5"]
d10, r10 = nombres(q["enonce"])
V.saisies(q, sp.Integer(d10 - r10))
V.ok(q["refusees"] == [str(inverse(d10, r10)), str(soustraire(d10, r10, oubli={0})[0]), str(d10 + r10)] and FO["s5_enonce"] == {"pages": d10, "reste": r10}
     and pose_de("s5_corrige")["resultat"] == d10 - r10 and len(soustraire(d10, r10)[1]) == 3,
     f"s5 : {d10} − {r10} = {d10 - r10} (deux échanges) ; refusées : bas moins haut, échange non décompté, somme")

# ================================================================ données
V.titre("Données")
DON = ["Pour poser $496 - 52$", "Pour calculer $687 - 254$", "$784 - 396$", "Dans $652 - 138$", "Pour calculer $705 - 248$",
       "$1\\,000 - 263 = 847$", "Pour vérifier $815 - 349 = 466$", "Pour calculer $1\\,000 - 584$", "Tom calcule $623 - 185$", "Un livre a $512$ pages"]
DEJA = ["Donc 586 − 243", "3 dizaines deviennent 2", "4 centaines deviennent 3", "503 − 167", "000 − 462", "274 + 158 = 432",
        "Pose la soustraction 602 − 278", "Noé calcule 402 − 168"]
controle_donnees(DON, DEJA, "8 exemples des sources : 586 − 243, 432 − 158 (deux échanges), 503 − 167, 1 000 − 462, 274 + 158, 602 − 278, 402 − 168")
controle_nombres()
interdits_enonces({"r1_enonce": ["444"], "r2_enonce": ["433"], "r3_enonce": ["423", "428", "393", "388"], "r4_enonce": ["514", "12"], "r5_enonce": ["457", "15"],
                   "s1_enonce": ["737"], "s2_enonce": ["815 + 349"], "s3_enonce": ["416"], "s4_enonce": ["438"], "s5_enonce": ["236"]})

# ================================================================ figures
fin_figures()
V.fin()
