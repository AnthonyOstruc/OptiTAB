# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Deuxième loi de Newton » (notion 445) : le tramway.

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
m = 4,0 × 10⁴ kg ; démarrage 0 → 12 m/s en 10 s (a = 1,2 m/s²) ; frottements f = 6,0 × 10³ N ;
ΣF = 4,8 × 10⁴ N, force motrice F = 5,4 × 10⁴ N ; vitesse constante ensuite : F = f ;
poignée : tan θ = a/g, θ ≈ 7° vers l'arrière ; virage R = 30 m à 18 km/h : F = m v²/R ≈ 3,3 × 10⁴ N.
Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le démarrage d'un tramway",
    "intro": "Une épreuve type bac en 8 questions : référentiel, accélération lue sur un graphique, somme des forces, force motrice, vitesse constante, poignée inclinée, virage.",
    "duree": 25,
    "parties": [
        "Référentiels galiléens",
        "La deuxième loi de Newton",
        "Des forces au mouvement, du mouvement aux forces",
    ],
    "contexte": r"""Un tramway de masse $m = 4{,}0 \times 10^{4}\ \mathrm{kg}$ quitte une station sur une voie rectiligne et horizontale. La figure donne la valeur de sa vitesse pendant les $20$ premières secondes.

- L'air et les rails exercent sur lui des frottements modélisés par une force constante de valeur $f = 6{,}0 \times 10^{3}\ \mathrm{N}$, opposée au mouvement.
- Les moteurs font tourner les roues : les rails exercent alors sur le tramway une force motrice horizontale $\vec{F}$, vers l'avant.
- Dans la rame, des poignées pendent au bout de sangles accrochées à une barre du plafond.

On prend $g = 9{,}81\ \mathrm{m\cdot s^{-2}}$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Choisir le référentiel",
            "partie": "Référentiels galiléens",
            "enonce": r"Dans quel référentiel applique-t-on la deuxième loi de Newton pour étudier le démarrage du tramway ?",
            "choix": [
                r"le référentiel terrestre, galiléen pour ce mouvement court",
                r"le référentiel du tramway : le tramway y est immobile",
                r"le référentiel d'un passager assis dans la rame",
                r"aucun : un véhicule qui accélère ne peut pas être étudié avec la deuxième loi",
            ],
            "bonne": 0,
            "explication": r"""Le démarrage dure une vingtaine de secondes, sur une voie de quelques centaines de mètres : le référentiel **terrestre** est galiléen pour ce mouvement. C'est le tramway qui accélère par rapport à lui ; son propre référentiel, comme celui d'un passager, n'est donc pas galiléen pendant le démarrage.

::: resultat
Le référentiel terrestre, supposé galiléen.
:::

::: attention Erreur fréquente
Se placer dans le référentiel du tramway « pour simplifier » : il accélère, le principe d'inertie n'y est pas vérifié, et la deuxième loi n'y donne pas le bon résultat.
:::""",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Accélération sur un graphique",
            "partie": "La deuxième loi de Newton",
            "enonce": r"Calculer la valeur de l'accélération du tramway entre $t = 0$ et $t = 10\ \mathrm{s}$, en $\mathrm{m\cdot s^{-2}}$.",
            "nature": "nombre",
            "reponses": ["1.2"],
            "placeholder": "en m/s²",
            "tolerance": 0.02,
            "acceptees": ["1,2", "12/10"],
            "refusees": ["0.83", "12", "0.6"],
            "explication": r"""1. **Lecture** : la vitesse passe de $0$ à $12\ \mathrm{m\cdot s^{-1}}$ en $10\ \mathrm{s}$, en ligne droite (figure).
2. **Mouvement rectiligne uniformément accéléré** : l'accélération est la pente de la droite, $a = \dfrac{\Delta v}{\Delta t} = \dfrac{12 - 0}{10 - 0}$.

::: resultat
$a = 1{,}2\ \mathrm{m\cdot s^{-2}}$, dans le sens du mouvement.
:::

::: attention Erreur fréquente
Calculer $\dfrac{\Delta t}{\Delta v} \approx 0{,}83$ : une accélération est une variation de vitesse **par seconde**, en $\mathrm{m\cdot s^{-2}}$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Somme des forces",
            "partie": "La deuxième loi de Newton",
            "enonce": r"Que vaut la somme des forces extérieures qui s'exercent sur le tramway pendant le démarrage ?",
            "choix": [
                r"$4{,}8 \times 10^{4}\ \mathrm{N}$, vers l'avant",
                r"$3{,}9 \times 10^{5}\ \mathrm{N}$, vers le bas",
                r"$4{,}8 \times 10^{4}\ \mathrm{N}$, vers l'arrière",
                r"$0\ \mathrm{N}$, car la voie est horizontale",
            ],
            "bonne": 0,
            "explication": r"""1. **Deuxième loi** dans le référentiel terrestre : $\sum\vec{F} = m\,\vec{a}$.
2. **Valeur** : $m\,a = 4{,}0 \times 10^{4} \times 1{,}2 = 4{,}8 \times 10^{4}\ \mathrm{N}$.
3. **Sens** : celui de $\vec{a}$ ; la vitesse augmente en ligne droite, donc $\vec{a}$ est dirigée vers l'avant.

Le poids et la réaction des rails, verticaux, se compensent : ils n'interviennent pas dans cette somme.

::: resultat
$\sum\vec{F}$ : $4{,}8 \times 10^{4}\ \mathrm{N}$, horizontale, vers l'avant.
:::

::: attention Erreur fréquente
Confondre la somme des forces avec le poids ($m\,g \approx 3{,}9 \times 10^{5}\ \mathrm{N}$) : sur une voie horizontale, le poids est compensé par la réaction des rails.
:::""",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Force motrice",
            "partie": "Des forces au mouvement, du mouvement aux forces",
            "enonce": r"En déduire la valeur $F$ de la force motrice pendant le démarrage, en newtons.",
            "nature": "nombre",
            "reponses": ["54000"],
            "placeholder": "en N",
            "tolerance": 100,
            "acceptees": ["54 000", "5,4*10^4", "48000+6000"],
            "refusees": ["48000", "42000", "6000"],
            "explication": r"""1. **Forces horizontales** : $\vec{F}$ vers l'avant, $\vec{f}$ vers l'arrière.
2. **Projection** sur l'axe du mouvement : $F - f = m\,a$.
3. **Calcul** : $F = m\,a + f = 4{,}8 \times 10^{4} + 6{,}0 \times 10^{3} = 5{,}4 \times 10^{4}\ \mathrm{N}$.

::: resultat
$F = 5{,}4 \times 10^{4}\ \mathrm{N}$.
:::

::: attention Erreur fréquente
Prendre $F = m\,a = 4{,}8 \times 10^{4}\ \mathrm{N}$ : $m\,a$ est la **somme** des forces. Les moteurs doivent en plus vaincre les frottements.
:::""",
        },
        {
            "id": "x5",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Vitesse constante",
            "partie": "La deuxième loi de Newton",
            "enonce": r"Entre $t = 10\ \mathrm{s}$ et $t = 20\ \mathrm{s}$, le tramway n'accélère plus : la force motrice est donc nulle.",
            "reponse": False,
            "explication": r"""La vitesse est constante en ligne droite : $\vec{a} = \vec{0}$, donc $\sum\vec{F} = \vec{0}$. Selon l'axe du mouvement, $F - f = 0$ : la force motrice compense exactement les frottements, $F = f = 6{,}0 \times 10^{3}\ \mathrm{N}$. Sans elle, les frottements ralentiraient le tramway.

::: resultat
Faux : $F = f = 6{,}0 \times 10^{3}\ \mathrm{N}$.
:::""",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "La poignée inclinée",
            "partie": "Des forces au mouvement, du mouvement aux forces",
            "enonce": r"Pendant le démarrage, une poignée (figure, tramway à l'arrêt) reste immobile par rapport à la rame, mais sa sangle s'incline d'un angle $\theta$ par rapport à la verticale. La poignée est soumise à son poids $\vec{P}$ et à la tension $\vec{T}$ de la sangle. Dans quel sens la sangle s'incline-t-elle, et de quel angle ?",
            "figure": "x6_enonce",
            "choix": [
                r"vers l'arrière, $\theta \approx 7^\circ$",
                r"vers l'avant, $\theta \approx 7^\circ$",
                r"vers l'arrière, $\theta \approx 83^\circ$",
                r"elle reste verticale, car la poignée avance avec la rame",
            ],
            "bonne": 0,
            "explication": r"""1. **Référentiel terrestre** : la poignée a la même accélération que le tramway, $a = 1{,}2\ \mathrm{m\cdot s^{-2}}$ vers l'avant. Donc $\vec{P} + \vec{T} = m\,\vec{a}$ est horizontale, vers l'avant.
2. **Composantes de $\vec{T}$** : verticalement, $T\cos\theta = m\,g$ ; horizontalement, $T\sin\theta = m\,a$. Pour avoir une composante vers l'avant, la sangle part de la poignée vers l'avant : la poignée est **en arrière** du point d'accroche (figure).
3. **Angle** : en divisant, $\tan\theta = \dfrac{a}{g} = \dfrac{1{,}2}{9{,}81} \approx 0{,}12$, d'où $\theta \approx 7^\circ$.

::: resultat
Vers l'arrière, d'environ $7^\circ$.
:::

::: attention Erreur fréquente
Écrire $\tan\theta = \dfrac{g}{a}$, ce qui donne $83^\circ$ : la sangle serait presque horizontale. Contrôle : si $a$ tend vers $0$, la sangle doit redevenir verticale.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Dans un virage",
            "partie": "Des forces au mouvement, du mouvement aux forces",
            "enonce": r"Plus loin, le tramway prend un virage plat, en arc de cercle de rayon $R = 30\ \mathrm{m}$, à la vitesse constante de $18\ \mathrm{km\cdot h^{-1}}$. Le long de la voie, la force motrice compense les frottements. Quelle force les rails doivent-ils exercer sur le tramway perpendiculairement à la voie ?",
            "choix": [
                r"$3{,}3 \times 10^{4}\ \mathrm{N}$, vers le centre du virage",
                r"$4{,}3 \times 10^{5}\ \mathrm{N}$, vers le centre du virage",
                r"$6{,}7 \times 10^{3}\ \mathrm{N}$, vers le centre du virage",
                r"$3{,}3 \times 10^{4}\ \mathrm{N}$, vers l'extérieur du virage",
            ],
            "bonne": 0,
            "explication": r"""1. **Conversion** : $v = \dfrac{18}{3{,}6} = 5{,}0\ \mathrm{m\cdot s^{-1}}$.
2. **Mouvement** circulaire uniforme : $\vec{a}$ est dirigée vers le centre, $a = \dfrac{v^2}{R} = \dfrac{25}{30} \approx 0{,}83\ \mathrm{m\cdot s^{-2}}$.
3. **Deuxième loi** : le poids et la réaction verticale se compensent, la force motrice et les frottements aussi ; il reste la force des rails perpendiculaire à la voie, qui est donc la somme des forces : $F = m\,\dfrac{v^2}{R} = 4{,}0 \times 10^{4} \times \dfrac{5{,}0^2}{30} \approx 3{,}3 \times 10^{4}\ \mathrm{N}$, vers le centre (figure).

::: resultat
$F \approx 3{,}3 \times 10^{4}\ \mathrm{N}$, vers le centre du virage.
:::

::: attention Erreur fréquente
Garder la vitesse en $\mathrm{km\cdot h^{-1}}$ ($4{,}3 \times 10^{5}\ \mathrm{N}$) ou oublier le carré ($6{,}7 \times 10^{3}\ \mathrm{N}$). Et aucune force ne tire le tramway vers l'extérieur : sans les rails, il partirait tout droit.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Bilan du trajet",
            "partie": "La deuxième loi de Newton",
            "enonce": r"Quelles affirmations sur le trajet du tramway sont justes ?",
            "choix": [
                r"Pendant le démarrage, la somme des forces a la direction et le sens de la vitesse.",
                r"Entre $10\ \mathrm{s}$ et $20\ \mathrm{s}$, les forces qui s'exercent sur le tramway se compensent.",
                r"Dans le virage, la vitesse est constante, donc la somme des forces est nulle.",
                r"Plus chargé de passagers, le tramway démarrerait avec la même accélération pour la même force motrice.",
            ],
            "bonnes": [0, 1],
            "explication": r"""- **Démarrage** : mouvement rectiligne accéléré, $\vec{a}$ a le sens de $\vec{v}$, et $\sum\vec{F} = m\,\vec{a}$ aussi. Juste.
- **De 10 à 20 s** : mouvement rectiligne uniforme, $\sum\vec{F} = \vec{0}$. Juste.
- **Virage** : la direction de la vitesse change, $\vec{a}$ et $\sum\vec{F}$ sont dirigées vers le centre. Faux.
- **Tramway chargé** : $a = \dfrac{F - f}{m}$ diminue quand $m$ augmente. Faux.

::: resultat
Justes : au démarrage, la somme des forces a la direction et le sens de la vitesse ; entre $10\ \mathrm{s}$ et $20\ \mathrm{s}$, les forces se compensent.
:::

::: attention Erreur fréquente
Relier les forces à la vitesse plutôt qu'à sa **variation** : à vitesse constante en virage, la somme des forces n'est pas nulle ; à vitesse constante en ligne droite, elle l'est.
:::""",
        },
    ],
}
