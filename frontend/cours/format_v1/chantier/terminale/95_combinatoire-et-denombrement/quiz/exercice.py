# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Combinatoire et dénombrement » (notion 95) : une association.

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Association de 15 membres (9 femmes, 6 hommes) : bureau, comités, probabilités, photo. Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le bureau d'une association",
    "intro": "Une épreuve type bac en 8 questions : arrangements, combinaisons, complémentaire, probabilité, permutations et relation de Pascal.",
    "duree": 25,
    "parties": [
        "Principes de dénombrement",
        "Arrangements et permutations",
        "Combinaisons et triangle de Pascal",
        "Choisir le bon modèle",
    ],
    "contexte": r"""Une association compte $15$ membres : $9$ femmes et $6$ hommes.

- Elle élit un **bureau** : un président, un trésorier et un secrétaire, trois personnes différentes.
- Elle forme aussi des **comités** de $4$ membres, sans fonction particulière.""",
    "contexte_figure": "ex_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Nombre de bureaux",
            "partie": "Arrangements et permutations",
            "enonce": r"Combien de bureaux différents peut-on élire ?",
            "nature": "nombre",
            "reponses": ["2730"],
            "placeholder": "un nombre",
            "acceptees": ["2730", "15*14*13", "2 730"],
            "refusees": ["455", "3375", "42", "2184"],
            "explication": r"""Trois postes distincts, trois personnes différentes : $3$-uplets d'éléments distincts parmi $15$.

$$15 \times 14 \times 13 = 2\,730$$

::: resultat
$2\,730$ bureaux possibles.
:::

::: attention Erreur fréquente
Compter $\binom{15}{3} = 455$ : ce nombre oublie que les postes sont différents.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Nombre de comités",
            "partie": "Combinaisons et triangle de Pascal",
            "enonce": r"Le nombre de comités de $4$ membres est :",
            "choix": [r"$\dbinom{15}{4} = 1\,365$", r"$15^{4} = 50\,625$", r"$15 \times 14 \times 13 \times 12 = 32\,760$", r"$15 \times 4 = 60$"],
            "bonne": 0,
            "explication": r"""Un comité est une **partie** à $4$ éléments : pas d'ordre, pas de répétition.

$$\binom{15}{4} = \frac{15 \times 14 \times 13 \times 12}{4!} = \frac{32\,760}{24} = 1\,365$$

::: resultat
$1\,365$ comités.
:::

::: attention Erreur fréquente
Oublier de diviser par $4!$ : $32\,760$ compte les listes **ordonnées** de $4$ membres.
:::""",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Exactement 2 femmes",
            "partie": "Choisir le bon modèle",
            "enonce": r"Combien de comités comprennent **exactement $2$ femmes** ?",
            "nature": "nombre",
            "reponses": ["540"],
            "placeholder": "un nombre",
            "acceptees": ["540", "36*15"],
            "refusees": ["36", "51", "1365", "270"],
            "explication": r"""On choisit $2$ femmes parmi $9$ **et** $2$ hommes parmi $6$ (les deux autres membres) : on multiplie.

$$\binom{9}{2} \times \binom{6}{2} = 36 \times 15 = 540$$

::: resultat
$540$ comités ont exactement $2$ femmes.
:::

::: attention Erreur fréquente
S'arrêter à $\binom{9}{2} = 36$ : il faut aussi compléter le comité avec $2$ hommes.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Au moins une femme",
            "partie": "Choisir le bon modèle",
            "enonce": r"Remettre dans l'ordre le calcul du nombre de comités comprenant **au moins une femme**.",
            "etapes": [
                r"Nombre total de comités : $\binom{15}{4} = 1\,365$.",
                r"Comités sans aucune femme (que des hommes) : $\binom{6}{4} = 15$.",
                r"Comités avec au moins une femme : $1\,365 - 15 = 1\,350$.",
                r"Probabilité qu'un comité tiré au hasard contienne au moins une femme : $\dfrac{1\,350}{1\,365} = \dfrac{90}{91}$.",
            ],
            "explication": r"""« Au moins une » : on passe au **complémentaire** « aucune », plus simple à compter, puis on le retire du total.

::: resultat
$1\,350$ comités, soit une probabilité de $\dfrac{90}{91}$.
:::

::: attention Erreur fréquente
Additionner « exactement $1$ », « exactement $2$ »… sans en oublier : c'est possible, mais beaucoup plus long et risqué.
:::""",
        },
        {
            "id": "x5",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Symétrie",
            "partie": "Combinaisons et triangle de Pascal",
            "enonce": r"Il y a autant de comités de $4$ membres que de groupes de $11$ membres.",
            "reponse": True,
            "explication": r"""$\binom{15}{4} = \binom{15}{11}$ : choisir les $4$ membres du comité revient à choisir les $11$ qui n'en font pas partie.

::: resultat
Vrai : il y en a $1\,365$ dans les deux cas.
:::""",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Probabilité",
            "partie": "Choisir le bon modèle",
            "enonce": r"On tire au hasard un comité de $4$ membres (tous équiprobables). Quelle est la probabilité qu'il comprenne exactement $2$ femmes ? (fraction irréductible)",
            "nature": "nombre",
            "reponses": ["36/91"],
            "placeholder": "une fraction",
            "acceptees": ["36/91", "540/1365"],
            "refusees": ["2/4", "1/2", "540/2730", "36/1365"],
            "explication": r"""Même modèle (combinaisons) au numérateur et au dénominateur :

$$P = \frac{540}{1\,365} = \frac{36}{91}$$

(on simplifie par $15$).

::: resultat
$P = \dfrac{36}{91} \approx 0{,}396$
:::

::: attention Erreur fréquente
Diviser par le nombre de **bureaux** ($2\,730$) : numérateur et dénominateur doivent compter le même type d'objet.
:::""",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Photo de groupe",
            "partie": "Arrangements et permutations",
            "enonce": r"Les $15$ membres posent en ligne pour une photo, les $9$ femmes à gauche et les $6$ hommes à droite. Le nombre de photos différentes est :",
            "choix": [r"$9! \times 6!$", r"$15!$", r"$9 \times 6$", r"$\dbinom{15}{9}$"],
            "bonne": 0,
            "explication": r"""On range les $9$ femmes dans les $9$ places de gauche ($9!$ façons) **et** les $6$ hommes dans les $6$ places de droite ($6!$ façons).

::: resultat
$9! \times 6! = 362\,880 \times 720 = 261\,273\,600$ photos.
:::

::: attention Erreur fréquente
Répondre $15!$ : ce nombre autorise toutes les positions, sans la contrainte « femmes à gauche ».
:::""",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Synthèse",
            "partie": "Principes de dénombrement",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"L'ensemble des $15$ membres possède $2^{15} = 32\,768$ parties.",
                r"$\dbinom{15}{4} = \dbinom{14}{3} + \dbinom{14}{4}$.",
                r"Il y a $9 \times 14 \times 13 = 1\,638$ bureaux dont le président est une femme.",
                r"Il y a $15^{4}$ comités de $4$ membres.",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""- Nombre de parties d'un ensemble à $15$ éléments : $2^{15}$.
- Relation de Pascal : $\binom{14}{3} + \binom{14}{4} = 364 + 1\,001 = 1\,365$.
- Président : $9$ choix (une femme), puis trésorier : $14$, secrétaire : $13$.
- Un comité n'est pas ordonné et sans répétition : $\binom{15}{4}$, pas $15^{4}$.

::: resultat
Vraies : $2^{15}$ parties, la relation de Pascal, et $1\,638$ bureaux présidés par une femme.
:::

::: attention Erreur fréquente
Utiliser $n^{k}$ dès qu'on choisit $k$ éléments : il suppose l'ordre **et** les répétitions.
:::""",
        },
    ],
}
