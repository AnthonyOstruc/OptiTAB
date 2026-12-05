# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Les ions et le pH » (physique-chimie 3e, notion 520).

Chaque clé est recalculée : charge lue dans la formule de l'ion (signe, chiffre), électrons = Z − charge, protons
inchangés, compensation des charges d'une solution ionique (rapport des ions, formule), comparaison des pH à 7 et
entre eux, effet de la dilution (pH vers 7 sans le franchir), précision des outils de mesure face à la plage
demandée, ion révélé par la couleur du précipité (table des tests du cours), conduite de sécurité.
Réalisme : pH des produits dans les fourchettes connues, concentration de la solution D (pH 1,3 ↔ quelques mL
d'acide à 12 mol/L dans 1 L). Schémas : électrons recomptés, échelle de pH à l'échelle, barres de précision.
Structure, parties, niveaux, vrai-faux, énoncé sans vert, largeurs, données absentes du cours et des exercices.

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
    return t.replace("\u00a0", " ").replace("\u202f", " ")


COURS = norm((DOSSIER / "cours_522.txt").read_text(encoding="utf-8"))
SOURCES = norm("".join((DOSSIER / n).read_text(encoding="utf-8") for n in ("cours_522.txt", "exercices.txt", "fiche_460.txt")))
NUM = {"H": 1, "F": 9, "Al": 13, "S": 16, "Cl": 17, "K": 19, "Zn": 30, "Br": 35, "Ag": 47}
# fourchettes de pH usuelles (sources : tables de chimie usuelle)
FOURCHETTE = {"tomate": (4.0, 4.6), "cafe": (4.8, 5.2), "orange": (3.3, 4.2), "lessive": (9.5, 11.5), "sol": (4.5, 6.0)}


def absent(tok):
    motif = re.escape(tok)
    if tok[0].isdigit():
        motif = r"(?<![0-9}])" + motif
    if tok[-1].isdigit():
        motif += r"(?![0-9]|\{,\}[0-9])"
    return re.search(motif, SOURCES) is None


def dans_cours(*morceaux):
    return all(norm(m) in COURS for m in morceaux)


def charge(t):
    """« $\\text{Al}^{3+}$ » → ('Al', +3)."""
    m = re.search(r"\\text\{([A-Z][a-z]?)\}\^\{(\d?)([+-])\}", t)
    n = int(m.group(2) or 1)
    return m.group(1), n if m.group(3) == "+" else -n


def electrons_fig(code):
    return code.count(f"\\fill[{MF.C_E}]")


def nombre(t):
    return float(re.search(r"\$(\d+)(?:\{,\}(\d+))?\$", t).group(0).strip("$").replace("{,}", "."))


V.titre("Structure")
V.structure()
PP = V.QUIZ["parties"]
V.ok([b["parties"] for b in V.QUIZ["quiz"][:3]] == [PP[0:2], PP[2:4], PP[4:6]], "quiz 1 : I-II ; quiz 2 : III-IV ; quiz 3 : V-VI")
V.ok(all({q["partie"] for q in b["questions"]} == set(b["parties"]) for b in V.QUIZ["quiz"][:3]), "chaque quiz couvre exactement ses parties")
V.ok([q["niveau"][0] for q in EXO["questions"]] == list("DDEEEAAA"), "épreuve : niveaux D, D, E, E, E, A, A, A")
V.ok(EXO["parties"] == PP and [q["partie"] for q in EXO["questions"]] == [PP[0], PP[1], PP[2], PP[2], PP[3], PP[4], PP[5], PP[5]],
     "épreuve : les six parties dans l'ordre")
V.ok(EXO["duree"] <= 30 and EXO.get("contexte_figure") == "x_contexte", "épreuve : 30 minutes au plus, tableau des données en figure de contexte")
ROM = ("I", "II", "III", "IV", "V", "VI")
V.ok(len(PP) == 6 and all(f"## {r}. {p}\n" in COURS for r, p in zip(ROM, PP)), "parties = titres des six sections du cours")
V.ok(all("::: attention Erreur fréquente" in q["explication"] and re.search(r"^1\. \*\*.*\n2\. \*\*.*\n3\. \*\*", q["explication"], re.M)
         for q in V.QUESTIONS), "chaque correction : 3 étapes numérotées, un résultat et une erreur fréquente")
V.ok(all("(figure)" in q["explication"] for q in V.QUESTIONS), "chaque correction renvoie à son schéma « (figure) »")
V.ok(all(q.get("figure_corrige") == q["id"] + "_corrige" and q["id"] + "_corrige" in FIG for q in V.QUESTIONS), "un schéma par correction")
ENONCES = {"c4"}
V.ok({q["id"] for q in V.QUESTIONS if q.get("figure")} == ENONCES, "figure d'énoncé : c4")
V.ok(all(Q[i]["figure"] == i + "_enonce" for i in ENONCES), "figures d'énoncé nommées <id>_enonce")
V.ok(all("(figure)" in Q[i]["enonce"] for i in ENONCES) and not any("figure" in q["enonce"] for q in V.QUESTIONS if q["id"] not in ENONCES),
     "les énoncés renvoient à leur figure, et seulement s'il y en a une")
V.ok("otGreen" not in FIG["x_contexte"] and "otGreen" not in FIG["c4_enonce"], "contexte et énoncé c4 sans vert")
V.ok(sum(1 for q in V.QUESTIONS if q["type"] == "vf" and q["reponse"]) == 2
     and sum(1 for q in V.QUESTIONS if q["type"] == "vf" and not q["reponse"]) == 2, "vrai-faux : 2 vrais, 2 faux")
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
for mot in ("potassium", "K}^{+}", "fluorure", "F}^{-}", "Al}^{3+}", "AlCl", "Ag}^{+}", "Zn}^{2+}", "Br}^{-}", "S}^{2-}", "tomate",
            "4{,}2", "café", "3{,}5", "lessive", "10{,}5", "raisin", "myrtille", "bordelaise", "puits", "anti-mousse", "5{,}2",
            "1{,}3", "2{,}3", "0{,}9", "8{,}5", "paillasse", "bicarbonate", "agriculteur"):
    V.ok(absent(mot), f"donnée « {mot} » absente du cours, des exercices et de la fiche")
V.ok(not absent("nitrate d’argent"), "contrôle du balayage : « nitrate d’argent » (cours) est bien trouvé")

# ================================================================== quiz 1
V.titre("Quiz 1 : ions et solutions ioniques")
V.ok(dans_cours("Un ion **positif** (cation) a perdu des électrons", "Un ion **négatif** (anion) a gagné des électrons",
                "(le chiffre $1$ ne s’écrit pas)"), "cours : perte → positif, gain → négatif, chiffre 1 non écrit")
for cle_, qid in (("a1", "a1"), ("a2", "a2"), ("a3", "a3"), ("x1", "x1")):
    Z, na, ni = MF.IONS[cle_]
    sym, q = charge(Q[qid]["enonce"])
    V.ok(NUM[sym] == Z and na == Z and ni == Z - q, f"{qid} : {sym} (Z = {Z}), charge {q:+d} → {ni} électrons")
    V.ok(electrons_fig(FIG[qid + "_corrige"]) == na + ni, f"{qid} : schéma, {na} + {ni} électrons dessinés")
V.cle(Q["a1"], [c == "L’atome a perdu un électron." for c in Q["a1"]["choix"]])
Zf, _, nf = MF.IONS["a2"]
V.vf(Q["a2"], False)                                   # les protons ne changent jamais (Z = 9 pour l'ion)
V.ok(f"$Z = {Zf}$" in Q["a2"]["enonce"] and nf == Zf + 1, "a2 : F⁻ garde 9 protons, 10 électrons")
V.saisies(Q["a3"], MF.IONS["a3"][2])
attendu4 = []
for g in Q["a4"]["gauche"]:
    sym, q = charge(g)
    n = abs(q)
    attendu4.append(f"Il a {'perdu' if q > 0 else 'gagné'} ${n}$ électron{'s' if n > 1 else ''}.")
V.ok(Q["a4"]["droite"] == attendu4, f"a4 : associations recalculées depuis les charges {attendu4}")
V.ok(all(t in FIG["a4_corrige"] for t in ("Ag$^{+}$", "Zn$^{2+}$", "Br$^{-}$", "S$^{2-}$")), "a4 : schéma, les quatre ions")
_, qAl = charge(Q["a5"]["enonce"])
_, qCl = charge(Q["a5"]["enonce"].split("chlorure")[-1])
rapport = qAl // -qCl
V.ok(dans_cours("elle est **électriquement neutre**"), "cours : solution ionique neutre")
V.cle(Q["a5"], [rapport == 3, rapport == 1, qAl + rapport * qCl == 0, False, rapport == 3])
V.ok(FIG["a5_corrige"].count("Cl$^{-}$}") == rapport and FIG["a5_corrige"].count("Al$^{3+}$}") == 1, "a5 : schéma, 1 Al³⁺ et 3 Cl⁻")

# ================================================================== quiz 2
V.titre("Quiz 2 : le pH et sa mesure")
PH = MF.PH
for k, (lo, hi) in FOURCHETTE.items():
    V.ok(lo <= PH[k] <= hi, f"réalisme : pH {k} = {PH[k]} dans [{lo} ; {hi}]")
V.ok(dans_cours("pH **inférieur à $7$** : solution **acide**", "Plus le pH est petit, plus la solution est acide"), "cours : échelle de pH")
V.ok(nombre(Q["b1"]["enonce"]) == PH["tomate"], "b1 : pH 4,2 de l'énoncé = schéma")
V.cle(Q["b1"], [c == ("Acide." if PH["tomate"] < 7 else "Basique.") for c in Q["b1"]["choix"]])
V.vf(Q["b2"], PH["orange"] < PH["cafe"] < 7)
V.ok("$5{,}0$" in Q["b2"]["enonce"] and "$3{,}5$" in Q["b2"]["enonce"], "b2 : valeurs de l'énoncé = schéma")
V.ok(dans_cours("Une solution **basique** contient plus d’ions **hydroxyde** $\\text{HO}^{-}$",
                "diluer une solution basique fait **diminuer** son pH vers $7$"), "cours : base, HO⁻, dilution")
L = PH["lessive"]
V.cle(Q["b3"], [L > 7, L > 7, L < 7, False, L > 7])
V.ok(dans_cours("**Déposer** un petit morceau de papier pH", "**Prélever** une goutte de solution avec une **tige de verre**",
                "**Comparer** la couleur obtenue", "**Rincer** la tige"), "cours : protocole du papier pH")
MOTS = ["soucoupe", "Plonger", "Déposer", "Comparer", "Rincer"]
V.ok(all(m in e for m, e in zip(MOTS, Q["b4"]["etapes"])) and len(MF.ETAPES_B4) == 5
     and all(e.startswith(f"{k}. ") for k, e in enumerate(MF.ETAPES_B4, 1)), "b4 : ordre du protocole, schéma numéroté 1 à 5")
lo, hi = MF.PLAGE_B5
V.ok(f"${str(lo).replace('.', '{,}')}$" in Q["b5"]["enonce"] and f"${str(hi).replace('.', '{,}')}$" in Q["b5"]["enonce"], "b5 : plage 4,5 - 5,5")
V.ok(dans_cours("Le papier pH donne une valeur approchée (à une unité près)", "Pour une mesure précise (au dixième)"),
     "cours : papier pH à l'unité, pH-mètre au dixième")
PRECISION = {"pH-mètre": 0.1, "papier": 1.0}
V.cle(Q["b5"], [c.startswith("Un pH-mètre") and PRECISION["pH-mètre"] < (hi - lo) / 2 <= PRECISION["papier"] for c in Q["b5"]["choix"]])
V.ok(f"({MF.f((hi - lo) * MF.PREC)},0.220)" in FIG["b5_corrige"] and f"({MF.f(1 * MF.PREC)},-0.780)" in FIG["b5_corrige"]
     and f"({MF.f(0.1 * MF.PREC)},-1.780)" in FIG["b5_corrige"], "b5 : barres à l'échelle (plage 1 unité, papier 1 unité, pH-mètre 0,1)")
for nom, p in (("b1", PH["tomate"]), ("b2", PH["orange"]), ("b3", PH["lessive"]), ("x3", PH["D"])):
    V.ok(f"({MF.f(p * MF.PHX)},0.3) circle" in FIG[nom + "_corrige"], f"{nom} : point placé à pH {p} sur l'échelle")

# ================================================================== quiz 3
V.titre("Quiz 3 : tests d'ions et sécurité")
V.ok(dans_cours("Nitrate d’argent → précipité **blanc qui noircit à la lumière** : ion **chlorure**"), "cours : test des ions chlorure")
V.cle(Q["c1"], [c == "Du nitrate d’argent." for c in Q["c1"]["choix"]])
TABLE = {"bleu": "Cu$^{2+}$", "vert": "Fe$^{2+}$", "rouille": "Fe$^{3+}$"}
V.ok(all(TABLE[t[3]] in t[4] for t in MF._cours.TESTS[1:4]) and "Ca$^{2+}$" in MF._cours.TESTS[4][4]
     and "oxalate" in MF._cours.TESTS[4][1], "table des tests du cours : bleu Cu²⁺, vert Fe²⁺, rouille Fe³⁺, oxalate Ca²⁺")
att2 = []
for g in Q["c2"]["gauche"]:
    if "oxalate" in g:
        att2.append("Ca}^{2+}")
    else:
        coul = next(c for c in TABLE if c in g)
        att2.append({"bleu": "Cu}^{2+}", "vert": "Fe}^{2+}", "rouille": "Fe}^{3+}"}[coul])
V.ok(all(a in d for a, d in zip(att2, Q["c2"]["droite"])), "c2 : chaque précipité associé à son ion (table du cours)")
V.ok([MF.COUL_TEST[k] for k, *_ in MF.C2] == [MF._cours.TESTS[i][2] for i in (1, 3, 2, 4)], "c2 : couleurs des précipités = cours")
V.ok(dans_cours("on ne conclut jamais sur un ion à partir de la couleur de la solution seule"), "cours : la couleur seule ne prouve rien")
V.vf(Q["c3"], False)
V.ok(MF.picto_corrosif(0, 0, r=0.9) in FIG["c4_enonce"], "c4 : énoncé = pictogramme corrosif du cours")
V.cle(Q["c4"], [c.startswith("Le produit est corrosif") for c in Q["c4"]["choix"]])
V.ok(dans_cours("les ions $\\text{H}^{+}$ et $\\text{HO}^{-}$ réagissent ensemble pour former de l’eau : le pH se rapproche de $7$"),
     "cours : neutralisation, pH vers 7")
V.ok(nombre(Q["c5"]["enonce"]) == PH["sol"] < 6.0, "c5 : terre à pH 5,2, trop acide pour le blé (optimum 6 à 7,5)")
V.cle(Q["c5"], [c.startswith("Il augmente") for c in Q["c5"]["choix"]])

# ================================================================== épreuve
V.titre("Épreuve : l'acide chlorhydrique du laboratoire")
V.ok("H$^{+}$ et Cl$^{-}$" in FIG["x_contexte"] and "$1{,}3$" in FIG["x_contexte"] and "$Z = 1$" in FIG["x_contexte"]
     and "$Z = 17$" in FIG["x_contexte"] and "rotate around" in FIG["x_contexte"], "contexte : données du tableau et pictogramme corrosif")
c_D = 10 ** -PH["D"]
V_mL = c_D * 1000 / 12
V.ok(2 <= V_mL <= 9, f"réalisme : pH 1,3 ↔ {c_D:.3f} mol/L, soit {V_mL:.1f} mL d'acide à 12 mol/L dans 1 L (« quelques millilitres »)")
V.saisies(Q["x1"], MF.IONS["x1"][2])
_, qH = charge(r"\text{H}^{+}")
_, qC = charge(r"\text{Cl}^{-}")
V.vf(Q["x2"], qH + qC == 0)
V.cle(Q["x3"], [c.startswith("Elle est très acide") and PH["D"] < 2 for c in Q["x3"]["choix"]])
V.cle(Q["x4"], [PH["D"] < nombre(c) < 7 for c in Q["x4"]["choix"]])
V.ok(PH["D_dilue"] == nombre(Q["x4"]["choix"][Q["x4"]["bonne"]]), "x4 : schéma, pH dilué 2,3 = bonne réponse")
V.cle(Q["x5"], [c.startswith("Le papier pH ne donne le pH qu’à une unité près") for c in Q["x5"]["choix"]])
V.cle(Q["x6"], [c == "Avec du nitrate d’argent : un précipité blanc qui noircit à la lumière." for c in Q["x6"]["choix"]])
V.ok(dans_cours("on verse toujours **l’acide dans l’eau**, jamais l’inverse", "On porte des **lunettes** et des **gants**",
                "certains mélanges dégagent des gaz toxiques"), "cours : consignes de sécurité")
V.cle(Q["x7"], [True, False, True, True, False])
V.cle(Q["x8"], [c.startswith("Les ions $\\text{H}^{+}$ réagissent") for c in Q["x8"]["choix"]])

V.fin()
