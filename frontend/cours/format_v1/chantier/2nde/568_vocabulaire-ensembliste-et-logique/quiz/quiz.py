# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Vocabulaire ensembliste et logique » (mathématiques Seconde, notion 568).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (ensembles de nombres emboîtés, droites graduées avec intervalles et crochets,
diagrammes d'ensembles, tableau d'un produit cartésien, cases vraies ou fausses, tableau implication / réciproque /
contraposée, triangle et angles, tableaux de verdicts). Vérifications : verif_quiz.py (ensembles recalculés,
propositions testées sur des grilles de valeurs, primalité vérifiée). Parties = sections I à VII du cours
(cours_570.txt) ; 7 parties → quiz _P[0:3], _P[3:5], _P[5:7].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py) : −9/4, 14/8, [−5 ; 2[ et
]−1 ; 6], le club de 42 adhérents (tennis 22, badminton 14, les deux 5), {2 ; 3 ; 7 ; 8} × {x ; y ; z}, x ≤ −2,
les trains, « pair ou > 6 » sur {1 ; … ; 10}, x = 5 et x² = 25, x > 4 ⇒ x > 1, x³ ≥ x, multiples de 10,
n² + n + 11, les deux angles obtus ; épreuve : le sondage du lycée.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_568", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 568,
    "titre": "Vocabulaire ensembliste et logique",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : ensembles
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le bon ensemble de nombres",
        "partie": _P[0],
        "enonce": r"Parmi $\mathbb{N}$, $\mathbb{Z}$, $\mathbb{D}$, $\mathbb{Q}$ et $\mathbb{R}$, quel est le plus petit ensemble qui contient le nombre $-\dfrac{9}{4}$ ?",
        "choix": [r"$\mathbb{D}$", r"$\mathbb{Z}$", r"$\mathbb{Q}$", r"$\mathbb{N}$"],
        "bonne": 0,
        "explication": r"""1. **L'écriture décimale** : $-\dfrac{9}{4} = -2{,}25$, une écriture décimale qui s'arrête ; c'est aussi $\dfrac{-225}{10^2}$ : c'est un nombre décimal (figure).
2. **Pas entier** : $-2{,}25$ n'est pas un entier, donc $-\dfrac{9}{4} \notin \mathbb{Z}$ et, à plus forte raison, $-\dfrac{9}{4} \notin \mathbb{N}$.
3. **Le plus petit** : comme $\mathbb{D} \subset \mathbb{Q} \subset \mathbb{R}$, le nombre est aussi dans $\mathbb{Q}$ et $\mathbb{R}$, mais le plus petit de ces ensembles qui le contient est $\mathbb{D}$.

::: resultat
Le plus petit ensemble qui contient $-\dfrac{9}{4}$ est $\mathbb{D}$.
:::

::: attention Erreur fréquente
Répondre $\mathbb{Q}$ parce que le nombre est écrit avec une fraction : une fraction peut très bien être un nombre décimal, ou même un entier.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une fraction décimale",
        "partie": _P[0],
        "enonce": r"Le nombre $\dfrac{14}{8}$ est un nombre décimal.",
        "reponse": True,
        "explication": r"""1. **Simplifier** : $\dfrac{14}{8} = \dfrac{7}{4}$.
2. **Écrire avec une puissance de $10$** : $\dfrac{7}{4} = \dfrac{7 \times 25}{4 \times 25} = \dfrac{175}{100} = 1{,}75$ (figure).
3. **Conclure** : l'écriture décimale s'arrête, donc $\dfrac{14}{8} \in \mathbb{D}$.

::: resultat
Vrai : $\dfrac{14}{8} = 1{,}75$ est un nombre décimal.
:::

::: attention Erreur fréquente
Penser qu'une fraction n'est jamais décimale : seules certaines, comme $\dfrac{1}{3}$, ont une écriture décimale illimitée.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Intersection de deux intervalles",
        "partie": _P[1],
        "enonce": r"On pose $I = [-5\,;2[$ et $J = \mathopen{]}-1\,;6]$. Combien d'entiers relatifs appartiennent à $I \cap J$ ?",
        "nature": "nombre",
        "reponses": ["2"],
        "acceptees": ["2"],
        "refusees": ["3", "4", "8", "12"],
        "tolerance": 0,
        "placeholder": "nombre d'entiers",
        "explication": r"""1. **La partie commune** : de la plus grande borne gauche, $-1$, à la plus petite borne droite, $2$ (figure).
2. **Les crochets** : $-1 \notin J$ et $2 \notin I$ ; aucune des deux bornes n'est dans l'intersection : $I \cap J = \mathopen{]}-1\,;2[$.
3. **Les entiers** : les entiers $x$ tels que $-1 \lt x \lt 2$ sont $0$ et $1$.

::: resultat
$I \cap J = \mathopen{]}-1\,;2[$ contient $2$ entiers : $0$ et $1$.
:::

::: attention Erreur fréquente
Compter $-1$ ou $2$ (on trouve $3$ ou $4$) : une borne n'appartient à l'intersection que si elle appartient aux **deux** intervalles.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Compter avec un diagramme",
        "partie": _P[2],
        "enonce": r"Un club compte $42$ adhérents : $22$ jouent au tennis, $14$ au badminton, et $5$ pratiquent les deux sports. Associer chaque groupe d'adhérents à son effectif.",
        "figure": "a4_enonce",
        "gauche": [r"Tennis seulement", r"Badminton seulement", r"Au moins un des deux sports", r"Aucun des deux sports"],
        "droite": [r"$17$", r"$9$", r"$31$", r"$11$"],
        "explication": r"""1. **L'intersection d'abord** : $5$ adhérents pratiquent les deux sports ; on les place au centre du diagramme (figure).
2. **Un seul sport** : tennis seulement, $22 - 5 = 17$ ; badminton seulement, $14 - 5 = 9$.
3. **Réunion et reste** : au moins un sport, $22 + 14 - 5 = 31$ ; aucun des deux, $42 - 31 = 11$.

::: resultat
Tennis seulement : $17$ ; badminton seulement : $9$ ; au moins un des deux : $31$ ; aucun : $11$.
:::

::: attention Erreur fréquente
Calculer $22 + 14 = 36$ adhérents pour « au moins un sport » : les $5$ qui font les deux seraient comptés deux fois.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Produit cartésien",
        "partie": _P[2],
        "enonce": r"On pose $A = \{2\,;3\,;7\,;8\}$ et $B = \{x\,;y\,;z\}$. Cocher les affirmations vraies.",
        "choix": [
            r"$\mathrm{Card}(A \times B) = 12$",
            r"$(x\,;2) \in A \times B$",
            r"$(7\,;z) \in A \times B$",
            r"$\mathrm{Card}(B \times A) = \mathrm{Card}(A \times B)$",
            r"$\mathrm{Card}(A \cup B) = 12$",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Le cardinal** : $A \times B$ contient $\mathrm{Card}(A) \times \mathrm{Card}(B) = 4 \times 3 = 12$ couples (vrai), et $B \times A$ en contient $3 \times 4 = 12$ aussi (vrai ; figure).
2. **L'ordre** : un couple de $A \times B$ a son premier terme dans $A$ et son second dans $B$ : $(7\,;z)$ convient (vrai), $(x\,;2)$ non, car $x \notin A$ (faux).
3. **La réunion** : $A$ et $B$ n'ont aucun élément commun, donc $\mathrm{Card}(A \cup B) = 4 + 3 = 7$, et non $12$ (faux).

::: resultat
Vraies : $\mathrm{Card}(A \times B) = 12$ ; $(7\,;z) \in A \times B$ ; $\mathrm{Card}(B \times A) = \mathrm{Card}(A \times B)$.
:::

::: attention Erreur fréquente
Confondre produit cartésien et réunion : on **multiplie** les cardinaux pour former des couples, on les **additionne** (moins l'intersection) pour réunir.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : négation, implication
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Nier une inégalité",
        "partie": _P[3],
        "enonce": r"Pour un réel $x$, quelle est la négation de « $x \le -2$ » ?",
        "choix": [r"$x \gt -2$", r"$x \ge -2$", r"$x \lt -2$", r"$x \ge 2$"],
        "bonne": 0,
        "explication": r"""1. **Ce que dit la proposition** : $x \le -2$ signifie $x \in \mathopen{]}-\infty\,;-2]$ (figure).
2. **La négation** : elle est vraie exactement quand la proposition est fausse, donc pour les réels **hors** de cet intervalle : $x \in \mathopen{]}-2\,;+\infty[$.
3. **La borne** : $-2$ vérifie $x \le -2$ ; il ne doit donc pas vérifier la négation : c'est l'inégalité stricte $x \gt -2$.

::: resultat
La négation de « $x \le -2$ » est « $x \gt -2$ ».
:::

::: attention Erreur fréquente
Écrire $x \ge -2$ : le nombre $-2$ vérifierait alors à la fois la proposition et sa négation, ce qui est impossible.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Nier « tous »",
        "partie": _P[3],
        "enonce": r"La négation de « tous les trains de la journée sont arrivés à l'heure » est « aucun train de la journée n'est arrivé à l'heure ».",
        "reponse": False,
        "explication": r"""1. **La règle** : la négation de « pour tout train, $P$ » est « il existe un train pour lequel non $P$ ».
2. **Ici** : il suffit d'**un seul** train en retard pour que la phrase de départ soit fausse (figure).
3. **La bonne négation** : « au moins un train de la journée n'est pas arrivé à l'heure ».

::: resultat
Faux : la négation est « au moins un train de la journée n'est pas arrivé à l'heure ».
:::

::: attention Erreur fréquente
Remplacer « tous » par « aucun » : avec cinq trains à l'heure et un seul en retard, la phrase de départ et la phrase « aucun… » seraient fausses toutes les deux.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Nier un « ou »",
        "partie": _P[3],
        "enonce": r"Dans $E = \{1\,;2\,;\ldots\,;10\}$, on considère la proposition $P(n)$ : « $n$ est pair ou $n \gt 6$ ». Pour combien d'entiers $n$ de $E$ la négation de $P(n)$ est-elle vraie ?",
        "nature": "nombre",
        "reponses": ["3"],
        "acceptees": ["3"],
        "refusees": ["7", "2", "4", "8"],
        "tolerance": 0,
        "placeholder": "nombre d'entiers",
        "explication": r"""1. **La négation** : non « $A$ ou $B$ » donne « non $A$ et non $B$ » : « $n$ est impair **et** $n \le 6$ ».
2. **Les entiers qui conviennent** : impairs et au plus égaux à $6$ : $1$, $3$, $5$ (figure).
3. **Le contrôle** : $P(n)$ est vraie pour $2$, $4$, $6$, $7$, $8$, $9$, $10$, soit $7$ entiers, et $7 + 3 = 10$.

::: resultat
La négation de $P(n)$ est vraie pour $3$ entiers : $1$, $3$ et $5$.
:::

::: attention Erreur fréquente
Garder le « ou » (« impair ou $n \le 6$ », vrai pour $8$ entiers) : la négation d'un « ou » est un « et ».
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Implication, réciproque, contraposée",
        "partie": _P[4],
        "enonce": r"Pour un réel $x$, on considère l'implication « si $x = 5$, alors $x^2 = 25$ ». Associer chaque énoncé à ce qu'il représente.",
        "gauche": [
            r"« Si $x^2 = 25$, alors $x = 5$ »",
            r"« Si $x^2 \neq 25$, alors $x \neq 5$ »",
            r"« $x = 5$ et $x^2 \neq 25$ »",
            r"« Si $x = 5$, alors $x^2 = 25$ »",
        ],
        "droite": [r"La réciproque", r"La contraposée", r"Le seul cas qui rendrait l'implication fausse", r"L'implication elle-même"],
        "explication": r"""1. **Réciproque** : on échange hypothèse et conclusion : « si $x^2 = 25$, alors $x = 5$ » ; elle est fausse, car $x = -5$ donne $x^2 = 25$ (figure).
2. **Contraposée** : on nie les deux et on les échange : « si $x^2 \neq 25$, alors $x \neq 5$ » ; elle est vraie, comme l'implication.
3. **Le cas qui la rendrait fausse** : hypothèse vraie et conclusion fausse, « $x = 5$ et $x^2 \neq 25$ » ; il n'arrive jamais, donc l'implication est vraie.

::: resultat
Réciproque : « si $x^2 = 25$, alors $x = 5$ » ; contraposée : « si $x^2 \neq 25$, alors $x \neq 5$ » ; cas qui la rendrait fausse : « $x = 5$ et $x^2 \neq 25$ ».
:::

::: attention Erreur fréquente
Confondre contraposée et réciproque : la contraposée nie **et** échange ; la réciproque échange seulement.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Condition nécessaire, condition suffisante",
        "partie": _P[4],
        "enonce": r"Pour un réel $x$, on considère l'implication « $x \gt 4 \Rightarrow x \gt 1$ ». Cocher les affirmations vraies.",
        "choix": [
            r"Sa réciproque, « $x \gt 1 \Rightarrow x \gt 4$ », est vraie",
            r"L'implication « $x \gt 4 \Rightarrow x \gt 1$ » est vraie",
            r"« $x \gt 4$ » est une condition nécessaire pour avoir « $x \gt 1$ »",
            r"« $x \gt 4$ » est une condition suffisante pour avoir « $x \gt 1$ »",
            r"Sa contraposée, « $x \le 1 \Rightarrow x \le 4$ », est vraie",
        ],
        "bonnes": [1, 3, 4],
        "explication": r"""1. **L'implication** : tout réel plus grand que $4$ est plus grand que $1$, car $]4\,;+\infty[\, \subset \,]1\,;+\infty[$ (vrai) ; « $x \gt 4$ » est donc une condition **suffisante** pour « $x \gt 1$ » (vrai ; figure).
2. **La réciproque** : $x = 2$ vérifie $x \gt 1$ mais pas $x \gt 4$ : contre-exemple, la réciproque est fausse, et « $x \gt 4$ » n'est pas une condition **nécessaire** (faux, faux).
3. **La contraposée** : un réel au plus égal à $1$ est au plus égal à $4$ ; elle est vraie, comme l'implication (vrai).

::: resultat
Vraies : l'implication ; « $x \gt 4$ » est une condition suffisante ; la contraposée.
:::

::: attention Erreur fréquente
Inverser « nécessaire » et « suffisante » : dans $P \Rightarrow Q$, c'est $P$ qui suffit et $Q$ qui est nécessaire.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : raisonner
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le contre-exemple",
        "partie": _P[5],
        "enonce": r"Pour montrer que la proposition « pour tout réel $x$, $x^3 \ge x$ » est fausse, il suffit :",
        "choix": [
            r"de donner un réel $x$ tel que $x^3 \lt x$, par exemple $x = 0{,}5$",
            r"de vérifier que $2^3 \ge 2$",
            r"de démontrer que $x^3 \lt x$ pour tout réel $x$",
            r"de calculer $x^3$ pour $x = 1$, $x = 2$ et $x = 3$",
        ],
        "bonne": 0,
        "explication": r"""1. **La règle** : une proposition « pour tout $x$ » est fausse dès qu'**un seul** $x$ ne la vérifie pas : c'est un contre-exemple.
2. **Le contre-exemple** : pour $x = 0{,}5$, $x^3 = 0{,}125$ et $0{,}125 \lt 0{,}5$ (figure).
3. **Les autres choix** : des exemples qui vérifient la propriété ne prouvent rien, et « $x^3 \lt x$ pour tout $x$ » est faux ($2^3 = 8 \gt 2$).

::: resultat
Il suffit d'un contre-exemple, comme $x = 0{,}5$ : $0{,}5^3 = 0{,}125 \lt 0{,}5$.
:::

::: attention Erreur fréquente
Accumuler des exemples où la propriété marche ($x = 1$, $2$, $3$…) : cela ne démontre pas un « pour tout » et ne le réfute pas non plus.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La réciproque d'une implication vraie",
        "partie": _P[6],
        "enonce": r"L'implication « si un entier est un multiple de $10$, alors il est pair » est vraie. Sa réciproque est donc vraie aussi.",
        "reponse": False,
        "explication": r"""1. **La réciproque** : « si un entier est pair, alors c'est un multiple de $10$ ».
2. **Un contre-exemple** : $12$ est pair mais n'est pas un multiple de $10$ : la réciproque est fausse (figure).
3. **Ce qui reste vrai** : la contraposée, « si un entier est impair, alors ce n'est pas un multiple de $10$ ».

::: resultat
Faux : la réciproque est fausse ($12$ est pair sans être un multiple de $10$).
:::

::: attention Erreur fréquente
Croire qu'une implication vraie « marche dans les deux sens » : c'est sa contraposée, pas sa réciproque, qui a toujours la même valeur de vérité.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Chercher un contre-exemple",
        "partie": _P[5],
        "enonce": r"On considère la proposition « pour tout entier naturel $n$, le nombre $n^2 + n + 11$ est premier ». Quel est le plus petit entier naturel $n$ qui en est un contre-exemple ?",
        "nature": "nombre",
        "reponses": ["10"],
        "acceptees": ["10"],
        "refusees": ["11", "9", "121", "1"],
        "tolerance": 0,
        "placeholder": "valeur de n",
        "explication": r"""1. **La méthode** : on teste $n = 0$, $1$, $2$… jusqu'au premier nombre $n^2 + n + 11$ qui n'est pas premier.
2. **Les essais** : on obtient $11$, $13$, $17$, $23$, $31$, $41$, $53$, $67$, $83$, $101$ pour $n$ allant de $0$ à $9$ : tous premiers (figure).
3. **Le contre-exemple** : pour $n = 10$, $100 + 10 + 11 = 121 = 11 \times 11$, qui n'est pas premier.

::: resultat
Le plus petit contre-exemple est $n = 10$ ($121 = 11^2$).
:::

::: attention Erreur fréquente
Conclure que la proposition est vraie après quelques essais réussis : dix cas favorables ne démontrent pas un « pour tout ».
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Un raisonnement par l'absurde",
        "partie": _P[5],
        "enonce": r"On veut démontrer par l'absurde qu'un triangle ne peut pas avoir deux angles obtus. Remettre les étapes dans l'ordre.",
        "etapes": [
            r"Supposons qu'un triangle $ABC$ ait deux angles obtus : $\widehat{A} \gt 90^\circ$ et $\widehat{B} \gt 90^\circ$",
            r"En additionnant ces deux inégalités : $\widehat{A} + \widehat{B} \gt 180^\circ$",
            r"Comme $\widehat{C} \gt 0^\circ$, on obtient $\widehat{A} + \widehat{B} + \widehat{C} \gt 180^\circ$",
            r"Or la somme des angles d'un triangle vaut $180^\circ$ : c'est une contradiction",
            r"La supposition est fausse : un triangle a au plus un angle obtus",
        ],
        "explication": r"""1. **Supposer le contraire** : on part de la négation de ce que l'on veut démontrer, deux angles obtus dans un même triangle.
2. **Déduire** : la somme de ces deux angles dépasse déjà $180^\circ$, et le troisième angle n'est pas nul (figure).
3. **Conclure** : on contredit la propriété « la somme des angles vaut $180^\circ$ » ; la supposition est donc fausse.

::: resultat
Ordre : supposer deux angles obtus ; additionner ; ajouter le troisième angle ; constater la contradiction ; conclure.
:::

::: attention Erreur fréquente
Commencer par la conclusion ou par un exemple de triangle : un raisonnement par l'absurde commence toujours par supposer le **contraire** de ce que l'on veut démontrer.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Choisir un raisonnement",
        "partie": _P[6],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Pour démontrer « pour tout entier $n$, $n^2 - n$ est pair », on peut distinguer le cas $n$ pair et le cas $n$ impair",
            r"L'exemple $n = 3$, pour lequel $3^2 - 3 = 6$ est pair, démontre que $n^2 - n$ est pair pour tout entier $n$",
            r"Pour démontrer « il existe un réel $x$ tel que $x^2 \lt x$ », un seul exemple bien choisi suffit",
            r"Démontrer la réciproque d'une implication suffit à démontrer cette implication",
            r"Pour démontrer « si $n^2$ est impair, alors $n$ est impair », on peut démontrer « si $n$ est pair, alors $n^2$ est pair »",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Disjonction des cas** : si $n = 2k$, $n^2 - n = 2k(2k - 1)$ ; si $n = 2k + 1$, $n^2 - n = (2k + 1) \times 2k$ ; les deux sont pairs (vrai). Un seul exemple ne démontre pas un « pour tout » (faux).
2. **« Il existe »** : un exemple suffit, ici $x = 0{,}5$ donne $0{,}25 \lt 0{,}5$ (vrai) ; démontrer la réciproque ne démontre pas l'implication (faux ; figure).
3. **Contraposée** : « si $n$ est pair, alors $n^2$ est pair » est bien la contraposée de « si $n^2$ est impair, alors $n$ est impair » (vrai).

::: resultat
Vraies : la disjonction des cas ; un exemple pour un « il existe » ; la contraposée.
:::

::: attention Erreur fréquente
Confondre les rôles de l'exemple : il **démontre** un « il existe » et **réfute** un « pour tout » (comme contre-exemple), mais ne démontre jamais un « pour tout ».
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Ensembles, intervalles et cardinaux",
        "intro": "Situer un nombre dans les ensembles de nombres, croiser deux intervalles, compter avec un diagramme et former des couples.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Négation et implication",
        "intro": "Nier une inégalité, un « tous », un « ou » ; distinguer implication, réciproque et contraposée ; condition nécessaire ou suffisante.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Raisonner",
        "intro": "Contre-exemple, raisonnement par l'absurde, disjonction des cas, contraposée : choisir et conduire le bon raisonnement.",
        "duree": 8,
        "parties": _P[5:7],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
