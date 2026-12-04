# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Raisonnement et vocabulaire ensembliste » (MPSI, notion 114).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (négation mécanique d'un énoncé quantifié, tables de vérité, tableau des raisonnements,
courbes de l'analyse-synthèse, chaîne d'une récurrence double, restes, termes d'une récurrence forte, diagramme de
Venn, produit cartésien, image directe d'un intervalle, diagramme sagittal, classes modulo 6, bijection homographique,
chaînes d'une relation d'ordre). Vérifications : verif_quiz.py (tables de vérité calculées, ensembles calculés,
récurrences calculées sur de nombreux rangs, propriétés des relations testées sur des intervalles d'entiers, sympy
pour les équations). Parties = sections I à VI du cours (cours_479.txt) ; 6 parties → quiz _P[0:2], _P[2:4], _P[4:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py) : « f minorée »,
(2 > 3) ⇒ (π = 3), (P ou Q) ⇒ R, √3, x + y > 2, n² + n, f(x) + 2f(−x) = x², √(2x + 8) = x, u_{n+2} = 5u_{n+1} − 6u_n,
10^n + 1 et 9, u_{n+1} = u_0 + … + u_n, A = {1, 2, 4, 6} et B = {2, 3, 6, 7}, {0, 1, 2} × {p, q, r, s},
x² − 2x sur [−1 ; 2], n ↦ 2n + 1 sur Z, classes modulo 6 dans {1, …, 20}, (2x + 1)/(x − 1), b = 2^k a ;
épreuve : la moitié entière ⌊n/2⌋.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_114", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 114,
    "titre": "Raisonnement et vocabulaire ensembliste",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : logique et modes de raisonnement
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Nier un énoncé quantifié",
        "partie": _P[0],
        "enonce": r"Soit $f : \mathbb{R} \to \mathbb{R}$. L'énoncé « $f$ est minorée » s'écrit $\exists m \in \mathbb{R},\ \forall x \in \mathbb{R},\ f(x) \ge m$. Quelle est sa négation ?",
        "choix": [
            r"$\forall m \in \mathbb{R},\ \exists x \in \mathbb{R},\ f(x) \lt m$",
            r"$\exists m \in \mathbb{R},\ \forall x \in \mathbb{R},\ f(x) \lt m$",
            r"$\forall m \in \mathbb{R},\ \exists x \in \mathbb{R},\ f(x) \le m$",
            r"$\forall m \in \mathbb{R},\ \forall x \in \mathbb{R},\ f(x) \lt m$",
        ],
        "bonne": 0,
        "explication": r"""1. **Échanger les quantificateurs** : $\exists m$ devient $\forall m$ et $\forall x$ devient $\exists x$, dans le même ordre ; l'ensemble $\mathbb{R}$ ne change pas (figure).
2. **Nier la propriété** : la négation de $f(x) \ge m$ est $f(x) \lt m$, avec une inégalité **stricte**.
3. **Relire** : « pour tout réel $m$, il existe un réel $x$ tel que $f(x) \lt m$ » : $f$ passe sous n'importe quel niveau $m$, c'est bien « $f$ n'est pas minorée » (par exemple $x \mapsto x$).

::: resultat
$\text{non}(f \text{ minorée}) : \forall m \in \mathbb{R},\ \exists x \in \mathbb{R},\ f(x) \lt m$.
:::

::: attention Erreur fréquente
Nier seulement l'inégalité en gardant les quantificateurs : « $\exists m,\ \forall x,\ f(x) \lt m$ » dit que $f$ est majorée (strictement), ce qui est une tout autre propriété. Et la négation de $\ge$ est $\lt$, pas $\le$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Valeur de vérité d'une implication",
        "partie": _P[0],
        "enonce": r"L'implication « $(2 \gt 3) \Rightarrow (\pi = 3)$ » est vraie.",
        "reponse": True,
        "explication": r"""1. **Les deux propositions** : $P$ : « $2 \gt 3$ » est fausse ; $Q$ : « $\pi = 3$ » est fausse.
2. **La table de vérité** : $P \Rightarrow Q$ n'est fausse que si $P$ est vraie et $Q$ fausse. Ici, on est sur la ligne « $P$ fausse, $Q$ fausse », où l'implication est vraie (figure).
3. **Le sens** : $P \Rightarrow Q$ équivaut à « $\text{non}(P)$ ou $Q$ », vraie dès que $\text{non}(P)$ est vraie. Une implication ne dit rien quand son hypothèse est fausse.

::: resultat
Vrai : une implication dont l'hypothèse est fausse est vraie.
:::

::: attention Erreur fréquente
Juger l'implication fausse parce que la conclusion « $\pi = 3$ » est fausse : seule la ligne « $P$ vraie, $Q$ fausse » rend une implication fausse.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Table de vérité",
        "partie": _P[0],
        "enonce": r"Dans la table de vérité de $(P \text{ ou } Q) \Rightarrow R$, combien de lignes, sur les $8$, donnent la valeur « faux » ?",
        "nature": "nombre",
        "reponses": ["3"],
        "acceptees": ["3"],
        "refusees": ["1", "2", "4", "5"],
        "tolerance": 0,
        "placeholder": "nombre de lignes",
        "explication": r"""1. **Quand une implication est fausse** : $A \Rightarrow R$ est fausse exactement quand $A$ est vraie et $R$ fausse ; ici, $A$ est « $P$ ou $Q$ ».
2. **Compter** : $R$ est fausse sur $4$ lignes ; parmi elles, « $P$ ou $Q$ » est vraie sauf quand $P$ et $Q$ sont toutes deux fausses. Il reste $3$ lignes (figure).
3. **Contrôle** : les $5$ autres lignes sont vraies : les $4$ lignes où $R$ est vraie, et la ligne où $P$, $Q$ et $R$ sont fausses (hypothèse fausse).

::: resultat
$3$ lignes sur $8$ donnent « faux ».
:::

::: attention Erreur fréquente
Prendre le « ou » au sens exclusif : la ligne « $P$ et $Q$ vraies, $R$ fausse » est oubliée et on trouve $2$. En mathématiques, le « ou » est **inclusif**.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Choisir le raisonnement",
        "partie": _P[1],
        "enonce": r"Associer chaque énoncé au mode de raisonnement le mieux adapté pour le démontrer.",
        "gauche": [
            r"$\sqrt{3}$ est irrationnel",
            r"Pour tous réels $x, y$ : si $x + y \gt 2$, alors $x \gt 1$ ou $y \gt 1$",
            r"Pour tout entier $n$, $n^2 + n$ est pair",
            r"Trouver les $f : \mathbb{R} \to \mathbb{R}$ telles que $f(x) + 2f(-x) = x^2$ pour tout réel $x$",
        ],
        "droite": [
            r"Par l'absurde",
            r"Par contraposition",
            r"Par disjonction de cas",
            r"Par analyse-synthèse",
        ],
        "explication": r"""1. **Absurde** : si $\sqrt{3} = \dfrac{p}{q}$ avec $p$ et $q$ premiers entre eux, alors $p^2 = 3q^2$, donc $3$ divise $p$, puis $3$ divise $q$ : contradiction.
2. **Contraposition et cas** : la contraposée « $x \le 1$ et $y \le 1 \Rightarrow x + y \le 2$ » s'obtient en additionnant ; pour $n^2 + n = n(n + 1)$, si $n$ est pair c'est fini, sinon $n + 1$ est pair (figure).
3. **Analyse-synthèse** : en remplaçant $x$ par $-x$, on obtient $f(-x) + 2f(x) = x^2$ ; le système donne $f(x) = \dfrac{x^2}{3}$ (analyse, unicité). On vérifie que cette fonction convient : $\dfrac{x^2}{3} + \dfrac{2x^2}{3} = x^2$ (synthèse, existence).

::: resultat
$\sqrt{3}$ : absurde ; $x + y \gt 2$ : contraposition ; $n^2 + n$ : disjonction de cas ; équation fonctionnelle : analyse-synthèse.
:::

::: attention Erreur fréquente
Démontrer la réciproque au lieu de la contraposée : « si $x \gt 1$ ou $y \gt 1$, alors $x + y \gt 2$ » est d'ailleurs fausse ($x = 2$, $y = -5$). Seule la contraposée équivaut à l'implication.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Analyse-synthèse",
        "partie": _P[1],
        "enonce": r"On cherche les réels $x \ge -4$ tels que $\sqrt{2x + 8} = x$. Cocher les affirmations vraies.",
        "choix": [
            r"Si $x$ est solution, alors $x^2 - 2x - 8 = 0$",
            r"Les réels $-2$ et $4$ sont solutions",
            r"L'analyse fournit seulement des conditions nécessaires",
            r"L'ensemble des solutions est $\{4\}$",
            r"Élever au carré donne une équation équivalente",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Analyse** : si $\sqrt{2x + 8} = x$, alors, en élevant au carré, $2x + 8 = x^2$, soit $x^2 - 2x - 8 = (x - 4)(x + 2) = 0$ (vrai). Les seuls candidats sont $-2$ et $4$ : ce sont des **conditions nécessaires** (vrai).
2. **Synthèse** : $\sqrt{2 \times 4 + 8} = \sqrt{16} = 4$, donc $4$ convient ; $\sqrt{2 \times (-2) + 8} = \sqrt{4} = 2 \ne -2$, donc $-2$ ne convient pas (figure). L'ensemble des solutions est $\{4\}$ (vrai), et $-2$ n'est pas solution (faux).
3. **Pourquoi** : $a^2 = b^2$ n'entraîne pas $a = b$ ; le carré a ajouté la solution de $\sqrt{2x + 8} = -x$. Ce n'est donc pas une équivalence (faux).

::: resultat
Justes : si $x$ est solution, alors $x^2 - 2x - 8 = 0$ ; l'analyse fournit seulement des conditions nécessaires ; l'ensemble des solutions est $\{4\}$.
:::

::: attention Erreur fréquente
S'arrêter à l'analyse et conclure $\{-2, 4\}$ : une racine carrée n'est jamais négative, donc $x = -2$ ne peut pas convenir. La synthèse n'est pas une formalité.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : récurrence et ensembles
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Choisir le type de récurrence",
        "partie": _P[2],
        "enonce": r"Soit $(u_n)$ définie par $u_0 = 2$, $u_1 = 5$ et $u_{n+2} = 5u_{n+1} - 6u_n$ pour tout $n \in \mathbb{N}$. Pour démontrer que $u_n = 2^n + 3^n$ pour tout $n$, quel raisonnement est le mieux adapté ?",
        "choix": [
            r"Une récurrence double",
            r"Une récurrence simple",
            r"Un raisonnement par l'absurde",
            r"Une disjonction de cas selon la parité de $n$",
        ],
        "bonne": 0,
        "explication": r"""1. **Ce qu'utilise la relation** : $u_{n+2}$ dépend de $u_{n+1}$ **et** de $u_n$ ; l'hérédité a besoin des deux rangs précédents (figure).
2. **Initialisation double** : $u_0 = 2 = 2^0 + 3^0$ et $u_1 = 5 = 2^1 + 3^1$.
3. **Hérédité** : si $u_n = 2^n + 3^n$ et $u_{n+1} = 2^{n+1} + 3^{n+1}$, alors $u_{n+2} = 5\left(2^{n+1} + 3^{n+1}\right) - 6\left(2^n + 3^n\right) = 4 \times 2^n + 9 \times 3^n = 2^{n+2} + 3^{n+2}$.

::: resultat
Une récurrence double, initialisée aux rangs $0$ et $1$.
:::

::: attention Erreur fréquente
Faire une récurrence simple : supposer seulement $u_n = 2^n + 3^n$ ne permet pas de calculer $u_{n+1}$, qui dépend aussi de $u_{n-1}$. Et n'initialiser qu'au rang $0$ laisse la chaîne sans second maillon.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "L'initialisation est indispensable",
        "partie": _P[2],
        "enonce": r"Pour $n \in \mathbb{N}$, on note $P(n)$ : « $10^n + 1$ est divisible par $9$ ». Comme $P(n) \Rightarrow P(n + 1)$ pour tout $n$, la propriété $P(n)$ est vraie pour tout $n \in \mathbb{N}$.",
        "reponse": False,
        "explication": r"""1. **L'hérédité est juste** : $10^{n+1} + 1 = 10\left(10^n + 1\right) - 9$ ; si $9$ divise $10^n + 1$, il divise aussi $10\left(10^n + 1\right) - 9$.
2. **L'initialisation échoue** : $10^0 + 1 = 2$ n'est pas divisible par $9$. Et la propriété n'est vraie à **aucun** rang : comme $10 = 9 + 1$, $10^n + 1$ a toujours pour reste $2$ dans la division par $9$ (figure).
3. **Conclusion** : une hérédité sans initialisation ne démontre rien ; l'affirmation est fausse.

::: resultat
Faux : $P(n)$ est héréditaire mais fausse pour tout $n$.
:::

::: attention Erreur fréquente
Croire que l'hérédité suffit : sans un premier rang vérifié, la chaîne des implications $P(0) \Rightarrow P(1) \Rightarrow \dots$ ne démarre jamais.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Récurrence forte",
        "partie": _P[2],
        "enonce": r"Soit $(u_n)$ définie par $u_0 = 1$ et, pour tout $n \in \mathbb{N}$, $u_{n+1} = u_0 + u_1 + \dots + u_n$. Calculer $u_7$.",
        "nature": "nombre",
        "reponses": ["64"],
        "acceptees": ["64"],
        "refusees": ["128", "127", "32", "63"],
        "tolerance": 0,
        "placeholder": "u₇ = …",
        "explication": r"""1. **Les premiers termes** : $u_1 = u_0 = 1$, $u_2 = 1 + 1 = 2$, $u_3 = 1 + 1 + 2 = 4$, $u_4 = 8$ : on conjecture $u_n = 2^{n-1}$ pour $n \ge 1$ (figure).
2. **Récurrence forte** : si $u_k = 2^{k-1}$ pour tout $k$ compris entre $1$ et $n$, alors $u_{n+1} = 1 + \left(1 + 2 + \dots + 2^{n-1}\right) = 1 + \left(2^n - 1\right) = 2^n$. L'hypothèse porte sur **tous** les rangs précédents, car $u_{n+1}$ les utilise tous.
3. **Conclusion** : $u_7 = 2^6 = 64$.

::: resultat
$u_7 = 64$.
:::

::: attention Erreur fréquente
Conjecturer $u_n = 2^n$ et répondre $128$ : le premier terme $u_0 = 1$ ne suit pas la formule, et $u_1 = 1$ aussi ; la formule $2^{n-1}$ ne vaut qu'à partir de $n = 1$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Opérations sur les parties",
        "partie": _P[3],
        "enonce": r"Dans $E = \{1, 2, \dots, 8\}$, on pose $A = \{1, 2, 4, 6\}$ et $B = \{2, 3, 6, 7\}$. Associer chaque ensemble à la liste de ses éléments.",
        "gauche": [r"$A \cap B$", r"$A \setminus B$", r"$\overline{A \cup B}$", r"$\overline{A} \cap B$"],
        "droite": [r"$\{2, 6\}$", r"$\{1, 4\}$", r"$\{5, 8\}$", r"$\{3, 7\}$"],
        "explication": r"""1. **Ranger les éléments** : $2$ et $6$ sont dans $A$ et dans $B$ ; $1$ et $4$ dans $A$ seulement ; $3$ et $7$ dans $B$ seulement ; $5$ et $8$ dans aucun des deux (figure).
2. **Lire** : $A \cap B = \{2, 6\}$, $A \setminus B = \{1, 4\}$ et $\overline{A} \cap B = B \setminus A = \{3, 7\}$.
3. **De Morgan** : $\overline{A \cup B} = \overline{A} \cap \overline{B} = \{5, 8\}$, les éléments qui ne sont ni dans $A$ ni dans $B$.

::: resultat
$A \cap B = \{2, 6\}$, $A \setminus B = \{1, 4\}$, $\overline{A \cup B} = \{5, 8\}$, $\overline{A} \cap B = \{3, 7\}$.
:::

::: attention Erreur fréquente
Confondre $\overline{A \cup B}$ avec $\overline{A} \cup \overline{B}$ : ce dernier vaut $\overline{A \cap B} = \{1, 3, 4, 5, 7, 8\}$. Le passage au complémentaire échange $\cup$ et $\cap$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Produit cartésien et parties",
        "partie": _P[3],
        "enonce": r"Soient $E = \{0, 1, 2\}$ et $F = \{p, q, r, s\}$. Cocher les affirmations vraies.",
        "choix": [
            r"$E \times F$ compte $12$ éléments",
            r"$(p, 0) \in E \times F$",
            r"$\mathcal{P}(E \times F)$ compte $4\,096$ éléments",
            r"$\{0\} \times F \subset E \times F$",
            r"$E \times F = F \times E$",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Cardinal du produit** : un couple $(x, y)$ de $E \times F$ se forme en choisissant $x$ parmi $3$ éléments, puis $y$ parmi $4$ : $3 \times 4 = 12$ couples (vrai ; figure).
2. **Parties** : un ensemble à $12$ éléments possède $2^{12} = 4\,096$ parties (vrai). Les couples de première composante $0$ forment $\{0\} \times F$, une partie de $E \times F$ (vrai : c'est la ligne verte).
3. **L'ordre compte** : la première composante de $(p, 0)$ est $p \notin E$, donc $(p, 0) \notin E \times F$ (faux) ; ce couple est dans $F \times E$, d'où $E \times F \ne F \times E$ (faux).

::: resultat
Justes : $E \times F$ compte $12$ éléments ; $\mathcal{P}(E \times F)$ compte $4\,096$ éléments ; $\{0\} \times F \subset E \times F$.
:::

::: attention Erreur fréquente
Confondre couple et paire : $(0, p) \ne (p, 0)$, alors que $\{0, p\} = \{p, 0\}$. Un couple est ordonné.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : applications et relations
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Image directe d'un intervalle",
        "partie": _P[4],
        "enonce": r"Soit $f : \mathbb{R} \to \mathbb{R}$, $x \mapsto x^2 - 2x$. Que vaut l'image directe $f\big([-1\,;2]\big)$ ?",
        "choix": [r"$[-1\,;3]$", r"$[0\,;3]$", r"$[-1\,;0]$", r"$\{0, 3\}$"],
        "bonne": 0,
        "explication": r"""1. **Les variations** : $f(x) = (x - 1)^2 - 1$ ; $f$ décroît sur $[-1\,;1]$, croît sur $[1\,;2]$, et son minimum est $f(1) = -1$.
2. **Les valeurs extrêmes** : $f(-1) = 1 + 2 = 3$ et $f(2) = 4 - 4 = 0$ ; sur $[-1\,;2]$, le maximum est $3$ (figure).
3. **Toutes les valeurs intermédiaires** : quand $x$ parcourt $[-1\,;1]$, $f(x)$ décrit continûment $[-1\,;3]$ ; sur $[1\,;2]$, il décrit $[-1\,;0] \subset [-1\,;3]$. Donc $f\big([-1\,;2]\big) = [-1\,;3]$.

::: resultat
$f\big([-1\,;2]\big) = [-1\,;3]$.
:::

::: attention Erreur fréquente
Calculer seulement les images des bornes, $f(-1) = 3$ et $f(2) = 0$, et répondre $[0\,;3]$ : $f$ n'est pas monotone sur $[-1\,;2]$, son minimum $-1$ est atteint en $x = 1$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Injective, surjective, bijective",
        "partie": _P[4],
        "enonce": r"L'application $f : \mathbb{Z} \to \mathbb{Z}$, $n \mapsto 2n + 1$ est bijective.",
        "reponse": False,
        "explication": r"""1. **Injective** : si $2n + 1 = 2m + 1$, alors $n = m$ ; $f$ est injective.
2. **Pas surjective** : $f(n)$ est toujours impair, donc aucun entier pair n'a d'antécédent. Par exemple, $2n + 1 = 0$ donne $n = -\dfrac{1}{2} \notin \mathbb{Z}$ (figure).
3. **Conclusion** : $f$ est injective mais pas surjective, donc pas bijective ; $f(\mathbb{Z})$ est l'ensemble des entiers impairs.

::: resultat
Faux : $f$ est injective, mais pas surjective.
:::

::: attention Erreur fréquente
Raisonner sur $\mathbb{R}$ : $x \mapsto 2x + 1$ est bijective de $\mathbb{R}$ dans $\mathbb{R}$, mais ici l'antécédent $\dfrac{y - 1}{2}$ doit être un **entier**. Les ensembles de départ et d'arrivée font partie de l'application.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Classe d'équivalence",
        "partie": _P[5],
        "enonce": r"Sur $E = \{1, 2, \dots, 20\}$, on définit la relation d'équivalence $a\,\mathcal{R}\,b \iff 6$ divise $a - b$. Combien d'éléments compte la classe d'équivalence de $2$ ?",
        "nature": "nombre",
        "reponses": ["4"],
        "acceptees": ["4"],
        "refusees": ["3", "5", "6"],
        "tolerance": 0,
        "placeholder": "nombre d'éléments",
        "explication": r"""1. **La classe** : $\mathrm{cl}(2) = \{b \in E \mid 6 \text{ divise } 2 - b\}$, c'est-à-dire les éléments de $E$ de la forme $2 + 6k$ avec $k \in \mathbb{Z}$.
2. **Lister** : $2$, $8$, $14$ et $20$ ; le suivant, $26$, dépasse $20$, et $2 - 6 = -4$ n'est pas dans $E$ (figure).
3. **Contrôle** : les $6$ classes forment une partition de $E$ ; leurs effectifs $4 + 4 + 3 + 3 + 3 + 3$ font bien $20$.

::: resultat
$\mathrm{cl}(2) = \{2, 8, 14, 20\}$ compte $4$ éléments.
:::

::: attention Erreur fréquente
Oublier $2$ lui-même (la relation est réflexive : $6$ divise $0$), ou s'arrêter à $14$ : on trouve alors $3$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Démontrer qu'une application est bijective",
        "partie": _P[4],
        "enonce": r"Soit $f : \mathbb{R} \setminus \{1\} \to \mathbb{R} \setminus \{2\}$, $x \mapsto \dfrac{2x + 1}{x - 1}$ (figure). Remettre dans l'ordre les étapes qui prouvent que $f$ est bijective.",
        "figure": "c4_enonce",
        "etapes": [
            r"Fixer $y \in \mathbb{R} \setminus \{2\}$ et résoudre $f(x) = y$, d'inconnue $x \in \mathbb{R} \setminus \{1\}$",
            r"Écrire $2x + 1 = y(x - 1)$, c'est-à-dire $(y - 2)x = y + 1$",
            r"Comme $y \ne 2$, en déduire $x = \dfrac{y + 1}{y - 2}$",
            r"Vérifier que $x \ne 1$ : sinon $y + 1 = y - 2$, ce qui est impossible",
            r"Conclure : $f$ est bijective et $f^{-1}(y) = \dfrac{y + 1}{y - 2}$",
        ],
        "explication": r"""1. **La méthode** : $f$ est bijective si, pour tout $y$ de l'ensemble d'arrivée, l'équation $f(x) = y$ a **une unique** solution dans l'ensemble de départ.
2. **La résolution** : on chasse le dénominateur ($x \ne 1$), puis on divise par $y - 2 \ne 0$ ; on vérifie enfin que la solution appartient à $\mathbb{R} \setminus \{1\}$. Chaque droite horizontale, sauf $y = 2$, coupe la courbe en un seul point (figure).
3. **Contrôle** : $f(2) = \dfrac{5}{1} = 5$ et $\dfrac{5 + 1}{5 - 2} = 2$ : la formule de $f^{-1}$ renvoie bien à $2$.

::: resultat
Fixer $y$ ; chasser le dénominateur ; isoler $x$ ; vérifier $x \ne 1$ ; conclure avec $f^{-1}(y) = \dfrac{y + 1}{y - 2}$.
:::

::: attention Erreur fréquente
Oublier de vérifier que la solution trouvée est dans l'ensemble de départ ($x \ne 1$) : c'est elle qui garantit que $y$ a bien un antécédent **dans** $\mathbb{R} \setminus \{1\}$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Relation d'ordre",
        "partie": _P[5],
        "enonce": r"Sur $\mathbb{N}^*$, on pose $a\,\mathcal{R}\,b$ lorsqu'il existe $k \in \mathbb{N}$ tel que $b = 2^k a$. Cocher les affirmations vraies.",
        "choix": [
            r"$\mathcal{R}$ est réflexive",
            r"$\mathcal{R}$ est symétrique",
            r"$\mathcal{R}$ est une relation d'ordre",
            r"L'ordre $\mathcal{R}$ est total",
            r"$3\,\mathcal{R}\,24$",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Réflexive, transitive** : $a = 2^0 a$, donc $a\,\mathcal{R}\,a$ (vrai) ; si $b = 2^k a$ et $c = 2^\ell b$, alors $c = 2^{k + \ell} a$.
2. **Antisymétrique** : si $b = 2^k a$ et $a = 2^\ell b$, alors $2^{k + \ell} = 1$, donc $k = \ell = 0$ et $a = b$. C'est une relation d'ordre (vrai). Elle n'est pas symétrique : $1\,\mathcal{R}\,2$ mais pas $2\,\mathcal{R}\,1$ (faux).
3. **Ordre partiel** : $24 = 2^3 \times 3$, donc $3\,\mathcal{R}\,24$ (vrai) ; mais $1$ et $3$ ne sont pas comparables, car $3$ n'est pas une puissance de $2$ : l'ordre n'est pas total (faux ; figure).

::: resultat
Justes : $\mathcal{R}$ est réflexive ; $\mathcal{R}$ est une relation d'ordre ; $3\,\mathcal{R}\,24$.
:::

::: attention Erreur fréquente
Croire qu'une relation d'ordre est toujours totale : deux entiers dont le quotient n'est pas une puissance de $2$, comme $1$ et $3$, ne sont pas comparables.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Logique et modes de raisonnement",
        "intro": "Négation d'un énoncé quantifié, valeur de vérité d'une implication, table de vérité, choix du raisonnement et analyse-synthèse.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Récurrence et ensembles",
        "intro": "Récurrences double et forte, rôle de l'initialisation, opérations sur les parties, produit cartésien et ensemble des parties.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Applications et relations",
        "intro": "Image directe, injectivité et surjectivité, classes d'équivalence, bijection et réciproque, relation d'ordre.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
