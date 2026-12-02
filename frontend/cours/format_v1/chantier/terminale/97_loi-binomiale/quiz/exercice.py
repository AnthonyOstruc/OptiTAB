# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Schéma de Bernoulli et loi binomiale » (notion 97) : stylos défectueux.

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Machines M1 (60 %, 3 % de défauts) et M2 (40 %, 8 %) : p = 0,05 ; lots de 20 stylos : X ~ B(20 ; 0,05).
Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : des stylos défectueux",
    "intro": "Une épreuve type bac en 8 questions : arbre et probabilités totales, loi binomiale, probabilités, seuil avec le logarithme.",
    "duree": 25,
    "parties": [
        "Schéma de Bernoulli et loi binomiale",
        "Espérance, variance et allure de la loi",
        "Probabilités cumulées et seuils",
        "Méthodes du bac",
    ],
    "contexte": r"""Une usine fabrique des stylos sur deux machines : $M_1$ produit $60\,\%$ des stylos, dont $3\,\%$ sont défectueux ; $M_2$ produit le reste, dont $8\,\%$ sont défectueux (arbre ci-dessous).

On prélève au hasard des lots de $20$ stylos ; la production est assez grande pour assimiler ce prélèvement à des tirages avec remise. $X$ est le nombre de stylos défectueux d'un lot.""",
    "contexte_figure": "ex_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Probabilités totales",
            "partie": "Méthodes du bac",
            "enonce": r"Calculer la probabilité $p$ qu'un stylo pris au hasard soit défectueux.",
            "nature": "nombre",
            "reponses": ["0.05"],
            "placeholder": "un nombre",
            "acceptees": ["0,05", "0.05", "0,018+0,032", "5/100"],
            "refusees": ["0,055", "0,11", "0,03", "0,08"],
            "explication": r"""Probabilités totales :

$$p = 0{,}6 \times 0{,}03 + 0{,}4 \times 0{,}08 = 0{,}018 + 0{,}032$$

::: resultat
$p = 0{,}05$ : $5\,\%$ des stylos sont défectueux.
:::

::: attention Erreur fréquente
Faire la moyenne simple $\frac{3 + 8}{2} = 5{,}5\,\%$ : les deux machines n'ont pas la même production.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Loi de X",
            "partie": "Schéma de Bernoulli et loi binomiale",
            "enonce": r"La variable $X$ suit la loi :",
            "choix": [r"$\mathcal{B}(20\,;0{,}05)$", r"$\mathcal{B}(0{,}05\,;20)$", r"$\mathcal{B}(20\,;0{,}03)$", r"$\mathcal{B}(20\,;0{,}08)$"],
            "bonne": 0,
            "explication": r"""On répète $20$ fois, de façon identique et indépendante (tirages assimilés à des tirages avec remise), l'épreuve « prélever un stylo », dont le succès « défectueux » a la probabilité $p = 0{,}05$. $X$ compte les succès.

::: resultat
$X \sim \mathcal{B}(20\,;0{,}05)$ : d'abord le nombre d'épreuves, puis la probabilité de succès.
:::

::: attention Erreur fréquente
Prendre la probabilité d'une seule machine : un stylo du lot peut venir de $M_1$ ou de $M_2$.
:::""",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Espérance",
            "partie": "Espérance, variance et allure de la loi",
            "enonce": r"Calculer $E(X)$.",
            "nature": "nombre",
            "reponses": ["1"],
            "placeholder": "un nombre",
            "acceptees": ["1", "20*0,05"],
            "refusees": ["0,05", "0,95", "20", "19"],
            "explication": r"""$E(X) = np = 20 \times 0{,}05$.

::: resultat
$E(X) = 1$ : en moyenne, un stylo défectueux par lot de $20$.
:::""",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Aucun défaut",
            "partie": "Probabilités cumulées et seuils",
            "enonce": r"Calculer la probabilité qu'un lot ne contienne **aucun** stylo défectueux (arrondie au millième).",
            "nature": "nombre",
            "reponses": ["0.358"],
            "placeholder": "un nombre",
            "tolerance": 0.0006,
            "acceptees": ["0,358", "0.358", "0,95^20"],
            "refusees": ["0,05", "0,642", "0,95", "0,377"],
            "explication": r"""$P(X = 0) = \binom{20}{0} \times 0{,}05^{0} \times 0{,}95^{20} = 0{,}95^{20}$.

::: resultat
$P(X = 0) \approx 0{,}358$
:::

::: attention Erreur fréquente
Calculer $0{,}05^{20}$ : c'est la probabilité que **tous** les stylos soient défectueux.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Au moins un défaut",
            "partie": "Probabilités cumulées et seuils",
            "enonce": r"La probabilité qu'un lot contienne au moins un stylo défectueux est environ $0{,}642$.",
            "reponse": True,
            "explication": r"""$P(X \ge 1) = 1 - P(X = 0) = 1 - 0{,}95^{20} \approx 1 - 0{,}358$.

::: resultat
Vrai : $P(X \ge 1) \approx 0{,}642$.
:::""",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Seuil sur la taille du lot",
            "partie": "Probabilités cumulées et seuils",
            "enonce": r"Quelle taille $n$ doit avoir un lot, au minimum, pour que la probabilité qu'il contienne au moins un stylo défectueux soit au moins $0{,}99$ ?",
            "nature": "nombre",
            "reponses": ["90"],
            "placeholder": "un entier",
            "acceptees": ["90"],
            "refusees": ["89", "20", "100", "99"],
            "explication": r"""On cherche le plus petit $n$ tel que $1 - 0{,}95^{n} \ge 0{,}99$, soit $0{,}95^{n} \le 0{,}01$ ; avec le logarithme, $n \ge \dfrac{\ln 0{,}01}{\ln 0{,}95} \approx 89{,}8$.

::: resultat
Il faut des lots d'au moins $90$ stylos.
:::

::: attention Erreur fréquente
Garder le sens « $\le$ » en divisant par $\ln 0{,}95 \lt 0$ : le sens de l'inégalité change.
:::""",
        },
        {
            "id": "x7",
            "type": "ordre",
            "niveau": "Approfondissement",
            "theme": "Résoudre l'inéquation",
            "partie": "Probabilités cumulées et seuils",
            "enonce": r"Remettre dans l'ordre la résolution de $1 - 0{,}95^{n} \ge 0{,}99$.",
            "etapes": [
                r"$1 - 0{,}95^{n} \ge 0{,}99 \iff 0{,}95^{n} \le 0{,}01$",
                r"$\iff n\ln 0{,}95 \le \ln 0{,}01$, car $\ln$ est strictement croissante.",
                r"$\iff n \ge \dfrac{\ln 0{,}01}{\ln 0{,}95}$, car $\ln 0{,}95 \lt 0$.",
                r"$\dfrac{\ln 0{,}01}{\ln 0{,}95} \approx 89{,}8$, donc $n \ge 90$.",
            ],
            "explication": r"""On isole la puissance, on applique $\ln$, puis on divise par un nombre **négatif** (le sens change), enfin on arrondit à l'entier supérieur.

Contrôle : $1 - 0{,}95^{89} \approx 0{,}9896$ et $1 - 0{,}95^{90} \approx 0{,}9901$.

::: resultat
$n \ge 90$
:::""",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Synthèse",
            "partie": "Méthodes du bac",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"$\sigma(X) = \sqrt{0{,}95} \approx 0{,}97$.",
                r"$P(X \le 1) = 0{,}95^{20} + 20 \times 0{,}05 \times 0{,}95^{19}$.",
                r"Un stylo défectueux a plus de chances de venir de $M_2$ que de $M_1$.",
                r"$P(X = 20) = 0{,}05$.",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""- $V(X) = 20 \times 0{,}05 \times 0{,}95 = 0{,}95$, donc $\sigma(X) = \sqrt{0{,}95}$.
- $P(X \le 1) = P(X = 0) + P(X = 1) = 0{,}95^{20} + \binom{20}{1} \times 0{,}05 \times 0{,}95^{19}$.
- $P_D(M_2) = \dfrac{0{,}032}{0{,}05} = 0{,}64 \gt 0{,}5$.
- $P(X = 20) = 0{,}05^{20}$, presque nul.

::: resultat
Vraies : $\sigma(X) = \sqrt{0{,}95}$, la formule de $P(X \le 1)$, et un stylo défectueux vient plutôt de $M_2$.
:::

::: attention Erreur fréquente
Confondre $P(M_2 \cap D) = 0{,}032$ et $P_D(M_2) = 0{,}64$ : sachant que le stylo est défectueux, on divise par $P(D)$.
:::""",
        },
    ],
}
