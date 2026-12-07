# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Les formes et les conversions d'énergie » (physique-chimie 5e, notion 558).

Chaque diagramme est relu depuis son relevé (figures.DIAGS) et comparé aux clés ; chaque affirmation des questions à
cocher est évaluée sur ce relevé ; conversions kW → W, rang des puissances et rapport recalculés ; températures des
thermomètres et vitesses du skateboard relues ; énoncés sans la réponse (formes cachées sur le diagramme de la perceuse,
pas de vert). Données absentes du cours, des exercices et de la fiche ; aucun objet nommé A à D dans une question à
boutons lettrés ; jamais « brevet » avant la 3e.

    python verif_quiz.py
"""
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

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
    t_ = re.sub(r"\s*(kW|W)\b", "", t_).replace("−", "-").strip()
    if not t_ or not re.fullmatch(r"[\d.\s+\-*/()]+", t_):
        return None
    return eval(re.sub(r"\d+(?:\.\d+)?", lambda m_: f"Fr('{m_.group(0)}')", t_.replace(" ", "")), {"Fr": Fr})


def egalites(texte):
    for m_ in formules(texte):
        if "=" in m_:
            vals = [v_ for v_ in (calc(p_) for p_ in m_.split("=")) if v_ is not None]
            if len(vals) >= 2:
                yield m_, all(v_ == vals[0] for v_ in vals)


def textes_fig(nom):
    return re.findall(r"\{((?:[^{}]|\{[^{}]*\}|\{(?:[^{}]|\{[^{}]*\})*\})*)\};", FIG.get(nom, ""))


def en_w(v, u):
    return Fr(str(v)) * (1000 if u == "kW" else 1)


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
cours = (dossier / "cours_560.txt").read_text(encoding="utf-8")
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = (dossier / "fiche_498.txt").read_text(encoding="utf-8")
tout = cours + exos + fiche
romains = ("I", "II", "III", "IV", "V", "VI", "VII", "VIII")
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
V.ok(len(EXO["questions"]) == 8 and ordre_p == sorted(ordre_p) and set(ordre_p) == set(range(7)),
     f"l'épreuve a 8 questions, toutes les parties, dans l'ordre du cours {ordre_p}")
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
    return re.search(r"(?<!\w)%s(?!\w)" % re.escape(d_.lower()), texte.lower()) is not None


DONNEES = ["Noa", "Timéo", "Nina", "Sacha", "Elsa", "Yanis", "Maëlle", "Paul", "Marc", "Léo", "refuge", "bowling", "perceuse",
           "grille-pain", "marées", "bateau", "plaque de cuisson", "pompe", "réservoir", "halogène", "poêle",
           "micro-ondes", "lave-linge", "radio", "réchaud", "skateboard"]
absentes = [d for d in DONNEES if not dans(d, enonces + " " + " ".join(q_["theme"] for q_ in V.QUESTIONS))]
V.ok(not absentes, f"les {len(DONNEES)} données contrôlées figurent bien dans les énoncés {absentes}")
reprises = [d for d in DONNEES if dans(d, tout)]
V.ok(not reprises, f"aucune des {len(DONNEES)} données des énoncés n'est reprise des sources {reprises}")
deja = ["bouilloire", "lampe torche", "ventilateur", "éolienne"]
V.ok(all(dans(d, tout) for d in deja), f"exemples et contextes des sources relevés {[d for d in deja if not dans(d, tout)]}")
V.ok(not [d for d in deja if dans(d, enonces)], f"aucun des {len(deja)} contextes des sources n'est repris")

# ================================================================ égalités chiffrées
V.titre("Égalités chiffrées (énoncés, choix, corrigés, figures)")
textes = [(q_["id"], " ".join([q_["enonce"], q_["explication"]] + q_.get("choix", []) + q_.get("etapes", [])
                              + q_.get("gauche", []) + q_.get("droite", []))) for q_ in V.QUESTIONS]
textes += [(k_, " ".join(textes_fig(k_))) for k_ in FIG]
toutes = [(i_, m_, j_) for i_, t_ in textes for m_, j_ in egalites(t_)]
V.ok(len(toutes) >= 3, f"{len(toutes)} égalités chiffrées relues")


def conversions(texte):
    """Chaînes « $a$ kW $= b$ W $= c$ W » : chaque membre converti en watts."""
    for ch_ in re.findall(r"\$[^$]+\$ k?W(?: \$= [^$]+\$ k?W)+", texte):
        membres = re.findall(r"\$=? ?([^$]+)\$ (k?W)", ch_)
        vals = [calc(m_) for m_, _ in membres]
        if None not in vals:
            yield ch_, len({v_ * (1000 if u_ == "kW" else 1) for v_, (_, u_) in zip(vals, membres)}) == 1


conv_ = [(i_, c_, j_) for i_, t_ in textes for c_, j_ in conversions(t_)]
V.ok(len(conv_) >= 4 and all(j_ for *_, j_ in conv_), f"{len(conv_)} conversions kW → W justes {[c_ for _, c_, j_ in conv_ if not j_]}")
fausses = [(i_, m_) for i_, m_, j_ in toutes if not j_]
V.ok(not fausses, f"aucune égalité chiffrée fausse {fausses}")

# ================================================================ diagrammes
V.titre("Diagrammes : relevé DIAGS, figures et clés")
for cle_, (conv, e_, s_) in FM.DIAGS.items():
    nom_ = {"b5_paul": "b5_enonce"}.get(cle_, f"{cle_}_corrige")
    f_ = FIG[nom_]
    V.ok(conv in f_ and all(f"énergie {x_}" in f_ or f"énergie\\\\{x_}" in f_ for x_ in e_) and
         all(f"({st_})" in f_ and x_ in f_ for x_, st_ in s_), f"{nom_} : convertisseur « {conv} », énergies et statuts dessinés = relevé")
V.ok(not any(x_ in FIG["a4_enonce"] for x_ in ("électrique", "mouvement", "thermique", "lumineuse")) and
     all(f"énergie {i_}" in FIG["a4_enonce"] for i_ in (1, 2, 3)), "a4 : énoncé : formes cachées, énergies numérotées 1 à 3")
V.ok(not any(x_ in FIG["a5_enonce"] for x_ in ("électrique", "thermique", "utile", "perdue")) and "énergie" not in FIG["x_contexte"],
     "a5 et contexte : le schéma ne donne aucune forme d'énergie")

# ================================================================ quiz 1
V.titre("Quiz 1 : formes, sources, convertisseurs")
q = Q["a1"]
V.cle(q, [c_.startswith("De l’énergie de mouvement") for c_ in q["choix"]])
q = Q["a2"]
v_haut, v_bas = FM.A2_V["en haut de la pente"], FM.A2_V["en bas de la pente"]
V.ok(v_bas > v_haut, f"a2 : flèche de vitesse plus longue en bas ({v_bas} cm) qu'en haut ({v_haut} cm)")
V.vf(q, v_bas > v_haut)
q = Q["a3"]
RENOUV = {"bois": True, "uranium": False, "marées": True, "gaz": False}
V.ok([("non" not in b_) == RENOUV[next(k_ for k_ in RENOUV if k_ in a_)] for a_, b_, _ in FM.A3_TABLE] == [True] * 4,
     "a3 : tableau du corrigé conforme au cours (bois, marées renouvelables ; uranium, gaz non)")
V.ok([d_.startswith("Renouvelable") for d_ in q["droite"]] == [RENOUV[next(k_ for k_ in RENOUV if k_ in g_.lower())] for g_ in q["gauche"]],
     "a3 : chaque description associée dit « renouvelable » ou non comme le cours")
V.ok([next(k_ for k_ in RENOUV if k_ in t_.replace("\\\\", " ")) for _, t_ in FM.A3_TUILES] == list(RENOUV), "a3 : tuiles du schéma dans l'ordre des sources")
q = Q["a4"]
conv4, e4, s4 = FM.DIAGS["a4"]
utile4 = next(x_ for x_, st_ in s4 if st_ == "utile")
V.ok(conv4 == "perceuse" and e4 == ["électrique"] and utile4 == "de mouvement" and s4[0][1] == "utile", "a4 : énergie 2 (utile) = de mouvement")
V.cle(q, [c_.startswith(f"De l’énergie {utile4}") for c_ in q["choix"]])
q = Q["a5"]
conv5, e5, s5 = FM.DIAGS["a5"]
st5 = dict(s5)
V.cle(q, [e5 == ["électrique"], st5.get("thermique") == "utile", False, st5.get("lumineuse") == "perdue", st5.get("thermique") == "perdue"])

# ================================================================ quiz 2
V.titre("Quiz 2 : chaînes, rayonnement, puissance, erreurs")
q = Q["b1"]
V.cle(q, [c_ == "De l’énergie électrique" for c_ in q["choix"]])
V.ok("énergie électrique" in FIG["b1_corrige"] and "panneau solaire" in FIG["b1_enonce"] and "électrique" not in FIG["b1_enonce"],
     "b1 : énoncé sans la réponse ; corrigé : chaîne panneau → (électrique) → moteur")
q = Q["b2"]
(n0, b0), (n1, b1_) = FM.T_B2["début"], FM.T_B2["après 1 h au soleil"]
V.ok(n0 == b0 and n1 > b1_, f"b2 : même température au début ({n0} °C), noire plus chaude après ({n1} °C > {b1_} °C)")
V.vf(q, n1 > b1_)
V.ok(f"${n1}$ °C" not in FIG["b2_enonce"] and f"${n1}$ °C" in FIG["b2_corrige"], "b2 : températures finales seulement dans le corrigé")
q = Q["b3"]
V.ok(FM.B3_KW == 1.5 and "1{,}5" in FIG["b3_enonce"] and "kW" in FIG["b3_enonce"], "b3 : plaque de 1,5 kW")
V.saisies(q, en_w(FM.B3_KW, "kW"))
V.ok("150" in q["refusees"] and "15" in q["refusees"], "b3 : pièges (× 100, × 10) refusés")
q = Q["b4"]
rang = [n_ for n_, v_, u_ in sorted(FM.PUISS_B4, key=lambda r_: en_w(r_[1], r_[2]))]
V.ok(rang == FM.B4_RANG == ["radio", "réfrigérateur", "micro-ondes", "lave-linge"], f"b4 : rang recalculé {rang}")
V.ok(all(n_ in e_.lower() for n_, e_ in zip(rang, q["etapes"])), "b4 : étapes dans l'ordre des puissances recalculées")
V.ok(all(f"${str(v_).replace('.', '{,}')}$ {u_}" in e_ for (n_, v_, u_), e_ in
         zip(sorted(FM.PUISS_B4, key=lambda r_: en_w(r_[1], r_[2])), q["etapes"])), "b4 : chaque étape reprend la puissance de l'étiquette")
V.ok([n_ for n_, _, _ in FM.PUISS_B4] != rang, "b4 : étiquettes de l'énoncé pas déjà rangées")
q = Q["b5"]
_, ep, sp_ = FM.DIAGS["b5_paul"]
_, ec, sc = FM.DIAGS["b5"]
V.ok(ep == ec == ["électrique"] and sp_ == [("thermique", "perdue")] and sc == [("thermique", "utile")],
     "b5 : Paul a écrit « perdue », le corrigé « utile »")
V.cle(q, [ep == ["électrique"], dict(sc)["thermique"] == "perdue", dict(sc)["thermique"] != dict(sp_)["thermique"], False, True])

# ================================================================ épreuve
V.titre("Épreuve : le refuge de montagne")
V.ok("0{,}6" in FIG["x_contexte"] and "120" in FIG["x_contexte"] and "5" in FIG["x_contexte"], "contexte : puissances affichées sous le schéma")
V.ok(FM.REFUGE == {"pompe": (0.6, "kW"), "réfrigérateur": (120, "W"), "lampe LED": (5, "W")}, "relevé des puissances du refuge")
V.cle(EQ["x1"], [c_ == "De l’énergie thermique" for c_ in EQ["x1"]["choix"]])
V.vf(EQ["x2"], all(r_ for *_, r_ in FM.SOURCES_REFUGE))
V.ok([s_ for s_, *_ in FM.SOURCES_REFUGE] == ["le Soleil", "le bois", "le gaz"] and
     all(x_ in EXO["contexte"] for x_ in ("panneaux solaires", "poêle à bois", "réchaud à gaz")), "x2 : sources du contexte = tableau du corrigé")
conv3, e3, s3 = FM.DIAGS["x3"]
attendu3 = f"Elle reçoit de l’énergie {e3[0]} ; elle fournit " + " et ".join(f"de l’énergie {x_} ({st_})" for x_, st_ in s3)
V.cle(EQ["x3"], [c_ == attendu3 for c_ in EQ["x3"]["choix"]])
mots4 = ["Soleil", "panneaux", "pompe", "réservoir"]
V.ok(all(m_ in e_ for m_, e_ in zip(mots4, EQ["x4"]["etapes"])), "x4 : étapes dans l'ordre Soleil → panneaux → pompe → réservoir")
V.ok("lumineuse" in EQ["x4"]["etapes"][0] and "électrique" in EQ["x4"]["etapes"][1] and "électrique" in EQ["x4"]["etapes"][2]
     and "mouvement" in EQ["x4"]["etapes"][3], "x4 : chaque maillon reçoit l'énergie que fournit le précédent")
V.ok(FM.DIAGS["x5"][1] == ["lumineuse"] and FM.DIAGS["x5"][2][0][0] == "thermique", "x5 : poche noire : lumineuse → thermique")
V.cle(EQ["x5"], [c_.startswith("Par rayonnement") for c_ in EQ["x5"]["choix"]])
rapport = en_w(*FM.REFUGE["pompe"]) / en_w(*FM.REFUGE["réfrigérateur"])
V.ok(rapport == 5 == FM.X6_RAPPORT, f"x6 : 600 W ÷ 120 W = {rapport}")
V.saisies(EQ["x6"], rapport)
h_, l_ = FM.X7_LAMPES["halogène"], FM.X7_LAMPES["LED"]
V.ok(f"${h_}$ W" in EQ["x7"]["enonce"] and f"${l_}$ W" in EQ["x7"]["enonce"] and l_ == FM.REFUGE["lampe LED"][0], "x7 : puissances de l'énoncé = relevé")
V.cle(EQ["x7"], [h_ > l_, False, h_ > l_, l_ < h_, False])
V.vf(EQ["x8"], False)
V.ok("le Soleil est la source" in FIG["x8_corrige"] and "convertissent" in FIG["x8_corrige"], "x8 : corrigé : Soleil = source, panneaux = convertisseur")

# ================================================================ figures
V.titre("Figures")
ENONCES = {f"{k_}_enonce" for k_ in ("a1", "a2", "a3", "a4", "a5", "b1", "b2", "b3", "b4", "b5")}
V.ok(sorted(FIG) == sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + ["x_contexte"] + list(ENONCES)),
     f"{len(FIG)} figures : un corrigé par question, {len(ENONCES)} figures d'énoncé et le contexte")
V.ok({q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")} == ENONCES, "figures d'énoncé : a1 à a5 et b1 à b5")
V.ok(all("otGreen" not in FIG[k_] and "legV" not in FIG[k_] and "green" not in FIG[k_] for k_ in ENONCES | {"x_contexte"}),
     "énoncés et contexte : aucun trait ni texte vert")
V.ok(all("otGreenDark" in FIG[f"{q_['id']}_corrige"] for q_ in V.QUESTIONS), "corrigés : réponses en vert foncé")

V.fin()
