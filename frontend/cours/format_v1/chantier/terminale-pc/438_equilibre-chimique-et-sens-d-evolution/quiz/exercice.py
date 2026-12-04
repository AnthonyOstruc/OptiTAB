# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Équilibre chimique et sens d'évolution » (notion 438) : l'acide propanoïque.

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
K = 1,3e-5, c = 5,0e-3 mol/L -> x = 2,49e-4 mol/L, pH = 3,60, τ = 0,050 ; ajout d'ions propanoate (1,0e-2 mol/L)
-> Q = 5,2e-4 > K : sens inverse. Vérifications : verif_quiz.py (le programme Python est exécuté).
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : l'acide propanoïque, un conservateur",
    "intro": "Une épreuve type bac en 8 questions : transformation non totale, quotient de réaction, composition à l'équilibre, programme Python et sens d'évolution.",
    "duree": 25,
    "parties": [
        "Transformations totales et non totales",
        "L'équilibre dynamique",
        "Quotient de réaction et constante d'équilibre",
        "Critère d'évolution spontanée",
    ],
    "contexte": r"""L'acide propanoïque $\ce{C2H5COOH}$ est un conservateur alimentaire (E280). On prépare une solution $S$ de concentration apportée $c = 5{,}0 \times 10^{-3}\ \mathrm{mol\cdot L^{-1}}$. L'acide réagit avec l'eau selon

$$\ce{C2H5COOH + H2O}$$
$$\ce{<=> C2H5COO- + H3O+}$$

de constante d'équilibre $K = 1{,}3 \times 10^{-5}$ à $25\ ^\circ\mathrm{C}$. On note $x$ l'avancement volumique à l'équilibre, en $\mathrm{mol\cdot L^{-1}}$.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Symbole ⇌",
            "partie": "Transformations totales et non totales",
            "enonce": r"L'équation est écrite avec le symbole $\rightleftharpoons$ parce que :",
            "choix": [
                r"la transformation est non totale : réactifs et produits coexistent dans l'état final",
                r"la transformation est totale",
                r"la transformation est lente",
                r"l'eau est le solvant",
            ],
            "bonne": 0,
            "explication": r"""Le symbole $\rightleftharpoons$ traduit deux réactions opposées simultanées : la transformation aboutit à un état d'équilibre où toutes les espèces sont présentes.

::: resultat
Transformation non totale.
:::

::: attention Erreur fréquente
Confondre « non totale » et « lente » : une transformation non totale peut atteindre très vite son équilibre.
:::""",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Équilibre dynamique",
            "partie": "L'équilibre dynamique",
            "enonce": r"Une fois l'équilibre atteint, la réaction de l'acide propanoïque avec l'eau s'arrête.",
            "reponse": False,
            "explication": r"""Les réactions directe et inverse continuent, à la même vitesse : la composition ne change plus, mais l'équilibre est dynamique.

::: resultat
Faux.
:::""",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Quotient de réaction",
            "partie": "Quotient de réaction et constante d'équilibre",
            "enonce": r"Le quotient de réaction s'écrit :",
            "choix": [
                r"$\dfrac{[\ce{C2H5COO-}]\,[\ce{H3O+}]}{[\ce{C2H5COOH}]}$",
                r"$\dfrac{[\ce{C2H5COO-}]\,[\ce{H3O+}]}{[\ce{C2H5COOH}]\,[\ce{H2O}]}$",
                r"$\dfrac{[\ce{C2H5COOH}]}{[\ce{C2H5COO-}]\,[\ce{H3O+}]}$",
                r"$[\ce{C2H5COO-}] + [\ce{H3O+}] - [\ce{C2H5COOH}]$",
            ],
            "bonne": 0,
            "explication": r"""Produits au numérateur, réactif au dénominateur ; l'eau, solvant, n'apparaît pas.

::: resultat
$Q_\mathrm{r} = \dfrac{[\ce{C2H5COO-}]\,[\ce{H3O+}]}{[\ce{C2H5COOH}]}$.
:::

::: attention Erreur fréquente
Écrire $[\ce{H2O}]$ : l'eau solvant ne figure pas dans $Q_\mathrm{r}$.
:::""",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Composition à l'équilibre",
            "partie": "Quotient de réaction et constante d'équilibre",
            "enonce": r"Remettre dans l'ordre la détermination de la composition de $S$ à l'équilibre.",
            "etapes": [
                r"Tableau d'avancement : $[\ce{C2H5COO-}] = [\ce{H3O+}] = x$ et $[\ce{C2H5COOH}] = c - x$",
                r"Écrire $Q_\mathrm{r,éq} = K$, soit $\dfrac{x^2}{c - x} = K$",
                r"Résoudre $x^2 + K\,x - K\,c = 0$",
                r"Garder la racine positive, inférieure à $c$",
                r"En déduire le pH et le taux d'avancement $\tau = \dfrac{x}{c}$",
            ],
            "explication": r"""On exprime les concentrations en fonction de $x$, on traduit l'équilibre par $Q_\mathrm{r} = K$, on résout, on garde la solution physique, puis on exploite.

::: resultat
Tableau, équation d'équilibre, résolution, choix de la racine, pH et $\tau$.
:::

::: attention Erreur fréquente
Garder la racine négative : une concentration est positive.
:::""",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "pH à l'équilibre",
            "partie": "Quotient de réaction et constante d'équilibre",
            "enonce": r"On trouve $x \approx 2{,}49 \times 10^{-4}\ \mathrm{mol\cdot L^{-1}}$. Calculer le pH de la solution $S$, avec deux décimales.",
            "nature": "nombre",
            "reponses": ["3.60"],
            "placeholder": "un nombre",
            "tolerance": 0.01,
            "acceptees": ["3,60", "3,6", "3,605"],
            "refusees": ["2,30", "-3,60", "4,89", "0,05"],
            "explication": r"""$[\ce{H3O+}]_\mathrm{éq} = x$, donc

$$\mathrm{pH} = -\log(2{,}49 \times 10^{-4})$$

::: resultat
$\mathrm{pH} \approx 3{,}60$, et $\tau = \dfrac{2{,}49 \times 10^{-4}}{5{,}0 \times 10^{-3}} \approx 0{,}050$ : $5\ \%$ seulement de l'acide a réagi.
:::

::: attention Erreur fréquente
Calculer le pH avec $c$ ($2{,}30$) comme si l'acide réagissait totalement.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Dichotomie en Python",
            "partie": "Quotient de réaction et constante d'équilibre",
            "enonce": r"""On résout l'équation d'équilibre par dichotomie. Qu'affiche le programme ?

```python
K, c = 1.3e-5, 5.0e-3
def f(x):
    return x**2 / (c - x) - K
a, b = 0, 0.999 * c
while b - a > 1e-9:
    m = (a + b) / 2
    if f(m) < 0:
        a = m
    else:
        b = m
print(f"{a:.2e}", round(a / c, 3))
```""",
            "choix": [r"`2.49e-04 0.05`", r"`5.00e-03 1.0`", r"`1.30e-05 0.003`", r"`2.49e-04 0.5`"],
            "bonne": 0,
            "explication": r"""$f$ est croissante et s'annule pour l'avancement à l'équilibre : à chaque tour, on garde la moitié de l'intervalle qui contient la solution. On obtient $x \approx 2{,}49 \times 10^{-4}$, puis $\dfrac{x}{c} \approx 0{,}0497$, arrondi à $0{,}05$.

::: resultat
Le programme affiche `2.49e-04 0.05` : avancement à l'équilibre et taux d'avancement.
:::

::: attention Erreur fréquente
Croire que $a$ finit égal à $c$ : la boucle s'arrête quand l'intervalle est assez petit autour de la **solution**.
:::""",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Quotient après un ajout",
            "partie": "Critère d'évolution spontanée",
            "enonce": r"À l'équilibre, on ajoute à $S$ du propanoate de sodium : juste après l'ajout, $[\ce{C2H5COO-}] = 1{,}0 \times 10^{-2}\ \mathrm{mol\cdot L^{-1}}$, et $[\ce{H3O+}]$, $[\ce{C2H5COOH}]$ n'ont pas changé. Calculer $Q_\mathrm{r,i}$ (réponse sous la forme 5,0*10^(-4)).",
            "nature": "nombre",
            "reponses": ["0.000523"],
            "placeholder": "ex. 5,0*10^(-4)",
            "tolerance": 1e-5,
            "acceptees": ["5,2*10^(-4)", "5,23*10^(-4)", "0,01*2,49*10^(-4)/(4,75*10^(-3))"],
            "refusees": ["1,3*10^(-5)", "2,49*10^(-4)", "1,0*10^(-2)", "5,2*10^(-6)"],
            "explication": r"""$[\ce{C2H5COOH}] = c - x \approx 4{,}75 \times 10^{-3}\ \mathrm{mol\cdot L^{-1}}$ :

$$Q_\mathrm{r,i} = \frac{1{,}0 \times 10^{-2} \times 2{,}49 \times 10^{-4}}{4{,}75 \times 10^{-3}}$$

::: resultat
$Q_\mathrm{r,i} \approx 5{,}2 \times 10^{-4} \gt K = 1{,}3 \times 10^{-5}$ : le système évolue dans le sens inverse.
:::

::: attention Erreur fréquente
Garder $[\ce{C2H5COO-}] = x$ : il faut utiliser la nouvelle concentration, juste après l'ajout.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Bilan des perturbations",
            "partie": "Critère d'évolution spontanée",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"Après l'ajout d'ions propanoate, le système évolue dans le sens inverse : le pH augmente.",
                r"Un ajout d'acide propanoïque ferait évoluer le système dans le sens direct.",
                r"L'ajout d'ions propanoate modifie la valeur de $K$.",
                r"Diluer la solution $S$ augmenterait le taux d'avancement final.",
                r"La réaction de l'acide propanoïque avec l'eau est quasi totale.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""- Sens inverse : les ions $\ce{H3O+}$ sont consommés, le pH augmente.
- Le dénominateur augmente : $Q_\mathrm{r} \lt K$, sens direct.
- Faux : $K$ ne dépend que de la température.
- Pour un acide faible, $\tau$ augmente quand on dilue.
- Faux : $\tau \approx 0{,}05$ et $K \lt 10^{-4}$.

::: resultat
Vraies : le sens inverse avec la hausse du pH, l'ajout d'acide, et l'effet de la dilution.
:::""",
        },
    ],
}
