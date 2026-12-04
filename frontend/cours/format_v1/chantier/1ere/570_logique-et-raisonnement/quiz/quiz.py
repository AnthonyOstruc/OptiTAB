# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Logique et raisonnement » (mathématiques Première, notion 570).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (ensembles énumérés, tables de vérité, sympy).
Parties = sections I à VII du cours (cours_572.txt).
Données différentes du cours (pairs / multiples de 3 dans {1 ; … ; 10}, [-1 ; 4] et [2 ; 7], classe de 30 élèves 18/12/7,
menus 3 × 4, x² = 9, multiple de 6, x³, x² − mx + 9, x² ≥ x, √2, 4a + 6b = 1), des exercices ({1 ; … ; 12},
[-3 ; 2] ∩ [0 ; 5], club 40/25/18/9, codes lettre-chiffre, deux dés, ]-1 ; 4], x² + 1 > 0, carré-rectangle,
x > 3 ⇒ x² > 9, n(n + 1), n² et 3, théâtre 120/30/25/10, n² + 2n) et de la fiche :
diviseurs de 18 et 24 ; 7/12 ; immeuble 48/27/19/11 ; I = [-2 ; 6[ et J = ]1 ; 9] ; pièce puis dé à 4 faces ;
n = 15 et « ou » ; musée lundi/gratuit ; f(x) > 3 ; « se termine par 5 » ; x > 5 pour x ≥ 2 ; (x − 3)(x + 3) ;
x² − 6x + m ; (x + 1)² > x² ; 3n + 1 ; quatre débuts de rédaction ; épreuve : cartes de 1 à 36 (multiples de 4 et de 6).
"""

_CHAPITRE = {
    "notion": 570,
    "titre": "Logique et raisonnement",
    "parties": [
        "Ensembles",
        "Propositions et connecteurs",
        "Quantificateurs",
        "Implication, réciproque, contraposée",
        "Égalités et lettres",
        "Raisonner",
        "Méthodes et erreurs fréquentes",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : ensembles
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Intersection",
        "partie": _P[0],
        "enonce": r"On note $A$ l'ensemble des diviseurs positifs de $18$ et $B$ celui des diviseurs positifs de $24$. L'ensemble $A \cap B$ est :",
        "choix": [
            r"$\{1\,;2\,;3\,;6\}$",
            r"$\{1\,;2\,;3\,;4\,;6\,;8\,;9\,;12\,;18\,;24\}$",
            r"$\{9\,;18\}$",
            r"$\{6\}$",
        ],
        "bonne": 0,
        "explication": r"""1. **En extension** : $A = \{1\,;2\,;3\,;6\,;9\,;18\}$ et $B = \{1\,;2\,;3\,;4\,;6\,;8\,;12\,;24\}$.
2. **Intersection** : on garde les éléments qui sont dans $A$ **et** dans $B$ : $1$, $2$, $3$ et $6$ (zone commune de la figure).
3. **Les autres réponses** : la longue liste est $A \cup B$ (dans $A$ **ou** dans $B$) ; $\{9\,;18\}$ contient les éléments de $A$ qui ne sont pas dans $B$ ; $\{6\}$ ne garde que le plus grand diviseur commun.

::: resultat
$A \cap B = \{1\,;2\,;3\,;6\}$ : ce sont les diviseurs communs de $18$ et de $24$.
:::

::: attention Erreur fréquente
Confondre $\cap$ (« et ») avec $\cup$ (« ou ») : l'intersection est la partie **commune**, elle est incluse dans chacun des deux ensembles.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Ensembles de nombres",
        "partie": _P[0],
        "enonce": r"Le nombre $\dfrac{7}{12}$ est un nombre décimal : $\dfrac{7}{12} \in \mathbb{D}$.",
        "reponse": False,
        "explication": r"""1. **Division** : $7 \div 12 = 0{,}58333\ldots$ : le chiffre $3$ se répète sans fin, l'écriture décimale n'est pas finie.
2. **Justification** : un décimal s'écrit $\dfrac{a}{10^n}$ avec $a$ entier. La fraction $\dfrac{7}{12}$ est irréductible et son dénominateur $12 = 2^2 \times 3$ contient le facteur $3$, qui ne divise aucune puissance de $10$ : on ne peut pas l'écrire avec un dénominateur $10^n$.
3. **Où le placer** : $\dfrac{7}{12}$ est un quotient d'entiers, donc $\dfrac{7}{12} \in \mathbb{Q}$, mais $\dfrac{7}{12} \notin \mathbb{D}$ (figure).

::: resultat
Faux : $\dfrac{7}{12} \in \mathbb{Q}$, mais $\dfrac{7}{12} \notin \mathbb{D}$.
:::

::: attention Erreur fréquente
Lire l'affichage arrondi de la calculatrice ($0{,}583333333$) et conclure « décimal » : l'écran montre un nombre fini de chiffres, mais le $3$ se répète à l'infini.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Cardinal d'une réunion",
        "partie": _P[0],
        "enonce": r"Un immeuble compte $48$ appartements : $27$ ont un balcon, $19$ ont une cave et $11$ ont à la fois un balcon et une cave. Combien d'appartements n'ont **ni** balcon **ni** cave ?",
        "nature": "nombre",
        "reponses": ["13"],
        "placeholder": "un nombre entier",
        "acceptees": ["13", "48-35", "48-(27+19-11)"],
        "refusees": ["35", "2", "24", "37"],
        "explication": r"""1. **Notations** : $B$ : « balcon », $C$ : « cave » ; $\mathrm{Card}(B) = 27$, $\mathrm{Card}(C) = 19$ et $\mathrm{Card}(B \cap C) = 11$.
2. **Réunion** : $\mathrm{Card}(B \cup C) = 27 + 19 - 11 = 35$ appartements ont un balcon ou une cave (au moins l'un des deux).
3. **Complémentaire** : « ni balcon ni cave » est le complémentaire de $B \cup C$ : $48 - 35 = 13$.
4. **Contrôle par zones** (figure) : $16$ ont seulement un balcon, $11$ les deux, $8$ seulement une cave, $13$ aucun des deux ; $16 + 11 + 8 + 13 = 48$.

::: resultat
$13$ appartements n'ont ni balcon ni cave.
:::

::: attention Erreur fréquente
Calculer $48 - 27 - 19 = 2$ : les $11$ appartements qui ont les deux ont alors été retirés deux fois ; on passe par $\mathrm{Card}(B \cup C) = 27 + 19 - 11$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Intervalles",
        "partie": _P[0],
        "enonce": r"On pose $I = [-2\,;6[$ et $J = {]}1\,;9]$. Associer chaque ensemble à son écriture.",
        "gauche": [r"$I \cap J$", r"$I \cup J$", r"Complémentaire de $I$ dans $\mathbb{R}$", r"Complémentaire de $J$ dans $\mathbb{R}$"],
        "droite": [r"${]}1\,;6{[}$", r"$[-2\,;9]$", r"${]}{-\infty}\,;-2{[} \cup [6\,;+\infty{[}$", r"${]}{-\infty}\,;1] \cup {]}9\,;+\infty{[}$"],
        "explication": r"""1. **Placer sur une droite** (figure) : $I$ va de $-2$ (inclus) à $6$ (exclu) ; $J$ va de $1$ (exclu) à $9$ (inclus).
2. **Intersection** : la partie commune va de $1$ à $6$ ; $1$ est exclu (il n'est pas dans $J$) et $6$ aussi (il n'est pas dans $I$) : $I \cap J = {]}1\,;6{[}$.
3. **Réunion** : les deux intervalles se chevauchent ; on va de $-2$ à $9$ sans trou, bornes incluses : $I \cup J = [-2\,;9]$.
4. **Complémentaires** : on prend tout le reste de la droite ; chaque borne change de statut : $\overline{I} = {]}{-\infty}\,;-2{[} \cup [6\,;+\infty{[}$ et $\overline{J} = {]}{-\infty}\,;1] \cup {]}9\,;+\infty{[}$.

::: resultat
$I \cap J = {]}1\,;6{[}$ ; $I \cup J = [-2\,;9]$ ; $\overline{I} = {]}{-\infty}\,;-2{[} \cup [6\,;+\infty{[}$ ; $\overline{J} = {]}{-\infty}\,;1] \cup {]}9\,;+\infty{[}$.
:::

::: attention Erreur fréquente
Garder le même crochet en passant au complémentaire : $6$ est exclu de $I$, il appartient donc au complémentaire de $I$ : on écrit $[6\,;+\infty[$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Produit cartésien",
        "partie": _P[0],
        "enonce": r"On lance une pièce (pile $P$ ou face $F$), puis un dé à quatre faces numérotées de $1$ à $4$. On note les résultats par un couple : l'univers est $\Omega = \{P\,;F\} \times \{1\,;2\,;3\,;4\}$. Cocher les affirmations justes.",
        "choix": [
            r"$\Omega$ contient $8$ issues",
            r"$(F\,;3) \in \Omega$",
            r"$(3\,;F) \in \Omega$",
            r"$\{(P\,;1)\,;(P\,;2)\,;(P\,;3)\,;(P\,;4)\} \subset \Omega$",
            r"$\mathrm{Card}(\Omega) = 2 + 4 = 6$",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Cardinal** : $\mathrm{Card}(\Omega) = 2 \times 4 = 8$ : chacun des $2$ résultats de la pièce se combine avec chacun des $4$ résultats du dé (tableau de la figure). « $8$ issues » est juste, « $2 + 4 = 6$ » est faux.
2. **Ordre du couple** : le premier terme est la pièce, le second le dé : $(F\,;3) \in \Omega$ est juste ; $(3\,;F)$ n'est pas un élément de $\Omega$ : faux.
3. **Inclusion** : les quatre couples « pile, puis un numéro » sont tous des éléments de $\Omega$ (première ligne du tableau) : cet ensemble est inclus dans $\Omega$ : juste.

::: resultat
Justes : $\Omega$ contient $8$ issues ; $(F\,;3) \in \Omega$ ; $\{(P\,;1)\,;(P\,;2)\,;(P\,;3)\,;(P\,;4)\} \subset \Omega$.
:::

::: attention Erreur fréquente
Ajouter les cardinaux au lieu de les multiplier : $\mathrm{Card}(A \times B) = \mathrm{Card}(A) \times \mathrm{Card}(B)$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : propositions, quantificateurs, implication
    {
        "id": "b1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le « ou » inclusif",
        "partie": _P[1],
        "enonce": r"Pour $n = 15$, la proposition « $n$ est un multiple de $3$ **ou** $n$ est un multiple de $5$ » est fausse, puisque $15$ vérifie les deux propriétés.",
        "reponse": False,
        "explication": r"""1. **Les deux propositions** : « $15$ est un multiple de $3$ » est vraie ($15 = 3 \times 5$) ; « $15$ est un multiple de $5$ » est vraie aussi.
2. **Le « ou » mathématique est inclusif** : « $P$ ou $Q$ » est vraie dès que l'une **au moins** des deux est vraie, donc aussi lorsque les deux le sont (ligne verte de la figure).
3. **Conclusion** : pour $n = 15$, la proposition est vraie.

::: resultat
Faux : la proposition est vraie pour $n = 15$, car le « ou » est inclusif.
:::

::: attention Erreur fréquente
Lire « ou » au sens « l'un ou l'autre, mais pas les deux » : en mathématiques, « $P$ ou $Q$ » n'est fausse que si $P$ et $Q$ sont fausses toutes les deux.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Négation de « et »",
        "partie": _P[1],
        "enonce": r"Quelle est la négation de « ce musée est ouvert le lundi **et** il est gratuit » ?",
        "choix": [
            "Ce musée est fermé le lundi ou il est payant",
            "Ce musée est fermé le lundi et il est payant",
            "Ce musée est ouvert le lundi ou il est gratuit",
            "Ce musée est fermé le lundi et il est gratuit",
        ],
        "bonne": 0,
        "explication": r"""1. **Règle** : non ($P$ et $Q$) $=$ (non $P$) ou (non $Q$).
2. **Ici** : $P$ : « ouvert le lundi », dont la négation est « fermé le lundi » ; $Q$ : « gratuit », dont la négation est « payant ».
3. **Sens** : il suffit qu'**une** des deux conditions manque pour que la phrase de départ soit fausse : cela fait trois cas sur quatre (cases vertes de la figure).

::: resultat
« Ce musée est fermé le lundi ou il est payant. »
:::

::: attention Erreur fréquente
Nier chaque morceau en gardant « et » : « fermé le lundi et payant » ne décrit qu'un seul des trois cas où la phrase de départ est fausse.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Négation de « il existe »",
        "partie": _P[2],
        "enonce": r"$f$ est une fonction définie sur $\mathbb{R}$. Quelle est la négation de « il existe un réel $x$ tel que $f(x) \gt 3$ » ?",
        "choix": [
            r"Pour tout réel $x$, $f(x) \le 3$",
            r"Il existe un réel $x$ tel que $f(x) \le 3$",
            r"Pour tout réel $x$, $f(x) \lt 3$",
            r"Pour tout réel $x$, $f(x) \gt 3$",
        ],
        "bonne": 0,
        "explication": r"""1. **Quantificateur** : la négation de « il existe $x$ tel que $P(x)$ » est « pour tout $x$, non $P(x)$ ».
2. **Inégalité** : la négation de « $f(x) \gt 3$ » est « $f(x) \le 3$ » ; le cas $f(x) = 3$ en fait partie.
3. **Lecture graphique** (figure) : la négation dit que la courbe de $f$ ne passe **jamais** au-dessus de la droite d'équation $y = 3$ ; elle peut la toucher.

::: resultat
« Pour tout réel $x$, $f(x) \le 3$. »
:::

::: attention Erreur fréquente
Changer le quantificateur mais écrire « $f(x) \lt 3$ » : la négation d'une inégalité stricte est une inégalité **large**.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Réciproque et contraposée",
        "partie": _P[3],
        "enonce": r"On considère l'implication : « si l'écriture d'un entier naturel se termine par $5$, alors cet entier est un multiple de $5$ ». Cocher les affirmations justes.",
        "choix": [
            "L'implication est vraie",
            "Sa réciproque est vraie",
            r"Sa contraposée est : « si un entier naturel n'est pas un multiple de $5$, alors son écriture ne se termine pas par $5$ »",
            r"« Se terminer par $5$ » est une condition nécessaire pour « être un multiple de $5$ »",
            r"« Être un multiple de $5$ » est une condition nécessaire pour « se terminer par $5$ »",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **L'implication** : un entier qui se termine par $5$ s'écrit $10k + 5 = 5(2k + 1)$ avec $k$ entier : c'est un multiple de $5$. Elle est vraie.
2. **La réciproque** : « si un entier est un multiple de $5$, alors il se termine par $5$ » est fausse : $20$ est un multiple de $5$ qui se termine par $0$ (figure).
3. **La contraposée** : on échange **et** on nie les deux propositions ; c'est bien la phrase proposée, vraie comme l'implication.
4. **Conditions** : « se termine par $5$ $\Rightarrow$ multiple de $5$ » signifie que « se terminer par $5$ » est **suffisant** et qu'« être un multiple de $5$ » est **nécessaire**. Dire que « se terminer par $5$ » est nécessaire inverse les rôles : faux ($20$).

::: resultat
Justes : l'implication est vraie ; la contraposée proposée ; « être un multiple de $5$ » est nécessaire pour « se terminer par $5$ ».
:::

::: attention Erreur fréquente
Croire qu'une implication vraie a forcément une réciproque vraie : un seul contre-exemple ($20$) rend la réciproque fausse.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "Condition nécessaire ou suffisante",
        "partie": _P[3],
        "enonce": r"$x$ est un réel. La condition « $x \gt 5$ » est, pour « $x \ge 2$ », une condition :",
        "choix": [
            "suffisante, mais pas nécessaire",
            "nécessaire, mais pas suffisante",
            "nécessaire et suffisante",
            "ni nécessaire, ni suffisante",
        ],
        "bonne": 0,
        "explication": r"""1. **L'implication** : si $x \gt 5$, alors $x \gt 2$, donc $x \ge 2$ : « $x \gt 5$ » $\Rightarrow$ « $x \ge 2$ » est vraie ; « $x \gt 5$ » est une condition **suffisante**.
2. **La réciproque** : « si $x \ge 2$, alors $x \gt 5$ » est fausse : $x = 3$ vérifie $x \ge 2$ mais pas $x \gt 5$ (figure). La condition n'est donc pas **nécessaire**.
3. **Sur la droite** : $]5\,;+\infty[$ est inclus dans $[2\,;+\infty[$ ; l'inclusion traduit l'implication.

::: resultat
« $x \gt 5$ » est une condition suffisante, mais pas nécessaire, pour « $x \ge 2$ ».
:::

::: attention Erreur fréquente
Inverser les deux mots : dans $P \Rightarrow Q$, la condition **suffisante** est $P$ (à gauche de la flèche) et la condition **nécessaire** est $Q$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : égalités, lettres, raisonnements
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Identité ou équation",
        "partie": _P[4],
        "enonce": r"Laquelle de ces égalités est une **identité**, c'est-à-dire une égalité vraie pour toutes les valeurs de $x$ ?",
        "choix": [r"$(x - 3)(x + 3) = x^2 - 9$", r"$(x - 3)^2 = x^2 - 9$", r"$x^2 - 9 = 0$", r"$2(x + 3) = 2x + 3$"],
        "bonne": 0,
        "explication": r"""1. **Développer** : $(x - 3)(x + 3) = x^2 - 3^2 = x^2 - 9$ pour tout réel $x$ : c'est une identité (identité remarquable $(a - b)(a + b) = a^2 - b^2$).
2. **Les autres** : $(x - 3)^2 = x^2 - 6x + 9$, égal à $x^2 - 9$ seulement si $-6x + 9 = -9$, soit $x = 3$ : c'est une équation ; $x^2 - 9 = 0$ est une équation, de solutions $-3$ et $3$ ; $2(x + 3) = 2x + 6$ n'est jamais égal à $2x + 3$.
3. **Test** (figure) : en $x = 0$, $(0 - 3)^2 = 9$ mais $0^2 - 9 = -9$ : une seule valeur suffit pour voir qu'une égalité n'est pas une identité.

::: resultat
$(x - 3)(x + 3) = x^2 - 9$ est une identité.
:::

::: attention Erreur fréquente
Écrire $(x - 3)^2 = x^2 - 9$ : on oublie le double produit ; $(a - b)^2 = a^2 - 2ab + b^2$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un paramètre",
        "partie": _P[4],
        "enonce": r"On considère l'équation $x^2 - 6x + m = 0$, d'inconnue $x$, où $m$ est un paramètre réel. Pour quelle valeur de $m$ cette équation a-t-elle une seule solution ?",
        "nature": "nombre",
        "reponses": ["9"],
        "placeholder": "un nombre",
        "acceptees": ["9", "36/4"],
        "refusees": ["3", "6", "-9", "36", "0"],
        "explication": r"""1. **Rôle des lettres** : $x$ est l'inconnue ; $m$ est un paramètre, un nombre fixé mais quelconque.
2. **Discriminant** : $a = 1$, $b = -6$, $c = m$, donc $\Delta = (-6)^2 - 4 \times 1 \times m = 36 - 4m$.
3. **Une seule solution** : $\Delta = 0 \iff 36 - 4m = 0 \iff m = 9$.
4. **Contrôle** : pour $m = 9$, $x^2 - 6x + 9 = (x - 3)^2$ : l'unique solution est $x = 3$ ; la parabole touche l'axe des abscisses en un seul point (figure).

::: resultat
$m = 9$ ; l'équation a alors pour unique solution $x = 3$.
:::

::: attention Erreur fréquente
Répondre $3$, la solution en $x$, au lieu de la valeur du paramètre $m$ : bien repérer quelle lettre est demandée.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Contre-exemples",
        "partie": _P[5],
        "enonce": r"On considère la proposition « pour tout réel $x$, $(x + 2)^2 \gt x^2$ ». Cocher les valeurs de $x$ qui sont des **contre-exemples**.",
        "choix": [r"$x = -2$", r"$x = -3$", r"$x = 0$", r"$x = -\dfrac{1}{2}$", r"$x = -1$"],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Simplifier** : $(x + 2)^2 - x^2 = 4x + 4$ ; l'inégalité $(x + 2)^2 \gt x^2$ est vraie exactement quand $4x + 4 \gt 0$, soit $x \gt -1$.
2. **Contre-exemple** : une valeur pour laquelle l'inégalité est **fausse**, c'est-à-dire $4x + 4 \le 0$ : tout $x \le -1$ (partie verte de la figure).
3. **Tests** : $x = -2$ : $0 \le 4$ ; $x = -3$ : $1 \le 9$ ; $x = -1$ : $1 = 1$, l'inégalité stricte est fausse : trois contre-exemples. Pour $x = 0$ ($4 \gt 0$) et $x = -\dfrac{1}{2}$ ($\dfrac{9}{4} \gt \dfrac{1}{4}$), l'inégalité est vraie : un nombre négatif n'est pas forcément un contre-exemple.

::: resultat
Contre-exemples : $-2$, $-3$ et $-1$ ; la proposition « pour tout réel $x$ » est donc fausse.
:::

::: attention Erreur fréquente
Écarter $x = -1$ : avec l'égalité $1 = 1$, l'inégalité **stricte** est fausse ; c'est bien un contre-exemple.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Approfondissement",
        "theme": "Raisonner par contraposée",
        "partie": _P[5],
        "enonce": r"$n$ est un entier naturel. On veut démontrer, par contraposée : « si $3n + 1$ est pair, alors $n$ est impair ». Remettre les étapes dans l'ordre.",
        "etapes": [
            r"Énoncer la contraposée : « si $n$ est pair, alors $3n + 1$ est impair »",
            r"Supposer $n$ pair : $n = 2k$, avec $k$ entier naturel",
            r"Calculer : $3n + 1 = 6k + 1 = 2 \times 3k + 1$",
            r"Conclure : $3n + 1$ est impair ; la contraposée est vraie, donc l'implication l'est aussi",
        ],
        "explication": r"""1. **Pourquoi la contraposée** : partir de « $3n + 1$ est pair » est malcommode ; on démontre plutôt « non $Q \Rightarrow$ non $P$ » : si $n$ n'est pas impair (il est pair), alors $3n + 1$ n'est pas pair (il est impair).
2. **Hypothèse** : $n = 2k$, avec $k$ entier naturel.
3. **Calcul** : $3n + 1 = 6k + 1 = 2 \times 3k + 1$ est de la forme $2p + 1$ avec $p = 3k$ entier : il est impair.
4. **Conclusion** : une implication et sa contraposée ont la même valeur de vérité. Le tableau de la figure illustre le résultat, mais seule la démonstration le prouve pour **tous** les entiers.

::: resultat
Contraposée, puis $n = 2k$, puis $3n + 1 = 2 \times 3k + 1$, puis conclusion.
:::

::: attention Erreur fréquente
Démontrer la réciproque (« si $n$ est impair, alors $3n + 1$ est pair ») : la contraposée échange les deux propositions **et** les nie.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "associer",
        "niveau": "Approfondissement",
        "theme": "Reconnaître un raisonnement",
        "partie": _P[6],
        "enonce": r"Associer chaque début de rédaction au raisonnement utilisé ($n$ désigne un entier naturel).",
        "gauche": [
            r"« Pour $x = -2$, $x^3 = -8 \lt x$ : la proposition “pour tout réel $x$, $x^3 \ge x$” est fausse. »",
            r"« Si $n$ est pair, … ; si $n$ est impair, … ; dans les deux cas, $n^2 + 3n$ est pair. »",
            r"« Pour prouver que si $n^3$ est pair, alors $n$ est pair, montrons que si $n$ est impair, alors $n^3$ est impair. »",
            r"« Supposons qu'il existe un plus grand entier naturel $N$. Alors $N + 1$ est un entier plus grand que $N$… »",
        ],
        "droite": ["Contre-exemple", "Disjonction des cas", "Contraposée", "Raisonnement par l'absurde"],
        "explication": r"""1. **Contre-exemple** : une seule valeur ($x = -2$, avec $-8 \lt -2$) rend fausse une proposition « pour tout ».
2. **Disjonction des cas** : « $n$ pair » et « $n$ impair » couvrent tous les entiers ; ici $n^2 + 3n = n(n + 3)$ : si $n$ est pair, le facteur $n$ est pair ; si $n$ est impair, $n + 3$ est pair.
3. **Contraposée** : pour démontrer $P \Rightarrow Q$, on démontre non $Q \Rightarrow$ non $P$ : « $n$ impair $\Rightarrow$ $n^3$ impair ».
4. **Absurde** : on suppose le contraire de ce que l'on veut montrer (un plus grand entier existe) et l'on aboutit à une contradiction ($N + 1 \gt N$). La figure résume les phrases qui annoncent chaque méthode.

::: resultat
$x = -2$ → contre-exemple ; deux cas → disjonction des cas ; « $n$ impair $\Rightarrow$ $n^3$ impair » → contraposée ; « supposons qu'il existe un plus grand entier » → absurde.
:::

::: attention Erreur fréquente
Confondre contraposée et absurde : la contraposée démontre directement non $Q \Rightarrow$ non $P$ ; l'absurde suppose le contraire de la conclusion et cherche une contradiction.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

import importlib.util as _ilu  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

_spec = _ilu.spec_from_file_location("exercice_570", _Path(__file__).resolve().parent / "exercice.py")
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Ensembles",
        "intro": "Intersection, ensembles de nombres, cardinal d'une réunion, intervalles et complémentaires, produit cartésien.",
        "duree": 8,
        "parties": _P[0:1],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Propositions, quantificateurs et implications",
        "intro": "Le « ou » inclusif, négations de « et » et de « il existe », réciproque et contraposée, conditions nécessaires et suffisantes.",
        "duree": 8,
        "parties": _P[1:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Égalités, lettres et raisonnements",
        "intro": "Identité ou équation, paramètre, contre-exemples, raisonnement par contraposée, reconnaître chaque type de raisonnement.",
        "duree": 8,
        "parties": _P[4:7],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
