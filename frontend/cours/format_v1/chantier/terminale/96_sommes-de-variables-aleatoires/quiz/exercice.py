# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Sommes de variables aléatoires » (notion 96) : une assurance.

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Coût C = 1000 € (p = 0,1) ou 0 ; prime 120 € ; gain G = 120 - C ; 900 contrats indépendants. Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : une compagnie d'assurance",
    "intro": "Une épreuve type bac en 8 questions : espérance, variance, transformation affine, moyenne et somme d'un échantillon, taille d'échantillon.",
    "duree": 25,
    "parties": [
        "Espérance et variance d'une somme",
        "Échantillons",
        "Méthodes du bac",
    ],
    "contexte": r"""Une compagnie assure des téléphones. Pour un contrat, le coût $C$ d'un sinistre sur une année vaut $1\,000$ euros avec la probabilité $0{,}1$ et $0$ euro sinon.

Chaque client paie une prime de $120$ euros ; le gain de la compagnie sur un contrat est $G = 120 - C$. La compagnie gère $900$ contrats indépendants, de gains $G_1, \ldots, G_{900}$ ; on note $T$ le gain total et $M = \dfrac{T}{900}$ le gain moyen par contrat.""",
    "questions": [
        {
            "id": "x1",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Espérance du coût",
            "partie": "Espérance et variance d'une somme",
            "enonce": r"Calculer $E(C)$, en euros.",
            "nature": "nombre",
            "reponses": ["100"],
            "placeholder": "un nombre",
            "acceptees": ["100", "1000*0,1"],
            "refusees": ["1000", "0,1", "900", "10"],
            "explication": r"""$E(C) = 1\,000 \times 0{,}1 + 0 \times 0{,}9$.

::: resultat
$E(C) = 100$ euros : en moyenne, un contrat coûte $100$ euros par an.
:::""",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Variance du coût",
            "partie": "Espérance et variance d'une somme",
            "enonce": r"La variance $V(C)$ est égale à :",
            "choix": [r"$90\,000$", r"$100$", r"$9\,000$", r"$900$"],
            "bonne": 0,
            "explication": r"""$$
\begin{aligned}
V(C) &= 0{,}1 \times (1\,000 - 100)^{2} + 0{,}9 \times (0 - 100)^{2} \\
&= 81\,000 + 9\,000 = 90\,000
\end{aligned}
$$

(C'est aussi $1\,000^{2} \times 0{,}1 \times 0{,}9$, car $C = 1\,000 \times B$ avec $B$ de Bernoulli.)

::: resultat
$V(C) = 90\,000$, donc $\sigma(C) = 300$ euros.
:::

::: attention Erreur fréquente
Oublier de mettre l'écart à la moyenne **au carré**.
:::""",
        },
        {
            "id": "x3",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Transformation affine",
            "partie": "Espérance et variance d'une somme",
            "enonce": r"Le gain $G = 120 - C$ d'un contrat a pour écart type $300$ euros.",
            "reponse": True,
            "explication": r"""$G = -C + 120$ : $\sigma(aX + b) = |a|\,\sigma(X)$ avec $a = -1$, donc $\sigma(G) = \sigma(C)$.

::: resultat
Vrai : $\sigma(G) = 300$ euros (la prime décale le gain sans changer sa dispersion).
:::

::: attention Erreur fréquente
Écrire $\sigma(G) = 120 - 300$ : la constante n'agit pas sur l'écart type, et un écart type n'est jamais négatif.
:::""",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Gain moyen d'un contrat",
            "partie": "Espérance et variance d'une somme",
            "enonce": r"Calculer $E(G)$, en euros.",
            "nature": "nombre",
            "reponses": ["20"],
            "placeholder": "un nombre",
            "acceptees": ["20", "120-100"],
            "refusees": ["120", "-880", "100", "220"],
            "explication": r"""Linéarité : $E(G) = 120 - E(C) = 120 - 100$.

::: resultat
$E(G) = 20$ euros par contrat.
:::""",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Gain moyen sur 900 contrats",
            "partie": "Échantillons",
            "enonce": r"Remettre dans l'ordre le calcul de l'écart type du gain moyen $M$ sur les $900$ contrats.",
            "etapes": [
                r"$M = \dfrac{G_1 + \cdots + G_{900}}{900}$, avec des $G_i$ indépendants de même loi que $G$.",
                r"Par linéarité, $E(M) = E(G) = 20$ ; par indépendance, $V(M) = \dfrac{V(G)}{900}$.",
                r"$V(M) = \dfrac{90\,000}{900} = 100$.",
                r"$\sigma(M) = \sqrt{100} = 10$ euros.",
            ],
            "explication": r"""$M$ est la moyenne d'un échantillon de taille $900$ : $E(M) = E(G)$ et $\sigma(M) = \dfrac{\sigma(G)}{\sqrt{900}} = \dfrac{300}{30}$.

::: resultat
$E(M) = 20$ euros et $\sigma(M) = 10$ euros : le gain moyen par contrat est beaucoup moins dispersé que le gain d'un seul contrat.
:::""",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Écart type du gain total",
            "partie": "Échantillons",
            "enonce": r"Calculer l'écart type du gain total $T$, en euros.",
            "nature": "nombre",
            "reponses": ["9000"],
            "placeholder": "un nombre",
            "acceptees": ["9000", "30*300", "9 000"],
            "refusees": ["270000", "300", "10", "81000000"],
            "explication": r"""Les contrats sont indépendants : $V(T) = 900 \times V(G) = 900 \times 90\,000$, donc

$$\sigma(T) = \sqrt{900} \times \sigma(G) = 30 \times 300$$

::: resultat
$\sigma(T) = 9\,000$ euros (pour une espérance $E(T) = 900 \times 20 = 18\,000$ euros).
:::

::: attention Erreur fréquente
Multiplier l'écart type par $900$ ($270\,000$) : ce sont les **variances** qui s'additionnent.
:::""",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Taille de l'échantillon",
            "partie": "Échantillons",
            "enonce": r"Combien de contrats faut-il au minimum pour que l'écart type du gain moyen par contrat soit au plus de $5$ euros ?",
            "choix": [r"$3\,600$", r"$1\,800$", r"$60$", r"$900$"],
            "bonne": 0,
            "explication": r"""$$
\begin{aligned}
\frac{300}{\sqrt{n}} \le 5 &\iff \sqrt{n} \ge 60 \\
&\iff n \ge 3\,600
\end{aligned}
$$

::: resultat
Il faut au moins $3\,600$ contrats : pour diviser l'écart type par $2$, il faut $4$ fois plus de contrats.
:::

::: attention Erreur fréquente
Doubler le nombre de contrats ($1\,800$) : l'écart type ne diminue qu'avec $\sqrt{n}$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Mutualisation des risques",
            "partie": "Méthodes du bac",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"$E(T) = 18\,000$ euros.",
                r"Sur un seul contrat, la compagnie peut perdre $880$ euros.",
                r"$\sigma(T) = 900\,\sigma(G)$.",
                r"Plus le nombre de contrats est grand, plus le gain moyen par contrat est concentré autour de $20$ euros.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""- $E(T) = 900 \times E(G) = 18\,000$.
- Si un sinistre a lieu : $G = 120 - 1\,000 = -880$.
- $\sigma(T) = \sqrt{900}\,\sigma(G) = 30\,\sigma(G)$.
- $\sigma(M_n) = \frac{300}{\sqrt{n}}$ diminue quand $n$ augmente : c'est la **mutualisation des risques**.

::: resultat
Vraies : $E(T) = 18\,000$, la perte possible de $880$ euros, et la concentration du gain moyen.
:::

::: attention Erreur fréquente
Croire que l'assurance gagne à coup sûr sur chaque contrat : c'est seulement **en moyenne**, sur beaucoup de contrats, que le gain devient presque certain.
:::""",
        },
    ],
}
