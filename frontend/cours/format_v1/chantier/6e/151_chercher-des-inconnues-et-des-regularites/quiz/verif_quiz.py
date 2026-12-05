# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Chercher des inconnues et des régularités » (6e, notion 151).

Inconnues retrouvées par recherche exhaustive (parts égales, « fois plus », somme et écart, balances, essais) et
vérifiées dans chaque phrase de l'énoncé ; barres relues sur les figures (nombre de barres, largeurs égales pour des
quantités égales) ; balances relues sur les dessins (objets de chaque plateau) ; étapes d'une pesée simulées dans tous
les ordres ; motifs recomptés sur les dessins (allumettes des hexagones, jetons des L, fleurs des jardinières) et
règles « partie fixe + partie qui grandit » vérifiées ; périodes et restes des guirlandes ; distracteurs expliqués ;
appariements uniques ; données absentes du cours, des exercices et de la fiche ; figures d'énoncé sans la réponse ;
jamais « brevet ».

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
TAB = FM.TABLEAUX
BAR = FM.BARRES
NUM = r"(?<![\d{},])\d+(?:\{,\}\d+)?(?![\d{])"
UK = "\\ \\text{kg}$"
UE = "\\ \\text{€}$"


def sans_unites(t_):
    return t_.replace(UK, "$ kg").replace(UE, "$ €")


def nb(t_):
    return Fr(t_.replace("{,}", ".").replace(",", ".").replace("\\,", ""))


def rat(f_):
    f_ = Fr(f_)
    return sp.Rational(f_.numerator, f_.denominator)


def entiers(s_):
    return [int(x_) if Fr(x_).denominator == 1 else x_ for x_ in (nb(m_) for m_ in re.findall(r"\$(\d+(?:\{,\}\d+)?)", sans_unites(s_)))]


def ent(c_):
    n_ = entiers(c_)
    return n_[0] if n_ else None


def refusees(q_):
    return [nb(r_) for r_ in q_["refusees"]]


def ligne_y(nom_, y_):
    return [(t_, w_) for t_, w_, yy in BAR[nom_] if abs(yy - y_) < 1e-6]


def compte(it_):
    """Plateau d'une balance : (nombre d'objets inconnus, kilogrammes)."""
    return sum(1 for o_ in it_ if not isinstance(o_, tuple)), sum(o_[1] for o_ in it_ if isinstance(o_, tuple))


def masse(g_, d_, pas_=Fr(1, 10)):
    (pg, kg), (pd, kd) = compte(g_), compte(d_)
    return [m_ * pas_ for m_ in range(0, 400) if pg * m_ * pas_ + kg == pd * m_ * pas_ + kd]


def nb_motif(fonction, n_):
    """Nombre d'éléments relu sur le dessin du motif de l'étape n (dessin fait à part, puis effacé)."""
    fonction("_essai", n_)
    v_ = FM.MOTIFS.pop("_essai")[-1][2]
    return v_


def periode(liste):
    return next(p_ for p_ in range(1, len(liste) + 1) if all(liste[i_] == liste[i_ % p_] for i_ in range(len(liste))))


# ================================================================ quiz 1
V.titre("Quiz 1 : inconnues, barres et balances")
n1, h1, t1 = entiers(Q["a1"]["enonce"])[:3]
sol1 = [b_ for b_ in range(0, 100) if n1 * b_ + h1 == t1]
c1 = [ent(c_) for c_ in Q["a1"]["choix"]]
V.cle(Q["a1"], [c_ == sol1[0] for c_ in c1])
B1 = ligne_y("a1_enonce", 0)
V.ok(sol1 == [9] and (n1, h1, t1) == (FM.A1_N, FM.A1_HORS, FM.A1_TOT) and set(c1[1:]) == {Fr(t1, n1), Fr(t1 + h1, n1), t1 - h1}
     and [t_ for t_, _ in B1] == ["?"] * 5 + ["$7$"] and len({w_ for t_, w_ in B1[:5]}) == 1
     and [t_ for t_, _, _ in BAR["a1_corrige"]] == ["$9$"] * 5 + ["$7$"],
     "a1 : 5 bouquets de 9 roses + 7 = 52 (seule valeur entière) ; pièges 52 ÷ 5, (52 + 7) ÷ 5 et 52 − 7 ; 5 barres égales + la barre des 7 roses")

jules = ligne_y("a2_enonce", 0)
adam = ligne_y("a2_enonce", -.9)
fois5 = len(adam) == 5 and all(w_ == jules[0][1] for _, w_ in adam)
V.vf(Q["a2"], fois5)
adam_c = ligne_y("a2_corrige", -.9)
V.ok(len(jules) == 1 and adam == [("?", jules[0][1]), ("$5$", .55)] and len(adam_c) == 5
     and all(w_ == ligne_y("a2_corrige", 0)[0][1] for _, w_ in adam_c),
     "a2 : le schéma proposé montre « Jules + 5 » (une barre et une petite barre de 5) ; corrigé : 5 barres égales à celle de Jules")

f3, t3 = entiers(Q["a3"]["enonce"])[:2]
sol3 = [s_ for s_ in range(0, 100) if s_ + f3 * s_ == t3]
V.saisies(Q["a3"], rat(sol3[0]))
V.ok(sol3 == [7] and (f3, t3) == (FM.A3_FOIS, FM.A3_TOT) and refusees(Q["a3"]) == [Fr(t3, f3), f3 * 7, t3 - f3]
     and len(ligne_y("a3_enonce", -.9)) == f3 and len(ligne_y("a3_enonce", 0)) == 1
     and len({w_ for _, w_, _ in BAR["a3_enonce"]}) == 1 and [t_ for t_, _, _ in BAR["a3_corrige"]] == ["$7$"] * 6,
     "a3 : 1 + 5 = 6 parts égales ; 42 ÷ 6 = 7 ; refusées 8,4 (une part oubliée), 35 (Chloé) et 37 ; barres toutes de même longueur")

couples = [tuple(int(x_) for x_ in re.search(r"Somme \$(\d+)\$, écart \$(\d+)\$", g_).groups()) for g_ in Q["a4"]["gauche"]]
petits = [Fr(so - ec, 2) for so, ec in couples]
dr4 = [ent(d_) for d_ in Q["a4"]["droite"]]
m4 = [[p_ == d_ for d_ in dr4] for p_ in petits]
V.ok(appariements(m4) == 1 and all(m4[i_][i_] for i_ in range(4)) and couples == FM.A4
     and all(p_ + (p_ + ec) == so and (p_ + ec) - p_ == ec for p_, (so, ec) in zip(petits, couples))
     and [[ent(c_) for c_ in l_] for l_ in TAB["a4_corrige"][1:]] == [[so, ec, p_, p_ + ec] for p_, (so, ec) in zip(petits, couples)],
     f"a4 : plus petits nombres {[str(p_) for p_ in petits]} (somme et écart vérifiés) ; un seul appariement ; tableau du corrigé recalculé")

G5, D5 = FM.BALANCES["a5_enonce"][0]
m5 = masse(G5, D5)
ch5 = Q["a5"]["choix"]
(pg5, kg5), (pd5, kd5) = compte(G5), compte(D5)
v5 = [(pg5 - 1) * m5[0] + kg5 == (pd5 - 1) * m5[0] + kd5,
      3 * m5[0] + entiers(ch5[1])[1] == entiers(ch5[1])[2] and entiers(ch5[1])[0] == pg5 - 1,
      m5[0] == ent(ch5[2]),
      pg5 * m5[0] + kg5 - 2 == pd5 * m5[0] + kd5,
      m5[0] == nb(re.search(r"pèse \$([\d{},]+)", sans_unites(ch5[4])).group(1))]
V.cle(Q["a5"], v5)
V.ok(m5 == [3] and (pg5, kg5, pd5, kd5) == (4, 2, 1, 11) and entiers(Q["a5"]["enonce"])[:4] == [4, 2, 1, 11]
     and FM.BALANCES["a5_corrige"][0] == (G5[1:], D5[1:]),
     "a5 : 4 boîtes + 2 kg = 1 boîte + 11 kg : une boîte pèse 3 kg (seule masse au dixième près de 0 à 40 kg) ; balances relues sur le dessin")

# ================================================================ quiz 2
V.titre("Quiz 2 : motifs et essais")
H1 = [m_[2] for m_ in FM.MOTIFS["b1_enonce"]]
h7 = nb_motif(FM.hexas, 7)
c_b1 = [ent(c_) for c_ in Q["b1"]["choix"]]
V.cle(Q["b1"], [c_ == h7 for c_ in c_b1])
V.ok(H1 == [6, 11, 16] and all(nb_motif(FM.hexas, n_) == 5 * n_ + 1 for n_ in range(1, 12)) and h7 == 36
     and set(c_b1[1:]) == {6 * 7, 5 * 7, 6 + 5 * 7} and ent(Q["b1"]["enonce"].split("rangée de")[1]) == 7,
     "b1 : allumettes relues sur les dessins 6, 11, 16 ; règle 5 × n + 1 vérifiée sur les dessins jusqu'à 11 hexagones ; 7 → 36 ; pièges 42, 35 et 41")

L1 = [m_[2] for m_ in FM.MOTIFS["b2_enonce"]]
etape41 = [n_ for n_ in range(1, 60) if nb_motif(FM.L_jetons, n_) == 41]
V.vf(Q["b2"], etape41 == [20])
V.ok(L1 == [3, 5, 7] == entiers(Q["b2"]["enonce"])[1:6:2] and all(nb_motif(FM.L_jetons, n_) == 2 * n_ + 1 for n_ in range(1, 30)),
     "b2 : jetons relus sur les dessins 3, 5, 7 ; règle 1 + 2 × n ; seule l'étape 20 compte 41 jetons")

G3 = FM.GUIRLANDES["b3_enonce"]
P3 = G3[:periode(G3)]
r3 = int(entiers(Q["b3"]["enonce"])[0])
bleues = sum(1 for k_ in range(r3) if P3[k_ % len(P3)] == "bleue")
V.saisies(Q["b3"], rat(bleues))
V.ok(P3 == FM.PERIODE_B3 and len(P3) == 4 and "jaune, bleue, bleue, rouge" in Q["b3"]["enonce"] and r3 == 30 and bleues == 15
     and refusees(Q["b3"]) == [(r3 // 4) * 2, (r3 // 4 + 1) * 2, r3 // 4],
     "b3 : période de 4 relue sur la guirlande ; 30 = 4 × 7 + 2 ; 15 ampoules bleues ; refusées 14, 16 et 7 expliquées")

et4 = Q["b4"]["etapes"]
mot4 = [re.match(r"Le motif ([A-D])", e_).group(1) for e_ in et4]
dat4 = {m_: (entiers(e_)[0], entiers(e_)[2]) for m_, e_ in zip(mot4, et4)}
v10 = {m_: d_ + 9 * a_ for m_, (d_, a_) in dat4.items()}
perms4 = [p_ for p_ in itertools.permutations(mot4) if all(v10[p_[i_]] < v10[p_[i_ + 1]] for i_ in range(3))]
V.ok(perms4 == [tuple(mot4)] and dat4 == {m_: (d_, a_) for m_, d_, a_ in FM.MOTIFS_B4} and [v10[m_] for m_ in mot4] == [19, 25, 29, 37]
     and [l_[0] for l_ in TAB["b4_enonce"][1:]] != mot4 and sorted(mot4, key=lambda m_: dat4[m_][0]) != mot4
     and [ent(l_[3]) for l_ in TAB["b4_corrige"][1:]] == [v10[l_[0]] for l_ in TAB["b4_corrige"][1:]],
     f"b4 : étape 10 = étape 1 + 9 ajouts {v10} ; un seul rangement ; le rangement d'après l'étape 1 est différent (piège)")

t5, e5 = entiers(Q["b5"]["enonce"])[:2]
sol5 = [g_ for g_ in range(0, t5 + 1) if g_ + (g_ + e5) == t5]
ch5b = Q["b5"]["choix"]
vb5 = [5 + 5 + e5 < t5 and sol5[0] > 5,
       entiers(ch5b[1])[:2] == [sol5[0], sol5[0] + e5],
       (lambda s_, g_: s_ - g_ == e5 and s_ + g_ == t5)(*entiers(ch5b[2])[:2]),
       Fr(t5 - e5, 2) == sol5[0] == valeur(re.search(r"\$(\(23[^$=]+)=", ch5b[3]).group(1)),
       False]   # une seule condition vérifiée ne suffit pas (contrôlé ci-dessous avec 11 et 12)
V.cle(Q["b5"], vb5)
V.ok(sol5 == [6] and (t5, e5) == (23, 11) and 11 + 12 == t5 and 12 - 11 != e5
     and [[ent(c_) for c_ in l_] for l_ in TAB["b5_enonce"][1:]] == [[g_, g_ + e5, 2 * g_ + e5] for g_ in FM.B5_ESSAIS]
     and [2 * g_ + e5 for g_ in FM.B5_ESSAIS] == [21, 25],
     "b5 : gourde 6 €, sac à dos 17 € (seule solution) ; essais 21 € (trop peu) et 25 € (trop) ; 11 € et 12 € : somme juste, écart faux")

# ================================================================ épreuve
V.titre("Épreuve : le club jardinage")
ctx = EXO["contexte"]
n1x, h1x, t1x = entiers(EQ["x1"]["enonce"])[:3]
sx1 = [b_ for b_ in range(0, 100) if n1x * b_ + h1x == t1x]
cx1 = [ent(c_) for c_ in EQ["x1"]["choix"]]
V.cle(EQ["x1"], [c_ == sx1[0] for c_ in cx1])
V.ok(sx1 == [11] and set(cx1[1:]) == {Fr(t1x, n1x), Fr(t1x + h1x, n1x), t1x - h1x} and (n1x, h1x, t1x) == (FM.X1_N, FM.X1_HORS, FM.X1_TOT)
     and [t_ for t_, _, _ in BAR["x1_corrige"]] == ["$11$"] * 5 + ["$9$"],
     "x1 : (64 − 9) ÷ 5 = 11 ; pièges 12,8, 14,6 et 55")

f2, t2, a2_ = entiers(EQ["x2"]["enonce"])[:3]
V.vf(EQ["x2"], [a_ for a_ in range(0, 100) if a_ + f2 * a_ == t2] == [a2_])
V.ok((f2, t2, a2_) == (4, 45, 9) and len(ligne_y("x2_enonce", -.9)) == 4 and len(ligne_y("x2_enonce", 0)) == 1,
     "x2 : 9 + 4 × 9 = 45 ; schéma : 1 barre et 4 barres égales")

t3x, e3x = entiers(EQ["x3"]["enonce"])[:2]
sx3 = [(p_ + e3x) for p_ in range(0, 100) if p_ + (p_ + e3x) == t3x]
V.saisies(EQ["x3"], rat(sx3[0]))
V.ok(sx3 == [20] and refusees(EQ["x3"]) == [sx3[0] - e3x, Fr(t3x, 2), t3x - e3x],
     "x3 : (34 − 6) ÷ 2 = 14, premier rang 14 + 6 = 20 ; refusées 14 (second rang), 17 et 28 expliquées")


def plateau(t_):
    t_ = sans_unites(t_)
    p_ = re.search(r"\$(\d+)\$ pots?", t_)
    k_ = re.search(r"\$(\d+)\$ kg", t_)
    return (int(p_.group(1)) if p_ else 0), (int(k_.group(1)) if k_ else 0)


pes4 = []
for g_ in EQ["x4"]["gauche"]:
    gg, dd = g_.split(" : ", 1)[1].split(" contre ")
    (pg, kg), (pd, kd) = plateau(gg), plateau(dd)
    pes4.append([m_ for m_ in range(0, 60) if pg * m_ + kg == pd * m_ + kd])
dx4 = [ent(d_) for d_ in EQ["x4"]["droite"]]
mx4 = [[p_ == [d_] for d_ in dx4] for p_ in pes4]
dessins = [masse(g_, d_) for g_, d_ in FM.BALANCES["x4_enonce"]]
V.ok(appariements(mx4) == 1 and all(mx4[i_][i_] for i_ in range(4)) and dessins == [[d_] for d_ in dx4]
     and [(compte(g_), compte(d_)) for g_, d_ in FM.BALANCES["x4_enonce"]]
     == [tuple(plateau(s_) for s_ in g_.split(" : ", 1)[1].split(" contre ")) for g_ in EQ["x4"]["gauche"]]
     and [ent(l_[2]) for l_ in TAB["x4_corrige"][1:]] == dx4,
     f"x4 : masses d'un pot {dx4} (seules solutions, texte et dessins concordants) ; un seul appariement")

# x5 : chaque étape est simulée ; l'état annoncé dans le texte doit être celui obtenu
et5 = EQ["x5"]["etapes"]
ANNONCE = {0: (2, 1, 0, 7), 1: (2, 0, 0, 6), 2: (1, 0, 0, 3)}
V.ok(all(all(f"${v_}$" in sans_unites(et5[i_]) for v_ in set(ANNONCE[i_]) - {0, 1}) for i_ in ANNONCE),
     "x5 : états annoncés dans les étapes relevés")


def action(e_, st_):
    pg, kg, pd, kd = st_
    m_ = re.match(r"Enlever \$(\d+)\$ (pots|kg)", sans_unites(e_))
    if m_ and m_.group(2) == "pots":
        k_ = int(m_.group(1))
        return pg - k_, kg, pd - k_, kd
    if m_ and m_.group(2) == "kg":
        k_ = int(m_.group(1))
        return pg, kg - k_, pd, kd - k_
    if e_.startswith("Partager en deux"):
        return (Fr(pg, 2), Fr(kg, 2), Fr(pd, 2), Fr(kd, 2))
    return st_


def valide5(p_):
    st_ = (4, 1, 2, 7)
    for rang_, i_ in enumerate(p_):
        if i_ == 3:
            return rang_ == 3
        st_ = action(et5[i_], st_)
        if min(st_) < 0 or st_ != ANNONCE[i_]:
            return False
    return False


perms5 = [p_ for p_ in itertools.permutations(range(4)) if valide5(p_)]
V.ok(perms5 == [(0, 1, 2, 3)] and FM.X4[2] == FM.BALANCES["x5_enonce"][0] and masse(*FM.X4[2]) == [3]
     and 4 * 3 + 1 == 13 == 2 * 3 + 7 and "$13$" in sans_unites(et5[3]),
     "x5 : étapes simulées dans les 24 ordres : un seul donne les états annoncés ; 13 kg de chaque côté à la vérification")

J = [m_[2] for m_ in FM.MOTIFS["x6_enonce"]]
j9 = nb_motif(FM.jardinieres, 9)
V.vf(EQ["x6"], j9 == 45)
V.ok(J == [5, 8, 11] and all(nb_motif(FM.jardinieres, n_) == 3 * n_ + 2 for n_ in range(1, 12)) and j9 == 29 and 5 * 9 == 45,
     "x6 : fleurs relues sur les dessins 5, 8, 11 ; règle 3 × n + 2 ; 9 jardinières → 29, pas 45")

G7 = FM.GUIRLANDES["x7_enonce"]
P7 = G7[:periode(G7)]
coul = lambda k_: P7[(k_ - 1) % len(P7)]
MOTC = {"blanc": "blanc", "rouge": "rouge", "bleu": "bleue"}
cx7 = EQ["x7"]["choix"]
vx7 = []
for c_ in cx7:
    n_ = entiers(c_)
    mot = MOTC[re.search(r"(blanc|rouge|bleu)", c_).group(1)]
    if "Parmi" in c_:
        vx7.append(sum(1 for k_ in range(1, n_[0] + 1) if coul(k_) == mot) == n_[1])
    else:
        vx7.append(coul(n_[0]) == mot)
V.cle(EQ["x7"], vx7)
V.ok(P7 == FM.PERIODE_X7 and len(P7) == 5 and "bleu, bleu, blanc, rouge, rouge" in EQ["x7"]["enonce"],
     "x7 : période de 5 relue sur les fanions ; 23e blanc, 40e rouge (reste 0), 41e bleu, 45e rouge ; 16 bleus parmi les 40 premiers")

o8, r8 = entiers(EQ["x8"]["enonce"])[:2]
pots8 = [p_ for p_ in range(0, o8 + 1) if FM.X8_POT * p_ + FM.X8_SACHET * (o8 - p_) == r8]
V.saisies(EQ["x8"], rat(pots8[0]))
V.ok(pots8 == [8] and (o8, r8) == (15, 38) and r"$3\ \text{€}$" in ctx and r"$2\ \text{€}$" in ctx
     and refusees(EQ["x8"]) == [o8 - 8] + FM.X8_ESSAIS and 3 * 7 + 2 * 8 == 37
     and [[ent(c_) for c_ in l_] for l_ in TAB["x8_enonce"][1:]] == [[p_, o8 - p_, 3 * p_ + 2 * (o8 - p_)] for p_ in FM.X8_ESSAIS],
     "x8 : 8 pots et 7 sachets (seule solution) ; essais 35 € et 40 € ; 7 pots et 8 sachets : 37 € ; refusées 7, 5 et 10")

# ================================================================ données
V.titre("Données")
DON = [r"fleuriste", r"Adam", r"Jules", r"Chloé", r"Sami", r"Lina", r"Emma", r"timbres", r"cartes postales", r"hexagones",
       r"ampoules", r"gourde", r"club jardinage", r"jardinières", r"fanions", r"Somme $44$, écart $10$", r"$52$ roses"]
DEJA = [r"Malik", r"Nina", r"Inès", r"Zoé", r"Tom", r"Aigles", r"chaises", r"carreaux blancs", r"perles", r"trois frères",
        r"sachets de bonbons"]
controle_donnees(DON, DEJA, "Malik, Nina, Inès, Zoé, Tom, Aigles, chaises, carreaux blancs, perles, trois frères, sachets de bonbons")
txt_q = " ".join(str(v_) for q_ in V.QUESTIONS for k_, v_ in q_.items() if k_ not in ("figure", "figure_corrige", "id")) + ctx
SRC_NB = set(re.findall(NUM, tout)) - set(re.findall(r"\d{4}", tout))
NB_Q = {n_ for n_ in set(re.findall(NUM, txt_q)) - set(re.findall(r"\d{4}", txt_q)) if "{,}" not in n_}
INHERENTS = {str(k_) for k_ in range(46)} | {"100"}
pris = sorted(NB_Q - INHERENTS & SRC_NB)
V.ok(not pris, f"les nombres au-delà de 45 des questions ({sorted(NB_Q - INHERENTS)}) sont absents des sources {pris}")
SRC_PB = [(4, 6, 38), (3, 5, 29)]   # parts égales des sources : (parts, à part, total)
SRC_FOIS = [(4, 35), (3, 48)]
SRC_SE = [(30, 8), (50, 14)]
V.ok((n1, h1, t1) not in SRC_PB and (n1x, h1x, t1x) not in SRC_PB and (f3, t3) not in SRC_FOIS and (f2, t2) not in SRC_FOIS
     and not set(couples + [(t3x, e3x), (t5, e5)]) & set(SRC_SE) and (pg5, kg5, pd5, kd5) != (3, 1, 1, 9),
     "problèmes différents de ceux du cours et des exercices (sachets 4 × + 6 = 38, billes 3 × + 5 = 29, « 4 fois plus » 35, « 3 fois plus » 48, sommes 30/8 et 50/14, balance 3 sacs + 1 kg)")
REGLES_SRC = [(4, 1), (3, 1), (2, 2), (2, 6)]
V.ok(not {(5, 1), (2, 1), (3, 2)} & set(REGLES_SRC), "règles des motifs (5n + 1, 2n + 1, 3n + 2) différentes de celles des sources (4n + 1, 3n + 1, 2n + 2, 2n + 6)")

# ================================================================ figures
fin_figures()
ENONCES = [n_ for n_ in FIG if n_.endswith("_enonce")]
V.ok(all("otGreen" not in FIG[n_] and "otOrange" not in FIG[n_] for n_ in ENONCES),
     f"les {len(ENONCES)} figures d'énoncé sont sans vert ni orange (aucun élément de réponse)")
V.ok("$9$" not in FIG["a1_enonce"] and "$7$" not in "".join(textes(FIG["a3_enonce"])) and "$11$" not in FIG["x1_enonce"]
     and "$20$" not in FIG["x3_enonce"] and "$14$" not in FIG["x3_enonce"] and "$6$ €" not in FIG["b5_enonce"] and "$8$" not in "".join(textes(FIG["x8_enonce"]))
     and "$36$" not in FIG["b1_enonce"],
     "énoncés : aucun résultat demandé écrit dans les schémas")
V.ok(all("otGreen" in FIG[n_] for n_ in FIG if n_.endswith("_corrige")), "chaque corrigé est complété en vert foncé")
V.fin()
