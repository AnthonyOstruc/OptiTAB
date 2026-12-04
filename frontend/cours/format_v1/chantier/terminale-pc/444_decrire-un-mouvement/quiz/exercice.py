# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Décrire un mouvement » (notion 444) : un tour de karting.

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Ligne droite AB : x = 1,5 t² jusqu'à t_B = 6,0 s (v_B = 18 m/s, AB = 54 m) ; virage BC, demi-cercle de rayon 40 m
à vitesse constante (a = 8,1 m/s², durée π R / v ≈ 7,0 s) ; freinage CD à 6,0 m/s² (3,0 s, 27 m) ; total ≈ 16 s.
Vérifications : verif_quiz.py (dérivées, aires, Frenet, durées refaites, programme Python exécuté).
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : un tour de karting",
    "intro": "Une épreuve type bac en 8 questions : équations horaires, aire sous v(t), repère de Frenet, freinage, programme Python et durée du parcours.",
    "duree": 25,
    "parties": [
        "Le vecteur vitesse",
        "Le vecteur accélération",
        "Mouvements rectilignes",
        "Mouvement circulaire : le repère de Frenet",
    ],
    "contexte": r"""Sur un circuit de karting (figure, vue de dessus), un pilote part arrêté du point A. On assimile le kart à un point et on étudie son mouvement dans le référentiel terrestre.

- **Ligne droite AB** : l'abscisse du kart, mesurée depuis A, vaut $x(t) = 1{,}5\,t^2$ ($x$ en mètres, $t$ en secondes) ; il atteint B à $t_{\mathrm{B}} = 6{,}0\ \mathrm{s}$.
- **Virage BC** : un demi-cercle de centre $O$ et de rayon $R = 40\ \mathrm{m}$, parcouru à vitesse constante.
- **Ligne droite CD** : le kart freine avec une accélération constante de valeur $6{,}0\ \mathrm{m\cdot s^{-2}}$, jusqu'à l'arrêt en D.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Vitesse sur la ligne droite",
            "partie": "Le vecteur vitesse",
            "enonce": r"Quelle est l'expression de la vitesse du kart sur la ligne droite AB ?",
            "choix": [r"$v(t) = 3{,}0\,t$", r"$v(t) = 1{,}5\,t$", r"$v(t) = 1{,}5\,t^2$", r"$v(t) = 0{,}50\,t^3$"],
            "bonne": 0,
            "explication": r"""La vitesse est la dérivée de la position : $v = \dfrac{\mathrm{d}x}{\mathrm{d}t} = 2 \times 1{,}5\,t$.

::: resultat
$v(t) = 3{,}0\,t$ (en $\mathrm{m\cdot s^{-1}}$).
:::

::: attention Erreur fréquente
Chercher une primitive ($0{,}50\,t^3$) au lieu de dériver : on passe de la position à la vitesse en **dérivant**.
:::""",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Nature du mouvement",
            "partie": "Mouvements rectilignes",
            "enonce": r"Sur la ligne droite AB, le mouvement est rectiligne uniformément accéléré, d'accélération $3{,}0\ \mathrm{m\cdot s^{-2}}$.",
            "reponse": True,
            "explication": r"""$a = \dfrac{\mathrm{d}v}{\mathrm{d}t} = 3{,}0\ \mathrm{m\cdot s^{-2}}$ : elle est constante, portée par la droite et de même sens que $\vec{v}$. On reconnaît $x = \tfrac{1}{2}\,a\,t^2$ avec $a = 3{,}0\ \mathrm{m\cdot s^{-2}}$.

::: resultat
Vrai.
:::""",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Longueur de la ligne droite",
            "partie": "Mouvements rectilignes",
            "enonce": r"Calculer la longueur AB de la ligne droite, en mètres.",
            "nature": "nombre",
            "reponses": ["54"],
            "placeholder": "un nombre",
            "tolerance": 0.5,
            "acceptees": ["54,0", "1,5*6^2"],
            "refusees": ["108", "18", "9"],
            "explication": r"""1. **Position en B** : $x(t_{\mathrm{B}}) = 1{,}5 \times 6{,}0^2$.
2. **Vérification** : c'est l'aire du triangle sous la courbe $v(t)$ entre $0$ et $6{,}0\ \mathrm{s}$, soit $\tfrac{1}{2} \times 6{,}0 \times 18$ (figure).

::: resultat
$\mathrm{AB} = 54\ \mathrm{m}$.
:::

::: attention Erreur fréquente
Calculer $v_{\mathrm{B}} \times t_{\mathrm{B}} = 18 \times 6{,}0 = 108\ \mathrm{m}$ : le kart n'a pas roulé à $18\ \mathrm{m\cdot s^{-1}}$ pendant toute la ligne droite.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Accélération dans le virage",
            "partie": "Mouvement circulaire : le repère de Frenet",
            "enonce": r"Calculer la valeur de l'accélération du kart dans le virage, en $\mathrm{m\cdot s^{-2}}$.",
            "nature": "nombre",
            "reponses": ["8.1"],
            "placeholder": "un nombre",
            "tolerance": 0.06,
            "acceptees": ["8,10", "18^2/40"],
            "refusees": ["0", "0,45", "324", "3"],
            "explication": r"""1. **Vitesse en B** : $v_{\mathrm{B}} = 3{,}0 \times 6{,}0 = 18\ \mathrm{m\cdot s^{-1}}$, gardée dans tout le virage.
2. **Repère de Frenet** : la vitesse est constante, donc $a_t = 0$ ; il reste $a_n = \dfrac{v^2}{R}$.
$$a = \dfrac{18^2}{40}$$

::: resultat
$a \approx 8{,}1\ \mathrm{m\cdot s^{-2}}$, dirigée vers le centre $O$ du virage.
:::

::: attention Erreur fréquente
Répondre $0$ parce que la vitesse est constante : sa direction change, l'accélération est centripète.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "multi",
            "niveau": "Entraînement",
            "theme": "Le virage",
            "partie": "Mouvement circulaire : le repère de Frenet",
            "enonce": r"Dans le virage, cocher les affirmations **vraies**.",
            "choix": [
                r"La composante tangentielle $a_t$ de l'accélération est nulle.",
                r"Le vecteur accélération est constant, puisque sa valeur ne change pas.",
                r"$\vec{v}$ et $\vec{a}$ sont perpendiculaires : $\vec{v}\cdot\vec{a} = 0$.",
                r"À vitesse double, l'accélération serait deux fois plus grande.",
                r"Pour que l'accélération ne dépasse pas $5{,}0\ \mathrm{m\cdot s^{-2}}$, il faudrait aborder le virage à $14\ \mathrm{m\cdot s^{-1}}$ au plus.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""- La valeur de la vitesse ne varie pas : $a_t = \dfrac{\mathrm{d}v}{\mathrm{d}t} = 0$.
- Faux : $\vec{a}$ garde la même valeur, mais il pointe toujours vers $O$ : sa direction tourne avec le kart.
- $\vec{v}$ est tangent et $\vec{a}$ normal : ils sont perpendiculaires.
- Faux : $a = \dfrac{v^2}{R}$ ; à vitesse double, l'accélération est multipliée par $4$.
- $v^2 \le 5{,}0 \times 40 = 200$, donc $v \le 14{,}1\ \mathrm{m\cdot s^{-1}}$.

::: resultat
Vraies : $a_t = 0$, $\vec{v}\cdot\vec{a} = 0$ et la vitesse limite de $14\ \mathrm{m\cdot s^{-1}}$.
:::

::: attention Erreur fréquente
Penser que l'accélération est proportionnelle à la vitesse : $a_n = \dfrac{v^2}{R}$ varie comme son **carré**.
:::""",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Distance de freinage",
            "partie": "Mouvements rectilignes",
            "enonce": r"Quelle est la distance de freinage CD ?",
            "choix": [r"$27\ \mathrm{m}$", r"$54\ \mathrm{m}$", r"$3{,}0\ \mathrm{m}$", r"$108\ \mathrm{m}$"],
            "bonne": 0,
            "explication": r"""1. **Axe et signes** : axe orienté dans le sens du mouvement ; $v_0 = 18\ \mathrm{m\cdot s^{-1}}$ et $a = -6{,}0\ \mathrm{m\cdot s^{-2}}$, car le mouvement est ralenti.
2. **Durée** : $v = a\,t + v_0$ s'annule pour $t = \dfrac{18}{6{,}0} = 3{,}0\ \mathrm{s}$.
3. **Distance**, avec la relation sans le temps :
$$d = \dfrac{0 - v_0^2}{2a} = \dfrac{-324}{-12}$$
C'est aussi l'aire du triangle sous la courbe $v(t)$ (figure).

::: resultat
$\mathrm{CD} = 27\ \mathrm{m}$.
:::

::: attention Erreur fréquente
Oublier le facteur $2$ du dénominateur : $\dfrac{324}{6{,}0}$ donnerait $54\ \mathrm{m}$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Programme Python",
            "partie": "Le vecteur accélération",
            "enonce": r"""Pour vérifier la loi horaire, on a pointé la vidéo du départ : positions $x$ (en m) toutes les $\tau = 0{,}50\ \mathrm{s}$. Qu'affiche le programme suivant ?

```python
tau = 0.5
x = [0.000, 0.375, 1.500, 3.375, 6.000]
v = [(x[i+1] - x[i-1]) / (2*tau) for i in range(1, 4)]
a = (v[2] - v[0]) / (2*tau)
print(v, a)
```""",
            "choix": [r"`[1.5, 3.0, 4.5] 3.0`", r"`[1.5, 3.0, 4.5] 1.5`", r"`[3.0, 6.0, 9.0] 6.0`", r"`[0.375, 1.125, 1.875] 1.5`"],
            "bonne": 0,
            "explication": r"""Le programme applique la méthode de la chronophotographie :
- `v` contient les vitesses aux points 1, 2 et 3 : $\dfrac{1{,}500 - 0}{1{,}0} = 1{,}5$ ; $\dfrac{3{,}375 - 0{,}375}{1{,}0} = 3{,}0$ ; $\dfrac{6{,}000 - 1{,}500}{1{,}0} = 4{,}5$ ;
- `a` est l'accélération au point 2 : $\dfrac{4{,}5 - 1{,}5}{1{,}0} = 3{,}0$.

On retrouve $v = 3{,}0\,t$ aux dates $0{,}50$ ; $1{,}0$ et $1{,}5\ \mathrm{s}$, et $a = 3{,}0\ \mathrm{m\cdot s^{-2}}$.

::: resultat
Le programme affiche `[1.5, 3.0, 4.5] 3.0`.
:::

::: attention Erreur fréquente
Lire `v[0]` comme la vitesse au point 0 : la liste commence au point 1, car il faut un point avant et un point après.
:::""",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Durée du parcours",
            "partie": "Mouvement circulaire : le repère de Frenet",
            "enonce": r"Calculer la durée totale du trajet de A à D, en secondes.",
            "nature": "nombre",
            "reponses": ["16"],
            "placeholder": "un nombre",
            "tolerance": 0.2,
            "acceptees": ["15,98", "6+pi*40/18+3"],
            "refusees": ["23", "9", "13"],
            "explication": r"""1. **Ligne droite AB** : $t_1 = 6{,}0\ \mathrm{s}$.
2. **Virage BC** : un demi-cercle de longueur $\pi R \approx 126\ \mathrm{m}$, parcouru à $18\ \mathrm{m\cdot s^{-1}}$ : $t_2 = \dfrac{\pi \times 40}{18} \approx 7{,}0\ \mathrm{s}$.
3. **Freinage CD** : $t_3 = 3{,}0\ \mathrm{s}$.
$$t = 6{,}0 + 7{,}0 + 3{,}0$$

::: resultat
Le trajet dure environ $16\ \mathrm{s}$.
:::

::: attention Erreur fréquente
Prendre le périmètre entier $2\pi R$ pour le virage (on trouverait $23\ \mathrm{s}$) : BC n'est qu'un demi-cercle.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
