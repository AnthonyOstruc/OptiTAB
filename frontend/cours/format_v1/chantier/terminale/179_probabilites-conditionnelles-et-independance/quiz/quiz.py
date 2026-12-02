# -*- coding: utf-8 -*-
"""Quiz du chapitre « Probabilités conditionnelles et succession d'épreuves » (Terminale, notion 179) : 3 quiz + épreuve.

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (arbres : outils/quiz_arbres.py). Vérifications : verif_quiz.py.
Parties = sections du cours (cours_166.txt) : I, II, III, IV, V. Autres valeurs que le cours.
"""

_CHAPITRE = {
    "notion": 179,
    "titre": "Probabilités conditionnelles et succession d'épreuves",
    "parties": [
        "Probabilité conditionnelle et arbres",
        "Probabilités totales et inversion",
        "Indépendance de deux événements",
        "Succession d'épreuves indépendantes",
        "Méthodes du bac",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : conditionnement, arbres, probabilités totales
    {
        "id": "a1",
        "type": "saisie",
        "niveau": "Découverte",
        "theme": "Définition",
        "partie": "Probabilité conditionnelle et arbres",
        "enonce": r"$P(A) = 0{,}5$ et $P(A \cap B) = 0{,}2$. Calculer $P_A(B)$.",
        "nature": "nombre",
        "reponses": ["0.4"],
        "placeholder": "un nombre",
        "acceptees": ["0,4", "0.4", "0,2/0,5", "2/5"],
        "refusees": ["0,1", "0,2", "2,5", "0,7"],
        "explication": r"""$$P_A(B) = \frac{P(A \cap B)}{P(A)} = \frac{0{,}2}{0{,}5}$$

::: resultat
$P_A(B) = 0{,}4$
:::

::: attention Erreur fréquente
Multiplier au lieu de diviser ($0{,}1$) : la formule des probabilités composées s'écrit $P(A \cap B) = P(A) \times P_A(B)$, d'où la division.
:::""",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Lire un arbre",
        "partie": "Probabilité conditionnelle et arbres",
        "enonce": r"Sur un arbre pondéré, la probabilité écrite sur la branche qui va de $A$ à $B$ est $P(A \cap B)$.",
        "reponse": False,
        "explication": r"""Sur les branches du second niveau, on lit des probabilités **conditionnelles** : celle qui va de $A$ à $B$ porte $P_A(B)$. La probabilité $P(A \cap B)$ est le **produit** le long du chemin : $P(A) \times P_A(B)$.

::: resultat
Faux : la branche porte $P_A(B)$.
:::""",
    },
    {
        "id": "a3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Probabilités totales",
        "partie": "Probabilités totales et inversion",
        "enonce": r"D'après l'arbre (figure), $P(B)$ est égal à :",
        "figure": "a3_enonce",
        "choix": [r"$0{,}32$", r"$0{,}8$", r"$0{,}18$", r"$0{,}4$"],
        "bonne": 0,
        "explication": r"""Formule des probabilités totales : on additionne les chemins qui mènent à $B$.

$$P(B) = 0{,}3 \times 0{,}6 + 0{,}7 \times 0{,}2 = 0{,}18 + 0{,}14$$

::: resultat
$P(B) = 0{,}32$
:::

::: attention Erreur fréquente
Additionner les probabilités conditionnelles $0{,}6 + 0{,}2 = 0{,}8$ : il faut les pondérer par $P(A)$ et $P(\overline{A})$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Inverser le conditionnement",
        "partie": "Probabilités totales et inversion",
        "enonce": r"Une maladie touche $5\,\%$ de la population ; un test est positif chez $90\,\%$ des malades et chez $15\,\%$ des personnes saines. Remettre dans l'ordre le calcul de $P_T(M)$.",
        "etapes": [
            r"On construit l'arbre : $P(M) = 0{,}05$, $P_M(T) = 0{,}9$ et $P_{\overline{M}}(T) = 0{,}15$.",
            r"$P(M \cap T) = 0{,}05 \times 0{,}9 = 0{,}045$.",
            r"$P(T) = 0{,}045 + 0{,}95 \times 0{,}15 = 0{,}1875$ (probabilités totales).",
            r"$P_T(M) = \dfrac{0{,}045}{0{,}1875} = 0{,}24$.",
        ],
        "explication": r"""Méthode d'inversion : arbre, chemin $M \cap T$, $P(T)$ par les probabilités totales, puis quotient.

::: resultat
$P_T(M) = 0{,}24$ : un test positif ne signifie être malade que dans $24\,\%$ des cas.
:::

::: attention Erreur fréquente
Confondre $P_M(T) = 0{,}9$ (qualité du test) et $P_T(M) = 0{,}24$ (ce que l'on cherche).
:::""",
    },
    {
        "id": "a5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Remonter à la cause",
        "partie": "Probabilités totales et inversion",
        "enonce": r"On reprend l'arbre de la question 3 : $P(A) = 0{,}3$, $P_A(B) = 0{,}6$, $P_{\overline{A}}(B) = 0{,}2$, d'où $P(B) = 0{,}32$. Calculer la valeur exacte de $P_B(A)$.",
        "nature": "nombre",
        "reponses": ["9/16"],
        "placeholder": "une fraction",
        "acceptees": ["9/16", "0,5625", "0,18/0,32", "18/32"],
        "refusees": ["0,6", "0,3", "0,18", "1/2"],
        "explication": r"""$$P_B(A) = \frac{P(A \cap B)}{P(B)} = \frac{0{,}18}{0{,}32} = \frac{18}{32}$$

::: resultat
$P_B(A) = \dfrac{9}{16} = 0{,}5625$
:::

::: attention Erreur fréquente
Répondre $P_A(B) = 0{,}6$ : on ne peut pas « retourner » un conditionnement sans recalculer.
:::""",
    },

    # ================================================================ quiz 2 : indépendance, épreuves indépendantes
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Tester l'indépendance",
        "partie": "Indépendance de deux événements",
        "enonce": r"$P(A) = 0{,}4$, $P(B) = 0{,}5$ et $P(A \cap B) = 0{,}2$. Les événements $A$ et $B$ sont :",
        "choix": [r"indépendants", r"incompatibles", r"contraires", r"ni indépendants ni incompatibles"],
        "bonne": 0,
        "explication": r"""On compare $P(A \cap B)$ et $P(A) \times P(B) = 0{,}4 \times 0{,}5 = 0{,}2$ : ils sont égaux.

$P(A \cap B) \neq 0$, donc $A$ et $B$ ne sont pas incompatibles ; $P(A) + P(B) \neq 1$, donc ils ne sont pas contraires.

::: resultat
$A$ et $B$ sont indépendants.
:::

::: attention Erreur fréquente
Confondre « indépendants » ($P(A \cap B) = P(A)P(B)$) et « incompatibles » ($A \cap B = \varnothing$).
:::""",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Indépendants ou incompatibles",
        "partie": "Indépendance de deux événements",
        "enonce": r"Deux événements incompatibles, de probabilités non nulles, sont indépendants.",
        "reponse": False,
        "explication": r"""Incompatibles : $P(A \cap B) = 0$. Mais $P(A) \times P(B) \gt 0$. L'égalité de l'indépendance est donc fausse.

::: resultat
Faux : deux événements incompatibles de probabilités non nulles ne sont **jamais** indépendants (savoir que $A$ est réalisé rend $B$ impossible).
:::""",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Indépendance et contraire",
        "partie": "Indépendance de deux événements",
        "enonce": r"$A$ et $B$ sont indépendants, $P(A) = 0{,}3$ et $P(B) = 0{,}6$. Calculer $P(\overline{A} \cap B)$.",
        "nature": "nombre",
        "reponses": ["0.42"],
        "placeholder": "un nombre",
        "acceptees": ["0,42", "0.42", "0,7*0,6"],
        "refusees": ["0,18", "0,3", "0,6", "0,28"],
        "explication": r"""Si $A$ et $B$ sont indépendants, $\overline{A}$ et $B$ le sont aussi :

$$P(\overline{A} \cap B) = P(\overline{A}) \times P(B) = 0{,}7 \times 0{,}6$$

::: resultat
$P(\overline{A} \cap B) = 0{,}42$
:::

::: attention Erreur fréquente
Calculer $P(A \cap B) = 0{,}18$ en oubliant la barre de $\overline{A}$.
:::""",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Univers produit",
        "partie": "Succession d'épreuves indépendantes",
        "enonce": r"On tire une boule (rouge $R$ avec la probabilité $0{,}4$, bleue $B$ sinon), puis on fait tourner une roue indépendante (« 1 » avec la probabilité $0{,}5$, « 2 » et « 3 » avec $0{,}25$ chacun). Associer chaque issue à sa probabilité.",
        "gauche": [r"$(R\,;1)$", r"$(B\,;2)$", r"$(R\,;3)$", r"$(B\,;1)$"],
        "droite": [r"$0{,}2$", r"$0{,}15$", r"$0{,}1$", r"$0{,}3$"],
        "explication": r"""Épreuves indépendantes : la probabilité d'une issue est le **produit** des probabilités de chaque résultat ($P(B) = 0{,}6$).

- $(R\,;1)$ : $0{,}4 \times 0{,}5 = 0{,}2$ ;
- $(B\,;2)$ : $0{,}6 \times 0{,}25 = 0{,}15$ ;
- $(R\,;3)$ : $0{,}4 \times 0{,}25 = 0{,}1$ ;
- $(B\,;1)$ : $0{,}6 \times 0{,}5 = 0{,}3$.

::: resultat
$0{,}2$ ; $0{,}15$ ; $0{,}1$ ; $0{,}3$.
:::

::: attention Erreur fréquente
Additionner les deux probabilités au lieu de les multiplier.
:::""",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Trois tirs indépendants",
        "partie": "Succession d'épreuves indépendantes",
        "enonce": r"Un joueur réussit chaque tir avec la probabilité $0{,}7$, indépendamment des autres ; il tire $3$ fois. Cocher les affirmations **vraies**.",
        "choix": [
            r"La probabilité de réussir les $3$ tirs est $0{,}343$.",
            r"La probabilité de réussir au moins un tir est $1 - 0{,}3^{3} = 0{,}973$.",
            r"La probabilité de réussir exactement $2$ tirs est $0{,}7^{2} \times 0{,}3$.",
            r"Le nombre de tirs réussis suit la loi binomiale $\mathcal{B}(3\,;0{,}7)$.",
            r"Si l'on tirait des boules **sans remise** dans une petite urne, les tirages seraient indépendants.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""- $0{,}7^{3} = 0{,}343$.
- Contraire de « au moins une réussite » : « aucune », de probabilité $0{,}3^{3} = 0{,}027$.
- Exactement $2$ : il y a **$3$ chemins** ($SSE$, $SES$, $ESS$), d'où $3 \times 0{,}7^{2} \times 0{,}3 = 0{,}441$.
- Épreuves identiques, indépendantes, à deux issues : schéma de Bernoulli.
- Sans remise, la composition de l'urne change : pas d'indépendance.

::: resultat
Vraies : $0{,}343$, $0{,}973$ et la loi $\mathcal{B}(3\,;0{,}7)$.
:::

::: attention Erreur fréquente
Ne compter qu'un seul chemin pour « exactement $2$ » : l'échec peut avoir lieu au $1^{\text{er}}$, au $2^{\text{e}}$ ou au $3^{\text{e}}$ tir.
:::""",
        "figure_corrige": "b5_corrige",
    },

    # ================================================================ quiz 3 : méthodes du bac
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Traduire une phrase",
        "partie": "Méthodes du bac",
        "enonce": r"« Parmi les élèves internes, $30\,\%$ pratiquent un sport. » Avec $I$ : « l'élève est interne » et $S$ : « l'élève pratique un sport », cette phrase donne :",
        "choix": [r"$P_I(S) = 0{,}3$", r"$P(I \cap S) = 0{,}3$", r"$P(S) = 0{,}3$", r"$P_S(I) = 0{,}3$"],
        "bonne": 0,
        "explication": r"""« Parmi les internes » : on se restreint aux internes, c'est un conditionnement **par $I$**.

::: resultat
$P_I(S) = 0{,}3$
:::

::: attention Erreur fréquente
Écrire $P(I \cap S)$ : ce serait « $30\,\%$ de **tous** les élèves sont internes et sportifs ».
:::""",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Effectifs et conditionnement",
        "partie": "Méthodes du bac",
        "enonce": r"Un lycée compte $200$ filles, dont $90$ suivent une option, et $200$ garçons, dont $60$ la suivent. On choisit un élève de l'option au hasard. Quelle est la probabilité que ce soit une fille ?",
        "nature": "nombre",
        "reponses": ["0.6"],
        "placeholder": "un nombre",
        "acceptees": ["0,6", "0.6", "90/150", "3/5"],
        "refusees": ["0,45", "0,225", "0,5", "0,4"],
        "explication": r"""On se restreint aux $90 + 60 = 150$ élèves de l'option : $P_O(F) = \dfrac{90}{150}$.

::: resultat
$P_O(F) = 0{,}6$
:::

::: attention Erreur fréquente
Calculer $P_F(O) = \frac{90}{200} = 0{,}45$ : la question est « **parmi les élèves de l'option** ».
:::""",
    },
    {
        "id": "c3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Suite de probabilités",
        "partie": "Méthodes du bac",
        "enonce": r"Un élève révise un jour avec la probabilité $0{,}8$ s'il a révisé la veille, et $0{,}1$ sinon. Avec $p_n$ la probabilité qu'il révise le jour $n$, on a :",
        "choix": [r"$p_{n+1} = 0{,}7\,p_n + 0{,}1$", r"$p_{n+1} = 0{,}8\,p_n + 0{,}1$", r"$p_{n+1} = 0{,}9\,p_n$", r"$p_{n+1} = 0{,}8\,p_n$"],
        "bonne": 0,
        "explication": r"""Probabilités totales entre le jour $n$ et le jour $n + 1$ :

$$p_{n+1} = 0{,}8\,p_n + 0{,}1\,(1 - p_n) = 0{,}7\,p_n + 0{,}1$$

::: resultat
$p_{n+1} = 0{,}7\,p_n + 0{,}1$ : une suite arithmético-géométrique.
:::

::: attention Erreur fréquente
Oublier le facteur $1 - p_n$ devant $0{,}1$ : on ne révise avec la probabilité $0{,}1$ que **si** on n'a pas révisé la veille.
:::""",
    },
    {
        "id": "c4",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Limite de la suite",
        "partie": "Méthodes du bac",
        "enonce": r"Avec $p_{n+1} = 0{,}7\,p_n + 0{,}1$, déterminer la limite de $(p_n)$ (valeur exacte).",
        "nature": "nombre",
        "reponses": ["1/3"],
        "placeholder": "une fraction",
        "acceptees": ["1/3", "0,1/0,3"],
        "refusees": ["0,1", "0,7", "1", "0,3"],
        "explication": r"""Le réel $\ell$ tel que $\ell = 0{,}7\,\ell + 0{,}1$ vaut $\ell = \dfrac{0{,}1}{0{,}3} = \dfrac{1}{3}$. La suite $u_n = p_n - \frac{1}{3}$ est géométrique de raison $0{,}7$, avec $-1 \lt 0{,}7 \lt 1$ : elle tend vers $0$.

::: resultat
$\lim\limits_{n \to +\infty} p_n = \dfrac{1}{3}$, quelle que soit la situation du premier jour.
:::

::: attention Erreur fréquente
Diviser $0{,}1$ par $0{,}7$ au lieu de $1 - 0{,}7 = 0{,}3$.
:::""",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Vrai ou faux du bac",
        "partie": "Méthodes du bac",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"$P_A(B) = P_B(A)$ pour tous événements $A$ et $B$ de probabilités non nulles.",
            r"Si $A$ et $B$ sont indépendants, alors $A$ et $\overline{B}$ le sont aussi.",
            r"On lance $4$ fois une pièce équilibrée : la probabilité d'obtenir au moins un « pile » est $\dfrac{15}{16}$.",
            r"Si $P(A) = 0{,}5$, $P(B) = 0{,}4$ et $P(A \cap B) = 0{,}25$, alors $A$ et $B$ sont indépendants.",
            r"$P_A(\overline{B}) = 1 - P_A(B)$.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""- Même numérateur $P(A \cap B)$, mais dénominateurs $P(A)$ et $P(B)$ en général différents.
- Propriété du cours (démontrée avec $P(B) = P(A \cap B) + P(\overline{A} \cap B)$).
- $1 - \left(\frac{1}{2}\right)^{4} = 1 - \frac{1}{16} = \frac{15}{16}$.
- $0{,}5 \times 0{,}4 = 0{,}2 \neq 0{,}25$ : pas indépendants.
- $P_A$ est une probabilité : on peut passer au contraire.

::: resultat
Vraies : $A$ et $\overline{B}$ indépendants, $\frac{15}{16}$, et $P_A(\overline{B}) = 1 - P_A(B)$.
:::""",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice179", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Conditionnement et arbres",
        "intro": "Calculer P_A(B), lire un arbre, probabilités totales et inversion du conditionnement.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Indépendance et épreuves successives",
        "intro": "Indépendants ou incompatibles, univers produit, épreuves répétées et loi binomiale.",
        "duree": 7,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Méthodes du bac",
        "intro": "Traduire une phrase, tableau d'effectifs, suite de probabilités et vrai-faux.",
        "duree": 7,
        "parties": _P[4:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
