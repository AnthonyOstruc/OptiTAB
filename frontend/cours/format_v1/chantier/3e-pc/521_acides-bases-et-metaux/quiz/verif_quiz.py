# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Acides, bases et métaux » (physique-chimie 3e, notion 521).

Chaque clé est recalculée : équations lues dans le texte (\ce{…}) puis vérifiées atome par atome et charge par
charge, coefficients (proportion 1 Fe → 2 H⁺), sorte d'entité lue dans la formule (charge, nombre d'atomes),
modèle « avant / après » des ions (H⁺ consommés, Fe²⁺ formés, Cl⁻ spectateurs, neutralité), métaux attaqués
(table METAUX du cours, or et cuivre non attaqués), palier et réactif épuisé lus sur la courbe, effet de la
concentration, teinte du bleu de bromothymol (zone de virage 6,0 - 7,6), dilution d'un acide fort, proportion
des volumes à l'équivalence, consignes de sécurité du cours.
Réalisme : masse de zinc consommée (pH 1,3 → 2,3 dans 20 mL), pH final du TP de magnésium recalculé
(ruban de 2 cm ≈ 20 mg dans 10 mL à pH 0,7 → pH ≈ 1,5), pH d'un soda.
Structure, parties, niveaux, vrai-faux, énoncés sans vert, largeurs, données absentes du cours et des exercices.

    python verif_quiz.py
"""
import math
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
    return t.replace("\u00a0", " ").replace("\u202f", " ")


COURS = norm((DOSSIER / "cours_523.txt").read_text(encoding="utf-8"))
SOURCES = norm("".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_523.txt", "exercices.txt", "fiche_461.txt")))


def absent(tok):
    motif = re.escape(tok)
    if tok[0].isdigit():
        motif = r"(?<![0-9}])" + motif
    if tok[-1].isdigit():
        motif += r"(?![0-9]|\{,\}[0-9])"
    return re.search(motif, SOURCES) is None


def dans_cours(*morceaux):
    return all(norm(m) in COURS for m in morceaux)


# ---------------------------------------------------------------- lecture des équations (mhchem)
def espece(t):
    """« 2 Fe^2+ » → (2, {'Fe': 1}, +2) ; « HO- » → (1, {'H': 1, 'O': 1}, -1)."""
    m = re.fullmatch(r"(\d+)?\s*([A-Za-z0-9]+?)(?:\^?(\d*)([+-]))?", t.strip())
    coef = int(m.group(1) or 1)
    atomes = {}
    for sym, nb in re.findall(r"([A-Z][a-z]?)(\d*)", m.group(2)):
        atomes[sym] = atomes.get(sym, 0) + int(nb or 1)
    ch = 0
    if m.group(4):
        ch = int(m.group(3) or 1) * (1 if m.group(4) == "+" else -1)
    return coef, atomes, ch


def bilan(cote):
    at, ch = {}, 0
    for t in cote.split(" + "):
        c, a, q = espece(t)
        for s, n in a.items():
            at[s] = at.get(s, 0) + c * n
        ch += c * q
    return at, ch


def equation(texte):
    """Première équation \\ce{…} du texte → (bilan gauche, bilan droite, termes)."""
    eq = re.search(r"\\ce\{([^}]*)\}", texte).group(1)
    g, d = eq.split(" -> ")
    return bilan(g), bilan(d), g.split(" + ") + d.split(" + ")


def sorte(t):
    """« $\\text{K}^{+}$ (potassium) » → « Un ion positif. »."""
    m = re.search(r"\\text\{([A-Za-z]+)\}(?:_(\d))?(?:\^\{(\d?)([+-])\})?", t)
    nat = sum(int(nb or 1) for _, nb in re.findall(r"([A-Z][a-z]?)(\d*)", m.group(1))) * int(m.group(2) or 1)
    if m.group(4):
        return "Un ion positif." if m.group(4) == "+" else "Un ion négatif."
    return "Une molécule." if nat > 1 else "Un atome."


def nombre(t):
    return float(re.search(r"\$(\d+)(?:\{,\}(\d+))?\$", t).group(0).strip("$").replace("{,}", "."))


def bbt(p):
    """Teinte du bleu de bromothymol (zone de virage 6,0 - 7,6)."""
    return "jaune" if p < 6.0 else ("bleu" if p > 7.6 else "vert")


V.titre("Structure")
V.structure()
PP = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [PP[0:2], PP[2:4], PP[4:6]], "quiz 1 : I-II ; quiz 2 : III-IV ; quiz 3 : V-VI")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["parties"] == PP and [q["partie"] for q in EXO["questions"]] == [PP[0], PP[1], PP[1], PP[2], PP[3], PP[4], PP[5], PP[5]],
     "épreuve : les six parties dans l'ordre")
V.ok(EXO["duree"] <= 30 and EXO.get("contexte_figure") == "x_contexte", "épreuve : 30 minutes au plus, dispositif en figure de contexte")
ROM = ("I", "II", "III", "IV", "V", "VI")
V.ok(len(PP) == 6 and all(f"## {r}. {p}\n" in COURS for r, p in zip(ROM, PP)), "parties = titres des six sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") == q["id"] + "_corrige" and q["id"] + "_corrige" in FIG for q in V.QUESTIONS), "un schéma par correction")
ENONCES = {"b3", "b4", "x5"}
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == ENONCES, "figures d'énoncé : b3, b4, x5 (courbes à lire)")
V.ok(all(Q[i]["figure"] == i + "_enonce" for i in ENONCES), "figures d'énoncé nommées <id>_enonce")
V.ok(all("(figure)" in Q[i]["enonce"] for i in ENONCES) and not any("figure" in q["enonce"] for q in V.QUESTIONS if q["id"] not in ENONCES),
     "les énoncés renvoient à leur figure, et seulement s'il y en a une")
V.ok(all("otGreen" not in FIG[n] for n in ("x_contexte", "b3_enonce", "b4_enonce", "x5_enonce")), "contexte et énoncés sans vert")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
V.ok({q["type"] for q in V.QUESTIONS} == {"qcm", "vf", "saisie", "multi", "associer", "ordre"}, "les six types de questions")
for q in V.QUESTIONS:
    if q["type"] == "multi":
        V.ok(re.search(r"::: resultat\nVraies : ", q["explication"]) is not None, f"{q['id']} : résultat « Vraies : … »")
V.ok(not any("brevet" in q["enonce"] for q in V.QUESTIONS), "aucun énoncé ne parle du brevet")

V.titre("Largeurs (téléphone)")
from PIL import Image  # noqa: E402
IMG = Path(__file__).resolve().parent / "figures" / "images"
larg = {n: Image.open(IMG / (n + ".png")).size[0] for n in FIG}
V.ok(max(larg.values()) <= 730, f"les {len(FIG)} images font au plus 730 px de large (max {max(larg.values())} px)")

V.titre("Données")
for mot in ("trombone", "lame de fer", "sulfate de cuivre", "potassium", "K}^{+}", "text{O}_2", "text{Ag}", "chaînette", "limaille",
            "bague", "poudre de zinc", "1{,}3", "2{,}3", "0{,}6", "soda", "2{,}5", "12{,}5", "Léa", "spirale", "0{,}7", "1{,}5",
            "paillasse", "allumette"):
    V.ok(absent(mot), f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(not absent("détonation"), "contrôle du balayage : « détonation » (cours) est bien trouvé")

# ================================================================== quiz 1
V.titre("Quiz 1 : l'acide et le fer, les équations")
V.ok(dans_cours("un **précipité vert** apparaît. La solution contient des ions **fer II** $\\text{Fe}^{2+}$"), "cours : soude → précipité vert → Fe²⁺")
V.ok(MF.FE2_LIQ in FIG["a1_corrige"] and MF.FE2_PREC in FIG["a1_corrige"]
     and f"precipite=\"{MF.FE2_PREC}\"" in (Path(MF._cours.__file__).read_text(encoding="utf-8")), "a1 : couleurs du tube = celles du cours")
V.cle(Q["a1"], [c.startswith("Des ions fer II $") for c in Q["a1"]["choix"]])
V.ok(dans_cours("on dit qu’ils sont **spectateurs**"), "cours : ions chlorure spectateurs")
AV, AP, nFe = MF.AVANT, MF.APRES, MF.FE_REAGI
(gF, dF, _) = equation(COURS[COURS.index("## I."):])
cH = 2                                             # coefficient de H⁺ lu ci-dessous
_, _, termes = equation(Q["a3"]["enonce"])
cH = espece(termes[1])[0]
V.ok(AP["H+"] == AV["H+"] - cH * nFe and AP["Fe2+"] == nFe and AP["Cl-"] == AV["Cl-"], "a2 : modèle, 6 − 2 × 2 = 2 H⁺, 2 Fe²⁺ formés, Cl⁻ inchangés")
V.ok(all(sum(MF.CHARGE[k] * n for k, n in d.items()) == 0 for d in (AV, AP)), "a2 : modèle neutre avant et après")
V.ok(FIG["a2_corrige"].count("{H$^{+}$};") == AV["H+"] + AP["H+"] and FIG["a2_corrige"].count("{Cl$^{-}$};") == AV["Cl-"] + AP["Cl-"]
     and FIG["a2_corrige"].count("{Fe$^{2+}$};") == AP["Fe2+"], "a2 : schéma, ions dessinés un par un (8 H⁺, 12 Cl⁻, 2 Fe²⁺)")
V.vf(Q["a2"], AP["Cl-"] < AV["Cl-"])
V.ok(gF == dF and gF[1] == 2, "cours : Fe + 2 H⁺ → Fe²⁺ + H₂ ajustée (atomes et charge +2)")
V.saisies(Q["a3"], 5 * cH)
V.ok("$5$" in Q["a3"]["enonce"] and "{$10$}" in FIG["a3_corrige"], "a3 : 5 atomes de fer, 10 ions H⁺ dans le schéma")
V.ok(dans_cours("Un **atome** est seul et neutre", "Un **ion** porte une charge", "Une **molécule** est un assemblage d’atomes, neutre"),
     "cours : atome, ion, molécule")
V.ok([sorte(g) for g in Q["a4"]["gauche"]] == Q["a4"]["droite"], f"a4 : sortes recalculées depuis les formules {Q['a4']['droite']}")
V.ok([l[1] for l in MF.A4] == [d[3:-1].lower() if d.startswith("Un ") else d[4:-1] for d in Q["a4"]["droite"]], "a4 : schéma = associations")
(g5, d5, t5) = equation(Q["a5"]["enonce"])
V.ok(g5 == d5, f"a5 : équation ajustée, atomes {g5[0]} et charge {g5[1]:+d} de chaque côté")
sortes5 = ["atome" if espece(t)[2] == 0 else "ion" for t in t5]
V.cle(Q["a5"], [sortes5 == ["atome", "ion", "ion", "atome"], g5[0] == d5[0], g5[1] == 4 and d5[1] == 2,
                any(espece(t)[1] == {"H": 2} and espece(t)[2] == 0 for t in t5), "sulfate" not in "".join(t5)])
V.ok(FIG["a5_corrige"].count("($+2$)") == 2 and FIG["a5_corrige"].count("($0$)") == 2, "a5 : schéma, charges 0 / +2 / +2 / 0")

# ================================================================== quiz 2
V.titre("Quiz 2 : les métaux et le pH pendant la réaction")
V.ok(dans_cours("L’acide chlorhydrique attaque le **fer**, le **zinc** et l’**aluminium**", "Il n’attaque **pas le cuivre** (ni l’or, ni l’argent)"),
     "cours : fer, zinc, aluminium attaqués ; cuivre, or, argent non")
ATT = MF.ATTAQUES
V.ok(ATT == {"zinc", "fer", "aluminium"} and "cuivre" not in ATT, "table METAUX du cours : zinc, fer, aluminium attaqués, cuivre non")
V.cle(Q["b1"], [next(m for m in MF.METAUX_B1 if m in c.lower() or (m == "or" and " or." in c)) in ATT for c in Q["b1"]["choix"]])
V.ok(FIG["b1_corrige"].count("line join=round] ") == len([m for m in MF.METAUX_B1 if m in ATT]), "b1 : schéma, 3 coches pour les métaux attaqués")
V.vf(Q["b2"], "or" not in ATT)                    # bulles → métal attaqué → pas de l'or
pts = MF.PH_ZN
fin = pts[-1][1]
palier = next(t for k, (t, p) in enumerate(pts) if all(q == fin for _, q in pts[k:]))
V.ok(all(b[1] <= a[1] for a, b in zip(pts[1:], pts)), "courbe du zinc : pH croissant puis constant")
V.saisies(Q["b3"], palier)
V.ok(palier == 15 and "(axis cs:15,0)" in FIG["b3_corrige"], "b3 : palier dès 15 min, repéré sur le schéma")
coords = " ".join(f"({t},{p})" for t, p in pts)
V.ok(all(coords in FIG[n] for n in ("b3_enonce", "b3_corrige", "b4_enonce")), "b3, b4 : courbe tracée avec les données")
V.ok(nombre(Q["b4"]["enonce"].split("vaut")[1]) == fin and f"${MF.fr(pts[0][1])}$" in Q["b3"]["explication"], "b4 : pH final 2,3 = courbe")
V.ok(dans_cours("si le pH final reste inférieur à $7$, il reste des ions $\\text{H}^{+}$, c’est donc le métal qui a été entièrement consommé"),
     "cours : pH final < 7 → métal épuisé")
V.cle(Q["b4"], [c == ("Le zinc." if fin < 7 else "Les ions $\\text{H}^{+}$.") for c in Q["b4"]["choix"]])
c0, c1 = 10 ** -pts[0][1], 10 ** -fin
m_zn = (c0 - c1) / 2 * 0.020 * 65.4 * 1000
V.ok(10 <= m_zn <= 100, f"réalisme : {m_zn:.0f} mg de poudre de zinc consommés dans 20 mL (une pincée)")
V.ok(dans_cours("Avec un acide plus concentré (plus d’ions $\\text{H}^{+}$ dans le même volume, pH plus petit), l’effervescence est plus vive"),
     "cours : acide plus concentré → effervescence plus vive")
V.ok(nombre(Q["b5"]["enonce"]) == MF.PH_ZN_CONC < pts[0][1], "b5 : pH 0,6 < 1,3, acide plus concentré")
V.cle(Q["b5"], [c.startswith("L’effervescence est plus vive") for c in Q["b5"]["choix"]])
V.ok(MF.B5_BULLES[1] > MF.B5_BULLES[0], "b5 : schéma, plus de bulles avec l'acide concentré")

# ================================================================== quiz 3
V.titre("Quiz 3 : la neutralisation et la sécurité")
V.ok(dans_cours("il devient **jaune** (milieu acide)", "le virage au **vert** : la solution est neutre (pH $= 7$)", "il devient **bleu** (milieu basique)"),
     "cours : bleu de bromothymol jaune / vert / bleu")
V.ok([b[0] for b in MF.BBT] == ["jaune", "vert", "bleu"], "schéma c1 : teintes du cours")
V.ok(2.3 <= MF.PH_SODA <= 3.5 and nombre(Q["c1"]["enonce"]) == MF.PH_SODA, "réalisme : soda de pH 2,5 (sodas : 2,3 à 3,5)")
V.cle(Q["c1"], [c[:-1].lower() == bbt(MF.PH_SODA) for c in Q["c1"]["choix"]])
V.ok(dans_cours("Diluer un acide avec de l’eau le rend moins acide, mais son pH reste inférieur à $7$"), "cours : diluer n'est pas neutraliser")
ph_dilue = -math.log10(10 ** -2 / 10)
V.ok(abs(ph_dilue - 3) < 1e-9 and "pH $2$ passe à pH $3$" in Q["c2"]["explication"], "c2 : acide fort de pH 2 dilué 10 fois → pH 3 (< 7)")
V.vf(Q["c2"], False)
V.ok(dans_cours("**Ajouter** quelques gouttes de **bleu de bromothymol**", "**Verser** la soude goutte à goutte en agitant", "**Observer** le virage au **vert**"),
     "cours : protocole de la neutralisation")
MOTS = ["bécher", "bleu de bromothymol", "goutte à goutte", "vert", "volume"]
V.ok(all(m in e for m, e in zip(MOTS, Q["c3"]["etapes"])) and all(m in e for m, e in zip(MOTS, MF.ETAPES_C3))
     and all(e.startswith(f"{k}. ") for k, e in enumerate(MF.ETAPES_C3, 1)), "c3 : ordre du protocole, schéma numéroté 1 à 5")
va, vs, va2 = MF.NEUTRA
V.saisies(Q["c4"], vs * va2 / va)
V.ok(f"${va}$" in Q["c4"]["enonce"] and "$12{,}5$" in Q["c4"]["enonce"] and f"${va2}$" in Q["c4"]["enonce"], "c4 : données de l'énoncé = schéma")
V.ok(dans_cours("**Porter** des lunettes de protection et des gants", "versant toujours l’acide (ou la base) dans l’eau, jamais l’inverse",
                "**Rincer** abondamment à l’eau en cas de projection sur la peau", "comme l’acide chlorhydrique concentré ou la soude, sont **corrosives**"),
     "cours : règles de sécurité, soude corrosive")
V.cle(Q["c5"], [True, False, True, False, True])

# ================================================================== épreuve
V.titre("Épreuve : le TP de magnésium")
n_mg = 0.02 / 24.3 * 1000                       # ruban de 2 cm à 1 g/m = 0,02 g → mmol
n_h0 = 10 ** -0.7 * 10                              # mmol d'ions H⁺ dans 10 mL à pH 0,7
reste = n_h0 - 2 * n_mg
ph_fin = -math.log10(reste / 10)
V.ok(reste > 0 and abs(ph_fin - MF.PH_MG[-1][1]) < 0.1, f"réalisme : il reste {reste:.2f} mmol d'ions H⁺, pH final {ph_fin:.2f} ≈ 1,5 (magnésium épuisé)")
V.ok(MF.PH_MG[0][1] == 0.7 and "$0{,}7$" in EXO["contexte"] and "$2$ cm" in EXO["contexte"] and "$10$ mL" in EXO["contexte"],
     "contexte : ruban de 2 cm, 10 mL, pH 0,7 = données de la courbe")
V.ok("$2$ cm" in FIG["x_contexte"] and "$10$ mL, pH $0{,}7$" in FIG["x_contexte"], "contexte : schéma légendé avec les données")
V.ok(dans_cours("Le dihydrogène produit une **détonation** à l’approche d’une flamme. C’est le dioxygène qui **rallume** une bûchette incandescente"),
     "cours : test du dihydrogène")
V.cle(Q["x1"], [c.startswith("Du dihydrogène") for c in Q["x1"]["choix"]])
cH2, atH2, qH2 = espece("H2")
V.vf(Q["x2"], sum(atH2.values()) == 2 and qH2 == 0)
V.ok(dans_cours("$$\\ce{Mg + 2 H+ -> Mg^2+ + H2}$$"), "cours : équation du magnésium")
coef = next(k for k in range(1, 5) if bilan(f"Mg + {k} H+") == bilan("Mg^2+ + H2"))
V.saisies(Q["x3"], coef)
V.ok("{\\color{otGreenDark}2} H$^{+}$" in FIG["x3_corrige"], "x3 : coefficient 2 en vert sur le schéma")
V.cle(Q["x4"], [next(m for m in ("cuivre", "fer", "aluminium", "zinc") if m in c) not in ATT for c in Q["x4"]["choix"]])
coordsM = " ".join(f"({t},{p})" for t, p in MF.PH_MG)
V.ok(coordsM in FIG["x5_enonce"] and coordsM in FIG["x5_corrige"], "x5 : courbe tracée avec les données")
paM = next(t for k, (t, p) in enumerate(MF.PH_MG) if all(q == MF.PH_MG[-1][1] for _, q in MF.PH_MG[k:]))
V.ok(paM == 3 and "en $3$ minutes" in Q["x5"]["explication"] and "(axis cs:3,0)" in FIG["x5_corrige"], "x5 : palier dès 3 min")
V.cle(Q["x5"], [c.startswith("Le pH augmente de $0{,}7$ à $1{,}5$") for c in Q["x5"]["choix"]])
pF = MF.PH_MG[-1][1]
V.cle(Q["x6"], [bbt(pF) == "jaune", bbt(9) == "jaune", True, bbt(7) == "vert", False])
V.ok(dans_cours("Le dihydrogène formé par l’attaque des métaux est **inflammable**"), "cours : dihydrogène inflammable")
V.cle(Q["x7"], [c.startswith("Le dihydrogène est inflammable") for c in Q["x7"]["choix"]])
V.ok(MF.picto_inflammable(0, 0, 0.62) in FIG["x7_corrige"] and MF.picto_corrosif(0, 0, 0.55) in FIG["x8_corrige"], "x7, x8 : pictogrammes du cours")
V.cle(Q["x8"], [c.startswith("Refuser : la soude concentrée est corrosive") for c in Q["x8"]["choix"]])

V.fin()
