# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Arithmétique dans l'ensemble des entiers relatifs » (MPSI, notion 464).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (division euclidienne d'un négatif sur une droite graduée, 84 et 126 en blocs
de 42, tableau d'Euclide, PGCD et PPCM par les valuations, divisibilité ; tableau des diviseurs, lemme de Gauss,
droite 9x + 14y = 1 et ses points entiers, combinaison qui élimine n², valuations ; restes des puissances de 3
modulo 8, horloge modulo 7, inverse modulo 25, cycle des puissances de 2 modulo 11, inverses modulo 15).
Vérifications : verif_quiz.py (calcul exact sur les entiers). Parties = sections I à V du cours (cours_465.txt) ;
quiz _P[0:2], _P[2:4], _P[4:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py) : −47 et 6, 84 et 126,
943 et 667, 24 et 36, n³ − n, 3b − 2c ; 360, 9x + 14y = 1, (n² + n) ∧ (2n + 1), 720 et 378 ; 3⁴⁰ modulo 8,
−23 ≡ 5 [7], inverse de 7 modulo 25, puissances de 2 modulo 11, 6 modulo 15, n⁷ − n, n² + 1 ; épreuve : le
couple (29, 12).
Consigne du 04/12 : les choix sont mélangés à l'affichage, aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_464", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 464,
    "titre": "Arithmétique dans l'ensemble des entiers relatifs",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : divisibilité, division euclidienne, PGCD
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Division euclidienne d'un négatif",
        "partie": _P[0],
        "enonce": r"Quels sont le quotient $q$ et le reste $r$ de la division euclidienne de $-47$ par $6$ ?",
        "choix": [r"$q = -8$ et $r = 1$", r"$q = -7$ et $r = -5$", r"$q = -7$ et $r = 5$", r"$q = 8$ et $r = 1$"],
        "bonne": 0,
        "explication": r"""1. **La condition sur le reste** : on cherche $-47 = 6q + r$ avec $0 \le r \lt 6$ ; le reste n'est jamais négatif.
2. **Encadrer par des multiples de $6$** : $6 \times (-8) = -48 \le -47 \lt -42 = 6 \times (-7)$ ; le quotient est le multiple **juste en dessous**, $q = -8$ (figure).
3. **Le reste** : $r = -47 - (-48) = 1$, et $0 \le 1 \lt 6$ : $-47 = 6 \times (-8) + 1$.

::: resultat
$q = -8$ et $r = 1$ : $-47 = 6 \times (-8) + 1$.
:::

::: attention Erreur fréquente
Diviser $47$ par $6$ ($47 = 6 \times 7 + 5$) puis changer les signes : $-47 = 6 \times (-7) - 5$ a un reste négatif, ce n'est **pas** la division euclidienne.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un PGCD",
        "partie": _P[1],
        "enonce": r"$84 \wedge 126 = 42$.",
        "reponse": True,
        "explication": r"""1. **Algorithme d'Euclide** : $126 = 1 \times 84 + 42$, puis $84 = 2 \times 42 + 0$ ; le dernier reste non nul est $42$.
2. **Contrôle par les facteurs premiers** : $84 = 2^2 \times 3 \times 7$ et $126 = 2 \times 3^2 \times 7$ ; on garde chaque facteur commun avec le plus petit exposant : $2 \times 3 \times 7 = 42$.
3. **Interprétation** : $84 = 2 \times 42$ et $126 = 3 \times 42$, avec $2 \wedge 3 = 1$ : on ne peut pas trouver de diviseur commun plus grand (figure).

::: resultat
Vrai : $84 \wedge 126 = 42$.
:::

::: attention Erreur fréquente
Prendre le plus grand exposant de chaque facteur : on obtient alors le PPCM, $2^2 \times 3^2 \times 7 = 252$, et non le PGCD.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Algorithme d'Euclide",
        "partie": _P[1],
        "enonce": r"Calculer $943 \wedge 667$ par l'algorithme d'Euclide.",
        "nature": "nombre",
        "reponses": ["23"],
        "acceptees": ["23"],
        "refusees": ["1", "46", "29", "41", "276"],
        "tolerance": 0,
        "placeholder": "PGCD",
        "explication": r"""1. **Le lemme clé** : si $a = bq + r$, alors $a \wedge b = b \wedge r$ ; on remplace le couple par un couple plus petit, jusqu'à un reste nul.
2. **Les divisions** : $943 = 1 \times 667 + 276$ ; $667 = 2 \times 276 + 115$ ; $276 = 2 \times 115 + 46$ ; $115 = 2 \times 46 + 23$ ; $46 = 2 \times 23 + 0$ (figure).
3. **Conclure et contrôler** : le dernier reste non nul est $23$ ; en effet $943 = 23 \times 41$ et $667 = 23 \times 29$, avec $41 \wedge 29 = 1$.

::: resultat
$943 \wedge 667 = 23$.
:::

::: attention Erreur fréquente
Répondre le dernier reste, $0$, ou l'avant-dernier diviseur, $46$ : le PGCD est le **dernier reste non nul**.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "PGCD et PPCM",
        "partie": _P[1],
        "enonce": r"Associer chaque expression à sa valeur ($k$ désigne un entier naturel non nul).",
        "gauche": [r"$24 \wedge 36$", r"$24 \vee 36$", r"$(-24) \wedge 0$", r"$7k \wedge 5k$"],
        "droite": [r"$12$", r"$72$", r"$24$", r"$k$"],
        "explication": r"""1. **Par les valuations** : $24 = 2^3 \times 3$ et $36 = 2^2 \times 3^2$ ; le PGCD prend les plus petits exposants, $2^2 \times 3 = 12$, le PPCM les plus grands, $2^3 \times 3^2 = 72$ ; contrôle : $12 \times 72 = 864 = 24 \times 36$ (figure).
2. **Avec $0$** : tout entier divise $0$, donc les diviseurs communs de $-24$ et $0$ sont ceux de $-24$ ; le plus grand est $|-24| = 24$.
3. **Facteur commun** : $7k \wedge 5k = k\,(7 \wedge 5) = k \times 1 = k$.

::: resultat
$24 \wedge 36 = 12$ ; $24 \vee 36 = 72$ ; $(-24) \wedge 0 = 24$ ; $7k \wedge 5k = k$.
:::

::: attention Erreur fréquente
Écrire $(-24) \wedge 0 = 0$ ou $-24$ : le PGCD est toujours positif, et $0$ n'est pas un « diviseur commun » de $-24$ et $0$ ($0$ ne divise que $0$).
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Divisibilité",
        "partie": _P[0],
        "enonce": r"Les lettres $a$, $b$, $c$ et $n$ désignent des entiers relatifs. Cocher les affirmations vraies.",
        "choix": [
            r"Pour tout $n$, $6$ divise $n^3 - n$.",
            r"Si $a \mid b$ et $a \mid c$, alors $a \mid 3b - 2c$.",
            r"Si $a \mid bc$, alors $a \mid b$ ou $a \mid c$.",
            r"Si $a \mid b$ et $b \mid a$, alors $a = b$.",
            r"Pour tout $n$, le reste de la division euclidienne de $n^2$ par $4$ vaut $0$ ou $1$.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Produits d'entiers consécutifs** : $n^3 - n = (n - 1)n(n + 1)$ contient un multiple de $2$ et un multiple de $3$, donc est divisible par $6$ (vrai) ; si $b = ak$ et $c = a\ell$, alors $3b - 2c = a(3k - 2\ell)$ (vrai).
2. **Contre-exemples** : $6 \mid 2 \times 3$, mais $6 \nmid 2$ et $6 \nmid 3$ (faux) ; $2 \mid -2$ et $-2 \mid 2$, mais $2 \ne -2$ : $a$ et $b$ sont seulement **associés**, $a = \pm b$ (faux).
3. **Selon la parité** : si $n = 2m$, $n^2 = 4m^2$ ; si $n = 2m + 1$, $n^2 = 4(m^2 + m) + 1$ ; le reste vaut $0$ ou $1$, jamais $2$ ni $3$ (vrai, figure).

::: resultat
Justes : $6$ divise $n^3 - n$ ; $a \mid b$ et $a \mid c$ entraînent $a \mid 3b - 2c$ ; $n^2$ a pour reste $0$ ou $1$ modulo $4$.
:::

::: attention Erreur fréquente
Utiliser « $a \mid bc \Rightarrow a \mid b$ ou $a \mid c$ » pour un $a$ quelconque : c'est vrai seulement si $a$ est **premier** (lemme d'Euclide).
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : premiers entre eux, nombres premiers
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Nombre de diviseurs",
        "partie": _P[3],
        "enonce": r"Combien l'entier $360$ a-t-il de diviseurs positifs ?",
        "choix": [r"$24$", r"$6$", r"$9$", r"$12$"],
        "bonne": 0,
        "explication": r"""1. **Décomposer** : $360 = 2^3 \times 3^2 \times 5$.
2. **Décrire les diviseurs** : ce sont les $2^i \times 3^j \times 5^k$ avec $0 \le i \le 3$, $0 \le j \le 2$ et $0 \le k \le 1$ : $4$ choix pour $i$, $3$ pour $j$, $2$ pour $k$ (figure).
3. **Compter** : $(3 + 1)(2 + 1)(1 + 1) = 4 \times 3 \times 2 = 24$.

::: resultat
$360$ a $24$ diviseurs positifs.
:::

::: attention Erreur fréquente
Multiplier les exposants ($3 \times 2 \times 1 = 6$) ou les additionner : on oublie l'exposant $0$, qui donne un choix de plus pour chaque facteur premier.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Lemme de Gauss",
        "partie": _P[2],
        "enonce": r"Si $a$, $b$, $c$ sont des entiers tels que $a \mid bc$ et $a \wedge b = 1$, alors $a \mid c$.",
        "reponse": True,
        "explication": r"""1. **Bézout** : $a \wedge b = 1$ donne des entiers $u$, $v$ tels que $au + bv = 1$.
2. **Multiplier par $c$** : $c = acu + bcv$ ; or $a \mid acu$ et $a \mid bc$, donc $a$ divise la somme, c'est-à-dire $c$.
3. **Exemple** : $9 \mid 4c$ et $9 \wedge 4 = 1$ imposent $9 \mid c$ ; sans l'hypothèse, $6 \mid 4 \times 3$ mais $6 \nmid 3$ (figure).

::: resultat
Vrai : c'est le lemme de Gauss.
:::

::: attention Erreur fréquente
Oublier l'hypothèse $a \wedge b = 1$ : sans elle, la conclusion est fausse, comme le montre $6 \mid 4 \times 3$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Équation diophantienne",
        "partie": _P[2],
        "enonce": r"Les solutions entières de $9x + 14y = 1$ sont les couples $(x_0 + 14k,\ y_0 - 9k)$, $k \in \mathbb{Z}$, où $(x_0, y_0)$ est la solution telle que $0 \le x_0 \le 13$. Que vaut $x_0$ ?",
        "nature": "nombre",
        "reponses": ["11"],
        "acceptees": ["11"],
        "refusees": ["-3", "3", "7", "2"],
        "tolerance": 0,
        "placeholder": "x₀",
        "explication": r"""1. **Ramener à une congruence** : $9x + 14y = 1$ impose $9x \equiv 1\ [14]$ ; on cherche $x$ entre $0$ et $13$.
2. **Essayer** : $9 \times 11 = 99 = 7 \times 14 + 1$, donc $x_0 = 11$ convient, et $y_0 = \dfrac{1 - 99}{14} = -7$ ; on vérifie $9 \times 11 + 14 \times (-7) = 99 - 98 = 1$.
3. **Toutes les solutions** : par le lemme de Gauss ($9 \wedge 14 = 1$), elles sont les $(11 + 14k,\ -7 - 9k)$ : des points de la droite régulièrement espacés (figure).

::: resultat
$x_0 = 11$ (et $y_0 = -7$).
:::

::: attention Erreur fréquente
Répondre $-3$ : le couple $(-3, 2)$ est bien une solution, mais elle correspond à $k = -1$ ; la question demande celle dont l'abscisse est entre $0$ et $13$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Prouver que deux entiers sont premiers entre eux",
        "partie": _P[2],
        "enonce": r"Soit $n \in \mathbb{N}$. Remettre dans l'ordre les étapes de la preuve : $n^2 + n$ et $2n + 1$ sont premiers entre eux.",
        "etapes": [
            r"Soit $d$ un diviseur commun positif de $n^2 + n$ et de $2n + 1.$",
            r"$d$ divise $2\left(n^2 + n\right) - n(2n + 1) = n.$",
            r"$d$ divise alors $(2n + 1) - 2n = 1.$",
            r"Donc $d = 1$ : $\left(n^2 + n\right) \wedge (2n + 1) = 1.$",
        ],
        "explication": r"""1. **Un diviseur commun** : on part d'un diviseur commun quelconque, pour montrer qu'il vaut $1$.
2. **Éliminer $n^2$** : une combinaison à coefficients entiers des deux nombres est encore divisible par $d$ ; $2(n^2 + n) - n(2n + 1) = n$ fait disparaître le terme de plus haut degré (figure).
3. **Éliminer $n$** : $(2n + 1) - 2 \times n = 1$ ; un diviseur positif de $1$ vaut $1$.

::: resultat
$\left(n^2 + n\right) \wedge (2n + 1) = 1$ pour tout $n \in \mathbb{N}$.
:::

::: attention Erreur fréquente
Vérifier sur quelques valeurs de $n$ et conclure : des exemples ne prouvent rien pour **tout** $n$ ; il faut un argument valable pour $n$ quelconque.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Valuations",
        "partie": _P[3],
        "enonce": r"On a $720 = 2^4 \times 3^2 \times 5$ et $378 = 2 \times 3^3 \times 7$. Cocher les affirmations vraies.",
        "choix": [
            r"$720 \wedge 378 = 18$.",
            r"$720 \vee 378 = 15\,120$.",
            r"$v_3(720 \times 378) = 5$.",
            r"$720$ divise $378^2$.",
            r"Le plus petit entier $k \ge 1$ tel que $720k$ soit le carré d'un entier est $20$.",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **PGCD et PPCM** : plus petits exposants, $2^1 \times 3^2 = 18$ (vrai) ; plus grands exposants, $2^4 \times 3^3 \times 5 \times 7 = 15\,120$ (vrai) ; contrôle : $18 \times 15\,120 = 272\,160 = 720 \times 378$ (figure).
2. **Valuations** : $v_3(720 \times 378) = v_3(720) + v_3(378) = 2 + 3 = 5$ (vrai) ; $378^2 = 2^2 \times 3^6 \times 7^2$ et $v_2(720) = 4 \gt 2$ : $720 \nmid 378^2$ (faux).
3. **Carré** : $720k$ est un carré si et seulement si toutes ses valuations sont paires ; seule $v_5(720) = 1$ est impaire, donc $k = 5$ suffit : $3\,600 = 60^2$ (faux pour $20$).

::: resultat
Justes : $720 \wedge 378 = 18$ ; $720 \vee 378 = 15\,120$ ; $v_3(720 \times 378) = 5$.
:::

::: attention Erreur fréquente
Pour rendre $720k$ carré, rendre carrés tous les facteurs « à vue » ($k = 4 \times 5$) : $2^4$ et $3^2$ sont déjà des carrés ; seul l'exposant impair du $5$ doit être corrigé.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : congruences
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Reste d'une puissance",
        "partie": _P[4],
        "enonce": r"Quel est le reste de la division euclidienne de $3^{40}$ par $8$ ?",
        "choix": [r"$1$", r"$3$", r"$0$", r"$7$"],
        "bonne": 0,
        "explication": r"""1. **Chercher une puissance simple** : $3^2 = 9 = 8 + 1$, donc $3^2 \equiv 1\ [8]$.
2. **Élever à la puissance** : la congruence est compatible avec le produit, donc $3^{40} = \left(3^2\right)^{20} \equiv 1^{20} = 1\ [8]$ (figure).
3. **Le reste** : $1$ est entre $0$ et $7$ : c'est le reste ; les puissances de $3$ modulo $8$ alternent entre $1$ et $3$ (exposant pair, impair).

::: resultat
Le reste est $1$.
:::

::: attention Erreur fréquente
Calculer $3^{40}$ en entier : c'est un nombre de $20$ chiffres ; on réduit modulo $8$ à chaque étape.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Congruence d'un négatif",
        "partie": _P[4],
        "enonce": r"$-23 \equiv 5\ [7]$.",
        "reponse": True,
        "explication": r"""1. **La définition** : $a \equiv b\ [n]$ signifie que $n$ divise $a - b$.
2. **Le calcul** : $-23 - 5 = -28 = 7 \times (-4)$, divisible par $7$.
3. **Avec la division euclidienne** : $-23 = 7 \times (-4) + 5$, avec $0 \le 5 \lt 7$ : $5$ est le reste de $-23$ ; sur l'horloge modulo $7$, $-23$ et $5$ tombent au même endroit (figure).

::: resultat
Vrai : $7$ divise $-23 - 5 = -28$.
:::

::: attention Erreur fréquente
Réduire $23$ puis changer le signe : $23 \equiv 2\ [7]$ donne $-23 \equiv -2 \equiv 5\ [7]$ ; s'arrêter à « $-23 \equiv 2$ » est faux.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Inverse modulo n",
        "partie": _P[4],
        "enonce": r"Déterminer l'unique entier $u$ tel que $0 \le u \le 24$ et $7u \equiv 1\ [25]$.",
        "nature": "nombre",
        "reponses": ["18"],
        "acceptees": ["18"],
        "refusees": ["7", "4", "-7", "1"],
        "tolerance": 0,
        "placeholder": "u",
        "explication": r"""1. **Existence** : $7 \wedge 25 = 1$, donc $7$ a un inverse modulo $25$, unique entre $0$ et $24$.
2. **Euclide étendu** : $25 = 3 \times 7 + 4$, $7 = 1 \times 4 + 3$, $4 = 1 \times 3 + 1$ ; en remontant, $1 = 4 - 3 = 2 \times 4 - 7 = 2 \times 25 - 7 \times 7$ (figure).
3. **L'inverse** : $7 \times (-7) \equiv 1\ [25]$, et $-7 \equiv 18\ [25]$ ; contrôle : $7 \times 18 = 126 = 5 \times 25 + 1$.

::: resultat
$u = 18$.
:::

::: attention Erreur fréquente
Répondre $-7$ : c'est un inverse, mais la question demande le représentant entre $0$ et $24$ ; on ajoute $25$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Puissances de 2 modulo 11",
        "partie": _P[4],
        "enonce": r"Associer chaque puissance de $2$ au reste de sa division euclidienne par $11$.",
        "gauche": [r"$2^{20}$", r"$2^{21}$", r"$2^{25}$", r"$2^{28}$"],
        "droite": [r"$1$", r"$2$", r"$10$", r"$3$"],
        "explication": r"""1. **Fermat** : $11$ est premier et ne divise pas $2$, donc $2^{10} \equiv 1\ [11]$ ; on réduit l'exposant modulo $10$.
2. **Réduire** : $2^{20} = \left(2^{10}\right)^2 \equiv 1$ ; $2^{21} \equiv 2$ ; $2^{25} \equiv 2^5 = 32 = 2 \times 11 + 10 \equiv 10$ ; $2^{28} \equiv 2^8 = 256 = 23 \times 11 + 3 \equiv 3$.
3. **Le cycle** : les restes de $2^0, 2^1, \dots, 2^9$ sont $1, 2, 4, 8, 5, 10, 9, 7, 3, 6$, puis tout recommence : le reste de $2^k$ ne dépend que du reste de $k$ modulo $10$ (figure).

::: resultat
$2^{20} \to 1$ ; $2^{21} \to 2$ ; $2^{25} \to 10$ ; $2^{28} \to 3$.
:::

::: attention Erreur fréquente
Réduire l'exposant modulo $11$ au lieu de $11 - 1 = 10$ : c'est $p - 1$ qui intervient dans le petit théorème de Fermat.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Inverses et petit théorème de Fermat",
        "partie": _P[4],
        "enonce": r"Les lettres $a$, $b$, $c$ et $n$ désignent des entiers. Cocher les affirmations vraies.",
        "choix": [
            r"Si $a \wedge n = 1$, alors $a$ a un inverse modulo $n$.",
            r"$6$ a un inverse modulo $15$.",
            r"Si $n \ge 2$, $ac \equiv bc\ [n]$ et $c \not\equiv 0\ [n]$, alors $a \equiv b\ [n]$.",
            r"Pour tout entier $n$, $n^7 - n$ est divisible par $7$.",
            r"Pour tout entier $n$, $n^2 + 1$ n'est pas divisible par $3$.",
        ],
        "bonnes": [0, 3, 4],
        "explication": r"""1. **Inverses** : si $a \wedge n = 1$, Bézout donne $au + nv = 1$, donc $au \equiv 1\ [n]$ (vrai) ; mais $6 \wedge 15 = 3 \ne 1$, et $6u \equiv 1\ [15]$ forcerait $3 \mid 1$ (faux, figure).
2. **Simplifier** : $2 \times 3 \equiv 4 \times 3\ [6]$, car $6 \mid 6$, alors que $2 \not\equiv 4\ [6]$ (faux) : on ne simplifie par $c$ que si $c \wedge n = 1$.
3. **Fermat et carrés** : $7$ est premier, donc $n^7 \equiv n\ [7]$ pour tout $n$ (vrai) ; modulo $3$, $n^2 \equiv 0$ ou $1$, donc $n^2 + 1 \equiv 1$ ou $2$, jamais $0$ (vrai).

::: resultat
Justes : si $a \wedge n = 1$, $a$ a un inverse modulo $n$ ; $7$ divise $n^7 - n$ ; $3$ ne divise jamais $n^2 + 1$.
:::

::: attention Erreur fréquente
« Simplifier par $c$ » dans une congruence comme dans une égalité : c'est faux en général ; cela revient à multiplier par un inverse de $c$, qui existe seulement si $c \wedge n = 1$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Divisibilité, division euclidienne et PGCD",
        "intro": "Division euclidienne d'un entier négatif, PGCD par l'algorithme d'Euclide et par les facteurs premiers, PPCM, divisibilité.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Premiers entre eux et nombres premiers",
        "intro": "Nombre de diviseurs, lemme de Gauss, équation diophantienne, entiers premiers entre eux, valuations.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Congruences",
        "intro": "Restes de puissances, congruence d'un négatif, inverse modulo n, petit théorème de Fermat.",
        "duree": 8,
        "parties": _P[4:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
