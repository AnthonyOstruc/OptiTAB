# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Carrés et cubes » (5e, notion 267).

Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
La chambre de Mehdi : un tapis carré de 1,69 m² (côté 1,3 m), un coffre cubique de 8 dm d'arête (8³ = 512 dm³ = 512 L,
fond 64 dm²), une chambre carrée de 12 m² (côté entre 3 m et 4 m), deux boîtes de 4 dm rangées dans le coffre
(512 − 128 = 384 dm³ libres), l'égalité x³ = 3x² (vraie pour 3, fausse pour 1), un tapis de côté double (6,76 m²),
le coffre de la sœur de 4 dm d'arête (8 fois plus petit).
Quatre parties du cours, dans l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Carré et cube d'un nombre",
    "Les carrés et les cubes à connaître",
    "Calculer avec des carrés et des cubes",
    "Aires et volumes",
]
_DEF, _CONN, _CALC, _AV = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la chambre de Mehdi",
    "intro": "Une épreuve en 8 questions : carré et cube d’un nombre, carrés parfaits, priorités et lettres, aires et volumes.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Mehdi aménage sa chambre : il pose un tapis carré au sol et range ses jouets dans un coffre cubique de $8$ dm d’arête (figure).""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Les cubes en mousse",
            "partie": _DEF,
            "enonce": r"Mehdi remplit le coffre de cubes en mousse de $1$ dm d’arête : $8$ couches de $8 \times 8$ cubes. Quelle écriture donne le nombre de cubes ?",
            "choix": [r"$8^3$", r"$8 \times 3$", r"$3^8$", r"$8^2$"],
            "bonne": 0,
            "explication": r"""1. **Une couche** : $8 \times 8$ cubes (figure).
2. **Les couches** : $8$ couches, donc $8 \times 8 \times 8$ cubes : trois facteurs égaux à $8$.
3. **La notation** : $8 \times 8 \times 8 = 8^3$, soit $512$ cubes.

::: resultat
$8^3$, soit $512$ cubes.
:::

::: attention Erreur fréquente
Écrire $8 \times 3$ : l’exposant $3$ compte les facteurs égaux, ce n’est pas un facteur.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le côté du tapis",
            "partie": _CONN,
            "enonce": r"Le tapis carré a une aire de $1{,}69$ m². Mehdi affirme que son côté mesure $1{,}3$ m.",
            "reponse": True,
            "explication": r"""1. **Ce qu’on vérifie** : le côté $c$ du tapis doit vérifier $c^2 = 1{,}69$ (figure).
2. **Le calcul** : $13 \times 13 = 169$, donc $1{,}3 \times 1{,}3 = 1{,}69$.
3. **Conclure** : $1{,}3^2 = 1{,}69$ : le côté mesure bien $1{,}3$ m ; l’affirmation est vraie.

::: resultat
Vrai : $1{,}3^2 = 1{,}69$.
:::

::: attention Erreur fréquente
Diviser l’aire par $2$ : on cherche un nombre qui, multiplié par lui-même, donne $1{,}69$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La taille de la chambre",
            "partie": _CONN,
            "enonce": r"La chambre est carrée et son sol a une aire de $12$ m². Entre quelles longueurs se trouve le côté de la chambre ?",
            "choix": [r"Entre $3$ m et $4$ m", r"Entre $6$ m et $7$ m", r"Entre $11$ m et $12$ m", r"Exactement $6$ m"],
            "bonne": 0,
            "explication": r"""1. **Les carrés voisins** : $3^2 = 9$ et $4^2 = 16$ (figure).
2. **Encadrer** : $9 < 12 < 16$, donc le côté, dont le carré vaut $12$, est entre $3$ m et $4$ m.
3. **Pas un entier** : $12$ n’est pas un carré parfait ; le côté vaut un peu moins de $3{,}5$ m, car $3{,}5^2 = 12{,}25$.

::: resultat
Entre $3$ m et $4$ m.
:::

::: attention Erreur fréquente
Prendre la moitié de l’aire ($6$ m) : un carré de $6$ m de côté aurait une aire de $6^2 = 36$ m².
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La place libre",
            "partie": _CALC,
            "enonce": r"Mehdi range dans le coffre deux boîtes cubiques de $4$ dm d’arête. Le volume qui reste libre, en dm³, vaut $8^3 - 2 \times 4^3$. Calculer ce volume.",
            "nature": "nombre",
            "reponses": ["384"],
            "placeholder": "volume en dm³",
            "unite": "dm³",
            "acceptees": ["384"],
            "refusees": ["0", "480", "32640"],
            "explication": r"""1. **Les puissances d’abord** : $8^3 = 512$ et $4^3 = 64$ (figure).
2. **La multiplication** : $2 \times 64 = 128$ dm³ pour les deux boîtes.
3. **La soustraction** : $512 - 128 = 384$ dm³.

::: resultat
$384$ dm³
:::

::: attention Erreur fréquente
Multiplier par l’exposant ($8 \times 3 - 2 \times 4 \times 3 = 0$) : $8^3 = 8 \times 8 \times 8$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Tester une égalité",
            "partie": _CALC,
            "enonce": r"Mehdi affirme : « L’égalité $x^3 = 3x^2$ est vraie pour tous les nombres $x$, puisqu’elle est vraie pour $x = 3$. »",
            "reponse": False,
            "explication": r"""1. **Pour $x = 3$** : $3^3 = 27$ et $3 \times 3^2 = 3 \times 9 = 27$ : l’égalité est vraie (figure).
2. **Pour $x = 1$** : $1^3 = 1$ et $3 \times 1^2 = 3$ : les deux membres sont différents.
3. **Conclure** : $x = 1$ est un contre-exemple : l’égalité n’est pas vraie pour tous les nombres ; l’affirmation est fausse.

::: resultat
Faux : pour $x = 1$, $x^3$ vaut $1$ et $3x^2$ vaut $3$.
:::

::: attention Erreur fréquente
Conclure à partir d’un seul exemple : un exemple ne prouve pas qu’une égalité est toujours vraie ; un contre-exemple prouve qu’elle ne l’est pas.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le volume du coffre",
            "partie": _AV,
            "enonce": r"Le coffre est un cube de $8$ dm d’arête. Cocher toutes les affirmations justes.",
            "choix": [
                r"Son volume est $512$ dm³, soit $512$ L.",
                r"Son volume est $512\,000$ cm³.",
                r"Son fond a une aire de $64$ dm².",
                r"Son volume est $24$ dm³.",
                r"Son fond a une aire de $640$ cm².",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Le volume** : $8^3 = 8 \times 8 \times 8 = 512$ dm³ ; un dm³ contient un litre : $512$ L (figure).
2. **En centimètres** : $8$ dm, c’est $80$ cm, et $80^3 = 512\,000$ cm³.
3. **Le fond** : un carré de $8$ dm de côté : $8^2 = 64$ dm², soit $6\,400$ cm² et non $640$ ; enfin $8 \times 3 = 24$ n’est pas $8^3$.

::: resultat
Vraies : $512$ dm³, soit $512$ L ; $512\,000$ cm³ ; un fond de $64$ dm².
:::

::: attention Erreur fréquente
Convertir des dm² en cm² en multipliant par $10$ : un dm² contient $10^2 = 100$ cm².
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Un tapis plus grand",
            "partie": _AV,
            "enonce": r"Mehdi achète un nouveau tapis carré dont le côté est deux fois plus long que celui du premier ($1{,}3$ m). Quelle est l’aire du nouveau tapis, en m² ?",
            "nature": "nombre",
            "reponses": ["6,76"],
            "placeholder": "aire en m²",
            "unite": "m²",
            "acceptees": ["6,76"],
            "refusees": ["3,38", "2,6", "5,2"],
            "explication": r"""1. **Le nouveau côté** : $2 \times 1{,}3 = 2{,}6$ m (figure).
2. **L’aire** : $2{,}6^2 = 2{,}6 \times 2{,}6 = 6{,}76$ m².
3. **Le contrôle** : le côté est multiplié par $2$, l’aire par $2^2 = 4$ : $4 \times 1{,}69 = 6{,}76$ m².

::: resultat
$6{,}76$ m²
:::

::: attention Erreur fréquente
Doubler l’aire ($3{,}38$ m²) : quand le côté double, l’aire est multipliée par $4$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Le coffre de la sœur",
            "partie": _AV,
            "enonce": r"Le coffre de la sœur de Mehdi est aussi un cube, de $4$ dm d’arête. Combien de coffres comme celui de sa sœur faudrait-il pour remplir celui de Mehdi ?",
            "choix": [r"$8$", r"$2$", r"$4$", r"$448$"],
            "bonne": 0,
            "explication": r"""1. **Les volumes** : coffre de Mehdi $8^3 = 512$ dm³ ; coffre de sa sœur $4^3 = 64$ dm³ (figure).
2. **Le quotient** : $512 \div 64 = 8$.
3. **Le contrôle** : l’arête est $2$ fois plus longue : $2$ coffres par arête, dans les trois directions : $2 \times 2 \times 2 = 2^3 = 8$.

::: resultat
$8$ coffres.
:::

::: attention Erreur fréquente
Répondre $2$ parce que l’arête est deux fois plus longue : le volume est multiplié par $2^3 = 8$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
