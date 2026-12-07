# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Le circuit électrique » (physique-chimie 5e, notion 559).

Les schémas gardent leur relevé de dipôles (figures.Montage) : intensités recalculées ici par une méthode indépendante
(potentiels des nœuds en flottants, DEL bloquante retirée) et comparées au calcul exact des figures ; sens du courant
recalculé en suivant la boucle depuis la borne + ; flèches dessinées comparées à ce sens ; éclats dessinés conformes au
calcul ; chaque affirmation des questions à cocher évaluée sur le circuit. Données absentes du cours, des exercices et
de la fiche ; aucun objet nommé A à D dans une question à boutons lettrés ; jamais « brevet » avant la 3e.

    python verif_quiz.py
"""
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
EXO = V.QUIZ["quiz"][2]
EQ = {q_["id"]: q_ for q_ in EXO["questions"]}
BS = chr(92)
DEL_ON = BS + "fill[yellow!50]"


def formules(s_):
    return re.findall(r"\$([^$]+)\$", s_)


def calc(tex):
    t_ = tex.replace("{,}", ".").replace("~", "").replace(BS + ",", "").replace(BS + "times", "*").replace(BS + "div", "/")
    t_ = t_.replace("−", "-").strip()
    if not t_ or not re.fullmatch(r"[\d.\s+\-*/()]+", t_):
        return None
    return eval(re.sub(r"\d+(?:\.\d+)?", lambda m_: f"Fr('{m_.group(0)}')", t_), {"Fr": Fr})


def egalites(texte):
    for m_ in formules(texte):
        if "=" in m_:
            vals = [v_ for v_ in (calc(p_) for p_ in m_.split("=")) if v_ is not None]
            if len(vals) >= 2:
                yield m_, all(v_ == vals[0] for v_ in vals)


def textes_fig(nom):
    return re.findall(r"\{((?:[^{}]|\{[^{}]*\}|\{(?:[^{}]|\{[^{}]*\})*\})*)\};", FIG.get(nom, ""))


# ================================================================ outils électriques (indépendants de figures.py)
def _fusion(net, ouverts=()):
    par = {}

    def f(x):
        while par.setdefault(x, x) != x:
            x = par[x]
        return x

    for k, a, b, nom, ferme in net:
        f(a), f(b)
        if k == "fil" or (k == "K" and ferme and nom not in ouverts):
            ra, rb = f(a), f(b)
            if ra != rb:
                par[ra] = rb
    return f


def _potentiels(R, pp, pm):
    noeuds = sorted({x for _, a, b in R for x in (a, b)} | {pp, pm}, key=str)
    inc = [n for n in noeuds if n not in (pp, pm)]
    ix = {n: i for i, n in enumerate(inc)}
    G = np.zeros((len(inc), len(inc)))
    rhs = np.zeros(len(inc))
    fixe = {pp: 1.0, pm: 0.0}
    for nom, a, b in R:
        for u, v in ((a, b), (b, a)):
            if u in ix:
                G[ix[u], ix[u]] += 1
                if v in ix:
                    G[ix[u], ix[v]] -= 1
                else:
                    rhs[ix[u]] += fixe[v]
    sol = np.linalg.lstsq(G, rhs, rcond=None)[0] if len(inc) else []
    pot = dict(fixe)
    pot.update({n: sol[i] for n, i in ix.items()})
    return pot


def courants(net, grillees=(), ouverts=()):
    """Intensités signées (pile 1, récepteurs de résistance 1) ; DEL retirée si le courant la traverserait à l'envers."""
    f = _fusion(net, ouverts)
    pp, pm = next((f(a), f(b)) for k, a, b, nom, _ in net if k == "pile")
    if pp == pm:
        return "court-circuit"
    tous = [(nom, f(a), f(b), k) for k, a, b, nom, _ in net if k in ("L", "M", "R", "D")]
    actifs = [t_ for t_ in tous if t_[0] not in grillees]
    for _ in range(10):
        pot = _potentiels([(n, a, b) for n, a, b, _ in actifs], pp, pm)
        inv = [t_ for t_ in actifs if t_[3] == "D" and pot[t_[1]] - pot[t_[2]] < -1e-9]
        if not inv:
            break
        actifs = [t_ for t_ in actifs if t_ not in inv]
    out = {n: 0.0 for n, *_ in tous}
    out.update({n: pot[a] - pot[b] for n, a, b, _ in actifs})
    return out


def egaux(c1, c2):
    return set(c1) == set(c2) and all(abs(float(c2[k_]) - float(c1[k_])) < 1e-9 for k_ in c1)


def absolu(c):
    return {k_: abs(v_) for k_, v_ in c.items()}


def lampes_dessinees(nom):
    """(normales, faibles) : lampes allumées dessinées dans la figure."""
    return FIG[nom].count("fill=yellow!45]"), FIG[nom].count("fill=yellow!20]")


def eclats(c, noms=None):
    noms = noms or [k_ for k_ in c if k_.startswith("L")]
    n_ = sum(1 for k_ in noms if abs(abs(c[k_]) - 1) < 1e-9)
    f_ = sum(1 for k_ in noms if 1e-9 < abs(c[k_]) < 1 - 1e-9)
    return n_, f_


def sens_parcours(m):
    """Parcours indépendant : du point + de la pile, on suit les segments (hors fils ajoutés) ; renvoie [(a, b)]."""
    segs = [((round(a[0], 3), round(a[1], 3)), (round(b[0], 3), round(b[1], 3)), k) for a, b, k, nom in m.segs if k != "fil+"]
    pile = next(s_ for s_ in segs if s_[2] == "pile")
    plus, moins = pile[1], pile[0]
    cur, res, reste = plus, [], [s_ for s_ in segs if s_ is not pile]
    while cur != moins:
        s_ = next(s_ for s_ in reste if cur in s_[:2])
        reste.remove(s_)
        a, b = (s_[0], s_[1]) if s_[0] == cur else (s_[1], s_[0])
        res.append((a, b))
        cur = b
    return res + [(moins, plus)]


def dir_au_point(m, p):
    for a, b in sens_parcours(m):
        if min(a[0], b[0]) - 1e-6 <= p[0] <= max(a[0], b[0]) + 1e-6 and min(a[1], b[1]) - 1e-6 <= p[1] <= max(a[1], b[1]) + 1e-6:
            dx, dy = b[0] - a[0], b[1] - a[1]
            return ("d" if dx > 0 else "g") if abs(dx) > abs(dy) else ("h" if dy > 0 else "b")
    return None


def fleches_dessinees(nom):
    """Flèches de courant (style courant) de la figure : [(milieu x, milieu y, sens)]."""
    out = []
    for x1, y1, x2, y2 in re.findall(r"\\draw\[courant\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\);", FIG[nom]):
        x1, y1, x2, y2 = map(float, (x1, y1, x2, y2))
        dx, dy = x2 - x1, y2 - y1
        out.append(((x1 + x2) / 2, (y1 + y2) / 2, ("d" if dx > 0 else "g") if abs(dx) > abs(dy) else ("h" if dy > 0 else "b")))
    return out


# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q_["explication"] for q_ in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q_["explication"]) and "\n2. **" in q_["explication"] and "\n3. **" in q_["explication"]
         for q_ in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure)" in q_["explication"] and "on obtient" in q_["explication"] for q_ in V.QUESTIONS),
     "chaque corrigé renvoie à son schéma et conclut par « on obtient »")
V.ok(all(q_.get("figure_corrige") in FIG for q_ in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
V.ok(all("::: resultat\nVraies : " in q_["explication"] for q_ in V.QUESTIONS if q_["type"] == "multi"),
     "questions à cocher : le résultat nomme les affirmations vraies par leur contenu (« Vraies : … »)")
rang_re = re.compile(r"(la|le) (1re|1er|2e|3e|4e|5e)( |,|\.)|choix [A-E]\b|(première|deuxième|seconde|troisième|"
                     r"quatrième|cinquième|dernière) (affirmation|proposition|réponse|égalité|écriture|ligne|"
                     r"expression|phrase|valeur|formule|calcul|situation|colonne|graphique|mesure|étape)", re.I)
V.ok(not [q_["id"] for q_ in V.QUESTIONS if rang_re.search(q_["explication"] + q_["enonce"] + " ".join(q_.get("choix", [])))],
     "aucun choix cité par son rang (les choix sont mélangés à l'affichage)")
_LETTRE_AD = re.compile(r"(?<![\w'’\\°])[A-D](?![\w'’])")


def lettres_ad(t_):
    return _LETTRE_AD.findall(re.sub(r"\\(?:text\w*|mathrm|mathbf|widehat|overrightarrow)\b", " ", t_.replace("$", " ")))


lettres = []
for q_ in V.QUESTIONS:
    if q_["type"] in ("qcm", "associer"):
        t_ = [q_["enonce"], q_["explication"]] + q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", [])
        t_ += textes_fig(q_.get("figure") or "") + textes_fig(q_["figure_corrige"])
        if any(lettres_ad(x_) for x_ in t_):
            lettres.append(q_["id"])
V.ok(not lettres, f"aucun point ni objet nommé A à D dans les questions à boutons lettrés (énoncé, choix, corrigé, figures) {lettres}")
grilles = [tuple(sorted(q_["bonnes"])) for q_ in V.QUESTIONS if q_["type"] == "multi"]
V.ok(len(grilles) == len(set(grilles)), f"questions à cocher : grilles de réponses toutes différentes {grilles}")
V.ok({q_["type"] for q_ in V.QUESTIONS} == {"qcm", "vf", "saisie", "multi", "associer", "ordre"}, "les six types de questions sont présents")
etapes_mal = [e_ for q_ in V.QUESTIONS if q_["type"] == "ordre" for e_ in q_["etapes"]
              if not (e_.endswith(".$") if e_.endswith("$") else e_.endswith("."))]
V.ok(not etapes_mal, f"étapes à ranger : point final dans la formule ou après le texte {etapes_mal}")
dossier = Path(__file__).resolve().parents[1]
cours = (dossier / "cours_561.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_499.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI", "VII", "VIII")
P8 = V.QUIZ["parties"]
V.ok(len(P8) == 8 and all(f"## {r_}. {p_}" in cours for r_, p_ in zip(romains, P8)) and "## IX." not in cours,
     "parties = titres du cours (I à VIII)")
QZ = V.QUIZ["quiz"][:2]
V.ok(len(V.QUIZ["quiz"]) == 3 and [bl["parties"] for bl in QZ] == [P8[0:4], P8[4:8]],
     "5e : 2 quiz de cours (4 + 4 parties) puis l'épreuve")
V.ok([bl["duree"] for bl in QZ] == [6, 6], "durées : 6 min par quiz")
for bl in QZ:
    V.ok([q_["niveau"][0] for q_ in bl["questions"]] == list("DDEEA"), f"« {bl['titre']} » : niveaux D, D, E, E, A")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == P8, "l'épreuve porte sur les huit parties")
ordre_p = [P8.index(q_["partie"]) for q_ in EXO["questions"]]
V.ok(len(EXO["questions"]) == 8 and ordre_p == list(range(8)), f"l'épreuve a 8 questions, une par partie, dans l'ordre du cours {ordre_p}")
V.ok([q_["niveau"][0] for q_ in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] == 25 and EXO.get("contexte_figure") == "x_contexte", "épreuve : 25 min, figure de contexte")
V.ok("{" not in EXO["titre"] and "$" not in EXO["titre"], "titre de l'épreuve en texte simple")
V.ok(not [q_["id"] for q_ in V.QUESTIONS if "$" in q_["theme"]], "thèmes en texte simple")
vfs = [q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf"]
V.ok(vfs.count(True) == 2 and vfs.count(False) == 2, f"vrai-faux : 2 vrais et 2 faux ({vfs})")
tout_quiz = " ".join(str(v_) for q_ in V.QUESTIONS for v_ in q_.values()) + EXO["contexte"] + EXO["titre"] + EXO["intro"] + \
    " ".join(bl["titre"] + bl["intro"] for bl in QZ)
V.ok("brevet" not in tout_quiz.lower(), "jamais « brevet » avant la 3e")
V.ok(BS + "frac" not in tout_quiz, "aucune \\frac")
V.ok(not [q_["id"] for q_ in V.QUESTIONS if q_["type"] == "saisie" and q_.get("nature") != "nombre"], "saisies : nature « nombre »")

# --- données absentes des sources
enonces = " ".join(q_["enonce"] + " " + " ".join(q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", []) + q_.get("etapes", []))
                   for q_ in V.QUESTIONS) + " " + EXO["contexte"]


def dans(d_, texte):
    return re.search(r"\b%s\b" % re.escape(d_.lower()), texte.lower()) is not None


DONNEES = ["Lina", "Jade", "Malo", "Rayan", "Arthur", "Chloé", "Léna", "Iris", "Manon", "Adam", "Zoé", "phare", "kermesse", "moulin",
           "cuillère", "trombone", "bouchon", "bille", "ficelle", "paille", "aluminium", "acier"]
absentes = [d for d in DONNEES if not dans(d, enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if dans(d, tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = ["Sarah", "Tom", "ventilateur", "hélice", "lampe de poche", "règle en plastique", "gomme", "clé en fer", "pièce de monnaie"]
V.ok(all(dans(d, tout) for d in deja), f"exemples et contextes des sources relevés {[d for d in deja if not dans(d, tout)]}")
V.ok(not [d for d in deja if dans(d, enonces)], f"aucun des {len(deja)} contextes des sources n'est repris (ventilateur, lampe de poche, objets testés…)")

# ================================================================ égalités chiffrées
V.titre("Égalités chiffrées (énoncés, choix, corrigés, figures)")
textes = [(q_["id"], " ".join([q_["enonce"], q_["explication"]] + q_.get("choix", []) + q_.get("etapes", [])
                              + q_.get("gauche", []) + q_.get("droite", []))) for q_ in V.QUESTIONS]
textes += [(k_, " ".join(textes_fig(k_))) for k_ in FIG]
fausses = [(i_, m_) for i_, t_ in textes for m_, juste in egalites(t_) if not juste]
V.ok(not fausses, f"aucune égalité chiffrée fausse {fausses}")
V.ok("4{,}5" in EXO["contexte"] and "4{,}5" in FIG["x_contexte"], "pile plate de 4,5 V (valeur du cours) dans le contexte et sur le schéma")

# ================================================================ calcul des figures = calcul indépendant
V.titre("Circuits : calcul exact des figures et calcul indépendant")
paires = [(FM.M_A1, {}, FM.G_A1), (FM.M_A2, {"grillees": ("L",)}, FM.G_A2), (FM.M_B1, {}, FM.G_B1), (FM.M_B1c, {}, FM.G_B1c),
          (FM.M_B4, {}, FM.G_B4), (FM.M_X, {}, FM.G_X), (FM.M_X2, {}, FM.G_X2), (FM.M_X5, {}, FM.G_X5), (FM.M_X7, {}, FM.G_X7)]
V.ok(all(egaux(g_, absolu(courants(m_.net(), **kw))) for m_, kw, g_ in paires),
     f"{len(paires)} états de circuit : intensités des figures = intensités recalculées (potentiels des nœuds)")
V.ok(egaux(FM.E_A5, courants(FM.M_A5.net())) and egaux(FM.E_A5r, courants(FM.M_A5r.net())), "a5 : intensités signées avant / après (pile retournée)")
sens_ok = all(dir_au_point(m_, (x_, y_)) == s_ for m_, nom_ in ((FM.M_A4, "a4_corrige"), (FM.M_B5, "b5_corrige"), (FM.M_X, "x4_corrige"),
                                                                 (FM.M_X, "x8_corrige"))
              for x_, y_, s_ in fleches_dessinees(nom_))
V.ok(sens_ok, "corrigés a4, b5, x4, x8 : chaque flèche dessinée suit le sens recalculé (borne + → borne −)")

# ================================================================ quiz 1
V.titre("Quiz 1 : éléments, boucle, schéma, sens du courant")
q = Q["a1"]
recepteurs = sorted(e_[0] for e_ in FM.M_A1.net() if e_[0] in ("L", "M", "R", "D"))
V.ok(recepteurs == ["L", "M"] and all(v_ > 0 for v_ in courants(FM.M_A1.net()).values()), "a1 : deux récepteurs (lampe, moteur), alimentés")
V.cle(q, [c_ == "La lampe et le moteur" for c_ in q["choix"]])
V.ok(lampes_dessinees("a1_enonce") == (0, 0) and lampes_dessinees("a1_corrige") == eclats(courants(FM.M_A1.net())) == (0, 1),
     "a1 : énoncé éteint ; corrigé : lampe (en série avec le moteur) dessinée avec un éclat faible, comme le calcul")
q = Q["a2"]
c2 = courants(FM.M_A2.net(), ("L",))
V.vf(q, abs(c2["M"]) > 1e-9)
V.ok(abs(c2["M"]) < 1e-9 and lampes_dessinees("a2_corrige") == (0, 0), "a2 : lampe grillée : le moteur s'arrête")
q = Q["a3"]
pile3 = next((a_, b_) for a_, b_, k_, n_ in FM.M_A3.segs if k_ == "pile")
V.ok(pile3[1][1] < pile3[0][1], "a3 : la borne + (trait long et fin) de la pile de Malo est en bas")
V.cle(q, [c_.startswith("C’est la borne du côté du trait long et fin") for c_ in q["choix"]])
V.ok("{$+$}" not in FIG["a3_enonce"] and "{$-$}" not in FIG["a3_enonce"] and "{$+$}" in FIG["a3_corrige"],
     "a3 : énoncé sans signes ; corrigé avec signes")
V.ok("en bas" in q["explication"] and "celle du bas" in q["explication"], "a3 : le corrigé précise que la borne + est en bas")
q = Q["a4"]
fl4 = fleches_dessinees("a4_enonce")
justes4 = [i_ + 1 for i_, (x_, y_, s_) in enumerate(fl4) if dir_au_point(FM.M_A4, (x_, y_)) == s_]
V.ok(len(fl4) == 6 and justes4 == FM.A4_JUSTES, f"a4 : six flèches, justes recalculées : {justes4}")
V.saisies(q, len(justes4))
V.ok("flèches 1, 3 et 5" in q["explication"] and justes4 == [1, 3, 5], "a4 : le corrigé nomme les flèches justes")
V.ok(str(len(fl4)) in q["refusees"], "a4 : le piège « toutes les flèches » est refusé")
q = Q["a5"]
e5, e5r = courants(FM.M_A5.net()), courants(FM.M_A5r.net())
aff5 = [all(e5[k_] * e5r[k_] < 0 for k_ in e5),
        abs(abs(e5["L"]) - abs(e5r["L"])) < 1e-9 and abs(e5r["L"]) > 0,
        abs(e5r["L"]) < 1e-9,
        False,                                   # la convention ne change jamais (borne + → borne −)
        e5["M"] * e5r["M"] < 0]
V.cle(q, aff5)
V.ok("arc" in FIG["a5_corrige"] and lampes_dessinees("a5_corrige") == (0, 2), "a5 : corrigé : rotations opposées, deux lampes au même éclat")

# ================================================================ quiz 2
V.titre("Quiz 2 : DEL, conducteurs, court-circuit, erreurs")
q = Q["b1"]
c1, c1c = courants(FM.M_B1.net()), courants(FM.M_B1c.net())
V.ok(abs(c1["D"]) < 1e-9 and c1c["D"] > 0, "b1 : DEL de Chloé bloquante (aucun courant) ; retournée, elle conduit")
V.ok(dir_au_point(FM.M_B1, (3.0, 1.6)) == "b", "b1 : le courant arrive par le haut de la DEL et descend")
V.ok("arrive par le haut de la DEL" in q["explication"], "b1 : le corrigé décrit le bon trajet")
V.cle(q, [c_.startswith("La DEL est branchée dans son sens bloquant") for c_ in q["choix"]])
V.ok(FIG["b1_enonce"].count(DEL_ON) == 0 and FIG["b1_corrige"].count(DEL_ON) == 1, "b1 : DEL éteinte (énoncé), retournée allumée (corrigé)")
q = Q["b2"]
V.vf(q, True)
V.ok(lampes_dessinees("b2_enonce") == (0, 0) and lampes_dessinees("b2_corrige") == (1, 0), "b2 : corrigé : la lampe s'allume (acier = métal)")
q = Q["b3"]
cond = {"métal": True, "graphite": True, "plastique": False, "verre": False}
V.ok(all(cond[m_] == c_ for _, m_, c_ in FM.B3_OBJ) and [o_[0] for o_ in FM.B3_OBJ] == [g_.split(" ", 1)[1] for g_ in q["gauche"]],
     "b3 : objets du tableau = objets de la question, matière et conclusion cohérentes")
V.ok([d_.startswith("Conducteur") for d_ in q["droite"]] == [c_ for *_, c_ in FM.B3_OBJ] and
     all(m_ in d_ for (_, m_, _), d_ in zip(FM.B3_OBJ, q["droite"])), "b3 : chaque conclusion nomme la matière de son objet")
q = Q["b4"]
c4 = courants(FM.M_B4.net())
allum4 = sum(1 for k_ in ("L1", "L2", "L3") if abs(c4[k_]) > 1e-9)
V.ok(allum4 == 1 == FM.B4_ALLUMEES and abs(c4["L1"] - 1) < 1e-9, f"b4 : {allum4} lampe allumée (L1, éclat normal : elle brille davantage)")
V.saisies(q, allum4)
V.ok(lampes_dessinees("b4_corrige") == (1, 0) and lampes_dessinees("b4_enonce") == (0, 0), "b4 : corrigé : L1 seule allumée")
V.ok(courants(FM.M_B4.net()) != "court-circuit", "b4 : la pile n'est pas court-circuitée (L1 reste dans la boucle)")
q = Q["b5"]
n5 = FM.M_B5.net()
c5 = courants(n5)
fl5 = fleches_dessinees("b5_enonce")
aff = [c5["D"] > 0,
       all(dir_au_point(FM.M_B5, (x_, y_)) == s_ for x_, y_, s_ in fl5),
       not any(k_ == "R" for k_, *_ in n5),
       abs(c5["D"]) < 1e-9,
       True]                                     # symbole de la pile : trait court et épais = borne −
V.ok(len(fl5) == 2 and not aff[1], "b5 : les deux flèches de Manon sont à l'envers")
V.cle(q, aff)
V.ok(FIG["b5_enonce"].count(DEL_ON) == 0, "b5 : énoncé : DEL dessinée éteinte")

# ================================================================ épreuve
V.titre("Épreuve : le moulin de la kermesse")
nx = FM.M_X.net()
cx = courants(nx)
V.ok(all(abs(v_ - 0.5) < 1e-9 for v_ in cx.values()) and lampes_dessinees("x_contexte") == (0, 0), "moulin : boucle unique, lampe et moteur alimentés ; contexte éteint")
V.cle(EQ["x1"], [c_.startswith("C’est le générateur") for c_ in EQ["x1"]["choix"]])
cx2 = courants(nx, (), ("K",))
V.vf(EQ["x2"], all(abs(v_) < 1e-9 for v_ in cx2.values()))
V.ok(lampes_dessinees("x2_corrige") == (0, 0), "x2 : corrigé : tout éteint")
V.cle(EQ["x3"], [c_.startswith("L’ordre dans lequel") for c_ in EQ["x3"]["choix"]])
traverses = []
for a_, b_ in sens_parcours(FM.M_X):
    for a2, b2, k_, n_ in FM.M_X.segs:
        if n_ and k_ != "pile" and {(round(a2[0], 3), round(a2[1], 3)), (round(b2[0], 3), round(b2[1], 3))} == {a_, b_}:
            traverses.append(n_)
noms = {"K": "L’interrupteur $K$.", "L": "La lampe.", "M": "Le moteur."}
V.ok(EQ["x4"]["etapes"] == [noms[n_] for n_ in traverses] + ["La borne $-$ de la pile."] and traverses == FM.X_ORDRE,
     f"x4 : ordre recalculé depuis la borne + : {traverses}, puis la borne −")
cx5 = courants(FM.M_X5.net())
V.ok(cx5["D"] > 0 and any(k_ == "R" for k_, *_ in FM.M_X5.net()) and FIG["x5_corrige"].count(DEL_ON) == 1,
     "x5 : corrigé : DEL dans son sens passant, avec résistance, allumée")
V.cle(EQ["x5"], [c_.startswith("Dans son sens passant, avec une résistance") for c_ in EQ["x5"]["choix"]])
conducteurs = {"ficelle": False, "trombone en acier": True, "paille en plastique": False, "papier d’aluminium": True, "mine de crayon à papier": True}
V.ok(dict(FM.X6_OBJ) == conducteurs, "x6 : tableau du corrigé = conducteurs du cours (métaux, graphite)")
V.cle(EQ["x6"], [conducteurs[o_] for o_ in ("ficelle", "trombone en acier", "paille en plastique", "papier d’aluminium", "mine de crayon à papier")])
cx7 = courants(FM.M_X7.net())
V.ok(abs(cx7["L"]) < 1e-9 and abs(cx7["M"]) > abs(cx["M"]) + 1e-9, f"x7 : lampe court-circuitée éteinte ; moteur {abs(cx['M']):.2f} → {abs(cx7['M']):.2f} : il tourne plus vite")
V.cle(EQ["x7"], [c_ == "La lampe s’éteint et les ailes tournent plus vite" for c_ in EQ["x7"]["choix"]])
V.ok(lampes_dessinees("x7_corrige") == (0, 0) and "arc" in FIG["x7_corrige"], "x7 : corrigé : lampe éteinte, rotation du moteur")
V.vf(EQ["x8"], False)
V.ok(lampes_dessinees("x1_corrige") == eclats(cx) == (0, 1) and lampes_dessinees("x4_corrige") == (0, 1),
     "épreuve : éclats dessinés conformes au calcul (lampe en série avec le moteur : éclat faible)")

# ================================================================ figures
V.titre("Figures")
ENONCES = {f"{k_}_enonce" for k_ in ("a1", "a2", "a3", "a4", "a5", "b1", "b2", "b3", "b4", "b5")}
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte"] + list(ENONCES)),
     f"{len(FIG)} figures : un corrigé par question, {len(ENONCES)} figures d'énoncé et le contexte")
V.ok({q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")} == ENONCES, "figures d'énoncé : a1 à a5 et b1 à b5")
V.ok(all("otGreen" not in FIG[k_] and "legV" not in FIG[k_] and "green" not in FIG[k_] for k_ in ENONCES | {"x_contexte"}),
     "énoncés et contexte : aucun trait ni texte vert")
V.ok(all("yellow" not in FIG[k_] for k_ in ENONCES | {"x_contexte"}), "énoncés et contexte : aucune lampe ni DEL allumée")
V.ok(all("otGreenDark" in FIG[f"{q_['id']}_corrige"] for q_ in V.QUESTIONS), "corrigés : réponses en vert foncé")

V.fin()
