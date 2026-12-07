# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Circuits en série et en dérivation » (physique-chimie 5e, notion 560).

Les schémas gardent leur relevé de dipôles (figures.Montage) : boucles comptées par recherche de tous les chemins de la
borne + à la borne − ; nœuds comptés (points où se rejoignent au moins trois fils) ; intensités recalculées ici par une
méthode indépendante (potentiels des nœuds, résolution numérique) et comparées au calcul exact des figures ; éclats
dessinés conformes au calcul ; chaque affirmation des questions à cocher évaluée sur le circuit. Toutes les égalités
chiffrées sont recalculées. Données absentes du cours, des exercices et de la fiche ; aucun objet nommé A à D dans une
question à boutons lettrés ; jamais « brevet » avant la 3e.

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
def _fusion(net, ouverts=(), avec_k=True):
    par = {}

    def f(x):
        while par.setdefault(x, x) != x:
            x = par[x]
        return x

    for k, a, b, nom, ferme in net:
        f(a), f(b)
        if k == "fil" or (avec_k and k == "K" and ferme and nom not in ouverts):
            ra, rb = f(a), f(b)
            if ra != rb:
                par[ra] = rb
    return f


def courants(net, grillees=(), ouverts=()):
    """Potentiels des nœuds (récepteurs identiques de résistance 1, pile de tension 1) : intensité de chaque récepteur."""
    f = _fusion(net, ouverts)
    pp, pm = next((f(a), f(b)) for k, a, b, nom, _ in net if k == "pile")
    R = [(nom, f(a), f(b)) for k, a, b, nom, _ in net if k in ("L", "M") and nom not in grillees]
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
    out = {nom: abs(pot[a] - pot[b]) for nom, a, b in R}
    out.update({g_: 0.0 for g_ in grillees})
    return out


def chemins(net, grillees=(), ouverts=()):
    """Tous les chemins simples de la borne + à la borne − (ensembles des dipôles traversés) : ce sont les boucles."""
    f = _fusion(net, ouverts, avec_k=False)
    pp, pm = next((f(a), f(b)) for k, a, b, nom, _ in net if k == "pile")
    aretes = [(nom, f(a), f(b)) for k, a, b, nom, ferme in net
              if (k in ("L", "M") and nom not in grillees) or (k == "K" and ferme and nom not in ouverts)]
    res = []

    def dfs(x, vus, pris):
        if x == pm:
            res.append(frozenset(pris))
            return
        for nom, a, b in aretes:
            if nom in pris:
                continue
            for u, v in ((a, b), (b, a)):
                if u == x and v not in vus:
                    dfs(v, vus | {v}, pris | {nom})

    dfs(pp, {pp}, frozenset())
    return res


def egaux(c1, c2):
    return set(c1) == set(c2) and all(abs(float(c2[k_]) - float(c1[k_])) < 1e-9 for k_ in c1)


def degres(m):
    d = {}
    for a, b, k, nom, _ in m.segs:
        if k != "coupure":
            for p in (a, b):
                p = (round(p[0], 3), round(p[1], 3))
                d[p] = d.get(p, 0) + 1
    return d


def allumees(nom):
    return FIG[nom].count("fill=yellow!55]"), FIG[nom].count("fill=yellow!22]")


def eclats(c):
    n_ = sum(1 for k_, i_ in c.items() if k_.startswith("L") and abs(i_ - 1) < 1e-9)
    f_ = sum(1 for k_, i_ in c.items() if k_.startswith("L") and 1e-9 < i_ < 1 - 1e-9)
    return n_, f_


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
cours = (dossier / "cours_562.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_500.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI", "VII")
P7 = V.QUIZ["parties"]
V.ok(len(P7) == 7 and all(f"## {r_}. {p_}" in cours for r_, p_ in zip(romains, P7)) and "## VIII." not in cours,
     "parties = titres du cours (I à VII)")
QZ = V.QUIZ["quiz"][:2]
V.ok(len(V.QUIZ["quiz"]) == 3 and [bl["parties"] for bl in QZ] == [P7[0:3], P7[3:7]],
     "5e : 2 quiz de cours (3 + 4 parties) puis l'épreuve")
V.ok([bl["duree"] for bl in QZ] == [6, 6], "durées : 6 min par quiz")
for bl in QZ:
    V.ok([q_["niveau"][0] for q_ in bl["questions"]] == list("DDEEA"), f"« {bl['titre']} » : niveaux D, D, E, E, A")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == P7, "l'épreuve porte sur les sept parties")
ordre_p = [P7.index(q_["partie"]) for q_ in EXO["questions"]]
V.ok(len(EXO["questions"]) == 8 and set(ordre_p) == set(range(7)) and ordre_p == sorted(ordre_p),
     f"l'épreuve a 8 questions qui suivent l'ordre du cours et couvrent les sept parties {ordre_p}")
V.ok([q_["niveau"][0] for q_ in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["duree"] == 25 and EXO.get("contexte_figure") == "x_contexte", "épreuve : 25 min, figure de contexte")
V.ok("{" not in EXO["titre"] and "$" not in EXO["titre"], "titre de l'épreuve en texte simple")
V.ok(not [q_["id"] for q_ in V.QUESTIONS if "$" in q_["theme"]], "thèmes en texte simple")
vfs = [q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf"]
V.ok(vfs.count(True) == 2 and vfs.count(False) == 2, f"vrai-faux : 2 vrais et 2 faux ({vfs})")
tout_quiz = " ".join(str(v_) for q_ in V.QUESTIONS for v_ in q_.values()) + EXO["contexte"] + EXO["titre"] + EXO["intro"] + \
    " ".join(bl["titre"] + bl["intro"] for bl in QZ)
V.ok("brevet" not in tout_quiz.lower(), "jamais « brevet » avant la 3e")
V.ok(BS + "frac" not in tout_quiz, "fractions écrites avec \\dfrac (aucune \\frac)")
V.ok(not [q_["id"] for q_ in V.QUESTIONS if q_["type"] == "saisie" and q_.get("nature") != "nombre"], "saisies : nature « nombre »")

# --- données absentes des sources
enonces = " ".join(q_["enonce"] + " " + " ".join(q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", []) + q_.get("etapes", []))
                   for q_ in V.QUESTIONS) + " " + EXO["contexte"]


def dans(d_, texte):
    return re.search(r"\b%s\b" % re.escape(d_.lower()), texte.lower()) is not None


DONNEES = ["Timéo", "Inès", "Clara", "Lucas", "Maëlys", "Hugo", "Rose", "Arthur", "Mehdi", "Nolan", "Elsa", "Malik", "robot",
           "poupée", "marionnettes", "foraine", "manège", "chamboule-tout", "machine à laver", "four", "couloir", "armoire électrique"]
absentes = [d for d in DONNEES if not dans(d, enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if dans(d, tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = ["Léo", "guirlande", "réfrigérateur", "télévision", "phares", "multiprises", "mystère", "Noël"]
V.ok(all(dans(d, tout) for d in deja), f"exemples et contextes des sources relevés {[d for d in deja if not dans(d, tout)]}")
V.ok(not [d for d in deja if dans(d, enonces)], f"aucun des {len(deja)} contextes des sources n'est repris (guirlande, jouet de Léo, boîtes mystère…)")

# ================================================================ égalités chiffrées
V.titre("Égalités chiffrées (énoncés, choix, corrigés, figures)")
textes = [(q_["id"], " ".join([q_["enonce"], q_["explication"]] + q_.get("choix", []) + q_.get("etapes", [])
                              + q_.get("gauche", []) + q_.get("droite", []))) for q_ in V.QUESTIONS]
textes += [(k_, " ".join(textes_fig(k_))) for k_ in FIG]
vues = [(i_, m_) for i_, t_ in textes for m_, juste in egalites(t_)]
fausses = [(i_, m_) for i_, t_ in textes for m_, juste in egalites(t_) if not juste]
V.ok(len(vues) >= 1 and not fausses, f"{len(vues)} égalité(s) chiffrée(s) recalculée(s), aucune fausse {fausses}")

# ================================================================ calcul des figures = calcul indépendant
V.titre("Circuits : calcul exact des figures et calcul indépendant")
paires = [(FM.M_A1, (), FM.G_A1), (FM.M_A2c, (), FM.G_A2c), (FM.M_A3, (), FM.G_A3), (FM.M_A4, ("L2",), FM.G_A4),
          (FM.M_A5, (), FM.G_A5), (FM.M_A5, ("L2",), FM.G_A5_L2), (FM.M_A5, ("L1",), FM.G_A5_L1), (FM.M_B1a, (), FM.G_B1a),
          (FM.M_B1b, (), FM.G_B1b), (FM.M_B2, (), FM.G_B2), (FM.M_B2r, (), FM.G_B2r), (FM.M_B3c, (), FM.G_B3c),
          (FM.M_B5, (), FM.G_B5), (FM.M_X7s, (), FM.G_X7s), (FM.M_X7d, (), FM.G_X7d)]
paires += [(FM.X4_MONT[n_], (), FM.X4_I[n_]) for n_ in FM.X4_MONT]
V.ok(all(egaux(g_, courants(m_.net(), gr_)) for m_, gr_, g_ in paires),
     f"{len(paires)} états de circuit : intensités des figures = intensités recalculées (potentiels des nœuds)")

# ================================================================ quiz 1
V.titre("Quiz 1 : série ou dérivation, nœuds, pannes")
q = Q["a1"]
b1_ = chemins(FM.M_A1.net())
V.ok(len(b1_) == 2 and {frozenset({"L"}), frozenset({"M"})} == set(b1_), f"a1 : deux boucles, l'une par la lampe, l'autre par le moteur {b1_}")
V.cle(q, [c_.startswith("En dérivation : il y a deux boucles") for c_ in q["choix"]])
V.ok(allumees("a1_enonce") == (0, 0) and allumees("a1_corrige") == eclats(courants(FM.M_A1.net())) == (1, 0),
     "a1 : énoncé éteint ; corrigé : la lampe brille normalement")
q = Q["a2"]
V.ok(len(chemins(FM.M_A2.net())) == 1 and all(i_ < 1e-9 for i_ in courants(FM.M_A2c.net()).values()),
     "a2 : une seule boucle ; fil débranché : lampe et moteur arrêtés")
V.vf(q, len(chemins(FM.M_A2.net())) == 1 and not chemins(FM.M_A2c.net()))
q = Q["a3"]
d3 = degres(FM.M_A3)
noeuds3 = [p_ for p_, d_ in d3.items() if d_ >= 3]
coins3 = [p_ for p_, d_ in d3.items() if d_ == 2 and p_ in {(0.0, 0.0), (0.0, 1.8), (4.8, 0.0), (4.8, 1.8)}]
V.ok(len(noeuds3) == 4 and len(coins3) == 4 and sorted(noeuds3) == FM.A3_NOEUDS, f"a3 : {len(noeuds3)} nœuds (trois fils) et {len(coins3)} coins (deux fils)")
V.saisies(q, len(noeuds3))
V.ok(str(len(noeuds3) + len(coins3)) in q["refusees"], "a3 : le piège « nœuds + coins » est refusé")
V.ok("circle (0.07)" not in FIG["a3_enonce"] and FIG["a3_corrige"].count("circle (0.07)") == 4, "a3 : nœuds non marqués dans l'énoncé, marqués dans le corrigé")
q = Q["a4"]
c4 = courants(FM.M_A4.net(), ("L2",))
V.ok(len(chemins(FM.M_A4.net())) == 1 and all(i_ < 1e-9 for i_ in c4.values()), "a4 : trois lampes en série ; L2 grillée : aucune lampe allumée")
V.cle(q, [c_.startswith("Aucune") for c_ in q["choix"]])
V.ok(allumees("a4_corrige") == (0, 0), "a4 : corrigé : toutes les lampes éteintes")
q = Q["a5"]
n5 = FM.M_A5.net()
ch5 = chemins(n5)
gr = {g_: courants(n5, (g_,)) for g_ in ("L1", "L2", "L3")}
aff5 = [gr["L2"]["L1"] > 1e-9 and gr["L2"]["L3"] > 1e-9,
        all(i_ < 1e-9 for i_ in gr["L1"].values()),
        gr["L3"]["L2"] < 1e-9,
        not all("L1" in c_ for c_ in ch5),
        gr["L1"]["L2"] > 1e-9 and gr["L1"]["L3"] > 1e-9]
V.ok(len(ch5) == 2 and all("L1" in c_ for c_ in ch5), "a5 : deux boucles, toutes deux par L1 (branche principale)")
V.cle(q, aff5)
V.ok(allumees("a5_corrige") == (0, 2) and eclats(gr["L2"]) == (0, 2), "a5 : corrigé : L2 grillée, L1 et L3 brillent faiblement ; L1 grillée, tout éteint")

# ================================================================ quiz 2
V.titre("Quiz 2 : éclat, interrupteurs, maison, pièges")
q = Q["b1"]
ca, cb = courants(FM.M_B1a.net()), courants(FM.M_B1b.net())
V.ok(abs(ca["L"] - 1) < 1e-9 and abs(cb["L1"] - cb["L2"]) < 1e-9 and 0 < cb["L1"] < 1, f"b1 : lampe seule {ca['L']:.2f} ; deux en série {cb['L1']:.2f} chacune, même éclat")
V.cle(q, [c_.startswith("Plus faiblement") for c_ in q["choix"]])
V.ok(allumees("b1_enonce") == (0, 0) and allumees("b1_corrige") == (1, 2), "b1 : énoncé éteint ; corrigé : normal puis faible")
q = Q["b2"]
c2 = courants(FM.M_B2.net())
V.vf(q, any(i_ < 1 - 1e-9 for i_ in c2.values()))
V.ok(allumees("b2_enonce") == (0, 0) and allumees("b2_corrige") == (3, 0), "b2 : corrigé : les deux lampes et la lampe seule brillent normalement")
q = Q["b3"]
n3 = FM.M_B3.net()


def element_en(net, p):
    """Dipôle ou fil du relevé qui passe par le point p (repère d'une position)."""
    for k_, a, b, nom, _ in net:
        if k_ != "pile" and min(a[0], b[0]) - 1e-6 <= p[0] <= max(a[0], b[0]) + 1e-6 and min(a[1], b[1]) - 1e-6 <= p[1] <= max(a[1], b[1]) + 1e-6:
            return (k_, a, b, nom)
    return None


effets = {}
for n_, (pt_, _) in FM.B3_POS.items():
    el = element_en(n3, pt_)
    reste = [e_ for e_ in n3 if (e_[0], e_[1], e_[2], e_[3]) != el]
    c_ = courants(reste)
    effets[n_] = (c_.get("L", 0) > 1e-9, c_.get("M", 0) > 1e-9)
bonnes3 = [n_ for n_, e_ in effets.items() if e_ == (True, False)]
V.ok(bonnes3 == [3] and effets[1] == effets[4] == (False, False) and effets[2] == (False, True),
     f"b3 : interrupteur ouvert en 1 ou 4 : tout s'arrête ; en 2 : la lampe ; en 3 : le moteur seul {effets}")
V.cle(q, [c_.startswith(f"À la position {bonnes3[0]},") for c_ in q["choix"]])
V.ok(eclats(courants(FM.M_B3c.net())) == allumees("b3_corrige") == (1, 0) and courants(FM.M_B3c.net())["M"] < 1e-9,
     "b3 : corrigé : K ouvert dans la branche du moteur, la lampe reste allumée")
q = Q["b4"]
V.ok(FIG["b4_enonce"].count("circle (0.07)") == 6 and allumees("b4_enonce") == (0, 0) and allumees("b4_corrige") == (2, 0),
     "b4 : quatre branches en dérivation (six nœuds) ; énoncé éteint, corrigé : lampes normales")
V.ok(["interrupteur" in q["droite"][0], "lampe grillée est ouverte" in q["droite"][1], "En dérivation" in q["droite"][2], "branche principale" in q["droite"][3]] == [True] * 4,
     "b4 : associations : interrupteur par boucle, boucle ouverte, dérivation, branche principale")
q = Q["b5"]
n5b = FM.M_B5.net()
d5 = degres(FM.M_B5)
c5 = courants(n5b)
c5g = courants(n5b, ("L2",))
c5o = courants(n5b, (), ("K",))
aff = [d5[(3.4, 1.8)] == 2 and d5[(1.6, 1.8)] == 3,
       c5g["L1"] < 1e-9,
       abs(c5["L1"] - 1) < 1e-9 and abs(c5["L2"] - 1) < 1e-9,
       c5o["L1"] < 1e-9 and c5o["L2"] < 1e-9,
       len(chemins(n5b)) == 1]
V.cle(q, aff)
V.ok(allumees("b5_enonce") == (0, 0) and allumees("b5_corrige") == (2, 0), "b5 : corrigé : L1 et L2 normales")

# ================================================================ épreuve
V.titre("Épreuve : la maquette de la fête foraine")
nx = FM.M_X.net()
chx = chemins(nx)
V.ok(len(chx) == 3 and all("K1" in c_ for c_ in chx) and sum("K2" in c_ for c_ in chx) == 1,
     "maquette : trois boucles (L1, L2, moteur), toutes par K1 ; K2 seulement dans celle du moteur")
V.ok(allumees("x_contexte") == (0, 0) and FIG["x_contexte"].count("circle (0.07)") == 4, "contexte : lampes éteintes, quatre nœuds marqués")
V.cle(EQ["x1"], [c_.startswith("En dérivation : chacun a sa propre boucle") for c_ in EQ["x1"]["choix"]])
V.vf(EQ["x2"], all("K1" in c_ for c_ in chx))
cx3 = courants(nx, ("L2",))
V.ok(abs(cx3["L1"] - 1) < 1e-9 and abs(cx3["M"] - 1) < 1e-9, "x3 : L2 grillée : L1 normale, moteur alimenté")
V.cle(EQ["x3"], [c_ == "$L_1$ reste allumée et le manège continue de tourner" for c_ in EQ["x3"]["choix"]])
mots = {1: "Une lampe seule.", 2: "Deux lampes en série.", 3: "Trois lampes en série.", 4: "Quatre lampes en série."}
i4 = {n_: courants(m_.net())["La"] for n_, m_ in FM.X4_MONT.items()}
rang = sorted(i4, key=lambda n_: i4[n_])
V.ok(len(set(round(v_, 9) for v_ in i4.values())) == 4 and EQ["x4"]["etapes"] == [mots[n_] for n_ in rang] and rang == FM.X4_RANG,
     f"x4 : intensités {', '.join(f'{n_} lampe(s) : {i4[n_]:.3f}' for n_ in sorted(i4))} : ordre unique, du moins au plus brillant")
cx5 = courants(nx, (), ("K1",))
V.ok(all(i_ < 1e-9 for i_ in cx5.values()) and all(i_ < 1e-9 for i_ in FM.G_X5.values()), "x5 : K1 ouvert : tout s'arrête")
V.cle(EQ["x5"], [c_.startswith("Les deux lampes s’éteignent et le manège s’arrête") for c_ in EQ["x5"]["choix"]])
V.cle(EQ["x6"], [True, False, True, False, True])
V.ok(FIG["x6_corrige"].count("Kf") == 0 and "interrupteur" in FIG["x6_corrige"], "x6 : corrigé : installation avec interrupteur général")
V.ok(len(chemins(FM.M_X7s.net())) == 1 and len(chemins(FM.M_X7d.net())) == 2, "x7 : contre-exemple : lampes côte à côte en série ; à côté, deux boucles")
V.cle(EQ["x7"], [c_.startswith("La conclusion est juste") for c_ in EQ["x7"]["choix"]])
cx8 = courants(nx)
V.vf(EQ["x8"], cx8["L1"] > cx8["L2"] + 1e-9)
V.ok(allumees("x8_corrige") == (2, 0) and allumees("x1_corrige") == (2, 0) and allumees("x3_corrige") == (1, 0) and allumees("x5_corrige") == (0, 0),
     "épreuve : éclats dessinés conformes au calcul (x1, x3, x5, x8)")

# ================================================================ figures
V.titre("Figures")
ENONCES = {f"{k_}_enonce" for k_ in ("a1", "a2", "a3", "a4", "a5", "b1", "b2", "b3", "b4", "b5")}
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte"] + list(ENONCES)),
     f"{len(FIG)} figures : un corrigé par question, {len(ENONCES)} figures d'énoncé et le contexte")
V.ok({q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")} == ENONCES, "figures d'énoncé : a1 à a5 et b1 à b5")
V.ok(all("otGreen" not in FIG[k_] and "legV" not in FIG[k_] and "green" not in FIG[k_] for k_ in ENONCES | {"x_contexte"}),
     "énoncés et contexte : aucun trait ni texte vert")
V.ok(all(allumees(k_) == (0, 0) and "yellow" not in FIG[k_] for k_ in ENONCES | {"x_contexte"}), "énoncés et contexte : aucune lampe allumée")
V.ok(all("otGreenDark" in FIG[f"{q_['id']}_corrige"] for q_ in V.QUESTIONS), "corrigés : réponses en vert foncé")

V.fin()
