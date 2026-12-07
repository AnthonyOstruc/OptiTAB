# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Hasard et probabilités » (5e, notion 279).

Les figures gardent les données réelles (DONNEES et constantes de figures/figures.py) : issues, issues
favorables, probabilités, fréquences et contenu des boîtes sont recalculés. Les égalités chiffrées des corrigés
et des figures sont recalculées (pourcentages compris). Données absentes du cours, des exercices et de la fiche ;
aucun objet nommé A à D dans une question à boutons lettrés ; jamais « brevet » avant la 3e.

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
    """Égalités chiffrées ; une tête littérale (« P(bleu) = », « fréquence = ») est retirée."""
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
cours = (dossier / "cours_274.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_194.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III")
PP = V.QUIZ["parties"]
V.ok(len(PP) == 3 and all(f"## {r_}. {p_}" in cours for r_, p_ in zip(romains, PP)) and "## IV." not in cours,
     "parties = titres du cours (I à III)")
QZ = V.QUIZ["quiz"][:2]
V.ok(len(V.QUIZ["quiz"]) == 3 and [bl["parties"] for bl in QZ] == [PP[0:1], PP[1:3]],
     "5e : 2 quiz de cours (1 + 2 parties) puis l'épreuve")
V.ok([bl["duree"] for bl in QZ] == [6, 6], "durées : 6 min par quiz")
for bl in QZ:
    V.ok([q_["niveau"][0] for q_ in bl["questions"]] == list("DDEEA"), f"« {bl['titre']} » : niveaux D, D, E, E, A")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
    ordre_q = [PP.index(q_["partie"]) for q_ in bl["questions"]]
    V.ok(ordre_q == sorted(ordre_q), f"« {bl['titre']} » : questions dans l'ordre du cours {ordre_q}")
V.ok(EXO["parties"] == PP, "l'épreuve porte sur les trois parties")
ordre_p = [PP.index(q_["partie"]) for q_ in EXO["questions"]]
V.ok(len(EXO["questions"]) == 8 and set(ordre_p) == set(range(3)) and ordre_p == sorted(ordre_p),
     f"l'épreuve a 8 questions qui suivent l'ordre du cours et couvrent les trois parties {ordre_p}")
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


DONNEES = ["Kenza", "Léna", "Inaya", "Noé", "Ilyès", "Romane", "tombola", "cartable", "alphabet", "voyelle", "punaise",
           "forum", "billes", "$25$ jetons", "$16$ boules", "$9$ secteurs", "$40$ billes", "$30$ fois"]
absentes = [d for d in DONNEES if not dans(d, enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if dans(d, tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = ["Tom", "Léo", "Max", "Malik", "Nora", "Zoé", "Yanis", "Sarah", "kermesse", "loto", "dorées", "fête du collège"]
V.ok(all(dans(d, tout) for d in deja), f"exemples et contextes des sources relevés {[d for d in deja if not dans(d, tout)]}")
V.ok(not [d for d in deja if dans(d, enonces)], f"aucun des {len(deja)} contextes des sources n'est repris (prénoms, kermesse, loto…)")
# compositions : aucune boîte ni roue du quiz n'est celle du cours ou d'un exercice
src = FM._c.DONNEES
compos_src = [sorted(n for _, n in src[k]) for k in ("sac_cours", "urne_3087", "urne_3083", "roue_cours", "roue2_3103")]
compos_src += [sorted(v) for v in src["sacs_3101"].values()]
compos_q = [sorted(n for _, n in FM.A4), sorted(n for _, n in FM.B1), sorted(n for _, n in FM.ESP), sorted(a for _, a in FM.B3)]
V.ok(not [c for c in compos_q if c in compos_src], f"aucune des {len(compos_q)} boîtes ou roues du quiz n'est celle du cours ou des exercices")

# ================================================================ quiz 1
V.titre("Quiz 1 : expériences aléatoires")
a1d = D["a1_corrige"]["experiences"]
V.ok([e_[2] for e_ in a1d] == [True, False, False, False] and len(a1d) == 4, "a1 : quatre expériences, seule la tombola dépend du hasard")
V.cle(Q["a1"], [e_[2] for e_ in a1d])
V.ok(7 * 8 == 56, "a1 : 7 × 8 = 56, résultat connu d'avance")

cartes = D["a2_corrige"]["cartes"]
voy = [c_ for c_ in cartes if c_ in "AEIOUY"]
V.ok(len(cartes) == 26 and len(set(cartes)) == 26 and voy == list(D["a2_corrige"]["voyelles"]), "a2 : 26 cartes, voyelles A, E, I, O, U, Y")
V.vf(Q["a2"], len(voy) == 6)
V.ok(FIG["a2_enonce"].count("rounded corners=2pt") == 26, "a2 : la figure montre les 26 cartes")

nums = D["a3_corrige"]["numeros"]
pairs = [k_ for k_ in nums if k_ % 2 == 0]
q = Q["a3"]
V.ok(nums == list(range(1, 10)) and pairs == [2, 4, 6, 8], "a3 : roue numérotée de 1 à 9 ; pairs 2, 4, 6, 8")
V.saisies(q, sp.Integer(len(pairs)))
V.ok(sorted(dec(x_) for x_ in q["refusees"]) == sorted([len(nums), len(nums) - len(pairs), max(pairs)]),
     "a3 : refusées = toutes les issues, les impairs, le plus grand nombre pair")
V.ok(FIG["a3_enonce"].count(r"\draw[otNavy,line width=.8pt] (0,0) --") == 9, "a3 : 9 secteurs de 40°")

j4 = D["a4_corrige"]["jetons"]
t4 = sum(j4.values())
V.cle(Q["a4"], [set(j4) == {"jaune", "bleu"}, "rouge" not in j4, j4["jaune"] == t4, 0 < j4["bleu"] < t4, j4["bleu"] == 0])

n5 = D["a5_corrige"]["numeros"]
comptes = [sum(1 for k_ in n5 if k_ % 2 == 0), sum(1 for k_ in n5 if k_ % 5 == 0), sum(1 for k_ in n5 if k_ > 16),
           sum(1 for k_ in n5 if k_ <= 16)]
V.ok(n5 == list(range(1, 17)) and comptes == [8, 3, 0, 16], "a5 : pairs 8, multiples de 5 : 3, plus de 16 : 0, au plus 16 : 16")
dr = Q["a5"]["droite"]
V.ok([int(nombre(dr[0])), int(nombre(dr[1]))] == comptes[:2] and "impossible" in dr[2] and "certain" in dr[3]
     and str(comptes[3]) in dr[3] and len(set(dr)) == 4, "a5 : chaque événement associé à ses issues favorables")

# ================================================================ quiz 2
V.titre("Quiz 2 : probabilité et fréquence")
j1 = D["b1_corrige"]["jetons"]
p1 = Fr(j1["rouge"], sum(j1.values()))
q = Q["b1"]
V.ok(sum(j1.values()) == 25 and p1 == Fr(7, 25), "b1 : 25 jetons, 7 rouges : 7/25")
V.cle(q, [nombre(ch) == p1 for ch in q["choix"]])
V.ok([nombre(ch) for ch in q["choix"][1:]] == [Fr(j1["rouge"], j1["bleu"]), Fr(1, 2), Fr(j1["rouge"], 100)],
     "b1 : leurres = rouges sur bleus, deux couleurs, effectif lu comme un pourcentage")

r2 = D["b2_corrige"]["roues"]
pr = {k_: Fr(v_.count("jaune"), len(v_)) for k_, v_ in r2.items()}
V.ok([len(r2["roue 1"]), r2["roue 1"].count("jaune"), len(r2["roue 2"]), r2["roue 2"].count("jaune")] == [10, 4, 5, 2]
     and all(v_[i] != v_[(i + 1) % len(v_)] for v_ in r2.values() for i in range(len(v_))),
     "b2 : roue 1 = 10 secteurs dont 4 jaunes, roue 2 = 5 secteurs dont 2 jaunes ; deux secteurs voisins jamais de même couleur")
V.vf(Q["b2"], pr["roue 1"] > pr["roue 2"])

s3 = D["b3_corrige"]["secteurs"]
angles = [a_ for _, a_ in s3]
V.ok(sum(angles) == 360 and all(a_ % 45 == 0 for a_ in angles) and Fr(dict((c_, a_) for c_, a_ in s3)["bleu"], 360) == Fr(5, 8),
     "b3 : 225 + 90 + 45 = 360 ; secteurs de 45° ; P(bleu) = 5/8")
V.ok([e_.split(" ")[0] for e_ in Q["b3"]["etapes"]] == ["Choisir", "Partager", "Compter,", "Écrire"]
     and "ces $8$" in Q["b3"]["etapes"][2] and "5}{8}" in Q["b3"]["etapes"][3],
     "b3 : choisir l'angle, partager, compter parmi les 8 secteurs, écrire la probabilité (ordre unique)")

l4 = D["b4_corrige"]["lancers"]
f4 = Fr(l4["pointe en haut"], sum(l4.values()))
q = Q["b4"]
V.ok(sum(l4.values()) == 50 and f4 == Fr(18, 50), "b4 : 50 lancers, pointe en haut 18 fois")
V.saisies(q, sp.Rational(f4 * 100))
V.ok(sorted(dec(x_) for x_ in q["refusees"]) == sorted([l4["pointe en haut"], f4, f4 * 10]), "b4 : refusées = effectif, fréquence décimale, virgule mal placée")

e5 = D["b5_corrige"]["effectifs"]
f6 = Fr(e5[5], sum(e5))
V.ok(sum(e5) == 30 and e5[5] == 8 and len(e5) == 6, "b5 : 30 lancers, le 6 sorti 8 fois")
V.cle(Q["b5"], [abs(f6 - Fr(27, 100)) < Fr(1, 200), False, True, False, True])
V.ok(f6 != Fr(1, 6) and Fr(30, 6) == 5 and abs(Fr(1, 6) - Fr(17, 100)) < Fr(1, 200), "b5 : 8/30 ≈ 0,27 ; 1/6 ≈ 0,17 ; 30 ÷ 6 = 5")

# ================================================================ épreuve
V.titre("Épreuve : le jeu de billes du club de maths")
E = dict(FM.ESP)
TOT = sum(E.values())
T = dict(FM.TIRAGES)
G = sum(E[c_] for c_ in FM.GAGNE)
V.ok(TOT == 40 and sum(T.values()) == 200 and G == 12 and set(T) == set(E), "40 billes, 12 gagnantes (rouges et blanches), 200 tirages notés")
q = EQ["x1"]
V.cle(q, [True, E["bleue"] == TOT, "verte" in E, G == TOT])
V.vf(EQ["x2"], E["rouge"] + E["blanche"] == 12)
pb = Fr(E["bleue"], TOT)
q = EQ["x3"]
V.saisies(q, sp.Rational(pb * 100))
V.ok(sorted(dec(x_) for x_ in q["refusees"]) == sorted([E["bleue"], pb, Fr(100, len(E))]), "x3 : refusées = effectif, probabilité décimale, une couleur sur quatre")
pg = Fr(G, TOT)
q = EQ["x4"]
V.cle(q, [nombre(ch) == pg for ch in q["choix"]])
V.ok([nombre(ch) for ch in q["choix"][1:]] == [Fr(len(FM.GAGNE), len(E)), Fr(G, TOT - G), Fr(E["blanche"], TOT)],
     "x4 : leurres = deux couleurs sur quatre, gagnantes sur perdantes, blanches seules")
V.vf(EQ["x5"], pg > 1 - pg)
k6 = [k_ for k_ in range(0, 100) if Fr(G + k_, TOT + k_) == Fr(1, 2)]
q = EQ["x6"]
V.ok(k6 == [16] and Fr(G + 8, TOT + 8) < Fr(1, 2), "x6 : (12 + 16)/(40 + 16) = 1/2 ; ajouter 8 donne 20/48 < 1/2")
V.saisies(q, sp.Integer(k6[0]))
V.ok(sorted(dec(x_) for x_ in q["refusees"]) == sorted([TOT // 2 - G, TOT - G, TOT // 2]), "x6 : refusées = 20 − 12, perdantes, moitié de 40")
fg = Fr(T["rouge"] + T["blanche"], 200)
q = EQ["x7"]
V.cle(q, [nombre(ch) == fg for ch in q["choix"]])
V.ok([nombre(ch) for ch in q["choix"][1:]] == [Fr(T["rouge"] + T["blanche"], 100), pg, Fr(T["rouge"], 200)],
     "x7 : leurres = effectif lu comme un pourcentage, probabilité, rouges seules")
V.cle(EQ["x8"], [Fr(T["jaune"], 200) == Fr(E["jaune"], TOT), fg != pg and abs(fg - pg) < Fr(1, 20),
                 False, False, True])
V.ok(Fr(T["bleue"], 200) != pb and abs(Fr(T["bleue"], 200) - pb) < Fr(1, 20), "x8 : bleues : fréquence 0,465 proche de 0,45")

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
V.ok(not fausses_f and nf >= 10, f"les {nf} égalités chiffrées des figures sont justes {fausses_f}")
V.ok(all("$%s$" % FM.num(e_ / 200) in FIG["x8_corrige"] for _, e_ in FM.TIRAGES)
     and all("$%s$" % FM.num(e_ / TOT) in FIG["x8_corrige"] for _, e_ in FM.ESP), "x8 : fréquences et probabilités du tableau recalculées")

# ================================================================ figures
V.titre("Figures")
ENONCES = {f"{k_}_enonce" for k_ in ("a1", "a2", "a3", "a4", "a5", "b1", "b2", "b3", "b4", "b5")}
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte"] + list(ENONCES)),
     f"{len(FIG)} figures : un corrigé par question, {len(ENONCES)} figures d'énoncé et le contexte")
V.ok({q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")} == ENONCES, "figures d'énoncé : a1 à a5 et b1 à b5")
verts = re.compile(r"otGreen|barreV|\[lecture|\[moy")
V.ok(all(not verts.search(FIG[k_]) for k_ in ENONCES | {"x_contexte"}), "énoncés et contexte : aucun trait, aucune bille ni aucun texte vert")
V.ok("pair" not in FIG["a3_enonce"] and "voyelle" not in FIG["a2_enonce"] and "0{,}28" not in FIG["b1_enonce"]
     and "5}{8" not in FIG["b3_enonce"] and "36" not in FIG["b4_enonce"] and "0{,}4" not in FIG["b2_enonce"]
     and "57" not in FIG["x_contexte"] and "3}{10" not in FIG["x_contexte"] and "gagn" not in FIG["x_contexte"],
     "les figures des énoncés et du contexte ne donnent pas la réponse")
V.ok(FIG["x_contexte"].count(r"circle (0.200)") == 40, "contexte : la boîte montre les 40 billes")

V.fin()
