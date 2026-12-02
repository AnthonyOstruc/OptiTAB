# -*- coding: utf-8 -*-
"""Quiz du chapitre « Suites : récurrence, limites et convergence » (Terminale, notion 81).

Format : format_v1/QUIZ.md. Figures : figures/figures.py. Vérifications : verif_quiz.py.
Construction : python outils/construire_quiz.py <dossier_notion>

Parties = sections I à VII du cours (cours_86.txt) ; les exemples du cours ne sont pas repris
tels quels (autres suites, autres nombres).
"""

_CHAPITRE = {
    "notion": 81,
    "titre": "Suites : récurrence, limites et convergence",
    "parties": [
        "Raisonnement par récurrence",
        "Limite d'une suite",
        "Opérations sur les limites",
        "Comparaison et encadrement",
        "Suites géométriques",
        r"Suites monotones et suites $u_{n+1} = f(u_n)$",
        "Suite auxiliaire",
    ],
}

_LISTE = [
        {
            "id": "q02",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Lecture graphique",
            "partie": "Limite d'une suite",
            "enonce": r"Voici les premiers termes de quatre suites. Laquelle semble **converger vers $2$** ?",
            "choix_figures": ["q02_a", "q02_b", "q02_c", "q02_d"],
            "bonne": 0,
            "explication": r"""Une suite converge vers $2$ si ses termes **se rapprochent de $2$ autant qu'on veut** et y restent à partir d'un certain rang.

- La suite qui monte vers $2$ sans le dépasser : ses termes s'accumulent contre la droite $y = 2$.
- Celle dont les termes **alternent** entre $1{,}2$ et $2{,}8$ n'a pas de limite, même si $2$ est « au milieu ».
- Celle qui monte sans cesse tend vers $+\infty$ ; la dernière se rapproche de $3$, pas de $2$.

::: resultat
C'est la suite croissante dont les termes s'accumulent juste sous $2$.
:::""",
            "figure_corrige": "q02_corrige",
        },
        {
            "id": "q03",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Quotient de polynômes",
            "partie": "Opérations sur les limites",
            "enonce": r"Pour tout entier $n \ge 1$, $u_n = \dfrac{2n^{2} - 1}{5n^{2} + n}$. Donner la limite de $(u_n)$.",
            "nature": "nombre",
            "reponses": ["2/5"],
            "placeholder": "par exemple 0,25 ou 1/4",
            "acceptees": ["2/5", "0,4", "0.4", "4/10", "0,40"],
            "refusees": ["2", "0", "1/5", "-1", "2/6"],
            "explication": r"""Forme $\dfrac{\infty}{\infty}$ : on **factorise par $n^{2}$**, le terme de plus haut degré, en haut et en bas.

$$
\begin{aligned}
u_n &= \frac{n^{2}\left(2 - \frac{1}{n^{2}}\right)}{n^{2}\left(5 + \frac{1}{n}\right)} \\
&= \frac{2 - \frac{1}{n^{2}}}{5 + \frac{1}{n}}
\end{aligned}
$$

Le numérateur tend vers $2$ et le dénominateur vers $5$.

::: resultat
$\lim\limits_{n \to +\infty} u_n = \dfrac{2}{5} = 0{,}4$
:::

::: attention Erreur fréquente
Conclure « $\dfrac{+\infty}{+\infty} = 1$ » : c'est une forme indéterminée, la limite dépend des coefficients.
:::""",
        },
        {
            "id": "q04",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Limite de qⁿ",
            "partie": "Suites géométriques",
            "enonce": r"Quelle est la limite de la suite $\left(0{,}9^{n}\right)$ ?",
            "choix": [r"$0$", r"$+\infty$", r"$1$", r"Elle n'a pas de limite."],
            "bonne": 0,
            "explication": r"""Pour une suite $(q^{n})$, tout dépend de la raison $q$. Ici $q = 0{,}9$ et $-1 \lt 0{,}9 \lt 1$.

Chaque terme vaut $90\,\%$ du précédent : $1$ ; $0{,}9$ ; $0{,}81$ ; $0{,}729$… et les termes se rapprochent de $0$.

::: resultat
$\lim\limits_{n \to +\infty} 0{,}9^{n} = 0$
:::

::: attention Erreur fréquente
Croire que la limite est $1$ parce que $0{,}9$ est proche de $1$ : seule la position de $q$ par rapport à $-1$ et $1$ compte.
:::""",
            "figure_corrige": "q04_corrige",
        },

        {
            "id": "q05",
            "type": "multi",
            "niveau": "Entraînement",
            "theme": "Formes indéterminées",
            "partie": "Opérations sur les limites",
            "enonce": r"Cocher les **formes indéterminées**.",
            "choix": [
                r"$(+\infty) - (+\infty)$",
                r"$(+\infty) + (+\infty)$",
                r"$0 \times (+\infty)$",
                r"$\dfrac{+\infty}{+\infty}$",
                r"$\dfrac{2}{+\infty}$",
                r"$\dfrac{0}{0}$",
            ],
            "bonnes": [0, 2, 3, 5],
            "explication": r"""Il y a **quatre** formes indéterminées : $\infty - \infty$, $0 \times \infty$, $\dfrac{\infty}{\infty}$ et $\dfrac{0}{0}$.

- $(+\infty) + (+\infty) = +\infty$ : aucune hésitation, les deux termes poussent dans le même sens.
- $\dfrac{2}{+\infty}$ : un nombre fixe divisé par un nombre de plus en plus grand tend vers $0$.

::: resultat
Formes indéterminées : $(+\infty) - (+\infty)$, $0 \times (+\infty)$, $\dfrac{+\infty}{+\infty}$ et $\dfrac{0}{0}$.
:::

Devant une forme indéterminée, on **transforme l'écriture** (factorisation, quantité conjuguée, simplification) avant de conclure.""",
        },
        {
            "id": "q06",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Quantité conjuguée",
            "partie": "Opérations sur les limites",
            "enonce": r"Pour tout entier naturel $n$, $u_n = \sqrt{n + 1} - \sqrt{n}$. Donner la limite de $(u_n)$.",
            "nature": "nombre",
            "reponses": ["0"],
            "placeholder": "un nombre",
            "acceptees": ["0", "0,0", "0.0"],
            "refusees": ["1", "1/2", "-1", "2"],
            "explication": r"""Forme $\infty - \infty$ avec des racines : on multiplie et on divise par la **quantité conjuguée** $\sqrt{n + 1} + \sqrt{n}$.

$$
\begin{aligned}
u_n &= \frac{\left(\sqrt{n + 1} - \sqrt{n}\right)\left(\sqrt{n + 1} + \sqrt{n}\right)}{\sqrt{n + 1} + \sqrt{n}} \\
&= \frac{(n + 1) - n}{\sqrt{n + 1} + \sqrt{n}} \\
&= \frac{1}{\sqrt{n + 1} + \sqrt{n}}
\end{aligned}
$$

Le dénominateur tend vers $+\infty$, donc le quotient tend vers $0$.

::: resultat
$\lim\limits_{n \to +\infty} \left(\sqrt{n + 1} - \sqrt{n}\right) = 0$
:::

::: attention Erreur fréquente
Écrire « $\infty - \infty = 0$ » : le résultat est juste ici, mais le raisonnement est faux (avec $\sqrt{4n} - \sqrt{n}$, la limite est $+\infty$).
:::""",
        },
        {
            "id": "q07",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Théorème des gendarmes",
            "partie": "Comparaison et encadrement",
            "enonce": r"Pour tout entier $n \ge 1$, $-\dfrac{1}{n} \le \dfrac{\cos n}{n} \le \dfrac{1}{n}$. Que peut-on en déduire ?",
            "choix": [
                r"$\lim\limits_{n \to +\infty} \dfrac{\cos n}{n} = 0$",
                r"$\lim\limits_{n \to +\infty} \dfrac{\cos n}{n} = 1$",
                r"La suite $\left(\dfrac{\cos n}{n}\right)$ n'a pas de limite, car $\cos n$ oscille.",
                r"On ne peut rien conclure : il faudrait connaître $\cos n$.",
            ],
            "bonne": 0,
            "explication": r"""**Théorème des gendarmes** : les deux suites qui encadrent ont **la même** limite.

$\lim\limits_{n \to +\infty} -\dfrac{1}{n} = 0$ et $\lim\limits_{n \to +\infty} \dfrac{1}{n} = 0$.

::: resultat
Par le théorème des gendarmes, $\lim\limits_{n \to +\infty} \dfrac{\cos n}{n} = 0$.
:::

::: attention Erreur fréquente
Penser que $\cos n$, qui oscille, empêche toute limite : divisé par $n$, il est « écrasé » vers $0$.
:::""",
            "figure_corrige": "q07_corrige",
        },
        {
            "id": "q08",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Théorème de comparaison",
            "partie": "Comparaison et encadrement",
            "enonce": r"Si, pour tout entier naturel $n$, $u_n \ge n^{2}$, alors $\lim\limits_{n \to +\infty} u_n = +\infty$.",
            "reponse": True,
            "explication": r"""**Théorème de comparaison** : si $u_n \ge v_n$ à partir d'un certain rang et si $\lim\limits_{n \to +\infty} v_n = +\infty$, alors $\lim\limits_{n \to +\infty} u_n = +\infty$.

Ici $v_n = n^{2}$ et $\lim\limits_{n \to +\infty} n^{2} = +\infty$ : $u_n$, toujours au-dessus, est « poussée » vers $+\infty$.

::: resultat
Vrai, par le théorème de comparaison.
:::

::: attention Erreur fréquente
Le sens de l'inégalité compte : $u_n \le n^{2}$ ne permet **pas** de conclure.
:::""",
        },
        {
            "id": "q09",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Rédiger une récurrence",
            "partie": "Raisonnement par récurrence",
            "enonce": r"Remettre dans l'ordre la démonstration de : pour tout entier naturel $n$, $2^{n} \ge n + 1$.",
            "etapes": [
                r"On note $P(n)$ : « $2^{n} \ge n + 1$ ».",
                r"Initialisation : $2^{0} = 1$ et $0 + 1 = 1$, donc $P(0)$ est vraie.",
                r"Hérédité : on suppose $2^{k} \ge k + 1$ pour un entier naturel $k$ fixé.",
                r"Alors $2^{k+1} = 2 \times 2^{k} \ge 2k + 2 \ge k + 2$ : $P(k + 1)$ est vraie.",
                r"Conclusion : $P(n)$ est vraie pour tout entier naturel $n$.",
            ],
            "explication": r"""Une récurrence se rédige toujours dans le même ordre : **propriété**, **initialisation**, **hérédité**, **conclusion**.

Dans l'hérédité, on part de l'hypothèse $2^{k} \ge k + 1$, on multiplie par $2 \gt 0$ (l'ordre est conservé), puis on utilise $2k + 2 \ge k + 2$, vrai car $k \ge 0$.

::: resultat
Propriété → initialisation → hypothèse de récurrence → calcul de l'hérédité → conclusion.
:::

::: attention Erreur fréquente
Supposer « $P(n)$ vraie pour tout $n$ » dans l'hérédité : on suppose $P(k)$ pour **un** entier $k$ fixé.
:::""",
        },
        {
            "id": "q10",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Valeur d'équilibre",
            "partie": "Suite auxiliaire",
            "enonce": r"La suite $(u_n)$ est définie par $u_0 = 5$ et $u_{n+1} = 0{,}5\,u_n + 3$. On admet que $u_n = 6 - 0{,}5^{n}$. Donner la limite de $(u_n)$.",
            "nature": "nombre",
            "reponses": ["6"],
            "placeholder": "un nombre",
            "acceptees": ["6", "6,0", "12/2"],
            "refusees": ["5", "3", "0", "5,5"],
            "explication": r"""On utilise la limite de $0{,}5^{n}$ : comme $-1 \lt 0{,}5 \lt 1$, $\lim\limits_{n \to +\infty} 0{,}5^{n} = 0$.

$$\lim\limits_{n \to +\infty} \left(6 - 0{,}5^{n}\right) = 6 - 0 = 6$$

On retrouve la **valeur d'équilibre** : $\ell = 0{,}5\,\ell + 3 \iff 0{,}5\,\ell = 3 \iff \ell = 6$.

::: resultat
$\lim\limits_{n \to +\infty} u_n = 6$
:::

::: attention Erreur fréquente
Répondre $5$ (le premier terme) ou $3$ (le nombre ajouté) : la limite est la valeur d'équilibre $\ell$.
:::""",
            "figure_corrige": "q10_corrige",
        },

        {
            "id": "q11",
            "type": "associer",
            "niveau": "Approfondissement",
            "theme": "Suites géométriques",
            "partie": "Suites géométriques",
            "enonce": r"Associer chaque raison $q$ au nuage de points de la suite $(q^{n})$.",
            "gauche": [r"$q = 1{,}2$", r"$q = 0{,}7$", r"$q = -0{,}7$", r"$q = -1{,}2$"],
            "droite_figures": ["q11_a", "q11_b", "q11_c", "q11_d"],
            "explication": r"""On regarde **le signe** de $q$ puis sa **position** par rapport à $1$ :

- $q = 1{,}2 \gt 1$ : les termes grandissent, $q^{n} \to +\infty$.
- $q = 0{,}7$ : termes positifs qui diminuent vers $0$.
- $q = -0{,}7$ : termes de **signes alternés** qui se rapprochent de $0$.
- $q = -1{,}2 \le -1$ : termes alternés de plus en plus grands, **pas de limite**.

::: resultat
$q \gt 1$ : $+\infty$ ; $-1 \lt q \lt 1$ : limite $0$ ; $q \le -1$ : pas de limite. Une raison négative fait alterner le signe.
:::""",
        },
        {
            "id": "q12",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Convergence monotone",
            "partie": r"Suites monotones et suites $u_{n+1} = f(u_n)$",
            "enonce": r"La suite $(u_n)$ est croissante et majorée par $5$. Que peut-on affirmer ?",
            "choix": [
                r"$(u_n)$ converge vers un réel $\ell$ avec $\ell \le 5$.",
                r"$(u_n)$ converge vers $5$.",
                r"$(u_n)$ tend vers $+\infty$.",
                r"On ne peut rien dire de sa limite.",
            ],
            "bonne": 0,
            "explication": r"""**Théorème de convergence monotone** : toute suite croissante et majorée converge.

Sa limite $\ell$ reste sous le majorant : $\ell \le 5$. Mais rien n'oblige $\ell$ à valoir $5$ : $u_n = 1 - \dfrac{1}{n + 1}$ est croissante, majorée par $5$, et converge vers $1$.

::: resultat
$(u_n)$ converge vers un réel $\ell \le 5$.
:::

::: attention Erreur fréquente
Prendre le majorant pour la limite : un majorant n'est qu'une borne, pas forcément la plus petite.
:::""",
        },
        {
            "id": "q13",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": r"Limite d'une suite $u_{n+1} = f(u_n)$",
            "partie": r"Suites monotones et suites $u_{n+1} = f(u_n)$",
            "enonce": r"$(u_n)$ est définie par $u_0 = 0$ et $u_{n+1} = \sqrt{u_n + 6}$. On admet qu'elle converge vers un réel $\ell \ge 0$ (figure). Donner $\ell$.",
            "figure": "q13_enonce",
            "nature": "nombre",
            "reponses": ["3"],
            "placeholder": "un nombre",
            "acceptees": ["3", "3,0", "9/3"],
            "refusees": ["-2", "6", "9", "2"],
            "explication": r"""La fonction $f : x \mapsto \sqrt{x + 6}$ est continue : la limite vérifie $f(\ell) = \ell$.

$$
\begin{aligned}
\sqrt{\ell + 6} = \ell &\Rightarrow \ell + 6 = \ell^{2} \\
&\iff \ell^{2} - \ell - 6 = 0 \\
&\iff (\ell - 3)(\ell + 2) = 0
\end{aligned}
$$

Les solutions sont $3$ et $-2$ ; on garde celle qui est compatible avec $\ell \ge 0$.

::: resultat
$\ell = 3$
:::

::: attention Erreur fréquente
Garder $-2$ : une racine carrée est positive, donc la limite ne peut pas être négative.
:::""",
            "figure_corrige": "q13_corrige",
        },
        {
            "id": "q15",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Algorithme de seuil",
            "partie": "Suites géométriques",
            "enonce": r"""On considère la fonction Python ci-dessous. Quelle valeur renvoie `seuil()` ?

```python
def seuil():
    n = 0
    p = 1
    while p >= 0.1:
        p = 0.9 * p
        n = n + 1
    return n
```""",
            "nature": "nombre",
            "reponses": ["22"],
            "placeholder": "un entier",
            "acceptees": ["22"],
            "refusees": ["21", "23", "10", "0"],
            "explication": r"""La variable `p` contient $0{,}9^{n}$. La boucle s'arrête au **premier** rang $n$ tel que $0{,}9^{n} \lt 0{,}1$.

$0{,}9^{21} \approx 0{,}109 \ge 0{,}1$ et $0{,}9^{22} \approx 0{,}098 \lt 0{,}1$.

::: resultat
`seuil()` renvoie $22$.
:::

::: attention Erreur fréquente
Répondre $21$ : à ce rang, $0{,}9^{21} \approx 0{,}109$ est encore supérieur ou égal à $0{,}1$, donc la boucle tourne encore une fois.
:::""",
        },
        {
            "id": "q16",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Suite arithmético-géométrique",
            "partie": "Suite auxiliaire",
            "enonce": r"$u_0 = 0$ et $u_{n+1} = 0{,}8\,u_n + 2$. On pose $v_n = u_n - 10$ : $(v_n)$ est géométrique de raison $0{,}8$. Pour tout entier naturel $n$, $u_n$ est égal à :",
            "choix": [
                r"$10 - 10 \times 0{,}8^{n}$",
                r"$10 \times 0{,}8^{n}$",
                r"$2 \times 0{,}8^{n}$",
                r"$10 + 10 \times 0{,}8^{n}$",
            ],
            "bonne": 0,
            "explication": r"""On écrit $v_n$ grâce à son premier terme, puis on revient à $u_n = v_n + 10$.

- $v_0 = u_0 - 10 = -10$ ;
- $v_n = v_0 \times 0{,}8^{n} = -10 \times 0{,}8^{n}$ ;
- $u_n = v_n + 10 = 10 - 10 \times 0{,}8^{n}$.

Contrôle : $n = 0$ donne $u_0 = 10 - 10 = 0$, et $n = 1$ donne $u_1 = 10 - 8 = 2 = 0{,}8 \times 0 + 2$.

::: resultat
$u_n = 10 - 10 \times 0{,}8^{n}$, et $\lim\limits_{n \to +\infty} u_n = 10$.
:::

::: attention Erreur fréquente
Écrire $u_n = u_0 \times 0{,}8^{n}$ : $(u_n)$ n'est **pas** géométrique, c'est $(v_n)$ qui l'est.
:::""",
            "figure_corrige": "q16_corrige",
        },
        {
            "id": "q17",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Convergence monotone",
            "partie": r"Suites monotones et suites $u_{n+1} = f(u_n)$",
            "enonce": r"Une suite décroissante et minorée par $0$ converge vers $0$.",
            "reponse": False,
            "explication": r"""Le **théorème de convergence monotone** assure qu'une suite décroissante et minorée **converge**, mais pas vers le minorant.

Contre-exemple : $u_n = 1 + \dfrac{1}{n + 1}$ est décroissante, minorée par $0$ (et même par $1$), et converge vers $1$.

::: resultat
Faux : elle converge vers un réel $\ell \ge 0$, pas forcément vers $0$.
:::

::: attention Erreur fréquente
Prendre le minorant pour la limite : $0$ n'est qu'une borne, la limite peut être plus grande.
:::""",
            "figure_corrige": "q17_corrige",
        },
]

# Quiz 4 « Exercice complet » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice81", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": 'Récurrence, limites et formes indéterminées',
        "intro": 'Rédiger une récurrence, lire une limite sur un graphique et lever une forme indéterminée.',
        "duree": 6,
        "parties": ['Raisonnement par récurrence', "Limite d'une suite", 'Opérations sur les limites'],
        "questions": [_Q[i] for i in ('q02', 'q03', 'q05', 'q09', 'q06')],
    },
    {
        "titre": 'Comparaison et suites géométriques',
        "intro": 'Théorèmes de comparaison et des gendarmes, limite de $q^{n}$ et algorithme de seuil.',
        "duree": 6,
        "parties": ['Comparaison et encadrement', 'Suites géométriques'],
        "questions": [_Q[i] for i in ('q04', 'q07', 'q08', 'q11', 'q15')],
    },
    {
        "titre": 'Convergence monotone et suite auxiliaire',
        "intro": 'Suites monotones, suites $u_{n+1} = f(u_n)$ et suites $u_{n+1} = a\\,u_n + b$.',
        "duree": 6,
        "parties": ['Suites monotones et suites $u_{n+1} = f(u_n)$', 'Suite auxiliaire'],
        "questions": [_Q[i] for i in ('q17', 'q10', 'q12', 'q13', 'q16')],
    },
    EXERCICE,
]}
