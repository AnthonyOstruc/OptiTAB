# -*- coding: utf-8 -*-
"""Quiz du chapitre « Continuité des fonctions » (Terminale, notion 83) : 3 quiz de 5 questions.

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py. Construction : python outils/construire_quiz.py <dossier>

Parties = sections I à V du cours (cours_107.txt) ; autres fonctions que les exemples du cours.
"""

_CHAPITRE = {
    "notion": 83,
    "titre": "Continuité des fonctions",
    "parties": [
        "Fonction continue",
        "Continuité et suites",
        "Théorème des valeurs intermédiaires",
        "Méthode par dichotomie",
        "Méthodes du bac",
    ],
}

_LISTE = [
    # ================================================================ quiz 1 : fonctions continues
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Lecture graphique",
        "partie": "Fonction continue",
        "enonce": r"Laquelle de ces courbes représente une fonction **continue sur $[-2\,;2]$** ?",
        "choix_figures": ["a1_a", "a1_b", "a1_c", "a1_d"],
        "bonne": 0,
        "explication": r"""Une fonction continue sur un intervalle se trace **sans lever le crayon** sur tout l'intervalle.

- La courbe en « marches » saute d'un palier au suivant à chaque entier.
- Une autre fait un saut en $0$ : la valeur en $0$ n'est pas la limite à gauche.
- Une autre n'est même pas définie en $0$ : elle part vers l'infini de part et d'autre.

::: resultat
Seule la courbe d'un seul tenant, sans saut ni trou, représente une fonction continue sur $[-2\,;2]$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Continuité et dérivabilité",
        "partie": "Fonction continue",
        "enonce": r"Toute fonction continue sur un intervalle est dérivable sur cet intervalle.",
        "reponse": False,
        "explication": r"""C'est la **réciproque** du théorème du cours (« dérivable $\Rightarrow$ continue »), et elle est fausse.

Contre-exemple : $x \mapsto |x|$ est continue en $0$, mais sa courbe fait un **angle** en $0$ : pente $-1$ à gauche, $+1$ à droite. Elle n'est pas dérivable en $0$.

::: resultat
Faux : dérivable entraîne continue, mais continue n'entraîne pas dérivable.
:::

::: attention Erreur fréquente
Retourner un théorème : « si A alors B » ne dit pas « si B alors A ».
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Point de raccord",
        "partie": "Fonction continue",
        "enonce": r"$f(x) = x^{2} + a$ si $x \lt 1$, et $f(x) = 3x - 1$ si $x \ge 1$. Pour quelle valeur du réel $a$ la fonction $f$ est-elle continue en $1$ ?",
        "nature": "nombre",
        "reponses": ["1"],
        "placeholder": "un nombre",
        "acceptees": ["1", "1,0", "2-1"],
        "refusees": ["2", "0", "-1", "3"],
        "explication": r"""On compare la valeur en $1$ et les limites à gauche et à droite.

- $f(1) = 3 \times 1 - 1 = 2$, et la limite à droite vaut aussi $2$ ;
- limite à gauche : $\lim\limits_{x \to 1^{-}} \left(x^{2} + a\right) = 1 + a$.

Continuité en $1$ : $1 + a = 2$.

::: resultat
$a = 1$
:::

::: attention Erreur fréquente
Répondre $2$ : c'est la valeur $f(1)$, pas celle du paramètre $a$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Fonctions continues usuelles",
        "partie": "Fonction continue",
        "enonce": r"Cocher les fonctions **continues sur $\mathbb{R}$**.",
        "choix": [
            r"$x \mapsto x^{3} - 2x$",
            r"$x \mapsto e^{-x^{2}}$",
            r"$x \mapsto |x - 1|$",
            r"$x \mapsto E(x)$ (partie entière)",
            r"$x \mapsto \dfrac{1}{x^{2} + 1}$",
            r"$x \mapsto \sqrt{x}$",
        ],
        "bonnes": [0, 1, 2, 4],
        "explication": r"""- Polynôme : continu sur $\mathbb{R}$.
- $e^{-x^{2}}$ : composée de fonctions continues.
- $|x - 1|$ : la valeur absolue est continue (même si elle n'est pas dérivable en $1$).
- Partie entière : elle saute à chaque entier, elle n'est pas continue.
- $\dfrac{1}{x^{2} + 1}$ : quotient de fonctions continues, et le dénominateur ne s'annule jamais.
- $\sqrt{x}$ : elle n'est définie que sur $[0\,;+\infty[$, donc pas continue sur $\mathbb{R}$ tout entier.

::: resultat
Continues sur $\mathbb{R}$ : $x^{3} - 2x$, $e^{-x^{2}}$, $|x - 1|$ et $\dfrac{1}{x^{2} + 1}$.
:::""",
    },
    {
        "id": "a5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Prolongement par continuité",
        "partie": "Fonction continue",
        "enonce": r"$f(x) = \dfrac{x^{2} - 5x + 6}{x - 2}$ n'est pas définie en $2$. Quelle valeur faut-il donner à $f(2)$ pour prolonger $f$ par continuité en $2$ ?",
        "nature": "nombre",
        "reponses": ["-1"],
        "placeholder": "un nombre",
        "acceptees": ["-1", "-1,0", "2-3"],
        "refusees": ["1", "0", "3", "-3"],
        "explication": r"""On cherche la **limite** de $f$ en $2$ (forme $\frac{0}{0}$) : on factorise le numérateur, qui s'annule en $2$.

$$
\begin{aligned}
\frac{x^{2} - 5x + 6}{x - 2} &= \frac{(x - 2)(x - 3)}{x - 2} \\
&= x - 3 \quad \text{pour } x \neq 2
\end{aligned}
$$

Donc $\lim\limits_{x \to 2} f(x) = 2 - 3 = -1$.

::: resultat
On pose $f(2) = -1$ : la fonction prolongée est continue en $2$.
:::

::: attention Erreur fréquente
Répondre $0$ en remplaçant dans le numérateur : il faut la limite du **quotient**, pas la valeur du numérateur.
:::""",
    },

    # ================================================================ quiz 2 : suites et TVI
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Théorème des valeurs intermédiaires",
        "partie": "Théorème des valeurs intermédiaires",
        "enonce": r"$f$ est continue sur $[0\,;4]$, avec $f(0) = -2$ et $f(4) = 3$. L'équation $f(x) = 1$ admet :",
        "choix": [
            r"au moins une solution dans $[0\,;4]$",
            r"exactement une solution dans $[0\,;4]$",
            r"aucune solution dans $[0\,;4]$",
            r"on ne peut rien dire",
        ],
        "bonne": 0,
        "explication": r"""**Théorème des valeurs intermédiaires** : $f$ est continue sur $[0\,;4]$ et $1$ est compris entre $f(0) = -2$ et $f(4) = 3$.

Il garantit **au moins une** solution. Sans la stricte monotonie, il peut y en avoir plusieurs : la courbe peut monter, redescendre et remonter.

::: resultat
Au moins une solution dans $[0\,;4]$.
:::

::: attention Erreur fréquente
Conclure « exactement une » : l'unicité exige que $f$ soit **strictement monotone**.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "saisie",
        "niveau": "Découverte",
        "theme": "Image d'une suite convergente",
        "partie": "Continuité et suites",
        "enonce": r"La suite $(u_n)$ converge vers $2$, et $f(x) = x^{2} + 1$. Donner la limite de la suite $\big(f(u_n)\big)$.",
        "nature": "nombre",
        "reponses": ["5"],
        "placeholder": "un nombre",
        "acceptees": ["5", "5,0", "2^2+1"],
        "refusees": ["2", "4", "3", "1"],
        "explication": r"""$f$ est un polynôme, donc **continue** en $2$ : si $u_n \to 2$, alors $f(u_n) \to f(2)$.

$$f(2) = 2^{2} + 1 = 5$$

::: resultat
$\lim\limits_{n \to +\infty} f(u_n) = 5$
:::

::: attention Erreur fréquente
Répondre $2$ : c'est la limite de $(u_n)$, pas celle de $\big(f(u_n)\big)$.
:::""",
    },
    {
        "id": "b3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Hypothèses du TVI",
        "partie": "Théorème des valeurs intermédiaires",
        "enonce": r"La fonction $x \mapsto \dfrac{1}{x}$ prend des valeurs de signes contraires en $-1$ et en $1$ ; elle s'annule donc sur $[-1\,;1]$.",
        "reponse": False,
        "explication": r"""Le TVI exige une fonction **continue sur tout l'intervalle**. Or $x \mapsto \dfrac{1}{x}$ n'est pas définie en $0$, qui est dans $[-1\,;1]$ : sa courbe saute de $-\infty$ à $+\infty$.

D'ailleurs $\dfrac{1}{x}$ ne vaut jamais $0$.

::: resultat
Faux : le TVI ne s'applique pas, la fonction n'est pas continue sur $[-1\,;1]$.
:::

::: attention Erreur fréquente
Appliquer le TVI sans vérifier la continuité sur **tout** l'intervalle.
:::""",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Rédaction du corollaire",
        "partie": "Théorème des valeurs intermédiaires",
        "enonce": r"Remettre dans l'ordre la rédaction : l'équation $x^{3} + 2x - 1 = 0$ a une unique solution $\alpha$ dans $[0\,;1]$. On note $f(x) = x^{3} + 2x - 1$.",
        "etapes": [
            r"$f$ est dérivable sur $[0\,;1]$ et $f'(x) = 3x^{2} + 2 \gt 0$.",
            r"Donc $f$ est continue et strictement croissante sur $[0\,;1]$.",
            r"$f(0) = -1 \lt 0$ et $f(1) = 2 \gt 0$ : $0$ est compris entre $f(0)$ et $f(1)$.",
            r"D'après le corollaire du TVI, $f(x) = 0$ a une unique solution $\alpha$ dans $[0\,;1]$.",
        ],
        "explication": r"""Rédaction type : **hypothèses** (continuité et stricte monotonie, tirées de la dérivée), puis **valeurs aux bornes**, puis **conclusion** en citant le corollaire du TVI.

::: resultat
Dérivée → continue et strictement croissante → $0$ entre $f(0)$ et $f(1)$ → unique solution.
:::

::: attention Erreur fréquente
Oublier la stricte monotonie : sans elle, le TVI donne une solution, mais pas son unicité.
:::""",
    },
    {
        "id": "b5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Théorème du point fixe",
        "partie": "Continuité et suites",
        "enonce": r"$u_0 = 1$ et $u_{n+1} = \dfrac{6}{1 + u_n}$. On admet que $(u_n)$ converge vers un réel $\ell \gt 0$ (figure). Donner $\ell$.",
        "figure": "b5_enonce",
        "nature": "nombre",
        "reponses": ["2"],
        "placeholder": "un nombre",
        "acceptees": ["2", "2,0", "6/3"],
        "refusees": ["-3", "1", "3", "6"],
        "explication": r"""$f : x \mapsto \dfrac{6}{1 + x}$ est continue sur $]-1\,;+\infty[$ : la limite est un **point fixe**, $f(\ell) = \ell$.

$$
\begin{aligned}
\frac{6}{1 + \ell} = \ell &\iff \ell + \ell^{2} = 6 \\
&\iff \ell^{2} + \ell - 6 = 0 \\
&\iff (\ell - 2)(\ell + 3) = 0
\end{aligned}
$$

On garde la solution compatible avec $\ell \gt 0$.

::: resultat
$\ell = 2$
:::

::: attention Erreur fréquente
Garder $-3$ : tous les termes sont positifs, la limite ne peut pas être négative.
:::""",
        "figure_corrige": "b5_corrige",
    },

    # ================================================================ quiz 3 : dichotomie et méthodes du bac
    {
        "id": "c1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Dichotomie",
        "partie": "Méthode par dichotomie",
        "enonce": r"À chaque étape de la méthode par dichotomie, l'amplitude de l'intervalle qui contient la solution est divisée par $2$.",
        "reponse": True,
        "explication": r"""À chaque étape, on coupe l'intervalle $[a\,;b]$ en son **milieu** $m = \dfrac{a + b}{2}$ et on garde la moitié où $f$ change de signe.

Après $n$ étapes, l'amplitude vaut $\dfrac{b - a}{2^{n}}$.

::: resultat
Vrai : l'amplitude est divisée par $2$ à chaque étape.
:::""",
    },
    {
        "id": "c2",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Une étape de dichotomie",
        "partie": "Méthode par dichotomie",
        "enonce": r"On cherche la solution de $x^{2} - 2 = 0$ dans $[1\,;2]$ par dichotomie. Après la première étape, la solution est dans l'intervalle :",
        "choix": [r"$[1\,;1{,}5]$", r"$[1{,}5\,;2]$", r"$[1\,;2]$", r"$[1{,}25\,;1{,}5]$"],
        "bonne": 0,
        "explication": r"""On calcule la valeur au milieu $m = 1{,}5$ et on compare les signes.

- $f(1) = 1 - 2 = -1 \lt 0$ ;
- $f(1{,}5) = 2{,}25 - 2 = 0{,}25 \gt 0$.

$f(1)$ et $f(1{,}5)$ sont de signes contraires : la solution est entre $1$ et $1{,}5$.

::: resultat
La solution ($\sqrt{2} \approx 1{,}414$) est dans $[1\,;1{,}5]$.
:::

::: attention Erreur fréquente
Garder la moitié où $f$ est positive : on garde la moitié où $f$ **change de signe**.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Nombre d'étapes",
        "partie": "Méthode par dichotomie",
        "enonce": r"On part d'un intervalle d'amplitude $1$. Combien d'étapes de dichotomie faut-il au minimum pour obtenir une amplitude **inférieure à $0{,}01$** ?",
        "nature": "nombre",
        "reponses": ["7"],
        "placeholder": "un entier",
        "acceptees": ["7"],
        "refusees": ["6", "100", "10", "8"],
        "explication": r"""Après $n$ étapes, l'amplitude vaut $\dfrac{1}{2^{n}}$. On cherche le premier $n$ tel que $\dfrac{1}{2^{n}} \lt 0{,}01$, c'est-à-dire $2^{n} \gt 100$.

$2^{6} = 64 \le 100$ et $2^{7} = 128 \gt 100$.

::: resultat
Il faut $7$ étapes.
:::

::: attention Erreur fréquente
Répondre $100$ en pensant qu'on retire $0{,}01$ à chaque étape : on **divise par $2$**, ce qui va beaucoup plus vite.
:::""",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Approfondissement",
        "theme": "Compter les solutions",
        "partie": "Méthodes du bac",
        "enonce": r"Voici la courbe de $f(x) = x^{3} - 3x$ sur $[-2{,}2\,;2{,}2]$ : $f(-1) = 2$, $f(1) = -2$ et $f(2{,}2) \approx 4{,}05$. Associer chaque équation à son nombre de solutions dans cet intervalle.",
        "figure": "c4_enonce",
        "gauche": [r"$f(x) = 5$", r"$f(x) = 3$", r"$f(x) = 2$", r"$f(x) = 0$"],
        "droite": ["aucune solution", "une solution", "deux solutions", "trois solutions"],
        "explication": r"""On trace la droite horizontale $y = k$ et on compte ses points communs avec la courbe ; on raisonne par intervalles de monotonie.

- $k = 5$ : au-dessus du maximum $f(2{,}2) \approx 4{,}05$, aucun point commun.
- $k = 3$ : la droite passe au-dessus de la bosse ($f(-1) = 2$) ; seule la dernière branche, croissante de $-2$ à $4{,}05$, l'atteint.
- $k = 2$ : la droite touche la bosse en $x = -1$ et coupe la dernière branche en $x = 2$.
- $k = 0$ : trois solutions, $-\sqrt{3}$, $0$ et $\sqrt{3}$.

::: resultat
$f(x) = 5$ : aucune ; $f(x) = 3$ : une ; $f(x) = 2$ : deux ; $f(x) = 0$ : trois.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Corollaire sur un intervalle ouvert",
        "partie": "Méthodes du bac",
        "enonce": r"$f$ est continue et strictement croissante sur $\mathbb{R}$, avec $\lim\limits_{x \to -\infty} f(x) = -1$ et $\lim\limits_{x \to +\infty} f(x) = 3$. Cocher les affirmations **vraies**.",
        "choix": [
            r"L'équation $f(x) = 0$ a une unique solution.",
            r"L'équation $f(x) = 3$ a une solution.",
            r"L'équation $f(x) = 2$ a une unique solution.",
            r"L'équation $f(x) = -2$ a une solution.",
            r"$f$ prend la valeur $1$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""$f$ est continue et strictement croissante : elle prend **une fois et une seule** chaque valeur strictement comprise entre ses limites, $-1$ et $3$.

- $0$, $2$ et $1$ sont dans $]-1\,;3[$ : une unique solution chacune.
- $3$ est une limite : comme $f$ est strictement croissante, $f(x) \lt 3$ pour tout $x$ ; $3$ n'est jamais atteint.
- $-2 \lt -1$ : jamais atteint.

::: resultat
Vraies : $f(x) = 0$ et $f(x) = 2$ ont une unique solution, et $f$ prend la valeur $1$.
:::

::: attention Erreur fréquente
Croire qu'une limite est atteinte : $3$ est approché, jamais égalé.
:::""",
    },
]

# Quiz 4 « Exercice complet » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice83", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}
_P = _CHAPITRE["parties"]

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Fonctions continues",
        "intro": "Reconnaître une fonction continue, étudier un raccord et prolonger par continuité.",
        "duree": 6,
        "parties": _P[0:1],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Suites et théorème des valeurs intermédiaires",
        "intro": "Continuité et suites, théorème des valeurs intermédiaires et sa rédaction.",
        "duree": 6,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Dichotomie et méthodes du bac",
        "intro": "Approcher une solution par dichotomie et compter les solutions d'une équation.",
        "duree": 6,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
