# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Équations différentielles » (notion 90) : un médicament en perfusion.

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Modèle : Q' = -0,25 Q + 5, Q(0) = 0 (Q en mg, t en heures) ; Q(t) = 20 - 20 e^(-0,25 t). Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : un médicament en perfusion",
    "intro": "Une épreuve type bac en 8 questions : modèle y' = ay + b, condition initiale, limite, seuil avec le logarithme et méthode d'Euler.",
    "duree": 25,
    "parties": [
        r"L'équation $y' = ay + b$",
        "Modéliser et changer de fonction",
        "Méthode d'Euler",
    ],
    "contexte": r"""Un patient reçoit un médicament par perfusion, au débit de $5$ mg par heure ; son organisme en élimine $25\,\%$ par heure. La quantité $Q(t)$ de médicament dans le sang, en mg, $t$ heures après le début de la perfusion, vérifie

$$Q' = -0{,}25\,Q + 5 \qquad \text{et} \qquad Q(0) = 0.$$""",
    "contexte_figure": "ex_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Solution constante",
            "partie": r"L'équation $y' = ay + b$",
            "enonce": r"La solution constante de l'équation $Q' = -0{,}25\,Q + 5$ est :",
            "choix": [r"$20$", r"$-20$", r"$5$", r"$1{,}25$"],
            "bonne": 0,
            "explication": r"""On résout $-0{,}25\,k + 5 = 0$ : $k = \dfrac{5}{0{,}25} = 20$.

::: resultat
La solution constante est $20$ : c'est la quantité pour laquelle l'apport ($5$ mg/h) compense exactement l'élimination ($0{,}25 \times 20 = 5$ mg/h).
:::

::: attention Erreur fréquente
Diviser dans le mauvais sens ou oublier le signe : $-\frac{b}{a} = -\frac{5}{-0{,}25} = 20$.
:::""",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Expression de Q",
            "partie": r"L'équation $y' = ay + b$",
            "enonce": r"Pour tout $t \ge 0$, $Q(t)$ est égal à :",
            "choix": [
                r"$20 - 20\,e^{-0{,}25t}$",
                r"$20\,e^{-0{,}25t}$",
                r"$20 + 20\,e^{-0{,}25t}$",
                r"$5 - 5\,e^{-0{,}25t}$",
            ],
            "bonne": 0,
            "explication": r"""Les solutions sont $Q(t) = Ce^{-0{,}25t} + 20$. La condition $Q(0) = C + 20 = 0$ donne $C = -20$.

::: resultat
$Q(t) = 20 - 20\,e^{-0{,}25t} = 20\left(1 - e^{-0{,}25t}\right)$
:::

::: attention Erreur fréquente
Oublier la solution constante et écrire $Q(t) = Ce^{-0{,}25t}$ : avec $Q(0) = 0$, on obtiendrait $Q = 0$ pour tout $t$.
:::""",
        },
        {
            "id": "x3",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Variations",
            "partie": "Modéliser et changer de fonction",
            "enonce": r"La quantité $Q$ est croissante sur $[0\,;+\infty[$.",
            "reponse": True,
            "explication": r"""$Q'(t) = -20 \times (-0{,}25)e^{-0{,}25t} = 5e^{-0{,}25t} \gt 0$.

::: resultat
Vrai : $Q$ est strictement croissante (la quantité de médicament augmente sans cesse).
:::""",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "État d'équilibre",
            "partie": "Modéliser et changer de fonction",
            "enonce": r"Déterminer $\lim\limits_{t \to +\infty} Q(t)$ (en mg).",
            "nature": "nombre",
            "reponses": ["20"],
            "placeholder": "un nombre",
            "acceptees": ["20", "20,0", "5/0,25"],
            "refusees": ["0", "5", "+infini", "25"],
            "explication": r"""$-0{,}25 \lt 0$, donc $e^{-0{,}25t} \to 0$ quand $t \to +\infty$.

::: resultat
$\lim\limits_{t \to +\infty} Q(t) = 20$ mg : la quantité se stabilise vers la solution constante (état d'équilibre).
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Valeur à 4 h",
            "partie": "Modéliser et changer de fonction",
            "enonce": r"Donner la valeur exacte de $Q(4)$.",
            "nature": "nombre",
            "reponses": ["20-20/e"],
            "placeholder": "valeur exacte",
            "acceptees": ["20-20/e", "20-20e^(-1)", "20(1-1/e)", "20*(1-exp(-1))"],
            "refusees": ["20", "20/e", "20-20e", "0", "15"],
            "explication": r"""$Q(4) = 20 - 20\,e^{-0{,}25 \times 4} = 20 - 20\,e^{-1}$.

::: resultat
$Q(4) = 20 - \dfrac{20}{e} \approx 12{,}6$ mg.
:::""",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Seuil d'efficacité",
            "partie": "Modéliser et changer de fonction",
            "enonce": r"Le médicament est efficace dès que $Q(t) \ge 15$. Donner la valeur exacte du premier instant $t_0$ où $Q(t_0) = 15$.",
            "nature": "nombre",
            "reponses": ["4ln(4)"],
            "placeholder": "valeur exacte",
            "acceptees": ["4ln(4)", "8ln(2)", "ln(256)", "-4ln(1/4)", "4*ln(4)"],
            "refusees": ["ln(4)/4", "4", "-4ln(4)", "ln(4)", "15"],
            "explication": r"""$$
\begin{aligned}
20 - 20\,e^{-0{,}25t} = 15 &\iff e^{-0{,}25t} = \frac{1}{4} \\
&\iff -0{,}25\,t = \ln\frac{1}{4} = -\ln 4 \\
&\iff t = 4\ln 4
\end{aligned}
$$

::: resultat
$t_0 = 4\ln 4 \approx 5{,}5$ heures.
:::

::: attention Erreur fréquente
Diviser par $0{,}25$ au lieu de multiplier par $4$ : $\dfrac{\ln 4}{0{,}25} = 4\ln 4$, pas $\dfrac{\ln 4}{4}$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "ordre",
            "niveau": "Approfondissement",
            "theme": "Résoudre l'inéquation",
            "partie": "Modéliser et changer de fonction",
            "enonce": r"Remettre dans l'ordre la résolution de $Q(t) \ge 15$.",
            "etapes": [
                r"$Q(t) \ge 15 \iff 20\,e^{-0{,}25t} \le 5$",
                r"$\iff e^{-0{,}25t} \le \dfrac{1}{4}$",
                r"$\iff -0{,}25\,t \le \ln\dfrac{1}{4}$, car $\ln$ est strictement croissante.",
                r"$\iff t \ge 4\ln 4$, en divisant par $-0{,}25 \lt 0$ : le sens change.",
                r"Le médicament est efficace à partir de $4\ln 4 \approx 5{,}5$ heures.",
            ],
            "explication": r"""On isole l'exponentielle, on applique $\ln$ (qui conserve l'ordre), puis on divise par un nombre **négatif**, ce qui change le sens.

::: resultat
$Q(t) \ge 15 \iff t \ge 4\ln 4$.
:::

::: attention Erreur fréquente
Garder « $\le$ » après la division par $-0{,}25$ : on conclurait que le médicament n'est efficace qu'au début, ce qui contredit la croissance de $Q$.
:::""",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Synthèse",
            "partie": "Méthode d'Euler",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"La méthode d'Euler de pas $h = 1$ donne $Q_1 = 5$.",
                r"Avec un débit de $10$ mg/h (au lieu de $5$), la quantité tendrait vers $40$ mg.",
                r"La quantité de médicament finit par dépasser $20$ mg.",
                r"$Q(t) \lt 20$ pour tout $t \ge 0$.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""- Euler : $Q_1 = Q_0 + h(-0{,}25\,Q_0 + 5) = 0 + 1 \times 5 = 5$.
- Avec $Q' = -0{,}25\,Q + 10$, la solution constante vaut $\dfrac{10}{0{,}25} = 40$.
- $Q(t) = 20 - 20e^{-0{,}25t}$ avec $20e^{-0{,}25t} \gt 0$ : donc $Q(t) \lt 20$ toujours, la limite $20$ n'est jamais atteinte.

::: resultat
Vraies : $Q_1 = 5$ par Euler, limite $40$ avec un débit double, et $Q(t) \lt 20$ pour tout $t$.
:::

::: attention Erreur fréquente
Penser que la limite est atteinte ou dépassée : $Q$ s'en approche en restant **en dessous**.
:::""",
        },
    ],
}
