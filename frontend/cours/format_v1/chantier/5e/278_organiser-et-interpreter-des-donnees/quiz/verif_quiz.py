# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Organiser et interpréter des données » (5e, notion 278).

Les figures gardent les données réelles (DONNEES et constantes de figures/figures.py) : effectifs, totaux,
bâtonnets du dépouillement, fréquences, angles des diagrammes circulaire et semi-circulaire, moyennes et
interprétations sont recalculés. Les égalités chiffrées des corrigés et des figures sont recalculées (pourcentages
et degrés compris). Données absentes du cours, des exercices et de la fiche ; aucun objet nommé A à D dans une
question à boutons lettrés ; jamais « brevet » avant la 3e.

    python verif_quiz.py
"""
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
D = FM.DONNEES
EXO = V.QUIZ["quiz"][2]
EQ = {q_["id"]: q_ for q_ in EXO["questions"]}
BS = chr(92)
FRAC = re.compile(r"\\d?frac\{([^{}]*)\}\{([^{}]*)\}")
DEG = re.compile(r"\^\{?\\circ\}?")


def py(tex):
    s_ = DEG.sub("", tex.replace("$", "")).replace("−", "-").replace("{,}", ".")
    s_ = FRAC.sub(r"((\1)/(\2))", s_)
    for a_, b_ in ((BS + "left(", "("), (BS + "right)", ")"), (BS + "times", "*"), (BS + "div", "/"),
                   (BS + ",", ""), (BS + "%", "/100"), (BS + "neq", "!="), ("^", "**")):
        s_ = s_.replace(a_, b_)
    return s_.strip().rstrip(".")


def val(tex):
    e_ = re.sub(r"\d+(?:\.\d+)?", lambda m_: f"Fr('{m_.group(0)}')", py(tex))
    return eval(e_, {"Fr": Fr})


def formules(s_):
    return re.findall(r"\$([^$]+)\$", s_)


def nombre(s_, k=0):
    return val(formules(s_)[k])


def relation(tex):
    try:
        morceaux = re.split(r"(!=|<|>|=)", py(tex))
        v_ = [val(m_) for m_ in morceaux[0::2]]
    except SyntaxError:
        return False
    ops = morceaux[1::2]
    test = {"=": lambda u, w: u == w, "<": lambda u, w: u < w, ">": lambda u, w: u > w, "!=": lambda u, w: u != w}
    return all(test[o_](v_[i], v_[i + 1]) for i, o_ in enumerate(ops))


def dec(s_):
    return Fr(s_.replace(",", ".").replace(" ", ""))


def lettres(m_):
    return re.search(r"[a-zA-Z]", re.sub(r"\\(d?frac|times|div|left|right|neq|circ|%)", "", m_))


def chiffrees(texte):
    """Égalités chiffrées ; une tête littérale (« fréquence = », « angle = ») est retirée."""
    for m_ in formules(texte):
        if not re.search(r"(=|<|>|neq)", m_) or py(m_)[:1] in ("=", "<", ">", "*", "/"):
            continue
        parts = re.split(r"(?<![<>!])=", m_)
        while parts and lettres(parts[0]):
            parts.pop(0)
        if len(parts) >= 2 and not any(lettres(p_) for p_ in parts):
            yield "=".join(parts)


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q_["explication"] for q_ in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q_["explication"]) and "\n2. **" in q_["explication"] and "\n3. **" in q_["explication"]
         for q_ in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure)" in q_["explication"] for q_ in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all("on obtient" in q_["explication"] for q_ in V.QUESTIONS), "chaque corrigé conclut par « on obtient »")
V.ok(all(q_.get("figure_corrige") in FIG for q_ in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
V.ok(all("::: resultat\nVraies : " in q_["explication"] for q_ in V.QUESTIONS if q_["type"] == "multi"),
     "questions à cocher : le résultat nomme les affirmations vraies par leur contenu (« Vraies : … »)")
rang_re = re.compile(r"(la|le) (1re|1er|2e|3e|4e|5e)( |,|\.)|choix [A-E]\b|(première|deuxième|seconde|troisième|"
                     r"quatrième|cinquième|dernière) (affirmation|proposition|réponse|égalité|écriture|ligne|"
                     r"expression|phrase|valeur|formule|calcul|situation|colonne|graphique|mesure|étape|information)", re.I)
V.ok(not [q_["id"] for q_ in V.QUESTIONS if rang_re.search(q_["explication"] + q_["enonce"] + " ".join(q_.get("choix", [])))],
     "aucun choix cité par son rang (les choix sont mélangés à l'affichage)")
V.ok(not [q_["id"] for q_ in V.QUESTIONS if re.search(r"(?<!d)\\frac", q_["explication"] + q_["enonce"] + " ".join(q_.get("choix", [])))],
     "fractions en \\dfrac")


def lettres_ad(texte):
    """Lettre A, B, C ou D seule (point, objet), avec ou sans $ : elle se confondrait avec les boutons lettrés."""
    maths = " ".join(re.sub(r"\\[a-zA-Z]+", "", m_) for m_ in formules(texte))
    hors = re.sub(r"\$[^$]+\$", " ", texte)
    return re.search(r"[A-D]", maths) or re.search(r"(?<![A-Za-zÀ-ÿ'’])[A-D](?![A-Za-zÀ-ÿ'’])", hors)


ad = []
for q_ in V.QUESTIONS:
    if q_["type"] in ("qcm", "associer"):
        t_ = " ".join([q_["enonce"], q_["explication"]] + q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", []))
        t_ += " ".join(re.findall(r"\{([^{}]*)\}", FIG.get(q_.get("figure") or "", "") + FIG[q_["figure_corrige"]]))
        if lettres_ad(t_):
            ad.append(q_["id"])
V.ok(not ad, f"aucun point ni objet nommé A à D dans les questions à boutons lettrés (énoncé, choix, corrigé, figures) {ad}")
V.ok(not [q_["id"] for q_ in V.QUESTIONS for e_ in q_.get("etapes", []) if not e_.endswith(".$")],
     "étapes d'ordre : le point final est dans la formule")
grilles = [tuple(sorted(q_["bonnes"])) for q_ in V.QUESTIONS if q_["type"] == "multi"]
V.ok(len(grilles) == len(set(grilles)), f"questions à cocher : grilles de réponses toutes différentes {grilles}")
types = {q_["type"] for q_ in V.QUESTIONS}
V.ok(types == {"qcm", "vf", "saisie", "multi", "associer", "ordre"}, f"les six types de questions sont présents {sorted(types)}")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_273.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_193.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV")
PP = V.QUIZ["parties"]
V.ok(len(PP) == 4 and all(f"## {r_}. {p_}" in cours for r_, p_ in zip(romains, PP)) and "## V." not in cours,
     "parties = titres du cours (I à IV)")
QZ = V.QUIZ["quiz"][:2]
V.ok(len(V.QUIZ["quiz"]) == 3 and [bl["parties"] for bl in QZ] == [PP[0:2], PP[2:4]],
     "5e : 2 quiz de cours (2 + 2 parties) puis l'épreuve")
V.ok([bl["duree"] for bl in QZ] == [6, 6], "durées : 6 min par quiz")
for bl in QZ:
    V.ok([q_["niveau"][0] for q_ in bl["questions"]] == list("DDEEA"), f"« {bl['titre']} » : niveaux D, D, E, E, A")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
    ordre_q = [PP.index(q_["partie"]) for q_ in bl["questions"]]
    V.ok(ordre_q == sorted(ordre_q), f"« {bl['titre']} » : questions dans l'ordre du cours {ordre_q}")
V.ok(EXO["parties"] == PP, "l'épreuve porte sur les quatre parties")
ordre_p = [PP.index(q_["partie"]) for q_ in EXO["questions"]]
V.ok(len(EXO["questions"]) == 8 and set(ordre_p) == set(range(4)) and ordre_p == sorted(ordre_p),
     f"l'épreuve a 8 questions qui suivent l'ordre du cours et couvrent les quatre parties {ordre_p}")
V.ok([q_["niveau"][0] for q_ in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] == 25 and EXO.get("contexte_figure") == "x_contexte", "épreuve : 25 min, figure de contexte")
V.ok("{" not in EXO["titre"] and "$" not in EXO["titre"], "titre de l'épreuve en texte simple")
vfs = [q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf"]
V.ok(vfs.count(True) == 2 and vfs.count(False) == 2, f"vrai-faux : 2 vrais et 2 faux ({vfs})")
tout_quiz = " ".join(str(v_) for q_ in V.QUESTIONS for v_ in q_.values()) + EXO["contexte"] + EXO["titre"] + EXO["intro"] + \
    " ".join(bl["titre"] + bl["intro"] for bl in QZ)
V.ok("brevet" not in tout_quiz.lower(), "jamais « brevet » avant la 3e")
V.ok(not [q_["id"] for q_ in V.QUESTIONS if q_["type"] == "saisie" and q_.get("nature") != "nombre"], "saisies : nature « nombre »")

# --- données absentes des sources
enonces = " ".join(q_["enonce"] + " " + " ".join(q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", []) + q_.get("etapes", []))
                   for q_ in V.QUESTIONS) + " " + EXO["contexte"]


def nrm(s_, dollars):
    s_ = s_.replace(BS + ",", "").replace("’", "'")
    if not dollars:
        s_ = s_.replace("$", "")
    return re.sub(r"\s+", "", s_).lower()


def dans(d_, texte):
    if re.fullmatch(r"[^\W\d_]+([ -][^\W\d_]+)?", d_):
        return re.search(r"\b%s\b" % re.escape(d_.lower()), texte.lower()) is not None
    dol = d_.startswith("$") or d_.endswith("$")
    return re.search(r"(?<![0-9{},])" + re.escape(nrm(d_, dol)), nrm(texte, dol)) is not None


DONNEES = ["Timéo", "Lila", "Maëlle", "Hugo", "Elsa", "Selim", "pointure", "glace", "vanille", "escalade", "yeux", "tennis",
           "rugby", "escrime", "aviron", "festival", "croissants", "boulangeries", "guitare", "piste", "mangeoire", "mésanges",
           "moineaux", "rouges-gorges", "$28$ élèves", "$50$ élèves", "$36$ élèves"]
absentes = [d for d in DONNEES if not dans(d, enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if dans(d, tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = ["Léo", "Yanis", "Inès", "Nora", "piscine", "cantine", "gâteaux", "animaux", "boisson", "judo", "colis", "fraise"]
V.ok(all(dans(d, tout) for d in deja), f"exemples et contextes des sources relevés {[d for d in deja if not dans(d, tout)]}")
V.ok(not [d for d in deja if dans(d, enonces)], f"aucun des {len(deja)} contextes des sources n'est repris (prénoms, piscine, cantine…)")
# séries de données : aucune série d'un énoncé n'est celle d'un exercice ou du cours
series_src = [sorted(v_ for _, v_ in s_) if isinstance(s_, list) and s_ and isinstance(s_[0], tuple) else
              sorted(s_[1]) if isinstance(s_, tuple) else None for k_, s_ in FM._c.DONNEES.items()]
series_src = [s_ for s_ in series_src if s_]
series_q = [sorted(FM.A1_EFF.values()), sorted(e for _, e in FM.A2), sorted(e for _, e in FM.A3), sorted(e for _, e in FM.A4),
            sorted(e for _, e in FM.B1), sorted(FM.B4), sorted(e for _, e in FM.B3), sorted(e for _, e in FM.ESP), sorted(FM.MAT)]
V.ok(not [s_ for s_ in series_q if s_ in series_src], f"aucune des {len(series_q)} séries du quiz n'est une série du cours ou des exercices")

# ================================================================ quiz 1
V.titre("Quiz 1 : organiser des données et calculer des fréquences")
d1 = D["a1_corrige"]
vals = d1["valeurs"]
V.ok(len(vals) == 28 and {v_: vals.count(v_) for v_ in set(vals)} == d1["effectifs"] and all(isinstance(v_, int) for v_ in vals),
     f"a1 : 28 pointures relevées, effectifs {d1['effectifs']} ; valeurs numériques")
quant = all(isinstance(v_, int) for v_ in vals)
V.cle(Q["a1"], [quant, not quant, False, False])

e2 = D["a2_corrige"]["effectifs"]
traits = FIG["a2_enonce"].count(r"\draw[otNavy,line width=1pt]")
V.ok(traits == sum(e2.values()) == 30 and not re.search(r"\{\d+\}", FIG["a2_enonce"]),
     f"a2 : l'énoncé montre {traits} bâtonnets (paquets de cinq barrés), sans aucun effectif écrit")
V.vf(Q["a2"], e2["Vanille"] == 11 and sum(e2.values()) == 30)

e3 = dict(FM.A3)
f3 = Fr(e3["Escalade"], sum(e3.values()))
q = Q["a3"]
V.ok(sum(e3.values()) == 32 and f3 == Fr(3, 8), "a3 : 32 adhérents ; fréquence de l'escalade 12/32 = 3/8")
V.saisies(q, sp.Rational(f3 * 100))
V.ok(sorted(dec(x_) for x_ in q["refusees"]) == sorted([e3["Escalade"], f3, f3 * 10]), "a3 : refusées = effectif, fréquence décimale, virgule mal placée")

e4 = dict(FM.A4)
t4 = sum(e4.values())
V.ok(t4 == 50, "a4 : 50 élèves")
V.cle(Q["a4"], [Fr(e4["Bleus"], t4) == Fr(1, 5), Fr(e4["Bleus"], t4) == Fr(20, 100), Fr(e4["Verts"], t4) == Fr(9, 100),
                sum(Fr(v_, t4) for v_ in e4.values()) == 1, Fr(e4["Marron"], t4) > Fr(1, 2)])

ok5 = []
for (n_, a_, b_), g_, d_ in zip(FM.A5, Q["a5"]["gauche"], Q["a5"]["droite"]):
    ok5.append(g_.startswith(n_) and [int(x_) for x_ in re.findall(r"\$(\d+)\$", g_)] == [a_, b_] and Fr(a_, b_) == nombre(d_))
V.ok(all(ok5) and len(set(Q["a5"]["droite"])) == 4, "a5 : chaque club associé à sa fréquence (9/20 = 45 %, 6/25 = 24 %, 21/30 = 70 %, 13/50 = 26 %)")
V.ok(FM.A5[3][1] > FM.A5[0][1] and Fr(FM.A5[3][1], FM.A5[3][2]) < Fr(FM.A5[0][1], FM.A5[0][2]),
     "a5 : l'aviron a plus de filles que le tennis, mais une part plus faible (piège effectif / fréquence)")

# ================================================================ quiz 2
V.titre("Quiz 2 : représenter des données et calculer une moyenne")
t1 = dict(FM.B1)
q = Q["b1"]
V.cle(q, [nombre(ch) == t1["Concert"] for ch in q["choix"]])
V.ok([int(nombre(ch)) for ch in q["choix"][1:]] == [t1["Cirque"], 160, t1["Danse"]] and 160 % 20 == 0,
     "b1 : leurres = barre voisine, haut de l'axe, autre barre")

v2 = dict(FM.B2)
y0 = D["b2_enonce"]["y0"]
V.ok(y0 == 200 and Fr(v2["du Port"] - y0, v2["de la Gare"] - y0) == 3,
     "b2 : axe de l'énoncé à partir de 200 : la barre du Port paraît trois fois plus haute")
V.vf(Q["b2"], v2["du Port"] == 3 * v2["de la Gare"])

e3b = dict(FM.B3)
t3b = sum(e3b.values())
ang = {k_: Fr(v_ * 360, t3b) for k_, v_ in e3b.items()}
V.ok(t3b == 36 and Fr(360, t3b) == 10 and [ang[k_] for k_ in ("Guitare", "Piano", "Batterie", "Violon")] == [150, 90, 80, 40]
     and sum(ang.values()) == 360, "b3 : 1 élève = 10° ; angles 150°, 90°, 80°, 40° ; somme 360°")
V.ok([e_.split(" ")[0] for e_ in Q["b3"]["etapes"]] == ["Calculer", "Calculer", "Contrôler", "Tracer"]
     and "un élève" in Q["b3"]["etapes"][0] and "chaque instrument" in Q["b3"]["etapes"][1],
     "b3 : angle d'un élève, angles des instruments, contrôle, tracé (ordre unique)")

t4b = FM.B4
m4 = Fr(sum(t4b), len(t4b))
q = Q["b4"]
V.ok(m4 == 48 and m4 not in t4b and t4b.count(47) == 2, "b4 : moyenne 288 ÷ 6 = 48 s, qui n'est aucune des valeurs ; 47 répété")
V.saisies(q, sp.Rational(m4))
V.ok(sorted(dec(x_) for x_ in q["refusees"]) == sorted([Fr(sum(t4b), 5), sum(t4b), Fr(sum(t4b) - 47, 5)]),
     "b4 : refusées = division par 5, somme, valeur répétée comptée une fois")

b5 = FM.B5
tot5 = b5["moyenne"] * b5["n"]
nouv = Fr(tot5 + b5["nouvelle"], b5["n"] + 1)
contre = [10, 12, 14, 16]
V.ok(Fr(sum(contre), 4) == 13 and 13 not in contre, "b5 : contre-exemple 10, 12, 14, 16 : moyenne 13 sans note égale à 13")
V.cle(Q["b5"], [False, tot5 == 52, True, nouv == Fr(31, 2), nouv == 14])
V.ok(Fr(b5["moyenne"] + b5["nouvelle"], 2) == Fr(31, 2) and nouv == 14, "b5 : (52 + 18) ÷ 5 = 14 ; le piège (13 + 18) ÷ 2 = 15,5")

# ================================================================ épreuve
V.titre("Épreuve : la mangeoire du club nature")
E = dict(FM.ESP)
TOT = sum(E.values())
MAT = FM.MAT
V.ok(TOT == 80 and sum(MAT) == TOT and len(MAT) == 5, "les 80 oiseaux du tableau sont aussi ceux des cinq matinées")
q = EQ["x1"]
V.cle(q, [nombre(ch) == TOT for ch in q["choix"]])
V.ok([int(nombre(ch)) for ch in q["choix"][1:]] == [len(E), max(E.values()), TOT - E["Merles"]], "x1 : leurres = nombre d'espèces, plus grand effectif, merles oubliés")
V.vf(EQ["x2"], all(isinstance(k_, (int, float)) for k_ in E))
fm = Fr(E["Moineaux"], TOT)
q = EQ["x3"]
V.saisies(q, sp.Rational(fm * 100))
V.ok(sorted(dec(x_) for x_ in q["refusees"]) == sorted([E["Moineaux"], fm, fm * 10]), "x3 : refusées = effectif, fréquence décimale, virgule mal placée")
V.vf(EQ["x4"], Fr(E["Mésanges"] + E["Moineaux"], TOT) > Fr(1, 2))
a_mes = Fr(E["Mésanges"] * 360, TOT)
q = EQ["x5"]
V.ok(Fr(360, TOT) == Fr(9, 2) and a_mes == 126 and sum(Fr(v_ * 360, TOT) for v_ in E.values()) == 360, "x5 : 1 oiseau = 4,5° ; mésanges 126° ; somme 360°")
V.saisies(q, sp.Integer(a_mes))
V.ok(sorted(dec(x_) for x_ in q["refusees"]) == sorted([E["Mésanges"], Fr(E["Mésanges"] * 100, TOT), a_mes / 2]),
     "x5 : refusées = effectif, pourcentage, demi-disque")
a_rg = Fr(E["Rouges-gorges"] * 180, TOT)
q = EQ["x6"]
V.cle(q, [nombre(ch) == a_rg for ch in q["choix"]])
V.ok([nombre(ch) for ch in q["choix"][1:]] == [2 * a_rg, Fr(E["Rouges-gorges"] * 100, TOT), E["Rouges-gorges"]]
     and sum(Fr(v_ * 180, TOT) for v_ in E.values()) == 180, "x6 : leurres = disque entier, pourcentage, effectif ; demi-disque de 180°")
m7 = Fr(sum(MAT), len(MAT))
q = EQ["x7"]
V.saisies(q, sp.Rational(m7))
V.ok(sorted(dec(x_) for x_ in q["refusees"]) == sorted([Fr(sum(set(MAT)), len(set(MAT))), sum(MAT), Fr(sum(MAT), 4)]),
     "x7 : refusées = valeur répétée comptée une fois, somme, division par 4")
sans21 = [v_ for v_ in MAT if v_ != 21]
V.cle(EQ["x8"], [sum(v_ > m7 for v_ in MAT) == 2, m7 in MAT, min(MAT) <= m7 <= max(MAT), Fr(TOT, 5) == m7,
                 Fr(sum(sans21), len(sans21)) == m7])
V.ok(Fr(sum(sans21), len(sans21)) == Fr(59, 4), "x8 : sans la matinée de 21 oiseaux : 59 ÷ 4 = 14,75")

# ================================================================ égalités des corrigés et des figures
V.titre("Égalités des corrigés et des figures")
fausses, nb_ = [], 0
for q_ in V.QUESTIONS:
    textes = [q_["explication"]] + q_.get("etapes", [])
    if q_["type"] == "multi":
        textes += [q_["choix"][i] for i in q_["bonnes"]]
    elif q_["type"] == "qcm":
        textes.append(q_["choix"][q_["bonne"]])
    for m_ in chiffrees(" ".join(textes)):
        nb_ += 1
        if not relation(m_):
            fausses.append((q_["id"], m_))
V.ok(not fausses and nb_ >= 25, f"les {nb_} égalités chiffrées des corrigés sont justes {fausses}")
fausses_f, nf = [], 0
for n_, tex in FIG.items():
    for m_ in chiffrees(tex):
        nf += 1
        if not relation(m_):
            fausses_f.append((n_, m_))
V.ok(not fausses_f and nf >= 15, f"les {nf} égalités chiffrées des figures sont justes {fausses_f}")
V.ok(all(r"%s\,\%%" % FM.num(round(100 * e_ / 32, 2)) in FIG["a3_corrige"] for _, e_ in FM.A3)
     and all(r"%s\,\%%" % FM.num(round(100 * e_ / 80, 2)) in FIG["x3_corrige"] for _, e_ in FM.ESP)
     and all(r"%s\,\%%" % FM.num(round(100 * e_ / 50, 2)) in FIG["a4_corrige"] for _, e_ in FM.A4),
     "fréquences des tableaux et des barres de pourcentages recalculées")
V.ok(all("%s°" % FM.num(v_) in FIG["x5_corrige"] for v_ in D["x5_corrige"]["angles"])
     and all("%s°" % FM.num(v_) in FIG["x6_corrige"] for v_ in D["x6_corrige"]["angles"])
     and all("%s°" % FM.num(e_ * 10) in FIG["b3_corrige"] for _, e_ in FM.B3), "angles écrits sur les diagrammes recalculés")

# ================================================================ figures
V.titre("Figures")
ENONCES = {f"{k_}_enonce" for k_ in ("a1", "a2", "a3", "a4", "a5", "b1", "b2", "b3", "b4", "b5")}
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte"] + list(ENONCES)),
     f"{len(FIG)} figures : un corrigé par question, {len(ENONCES)} figures d'énoncé et le contexte")
V.ok({q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")} == ENONCES, "figures d'énoncé : a1 à a5 et b1 à b5")
verts = re.compile(r"otGreen|barreV|\[lecture|\[moy")
V.ok(all(not verts.search(FIG[k_]) for k_ in ENONCES | {"x_contexte"}), "énoncés et contexte : aucun trait, aucune barre ni aucun texte vert")
V.ok("quantitatif" not in FIG["a1_enonce"] and "37" not in FIG["a3_enonce"] and "%" not in FIG["a4_enonce"]
     and "%" not in FIG["a5_enonce"] and "°" not in FIG["b3_enonce"] and "48" not in FIG["b4_enonce"]
     and "$52$" not in FIG["b5_enonce"] and "Total" not in FIG["x_contexte"] and "moyenne" not in FIG["x_contexte"]
     and "80" not in FIG["x_contexte"], "les figures des énoncés et du contexte ne donnent pas la réponse")

V.fin()
