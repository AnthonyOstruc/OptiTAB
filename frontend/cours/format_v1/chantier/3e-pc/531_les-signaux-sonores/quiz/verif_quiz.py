# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Les signaux sonores » (physique-chimie 3e, notion 531).

Chaque clé est recalculée ou relue dans le cours : un son naît d'une vibration, pas de son dans le vide,
d = v × t (340 m/s dans l'air, 5 000 m/s dans l'acier), f = 1 / T avec T en secondes, hauteur et fréquence,
infrasons / sons audibles / ultrasons (20 Hz et 20 kHz), sonomètre et décibels, seuils de 85 dB et 120 dB,
écho d = v × t / 2 (air et corps humain). Épreuve : la sirène de la mairie. Réalisme des valeurs.
Structure, parties, niveaux, vrai-faux, schémas d'énoncé sans vert et sans réponse, largeurs, données absentes
du cours, des exercices et de la fiche.

    python verif_quiz.py
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, MF = V.Q, V.FIGM
FIG = MF.FIGURES
EXO = V.QUIZ["quiz"][3]
DOSSIER = Path(__file__).resolve().parents[1]


def norm(t):
    return t.replace(" ", " ").replace(" ", " ")


COURS = norm((DOSSIER / "cours_533.txt").read_text(encoding="utf-8"))
SOURCES = norm("".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_533.txt", "exercices.txt", "fiche_471.txt")))


def absent(tok):
    """Donnée absente des sources (un nombre n'est pas confondu avec un autre : 0,4 ≠ 0,40, 14 ≠ 0,14)."""
    motif = re.escape(tok)
    if tok[0].isdigit():
        motif = r"(?<![0-9}{])(?<!\\,)(?<!\{,\})" + motif
    if tok[-1].isdigit():
        motif += r"(?![0-9]|\{,\}[0-9]|\\,[0-9])"
    return re.search(motif, SOURCES) is None


def dans_cours(*morceaux):
    return all(norm(m) in COURS for m in morceaux)


fr = MF.fr


def num(t):
    return float(t.replace(",", ".").replace(" ", ""))


def proche(a, b, tol=1e-9):
    return abs(a - b) < tol


def classe(fq):
    if fq < 20:
        return "Infrason"
    if fq > 20000:
        return "Ultrason"
    return "Son audible grave" if fq < 1000 else "Son audible aigu"


ENONCES = {"b5", "c5"}
VA, VAC, VC = MF.V_AIR, MF.V_ACIER, MF.V_CORPS

V.titre("Structure")
V.structure()
PP = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [PP[0:2], PP[2:3], PP[3:5]], "quiz 1 : I-II ; quiz 2 : III ; quiz 3 : IV-V")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for b in V.QUIZ["quiz"][:3] for q in b["questions"]] == list("DDEEA" "DEEEA" "DEEEA"), "niveaux : D D E E A, puis D E E E A (×2)")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["parties"] == PP and [q["partie"] for q in EXO["questions"]] == [PP[0], PP[1], PP[2], PP[2], PP[3], PP[3], PP[4], PP[4]],
     "épreuve : les cinq parties dans l'ordre")
V.ok(EXO["duree"] <= 30 and EXO.get("contexte_figure") == "x_contexte", "épreuve : 30 minutes au plus, schéma de contexte")
ROM = ("I", "II", "III", "IV", "V")
V.ok(len(PP) == 5 and all(f"## {r}. {p}\n" in COURS for r, p in zip(ROM, PP)), "parties = titres des cinq sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"].split("\n")[0] for q in V.QUESTIONS), "chaque correction renvoie à son schéma dès l'étape 1")
V.ok(all(q.get("figure_corrige") == q["id"] + "_corrige" and q["id"] + "_corrige" in FIG for q in V.QUESTIONS), "un schéma par correction")
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == ENONCES, f"schémas d'énoncé seulement là où il y a des relevés ou une situation à lire : {sorted(ENONCES)}")
V.ok(all(q["figure"] == q["id"] + "_enonce" and "(figure)" in q["enonce"] for q in V.QUESTIONS if q.get("figure")), "chaque énoncé à schéma y renvoie")
V.ok(not any("(figure)" in q["enonce"] for q in V.QUESTIONS if not q.get("figure")), "aucun énoncé sans schéma n'y renvoie")
V.ok(all("otGreen" not in FIG[q["figure"]] and "green" not in FIG[q["figure"]] for q in V.QUESTIONS if q.get("figure")),
     "schémas d'énoncé sans vert (aucune réponse)")
V.ok("(figure)" in EXO["contexte"] and "otGreen" not in FIG["x_contexte"] and "green" not in FIG["x_contexte"], "contexte : renvoie au schéma, sans vert")
V.ok(all("otGreen" in FIG[q["id"] + "_corrige"] for q in V.QUESTIONS), "chaque schéma de correction porte la réponse en vert")
V.ok("green" not in MF.PREAMBULE_EXTRA.replace("otGreenDark", ""), "styles : légendes sans vert (vert réservé aux réponses)")
V.ok("allerQ/.style={red" in MF.PREAMBULE_EXTRA and "retourQ/.style={blue" in MF.PREAMBULE_EXTRA, "son émis en rouge, écho en bleu")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
V.ok({q["type"] for q in V.QUESTIONS} == {"qcm", "vf", "saisie", "multi", "associer", "ordre"}, "les six types de questions")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        V.ok(re.search(r"::: resultat\nVraies : ", q["explication"]) is not None, f"{q['id']} : résultat « Vraies : … »")
V.ok(not any("brevet" in (q["enonce"] + q["explication"]) for q in V.QUESTIONS) and "brevet" not in EXO["contexte"], "jamais le mot « brevet »")
V.ok(not any(re.search(r"(premi|deuxi|troisi|derni)[eè]re? (proposition|réponse|affirmation)", q["explication"]) for q in V.QUESTIONS),
     "aucune correction ne désigne un choix par sa place")

V.titre("Largeurs (téléphone)")
from PIL import Image  # noqa: E402
IMG = Path(__file__).resolve().parent / "figures" / "images"
larg = {n: Image.open(IMG / (n + ".png")).size[0] for n in FIG}
V.ok(max(larg.values()) <= 730, f"les {len(FIG)} images font au plus 730 px de large (max {max(larg.values())} px)")

V.titre("Données")
for mot in ("triangle", "Noah", "feu d’artifice", "2{,}2", "748", "Zoé", "Tom", "680", "0{,}14", "800", "0{,}8", "1\\,250", "flûte à bec",
            "12", "65", "9\\,500", "48", "0{,}2", "57", "tronçonneuse", "98", "62", "lave-vaisselle", "47", "bibliothèque", "35",
            "Inès", "gymnase", "42{,}5", "1\\,540", "0{,}13", "0{,}000\\,13", "sirène", "Maëlle", "mairie", "1{,}7", "1\\,700", "118", "72",
            "9{,}6", "625", "1{,}6", "0{,}001\\,6", "144", "carrière", "136", "272", "5{,}8", "0{,}4"):
    V.ok(absent(mot), f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(not absent("440") and not absent("2{,}5") and not absent("falaise"), "contrôle du balayage : « 440 », « 2,5 », « falaise » bien trouvés")

# ================================================================== quiz 1
V.titre("Quiz 1 : production et propagation du son")
V.ok(dans_cours("Un son est produit par un objet qui **vibre**", "la vibration de l’air fait vibrer le tympan, et le cerveau interprète ce signal"),
     "cours : vibration, tympan, cerveau")
V.cle(Q["a1"], [c == "Il vibre." for c in Q["a1"]["choix"]])
V.ok(dans_cours("Il ne se propage **pas dans le vide**, car il n’y a rien à faire vibrer."), "cours : pas de son dans le vide")
V.vf(Q["a2"], False)
V.ok(dans_cours("environ $340$ m/s dans l’air", "environ $5\\,000$ m/s dans l’acier"), "cours : 340 m/s dans l'air, 5 000 m/s dans l'acier")
t3 = MF.A3["t"]
V.saisies(Q["a3"], VA * t3)
V.ok([num(r) for r in Q["a3"]["refusees"]] == [round(VA / t3, 1), round(1500 * t3, 6), round(VA * t3 / 2, 6)], "a3 : refusées, v ÷ t, vitesse dans l'eau, division par 2")
V.ok(f"{fr(VA * t3, 0)}$ m" in FIG["a3_corrige"] and f"${fr(t3)}$ s" in Q["a3"]["enonce"], "a3 : 748 m dans la correction, 2,2 s dans l'énoncé")
V.ok(Q["a4"]["etapes"] == MF.A4, "a4 : vibration de la corde, de l'air, du tympan, puis le cerveau")
V.ok(all(e[0].lower() + e[1:-1] in FIG["a4_corrige"] for e in MF.A4), "a4 : les quatre étapes dans le schéma")
d5 = MF.A5["d"]
tr, ta = d5 / VAC, d5 / VA
c5a = Q["a5"]["choix"]
V.cle(Q["a5"], ["d’abord le son transmis par le rail" in c5a[0] and tr < ta, "plus vite dans l’air" in c5a[1] and VA > VAC,
                f"${fr(ta, 0)}$ s" in c5a[2] and proche(ta, 2), "en même temps" in c5a[3] and proche(tr, ta),
                f"${fr(tr, 2)}$ s" in c5a[4] and abs(tr - 0.14) < 0.005])
V.ok(f"${d5}$ m" in Q["a5"]["enonce"] and "quinze fois" in Q["a5"]["explication"] and 14.5 < VAC / VA < 15.5, "a5 : 680 m, acier ≈ 15 fois plus rapide")

# ================================================================== quiz 2
V.titre("Quiz 2 : fréquence et hauteur")
V.ok(dans_cours("en **hertz** (Hz)", "$$f = \\dfrac{1}{T}$$"), "cours : f = 1 / T en hertz")
V.cle(Q["b1"], [c == "Le hertz (Hz)." for c in Q["b1"]["choix"]])
V.ok(dans_cours("plus la fréquence est grande, plus le son est **aigu**"), "cours : grande fréquence, son aigu")
V.vf(Q["b2"], MF.B2["f_kHz"] * 1000 > MF.B2["f_Hz"])
T3 = MF.B3["T_ms"]
V.saisies(Q["b3"], round(1000 / T3, 6))
V.ok([num(r) for r in Q["b3"]["refusees"]] == [1 / T3, T3 * 1000, T3 / 1000], "b3 : refusées, ms non convertie, µs, période")
V.ok(dans_cours("entre environ $20$ Hz et $20\\,000$ Hz ($20$ kHz)"), "cours : sons audibles de 20 Hz à 20 kHz")
V.ok(Q["b4"]["droite"] == [classe(fq) for fq, _, _ in MF.B4] and len(set(Q["b4"]["droite"])) == 4, "b4 : classement recalculé (20 Hz, 20 kHz)")
V.ok(Q["b4"]["gauche"] == [t for _, t, _ in MF.B4] and all(t in FIG["b4_corrige"] for _, t, _ in MF.B4), "b4 : fréquences de l'énoncé = fréquences du schéma")
(TA, aA), (TB, aB) = MF.B5["A"], MF.B5["B"]
fa, fb = 1000 / TA, 1000 / TB
c5b = Q["b5"]["choix"]
V.cle(Q["b5"], ["plus grave" in c5b[0] and fa < fb, f"${MF.nb(TA)}$ ms" in c5b[1], "$0{,}2$ Hz" in c5b[2] and proche(1 / TB * 1000, fb / 1000 * 1000) and False,
                f"${fr(fb, 0)}$ Hz" in c5b[3], "audibles" in c5b[4] and 20 < fb < fa < 20000])
V.ok(proche(MF.B5["tmax"] / TA, 5) and proche(MF.B5["tmax"] / TB, 2), "b5 : 5 motifs et 2 motifs entiers en 10 ms")
V.ok("$T =" not in FIG["b5_enonce"] and f"$T = {MF.nb(TA)}$ ms" in FIG["b5_corrige"] and f"$T = {MF.nb(TB)}$ ms" in FIG["b5_corrige"],
     "b5 : périodes seulement dans la correction")

# ================================================================== quiz 3
V.titre("Quiz 3 : niveau sonore et écho")
V.ok(dans_cours("Il se mesure avec un **sonomètre** et s’exprime en **décibels** (dB)."), "cours : sonomètre, décibels")
V.cle(Q["c1"], [c.startswith("Avec un sonomètre, en décibels") for c in Q["c1"]["choix"]])
V.ok(dans_cours("À partir de $85$ dB environ, une exposition prolongée est **dangereuse**", "Vers $120$ dB, le son devient douloureux"), "cours : seuils de 85 dB et 120 dB")
niv = [int(re.search(r"\$(\d+)\$ dB", c).group(1)) for c in Q["c2"]["choix"]]
V.cle(Q["c2"], [n > 85 for n in niv])
V.ok(sum(n > 85 for n in niv) == 1 and niv == [v for _, v in MF.C2], "c2 : un seul bruit au-dessus de 85 dB, niveaux du schéma")
V.ok(dans_cours("Un son grave peut être très fort, et un son aigu très faible."), "cours : hauteur et niveau indépendants")
V.vf(Q["c3"], True)
(Ta, aa), (Tg, ag) = MF.C3["aigu"], MF.C3["grave"]
V.ok(Ta < Tg and aa < ag, "c3 : le son aigu a la plus petite période et la plus petite amplitude")
V.ok(dans_cours("$$d = \\dfrac{v \\times t}{2}$$"), "cours : d = v × t / 2")
t4 = MF.C4["t"]
V.saisies(Q["c4"], VA * t4 / 2)
V.ok([num(r) for r in Q["c4"]["refusees"]] == [VA * t4, 1500 * t4 / 2, VA / t4], "c4 : refusées, sans division, eau, v ÷ t")
d5c = VC * MF.C5["t_ms"] / 1000 / 2
c5c = Q["c5"]["choix"]
V.cle(Q["c5"], ["200" in c5c[0] and proche(round(VC * MF.C5["t_ms"]), 200) and False, "inaudibles" in c5c[1], "l’aller et le retour" in c5c[2],
                "que pour un écho dans l’air" in c5c[3] and False, f"${round(d5c * 100)}$ cm" in c5c[4] and abs(d5c * 100 - 10) < 0.5])
V.ok(dans_cours("L’échographie médicale utilise l’écho d’ultrasons"), "cours : échographie par écho d'ultrasons")
V.ok("$0{,}13$ ms" in FIG["c5_enonce"] and "1\\,540" in FIG["c5_enonce"] and "10$ cm" not in FIG["c5_enonce"] and "0{,}10" not in FIG["c5_enonce"]
     and "0{,}10$ m" in FIG["c5_corrige"], "c5 : données dans l'énoncé, distance seulement dans la correction")

# ================================================================== épreuve
V.titre("Épreuve : la sirène de la mairie")
X = MF.X
T, n = X["T"], X["n"]
V.ok(all(t in EXO["contexte"] for t in (f"${fr(X['d'] / 1000)}$ km", f"${X['L_agent']}$ dB", f"${X['L_maelle']}$ dB", f"${VA}$ m/s")), "contexte : distance, niveaux, vitesse")
V.ok(f"${n}$ motifs : ${fr(n * T)}$ ms" in FIG["x_contexte"] and "$T =" not in FIG["x_contexte"], "contexte : six motifs en 9,6 ms, période non donnée")
V.ok(proche((T / 4 + n * T) % T, T / 4, 1e-6) and T / 4 + n * T <= 10 + 1e-9, "contexte : la cote va d'un maximum à un maximum, dans le cadre")
V.ok(300 < 1000 / T < 1500 and 100 < X["L_agent"] < 130 and 60 < X["L_maelle"] < 85, "réalisme : sirène vers 600 Hz, 118 dB tout près, 72 dB à 1,7 km")
V.cle(Q["x1"], [c.startswith("La membrane") for c in Q["x1"]["choix"]])
V.vf(Q["x2"], X["d"] / VA < 1)
V.ok(proche(X["d"] / VA, 5) and f"{fr(X['d'] / VA, 0)}$ s" in FIG["x2_corrige"], "x2 : 5 s")
f3 = 1000 / (n * T / n)
V.saisies(Q["x3"], round(f3, 6))
V.ok([num(r) for r in Q["x3"]["refusees"]] == [1 / T, T, round(1000 / (n * T), 1)], "x3 : refusées, ms non convertie, période, six motifs")
V.ok(f"{fr(n * T)}$ ms" in Q["x3"]["enonce"] and "(figure)" not in Q["x3"]["enonce"], "x3 : 9,6 ms dans l'énoncé")
V.cle(Q["x4"], [c.startswith("Oui : sa fréquence") and 20 < f3 < 20000 for c in Q["x4"]["choix"]])
V.ok(f"${fr(f3, 0)}$ Hz" in Q["x4"]["choix"][0], "x4 : 625 Hz")
V.cle(Q["x5"], [c.startswith("Ce niveau dépasse") and 85 < X["L_agent"] < 120 for c in Q["x5"]["choix"]])
c6 = Q["x6"]["choix"]
V.ok(dans_cours("Deux sources identiques de $80$ dB ne donnent pas $160$ dB, mais seulement $83$ dB environ",
                "réduisent le niveau sonore de $20$ à $30$ dB"), "cours : décibels non additifs, bouchons de 20 à 30 dB")
V.cle(Q["x6"], ["affaibli" in c6[0] and X["L_maelle"] < X["L_agent"], "sous le seuil de danger" in c6[1] and X["L_maelle"] < 85,
                f"${2 * X['L_maelle']}$ dB" in c6[2] and False, "de $20$ à $30$ dB" in c6[3], "plus grave" in c6[4] and False])
t7 = X["t7"]
dm = VA * t7 / 2
V.saisies(Q["x7"], dm)
V.ok([num(r) for r in Q["x7"]["refusees"]] == [VA * t7, VA / t7, 1500 * t7 / 2], "x7 : refusées, sans division, v ÷ t, eau")
V.ok(f"${fr(dm, 0)}$ m" in Q["x8"]["enonce"], "x8 : 136 m (réponse de x7) rappelé dans l'énoncé suivant")
V.cle(Q["x8"], [c == f"${fr(2 * dm / VA)}$ s" for c in Q["x8"]["choix"]])
V.ok(Q["x8"]["choix"][1:] == [f"${fr(dm / VA)}$ s", f"${fr((X['d'] + 2 * dm) / VA)}$ s", f"${fr(X['d'] / VA, 0)}$ s"],
     "x8 : distracteurs, détour compté une fois, durée totale, son direct")
V.ok(proche(2 * dm / VA, t7), "x8 : le retard de l'écho égale la durée de l'écho de x7 (même position de Maëlle)")

V.fin()
