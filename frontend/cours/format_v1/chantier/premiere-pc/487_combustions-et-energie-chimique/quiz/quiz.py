# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Combustions et énergie chimique » (physique-chimie Première, notion 487).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (équations ajustées recalculées depuis les formules
brutes, énergies libérées et pouvoirs calorifiques recalculés, énergies de réaction estimées depuis les liaisons
comptées dans les formules développées, mesure à la canette recalculée, masses de CO2 par mégajoule recalculées).
Parties = sections I à VI du cours (cours_489.txt).
Combustibles différents du cours et des exercices : paraffine d'une bougie, lampe à huile, hexane, éthane,
méthanol, heptane, butan-1-ol, propan-1-ol, nonane (énergies de liaison) ; épreuve : le kérosène d'un avion,
modélisé par le dodécane.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_487", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 487,
    "titre": "Combustions et énergie chimique",
    "parties": [
        "Combustibles et combustions",
        "Écrire l’équation d’une combustion complète",
        "L’énergie libérée par une combustion",
        "Interprétation microscopique : les énergies de liaison",
        "Mesurer un pouvoir calorifique",
        "Combustions et enjeux de société",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : combustions et équations
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La flamme d'une bougie",
        "partie": _P[0],
        "enonce": r"On allume une bougie avec une allumette : la paraffine de la bougie brûle dans l'air. Dans cette combustion, le comburant est :",
        "choix": ["la paraffine", "le dioxygène de l'air", "la flamme de l'allumette", "le dioxyde de carbone formé"],
        "bonne": 1,
        "explication": r"""1. **Combustible** : l'espèce qui brûle, ici la paraffine de la bougie.
2. **Comburant** : l'espèce qui réagit avec le combustible, le dioxygène de l'air.
3. **Énergie d'activation** : la flamme de l'allumette déclenche la combustion ; elle n'est pas un réactif (figure).

::: resultat
Le comburant est le **dioxygène de l'air**.
:::

::: attention Erreur fréquente
Appeler le dioxygène « combustible » : le combustible est l'espèce qui brûle et que l'on achète comme source d'énergie ; le dioxygène est le comburant.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le test à l'eau de chaux",
        "partie": _P[0],
        "enonce": r"On retourne un bécher froid au-dessus de la flamme d'une lampe à huile, puis on y verse de l'eau de chaux et l'on agite : elle se trouble. Ce trouble prouve que la combustion forme de l'eau.",
        "reponse": False,
        "explication": r"""1. **Test de l'eau** : de la buée apparaît sur la paroi froide du bécher ; elle bleuit le sulfate de cuivre anhydre.
2. **Test de l'eau de chaux** : elle se trouble en présence de dioxyde de carbone.
3. **Conclusion** : le trouble révèle le $\ce{CO2}$, pas l'eau (figure).

::: resultat
Faux : l'eau de chaux troublée prouve la formation de **dioxyde de carbone** ; l'eau se repère par la buée.
:::

::: attention Erreur fréquente
Confondre les deux tests : buée et sulfate de cuivre anhydre pour l'eau, eau de chaux pour le dioxyde de carbone.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La combustion de l'hexane",
        "partie": _P[1],
        "enonce": r"On ajuste l'équation de la combustion complète de l'hexane $\ce{C6H14}$ avec les plus petits nombres entiers possibles. Quel est le nombre stœchiométrique du dioxygène $\ce{O2}$ ?",
        "nature": "nombre",
        "reponses": ["19"],
        "acceptees": ["19", "2*9,5"],
        "refusees": ["9,5", "13", "25", "12", "14"],
        "tolerance": 0,
        "unite": "",
        "placeholder": "nombre entier",
        "explication": r"""1. **Carbone** : $6$ atomes de C donnent $6$ $\ce{CO2}$.
2. **Hydrogène** : $14$ atomes de H donnent $7$ $\ce{H2O}$.
3. **Oxygène** : à droite, $6 \times 2 + 7 = 19$ atomes d'oxygène, soit $\dfrac{19}{2}$ $\ce{O2}$.
4. **Entiers** : on multiplie tout par $2$ : $\ce{2 C6H14 + 19 O2 -> 12 CO2 + 14 H2O}$ (figure).

::: resultat
Le nombre stœchiométrique du dioxygène est $19$.
:::

::: attention Erreur fréquente
Répondre $9{,}5$ : c'est la quantité de dioxygène pour **une** mole d'hexane ; avec des nombres entiers, tous les coefficients sont doublés.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre équations à reconnaître",
        "partie": _P[1],
        "enonce": r"Associer chaque combustible à l'équation, correctement ajustée, de sa combustion complète.",
        "gauche": [
            r"éthane $\ce{C2H6}$",
            r"méthanol $\ce{CH4O}$",
            r"heptane $\ce{C7H16}$",
            r"butan-1-ol $\ce{C4H10O}$",
        ],
        "droite": [
            r"$\ce{2 C2H6 + 7 O2 -> 4 CO2 + 6 H2O}$",
            r"$\ce{2 CH4O + 3 O2 -> 2 CO2 + 4 H2O}$",
            r"$\ce{C7H16 + 11 O2 -> 7 CO2 + 8 H2O}$",
            r"$\ce{C4H10O + 6 O2 -> 4 CO2 + 5 H2O}$",
        ],
        "explication": r"""1. **Éthane** : $2$ $\ce{CO2}$ et $3$ $\ce{H2O}$ par mole, soit $7$ O, donc $\dfrac{7}{2}$ $\ce{O2}$ : on double.
2. **Méthanol** : $1$ $\ce{CO2}$ et $2$ $\ce{H2O}$, soit $4$ O ; il en apporte $1$ : $\dfrac{3}{2}$ $\ce{O2}$ : on double.
3. **Heptane** : $7$ $\ce{CO2}$ et $8$ $\ce{H2O}$, soit $22$ O : $11$ $\ce{O2}$.
4. **Butan-1-ol** : $4$ $\ce{CO2}$ et $5$ $\ce{H2O}$, soit $13$ O ; il en apporte $1$ : $6$ $\ce{O2}$ (figure).

::: resultat
Éthane : $7$ $\ce{O2}$ pour $2$ ; méthanol : $3$ $\ce{O2}$ pour $2$ ; heptane : $11$ $\ce{O2}$ ; butan-1-ol : $6$ $\ce{O2}$.
:::

::: attention Erreur fréquente
Oublier l'atome d'oxygène d'un alcool : il fait partie des réactifs, il faut alors une demi-molécule de dioxygène de moins.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La combustion du propan-1-ol",
        "partie": _P[1],
        "enonce": r"On étudie la combustion complète du propan-1-ol $\ce{C3H8O}$, un alcool. Quelles affirmations sont justes ?",
        "choix": [
            r"Une mole de propan-1-ol forme $3$ moles de $\ce{CO2}$ et $4$ moles d'eau",
            r"Il faut $5$ moles de dioxygène par mole, comme pour le propane $\ce{C3H8}$",
            r"L'équation ajustée avec les plus petits entiers est $\ce{2 C3H8O + 9 O2 -> 6 CO2 + 8 H2O}$",
            r"La règle $\dfrac{3n + 1}{2}$ des alcanes s'applique telle quelle à cet alcool",
            "Les coefficients de l'équation fixent la quantité de dioxyde de carbone formé par mole d'alcool",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Produits** : $3$ C donnent $3$ $\ce{CO2}$ ; $8$ H donnent $4$ $\ce{H2O}$ : juste.
2. **Dioxygène** : à droite, $6 + 4 = 10$ atomes d'oxygène ; l'alcool en apporte $1$ : il en faut $9$, soit $\dfrac{9}{2}$ $\ce{O2}$, et non $5$ : faux.
3. **Entiers** : en doublant, $\ce{2 C3H8O + 9 O2 -> 6 CO2 + 8 H2O}$ : juste.
4. **La règle des alcanes** donnerait $5$ ; elle ignore l'oxygène de l'alcool : faux.
5. **Coefficients** : ils donnent directement $3$ mol de $\ce{CO2}$ par mole d'alcool : juste (figure).

::: resultat
Justes : $3$ $\ce{CO2}$ et $4$ $\ce{H2O}$ par mole, l'équation à $9$ $\ce{O2}$, le rôle des coefficients.
:::

::: attention Erreur fréquente
Traiter un alcool comme l'alcane de même nombre de carbones : son atome d'oxygène diminue de $\dfrac{1}{2}$ la quantité de dioxygène nécessaire.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : énergie libérée et liaisons
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le signe de l'énergie molaire",
        "partie": _P[2],
        "enonce": r"L'énergie molaire de combustion du méthanol vaut $E_r = -638\ \mathrm{kJ\cdot mol^{-1}}$. Le signe moins signifie que :",
        "choix": [
            "le système cède de l'énergie à l'extérieur",
            "la réaction absorbe de l'énergie",
            "la combustion est incomplète",
            "l'énergie est libérée seulement sous forme de lumière",
        ],
        "bonne": 0,
        "explication": r"""1. **Définition** : $E_r$ est l'énergie échangée par le système avec l'extérieur pour un avancement de $1$ mol.
2. **Signe** : $E_r < 0$ signifie que le système **perd** de l'énergie : il la cède à l'extérieur (air, flamme, eau chauffée).
3. **Énergie libérée** : on l'écrit en valeur absolue, $638$ kJ par mole de méthanol brûlé (figure).

::: resultat
Le système **cède** $638$ kJ à l'extérieur par mole de méthanol brûlé.
:::

::: attention Erreur fréquente
Écrire une énergie libérée négative : le signe est porté par $E_r$ ; l'énergie libérée $Q = n \times |E_r|$ est positive.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Deux unités du pouvoir calorifique",
        "partie": _P[2],
        "enonce": r"Le pouvoir calorifique de l'hexane vaut $44{,}8\ \mathrm{MJ\cdot kg^{-1}}$ : brûler $1$ g d'hexane libère donc $44{,}8$ kJ.",
        "reponse": True,
        "explication": r"""1. **Méga et kilo** : $1$ MJ $= 10^3$ kJ et $1$ kg $= 10^3$ g.
2. **Quotient** : $\dfrac{44{,}8\ \mathrm{MJ}}{1\ \mathrm{kg}} = \dfrac{44{,}8 \times 10^3\ \mathrm{kJ}}{10^3\ \mathrm{g}} = 44{,}8\ \mathrm{kJ\cdot g^{-1}}$.
3. **Conclusion** : $1$ g d'hexane libère $44{,}8$ kJ (figure).

::: resultat
Vrai : $1\ \mathrm{MJ\cdot kg^{-1}} = 1\ \mathrm{kJ\cdot g^{-1}}$.
:::

::: attention Erreur fréquente
Convertir le numérateur sans le dénominateur, et trouver $44\,800$ kJ par gramme : les deux puissances de $10$ se compensent.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Brûler du méthanol",
        "partie": _P[2],
        "enonce": r"On brûle complètement $50{,}0$ g de méthanol ($M = 32{,}0\ \mathrm{g\cdot mol^{-1}}$, $E_r = -638\ \mathrm{kJ\cdot mol^{-1}}$). Quelle énergie est libérée, en kJ ?",
        "nature": "nombre",
        "reponses": ["997"],
        "acceptees": ["997", "996,9", "1000", "50/32*638"],
        "refusees": ["-997", "31900", "1,56", "638", "2,5"],
        "tolerance": 4,
        "unite": "kJ",
        "placeholder": "énergie",
        "explication": r"""1. **Quantité de méthanol** : $n = \dfrac{m}{M} = \dfrac{50{,}0}{32{,}0} = 1{,}56$ mol.
2. **Énergie libérée** : $Q = n \times |E_r| = 1{,}5625 \times 638$.
3. **Résultat** : $Q \approx 997$ kJ, soit environ $1$ MJ (figure).

::: resultat
$Q \approx 997$ kJ.
:::

::: attention Erreur fréquente
Multiplier la masse par $|E_r|$ ($50{,}0 \times 638$) : $E_r$ est une énergie **par mole** ; il faut d'abord la quantité de matière.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Estimer une énergie de réaction",
        "partie": _P[3],
        "enonce": r"Remettre dans l'ordre les étapes de l'estimation d'une énergie molaire de réaction à partir des énergies de liaison.",
        "etapes": [
            "Écrire les formules développées des réactifs et des produits, avec les coefficients de l'équation",
            "Compter les liaisons rompues et additionner leurs énergies",
            "Compter les liaisons formées et additionner leurs énergies",
            r"Calculer $E_r \approx \sum D_{\text{rompues}} - \sum D_{\text{formées}}$",
            "Vérifier le signe : négatif pour une combustion",
        ],
        "explication": r"""1. **Formules développées** : elles montrent toutes les liaisons ; les coefficients disent combien de molécules réagissent.
2. **Liaisons rompues** : celles des réactifs ; les rompre demande de l'énergie.
3. **Liaisons formées** : celles des produits ; les former en libère.
4. **Différence** : rompues moins formées.
5. **Contrôle** : une combustion libère de l'énergie, $E_r$ doit être négative (figure).

::: resultat
Formules développées, liaisons rompues, liaisons formées, différence, contrôle du signe.
:::

::: attention Erreur fréquente
Calculer « formées moins rompues » : on obtient le signe opposé, et une combustion paraît absorber de l'énergie, ce qui est absurde.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les liaisons du nonane",
        "partie": _P[3],
        "enonce": r"On estime l'énergie molaire de combustion du nonane gazeux, $\ce{C9H20 + 14 O2 -> 9 CO2 + 10 H2O}$, avec les énergies de liaison du cours (en $\mathrm{kJ\cdot mol^{-1}}$) : C–H, $415$ ; C–C, $348$ ; O=O, $498$ ; C=O, $804$ ; O–H, $463$. Quelles affirmations sont justes ?",
        "choix": [
            "Pour une mole de nonane, on rompt 20 liaisons C–H, 8 liaisons C–C et 14 liaisons O=O",
            "On forme 18 liaisons C=O et 20 liaisons O–H",
            r"$E_r \approx 18\,056 - 23\,732 \approx -5\,676\ \mathrm{kJ\cdot mol^{-1}}$",
            r"$E_r \approx 23\,732 - 18\,056 = +5\,676\ \mathrm{kJ\cdot mol^{-1}}$",
            "Le résultat est exact, car les énergies de liaison ont été mesurées sur le nonane",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Nonane** : chaîne de $9$ carbones, donc $8$ liaisons C–C, et $20$ liaisons C–H ; plus $14$ O=O : juste.
2. **Produits** : $9$ $\ce{CO2}$ à $2$ C=O, soit $18$ ; $10$ $\ce{H2O}$ à $2$ O–H, soit $20$ : juste.
3. **Bilan** : rompues, $20 \times 415 + 8 \times 348 + 14 \times 498 = 18\,056$ kJ ; formées, $18 \times 804 + 20 \times 463 = 23\,732$ kJ ; $E_r \approx -5\,676\ \mathrm{kJ\cdot mol^{-1}}$ : juste.
4. **Ordre de la différence** : « formées moins rompues » donne le mauvais signe : faux.
5. **Précision** : les énergies de liaison sont des moyennes sur de nombreuses molécules ; on obtient une estimation : faux (figure).

::: resultat
Justes : $20$ C–H, $8$ C–C et $14$ O=O rompues ; $18$ C=O et $20$ O–H formées ; $E_r \approx -5\,676\ \mathrm{kJ\cdot mol^{-1}}$.
:::

::: attention Erreur fréquente
Compter $9$ liaisons C–C pour $9$ carbones : une chaîne de $9$ carbones n'a que $8$ liaisons entre eux.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : mesure et enjeux
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Ce qu'il faut peser",
        "partie": _P[4],
        "enonce": r"On veut estimer le pouvoir calorifique de la paraffine avec le montage de la figure. On connaît la masse d'eau et l'on mesure son élévation de température. Que faut-il mesurer en plus ?",
        "figure": "c1_enonce",
        "choix": [
            "la masse de la canette",
            "la masse de paraffine brûlée, en pesant la bougie avant et après",
            "la hauteur de la flamme",
            "le volume d'air consommé",
        ],
        "bonne": 1,
        "explication": r"""1. **Énergie reçue** : $Q = m_{\text{eau}} \times c_{\text{eau}} \times \Delta\theta$ se calcule avec ce que l'on connaît déjà.
2. **Pouvoir calorifique** : $PC \approx \dfrac{Q}{\Delta m}$ : il faut la masse de combustible brûlé.
3. **Mesure** : on pèse la bougie avant et après ; la différence est $\Delta m$ (figure).

::: resultat
Il faut la **masse de paraffine brûlée**, par deux pesées de la bougie.
:::

::: attention Erreur fréquente
Diviser l'énergie par la masse d'eau : le pouvoir calorifique se rapporte à la masse de **combustible**.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le monoxyde de carbone",
        "partie": _P[5],
        "enonce": r"Le monoxyde de carbone dégagé par une chaudière mal réglée se reconnaît à son odeur, ce qui permet de détecter le danger sans appareil.",
        "reponse": False,
        "explication": r"""1. **Origine** : une combustion incomplète, faute de dioxygène, forme du monoxyde de carbone $\ce{CO}$.
2. **Propriétés** : c'est un gaz toxique, **incolore et inodore** : on ne le sent pas.
3. **Protection** : détecteurs de monoxyde de carbone et entretien régulier des chaudières (figure).

::: resultat
Faux : le monoxyde de carbone est **inodore** ; seul un détecteur le signale.
:::

::: attention Erreur fréquente
Compter sur son odorat : l'odeur d'une fuite de gaz vient d'un produit ajouté au gaz de ville ; le monoxyde de carbone, lui, ne sent rien.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le pouvoir calorifique de la paraffine",
        "partie": _P[4],
        "enonce": r"Avec le montage de la canette, $300$ g d'eau passent de $15{,}5$ °C à $30{,}5$ °C, et la bougie perd $0{,}95$ g. Donnée : $c_{\text{eau}} = 4{,}18\ \mathrm{J\cdot g^{-1}\cdot {}^{\circ}C^{-1}}$. Estimer le pouvoir calorifique de la paraffine, en $\mathrm{kJ\cdot g^{-1}}$.",
        "nature": "nombre",
        "reponses": ["19,8"],
        "acceptees": ["19,8", "19,80", "18,81/0,95", "300*4,18*15/950"],
        "refusees": ["0,0627", "62,7", "18,8", "42", "19800"],
        "tolerance": 0.1,
        "unite": "kJ/g",
        "placeholder": "pouvoir calorifique",
        "explication": r"""1. **Élévation de température** : $\Delta\theta = 30{,}5 - 15{,}5 = 15{,}0$ °C.
2. **Énergie reçue par l'eau** : $Q = 300 \times 4{,}18 \times 15{,}0 = 18\,810$ J, soit $18{,}8$ kJ.
3. **Pouvoir calorifique** : $PC \approx \dfrac{18{,}8}{0{,}95} \approx 19{,}8\ \mathrm{kJ\cdot g^{-1}}$.
4. **Comparaison** : les tables donnent environ $42\ \mathrm{kJ\cdot g^{-1}}$ ; plus de la moitié de l'énergie a chauffé l'air et la canette (figure).

::: resultat
$PC \approx 19{,}8\ \mathrm{kJ\cdot g^{-1}}$, nettement sous la valeur des tables.
:::

::: attention Erreur fréquente
Diviser par la masse d'eau ($300$ g) : le pouvoir calorifique se rapporte à la masse de combustible brûlé, $0{,}95$ g.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Risques et causes",
        "partie": _P[5],
        "enonce": r"Associer chaque risque lié aux combustions à sa cause.",
        "gauche": [
            "Intoxication dans un logement",
            "Explosion",
            "Renforcement de l'effet de serre",
            "Pollution de l'air des villes",
        ],
        "droite": [
            "monoxyde de carbone d'une chaudière mal entretenue",
            "fuite de gaz enflammée par une étincelle",
            "dioxyde de carbone de toute combustion carbonée",
            "particules et oxydes d'azote",
        ],
        "explication": r"""1. **Intoxication** : le monoxyde de carbone, formé par une combustion incomplète, est toxique.
2. **Explosion** : un mélange de gaz et d'air s'enflamme d'un coup au contact d'une étincelle.
3. **Effet de serre** : toute combustion d'un combustible carboné libère du $\ce{CO2}$.
4. **Pollution de l'air** : moteurs et chauffages rejettent des particules et des oxydes d'azote (figure).

::: resultat
Intoxication : monoxyde de carbone ; explosion : fuite de gaz ; effet de serre : dioxyde de carbone ; pollution : particules et oxydes d'azote.
:::

::: attention Erreur fréquente
Confondre $\ce{CO}$ et $\ce{CO2}$ : le monoxyde de carbone est toxique ; le dioxyde de carbone n'est pas toxique à faible dose, mais c'est un gaz à effet de serre.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Éthane ou hexane ?",
        "partie": _P[5],
        "enonce": r"Énergies molaires de combustion : éthane $\ce{C2H6}$, $-1\,428\ \mathrm{kJ\cdot mol^{-1}}$ ; hexane $\ce{C6H14}$, $-3\,855\ \mathrm{kJ\cdot mol^{-1}}$. Donnée : $M(\ce{CO2}) = 44{,}0\ \mathrm{g\cdot mol^{-1}}$. Quelles affirmations sont justes ?",
        "choix": [
            r"La combustion d'une mole d'éthane forme $2$ mol de $\ce{CO2}$, soit $88{,}0$ g",
            r"L'éthane émet environ $62$ g de $\ce{CO2}$ par mégajoule libéré",
            "À énergie égale, l'hexane émet moins de dioxyde de carbone que l'éthane",
            "À énergie égale, les deux combustibles émettent la même masse de dioxyde de carbone",
            "L'écart vient de la proportion d'hydrogène : plus elle est grande, moins la combustion émet de dioxyde de carbone par mégajoule",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Éthane** : $2$ C, donc $2$ mol de $\ce{CO2}$, soit $2 \times 44{,}0 = 88{,}0$ g : juste.
2. **Par mégajoule** : $\dfrac{88{,}0\ \mathrm{g}}{1{,}428\ \mathrm{MJ}} \approx 61{,}6$ g/MJ : juste.
3. **Hexane** : $6 \times 44{,}0 = 264$ g pour $3{,}855$ MJ, soit $68{,}5$ g/MJ, plus que l'éthane : faux.
4. **Même masse ?** $61{,}6 \neq 68{,}5$ : faux.
5. **Explication** : l'éthane a $3$ H par C, l'hexane $2{,}3$ ; l'hydrogène brûle en eau, sans $\ce{CO2}$ : juste (figure).

::: resultat
Justes : $88{,}0$ g de $\ce{CO2}$ par mole d'éthane, environ $62$ g/MJ, et le rôle de la proportion d'hydrogène.
:::

::: attention Erreur fréquente
Comparer les masses de $\ce{CO2}$ par **mole** de combustible : l'hexane en émet plus par mole, mais il libère aussi plus d'énergie ; on compare **par mégajoule**.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Combustions et équations",
        "intro": "Le comburant d'une bougie, le test à l'eau de chaux, l'hexane, quatre équations, un alcool.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Énergie libérée et énergies de liaison",
        "intro": "Le signe de E_r, deux unités, brûler du méthanol, la méthode des liaisons, le nonane.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Mesurer et choisir un combustible",
        "intro": "Ce qu'il faut peser, le monoxyde de carbone, la paraffine, risques et causes, CO2 par mégajoule.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
