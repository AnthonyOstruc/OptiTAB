# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Ombres, phases de la Lune et éclipses » (physique-chimie 5e, notion 562).

Les figures gardent leurs données (D) : ombres recalculées par les rayons issus d'une source ponctuelle qui frôlent
l'objet (borne, quadrillage, lampe-carton-écran et ses variantes), direction de l'ombre opposée au Soleil, ombres
proportionnelles aux hauteurs sous les rayons parallèles du Soleil, fraction éclairée et côté éclairé de la Lune
(hémisphère nord), quart de cycle lunaire, cônes d'ombre des éclipses (observateurs dedans ou dehors, Lune dans l'ombre
de la Terre, ombre de la Lune qui manque la Terre). Toutes les égalités chiffrées sont recalculées. Données absentes du
cours, des exercices et de la fiche ; aucun objet nommé A à D dans une question à boutons lettrés ; jamais « brevet »
avant la 3e.

    python verif_quiz.py
"""
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG, FM = V.Q, V.FIG, V.FIGM
D, C = FM.D, FM._c
EXO = V.QUIZ["quiz"][2]
EQ = {q_["id"]: q_ for q_ in EXO["questions"]}
BS = chr(92)


def formules(s_):
    return re.findall(r"\$([^$]+)\$", s_)


def calc(tex):
    """Valeur d'une expression purement chiffrée (+, −, ×, ÷, parenthèses), sinon None."""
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


def ombre_ecran(xs, ys, xo, yb, yh, xe):
    """Source ponctuelle (xs, ys), objet vertical en xo de yb à yh : bas et haut de l'ombre sur l'écran en xe."""
    k_ = (xe - xs) / (xo - xs)
    return ys + (yb - ys) * k_, ys + (yh - ys) * k_


def dans_cone(cx, r, rs, xs, px, py):
    """Le point (px, py) est-il dans le cône d'ombre (ombre pure) d'un astre de rayon r centré en (cx, 0) ?"""
    X, _, (T1, _) = C.cone(cx, r, rs, xs)
    return T1[0] <= px <= X and abs(py) <= T1[1] * (X - px) / (X - T1[0]) + 1e-12, X


def dist_segment(p, a, b):
    ax, ay = b[0] - a[0], b[1] - a[1]
    t_ = max(0.0, min(1.0, ((p[0] - a[0]) * ax + (p[1] - a[1]) * ay) / (ax * ax + ay * ay)))
    return math.dist(p, (a[0] + t_ * ax, a[1] + t_ * ay))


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
cours = (dossier / "cours_564.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_502.txt").read_text(encoding="utf-8")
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
V.ok(BS + "frac" not in tout_quiz, "fractions écrites avec \\dfrac (aucune \\frac)")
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
    if re.fullmatch(r"[^\W\d_]+([ '’-][^\W\d_]+)*", d_):
        return re.search(r"\b%s\b" % re.escape(d_.lower()), texte.lower()) is not None
    dol = d_.startswith("$") and d_.endswith("$")
    return nrm(d_, dol) in nrm(texte, dol)


DONNEES = ["Maëlle", "Adam", "Jade", "Elio", "borne", "lampadaire", "plaque", "piquet", "sud-est", "carreaux", "club", "mât",
           "octobre", "observateur", "$1{,}5$", "$6$", "$13$", "$16$", "$19$"]
absentes = [d for d in DONNEES if not dans(d, enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if dans(d, tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = ["Inès", "Tom", "théâtre", "balle", "mars", "vitre", "$25$", "$60$"]
V.ok(all(dans(d, tout) for d in deja), f"exemples et contextes des sources relevés {[d for d in deja if not dans(d, tout)]}")
V.ok(not [d for d in deja if dans(d, enonces)], f"aucun des {len(deja)} contextes des sources n'est repris (balle, théâtre d'ombres, vitre…)")

# ================================================================ égalités chiffrées
V.titre("Égalités chiffrées (énoncés, choix, corrigés, figures)")
textes = [(q_["id"], " ".join([q_["enonce"], q_["explication"]] + q_.get("choix", []) + q_.get("etapes", [])
                              + q_.get("gauche", []) + q_.get("droite", []))) for q_ in V.QUESTIONS]
textes += [(k_, " ".join(textes_fig(k_))) for k_ in FIG]
vues = [(i_, m_) for i_, t_ in textes for m_, juste in egalites(t_)]
fausses = [(i_, m_) for i_, t_ in textes for m_, juste in egalites(t_) if not juste]
V.ok(len(vues) >= 6 and not fausses, f"{len(vues)} égalités chiffrées recalculées, aucune fausse {fausses}")

# ================================================================ quiz 1
V.titre("Quiz 1 : ombres")
q = Q["a1"]
(lx, ly), (xg, xd, h) = D["a1"]["lampe"], D["a1"]["borne"]
xe1 = lx + (xd - lx) * ly / (ly - h)
V.ok(abs(xe1 - FM.A1_XE) < 1e-9 and lx < xg < xd < xe1 and abs(xe1 - 4.6) < 1e-9,
     f"a1 : rayon qui frôle le coin haut de la borne : ombre portée de x = {xd} à {xe1:.2f}, du côté opposé au lampadaire")
cles1 = [("tournée vers", "éclairée"), ("opposée", "ombre propre"), ("région", "cône"), ("sol", "portée")]
V.ok(all(o_ in g_ and n_ in d_ for (o_, n_), g_, d_ in zip(cles1, q["gauche"], q["droite"])),
     "a1 : face tournée vers le lampadaire → partie éclairée, face opposée → ombre propre, région derrière → cône d'ombre, sol → ombre portée")
V.ok("ombre" not in FIG["a1_enonce"] and all(n_ in FIG["a1_corrige"] for n_ in ("éclairée", "ombre propre", "d’ombre", "ombre portée")),
     "a1 : énoncé sans les noms, corrigé avec les quatre noms")
q = Q["a2"]
V.vf(q, False)
V.ok("plaque" not in FIG["a2_enonce"] and "plaque" in FIG["a2_corrige"] and "yellow!35" in FIG["a2_corrige"],
     "a2 : énoncé avec le seul carton ; corrigé : écran éclairé derrière la plaque transparente")
q = Q["a3"]
az = D["a3"]["soleil"]
az_ombre = (az + 180) % 360
V.ok(D["a3"]["noms"][az] == "sud-est" and D["a3"]["noms"][az_ombre] == "nord-ouest", "a3 : Soleil au sud-est, ombre vers le nord-ouest (azimut + 180°)")
V.cle(q, [c_.endswith(D["a3"]["noms"][az_ombre]) for c_ in q["choix"]])
V.ok("nord-ouest" not in FIG["a3_enonce"] and "black!80" not in FIG["a3_enonce"], "a3 : énoncé sans l'ombre ni la réponse")
q = Q["a4"]
(l4x, l4y), (x4o, y4b, y4h), x4e = D["a4"]["lampe"], D["a4"]["carton"], D["a4"]["ecran"]
o4 = ombre_ecran(l4x, l4y, x4o, y4b, y4h, x4e)
V.ok(o4 == FM.A4_OMBRE == (1.0, 7.0), f"a4 : rayons frôlant le carton : ombre de la ligne {o4[0]:g} à la ligne {o4[1]:g}")
V.saisies(q, round(o4[1] - o4[0]))
V.ok(str(y4h - y4b) in q["refusees"], "a4 : piège « hauteur du carton » refusé")
V.ok("carreaux" not in FIG["a4_enonce"] and "rayon" not in FIG["a4_enonce"], "a4 : énoncé sans rayons ni mesure")
q = Q["a5"]
a5 = D["a5"]
base = dict(xs=a5["lampe"][0], ys=a5["lampe"][1], xo=a5["carton"][0], yb=a5["carton"][1], yh=a5["carton"][2], xe=a5["ecran"])


def taille5(**kw):
    p_ = dict(base)
    p_.update(kw)
    b_, h_ = ombre_ecran(**p_)
    return h_ - b_, (b_, h_)


t0, pos0 = taille5()
t_el, _ = taille5(xs=a5["eloigne"])
t_ra, _ = taille5(xo=a5["rapproche"])
_, pos_mo = taille5(ys=a5["monte"])
t_re, _ = taille5(xe=a5["recule"])
h_carton = a5["carton"][2] - a5["carton"][1]
V.ok(t_el < t0 < t_ra and t0 < t_re and pos_mo[0] < pos0[0] and pos_mo[1] < pos0[1] and t0 > h_carton,
     f"a5 : ombre {t0:.2f} ; lampe éloignée {t_el:.2f} ; carton rapproché {t_ra:.2f} ; écran reculé {t_re:.2f} ; lampe montée : ombre descendue")
V.cle(q, [t_el > t0, t_ra > t0, pos_mo == pos0, t_re > t0, t0 < h_carton])
V.ok(abs(FM.A5_TAILLES["rapproche"] - t_ra) < 1e-9 and abs(FM.A5_TAILLES["recule"] - t_re) < 1e-9, "a5 : ombres du corrigé dessinées avec ces positions")
V.ok(all(t_ in FIG["a5_corrige"] for t_ in ("rapproché", "reculé")) and "rayon" not in FIG["a5_enonce"], "a5 : énoncé sans rayons ; corrigé : deux cas qui agrandissent l'ombre")

# ================================================================ quiz 2
V.titre("Quiz 2 : phases de la Lune, éclipses, pièges")
q = Q["b1"]
V.cle(q, [True, False, False, False])
V.ok([(p_ - 180) % 360 for p_ in (225, 270, 315, 0)] == [45, 90, 135, 180] and "vue_dessus" not in FIG["b1_enonce"],
     "b1 : aspects de l'énoncé (45°, 90°, 135°, 180°) = positions 225°, 270°, 315°, 0° de la vue de dessus du corrigé")
q = Q["b2"]
th2 = D["b2"]
V.ok(0 < th2 < 180 and C.fraction_eclairee(th2) > 0.5, f"b2 : angle {th2}° : éclairée à droite (croissante), fraction {C.fraction_eclairee(th2):.2f} > 1/2 (gibbeuse)")
V.vf(q, 0 < th2 < 180 and 0.5 < C.fraction_eclairee(th2) < 1)
V.ok(not any(t_ in FIG["b2_enonce"] for t_ in ("croissante", "gibbeuse")), "b2 : énoncé sans le nom de la phase")
q = Q["b3"]
th3 = D["b3"]
fr3 = [C.fraction_eclairee(t_) for t_ in th3]
cles3 = ["croissant", "premier quartier", "gibbeuse", "pleine lune", "dernier quartier"]
V.ok(th3 == sorted(th3) and fr3[:4] == sorted(fr3[:4]) and fr3[4] < fr3[3] and sorted(D["b3_desordre"]) == th3 and D["b3_desordre"] != th3,
     f"b3 : partie éclairée {[round(f_, 2) for f_ in fr3]} : elle grandit puis diminue ; énoncé dans le désordre")
V.ok(all(k_ in e_ for k_, e_ in zip(cles3, q["etapes"])) and ("droite" in q["etapes"][0]) == (th3[0] < 180) and ("gauche" in q["etapes"][4]) == (th3[4] > 180),
     "b3 : étapes dans l'ordre d'observation ; côté éclairé : droite avant la pleine lune, gauche après")
V.ok(not any(n_ in FIG["b3_enonce"] for n_ in ("croissant", "quartier", "gibbeuse", "pleine")), "b3 : énoncé sans les noms des phases")
q = Q["b4"]
o = D["b4"]
(xs4, rs4), (xl4, rl4), (xt4, rt4) = o["Soleil"], o["Lune"], o["Terre"]
voit = {}
for n_, a_ in o["obs"].items():
    px, py = xt4 + rt4 * math.cos(math.radians(a_)), rt4 * math.sin(math.radians(a_))
    dedans, X4 = dans_cone(xl4, rl4, rs4, xs4, px, py)
    voit[n_] = dedans and math.cos(math.radians(a_)) < 0
V.ok(xt4 - rt4 < X4 < xt4 and [n_ for n_ in voit if voit[n_]] == [1],
     f"b4 : pointe du cône d'ombre de la Lune en x = {X4:.2f}, juste dans la Terre ; seul l'observateur 1 est dans l'ombre, côté jour")
V.cle(q, [voit[int(c_[-1])] for c_ in q["choix"]])
V.ok("otInk!80" not in FIG["b4_enonce"] and "otInk!80" in FIG["b4_corrige"], "b4 : cône d'ombre absent de l'énoncé, dessiné au corrigé")
q = Q["b5"]
o5 = D["b5"]
plein5, _ = C.dans_cone(o5)
milieu5 = sorted((n_ for n_ in o5 if n_ != "Soleil"), key=lambda n_: o5[n_][0])[0]
V.ok(plein5 and milieu5 == "Terre" and o5["Soleil"][0] < o5["Terre"][0] < o5["Lune"][0],
     "b5 : Terre au milieu, Lune entièrement dans le cône d'ombre de la Terre : éclipse de Lune, pleine lune")
V.cle(q, [plein5 and milieu5 == "Terre", o5["Lune"][0] > o5["Terre"][0], milieu5 == "Lune", False, milieu5 == "Terre"])
V.ok("éclipse" not in FIG["b5_enonce"] and "otInk!80" not in FIG["b5_enonce"], "b5 : énoncé sans cône d'ombre ni nom du phénomène")

# ================================================================ épreuve
V.titre("Épreuve : la soirée du club d'astronomie")
X = D["x"]
_s, (xm, hm, lm, xb, hb, lb) = FM.cour()
V.ok(abs(hm / hb - X["mat"] / X["baton"]) < 1e-9 and abs(lb / hb - X["ombre_baton"] / X["baton"]) < 1e-9 and abs(lm / hm - lb / hb) < 1e-9,
     "contexte : hauteurs à l'échelle ; ombres du mât et du bâton dans le même rapport (rayons parallèles)")
V.ok("ombre du mât : ?" in FIG["x_contexte"] and "$9$" not in FIG["x_contexte"], "contexte : longueur de l'ombre du mât non écrite")
q = EQ["x1"]
V.cle(q, [c_ == "Son ombre portée" for c_ in q["choix"]])
q = EQ["x2"]
l13, l16 = X["mat"] / math.tan(math.radians(D["x2"]["13 h"])), X["mat"] / math.tan(math.radians(D["x2"]["16 h"]))
V.ok(D["x2"]["16 h"] < D["x2"]["13 h"] and l13 < l16 and FM.L13 < FM.L16 and C.fr(l13, 1) == "4{,}2" and C.fr(l16, 1) == "10{,}4"
     and "$4{,}2$" in q["explication"] and "$10{,}4$" in q["explication"],
     f"x2 : Soleil à {D['x2']['13 h']}° puis {D['x2']['16 h']}° : ombre de {l13:.2f} m puis {l16:.2f} m")
V.vf(q, l16 > l13)
q = EQ["x3"]
o3 = Fr(X["mat"]) * Fr(str(X["ombre_baton"])) / Fr(X["baton"])
V.saisies(q, int(o3))
V.ok(o3 == 9 and all(t_ in q["refusees"] for t_ in ("7,5", "4", "1,5")), "x3 : 6 × 1,5 = 9 m ; pièges 6 + 1,5, 6 ÷ 1,5 et 1,5 refusés")
q = EQ["x4"]
V.ok(X["phase"] == 90 and abs(C.fraction_eclairee(X["phase"]) - 0.5) < 1e-12 and abs(FM.J_PLEINE - 19.375) < 1e-9,
     f"x4 : premier quartier le {X['jour']} ; pleine lune un quart de cycle plus tard : {X['jour']} + 29,5 ÷ 4 = {FM.J_PLEINE}")
V.cle(q, [int(re.search(r"\$(\d+)\$", c_).group(1)) == round(FM.J_PLEINE) and c_.startswith("Vers") for c_ in q["choix"]])
q = EQ["x5"]
V.vf(q, X["phase"] == 180)
q = EQ["x6"]
o6 = D["x6"]
plein6, _ = C.dans_cone(o6)
V.ok(plein6 and o6["Soleil"][0] < o6["Terre"][0] < o6["Lune"][0], "x6 : Lune entièrement dans le cône d'ombre de la Terre")
V.cle(q, [True, False, False, False])
q = EQ["x7"]
o7 = D["x7"]
(xs7, rs7), (xl7, rl7), (xt7, rt7) = o7["Soleil"], o7["Lune"], o7["Terre"]
X7, _, _ = C.cone(xl7, rl7, rs7, xs7)
d7 = math.hypot(xl7, FM.X7_HAUT)
a7 = math.atan2(FM.X7_HAUT, xl7)
X7b, _, (T1b, T2b) = C.cone(d7, rl7, rs7, 0.0)
rot = lambda p_: (p_[0] * math.cos(a7) - p_[1] * math.sin(a7), p_[0] * math.sin(a7) + p_[1] * math.cos(a7))  # noqa: E731
pointe = rot((X7b, 0.0))
marge = min(dist_segment((xt7, 0.0), rot(T2b), pointe), dist_segment((xt7, 0.0), rot(T1b), pointe))
V.ok(xt7 - rt7 < X7 < xt7 and marge > rt7,
     f"x7 : alignée, la pointe du cône de la Lune (x = {X7:.2f}) entre à peine dans la Terre ; au-dessus de l'alignement, son ombre passe à {marge - rt7:.2f} au-dessus")
V.cle(q, [False, xs7 < xl7 < xt7, X7 - (xt7 - rt7) < rt7, marge > rt7, False])
q = EQ["x8"]
V.cle(q, [True, False, False, False])

# ================================================================ figures
V.titre("Figures")
ENONCES = {f"{k_}_enonce" for k_ in ("a1", "a2", "a3", "a4", "a5", "b1", "b2", "b3", "b4", "b5")}
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte"] + list(ENONCES)),
     f"{len(FIG)} figures : un corrigé par question, {len(ENONCES)} figures d'énoncé et le contexte")
V.ok({q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")} == ENONCES, "figures d'énoncé : a1 à a5 et b1 à b5")
V.ok(all("otGreen" not in FIG[k_] and "legV" not in FIG[k_] and "flV" not in FIG[k_] for k_ in ENONCES | {"x_contexte"}),
     "énoncés et contexte : aucun trait ni texte vert")
V.ok(all("otGreenDark" in FIG[f"{q_['id']}_corrige"] for q_ in V.QUESTIONS), "corrigés : réponses en vert foncé")

V.fin()
