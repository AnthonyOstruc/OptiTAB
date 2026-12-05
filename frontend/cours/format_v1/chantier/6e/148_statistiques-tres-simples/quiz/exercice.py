# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Statistiques très simples » (6e, notion 148).
De la 6e au CE1 : 2 quiz de cours puis cette épreuve (numéro 4). Le club journal prépare un article sur la course
solidaire du collège : diagramme en barres des coureurs par niveau, diagramme circulaire des moyens de venir, total
des coureurs, courbe des participations, tableau des dons, proportions de participants, affirmations à vérifier,
partage des dons d'après les angles.
Les huit questions couvrent les sept parties du cours. Données différentes du cours, des exercices et de la fiche.
Tout est recalculé par verif_quiz.py.
"""
PARTIES = [
    "Lire un diagramme en barres",
    "Lire un diagramme circulaire",
    "Lire une courbe",
    "Lire un tableau",
    "Comparer des groupes de tailles différentes",
    "Passer du diagramme au tableau",
    "Exercer son esprit critique",
]
_I, _II, _III, _IV, _V, _VI, _VII = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la course solidaire",
    "intro": "Une épreuve en 8 questions sur les graphiques et les tableaux d'une course solidaire : barres, disque, courbe, tableau, proportions et esprit critique.",
    "duree": 15,
    "parties": PARTIES,
    "contexte": r"""Chaque année, le collège organise une course solidaire : les coureurs récoltent des dons pour deux associations et reçoivent un tee-shirt. Le club journal rassemble les diagrammes, la courbe et le tableau de l'édition $2025$ pour écrire un article.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Les coureurs de 4e",
            "partie": _I,
            "enonce": r"Le diagramme donne le nombre de coureurs de chaque niveau en $2025$ (figure). Combien de coureurs de 4e ont participé ?",
            "figure": "x1_enonce",
            "choix": [r"$30$", r"$5$", r"$24$", r"$36$"],
            "bonne": 0,
            "explication": r"""1. **Le pas** : les nombres écrits vont de $12$ en $12$, et un trait sépare chaque intervalle en deux : une ligne vaut $12 \div 2 = 6$ coureurs (figure).
2. **La barre de la 4e** : son haut est sur la ligne située entre $24$ et $36$.
3. **Lire** : $24 + 6 = 30$ coureurs.

::: resultat
$30$ coureurs de 4e ont participé.
:::

::: attention Erreur fréquente
Compter les lignes ($5$) sans regarder ce que vaut chacune : il faut multiplier par le pas, $5 \times 6 = 30$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Les tailles des tee-shirts",
            "partie": _II,
            "enonce": r"Le diagramme circulaire montre les tailles des tee-shirts commandés pour les coureurs (figure). La moitié des tee-shirts commandés sont de taille M.",
            "figure": "x2_enonce",
            "reponse": True,
            "explication": r"""1. **Le disque entier** : il représente tous les tee-shirts commandés (figure).
2. **Le secteur « M »** : ses deux bords sont dans le prolongement l'un de l'autre, il forme un demi-disque, un angle de $180^\circ$.
3. **Conclure** : un demi-disque, c'est la moitié du disque, donc la moitié des tee-shirts.

::: resultat
Vrai : le secteur « M » est un demi-disque ; la moitié des tee-shirts commandés sont de taille M.
:::

::: attention Erreur fréquente
Juger « à l'œil » qu'un grand secteur est plus de la moitié : on cherche les repères, le demi-disque ($180^\circ$) et le quart ($90^\circ$).
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Du diagramme au total",
            "partie": _VI,
            "enonce": r"Avec le diagramme des coureurs par niveau (figure), combien de coureurs ont participé en tout ?",
            "figure": "x3_enonce",
            "nature": "nombre",
            "reponses": ["180"],
            "acceptees": ["180"],
            "refusees": ["30", "60"],
            "placeholder": "nombre de coureurs",
            "unite": "coureurs",
            "explication": r"""1. **Lire chaque barre** avec le pas de $6$ : 6e $60$, 5e $36$, 4e $30$, 3e $54$ (figure).
2. **Écrire le tableau** des quatre niveaux, puis additionner : $60 + 36 + 30 + 54 = 180$.
3. **Contrôler** : $60 + 30 = 90$ et $36 + 54 = 90$ ; $90 + 90 = 180$.

::: resultat
$180$ coureurs ont participé en tout.
:::

::: attention Erreur fréquente
Additionner les nombres de lignes ($10 + 6 + 5 + 9 = 30$) au lieu des valeurs lues : chaque ligne vaut $6$ coureurs.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La plus forte hausse",
            "partie": _III,
            "enonce": r"La courbe donne le nombre de coureurs à chaque édition, de $2021$ à $2025$ (figure). Entre quelles éditions le nombre de coureurs a-t-il le plus augmenté ?",
            "figure": "x4_enonce",
            "choix": [r"Entre $2022$ et $2023$", r"Entre $2024$ et $2025$", r"Entre $2021$ et $2022$", r"Entre $2023$ et $2024$"],
            "bonne": 0,
            "explication": r"""1. **Lire les points** : $80$ en $2021$, $100$ en $2022$, $140$ en $2023$, $160$ en $2024$ et $180$ en $2025$ (figure).
2. **Calculer chaque hausse** : $100 - 80 = 20$ ; $140 - 100 = 40$ ; $160 - 140 = 20$ ; $180 - 160 = 20$.
3. **Comparer** : la plus grande hausse est $40$, entre $2022$ et $2023$ : c'est là que la courbe monte le plus fort.

::: resultat
Entre $2022$ et $2023$ : $40$ coureurs de plus.
:::

::: attention Erreur fréquente
Choisir la fin de la courbe parce qu'elle est la plus haute : la plus forte hausse est là où la courbe est la plus pentue, pas là où elle est la plus haute.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Les dons par niveau",
            "partie": _IV,
            "enonce": r"Le tableau donne les dons récoltés par chaque niveau, en euros (figure). Ranger les niveaux du plus grand don au plus petit.",
            "figure": "x5_enonce",
            "etapes": [
                r"La 6e.",
                r"La 3e.",
                r"La 5e.",
                r"La 4e.",
            ],
            "explication": r"""1. **Lire le tableau** : 6e $312\ \text{€}$, 5e $258\ \text{€}$, 4e $240\ \text{€}$, 3e $270\ \text{€}$ (figure).
2. **Comparer** : $312 > 270 > 258 > 240$.
3. **Contrôler avec la case « total »** : $312 + 258 + 240 + 270 = 1\,080\ \text{€}$, le total écrit dans le tableau.

::: resultat
6e ($312\ \text{€}$), 3e ($270\ \text{€}$), 5e ($258\ \text{€}$), 4e ($240\ \text{€}$).
:::

::: attention Erreur fréquente
Ranger les niveaux dans l'ordre des classes (6e, 5e, 4e, 3e) sans lire les montants : les élèves de 3e ont donné plus que ceux de 5e.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "En proportion",
            "partie": _V,
            "enonce": r"En 6e, $60$ élèves sur $140$ ont couru ; en 3e, $54$ élèves sur $90$. La 6e est le niveau qui a le plus participé, en proportion.",
            "reponse": False,
            "explication": r"""1. **Comparer des parts** : les deux niveaux n'ont pas le même nombre d'élèves ; on compare « $60$ sur $140$ » et « $54$ sur $90$ » (figure).
2. **La 3e** : la moitié de $90$ est $45$, et $54 > 45$ : plus de la moitié des élèves de 3e ont couru.
3. **La 6e** : la moitié de $140$ est $70$, et $60 < 70$ : moins de la moitié des élèves de 6e ont couru.

::: resultat
Faux : en 3e, plus de la moitié des élèves ont couru, en 6e moins de la moitié ; en proportion, ce sont les élèves de 3e qui ont le plus participé.
:::

::: attention Erreur fréquente
Comparer les nombres de coureurs ($60 > 54$) alors que les niveaux n'ont pas la même taille : on compare des proportions.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Des phrases pour l'article",
            "partie": _VII,
            "enonce": r"Le club journal propose ces phrases sur la courbe des participations, de $2021$ à $2025$ (figure). Cocher celles qui sont justes.",
            "figure": "x7_enonce",
            "choix": [r"Le nombre de coureurs a augmenté de $100$ entre $2021$ et $2025$.",
                      r"Le nombre de coureurs a plus que doublé entre $2021$ et $2025$.",
                      r"La courbe ne descend jamais.",
                      r"Le nombre de coureurs a triplé entre $2021$ et $2025$.",
                      r"On peut être sûr qu'il y aura $200$ coureurs en $2026$."],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **La hausse totale** : $180 - 80 = 100$ coureurs ; le double de $80$ est $160$, et $180 > 160$ : le nombre a plus que doublé ; le triple, $3 \times 80 = 240$, n'est pas atteint (figure).
2. **D'une édition à l'autre** : les hausses sont $20$, $40$, $20$ puis $20$ ; aucune n'est une baisse : la courbe ne descend jamais.
3. **L'avenir** : la courbe s'arrête en $2025$ ; rien n'est encore mesuré pour $2026$ : on peut imaginer une suite, pas en être sûr.

::: resultat
Justes : le nombre de coureurs a augmenté de $100$ ; il a plus que doublé ; la courbe ne descend jamais.
:::

::: attention Erreur fréquente
Écrire « a triplé » dès qu'une hausse paraît forte : on vérifie en calculant le double, $2 \times 80 = 160$, et le triple, $3 \times 80 = 240$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Le partage des dons",
            "partie": _II,
            "enonce": r"Les $1\,080\ \text{€}$ de dons sont partagés entre le refuge pour animaux, l'épicerie solidaire et les frais de la course. Le diagramme circulaire montre ce partage, avec les angles (figure). Combien d'euros reçoit le refuge pour animaux ?",
            "figure": "x8_enonce",
            "nature": "nombre",
            "reponses": ["360"],
            "acceptees": ["360"],
            "refusees": ["120", "540", "180"],
            "placeholder": "montant",
            "unite": "€",
            "explication": r"""1. **La part du refuge** : son secteur mesure $120^\circ$ sur les $360^\circ$ du disque ; $3 \times 120 = 360$, c'est donc le tiers du disque (figure).
2. **Le montant** : le tiers de $1\,080\ \text{€}$, c'est $1\,080 \div 3 = 360\ \text{€}$.
3. **Contrôler** : épicerie solidaire, $180^\circ$, la moitié : $540\ \text{€}$ ; frais, $60^\circ$, le sixième : $180\ \text{€}$ ; $360 + 540 + 180 = 1\,080$.

::: resultat
Le refuge pour animaux reçoit $360\ \text{€}$.
:::

::: attention Erreur fréquente
Répondre $120$ en prenant l'angle pour un montant : l'angle donne la part du disque, il faut ensuite prendre cette part du total.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
