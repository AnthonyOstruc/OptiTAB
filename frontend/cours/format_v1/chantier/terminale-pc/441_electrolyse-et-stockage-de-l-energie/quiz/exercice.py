# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Électrolyse et stockage de l'énergie » (notion 441) : nickeler une pièce.

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Anode soluble en nickel, pièce d'acier à la cathode ; I = 0,80 A pendant 45 min ; M(Ni) = 58,7 g/mol ;
m = 0,657 g sans perte ; rendement faradique 92 % -> 0,604 g ; surface 25 cm², ρ = 8,9 g/cm³ -> 27 µm.
Vérifications : verif_quiz.py (le programme Python est exécuté).
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : nickeler une pièce d'acier",
    "intro": "Une épreuve type bac en 8 questions : montage, demi-équations, loi de Faraday, rendement faradique, épaisseur du dépôt et programme Python.",
    "duree": 25,
    "parties": [
        "Transformations spontanées et forcées",
        "L'électrolyseur",
        "Quantités de matière et quantité d'électricité",
        "Stocker et convertir l'énergie chimique",
    ],
    "contexte": r"""Pour protéger une pièce d'acier de la corrosion, on la recouvre de nickel par électrolyse. La pièce et une lame de nickel plongent dans une solution de sulfate de nickel(II) $(\ce{Ni^2+}, \ce{SO4^2-})$ et sont reliées à un générateur de tension continue (figure).

Le générateur débite $I = 0{,}80\ \mathrm{A}$ pendant $45\ \mathrm{min}$. La surface de la pièce vaut $S = 25\ \mathrm{cm^2}$.

Données : $M(\ce{Ni}) = 58{,}7\ \mathrm{g\cdot mol^{-1}}$ ; masse volumique du nickel $\rho = 8{,}9\ \mathrm{g\cdot cm^{-3}}$ ; $F = 96\,500\ \mathrm{C\cdot mol^{-1}}$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Branchement de la pièce",
            "partie": "L'électrolyseur",
            "enonce": r"Pour que du nickel se dépose sur la pièce, celle-ci doit être reliée :",
            "choix": [
                r"à la borne $-$ du générateur : c'est la cathode",
                r"à la borne $+$ du générateur : c'est l'anode",
                r"à la borne $+$ : c'est la cathode",
                r"à l'une ou l'autre borne, indifféremment",
            ],
            "bonne": 0,
            "explication": r"""Le dépôt de nickel est une réduction, $\ce{Ni^2+ + 2 e- -> Ni}$ : elle a lieu à la cathode, qui reçoit les électrons de la borne $-$.

::: resultat
À la borne $-$ : la pièce est la cathode.
:::

::: attention Erreur fréquente
Brancher la pièce sur la borne $+$ : elle serait oxydée et rongée au lieu d'être recouverte.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Transformation forcée",
            "partie": "Transformations spontanées et forcées",
            "enonce": r"Le nickelage est une transformation forcée.",
            "reponse": True,
            "explication": r"""Sans générateur, il ne se passe rien : c'est le courant imposé qui fait déposer le nickel. L'énergie électrique est convertie en énergie chimique.

::: resultat
Vrai.
:::""",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Réaction à l'anode",
            "partie": "L'électrolyseur",
            "enonce": r"Que se passe-t-il à la lame de nickel, reliée à la borne $+$ ?",
            "choix": [
                r"$\ce{Ni -> Ni^2+ + 2 e-}$ : la lame s'use",
                r"$\ce{Ni^2+ + 2 e- -> Ni}$ : la lame s'épaissit",
                r"$\ce{2 H2O -> O2 + 4 H+ + 4 e-}$ : des bulles de dioxygène se dégagent",
                r"rien, la lame sert seulement à fermer le circuit",
            ],
            "bonne": 0,
            "explication": r"""La lame est l'anode, siège d'une oxydation. Le nickel métallique y est oxydé : c'est une **anode soluble**, qui libère autant d'ions $\ce{Ni^2+}$ qu'il s'en dépose sur la pièce.

::: resultat
$\ce{Ni -> Ni^2+ + 2 e-}$ : la lame de nickel s'use.
:::

::: attention Erreur fréquente
Écrire une réduction à l'anode : l'anode est toujours le siège de l'**oxydation**.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Calcul de la masse déposée",
            "partie": "Quantités de matière et quantité d'électricité",
            "enonce": r"Remettre dans l'ordre le calcul de la masse de nickel déposée.",
            "etapes": [
                r"Calculer la charge $Q = I\,\Delta t$, avec $\Delta t$ en secondes",
                r"Calculer $n(\mathrm{e^-}) = \dfrac{Q}{F}$",
                r"Calculer $n(\ce{Ni}) = \dfrac{n(\mathrm{e^-})}{2}$",
                r"Calculer $m = n(\ce{Ni}) \times M(\ce{Ni})$",
            ],
            "explication": r"""On passe de l'intensité et de la durée à la charge, puis aux électrons, puis aux atomes de nickel (deux électrons par atome), puis à la masse.

::: resultat
Charge, électrons, nickel, masse.
:::

::: attention Erreur fréquente
Oublier de convertir $45\ \mathrm{min}$ en $2\,700\ \mathrm{s}$.
:::""",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Loi de Faraday",
            "partie": "Quantités de matière et quantité d'électricité",
            "enonce": r"Calculer la masse de nickel déposée, en grammes, si tous les électrons servent au dépôt.",
            "nature": "nombre",
            "reponses": ["0.657"],
            "placeholder": "un nombre",
            "tolerance": 0.005,
            "acceptees": ["0,657", "0,66", "0,8*2700/96500/2*58,7"],
            "refusees": ["1,31", "0,011", "0,022", "0,329"],
            "explication": r"""$Q = 0{,}80 \times 2\,700 = 2\,160\ \mathrm{C}$ ; $n(\mathrm{e^-}) = \dfrac{2\,160}{96\,500} \approx 2{,}24 \times 10^{-2}\ \mathrm{mol}$ ; $n(\ce{Ni}) \approx 1{,}12 \times 10^{-2}\ \mathrm{mol}$.

$$m = 1{,}12 \times 10^{-2} \times 58{,}7$$

::: resultat
$m \approx 0{,}66\ \mathrm{g}$.
:::

::: attention Erreur fréquente
Oublier de diviser par $2$ ($1{,}31\ \mathrm{g}$) : il faut deux électrons par atome de nickel.
:::""",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Épaisseur du dépôt",
            "partie": "Quantités de matière et quantité d'électricité",
            "enonce": r"Le rendement faradique vaut en réalité $92\ \%$. Calculer l'épaisseur du dépôt, supposé uniforme, en micromètres ($1\ \mathrm{cm} = 10^{4}\ \mu\mathrm{m}$).",
            "nature": "nombre",
            "reponses": ["27.2"],
            "placeholder": "un nombre",
            "tolerance": 0.5,
            "acceptees": ["27", "27,2"],
            "refusees": ["29,5", "0,0027", "2,7", "272"],
            "explication": r"""Masse réelle : $m = 0{,}92 \times 0{,}657 \approx 0{,}604\ \mathrm{g}$. Volume : $V = \dfrac{m}{\rho} \approx 6{,}79 \times 10^{-2}\ \mathrm{cm^3}$. Épaisseur :

$$e = \frac{V}{S} = \frac{6{,}79 \times 10^{-2}}{25}$$

::: resultat
$e \approx 2{,}7 \times 10^{-3}\ \mathrm{cm} \approx 27\ \mu\mathrm{m}$.
:::

::: attention Erreur fréquente
Oublier le rendement ($29{,}5\ \mu\mathrm{m}$) ou la conversion en micromètres.
:::""",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Programme Python",
            "partie": "Quantités de matière et quantité d'électricité",
            "enonce": r"""Qu'affiche le programme suivant ?

```python
F, M, I, rf = 96500, 58.7, 0.80, 0.92
def masse(t):
    n_e = I * t / F
    return rf * M * n_e / 2
print(round(masse(900), 3), round(masse(2700), 3))
```""",
            "choix": [r"`0.201 0.604`", r"`0.219 0.657`", r"`0.403 1.209`", r"`0.101 0.302`"],
            "bonne": 0,
            "explication": r"""`masse(t)` applique la loi de Faraday avec le rendement faradique $0{,}92$ et deux électrons par atome. En $900\ \mathrm{s}$ (un tiers de la durée), on dépose le tiers de $0{,}604\ \mathrm{g}$.

::: resultat
Le programme affiche `0.201 0.604` : la masse est proportionnelle à la durée.
:::

::: attention Erreur fréquente
Oublier le facteur `rf` ($0{,}657$ pour $2\,700\ \mathrm{s}$) ou la division par $2$.
:::""",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Bilan du nickelage",
            "partie": "Stocker et convertir l'énergie chimique",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"Avec l'anode en nickel, la concentration en ions $\ce{Ni^2+}$ de la solution reste à peu près constante.",
                r"Les électrons traversent la solution, de la lame de nickel vers la pièce.",
                r"Sous une tension de $2{,}5\ \mathrm{V}$, l'énergie électrique reçue en $45\ \mathrm{min}$ vaut environ $5{,}4\ \mathrm{kJ}$.",
                r"Un rendement faradique de $92\ \%$ signifie que $8\ \%$ des électrons servent à une autre réaction.",
                r"Le nickelage est une transformation spontanée.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""- Les ions $\ce{Ni^2+}$ formés à l'anode compensent ceux qui se déposent.
- Faux : dans la solution, ce sont les ions qui se déplacent.
- $E = U\,Q = 2{,}5 \times 2\,160 = 5\,400\ \mathrm{J}$.
- Par exemple la réduction de l'eau en dihydrogène à la cathode.
- Faux : elle est forcée par le générateur.

::: resultat
Vraies : la concentration constante, l'énergie de $5{,}4\ \mathrm{kJ}$, et le sens du rendement faradique.
:::""",
        },
    ],
}
