# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Réfraction et dispersion » (physique-chimie Seconde, notion 513).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Diamant ou imitation ? Un gemmologue éclaire une facette plane d'une pierre avec un laser vert : mesures
(20° ; 9,1°), (35° ; 15,3°), (50° ; 20,7°), (65° ; 24,7°), soit n ≈ 2,17 (zircone cubique) et non 2,42 (diamant) ;
réflexion sur la facette ; vitesse dans le diamant ; angle attendu pour un diamant ; dispersion (2,15 rouge,
2,22 violet) ; programme Python qui calcule l'indice. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Le vocabulaire",
    "La loi de la réflexion",
    "L’indice de réfraction",
    "La loi de la réfraction",
    "Tester la loi et mesurer un indice",
    "La dispersion de la lumière blanche",
]
_VOC, _REFL, _IND, _LOI, _TEST, _DISP = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : diamant ou imitation ?",
    "intro": "Une épreuve en 8 questions : vocabulaire, réflexion, indice, loi de la réfraction, test de la loi et mesure d'un indice, dispersion, et un programme Python.",
    "duree": 25,
    "parties": [_VOC, _REFL, _IND, _LOI, _TEST, _DISP],
    "contexte": r"""Un bijoutier achète une pierre taillée, vendue comme un diamant. Pour la tester, un gemmologue éclaire une facette plane de la pierre avec un laser vert, depuis l'air ($n = 1{,}00$). Au point I, une partie de la lumière est réfléchie, une autre pénètre dans la pierre (figure, pour $i_1 = 35°$).

Il fait varier l'angle d'incidence $i_1$ et relève l'angle de réfraction $i_2$ :
- pour $i_1 = 20°$ : $i_2 = 9{,}1°$ ;
- pour $i_1 = 35°$ : $i_2 = 15{,}3°$ ;
- pour $i_1 = 50°$ : $i_2 = 20{,}7°$ ;
- pour $i_1 = 65°$ : $i_2 = 24{,}7°$.

Données : $c = 3{,}00 \times 10^{8}$ m/s ; indice du diamant : $2{,}42$ ; indice de la zircone cubique, une imitation courante du diamant : $2{,}17$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Les trois rayons",
            "partie": _VOC,
            "enonce": r"Sur le schéma, le rayon (3) est :",
            "choix": [
                "le rayon réfracté",
                "le rayon réfléchi",
                "le rayon incident",
                "la normale au point I",
            ],
            "bonne": 0,
            "explication": r"""1. **Le rayon incident** : le rayon (1) arrive de l'air au point I, en venant du laser (figure).
2. **Le rayon réfléchi** : le rayon (2) repart dans l'air, symétrique du rayon (1) par rapport à la normale.
3. **Le rayon réfracté** : le rayon (3) traverse la facette et pénètre dans la pierre en changeant de direction.

::: resultat
Le rayon (3) est le rayon réfracté.
:::

::: attention Erreur fréquente
Confondre réfléchi et réfracté : le rayon réfléchi reste dans le premier milieu ; le rayon réfracté passe dans le second.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le reflet sur la facette",
            "partie": _REFL,
            "enonce": r"Pour $i_1 = 35°$, le rayon réfléchi par la facette fait un angle de $35°$ avec la surface de la facette.",
            "reponse": False,
            "explication": r"""1. **La loi de la réflexion** : l'angle de réflexion est égal à l'angle d'incidence : $r = i_1 = 35°$ (figure).
2. **La référence** : ces angles se mesurent à partir de la normale, perpendiculaire à la facette.
3. **Par rapport à la surface** : le rayon réfléchi fait donc $90° - 35° = 55°$ avec la facette. L'affirmation est fausse.

::: resultat
Faux : le rayon réfléchi fait $35°$ avec la normale, donc $55°$ avec la surface.
:::

::: attention Erreur fréquente
Mesurer les angles à partir de la surface : l'angle d'incidence et l'angle de réflexion se mesurent toujours à partir de la normale.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La lumière dans une zircone",
            "partie": _IND,
            "enonce": r"Dans une zircone cubique, la lumière se propage à environ :",
            "choix": [
                r"$1{,}38 \times 10^{8}$ m/s",
                r"$6{,}51 \times 10^{8}$ m/s",
                r"$3{,}00 \times 10^{8}$ m/s",
                r"$2{,}17 \times 10^{8}$ m/s",
            ],
            "bonne": 0,
            "explication": r"""1. **La définition** : $n = \dfrac{c}{v}$, donc $v = \dfrac{c}{n}$ (figure).
2. **Calculer** : $v = \dfrac{3{,}00 \times 10^{8}}{2{,}17} \approx 1{,}38 \times 10^{8}$ m/s.
3. **Vérifier** : $n > 1$, donc $v < c$ : la lumière est environ $2{,}2$ fois plus lente dans la zircone que dans le vide.

::: resultat
$v \approx 1{,}38 \times 10^{8}$ m/s.
:::

::: attention Erreur fréquente
Multiplier au lieu de diviser ($6{,}51 \times 10^{8}$ m/s) : aucune vitesse ne dépasse $c$ ; dans un milieu d'indice supérieur à $1$, la lumière est plus lente.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "L'angle attendu pour un diamant",
            "partie": _LOI,
            "enonce": r"Si la pierre était un vrai diamant, quel angle de réfraction mesurerait-on pour $i_1 = 65°$ ? Donner $i_2$ en degrés, à $0{,}1°$ près.",
            "nature": "nombre",
            "reponses": ["22"],
            "acceptees": ["22", "22,0"],
            "refusees": ["26,9", "68", "20"],
            "tolerance": 0.2,
            "unite": "°",
            "placeholder": "angle",
            "explication": r"""1. **Identifier** : $n_1 = 1{,}00$ (air), $n_2 = 2{,}42$ (diamant) et $i_1 = 65°$ (figure).
2. **Calculer** : $\sin i_2 = \dfrac{1{,}00 \times \sin 65°}{2{,}42} \approx 0{,}375$, d'où $i_2 \approx 22{,}0°$ avec la touche $\sin^{-1}$.
3. **Comparer** : le gemmologue mesure $24{,}7°$ et non $22{,}0°$ : la pierre n'a pas l'indice du diamant.

::: resultat
$i_2 \approx 22{,}0°$.
:::

::: attention Erreur fréquente
Diviser l'angle lui-même ($65 \div 2{,}42 \approx 26{,}9°$) : la loi de la réfraction porte sur les sinus des angles, pas sur les angles.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "La démarche du gemmologue",
            "partie": _TEST,
            "enonce": r"Ranger dans l'ordre les étapes qui permettent au gemmologue de vérifier la loi de la réfraction et de mesurer l'indice de la pierre.",
            "etapes": [
                r"mesurer plusieurs couples $(i_1 \,;\, i_2)$",
                r"calculer $\sin i_1$ et $\sin i_2$ pour chaque mesure",
                r"placer les points $(\sin i_1 \,;\, \sin i_2)$ sur un graphique",
                "vérifier que les points sont alignés avec l'origine",
                r"déduire l'indice de la pente : $n_2 = \dfrac{n_1}{\text{pente}}$",
            ],
            "explication": r"""1. **Les mesures** : relever plusieurs couples d'angles, puis calculer leurs sinus (figure).
2. **Le graphique** : placer les points $(\sin i_1 \,;\, \sin i_2)$ ; la loi est vérifiée s'ils sont alignés sur une droite passant par l'origine.
3. **L'indice** : la pente de cette droite vaut $\dfrac{n_1}{n_2}$, d'où $n_2 = \dfrac{n_1}{\text{pente}}$.

::: resultat
Mesurer → calculer les sinus → placer les points → vérifier l'alignement avec l'origine → déduire l'indice de la pente.
:::

::: attention Erreur fréquente
Tracer $i_2$ en fonction de $i_1$ : ce sont les sinus qui sont proportionnels ; la courbe des angles s'incurve aux grands angles.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le verdict",
            "partie": _TEST,
            "enonce": r"Le gemmologue exploite ses quatre mesures. Cocher les affirmations vraies.",
            "choix": [
                r"Les points $(\sin i_1 \,;\, \sin i_2)$ sont alignés sur une droite passant par l'origine : la loi de la réfraction est vérifiée.",
                r"Les angles $i_2$ sont proportionnels aux angles $i_1$.",
                r"La pente de la droite vaut environ $0{,}46$.",
                r"L'indice de la pierre est égal à la pente, $0{,}46$ : elle est moins réfringente que l'air.",
                r"L'indice de la pierre vaut environ $2{,}17$ : c'est une zircone cubique, pas un diamant.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Les sinus** : de $(0{,}342 \,;\, 0{,}158)$ pour $20°$ à $(0{,}906 \,;\, 0{,}418)$ pour $65°$, les quatre points sont alignés avec l'origine (vrai) ; en revanche $\dfrac{9{,}1}{20} \approx 0{,}46$ et $\dfrac{24{,}7}{65} \approx 0{,}38$ : les angles ne sont pas proportionnels (faux) (figure).
2. **La pente** : $\dfrac{0{,}418}{0{,}906} \approx 0{,}46$ (vrai) ; elle vaut $\dfrac{n_1}{n_2}$, pas $n_2$ : un indice inférieur à $1$ est impossible (faux).
3. **L'indice** : $n_2 = \dfrac{1{,}00}{0{,}461} \approx 2{,}17$ : c'est l'indice de la zircone cubique, pas celui du diamant, $2{,}42$ (vrai).

::: resultat
Vraies : les points sont alignés avec l'origine et la loi est vérifiée ; la pente vaut environ 0,46 ; l'indice vaut environ 2,17, c'est une zircone cubique.
:::

::: attention Erreur fréquente
Prendre la pente pour l'indice : la pente vaut $\dfrac{n_1}{n_2}$ ; on obtient l'indice en divisant $n_1$ par la pente.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Les feux de la pierre",
            "partie": _DISP,
            "enonce": r"Sous la lumière blanche de la vitrine, l'indice de la pierre vaut $2{,}15$ pour le rouge et $2{,}22$ pour le violet. Un pinceau de lumière blanche arrive sur la facette avec $i_1 = 50°$. Cocher les affirmations vraies.",
            "choix": [
                r"Dans la pierre, le rouge est réfracté à environ $20{,}9°$ et le violet à environ $20{,}2°$.",
                "Le violet est plus dévié que le rouge.",
                "La pierre fabrique les couleurs à partir de la lumière blanche.",
                "Le faisceau du laser vert, monochromatique, serait lui aussi étalé en plusieurs couleurs.",
                "Plus l'indice varie entre le rouge et le violet, plus les couleurs se séparent : ce sont les « feux » d'une pierre taillée.",
            ],
            "bonnes": [0, 1, 4],
            "explication": r"""1. **Deux indices, deux angles** : rouge : $\sin i_2 = \dfrac{\sin 50°}{2{,}15} \approx 0{,}356$, $i_2 \approx 20{,}9°$ ; violet : $\sin i_2 = \dfrac{\sin 50°}{2{,}22} \approx 0{,}345$, $i_2 \approx 20{,}2°$ (vrai) (figure).
2. **La déviation** : le violet, réfracté plus près de la normale, est plus dévié (vrai) ; les couleurs étaient déjà dans la lumière blanche : la pierre les sépare sans les fabriquer (faux).
3. **Feux et laser** : plus l'écart d'indice est grand, plus la séparation est forte (vrai) ; une lumière monochromatique ne contient qu'une radiation : elle n'est pas décomposée (faux).

::: resultat
Vraies : le rouge est réfracté à environ 20,9° et le violet à environ 20,2° ; le violet est plus dévié que le rouge ; plus l'indice varie avec la couleur, plus les feux sont vifs.
:::

::: attention Erreur fréquente
Croire que le rouge est le plus dévié parce que son angle de réfraction est le plus grand : c'est l'inverse ; plus l'angle de réfraction est petit, plus le rayon s'éloigne de sa direction d'arrivée.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "L'indice en Python",
            "partie": _TEST,
            "enonce": r"""Le gemmologue saisit trois de ses mesures dans un programme.

```python
from math import sin, radians
I1 = [20, 35, 65]
I2 = [9.1, 15.3, 24.7]
for k in range(3):
    a = radians(I1[k])
    b = radians(I2[k])
    n = sin(a) / sin(b)
    print(I1[k], round(n, 2))
```

Cocher les affirmations vraies.""",
            "choix": [
                r"Pour chaque mesure, le programme calcule l'indice de la pierre, $\sin i_1 \div \sin i_2$.",
                "Il affiche 2.16, 2.17 puis 2.17 : les trois mesures donnent le même indice, aux erreurs de mesure près.",
                "La fonction radians est inutile : sin(20) donne directement le sinus de 20°.",
                r"Pour un diamant, un rayon arrivant sous $35°$ serait réfracté à environ $13{,}7°$.",
                r"Le programme trace la droite de $\sin i_2$ en fonction de $\sin i_1$.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Le calcul** : pour chaque couple, `n = sin(a) / sin(b)` donne $\dfrac{1{,}00 \times \sin i_1}{\sin i_2}$, l'indice de la pierre (vrai) ; le programme affiche des nombres, il ne trace rien (faux) (figure).
2. **L'affichage** : `20 2.16`, `35 2.17`, `65 2.17` : trois valeurs presque égales, voisines de $2{,}17$ (vrai) ; Python calcule les sinus en radians : `radians` est indispensable (faux).
3. **Le diamant** : $\sin i_2 = \dfrac{\sin 35°}{2{,}42} \approx 0{,}237$, d'où $i_2 \approx 13{,}7°$ (vrai), loin des $15{,}3°$ mesurés.

::: resultat
Vraies : le programme calcule l'indice sin i1 ÷ sin i2 ; il affiche 2.16, 2.17 puis 2.17 ; pour un diamant, l'angle de réfraction serait d'environ 13,7°.
:::

::: attention Erreur fréquente
Oublier la conversion en radians : sin(20) est le sinus de 20 radians, et tous les indices calculés seraient faux.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
