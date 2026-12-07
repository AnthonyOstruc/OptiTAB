# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Sources de lumière et propagation » (physique-chimie 5e, notion 561).

Les figures gardent leurs données (D) : tache de lumière sur le mur calculée par l'alignement lampe-trou ; campeurs qui
voient le feu calculés par intersection exacte segment-rectangle (centre et bords des flammes) ; rayons tracés de la
source vers l'objet puis vers l'œil ; faisceau du vidéoprojecteur divergent ; rayons du Soleil presque parallèles à
l'arrivée. Toutes les égalités chiffrées sont recalculées. Données absentes du cours, des exercices et de la fiche ;
aucun objet nommé A à D dans une question à boutons lettrés ; jamais « brevet » avant la 3e.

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
D = FM.D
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


def rayons(nom):
    """Rayons fléchés de la figure : [((x1, y1), (x2, y2))] dans l'ordre du dessin."""
    return [((float(a), float(b)), (float(c), float(d))) for a, b, c, d in
            re.findall(r"\\draw\[rayon\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\);", FIG[nom])]


def coupe_rect(p, q, rect):
    """Le segment pq traverse-t-il le rectangle (x0, x1, y0, y1) ? (Liang-Barsky, exact)"""
    x0, x1, y0, y1 = rect
    t0, t1 = 0.0, 1.0
    dx, dy = q[0] - p[0], q[1] - p[1]
    for pk, qk in ((-dx, p[0] - x0), (dx, x1 - p[0]), (-dy, p[1] - y0), (dy, y1 - p[1])):
        if pk == 0:
            if qk < 0:
                return False
        else:
            r_ = qk / pk
            if pk < 0:
                t0 = max(t0, r_)
            else:
                t1 = min(t1, r_)
    return t0 <= t1


def dist_seg_rect(p, q, rect, n=4000):
    x0, x1, y0, y1 = rect
    best = 1e9
    for k in range(n + 1):
        xx, yy = p[0] + (q[0] - p[0]) * k / n, p[1] + (q[1] - p[1]) * k / n
        ddx, ddy = max(x0 - xx, 0, xx - x1), max(y0 - yy, 0, yy - y1)
        best = min(best, math.hypot(ddx, ddy))
    return best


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
cours = (dossier / "cours_563.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_501.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI")
P6 = V.QUIZ["parties"]
V.ok(len(P6) == 6 and all(f"## {r_}. {p_}" in cours for r_, p_ in zip(romains, P6)) and "## VII." not in cours,
     "parties = titres du cours (I à VI)")
QZ = V.QUIZ["quiz"][:2]
V.ok(len(V.QUIZ["quiz"]) == 3 and [bl["parties"] for bl in QZ] == [P6[0:3], P6[3:6]],
     "5e : 2 quiz de cours (3 + 3 parties) puis l'épreuve")
V.ok([bl["duree"] for bl in QZ] == [6, 6], "durées : 6 min par quiz")
for bl in QZ:
    V.ok([q_["niveau"][0] for q_ in bl["questions"]] == list("DDEEA"), f"« {bl['titre']} » : niveaux D, D, E, E, A")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
V.ok(EXO["parties"] == P6, "l'épreuve porte sur les six parties")
ordre_p = [P6.index(q_["partie"]) for q_ in EXO["questions"]]
V.ok(len(EXO["questions"]) == 8 and set(ordre_p) == set(range(6)) and ordre_p == sorted(ordre_p),
     f"l'épreuve a 8 questions qui suivent l'ordre du cours et couvrent les six parties {ordre_p}")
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


DONNEES = ["Lou", "Ilan", "Zoé", "Kenza", "Romane", "Léna", "Mathis", "Malo", "Nina", "Bilal", "Côme", "Lisa", "guirlande", "Jupiter",
           "horloge", "plafonnier", "aquarium", "vidéoprojecteur", "abat-jour", "sulfurisé", "camping", "camping-car", "pancarte",
           "tente", "frontale"]
absentes = [d for d in DONNEES if not dans(d, enonces)]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if dans(d, tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = ["Lina", "Sacha", "Marie", "Tom", "Vénus", "bougie", "chat", "encens", "sarbacane"]
V.ok(all(dans(d, tout) for d in deja), f"exemples et contextes des sources relevés {[d for d in deja if not dans(d, tout)]}")
V.ok(not [d for d in deja if dans(d, enonces)], f"aucun des {len(deja)} contextes des sources n'est repris (Vénus, bougie, trois cartons…)")

# ================================================================ égalités chiffrées
V.titre("Égalités chiffrées (énoncés, choix, corrigés, figures)")
textes = [(q_["id"], " ".join([q_["enonce"], q_["explication"]] + q_.get("choix", []) + q_.get("etapes", [])
                              + q_.get("gauche", []) + q_.get("droite", []))) for q_ in V.QUESTIONS]
textes += [(k_, " ".join(textes_fig(k_))) for k_ in FIG]
vues = [(i_, m_) for i_, t_ in textes for m_, juste in egalites(t_)]
fausses = [(i_, m_) for i_, t_ in textes for m_, juste in egalites(t_) if not juste]
V.ok(len(vues) >= 1 and not fausses, f"{len(vues)} égalité(s) chiffrée(s) recalculée(s), aucune fausse {fausses}")

# ================================================================ quiz 1
V.titre("Quiz 1 : sources, voir un objet, ligne droite")
q = Q["a1"]
V.cle(q, [c_.startswith("La guirlande") for c_ in q["choix"]])
V.ok("source" not in FIG["a1_enonce"] and "otOrange" in FIG["a1_enonce"] and "otOrange" not in FM.vase(0, 0) + FM.miroir(0, 0, 1, 1),
     "a1 : seule la guirlande est dessinée allumée ; énoncé sans la réponse")
q = Q["a2"]
V.vf(q, False)
V.ok(not rayons("a2_enonce") and "otOrange!85" not in FIG["a2_enonce"], "a2 : Jupiter dessinée sans rayons dans l'énoncé (pas de réponse suggérée)")
r2 = rayons("a2_corrige")
V.ok(len(r2) == 2 and r2[0][0][0] < r2[0][1][0] and math.dist(r2[0][1], r2[1][0]) < 0.8,
     "a2 : corrigé : rayon du Soleil vers Jupiter, puis de Jupiter vers la Terre")
q = Q["a3"]
cles3 = ["plafonnier", "arrive sur l’horloge", "renvoie", "œil"]
V.ok(all(k_ in e_ for k_, e_ in zip(cles3, q["etapes"])), "a3 : plafonnier, puis horloge éclairée, puis lumière renvoyée, puis œil")
r3 = rayons("a3_corrige")
V.ok(len(r3) == 2 and r3[0][0][0] < 1.6 < 2.9 < r3[0][1][0] < 3.4 and r3[1][0][0] > 3.4 and r3[1][1][0] > 5.0,
     "a3 : rayons orientés plafonnier → horloge → œil de Zoé")
V.ok(not rayons("a3_enonce"), "a3 : énoncé sans rayons")
q = Q["a4"]
a4 = D["a4"]
(lx, ly), (tx, ty), xm = a4["lampe"], a4["trou"], a4["mur"]
yt = Fr(ly) + Fr(ty - ly, tx - lx) * (xm - lx)
V.ok(yt == 2 == FM.A4_TACHE and 0 <= yt <= a4["h"], f"a4 : alignement lampe-trou : tache à la hauteur {yt} sur le mur")
V.saisies(q, int(yt))
V.ok(str(ty) in q["refusees"] and str(ly) in q["refusees"], "a4 : pièges « hauteur du trou » et « hauteur de la lampe » refusés")
V.ok(not rayons("a4_enonce") and "yellow!80!orange" not in FIG["a4_enonce"], "a4 : énoncé sans rayon ni tache")
q = Q["a5"]
V.cle(q, [True, False, False, True, False])
V.ok("(6.2,1.0) circle" in FIG["a5_enonce"] and rayons("a5_corrige")[0][0][1] == rayons("a5_corrige")[0][1][1] == 1.0
     and "\\draw[rayon]" not in FIG["a5_enonce"],
     "a5 : laser, trajet et point rouge à la même hauteur (faisceau perpendiculaire aux parois, non dévié) ; énoncé sans faisceau")

# ================================================================ quiz 2
V.titre("Quiz 2 : rayons, faisceaux, matériaux, pièges")
q = Q["b1"]
r1 = rayons("b1_corrige")
haut_img = max(p_[1][1] for p_ in r1) - min(p_[1][1] for p_ in r1)
V.ok(len(r1) == 3 and len({p_[0] for p_ in r1}) == 1 and haut_img > 10 * 0.16,
     f"b1 : rayons issus de l'objectif jusqu'aux bords d'une image {haut_img:.2f} cm haute : ils s'écartent")
V.cle(q, [c_.startswith("Divergent") for c_ in q["choix"]])
V.ok(not rayons("b1_enonce"), "b1 : énoncé sans rayons")
q = Q["b2"]
r2 = rayons("b2_corrige")
r2c = [p_ for p_ in r2 if p_[0][0] > 3.9 and p_[0][1] > 1.0]                 # encadré « sur la cour »
ang = [math.degrees(math.atan2(p_[1][1] - p_[0][1], p_[1][0] - p_[0][0])) for p_ in r2c]
r2t = [p_ for p_ in r2 if p_[1][0] > 5.5 and abs(p_[1][1]) < 0.05 and p_[0][0] < 1.0]
V.ok(len(r2c) == 3 and max(ang) - min(ang) < 0.5 and len(r2t) == 1,
     f"b2 : un rayon du Soleil vers la Terre ; sur la cour, rayons parallèles (écart {max(ang) - min(ang):.2f}°)")
V.vf(q, True)
q = Q["b3"]
CAT3 = {"papier sulfurisé": "translucide", "verre": "transparent", "contreplaqué": "opaque", "métal": "opaque"}
cat3 = [next(v_ for k_, v_ in CAT3.items() if k_ in c_) for c_ in q["choix"]]
V.cle(q, [c_ == "translucide" for c_ in cat3])
V.ok("sulfurisé" not in FIG["b3_enonce"] and "translucide" in FIG["b3_corrige"], "b3 : énoncé sans la réponse")
q = Q["b4"]
obs = {"feuille": "translucide", "pile": "opaque"}
V.ok("lueur floue" in q["enonce"] and "plus rien" in q["enonce"], "b4 : observations données dans l'énoncé (lueur floue, plus rien)")
V.cle(q, [obs["feuille"] == "translucide", obs["pile"] == "transparent", obs["pile"] == "opaque", obs["feuille"] == "transparent",
          False])
V.ok(not rayons("b4_enonce") and "translucide" not in FIG["b4_enonce"], "b4 : énoncé sans rayons ni classement")
q = Q["b5"]
cles5 = [("traits", "renvoie"), ("œil", "vers l’œil"), ("ondulé", "règle"), ("air", "vide")]
V.ok(all(o_ in g_ and n_ in d_ for (o_, n_), g_, d_ in zip(cles5, q["gauche"], q["droite"])),
     "b5 : traits autour de la Lune → diffusion, flèche de l'œil → vers l'œil, trait ondulé → règle, légende sur l'air → vide")
V.ok("snake" in FIG["b5_enonce"] and "(4.35,1.0) -- (1.1,1.0)" in FIG["b5_enonce"], "b5 : énoncé : trait ondulé fléché de l'œil vers la Lune (erreurs de Malo)")
r5 = rayons("b5_corrige")
V.ok(len(r5) == 2 and r5[0][0][1] > r5[0][1][1] and r5[1][1][0] > r5[1][0][0], "b5 : corrigé : Soleil → Lune → œil, rayons droits fléchés")

# ================================================================ épreuve
V.titre("Épreuve : la veillée au camping")
X = D["x"]
vus = {}
marges = {}
for nom, cp in X["campeurs"].items():
    pts_feu = [X["feu"]] + [(X["feu"][0] + dx, X["feu"][1] + dy) for dx, dy in
                            ((X["r_feu"], 0), (-X["r_feu"], 0), (0, X["r_feu"]), (0, -X["r_feu"]))]
    etats = {coupe_rect(p_, cp, X["car"]) for p_ in pts_feu}
    vus[nom] = (not etats.pop()) if len(etats) == 1 else None
    marges[nom] = dist_seg_rect(X["feu"], cp, X["car"])
    V.ok(not coupe_rect(X["feu"], cp, X["tente"]), f"x4 : la tente n'est pas sur la ligne feu-{nom}")
V.ok(None not in vus.values(), f"x4 : verdict net pour chaque campeur, sur tout le feu (centre et bords des flammes) {vus}")
V.ok(all(marges[n_] > X["r_feu"] for n_ in vus if vus[n_]), f"x4 : lignes de visée libres à plus d'un rayon de flamme du camping-car {marges}")
V.ok(vus == FM.X4_VUS, "x4 : corrigé dessiné avec ces visibilités")
nb_vus = sum(1 for v_ in vus.values() if v_)
V.saisies(EQ["x4"], nb_vus)
V.ok(nb_vus == 2 and [n_ for n_ in vus if vus[n_]] == ["Bilal", "Côme"] and "Bilal et Côme" in EQ["x4"]["explication"],
     "x4 : seuls Bilal et Côme voient les flammes")
V.ok(not rayons("x_contexte"), "contexte : aucune ligne de visée tracée")
q = EQ["x1"]
V.cle(q, [c_ == "Le feu de camp" for c_ in q["choix"]])
V.vf(EQ["x2"], True)
r_x2 = rayons("x2_corrige")
V.ok(len(r_x2) == 2 and r_x2[0][0][0] < r_x2[0][1][0], "x2 : corrigé : Soleil → Lune → Terre")
q = EQ["x3"]
V.cle(q, [c_.startswith("Lampe frontale") for c_ in q["choix"]])
r_x3 = rayons("x3_corrige")
V.ok(len(r_x3) == 2 and r_x3[0][1][0] < r_x3[1][0][0] < r_x3[1][1][0], "x3 : corrigé : lampe frontale → pancarte → œil de Nina")
q = EQ["x5"]
r_x5 = rayons("x5_corrige")
ang5 = sorted(math.degrees(math.atan2(p_[1][1] - p_[0][1], p_[1][0] - p_[0][0])) for p_ in r_x5)
V.ok(len(r_x5) == 4 and len({p_[0] for p_ in r_x5}) == 1 and min(b_ - a_ for a_, b_ in zip(ang5, ang5[1:])) > 5,
     "x5 : rayons issus de la lampe frontale, de directions différentes : faisceau divergent")
V.cle(q, [c_.endswith("s’écartent") for c_ in q["choix"]])
V.cle(EQ["x6"], [True, False, True, False, True])
V.cle(EQ["x7"], [c_.startswith("La toile est translucide") for c_ in EQ["x7"]["choix"]])
V.vf(EQ["x8"], False)

# ================================================================ figures
V.titre("Figures")
ENONCES = {f"{k_}_enonce" for k_ in ("a1", "a2", "a3", "a4", "a5", "b1", "b2", "b3", "b4", "b5")}
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte"] + list(ENONCES)),
     f"{len(FIG)} figures : un corrigé par question, {len(ENONCES)} figures d'énoncé et le contexte")
V.ok({q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")} == ENONCES, "figures d'énoncé : a1 à a5 et b1 à b5")
V.ok(all("otGreen" not in FIG[k_] and "legV" not in FIG[k_] and "flV" not in FIG[k_] for k_ in ENONCES | {"x_contexte"}),
     "énoncés et contexte : aucun trait ni texte vert")
V.ok(all("otGreenDark" in FIG[f"{q_['id']}_corrige"] for q_ in V.QUESTIONS), "corrigés : réponses en vert foncé")
sans_fleche = [k_ for k_ in FIG if re.search(r"\\draw\[otOrange!90!black,line width=0.8pt\] \([^)]*\) -- \([^)]*\);", FIG[k_]) and k_ not in ("a4_corrige",)]
V.ok(not sans_fleche, f"rayons de lumière toujours fléchés (seuls les rayons arrêtés par le carton en a4 n'ont pas de flèche) {sans_fleche}")

V.fin()
