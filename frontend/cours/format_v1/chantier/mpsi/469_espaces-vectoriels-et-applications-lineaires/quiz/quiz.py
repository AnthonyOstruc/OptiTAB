# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Espaces vectoriels et applications linéaires » (MPSI, notion 469).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (tableau des critères de sous-espace, loi externe fautive, combinaison cherchée,
natures de sommes, contre-exemple de famille liée ; relations entre vecteurs, formule de Grassmann en barres,
système du noyau, projecteur du plan, endomorphismes de produit nul ; coordonnées dans une base, théorème du
rang en barres, droite et hyperplan, systèmes et sous-espaces affines, noyau et image de même dimension ;
épreuve : hyperplan H, supplémentaires, décomposition, images de la base canonique, relation, projecteur et
symétrie, rang, équations p(v) = b).
Vérifications : verif_quiz.py (sous-espaces, rangs, noyaux, images et solutions recalculés par sympy).
Parties = sections I à XII du cours (cours_470.txt) ; quiz _P[0:4], _P[4:8], _P[8:12].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Consigne du 04/12 : les choix sont mélangés à l'affichage, aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_469", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 469,
    "titre": "Espaces vectoriels et applications linéaires",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : espaces, sous-espaces, familles, sommes
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Reconnaître un sous-espace",
        "partie": _P[1],
        "enonce": r"Laquelle de ces parties de $\mathbb{R}^3$ est un sous-espace vectoriel ?",
        "choix": [
            r"$\{(x, y, z) \mid x - 3y + 2z = 0\}$",
            r"$\{(x, y, z) \mid x - 3y + 2z = 1\}$",
            r"$\{(x, y, z) \mid xy = 0\}$",
            r"$\{(x, y, z) \mid x \le y\}$",
        ],
        "bonne": 0,
        "explication": r"""1. **Caractérisation** : une partie $F$ est un sous-espace si $0 \in F$ et si $\lambda u + v \in F$ pour tous $u, v \in F$ et $\lambda \in \mathbb{R}$.
2. **Le plan $x - 3y + 2z = 0$** : il contient $0$ et, l'équation étant linéaire, $(\lambda x + x') - 3(\lambda y + y') + 2(\lambda z + z') = \lambda \times 0 + 0 = 0$ ; c'est le noyau de la forme linéaire $(x, y, z) \mapsto x - 3y + 2z$.
3. **Les autres parties** : $x - 3y + 2z = 1$ ne contient pas $0$ ; $(1, 0, 0)$ et $(0, 1, 0)$ vérifient $xy = 0$, mais pas leur somme $(1, 1, 0)$ ; $(0, 1, 0)$ vérifie $x \le y$, mais pas son opposé $(0, -1, 0)$ (figure).

::: resultat
Seul $\{(x, y, z) \mid x - 3y + 2z = 0\}$ est un sous-espace vectoriel de $\mathbb{R}^3$.
:::

::: attention Erreur fréquente
Vérifier seulement que $0 \in F$ : la partie $xy = 0$ contient $0$ et est stable par multiplication par un réel, mais pas par addition.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Axiomes d'espace vectoriel",
        "partie": _P[0],
        "enonce": r"On munit $\mathbb{R}^2$ de l'addition usuelle et de la multiplication externe définie par $\lambda \cdot (x, y) = (\lambda x, 0)$. Muni de ces deux lois, $\mathbb{R}^2$ est un $\mathbb{R}$-espace vectoriel.",
        "reponse": False,
        "explication": r"""1. **Les axiomes** : un espace vectoriel exige notamment $1 \cdot u = u$ pour tout vecteur $u$.
2. **Le test** : $1 \cdot (2, 3) = (2, 0) \ne (2, 3)$ (figure) : cet axiome est faux.
3. **Les autres axiomes** : $(\lambda\mu) \cdot u = \lambda \cdot (\mu \cdot u)$, $\lambda \cdot (u + v) = \lambda \cdot u + \lambda \cdot v$ et $(\lambda + \mu) \cdot u = \lambda \cdot u + \mu \cdot u$ restent vrais ; seul $1 \cdot u = u$ fait défaut, et cela suffit.

::: resultat
Faux : $1 \cdot (2, 3) = (2, 0) \ne (2, 3)$.
:::

::: attention Erreur fréquente
Ne vérifier que les règles de distributivité : l'axiome $1 \cdot u = u$ fait partie de la définition, et c'est lui qui tombe ici.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Famille liée",
        "partie": _P[2],
        "enonce": r"Pour quelle valeur du réel $a$ la famille $\big((1, 3, 2), (2, 1, 3), (a, 5, 8)\big)$ de $\mathbb{R}^3$ est-elle liée ?",
        "nature": "nombre",
        "reponses": ["5"],
        "acceptees": ["5"],
        "refusees": ["3", "1", "0"],
        "tolerance": 0,
        "placeholder": "valeur de a",
        "explication": r"""1. **Se ramener à une combinaison** : $(1, 3, 2)$ et $(2, 1, 3)$ ne sont pas colinéaires ; la famille est donc liée si et seulement si $(a, 5, 8)$ est combinaison linéaire de ces deux vecteurs.
2. **Le système sans $a$** : $(a, 5, 8) = \alpha\,(1, 3, 2) + \beta\,(2, 1, 3)$ donne $3\alpha + \beta = 5$ et $2\alpha + 3\beta = 8$, d'où $\alpha = 1$ et $\beta = 2$ (figure).
3. **La première coordonnée** : $a = \alpha + 2\beta = 1 + 4 = 5$.

::: resultat
$a = 5$ : $(5, 5, 8) = (1, 3, 2) + 2\,(2, 1, 3)$.
:::

::: attention Erreur fréquente
Commencer par l'équation qui contient $a$ : on résout d'abord les deux équations sans $a$, qui fixent $\alpha$ et $\beta$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Somme directe et supplémentaires",
        "partie": _P[3],
        "enonce": r"On note $P$ le plan de $\mathbb{R}^3$ d'équation $x + y - 2z = 0$. Associer chaque couple de sous-espaces à la nature de leur somme.",
        "gauche": [
            r"$P$ et $\operatorname{Vect}\big((3, -1, 1)\big)$",
            r"$P$ et $\operatorname{Vect}\big((2, 1, 0)\big)$",
            r"$\operatorname{Vect}\big((1, 2, 0)\big)$ et $\operatorname{Vect}\big((0, 1, 3)\big)$",
            r"$P$ et le plan $x + 3y + z = 0$",
        ],
        "droite": [
            r"ni directe, ni égale à $\mathbb{R}^3$",
            r"directe, égale à $\mathbb{R}^3$",
            r"directe, égale à un plan",
            r"égale à $\mathbb{R}^3$, non directe",
        ],
        "explication": r"""1. **Un plan et une droite** : $3 - 1 - 2 = 0$, donc $(3, -1, 1) \in P$ et $P + \operatorname{Vect}\big((3, -1, 1)\big) = P$ ; au contraire $2 + 1 - 0 = 3 \ne 0$, donc $(2, 1, 0) \notin P$ : l'intersection est nulle, et la somme, de dimension $2 + 1 = 3$, vaut $\mathbb{R}^3$.
2. **Deux droites** : $(1, 2, 0)$ et $(0, 1, 3)$ ne sont pas colinéaires ; la somme est directe et c'est un plan (figure).
3. **Deux plans distincts** : leur somme contient strictement un plan, c'est $\mathbb{R}^3$ ; mais le système $x + y - 2z = 0$, $x + 3y + z = 0$ a des solutions non nulles, comme $(7, -3, 2)$ : la somme n'est pas directe.

::: resultat
$P$ et $\operatorname{Vect}\big((3, -1, 1)\big)$ → ni directe, ni égale à $\mathbb{R}^3$ ; $P$ et $\operatorname{Vect}\big((2, 1, 0)\big)$ → directe, égale à $\mathbb{R}^3$ ; $\operatorname{Vect}\big((1, 2, 0)\big)$ et $\operatorname{Vect}\big((0, 1, 3)\big)$ → directe, égale à un plan ; $P$ et le plan $x + 3y + z = 0$ → égale à $\mathbb{R}^3$, non directe.
:::

::: attention Erreur fréquente
Croire que deux plans distincts de $\mathbb{R}^3$ sont supplémentaires : ils se coupent toujours selon une droite.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Familles et sous-espaces : pièges",
        "partie": _P[2],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Dans $\mathbb{R}^{\mathbb{R}}$, la famille $\big(\sin, \cos, x \mapsto \sin(x + 1)\big)$ est libre.",
            r"Pour deux sous-espaces $F$ et $G$ de $E$, la réunion $F \cup G$ est un sous-espace si et seulement si $F \subset G$ ou $G \subset F$.",
            r"Si la famille $(u, v, w)$ est liée, alors $w$ est combinaison linéaire de $u$ et de $v$.",
            r"Toute sous-famille d'une famille libre est libre.",
            r"Les suites réelles vérifiant $u_{n+2} = u_{n+1} + 2u_n$ pour tout $n$ forment un sous-espace de $\mathbb{R}^{\mathbb{N}}$.",
        ],
        "bonnes": [1, 3, 4],
        "explication": r"""1. **Familles** : $\sin(x + 1) = \cos 1 \cdot \sin x + \sin 1 \cdot \cos x$, donc la famille $\big(\sin, \cos, x \mapsto \sin(x + 1)\big)$ est liée ; une relation entre les vecteurs d'une sous-famille est aussi une relation de la famille entière (les autres coefficients étant nuls), d'où la liberté de toute sous-famille d'une famille libre.
2. **Contre-exemple** : $u = (1, 0, 0)$, $v = (-2, 0, 0)$ et $w = (0, 1, 0)$ forment une famille liée, car $v = -2u$, sans que $w$ soit combinaison linéaire de $u$ et de $v$ (figure).
3. **Sous-espaces** : si $F \not\subset G$ et $G \not\subset F$, on prend $f \in F \setminus G$ et $g \in G \setminus F$ ; alors $f + g$ n'est ni dans $F$ ni dans $G$. La relation $u_{n+2} = u_{n+1} + 2u_n$ est linéaire : la suite nulle la vérifie, et toute combinaison linéaire de solutions aussi.

::: resultat
Justes : $F \cup G$ est un sous-espace si et seulement si $F \subset G$ ou $G \subset F$ ; toute sous-famille d'une famille libre est libre ; les suites vérifiant $u_{n+2} = u_{n+1} + 2u_n$ forment un sous-espace de $\mathbb{R}^{\mathbb{N}}$.
:::

::: attention Erreur fréquente
Croire que, dans une famille liée, un vecteur **choisi à l'avance** est combinaison des autres : on sait seulement que **l'un** des vecteurs l'est.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : dimension, applications linéaires, endomorphismes
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Rang d'une famille",
        "partie": _P[4],
        "enonce": r"Dans $\mathbb{R}^3$, on pose $u_1 = (1, 0, 3)$, $u_2 = (0, 1, -2)$, $u_3 = (1, 2, -1)$ et $u_4 = (2, -1, 8)$. Quel est le rang de la famille $(u_1, u_2, u_3, u_4)$ ?",
        "choix": [r"$2$", r"$3$", r"$4$", r"$1$"],
        "bonne": 0,
        "explication": r"""1. **Relations** : $u_3 = u_1 + 2u_2$ et $u_4 = 2u_1 - u_2$ (figure) ; donc $\operatorname{Vect}(u_1, u_2, u_3, u_4) = \operatorname{Vect}(u_1, u_2)$.
2. **Liberté de $(u_1, u_2)$** : si $\alpha u_1 + \beta u_2 = 0$, la première coordonnée donne $\alpha = 0$, puis la deuxième $\beta = 0$.
3. **Conclure** : le rang est la dimension de l'espace engendré, $\dim \operatorname{Vect}(u_1, u_2) = 2$.

::: resultat
Le rang de la famille vaut $2$.
:::

::: attention Erreur fréquente
Répondre $4$ (le nombre de vecteurs) ou $3$ (la dimension de $\mathbb{R}^3$) : le rang est la dimension de l'espace engendré, qui tient compte des relations.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Formule de Grassmann",
        "partie": _P[5],
        "enonce": r"Dans $\mathbb{R}^5$, deux sous-espaces de dimension $3$ ont toujours une intersection non réduite à $\{0\}$.",
        "reponse": True,
        "explication": r"""1. **Formule de Grassmann** : $\dim(F \cap G) = \dim F + \dim G - \dim(F + G)$.
2. **Majorer la somme** : $F + G$ est un sous-espace de $\mathbb{R}^5$, donc $\dim(F + G) \le 5$.
3. **Conclure** : $\dim(F \cap G) \ge 3 + 3 - 5 = 1$ (figure).

::: resultat
Vrai : $\dim(F \cap G) \ge 1$, donc $F \cap G \ne \{0\}$.
:::

::: attention Erreur fréquente
Penser que deux sous-espaces « quelconques » ne se coupent qu'en $0$ : ce n'est possible que si $\dim F + \dim G \le \dim E$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Noyau et injectivité",
        "partie": _P[6],
        "enonce": r"Pour $a \in \mathbb{R}$, on définit l'endomorphisme $u_a$ de $\mathbb{R}^3$ par $u_a(x, y, z) = (x + y,\ y + az,\ x + 3z)$. Pour quelle valeur de $a$ l'endomorphisme $u_a$ n'est-il pas injectif ?",
        "nature": "nombre",
        "reponses": ["-3"],
        "acceptees": ["-3"],
        "refusees": ["3", "0", "-1/3"],
        "tolerance": 0,
        "placeholder": "valeur de a",
        "explication": r"""1. **Critère** : $u_a$ est injectif si et seulement si $\operatorname{Ker} u_a = \{0\}$.
2. **Le noyau** : $x + 3z = 0$ et $x + y = 0$ donnent $x = -3z$ et $y = 3z$ ; l'équation $y + az = 0$ devient alors $(3 + a)\,z = 0$ (figure).
3. **Conclure** : si $a \ne -3$, alors $z = 0$, puis $x = y = 0$, et $u_a$ est injectif ; si $a = -3$, le vecteur non nul $(-3, 3, 1)$ est dans le noyau.

::: resultat
$a = -3$, et alors $\operatorname{Ker} u_{-3} = \operatorname{Vect}\big((-3, 3, 1)\big)$.
:::

::: attention Erreur fréquente
Tester un seul vecteur choisi au hasard : c'est la résolution du système $u_a(x, y, z) = 0$ qui décide.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Reconnaître un projecteur",
        "partie": _P[7],
        "enonce": r"Soit $p$ l'endomorphisme de $\mathbb{R}^2$ défini par $p(x, y) = (-x + 2y,\ -x + 2y)$. Remettre dans l'ordre les étapes qui montrent que $p$ est un projecteur et le décrivent.",
        "etapes": [
            r"Factoriser : $p(x, y) = \psi(x, y)\,(1, 1)$, avec $\psi(x, y) = -x + 2y.$",
            r"Calculer $p(1, 1) = \psi(1, 1)\,(1, 1) = (1, 1).$",
            r"En déduire $p\big(p(v)\big) = \psi(v)\,p(1, 1) = p(v)$ : $p^2 = p.$",
            r"Conclure : $p$ projette sur $\operatorname{Vect}\big((1, 1)\big)$ parallèlement à $\operatorname{Vect}\big((2, 1)\big).$",
        ],
        "explication": r"""1. **Factoriser** : les deux coordonnées de $p(x, y)$ valent $\psi(x, y) = -x + 2y$, donc $p(v) = \psi(v)\,(1, 1)$ : l'image de $p$ est contenue dans $\operatorname{Vect}\big((1, 1)\big)$.
2. **Projecteur** : $\psi(1, 1) = -1 + 2 = 1$, donc $p(1, 1) = (1, 1)$ et, par linéarité, $p\big(p(v)\big) = \psi(v)\,p(1, 1) = p(v)$.
3. **Éléments** : $\operatorname{Im} p = \operatorname{Vect}\big((1, 1)\big)$ et $\operatorname{Ker} p$ a pour équation $-x + 2y = 0$, c'est $\operatorname{Vect}\big((2, 1)\big)$ ; par exemple $v = (4, 3)$ donne $p(v) = (2, 2)$ et $v - p(v) = (2, 1) \in \operatorname{Ker} p$ (figure).

::: resultat
Factoriser, calculer $p(1, 1)$, en déduire $p^2 = p$, conclure : $p$ est le projecteur sur $\operatorname{Vect}\big((1, 1)\big)$ parallèlement à $\operatorname{Vect}\big((2, 1)\big)$.
:::

::: attention Erreur fréquente
Inverser les deux droites : un projecteur projette **sur son image** (ses vecteurs fixes) parallèlement à **son noyau**.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Anneau des endomorphismes",
        "partie": _P[7],
        "enonce": r"Soit $E$ un espace vectoriel. Cocher les affirmations vraies.",
        "choix": [
            r"L'application $P \mapsto P^2$ est un endomorphisme de $\mathbb{R}[X]$.",
            r"Si $u \in \mathcal{L}(E)$ vérifie $u \circ u = u$, alors $E = \operatorname{Ker} u \oplus \operatorname{Im} u$.",
            r"Pour tout $u \in \mathcal{L}(E)$, $\operatorname{Ker} u \subset \operatorname{Ker}(u \circ u)$.",
            r"Si $u, v \in \mathcal{L}(E)$ vérifient $u \circ v = 0$, alors $u = 0$ ou $v = 0$.",
            r"Si $s \in \mathcal{L}(E)$ vérifie $s \circ s = \mathrm{id}$, alors $\dfrac{1}{2}(\mathrm{id} + s)$ est un projecteur.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Linéarité et noyaux** : $(2P)^2 = 4P^2 \ne 2P^2$ dès que $P \ne 0$, donc $P \mapsto P^2$ n'est pas linéaire ; si $u(x) = 0$, alors $u\big(u(x)\big) = u(0) = 0$, d'où $\operatorname{Ker} u \subset \operatorname{Ker}(u \circ u)$.
2. **Un produit nul** : dans $\mathbb{R}^2$, $u(x, y) = (x - 2y,\ x - 2y)$ et $v(x, y) = (2y, y)$ ne sont pas nuls, mais $\operatorname{Im} v = \operatorname{Vect}\big((2, 1)\big) \subset \operatorname{Ker} u$, donc $u \circ v = 0$ (figure).
3. **Projecteurs** : si $u \circ u = u$, $u$ est le projecteur sur $\operatorname{Im} u$ parallèlement à $\operatorname{Ker} u$, d'où $E = \operatorname{Ker} u \oplus \operatorname{Im} u$ ; si $s \circ s = \mathrm{id}$, $q = \dfrac{1}{2}(\mathrm{id} + s)$ vérifie $q^2 = \dfrac{1}{4}\left(\mathrm{id} + 2s + s^2\right) = \dfrac{1}{2}(\mathrm{id} + s) = q$.

::: resultat
Justes : $u \circ u = u$ entraîne $E = \operatorname{Ker} u \oplus \operatorname{Im} u$ ; $\operatorname{Ker} u \subset \operatorname{Ker}(u \circ u)$ ; $s \circ s = \mathrm{id}$ entraîne que $\dfrac{1}{2}(\mathrm{id} + s)$ est un projecteur.
:::

::: attention Erreur fréquente
Transposer les règles des nombres réels : dans $\mathcal{L}(E)$, $u \circ v = 0$ n'impose ni $u = 0$ ni $v = 0$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : bases, rang, hyperplans, sous-espaces affines
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Image d'une base",
        "partie": _P[8],
        "enonce": r"Soit $u$ l'endomorphisme de $\mathbb{R}^2$ tel que $u(1, 3) = (2, 1)$ et $u(1, 4) = (1, -1)$. Que vaut $u(x, y)$ ?",
        "choix": [r"$(5x - y,\ 7x - 2y)$", r"$(2x + y,\ x - y)$", r"$(5x + 7y,\ -x - 2y)$", r"$(-5x + y,\ -7x + 2y)$"],
        "bonne": 0,
        "explication": r"""1. **Une base** : $(1, 3)$ et $(1, 4)$ ne sont pas colinéaires, ils forment une base de $\mathbb{R}^2$ ; $u$ est déterminé par les images de ces deux vecteurs.
2. **Coordonnées** : $(x, y) = a\,(1, 3) + b\,(1, 4)$ équivaut à $a + b = x$ et $3a + 4b = y$, d'où $a = 4x - y$ et $b = y - 3x$ (figure).
3. **Linéarité** : $u(x, y) = (4x - y)\,(2, 1) + (y - 3x)\,(1, -1) = (5x - y,\ 7x - 2y)$.

::: resultat
$u(x, y) = (5x - y,\ 7x - 2y)$ ; contrôle : $u(1, 3) = (2, 1)$ et $u(1, 4) = (1, -1)$.
:::

::: attention Erreur fréquente
Écrire $u(x, y) = x\,(2, 1) + y\,(1, -1)$, comme si $(2, 1)$ et $(1, -1)$ étaient les images de $(1, 0)$ et de $(0, 1)$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Théorème du rang",
        "partie": _P[9],
        "enonce": r"Toute application linéaire $u : \mathbb{R}^5 \to \mathbb{R}^2$ a un noyau de dimension au moins $3$.",
        "reponse": True,
        "explication": r"""1. **Théorème du rang** : $\dim \mathbb{R}^5 = \dim \operatorname{Ker} u + \operatorname{rg} u$, soit $5 = \dim \operatorname{Ker} u + \operatorname{rg} u$.
2. **Majorer le rang** : $\operatorname{Im} u$ est un sous-espace de $\mathbb{R}^2$, donc $\operatorname{rg} u \le 2$.
3. **Conclure** : $\dim \operatorname{Ker} u = 5 - \operatorname{rg} u \ge 3$ (figure).

::: resultat
Vrai : $\dim \operatorname{Ker} u \ge 3$.
:::

::: attention Erreur fréquente
Écrire $\dim \operatorname{Ker} u = 5 - 2 = 3$ exactement : le rang peut valoir $0$, $1$ ou $2$, on obtient seulement une minoration.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Hyperplan et droite supplémentaires",
        "partie": _P[10],
        "enonce": r"Pour $a \in \mathbb{R}$, on note $H_a$ le plan d'équation $x + ay - 3z = 0$, et $D = \operatorname{Vect}\big((2, 1, 1)\big)$. Pour une seule valeur de $a$, $H_a$ et $D$ ne sont pas supplémentaires dans $\mathbb{R}^3$. Laquelle ?",
        "nature": "nombre",
        "reponses": ["1"],
        "acceptees": ["1"],
        "refusees": ["-1", "3", "0"],
        "tolerance": 0,
        "placeholder": "valeur de a",
        "explication": r"""1. **Critère** : $H_a$ est le noyau de la forme non nulle $\varphi_a(x, y, z) = x + ay - 3z$, c'est un hyperplan ; une droite $\operatorname{Vect}(d)$ en est un supplémentaire si et seulement si $d \notin H_a$, c'est-à-dire $\varphi_a(d) \ne 0$.
2. **Calcul** : $\varphi_a(2, 1, 1) = 2 + a - 3 = a - 1$ (figure).
3. **Conclure** : si $a \ne 1$, $(2, 1, 1) \notin H_a$ et $\mathbb{R}^3 = H_a \oplus D$ ; si $a = 1$, la droite $D$ est contenue dans $H_1$.

::: resultat
$a = 1$.
:::

::: attention Erreur fréquente
Se lancer dans la décomposition d'un vecteur quelconque : pour un hyperplan et une droite, le seul critère $\varphi_a(d) \ne 0$ suffit.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Systèmes et sous-espaces affines",
        "partie": _P[11],
        "enonce": r"Associer chaque système, d'inconnue $(x, y, z) \in \mathbb{R}^3$, à l'ensemble de ses solutions.",
        "gauche": [
            r"$x - y + 3z = 1$ et $y + 2z = 3$",
            r"$x - y + 3z = 1$ et $y + 2z = 0$",
            r"$x - y + 3z = 1$",
            r"$x - y + 3z = 1$ et $x - y + 3z = 4$",
        ],
        "droite": [
            r"$(4, 3, 0) + \operatorname{Vect}\big((5, 2, -1)\big)$",
            r"$(1, 0, 0) + \operatorname{Vect}\big((5, 2, -1)\big)$",
            r"$(1, 0, 0) + \operatorname{Vect}\big((0, 3, 1), (3, 0, -1)\big)$",
            r"$\varnothing$",
        ],
        "explication": r"""1. **Direction** : quand il n'est pas vide, l'ensemble des solutions est $x_0 + F$, où $F$ est l'ensemble des solutions du système homogène. Pour les deux systèmes à deux équations, $F$ : $x - y + 3z = 0$ et $y + 2z = 0$, soit $\operatorname{Vect}\big((5, 2, -1)\big)$ ; pour l'équation seule, $F$ est le plan $\operatorname{Vect}\big((0, 3, 1), (3, 0, -1)\big)$.
2. **Solutions particulières** : avec $z = 0$, on trouve $(4, 3, 0)$ quand $y + 2z = 3$, et $(1, 0, 0)$ quand $y + 2z = 0$ ou pour l'équation seule (figure).
3. **Incompatibilité** : $x - y + 3z$ ne peut valoir à la fois $1$ et $4$ ; ces deux plans sont parallèles et distincts, le système n'a pas de solution.

::: resultat
$x - y + 3z = 1$ et $y + 2z = 3$ → $(4, 3, 0) + \operatorname{Vect}\big((5, 2, -1)\big)$ ; $x - y + 3z = 1$ et $y + 2z = 0$ → $(1, 0, 0) + \operatorname{Vect}\big((5, 2, -1)\big)$ ; $x - y + 3z = 1$ → $(1, 0, 0) + \operatorname{Vect}\big((0, 3, 1), (3, 0, -1)\big)$ ; $x - y + 3z = 1$ et $x - y + 3z = 4$ → $\varnothing$.
:::

::: attention Erreur fréquente
Prendre la même solution particulière pour les deux systèmes à deux équations : ils ont la même direction, mais leurs seconds membres diffèrent, ce sont deux droites parallèles distinctes.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Rang, hyperplans et équations",
        "partie": _P[9],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Un endomorphisme injectif de $\mathbb{R}^3$ est bijectif.",
            r"L'ensemble des solutions d'un système linéaire est toujours un sous-espace affine.",
            r"Le noyau d'une forme linéaire non nulle sur $\mathbb{R}_5[X]$ est de dimension $5$.",
            r"Si $u \in \mathcal{L}\big(\mathbb{R}^4\big)$ est de rang $2$, alors $\operatorname{Ker} u = \operatorname{Im} u$.",
            r"Deux plans vectoriels distincts de $\mathbb{R}^3$ se coupent selon une droite.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Théorème du rang** : un endomorphisme injectif de $\mathbb{R}^3$ a un noyau nul, donc $\operatorname{rg} u = 3$ : il est aussi surjectif. Pour $u \in \mathcal{L}\big(\mathbb{R}^4\big)$ de rang $2$, $\dim \operatorname{Ker} u = 2 = \operatorname{rg} u$, mais les deux sous-espaces peuvent différer : $(x, y, z, t) \mapsto (x, y, 0, 0)$ a pour image $\operatorname{Vect}(e_1, e_2)$ et pour noyau $\operatorname{Vect}(e_3, e_4)$ (figure).
2. **Hyperplans** : $\dim \mathbb{R}_5[X] = 6$, donc le noyau d'une forme non nulle est un hyperplan, de dimension $5$ ; deux plans distincts $P$ et $P'$ de $\mathbb{R}^3$ vérifient $P + P' = \mathbb{R}^3$, d'où $\dim(P \cap P') = 2 + 2 - 3 = 1$.
3. **Sous-espaces affines** : un système peut être incompatible, comme $x - z = 1$ et $x - z = 3$ ; l'ensemble vide n'est pas un sous-espace affine.

::: resultat
Justes : un endomorphisme injectif de $\mathbb{R}^3$ est bijectif ; le noyau d'une forme linéaire non nulle sur $\mathbb{R}_5[X]$ est de dimension $5$ ; deux plans vectoriels distincts de $\mathbb{R}^3$ se coupent selon une droite.
:::

::: attention Erreur fréquente
Déduire $\operatorname{Ker} u = \operatorname{Im} u$ de l'égalité des dimensions : deux sous-espaces de même dimension ne sont pas égaux en général.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Espaces, sous-espaces, familles et sommes",
        "intro": "Axiomes d'espace vectoriel, sous-espaces, familles libres ou liées, sommes directes et supplémentaires.",
        "duree": 9,
        "parties": _P[0:4],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Dimension, applications linéaires et endomorphismes",
        "intro": "Rang d'une famille, formule de Grassmann, noyau et injectivité, projecteurs et produits d'endomorphismes.",
        "duree": 9,
        "parties": _P[4:8],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Bases, rang, hyperplans et sous-espaces affines",
        "intro": "Application définie sur une base, théorème du rang, hyperplans et supplémentaires, systèmes et sous-espaces affines.",
        "duree": 9,
        "parties": _P[8:12],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
