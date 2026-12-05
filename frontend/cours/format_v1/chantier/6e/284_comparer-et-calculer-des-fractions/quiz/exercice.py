# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Comparer et calculer des fractions » (6e, notion 284).
De la 6e au CE1 : 2 quiz de cours puis cette épreuve (numéro 3). La kermesse du collège : un cake à simplifier,
deux stands à comparer, des crêpes au sucre (fraction d'une quantité), des carnets de tickets (sommes et reste), la
tombola (étapes d'un problème), un stand de gâteaux (le tiers de ce qui reste), un panneau de fractions entre $1$ et
$\dfrac{5}{3}$, les recettes (retrouver le tout à partir d'une partie).
Les huit questions couvrent les cinq parties du cours. Données différentes du cours, des exercices et de la fiche.
Tout est recalculé par verif_quiz.py.
"""
PARTIES = [
    "Écrire un même nombre autrement",
    "Comparer, encadrer, ranger",
    "Additionner et soustraire",
    "Multiplier ; prendre une fraction",
    "Résoudre un problème",
]
_I, _II, _III, _IV, _V = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la kermesse du collège",
    "intro": "Une épreuve en 8 questions : fractions égales, comparaisons, calculs et problèmes autour de la kermesse.",
    "duree": 15,
    "parties": PARTIES,
    "contexte": r"""Maëlys et Hugo tiennent des stands à la kermesse de fin d'année du collège : gâteaux et crêpes, jeux, tombola et maquillage. Ils utilisent des fractions pour préparer les stands, suivre les ventes et faire les comptes de la journée.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le cake de Hugo",
            "partie": _I,
            "enonce": r"Hugo a découpé un cake en $18$ parts égales ; il en a vendu $15$ (figure : parts vendues en bleu). Quelle fraction du cake a-t-il vendue, écrite sous forme simplifiée ?",
            "figure": "x1_enonce",
            "choix": [r"$\dfrac{5}{6}$", r"$\dfrac{1}{6}$", r"$\dfrac{6}{5}$", r"$\dfrac{13}{16}$"],
            "bonne": 0,
            "explication": r"""1. **Écrire la fraction** : $15$ parts vendues sur $18$ : Hugo a vendu $\dfrac{15}{18}$ du cake.
2. **Simplifier** : $15$ et $18$ sont tous les deux dans la table de $3$ : $\dfrac{15}{18} = \dfrac{15 \div 3}{18 \div 3} = \dfrac{5}{6}$ ; $5$ et $6$ n'ont plus de diviseur commun autre que $1$.
3. **Voir sur le cake** : en regroupant les parts par $3$, on obtient $6$ colonnes, dont $5$ sont vendues (figure).

::: resultat
Hugo a vendu les $\dfrac{5}{6}$ du cake.
:::

::: attention Erreur fréquente
Enlever le même nombre en haut et en bas : $\dfrac{15 - 2}{18 - 2} = \dfrac{13}{16}$ n'est pas égal à $\dfrac{15}{18}$. Pour simplifier, on divise par un diviseur commun.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Deux stands à comparer",
            "partie": _II,
            "enonce": r"Le stand de pêche a accueilli les $\dfrac{7}{10}$ des visiteurs de la kermesse, le stand de maquillage les $\dfrac{13}{20}$ (figure). Le stand de pêche a accueilli plus de visiteurs que le stand de maquillage.",
            "figure": "x2_enonce",
            "reponse": True,
            "explication": r"""1. **Même dénominateur** : $20 = 10 \times 2$, donc $\dfrac{7}{10} = \dfrac{7 \times 2}{10 \times 2} = \dfrac{14}{20}$ (figure).
2. **Comparer les numérateurs** : $14 > 13$, donc $\dfrac{14}{20} > \dfrac{13}{20}$.
3. **Conclure** : $\dfrac{7}{10} > \dfrac{13}{20}$ : le stand de pêche a accueilli plus de visiteurs.

::: resultat
Vrai : $\dfrac{7}{10} = \dfrac{14}{20}$ et $\dfrac{14}{20} > \dfrac{13}{20}$.
:::

::: attention Erreur fréquente
Comparer $7$ et $13$ sans changer de dénominateur : $7 < 13$ ferait croire, à tort, que le stand de maquillage l'emporte.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Les crêpes au sucre",
            "partie": _IV,
            "enonce": r"Maëlys a préparé $45$ crêpes ; les $\dfrac{4}{15}$ sont au sucre (figure). Combien de crêpes au sucre a-t-elle préparées ?",
            "figure": "x3_enonce",
            "nature": "nombre",
            "reponses": ["12"],
            "acceptees": ["12"],
            "refusees": ["3", "180", "41", "11"],
            "placeholder": "nombre de crêpes",
            "explication": r"""1. **Un quinzième** : $\dfrac{1}{15}$ de $45$ crêpes, c'est $45 \div 15 = 3$ crêpes (figure).
2. **Quatre quinzièmes** : on prend $4$ parts : $3 \times 4 = 12$ crêpes.
3. **Vérifier** : $\dfrac{4}{15}$ est moins que la moitié, car $4 \times 2 < 15$ ; et $12$ est bien moins que la moitié de $45$.

::: resultat
Maëlys a préparé $12$ crêpes au sucre.
:::

::: attention Erreur fréquente
Multiplier $45$ par $4$ sans diviser par $15$ : on trouve $180$ crêpes, plus que le total.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Les carnets de tickets",
            "partie": _III,
            "enonce": r"Chaque jeu dispose d'un carnet de tickets. Le tableau donne la fraction du carnet utilisée le matin et l'après-midi (figure). Associer chaque jeu à la fraction de son carnet qui reste le soir.",
            "figure": "x4_enonce",
            "gauche": [r"Pêche", r"Quilles", r"Fléchettes", r"Anneaux"],
            "droite": [r"$\dfrac{1}{6}$", r"$\dfrac{1}{10}$", r"$\dfrac{5}{16}$", r"$\dfrac{2}{9}$"],
            "explication": r"""1. **Même dénominateur** : $\dfrac{3}{4} = \dfrac{9}{12}$ ; $\dfrac{1}{5} = \dfrac{2}{10}$ ; $\dfrac{1}{2} = \dfrac{8}{16}$ ; $\dfrac{2}{3} = \dfrac{6}{9}$.
2. **Additionner** : pêche : $\dfrac{1}{12} + \dfrac{9}{12} = \dfrac{10}{12}$ ; quilles : $\dfrac{2}{10} + \dfrac{7}{10} = \dfrac{9}{10}$ ; fléchettes : $\dfrac{3}{16} + \dfrac{8}{16} = \dfrac{11}{16}$ ; anneaux : $\dfrac{6}{9} + \dfrac{1}{9} = \dfrac{7}{9}$.
3. **Ce qui reste** : le carnet entier vaut $1$ : $1 - \dfrac{10}{12} = \dfrac{2}{12} = \dfrac{1}{6}$ ; $1 - \dfrac{9}{10} = \dfrac{1}{10}$ ; $1 - \dfrac{11}{16} = \dfrac{5}{16}$ ; $1 - \dfrac{7}{9} = \dfrac{2}{9}$ (figure).

::: resultat
Pêche : $\dfrac{1}{6}$ ; quilles : $\dfrac{1}{10}$ ; fléchettes : $\dfrac{5}{16}$ ; anneaux : $\dfrac{2}{9}$.
:::

::: attention Erreur fréquente
Additionner les dénominateurs ($\dfrac{1}{12} + \dfrac{3}{4}$ ne fait pas $\dfrac{4}{16}$), ou donner la fraction utilisée au lieu de la fraction qui reste.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Les lots de la tombola",
            "partie": _V,
            "enonce": r"La tombola compte $48$ lots : $\dfrac{1}{3}$ sont des jeux, $\dfrac{5}{12}$ des livres et le reste des peluches (figure). Hugo cherche le nombre de peluches. Remettre les étapes de sa résolution dans l'ordre.",
            "figure": "x5_enonce",
            "etapes": [
                r"Le tout, ce sont les $48$ lots : ils valent $1$ (toute la tombola).",
                r"Jeux et livres : $\dfrac{1}{3} + \dfrac{5}{12} = \dfrac{4}{12} + \dfrac{5}{12} = \dfrac{9}{12}$ des lots.",
                r"Peluches : $1 - \dfrac{9}{12} = \dfrac{3}{12}$ des lots.",
                r"En nombre : $(48 \div 12) \times 3 = 12$ peluches.",
                r"Vérification : $16 + 20 + 12 = 48$ lots.",
            ],
            "explication": r"""1. **Repérer le tout** : les $48$ lots valent $1$ ; on écrit chaque partie en douzièmes, car $12 = 3 \times 4$ (figure).
2. **Calculer les fractions** : jeux et livres : $\dfrac{4}{12} + \dfrac{5}{12} = \dfrac{9}{12}$ ; peluches : $1 - \dfrac{9}{12} = \dfrac{3}{12}$ des lots.
3. **Revenir aux quantités, puis vérifier** : $\dfrac{1}{12}$ des lots, c'est $48 \div 12 = 4$ lots : $16$ jeux, $20$ livres et $12$ peluches ; $16 + 20 + 12 = 48$.

::: resultat
Le tout, puis jeux et livres, puis la fraction des peluches, puis leur nombre, puis la vérification : il y a $12$ peluches.
:::

::: attention Erreur fréquente
Passer aux nombres avant d'avoir trouvé la fraction des peluches, ou oublier de vérifier que les trois parts font bien $48$ lots.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Le tiers de ce qui reste",
            "partie": _IV,
            "enonce": r"Le stand de gâteaux avait $36$ parts. Le matin, Maëlys vend les $\dfrac{5}{12}$ des parts ; l'après-midi, elle vend le tiers des parts qui restaient (figure). Le soir, il reste $9$ parts.",
            "figure": "x6_enonce",
            "reponse": False,
            "explication": r"""1. **Le matin** : $\dfrac{5}{12}$ de $36$ parts : $(36 \div 12) \times 5 = 15$ parts vendues ; il en reste $36 - 15 = 21$ (figure).
2. **L'après-midi** : le tiers des parts qui restaient : $21 \div 3 = 7$ parts vendues ; il en reste $21 - 7 = 14$.
3. **Repérer le piège** : calculer $\dfrac{5}{12} + \dfrac{1}{3} = \dfrac{9}{12}$, puis garder $\dfrac{3}{12}$ des $36$ parts (soit $9$), revient à prendre le tiers de $36$ parts, alors que le tiers porte sur les $21$ parts qui restaient.

::: resultat
Faux : le soir, il reste $14$ parts, pas $9$.
:::

::: attention Erreur fréquente
Additionner $\dfrac{5}{12}$ et $\dfrac{1}{3}$ comme si les deux fractions portaient sur le même tout : le tiers est pris sur ce qui restait.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Entre un et cinq tiers",
            "partie": _II,
            "enonce": r"Maëlys doit coller sur un panneau les étiquettes des fractions comprises entre $1$ et $\dfrac{5}{3}$ (figure). Cocher les fractions qui conviennent.",
            "figure": "x7_enonce",
            "choix": [r"$\dfrac{4}{3}$", r"$\dfrac{13}{9}$", r"$\dfrac{11}{6}$", r"$\dfrac{8}{9}$", r"$\dfrac{19}{12}$"],
            "bonnes": [0, 1, 4],
            "explication": r"""1. **Comparer à $1$** : $\dfrac{8}{9} < 1$, car $8 < 9$ : cette fraction ne convient pas ; les autres dépassent $1$ (figure).
2. **Écrire $\dfrac{5}{3}$ avec les mêmes dénominateurs** : $\dfrac{5}{3} = \dfrac{15}{9} = \dfrac{10}{6} = \dfrac{20}{12}$.
3. **Comparer les numérateurs** : $4 < 5$ ; $13 < 15$ ; $19 < 20$ : $\dfrac{4}{3}$, $\dfrac{13}{9}$ et $\dfrac{19}{12}$ conviennent ; mais $11 > 10$ : $\dfrac{11}{6}$ dépasse $\dfrac{5}{3}$.

::: resultat
Justes : $\dfrac{4}{3}$ ; $\dfrac{13}{9}$ ; $\dfrac{19}{12}$.
:::

::: attention Erreur fréquente
Comparer $\dfrac{11}{6}$ et $\dfrac{5}{3}$ en regardant seulement les numérateurs ou seulement les dénominateurs : il faut d'abord écrire $\dfrac{5}{3} = \dfrac{10}{6}$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Les recettes de la journée",
            "partie": _V,
            "enonce": r"Les gâteaux ont rapporté les $\dfrac{7}{15}$ des recettes de la kermesse, la tombola $\dfrac{1}{3}$ et les jeux le reste, soit $84\ \text{€}$ (figure). Combien la kermesse a-t-elle rapporté en tout ?",
            "figure": "x8_enonce",
            "nature": "nombre",
            "reponses": ["420"],
            "acceptees": ["420"],
            "refusees": ["16,8", "252", "1260", "168"],
            "placeholder": "montant",
            "unite": "€",
            "explication": r"""1. **La fraction des jeux** : $\dfrac{1}{3} = \dfrac{5}{15}$ ; gâteaux et tombola : $\dfrac{7}{15} + \dfrac{5}{15} = \dfrac{12}{15}$ ; jeux : $1 - \dfrac{12}{15} = \dfrac{3}{15}$ des recettes (figure).
2. **Une part** : $3$ quinzièmes valent $84\ \text{€}$, donc un quinzième vaut $84 \div 3 = 28\ \text{€}$.
3. **Le tout** : $15 \times 28 = 420\ \text{€}$. Vérification : $\dfrac{3}{15}$ de $420\ \text{€}$, c'est $(420 \div 15) \times 3 = 84\ \text{€}$.

::: resultat
La kermesse a rapporté $420\ \text{€}$ en tout.
:::

::: attention Erreur fréquente
Prendre $\dfrac{3}{15}$ de $84\ \text{€}$ (on trouverait $16{,}8\ \text{€}$) : ici, $84\ \text{€}$ est une partie, et l'on cherche le tout.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
