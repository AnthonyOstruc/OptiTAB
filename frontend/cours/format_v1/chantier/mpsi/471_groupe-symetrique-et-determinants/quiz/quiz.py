# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Groupe symétrique et déterminants » (MPSI, notion 471).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (composée de deux permutations, deux produits de cycles, cycles disjoints et ordre,
décompositions en transpositions, types de permutations de S₄ ; parallélogramme orienté, deux échanges de vecteurs,
développement d'un déterminant à paramètre, chaîne de calcul de det(−2A⁻¹B), propriétés vérifiées ; matrice
triangulaire, effet des opérations sur les lignes, facteurs de Vandermonde, développement selon une colonne,
comatrice d'ordre 2 ; épreuve : composée de transpositions, cycle de longueur 3, développement de det A_m, règles du
déterminant, deux échanges de colonnes, comatrice et inverse, déterminant d'ordre 4, six matrices M_τ).
Vérifications : verif_quiz.py (permutations composées, cycles, ordres et signatures recalculés ; déterminants,
mineurs, comatrices et inverses recalculés par sympy ; propriétés testées sur des tirages au hasard).
Parties = sections I à VI du cours (cours_472.txt) ; quiz _P[0:2], _P[2:4], _P[4:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Consigne du 04/12 : les choix sont mélangés à l'affichage, aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_471", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 471,
    "titre": "Groupe symétrique et déterminants",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]


def _p5(l):
    return r"$\begin{pmatrix} 1 & 2 & 3 & 4 & 5 \\ " + " & ".join(str(v) for v in l) + r" \end{pmatrix}$"


_LISTE = [
    # ================================================================ quiz 1 : groupe symétrique, signature
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Composée de deux permutations",
        "partie": _P[0],
        "enonce": r"Dans $S_5$, on pose $\sigma = \begin{pmatrix} 1 & 2 & 3 & 4 & 5 \\ 1 & 4 & 2 & 5 & 3 \end{pmatrix}$ et $\tau = \begin{pmatrix} 1 & 2 & 3 & 4 & 5 \\ 2 & 5 & 4 & 1 & 3 \end{pmatrix}$. Quelle est la permutation $\sigma\tau = \sigma \circ \tau$ ?",
        "choix": [_p5([4, 3, 5, 1, 2]), _p5([2, 1, 5, 3, 4]), _p5([4, 5, 2, 1, 3]), _p5([2, 1, 4, 5, 3])],
        "bonne": 0,
        "explication": r"""1. **Ordre de lecture** : $\sigma\tau(i) = \sigma\big(\tau(i)\big)$ : on applique d'abord $\tau$, puis $\sigma$.
2. **Image de chaque entier** : $1 \mapsto 2 \mapsto 4$ ; $2 \mapsto 5 \mapsto 3$ ; $3 \mapsto 4 \mapsto 5$ ; $4 \mapsto 1 \mapsto 1$ ; $5 \mapsto 3 \mapsto 2$ (figure).
3. **Contrôle** : la ligne du bas $4, 3, 5, 1, 2$ contient chaque entier de $1$ à $5$ une seule fois : c'est bien une permutation.

::: resultat
$\sigma\tau = \begin{pmatrix} 1 & 2 & 3 & 4 & 5 \\ 4 & 3 & 5 & 1 & 2 \end{pmatrix}$.
:::

::: attention Erreur fréquente
Appliquer $\sigma$ en premier : on obtient $\tau\sigma = \begin{pmatrix} 1 & 2 & 3 & 4 & 5 \\ 2 & 1 & 5 & 3 & 4 \end{pmatrix}$, différente, car $S_5$ n'est pas commutatif.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Produit de deux cycles",
        "partie": _P[0],
        "enonce": r"Dans $S_4$, on a $(1\ 2\ 3)(1\ 4) = (1\ 4)(1\ 2\ 3)$.",
        "reponse": False,
        "explication": r"""1. **Le produit $(1\ 2\ 3)(1\ 4)$** applique d'abord $(1\ 4)$ : $1 \mapsto 4 \mapsto 4$, $4 \mapsto 1 \mapsto 2$, $2 \mapsto 2 \mapsto 3$, $3 \mapsto 3 \mapsto 1$ : c'est le cycle $(1\ 4\ 2\ 3)$.
2. **Le produit $(1\ 4)(1\ 2\ 3)$** applique d'abord $(1\ 2\ 3)$ : $1 \mapsto 2$, $2 \mapsto 3$, $3 \mapsto 1 \mapsto 4$, $4 \mapsto 4 \mapsto 1$ : c'est le cycle $(1\ 2\ 3\ 4)$ (figure).
3. **Conclure** : l'entier $1$ a pour image $4$ par le produit $(1\ 2\ 3)(1\ 4)$ et $2$ par l'autre : les deux permutations diffèrent.

::: resultat
Faux : $(1\ 2\ 3)(1\ 4) = (1\ 4\ 2\ 3)$, alors que $(1\ 4)(1\ 2\ 3) = (1\ 2\ 3\ 4)$.
:::

::: attention Erreur fréquente
Croire que deux cycles commutent toujours : c'est vrai pour des cycles à supports **disjoints** ; ici les supports $\{1, 2, 3\}$ et $\{1, 4\}$ ont l'entier $1$ en commun.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Ordre d'une permutation",
        "partie": _P[0],
        "enonce": r"Dans $S_8$, on pose $\sigma = \begin{pmatrix} 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 \\ 4 & 6 & 8 & 7 & 2 & 3 & 1 & 5 \end{pmatrix}$. Quel est le plus petit entier $k \ge 1$ tel que $\sigma^k = \mathrm{id}$ ?",
        "nature": "nombre",
        "reponses": ["15"],
        "acceptees": ["15"],
        "refusees": ["8", "30", "5", "3"],
        "tolerance": 0,
        "placeholder": "entier k",
        "explication": r"""1. **Décomposition en cycles** : $1 \mapsto 4 \mapsto 7 \mapsto 1$ donne $(1\ 4\ 7)$ ; $2 \mapsto 6 \mapsto 3 \mapsto 8 \mapsto 5 \mapsto 2$ donne $(2\ 6\ 3\ 8\ 5)$ ; ainsi $\sigma = (1\ 4\ 7)(2\ 6\ 3\ 8\ 5)$ (figure).
2. **Puissances** : ces deux cycles sont à supports disjoints, donc ils commutent et $\sigma^k = (1\ 4\ 7)^k(2\ 6\ 3\ 8\ 5)^k$ ; un cycle $c$ de longueur $p$ vérifie $c^k = \mathrm{id}$ si et seulement si $p$ divise $k$.
3. **Conclure** : il faut que $3$ et $5$ divisent $k$, c'est-à-dire que $15$ divise $k$ ; le plus petit entier convenable est $15$.

::: resultat
$k = 15$.
:::

::: attention Erreur fréquente
Additionner les longueurs des cycles : $3 + 5 = 8$, mais $\sigma^8 = (1\ 4\ 7)^2(2\ 6\ 3\ 8\ 5)^3 \ne \mathrm{id}$ ; c'est le PPCM des longueurs qui compte.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Décomposition en transpositions",
        "partie": _P[1],
        "enonce": r"Associer chaque permutation de $S_5$ à une décomposition en produit de transpositions et à sa signature.",
        "gauche": [_p5([3, 1, 2, 5, 4]), _p5([3, 4, 5, 1, 2]), _p5([1, 2, 5, 4, 3]), _p5([4, 2, 5, 1, 3])],
        "droite": [
            r"$(1\ 3)(3\ 2)(4\ 5)$, $\varepsilon = -1$",
            r"$(1\ 3)(3\ 5)(5\ 2)(2\ 4)$, $\varepsilon = 1$",
            r"$(3\ 5)$, $\varepsilon = -1$",
            r"$(1\ 4)(3\ 5)$, $\varepsilon = 1$",
        ],
        "explication": r"""1. **Cycles disjoints d'abord** : les quatre permutations s'écrivent $(1\ 3\ 2)(4\ 5)$, $(1\ 3\ 5\ 2\ 4)$, $(3\ 5)$ et $(1\ 4)(3\ 5)$.
2. **Un cycle en transpositions** : $(a_1\ a_2\ \cdots\ a_p) = (a_1\ a_2)(a_2\ a_3)\cdots(a_{p-1}\ a_p)$, produit de $p - 1$ transpositions ; ainsi $(1\ 3\ 2) = (1\ 3)(3\ 2)$ et $(1\ 3\ 5\ 2\ 4) = (1\ 3)(3\ 5)(5\ 2)(2\ 4)$ (figure).
3. **Signature** : $\varepsilon = (-1)^k$, où $k$ est le nombre de transpositions : $(-1)^3 = -1$, $(-1)^4 = 1$, $(-1)^1 = -1$ et $(-1)^2 = 1$.

::: resultat
$(1\ 3\ 2)(4\ 5) \to (1\ 3)(3\ 2)(4\ 5)$, $\varepsilon = -1$ ; $(1\ 3\ 5\ 2\ 4) \to (1\ 3)(3\ 5)(5\ 2)(2\ 4)$, $\varepsilon = 1$ ; $(3\ 5) \to (3\ 5)$, $\varepsilon = -1$ ; $(1\ 4)(3\ 5) \to (1\ 4)(3\ 5)$, $\varepsilon = 1$.
:::

::: attention Erreur fréquente
Composer de gauche à droite : $(1\ 3)(3\ 2)$ applique d'abord $(3\ 2)$ ; lu dans l'autre sens, on obtiendrait $(1\ 2\ 3)$ au lieu de $(1\ 3\ 2)$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Signature",
        "partie": _P[1],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Un cycle de longueur $4$ est une permutation paire.",
            r"Pour tout $\sigma \in S_n$, $\varepsilon\big(\sigma^{-1}\big) = \varepsilon(\sigma)$.",
            r"$S_4$ contient exactement $12$ permutations paires.",
            r"Deux décompositions d'une même permutation en produit de transpositions ont toujours le même nombre de facteurs.",
            r"Pour tous $\sigma, \tau \in S_n$, $\varepsilon\big(\sigma\tau\sigma^{-1}\big) = \varepsilon(\tau)$.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Morphisme** : $\varepsilon(\sigma)\,\varepsilon\big(\sigma^{-1}\big) = \varepsilon(\mathrm{id}) = 1$ et $\varepsilon(\sigma) = \pm 1$, donc $\varepsilon\big(\sigma^{-1}\big) = \varepsilon(\sigma)$ ; de même, $\varepsilon\big(\sigma\tau\sigma^{-1}\big) = \varepsilon(\sigma)\,\varepsilon(\tau)\,\varepsilon(\sigma) = \varepsilon(\tau)$.
2. **Comptage** : pour une transposition $t$, l'application $\sigma \mapsto t\sigma$ échange les permutations paires et impaires : elles sont aussi nombreuses, soit $\frac{4!}{2} = 12$ permutations paires dans $S_4$ (figure).
3. **Contre-exemples** : un cycle de longueur $4$ a pour signature $(-1)^{4-1} = -1$ ; et $(1\ 2) = (1\ 3)(2\ 3)(1\ 3)$ s'écrit avec $1$ ou avec $3$ transpositions : seule la **parité** du nombre de facteurs est fixée.

::: resultat
Justes : $\varepsilon\big(\sigma^{-1}\big) = \varepsilon(\sigma)$ ; $S_4$ contient $12$ permutations paires ; $\varepsilon\big(\sigma\tau\sigma^{-1}\big) = \varepsilon(\tau)$.
:::

::: attention Erreur fréquente
Croire qu'un cycle de longueur paire est une permutation paire : un cycle de longueur $p$ est un produit de $p - 1$ transpositions, sa signature vaut $(-1)^{p-1}$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : formes alternées, déterminant d'un endomorphisme
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Déterminant de deux vecteurs",
        "partie": _P[2],
        "enonce": r"Dans $\mathbb{R}^2$, muni de sa base canonique $\mathcal{B}$, on pose $u = (3, -2)$ et $v = (4, 3)$. Que vaut $\operatorname{det}_{\mathcal{B}}(u, v)$ ?",
        "choix": [r"$17$", r"$-17$", r"$1$", r"$6$"],
        "bonne": 0,
        "explication": r"""1. **Formule** : les coordonnées de $u$ et de $v$ s'écrivent en colonnes, et $\begin{vmatrix} a & b \\ c & d \end{vmatrix} = ad - bc$.
2. **Calcul** : $\operatorname{det}_{\mathcal{B}}(u, v) = \begin{vmatrix} 3 & 4 \\ -2 & 3 \end{vmatrix} = 3 \times 3 - 4 \times (-2) = 9 + 8 = 17$.
3. **Lecture géométrique** : $17$ est l'aire du parallélogramme construit sur $u$ et $v$ ; le signe $+$ indique qu'on tourne de $u$ vers $v$ dans le sens direct (figure).

::: resultat
$\operatorname{det}_{\mathcal{B}}(u, v) = 17$.
:::

::: attention Erreur fréquente
Perdre le signe de la coordonnée $-2$ : on écrit $9 - 8 = 1$, alors que $-4 \times (-2) = +8$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Forme trilinéaire alternée",
        "partie": _P[2],
        "enonce": r"Soient $f$ une forme trilinéaire alternée sur un espace vectoriel $E$ et $x, y, z \in E$ tels que $f(x, y, z) = 4$. Alors $f(y, z, x) = 4$.",
        "reponse": True,
        "explication": r"""1. **Règle** : pour une forme $n$-linéaire alternée, échanger deux vecteurs change le signe ; plus généralement, $f\big(x_{\sigma(1)}, \dots, x_{\sigma(n)}\big) = \varepsilon(\sigma)\,f(x_1, \dots, x_n)$.
2. **Deux échanges** : $(x, y, z) \to (y, x, z) \to (y, z, x)$ ; chaque échange change le signe (figure).
3. **Conclure** : $f(y, z, x) = (-1)^2 f(x, y, z) = 4$ ; la permutation circulaire des trois vecteurs est un cycle de longueur $3$, de signature $1$.

::: resultat
Vrai : $f(y, z, x) = 4$.
:::

::: attention Erreur fréquente
Croire que tout changement d'ordre change le signe : c'est vrai pour l'échange de deux vecteurs, pas pour une permutation circulaire de trois vecteurs.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Caractérisation des bases",
        "partie": _P[2],
        "enonce": r"Pour quelle valeur du réel $a$ la famille $\big((1, 2, 1), (2, a, 0), (0, 1, 2)\big)$ n'est-elle pas une base de $\mathbb{R}^3$ ?",
        "nature": "nombre",
        "reponses": ["3"],
        "acceptees": ["3"],
        "refusees": ["-3", "0", "6"],
        "tolerance": 0,
        "placeholder": "valeur de a",
        "explication": r"""1. **Critère** : trois vecteurs de $\mathbb{R}^3$ forment une base si et seulement si leur déterminant dans la base canonique est non nul.
2. **Calcul** : vecteurs en colonnes, développement selon la ligne $1$ : $\begin{vmatrix} 1 & 2 & 0 \\ 2 & a & 1 \\ 1 & 0 & 2 \end{vmatrix} = 1 \times (2a - 0) - 2 \times (4 - 1) + 0 = 2a - 6$ (figure).
3. **Conclure** : $2a - 6 = 0$ si et seulement si $a = 3$ ; pour $a = 3$, on a bien $(2, 3, 0) = 2\,(1, 2, 1) - (0, 1, 2)$ : la famille est liée.

::: resultat
$a = 3$.
:::

::: attention Erreur fréquente
Oublier le signe $-$ du cofacteur d'indice $(1, 2)$ : on trouve $2a + 6$, et la valeur fausse $a = -3$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Déterminant d'un produit",
        "partie": _P[3],
        "enonce": r"Soient $A, B \in \mathcal{M}_3(\mathbb{R})$ telles que $\det A = 4$ et $\det B = 6$. Remettre dans l'ordre les étapes du calcul de $\det\bigl(-2A^{-1}B\bigr)$.",
        "etapes": [
            r"Sortir le scalaire, la matrice étant d'ordre $3$ : $\det\bigl(-2A^{-1}B\bigr) = (-2)^3\det\bigl(A^{-1}B\bigr).$",
            r"Utiliser le produit : $(-2)^3\det\bigl(A^{-1}B\bigr) = -8\det\bigl(A^{-1}\bigr)\det B.$",
            r"Remplacer, avec $\det\bigl(A^{-1}\bigr) = \dfrac{1}{4}$ : on obtient $-8 \times \dfrac{1}{4} \times 6.$",
            r"Conclure : $\det\bigl(-2A^{-1}B\bigr) = -12.$",
        ],
        "explication": r"""1. **Le scalaire** : $-2A^{-1}B$ est d'ordre $3$ ; chacune de ses colonnes est multipliée par $-2$, donc $\det(-2M) = (-2)^3\det M = -8\det M$.
2. **Produit et inverse** : $\det\bigl(A^{-1}B\bigr) = \det\bigl(A^{-1}\bigr)\det B$ et $\det\bigl(A^{-1}\bigr) = \frac{1}{\det A} = \frac{1}{4}$ (figure).
3. **Calcul** : $-8 \times \frac{1}{4} \times 6 = -12$ ; chaque étape reprend l'expression obtenue à l'étape précédente.

::: resultat
Scalaire, produit, remplacement, conclusion : $\det\bigl(-2A^{-1}B\bigr) = -12$.
:::

::: attention Erreur fréquente
Écrire $\det(-2M) = -2\det M$ : on trouverait $-3$ ; en dimension $3$, le facteur est $(-2)^3 = -8$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Propriétés du déterminant",
        "partie": _P[3],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Pour $A, B \in \mathcal{M}_n(\mathbb{K})$, $\det(A + B) = \det A + \det B$.",
            r"Pour $A, B \in \mathcal{M}_n(\mathbb{K})$, $\det(AB) = \det(BA)$.",
            r"Un endomorphisme $u$ d'un espace de dimension finie est bijectif si et seulement si $\det u = 1$.",
            r"Si $A \in \mathcal{M}_n(\mathbb{R})$ vérifie $A^\top A = I_n$, alors $\det A \in \{-1, 1\}$.",
            r"Une symétrie $s$ de $\mathbb{R}^3$ par rapport à un plan, parallèlement à une droite, vérifie $\det s = -1$.",
        ],
        "bonnes": [1, 3, 4],
        "explication": r"""1. **Produits** : $\det(AB) = \det A \det B = \det B \det A = \det(BA)$ ; et $\det\bigl(A^\top A\bigr) = (\det A)^2 = 1$ donne $\det A = \pm 1$.
2. **Symétrie** : dans une base formée de deux vecteurs du plan et d'un vecteur de la droite, la matrice de $s$ est $\operatorname{diag}(1, 1, -1)$, de déterminant $-1$ (figure).
3. **Contre-exemples** : $\det(I_2 + I_2) = \det(2I_2) = 4 \ne 1 + 1$ ; un endomorphisme est bijectif si et seulement si $\det u \ne 0$ : $2\,\mathrm{id}_{\mathbb{R}^3}$ est bijectif, de déterminant $8$.

::: resultat
Justes : $\det(AB) = \det(BA)$ ; $A^\top A = I_n$ entraîne $\det A \in \{-1, 1\}$ ; la symétrie $s$ vérifie $\det s = -1$.
:::

::: attention Erreur fréquente
Croire le déterminant additif : il est multiplicatif, et seulement linéaire par rapport à **chaque colonne** prise séparément.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : calcul des déterminants, comatrice
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Matrice triangulaire",
        "partie": _P[4],
        "enonce": r"Que vaut le déterminant $\begin{vmatrix} 2 & 5 & -1 \\ 0 & -3 & 4 \\ 0 & 0 & 2 \end{vmatrix}$ ?",
        "choix": [r"$-12$", r"$12$", r"$1$", r"$-6$"],
        "bonne": 0,
        "explication": r"""1. **Forme** : la matrice est triangulaire supérieure, avec des zéros sous la diagonale.
2. **Règle** : le déterminant d'une matrice triangulaire est le produit de ses coefficients diagonaux ; les coefficients au-dessus de la diagonale n'interviennent pas (figure).
3. **Calcul** : $2 \times (-3) \times 2 = -12$.

::: resultat
Le déterminant vaut $-12$.
:::

::: attention Erreur fréquente
Additionner les coefficients diagonaux : $2 - 3 + 2 = 1$ est la trace de la matrice, pas son déterminant.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Opérations sur les lignes",
        "partie": _P[4],
        "enonce": r"Pour toute matrice $A \in \mathcal{M}_3(\mathbb{R})$, l'opération $L_2 \leftarrow 3L_2 - 4L_1$ ne change pas le déterminant.",
        "reponse": False,
        "explication": r"""1. **Décomposer** : $L_2 \leftarrow 3L_2 - 4L_1$ revient à faire $L_2 \leftarrow 3L_2$, puis $L_2 \leftarrow L_2 - 4L_1$.
2. **Effet de chaque opération** : multiplier une ligne par $3$ multiplie le déterminant par $3$ ; ajouter à une ligne un multiple d'une autre ligne ne le change pas (figure).
3. **Conclure** : le déterminant est multiplié par $3$ ; pour $A = I_3$, on obtient les lignes $(1, 0, 0)$, $(-4, 3, 0)$, $(0, 0, 1)$, de déterminant $3 \ne 1$.

::: resultat
Faux : l'opération multiplie le déterminant par $3$.
:::

::: attention Erreur fréquente
Penser que toute combinaison de lignes est sans effet : seule $L_i \leftarrow L_i + \lambda L_j$, avec $j \ne i$ et le coefficient $1$ devant $L_i$, conserve le déterminant.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Déterminant de Vandermonde",
        "partie": _P[4],
        "enonce": r"Calculer le déterminant $\begin{vmatrix} 1 & 1 & 1 \\ -1 & 2 & 3 \\ 1 & 4 & 9 \end{vmatrix}$.",
        "nature": "nombre",
        "reponses": ["12"],
        "acceptees": ["12"],
        "refusees": ["-12", "6", "0"],
        "tolerance": 0,
        "placeholder": "valeur",
        "explication": r"""1. **Reconnaître** : les colonnes sont $(1, a, a^2)$ pour $a = -1$, $2$ et $3$ : c'est le déterminant de Vandermonde $V(-1, 2, 3)$.
2. **Formule** : $V(a_1, a_2, a_3) = \prod_{i \lt j}(a_j - a_i) = (a_2 - a_1)(a_3 - a_1)(a_3 - a_2)$ (figure).
3. **Calcul** : $(2 + 1)(3 + 1)(3 - 2) = 3 \times 4 \times 1 = 12$.

::: resultat
Le déterminant vaut $12$.
:::

::: attention Erreur fréquente
Écrire les différences dans l'autre sens, $a_i - a_j$ : on change le signe des trois facteurs et l'on trouve $-12$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Développement selon une colonne",
        "partie": _P[4],
        "enonce": r"Remettre dans l'ordre les étapes du calcul de $\Delta = \begin{vmatrix} 1 & 0 & 2 & 1 \\ 3 & 0 & 1 & 0 \\ 2 & 5 & 1 & 3 \\ 1 & 0 & 0 & 2 \end{vmatrix}$.",
        "etapes": [
            r"Choisir la colonne $2$, dont le seul coefficient non nul est $a_{3,2} = 5.$",
            r"Développer selon cette colonne : $\Delta = (-1)^{3+2} \times 5 \times \Delta_{3,2} = -5\,\Delta_{3,2}.$",
            r"Calculer le mineur : $\Delta_{3,2} = \begin{vmatrix} 1 & 2 & 1 \\ 3 & 1 & 0 \\ 1 & 0 & 2 \end{vmatrix} = -11.$",
            r"Conclure : $\Delta = -5 \times (-11) = 55.$",
        ],
        "explication": r"""1. **Choix de la colonne** : la colonne $2$ ne contient qu'un coefficient non nul, $a_{3,2} = 5$ ; le développement selon cette colonne n'a qu'un terme.
2. **Signe** : la place $(3, 2)$ porte le signe $(-1)^{3+2} = -1$ (figure).
3. **Le mineur** : on supprime la ligne $3$ et la colonne $2$ ; $\Delta_{3,2} = 1 \times (2 - 0) - 2 \times (6 - 0) + 1 \times (0 - 1) = -11$, d'où $\Delta = 55$.

::: resultat
Colonne, développement, mineur, conclusion : $\Delta = 55$.
:::

::: attention Erreur fréquente
Oublier le signe $(-1)^{3+2}$ : on trouverait $\Delta = -55$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Comatrice",
        "partie": _P[5],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Pour toute $A \in \mathcal{M}_n(\mathbb{K})$, $A\operatorname{Com}(A)^\top = \det(A)\,I_n$.",
            r"Si $A$ est inversible, $A^{-1} = \dfrac{1}{\det A}\operatorname{Com}(A)$.",
            r"Si $\det A = 0$, alors $\operatorname{Com}(A) = 0$.",
            r"$\operatorname{Com}\begin{pmatrix} 4 & 7 \\ 1 & 2 \end{pmatrix} = \begin{pmatrix} 2 & -1 \\ -7 & 4 \end{pmatrix}$.",
            r"Si $A \in \mathcal{M}_n(\mathbb{Z})$ et $\det A \in \{-1, 1\}$, alors $A^{-1} \in \mathcal{M}_n(\mathbb{Z})$.",
        ],
        "bonnes": [0, 3, 4],
        "explication": r"""1. **Formule** : $A\operatorname{Com}(A)^\top = \det(A)\,I_n$ pour toute $A$ ; si $\det A \ne 0$, $A^{-1} = \frac{1}{\det A}\operatorname{Com}(A)^\top$, avec la **transposée** : la matrice $\begin{pmatrix} 4 & 7 \\ 1 & 2 \end{pmatrix}$, de déterminant $1$, a pour inverse $\begin{pmatrix} 2 & -7 \\ -1 & 4 \end{pmatrix}$, et non sa comatrice.
2. **Ordre 2** : les cofacteurs de $\begin{pmatrix} 4 & 7 \\ 1 & 2 \end{pmatrix}$ sont $2$, $-1$, $-7$ et $4$ (figure) ; et $\begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$, de déterminant nul, a pour comatrice $\begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix} \ne 0$.
3. **Coefficients entiers** : les cofacteurs d'une matrice à coefficients entiers sont des entiers ; si $\det A = \pm 1$, alors $A^{-1} = \pm\operatorname{Com}(A)^\top$ est à coefficients entiers.

::: resultat
Justes : $A\operatorname{Com}(A)^\top = \det(A)\,I_n$ ; $\operatorname{Com}\begin{pmatrix} 4 & 7 \\ 1 & 2 \end{pmatrix} = \begin{pmatrix} 2 & -1 \\ -7 & 4 \end{pmatrix}$ ; si $\det A = \pm 1$, l'inverse est à coefficients entiers.
:::

::: attention Erreur fréquente
Oublier la transposition dans la formule de l'inverse : l'oubli ne se voit pas sur une matrice symétrique, mais change le résultat dès que la comatrice n'est pas symétrique.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Groupe symétrique, transpositions et signature",
        "intro": "Composée de deux permutations, produits de cycles, ordre d'une permutation, décomposition en transpositions et signature.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Formes alternées et déterminant d'un endomorphisme",
        "intro": "Déterminant de deux vecteurs, formes trilinéaires alternées, caractérisation des bases, déterminant d'un produit, d'un inverse et d'une symétrie.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Calcul des déterminants et comatrice",
        "intro": "Matrices triangulaires, opérations sur les lignes, déterminant de Vandermonde, développement selon une colonne, comatrice et inverse.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
