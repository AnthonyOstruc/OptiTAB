# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Polynômes et fractions rationnelles » (MPSI, notion 467).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (coefficients de P + Q, division posée, formules de Viète, restes de divisions,
disque de Cauchy ; dérivées successives en 1, facteur commun, racines 8-ièmes de l'unité, algorithme d'Euclide,
racines de X⁴ + 64 ; parabole interpolatrice, simplification d'une fraction, coefficients des pôles simples,
parties entières, pôle double).
Vérifications : verif_quiz.py (calcul exact par sympy : divisions, racines, multiplicités, PGCD, factorisations,
interpolation, décompositions en éléments simples).
Parties = sections I à IX du cours (cours_468.txt) ; quiz _P[0:3], _P[3:6], _P[6:9].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Consigne du 04/12 : les choix sont mélangés à l'affichage, aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_467", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 467,
    "titre": "Polynômes et fractions rationnelles",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : anneau, division, racines
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Degré d'une somme et d'un produit",
        "partie": _P[0],
        "enonce": r"Soient $P = 2X^3 - X + 4$ et $Q = -2X^3 + 5X^2$. Quels sont les degrés de $P + Q$ et de $PQ$ ?",
        "choix": [
            r"$\deg(P + Q) = 2$ et $\deg(PQ) = 6$",
            r"$\deg(P + Q) = 3$ et $\deg(PQ) = 6$",
            r"$\deg(P + Q) = 3$ et $\deg(PQ) = 9$",
            r"$\deg(P + Q) = 2$ et $\deg(PQ) = 9$",
        ],
        "bonne": 0,
        "explication": r"""1. **La somme** : les termes en $X^3$ s'annulent, $2X^3 - 2X^3 = 0$ ; il reste $P + Q = 5X^2 - X + 4$, de degré $2$ (figure).
2. **Le produit** : $\mathbb{K}$ est intègre, donc $\deg(PQ) = \deg P + \deg Q = 3 + 3 = 6$ ; le coefficient dominant de $PQ$ est $2 \times (-2) = -4 \ne 0$.
3. **Bilan** : $\deg(P + Q) \le \max(\deg P, \deg Q)$ n'est qu'une inégalité ; ici, elle est stricte.

::: resultat
$\deg(P + Q) = 2$ et $\deg(PQ) = 6$.
:::

::: attention Erreur fréquente
Écrire $\deg(P + Q) = \max(\deg P, \deg Q)$ : c'est faux quand les coefficients dominants sont opposés.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Reste d'une division euclidienne",
        "partie": _P[1],
        "enonce": r"Le reste de la division euclidienne de $X^4 + 7$ par $X^2 + 2$ est $11$.",
        "reponse": True,
        "explication": r"""1. **Premier terme du quotient** : $X^4 = X^2 \times X^2$ ; on retranche $X^2(X^2 + 2) = X^4 + 2X^2$, il reste $-2X^2 + 7$ (figure).
2. **Deuxième terme** : $-2X^2 = -2 \times X^2$ ; on retranche $-2(X^2 + 2) = -2X^2 - 4$, il reste $11$.
3. **Arrêt** : $\deg 11 = 0 \lt 2$, donc $X^4 + 7 = (X^2 + 2)(X^2 - 2) + 11$ est bien la division euclidienne.

::: resultat
Vrai : $X^4 + 7 = (X^2 + 2)(X^2 - 2) + 11$, le reste est $11$.
:::

::: attention Erreur fréquente
S'arrêter quand le reste a encore le degré du diviseur : on continue tant que $\deg R \ge \deg B$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Formules de Viète",
        "partie": _P[2],
        "enonce": r"Soit $P = 2X^3 - 6X^2 + X + 5$, de racines complexes $x_1$, $x_2$, $x_3$ (comptées avec multiplicité). Que vaut $x_1^2 + x_2^2 + x_3^2$ ?",
        "nature": "nombre",
        "reponses": ["8"],
        "acceptees": ["8"],
        "refusees": ["9", "10", "34", "-8"],
        "tolerance": 0,
        "placeholder": "valeur",
        "explication": r"""1. **Viète** : $\sigma_1 = -\dfrac{-6}{2} = 3$ et $\sigma_2 = \dfrac{1}{2}$, en divisant par le coefficient dominant $2$ (figure).
2. **L'identité** : $x_1^2 + x_2^2 + x_3^2 = \sigma_1^2 - 2\sigma_2$, car $\sigma_1^2$ contient chaque double produit $2x_ix_j$.
3. **Le calcul** : $3^2 - 2 \times \dfrac{1}{2} = 9 - 1 = 8$.

::: resultat
$x_1^2 + x_2^2 + x_3^2 = 8$.
:::

::: attention Erreur fréquente
Oublier de diviser par le coefficient dominant : avec $\sigma_1 = 6$ et $\sigma_2 = 1$, on trouverait $34$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Restes de divisions euclidiennes",
        "partie": _P[1],
        "enonce": r"Associer chaque diviseur au reste de la division euclidienne de $X^3 + 4$ par ce diviseur.",
        "gauche": [r"$X - 2$", r"$X^2$", r"$X^2 + 1$", r"$X^2 - X$"],
        "droite": [r"$12$", r"$4$", r"$-X + 4$", r"$X + 4$"],
        "explication": r"""1. **Diviseur de degré $1$** : le reste de la division par $X - 2$ est la constante $P(2) = 8 + 4 = 12$ (figure).
2. **Diviseurs de degré $2$** : le reste est de degré au plus $1$ ; $X^3 + 4 = X \times X^2 + 4$ donne le reste $4$, et $X^3 + 4 = X(X^2 + 1) - X + 4$ donne $-X + 4$.
3. **Le diviseur $X^2 - X$** : $(X^2 - X)(X + 1) = X^3 - X$, donc $X^3 + 4 = (X^2 - X)(X + 1) + X + 4$.

::: resultat
$X - 2 \to 12$ ; $X^2 \to 4$ ; $X^2 + 1 \to -X + 4$ ; $X^2 - X \to X + 4$.
:::

::: attention Erreur fréquente
Garder un reste de degré trop grand : le reste de la division par un polynôme de degré $2$ est de degré au plus $1$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Racines, Viète et disque de Cauchy",
        "partie": _P[2],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Si $P \in \mathbb{K}[X]$ s'annule en $2$ et en $5$, alors $(X - 2)(X - 5)$ divise $P$.",
            r"Tout polynôme de $\mathbb{C}[X]$ de degré $3$ a exactement trois racines distinctes.",
            r"Un polynôme de $\mathbb{K}_4[X]$ qui s'annule en cinq points distincts est nul.",
            r"Le produit des racines complexes de $3X^4 - X + 6$, comptées avec multiplicité, vaut $-2$.",
            r"Toute racine complexe $z$ de $X^3 - 2X^2 + 4$ vérifie $|z| \le 5$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Racines et divisibilité** : $2$ et $5$ sont des racines distinctes, donc $(X - 2)(X - 5)$ divise $P$ ; un polynôme de degré au plus $4$ a au plus $4$ racines, sauf s'il est nul.
2. **Multiplicités et Viète** : $X^3$ n'a qu'une racine, $0$, triple ; le produit des racines de $3X^4 - X + 6$ vaut $(-1)^4\,\dfrac{6}{3} = 2$, et non $-2$.
3. **Disque de Cauchy** : $X^3 - 2X^2 + 4$ est unitaire et $M = \max(2, 0, 4) = 4$, donc $|z| \le 1 + 4 = 5$ ; ses racines, $-1{,}13$ environ et deux conjuguées de module $1{,}88$ environ, sont bien dans ce disque (figure).

::: resultat
Justes : la divisibilité par $(X - 2)(X - 5)$ ; la nullité d'un polynôme de $\mathbb{K}_4[X]$ qui a cinq racines ; la borne $|z| \le 5$.
:::

::: attention Erreur fréquente
Oublier le signe $(-1)^n$ dans le produit des racines : en degré $4$, il vaut $+1$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : dérivation, arithmétique, irréductibles
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Multiplicité par les dérivées",
        "partie": _P[3],
        "enonce": r"Soit $P \in \mathbb{R}[X]$ tel que $P(1) = P'(1) = 0$ et $P''(1) = 4$. Que peut-on dire de la racine $1$ ?",
        "choix": [
            r"$1$ est racine double de $P$.",
            r"$1$ est racine simple de $P$.",
            r"$1$ est racine triple de $P$.",
            r"$1$ est racine de multiplicité au moins $3$ de $P$.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le critère** : $a$ est racine de multiplicité $m$ de $P$ si et seulement si $P(a) = \dots = P^{(m-1)}(a) = 0$ et $P^{(m)}(a) \ne 0$.
2. **Ici** : la première dérivée qui ne s'annule pas en $1$ est $P''$ ; donc $m = 2$ (figure).
3. **Avec Taylor** : $P = \dfrac{4}{2}(X - 1)^2 + \dots = 2(X - 1)^2 + \dots$, les termes suivants étant multiples de $(X - 1)^3$.

::: resultat
$1$ est racine double de $P$.
:::

::: attention Erreur fréquente
Conclure « triple » parce que trois conditions sont écrites : c'est l'ordre de la première dérivée **non nulle** en $1$ qui donne la multiplicité.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Polynômes premiers entre eux",
        "partie": _P[4],
        "enonce": r"Les polynômes $X^3 + 1$ et $X^2 + 3X + 2$ sont premiers entre eux.",
        "reponse": False,
        "explication": r"""1. **Une racine commune** : $-1$ annule les deux, car $(-1)^3 + 1 = 0$ et $1 - 3 + 2 = 0$.
2. **Un diviseur commun** : $X + 1$ divise donc les deux : $X^3 + 1 = (X + 1)(X^2 - X + 1)$ et $X^2 + 3X + 2 = (X + 1)(X + 2)$ (figure).
3. **Conclusion** : leur PGCD est $X + 1$, et non $1$ : ils ne sont pas premiers entre eux.

::: resultat
Faux : $(X^3 + 1) \wedge (X^2 + 3X + 2) = X + 1$.
:::

::: attention Erreur fréquente
Comparer les degrés ou les coefficients au lieu de chercher un facteur commun : seule une racine commune, ici $-1$, décide.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Factoriser X⁸ − 1 dans ℝ[X]",
        "partie": _P[5],
        "enonce": r"Combien de facteurs irréductibles unitaires distincts compte la décomposition de $X^8 - 1$ dans $\mathbb{R}[X]$ ?",
        "nature": "nombre",
        "reponses": ["5"],
        "acceptees": ["5"],
        "refusees": ["8", "4", "3", "2"],
        "tolerance": 0,
        "placeholder": "nombre de facteurs",
        "explication": r"""1. **Dans $\mathbb{C}[X]$** : $X^8 - 1 = \prod_{k=0}^{7} \left(X - \mathrm{e}^{\mathrm{i}k\pi/4}\right)$ : huit racines simples, sur le cercle unité (figure).
2. **Les racines réelles** : $1$ et $-1$ donnent $X - 1$ et $X + 1$.
3. **Les paires conjuguées** : $\mathrm{i}$ et $-\mathrm{i}$ donnent $X^2 + 1$ ; $\mathrm{e}^{\pm\mathrm{i}\pi/4}$ donnent $X^2 - \sqrt{2}X + 1$ ; $\mathrm{e}^{\pm 3\mathrm{i}\pi/4}$ donnent $X^2 + \sqrt{2}X + 1$.

::: resultat
$X^8 - 1 = (X - 1)(X + 1)(X^2 + 1)(X^2 - \sqrt{2}X + 1)(X^2 + \sqrt{2}X + 1)$ : $5$ facteurs.
:::

::: attention Erreur fréquente
S'arrêter à $(X - 1)(X + 1)(X^2 + 1)(X^4 + 1)$ : sans racine réelle, $X^4 + 1$ n'est pas pour autant irréductible dans $\mathbb{R}[X]$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "PGCD par l'algorithme d'Euclide",
        "partie": _P[4],
        "enonce": r"Soient $P = X^3 - 2X^2 + X - 2$ et $Q = X^3 + 2X^2 + X + 2$. Remettre dans l'ordre les étapes du calcul de $P \wedge Q$.",
        "etapes": [
            r"$P = Q + R_1$, avec $R_1 = -4X^2 - 4$ : premier reste.",
            r"$Q = \left(-\frac{1}{4}X - \frac{1}{2}\right)R_1$ : le reste suivant est nul.",
            r"Le dernier reste non nul est $R_1 = -4(X^2 + 1)$.",
            r"On le rend unitaire : $P \wedge Q = X^2 + 1$.",
        ],
        "explication": r"""1. **Première division** : $P$ et $Q$ ont le même degré et le même coefficient dominant ; le quotient est $1$ et le reste $R_1 = P - Q = -4X^2 - 4$ (figure).
2. **Deuxième division** : $Q = \left(-\frac{1}{4}X - \frac{1}{2}\right)(-4X^2 - 4)$ exactement ; le reste est nul et l'algorithme s'arrête.
3. **Normalisation** : le PGCD est le dernier reste non nul rendu unitaire, $-\frac{1}{4}R_1 = X^2 + 1$. Contrôle : $P = (X - 2)(X^2 + 1)$ et $Q = (X + 2)(X^2 + 1)$.

::: resultat
$P \wedge Q = X^2 + 1$.
:::

::: attention Erreur fréquente
Donner $-4X^2 - 4$ comme PGCD : par convention, le PGCD de deux polynômes non tous deux nuls est **unitaire**.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Irréductibles de ℂ[X] et de ℝ[X]",
        "partie": _P[5],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Tout polynôme de $\mathbb{R}[X]$ de degré impair a au moins une racine réelle.",
            r"Si $1 + 2\mathrm{i}$ est racine de $P \in \mathbb{R}[X]$, alors $X^2 - 2X + 5$ divise $P$.",
            r"Le polynôme $X^4 + 64$, qui n'a pas de racine réelle, est irréductible dans $\mathbb{R}[X]$.",
            r"Le polynôme $X^2 + 2X + 3$, qui n'a pas de racine réelle, est irréductible dans $\mathbb{C}[X]$.",
            r"Dans $\mathbb{C}[X]$, deux polynômes non nuls sont premiers entre eux si et seulement s'ils n'ont aucune racine commune.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Degré impair et conjugués** : les racines non réelles d'un polynôme réel vont par paires conjuguées ; en degré impair, il en reste au moins une réelle. Avec $1 \pm 2\mathrm{i}$ : $(X - 1 - 2\mathrm{i})(X - 1 + 2\mathrm{i}) = (X - 1)^2 + 4 = X^2 - 2X + 5$.
2. **Sans racine réelle ne veut pas dire irréductible** : $X^4 + 64 = (X^2 + 8)^2 - 16X^2 = (X^2 - 4X + 8)(X^2 + 4X + 8)$ (figure) ; dans $\mathbb{C}[X]$, seuls les polynômes de degré $1$ sont irréductibles, et $X^2 + 2X + 3 = (X + 1 - \mathrm{i}\sqrt{2})(X + 1 + \mathrm{i}\sqrt{2})$.
3. **Premiers entre eux dans $\mathbb{C}[X]$** : un diviseur commun non constant aurait une racine (d'Alembert-Gauss), commune aux deux ; réciproquement, une racine commune $a$ donne le diviseur commun $X - a$.

::: resultat
Justes : une racine réelle en degré impair ; la divisibilité par $X^2 - 2X + 5$ ; premiers entre eux dans $\mathbb{C}[X]$ si et seulement si aucune racine commune.
:::

::: attention Erreur fréquente
« Pas de racine réelle, donc irréductible dans $\mathbb{R}[X]$ » n'est vrai qu'en degré $2$ ou $3$ : $X^4 + 64$ se factorise en deux trinômes.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : interpolation, fractions, éléments simples
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Polynôme interpolateur",
        "partie": _P[6],
        "enonce": r"Quel est l'unique polynôme $P \in \mathbb{R}_2[X]$ tel que $P(0) = 2$, $P(1) = 3$ et $P(2) = 6$ ?",
        "choix": [r"$X^2 + 2$", r"$X + 2$", r"$2X^2 - X + 2$", r"$X^2 + 2X$"],
        "bonne": 0,
        "explication": r"""1. **Unicité** : trois abscisses distinctes déterminent un unique polynôme de $\mathbb{R}_2[X]$ (Lagrange) ; il suffit de reconnaître celui qui convient.
2. **Vérification** : $X^2 + 2$ vaut $2$, $3$ et $6$ en $0$, $1$ et $2$ (figure).
3. **Les autres** : $X + 2$ vaut $4$ en $2$ ; $2X^2 - X + 2$ vaut $8$ en $2$ ; $X^2 + 2X$ vaut $0$ en $0$.

::: resultat
$P = X^2 + 2$.
:::

::: attention Erreur fréquente
S'arrêter à deux conditions : $X + 2$ passe par les deux premiers points, mais pas par le troisième.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Zéros et pôles",
        "partie": _P[7],
        "enonce": r"Les pôles de la fraction rationnelle $F = \dfrac{X^2 - 9}{X^2 - 5X + 6}$ sont $2$ et $3$.",
        "reponse": False,
        "explication": r"""1. **Factoriser** : $X^2 - 9 = (X - 3)(X + 3)$ et $X^2 - 5X + 6 = (X - 2)(X - 3)$.
2. **Forme irréductible** : on simplifie par $X - 3$ : $F = \dfrac{X + 3}{X - 2}$ (figure).
3. **Lecture** : le seul pôle est $2$, le seul zéro est $-3$ ; $3$ n'est ni un pôle ni un zéro.

::: resultat
Faux : $F$ a un seul pôle, $2$.
:::

::: attention Erreur fréquente
Lire les pôles sur une écriture non simplifiée : il faut d'abord mettre $F$ sous forme irréductible.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Coefficient d'un pôle simple",
        "partie": _P[8],
        "enonce": r"On décompose $F = \dfrac{3X^2 + 4}{(X - 1)(X + 2)(X - 2)}$ en éléments simples. Quel est le coefficient de $\dfrac{1}{X - 2}$ ?",
        "nature": "nombre",
        "reponses": ["4"],
        "acceptees": ["4"],
        "refusees": ["16", "-4", "1", "2"],
        "tolerance": 0,
        "placeholder": "coefficient",
        "explication": r"""1. **Pôle simple** : $2$ est un pôle simple de $F$ ; son coefficient est la valeur de $(X - 2)F$ en $2$ (figure).
2. **Le calcul** : $(X - 2)F = \dfrac{3X^2 + 4}{(X - 1)(X + 2)}$, qui vaut en $2$ : $\dfrac{16}{1 \times 4} = 4$.
3. **Contrôle** : les deux autres coefficients valent $-\dfrac{7}{3}$ (pôle $1$) et $\dfrac{4}{3}$ (pôle $-2$) ; avec $4$, leur somme est $3$, la limite de $xF(x)$ en $+\infty$.

::: resultat
Le coefficient de $\dfrac{1}{X - 2}$ vaut $4$.
:::

::: attention Erreur fréquente
Évaluer le numérateur seul, $3 \times 4 + 4 = 16$, en oubliant de diviser par la valeur en $2$ des autres facteurs du dénominateur.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Partie entière",
        "partie": _P[7],
        "enonce": r"Associer chaque fraction rationnelle à sa partie entière.",
        "gauche": [r"$\dfrac{X^3 + 2}{X^2 + 1}$", r"$\dfrac{2X^2 + 1}{X^2 - 3}$", r"$\dfrac{X + 5}{X^2 + 4}$", r"$\dfrac{X^4 + 1}{X^2 + X}$"],
        "droite": [r"$X$", r"$2$", r"$0$", r"$X^2 - X + 1$"],
        "explication": r"""1. **Degré négatif** : $\deg \dfrac{X + 5}{X^2 + 4} = 1 - 2 \lt 0$ : la partie entière est nulle.
2. **Deux quotients** : $X^3 + 2 = X(X^2 + 1) - X + 2$ et $2X^2 + 1 = 2(X^2 - 3) + 7$ donnent les parties entières $X$ et $2$ (figure).
3. **La fraction $\dfrac{X^4 + 1}{X^2 + X}$** : $X^4 + 1 = (X^2 + X)(X^2 - X + 1) - X + 1$, d'où la partie entière $X^2 - X + 1$.

::: resultat
$\dfrac{X^3 + 2}{X^2 + 1} \to X$ ; $\dfrac{2X^2 + 1}{X^2 - 3} \to 2$ ; $\dfrac{X + 5}{X^2 + 4} \to 0$ ; $\dfrac{X^4 + 1}{X^2 + X} \to X^2 - X + 1$.
:::

::: attention Erreur fréquente
Ne garder que le quotient des termes dominants ($X^2$ pour $\dfrac{X^4 + 1}{X^2 + X}$) : la partie entière est le quotient **complet** de la division euclidienne.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Décompositions et primitives",
        "partie": _P[8],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Si $\lambda$ est un pôle simple de $F = \dfrac{P}{Q}$ (forme irréductible), le coefficient de $\dfrac{1}{X - \lambda}$ vaut $\dfrac{P(\lambda)}{Q'(\lambda)}$.",
            r"Pour $P = (X - 2)^3(X + 1)$, on a $\dfrac{P'}{P} = \dfrac{3}{X - 2} + \dfrac{1}{X + 1}$.",
            r"La décomposition en éléments simples de $\dfrac{1}{X^2(X + 1)}$ ne contient aucun terme en $\dfrac{1}{X}$.",
            r"Dans $\mathbb{R}(X)$, $\dfrac{1}{X^3 + X} = \dfrac{1}{X} - \dfrac{X}{X^2 + 1}$.",
            r"Une primitive de $x \mapsto \dfrac{1}{(x - 1)^2}$ sur $\left]1\,;+\infty\right[$ est $x \mapsto \ln\left((x - 1)^2\right)$.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Pôle simple et dérivée logarithmique** : la formule $\dfrac{P(\lambda)}{Q'(\lambda)}$ est celle du cours ; pour $P = (X - 2)^3(X + 1)$, les pôles de $\dfrac{P'}{P}$ sont les racines de $P$, avec leurs multiplicités $3$ et $1$ pour coefficients.
2. **Deux décompositions** : $\dfrac{1}{X^2(X + 1)} = \dfrac{1}{X^2} - \dfrac{1}{X} + \dfrac{1}{X + 1}$, avec un terme en $\dfrac{1}{X}$ de coefficient $-1$ (figure) ; et $\dfrac{1}{X} - \dfrac{X}{X^2 + 1} = \dfrac{X^2 + 1 - X^2}{X(X^2 + 1)} = \dfrac{1}{X^3 + X}$.
3. **La primitive** : $x \mapsto \dfrac{1}{(x - 1)^2}$ a pour primitive $x \mapsto -\dfrac{1}{x - 1}$ ; la dérivée de $\ln\left((x - 1)^2\right)$ est $\dfrac{2}{x - 1}$.

::: resultat
Justes : le coefficient $\dfrac{P(\lambda)}{Q'(\lambda)}$ ; la décomposition de $\dfrac{P'}{P}$ ; la décomposition de $\dfrac{1}{X^3 + X}$.
:::

::: attention Erreur fréquente
Oublier les puissances intermédiaires d'un pôle multiple : pour le pôle double $0$, il faut **les deux** termes $\dfrac{a}{X}$ et $\dfrac{b}{X^2}$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Polynômes, division euclidienne et racines",
        "intro": "Degré d'une somme et d'un produit, division euclidienne, restes, formules de Viète, nombre de racines et disque de Cauchy.",
        "duree": 9,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Dérivation, arithmétique et factorisation",
        "intro": "Multiplicité par les dérivées, polynômes premiers entre eux, algorithme d'Euclide, factorisation dans ℝ[X] et dans ℂ[X].",
        "duree": 9,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Interpolation et fractions rationnelles",
        "intro": "Polynôme interpolateur, zéros et pôles, partie entière, coefficients des pôles simples, éléments simples et primitives.",
        "duree": 9,
        "parties": _P[6:9],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
