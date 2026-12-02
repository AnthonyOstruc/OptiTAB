# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Cinétique chimique » (notion 435) : un colorant décoloré par l'eau de Javel.

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Bleu patenté E131 + ions hypochlorite en large excès : loi d'ordre 1, k = 0,12 min-1 à 25 °C ; A = 0,100 x [E131]
(µmol/L) ; [E131]0 = 9,0 µmol/L ; A0 = 0,900 ; t1/2 = 5,8 min ; à 35 °C t1/2 = 2,5 min. Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : un colorant décoloré par l'eau de Javel",
    "intro": "Une épreuve type bac en 8 questions : suivi spectrophotométrique, temps de demi-réaction, loi de vitesse d'ordre 1, programme Python et facteurs cinétiques.",
    "duree": 25,
    "parties": [
        "Transformations lentes et rapides",
        "Suivre l'évolution d'un système",
        "Temps de demi-réaction",
        "Facteurs cinétiques",
        "Loi de vitesse d'ordre 1",
    ],
    "contexte": r"""Les ions hypochlorite $\ce{ClO-}$ de l'eau de Javel décolorent le bleu patenté (colorant alimentaire E131) : les produits formés sont incolores.

Dans la cuve d'un spectrophotomètre réglé à $638\ \mathrm{nm}$, on mélange à $t = 0$ une solution de colorant et de l'eau de Javel, en large excès, à $25\ ^\circ\mathrm{C}$. La concentration initiale du colorant vaut $[\mathrm{E131}]_0 = 9{,}0\ \mu\mathrm{mol\cdot L^{-1}}$. L'absorbance suit la loi de Beer-Lambert : $A = k_\text{BL} \times [\mathrm{E131}]$ avec $k_\text{BL} = 0{,}100\ \mathrm{L\cdot \mu mol^{-1}}$.

La figure donne l'absorbance au cours du temps.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Choix du capteur",
            "partie": "Suivre l'évolution d'un système",
            "enonce": r"Pourquoi un spectrophotomètre convient-il pour suivre cette transformation ?",
            "choix": [
                r"Le colorant est la seule espèce colorée : l'absorbance est proportionnelle à sa concentration.",
                r"Des ions apparaissent au cours de la transformation.",
                r"Un gaz se forme dans la cuve.",
                r"Le pH reste constant.",
            ],
            "bonne": 0,
            "explication": r"""Le colorant bleu disparaît et les produits sont incolores. À $638\ \mathrm{nm}$, seule l'absorbance du colorant compte : $[\mathrm{E131}] = \dfrac{A}{k_\text{BL}}$.

::: resultat
Le colorant est la seule espèce qui absorbe : on suit sa disparition.
:::

::: attention Erreur fréquente
Choisir un capteur sans vérifier que la grandeur mesurée ne dépend que de l'espèce suivie.
:::""",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Transformation lente",
            "partie": "Transformations lentes et rapides",
            "enonce": r"Cette transformation, qui dure une vingtaine de minutes, est une transformation lente.",
            "reponse": True,
            "explication": r"""On peut mesurer l'absorbance à différentes dates : la transformation est lente à l'échelle de nos appareils.

::: resultat
Vrai.
:::""",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "De l'absorbance à la concentration",
            "partie": "Suivre l'évolution d'un système",
            "enonce": r"À $t = 8{,}5\ \mathrm{min}$, on lit $A = 0{,}325$. Calculer la concentration du colorant à cette date, en $\mu\mathrm{mol\cdot L^{-1}}$.",
            "nature": "nombre",
            "reponses": ["3.25"],
            "placeholder": "un nombre",
            "tolerance": 0.02,
            "acceptees": ["3,25", "0,325/0,1"],
            "refusees": ["0,0325", "32,5", "5,75", "9"],
            "explication": r"""Loi de Beer-Lambert :

$$[\mathrm{E131}] = \frac{A}{k_\text{BL}} = \frac{0{,}325}{0{,}100}$$

::: resultat
$[\mathrm{E131}] = 3{,}25\ \mu\mathrm{mol\cdot L^{-1}}$ à $t = 8{,}5\ \mathrm{min}$.
:::

::: attention Erreur fréquente
Multiplier par $k_\text{BL}$ ($0{,}0325$) au lieu de diviser.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Temps de demi-réaction",
            "partie": "Temps de demi-réaction",
            "enonce": r"Lire sur la figure le temps de demi-réaction $t_{1/2}$, en minutes.",
            "nature": "nombre",
            "reponses": ["5.8"],
            "placeholder": "un nombre",
            "tolerance": 0.3,
            "acceptees": ["5,8", "6"],
            "refusees": ["15", "0,45", "10", "3"],
            "explication": r"""Les produits sont incolores et la transformation est totale : à $t_{1/2}$, la concentration du colorant, donc l'absorbance, est divisée par deux. On cherche la date où $A = \dfrac{0{,}900}{2} = 0{,}450$.

::: resultat
$t_{1/2} \approx 5{,}8\ \mathrm{min}$.
:::

::: attention Erreur fréquente
Chercher la moitié de la durée de l'enregistrement ($15\ \mathrm{min}$) au lieu de la moitié de l'absorbance initiale.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Tester l'ordre 1",
            "partie": "Loi de vitesse d'ordre 1",
            "enonce": r"Remettre dans l'ordre la démarche qui teste une loi de vitesse d'ordre 1 à partir des mesures d'absorbance.",
            "etapes": [
                r"Calculer $\ln\left(\dfrac{A}{A_0}\right)$ pour chaque mesure, égal à $\ln\left(\dfrac{[\mathrm{E131}]}{[\mathrm{E131}]_0}\right)$",
                r"Tracer ces valeurs en fonction du temps",
                r"Vérifier que les points sont alignés sur une droite passant par l'origine",
                r"Lire le coefficient directeur de la droite, égal à $-k$",
                r"Calculer $t_{1/2} = \dfrac{\ln 2}{k}$ et le comparer à la lecture graphique",
            ],
            "explication": r"""Comme $A$ est proportionnelle à $[\mathrm{E131}]$, $\dfrac{A}{A_0} = \dfrac{[\mathrm{E131}]}{[\mathrm{E131}]_0}$. On calcule, on trace, on vérifie l'alignement avec l'origine (critère de l'ordre 1), puis on exploite la pente.

::: resultat
Calcul, tracé, alignement, coefficient directeur, $t_{1/2}$.
:::

::: attention Erreur fréquente
Lire $k$ sur des points non alignés : l'alignement doit être vérifié d'abord.
:::""",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Constante de vitesse",
            "partie": "Loi de vitesse d'ordre 1",
            "enonce": r"Un tableur donne $\ln\left(\dfrac{A}{A_0}\right) = 0$ ; $-0{,}24$ ; $-0{,}48$ ; $-0{,}72$ et $-0{,}96$ pour $t = 0$, $2$, $4$, $6$ et $8\ \mathrm{min}$. La constante de vitesse vaut :",
            "choix": [r"$0{,}12\ \mathrm{min^{-1}}$", r"$-0{,}12\ \mathrm{min^{-1}}$", r"$8{,}3\ \mathrm{min^{-1}}$", r"$0{,}24\ \mathrm{min^{-1}}$"],
            "bonne": 0,
            "explication": r"""Les points sont alignés avec l'origine : la loi est d'ordre 1. Le coefficient directeur vaut $\dfrac{-0{,}96 - 0}{8 - 0} = -0{,}12\ \mathrm{min^{-1}} = -k$.

::: resultat
$k = 0{,}12\ \mathrm{min^{-1}}$, et $t_{1/2} = \dfrac{\ln 2}{0{,}12} \approx 5{,}8\ \mathrm{min}$, comme sur la courbe.
:::

::: attention Erreur fréquente
Donner le coefficient directeur ($-0{,}12$) : $k$ est positive.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Programme Python",
            "partie": "Loi de vitesse d'ordre 1",
            "enonce": r"""On exécute le programme suivant. Qu'affiche-t-il ?

```python
from math import exp
k = 0.12      # min-1
A0 = 0.900
t = 0
A = A0
while A > A0 / 4:
    t = t + 1
    A = A0 * exp(-k * t)
print(t)
```""",
            "choix": [
                r"$12$ : la première minute entière où l'absorbance est au plus le quart de $A_0$",
                r"$6$ : le temps de demi-réaction",
                r"$11$ : la date où l'absorbance vaut exactement le quart de $A_0$",
                r"$24$ : quatre fois le temps de demi-réaction",
            ],
            "bonne": 0,
            "explication": r"""La boucle avance minute par minute tant que $A \gt \frac{A_0}{4}$. À $11\ \mathrm{min}$, $A = 0{,}900\,\mathrm{e}^{-1{,}32} \approx 0{,}240 \gt 0{,}225$ ; à $12\ \mathrm{min}$, $A \approx 0{,}213 \le 0{,}225$ : la boucle s'arrête.

::: resultat
Le programme affiche $12$. C'est cohérent avec $2\,t_{1/2} \approx 11{,}6\ \mathrm{min}$ : le quart est atteint après deux demi-réactions.
:::

::: attention Erreur fréquente
Penser que le quart est atteint à $4\,t_{1/2}$ : on divise par deux, puis encore par deux, donc deux fois $t_{1/2}$ suffisent.
:::""",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Facteurs cinétiques",
            "partie": "Facteurs cinétiques",
            "enonce": r"On refait l'expérience à $35\ ^\circ\mathrm{C}$, toutes choses égales par ailleurs : $t_{1/2} = 2{,}5\ \mathrm{min}$. Cocher les affirmations **vraies**.",
            "choix": [
                r"La température est un facteur cinétique de cette transformation.",
                r"À $35\ ^\circ\mathrm{C}$, la constante de vitesse vaut environ $0{,}28\ \mathrm{min^{-1}}$.",
                r"À $35\ ^\circ\mathrm{C}$, l'absorbance finale est plus faible qu'à $25\ ^\circ\mathrm{C}$.",
                r"Verser un prélèvement dans de l'eau glacée ralentirait fortement la transformation (trempe).",
                r"Les ions hypochlorite, en large excès, jouent le rôle de catalyseur.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""- Seule la température change, et $t_{1/2}$ passe de $5{,}8$ à $2{,}5\ \mathrm{min}$.
- $k = \dfrac{\ln 2}{2{,}5} \approx 0{,}28\ \mathrm{min^{-1}}$.
- Faux : l'état final est le même, $A \to 0$ (tout le colorant disparaît) ; il est seulement atteint plus vite.
- Basse température et dilution : deux facteurs cinétiques abaissés.
- Faux : les ions hypochlorite sont un **réactif**, consommé par la transformation.

::: resultat
Vraies : la température, $k \approx 0{,}28\ \mathrm{min^{-1}}$, et la trempe.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
