# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Modèle du gaz parfait » (notion 449) : les ballons de la fête.

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Bouteille rigide de 20 L d'hélium à 150 bar, 20 °C : n0 = 123,1 mol ; ballon 6,0 L à 1,05 × 10⁵ Pa : n1 = 0,2585 mol ;
reste nf = 0,86 mol quand la bouteille descend à 1,05 × 10⁵ Pa : (n0 − nf)/n1 = 472,9, soit 472 ballons complets.
Bouteille au soleil à 45 °C : 150 × 318,15/293,15 = 162,8 bar. Hélium réel à 150 bar, 20 °C : Z ≈ 1,07
(second coefficient du viriel B ≈ 11,8 cm³/mol), soit n = 115 mol et 441 ballons.
Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : les ballons de la fête",
    "intro": "Une épreuve type bac en 8 questions : lecture microscopique, équation d'état, bilan de matière, bouteille chauffée et limites du modèle.",
    "duree": 25,
    "parties": [
        "Un gaz vu à l’échelle microscopique",
        "Le modèle du gaz parfait",
        "Limites du modèle",
    ],
    "contexte": r"""Pour une fête, on gonfle des ballons de baudruche avec une bouteille d'hélium rigide, de volume intérieur $V_{\mathrm{b}} = 20\ \mathrm{L}$. Pleine, elle contient de l'hélium sous $p_0 = 150\ \mathrm{bar}$. Chaque ballon gonflé contient $V_1 = 6{,}0\ \mathrm{L}$ d'hélium sous $p_1 = 1{,}05 \times 10^{5}\ \mathrm{Pa}$ (figure).

- La température vaut $20\ ^\circ\mathrm{C}$ partout, sauf à la question 6.
- $R = 8{,}314\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$ ; $1\ \mathrm{bar} = 10^{5}\ \mathrm{Pa}$.
- Sauf aux questions 7 et 8, l'hélium est assimilé à un gaz parfait.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Lecture microscopique de la pression",
            "partie": "Un gaz vu à l’échelle microscopique",
            "enonce": r"À la même température, la pression de l'hélium est environ $140$ fois plus grande dans la bouteille pleine que dans un ballon gonflé. Quelle interprétation microscopique est correcte ?",
            "choix": [
                r"Les atomes d'hélium sont environ $140$ fois plus nombreux par unité de volume dans la bouteille",
                r"Les atomes d'hélium vont environ $140$ fois plus vite dans la bouteille",
                r"Les atomes d'hélium sont plus gros dans la bouteille, où ils sont comprimés",
                r"Les atomes d'hélium sont immobiles dans la bouteille, trop serrés pour bouger",
            ],
            "bonne": 0,
            "explication": r"""1. **Même température** : même agitation thermique, donc même vitesse moyenne des atomes dans la bouteille et dans le ballon.
2. **Chocs** : la pression ne peut alors être plus grande que si les chocs sur les parois sont plus **nombreux**, donc si les atomes sont plus serrés.
3. **Rapport** : $p = \dfrac{n}{V}\,R\,T$ ; à $T$ égale, $p$ est proportionnelle au nombre d'atomes par unité de volume : $\dfrac{150 \times 10^{5}}{1{,}05 \times 10^{5}} \approx 143$.

::: resultat
Les atomes sont environ $140$ fois plus nombreux par unité de volume dans la bouteille ; ils y vont, en moyenne, aussi vite que dans le ballon.
:::

::: attention Erreur fréquente
Relier une pression plus grande à des atomes plus rapides : à gaz donné, la vitesse moyenne ne dépend que de la température. Et un atome ne change pas de taille quand on comprime le gaz.
:::""",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Quantité d'hélium dans la bouteille",
            "partie": "Le modèle du gaz parfait",
            "enonce": r"Calculer la quantité de matière $n_0$ d'hélium contenue dans la bouteille pleine, en moles.",
            "nature": "nombre",
            "reponses": ["123"],
            "placeholder": "en mol",
            "tolerance": 1.0,
            "acceptees": ["123,1", "123,09"],
            "refusees": ["123090", "0.00123", "1804"],
            "explication": r"""1. **Unités SI** : $p_0 = 150 \times 10^{5} = 1{,}50 \times 10^{7}\ \mathrm{Pa}$ ; $V_{\mathrm{b}} = 2{,}0 \times 10^{-2}\ \mathrm{m^3}$ ; $T = 293{,}15\ \mathrm{K}$.
2. **Équation d'état** : $p_0\,V_{\mathrm{b}} = n_0\,R\,T$, donc $n_0 = \dfrac{p_0\,V_{\mathrm{b}}}{R\,T}$.
3. **Calcul** : $n_0 = \dfrac{1{,}50 \times 10^{7} \times 2{,}0 \times 10^{-2}}{8{,}314 \times 293{,}15} = \dfrac{3{,}0 \times 10^{5}}{2\,437} \approx 123\ \mathrm{mol}$.

::: resultat
$n_0 \approx 123\ \mathrm{mol}$ d'hélium dans la bouteille pleine.
:::

::: attention Erreur fréquente
Garder la pression en bars ($1{,}2 \times 10^{-3}\ \mathrm{mol}$), le volume en litres ($1{,}23 \times 10^{5}\ \mathrm{mol}$) ou la température en degrés Celsius ($1\,804\ \mathrm{mol}$).
:::""",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Hélium d'un ballon",
            "partie": "Le modèle du gaz parfait",
            "enonce": r"Calculer la quantité de matière $n_1$ d'hélium contenue dans un ballon gonflé, en moles.",
            "nature": "nombre",
            "reponses": ["0.258"],
            "placeholder": "en mol",
            "tolerance": 0.003,
            "acceptees": ["0,258", "0,26", "0,2585"],
            "refusees": ["258", "3.79", "0.246"],
            "explication": r"""1. **Unités SI** : $p_1 = 1{,}05 \times 10^{5}\ \mathrm{Pa}$ ; $V_1 = 6{,}0 \times 10^{-3}\ \mathrm{m^3}$ ; $T = 293{,}15\ \mathrm{K}$.
2. **Calcul** : $n_1 = \dfrac{p_1\,V_1}{R\,T} = \dfrac{1{,}05 \times 10^{5} \times 6{,}0 \times 10^{-3}}{8{,}314 \times 293{,}15} = \dfrac{630}{2\,437} \approx 0{,}258\ \mathrm{mol}$.
3. **Sens physique** : la pression d'un ballon dépasse à peine la pression atmosphérique ; la paroi tendue du ballon comprime légèrement l'hélium.

::: resultat
$n_1 \approx 0{,}258\ \mathrm{mol}$ d'hélium par ballon.
:::

::: attention Erreur fréquente
Prendre $1{,}0 \times 10^{5}\ \mathrm{Pa}$ au lieu de la pression réelle du ballon ($0{,}246\ \mathrm{mol}$), ou laisser le volume en litres ($258\ \mathrm{mol}$).
:::""",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Démarche : combien de ballons ?",
            "partie": "Le modèle du gaz parfait",
            "enonce": r"On cherche le nombre de ballons que l'on peut gonfler complètement avec la bouteille. Remettre les étapes de la démarche dans l'ordre.",
            "etapes": [
                r"Calculer la quantité $n_0$ d'hélium de la bouteille pleine",
                r"Calculer la quantité $n_f$ qui y reste quand sa pression est descendue à $p_1$ : le gonflage s'arrête alors",
                r"En déduire la quantité transférée dans les ballons, $n_0 - n_f$",
                r"Diviser cette quantité par la quantité $n_1$ d'hélium d'un ballon",
                r"Garder la partie entière du résultat : seuls les ballons complets comptent",
            ],
            "explication": r"""1. **Départ et fin** : on décrit d'abord la bouteille pleine ($n_0$), puis l'état où elle ne peut plus rien donner : sa pression égale celle d'un ballon, l'hélium ne s'écoule plus ($n_f$).
2. **Bilan** : la quantité disponible pour les ballons est la différence $n_0 - n_f$.
3. **Partage** : chaque ballon reçoit $n_1$ ; le quotient, arrondi à l'unité **inférieure**, donne le nombre de ballons complets.

::: resultat
$n_0$, puis $n_f$, puis $n_0 - n_f$, puis la division par $n_1$, et enfin la partie entière.
:::

::: attention Erreur fréquente
Croire que la bouteille peut se vider entièrement : l'hélium ne passe dans un ballon que tant que la pression de la bouteille dépasse celle du ballon.
:::""",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Nombre de ballons",
            "partie": "Le modèle du gaz parfait",
            "enonce": r"Combien de ballons peut-on gonfler complètement avec la bouteille ?",
            "nature": "nombre",
            "reponses": ["472"],
            "placeholder": "nombre de ballons",
            "tolerance": 0.5,
            "acceptees": ["472"],
            "refusees": ["476", "473", "471"],
            "explication": r"""1. **Reste dans la bouteille** : le gonflage s'arrête quand sa pression vaut $p_1$ : $n_f = \dfrac{p_1\,V_{\mathrm{b}}}{R\,T} = \dfrac{1{,}05 \times 10^{5} \times 2{,}0 \times 10^{-2}}{2\,437} \approx 0{,}86\ \mathrm{mol}$.
2. **Quantité disponible** : $n_0 - n_f \approx 123{,}09 - 0{,}86 = 122{,}23\ \mathrm{mol}$.
3. **Nombre de ballons** : $\dfrac{122{,}23}{0{,}2585} \approx 472{,}9$ ; le $473^{\mathrm{e}}$ ballon ne serait pas complètement gonflé (figure).

::: resultat
On gonfle $472$ ballons complets.
:::

::: attention Erreur fréquente
Oublier l'hélium qui reste dans la bouteille ($476$ ballons), ou arrondir $472{,}9$ à $473$ : on ne compte que les ballons **complets**.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Bouteille oubliée au soleil",
            "partie": "Le modèle du gaz parfait",
            "enonce": r"Une bouteille pleine est oubliée dans une voiture au soleil ; l'hélium atteint $45\ ^\circ\mathrm{C}$. Quelle est alors sa pression, en bars ?",
            "nature": "nombre",
            "reponses": ["163"],
            "placeholder": "en bar",
            "tolerance": 1.0,
            "acceptees": ["162,8", "162.79", "163"],
            "refusees": ["337.5", "150", "138"],
            "explication": r"""1. **Transformation** : la bouteille est rigide et fermée ; $V$ et $n$ sont fixés, donc $\dfrac{p}{T}$ reste constant (figure).
2. **Températures en kelvins** : $T = 293{,}15\ \mathrm{K}$ et $T' = 45 + 273{,}15 = 318{,}15\ \mathrm{K}$.
3. **Calcul** : $p' = p_0 \times \dfrac{T'}{T} = 150 \times \dfrac{318{,}15}{293{,}15} \approx 163\ \mathrm{bar}$.

::: resultat
$p' \approx 163\ \mathrm{bar}$, près de $9~\%$ de plus : les bouteilles de gaz se stockent à l'abri de la chaleur.
:::

::: attention Erreur fréquente
Faire le rapport des températures en degrés Celsius : $150 \times \dfrac{45}{20} = 337{,}5\ \mathrm{bar}$, une valeur absurde ; pour un rapport de températures, seul le kelvin convient.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Corriger avec le facteur Z",
            "partie": "Limites du modèle",
            "enonce": r"En réalité, à $150\ \mathrm{bar}$ et $20\ ^\circ\mathrm{C}$, l'hélium a un facteur $Z = \dfrac{p\,V}{n\,R\,T} \approx 1{,}07$. Quelle quantité d'hélium la bouteille pleine contient-elle réellement ?",
            "choix": [
                r"$115\ \mathrm{mol}$",
                r"$132\ \mathrm{mol}$",
                r"$123\ \mathrm{mol}$",
                r"$8{,}6\ \mathrm{mol}$",
            ],
            "bonne": 0,
            "explication": r"""1. **Définition de $Z$** : $Z = \dfrac{p\,V}{n\,R\,T}$, donc $n = \dfrac{p\,V}{Z\,R\,T} = \dfrac{n_0}{Z}$, où $n_0$ est la quantité calculée avec le modèle.
2. **Calcul** : $n = \dfrac{123{,}1}{1{,}07} \approx 115\ \mathrm{mol}$.
3. **Conséquence** : il n'y a plus que $\dfrac{115{,}0 - 0{,}86}{0{,}2585} \approx 441$ ballons complets, au lieu de $472$ (figure). Dans les ballons, vers $1\ \mathrm{bar}$, le modèle reste excellent.

::: resultat
$n \approx 115\ \mathrm{mol}$ : le modèle du gaz parfait surestime d'environ $7~\%$ la quantité d'hélium de la bouteille pleine.
:::

::: attention Erreur fréquente
Multiplier par $Z$ au lieu de diviser ($132\ \mathrm{mol}$) : avec $Z > 1$, le gaz réel contient **moins** de matière que le gaz parfait, à mêmes $p$, $V$ et $T$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Les limites du modèle",
            "partie": "Limites du modèle",
            "enonce": r"Quelles affirmations sur l'hélium de cette situation sont exactes ?",
            "choix": [
                r"Dans la bouteille pleine, le volume propre des atomes n'est plus tout à fait négligeable, d'où $Z > 1$",
                r"Dans un ballon, à $1{,}05 \times 10^{5}\ \mathrm{Pa}$, l'hélium est très bien décrit par le modèle du gaz parfait",
                r"L'écart au modèle diminue à mesure que la bouteille se vide",
                r"Pour que le modèle convienne mieux, il faudrait refroidir la bouteille près de la liquéfaction de l'hélium",
                r"Les atomes d'hélium s'attirent fortement, ce qui explique $Z > 1$",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Bouteille pleine** : à $150\ \mathrm{bar}$, les atomes sont assez serrés pour que leur volume propre réduise l'espace offert à leur mouvement : la pression dépasse celle du gaz parfait, $Z \approx 1{,}07$.
2. **Quand la pression baisse** : les atomes s'éloignent et $Z$ se rapproche de $1$ ; dans les ballons, vers $1\ \mathrm{bar}$, l'écart est négligeable.
3. **Fausses pistes** : près de la liquéfaction (vers $-269\ ^\circ\mathrm{C}$ pour l'hélium), le modèle cesse au contraire de s'appliquer ; les attractions entre atomes, très faibles pour l'hélium, tendraient à donner $Z < 1$.

::: resultat
Exactes : le volume propre des atomes dans la bouteille pleine, le modèle excellent dans les ballons, l'écart qui diminue quand la bouteille se vide.
:::

::: attention Erreur fréquente
Croire qu'il suffit de refroidir un gaz pour le rendre « plus parfait » : à basse température, près de la liquéfaction, les interactions entre molécules deviennent importantes et le modèle ne s'applique plus.
:::""",
        },
    ],
}
