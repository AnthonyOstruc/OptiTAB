# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Arithmétique dans l'ensemble des entiers relatifs » (MPSI, 464).
Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Le couple (29, 12) : primalité de 29, division euclidienne, algorithme d'Euclide étendu (relation de Bézout
5 × 29 − 12 × 12 = 1), solutions de 29x + 12y = 1, inverse de 12 modulo 29, petit théorème de Fermat, grande
puissance 12^2027 et congruence 12x ≡ 5 [29].
Données différentes du cours et des exercices. Tous les nombres sont recalculés par verif_quiz.py.
"""
PARTIES = [
    "Divisibilité et division euclidienne",
    "PGCD et algorithme d’Euclide",
    "Entiers premiers entre eux",
    "Nombres premiers",
    "Congruences",
]
_I, _II, _III, _IV, _V = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : l'inverse de 12 modulo 29",
    "intro": "Une épreuve en 8 questions : un test de primalité, une division euclidienne, l'algorithme d'Euclide étendu, une équation diophantienne, un inverse modulaire, le petit théorème de Fermat et une congruence à résoudre.",
    "duree": 25,
    "parties": [_I, _II, _III, _IV, _V],
    "contexte": r"""On considère les entiers $p = 29$ et $a = 12$.
Le but de l'épreuve est de résoudre la congruence $12x \equiv 5\ [29]$ et de calculer le reste de grandes puissances de $12$ dans la division par $29$.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Tester la primalité",
            "partie": _IV,
            "enonce": r"Pour démontrer que $29$ est premier, on cherche un diviseur premier $d$ de $29$ tel que $d^2 \le 29$. Quels nombres premiers faut-il tester ?",
            "choix": [r"$2$, $3$ et $5$", r"$2$, $3$, $5$ et $7$", r"$2$, $3$, $5$, $7$, $11$ et $13$", r"$3$ et $5$ seulement"],
            "bonne": 0,
            "explication": r"""1. **Le principe** : si $n \ge 2$ n'est pas premier, son plus petit diviseur $d \ge 2$ est premier et vérifie $d^2 \le n$ ; il suffit donc de tester les nombres premiers dont le carré est au plus $n$.
2. **La liste** : $2^2 = 4$, $3^2 = 9$ et $5^2 = 25$ sont au plus $29$, mais $7^2 = 49 \gt 29$ : on teste $2$, $3$ et $5$ (figure).
3. **Le test** : $29$ est impair, $2 + 9 = 11$ n'est pas multiple de $3$, et $29$ ne se termine ni par $0$ ni par $5$ : aucun ne divise $29$, qui est donc premier.

::: resultat
On teste $2$, $3$ et $5$ : aucun ne divise $29$, donc $29$ est premier.
:::

::: attention Erreur fréquente
Tester tous les entiers jusqu'à $28$, ou jusqu'à $\frac{29}{2}$ : c'est juste mais inutilement long ; la borne est $\sqrt{29} \approx 5{,}4$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Division euclidienne",
            "partie": _I,
            "enonce": r"Dans la division euclidienne de $29$ par $12$, le quotient vaut $2$ et le reste vaut $5$.",
            "reponse": True,
            "explication": r"""1. **Encadrer par des multiples de $12$** : $24 = 12 \times 2 \le 29 \lt 12 \times 3 = 36$, donc le quotient est $q = 2$.
2. **Le reste** : $r = 29 - 24 = 5$, et l'on a bien $0 \le 5 \lt 12$ (figure).
3. **Écrire l'égalité** : $29 = 12 \times 2 + 5$ ; c'est l'étape qui ouvre l'algorithme d'Euclide appliqué à $29$ et $12$.

::: resultat
Vrai : $29 = 12 \times 2 + 5$, avec $0 \le 5 \lt 12$.
:::

::: attention Erreur fréquente
Oublier la condition $0 \le r \lt b$ : l'égalité $29 = 12 \times 3 - 7$ est vraie, mais ce n'est **pas** la division euclidienne, car $-7 \lt 0$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Relation de Bézout",
            "partie": _II,
            "enonce": r"L'algorithme d'Euclide étendu fournit des entiers $u$ et $v$ tels que $29u + 12v = 1$, avec $u = 5$. Que vaut $v$ ?",
            "nature": "nombre",
            "reponses": ["-12"],
            "acceptees": ["-12"],
            "refusees": ["12", "-5", "17", "1"],
            "tolerance": 0,
            "placeholder": "v",
            "explication": r"""1. **Isoler $v$** : $12v = 1 - 29 \times 5 = 1 - 145 = -144$.
2. **Diviser** : $v = \dfrac{-144}{12} = -12$ ; la division tombe juste, ce qui confirme $u = 5$.
3. **Vérifier** : $29 \times 5 + 12 \times (-12) = 145 - 144 = 1$ ; le tableau de l'algorithme étendu donne les mêmes coefficients (figure).

::: resultat
$v = -12$ : $5 \times 29 - 12 \times 12 = 1$.
:::

::: attention Erreur fréquente
Perdre le signe : un des deux coefficients de Bézout est négatif dès que $a$ et $b$ sont positifs ; $v = 12$ donnerait $145 + 144 = 289 \ne 1$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Algorithme d'Euclide étendu",
            "partie": _II,
            "enonce": r"Remettre dans l'ordre les étapes qui conduisent à la relation $5 \times 29 - 12 \times 12 = 1$.",
            "etapes": [
                r"Division : $29 = 2 \times 12 + 5.$",
                r"Division : $12 = 2 \times 5 + 2.$",
                r"Division : $5 = 2 \times 2 + 1$ ; le dernier reste non nul est $1.$",
                r"Remontée : $1 = 5 - 2 \times 2 = 5 \times 5 - 2 \times 12.$",
                r"Remontée : $1 = 5 \times (29 - 2 \times 12) - 2 \times 12 = 5 \times 29 - 12 \times 12.$",
            ],
            "explication": r"""1. **Descendre** : on divise $29$ par $12$, puis $12$ par le reste $5$, puis $5$ par le reste $2$ ; le dernier reste non nul, $1$, est le PGCD : $29 \wedge 12 = 1$.
2. **Remonter** : on écrit $1$ à l'aide de la dernière division, puis on remplace $2$ par $12 - 2 \times 5$, puis $5$ par $29 - 2 \times 12$ (figure).
3. **Regrouper** : à chaque remplacement, on regroupe selon les deux nombres de l'étape précédente, jusqu'à n'avoir plus que $29$ et $12$.

::: resultat
$29 = 2 \times 12 + 5$, $12 = 2 \times 5 + 2$, $5 = 2 \times 2 + 1$, puis $1 = 5 \times 5 - 2 \times 12 = 5 \times 29 - 12 \times 12$.
:::

::: attention Erreur fréquente
Développer complètement à chaque remontée : on perd la trace de $29$ et de $12$. On garde les restes comme « inconnues » et l'on ne regroupe que selon les deux nombres de l'étape.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Conséquences de la relation de Bézout",
            "partie": _III,
            "enonce": r"Associer chaque objet à sa valeur.",
            "gauche": [
                r"$29 \wedge 12$",
                r"$29 \vee 12$",
                r"les couples $(x, y) \in \mathbb{Z}^2$ tels que $29x + 12y = 1$",
                r"les entiers $y$ tels que $12y \equiv 1\ [29]$",
            ],
            "droite": [
                r"$1$",
                r"$348$",
                r"$(5 + 12k,\ -12 - 29k)$, $k \in \mathbb{Z}$",
                r"$y = 17 + 29k$, $k \in \mathbb{Z}$",
            ],
            "explication": r"""1. **PGCD et PPCM** : la relation $5 \times 29 - 12 \times 12 = 1$ montre que $29 \wedge 12 = 1$ (Bézout) ; donc $29 \vee 12 = 29 \times 12 = 348$.
2. **L'équation** : si $29x + 12y = 1$, en retranchant $29 \times 5 + 12 \times (-12) = 1$, on obtient $29(x - 5) = 12(-12 - y)$ ; $29$ est premier avec $12$, donc divise $-12 - y$ (lemme de Gauss) : $y = -12 - 29k$, puis $x = 5 + 12k$ (figure).
3. **L'inverse** : $12 \times (-12) = 1 - 5 \times 29 \equiv 1\ [29]$, donc $-12$, c'est-à-dire $17$, est un inverse de $12$ modulo $29$ ; tous les inverses sont les $17 + 29k$.

::: resultat
$29 \wedge 12 = 1$ ; $29 \vee 12 = 348$ ; $(x, y) = (5 + 12k,\ -12 - 29k)$ ; $y = 17 + 29k$.
:::

::: attention Erreur fréquente
Écrire les solutions $(5 + k,\ -12 - k)$ : les pas $12$ et $29$ viennent du lemme de Gauss ; on contrôle en reportant dans $29x + 12y$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Une grande puissance",
            "partie": _V,
            "enonce": r"Quel est le reste de la division euclidienne de $12^{2027}$ par $29$ ?",
            "nature": "nombre",
            "reponses": ["17"],
            "acceptees": ["17"],
            "refusees": ["12", "1", "28", "-12"],
            "tolerance": 0,
            "placeholder": "reste",
            "explication": r"""1. **Fermat** : $29$ est premier et ne divise pas $12$, donc $12^{28} \equiv 1\ [29]$ ; on réduit l'exposant modulo $28$ : $2027 = 28 \times 72 + 11$, donc $12^{2027} \equiv 12^{11}\ [29]$.
2. **Un raccourci** : $12^2 = 144 = 4 \times 29 + 28$, donc $12^2 \equiv -1\ [29]$, et $12^{11} = \left(12^2\right)^5 \times 12 \equiv (-1)^5 \times 12 = -12\ [29]$ (figure).
3. **Le reste** : $-12 \equiv -12 + 29 = 17\ [29]$, et $0 \le 17 \lt 29$.

::: resultat
Le reste est $17$ : $12^{2027} \equiv 17\ [29]$.
:::

::: attention Erreur fréquente
Répondre $-12$ : c'est un entier congru, pas le reste ; le reste est toujours entre $0$ et $28$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Petit théorème de Fermat",
            "partie": _V,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"$12^{28} \equiv 1\ [29]$.",
                r"$12^2 \equiv -1\ [29]$.",
                r"$12$ est son propre inverse modulo $29$.",
                r"Pour tout entier $n$, $n^{29} \equiv n\ [29]$.",
                r"$12^{14} \equiv 1\ [29]$.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Fermat** : $29$ est premier et $29 \nmid 12$, donc $12^{28} \equiv 1\ [29]$ (vrai) ; la forme $n^{29} \equiv n\ [29]$ vaut pour **tout** entier $n$, même multiple de $29$ (vrai).
2. **Le calcul** : $12^2 = 144 = 145 - 1 \equiv -1\ [29]$ (vrai) ; donc $12 \times 12 \not\equiv 1$ : $12$ n'est pas son propre inverse (faux), c'est $17$.
3. **Les puissances** : $12^4 \equiv 1$ et $12^{14} = \left(12^4\right)^3 \times 12^2 \equiv -1\ [29]$ (faux) : les puissances de $12$ tournent sur un cycle de longueur $4$, qui divise $28$ (figure).

::: resultat
Justes : $12^{28} \equiv 1\ [29]$ ; $12^2 \equiv -1\ [29]$ ; $n^{29} \equiv n\ [29]$ pour tout entier $n$.
:::

::: attention Erreur fréquente
Croire que $p - 1 = 28$ est le **plus petit** exposant $k \ge 1$ tel que $12^k \equiv 1$ : Fermat donne un exposant qui convient, pas forcément le plus petit ; ici c'est $4$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Résoudre une congruence",
            "partie": _V,
            "enonce": r"Quelles sont les solutions entières de $12x \equiv 5\ [29]$ ?",
            "choix": [
                r"Les entiers $x \equiv 27\ [29]$.",
                r"Les entiers $x \equiv 17\ [29]$.",
                r"Les entiers $x \equiv 5\ [29]$.",
                r"Il n'y en a pas, car $12$ ne divise pas $5$.",
            ],
            "bonne": 0,
            "explication": r"""1. **Multiplier par l'inverse** : $17 \times 12 \equiv 1\ [29]$ ; si $12x \equiv 5$, alors $x \equiv 17 \times 12x \equiv 17 \times 5 = 85\ [29]$.
2. **Réduire** : $85 = 2 \times 29 + 27$, donc $x \equiv 27\ [29]$ ; réciproquement, $12 \times 27 = 324 = 11 \times 29 + 5$ : ces entiers conviennent (figure).
3. **L'équivalence** : multiplier par $17$ puis par $12$ ramène à la congruence de départ, car $12 \times 17 \equiv 1$ : les solutions sont exactement les $27 + 29k$.

::: resultat
Les solutions sont les entiers $x \equiv 27\ [29]$, c'est-à-dire $x = 27 + 29k$, $k \in \mathbb{Z}$.
:::

::: attention Erreur fréquente
« Diviser par $12$ » : il n'y a pas de division dans les congruences ; on multiplie par un **inverse**, qui existe parce que $12 \wedge 29 = 1$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
