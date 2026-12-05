# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Sujets type bac » (Terminale, notion 369).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 25 min.
Situation : un sujet de bac en quatre exercices (4, 4, 5 et 5 points, plus 2 points de maîtrise de la langue) ;
l'exercice 3 porte sur la suite u_0 = 8, u_{n+1} = 0,6 u_n + 2 (autre suite que l'exemple du cours, u_0 = 5 et
u_{n+1} = 0,5 u_n + 1). v_n = u_n - 5 est géométrique de raison 0,6 et v_0 = 3 ; u_n = 3 × 0,6^n + 5 → 5 ;
u_n ≤ 5,01 ⟺ 0,6^n ≤ 1/300 ⟺ n ≥ ln(1/300)/ln 0,6 ≈ 11,17 : n = 12.
Six parties du cours, dans l'ordre (P0, P1, P2, P3, P4, P5, P5, P5). Vérifications : verif_quiz.py.
"""
PARTIES = [
    "L’épreuve en bref",
    "Gérer ses 4 heures",
    "Lire le sujet",
    "Rédiger",
    "La calculatrice",
    "Les questions types et leurs méthodes",
]
_BREF, _TEMPS, _LIRE, _REDIGER, _CALC, _TYPES = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : un exercice de bac sur une suite",
    "intro": "Une épreuve en 8 questions sur un vrai exercice de bac : barème, temps, consignes, rédaction, calculatrice, suite auxiliaire et seuil.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Un sujet de bac comporte quatre exercices notés sur $4$, $4$, $5$ et $5$ points. Voici l’exercice 3, noté sur $5$ points.

On considère la suite $(u_n)$ définie par $u_0 = 8$ et, pour tout entier naturel $n$, $u_{n+1} = 0{,}6u_n + 2$.

1. Calculer $u_1$.
2. Montrer par récurrence que, pour tout entier naturel $n$, $u_n \geqslant 5$.
3. En déduire que la suite $(u_n)$ est décroissante.
4. On pose $v_n = u_n - 5$. Montrer que la suite $(v_n)$ est géométrique ; en déduire $u_n$ en fonction de $n$, puis la limite de $(u_n)$.
5. Déterminer le plus petit entier $n$ tel que $u_n \leqslant 5{,}01$.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le barème du sujet",
            "partie": _BREF,
            "enonce": r"Les quatre exercices du sujet totalisent $4 + 4 + 5 + 5 = 18$ points. Sur quoi portent les $2$ points restants de la note sur $20$ ?",
            "choix": [
                r"Sur la maîtrise de la langue : orthographe, syntaxe, vocabulaire et organisation du raisonnement.",
                r"Sur un exercice d’algorithmique proposé en bonus.",
                r"Sur la présentation de la calculatrice en mode examen.",
                r"Sur les exercices de l’option mathématiques expertes.",
            ],
            "bonne": 0,
            "explication": r"""1. **Le barème** : la note est sur $20$ ; les quatre exercices en donnent $18$ (figure).
2. **Les $2$ points restants** : depuis la session 2027, ils évaluent la maîtrise de la langue.
3. **Ce qui est noté** : l’orthographe, la syntaxe, le vocabulaire et l’organisation du raisonnement, sur toute la copie.

::: resultat
Sur la maîtrise de la langue : orthographe, syntaxe, vocabulaire et organisation du raisonnement.
:::

::: attention Erreur fréquente
Croire que seuls les calculs rapportent des points : des phrases complètes et des connecteurs (donc, or, d’après) comptent aussi dans la note.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le temps de l’exercice 3",
            "partie": _TEMPS,
            "enonce": r"Avec le repère d’environ $12$ minutes par point, prévoir à peu près une heure pour l’exercice 3 est raisonnable.",
            "reponse": True,
            "explication": r"""1. **Le repère** : environ $12$ minutes par point (figure).
2. **Le calcul** : l’exercice 3 est noté sur $5$ points, donc $5 \times 12 = 60$ minutes.
3. **La conclusion** : $60$ minutes, soit une heure : l’affirmation est vraie.

::: resultat
Vrai : $5 \times 12 = 60$ minutes, environ une heure.
:::

::: attention Erreur fréquente
Passer autant de temps sur chaque exercice sans regarder le barème : un exercice sur $5$ points mérite plus de temps qu’un exercice sur $4$ points.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "« En déduire »",
            "partie": _LIRE,
            "enonce": r"La question 3 commence par « En déduire que la suite $(u_n)$ est décroissante ». Qu’attend le correcteur ?",
            "choix": [
                r"Que l’on utilise le résultat de la question 2 : $u_n \geqslant 5$ pour tout $n$.",
                r"Que l’on calcule $u_1$, $u_2$ et $u_3$ et que l’on constate qu’ils diminuent.",
                r"Que l’on trace les premiers termes à la calculatrice.",
                r"Que l’on fasse une nouvelle récurrence, sans lien avec la question 2.",
            ],
            "bonne": 0,
            "explication": r"""1. **Le mot de la consigne** : « en déduire » impose d’utiliser le résultat qui précède (figure).
2. **Le résultat à utiliser** : la question 2 établit que $u_n \geqslant 5$ pour tout entier naturel $n$.
3. **La conclusion** : on étudie le signe de $u_{n+1} - u_n$ en s’appuyant sur $u_n \geqslant 5$ ; quelques termes calculés ne prouvent rien pour tous les $n$.

::: resultat
Que l’on utilise le résultat de la question 2 : $u_n \geqslant 5$ pour tout $n$.
:::

::: attention Erreur fréquente
Répondre sans utiliser la question précédente : même juste, la réponse perd des points, car la consigne « en déduire » n’est pas respectée.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Rédiger la question 3",
            "partie": _REDIGER,
            "enonce": r"Remettre dans l’ordre la rédaction de la question 3 (annoncer, calculer, conclure).",
            "etapes": [
                r"D’après la question 2, pour tout entier naturel $n$, $u_n \geqslant 5$.",
                r"Pour tout $n$, $u_{n+1} - u_n = 0{,}6u_n + 2 - u_n = -0{,}4u_n + 2$.",
                r"Or $u_n \geqslant 5$, donc $-0{,}4u_n \leqslant -2$, d’où $u_{n+1} - u_n \leqslant 0$.",
                r"Par conséquent, la suite $(u_n)$ est décroissante.",
            ],
            "explication": r"""1. **Annoncer** : on cite le résultat utilisé, « d’après la question 2, $u_n \geqslant 5$ » (figure).
2. **Calculer** : $u_{n+1} - u_n = -0{,}4u_n + 2$, une égalité par ligne ; puis, en multipliant $u_n \geqslant 5$ par $-0{,}4 \lt 0$, on obtient $-0{,}4u_n \leqslant -2$, donc $u_{n+1} - u_n \leqslant 0$.
3. **Conclure** : une phrase qui répond exactement à la question : la suite est décroissante.

::: resultat
Annonce (question 2), calcul de $u_{n+1} - u_n$, majoration $u_{n+1} - u_n \leqslant 0$, conclusion.
:::

::: attention Erreur fréquente
Garder le sens de l’inégalité en multipliant par $-0{,}4$ : multiplier par un nombre négatif change le sens, $u_n \geqslant 5$ donne $-0{,}4u_n \leqslant -2$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La limite à la calculatrice",
            "partie": _CALC,
            "enonce": r"Pour la limite de la question 4, un candidat écrit seulement : « D’après la calculatrice, $u_{50} \approx 5$, donc la suite tend vers $5$. » Que vaut cette réponse ?",
            "choix": [
                r"Elle ne prouve pas la limite : une table de valeurs contrôle, mais ne justifie rien.",
                r"Elle est complète, car la calculatrice est autorisée en mode examen.",
                r"Elle serait juste en calculant $u_{100}$, plus précis que $u_{50}$.",
                r"Elle serait juste en écrivant $u_{50} = 5$ au lieu de $u_{50} \approx 5$.",
            ],
            "bonne": 0,
            "explication": r"""1. **Ce que fait la calculatrice** : elle donne des valeurs approchées des termes ; elle sert à contrôler (figure).
2. **Ce qui manque** : aucun terme, même lointain, ne prouve la limite ; il faut un argument écrit (formule de $u_n$, théorème sur les suites).
3. **La conclusion** : la question 4 donne justement le moyen de le prouver, avec la suite $(v_n)$.

::: resultat
Elle ne prouve pas la limite : une table de valeurs contrôle, mais ne justifie rien.
:::

::: attention Erreur fréquente
Écrire une limite « par la calculatrice » : c’est l’un des pièges qui coûtent le plus de points.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "La suite auxiliaire",
            "partie": _TYPES,
            "enonce": r"Question 4 : on pose $v_n = u_n - 5$. Cocher toutes les affirmations justes.",
            "choix": [
                r"La suite $(v_n)$ est géométrique de raison $0{,}6$.",
                r"$v_0 = 8$.",
                r"Pour tout entier naturel $n$, $u_n = 3 \times 0{,}6^n + 5$.",
                r"La suite $(u_n)$ converge vers $5$, car $-1 \lt 0{,}6 \lt 1$.",
                r"La suite $(u_n)$ est croissante.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **La suite $(v_n)$** : $v_{n+1} = u_{n+1} - 5 = 0{,}6u_n - 3 = 0{,}6(u_n - 5) = 0{,}6v_n$ : $(v_n)$ est géométrique de raison $0{,}6$, de premier terme $v_0 = 8 - 5 = 3$, et non $8$.
2. **L’expression de $u_n$** : $v_n = 3 \times 0{,}6^n$, donc $u_n = v_n + 5 = 3 \times 0{,}6^n + 5$.
3. **La limite** : $-1 \lt 0{,}6 \lt 1$, donc $0{,}6^n \to 0$ et $u_n \to 5$ ; la suite décroît vers $5$ (question 3), elle n’est pas croissante (figure).

::: resultat
Vraies : $(v_n)$ géométrique de raison $0{,}6$ ; $u_n = 3 \times 0{,}6^n + 5$ ; $(u_n)$ converge vers $5$ car $-1 \lt 0{,}6 \lt 1$.
:::

::: attention Erreur fréquente
Prendre $v_0 = u_0$ : le premier terme de la suite auxiliaire est $v_0 = u_0 - 5 = 3$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Le seuil avec ln",
            "partie": _TYPES,
            "enonce": r"Question 5 : $u_n \leqslant 5{,}01$ équivaut à $0{,}6^n \leqslant \dfrac{1}{300}$. Quelle inégalité obtient-on ensuite ?",
            "choix": [
                r"$n \geqslant \dfrac{\ln\left(\frac{1}{300}\right)}{\ln 0{,}6}$",
                r"$n \leqslant \dfrac{\ln\left(\frac{1}{300}\right)}{\ln 0{,}6}$",
                r"$n \geqslant \dfrac{\ln 0{,}6}{\ln\left(\frac{1}{300}\right)}$",
                r"$n \geqslant \dfrac{\ln 0{,}01}{\ln 0{,}6}$",
            ],
            "bonne": 0,
            "explication": r"""1. **L’équivalence donnée** : $3 \times 0{,}6^n + 5 \leqslant 5{,}01 \iff 3 \times 0{,}6^n \leqslant 0{,}01 \iff 0{,}6^n \leqslant \dfrac{1}{300}$.
2. **Le logarithme** : $\ln$ est strictement croissante sur $]0\,;+\infty[$, donc $n\ln 0{,}6 \leqslant \ln\left(\frac{1}{300}\right)$.
3. **La division** : $\ln 0{,}6 \lt 0$ car $0{,}6 \lt 1$ ; en divisant par un nombre négatif, on change le sens de l’inégalité (figure).

::: resultat
$n \geqslant \dfrac{\ln\left(\frac{1}{300}\right)}{\ln 0{,}6}$
:::

::: attention Erreur fréquente
Diviser par $\ln 0{,}6$ sans changer le sens : on obtient $n \leqslant \dots$, ce qui donnerait les petits entiers, c’est-à-dire le contraire de la réponse.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Le plus petit entier",
            "partie": _TYPES,
            "enonce": r"Question 5 : quel est le plus petit entier naturel $n$ tel que $u_n \leqslant 5{,}01$ ?",
            "nature": "nombre",
            "reponses": ["12"],
            "placeholder": "entier n",
            "acceptees": ["12"],
            "refusees": ["11", "11,17", "11,2", "13"],
            "explication": r"""1. **La valeur du quotient** : $\dfrac{\ln\left(\frac{1}{300}\right)}{\ln 0{,}6} \approx 11{,}17$ (calculatrice).
2. **L’entier** : $n$ est entier et $n \geqslant 11{,}17$, donc le plus petit est $n = 12$.
3. **Le contrôle** : $u_{11} \approx 5{,}011 \gt 5{,}01$ et $u_{12} \approx 5{,}007 \leqslant 5{,}01$ (figure).

::: resultat
$n = 12$
:::

::: attention Erreur fréquente
Arrondir $11{,}17$ à $11$ : il faut l’entier immédiatement supérieur, car $n$ doit être au moins égal à $11{,}17$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
