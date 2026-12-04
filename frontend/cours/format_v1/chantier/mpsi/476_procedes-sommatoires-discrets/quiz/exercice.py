# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Procédés sommatoires discrets » (MPSI, 476).
Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Autour de la raison 1/3 et de u_n = n/3ⁿ : somme géométrique décalée, comparaison à 1/n², sommation par paquets
(Σ n/3ⁿ et Σ n²/3ⁿ), produit de Cauchy et série exponentielle, signe et majoration du reste d'une série alternée,
convergence absolue de Σ n zⁿ dans C, choix de la méthode.
Les huit questions couvrent les sept parties du cours. Données différentes du cours et des exercices. Tous les
calculs sont refaits par verif_quiz.py.
"""
PARTIES = [
    "Séries numériques",
    "Séries à termes positifs",
    "Séries absolument convergentes",
    "Séries alternées",
    "Familles sommables de réels positifs",
    "Familles sommables de nombres complexes",
    "Méthode : déterminer la nature d’une série",
]
_I, _II, _III, _IV, _V, _VI, _VII = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : autour de la raison un tiers",
    "intro": "Une épreuve en 8 questions autour de la série géométrique de raison un tiers : somme d'une série géométrique, comparaison, sommation par paquets, produit de Cauchy, reste d'une série alternée, convergence absolue dans C, choix de la méthode.",
    "duree": 30,
    "parties": PARTIES,
    "contexte": r"""Dans toute l'épreuve, on pose, pour tout entier $n \ge 0$,
$$u_n = \frac{n}{3^n}.$$
On rappelle que la série géométrique $\sum z^n$ converge si et seulement si $|z| \lt 1$, et qu'alors $\sum\limits_{n=0}^{+\infty} z^n = \dfrac{1}{1 - z}$.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Série géométrique décalée",
            "partie": _I,
            "enonce": r"Que vaut $\displaystyle\sum_{n=2}^{+\infty} \frac{1}{3^n}$ ?",
            "choix": [r"$\dfrac{1}{6}$", r"$\dfrac{3}{2}$", r"$\dfrac{1}{2}$", r"$\dfrac{1}{9}$"],
            "bonne": 0,
            "explication": r"""1. **Nature** : c'est une série géométrique de raison $\dfrac{1}{3}$, de module strictement inférieur à $1$ : elle converge.
2. **Le décalage** : $\displaystyle\sum_{n=2}^{+\infty} q^n = q^2\sum_{k=0}^{+\infty} q^k = \dfrac{q^2}{1 - q}$, soit $\dfrac{1/9}{2/3} = \dfrac{1}{6}$ (figure).
3. **Contrôle** : on retire à la somme complète $\dfrac{3}{2}$ ses deux premiers termes : $\dfrac{3}{2} - 1 - \dfrac{1}{3} = \dfrac{1}{6}$.

::: resultat
$\displaystyle\sum_{n=2}^{+\infty} \frac{1}{3^n} = \dfrac{1}{6}$.
:::

::: attention Erreur fréquente
Appliquer $\dfrac{1}{1 - q}$ sans tenir compte du premier indice : $\dfrac{3}{2}$ est la somme à partir de $n = 0$, et $\dfrac{1}{2}$ la somme à partir de $n = 1$.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Comparaison à une série de Riemann",
            "partie": _II,
            "enonce": r"La série $\sum u_n$ converge, car $u_n = o\left(\dfrac{1}{n^2}\right)$.",
            "reponse": True,
            "explication": r"""1. **Termes positifs** : $u_n \ge 0$, donc les théorèmes de comparaison s'appliquent.
2. **La domination** : $n^2u_n = \dfrac{n^3}{3^n} \longrightarrow 0$ par croissances comparées, d'où $u_n = o\left(\dfrac{1}{n^2}\right)$ (figure).
3. **Conclure** : la série de Riemann $\sum \dfrac{1}{n^2}$ converge ($2 \gt 1$), donc $\sum u_n$ converge.

::: resultat
Vrai : $u_n = o\left(\dfrac{1}{n^2}\right)$ et $\sum \dfrac{1}{n^2}$ converge, donc $\sum u_n$ converge.
:::

::: attention Erreur fréquente
Comparer $u_n$ à $\dfrac{1}{3^n}$ : on a $u_n \ge \dfrac{1}{3^n}$ pour $n \ge 1$, une **minoration** par le terme d'une série convergente, qui ne permet pas de conclure.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Sommation par paquets",
            "partie": _V,
            "enonce": r"En écrivant $n = \displaystyle\sum_{k=1}^{n} 1$ et en sommant par paquets la famille positive $\left(\dfrac{1}{3^n}\right)_{1 \le k \le n}$, calculer $\displaystyle\sum_{n=1}^{+\infty} \frac{n}{3^n}$.",
            "nature": "nombre",
            "reponses": ["3/4"],
            "acceptees": ["3/4", "0,75"],
            "refusees": ["1/2", "9/4", "3/2"],
            "placeholder": "fraction",
            "explication": r"""1. **Une famille positive** : les termes $\dfrac{1}{3^n}$, indexés par les couples $(k, n)$ tels que $1 \le k \le n$, sont positifs ; on peut donc sommer par paquets dans l'ordre que l'on veut, sans justification préalable.
2. **Deux façons de regrouper** : à $n$ fixé, il y a $n$ termes égaux à $\dfrac{1}{3^n}$, de somme $\dfrac{n}{3^n}$ ; à $k$ fixé, $\displaystyle\sum_{n \ge k} \frac{1}{3^n} = \frac{1}{3^k} \times \frac{1}{1 - 1/3} = \frac{3}{2} \times \frac{1}{3^k}$ (figure).
3. **Calcul** : $\displaystyle\sum_{n=1}^{+\infty} \frac{n}{3^n} = \frac{3}{2}\sum_{k=1}^{+\infty} \frac{1}{3^k} = \frac{3}{2} \times \frac{1}{2} = \frac{3}{4}$.

::: resultat
$\displaystyle\sum_{n=1}^{+\infty} \frac{n}{3^n} = \dfrac{3}{4}$.
:::

::: attention Erreur fréquente
Oublier le facteur $\dfrac{3}{2}$ des sommes de colonnes (réponse $\dfrac{1}{2}$) : la somme $\displaystyle\sum_{n \ge k} \frac{1}{3^n}$ ne se réduit pas à son premier terme.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Produit de Cauchy et série exponentielle",
            "partie": _VI,
            "enonce": r"Associer chaque somme à sa valeur. On pourra reconnaître dans $\dfrac{n + 1}{3^n}$ le terme général du produit de Cauchy de la série $\sum \dfrac{1}{3^n}$ par elle-même.",
            "gauche": [
                r"$\displaystyle\sum_{n=0}^{+\infty} \frac{1}{3^n}$",
                r"$\displaystyle\sum_{n=0}^{+\infty} \frac{2^n}{3^n}$",
                r"$\displaystyle\sum_{n=0}^{+\infty} \frac{n + 1}{3^n}$",
                r"$\displaystyle\sum_{n=0}^{+\infty} \frac{1}{3^n\,n!}$",
            ],
            "droite": [r"$\dfrac{3}{2}$", r"$3$", r"$\dfrac{9}{4}$", r"$\mathrm{e}^{1/3}$"],
            "explication": r"""1. **Séries géométriques** : $\displaystyle\sum \frac{1}{3^n} = \frac{1}{1 - 1/3} = \frac{3}{2}$ et $\displaystyle\sum \left(\frac{2}{3}\right)^n = \frac{1}{1 - 2/3} = 3$.
2. **Série exponentielle** : $\displaystyle\sum_{n=0}^{+\infty} \frac{(1/3)^n}{n!} = \mathrm{e}^{1/3}$.
3. **Produit de Cauchy** : $\displaystyle c_n = \sum_{k=0}^{n} \frac{1}{3^k}\cdot\frac{1}{3^{n-k}} = \frac{n + 1}{3^n}$ ; la série $\sum \frac{1}{3^n}$ converge absolument, donc $\displaystyle\sum_{n=0}^{+\infty} c_n = \left(\frac{3}{2}\right)^2 = \frac{9}{4}$ (figure).

::: resultat
$\dfrac{3}{2}$ ; $3$ ; $\dfrac{9}{4}$ ; $\mathrm{e}^{1/3}$.
:::

::: attention Erreur fréquente
Multiplier les termes de même rang : $\sum a_n b_n$ n'a pas pour somme $\left(\sum a_n\right)\left(\sum b_n\right)$ ; seul le produit de Cauchy $c_n = \sum_{k=0}^{n} a_k b_{n-k}$ convient.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Reste d'une série alternée",
            "partie": _IV,
            "enonce": r"On considère la série alternée $\sum_{n \ge 1} (-1)^n u_n$ et son reste $R_3 = \displaystyle\sum_{n=4}^{+\infty} (-1)^n \frac{n}{3^n}$. Que garantit le théorème des séries alternées ?",
            "choix": [
                r"$0 \le R_3 \le \dfrac{4}{81}$",
                r"$-\dfrac{4}{81} \le R_3 \le 0$",
                r"$0 \le R_3 \le \dfrac{5}{243}$",
                r"$R_3 \ge \dfrac{4}{81}$",
            ],
            "bonne": 0,
            "explication": r"""1. **Les hypothèses** : $u_n \ge 0$, $u_n \longrightarrow 0$, et $(u_n)$ décroît pour $n \ge 1$, car $\dfrac{u_{n+1}}{u_n} = \dfrac{n + 1}{3n} \le \dfrac{2}{3}$.
2. **Le reste** : il est du signe de son premier terme, $(-1)^4u_4 = \dfrac{4}{81} \gt 0$, et il est majoré en valeur absolue par ce terme : $0 \le R_3 \le \dfrac{4}{81}$.
3. **Contrôle** : la somme vaut $S = -\dfrac{3}{16}$ (même calcul qu'en question 3, avec la raison $-\dfrac{1}{3}$) et $S_3 = -\dfrac{2}{9}$, d'où $R_3 = \dfrac{5}{144} \approx 0{,}035$, bien entre $0$ et $\dfrac{4}{81} \approx 0{,}049$ (figure).

::: resultat
$0 \le R_3 \le \dfrac{4}{81}$.
:::

::: attention Erreur fréquente
Se tromper de signe : le reste $R_3$ commence au terme d'indice $4$, pair, donc positif ; $\dfrac{5}{243} = u_5$ est le terme suivant, qui ne majore pas le reste.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Convergence absolue dans C",
            "partie": _III,
            "enonce": r"Pour $z \in \mathbb{C}$, on considère la série $\sum_{n \ge 1} n z^n$. Cocher les affirmations vraies.",
            "choix": [
                r"Pour $z = -\dfrac{1}{3}$, la série converge, mais pas absolument.",
                r"Pour $z = \dfrac{i}{3}$, la série converge absolument.",
                r"Pour $|z| = 1$, la série converge.",
                r"$\left|\displaystyle\sum_{n=1}^{+\infty} n\left(\frac{i}{3}\right)^n\right| \le \dfrac{3}{4}$",
                r"$\displaystyle\sum_{n=1}^{+\infty} n\left(\frac{i}{3}\right)^n = -\frac{9}{50} + \frac{6}{25}\,i$",
            ],
            "bonnes": [1, 3, 4],
            "explication": r"""1. **Le module** : $|nz^n| = n|z|^n$ ; pour $|z| = \dfrac{1}{3}$, c'est $u_n$, terme d'une série convergente : la série converge absolument pour $z = \dfrac{i}{3}$ comme pour $z = -\dfrac{1}{3}$ ; pour $|z| = 1$, $|nz^n| = n$ ne tend pas vers $0$ (divergence grossière).
2. **L'inégalité triangulaire** : $\left|\sum n\left(\frac{i}{3}\right)^n\right| \le \sum \frac{n}{3^n} = \dfrac{3}{4}$ (figure).
3. **La valeur** : la sommation par paquets de la question 3 vaut pour la famille sommable $(z^n)_{1 \le k \le n}$ dès que $|z| \lt 1$ : $\sum nz^n = \dfrac{z}{(1 - z)^2}$ ; pour $z = \dfrac{i}{3}$, $\dfrac{i/3}{(8/9) - (2i/3)} = \dfrac{3i}{8 - 6i} = -\dfrac{9}{50} + \dfrac{6}{25}\,i$, de module $\dfrac{3}{10}$.

::: resultat
Justes : la convergence absolue pour $z = \dfrac{i}{3}$, la majoration par $\dfrac{3}{4}$ et la valeur $-\dfrac{9}{50} + \dfrac{6}{25}\,i$.
:::

::: attention Erreur fréquente
Recourir au théorème des séries alternées pour $z = -\dfrac{1}{3}$ et en conclure que la convergence n'est pas absolue : la série des modules est $\sum u_n$, qui converge.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Choisir l'outil",
            "partie": _VII,
            "enonce": r"Cocher les affirmations vraies.",
            "choix": [
                r"Pour la série $\sum (-1)^n \dfrac{n}{3^n}$, le théorème des séries alternées est indispensable pour conclure.",
                r"La série $\sum_{n \ge 1} \dfrac{3^n}{n^2}$ diverge grossièrement.",
                r"La série $\sum \dfrac{\sin n}{3^n}$ converge absolument.",
                r"La série $\sum_{n \ge 1} \left(\dfrac{n}{3^n} - \dfrac{1}{n}\right)$ converge, comme différence de deux séries dont le terme général tend vers $0$.",
                r"La série $\sum \dfrac{n}{3^n + n}$ converge, son terme général étant positif et équivalent à $\dfrac{n}{3^n}$.",
            ],
            "bonnes": [1, 2, 4],
            "explication": r"""1. **Le terme général d'abord** : $\dfrac{3^n}{n^2} \longrightarrow +\infty$, divergence grossière.
2. **La convergence absolue ensuite** : $\left|\dfrac{\sin n}{3^n}\right| \le \dfrac{1}{3^n}$ et $\left|(-1)^n\dfrac{n}{3^n}\right| = u_n$ : ces deux séries convergent absolument, sans théorème des séries alternées ; $\dfrac{n}{3^n + n} \sim \dfrac{n}{3^n}$ (termes positifs) donne la convergence (figure).
3. **Le piège** : si $\sum \left(\frac{n}{3^n} - \frac{1}{n}\right)$ convergeait, $\sum \frac{1}{n} = \sum \frac{n}{3^n} - \sum \left(\frac{n}{3^n} - \frac{1}{n}\right)$ convergerait : la série diverge.

::: resultat
Justes : la divergence grossière de $\sum \dfrac{3^n}{n^2}$, la convergence absolue de $\sum \dfrac{\sin n}{3^n}$ et la convergence de $\sum \dfrac{n}{3^n + n}$.
:::

::: attention Erreur fréquente
Croire qu'un terme général de limite nulle suffit : la somme d'une série convergente et d'une série divergente diverge toujours.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Sommation par paquets",
            "partie": _V,
            "enonce": r"En écrivant $n^2 = \displaystyle\sum_{k=1}^{n} (2k - 1)$ et en sommant par paquets, calculer $\displaystyle\sum_{n=1}^{+\infty} \frac{n^2}{3^n}$.",
            "nature": "nombre",
            "reponses": ["3/2"],
            "acceptees": ["3/2", "1,5"],
            "refusees": ["3/4", "9/4", "1"],
            "placeholder": "fraction",
            "explication": r"""1. **La famille** : $\left(\dfrac{2k - 1}{3^n}\right)_{1 \le k \le n}$ est une famille de réels positifs ; à $n$ fixé, sa somme vaut $\dfrac{n^2}{3^n}$.
2. **L'autre regroupement** : à $k$ fixé, $\displaystyle\sum_{n \ge k} \frac{2k - 1}{3^n} = (2k - 1) \times \frac{3}{2} \times \frac{1}{3^k}$ (figure).
3. **Calcul** : avec $\sum \frac{k}{3^k} = \frac{3}{4}$ et $\sum_{k \ge 1} \frac{1}{3^k} = \frac{1}{2}$, on obtient $\dfrac{3}{2}\left(2 \times \dfrac{3}{4} - \dfrac{1}{2}\right) = \dfrac{3}{2}$.

::: resultat
$\displaystyle\sum_{n=1}^{+\infty} \frac{n^2}{3^n} = \dfrac{3}{2}$.
:::

::: attention Erreur fréquente
Oublier, comme en question 3, le facteur $\dfrac{3}{2}$ : on trouverait $1$ ; un contrôle numérique rapide ($\frac{1}{3} + \frac{4}{9} + \frac{9}{27} + \frac{16}{81} + \dots$ dépasse déjà $1{,}3$) écarte cette valeur.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
