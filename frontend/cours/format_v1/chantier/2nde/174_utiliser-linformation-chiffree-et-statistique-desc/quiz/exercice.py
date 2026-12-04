# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Utiliser l'information chiffrée et statistique descriptive » (notion 174).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Une médiathèque : 1 600 inscrits en 2024, 1 840 en 2025 ; tableau croisé des inscrits de 2025 (âge × type
d'emprunt : 368 | 276 | 644 ; 368 | 828 | 1 196 ; 736 | 1 104 | 1 840) ; nombre de documents empruntés en janvier
par 20 inscrits (1, 2, 3, 5, 6, 12 d'effectifs 2, 5, 4, 4, 4, 1 : moyenne 4, médiane 3, Q1 = 2, Q3 = 5,
σ = √6,3 ≈ 2,51). Proportion, taux d'évolution, fréquence conditionnelle, indicateurs, écart type, évolutions
successives (+25 % de 2023 à 2024), intervalle [x̄ − 2σ ; x̄ + 2σ], bilan. Vérifications : verif_quiz.py.
"""

PARTIES = [
    "Proportions",
    "Évolutions",
    "Indicateurs de position : moyenne et médiane",
    "Indicateurs de dispersion",
    "Séries regroupées en classes",
    "Croisement de deux variables qualitatives",
    "Méthodes et erreurs fréquentes",
]
_I, _II, _III, _IV, _V, _VI, _VII = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : les inscrits d'une médiathèque",
    "intro": "Une épreuve en 8 questions : proportion, taux d'évolution, fréquence conditionnelle, moyenne, médiane et quartiles, écart type, évolutions successives, dispersion, bilan.",
    "duree": 30,
    "parties": [_I, _II, _III, _IV, _VI, _VII],
    "contexte": r"""Une médiathèque comptait $1\,600$ inscrits en 2024 et $1\,840$ en 2025. Le premier tableau (figure) répartit les inscrits de 2025 selon leur âge et le type de documents qu'ils empruntent. Le second donne le nombre de documents empruntés en janvier par $20$ inscrits choisis au hasard.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Une proportion",
            "partie": _I,
            "enonce": r"Quelle est la proportion des moins de $18$ ans parmi les inscrits de 2025 ?",
            "choix": [r"$40\,\%$", r"$50\,\%$", r"$20\,\%$", r"Environ $66{,}7\,\%$"],
            "bonne": 0,
            "explication": r"""1. **La partie et le tout** : la partie est l'ensemble des moins de $18$ ans, $736$ inscrits (total de leur colonne) ; le tout est l'ensemble des $1\,840$ inscrits (figure).
2. **Le calcul** : $p = \dfrac{736}{1\,840} = 0{,}4$.
3. **En pourcentage** : $0{,}4 = 40\,\%$ ; contrôle : $40\,\%$ de $1\,840$ font bien $0{,}4 \times 1\,840 = 736$.

::: resultat
$40\,\%$ des inscrits de 2025 ont moins de $18$ ans.
:::

::: attention Erreur fréquente
Diviser par $1\,104$, le nombre des $18$ ans ou plus : on compare alors deux parties entre elles ($\approx 66{,}7\,\%$), pas une partie au tout.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Un taux d'évolution",
            "partie": _II,
            "enonce": r"Entre 2024 et 2025, le nombre d'inscrits a augmenté de $15\,\%$.",
            "reponse": True,
            "explication": r"""1. **Variation absolue** : $1\,840 - 1\,600 = 240$ inscrits de plus.
2. **Taux d'évolution** : on divise par la valeur de **départ** : $t = \dfrac{240}{1\,600} = 0{,}15$.
3. **Coefficient multiplicateur** : $CM = 1 + 0{,}15 = 1{,}15$ et $1{,}15 \times 1\,600 = 1\,840$ (figure).

::: resultat
Vrai : $t = \dfrac{1\,840 - 1\,600}{1\,600} = 0{,}15$, soit une hausse de $15\,\%$.
:::

::: attention Erreur fréquente
Diviser par la valeur d'arrivée : $\dfrac{240}{1\,840} \approx 0{,}13$ ne donne pas le taux d'évolution.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Une fréquence conditionnelle",
            "partie": _VI,
            "enonce": r"Parmi les inscrits de 2025 qui empruntent des livres et des films, quel pourcentage a moins de $18$ ans ? Arrondir à l'unité.",
            "nature": "nombre",
            "reponses": ["57"],
            "acceptees": ["57", "57,1", "368/644*100"],
            "refusees": ["50", "20", "35", "43"],
            "tolerance": 0.15,
            "unite": "%",
            "placeholder": "pourcentage",
            "explication": r"""1. **Population de référence** : « parmi les inscrits qui empruntent des livres et des films » : on divise par le total de cette ligne, $644$ (figure).
2. **La partie** : les moins de $18$ ans de cette ligne sont $368$.
3. **Le calcul** : $\dfrac{368}{644} \approx 0{,}571$, soit environ $57\,\%$.

::: resultat
Environ $57\,\%$ des emprunteurs de films ont moins de $18$ ans.
:::

::: attention Erreur fréquente
Répondre $50\,\%$ : c'est la fréquence des emprunteurs de films **parmi les moins de $18$ ans** ($\dfrac{368}{736}$) ; le numérateur est le même, mais la population de référence a changé.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Moyenne, médiane et quartiles",
            "partie": _III,
            "enonce": r"Associer chaque indicateur de la série des documents empruntés (second tableau) à sa valeur.",
            "gauche": [r"La moyenne", r"La médiane", r"Le premier quartile $Q_1$", r"Le troisième quartile $Q_3$"],
            "droite": [r"$4$", r"$3$", r"$2$", r"$5$"],
            "explication": r"""1. **Moyenne** : $\bar{x} = \dfrac{2 \times 1 + 5 \times 2 + 4 \times 3 + 4 \times 5 + 4 \times 6 + 1 \times 12}{20} = \dfrac{80}{20} = 4$.
2. **Médiane** : $N = 20$ est pair ; les valeurs de rangs $10$ et $11$ valent toutes deux $3$ (effectifs cumulés $2$, $7$, $11$, $15$, $19$, $20$), donc $\mathrm{Me} = 3$ (figure).
3. **Quartiles** : $\dfrac{20}{4} = 5$, la valeur de rang $5$ est $Q_1 = 2$ ; $\dfrac{3 \times 20}{4} = 15$, la valeur de rang $15$ est $Q_3 = 5$.

::: resultat
Moyenne $4$ ; médiane $3$ ; $Q_1 = 2$ ; $Q_3 = 5$.
:::

::: attention Erreur fréquente
Oublier les effectifs : la moyenne des six valeurs différentes, $\dfrac{29}{6} \approx 4{,}8$, n'est pas la moyenne de la série ; on divise la somme pondérée par l'effectif total $N = 20$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "L'écart type",
            "partie": _IV,
            "enonce": r"Quel est l'écart type $\sigma$ de la série des documents empruntés, arrondi au centième ?",
            "choix": [r"$2{,}51$", r"$6{,}3$", r"$3$", r"$11{,}22$"],
            "bonne": 0,
            "explication": r"""1. **La moyenne** : $\bar{x} = 4$ (question précédente).
2. **Les carrés des écarts, pondérés** : $2 \times 9 + 5 \times 4 + 4 \times 1 + 4 \times 1 + 4 \times 4 + 1 \times 64 = 126$ (figure).
3. **Division par $N$, puis racine** : $\dfrac{126}{20} = 6{,}3$, donc $\sigma = \sqrt{6{,}3} \approx 2{,}51$.

::: resultat
$\sigma = \sqrt{6{,}3} \approx 2{,}51$ documents.
:::

::: attention Erreur fréquente
Oublier la racine carrée ($6{,}3$), oublier de diviser par $N$ ($\sqrt{126} \approx 11{,}22$) ou confondre avec l'écart interquartile $Q_3 - Q_1 = 3$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "ordre",
            "niveau": "Approfondissement",
            "theme": "Deux évolutions successives",
            "partie": _II,
            "enonce": r"Le nombre d'inscrits avait déjà augmenté de $25\,\%$ entre 2023 et 2024. Remettre dans l'ordre le calcul de l'évolution globale entre 2023 et 2025.",
            "etapes": [
                r"De 2023 à 2024 : $CM_1 = 1 + 0{,}25 = 1{,}25$",
                r"De 2024 à 2025 : $CM_2 = \dfrac{1\,840}{1\,600} = 1{,}15$",
                r"Coefficient global : $CM = CM_1 \times CM_2 = 1{,}4375$",
                r"Taux global : $t = CM - 1 = 0{,}4375$",
                r"Conclusion : hausse de $43{,}75\,\%$ entre 2023 et 2025, et non de $40\,\%$",
            ],
            "explication": r"""1. **Un coefficient par évolution** : $CM_1 = 1{,}25$ (hausse de $25\,\%$) et $CM_2 = \dfrac{1\,840}{1\,600} = 1{,}15$.
2. **Évolutions successives** : on **multiplie** les coefficients : $CM = 1{,}25 \times 1{,}15 = 1{,}4375$ (figure).
3. **Taux global** : $t = 1{,}4375 - 1 = 0{,}4375$, soit $+43{,}75\,\%$ ; contrôle : en 2023, il y avait $\dfrac{1\,600}{1{,}25} = 1\,280$ inscrits, et $1\,280 \times 1{,}4375 = 1\,840$.

::: resultat
Entre 2023 et 2025, le nombre d'inscrits a augmenté de $43{,}75\,\%$.
:::

::: attention Erreur fréquente
Additionner les taux : $25\,\% + 15\,\% = 40\,\%$ est faux, car la seconde hausse porte sur un nombre d'inscrits déjà augmenté.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Valeurs proches de la moyenne",
            "partie": _IV,
            "enonce": r"On prend $\bar{x} = 4$ et $\sigma \approx 2{,}51$. Quel pourcentage des $20$ inscrits du second tableau ont emprunté un nombre de documents compris dans l'intervalle $[\bar{x} - 2\sigma\,;\bar{x} + 2\sigma]$ ?",
            "nature": "nombre",
            "reponses": ["95"],
            "acceptees": ["95", "19/20*100"],
            "refusees": ["100", "90", "5", "19", "83"],
            "tolerance": 0,
            "unite": "%",
            "placeholder": "pourcentage",
            "explication": r"""1. **Les bornes** : $4 - 2 \times 2{,}51 = -1{,}02$ et $4 + 2 \times 2{,}51 = 9{,}02$.
2. **Les valeurs dedans** : $1$, $2$, $3$, $5$ et $6$ sont dans $[-1{,}02\,;9{,}02]$, soit $2 + 5 + 4 + 4 + 4 = 19$ inscrits ; seule la valeur $12$ est en dehors (figure).
3. **Le pourcentage** : $\dfrac{19}{20} = 0{,}95$, soit $95\,\%$.

::: resultat
$95\,\%$ des inscrits du relevé sont dans $[\bar{x} - 2\sigma\,;\bar{x} + 2\sigma]$.
:::

::: attention Erreur fréquente
Compter les valeurs différentes ($5$ sur $6$, soit environ $83\,\%$) au lieu des inscrits : il faut tenir compte des effectifs.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Bilan sur la médiathèque",
            "partie": _VII,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"Une baisse de $15\,\%$ en 2026 ramènerait le nombre d'inscrits à $1\,600$",
                r"$20\,\%$ des inscrits de 2025 ont moins de $18$ ans et empruntent des livres et des films",
                r"Comme $50\,\%$ des moins de $18$ ans empruntent des films, $50\,\%$ des emprunteurs de films ont moins de $18$ ans",
                r"Si la valeur $12$ du second tableau était remplacée par $6$, la médiane resterait égale à $3$",
                r"Si la valeur $12$ du second tableau était remplacée par $6$, la moyenne passerait de $4$ à $3{,}7$",
            ],
            "bonnes": [1, 3, 4],
            "explication": r"""1. **Évolution réciproque** : $1\,840 \times 0{,}85 = 1\,564 \ne 1\,600$ ; il faudrait le coefficient $\dfrac{1}{1{,}15} \approx 0{,}87$, une baisse d'environ $13\,\%$ : faux.
2. **Proportion de proportion** : $0{,}4 \times 0{,}5 = 0{,}2$, et $\dfrac{368}{1\,840} = 0{,}2$ : vrai ; en revanche, parmi les emprunteurs de films, $\dfrac{368}{644} \approx 57\,\%$ ont moins de $18$ ans : faux (figure).
3. **Changer $12$ en $6$** : les valeurs de rangs $10$ et $11$ restent égales à $3$, la médiane ne bouge pas : vrai ; la somme passe de $80$ à $74$ et $\dfrac{74}{20} = 3{,}7$ : vrai.

::: resultat
Vraies : $20\,\%$ des inscrits ont moins de $18$ ans et empruntent des films ; la médiane resterait $3$ ; la moyenne passerait à $3{,}7$.
:::

::: attention Erreur fréquente
Croire qu'une baisse de $15\,\%$ annule une hausse de $15\,\%$ : les deux taux ne portent pas sur la même valeur de départ.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
