# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Suites » (notion 81) : modèle d'abonnés, suite arithmético-géométrique.

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Autres nombres que les quiz 1 à 3 et que le cours. Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : les abonnés d'une plateforme",
    "intro": "Une épreuve type bac en 8 questions : suite arithmético-géométrique, suite auxiliaire, limite et seuil.",
    "duree": 25,
    "parties": ["Suite auxiliaire", "Suites géométriques", r"Suites monotones et suites $u_{n+1} = f(u_n)$"],
    "contexte": r"""Une plateforme compte $1\,200$ abonnés en janvier 2026. Chaque mois, $85\,\%$ des abonnés restent et $450$ nouveaux abonnés s'inscrivent.

On note $u_n$ le nombre d'abonnés $n$ mois après janvier 2026 : $u_0 = 1\,200$ et, pour tout entier naturel $n$,

$$u_{n+1} = 0{,}85\,u_n + 450.$$""",
    "contexte_figure": "ex_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Premier terme",
            "partie": "Suite auxiliaire",
            "enonce": r"Calculer $u_1$, le nombre d'abonnés en février 2026.",
            "nature": "nombre",
            "reponses": ["1470"],
            "placeholder": "un nombre",
            "acceptees": ["1470", "1 470", "0,85*1200+450"],
            "refusees": ["1650", "1020", "1200", "1590"],
            "explication": r"""On applique la relation avec $n = 0$ : on garde $85\,\%$ des abonnés, puis on ajoute les nouveaux.

$$u_1 = 0{,}85 \times 1\,200 + 450 = 1\,020 + 450$$

::: resultat
$u_1 = 1\,470$ abonnés.
:::

::: attention Erreur fréquente
Ajouter $450$ avant de multiplier par $0{,}85$ : l'ordre de l'énoncé compte.
:::""",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Nature de la suite",
            "partie": "Suites géométriques",
            "enonce": r"La suite $(u_n)$ est géométrique de raison $0{,}85$.",
            "reponse": False,
            "explication": r"""Une suite géométrique vérifie $u_{n+1} = q\,u_n$. Ici on ajoute $450$ à chaque étape : $u_1 = 1\,470$ alors que $0{,}85 \times 1\,200 = 1\,020$.

::: resultat
Faux : $(u_n)$ est arithmético-géométrique, elle n'est pas géométrique.
:::""",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Valeur d'équilibre",
            "partie": "Suite auxiliaire",
            "enonce": r"Déterminer le réel $\ell$ tel que $\ell = 0{,}85\,\ell + 450$.",
            "nature": "nombre",
            "reponses": ["3000"],
            "placeholder": "un nombre",
            "acceptees": ["3000", "3 000", "450/0,15"],
            "refusees": ["450", "529,4", "300", "2550"],
            "explication": r"""$$
\begin{aligned}
\ell = 0{,}85\,\ell + 450 &\iff 0{,}15\,\ell = 450 \\
&\iff \ell = \frac{450}{0{,}15}
\end{aligned}
$$

::: resultat
$\ell = 3\,000$
:::

::: attention Erreur fréquente
Diviser par $0{,}85$ au lieu de $1 - 0{,}85 = 0{,}15$.
:::""",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Suite auxiliaire",
            "partie": "Suite auxiliaire",
            "enonce": r"On pose $v_n = u_n - 3\,000$. Remettre dans l'ordre le calcul qui montre que $(v_n)$ est géométrique.",
            "etapes": [
                r"$v_{n+1} = u_{n+1} - 3\,000$",
                r"$v_{n+1} = 0{,}85\,u_n + 450 - 3\,000$",
                r"$v_{n+1} = 0{,}85\,u_n - 2\,550$",
                r"$v_{n+1} = 0{,}85\,(u_n - 3\,000) = 0{,}85\,v_n$",
            ],
            "explication": r"""On part de la définition de $v_{n+1}$, on remplace $u_{n+1}$ par sa relation, puis on **factorise par $0{,}85$** : $0{,}85 \times 3\,000 = 2\,550$.

::: resultat
$v_{n+1} = 0{,}85\,v_n$ : $(v_n)$ est géométrique de raison $0{,}85$, de premier terme $v_0 = 1\,200 - 3\,000 = -1\,800$.
:::""",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Expression de uₙ",
            "partie": "Suite auxiliaire",
            "enonce": r"Pour tout entier naturel $n$, $u_n$ est égal à :",
            "choix": [
                r"$3\,000 - 1\,800 \times 0{,}85^{n}$",
                r"$1\,200 \times 0{,}85^{n}$",
                r"$3\,000 + 1\,800 \times 0{,}85^{n}$",
                r"$3\,000 - 1\,200 \times 0{,}85^{n}$",
            ],
            "bonne": 0,
            "explication": r"""$v_n = v_0 \times 0{,}85^{n} = -1\,800 \times 0{,}85^{n}$, puis $u_n = v_n + 3\,000$.

Contrôle : $u_0 = 3\,000 - 1\,800 = 1\,200$ et $u_1 = 3\,000 - 1\,530 = 1\,470$.

::: resultat
$u_n = 3\,000 - 1\,800 \times 0{,}85^{n}$
:::

::: attention Erreur fréquente
Prendre $u_0 = 1\,200$ comme premier terme de $(v_n)$ : c'est $v_0 = u_0 - 3\,000 = -1\,800$.
:::""",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Limite",
            "partie": "Suites géométriques",
            "enonce": r"Déterminer la limite de la suite $(u_n)$.",
            "nature": "nombre",
            "reponses": ["3000"],
            "placeholder": "un nombre",
            "acceptees": ["3000", "3 000"],
            "refusees": ["1200", "1800", "0", "4800"],
            "explication": r"""Comme $-1 \lt 0{,}85 \lt 1$, $\lim\limits_{n \to +\infty} 0{,}85^{n} = 0$, donc $\lim\limits_{n \to +\infty} 1\,800 \times 0{,}85^{n} = 0$.

::: resultat
$\lim\limits_{n \to +\infty} u_n = 3\,000$ : à long terme, la plateforme se rapproche de $3\,000$ abonnés.
:::""",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Seuil",
            "partie": "Suites géométriques",
            "enonce": r"À partir de quel rang $n$ le nombre d'abonnés dépasse-t-il $2\,900$ ? (On admet que $0{,}85^{17} \approx 0{,}063$ et $0{,}85^{18} \approx 0{,}054$.)",
            "nature": "nombre",
            "reponses": ["18"],
            "placeholder": "un entier",
            "acceptees": ["18"],
            "refusees": ["17", "19", "100", "6"],
            "explication": r"""$$
\begin{aligned}
u_n \gt 2\,900 &\iff 3\,000 - 1\,800 \times 0{,}85^{n} \gt 2\,900 \\
&\iff 1\,800 \times 0{,}85^{n} \lt 100 \\
&\iff 0{,}85^{n} \lt \frac{1}{18} \approx 0{,}0556
\end{aligned}
$$

$0{,}85^{17} \approx 0{,}063$ est encore trop grand ; $0{,}85^{18} \approx 0{,}054$ convient.

::: resultat
À partir de $n = 18$, soit en juillet 2027.
:::

::: attention Erreur fréquente
Garder le sens de l'inégalité en isolant $0{,}85^{n}$ : diviser par $-1\,800$ (négatif) **change le sens**.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Comportement",
            "partie": r"Suites monotones et suites $u_{n+1} = f(u_n)$",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"La suite $(u_n)$ est croissante.",
                r"La suite $(u_n)$ est majorée par $3\,000$.",
                r"Le nombre d'abonnés finira par dépasser $3\,000$.",
                r"La suite $(u_n)$ converge vers $1\,200$.",
            ],
            "bonnes": [0, 1],
            "explication": r"""$u_n = 3\,000 - 1\,800 \times 0{,}85^{n}$ : la quantité retirée, $1\,800 \times 0{,}85^{n}$, est positive et diminue.

- Croissante : on retire de moins en moins à $3\,000$.
- Majorée par $3\,000$ : on retire toujours une quantité strictement positive, donc $u_n \lt 3\,000$, et $3\,000$ n'est jamais dépassé.
- La limite est $3\,000$, pas $1\,200$ (le premier terme).

::: resultat
Vraies : $(u_n)$ est croissante et majorée par $3\,000$.
:::""",
        },
    ],
}
