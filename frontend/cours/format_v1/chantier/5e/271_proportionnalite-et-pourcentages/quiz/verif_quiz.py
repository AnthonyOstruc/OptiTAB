# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Proportionnalité et pourcentages » (5e, notion 271).

Quotients des tableaux recalculés ; situations testées (même coefficient et valeur nulle en 0) ; quatrièmes
proportionnelles recalculées par l'unité et par la linéarité ; proportions, pourcentages, remises et hausses
recalculés ; échelles recalculées après conversion ; toutes les égalités chiffrées des corrigés, des choix justes et
des figures recalculées ; valeurs des figures et du plan relues (VALEURS) ; appariement unique ; données absentes
du cours, des exercices et de la fiche ; jamais « brevet » avant la 3e.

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
EXO = V.QUIZ["quiz"][2]
EQ = {q_["id"]: q_ for q_ in EXO["questions"]}
BS = chr(92)
FRAC = re.compile(r"\\d?frac\{([^{}]*)\}\{([^{}]*)\}")


def py(tex):
    s_ = tex.replace("$", "").replace("−", "-").replace("{,}", ".")
    s_ = FRAC.sub(r"((\1)/(\2))", s_)
    for a_, b_ in ((BS + "left(", "("), (BS + "right)", ")"), (BS + "times", "*"), (BS + "div", "/"),
                   (BS + ",", ""), (BS + "%", "/100"), (BS + "neq", "!="), (BS + "ldots", ""), ("^", "**")):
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
    morceaux = re.split(r"(!=|<|>|=)", py(tex))
    v_ = [val(m_) for m_ in morceaux[0::2]]
    ops = morceaux[1::2]
    test = {"=": lambda u, w: u == w, "<": lambda u, w: u < w, ">": lambda u, w: u > w, "!=": lambda u, w: u != w}
    return all(test[o_](v_[i], v_[i + 1]) for i, o_ in enumerate(ops))


def chiffrees(texte):
    for m_ in formules(texte):
        nu = re.sub(r"\\(d?frac|times|div|left|right|neq|ldots)", "", m_)
        if re.search(r"(=|<|>|neq)", m_) and py(m_)[:1] not in ("=", "<", ">", "*", "/") and not re.search(r"[a-zA-Z]", nu):
            yield m_


def proportionnelle(fonction, valeurs=(1, 2, 3, 4, 5, Fr(1, 2))):
    """Même quotient f(x) / x pour toutes les valeurs, et f(0) = 0."""
    q_ = {Fr(fonction(v_)) / Fr(v_) for v_ in valeurs}
    return len(q_) == 1 and fonction(0) == 0


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q_["explication"] for q_ in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q_["explication"]) and "\n2. **" in q_["explication"] and "\n3. **" in q_["explication"]
         for q_ in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure)" in q_["explication"] for q_ in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all(q_.get("figure_corrige") in FIG for q_ in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
V.ok(all("::: resultat\nVraies : " in q_["explication"] for q_ in V.QUESTIONS if q_["type"] == "multi"),
     "questions à cocher : le résultat nomme les affirmations vraies par leur contenu (« Vraies : … »)")
rang_re = re.compile(r"(la|le) (1re|1er|2e|3e|4e|5e)( |,|\.)|choix [A-E]\b|(première|deuxième|seconde|troisième|"
                     r"quatrième|cinquième|dernière) (affirmation|proposition|réponse|égalité|écriture|ligne|"
                     r"expression|phrase|valeur|formule|calcul|situation|colonne)", re.I)
V.ok(not [q_["id"] for q_ in V.QUESTIONS if rang_re.search(q_["explication"] + q_["enonce"] + " ".join(q_.get("choix", [])))],
     "aucun choix cité par son rang (les choix sont mélangés à l'affichage)")
lettres = [q_["id"] for q_ in V.QUESTIONS if q_["type"] in ("qcm", "associer")
           and re.search(r"\b(formule|graphique|tarif|point|figure|schéma|courbe|situation) [A-D]\b",
                         q_["enonce"] + " ".join(q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", [])))]
V.ok(not lettres, f"aucun objet nommé A à D dans une question à boutons lettrés {lettres}")
V.ok(not [q_["id"] for q_ in V.QUESTIONS for e_ in q_.get("etapes", []) if not e_.endswith(".$")],
     "étapes d'ordre : le point final est dans la formule")
grilles = [tuple(sorted(q_["bonnes"])) for q_ in V.QUESTIONS if q_["type"] == "multi"]
V.ok(len(grilles) == len(set(grilles)), f"questions à cocher : grilles de réponses toutes différentes {grilles}")
types = {q_["type"] for q_ in V.QUESTIONS}
V.ok(types == {"qcm", "vf", "saisie", "ordre", "multi", "associer"}, f"les six types de questions sont présents {sorted(types)}")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_266.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_186.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV")
P4 = V.QUIZ["parties"]
V.ok(len(P4) == 4 and all(f"## {r_}. {p_}" in cours for r_, p_ in zip(romains, P4)) and "## V." not in cours,
     "parties = titres du cours (I à IV)")
QZ = V.QUIZ["quiz"][:2]
V.ok(len(V.QUIZ["quiz"]) == 3 and [bl["parties"] for bl in QZ] == [P4[0:2], P4[2:4]],
     "5e : 2 quiz de cours (2 + 2 parties) puis l'épreuve")
V.ok([bl["duree"] for bl in QZ] == [6, 6], "durées : 6 min par quiz")
for bl in QZ:
    V.ok([q_["niveau"][0] for q_ in bl["questions"]] == list("DDEEA"), f"« {bl['titre']} » : niveaux D, D, E, E, A")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == P4, "l'épreuve porte sur les quatre parties")
ordre_p = [P4.index(q_["partie"]) for q_ in EXO["questions"]]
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

# --- données absentes des sources
enonces = " ".join(q_["enonce"] + " " + " ".join(q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", []) + q_.get("etapes", []))
                   for q_ in V.QUESTIONS) + " " + EXO["contexte"]


def nrm(s_, dollars):
    s_ = s_.replace(BS + ",", "").replace("’", "'")
    if not dollars:
        s_ = s_.replace("$", "")
    return re.sub(r"\s+", "", s_).lower()


def dans(d_, texte):
    if re.fullmatch(r"[^\W\d_]+", d_):      # un mot seul : cherché comme mot entier
        return re.search(r"\b%s" % re.escape(d_.lower()), texte.lower()) is not None
    dol = d_.startswith("$") and d_.endswith("$")
    return nrm(d_, dol) in nrm(texte, dol)


DONNEES = ["noix", "croissants", r"6{,}60", "gommes", "VTC", "cycliste", "robinet", "bouteilles", r"4{,}20", "tomates", "cagette",
           r"$240$", "piste", "maquette", "voilier", "mât", "glaces", r"9{,}20", "taboulé", "canoë", "ponton", "dépliant", "orientation",
           "Maëlle", "Léo", r"$12$ cm"]
absentes = [d for d in DONNEES if not dans(d, enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if dans(d, tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = ["tissu", "taxi", "baguettes", "musique", "loyer", "handball", "Nina", "gazole", "blouson", "abonnement", "chambre",
        "cahiers", "randonnée", "Rayan", r"25\,000", r"4{,}50"]
V.ok(all(dans(d, tout) for d in deja), f"exemples et contextes des sources relevés {[d for d in deja if not dans(d, tout)]}")
V.ok(not [d for d in deja if dans(d, enonces)],
     f"aucun des {len(deja)} exemples et contextes des sources n'est repris (tissu, taxi, baguettes, échelle 1/25 000, Nina…)")

# --- égalités chiffrées
V.titre("Égalités et inégalités des corrigés et des figures")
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
V.ok(not fausses and nb_ >= 60, f"les {nb_} égalités et inégalités chiffrées des corrigés sont justes {fausses}")
fausses_f, nf = [], 0
for n_, tex in FIG.items():
    for m_ in chiffrees(tex):
        nf += 1
        if not relation(m_):
            fausses_f.append((n_, m_))
V.ok(not fausses_f and nf >= 30, f"les {nf} égalités et inégalités chiffrées des figures sont justes {fausses_f}")

# ================================================================ quiz 1
V.titre("Quiz 1 : reconnaître, quatrième proportionnelle")
q = Q["a1"]
m1, p1 = FM.VALEURS["a1"]
quot = {p_ / m_ for m_, p_ in zip(m1, p1)}
V.vf(q, len(quot) == 1)
V.ok(quot == {Fr("6.5")} and "noix" in q["enonce"], "a1 : trois quotients égaux à 6,5 (6,50 € le kg)")
q = Q["a2"]
n2, pr2, c2 = FM.VALEURS["a2"]
V.ok(str(n2) in q["enonce"] and r"6{,}60" in q["enonce"] and f"${c2}$ croissants" in q["enonce"], "a2 : 6 croissants pour 6,60 € ; 10 croissants ?")
V.cle(q, [nombre(ch) == pr2 / n2 * c2 for ch in q["choix"]])
V.ok(sorted(nombre(ch) for ch in q["choix"]) == sorted([Fr(11), pr2 + 4, 2 * pr2, pr2 / n2]), "a2 : leurres 10,60 (+ 4), 13,20 (double), 1,10 (un seul)")
q = Q["a3"]
TAILLE = {0: 50, 1: 75, 2: 87, 3: 96, 4: 103, 5: 110, Fr(1, 2): 68}     # taille typique (cm) selon l'âge (ans)
situations = [lambda n_: Fr("0.8") * n_, lambda a_: TAILLE[a_], lambda d_: 3 + Fr("1.5") * d_, lambda c_: 4 * c_, lambda t_: 15 * t_]
juste3 = [proportionnelle(s_) for s_ in situations]
V.cle(q, juste3)
V.ok(FM.VALEURS["a3"] == juste3 and 3 + Fr("1.5") == Fr("4.5") and 3 + 3 == 6 != 2 * Fr("4.5"), "a3 : le tableau de la figure ; VTC : 4,50 € pour 1 km, 6 € pour 2 km")
q = Q["a4"]
d4, v4, t4 = FM.VALEURS["a4"]
V.ok(f"${v4}$ L" in q["enonce"] and f"${d4}$ min" in q["enonce"] and f"${t4}$ min" in q["enonce"], "a4 : 18 L en 4 min ; 10 min ?")
V.saisies(q, sp.Rational(v4 * t4, d4))
V.ok(Fr(v4, d4) * t4 == 45 and 2 * v4 + v4 / 2 == 45 and v4 + 6 == 24 and v4 * d4 == 72, "a4 : 45 L par l'unité et par 8 + 2 min ; refusées 24, 72, 40")
q = Q["a5"]
(na, pa), (nb5, pb) = FM.VALEURS["a5"]
unite = pa / na
V.ok(unite == pb / nb5 == Fr("1.4"), "a5 : les deux données sont cohérentes (1,40 € la bouteille)")
qte = [nombre(g_) for g_ in q["gauche"]]
prix = [nombre(d_) for d_ in q["droite"]]
V.ok([q_ * unite for q_ in qte] == prix and len(set(prix)) == 4, f"a5 : prix recalculés {[str(q_ * unite) for q_ in qte]}, un seul appariement")
V.ok(qte == [na + nb5, nb5 - na, na * nb5, 2 * nb5], "a5 : 8 = 3 + 5 ; 2 = 5 − 3 ; 15 = 3 × 5 ; 10 = 2 × 5")

# ================================================================ quiz 2
V.titre("Quiz 2 : pourcentages et échelles")
q = Q["b1"]
k1, n1 = FM.VALEURS["b1"]
V.cle(q, [nombre(ch) == Fr(k1, n1) for ch in q["choix"]])
V.ok(Fr(k1, n1) == Fr(65, 100) and Fr(n1 - k1, n1) == Fr(35, 100), "b1 : 13/20 = 65 % ; les autres font 35 %")
q = Q["b2"]
t2, pc2 = FM.VALEURS["b2"]
V.vf(q, nombre(q["enonce"], 0) * nombre(q["enonce"], 1) == nombre(q["enonce"], 2))
V.ok(Fr(pc2, 100) * t2 == 36 and t2 // 4 == 12, "b2 : 75 % de 48 € = 36 € ; 12 € = 25 %")
q = Q["b3"]
p3, t3 = FM.VALEURS["b3"]
V.saisies(q, sp.Integer(p3 + p3 * t3 // 100))
V.ok(p3 * t3 / 100 == 12 and p3 + 5 == 245 and p3 - 12 == 228, "b3 : hausse de 12 € ; refusées 12, 245 (+ 5 €), 228 (baisse)")
q = Q["b4"]
km4, cm4 = FM.VALEURS["b4"]
e4 = Fr(km4 * 100000, cm4)
V.ok(e4 == 50000 and f"${km4}$ km" in q["enonce"] and f"${cm4}$ cm" in q["enonce"], "b4 : 6 km pour 12 cm → 1 cm pour 50 000 cm")
V.ok(q["etapes"][0].startswith("Convertir") and q["etapes"][2].startswith("Conclure") and q["etapes"][3].startswith("Contrôler")
     and nombre(q["etapes"][2]) == 1 / e4, "b4 : convertir, chercher 1 cm, conclure 1/50 000, contrôler")
q = Q["b5"]
ech5, l5, mat5 = FM.VALEURS["b5"]
V.ok(r"frac{1}{%d}" % ech5 in q["enonce"] and f"${l5}$ cm" in q["enonce"], "b5 : maquette au 1/40, 30 cm")
juste5 = [nombre(q["choix"][0]) * 100 == l5 * ech5,                       # 12 m = 1 200 cm
          nombre(q["choix"][1], 1) * 100 == ech5,                            # « 40 m » pour 1 cm ? il faudrait 40 cm
          nombre(q["choix"][2], 0) * 100 / ech5 == nombre(q["choix"][2], 1),
          True,                                                               # définition de l'échelle : coefficient de proportionnalité
          Fr(1, ech5) > 1]                                                    # « 40 fois plus grande » : il faudrait une échelle > 1
V.cle(q, juste5)
V.ok(nombre(q["choix"][2], 0) == mat5 and mat5 * 100 / ech5 == 40, "b5 : mât de 16 m → 40 cm")

# ================================================================ épreuve
V.titre("Épreuve : la sortie au parc de loisirs")
ECH, PB = FM.VALEURS["plan"]
V.ok(r"frac{1}{5\,000}" in EXO["contexte"] and ECH == 5000 and "$56$" in EXO["contexte"], "contexte : 56 élèves, plan au 1/5 000")
V.ok(r"\dfrac{1}{5\,000}" in FIG["x_contexte"] and "$%d$ m" % (ECH // 100) in FIG["x_contexte"] and "$%d$ cm" % PB in FIG["x_contexte"],
     "plan : échelle 1/5 000, règle graduée de 50 m par cm, plage – base 6 cm")
q = EQ["x1"]
(a, a0), (b, b0), h1 = FM.VALEURS["x1"]
propA, propB = proportionnelle(lambda t_: a * t_ + a0), proportionnelle(lambda t_: b * t_ + b0)
V.ok((a, a0) == (3, 0) and (b, b0) == (2, 5) and "$3$ € par heure" in q["enonce"] and "$5$ € puis $2$ € par heure" in q["enonce"],
     "x1 : formule Simple 3 €/h ; formule Club 5 € + 2 €/h")
combos = {"La formule Simple seulement": (True, False), "La formule Club seulement": (False, True), "Les deux formules": (True, True),
          "Aucune des deux": (False, False)}
V.cle(q, [combos[ch] == (propA, propB) for ch in q["choix"]])
q = EQ["x2"]
n2x, p2x, c2x = FM.VALEURS["x2"]
V.vf(q, p2x / n2x * c2x == nombre(q["enonce"], 3))
V.ok(p2x / n2x == Fr("2.3"), "x2 : une glace 2,30 €")
q = EQ["x3"]
n3, m3, t3x = FM.VALEURS["x3"]
V.ok(f"${n3}$ élèves" in q["enonce"] and r"1{,}2" in q["enonce"] and f"${t3x}$" in q["enonce"], "x3 : 1,2 kg pour 8 élèves ; 56 élèves")
V.saisies(q, sp.nsimplify(m3 * t3x / n3))
V.ok(t3x == 7 * n3 and m3 + 48 == Fr("49.2") and m3 * t3x == Fr("67.2") and m3 * n3 == Fr("9.6"), "x3 : × 7 ; refusées 49,2 (+ 48), 67,2, 9,6")
q = EQ["x4"]
k4, n4 = FM.VALEURS["x4"]
V.cle(q, [nombre(ch) == Fr(k4, n4) for ch in q["choix"]])
q = EQ["x5"]
p5, t5, f5 = FM.VALEURS["x5"]
V.vf(q, p5 * (1 - Fr(t5, 100)) == nombre(q["enonce"], 2))
V.ok(p5 * (1 - Fr(t5, 100)) == Fr("10.2") and p5 * (1 - Fr(10, 100)) == f5, "x5 : 10,20 € ; 10,80 € = remise de 10 %")
q = EQ["x6"]
L6 = FM.VALEURS["x6"]
V.ok(f"${L6}$ cm" in q["enonce"], "x6 : 36 cm sur le plan")
V.saisies(q, sp.nsimplify(Fr(L6 * ECH, 100000)))
V.ok(L6 * ECH == 180000, "x6 : 180 000 cm = 1,8 km ; refusées 180, 18, 0,18")
q = EQ["x7"]
m_cm = Fr(ECH, 100)              # mètres représentés par 1 cm
juste7 = [nombre(q["choix"][0], 1) == m_cm, nombre(q["choix"][1]) == PB * m_cm, nombre(q["choix"][2], 1) == nombre(q["choix"][2], 0) / m_cm,
          False,                                                    # lecture à l'envers de l'échelle
          nombre(q["choix"][4], 1) == nombre(q["choix"][4], 0) * 1000 / m_cm]
V.cle(q, juste7)
V.ok(FM.VALEURS["x7"] == [1, PB, Fr("0.4"), 20] and "plan" in q["choix"][3] and "réalité" in q["choix"][3],
     "x7 : le tableau de la figure (1 ; 6 ; 0,4 ; 20 cm) ; l'affirmation sur l'échelle inverse plan et réalité")
q = EQ["x8"]
L8, c8 = FM.VALEURS["x8"]
V.ok(r"1{,}8" in q["enonce"] and f"${c8}$ cm" in q["enonce"] and L8 * 100000 / c8 == 20000, "x8 : 180 000 ÷ 9 = 20 000")
V.cle(q, [nombre(ch) == Fr(c8) / (L8 * 100000) for ch in q["choix"]])
V.ok(nombre(q["choix"][3]) == 5, "x8 : leurre 9/1,8 = 5 (sans conversion)")

# ================================================================ figures
V.titre("Figures")
ENONCES = {"a1_enonce", "a4_enonce"}
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte"] + list(ENONCES)),
     f"{len(FIG)} figures : un corrigé par question, {len(ENONCES)} figures d'énoncé et le contexte")
V.ok({q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")} == ENONCES, "figures d'énoncé : a1 et a4")
V.ok(all("otGreen" not in FIG[k] for k in ENONCES | {"x_contexte"}), "énoncés et contexte : pas de vert")
V.ok("6{,}5" not in FIG["a1_enonce"] and "45" not in FIG["a4_enonce"] and "300" not in FIG["x_contexte"],
     "a1, a4 et contexte : les figures des énoncés ne donnent pas la réponse")
attendus = {"a1_corrige": [r"6{,}5"], "a2_corrige": [r"$10 \times 1{,}10 = 11$"], "a3_corrige": [r"oui : $\times 4$", "non"],
            "a4_corrige": [r"$10 \times 4{,}5 = 45$"], "a5_corrige": [r"$11{,}20$ €", r"$2{,}80$ €", r"$21$ €", r"$14$ €"],
            "b1_corrige": [r"= 65\,\%"], "b2_corrige": [r"$3 \times 12 = 36$"], "b3_corrige": [r"$240 + 12 = 252$"],
            "b4_corrige": [r"\dfrac{1}{50\,000}"], "b5_corrige": [r"$30 \times 40 = 1\,200$", r"$1\,600 \div 40 = 40$"],
            "x1_corrige": [r"$3 \div 1 = 6 \div 2 = 12 \div 4 = 3$"], "x2_corrige": [r"$10 \times 2{,}30 = 23$"],
            "x3_corrige": [r"7 \times 1{,}2 = 8{,}4"], "x4_corrige": [r"= 75\,\%"], "x5_corrige": [r"$12 - 1{,}80 = 10{,}20$"],
            "x6_corrige": [r"1{,}8"], "x7_corrige": [r"$6 \times 50 = 300$", r"$20 \div 50 = 0{,}4$"], "x8_corrige": [r"\dfrac{1}{20\,000}"]}
manque = [(n_, t) for n_, ts in attendus.items() for t in ts if t not in FIG[n_]]
V.ok(not manque, f"valeurs écrites dans les figures {manque}")

V.fin()
