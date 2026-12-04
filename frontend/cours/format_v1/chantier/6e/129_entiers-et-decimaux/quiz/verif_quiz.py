# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Entiers et décimaux » (6e, notion 129).

Nombres écrits en lettres par un programme qui suit les règles du cours (traits d'union, « millions » et
« milliards » noms, « cent » et « vingt » au pluriel seulement en fin de nombre ou devant un nom), contrôlé sur
l'exemple du cours ; chiffres et nombres de… recalculés ; fractions et décimaux en fractions exactes ; conversions
de masses, longueurs et contenances recalculées ; appariements uniques ; données absentes du cours, des exercices
et de la fiche ; jamais « brevet » avant la 3e.

    python verif_quiz.py
"""
import itertools
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG = V.Q, V.FIG
EXO = V.QUIZ["quiz"][2]
EQ = {q["id"]: q for q in EXO["questions"]}
BS = chr(92)


def norm(s_):
    s_ = s_.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace(BS + "tfrac", BS + "frac").replace("$", "").replace("’", "'")
    for p_ in (BS + ",", BS + ";", BS + " ", BS + "displaystyle"):
        s_ = s_.replace(p_, "")
    return re.sub(r"\s+", "", s_)


def textes(code):
    return [s_.replace("\\strut ", "") for s_ in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


# ---------------------------------------------------------------- nombres en lettres (règles du cours)
UNITES = ["zéro", "un", "deux", "trois", "quatre", "cinq", "six", "sept", "huit", "neuf", "dix", "onze", "douze",
          "treize", "quatorze", "quinze", "seize"]
DIZ = {2: "vingt", 3: "trente", 4: "quarante", 5: "cinquante", 6: "soixante", 8: "quatre-vingt"}


def moins_100(n_, final):
    if n_ < 17:
        return UNITES[n_]
    if n_ < 20:
        return "dix-" + UNITES[n_ - 10]
    d_, u_ = divmod(n_, 10)
    if d_ in (7, 9):
        base = DIZ[d_ - 1]
        return base + ("-et-onze" if d_ == 7 and u_ == 1 else "-" + moins_100(10 + u_, final))
    if d_ == 8:
        return "quatre-vingts" if (u_ == 0 and final) else ("quatre-vingt" if u_ == 0 else "quatre-vingt-" + UNITES[u_])
    if u_ == 0:
        return DIZ[d_]
    return DIZ[d_] + ("-et-un" if u_ == 1 else "-" + UNITES[u_])


def moins_1000(n_, final):
    c_, r_ = divmod(n_, 100)
    morceaux = []
    if c_:
        morceaux.append("cent" if c_ == 1 else UNITES[c_] + "-cent" + ("s" if r_ == 0 and final else ""))
    if r_:
        morceaux.append(moins_100(r_, final))
    return "-".join(morceaux)


def lettres(N):
    mrd, r_ = divmod(N, 10 ** 9)
    mio, r_ = divmod(r_, 10 ** 6)
    mil, u_ = divmod(r_, 1000)
    groupes = []
    if mrd:
        groupes.append(moins_1000(mrd, True) + " milliard" + ("s" if mrd > 1 else ""))
    if mio:
        groupes.append(moins_1000(mio, True) + " million" + ("s" if mio > 1 else ""))
    reste = []
    if mil:
        reste.append("mille" if mil == 1 else moins_1000(mil, False) + "-mille")
    if u_:
        reste.append(moins_1000(u_, True))
    if reste:
        groupes.append("-".join(reste))
    return " ".join(groupes)


def entier(s_):
    r"""« $3\,050\,008\,020$ » → 3050008020."""
    return int(norm(s_))


def valeur(s_):
    r"""Expression LaTeX simple (décimaux à virgule, \frac{a}{b}, +) en fraction exacte."""
    e_ = norm(s_)
    e_ = re.sub(BS + BS + r"frac\{(\d+)\}\{(\d+)\}", r"Fr(\1,\2)", e_)
    e_ = re.sub(r"(\d+)\{,\}(\d+)", r"Fr('\1.\2')", e_)
    return eval(e_, {"Fr": Fr})


UNITE_EN_BASE = {"kg": 1000, "g": 1, "m": 100, "cm": 1, "L": 1000, "mL": 1}


def mesure(s_):
    """« $3$ kg $45$ g » ou « $3{,}045$ kg » en unité de base (g, cm, mL), fraction exacte."""
    t_ = s_.replace("$", "").replace("{,}", ".").replace(BS + ",", "")
    paires = re.findall(r"(\d+(?:\.\d+)?)\s*(kg|mL|cm|g|m|L)\b", t_)
    return sum(Fr(n_) * UNITE_EN_BASE[u_] for n_, u_ in paires), {u_ for _, u_ in paires}


def appariements(applicable):
    m = len(applicable)
    return sum(all(applicable[i][p[i]] for i in range(m)) for p in itertools.permutations(range(m)))


RANGS = {"unités": Fr(1), "dixièmes": Fr(1, 10), "centièmes": Fr(1, 100), "millièmes": Fr(1, 1000),
         "dixième": Fr(1, 10), "centième": Fr(1, 100), "millième": Fr(1, 1000), "dizaines": Fr(10)}


def quantite(s_):
    """« $2$ centièmes » ou « $7$ millièmes, soit $0{,}007$ » → (nombre × rang, valeur après « soit » ou None)."""
    m_ = re.match(r"\$(\d+)\$ (\w+)", s_)
    q_ = int(m_.group(1)) * RANGS[m_.group(2)]
    soit = re.search(r"soit \$([^$]+)\$", s_)
    return q_, (valeur(soit.group(1)) if soit else None)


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
                     r"expression|justification|forme|quantité|valeur)|\*\*(Le|La) dernier", re.I)
V.ok(not [q_["id"] for q_ in V.QUESTIONS if rang_re.search(q_["explication"] + q_["enonce"] + " ".join(q_.get("choix", [])))],
     "aucun choix cité par son rang, ni dans les corrigés ni dans les autres choix (les choix sont mélangés à l'affichage)")
V.ok(not [q_["id"] for q_ in V.QUESTIONS for e_ in q_.get("etapes", []) if not e_.endswith(".$")],
     "étapes d'ordre : le point final est dans la formule (pas de point seul en début de ligne)")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_132.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_198.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI")
P6 = V.QUIZ["parties"]
V.ok(len(P6) == 6 and all(f"## {r_}. {p_}" in cours for r_, p_ in zip(romains, P6)) and "## VII." not in cours,
     "parties = titres du cours (I à VI)")
QZ = V.QUIZ["quiz"][:2]
V.ok(len(V.QUIZ["quiz"]) == 3 and [bl["parties"] for bl in QZ] == [P6[0:3], P6[3:6]],
     "6e : 2 quiz de cours (3 + 3 parties) puis l'épreuve")
V.ok([bl["duree"] for bl in QZ] == [6, 6], "durées : 6 min par quiz")
for bl in QZ:
    types = [q_["type"] for q_ in bl["questions"]]
    V.ok(len(types) == 5 and {"qcm", "vf", "saisie", "multi"} <= set(types) and ({"associer", "ordre"} & set(types)),
         f"« {bl['titre']} » : 5 questions, qcm, vf, saisie, multi et associer ou ordre")
    niv = [q_["niveau"][0] for q_ in bl["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {bl['titre']} » : Découverte → Entraînement → Approfondissement")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == P6, "l'épreuve porte sur les six parties")
V.ok(len(EXO["questions"]) == 8 and {q_["partie"] for q_ in EXO["questions"]} == set(P6),
     "l'épreuve a 8 questions qui couvrent les six parties")
V.ok([q_["niveau"][0] for q_ in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] <= 20 and not EXO.get("contexte_figure"), "épreuve : 20 min au plus ; pas de figure de contexte")
V.ok("{" not in EXO["titre"] and "^" not in EXO["titre"] and "$" not in EXO["titre"], "titre de l'épreuve en texte simple")
vfs = [q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf"]
V.ok(vfs.count(True) >= 2 and vfs.count(False) >= 2, "vrai-faux : réponses vraies et fausses mêlées")
tout_quiz = " ".join(str(v_) for q_ in V.QUESTIONS for v_ in q_.values()) + EXO["contexte"] + EXO["titre"] + EXO["intro"] + \
    " ".join(bl["titre"] + bl["intro"] for bl in QZ)
V.ok("brevet" not in tout_quiz.lower(), "jamais « brevet » avant la 3e")

# --- données absentes des sources
enonces = " ".join(q_["enonce"] + " " + " ".join(q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", []) + q_.get("etapes", []))
                   for q_ in V.QUESTIONS) + " " + EXO["contexte"]
DONNEES = [
    r"3\,050\,008\,020", r"8\,306\,452\,197", r"5\,280\,314", r"\frac{12}{1\,000}", r"47{,}126", r"9\,\%", r"\frac{3\,056}{100}",
    r"12{,}305", r"$3$ kg $45$ g", r"$85$ cm", r"$2{,}3$ L", r"2\,040\,306\,500", r"4{,}307", r"\frac{1\,045}{100}",
    "trois milliards cinq millions", "huit-mille-vingt",
]
absentes = [d for d in DONNEES if norm(d) not in norm(enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if norm(d) in norm(tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = [r"4\,207\,350\,018", r"63{,}507", r"7\,485\,213\,906", r"6\,052\,708\,300", r"306{,}048", r"2\,009\,040\,000"]
manq = [d for d in deja if norm(d) not in norm(tout)]
V.ok(not manq and not [d for d in deja if norm(d) in norm(enonces)],
     f"exemples relevés dans les sources (4 207 350 018, 63,507, 7 485 213 906, 6 052 708 300, 306,048, 2 009 040 000) : aucun n'est repris {manq}")

# ================================================================ lettres : contrôle sur le cours
V.titre("Nombres en lettres")
V.ok(lettres(4207350018) == "quatre milliards deux-cent-sept millions trois-cent-cinquante-mille-dix-huit"
     and "quatre milliards deux-cent-sept millions trois-cent-cinquante-mille-dix-huit" in cours
     and lettres(80) == "quatre-vingts" and lettres(80000) == "quatre-vingt-mille" and lettres(300) == "trois-cents"
     and lettres(200_000_000) == "deux-cents millions" and lettres(71) == "soixante-et-onze" and lettres(1000) == "mille",
     "le programme écrit l'exemple du cours à l'identique ; quatre-vingts, quatre-vingt-mille, trois-cents, deux-cents millions")

# ================================================================ quiz 1
V.titre("Quiz 1 : grands nombres et fractions décimales")
q = Q["a1"]
mots = re.search(r"« (.+) »", q["enonce"]).group(1)
V.cle(q, [lettres(entier(c_)) == mots for c_ in q["choix"]])
V.ok(lettres(3050008020) == mots and len({entier(c_) for c_ in q["choix"]}) == 4,
     "a1 : « trois milliards cinquante millions huit-mille-vingt » = 3 050 008 020 ; les trois autres nombres s'écrivent autrement")
N = entier("8\\,306\\,452\\,197")
V.vf(Q["a2"], N // 10 ** 6 == 6)
V.ok((N // 10 ** 6) % 10 == 6 and N // 10 ** 6 == 8306, "a2 : chiffre des millions 6, nombre de millions 8 306")
N = 5280314
V.saisies(Q["a3"], sp.Integer(N // 100))
V.ok(N // 100 == 52803 and (N // 100) % 10 == 3 and N - 100 * (N // 100) == 14 and N // 1000 == 5280,
     "a3 : 52 803 centaines (chiffre des centaines 3, reste 14) ; 5 280 = nombre de milliers, refusé")
q = Q["a4"]
G = [quantite(g_)[0] for g_ in q["gauche"]]
D_ = [valeur(d_) for d_ in q["droite"]]
V.ok(all(G[i] == D_[i] for i in range(4)) and appariements([[g_ == d_ for d_ in D_] for g_ in G]) == 1,
     "a4 : 2/10, 2/100, 2/1000, 12/1000 ; un seul appariement possible")
V.cle(Q["a5"], [Fr(1, 10) == 100 * Fr(1, 1000), Fr(1, 100) == 10 * Fr(1, 10), 1 == 1000 * Fr(1, 1000),
                Fr(50, 1000) == Fr(5, 100), Fr(1, 1000) > Fr(1, 100)])

# ================================================================ quiz 2
V.titre("Quiz 2 : nombres décimaux et changements d'écriture")
q = Q["b1"]
nombre = "47,126"
pos = nombre.index("2") - nombre.index(",")
val2 = 2 * Fr(1, 10 ** pos)
V.cle(q, [quantite(c_)[0] == val2 and quantite(c_)[1] == val2 for c_ in q["choix"]])
V.ok(all(quantite(c_)[0] == quantite(c_)[1] for c_ in q["choix"]), "b1 : chaque choix est cohérent (rang et « soit … »)")
V.vf(Q["b2"], Fr(9, 100) == Fr(9, 10))
V.saisies(Q["b3"], sp.Rational(3056, 100))
V.ok(Fr(3056, 100) == Fr("30.56") and Fr("3.056") != Fr(3056, 100) and Fr("305.6") != Fr(3056, 100),
     "b3 : 3 056/100 = 30,56 ; 3,056 et 305,6 refusés")
q = Q["b4"]
V.ok(Fr("12.305") == Fr(12305, 1000) == Fr(12000, 1000) + Fr(305, 1000) == 12 + Fr(305, 1000) and Fr(305, 1000) < 1
     and all(norm(t_) in norm(" ".join(q["etapes"])) for t_ in (r"\frac{12\,305}{1\,000}", r"\frac{12\,000}{1\,000} + \frac{305}{1\,000}",
                                                                 r"12 + \frac{305}{1\,000}")),
     "b4 : 12,305 = 12 305/1 000 = 12 000/1 000 + 305/1 000 = 12 + 305/1 000 (étapes dans l'ordre du calcul)")
q = Q["b5"]
ver = []
for c_ in q["choix"]:
    g_, d_ = c_.split("=")
    (vg, ug), (vd, ud) = mesure(g_), mesure(d_)
    ver.append(vg == vd)
V.cle(q, ver)
V.ok(mesure("$3$ kg $45$ g")[0] == 3045 and mesure("$3{,}45$ kg")[0] == 3450 and mesure("$2{,}3$ L")[0] == 2300,
     "b5 : 3 kg 45 g = 3 045 g ; 3,45 kg = 3 450 g ; 2,3 L = 2 300 mL")

# ================================================================ épreuve
V.titre("Épreuve : la sonde Albatros")
D0 = 2040306500
V.ok(norm(r"2\,040\,306\,500") in norm(EXO["contexte"]) and norm(r"4{,}307") in norm(EXO["contexte"])
     and norm(r"\frac{1\,045}{100}") in norm(EXO["contexte"]), "contexte : distance, masse et épaisseur annoncées")
q = EQ["x1"]
V.cle(q, [c_ == lettres(D0) for c_ in q["choix"]])
V.ok(q["choix"][1:] == [lettres(2400306500), lettres(204306500), lettres(2040306005)],
     "x1 : les leurres sont bien écrits (2 400 306 500, 204 306 500, 2 040 306 005)")
V.vf(EQ["x2"], (D0 // 10 ** 6) % 10 == 0)
V.ok((D0 // 10 ** 7) % 10 == 4 and D0 // 10 ** 6 == 2040, "x2 : dizaines de millions 4, nombre de millions 2 040")
V.saisies(EQ["x3"], sp.Integer(D0 // 1000))
V.ok(D0 // 1000 == 2040306 and (D0 // 1000) % 10 == 6 and D0 % 1000 == 500, "x3 : 2 040 306 milliers, il reste 500 km")
q = EQ["x4"]
m_ = Fr("4.307")
chiffres = "4307"
vals = [int(chiffres[i]) * [Fr(1), Fr(1, 10), Fr(1, 100), Fr(1, 1000)][i] for i in range(4)]
dro = [quantite(d_) for d_ in q["droite"]]
rangs_ok = [re.search(r"\$(\d)\$", g_).group(1) == chiffres[i] for i, g_ in enumerate(q["gauche"])]
V.ok(all(rangs_ok) and [d_[0] for d_ in dro] == vals and all(d_[1] is None or d_[1] == d_[0] for d_ in dro) and sum(vals) == m_
     and len(set(q["gauche"])) == 4,
     "x4 : 4 unités, 3 dixièmes (0,3), 0 centième, 7 millièmes (0,007) ; somme 4,307 ; chiffres tous différents")
V.vf(EQ["x5"], Fr(307, 1000) == 3 * Fr(1, 10) + 7 * Fr(1, 1000))
V.saisies(EQ["x6"], sp.Integer(int(m_ * 1000)))
V.ok(m_ * 1000 == 4307 and m_ * 100 != 4307, "x6 : 4,307 kg = 4 307 g ; × 100 refusé (430,7)")
q = EQ["x7"]
V.cle(q, [valeur(c_) == Fr(1045, 100) for c_ in q["choix"]])
q = EQ["x8"]
mots8 = re.search(r"« (.+) »", q["enonce"]).group(1)
nums = [int(re.sub(r"\D", "", norm(re.search(r"\$([^$]+)\$$", e_).group(1)))) for e_ in q["etapes"]]
V.ok(lettres(nums[-1]) == mots8 and nums == [3, 3005, 3005000, 3005000000]
     and all(nums[i + 1] // 1000 == nums[i] for i in range(3)),
     "x8 : trois milliards cinq millions = 3 005 000 000 ; chaque étape ajoute une classe de trois chiffres à droite")

# ================================================================ figures
V.titre("Figures")
larg = [nom for nom, code in FIG.items() for s_ in textes(code) if "\\lt" in s_ or "\\gt" in s_]
V.ok(not larg, f"aucune commande \\lt ou \\gt dans les figures {larg}")
V.ok(sorted(FIG) == sorted(f"{q_['id']}_corrige" for q_ in V.QUESTIONS), f"{len(FIG)} figures : un corrigé par question")
V.ok(all(re.search(r"\{\$%s\$\}" % ch, FIG["a1_corrige"]) for ch in "3058") and "cinquante" in FIG["a1_corrige"],
     "a1 : chiffres et classes du tableau")
V.ok("nombre de millions : $8\\,306$" in FIG["a2_corrige"] and "chiffre des millions : $6$" in FIG["a2_corrige"],
     "a2 : accolade sur 8 306, flèche sur 6")
V.ok("nombre de centaines : $52\\,803$" in FIG["a3_corrige"] and "nombre de milliers : $2\\,040\\,306$" in FIG["x3_corrige"]
     and "nombre de millions : $2\\,040$" in FIG["x2_corrige"], "a3, x2, x3 : nombres de… des figures")

V.fin()
