# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Procédés sommatoires discrets » (MPSI, notion 476).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (sommes partielles d'une combinaison de séries géométriques, télescopage divergent,
télescopage de 1/(n(n + 3)), natures par équivalents et encadrements, vérifications de comparaisons ; modules et
convergence absolue, sommes partielles dans le plan complexe, reste d'une série alternée, variations de √t/(t + 4) ;
famille double 1/(3ᵖ4^q), sommes de lignes infinies, produit de Cauchy, choix de l'outil, contre-exemple de Fubini ;
épreuve : autour de la raison 1/3).
Vérifications : verif_quiz.py (sommes exactes avec sympy, sommes partielles en fractions exactes, équivalents par
limites, affirmations générales réfutées par contre-exemple).
Parties = sections I à VII du cours (cours_477.txt) ; quiz _P[0:2], _P[2:4], _P[4:7].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Consigne du 04/12 : les choix sont mélangés à l'affichage, aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_476", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 476,
    "titre": "Procédés sommatoires discrets",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : séries numériques, termes positifs
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Linéarité et séries géométriques",
        "partie": _P[0],
        "enonce": r"Que vaut $\displaystyle\sum_{n=0}^{+\infty} \frac{2^n + (-1)^n}{5^n}$ ?",
        "choix": [r"$\dfrac{5}{2}$", r"$\dfrac{5}{3}$", r"$\dfrac{35}{12}$", r"La série diverge."],
        "bonne": 0,
        "explication": r"""1. **Couper en deux** : $\dfrac{2^n + (-1)^n}{5^n} = \left(\dfrac{2}{5}\right)^n + \left(-\dfrac{1}{5}\right)^n$, terme général de deux séries géométriques de raisons de module strictement inférieur à $1$, donc convergentes ; par linéarité, la série converge.
2. **Les deux sommes** : $\dfrac{1}{1 - 2/5} = \dfrac{5}{3}$ et $\dfrac{1}{1 + 1/5} = \dfrac{5}{6}$ (figure).
3. **Le total** : $\dfrac{5}{3} + \dfrac{5}{6} = \dfrac{15}{6} = \dfrac{5}{2}$.

::: resultat
$\displaystyle\sum_{n=0}^{+\infty} \frac{2^n + (-1)^n}{5^n} = \dfrac{5}{2}$.
:::

::: attention Erreur fréquente
Écrire $\dfrac{1}{1 - 1/5}$ pour la raison $-\dfrac{1}{5}$ (on trouverait $\dfrac{35}{12}$) : la formule est $\dfrac{1}{1 - q}$ avec $q = -\dfrac{1}{5}$, soit $\dfrac{1}{1 + 1/5}$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Terme général et convergence",
        "partie": _P[0],
        "enonce": r"La série $\sum_{n \ge 1} \left(\sqrt[3]{n + 1} - \sqrt[3]{n}\right)$ converge, puisque son terme général tend vers $0$.",
        "reponse": False,
        "explication": r"""1. **Télescopage** : $S_N = \displaystyle\sum_{n=1}^{N} \left(\sqrt[3]{n + 1} - \sqrt[3]{n}\right) = \sqrt[3]{N + 1} - 1$.
2. **Limite** : $S_N \longrightarrow +\infty$, donc la série diverge ; c'est le lien suite-série : elle a la nature de la suite $\left(\sqrt[3]{n}\right)$ (figure).
3. **Le terme général** : il tend bien vers $0$, car $\sqrt[3]{n + 1} - \sqrt[3]{n} \sim \dfrac{1}{3n^{2/3}}$ ; mais cette condition est seulement **nécessaire**.

::: resultat
Faux : le terme général tend vers $0$, mais $S_N = \sqrt[3]{N + 1} - 1 \longrightarrow +\infty$.
:::

::: attention Erreur fréquente
Prendre « $u_n \longrightarrow 0$ » pour un critère de convergence : il permet seulement d'écarter la divergence grossière.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Télescopage",
        "partie": _P[0],
        "enonce": r"Calculer $\displaystyle\sum_{n=1}^{+\infty} \frac{1}{n(n + 3)}$.",
        "nature": "nombre",
        "reponses": ["11/18"],
        "acceptees": ["11/18", "22/36"],
        "refusees": ["11/6", "1/3", "1/4"],
        "placeholder": "fraction",
        "explication": r"""1. **Décomposer** : $\dfrac{1}{n(n + 3)} = \dfrac{1}{3}\left(\dfrac{1}{n} - \dfrac{1}{n + 3}\right)$.
2. **Télescoper** : dans $S_N$, chaque $\dfrac{1}{m}$ avec $4 \le m \le N$ apparaît une fois avec le signe $+$ et une fois avec le signe $-$ : $S_N = \dfrac{1}{3}\left(1 + \dfrac{1}{2} + \dfrac{1}{3} - \dfrac{1}{N + 1} - \dfrac{1}{N + 2} - \dfrac{1}{N + 3}\right)$ (figure).
3. **Limite** : $S_N \longrightarrow \dfrac{1}{3} \times \dfrac{11}{6} = \dfrac{11}{18}$.

::: resultat
$\displaystyle\sum_{n=1}^{+\infty} \frac{1}{n(n + 3)} = \dfrac{11}{18}$.
:::

::: attention Erreur fréquente
Oublier le facteur $\dfrac{1}{3}$ de la décomposition ($\dfrac{11}{6}$), ou ne garder qu'un terme survivant : les trois termes $1$, $\dfrac{1}{2}$ et $\dfrac{1}{3}$ restent.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Nature d'une série à termes positifs",
        "partie": _P[1],
        "enonce": r"Associer chaque série, dont on donne le terme général pour $n \ge 1$, à sa nature et à sa justification.",
        "gauche": [r"$\dfrac{n + 1}{n^3 + 2}$", r"$\dfrac{1}{\sqrt{n} + 3}$", r"$\dfrac{3 + \sin n}{n^2}$", r"$\dfrac{n}{2n + 7}$"],
        "droite": [
            r"converge : terme équivalent à $\dfrac{1}{n^2}$",
            r"diverge : terme équivalent à $\dfrac{1}{\sqrt{n}}$",
            r"converge : terme compris entre $0$ et $\dfrac{4}{n^2}$",
            r"diverge grossièrement",
        ],
        "explication": r"""1. **Équivalents** (termes positifs) : $\dfrac{n + 1}{n^3 + 2} \sim \dfrac{1}{n^2}$ et $\dfrac{1}{\sqrt{n} + 3} \sim \dfrac{1}{\sqrt{n}}$ ; par les séries de Riemann, la première converge ($2 \gt 1$), la seconde diverge ($\frac{1}{2} \le 1$).
2. **Encadrement** : $0 \le \dfrac{3 + \sin n}{n^2} \le \dfrac{4}{n^2}$, et la comparaison conclut à la convergence (figure).
3. **Divergence grossière** : $\dfrac{n}{2n + 7} \longrightarrow \dfrac{1}{2} \ne 0$.

::: resultat
$\dfrac{n + 1}{n^3 + 2}$ : équivalent à $\dfrac{1}{n^2}$ ; $\dfrac{1}{\sqrt{n} + 3}$ : équivalent à $\dfrac{1}{\sqrt{n}}$ ; $\dfrac{3 + \sin n}{n^2}$ : encadrement ; $\dfrac{n}{2n + 7}$ : divergence grossière.
:::

::: attention Erreur fréquente
Chercher un équivalent de $\dfrac{3 + \sin n}{n^2}$ : $3 + \sin n$ n'a pas de limite, il n'y a pas d'équivalent de la forme $\dfrac{c}{n^2}$ ; un encadrement suffit.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Comparaisons et comparaison série-intégrale",
        "partie": _P[1],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Si $0 \le u_n \le v_n$ pour tout $n$ et si $\sum u_n$ diverge, alors $\sum v_n$ diverge.",
            r"Si $u_n \ge 0$, $v_n \ge 0$, $u_n \sim v_n$ et si $\sum v_n$ converge, alors $\displaystyle\sum_{n=1}^{+\infty} u_n = \sum_{n=1}^{+\infty} v_n$.",
            r"La série $\sum_{n \ge 1} \dfrac{1}{\sqrt{n(n + 2)}}$ converge.",
            r"Pour tout $n \ge 1$, $\displaystyle\sum_{k=1}^{n} \frac{1}{k^4} \le \frac{4}{3}$.",
            r"$\displaystyle\sum_{k=1}^{n} \frac{1}{\sqrt[3]{k}} \sim \frac{3}{2}\,n^{2/3}$ quand $n \to +\infty$.",
        ],
        "bonnes": [0, 3, 4],
        "explication": r"""1. **Comparaison** : si $\sum v_n$ convergeait, $\sum u_n$ convergerait aussi ; par contraposée, la divergence se transmet de $u$ à $v$. En revanche, $\dfrac{1}{\sqrt{n(n + 2)}} \sim \dfrac{1}{n}$ : la série diverge.
2. **Comparaison série-intégrale** : pour $k \ge 2$, $\dfrac{1}{k^4} \le \displaystyle\int_{k-1}^{k} \frac{\mathrm{d}t}{t^4}$, d'où $\displaystyle\sum_{k=1}^{n} \frac{1}{k^4} \le 1 + \int_1^{n} \frac{\mathrm{d}t}{t^4} \le 1 + \frac{1}{3}$ ; de même, $t \mapsto t^{-1/3}$ décroît et $\displaystyle\sum_{k=1}^{n} k^{-1/3} \sim \int_1^{n} t^{-1/3}\,\mathrm{d}t \sim \frac{3}{2}\,n^{2/3}$ (figure).
3. **Même nature, pas même somme** : $\dfrac{1}{n(n + 1)} \sim \dfrac{1}{n^2}$, mais les sommes valent $1$ et $\dfrac{\pi^2}{6}$.

::: resultat
Justes : la divergence transmise par comparaison, la majoration par $\dfrac{4}{3}$ et l'équivalent $\dfrac{3}{2}\,n^{2/3}$.
:::

::: attention Erreur fréquente
Confondre « même nature » et « même somme » : des termes généraux équivalents donnent des séries de même nature, pas des sommes égales.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : convergence absolue, séries alternées
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Reconnaître la convergence absolue",
        "partie": _P[2],
        "enonce": r"Laquelle de ces séries est absolument convergente ?",
        "choix": [
            r"$\displaystyle\sum_{n \ge 0} \frac{\cos(3n)}{n^2 + 1}$",
            r"$\displaystyle\sum_{n \ge 1} \frac{i^n}{n}$",
            r"$\displaystyle\sum_{n \ge 0} \frac{(-1)^n n}{n + 1}$",
            r"$\displaystyle\sum_{n \ge 0} \frac{(-1)^n}{2n + 1}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Passer au module** : $\left|\dfrac{\cos(3n)}{n^2 + 1}\right| \le \dfrac{1}{n^2 + 1} \le \dfrac{1}{n^2}$ pour $n \ge 1$, terme d'une série de Riemann convergente (figure).
2. **Les modules divergents** : $\left|\dfrac{i^n}{n}\right| = \dfrac{1}{n}$ et $\left|\dfrac{(-1)^n}{2n + 1}\right| \sim \dfrac{1}{2n}$ : ces séries ne convergent pas absolument (elles convergent pourtant).
3. **La divergence grossière** : $\dfrac{(-1)^n n}{n + 1}$ ne tend pas vers $0$.

::: resultat
$\displaystyle\sum \frac{\cos(3n)}{n^2 + 1}$ est absolument convergente.
:::

::: attention Erreur fréquente
Confondre convergence et convergence absolue : $\sum \dfrac{(-1)^n}{2n + 1}$ converge par le théorème des séries alternées, mais la série des modules diverge.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Série de nombres complexes",
        "partie": _P[2],
        "enonce": r"La série $\sum_{n \ge 1} \dfrac{\mathrm{e}^{in}}{n\sqrt{n}}$ converge.",
        "reponse": True,
        "explication": r"""1. **Le module** : $\left|\dfrac{\mathrm{e}^{in}}{n\sqrt{n}}\right| = \dfrac{1}{n^{3/2}}$.
2. **Riemann** : $\dfrac{3}{2} \gt 1$, donc la série des modules converge : la série converge absolument (figure).
3. **Conclure** : dans $\mathbb{C}$, la convergence absolue entraîne la convergence.

::: resultat
Vrai : la série converge absolument, donc converge.
:::

::: attention Erreur fréquente
Chercher un théorème des séries alternées pour $\dfrac{\cos n}{n^{3/2}}$ ou $\dfrac{\sin n}{n^{3/2}}$ : ces termes ne sont pas alternés ; la convergence absolue règle tout.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Majorer le reste",
        "partie": _P[3],
        "enonce": r"On note $R_N = \displaystyle\sum_{n=N+1}^{+\infty} \frac{(-1)^n}{n^3}$ le reste d'ordre $N$ de la série $\sum_{n \ge 1} \dfrac{(-1)^n}{n^3}$. Quel est le plus petit entier $N$ pour lequel le théorème des séries alternées garantit $|R_N| \le 10^{-3}$ ?",
        "nature": "nombre",
        "reponses": ["9"],
        "acceptees": ["9"],
        "refusees": ["10", "999", "3"],
        "tolerance": 0,
        "placeholder": "entier",
        "explication": r"""1. **Les hypothèses** : $\left(\dfrac{1}{n^3}\right)$ décroît vers $0$, donc le théorème s'applique et $|R_N| \le \dfrac{1}{(N + 1)^3}$, le premier terme négligé.
2. **La condition** : $\dfrac{1}{(N + 1)^3} \le 10^{-3}$ équivaut à $(N + 1)^3 \ge 1000$, soit $N + 1 \ge 10$ (figure).
3. **Conclure** : le plus petit entier est $N = 9$ : la somme partielle $S_9$ approche la somme à $10^{-3}$ près.

::: resultat
$N = 9$.
:::

::: attention Erreur fréquente
Majorer le reste par le dernier terme gardé, $\dfrac{1}{N^3}$ (on trouverait $10$) : c'est le **premier terme négligé**, d'indice $N + 1$, qui majore le reste.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Appliquer le théorème des séries alternées",
        "partie": _P[3],
        "enonce": r"Remettre dans l'ordre l'étude de la série $\sum_{n \ge 1} (-1)^n \dfrac{\sqrt{n}}{n + 4}$.",
        "etapes": [
            r"Écrire le terme général $(-1)^n a_n$, avec $a_n = \dfrac{\sqrt{n}}{n + 4} \ge 0.$",
            r"Limite : $a_n \sim \dfrac{1}{\sqrt{n}}$, donc $a_n \longrightarrow 0.$",
            r"Décroissance : $f(t) = \dfrac{\sqrt{t}}{t + 4}$ vérifie $f'(t) = \dfrac{4 - t}{2\sqrt{t}\,(t + 4)^2} \le 0$ pour $t \ge 4.$",
            r"Conclure par le théorème des séries alternées, appliqué à partir du rang $n = 4.$",
        ],
        "explication": r"""1. **La forme alternée** : le signe est porté par $(-1)^n$, et $a_n \ge 0$.
2. **Les deux hypothèses** : $a_n \longrightarrow 0$ et $(a_n)$ décroît à partir du rang $4$ ; elle croît avant ($a_1 = \dfrac{1}{5}$, $a_4 = \dfrac{1}{4}$), ce que montre le signe de $f'$ (figure).
3. **Conclure** : les premiers termes ne changent pas la nature ; le théorème appliqué à partir du rang $4$ donne la convergence. La convergence n'est pas absolue, car $a_n \sim \dfrac{1}{\sqrt{n}}$.

::: resultat
Forme alternée, limite nulle, décroissance à partir du rang $4$, théorème des séries alternées : la série converge, sans converger absolument.
:::

::: attention Erreur fréquente
Affirmer que $(a_n)$ décroît dès $n = 1$ : elle croît jusqu'à $n = 4$ ; il faut appliquer le théorème à partir du rang où la décroissance commence.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Convergence absolue et séries alternées",
        "partie": _P[2],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Si $\sum u_n$ converge absolument et si $(v_n)$ est bornée, alors $\sum u_n v_n$ converge absolument.",
            r"Si $u_n \sim v_n$ et si $\sum v_n$ converge, alors $\sum u_n$ converge.",
            r"Si $\sum |u_n|$ diverge, alors $\sum u_n$ diverge.",
            r"Si $(a_n)$ est décroissante de limite nulle, alors $0 \le \displaystyle\sum_{n=0}^{+\infty} (-1)^n a_n \le a_0$.",
            r"Si $\sum u_n$ converge absolument, alors $\sum u_n^2$ converge.",
        ],
        "bonnes": [0, 3, 4],
        "explication": r"""1. **Domination** : si $|v_n| \le M$, alors $|u_nv_n| \le M|u_n|$ ; et comme $u_n \longrightarrow 0$, on a $|u_n| \le 1$ à partir d'un rang, d'où $u_n^2 \le |u_n|$ : les deux séries convergent absolument.
2. **Séries alternées** : la somme est du signe de son premier terme $a_0 \ge 0$ et majorée en valeur absolue par lui (figure).
3. **Contre-exemples** : avec $v_n = \dfrac{(-1)^n}{\sqrt[3]{n}}$ et $u_n = v_n + \dfrac{1}{n^{2/3}} \sim v_n$, $\sum v_n$ converge mais $\sum u_n$ diverge ; $\sum \dfrac{(-1)^n}{n + 1}$ converge alors que la série des modules diverge.

::: resultat
Justes : le produit par une suite bornée, l'encadrement $0 \le S \le a_0$ et la convergence de $\sum u_n^2$.
:::

::: attention Erreur fréquente
Utiliser des équivalents pour une série dont le terme général change de signe : ils ne conservent la nature que pour des termes de signe constant.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : familles sommables, méthode
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Fubini pour une famille positive",
        "partie": _P[4],
        "enonce": r"Que vaut $\displaystyle\sum_{(p, q) \in \mathbb{N}^2} \frac{1}{3^p\,4^q}$ ?",
        "choix": [r"$2$", r"$\dfrac{17}{6}$", r"$\dfrac{12}{11}$", r"$\dfrac{1}{6}$"],
        "bonne": 0,
        "explication": r"""1. **Famille positive** : le théorème de Fubini s'applique sans condition préalable, la somme étant calculée dans $[0\,;+\infty]$.
2. **Sommer par lignes** : à $p$ fixé, $\displaystyle\sum_{q=0}^{+\infty} \frac{1}{3^p\,4^q} = \frac{1}{3^p} \times \frac{4}{3}$ (figure).
3. **Sommer les lignes** : $\dfrac{4}{3}\displaystyle\sum_{p=0}^{+\infty} \frac{1}{3^p} = \frac{4}{3} \times \frac{3}{2} = 2$.

::: resultat
$\displaystyle\sum_{(p, q) \in \mathbb{N}^2} \frac{1}{3^p\,4^q} = 2$.
:::

::: attention Erreur fréquente
Additionner les deux sommes géométriques ($\dfrac{3}{2} + \dfrac{4}{3} = \dfrac{17}{6}$), ne sommer que la diagonale $p = q$ ($\dfrac{12}{11}$), ou faire partir les indices de $1$ ($\dfrac{1}{6}$).
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Sommabilité d'une famille double",
        "partie": _P[4],
        "enonce": r"La famille $\left(\dfrac{1}{p\,q^2}\right)_{(p, q) \in (\mathbb{N}^*)^2}$ est sommable.",
        "reponse": False,
        "explication": r"""1. **Famille positive** : sa somme existe dans $[0\,;+\infty]$ et se calcule par Fubini, sans condition.
2. **Les lignes** : à $p$ fixé, $\displaystyle\sum_{q=1}^{+\infty} \frac{1}{p\,q^2} = \frac{\zeta(2)}{p}$, avec $\zeta(2) = \displaystyle\sum_{q=1}^{+\infty} \frac{1}{q^2}$ (figure).
3. **La somme des lignes** : $\zeta(2)\displaystyle\sum_{p=1}^{+\infty} \frac{1}{p} = +\infty$ (série harmonique) : la famille n'est pas sommable.

::: resultat
Faux : la somme de la famille vaut $+\infty$.
:::

::: attention Erreur fréquente
Conclure à la sommabilité parce que chaque ligne a une somme finie : il faut encore que la somme des sommes de lignes soit finie.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Produit de Cauchy",
        "partie": _P[5],
        "enonce": r"On pose, pour $n \in \mathbb{N}$, $c_n = \displaystyle\sum_{k=0}^{n} \left(-\frac{1}{2}\right)^k \left(\frac{1}{4}\right)^{n-k}$. Calculer $\displaystyle\sum_{n=0}^{+\infty} c_n$.",
        "nature": "nombre",
        "reponses": ["8/9"],
        "acceptees": ["8/9"],
        "refusees": ["8/3", "2", "2/3"],
        "placeholder": "fraction",
        "explication": r"""1. **Reconnaître** : $(c_n)$ est le produit de Cauchy des séries $\sum \left(-\frac{1}{2}\right)^k$ et $\sum \left(\frac{1}{4}\right)^m$, toutes deux absolument convergentes (raisons de module strictement inférieur à $1$).
2. **Les deux sommes** : $\dfrac{1}{1 + 1/2} = \dfrac{2}{3}$ et $\dfrac{1}{1 - 1/4} = \dfrac{4}{3}$ (figure).
3. **Le produit** : $\displaystyle\sum_{n=0}^{+\infty} c_n = \frac{2}{3} \times \frac{4}{3} = \frac{8}{9}$.

::: resultat
$\displaystyle\sum_{n=0}^{+\infty} c_n = \dfrac{8}{9}$.
:::

::: attention Erreur fréquente
Oublier le signe de la raison $-\dfrac{1}{2}$ ($2 \times \dfrac{4}{3} = \dfrac{8}{3}$), ou additionner les deux sommes au lieu de les multiplier ($2$).
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Choisir l'outil",
        "partie": _P[6],
        "enonce": r"Associer chaque série à sa nature et au premier argument qui conclut.",
        "gauche": [
            r"$\displaystyle\sum_{n \ge 0} \frac{n^2 + 1}{2n^2 + 3}$",
            r"$\displaystyle\sum_{n \ge 1} \left(\frac{1}{\sqrt{n}} - \frac{1}{\sqrt{n + 1}}\right)$",
            r"$\displaystyle\sum_{n \ge 2} \frac{(\ln n)^2}{n^{3/2}}$",
            r"$\displaystyle\sum_{n \ge 1} \frac{(-1)^n}{\sqrt[3]{n}}$",
        ],
        "droite": [
            r"diverge grossièrement",
            r"converge, de somme $1$ (télescopage)",
            r"converge : $n^{5/4}u_n \longrightarrow 0$",
            r"converge sans converger absolument",
        ],
        "explication": r"""1. **Le terme général d'abord** : $\dfrac{n^2 + 1}{2n^2 + 3} \longrightarrow \dfrac{1}{2} \ne 0$, divergence grossière.
2. **Télescopage** : $S_N = 1 - \dfrac{1}{\sqrt{N + 1}} \longrightarrow 1$.
3. **Termes positifs, puis signe alterné** : $n^{5/4} \times \dfrac{(\ln n)^2}{n^{3/2}} = \dfrac{(\ln n)^2}{n^{1/4}} \longrightarrow 0$, donc $u_n = o\left(\dfrac{1}{n^{5/4}}\right)$ et la série converge ; $\left(\dfrac{1}{\sqrt[3]{n}}\right)$ décroît vers $0$ : théorème des séries alternées, alors que $\sum \dfrac{1}{\sqrt[3]{n}}$ diverge (figure).

::: resultat
Divergence grossière ; télescopage, de somme $1$ ; règle $n^{5/4}u_n \longrightarrow 0$ ; séries alternées sans convergence absolue.
:::

::: attention Erreur fréquente
Majorer $\dfrac{(\ln n)^2}{n^{3/2}}$ par $\dfrac{1}{n^{3/2}}$ : c'est faux, $(\ln n)^2$ tend vers $+\infty$ ; il faut un exposant intermédiaire, strictement entre $1$ et $\dfrac{3}{2}$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Familles sommables",
        "partie": _P[5],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Si, pour tout $p$, $\sum_q u_{p,q}$ converge et si $\displaystyle\sum_p \left(\sum_{q=0}^{+\infty} u_{p,q}\right)$ converge, alors la famille $(u_{p,q})$ est sommable.",
            r"Pour une famille de réels positifs, on peut sommer par paquets avant d'avoir établi la sommabilité.",
            r"$\displaystyle\sum_{(p, q) \in (\mathbb{N}^*)^2} \frac{1}{p^2q^2} = \frac{\pi^4}{36}$",
            r"Le produit de Cauchy de deux séries convergentes est toujours une série convergente.",
            r"Si $(u_i)_{i \in I}$ est sommable et si $\sigma$ est une bijection de $I$ dans $I$, alors $(u_{\sigma(i)})_{i \in I}$ est sommable, de même somme.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Familles positives** : la somme existe dans $[0\,;+\infty]$, et paquets ou Fubini s'appliquent sans condition ; ainsi $\displaystyle\sum \frac{1}{p^2q^2} = \left(\sum_{p=1}^{+\infty} \frac{1}{p^2}\right)^2 = \left(\frac{\pi^2}{6}\right)^2 = \frac{\pi^4}{36}$. Une famille sommable se somme dans n'importe quel ordre : invariance par permutation.
2. **Un contre-exemple à Fubini** : $u_{p,p} = 1$, $u_{p,p+1} = -1$, les autres termes nuls ; chaque ligne a pour somme $0$, mais la colonne $q = 0$ a pour somme $1$ et les autres $0$ : les deux ordres donnent $0$ et $1$, et $\sum |u_{p,q}| = +\infty$ (figure).
3. **Produit de Cauchy** : pour $a_n = b_n = \dfrac{(-1)^n}{\sqrt[3]{n + 1}}$ (séries convergentes), $|c_n| \ge (n + 1)\left(\dfrac{2}{n + 2}\right)^{2/3} \longrightarrow +\infty$ : la série $\sum c_n$ diverge grossièrement.

::: resultat
Justes : les paquets sans condition pour une famille positive, la somme $\dfrac{\pi^4}{36}$ et l'invariance par permutation.
:::

::: attention Erreur fréquente
Appliquer Fubini à une famille de signe quelconque sans avoir vérifié $\sum |u_{p,q}| \lt +\infty$ : les deux ordres de sommation peuvent alors donner des résultats différents.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Séries numériques et séries à termes positifs",
        "intro": "Sommes géométriques, télescopage, terme général de limite nulle, comparaisons, équivalents, comparaison série-intégrale.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Convergence absolue et séries alternées",
        "intro": "Convergence absolue, séries de nombres complexes, théorème des séries alternées : hypothèses, signe et majoration du reste.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Familles sommables et choix de la méthode",
        "intro": "Familles de réels positifs, théorème de Fubini, produit de Cauchy, familles sommables de complexes, choix de l'outil pour la nature d'une série.",
        "duree": 9,
        "parties": _P[4:7],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
