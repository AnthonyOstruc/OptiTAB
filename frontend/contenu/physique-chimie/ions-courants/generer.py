# -*- coding: utf-8 -*-
"""Page « Les ions : liste, formules, charges et tests » (physique-chimie/ions-courants).

    python -I -X utf8 generer.py

Écrit formulaire.md (ne pas le modifier à la main : modifier ce script et le relancer).
Les formules des composés ioniques et les équations de dissolution sont CALCULÉES
à partir des charges des ions (électroneutralité), puis comparées aux formules
attendues : une erreur de charge ou de recopie arrête le script.
Programmes : Seconde (ions monoatomiques, électroneutralité, formule d'un composé
ionique ; H+, Na+, K+, Ca2+, Mg2+, Cl-, F-) ; Première (dissolution des solides
ioniques, notations (s) et (aq), concentration des ions) ; cycle 4 (tests).
"""
import json
import re
from math import gcd
from pathlib import Path

ICI = Path(__file__).resolve().parent
NBSP, NNBSP = chr(0xA0), chr(0x202F)


class Ion:
    def __init__(self, nom, base, charge, poly=False, dans_compose=None, ou=""):
        self.nom, self.base, self.charge, self.poly, self.ou = nom, base, charge, poly, ou
        self.dans_compose = dans_compose or base   # HO- s'écrit OH dans NaOH, Ca(OH)2

    def latex(self, n=1):
        """« $\\mathrm{SO_4^{2-}}$ », ou « $3\\,\\mathrm{SO_4^{2-}}$ » pour n = 3."""
        q = abs(self.charge)
        signe = "+" if self.charge > 0 else "-"
        exposant = signe if q == 1 else f"{{{q}{signe}}}"
        nombre = f"{n}\\," if n > 1 else ""
        return f"${nombre}\\mathrm{{{self.base}^{exposant}}}$"

    def texte(self):
        """Formule en texte simple (questions fréquentes, textes alternatifs)."""
        base = re.sub(r"_\{?(\d+)\}?", r"\1", self.base)
        q = abs(self.charge)
        return f"{base}{'' if q == 1 else q}{'+' if self.charge > 0 else '−'}"


# ---------------------------------------------------------------- données
CATIONS = [
    Ion("hydrogène", "H", 1, ou="colonne 1 : perd 1 électron"),
    Ion("lithium", "Li", 1, ou="colonne 1 : perd 1 électron"),
    Ion("sodium", "Na", 1, ou="colonne 1 : perd 1 électron"),
    Ion("potassium", "K", 1, ou="colonne 1 : perd 1 électron"),
    Ion("magnésium", "Mg", 2, ou="colonne 2 : perd 2 électrons"),
    Ion("calcium", "Ca", 2, ou="colonne 2 : perd 2 électrons"),
    Ion("baryum", "Ba", 2, ou="colonne 2 : perd 2 électrons"),
    Ion("aluminium", "Al", 3, ou="colonne 13 : perd 3 électrons"),
    Ion("argent", "Ag", 1, ou="métal de transition"),
    Ion("zinc", "Zn", 2, ou="métal de transition"),
    Ion("cuivre II", "Cu", 2, ou="métal de transition"),
    Ion("fer II", "Fe", 2, ou="métal de transition"),
    Ion("fer III", "Fe", 3, ou="métal de transition"),
]
ANIONS = [
    Ion("fluorure", "F", -1, ou="colonne 17 : gagne 1 électron"),
    Ion("chlorure", "Cl", -1, ou="colonne 17 : gagne 1 électron"),
    Ion("bromure", "Br", -1, ou="colonne 17 : gagne 1 électron"),
    Ion("iodure", "I", -1, ou="colonne 17 : gagne 1 électron"),
    Ion("oxyde", "O", -2, ou="colonne 16 : gagne 2 électrons"),
    Ion("sulfure", "S", -2, ou="colonne 16 : gagne 2 électrons"),
]
POLY = [
    Ion("ammonium", "NH_4", 1, True, ou="engrais"),
    Ion("oxonium", "H_3O", 1, True, ou="toutes les solutions acides"),
    Ion("hydroxyde", "HO", -1, True, dans_compose="OH", ou="solutions basiques, soude"),
    Ion("nitrate", "NO_3", -1, True, ou="engrais, eaux"),
    Ion("hydrogénocarbonate", "HCO_3", -1, True, ou="eaux minérales, bicarbonate"),
    Ion("éthanoate", "CH_3COO", -1, True, ou="base de l’acide du vinaigre"),
    Ion("hypochlorite", "ClO", -1, True, ou="eau de Javel"),
    Ion("permanganate", "MnO_4", -1, True, ou="oxydant violet, titrages"),
    Ion("dihydrogénophosphate", "H_2PO_4", -1, True, ou="solutions tampons"),
    Ion("sulfate", "SO_4", -2, True, ou="eaux minérales, sulfate de cuivre"),
    Ion("carbonate", "CO_3", -2, True, ou="calcaire, craie"),
    Ion("hydrogénophosphate", "HPO_4", -2, True, ou="solutions tampons"),
    Ion("thiosulfate", "S_2O_3", -2, True, ou="titrage du diiode"),
    Ion("dichromate", "Cr_2O_7", -2, True, ou="oxydant orange (toxique)"),
    Ion("phosphate", "PO_4", -3, True, ou="engrais, os et dents"),
]
TOUS = {i.nom: i for i in CATIONS + ANIONS + POLY}

# Composés ioniques : (cation, anion, nom usuel éventuel, formule attendue en texte simple)
COMPOSES = [
    ("sodium", "chlorure", "sel de cuisine", "NaCl"),
    ("calcium", "chlorure", "", "CaCl2"),
    ("aluminium", "oxyde", "alumine", "Al2O3"),
    ("sodium", "hydroxyde", "soude", "NaOH"),
    ("calcium", "hydroxyde", "chaux éteinte", "Ca(OH)2"),
    ("calcium", "carbonate", "calcaire", "CaCO3"),
    ("sodium", "hydrogénocarbonate", "bicarbonate de soude", "NaHCO3"),
    ("cuivre II", "sulfate", "", "CuSO4"),
    ("aluminium", "sulfate", "", "Al2(SO4)3"),
    ("ammonium", "sulfate", "engrais", "(NH4)2SO4"),
    ("argent", "nitrate", "", "AgNO3"),
    ("fer III", "chlorure", "", "FeCl3"),
    ("potassium", "permanganate", "", "KMnO4"),
    ("calcium", "phosphate", "", "Ca3(PO4)2"),
]


def ppcm(a, b):
    return a * b // gcd(a, b)


def morceau(ion, n):
    base = ion.dans_compose
    if n == 1:
        return base
    return f"({base})_{n}" if ion.poly else f"{base}_{n}"


def compose(cation, anion):
    c, a = TOUS[cation], TOUS[anion]
    assert c.charge > 0 > a.charge, (cation, anion)
    m = ppcm(c.charge, -a.charge)
    nc, na = m // c.charge, m // -a.charge
    assert nc * c.charge + na * a.charge == 0          # électroneutralité
    latex = morceau(c, nc) + morceau(a, na)
    texte = re.sub(r"_(\d+)", r"\1", latex)
    return latex, texte, nc, na


def nom_compose(cation, anion):
    de = "d’" if cation[0] in "aeiouyéèh" else "de "
    return f"{anion} {de}{cation}"


def tableau_ions(liste, entete3):
    lignes = [f"| Ion | Formule | {entete3} |", "|---|---|---|"]
    for i in liste:
        lignes.append(f"| ion {i.nom} | {i.latex()} | {i.ou} |")
    return "\n".join(lignes)


def tableau_poly():
    """Deux colonnes (nom et formule, puis usage) : les noms longs comme
    « dihydrogénophosphate » tiennent sur téléphone, où les deux colonnes s'empilent."""
    lignes = ["| Ion polyatomique | Où le rencontre-t-on ? |", "|---|---|"]
    for i in POLY:
        lignes.append(f"| ion {i.nom} {i.latex()} | {i.ou} |")
    return "\n".join(lignes)


def tableau_composes():
    # Deux colonnes (nom et ions, puis formule) : elles s'empilent sur téléphone.
    lignes = ["| Composé ionique et ses ions | Formule |", "|---|---|"]
    for cation, anion, usuel, attendu in COMPOSES:
        latex, texte, nc, na = compose(cation, anion)
        assert texte == attendu, (cation, anion, texte, attendu)
        nom = nom_compose(cation, anion) + (f" ({usuel})" if usuel else "")
        c, a = TOUS[cation], TOUS[anion]
        ions = f"{c.latex(nc)} et {a.latex(na)}"
        lignes.append(f"| {nom[0].upper() + nom[1:]} : {ions} | $\\mathrm{{{latex}}}$ |")
    return "\n".join(lignes)


def dissolution(cation, anion, aligne=False):
    latex, _, nc, na = compose(cation, anion)
    c, a = TOUS[cation], TOUS[anion]

    def ion_aq(ion, n):
        q = abs(ion.charge)
        e = ("+" if ion.charge > 0 else "-") if q == 1 else f"{{{q}{'+' if ion.charge > 0 else '-'}}}"
        return f"{str(n) + chr(92) + ',' if n > 1 else ''}{ion.base}^{e}(aq)"
    gauche = f"{latex}(s)"
    droite = f"{ion_aq(c, nc)} + {ion_aq(a, na)}"
    if aligne:
        return ("$$\\begin{aligned}\n&\\mathrm{" + gauche + "} \\\\\n&\\longrightarrow \\mathrm{" + droite + "}\n\\end{aligned}$$")
    return f"$$\\mathrm{{{gauche} \\longrightarrow {droite}}}$$"


# Contrôles de la page (formules du texte)
assert compose("aluminium", "sulfate")[1] == "Al2(SO4)3"
assert compose("calcium", "chlorure")[2:] == (1, 2)
assert TOUS["sulfate"].texte() == "SO42−" and TOUS["ammonium"].texte() == "NH4+"

# ---------------------------------------------------------------- page
INFOS = {
    "slug": "ions-courants",
    "section": "chimie",
    "titre": "Les ions : liste, formules, charges et tests",
    "titreCourt": "Les ions courants",
    "titreSeo": "Liste des ions courants : formules, charges et tests",
    "description": "La liste des ions courants avec leur formule et leur charge : cations, anions, ions polyatomiques, formule d’un composé ionique, dissolution et tests.",
    "chapo": "Tous les ions courants, du collège au lycée : leur nom, leur formule et leur charge, la méthode pour écrire la formule d’un composé ionique, l’équation de dissolution et les tests pour les reconnaître.",
    "resume": "Cations, anions, ions polyatomiques, composés ioniques et tests",
    "vignette": "tests_ions",
    "theme": "Chimie",
    "niveaux": ["Collège", "Lycée"],
    "ordre": 5,
    "publie": "2026-11-19",
    "modifie": "2026-11-19",
    "motsCles": ["liste des ions", "ions courants", "formule des ions", "charge d'un ion", "cation", "anion",
                 "ion monoatomique", "ion polyatomique", "ion sulfate", "ion nitrate", "ion carbonate",
                 "ion ammonium", "ion hydroxyde", "ion permanganate", "formule d'un composé ionique",
                 "électroneutralité", "équation de dissolution", "test des ions", "test à la soude",
                 "nitrate d'argent", "chlorure de baryum"],
    "figures": [
        {"nom": "tests_ions", "alt": "Cinq tubes à essai. Avec la soude : les ions cuivre II donnent un précipité bleu, les ions fer II un précipité vert, les ions fer III un précipité rouille. Avec le nitrate d’argent, les ions chlorure donnent un précipité blanc ; avec le chlorure de baryum, les ions sulfate donnent aussi un précipité blanc."}
    ],
    "liees": [
        "physique-chimie/tableau-periodique",
        "physique-chimie/quantite-de-matiere-concentration",
        "physique-chimie/formules-physique-chimie-brevet",
        "exercices-corriges-chimie-superieur/electrochimie-corrosion",
        "exercices-corriges-physique-chimie/oxydoreduction-premiere"
    ],
    "faq": [
        ["Quelle est la différence entre un cation et un anion ?", "Un cation est un ion positif : l’atome, ou le groupe d’atomes, a perdu un ou plusieurs électrons, comme Na+ ou Ca2+. Un anion est un ion négatif : il a gagné des électrons, comme Cl− ou O2−."],
        ["Comment trouver la charge d’un ion monoatomique ?", "Avec le tableau périodique : l’atome gagne ou perd des électrons pour avoir la configuration du gaz noble le plus proche. Les éléments de la colonne 1 donnent des ions +, ceux de la colonne 2 des ions 2+, ceux de la colonne 17 des ions − et ceux de la colonne 16 des ions 2−."],
        ["Quelle est la formule de l’ion sulfate ?", "SO42−, c’est-à-dire SO4 avec deux charges négatives. Les autres ions polyatomiques à connaître sont notamment le nitrate NO3−, le carbonate CO32−, le phosphate PO43−, l’ammonium NH4+ et l’hydroxyde HO−."],
        ["Comment écrire la formule d’un composé ionique ?", "Le composé est électriquement neutre : les charges positives compensent exactement les charges négatives. Pour le sulfate d’aluminium, il faut 2 ions Al3+ (6 charges +) pour 3 ions SO42− (6 charges −) : la formule est Al2(SO4)3. Le cation s’écrit en premier, mais se nomme en second."],
        ["Comment reconnaître les ions chlorure dans une solution ?", "On ajoute quelques gouttes de nitrate d’argent : si la solution contient des ions chlorure, il se forme un précipité blanc qui noircit à la lumière."],
        ["Pourquoi écrit-on HO− et non OH− ?", "Les deux écritures désignent le même ion hydroxyde. Les programmes français écrivent HO−, avec l’oxygène, qui porte la charge, du côté du signe ; dans les formules des composés, on écrit OH : NaOH, Ca(OH)2."]
    ]
}

TEXTE = r"""<!-- optitab:1 -->
::: conseil Par où commencer ?
- **Au collège** : parties I et V (qu’est-ce qu’un ion, les tests pour les reconnaître).
- **En Seconde** : parties II à IV (charges, ions à connaître, formule d’un composé ionique).
- **En Première et en Terminale** : les ions polyatomiques (partie III), la dissolution (partie IV) et les couleurs (partie VI).
:::

## I. Atomes, ions, cations et anions {Collège}

Un atome est électriquement neutre : il a autant d’électrons que de protons. Un **ion** est un atome, ou un groupe d’atomes, qui a **gagné** ou **perdu** un ou plusieurs électrons.

| Type d’ion | Ce qui se passe | Exemple |
|---|---|---|
| **Cation** (ion positif) | perte d’électrons | $\mathrm{Na^+}$, $\mathrm{Ca^{2+}}$ |
| **Anion** (ion négatif) | gain d’électrons | $\mathrm{Cl^-}$, $\mathrm{O^{2-}}$ |

La charge s’écrit en haut à droite : $\mathrm{Ca^{2+}}$ a perdu 2 électrons, $\mathrm{Cl^-}$ en a gagné 1. Un ion formé d’un seul atome est **monoatomique** ; un ion formé de plusieurs atomes, comme $\mathrm{SO_4^{2-}}$, est **polyatomique**.

::: attention Le piège du signe
Un ion positif a **perdu** des électrons, car les électrons sont négatifs. L’ion sodium $\mathrm{Na^+}$ a 11 protons et seulement 10 électrons.
:::

## II. Les ions monoatomiques et le tableau périodique {Lycée}

*Programme de Seconde.*

Un atome gagne ou perd des électrons pour obtenir la configuration électronique du gaz noble le plus proche dans le tableau périodique. Sa colonne donne donc la charge de son ion.

TABLEAU_CATIONS

TABLEAU_ANIONS

::: retenir Les ions à connaître en Seconde
$\mathrm{H^+}$, $\mathrm{Na^+}$, $\mathrm{K^+}$, $\mathrm{Ca^{2+}}$, $\mathrm{Mg^{2+}}$, $\mathrm{Cl^-}$ et $\mathrm{F^-}$ : savoir les nommer et écrire leur formule à partir de leur nom.
:::

::: remarque Les métaux de transition
Pour les métaux de transition, la charge ne se lit pas directement dans le tableau : le fer forme deux ions, $\mathrm{Fe^{2+}}$ (ion fer II) et $\mathrm{Fe^{3+}}$ (ion fer III). Le chiffre romain indique la charge.
:::

## III. Les ions polyatomiques {Lycée}

*Programme de Seconde, de Première et de Terminale.*

Ces ions sont formés de plusieurs atomes liés entre eux ; la charge porte sur l’ensemble.

TABLEAU_POLY

## IV. Composés ioniques, formule et dissolution {Lycée}

*Programme de Seconde (formule) et de Première (dissolution).*

Un **composé ionique**, comme le sel de cuisine, est formé de cations et d’anions. Il est électriquement **neutre** : les charges positives compensent exactement les charges négatives.

::: retenir Électroneutralité d’un composé ionique
La somme des charges positives des cations est égale à la somme des charges négatives des anions.
:::

::: exemple Écrire la formule du sulfate d’aluminium
Les ions sont $\mathrm{Al^{3+}}$ et $\mathrm{SO_4^{2-}}$. Le plus petit multiple commun de 3 et 2 est 6 : il faut 2 ions $\mathrm{Al^{3+}}$ (6 charges positives) pour 3 ions $\mathrm{SO_4^{2-}}$ (6 charges négatives). La formule est $\mathrm{Al_2(SO_4)_3}$ : les parenthèses montrent que le chiffre 3 s’applique à tout l’ion sulfate.
:::

::: attention Le nom et la formule
Le nom commence par l’anion (chlorure **de** sodium), mais la formule commence par le cation : $\mathrm{NaCl}$. Les charges n’apparaissent pas dans la formule du composé.
:::

TABLEAU_COMPOSES

Dans l’eau, un composé ionique se **dissout** : ses ions se séparent et s’entourent de molécules d’eau (ils sont solvatés). On l’écrit avec une équation de dissolution, où (s) désigne le solide et (aq) une espèce dissoute dans l’eau.

DISSOLUTION_NACL

DISSOLUTION_CACL2

DISSOLUTION_AL2SO43

::: exemple Concentration des ions
On dissout du chlorure de calcium pour obtenir une solution de concentration $C = 0{,}10$ mol/L. D’après l’équation, une mole de $\mathrm{CaCl_2}$ libère une mole d’ions calcium et deux moles d’ions chlorure : $[\mathrm{Ca^{2+}}] = C = 0{,}10$ mol/L et $[\mathrm{Cl^-}] = 2C = 0{,}20$ mol/L.
:::

## V. Reconnaître un ion : les tests d’identification {Collège}

On ajoute quelques gouttes d’un réactif à un petit volume de la solution, dans un tube à essai. Un **précipité** (un solide qui apparaît dans le liquide) d’une couleur caractéristique révèle l’ion.

[IMAGE_1]

| Ion recherché | Réactif | Résultat si l’ion est présent |
|---|---|---|
| Cuivre II $\mathrm{Cu^{2+}}$ | soude | précipité bleu |
| Fer II $\mathrm{Fe^{2+}}$ | soude | précipité vert |
| Fer III $\mathrm{Fe^{3+}}$ | soude | précipité rouille (orangé) |
| Zinc $\mathrm{Zn^{2+}}$ | soude | précipité blanc, qui disparaît avec beaucoup de soude |
| Aluminium $\mathrm{Al^{3+}}$ | soude | précipité blanc, qui disparaît avec beaucoup de soude |
| Calcium $\mathrm{Ca^{2+}}$ | oxalate d’ammonium | précipité blanc |
| Chlorure $\mathrm{Cl^-}$ | nitrate d’argent | précipité blanc qui noircit à la lumière |
| Sulfate $\mathrm{SO_4^{2-}}$ | chlorure de baryum | précipité blanc |
| Oxonium $\mathrm{H_3O^+}$ (solution acide) | papier pH | pH inférieur à 7 |
| Hydroxyde $\mathrm{HO^-}$ (solution basique) | papier pH | pH supérieur à 7 |

::: attention Sécurité
La soude (solution d’hydroxyde de sodium) est corrosive : on porte des lunettes et des gants. On ne verse que quelques gouttes de réactif.
:::

::: remarque
Le test à la soude ne distingue pas les ions zinc des ions aluminium : les deux donnent un précipité blanc. Au brevet, la liste des tests est en général fournie dans le sujet.
:::

## VI. Les couleurs des ions en solution {Lycée}

La plupart des ions sont incolores en solution ($\mathrm{Na^+}$, $\mathrm{K^+}$, $\mathrm{Cl^-}$, $\mathrm{SO_4^{2-}}$…). Quelques-uns sont colorés ; leur couleur sert à suivre une réaction ou à repérer l’équivalence d’un titrage.

| Ion | Formule | Couleur en solution |
|---|---|---|
| ion cuivre II | $\mathrm{Cu^{2+}}$ | bleu |
| ion fer II | $\mathrm{Fe^{2+}}$ | vert pâle |
| ion fer III | $\mathrm{Fe^{3+}}$ | jaune orangé |
| ion permanganate | $\mathrm{MnO_4^-}$ | violet |
| ion dichromate | $\mathrm{Cr_2O_7^{2-}}$ | orange |
| ion nickel II | $\mathrm{Ni^{2+}}$ | vert |

Le diiode $\mathrm{I_2}$, qui n’est pas un ion, colore l’eau en jaune orangé à brun selon sa concentration.

Les [exercices corrigés d’oxydoréduction](/ressources-gratuites/exercices-corriges-physique-chimie/oxydoreduction-premiere/) se servent de ces couleurs : le bleu des ions cuivre II, qui apparaît quand un acide attaque le cuivre, et la teinte du diiode, qui disparaît à l’équivalence d’un titrage.
"""


UNITE = r"(?:mol/L|g/mol|mol|mL|L|g|°C|%)"
NOMBRE_UNITE = re.compile(r"(\d) (?=" + UNITE + r"(?![A-Za-zÀ-ÿ0-9]))")
MILLIERS = re.compile(r"(\d) (?=\d{3}(?![\d,]))")
MATHS = re.compile(r"(\$\$[\s\S]*?\$\$|\$[^$\n]+\$)")


def insecables(texte):
    morceaux = MATHS.split(texte)
    for i in range(0, len(morceaux), 2):
        m = MILLIERS.sub(lambda x: x.group(1) + NNBSP, morceaux[i])
        morceaux[i] = NOMBRE_UNITE.sub(lambda x: x.group(1) + NBSP, m)
    return "".join(morceaux)


def main():
    texte = (TEXTE
             .replace("TABLEAU_CATIONS", tableau_ions(CATIONS, "Pourquoi cette charge"))
             .replace("TABLEAU_ANIONS", tableau_ions(ANIONS, "Pourquoi cette charge"))
             .replace("TABLEAU_POLY", tableau_poly())
             .replace("TABLEAU_COMPOSES", tableau_composes())
             .replace("DISSOLUTION_NACL", dissolution("sodium", "chlorure"))
             .replace("DISSOLUTION_CACL2", dissolution("calcium", "chlorure"))
             .replace("DISSOLUTION_AL2SO43", dissolution("aluminium", "sulfate", aligne=True)))
    assert not re.search(r"\b[A-Z_]{6,}\b", texte.replace("$", " ")), "marque non remplacée"
    entete = json.dumps(INFOS, ensure_ascii=False, indent=2)
    (ICI / "formulaire.md").write_text(insecables(f"---\n{entete}\n---\n{texte}"), encoding="utf-8", newline="\n")
    print(f"formulaire.md écrit : {len(CATIONS) + len(ANIONS) + len(POLY)} ions, {len(COMPOSES)} composés vérifiés")


if __name__ == "__main__":
    main()
