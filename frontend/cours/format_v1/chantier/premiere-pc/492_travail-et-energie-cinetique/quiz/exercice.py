# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Travail et énergie cinétique » (notion 492).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Un wagon de montagnes russes : m = 500 kg ; gare A (z = 0) à 7,2 km/h ; chaîne à vitesse constante jusqu'au sommet B
(z = 30 m, 60 m de rails) ; descente libre jusqu'au point bas C (z = 2,0 m, 80 m de rails) ; frottements f = 150 N de A
à C ; zone de freinage horizontale CD de 25 m ; bosse envisagée à 28 m après 40 m de rails ; programme Python des
vitesses dans la descente. Vérifications : verif_quiz.py.
"""

_EC = "L’énergie cinétique"
_TF = "Le travail d’une force constante"
_TP = "Le travail du poids"
_TH = "Le théorème de l’énergie cinétique"
_PY = "Calculer des vitesses avec Python"

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : un wagon de montagnes russes",
    "intro": "Une épreuve en 8 questions : énergie cinétique, travail d'une force et du poids, théorème de l'énergie cinétique sur la montée, la descente et le freinage, programme Python.",
    "duree": 30,
    "parties": [_EC, _TF, _TP, _TH, _PY],
    "contexte": r"""Un wagon de montagnes russes a une masse $m = 500$ kg, passagers compris (figure). Il quitte la gare $A$ (altitude $z_A = 0$) à $7{,}2\ \mathrm{km \cdot h^{-1}}$. Une chaîne le hisse **à vitesse constante** jusqu'au sommet $B$ ($z_B = 30$ m), le long de $60$ m de rails. Il descend ensuite librement jusqu'au point bas $C$ ($z_C = 2{,}0$ m), après $80$ m de rails, puis s'arrête dans une zone de freinage horizontale $CD$ de $25$ m.

De $A$ à $C$, les frottements équivalent à une force de valeur constante $f = 150$ N, opposée au déplacement. Données : $g = 9{,}8\ \mathrm{N \cdot kg^{-1}}$ ; axe $(Oz)$ vertical, vers le haut.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "L'énergie cinétique au départ",
            "partie": _EC,
            "enonce": r"Quelle est l'énergie cinétique du wagon quand il quitte la gare $A$ ?",
            "choix": [r"$1{,}3 \times 10^{4}$ J", r"$1{,}0 \times 10^{3}$ J", r"$2{,}0 \times 10^{3}$ J", r"$500$ J"],
            "bonne": 1,
            "explication": r"""1. **Conversion** : $v_A = \dfrac{7{,}2}{3{,}6} = 2{,}0\ \mathrm{m \cdot s^{-1}}$.
2. **Énergie cinétique** : $E_c(A) = \dfrac{1}{2} \times 500 \times 2{,}0^2 = 1{,}0 \times 10^{3}$ J.
3. **Au sommet** : la chaîne le hisse à vitesse constante, donc $E_c(B) = E_c(A) = 1{,}0 \times 10^{3}$ J (figure).

::: resultat
$E_c(A) = 1{,}0 \times 10^{3}$ J.
:::

::: attention Erreur fréquente
Garder la vitesse en $\mathrm{km \cdot h^{-1}}$ : $\dfrac{1}{2} \times 500 \times 7{,}2^2 \approx 1{,}3 \times 10^{4}$ J, environ $13$ fois trop.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le travail de la réaction des rails",
            "partie": _TF,
            "enonce": r"Sur tout le parcours, la réaction normale des rails sur le wagon ne travaille pas.",
            "reponse": True,
            "explication": r"""1. **Direction** : la réaction normale est, à chaque instant, perpendiculaire aux rails, donc au déplacement.
2. **Travail** : $\alpha = 90°$ et $\cos\alpha = 0$ : son travail est nul dans la montée, dans la descente et dans la zone de freinage.
3. **Montée** : seuls le poids, la traction de la chaîne et les frottements travaillent (figure).

::: resultat
Vrai : la réaction normale, perpendiculaire au déplacement, a un travail nul.
:::

::: attention Erreur fréquente
Croire qu'une force intense travaille forcément : la réaction est grande, mais perpendiculaire au déplacement.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le travail du poids dans la montée",
            "partie": _TP,
            "enonce": r"Quel est le travail du poids du wagon pendant la montée de $A$ à $B$ ?",
            "choix": [r"$+1{,}47 \times 10^{5}$ J", r"$-1{,}47 \times 10^{5}$ J", r"$-2{,}94 \times 10^{5}$ J", r"$-1{,}5 \times 10^{4}$ J"],
            "bonne": 1,
            "explication": r"""1. **Altitudes** : $z_A = 0$ et $z_B = 30$ m ; seule la différence d'altitude compte, pas les $60$ m de rails.
2. **Calcul** : $W_{AB}(\vec P) = m g (z_A - z_B) = 500 \times 9{,}8 \times (0 - 30) = -1{,}47 \times 10^{5}$ J.
3. **Signe** : le wagon monte, le poids s'oppose au mouvement : travail résistant (figure).

::: resultat
$W_{AB}(\vec P) = -1{,}47 \times 10^{5}$ J : travail résistant.
:::

::: attention Erreur fréquente
Utiliser la longueur des rails ($60$ m) au lieu de la différence d'altitude : on trouverait $-2{,}94 \times 10^{5}$ J.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le travail de la chaîne",
            "partie": _TH,
            "enonce": r"Quel est le travail de la force exercée par la chaîne pendant la montée de $A$ à $B$ ? Donner le résultat en $10^{5}$ J.",
            "nature": "nombre",
            "reponses": ["1,56"],
            "acceptees": ["1,56", "1,560"],
            "refusees": ["1,47", "1,38", "0"],
            "tolerance": 0.01,
            "unite": "× 10^5 J",
            "placeholder": "travail",
            "explication": r"""1. **Vitesse constante** : $E_c(B) = E_c(A)$, donc $E_c(B) - E_c(A) = 0$.
2. **Travaux** : $W(\vec P) = -1{,}47 \times 10^{5}$ J ; $W(\vec f) = -f \times AB = -150 \times 60 = -9{,}0 \times 10^{3}$ J ; $W(\vec R) = 0$.
3. **Théorème** : $0 = W(\vec T) - 1{,}47 \times 10^{5} - 9{,}0 \times 10^{3}$, donc $W(\vec T) = 1{,}56 \times 10^{5}$ J (figure).

::: resultat
$W_{AB}(\vec T) = 1{,}56 \times 10^{5}$ J.
:::

::: attention Erreur fréquente
Croire que le travail de la chaîne est nul parce que la vitesse ne change pas : c'est la **somme** des travaux qui est nulle.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La vitesse au point bas",
            "partie": _TH,
            "enonce": r"Avec quelle vitesse le wagon passe-t-il au point bas $C$ ?",
            "nature": "nombre",
            "reponses": ["22,5"],
            "acceptees": ["22,5", "22,47"],
            "refusees": ["23,5", "22,4", "505"],
            "tolerance": 0.05,
            "unite": "m/s",
            "placeholder": "vitesse",
            "explication": r"""1. **Travaux de $B$ à $C$** : $W(\vec P) = 500 \times 9{,}8 \times (30 - 2{,}0) = 137\,200$ J ; $W(\vec f) = -150 \times 80 = -12\,000$ J ; $W(\vec R) = 0$.
2. **Théorème** : $E_c(C) = E_c(B) + W(\vec P) + W(\vec f) = 1\,000 + 137\,200 - 12\,000 = 126\,200$ J.
3. **Vitesse** : $v_C = \sqrt{\dfrac{2 E_c(C)}{m}} = \sqrt{\dfrac{2 \times 126\,200}{500}} \approx 22{,}5\ \mathrm{m \cdot s^{-1}}$, environ $81\ \mathrm{km \cdot h^{-1}}$ (figure).

::: resultat
$v_C \approx 22{,}5\ \mathrm{m \cdot s^{-1}}$.
:::

::: attention Erreur fréquente
Oublier l'énergie cinétique en $B$ : le wagon n'y est pas arrêté, il passe le sommet à $2{,}0\ \mathrm{m \cdot s^{-1}}$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "La zone de freinage",
            "partie": _TH,
            "enonce": r"Dans la zone de freinage $CD$, on modélise toutes les actions qui freinent le wagon par une seule force constante $\vec F$, opposée au déplacement ; le wagon s'arrête en $D$. Quelles affirmations sont justes ?",
            "choix": [
                r"Le poids ne travaille pas entre $C$ et $D$",
                r"Le travail de $\vec F$ vaut $+1{,}26 \times 10^{5}\ \mathrm{J}$",
                r"La force de freinage vaut environ $5{,}0 \times 10^{3}$ N",
                r"Si le wagon arrivait en $C$ deux fois plus vite, une zone de $50$ m suffirait avec la même force",
                r"Le travail de $\vec F$ est égal à $-E_c(C)$",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Poids** : la zone est horizontale, $z_C = z_D$, donc $W(\vec P) = 0$ : juste.
2. **Théorème** : $0 - E_c(C) = W(\vec F)$, donc $W(\vec F) = -E_c(C) = -1{,}26 \times 10^{5}$ J : juste pour $-E_c(C)$, faux pour $+1{,}26 \times 10^{5}$ J.
3. **Force** : $F \times CD = E_c(C)$, donc $F = \dfrac{126\,200}{25} \approx 5{,}0 \times 10^{3}$ N : juste.
4. **Vitesse doublée** : l'énergie cinétique est multipliée par $4$, donc la distance aussi : $4 \times 25 = 100$ m, et non $50$ m : faux (figure).

::: resultat
Justes : $W(\vec P) = 0$, $F \approx 5{,}0 \times 10^{3}$ N, $W(\vec F) = -E_c(C)$.
:::

::: attention Erreur fréquente
Croire la distance de freinage proportionnelle à la vitesse : elle est proportionnelle à son **carré**.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Une seconde bosse",
            "partie": _TH,
            "enonce": r"Le constructeur envisageait de placer après $C$ une seconde bosse, de sommet $E$ à $28$ m d'altitude, atteint après $40$ m de rails, avec les mêmes frottements. Le wagon l'aurait-il franchie ?",
            "choix": [
                r"Oui, car $28$ m est moins haut que le sommet $B$ ($30$ m)",
                r"Non : pour atteindre $E$, il lui faudrait $1{,}33 \times 10^{5}$ J en $C$ ; il n'en a que $1{,}26 \times 10^{5}$ J",
                r"Oui : il passerait le sommet $E$ à $2{,}0\ \mathrm{m \cdot s^{-1}}$",
                "On ne peut pas conclure sans connaître la durée du trajet",
            ],
            "bonne": 1,
            "explication": r"""1. **Énergie nécessaire** : pour atteindre $E$, même à vitesse nulle, il faut $E_c(C) \geq m g (z_E - z_C) + f \times CE$.
2. **Calcul** : $500 \times 9{,}8 \times (28 - 2{,}0) + 150 \times 40 = 127\,400 + 6\,000 \approx 1{,}33 \times 10^{5}$ J.
3. **Comparaison** : $E_c(C) \approx 1{,}26 \times 10^{5}$ J ne suffit pas : le wagon s'arrête avant $E$ et redescend (figure).

::: resultat
Non : il manque environ $7 \times 10^{3}$ J au wagon pour atteindre $E$.
:::

::: attention Erreur fréquente
Ne comparer que les altitudes : sur les $120$ m de rails depuis $B$, les frottements dissipent $1{,}8 \times 10^{4}$ J, plus que les $1{,}08 \times 10^{4}$ J de marge.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Les vitesses dans la descente en Python",
            "partie": _PY,
            "enonce": r"""Ce programme calcule la vitesse du wagon en trois points de la descente de $B$ à $C$.

```python
from math import sqrt
m, g, f = 500, 9.8, 150
Ec_B = 1000
pts = [(20, 25), (10, 50), (2, 80)]
for z, L in pts:
    Ec = Ec_B + m*g*(30 - z) - f*L
    v = sqrt(2 * Ec / m)
    print(z, round(v, 1))
```

Il affiche `20 13.6`, `10 19.1` et `2 22.5`. Que représentent `z` et `L` ?""",
            "choix": [
                r"`z` est l'altitude d'un point de la descente et `L` la longueur de rails parcourue depuis $B$",
                r"`z` est la hauteur descendue depuis $B$ et `L` la longueur de rails qui reste jusqu'à $C$",
                r"`z` est l'altitude et `L` la durée du trajet depuis $B$, en secondes",
                r"`z` est une vitesse et `L` une énergie",
            ],
            "bonne": 0,
            "explication": r"""1. **Formule** : `Ec_B + m*g*(30 - z) - f*L` traduit $E_c = E_c(B) + m g (z_B - z) - f \times L$ : `30 - z` est la hauteur descendue depuis $B$, donc `z` est l'altitude du point.
2. **Frottements** : `f*L` est l'opposé du travail des frottements sur la longueur `L` de rails parcourue depuis $B$.
3. **Affichage** : pour `z = 2` et `L = 80`, on retrouve le point $C$ et $22{,}5\ \mathrm{m \cdot s^{-1}}$ ; la vitesse augmente à mesure que le wagon descend (figure).

::: resultat
`z` : altitude du point ; `L` : longueur de rails parcourue depuis $B$.
:::

::: attention Erreur fréquente
Prendre `z` pour la hauteur descendue : c'est `30 - z` qui la représente.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
