# -*- coding: utf-8 -*-
"""Quiz du chapitre « Méthodes physiques d'analyse » (physique-chimie Terminale, notion 433).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (Beer-Lambert, Kohlrausch, gaz parfait, nombres d'onde).
Parties = sections du cours (cours_434.txt) ; autres données que le cours et les exercices.
"""

_CHAPITRE = {
    "notion": 433,
    "titre": "Méthodes physiques d'analyse",
    "parties": [
        "Absorbance et spectre d'absorption",
        "Loi de Beer-Lambert et étalonnage",
        "Conductimétrie et loi de Kohlrausch",
        "Quantité de matière d'un gaz",
        "Spectroscopies infrarouge et UV-visible",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : absorbance, Beer-Lambert
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Couleur perçue",
        "partie": "Absorbance et spectre d'absorption",
        "enonce": r"Une solution absorbe surtout la lumière bleue (vers $450\ \mathrm{nm}$). D'après le cercle chromatique ci-dessous, sa couleur perçue est :",
        "figure": "a1_enonce",
        "choix": [r"jaune", r"bleue", r"cyan", r"magenta"],
        "bonne": 0,
        "explication": r"""La couleur perçue est la couleur **complémentaire** de la couleur la plus absorbée : sur le cercle chromatique, elle lui est diamétralement opposée. Le bleu ($430$ à $490\ \mathrm{nm}$) est opposé au jaune.

::: resultat
La solution paraît jaune.
:::

::: attention Erreur fréquente
Confondre couleur absorbée et couleur perçue : une solution qui absorbe le bleu n'est pas bleue.
:::""",
    },
    {
        "id": "a2",
        "figure_corrige": "a2_corrige",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Sens de l'absorbance",
        "partie": "Absorbance et spectre d'absorption",
        "enonce": r"Une solution d'absorbance $A = 1$ ne transmet que $10\ \%$ de la lumière incidente.",
        "reponse": True,
        "explication": r"""$A = \log\left(\dfrac{I_0}{I}\right) = 1$ donne $\dfrac{I_0}{I} = 10$, soit $I = 0{,}10\,I_0$.

::: resultat
Vrai.
:::""",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Exploiter un étalonnage",
        "partie": "Loi de Beer-Lambert et étalonnage",
        "enonce": r"Une gamme d'étalons donne la droite $A = k\,c$ avec $k = 1{,}80\ \mathrm{L\cdot mmol^{-1}}$. Une solution inconnue a pour absorbance $A_\text{s} = 0{,}495$. Donner sa concentration, en $\mathrm{mmol\cdot L^{-1}}$.",
        "nature": "nombre",
        "reponses": ["0.275"],
        "placeholder": "un nombre",
        "tolerance": 0.0005,
        "acceptees": ["0,275", "0.275", "0,495/1,8"],
        "refusees": ["0,891", "2,75", "1,80", "0,3"],
        "explication": r"""Loi de Beer-Lambert à longueur d'onde et cuve fixées : $A = k\,c$, donc

$$c_\text{s} = \frac{A_\text{s}}{k} = \frac{0{,}495}{1{,}80}$$

::: resultat
$c_\text{s} = 0{,}275\ \mathrm{mmol\cdot L^{-1}}$, dans la gamme d'étalonnage.
:::

::: attention Erreur fréquente
Multiplier au lieu de diviser : $0{,}495 \times 1{,}80 = 0{,}891$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Dosage par étalonnage",
        "partie": "Loi de Beer-Lambert et étalonnage",
        "enonce": r"Remettre dans l'ordre les étapes d'un dosage spectrophotométrique par étalonnage.",
        "etapes": [
            r"Tracer le spectre de l'espèce et régler l'appareil à $\lambda_{\max}$",
            r"Préparer une gamme d'étalons par dilution d'une solution mère",
            r"Faire le blanc, puis mesurer l'absorbance de chaque étalon",
            r"Tracer $A = f(c)$ et modéliser par une droite $A = k\,c$",
            r"Mesurer $A_\text{s}$ de la solution inconnue et calculer $c_\text{s} = \dfrac{A_\text{s}}{k}$",
        ],
        "explication": r"""On choisit d'abord la longueur d'onde (la plus sensible), puis on construit et on mesure la gamme, on modélise, et seulement ensuite on exploite la mesure de la solution inconnue, dans les mêmes conditions.

::: resultat
Longueur d'onde, gamme, mesures, droite, solution inconnue.
:::

::: attention Erreur fréquente
Oublier le blanc : l'absorbance du solvant et de la cuve s'ajouterait à chaque mesure.
:::""",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Loi de Beer-Lambert",
        "partie": "Loi de Beer-Lambert et étalonnage",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"Pour $\varepsilon = 1{,}5 \times 10^{4}\ \mathrm{L\cdot mol^{-1}\cdot cm^{-1}}$, $\ell = 1{,}00\ \mathrm{cm}$ et $c = 3{,}0 \times 10^{-5}\ \mathrm{mol\cdot L^{-1}}$, on a $A = 0{,}45$.",
            r"Si $A_\text{s}$ dépasse l'absorbance de l'étalon le plus concentré, on peut prolonger la droite d'étalonnage.",
            r"Si deux espèces absorbent à la longueur d'onde de travail, leurs absorbances s'ajoutent.",
            r"Diluer $4$ fois une solution divise son absorbance par $4$ (loi de Beer-Lambert valable).",
            r"On travaille à $\lambda_{\max}$ parce que l'absorbance y est nulle.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""- $A = \varepsilon\,\ell\,c = 1{,}5 \times 10^{4} \times 1{,}00 \times 3{,}0 \times 10^{-5} = 0{,}45$.
- Faux : on n'extrapole jamais ; on dilue la solution, puis on multiplie par le facteur de dilution.
- Additivité des absorbances.
- $A$ est proportionnelle à $c$.
- Faux : l'absorbance y est **maximale**, ce qui rend la mesure la plus sensible.

::: resultat
Vraies : $A = 0{,}45$, l'additivité, et la division par $4$.
:::""",
    },

    # ================================================================ quiz 2 : conductimétrie, gaz
    {
        "id": "b1",
        "figure": "b1_enonce",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Conductance",
        "partie": "Conductimétrie et loi de Kohlrausch",
        "enonce": r"Entre les plaques d'une cellule, on mesure $U = 1{,}00\ \mathrm{V}$ (tension alternative) et $I = 2{,}5\ \mathrm{mA}$. La conductance de la solution est :",
        "choix": [r"$2{,}5 \times 10^{-3}\ \mathrm{S}$", r"$4{,}0 \times 10^{2}\ \mathrm{S}$", r"$2{,}5\ \mathrm{S}$", r"$0{,}40\ \mathrm{S}$"],
        "bonne": 0,
        "explication": r"""$G = \dfrac{I}{U} = \dfrac{2{,}5 \times 10^{-3}}{1{,}00}$, en convertissant l'intensité en ampères.

::: resultat
$G = 2{,}5 \times 10^{-3}\ \mathrm{S} = 2{,}5\ \mathrm{mS}$.
:::

::: attention Erreur fréquente
Calculer $\dfrac{U}{I}$ : c'est la résistance $R = 400\ \Omega$, l'inverse de la conductance.
:::""",
    },
    {
        "id": "b2",
        "figure_corrige": "b2_corrige",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Tension alternative",
        "partie": "Conductimétrie et loi de Kohlrausch",
        "enonce": r"On mesure une conductance avec une tension alternative pour éviter l'électrolyse de la solution.",
        "reponse": True,
        "explication": r"""Une tension continue provoquerait des réactions aux électrodes, qui modifieraient la solution et fausseraient la mesure.

::: resultat
Vrai.
:::""",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Loi de Kohlrausch",
        "partie": "Conductimétrie et loi de Kohlrausch",
        "enonce": r"Calculer la conductivité, en $\mathrm{mS\cdot m^{-1}}$, d'une solution de chlorure de potassium $(\ce{K+}, \ce{Cl-})$ à $c = 1{,}50\ \mathrm{mmol\cdot L^{-1}}$. Données : $\lambda(\ce{K+}) = 7{,}35$ et $\lambda(\ce{Cl-}) = 7{,}63\ \mathrm{mS\cdot m^2\cdot mol^{-1}}$.",
        "nature": "nombre",
        "reponses": ["22.47"],
        "placeholder": "un nombre",
        "tolerance": 0.05,
        "acceptees": ["22,47", "22,5", "(7,35+7,63)*1,5"],
        "refusees": ["14,98", "11,0", "0,0225", "22470"],
        "explication": r"""$[\ce{K+}] = [\ce{Cl-}] = 1{,}50\ \mathrm{mol\cdot m^{-3}}$ (car $1\ \mathrm{mmol\cdot L^{-1}} = 1\ \mathrm{mol\cdot m^{-3}}$).

$$\sigma = (7{,}35 + 7{,}63) \times 1{,}50$$

$$\sigma = 22{,}47\ \mathrm{mS\cdot m^{-1}}$$

::: resultat
$\sigma \approx 22{,}5\ \mathrm{mS\cdot m^{-1}}$.
:::

::: attention Erreur fréquente
Oublier un des deux ions ($11{,}0$ ou $11{,}4$), ou garder la concentration en $\mathrm{mol\cdot L^{-1}}$ ($0{,}0225$).
:::""",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Conversions en unités SI",
        "partie": "Quantité de matière d'un gaz",
        "enonce": r"Pour utiliser $p\,V = n\,R\,T$, associer chaque valeur à sa conversion en unité SI.",
        "gauche": [r"$1{,}0\ \mathrm{bar}$", r"$250\ \mathrm{mL}$", r"$25\ ^\circ\mathrm{C}$", r"$1\,013\ \mathrm{hPa}$"],
        "droite": [r"$1{,}0 \times 10^{5}\ \mathrm{Pa}$", r"$2{,}50 \times 10^{-4}\ \mathrm{m^3}$", r"$298{,}15\ \mathrm{K}$", r"$1{,}013 \times 10^{5}\ \mathrm{Pa}$"],
        "explication": r"""- $1\ \mathrm{bar} = 10^{5}\ \mathrm{Pa}$ ;
- $250\ \mathrm{mL} = 0{,}250\ \mathrm{L} = 0{,}250 \times 10^{-3}\ \mathrm{m^3}$ ;
- $T = \theta + 273{,}15$ ;
- $1\ \mathrm{hPa} = 100\ \mathrm{Pa}$.

::: resultat
$10^{5}\ \mathrm{Pa}$ ; $2{,}50 \times 10^{-4}\ \mathrm{m^3}$ ; $298{,}15\ \mathrm{K}$ ; $1{,}013 \times 10^{5}\ \mathrm{Pa}$.
:::

::: attention Erreur fréquente
Laisser le volume en litres ou la température en degrés Celsius dans $p\,V = n\,R\,T$.
:::""",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Gaz et conductivité",
        "partie": "Quantité de matière d'un gaz",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"À volume et température constants, la quantité de gaz formé est $n = \dfrac{\Delta p \times V}{R\,T}$.",
            r"Le volume molaire d'un gaz dépend de la nature du gaz.",
            r"Dans $p\,V = n\,R\,T$, la température s'exprime en kelvins.",
            r"Les ions $\ce{H3O+}$ et $\ce{HO-}$ ont des conductivités molaires ioniques nettement plus grandes que les autres ions.",
            r"La loi de Kohlrausch reste valable pour des solutions très concentrées.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""- En soustrayant $p_\text{i}V = n_\text{air}RT$ de $p_\text{f}V = (n_\text{air} + n_\text{gaz})RT$.
- Faux : $V_\text{m} = \frac{RT}{p}$ ne dépend pas du gaz.
- $T = \theta + 273{,}15$.
- $35{,}0$ et $19{,}9\ \mathrm{mS\cdot m^2\cdot mol^{-1}}$, contre $16{,}0$ au plus pour les autres ions du tableau.
- Faux : elle n'est valable que pour des solutions diluées.

::: resultat
Vraies : $n = \frac{\Delta p\,V}{RT}$, la température en kelvins, et la forte conductivité de $\ce{H3O+}$ et $\ce{HO-}$.
:::""",
    },

    # ================================================================ quiz 3 : spectroscopies
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Lire un spectre IR",
        "partie": "Spectroscopies infrarouge et UV-visible",
        "enonce": r"Le spectre infrarouge ci-dessous présente une bande large et forte vers $3\,300\ \mathrm{cm^{-1}}$. Elle est caractéristique de la liaison :",
        "figure": "c1_enonce",
        "choix": [r"$\mathrm{O{-}H}$ d'un alcool (liée)", r"$\mathrm{C{=}O}$ d'un ester", r"$\mathrm{C{-}H}$", r"$\mathrm{C{=}C}$"],
        "bonne": 0,
        "explication": r"""Table : $\mathrm{O{-}H}$ d'un alcool lié, $3\,200$ à $3\,400\ \mathrm{cm^{-1}}$, bande large et forte (liaisons hydrogène). La bande $\mathrm{C{=}O}$ serait fine vers $1\,700\ \mathrm{cm^{-1}}$ ; elle est absente ici.

::: resultat
Liaison $\mathrm{O{-}H}$ d'un alcool : la molécule est un alcool.
:::

::: attention Erreur fréquente
S'appuyer sur les bandes $\mathrm{C{-}H}$ vers $2\,900\ \mathrm{cm^{-1}}$ : presque toutes les molécules organiques en ont.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Axe d'un spectre IR",
        "partie": "Spectroscopies infrarouge et UV-visible",
        "enonce": r"Sur un spectre infrarouge, l'axe des nombres d'onde est orienté vers la gauche.",
        "reponse": True,
        "explication": r"""Le nombre d'onde $\sigma$ diminue de gauche à droite, de $4\,000$ à environ $500\ \mathrm{cm^{-1}}$.

::: resultat
Vrai : $3\,000\ \mathrm{cm^{-1}}$ est à gauche de $1\,500\ \mathrm{cm^{-1}}$.
:::""",
    },
    {
        "id": "c3",
        "figure_corrige": "c34_corrige",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Nombre d'onde",
        "partie": "Spectroscopies infrarouge et UV-visible",
        "enonce": r"Une bande d'absorption correspond à la longueur d'onde $\lambda = 5{,}80\ \mu\mathrm{m}$. Calculer son nombre d'onde, en $\mathrm{cm^{-1}}$ (arrondi à l'unité).",
        "nature": "nombre",
        "reponses": ["1724"],
        "placeholder": "un nombre",
        "tolerance": 0.6,
        "acceptees": ["1724", "1/(5,80*10^(-4))"],
        "refusees": ["172", "17241", "5,80", "0,17"],
        "explication": r"""$\lambda = 5{,}80\ \mu\mathrm{m} = 5{,}80 \times 10^{-4}\ \mathrm{cm}$, donc

$$\sigma = \frac{1}{\lambda} = \frac{1}{5{,}80 \times 10^{-4}} \approx 1\,724\ \mathrm{cm^{-1}}$$

::: resultat
$\sigma \approx 1\,724\ \mathrm{cm^{-1}}$ : c'est le domaine des liaisons $\mathrm{C{=}O}$.
:::

::: attention Erreur fréquente
Convertir les micromètres en mètres ($\sigma$ serait en $\mathrm{m^{-1}}$) : il faut $\lambda$ en **centimètres**.
:::""",
    },
    {
        "id": "c4",
        "figure_corrige": "c34_corrige",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Table infrarouge",
        "partie": "Spectroscopies infrarouge et UV-visible",
        "enonce": r"Associer chaque liaison à sa bande d'absorption infrarouge.",
        "gauche": [r"$\mathrm{O{-}H}$ d'un acide carboxylique", r"$\mathrm{C{=}O}$ d'un ester", r"$\mathrm{C{-}H}$ d'un aldéhyde", r"$\mathrm{N{-}H}$ d'une amine"],
        "droite": [r"$2\,500$ à $3\,200\ \mathrm{cm^{-1}}$, très large", r"$1\,700$ à $1\,740\ \mathrm{cm^{-1}}$, fine et forte",
                   r"$2\,650$ à $2\,800\ \mathrm{cm^{-1}}$, deux bandes fines", r"$3\,100$ à $3\,500\ \mathrm{cm^{-1}}$, moyenne"],
        "explication": r"""Ce sont les valeurs de la table du cours : la position **et** l'allure (largeur, intensité) permettent de reconnaître une liaison.

::: resultat
Très large ; fine et forte vers $1\,720$ ; deux bandes fines ; moyenne vers $3\,300$.
:::

::: attention Erreur fréquente
Confondre la bande $\mathrm{O{-}H}$ d'un acide (très large, jusqu'à $2\,500$) avec celle d'un alcool (centrée vers $3\,300$).
:::""",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Choisir et exploiter une méthode",
        "partie": "Spectroscopies infrarouge et UV-visible",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"L'absence de bande forte vers $1\,700\ \mathrm{cm^{-1}}$ montre que la molécule ne possède pas de liaison $\mathrm{C{=}O}$.",
            r"Les bandes $\mathrm{C{-}H}$ vers $2\,900\ \mathrm{cm^{-1}}$ suffisent à identifier un ester.",
            r"La zone d'empreinte (sous $1\,500\ \mathrm{cm^{-1}}$) sert à identifier une espèce par comparaison avec un spectre de référence.",
            r"Pour vérifier qu'un acide carboxylique a été transformé en ester, on vérifie la disparition de la bande $\mathrm{O{-}H}$ très large.",
            r"Une espèce incolore ne peut pas être identifiée par spectroscopie UV-visible.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""- L'absence d'une bande est aussi une information.
- Faux : presque toutes les molécules organiques en possèdent.
- Chaque molécule a sa propre zone d'empreinte.
- L'ester n'a plus de liaison $\mathrm{O{-}H}$ ; sa bande $\mathrm{C{=}O}$ apparaît vers $1\,740\ \mathrm{cm^{-1}}$.
- Faux : elle peut absorber dans l'ultraviolet et s'identifier par son spectre UV.

::: resultat
Vraies : l'absence de $\mathrm{C{=}O}$, la zone d'empreinte, et la disparition de la bande $\mathrm{O{-}H}$.
:::""",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice433", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Absorbance et étalonnage",
        "intro": "Couleur perçue, absorbance, loi de Beer-Lambert et dosage par étalonnage.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Conductimétrie et gaz",
        "intro": "Conductance, loi de Kohlrausch, équation d'état du gaz parfait.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Spectroscopies",
        "intro": "Lire un spectre infrarouge, nombre d'onde, table des bandes et identification.",
        "duree": 7,
        "parties": [_P[4]],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
