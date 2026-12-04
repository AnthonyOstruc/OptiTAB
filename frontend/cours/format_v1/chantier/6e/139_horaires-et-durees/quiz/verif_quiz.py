# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Horaires et durées » (6e, notion 139).

Lectures d'horloge recalculées à partir des aiguilles dessinées (angles mesurés dans le code des figures : 30° par
heure et 0,5° par minute pour la petite, 6° par minute pour la grande) ; aiguilles à l'intérieur du cercle des
nombres ; horaires et durées lus dans les énoncés et convertis en secondes (fractions exactes) ; fin = début + durée,
passage de minuit, division euclidienne par 60, heures décimales ; fiche horaire relue cellule par cellule ; frises :
instants dans l'ordre, étiquettes et étapes recalculées ; barres et tableaux recalculés ; rangement strict ;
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
V.ok(not [q_["id"] for q_ in V.QUESTIONS for e_ in q_.get("etapes", []) if not (e_.endswith(".$") or re.fullmatch(r"\$[^$]+\$", e_))],
     "étapes d'ordre : phrases terminées par un point dans la formule (pas de point seul en début de ligne) ; nombres seuls sans point")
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
NB = chr(0xa0)
FM = V.FIGM
UNITE = {"s": 1, "min": 60, "h": 3600, "jour": 86400, "jours": 86400, "semaine": 604800, "semaines": 604800, "heures": 3600, "secondes": 1, "minutes": 60}
H24 = 86400


def nb(t_):
    return Fr(t_.replace(BS + ",", "").replace("{,}", "."))


def durees(s_):
    r"""Secondes de chaque formule du texte : « 13\ \text{h}\ 25 », « 4\ \text{h}\ 45\ \text{min} », « 1{,}2\ \text{h} »,
    « $3$ jours » (unité écrite après la formule)."""
    out = []
    for f_, mot in re.findall(r"\$([^$]*)\$(?:\s*(jours|jour|semaines|semaine|heures|secondes|minutes|min|h|s)\b)?", s_.replace(NB, " ")):
        toks = re.findall(r"(\d+(?:\\,\d{3})*(?:\{,\}\d+)?)(?:\\ \\text\{(h|min|s)\})?", f_)
        if not toks:
            continue
        tot, prec = Fr(0), None
        for n_, u_ in toks:
            if u_:
                tot += nb(n_) * UNITE[u_]
                prec = u_
            elif mot:
                tot += nb(n_) * UNITE[mot]
            elif prec == "h":
                tot += nb(n_) * 60          # « 13 h 25 » : minutes d'un horaire
            else:
                tot = None
                break
        if tot is not None:
            out.append(tot)
    return out


def nombres(s_):
    return [nb(n_) for n_ in re.findall(r"\$(\d+(?:\\,\d{3})*(?:\{,\}\d+)?)\$", s_.replace(NB, " "))]


def lecture(nom):
    """(h, min, position de la petite aiguille en heures) lus sur les aiguilles dessinées."""
    code = FIG[nom]
    mh = re.search(r"line width=2\.8pt,line cap=round\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\)", code)
    mm = re.search(r"line width=1\.6pt,line cap=round\] \(([-\d.]+),([-\d.]+)\) -- \(([-\d.]+),([-\d.]+)\)", code)
    ah = math.degrees(math.atan2(float(mh.group(4)) - float(mh.group(2)), float(mh.group(3)) - float(mh.group(1))))
    am = math.degrees(math.atan2(float(mm.group(4)) - float(mm.group(2)), float(mm.group(3)) - float(mm.group(1))))
    pos_h = ((90 - ah) % 360) / 30            # en heures sur le cadran (0 à 12)
    mi = round(((90 - am) % 360) / 6) % 60
    lh = math.hypot(float(mh.group(3)) - float(mh.group(1)), float(mh.group(4)) - float(mh.group(2)))
    lm = math.hypot(float(mm.group(3)) - float(mm.group(1)), float(mm.group(4)) - float(mm.group(2)))
    return int(pos_h), mi, pos_h, ah, am, lh, lm


def ok_horloge(nom, h, m):
    hh, mi, pos, ah, am, lh, lm = lecture(nom)
    exact = abs(((90 - 30 * h - m / 2) - ah + 180) % 360 - 180) < .05 and abs(((90 - 6 * m) - am + 180) % 360 - 180) < .05
    graduations = FIG[nom].count("line width=.8pt] (") >= 12 and FIG[nom].count("line width=.35pt] (") == 48
    nombres_ = [t_ for t_ in textes(FIG[nom]) if re.fullmatch(r"\d+", t_)][:12] == [str(k) for k in range(1, 13)]
    dedans = lm < FM.R_H - .4 - .2 and lh < lm - .2
    return (hh, mi) == (h, m) and exact and graduations and nombres_ and dedans and FM.HORLOGES[nom] == (h, m)


def bord(t_):
    """Expression régulière d'un horaire « 5 h 40 » écrit en clair, sans nombre collé avant ni après."""
    return re.compile(r"(?<![\d,])" + r"\s*".join(map(re.escape, t_.split())) + r"(?![\d,])")


def plain(s_):
    return s_.replace(NB, " ").replace("’", "'")


def nu(s_):
    r"""Formule ramenée à l'écriture des sources : « $13\ \text{h}\ 25$ » -> « 13 h 25 »."""
    t_ = s_.replace("$", "").replace(BS + "text{", "").replace("}", "").replace(BS + " ", " ").replace(BS + ",", " ").replace("{,", ",")
    return re.sub(r"\s+", " ", t_).strip()


# --- données absentes des sources
DON = [r"$7\ \text{h}\ 30$", r"$11\ \text{min}$", r"$660\ \text{s}$", r"$420\ \text{min}$", r"$72\ \text{h}$", r"$42$ jours",
       r"$4\ \text{h}\ 45\ \text{min}$", r"$13\ \text{h}\ 25$", r"$1\ \text{h}\ 40\ \text{min}$", r"$15\ \text{h}\ 05$",
       r"$1\,000$ secondes", r"$1{,}1\ \text{h}$", r"$1\ \text{h}\ 8\ \text{min}$", r"$71\ \text{min}$", r"$4\,140\ \text{s}$",
       r"$1{,}35\ \text{h}$", r"$2\ \text{h}\ 55\ \text{min}$", r"$19\ \text{h}\ 40$", r"$22\ \text{h}\ 55$", r"$3\ \text{h}\ 55$",
       r"$168$ heures", r"$3\ \text{min}\ 25\ \text{s}$", r"$21\ \text{h}\ 12$", r"$0{,}7\ \text{h}$", r"$2{,}6\ \text{h}$",
       r"$3{,}9\ \text{h}$", r"$5{,}5\ \text{h}$", r"$45\ \text{min}\ 30\ \text{s}$", r"$38\ \text{min}\ 50\ \text{s}$",
       r"$52\ \text{min}\ 40\ \text{s}$", r"$1{,}25\ \text{h}$"]
DEJA = ["4 h 38 min 15 s", "410 min = 6 h 50 min", "5 000 s = 1 h 23 min 20 s", "2,2 h = 2 h 12 min", "De 9 h 47 à 11 h 15",
        "arrive à 14 h 05 après 2 h 20 min de trajet", "De 22 h 40 à 1 h 15 le lendemain", "3 h 10 min = 2 h 70 min",
        "Le film dure 135 minutes", "21 h 50 pour une traversée de 3 h 25 min", "Dire 900 s pour une récréation"]
controle_donnees(DON, DEJA, "horloge du cours 4 h 38 min 15 s ; 410 min ; 5 000 s ; 2,2 h ; 9 h 47 → 11 h 15 ; car de 14 h 05 ; "
                 "minuit 22 h 40 → 1 h 15 ; soustraction 3 h 10 min ; film de 135 min ; bateau de 21 h 50 ; récréation de 900 s")
T_SRC = plain(tout)
reprises = [d_ for d_ in DON if bord(nu(d_)).search(T_SRC)]
V.ok(not reprises, f"mêmes données écrites comme dans les sources (« 13 h 25 », « 1,1 h ») : aucune n'y figure {reprises}")
FIGDON = ["5 h 40", "6 h 55", "18 h 55"] + [c_ for l_ in FM.NAVETTES[1:] for c_ in l_[1:]]
V.ok(not [t_ for t_ in FIGDON if bord(t_).search(T_SRC)], "horloges (5 h 40, 6 h 55 soit 18 h 55) et fiche horaire des navettes : "
     "aucun horaire repris des sources")

# ================================================================ quiz 1
V.titre("Quiz 1 : horaires, horloges et unités")
h1, m1 = FM.HORLOGES["a1_enonce"]
V.ok(ok_horloge("a1_enonce", 5, 40) and ok_horloge("a1_corrige", 5, 40), "a1 : aiguilles dessinées à 5 h 40 (petite aiguille à 90 − 5 × 30 − 40 × 0,5 = −80°, grande à 90 − 40 × 6 = −150°), "
     "aiguilles à l'intérieur du cercle des nombres, 60 graduations, nombres 1 à 12")
pos1 = lecture("a1_enonce")[2]
V.cle(Q["a1"], [durees(c_)[0] == h1 * 3600 + m1 * 60 for c_ in Q["a1"]["choix"]])
V.ok([durees(c_)[0] / 60 for c_ in Q["a1"]["choix"][1:]] == [(h1 + 1) * 60 + m1, (m1 // 5) * 60 + int(pos1 * 5), h1 * 60 + m1 // 5]
     and pos1 - h1 > .5, "a1 : distracteurs = nombre le plus proche (6 h 40, la petite aiguille est plus près du 6), aiguilles échangées "
     "(8 h 28), nombre montré lu en minutes (5 h 08)")
V.vf(Q["a2"], bool(re.search(r"\b(dure|pendant)\b", Q["a2"]["enonce"])))
V.ok(FM.FRISES["a2_corrige"]["points"][0][2] == "7 h 30" and durees(Q["a2"]["enonce"])[0] == FM.FRISES["a2_corrige"]["points"][0][0] * 60,
     "a2 : l'instant 7 h 30 placé comme un point sur la frise ; une durée est une flèche entre deux instants")
q3 = Fr(3, 4) * 3600
V.saisies(Q["a3"], sp.Integer(q3))
V.ok([Fr(r_) for r_ in Q["a3"]["refusees"]] == [Fr(3, 4) * 60, Fr(3, 4) * 100, Fr(3, 4) * 60 * 100, Fr(3, 4) * 100 * 100]
     and FM.HORLOGES["a3_corrige"] is None and "(0,0) -- (0,1.5) arc[start angle=90,end angle=-180,radius=1.5]" in FIG["a3_corrige"],
     "a3 : 2 700 s ; secteur vert de 12 à 9 dans le sens des aiguilles (trois quarts du cadran) ; refusées = 45, 75, 4 500, 7 500")
G = [durees(g_)[0] for g_ in Q["a4"]["gauche"]]
D_ = [durees(d_)[0] for d_ in Q["a4"]["droite"]]
V.ok(appariements([[g_ == d_ for d_ in D_] for g_ in G]) == 1 and G == D_, "a4 : 11 min = 660 s ; 7 h = 420 min ; 3 jours = 72 h ; 6 semaines = 42 jours ; un seul appariement")
V.ok([[durees(c_)[0] if "$" in c_ else c_ for c_ in l_[::2]] for l_ in FM.TABLEAUX["a4_corrige"][1:]] == [[g_, d_] for g_, d_ in zip(G, D_)]
     and [valeur(l_[1].replace("$", "")) for l_ in FM.TABLEAUX["a4_corrige"][1:]] == [660, 420, 72, 42], "a4 : tableau du corrigé recalculé")
h5, m5 = FM.HORLOGES["a5_enonce"]
pos5 = lecture("a5_enonce")[2]
c5 = Q["a5"]["choix"]
V.ok(ok_horloge("a5_enonce", 6, 55) and ok_horloge("a5_corrige", 6, 55) and pos5 - h5 > .9,
     "a5 : aiguilles dessinées à 6 h 55 (la petite presque sur le 7 : 6,92) ; aiguilles à l'intérieur du cercle des nombres")
V.cle(Q["a5"], [pos5 > nombres(c5[0])[0], nombres(c5[1])[0] == m5, durees(c5[2])[0] == (h5 + 12) * 3600 + m5 * 60,
                durees(c5[3])[0] == (h5 + 12) * 3600 + m5 * 60, durees(c5[4])[0] == (h5 + 12) * 3600 + m5 * 60])
V.ok(durees(c5[3])[0] == (h5 + 13) * 3600 + m5 * 60 and durees(c5[4])[0] == (h5 + 12) * 3600 + (m5 // 5) * 60,
     "a5 : distracteurs = nombre le plus proche (19 h 55), nombre montré lu en minutes (18 h 11)")

# ================================================================ quiz 2
V.titre("Quiz 2 : convertir et calculer")
d1 = durees(Q["b1"]["enonce"])[0]
V.cle(Q["b1"], [durees(c_)[0] == d1 for c_ in Q["b1"]["choix"]])
V.ok([durees(c_)[0] / 60 for c_ in Q["b1"]["choix"]] == [285, 4 * 100 + 45, 4 + 45, 4 * 60] and sum(FM.BARRES["b1_corrige"]) == d1 / 60
     and FM.BARRES["b1_corrige"] == [60] * 4 + [45], "b1 : 285 min ; distracteurs 445 (1 h = 100 min ?), 49, 240 ; barre 4 × 60 + 45 à l'échelle")
deb, dur, fin = durees(Q["b2"]["enonce"])
V.vf(Q["b2"], deb + dur == fin)
F2 = FM.FRISES["b2_corrige"]
V.ok(deb + dur == 15 * 3600 + 5 * 60 and F2["points"][0][0] * 60 == deb and F2["points"][-1][0] * 60 == fin,
     "b2 : 13 h 25 + 1 h 40 min = 14 h 65 min = 15 h 05 ; frise de 13 h 25 à 15 h 05")
v3 = durees(Q["b3"]["enonce"])[0]
V.saisies(Q["b3"], sp.Integer(v3 // 60))
V.ok(v3 == 1000 and divmod(v3, 60) == (16, 40) and FM.BARRES["b3_corrige"] == [60] * 16 + [40]
     and [Fr(r_.replace(",", ".")) for r_ in Q["b3"]["refusees"]] == [v3 / 100, v3 // 60 + 1, Fr(round(float(v3) / 60, 1)).limit_denominator(10), v3 / 10],
     "b3 : 1 000 = 16 × 60 + 40 (barre de 16 paquets de 60 s et 40 s) ; refusées = ÷ 100, arrondi 17, 16,7, ÷ 10")
E4 = [durees(e_)[0] for e_ in Q["b4"]["etapes"]]
V.ok([e_ / 60 for e_ in E4] == [66, 68, 69, 71, 81] and E4 == sorted(E4) and len(set(E4)) == 5, "b4 : 66 < 68 < 69 < 71 < 81 min (rangement strict)")
faux = [Fr(70) if "{,}1" in e_ else Fr(95) if "{,}35" in e_ else d_ / 60 for e_, d_ in zip(Q["b4"]["etapes"], E4)]
V.ok(faux != sorted(faux) and [l_[2] for l_ in FM.TABLEAUX["b4_corrige"][1:]] == ["$%d$" % (e_ / 60) for e_ in E4],
     "b4 : en lisant 1,1 h comme 1 h 10 et 1,35 h comme 1 h 35, l'ordre change (piège réel) ; tableau du corrigé dans le même ordre")


def t_cell(c_):
    h_, m_ = c_.split(" h ")
    return int(h_) * 60 + int(m_)


N = FM.NAVETTES
TN = [[t_cell(c_) for c_ in l_[1:]] for l_ in N[1:]]
traj = {TN[2][j] - TN[0][j] for j in range(3)}
ecarts = {TN[0][j + 1] - TN[0][j] for j in range(2)}
avant = [TN[0][j] for j in range(3) if TN[2][j] < 15 * 60 + 30]
c5 = Q["b5"]["choix"]
V.cle(Q["b5"], [traj == {durees(c5[0])[0] / 60}, ecarts == {durees(c5[1])[0] / 60}, max(avant) * 60 == durees(c5[2])[1] and durees(c5[2])[0] == 15 * 3600 + 30 * 60,
                traj == {durees(c5[3])[0] / 60}, TN[2][[t_cell(c_) for c_ in N[1][1:]].index(durees(c5[4])[0] // 60)] < 16 * 60])
V.ok(FM.TABLEAUX["b5_enonce"] == N == FM.TABLEAUX["b5_corrige"] and all(TN[0][j] < TN[1][j] < TN[2][j] for j in range(3))
     and int(N[3][1].replace(" h ", "")) - int(N[1][1].replace(" h ", "")) == durees(c5[3])[0] / 60,
     "b5 : fiche relue (horaires croissants le long du trajet) ; 79 = 1 431 − 1 352, soustraction comme des nombres")
V.ok("otGreen" not in FIG["b5_enonce"] and not [t_ for t_ in textes(FIG["b5_enonce"]) if "min" in t_], "b5 : fiche de l'énoncé sans vert ni durée calculée")

# ================================================================ épreuve
V.titre("Épreuve : la nuit des étoiles")
V.cle(EQ["x1"], [bool(re.search(r"\bdure\b", c_)) for c_ in EQ["x1"]["choix"]])
X1 = FM.FRISES["x1_corrige"]
V.ok([p_[0] for p_ in X1["points"]] == [19 * 60 + 40, 22 * 60 + 55, 22 * 60 + 55 + 175, 27 * 60 + 55]
     and X1["etapes"][0][1] - X1["etapes"][0][0] == durees(EQ["x1"]["choix"][0])[0] / 60 and "1 h 50" not in FIG["x1_corrige"],
     "x1 : frise : trois horaires (points) et la durée 2 h 55 min (flèche) ; l'heure de fin (réponse de x6) n'y figure pas")
V.vf(EQ["x2"], 7 * 24 == nombres(EQ["x2"]["enonce"])[0])
V.ok(FM.BARRES["x2_corrige"] == [24] * 7, "x2 : barre de 7 jours de 24 h")
v3 = durees(EQ["x3"]["enonce"])[0]
V.saisies(EQ["x3"], sp.Integer(v3))
V.ok(v3 == 205 and FM.BARRES["x3_corrige"] == [60, 60, 60, 25] and [Fr(r_) for r_ in EQ["x3"]["refusees"]] == [325, 3 + 25, 180, 60 + 25],
     "x3 : 3 min 25 s = 205 s ; refusées = 1 min = 100 s, 3 + 25, oubli des 25 s, 60 + 25")
dep, arr = durees(EQ["x4"]["enonce"])
V.cle(EQ["x4"], [durees(c_)[0] == arr - dep for c_ in EQ["x4"]["choix"]])
V.ok([durees(c_)[0] / 60 for c_ in EQ["x4"]["choix"][1:]] == [(21 - 19) * 60 + 40 - 12, 60 + 72, 20 + 12]
     and FM.FRISES["x4_enonce"]["etapes"][0][3] == "?" and "1 h 32" not in FIG["x4_enonce"]
     and FM.FRISES["x4_corrige"]["X"] and [p_[0] * 60 for p_ in FM.FRISES["x4_corrige"]["points"]][::3] == [dep, arr],
     "x4 : 1 h 32 min ; distracteurs 2 h 28 (21 − 19 et 40 − 12), 1 h 72 (2 112 − 1 940), 32 min (heure oubliée) ; énoncé : durée « ? »")
G = [durees(g_)[0] for g_ in EQ["x5"]["gauche"]]
D_ = [durees(d_)[0] for d_ in EQ["x5"]["droite"]]
V.ok(appariements([[g_ == d_ for d_ in D_] for g_ in G]) == 1 and G == D_, "x5 : 0,7 h = 42 min ; 2,6 h = 2 h 36 min ; 3,9 h = 3 h 54 min ; 5,5 h = 5 h 30 min ; un seul appariement")
V.ok([durees(l_[0])[0] for l_ in FM.TABLEAUX["x5_corrige"][1:]] == G and [sum(durees(l_[2])) for l_ in FM.TABLEAUX["x5_corrige"][1:]] == D_,
     "x5 : tableau du corrigé recalculé")
d6, u6 = durees(EQ["x6"]["enonce"])
f6 = d6 + u6
c6 = EQ["x6"]["choix"]
V.cle(EQ["x6"], [durees(c6[0])[0] == H24 - d6, durees(c6[1])[0] == f6 - H24, durees(c6[2])[0] == f6 - H24 and "lendemain" in c6[2] and f6 > H24,
                 durees(c6[3])[0] < H24, durees(c6[4])[0] == f6 - H24])
V.ok(durees(c6[3])[0] == f6 and durees(c6[4])[0] == f6 - H24 - 3600 and [p_[0] * 60 for p_ in FM.FRISES["x6_corrige"]["points"]] == [d6, 23 * 3600, H24, f6],
     "x6 : fin 25 h 50 = 1 h 50 le lendemain ; distracteurs 25 h 50 (pas un horaire) et 0 h 50 (heure des minutes oubliée) ; frise par 23 h et minuit")
S7 = durees(EQ["x7"]["enonce"])
tot7 = sum(S7)
V.saisies(EQ["x7"], sp.Integer(tot7 / 60))
V.ok(S7 == [m_ * 60 + s_ for m_, s_ in FM.SERIES] and tot7 % 60 == 0 and [Fr(r_) for r_ in EQ["x7"]["refusees"]]
     == [sum(m_ for m_, _ in FM.SERIES), sum(m_ for m_, _ in FM.SERIES) + sum(s_ for _, s_ in FM.SERIES), tot7 / 60 - 1, 217]
     and FM.TABLEAUX["x7_corrige"][-1][1:] == ["$135$", "$120$"], "x7 : 135 min + 120 s = 137 min ; tableau minutes et secondes séparées")
a8, b8 = durees(EQ["x8"]["enonce"])
V.vf(EQ["x8"], a8 == b8)
V.ok(a8 == 75 * 60 and b8 == 85 * 60 and FM.BARRES["x8_corrige"] == [15] * 4 and Fr("0.25") * 60 == 15, "x8 : 1,25 h = 1 h 15 min ≠ 1 h 25 min ; barre d'une heure en 4 quarts de 15 min")

# ================================================================ frises et figures
V.titre("Frises et figures")
mal = []
for n_, F_ in FM.FRISES.items():
    X_ = F_["X"]
    ts_ = sorted(X_)
    if [X_[t_] for t_ in ts_] != sorted(X_.values()) or min(X_[b_] - X_[a_] for a_, b_ in zip(ts_, ts_[1:])) < 1.7:
        mal.append(n_ + " ordre")
    for t_, g_, txt in F_["points"]:
        if txt and txt.split("\\\\")[0] != FM.horaire(t_):
            mal.append("%s %s" % (n_, txt))
        if txt and t_ >= 24 * 60 and t_ != 24 * 60 and "lendemain" not in txt:
            mal.append(n_ + " lendemain")
    for t1, t2, g_, txt in F_["etapes"]:
        if g_ == "V" and re.fullmatch(r"[\dh min]+", txt) and txt != FM.duree(t2 - t1):
            mal.append("%s %s" % (n_, txt))
    if F_["total"]:
        t1, t2, txt = F_["total"]
        m_ = re.fullmatch(r"\s*(?:(\d+)\s*h)?\s*(?:(\d+)\s*min)?\s*", txt.replace("$", "").split("=")[-1])
        if not m_ or int(m_.group(1) or 0) * 60 + int(m_.group(2) or 0) != t2 - t1:
            mal.append(n_ + " total")
        if sum(e_[1] - e_[0] for e_ in F_["etapes"]) != t2 - t1:
            mal.append(n_ + " étapes")
V.ok(not mal, f"frises : instants dans l'ordre (au moins 1,75 cm entre deux graduations), étiquettes = horaires et durées recalculés, "
     f"« le lendemain » après minuit, étapes dont la somme = total {mal}")
fin_figures()
V.ok(all("otGreen" not in FIG[n_] for n_ in ("a1_enonce", "a5_enonce", "b5_enonce", "x4_enonce")), "figures d'énoncé sans vert")
V.ok(all(not [t_ for t_ in textes(FIG[n_]) if not re.fullmatch(r"\d{1,2}", t_)] for n_ in ("a1_enonce", "a5_enonce")),
     "horloges des énoncés : seulement les nombres du cadran, aucune lecture écrite")
V.fin()
