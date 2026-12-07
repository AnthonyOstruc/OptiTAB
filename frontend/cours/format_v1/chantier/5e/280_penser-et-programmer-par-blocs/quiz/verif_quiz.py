# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Penser et programmer par blocs » (5e, notion 280).

Chaque script Scratch des figures (figures/figures.py, SCRIPTS) est traduit en Python et EXÉCUTÉ (module du cours
scratch.py) : valeurs dites, variables, nombre de passages dans les boucles, positions, orientations et tracés du
lutin, touches pressées. Toutes les réponses, tous les choix et toutes les réponses refusées sont recalculés à
partir de ces exécutions ; les variantes évoquées par les questions (second clic sur le drapeau, réponses 2 à 10,
toute réponse entière de −5 à 30, touche e) sont exécutées aussi. Égalités chiffrées des corrigés recalculées.
Structure (5e : 2 quiz + épreuve), parties, niveaux, vrai-faux, six types, largeurs des images, données absentes
du cours, des exercices, de la fiche et des scripts du cours ; aucun objet nommé A à D ; jamais « brevet ».

    python verif_quiz.py
"""
import importlib.util
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, MF = V.Q, V.FIG, V.FIGM
S = MF.SCRIPTS
ex = MF.executer
EXO = V.QUIZ["quiz"][2]
EQ = {q_["id"]: q_ for q_ in EXO["questions"]}
BS = chr(92)
FRAC = re.compile(r"\\d?frac\{([^{}]*)\}\{([^{}]*)\}")
DEG = re.compile(r"\^\{?\\circ\}?")
DOSSIER = Path(__file__).resolve().parents[1]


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


def lettres(m_):
    return re.search(r"[a-zA-Z]", re.sub(r"\\(d?frac|times|div|left|right|neq|circ|%)", "", m_))


def chiffrees(texte):
    """Égalités chiffrées ; une tête littérale (« x = », « total = ») est retirée."""
    for m_ in formules(texte):
        if not re.search(r"(=|<|>|neq)", m_) or py(m_)[:1] in ("=", "<", ">", "*", "/"):
            continue
        parts = re.split(r"(?<![<>!])=", m_)
        while parts and lettres(parts[0]):
            parts.pop(0)
        if len(parts) >= 2 and not any(lettres(p_) for p_ in parts):
            yield "=".join(parts)


def num(t):
    return Fr(t.replace("$", "").replace("{,}", ".").replace("{", "").replace("}", "").replace("−", "-").replace(" ", "").rstrip("."))


def coords(t):
    a, b = t.strip("$").rstrip(".").strip("()").split(r"\ ;\ ")
    return num(a.strip("(")), num(b.strip(")"))


def longueur(sg):
    (a, b), (c, d) = sg
    return math.hypot(c - a, d - b)


def virages(segs):
    """Angles (degrés, + = vers la gauche) entre côtés consécutifs d'une ligne fermée."""
    out = []
    for (a, b), (_, c) in zip(segs, segs[1:] + segs[:1]):
        u1, u2 = (b[0] - a[0], b[1] - a[1]), (c[0] - b[0], c[1] - b[1])
        out.append(math.degrees(math.atan2(u1[0] * u2[1] - u1[1] * u2[0], u1[0] * u2[0] + u1[1] * u2[1])))
    return out


def polygone_regulier(segs, n, cote, gauche=True):
    if len(segs) != n or not all(abs(longueur(s_) - cote) < 1e-6 for s_ in segs):
        return False
    if math.dist(segs[0][0], segs[-1][1]) > 1e-6:
        return False
    return all(abs(a_ - (360 / n if gauche else -360 / n)) < 1e-6 for a_ in virages(segs))


def lutin(cle, **kw):
    return ex(S[cle], **kw).lutins["lutin"]


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q_["explication"] for q_ in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q_["explication"], re.M) for q_ in V.QUESTIONS),
     "chaque corrigé : 3 étapes numérotées en gras, puis le résultat")
V.ok(all("(figure)" in q_["explication"] for q_ in V.QUESTIONS), "chaque corrigé renvoie à son schéma « (figure) »")
V.ok(all("on obtient" in q_["explication"] for q_ in V.QUESTIONS), "chaque corrigé conclut par « on obtient »")
V.ok(all(q_.get("figure_corrige") == q_["id"] + "_corrige" and q_["figure_corrige"] in FIG for q_ in V.QUESTIONS),
     f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
V.ok(all("::: resultat\nVraies : " in q_["explication"] for q_ in V.QUESTIONS if q_["type"] == "multi"),
     "questions à cocher : le résultat nomme les affirmations vraies par leur contenu (« Vraies : … »)")
rang_re = re.compile(r"(la|le) (1re|1er|2e|3e|4e|5e)( |,|\.)|choix [A-E]\b|(première|deuxième|seconde|troisième|"
                     r"quatrième|cinquième|dernière) (affirmation|proposition|réponse|égalité|écriture|ligne|"
                     r"expression|phrase|valeur|formule|calcul|situation|colonne|graphique|mesure|étape|information)", re.I)
V.ok(not [q_["id"] for q_ in V.QUESTIONS if rang_re.search(q_["explication"] + q_["enonce"] + " ".join(q_.get("choix", [])))],
     "aucun choix cité par son rang (les choix sont mélangés à l'affichage)")
V.ok(not [q_["id"] for q_ in V.QUESTIONS if re.search(r"(?<!d)\\frac", q_["explication"] + q_["enonce"] + " ".join(q_.get("choix", [])))],
     "fractions éventuelles en \\dfrac")
V.ok(not any(re.search(r"\\ ;\\ -", str(q_)) for q_ in V.QUESTIONS) and r"\ ;\ -" not in EXO["contexte"],
     "coordonnées : second nombre négatif entre accolades")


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
cours = (DOSSIER / "cours_275.txt").read_text(encoding="utf-8")
exos = (DOSSIER / "exercices.txt").read_text(encoding="utf-8")
fiche = (DOSSIER / "fiche_195.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI")
PP = V.QUIZ["parties"]
V.ok(len(PP) == 6 and all(f"## {r_}. {p_}\n" in cours for r_, p_ in zip(romains, PP)) and "## VII." not in cours,
     "parties = titres des six sections du cours (I à VI)")
QZ = V.QUIZ["quiz"][:2]
V.ok(len(V.QUIZ["quiz"]) == 3 and [bl["parties"] for bl in QZ] == [PP[0:3], PP[3:6]],
     "5e : 2 quiz de cours (parties I-III, puis IV-VI) puis l'épreuve")
V.ok([bl["duree"] for bl in QZ] == [6, 6], "durées : 6 min par quiz")
for bl in QZ:
    V.ok([q_["niveau"][0] for q_ in bl["questions"]] == list("DDEEA"), f"« {bl['titre']} » : niveaux D, D, E, E, A")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
    ordre_q = [PP.index(q_["partie"]) for q_ in bl["questions"]]
    V.ok(ordre_q == sorted(ordre_q), f"« {bl['titre']} » : questions dans l'ordre du cours {ordre_q}")
V.ok(EXO["parties"] == PP, "l'épreuve porte sur les six parties")
ordre_p = [PP.index(q_["partie"]) for q_ in EXO["questions"]]
V.ok(len(EXO["questions"]) == 8 and set(ordre_p) == set(range(6)) and ordre_p == sorted(ordre_p),
     f"l'épreuve a 8 questions qui suivent l'ordre du cours et couvrent les six parties {ordre_p}")
V.ok([q_["niveau"][0] for q_ in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] == 25 and EXO.get("contexte_figure") == "x_contexte", "épreuve : 25 min, scripts de Noa en figure de contexte")
V.ok("{" not in EXO["titre"] and "$" not in EXO["titre"], "titre de l'épreuve en texte simple")
vfs = [q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf"]
V.ok(vfs.count(True) == 2 and vfs.count(False) == 2, f"vrai-faux : 2 vrais et 2 faux ({vfs})")
tout_quiz = " ".join(str(v_) for q_ in V.QUESTIONS for v_ in q_.values()) + EXO["contexte"] + EXO["titre"] + EXO["intro"] + \
    " ".join(bl["titre"] + bl["intro"] for bl in QZ)
V.ok("brevet" not in tout_quiz.lower(), "jamais « brevet » avant la 3e")
V.ok(not [q_["id"] for q_ in V.QUESTIONS if q_["type"] == "saisie" and q_.get("nature") != "nombre"], "saisies : nature « nombre »")
ENONCES = {"a1", "a2", "a3", "a4", "a5", "b1", "b2", "b3", "b4", "b5"}
V.ok({q_["id"] for q_ in V.QUESTIONS if q_.get("figure")} == ENONCES and all(Q[i]["figure"] == i + "_enonce" for i in ENONCES),
     "figures d'énoncé : les 10 questions des quiz, nommées <id>_enonce")
V.ok(all("figure" in Q[i]["enonce"] for i in ENONCES) and not any("figure" in q_["enonce"] for q_ in EXO["questions"]),
     "les énoncés renvoient à leur figure, et seulement s'il y en a une")
V.ok(set(FIG) == {i + "_enonce" for i in ENONCES} | {q_["id"] + "_corrige" for q_ in V.QUESTIONS} | {"x_contexte"},
     f"{len(FIG)} figures : 10 énoncés, 18 corrigés et la figure du contexte, aucune en trop")

# ================================================================ chiffres des corrigés
V.titre("Égalités chiffrées des corrigés")
fausses, nb = [], 0
for q_ in V.QUESTIONS:
    for e_ in chiffrees(q_["explication"] + " " + " ".join(q_.get("choix", []))):
        nb += 1
        try:
            if not all(val(a_) == val(b_) for a_, b_ in zip(e_.split("=")[:-1], e_.split("=")[1:])):
                fausses.append((q_["id"], e_))
        except Exception as err:  # noqa: BLE001
            fausses.append((q_["id"], e_, str(err)))
V.ok(nb >= 20 and not fausses, f"{nb} égalités chiffrées recalculées, toutes justes {fausses}")

# ================================================================ largeurs
V.titre("Largeurs (téléphone)")
from PIL import Image  # noqa: E402
IMG = Path(__file__).resolve().parent / "figures" / "images"


def limite(nom):
    return 900 if nom in MF.TOLERE else 730


trop = [(n_, Image.open(IMG / (n_ + ".png")).size[0]) for n_ in FIG if Image.open(IMG / (n_ + ".png")).size[0] > limite(n_)]
V.ok(not trop, f"les {len(FIG)} images : schémas ≤ 730 px, scripts ≤ 900 px {trop}")

# ================================================================ données
V.titre("Données absentes des sources")


def mots(o, vus=None):
    """Tous les textes et nombres écrits dans un script (blocs, cases, menus, branches)."""
    vus = vus if vus is not None else set()
    if id(o) in vus:
        return
    vus.add(id(o))
    if isinstance(o, str):
        yield o
    elif isinstance(o, (int, float)) and not isinstance(o, bool):
        yield str(o)
    elif isinstance(o, (list, tuple)):
        for x_ in o:
            yield from mots(x_, vus)
    elif type(o).__module__ == "scratch":
        for k_, v_ in vars(o).items():
            if not callable(v_):
                yield from mots(v_, vus)


def nrm(s_):
    return re.sub(r"\s+", " ", s_.replace(" ", " ").replace("’", "'")).lower()


def dans(d_, texte):
    return re.search(r"(?<![\wÀ-ÿ])%s(?![\wÀ-ÿ])" % re.escape(nrm(d_)), nrm(texte)) is not None


_spec = importlib.util.spec_from_file_location("figures_cours_280", DOSSIER / "figures" / "figures.py")
FC = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(FC)
textes_cours = " ".join(t_ for proj in FC.SCRIPTS.values() for scripts in proj.values() for sc in scripts for t_ in mots(sc))
textes_quiz = " ".join(t_ for proj in S.values() for scripts in proj.values() for sc in scripts for t_ in mots(sc))
SCRIPT_DONNEES = ["Je monte !", "Ton nombre ?", "Pièces ramassées ?", "Combien de côtés ?", "Fini !", "Perdu !",
                  "étoiles", "bonus", "vies", "total"]
V.ok(all(dans(d, textes_quiz) for d in SCRIPT_DONNEES), "les données relevées figurent bien dans les scripts du quiz")
reprises = [d for d in SCRIPT_DONNEES if dans(d, tout) or dans(d, textes_cours)]
V.ok(not reprises, f"textes, questions « demander » et variables des scripts absents du cours, des exercices, de la fiche "
     f"et des scripts du cours {reprises}")


def signature(sc):
    return MF.traduire({"L": [sc]})


sig_cours = {signature(sc) for proj in FC.SCRIPTS.values() for scripts in proj.values() for sc in scripts}
sig_quiz = [(k_, signature(sc)) for k_, proj in S.items() for scripts in proj.values() for sc in scripts]
V.ok(not [k_ for k_, s_ in sig_quiz if s_ in sig_cours], f"aucun des {len(sig_quiz)} scripts du quiz n'est un script du cours ou des exercices")
enonces = " ".join(q_["enonce"] + " " + " ".join(q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", []))
                   for q_ in V.QUESTIONS) + " " + EXO["contexte"]
PRENOMS = ["Kylian", "Lou", "Noa", "Ilan", "Sacha"]
V.ok(all(dans(p_, enonces) for p_ in PRENOMS) and not [p_ for p_ in PRENOMS if dans(p_, tout)],
     f"prénoms du quiz ({', '.join(PRENOMS)}) absents des sources")
deja = ["Tom", "Léa", "Lina", "Inès", "Choisis un nombre", "Niveau réussi", "Fin de la partie", "tirelire", "cinéma", "potager"]
V.ok(all(dans(d, tout + textes_cours) for d in deja), f"exemples des sources relevés {[d for d in deja if not dans(d, tout + textes_cours)]}")
V.ok(not [d for d in deja if dans(d, enonces + textes_quiz)], f"aucun des {len(deja)} exemples des sources n'est repris")

# ================================================================ quiz 1
V.titre("Quiz 1 : scripts, variables, déplacements")
tete = S["a1"]["Lutin"][0][0]
r0, r2 = ex(S["a1"]), ex(S["a1"], touches=["flèche haut"] * 2)
V.ok(getattr(tete, "touche", None) == "flèche haut" and r0.dits == [] and r2.dits == ["Je monte !"] * 2
     and r2.lutins["lutin"].y == 60, "a1 : le drapeau ne lance rien ; chaque appui sur la flèche haut lance le script (2 appuis : y = 60)")
V.cle(Q["a1"], [r2.dits == ["Je monte !"] * 2, r0.dits != [], False, False])
r = ex(S["a2"])
V.ok(r.dits == [2] and 4 + 3 + 2 == 9, "a2 : le lutin dit 2 ; le piège 9 = 4 + 3 + 2")
V.vf(Q["a2"], r.dits[0] == 9)
r = ex(S["a3"], entrees=[9])
V.ok(r.dits == [35], "a3 : avec 9, le lutin dit 35 (exécution)")
V.saisies(Q["a3"], 35)
V.ok([num(x) for x in Q["a3"]["refusees"]] == [9 * 5 - 2, 9 - 2, 9 * 5, 9 - 2 * 5],
     "a3 : refusées = emboîtement inversé, bloc extérieur oublié, bloc intérieur oublié, 2 × 5 d'abord")
lu = lutin("a4")
V.ok(lu.positions[1:] == [coords(e) for e in Q["a4"]["etapes"]] and len(set(lu.positions[1:])) == 5,
     f"a4 : positions successives {lu.positions[1:]} = étapes, toutes différentes (ordre unique)")
V.ok(MF.A5_DEPART == (20, 10) and "$(20\\ ;\\ 10)$" in Q["a5"]["enonce"], "a5 : départ (20 ; 10) de la figure = celui de l'énoncé")
arr = [lutin("a5_%d" % k) for k in range(4)]
V.ok(all(lu_.direction == (o if o is not None else 90) for lu_, (o, _) in zip(arr, MF.A5)), "a5 : orientations finales 0, 180, −90, 90")
V.ok([(lu_.x, lu_.y) for lu_ in arr] == [coords(d) for d in Q["a5"]["droite"]] and len({(lu_.x, lu_.y) for lu_ in arr}) == 4,
     "a5 : chaque suite de blocs mène au point associé (exécution), quatre points différents")
V.ok(all(("s'orienter à %s" % str(o).replace("-", "−")) in g for (o, _), g in zip(MF.A5, Q["a5"]["gauche"]) if o is not None)
     and "seulement" in Q["a5"]["gauche"][3], "a5 : colonne de gauche = blocs exécutés")

# ================================================================ quiz 2
V.titre("Quiz 2 : boucle, condition, événements")
r = ex(S["b1"])
lu = r.lutins["lutin"]
V.ok(r.dits == ["Fini !"] and len(lu.segments) == 5, "b1 : 5 traits (« avancer » exécuté 5 fois), « Fini ! » dit une fois")
V.cle(Q["b1"], [num(c) == len(lu.segments) for c in Q["b1"]["choix"]])
V.ok([num(c) for c in Q["b1"]["choix"][1:]] == [1, 2 * 5, 5 + 1], "b1 : pièges 1 (boucle lue une fois), 2 × 5 blocs, 5 + 1")
V.ok(polygone_regulier(lu.segments, 5, 40, gauche=False), "b1 : pentagone régulier fermé (corrigé)")
lu = lutin("b2")
V.vf(Q["b2"], polygone_regulier(lu.segments, 8, 30, gauche=True) and abs(lu.x) < 1e-6 and abs(lu.y) < 1e-6)
d = {v: ex(S["b3"], entrees=[v]).dits[0] for v in (79, 80, 81)}
V.ok(d == {79: 79, 80: 80, 81: 101}, f"b3 : 79 → 79, 80 → 80, 81 → 101 (tableau du corrigé) {d}")
V.ok(all(f"${v}$" in FIG["b3_corrige"] for v in (79, 80, 101)), "b3 : valeurs du tableau = exécutions")
V.saisies(Q["b3"], d[80])
V.ok([num(x) for x in Q["b3"]["refusees"]] == [80 + 20, 20, 0], "b3 : refusées 80 + 20, le bonus seul, 0")
T4 = MF.B4_TOUCHES
V.ok(", ".join(T4) + " (figure)" in Q["b4"]["enonce"], "b4 : touches de l'énoncé = touches du corrigé, dans l'ordre")
lu = lutin("b4", touches=T4)
V.ok((lu.x, lu.y) == (30, 10) == MF.B4_FIN, "b4 : départ (−30 ; 0), arrivée en (30 ; 10) (exécution des scripts de touches)")
V.cle(Q["b4"], [coords(c) == (lu.x, lu.y) for c in Q["b4"]["choix"]])
sans_der = lutin("b4", touches=T4[:-1])
V.ok([coords(c) for c in Q["b4"]["choix"][1:]] == [(sans_der.x, sans_der.y), (lu.y, lu.x), (-30 + 20 * len(T4), 0)],
     "b4 : pièges dernier appui oublié, x et y échangés, toutes les touches lues comme la flèche droite")
s1, s2 = S["b5"]["Lutin"]
S["b5_z"] = {"Lutin": [s1, s2, [MF.ToucheHat("z")] + s1[1:]]}
rk = [ex(S["b5"], touches=["espace"] * k) for k in range(4)]
reset = ex(S["b5_z"], touches=["espace"] * 3 + ["z"])
V.ok([x.vars["vies"] for x in rk] == [3, 2, 1, 0] and [x.dits for x in rk] == [[], [], [], ["Perdu !"]]
     and reset.vars["vies"] == 3, "b5 : vies 3, 2, 1, 0 ; « Perdu ! » au troisième appui seulement ; nouveau drapeau : 3")
V.cle(Q["b5"], [rk[1].vars["vies"] == 2, rk[3].dits == ["Perdu !"] and rk[2].dits == [], rk[0].dits != [],
                rk[2].dits != [], reset.vars["vies"] == 3])

# ================================================================ épreuve
V.titre("Épreuve : les polygones de Noa")
princ, scr2 = S["x"]["Lutin"]
code1 = ["\n".join(b.py(0)) for b in princ[1:]]
V.ok(princ[0].genre == "chapeau" and not hasattr(princ[0], "touche") and getattr(scr2[0], "touche", None) == "e"
     and not any("effacer_tout" in c for c in code1) and "effacer_tout" in "\n".join(scr2[1].py(0)),
     "x1 : script principal lancé par le drapeau, sans « effacer tout » ; le script 2 (touche e) efface")
V.cle(Q["x1"], [k in code1[0] for k in ("demander", "effacer_tout", "aller_a", "range(")])
V.ok(any("range(" in c for c in code1) and any("aller_a" in c for c in code1), "x1 : pièges présents dans le script")
S["x2"] = {"Lutin": [princ[:8]]}
r = ex(S["x2"], entrees=[5])
V.ok(len(code1) == 9 and "stylo" in "".join(princ[7].py(0)), "x2 : le script tronqué s'arrête juste avant la boucle")
V.vf(Q["x2"], r.vars == {"n": 5, "total": 0})
r5 = ex(S["x"], entrees=[5])
V.ok(r5.dits == [250] and r5.vars["total"] == 250, "x3 : avec 5, le lutin dit 250 (exécution)")
V.saisies(Q["x3"], 250)
V.ok([num(x) for x in Q["x3"]["refusees"]] == [50, 5, Fr(360, 5)], "x3 : refusées un seul tour (50), n, l'angle 360 / 5")
lu = r5.lutins["lutin"]
V.ok(lu.positions[1] == (0, -80) and lu.positions[2] == (50, -80), "x4 : départ (0 ; −80), puis (50 ; −80) après le premier « avancer »")
V.cle(Q["x4"], [coords(c) == lu.positions[2] for c in Q["x4"]["choix"]])
V.ok([coords(c) for c in Q["x4"]["choix"][1:]] == [(0, -80 + 50), (-50, -80), (50, 0)],
     "x4 : pièges vers le haut, vers la gauche, ordonnée oubliée")
lu6 = lutin("x", entrees=[6])
V.ok(polygone_regulier(lu6.segments, 6, 50) and abs(virages(lu6.segments)[0] - 60) < 1e-9, "x5 : avec 6, hexagone régulier, virages de 60°")
V.saisies(Q["x5"], 60)
V.ok([num(x) for x in Q["x5"]["refusees"]] == [180 - 60, 6, 360], "x5 : refusées l'angle de l'hexagone (120), n, 360")
r4, r8, r10 = (ex(S["x"], entrees=[k]) for k in (4, 8, 10))
fermes = all(math.dist((x.lutins["lutin"].x, x.lutins["lutin"].y), (0, -80)) < 1e-6
             for x in (ex(S["x"], entrees=[k]) for k in range(-5, 31)))
V.ok(fermes, "x6 : pour toute réponse entière de −5 à 30, le lutin revient en (0 ; −80)")
V.cle(Q["x6"], [polygone_regulier(r4.lutins["lutin"].segments, 4, 50), abs(virages(r8.lutins["lutin"].segments)[0] - 8) < 1e-9,
                r10.dits == [500], fermes, r10.vars["total"] == 50])
V.ok([x.dits[0] for x in (r4, r8, r10)] == [200, 400, 500] and all(f"${v}$" in FIG["x6_corrige"] for v in (200, 400, 500)),
     "x6 : 200, 400, 500 (tableau du corrigé = exécutions)")
r2_ = ex(S["x"], entrees=[2])
V.ok(r2_.vars["n"] == 3 and r2_.dits == [150] and polygone_regulier(r2_.lutins["lutin"].segments, 3, 50),
     "x7 : avec 2, n devient 3 : triangle équilatéral de côté 50, le lutin dit 150")
V.vf(Q["x7"], len(r2_.lutins["lutin"].segments) == 0)
princ8, relance, _ = S["x8"]["Lutin"]
V.ok(signature(princ8) == signature(princ) and signature([princ[0]] + relance[1:]) == signature(princ)
     and getattr(relance[0], "touche", None) == "z", "x8 : la touche z du contrôle relance exactement le script principal")
V.ok(MF.DONNEES["x8"]["reponses"] == [5, 4] and "répond $5$" in EQ["x8"]["enonce"] and "répond $4$" in EQ["x8"]["enonce"],
     "x8 : réponses de la figure = réponses de l'énoncé")
lu = lutin("x8", entrees=[5, 4], touches=["z"])
penta, carre = polygone_regulier(lu.segments[:5], 5, 50), polygone_regulier(lu.segments[5:], 4, 50)
V.ok(len(lu.segments) == 9 and penta and carre, "x8 : après deux clics, 9 traits : le pentagone puis le carré")
V.cle(Q["x8"], [penta and carre, carre and not penta, penta and not carre, not lu.segments])
V.ok(lutin("x8", entrees=[5, 4], touches=["z", "e"]).segments == [], "x8 : la touche e, elle, effacerait tout")
V.fin()
