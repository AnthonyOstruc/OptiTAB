# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Calcul littéral et distributivité » (4e, notion 255).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Le jardin rectangulaire : longueur 2x + 5, largeur x + 3 (en m). Pour x = 2 : 9 × 5 = 45 m² ; périmètre réduit
6x + 16 ; clôture 5 €/m : 5(6x + 16) = 30x + 80 = 10(3x + 8) ; aire développée 2x² + 11x + 15 ; terrasse carrée
de côté x retirée : x² + 11x + 15 (41 m² pour x = 2) ; écart avec (x + 5)(x + 6) toujours −15 ; « l'aire est
toujours paire » est faux (contre-exemple x = 2 : 45 m²). Les six parties du cours dans l'ordre.
"""
PARTIES = [
    "Expressions littérales",
    "Réduire une expression",
    "Développer avec la simple distributivité",
    "Factoriser avec un facteur commun",
    "Développer avec la double distributivité",
    "Programmes de calcul et preuves",
]
_EXP, _RED, _DEV, _FAC, _DOU, _PRE = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le jardin rectangulaire",
    "intro": "Une épreuve en 8 questions : valeur d'une expression, réduction, simple et double distributivité, factorisation, puis une preuve et un contre-exemple.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Un jardin rectangulaire mesure $(2x + 5)$ mètres de long et $(x + 3)$ mètres de large, où $x$ est un nombre positif.

On va calculer son aire, son périmètre et le prix de sa clôture.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "L'aire pour x = 2",
            "partie": _EXP,
            "enonce": r"Quelle est l'aire du jardin lorsque $x = 2$ ?",
            "choix": [
                r"$45$ m²",
                r"$135$ m²",
                r"$28$ m²",
                r"$14$ m²",
            ],
            "bonne": 0,
            "explication": r"""1. **Remplacer $x$ par $2$** : la longueur vaut $2 \times 2 + 5 = 9$ m et la largeur $2 + 3 = 5$ m (figure).
2. **Rétablir le signe $\times$** : $2x$ signifie $2 \times x$, soit $4$, et non « $22$ ».
3. **Calculer l'aire** : $9 \times 5 = 45$ m².

::: resultat
Pour $x = 2$, l'aire du jardin est $45$ m².
:::

::: attention Erreur fréquente
Lire $2x$ comme le nombre « $22$ » : on obtiendrait $27 \times 5 = 135$ ; le signe $\times$ est sous-entendu.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le périmètre réduit",
            "partie": _RED,
            "enonce": r"Le périmètre du jardin, $(2x + 5) + (x + 3) + (2x + 5) + (x + 3)$, se réduit en $6x + 16$.",
            "reponse": True,
            "explication": r"""1. **Regrouper les termes en $x$** : $2x + x + 2x + x = 6x$ (figure).
2. **Regrouper les nombres** : $5 + 3 + 5 + 3 = 16$.
3. **Écrire la forme réduite** : $6x + 16$ ; contrôle pour $x = 2$ : $9 + 5 + 9 + 5 = 28$ et $6 \times 2 + 16 = 28$. L'affirmation est vraie.

::: resultat
Vrai : le périmètre est $6x + 16$ mètres.
:::

::: attention Erreur fréquente
Additionner les termes en $x$ et les nombres ensemble ($22x$) : seuls les termes de même nature se regroupent.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le prix de la clôture",
            "partie": _DEV,
            "enonce": r"La clôture coûte $5$ € le mètre, donc son prix est $5(6x + 16)$ euros. Quelle est la forme développée de ce prix ?",
            "choix": [
                r"$30x + 80$",
                r"$30x + 16$",
                r"$6x + 80$",
                r"$110x$",
            ],
            "bonne": 0,
            "explication": r"""1. **La simple distributivité** : $k(a + b) = ka + kb$, avec $k = 5$ (figure).
2. **Multiplier chaque terme** : $5 \times 6x = 30x$ et $5 \times 16 = 80$.
3. **Écrire le résultat** : $5(6x + 16) = 30x + 80$ ; contrôle pour $x = 2$ : $5 \times 28 = 140$ et $60 + 80 = 140$.

::: resultat
Le prix de la clôture est $30x + 80$ euros.
:::

::: attention Erreur fréquente
Ne multiplier que le premier terme ($30x + 16$) : le facteur $5$ multiplie chaque terme de la parenthèse.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Factoriser le prix",
            "partie": _FAC,
            "enonce": r"On factorise le prix $30x + 80$ sous la forme $k(3x + 8)$. Quelle est la valeur du nombre $k$ ?",
            "nature": "nombre",
            "reponses": ["10"],
            "acceptees": ["10", "10,0"],
            "refusees": ["5", "3", "8"],
            "unite": "",
            "placeholder": "valeur de k",
            "explication": r"""1. **Faire apparaître le facteur commun** : $30x = 10 \times 3x$ et $80 = 10 \times 8$ (figure).
2. **Factoriser** : $30x + 80 = 10 \times 3x + 10 \times 8 = 10(3x + 8)$.
3. **Contrôler en redéveloppant** : $10(3x + 8) = 30x + 80$, on retrouve l'expression de départ.

::: resultat
$k = 10$ : $30x + 80 = 10(3x + 8)$.
:::

::: attention Erreur fréquente
Répondre $5$ parce que le prix venait de $5(6x + 16)$ : avec la parenthèse $(3x + 8)$ imposée, le facteur est $10$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "L'aire développée",
            "partie": _DOU,
            "enonce": r"Développer et réduire l'aire du jardin $(2x + 5)(x + 3)$.",
            "choix": [
                r"$2x^2 + 11x + 15$",
                r"$2x^2 + 15$",
                r"$3x + 8$",
                r"$2x^2 + 11x + 8$",
            ],
            "bonne": 0,
            "explication": r"""1. **Les quatre produits** : $2x \times x = 2x^2$ ; $2x \times 3 = 6x$ ; $5 \times x = 5x$ ; $5 \times 3 = 15$ (figure).
2. **Additionner** : $(2x + 5)(x + 3) = 2x^2 + 6x + 5x + 15$.
3. **Réduire** : $6x + 5x = 11x$, d'où $2x^2 + 11x + 15$ ; contrôle pour $x = 2$ : $8 + 22 + 15 = 45$, comme à la première question.

::: resultat
L'aire du jardin est $2x^2 + 11x + 15$ m².
:::

::: attention Erreur fréquente
Ne garder que deux produits ($2x^2 + 15$) : avec la double distributivité, il y a toujours quatre produits.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "La terrasse retirée",
            "partie": _DOU,
            "enonce": r"Dans un coin du jardin, on construit une terrasse carrée de côté $x$ mètres. On note $A$ l'aire du jardin qui reste. Cocher les affirmations vraies.",
            "choix": [
                r"$A = (2x + 5)(x + 3) - x^2$.",
                r"$A = (2x + 5)(x + 3) - 2x$.",
                r"$A = x^2 + 11x + 15$.",
                r"$A = 2x^2 + 10x + 15$.",
                r"Pour $x = 2$, $A = 41$ m².",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Traduire** : l'aire restante est l'aire du jardin moins l'aire de la terrasse, $x \times x = x^2$ (figure).
2. **Développer et réduire** : $A = 2x^2 + 11x + 15 - x^2 = x^2 + 11x + 15$.
3. **Contrôler pour $x = 2$** : $45 - 4 = 41$ et $4 + 22 + 15 = 41$.

::: resultat
Vraies : $A = (2x + 5)(x + 3) - x^2$ ; $A = x^2 + 11x + 15$ ; pour $x = 2$, $A = 41$ m².
:::

::: attention Erreur fréquente
Confondre l'aire du carré $x^2$ avec $2x$, ou retirer $x$ au lieu de $x^2$ : l'aire d'un carré de côté $x$ est $x \times x$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Un écart constant",
            "partie": _PRE,
            "enonce": r"Prouver que $A - (x + 5)(x + 6)$ est toujours égal au même nombre, avec $A = x^2 + 11x + 15$. Quel est ce nombre ?",
            "nature": "nombre",
            "reponses": ["-15"],
            "acceptees": ["-15", "−15"],
            "refusees": ["15", "45", "0"],
            "unite": "",
            "placeholder": "un nombre",
            "explication": r"""1. **Développer le second produit** : $(x + 5)(x + 6) = x^2 + 6x + 5x + 30 = x^2 + 11x + 30$ (figure).
2. **Soustraire avec des parenthèses** : $A - (x^2 + 11x + 30) = x^2 + 11x + 15 - x^2 - 11x - 30$.
3. **Réduire** : les termes en $x^2$ et en $x$ s'annulent, il reste $15 - 30 = -15$, quel que soit $x$.

::: resultat
$A - (x + 5)(x + 6) = -15$ pour tout nombre $x$.
:::

::: attention Erreur fréquente
Oublier de changer les signes en supprimant la parenthèse précédée de « $-$ » : on trouverait $15 + 30 = 45$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Une affirmation à tester",
            "partie": _PRE,
            "enonce": r"Lina affirme : « Quand $x$ est un nombre entier, l'aire du jardin est toujours un nombre pair. » Que peut-on répondre ?",
            "choix": [
                r"C'est faux : pour $x = 2$, l'aire vaut $45$ m².",
                r"C'est vrai : on l'a vérifié pour $x = 1$ ($28$ m²) et $x = 3$ ($66$ m²).",
                r"C'est vrai, car $2x^2$ est toujours pair.",
                r"C'est faux : pour $x = 1$, l'aire vaut $28$ m².",
            ],
            "bonne": 0,
            "explication": r"""1. **Tester des valeurs** : pour $x = 1$, $7 \times 4 = 28$ ; pour $x = 3$, $11 \times 6 = 66$ ; pour $x = 2$, $9 \times 5 = 45$ (figure).
2. **Un contre-exemple suffit** : $45$ est impair, donc l'affirmation est fausse.
3. **Des exemples ne prouvent rien** : $28$ et $66$ sont pairs, mais cela ne montre pas que c'est vrai pour tous les entiers.

::: resultat
C'est faux : pour $x = 2$, l'aire vaut $45$ m², un nombre impair.
:::

::: attention Erreur fréquente
Croire que deux ou trois exemples prouvent une affirmation : pour dire « toujours », il faut une preuve ; pour dire « faux », un seul contre-exemple suffit.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
