# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Additionner en colonnes » (CE2, notion 336).

Vérifications : chaque addition posée refaite colonne par colonne, retenues recalculées, pièges recalculés
(retenues oubliées, retenue de 2 réduite à 1, terme mal aligné), estimations.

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
# ---------------------------------------------------------------- outils propres au quiz 336
scan_relations(30)
TB = FM.TABLEAUX
FO = FM.FORMES


def retenues(termes):
    """Retenues d'une addition, recalculées colonne par colonne : {rang qui reçoit : valeur}."""
    ret, r_, c_ = {}, 0, 0
    while any(t_ // 10 ** r_ for t_ in termes) or c_:
        c_ = (sum(t_ // 10 ** r_ % 10 for t_ in termes) + c_) // 10
        if c_:
            ret[r_ + 1] = c_
        r_ += 1
    return ret


def sans_retenue(termes):
    """Résultat obtenu en écrivant le chiffre des unités de chaque colonne sans rien reporter."""
    n_ = max(len(str(t_)) for t_ in termes)
    return sum((sum(t_ // 10 ** r_ % 10 for t_ in termes) % 10) * 10 ** r_ for r_ in range(n_))


def chiffre(n_, r_):
    return n_ // 10 ** r_ % 10


def colonne(termes, r_):
    return [chiffre(t_, r_) for t_ in termes if t_ >= 10 ** r_]


# toutes les additions posées des figures sont refaites
poses = [(nom, p_) for nom, d_ in FO.items() for p_ in d_.get("poses", [])]
V.ok(all(p_["signe"] == "+" and p_["resultat"] == sum(p_["termes"]) and p_["retenues"] == retenues(p_["termes"]) for _n, p_ in poses)
     and len(poses) == 13, f"les {len(poses)} additions posées des figures : sommes et retenues recalculées colonne par colonne")

# ================================================================ quiz 1
V.titre("Quiz 1 : poser et retenir")
q = Q["g1"]
a1, b1 = [entier(f_) for f_ in formules(q["enonce"])[0].split("+")]


def place_juste(c_):
    paires = re.findall(r"le \$(\d)\$ sous le \$(\d)\$", c_)
    rang_b = {int(d_): len(str(b1)) - 1 - i_ for i_, d_ in enumerate(str(b1))}
    return len(paires) == 2 and all(chiffre(a1, rang_b[int(x_)]) == int(y_) for x_, y_ in paires)


V.cle(q, [place_juste(c_) for c_ in q["choix"]])
V.ok(FO["g1_corrige"]["poses"][0]["termes"] == [a1, b1] and len(set(str(b1))) == 2 and len(set(str(a1))) == 4,
     f"g1 : {a1} + {b1} : chaque chiffre de {b1} sous le chiffre de même rang de {a1} ; somme {a1 + b1}")

q = Q["g2"]
t2 = nombres(q["enonce"])[:2]
u1, u2, tot, ecrit, ret = nombres(q["enonce"])[2:7]
V.vf(q, [u1, u2] == colonne(t2, 0) and tot == u1 + u2 and ecrit == tot % 10 and ret == tot // 10)
V.ok(FO["g2_corrige"]["poses"][0]["termes"] == t2 and retenues(t2) == {1: 1}, f"g2 : {t2} : unités {u1} + {u2} = {tot} ; somme {sum(t2)}")

q = Q["g3"]
S3 = [sum(nombres(g_)) for g_ in q["gauche"]]
app = [[s_ == entier(d_) for d_ in q["droite"]] for s_ in S3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1
     and [p_["termes"] for p_ in FO["g3_corrige"]["poses"]] == [nombres(g_) for g_ in q["gauche"]]
     and all(retenues(nombres(g_)) for g_ in q["gauche"]),
     f"g3 : sommes {S3}, chacune avec retenue ; les quatre additions posées dans le corrigé ; appariement unique")

q = Q["g4"]
t4 = [entier(f_) for f_ in formules(q["enonce"])[0].split("+")]
dit4 = entier(formules(q["enonce"])[1])
V.vf(q, sum(t4) == dit4)
V.ok(dit4 == sans_retenue(t4) and len(retenues(t4)) == 3, f"g4 : {t4} = {sum(t4)} ; {dit4} = résultat sans aucune retenue")

q = Q["g5"]
t5 = [entier(f_) for f_ in formules(q["enonce"])[0].split("+")]
R5 = retenues(t5)
c5 = q["choix"]
f5 = formules(c5[2])[0]
V.cle(q, [entier(c5[0]) == sum(t5), 1 in R5, relation(f5) and nombres(f5)[:-1] == colonne(t5, 1) + [R5.get(1, 0)],
          entier(c5[3]) == sum(t5), 3 not in R5])
V.ok(entier(c5[3]) == sum(t5) - 1000 and R5 == {1: 1, 3: 1}, f"g5 : {t5} = {sum(t5)}, retenues {R5} ; piège {entier(c5[3])} (retenue des milliers oubliée)")

# ================================================================ quiz 2
V.titre("Quiz 2 : trois termes et contrôle")
q = Q["h1"]
t_h = [entier(x_) for x_ in formules(q["enonce"])[0].split("+")]
u_h = [entier(x_) for x_ in formules(q["enonce"])[1].split("+")]
V.vf(q, sum(t_h) == sum(u_h) and sorted(t_h) == sorted(u_h))
V.ok([p_["termes"] for p_ in FO["h1_corrige"]["poses"]] == [t_h, u_h] and t_h == u_h[::-1],
     f"h1 : {t_h} et {u_h} posées dans les deux ordres : {sum(t_h)}")

q = Q["h2"]
t2h = [entier(x_) for x_ in formules(q["enonce"])[0].split("+")]
est = sum(round(t_, -2) for t_ in t2h)
V.cle(q, [entier(c_) == est for c_ in q["choix"]])
V.ok(abs(sum(t2h) - est) <= 100 and [entier(l_[1]) for l_ in TB["h2_corrige"][1:]] == [round(t_, -2) for t_ in t2h] + [est]
     and sorted(entier(c_) for c_ in q["choix"]) == sorted([est, est - 1000, est // 10, est + 1000]),
     f"h2 : arrondis à la centaine {[round(t_, -2) for t_ in t2h]} : {est} ; exact {sum(t2h)}")

q = Q["h3"]
t3 = [entier(x_) for x_ in formules(q["enonce"])[0].split("+")]
R3 = retenues(t3)
E3 = q["etapes"]
cols = [colonne(t3, r_) + ([R3[r_]] if r_ in R3 else []) for r_ in range(4)]
V.ok(E3[0].startswith("Aligner") and all(relation(formules(E3[r_ + 1])[0]) and nombres(formules(E3[r_ + 1])[0])[:-1] == cols[r_] for r_ in range(4))
     and R3 == {1: 2, 2: 2} and sum(t3) == 3900 and E3[4].endswith("trois-mille-neuf-cents."),
     f"h3 : {t3} : colonnes {cols}, retenues {R3} : {sum(t3)} ; étapes dans l'ordre du calcul")

q = Q["h4"]
t4h = [entier(x_) for x_ in formules(q["enonce"])[0].split("+")]
dit_h4 = entier(formules(q["enonce"])[1])
est4 = round(t4h[0], -2) + round(t4h[1], -1)
V.vf(q, abs(dit_h4 - est4) <= 100)
V.ok(dit_h4 == t4h[0] + t4h[1] * 10 and abs(sum(t4h) - est4) <= 100 and FO["h4_corrige"]["poses"][0]["termes"] == t4h,
     f"h4 : estimation {est4}, exact {sum(t4h)} ; {dit_h4} = {t4h[1]} aligné par la gauche ({t4h[1] * 10})")

q = Q["h5"]
t5h = nombres(q["enonce"])[:3]
V.saisies(q, sp.Integer(sum(t5h)))
R5h = retenues(t5h)
faux_un = sum(t5h) - 100 if R5h.get(2) == 2 else None
V.ok([int(r_) for r_ in q["refusees"]] == [sans_retenue(t5h), faux_un, t5h[0] + t5h[1]] and R5h == {1: 1, 2: 2, 3: 1}
     and abs(sum(round(t_, -2) for t_ in t5h) - sum(t5h)) <= 150,
     f"h5 : {t5h} = {sum(t5h)}, retenues {R5h} ; refusées : sans retenue, retenue 1 au lieu de 2, deux termes seulement")

# ================================================================ données
V.titre("Données")
DON = [r"$6\,172$", r"$3\,248$", r"$2\,457$", r"$2\,685$", r"$4\,509$", r"$1\,246$", r"$2\,894$", r"$1\,539$", r"$2\,496$", r"$2\,385$"]
DEJA = [r"$2\,134$", r"$2\,786$", r"$3\,507$", r"$1\,328$", r"$1\,685$", r"$3\,678$", r"$4\,006$", r"$1\,485$", r"$6\,579$", r"$3\,486$"]
controle_donnees(DON, DEJA, "2 134, 2 786, 3 507, 1 328, 1 685, 3 678, 4 006, 1 485, 6 579, 3 486")
controle_nombres()

# ================================================================ figures
fin_figures()
V.fin()
