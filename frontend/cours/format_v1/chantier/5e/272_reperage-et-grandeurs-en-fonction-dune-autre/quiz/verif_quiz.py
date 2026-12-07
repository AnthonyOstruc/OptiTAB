# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Repérage et grandeurs en fonction d'une autre » (5e, notion 272).

Formules recalculées (priorités) ; lectures graphiques recalculées sur les données des figures (interpolation des
lignes brisées, courbe de la fusée), toutes sur des graduations ; « pour quelle valeur » résolu exactement ;
variations, maximum et minimum recalculés ; recopie et calculs du tableur simulés ; proportionnalité testée (même
quotient et valeur nulle en 0) ; toutes les égalités chiffrées des corrigés, des choix justes et des figures
recalculées ; valeurs écrites dans les figures relues ; données absentes du cours, des exercices et de la fiche ;
jamais « brevet » avant la 3e.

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


def nombres(s_):
    return [val(m_) for m_ in formules(s_) if re.fullmatch(r"[\d{},\s\\]+", m_)]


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


def lin(pts, x):
    """Valeur lue sur une ligne brisée (interpolation exacte)."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= x <= x1:
            return Fr(y0) + (Fr(y1) - Fr(y0)) * (Fr(x) - Fr(x0)) / (Fr(x1) - Fr(x0))
    raise ValueError(x)


def pour(pts, y):
    """Instants où la ligne brisée vaut y (hors paliers)."""
    out = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if y0 != y1 and min(y0, y1) <= y <= max(y0, y1):
            t_ = Fr(x0) + (Fr(y) - Fr(y0)) * (Fr(x1) - Fr(x0)) / (Fr(y1) - Fr(y0))
            if t_ not in out:
                out.append(t_)
    return out


def morceaux(pts, a, b):
    return [(y0, y1) for (x0, y0), (x1, y1) in zip(pts, pts[1:]) if a <= x0 and x1 <= b]


def proportionnelle(fonction, valeurs=(1, 2, 3, 4, 5, Fr(1, 2), 10, 30, 60)):
    """Même quotient f(x) / x pour toutes les valeurs, et f(0) = 0."""
    q_ = {Fr(fonction(v_)) / Fr(v_) for v_ in valeurs}
    return len(q_) == 1 and fonction(0) == 0


def recopie(formule, ligne):
    """Formule de la colonne B recopiée de la ligne 2 vers la ligne donnée."""
    return re.sub(r"([A-Z])2(?!\d)", lambda m_: f"{m_.group(1)}{ligne}", formule)


def calcule(formule, ligne, colonne_a):
    """Ce qu'affiche la cellule B<ligne> : la formule recopiée, A<ligne> remplacée par son contenu."""
    f_ = recopie(formule, ligne).lstrip("=")
    a_ = colonne_a[ligne - 2]
    return eval(f_.replace(f"A{ligne}", f"Fr({a_})"), {"Fr": Fr})


def coords(tex):
    m_ = re.fullmatch(r"\$\((\d+)\\ ;\\ (\d+)\)\$", tex)
    return (int(m_.group(1)), int(m_.group(2))) if m_ else None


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
                     r"expression|phrase|valeur|formule|calcul|situation|colonne|graphique)", re.I)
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
cours = (dossier / "cours_267.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_187.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V")
P5 = V.QUIZ["parties"]
V.ok(len(P5) == 5 and all(f"## {r_}. {p_}" in cours for r_, p_ in zip(romains, P5)) and "## VI." not in cours,
     "parties = titres du cours (I à V)")
QZ = V.QUIZ["quiz"][:2]
V.ok(len(V.QUIZ["quiz"]) == 3 and [bl["parties"] for bl in QZ] == [P5[0:2], P5[2:5]],
     "5e : 2 quiz de cours (2 + 3 parties) puis l'épreuve")
V.ok([bl["duree"] for bl in QZ] == [6, 6], "durées : 6 min par quiz")
for bl in QZ:
    V.ok([q_["niveau"][0] for q_ in bl["questions"]] == list("DDEEA"), f"« {bl['titre']} » : niveaux D, D, E, E, A")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == P5, "l'épreuve porte sur les cinq parties")
ordre_p = [P5.index(q_["partie"]) for q_ in EXO["questions"]]
V.ok(len(EXO["questions"]) == 8 and set(ordre_p) == set(range(5)) and ordre_p == sorted(ordre_p),
     f"l'épreuve a 8 questions qui suivent l'ordre du cours et couvrent les cinq parties {ordre_p}")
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


DONNEES = ["clémentines", "plombier", "Lina", "cardiaque", "Elsa", "montgolfière", "cinéma", "Hugo", "escalade", "imprimante",
           "figurine", "cerises", "bowling", "freinage", "fusée", "porte-clés", "Noé", "Jade", "=2*A2+7", "=15+6*A2", "=3*A2-20",
           r"$M = 120 + 10v$", r"$P = 40 + 35t$"]
absentes = [d for d in DONNEES if not dans(d, enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if dans(d, tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = ["ascenseur", "ressort", "pommes", "cuve", "température", "activités", "Sami", "kayak", "Tom", "bougie", "sentier",
        "périmètre", "=12+3*A2", "=2*A2+6", "=15-2*A2"]
V.ok(all(dans(d, tout) for d in deja), f"exemples et contextes des sources relevés {[d for d in deja if not dans(d, tout)]}")
V.ok(not [d for d in deja if dans(d, enonces)],
     f"aucun des {len(deja)} exemples et contextes des sources n'est repris (ascenseur, ressort, cuve, bougie, kayak…)")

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
V.ok(not fausses and nb_ >= 18,f"les {nb_} égalités et inégalités chiffrées des corrigés sont justes {fausses}")
fausses_f, nf = [], 0
for n_, tex in FIG.items():
    for m_ in chiffrees(tex):
        nf += 1
        if not relation(m_):
            fausses_f.append((n_, m_))
V.ok(not fausses_f and nf >= 12, f"les {nf} égalités et inégalités chiffrées des figures sont justes {fausses_f}")

# ================================================================ quiz 1
V.titre("Quiz 1 : grandeurs et lectures graphiques")
q = Q["a1"]
V.ok("prix payé en fonction de la masse" in q["enonce"] and "axe horizontal" in q["enonce"], "a1 : « le prix en fonction de la masse »")
V.cle(q, ["masse" in ch.lower() and "prix" not in ch.lower() for ch in q["choix"]])
q = Q["a2"]
d2, k2, t2, p2 = FM.VALEURS["a2"]
V.ok(f"${d2}$ €" in q["enonce"] and f"${k2}$ €" in q["enonce"] and r"$P = 40 + 35t$" in q["enonce"] and f"${t2}$ heures" in q["enonce"],
     "a2 : 40 € puis 35 € par heure, P = 40 + 35t, 3 heures")
V.vf(q, d2 + k2 * t2 == nombre(q["enonce"], 6))
V.ok(nombre(q["enonce"], 6) == p2 == 145 and (d2 + k2) * t2 == 225 and [d2 + k2 * t_ for t_ in (1, 2)] == [75, 110],
     "a2 : 145 € ; erreur (40 + 35) × 3 = 225 ; 75 € et 110 € pour 1 h et 2 h")
CA = FM.VALEURS["cardio"]
q = Q["a3"]
V.ok("$5$ min" in q["enonce"] and "$30$ min" in q["enonce"] and CA[-1][0] == 30, "a3 : entraînement de 30 min, lecture à 5 min")
V.saisies(q, sp.Integer(int(lin(CA, 5))))
V.ok(lin(CA, 5) == 130 and lin(CA, 5) % 10 == 0 and 5 % 5 == 0, "a3 : 130 battements par minute, lu sur des graduations (pas de 5 min et de 10)")
q = Q["a4"]
ys = [y_ for _, y_ in CA]
juste4 = [all(b_ > a_ for a_, b_ in morceaux(CA, 0, 10)),
          all(b_ < a_ for a_, b_ in morceaux(CA, 10, 20)),
          nombre(q["choix"][2]) == max(ys),
          len(pour(CA, nombre(q["choix"][3]))) == 1,
          min(CA, key=lambda p_: p_[1])[0] == 0]
V.cle(q, juste4)
V.ok(all(b_ == a_ for a_, b_ in morceaux(CA, 10, 20)) and max(ys) == 150 and min(ys) == 70 and CA[-1][1] == 90
     and pour(CA, 110) == [Fr(10, 3), 25], "a4 : constante de 10 à 20 min ; max 150, min 70 au départ (90 à la fin) ; 110 à 3,3 min et à 25 min")
q = Q["a5"]
MO = FM.VALEURS["montgolfiere"]
t400 = pour(MO, 400)
pose = [x_ for x_, y_ in MO if y_ == 0 and x_ > 0]
attendu5 = [f"${lin(MO, 5)}$ m", f"${max(y_ for _, y_ in MO)}$ m", f"${t400[0]}$ min et ${t400[1]}$ min", f"${pose[0]}$ min"]
V.ok(q["droite"] == attendu5 and len(set(attendu5)) == 4, f"a5 : réponses recalculées sur le graphique {attendu5}, un seul appariement")
V.ok("$5$ min" in q["gauche"][0] and "maximale" in q["gauche"][1] and "$400$ m" in q["gauche"][2] and "se pose" in q["gauche"][3],
     "a5 : questions dans l'ordre des réponses (5 min, maximum, 400 m, se pose)")
V.ok(lin(MO, 5) % 50 == 0 and all(t_ % 5 == 0 for t_ in t400) and pose[0] % 5 == 0, "a5 : toutes les lectures tombent sur des graduations (5 min, 50 m)")

# ================================================================ quiz 2
V.titre("Quiz 2 : construire, tableur, proportionnalité")
q = Q["b1"]
px1, n1 = FM.VALEURS["b1"]
V.ok(f"${px1}$ €" in q["enonce"] and f"${n1}$ places" in q["enonce"], "b1 : 8 € la place, point pour 3 places")
V.cle(q, [coords(ch) == (n1, px1 * n1) for ch in q["choix"]])
V.ok(sorted(coords(ch) for ch in q["choix"]) == sorted([(3, 24), (24, 3), (3, 8), (8, 24)]), "b1 : leurres (24 ; 3) inversé, (3 ; 8), (8 ; 24)")
q = Q["b2"]
k2b, c2b, A2b = FM.VALEURS["b2"]
V.ok("`=2*A2+7`" in q["enonce"] and "B6" in q["enonce"] and "$1$ à $5$" in q["enonce"] and A2b == [1, 2, 3, 4, 5], "b2 : =2*A2+7 recopiée de B2 à B6 ; A2 à A6 = 1 à 5")
V.vf(q, recopie("=2*A2+7", 6) == "=2*A2+7")
V.ok(recopie("=2*A2+7", 6) == "=2*A6+7" and calcule("=2*A2+7", 6, A2b) == 17 and calcule("=2*A2+7", 2, A2b) == 9
     and "`=2*A6+7`" in q["explication"], "b2 : B6 contient =2*A6+7 et affiche 17 ; B2 affiche 9")
q = Q["b3"]
i3, s3, A3, l3 = FM.VALEURS["b3"]
V.ok("`=15+6*A2`" in q["enonce"] and f"${i3}$ €" in q["enonce"] and f"${s3}$ €" in q["enonce"] and "B5" in q["enonce"], "b3 : 15 € puis 6 € la séance ; =15+6*A2 ; B5 ?")
V.saisies(q, sp.Integer(calcule("=15+6*A2", l3, A3)))
V.ok(calcule("=15+6*A2", 5, A3) == 39 and A3[5 - 2] == 4 and calcule("=15+6*A2", 2, A3) == 21 and (15 + 6) * 4 == 84
     and 6 * 4 == 24 and 15 + 6 * 5 == 45, "b3 : B5 = 15 + 6 × 4 = 39 ; refusées 21 (B2), 84, 24, 45 (numéro de ligne)")
q = Q["b4"]
IM = FM.VALEURS["b4"]
V.ok(proportionnelle(lambda t_: lin(IM, t_), (10, 20, 30, 5, 25)) and lin(IM, 25) == 20 and 25 % 5 == 0 and 20 % 4 == 0,
     "b4 : hauteur = 0,8 × temps ; à 25 min, 20 mm, sur des graduations (5 min, 4 mm)")
V.ok([e_.split(" ")[0] for e_ in q["etapes"]] == ["Tracer", "Placer", "Relier", "Lire"], "b4 : axes, points, relier, lire")
pts4 = [tuple(int(v_) for v_ in m_) for m_ in re.findall(r"\((\d+)\\ ;\\ (\d+)\)", q["etapes"][1])]
V.ok(pts4 == IM and "$25$ min" in q["etapes"][3] and r"$h = 20\text{ mm}.$" in q["etapes"][3],
     f"b4 : points de l'étape = tableau de la figure {pts4} ; lecture 20 mm")
q = Q["b5"]
cer, bow, fre = FM.VALEURS["b5"]
V.ok("$6$ € le kilogramme" in q["enonce"] and "$3$ € de location" in q["enonce"] and "$4$ € par partie" in q["enonce"],
     "b5 : cerises 6 €/kg ; bowling 3 € + 4 € par partie")
juste5 = [proportionnelle(cer), proportionnelle(bow), proportionnelle(fre), cer(2) == 2 * cer(1), fre(60) == 4 * fre(30)]
V.cle(q, juste5)
V.ok(bow(2) - bow(1) == bow(3) - bow(2) == bow(4) - bow(3) and bow(0) != 0 and fre(0) == 0 and fre(30) == 5 and fre(60) == 20
     and bow(2) != 2 * bow(1), "b5 : bowling aligné mais pas par l'origine ; freinage par l'origine mais courbe (5 m, 20 m)")

# ================================================================ épreuve
V.titre("Épreuve : la fusée à eau du club sciences")
fus = FM.VALEURS["fusee"]
V.ok("fusée à eau" in EXO["contexte"] and "porte-clés" in EXO["contexte"] and "{20*x-5*x^2}" in FIG["x_contexte"],
     "contexte : la fusée à eau (h = 20t − 5t²) et les porte-clés")
t_s = sp.symbols("t")
q = EQ["x1"]
c1, k1, v1 = FM.VALEURS["x1"]
V.ok(r"$M = 120 + 10v$" in q["enonce"] and f"${v1}$ cL" in q["enonce"], "x1 : M = 120 + 10v ; 35 cL")
V.cle(q, [nombre(ch) == c1 + k1 * v1 for ch in q["choix"]])
V.ok(sorted(nombre(ch) for ch in q["choix"]) == sorted([470, (c1 + k1) * v1, c1 + k1 + v1, c1 + v1]), "x1 : leurres 4 550, 165, 155")
q = EQ["x2"]
V.vf(q, fus(nombre(q["enonce"], 0)) == nombre(q["enonce"], 1))
V.ok(fus(1) == 15 and fus(1) % 5 == 0, "x2 : 15 m à 1 s, sur une graduation")
q = EQ["x3"]
tmax = sp.solve(sp.diff(20 * t_s - 5 * t_s ** 2, t_s), t_s)
hmax = max(fus(Fr(k_, 100)) for k_ in range(0, 401))
V.saisies(q, sp.Integer(int(hmax)))
V.ok(tmax == [2] and hmax == fus(2) == 20 and fus(4) == 0, "x3 : maximum 20 m atteint à 2 s ; retour au sol à 4 s ; refusées 2, 4, 15")
q = EQ["x4"]
sol4 = set(sp.solve(20 * t_s - 5 * t_s ** 2 - 15, t_s))
V.cle(q, [set(nombres(ch)) == sol4 for ch in q["choix"]])
V.ok(sol4 == {1, 3}, "x4 : 15 m à 1 s et à 3 s")
q = EQ["x5"]
pc, mat = FM.VALEURS["porte_cles"]
pts5 = [tuple(int(v_) for v_ in m_) for m_ in re.findall(r"\((\d+)\\ ;\\ (\d+)\)", q["enonce"])]
V.ok(f"${pc}$ € pièce" in q["enonce"] and pts5 == [(n_, pc * n_) for n_ in (10, 20, 30)], f"x5 : points (n ; 3n) {pts5}")
nombre_entier = True                     # on vend un nombre entier de porte-clés : les valeurs intermédiaires n'ont pas de sens
V.vf(q, not nombre_entier)
q = EQ["x6"]
A6 = FM.VALEURS["x6"]
V.ok("`=3*A2-20`" in q["enonce"] and f"${mat}$ €" in q["enonce"] and "B5" in q["enonce"], "x6 : matériel 20 € ; =3*A2-20 ; B5 ?")
V.saisies(q, sp.Integer(calcule("=3*A2-20", 5, A6)))
V.ok(calcule("=3*A2-20", 5, A6) == 55 and A6[3] == 25 and calcule("=3*A2-20", 4, A6) == 40 and calcule("=3*A2-20", 6, A6) == 70
     and 3 * 5 - 20 == -5, "x6 : B5 = 3 × 25 − 20 = 55 ; refusées 25 (A5), 40 (B4), 70 (B6), −5 (numéro de ligne)")
q = EQ["x7"]
X7 = FM.VALEURS["x7"]


def recette(n_):
    return pc * Fr(n_)


def benefice(n_):
    return pc * Fr(n_) - mat


juste7 = [proportionnelle(recette), proportionnelle(benefice), benefice(20) == nombre(q["choix"][2], 1),
          recette(40) == 2 * recette(20), benefice(40) == 2 * benefice(20)]
V.cle(q, juste7)
V.ok(X7 == [10, 20, 30, 40] and len({benefice(b_) - benefice(a_) for a_, b_ in zip(X7, X7[1:])}) == 1 and benefice(40) == 100,
     "x7 : bénéfice aligné (10, 40, 70, 100) mais pas avec l'origine ; recette 30, 60, 90, 120")
V.ok(calcule("=3*A2-20", 4, A6) == benefice(20), "x6 et x7 : le tableur et le graphique donnent le même bénéfice (40 € pour 20 porte-clés)")
q = EQ["x8"]
droite8 = fus(2) == 2 * fus(1) and fus(3) == 3 * fus(1)
prop8 = droite8 and fus(0) == 0
V.cle(q, [not droite8, prop8, prop8, (not prop8) and fus(0) != 0])
V.ok(fus(0) == 0 and fus(2) == 20 != 2 * fus(1), "x8 : la courbe passe par l'origine, mais 20 ≠ 2 × 15 : pas une droite")

# ================================================================ figures
V.titre("Figures")
ENONCES = {"a3_enonce", "a5_enonce", "b3_enonce", "b4_enonce", "b5_enonce", "x6_enonce", "x7_enonce"}
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte"] + list(ENONCES)),
     f"{len(FIG)} figures : un corrigé par question, {len(ENONCES)} figures d'énoncé et le contexte")
V.ok({q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")} == ENONCES, "figures d'énoncé : a3 (et a4), a5, b3, b4, b5, x6, x7")
V.ok(all("otGreen" not in FIG[k] for k in ENONCES | {"x_contexte"}), "énoncés et contexte : pas de vert")
V.ok("$130$" not in FIG["a3_enonce"] and "$150$" not in FIG["a5_enonce"] and "$39$" not in FIG["b3_enonce"]
     and "$55$" not in FIG["x6_enonce"] and "proportionnel" not in FIG["b5_enonce"] + FIG["x7_enonce"]
     and "$20$ m" not in FIG["x_contexte"] and "\\node" not in FIG["x_contexte"],
     "les figures des énoncés et du contexte ne donnent pas la réponse")
V.ok(FM.CARDIO == CA and all(f"(axis cs:{x_},{y_})" in FIG["a3_enonce"] for x_, y_ in CA)
     and all(f"(axis cs:{x_},{y_})" in FIG["a5_enonce"] for x_, y_ in MO), "les graphiques des énoncés tracent exactement les données vérifiées")
attendus = {"a1_corrige": ["grandeur de départ", "axe horizontal"], "a2_corrige": [r"$40 + 35 \times 3 = 40 + 105 = 145$"],
            "a3_corrige": [r"$130$ battements par minute"],
            "a4_corrige": [r"maximum : $150$", r"minimum : $70$", r"$110$ : atteint à deux instants"],
            "a5_corrige": [r"$150$ m", r"maximum : $500$ m", r"à $30$ min et à $55$ min", r"posée à $75$ min"],
            "b1_corrige": [r"point $(3\ ;\ 24)$", r"$3 \times 8 = 24$"], "b2_corrige": ["=2*A6+7", r"$2 \times 5 + 7 = 17$"],
            "b3_corrige": ["=15+6*A5", r"$15 + 6 \times 4 = 15 + 24 = 39$"], "b4_corrige": [r"au bout de $25$ min : $20$ mm"],
            "b5_corrige": ["proportionnel", r"$20 = 4 \times 5$"], "x1_corrige": [r"$120 + 10 \times 35 = 120 + 350 = 470$"],
            "x2_corrige": [r"$15$ m"], "x3_corrige": [r"maximum : $20$ m"], "x4_corrige": [r"à $1$ s", r"à $3$ s"],
            "x5_corrige": ["on ne relie pas"], "x6_corrige": ["=3*A5-20", r"$3 \times 25 - 20 = 75 - 20 = 55$"],
            "x7_corrige": [r"$100 \neq 2 \times 40$"], "x8_corrige": [r"$2 \times 15 = 30$"]}
manque = [(n_, t) for n_, ts in attendus.items() for t in ts if t not in FIG[n_]]
V.ok(not manque, f"valeurs écrites dans les figures {manque}")

V.fin()
