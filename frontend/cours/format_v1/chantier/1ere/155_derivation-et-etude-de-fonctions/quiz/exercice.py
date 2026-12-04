# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Dérivation, variations et courbes représentatives » (notion 155).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Location de trottinettes : x centaines de trottinettes (1 ≤ x ≤ 12), bénéfice B(x) = −x³ + 15x² − 48x − 10 en
milliers d'euros ; B′(x) = −3(x − 2)(x − 8) ; minimum local B(2) = −54, maximum B(8) = 54 ; B′(4) = 24 ;
tangente en 4 : y = 24x − 122 ; B(4,1) ≈ −23,6 (exact −23,571) ; B(x) = −(x − 5)(x² − 10x − 2) ≥ 0 sur
[5 ; 5 + 3√3]. Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la location de trottinettes",
    "intro": "Une épreuve en 7 questions : dériver, étudier les variations, bénéfice maximal, nombre dérivé, tangente, approximation affine et seuil de rentabilité.",
    "duree": 25,
    "parties": [
        "Taux de variation et nombre dérivé",
        "Tangente à une courbe",
        "Opérations sur les fonctions dérivables",
        "Dérivée et variations",
    ],
    "contexte": r"""Une entreprise loue des trottinettes électriques dans une ville. Pour $x$ centaines de trottinettes mises en service, avec $1 \le x \le 12$, son bénéfice mensuel, en milliers d'euros, est modélisé par
$$B(x) = -x^3 + 15x^2 - 48x - 10.$$
La figure donne la courbe de $B$ sur $[1\,;12]$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Dériver un polynôme",
            "partie": "Opérations sur les fonctions dérivables",
            "enonce": r"Quelle est l'expression de $B'(x)$ ?",
            "choix": [
                r"$B'(x) = -3x^2 + 30x - 48$",
                r"$B'(x) = -3x^2 + 30x - 58$",
                r"$B'(x) = -x^2 + 15x - 48$",
                r"$B'(x) = -3x^2 + 15x - 48$",
            ],
            "bonne": 0,
            "explication": r"""1. **Règles** : la dérivée d'une somme est la somme des dérivées ; $(x^n)' = nx^{n-1}$, $(kx)' = k$ et une constante a pour dérivée $0$.
2. **Terme à terme** : $(-x^3)' = -3x^2$, $(15x^2)' = 30x$, $(-48x)' = -48$ et $(-10)' = 0$.
3. **Résultat** : $B'(x) = -3x^2 + 30x - 48$.
4. **Forme factorisée** (utile pour la suite) : $B'(x) = -3(x^2 - 10x + 16) = -3(x - 2)(x - 8)$.

::: resultat
$B'(x) = -3x^2 + 30x - 48$.
:::

::: attention Erreur fréquente
Garder la constante ($-48 - 10 = -58$) ou oublier de multiplier par l'exposant ($15x$ au lieu de $30x$, $-x^2$ au lieu de $-3x^2$).
:::""",
        },
        {
            "id": "x2",
            "type": "multi",
            "niveau": "Entraînement",
            "theme": "Variations",
            "partie": "Dérivée et variations",
            "enonce": r"On admet que $B'(x) = -3(x - 2)(x - 8)$. Cocher les affirmations justes sur $[1\,;12]$.",
            "choix": [
                r"$B$ est décroissante sur $[1\,;2]$",
                r"$B$ est croissante sur $[2\,;8]$",
                r"$B$ admet un maximum en $x = 2$",
                r"$B$ est décroissante sur $[8\,;12]$",
                r"$B'(x) \gt 0$ sur $[1\,;2[$",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Signe d'un trinôme** : $B'(x) = -3(x - 2)(x - 8)$ a pour racines $2$ et $8$, et $a = -3 \lt 0$ : $B'$ est négative à l'extérieur des racines, positive entre elles.
2. **Sur $[1\,;12]$** : $B' \lt 0$ sur $[1\,;2[$, $B' \gt 0$ sur ${]2\,;8[}$, $B' \lt 0$ sur ${]8\,;12]}$.
3. **Variations** : $B$ décroît sur $[1\,;2]$, croît sur $[2\,;8]$, puis décroît sur $[8\,;12]$.
4. **Extremums** : en $2$, $B'$ passe de $-$ à $+$ : c'est un **minimum** local, $B(2) = -54$ ; le maximum est en $8$ (figure).

::: resultat
Justes : décroissante sur $[1\,;2]$, croissante sur $[2\,;8]$, décroissante sur $[8\,;12]$.
:::

::: attention Erreur fréquente
Oublier le signe de $a = -3$ : le trinôme a le signe de $a$ à l'extérieur des racines, donc il est négatif avant $2$. D'où un minimum, et non un maximum, en $2$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Bénéfice maximal",
            "partie": "Dérivée et variations",
            "enonce": r"Quel est le bénéfice mensuel maximal, en milliers d'euros ?",
            "nature": "nombre",
            "reponses": ["54"],
            "placeholder": "un nombre",
            "unite": "milliers d'euros",
            "tolerance": 0,
            "acceptees": ["54", "54,0"],
            "refusees": ["8", "800", "-54", "-44", "54000"],
            "explication": r"""1. **Variations** : $B$ décroît sur $[1\,;2]$, croît sur $[2\,;8]$, puis décroît sur $[8\,;12]$.
2. **Candidats** : le maximum est atteint en $x = 8$ ou en $x = 1$ (début de l'intervalle) ; $B(1) = -1 + 15 - 48 - 10 = -44$.
3. **Calcul** : $B(8) = -512 + 960 - 384 - 10 = 54$, plus grand que $B(1)$.
4. **Interprétation** : $x = 8$ centaines, soit $800$ trottinettes, donnent un bénéfice maximal de $54$ milliers d'euros, c'est-à-dire $54\,000$ euros.

::: resultat
Bénéfice maximal : $54$ milliers d'euros, pour $800$ trottinettes.
:::

::: attention Erreur fréquente
Donner l'abscisse $8$ (ou $800$) au lieu de la valeur du maximum $B(8)$, ou répondre en euros ($54\,000$) alors que l'unité demandée est le millier d'euros.
:::""",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Nombre dérivé",
            "partie": "Taux de variation et nombre dérivé",
            "enonce": r"Calculer $B'(4)$.",
            "nature": "nombre",
            "reponses": ["24"],
            "placeholder": "un nombre",
            "tolerance": 0,
            "acceptees": ["24", "24,0"],
            "refusees": ["-26", "72", "-24", "216"],
            "explication": r"""1. **Calcul** : $B'(4) = -3 \times 4^2 + 30 \times 4 - 48 = -48 + 120 - 48 = 24$.
2. **Contrôle** avec la forme factorisée : $-3(4 - 2)(4 - 8) = -3 \times 2 \times (-4) = 24$.
3. **Interprétation** : $B'(4)$ est la limite du taux de variation de $B$ autour de $4$ ; vers $400$ trottinettes, le bénéfice augmente d'environ $24$ milliers d'euros par centaine de trottinettes en plus.
4. **Graphiquement** : c'est le coefficient directeur de la tangente au point d'abscisse $4$ (question suivante).

::: resultat
$B'(4) = 24$.
:::

::: attention Erreur fréquente
Calculer $B(4) = -26$ au lieu de $B'(4)$, ou calculer $-3 \times 4^2$ comme $(-3 \times 4)^2 = 144$ : la puissance passe avant la multiplication.
:::""",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Équation d'une tangente",
            "partie": "Tangente à une courbe",
            "enonce": r"Donner l'équation réduite de la tangente $T$ à la courbe de $B$ au point d'abscisse $4$ (écrire seulement l'expression en $x$ qui suit $y =$).",
            "nature": "expression",
            "variable": "x",
            "reponses": ["24x-122"],
            "placeholder": "par exemple 5x-12",
            "acceptees": ["24x-122", "24(x-4)-26", "24*x-122", "-122+24x"],
            "refusees": ["24x-26", "24x+122", "-26x+24", "24x-70"],
            "explication": r"""1. **Formule** : $T : y = B'(4)(x - 4) + B(4)$.
2. **Image** : $B(4) = -64 + 240 - 192 - 10 = -26$.
3. **Pente** : $B'(4) = 24$ (question précédente).
4. **Équation réduite** : $y = 24(x - 4) - 26 = 24x - 96 - 26 = 24x - 122$ (figure).

::: resultat
$T : y = 24x - 122$.
:::

::: attention Erreur fréquente
Oublier le terme $(x - 4)$ et écrire $y = 24x - 26$ : cette droite a la bonne pente mais ne passe pas par le point de contact $(4\,;-26)$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Approximation affine",
            "partie": "Tangente à une courbe",
            "enonce": r"En utilisant la tangente $T$, quelle valeur approchée obtient-on pour $B(4{,}1)$ ?",
            "choix": [r"$-23{,}6$", r"$-28{,}4$", r"$-26{,}1$", r"$72{,}4$"],
            "bonne": 0,
            "explication": r"""1. **Approximation affine** : près de $4$, la courbe est proche de sa tangente : $B(4 + h) \approx B(4) + B'(4)\,h$.
2. **Valeurs** : $h = 0{,}1$, $B(4) = -26$ et $B'(4) = 24$.
3. **Calcul** : $B(4{,}1) \approx -26 + 24 \times 0{,}1 = -26 + 2{,}4 = -23{,}6$ ; avec $T$ : $24 \times 4{,}1 - 122 = -23{,}6$.
4. **Contrôle** : la valeur exacte est $B(4{,}1) = -23{,}571$ ; l'approximation est très bonne.

::: resultat
$B(4{,}1) \approx -23{,}6$.
:::

::: attention Erreur fréquente
Multiplier $B'(4)$ par $4{,}1$ au lieu de l'écart $h = 0{,}1$ (on trouve $72{,}4$), se tromper de signe ($-28{,}4$) ou ajouter $h$ sans le multiplier par $B'(4)$ ($-26{,}1$).
:::""",
        },
        {
            "id": "x7",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Seuil de rentabilité",
            "partie": "Dérivée et variations",
            "enonce": r"Affirmation : $B(5) = 0$, et le bénéfice est positif ou nul exactement pour $x$ dans $[5\,;5 + 3\sqrt{3}]$.",
            "reponse": True,
            "explication": r"""1. **Racine** : $B(5) = -125 + 375 - 240 - 10 = 0$.
2. **Factorisation** : on vérifie en développant que $B(x) = -(x - 5)(x^2 - 10x - 2)$.
3. **Autres racines** : pour $x^2 - 10x - 2$, $\Delta = 100 + 8 = 108$ et $\sqrt{108} = 6\sqrt{3}$, d'où $x = 5 \pm 3\sqrt{3}$ ; seule $5 + 3\sqrt{3} \approx 10{,}2$ appartient à $[1\,;12]$.
4. **Signe avec les variations** : sur $[1\,;2]$, $B$ décroît de $-44$ à $-54$ ; sur $[2\,;8]$, elle croît de $-54$ à $54$ en s'annulant en $5$ ; sur $[8\,;12]$, elle décroît de $54$ à $-154$ en s'annulant en $5 + 3\sqrt{3}$. Donc $B(x) \ge 0$ exactement sur $[5\,;5 + 3\sqrt{3}]$ (figure).

::: resultat
Vrai : l'entreprise est rentable de $500$ à environ $1\,020$ trottinettes.
:::

::: attention Erreur fréquente
Garder la racine $5 - 3\sqrt{3} \approx -0{,}2$, hors de $[1\,;12]$, ou croire que le bénéfice est positif dès qu'il augmente : sur $[2\,;5[$, $B$ croît mais reste négatif.
:::""",
            "figure_corrige": "x7_corrige",
        },
    ],
}
