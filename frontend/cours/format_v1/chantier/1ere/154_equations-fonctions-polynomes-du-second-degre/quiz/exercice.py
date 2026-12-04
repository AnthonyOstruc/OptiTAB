# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Équations, fonctions polynômes du second degré » (notion 154).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Enclos rectangulaire contre un mur, 40 m de grillage : A(x) = x(40 − 2x) = −2(x − 10)² + 200 sur ]0 ; 20[ ;
maximum 200 m² (10 m × 20 m) ; A(x) = 150 pour x = 5 ou 15 ; A(x) ≥ 168 sur [6 ; 14] ; avec 48 m, maximum 288 m²
(+ 88 m²) ; pour L mètres, x = L/4 et côté parallèle L/2. Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : l'enclos contre un mur",
    "intro": "Une épreuve en 7 questions : mettre en équation, forme canonique, aire maximale, équation, inéquation, nouvelle longueur de grillage et généralisation.",
    "duree": 25,
    "parties": [
        "Fonctions polynômes du second degré",
        "Équation du second degré",
        "Signe d’un trinôme et inéquations",
        "Choisir la bonne forme pour résoudre un problème",
        "Méthodes et erreurs fréquentes",
    ],
    "contexte": r"""Un éleveur dispose de $40\ \mathrm{m}$ de grillage pour construire un enclos rectangulaire contre un mur : le mur forme un côté, le grillage les trois autres (figure).

On note $x$ la longueur, en mètres, de chacun des deux côtés perpendiculaires au mur, et $A(x)$ l'aire de l'enclos, en $\mathrm{m^2}$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Mettre en équation",
            "partie": "Méthodes et erreurs fréquentes",
            "enonce": r"Quelles sont les valeurs possibles de $x$, et quelle est l'expression de $A(x)$ ?",
            "choix": [
                r"$0 \lt x \lt 20$ et $A(x) = x(40 - 2x)$",
                r"$0 \lt x \lt 40$ et $A(x) = x(40 - x)$",
                r"$0 \lt x \lt 20$ et $A(x) = x(20 - x)$",
                r"$0 \lt x \lt 40$ et $A(x) = x(40 - 2x)$",
            ],
            "bonne": 0,
            "explication": r"""1. **Côté parallèle au mur** : le grillage forme deux côtés de longueur $x$ et un côté de longueur $40 - 2x$.
2. **Valeurs possibles** : il faut $x \gt 0$ et $40 - 2x \gt 0$, soit $x \lt 20$ ; donc $0 \lt x \lt 20$.
3. **Aire** : $A(x) = x(40 - 2x) = -2x^2 + 40x$.

::: resultat
$0 \lt x \lt 20$ et $A(x) = x(40 - 2x) = -2x^2 + 40x$.
:::

::: attention Erreur fréquente
Oublier qu'il y a deux côtés de longueur $x$ (et écrire $40 - x$ pour le côté parallèle au mur), ou ne pas préciser les valeurs possibles : pour $x \ge 20$, le côté parallèle au mur n'existe plus.
:::""",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Forme canonique",
            "partie": "Fonctions polynômes du second degré",
            "enonce": r"Quelle est la forme canonique de $A(x)$ ?",
            "choix": [
                r"$A(x) = -2(x - 10)^2 + 200$",
                r"$A(x) = -2(x + 10)^2 + 200$",
                r"$A(x) = 2(x - 10)^2 + 200$",
                r"$A(x) = -2(x - 10)^2 - 200$",
            ],
            "bonne": 0,
            "explication": r"""1. **Coefficients** : $A(x) = -2x^2 + 40x$, donc $a = -2$, $b = 40$ et $c = 0$.
2. **Abscisse du sommet** : $\alpha = -\dfrac{b}{2a} = -\dfrac{40}{-4} = 10$.
3. **Ordonnée du sommet** : $\beta = A(10) = 10 \times 20 = 200$.
4. **Forme canonique** : $A(x) = -2(x - 10)^2 + 200$. Contrôle : $-2(x^2 - 20x + 100) + 200 = -2x^2 + 40x$ (figure).

::: resultat
$A(x) = -2(x - 10)^2 + 200$.
:::

::: attention Erreur fréquente
Changer le coefficient $a$ en passant à la forme canonique : c'est le même $a = -2$ dans les trois formes. Attention aussi au signe : $\alpha = 10$ donne $(x - 10)^2$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Aire maximale",
            "partie": "Choisir la bonne forme pour résoudre un problème",
            "enonce": r"Quelle est l'aire maximale de l'enclos ? Donner la réponse en $\mathrm{m^2}$.",
            "nature": "nombre",
            "reponses": ["200"],
            "placeholder": "en m²",
            "tolerance": 0,
            "acceptees": ["200", "200,0"],
            "refusees": ["10", "400", "20", "100"],
            "explication": r"""1. **Forme adaptée** : la forme canonique $A(x) = -2(x - 10)^2 + 200$ donne directement l'extremum.
2. **Maximum** : $a = -2 \lt 0$ : $A$ admet un maximum $200$, atteint pour $x = 10$, qui appartient bien à ${]0\,;20[}$.
3. **Dimensions** : côtés perpendiculaires au mur de $10\ \mathrm{m}$, côté parallèle de $40 - 20 = 20\ \mathrm{m}$ (figure).
4. **Contrôle** : $10 \times 20 = 200\ \mathrm{m^2}$, avec $10 + 20 + 10 = 40\ \mathrm{m}$ de grillage.

::: resultat
Aire maximale : $200\ \mathrm{m^2}$, pour un enclos de $10\ \mathrm{m}$ sur $20\ \mathrm{m}$.
:::

::: attention Erreur fréquente
Répondre $10$, la valeur de $x$ qui réalise le maximum, au lieu de l'aire maximale $A(10) = 200$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "multi",
            "niveau": "Entraînement",
            "theme": "Résoudre A(x) = 150",
            "partie": "Équation du second degré",
            "enonce": r"L'éleveur veut un enclos de $150\ \mathrm{m^2}$. Cocher les affirmations exactes.",
            "choix": [
                r"$x$ est solution de l'équation $x^2 - 20x + 75 = 0$",
                r"Cette équation a pour solutions $5$ et $15$",
                r"Seule la solution $5$ convient, car $x$ doit être inférieur à $10$",
                r"Avec $x = 15$, le côté parallèle au mur mesure $10\ \mathrm{m}$",
                r"Il est impossible d'obtenir exactement $150\ \mathrm{m^2}$",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Équation** : $-2x^2 + 40x = 150 \iff -2x^2 + 40x - 150 = 0 \iff x^2 - 20x + 75 = 0$, en divisant par $-2$ : exact.
2. **Résolution** : $\Delta = 400 - 300 = 100$ et $\sqrt{\Delta} = 10$ : $x = \dfrac{20 - 10}{2} = 5$ ou $x = \dfrac{20 + 10}{2} = 15$ : exact.
3. **Tri** : les deux valeurs sont dans ${]0\,;20[}$, donc les deux conviennent ; rien n'impose $x \lt 10$. Affirmation fausse.
4. **Avec $x = 15$** : côté parallèle $40 - 30 = 10\ \mathrm{m}$, aire $15 \times 10 = 150\ \mathrm{m^2}$ : exact. Avec $x = 5$ : $5 \times 30 = 150\ \mathrm{m^2}$ (figure).
5. **Possible ?** Oui, et de deux façons, car $150 \lt 200$, l'aire maximale. Affirmation fausse.

::: resultat
Sont exactes : l'équation $x^2 - 20x + 75 = 0$ ; ses solutions $5$ et $15$ ; le côté de $10\ \mathrm{m}$ pour $x = 15$.
:::

::: attention Erreur fréquente
Rejeter une solution sans raison : on ne trie qu'avec les valeurs possibles ($0 \lt x \lt 20$). Ici les deux enclos, $5 \times 30$ et $15 \times 10$, conviennent.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Inéquation",
            "partie": "Signe d’un trinôme et inéquations",
            "enonce": r"Pour quelles valeurs de $x$ l'aire de l'enclos est-elle d'au moins $168\ \mathrm{m^2}$ ?",
            "choix": [
                r"$x \in [6\,;14]$",
                r"$x \in {]0\,;6]} \cup {[14\,;20[}$",
                r"$x \in {]6\,;14[}$",
                r"$x \in [4\,;16]$",
            ],
            "bonne": 0,
            "explication": r"""1. **Inéquation** : $-2x^2 + 40x \ge 168 \iff -2x^2 + 40x - 168 \ge 0 \iff x^2 - 20x + 84 \le 0$ ; en divisant par $-2 \lt 0$, le sens de l'inégalité change.
2. **Racines** : $\Delta = 400 - 336 = 64$ : $x = \dfrac{20 - 8}{2} = 6$ ou $x = \dfrac{20 + 8}{2} = 14$.
3. **Signe** : le coefficient de $x^2$ dans $x^2 - 20x + 84$ vaut $1 \gt 0$ : ce trinôme est négatif ou nul entre ses racines, soit sur $[6\,;14]$.
4. **Valeurs possibles** : $[6\,;14]$ est contenu dans ${]0\,;20[}$, donc $S = [6\,;14]$ (figure).

::: resultat
$x \in [6\,;14]$.
:::

::: attention Erreur fréquente
Oublier de changer le sens de l'inégalité en divisant par $-2$ : on obtiendrait l'extérieur des racines, c'est-à-dire les enclos les plus petits.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Nouvelle longueur de grillage",
            "partie": "Choisir la bonne forme pour résoudre un problème",
            "enonce": r"L'éleveur achète $8\ \mathrm{m}$ de grillage supplémentaires, soit $48\ \mathrm{m}$ au total. De combien de $\mathrm{m^2}$ l'aire maximale de l'enclos augmente-t-elle ?",
            "nature": "nombre",
            "reponses": ["88"],
            "placeholder": "en m²",
            "tolerance": 0,
            "acceptees": ["88", "88,0"],
            "refusees": ["288", "40", "8", "16"],
            "explication": r"""1. **Nouvelle aire** : $A(x) = x(48 - 2x) = -2x^2 + 48x$, pour $0 \lt x \lt 24$.
2. **Sommet** : $\alpha = -\dfrac{48}{2 \times (-2)} = 12$ et $\beta = 12 \times (48 - 24) = 12 \times 24 = 288$.
3. **Maximum** : $a = -2 \lt 0$ : l'aire maximale vaut $288\ \mathrm{m^2}$, pour un enclos de $12\ \mathrm{m}$ sur $24\ \mathrm{m}$.
4. **Augmentation** : $288 - 200 = 88\ \mathrm{m^2}$ (figure).

::: resultat
L'aire maximale augmente de $88\ \mathrm{m^2}$ (elle passe de $200$ à $288\ \mathrm{m^2}$).
:::

::: attention Erreur fréquente
Répondre $288$, la nouvelle aire maximale, au lieu de l'augmentation ; ou garder $x = 10$ : le sommet se déplace quand la longueur de grillage change.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Généraliser",
            "partie": "Fonctions polynômes du second degré",
            "enonce": r"Affirmation : quelle que soit la longueur $L$ de grillage, l'enclos d'aire maximale a un côté parallèle au mur deux fois plus long que chacun des deux autres côtés.",
            "reponse": True,
            "explication": r"""1. **Aire** : avec $L$ mètres de grillage, $A(x) = x(L - 2x) = -2x^2 + Lx$, pour $0 \lt x \lt \dfrac{L}{2}$.
2. **Sommet** : $\alpha = -\dfrac{L}{2 \times (-2)} = \dfrac{L}{4}$, et $a = -2 \lt 0$ : l'aire est maximale pour $x = \dfrac{L}{4}$.
3. **Côté parallèle** : $L - 2 \times \dfrac{L}{4} = \dfrac{L}{2} = 2 \times \dfrac{L}{4}$ : il est bien deux fois plus long que les deux autres côtés.
4. **Contrôle** : $L = 40$ donne $10$ et $20$ ; $L = 48$ donne $12$ et $24$.

::: resultat
Vrai : l'aire est maximale pour $x = \dfrac{L}{4}$, et le côté parallèle au mur mesure alors $\dfrac{L}{2}$.
:::

::: attention Erreur fréquente
Croire que l'enclos d'aire maximale est toujours un carré : c'est vrai pour un enclos fermé sur ses quatre côtés, pas contre un mur, où un côté ne coûte pas de grillage.
:::""",
        },
    ],
}
