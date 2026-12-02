# -*- coding: utf-8 -*-
"""Quiz du chapitre « Schéma de Bernoulli et loi binomiale » (Terminale, notion 97) : 3 quiz de 5 questions + épreuve.

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py. Construction : python outils/construire_quiz.py <dossier>
Parties = sections du cours (cours_99.txt) : I, II, III, IV, V. Autres situations que le cours.
"""

_CHAPITRE = {
    "notion": 97,
    "titre": "Schéma de Bernoulli et loi binomiale",
    "parties": [
        "Épreuve et loi de Bernoulli",
        "Schéma de Bernoulli et loi binomiale",
        "Espérance, variance et allure de la loi",
        "Probabilités cumulées et seuils",
        "Méthodes du bac",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : Bernoulli, schéma, formule
    {
        "id": "a1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Loi de Bernoulli",
        "partie": "Épreuve et loi de Bernoulli",
        "enonce": r"On lance une pièce équilibrée ; $X$ vaut $1$ si l'on obtient « pile » et $0$ sinon. Alors $V(X) = 0{,}25$.",
        "reponse": True,
        "explication": r"""$X$ suit la loi de Bernoulli de paramètre $p = 0{,}5$ : $V(X) = p(1 - p) = 0{,}5 \times 0{,}5$.

::: resultat
Vrai : $V(X) = 0{,}25$ (et $E(X) = 0{,}5$).
:::

::: attention Erreur fréquente
Confondre variance et espérance : $E(X) = p$, mais $V(X) = p(1 - p)$.
:::""",
    },
    {
        "id": "a2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Reconnaître une loi binomiale",
        "partie": "Schéma de Bernoulli et loi binomiale",
        "enonce": r"Dans quelle situation la variable aléatoire suit-elle une loi binomiale ?",
        "choix": [
            r"On lance $8$ fois un dé équilibré et on compte le nombre de $6$.",
            r"On tire $3$ boules **sans remise** dans une urne de $5$ boules et on compte les rouges.",
            r"On lance un dé jusqu'à obtenir $6$ et on compte le nombre de lancers.",
            r"On lance $8$ dés et on calcule la somme des points.",
        ],
        "bonne": 0,
        "explication": r"""Une loi binomiale compte le **nombre de succès** dans $n$ épreuves de Bernoulli **identiques et indépendantes**.

- Lancers de dé : $n = 8$ épreuves indépendantes, succès « obtenir $6$ » de probabilité $\frac{1}{6}$.
- Sans remise dans une petite urne : les tirages ne sont pas indépendants.
- « Jusqu'à obtenir $6$ » : le nombre d'épreuves n'est pas fixé.
- La somme des points ne compte pas des succès.

::: resultat
Le nombre de $6$ en $8$ lancers suit $\mathcal{B}\left(8\,;\frac{1}{6}\right)$.
:::

::: attention Erreur fréquente
Oublier les conditions : nombre d'épreuves **fixé**, deux issues, épreuves **indépendantes** de même probabilité.
:::""",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Calculer P(X = k)",
        "partie": "Schéma de Bernoulli et loi binomiale",
        "enonce": r"$X$ suit la loi binomiale $\mathcal{B}(3\,;0{,}4)$. Calculer $P(X = 2)$.",
        "nature": "nombre",
        "reponses": ["0.288"],
        "placeholder": "un nombre",
        "acceptees": ["0,288", "0.288", "3*0,4^2*0,6"],
        "refusees": ["0,096", "0,16", "0,432", "0,4"],
        "explication": r"""$$P(X = 2) = \binom{3}{2} \times 0{,}4^{2} \times 0{,}6^{1} = 3 \times 0{,}16 \times 0{,}6$$

Sur l'arbre, $3$ chemins comportent exactement $2$ succès, chacun de probabilité $0{,}4^{2} \times 0{,}6 = 0{,}096$.

::: resultat
$P(X = 2) = 0{,}288$
:::

::: attention Erreur fréquente
Oublier le coefficient $\binom{3}{2} = 3$ (on trouve $0{,}096$, la probabilité d'**un seul** chemin).
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Démontrer la formule",
        "partie": "Schéma de Bernoulli et loi binomiale",
        "enonce": r"Remettre dans l'ordre la démonstration de $P(X = k) = \binom{n}{k}p^{k}(1 - p)^{n - k}$.",
        "etapes": [
            r"L'événement $\{X = k\}$ est formé des chemins de l'arbre qui comportent exactement $k$ succès et $n - k$ échecs.",
            r"Les épreuves étant indépendantes, chacun de ces chemins a pour probabilité $p^{k}(1 - p)^{n - k}$.",
            r"Ces chemins ont donc tous la même probabilité ; il y en a autant que de choix des $k$ rangs des succès parmi $n$, soit $\binom{n}{k}$.",
            r"En additionnant : $P(X = k) = \binom{n}{k}p^{k}(1 - p)^{n - k}$.",
        ],
        "explication": r"""On décrit l'événement par des chemins, on calcule la probabilité d'un chemin (produit, grâce à l'indépendance), on compte les chemins (coefficient binomial), puis on additionne.

::: resultat
Chemins → probabilité d'un chemin → nombre de chemins → somme.
:::

::: attention Erreur fréquente
Multiplier les probabilités sans invoquer l'**indépendance** des épreuves.
:::""",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Lire la loi",
        "partie": "Schéma de Bernoulli et loi binomiale",
        "enonce": r"$X$ suit la loi binomiale $\mathcal{B}(5\,;0{,}2)$. Cocher les affirmations **vraies**.",
        "choix": [
            r"$P(X = 0) = 0{,}8^{5}$.",
            r"$P(X = 5) = 0{,}2^{5}$.",
            r"$P(X = 1) = 0{,}2 \times 0{,}8^{4}$.",
            r"$X$ peut prendre $6$ valeurs.",
            r"$\displaystyle\sum_{k=0}^{5} P(X = k) = 5$.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""- $P(X = 0) = \binom{5}{0} \times 0{,}2^{0} \times 0{,}8^{5} = 0{,}8^{5}$ : un seul chemin sans succès.
- $P(X = 5) = 0{,}2^{5}$ : un seul chemin avec $5$ succès.
- $P(X = 1) = \binom{5}{1} \times 0{,}2 \times 0{,}8^{4} = 5 \times 0{,}2 \times 0{,}8^{4}$ : il manque le facteur $5$.
- Les valeurs possibles sont $0, 1, 2, 3, 4, 5$ : six valeurs.
- La somme des probabilités d'une loi vaut toujours $1$.

::: resultat
Vraies : $P(X = 0) = 0{,}8^{5}$, $P(X = 5) = 0{,}2^{5}$ et $X$ prend $6$ valeurs.
:::

::: attention Erreur fréquente
Oublier que $0$ est une valeur possible : de $0$ à $n$, il y a $n + 1$ valeurs.
:::""",
    },

    # ================================================================ quiz 2 : espérance, allure, cumuls, seuils
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Espérance",
        "partie": "Espérance, variance et allure de la loi",
        "enonce": r"$X$ suit la loi binomiale $\mathcal{B}(40\,;0{,}15)$. $E(X)$ est égal à :",
        "choix": [r"$6$", r"$0{,}15$", r"$5{,}1$", r"$40$"],
        "bonne": 0,
        "explication": r"""$E(X) = np = 40 \times 0{,}15$.

::: resultat
$E(X) = 6$
:::

::: attention Erreur fréquente
Donner la variance $np(1 - p) = 5{,}1$ au lieu de l'espérance.
:::""",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Écart-type",
        "partie": "Espérance, variance et allure de la loi",
        "enonce": r"L'écart-type de la loi binomiale $\mathcal{B}(64\,;0{,}5)$ vaut $4$.",
        "reponse": True,
        "explication": r"""$V(X) = 64 \times 0{,}5 \times 0{,}5 = 16$, donc $\sigma(X) = \sqrt{16}$.

::: resultat
Vrai : $\sigma(X) = 4$.
:::

::: attention Erreur fréquente
Répondre $16$ : c'est la variance, l'écart-type en est la racine carrée.
:::""",
    },
    {
        "id": "b3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Lire un diagramme en bâtons",
        "partie": "Espérance, variance et allure de la loi",
        "enonce": r"Le diagramme (figure) représente une loi binomiale de paramètre $n = 10$. Laquelle ?",
        "figure": "b3_enonce",
        "choix": [r"$\mathcal{B}(10\,;0{,}3)$", r"$\mathcal{B}(10\,;0{,}7)$", r"$\mathcal{B}(10\,;0{,}5)$", r"$\mathcal{B}(10\,;0{,}03)$"],
        "bonne": 0,
        "explication": r"""La barre la plus haute est proche de l'espérance $np$. Ici le pic est en $k = 3$, et le diagramme penche vers la gauche : $p \lt 0{,}5$.

- $\mathcal{B}(10\,;0{,}3)$ : $np = 3$ ✓.
- $\mathcal{B}(10\,;0{,}7)$ : pic vers $7$ ; $\mathcal{B}(10\,;0{,}5)$ : diagramme symétrique autour de $5$ ; $\mathcal{B}(10\,;0{,}03)$ : presque tout en $0$.

::: resultat
C'est la loi $\mathcal{B}(10\,;0{,}3)$.
:::

::: attention Erreur fréquente
Confondre $p$ et $1 - p$ : avec $p = 0{,}7$, le pic serait à droite, vers $7$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Probabilité « au moins »",
        "partie": "Probabilités cumulées et seuils",
        "enonce": r"$X$ suit $\mathcal{B}(20\,;0{,}3)$ et la calculatrice donne $P(X \le 4) \approx 0{,}2375$. En déduire $P(X \ge 5)$.",
        "nature": "nombre",
        "reponses": ["0.7625"],
        "placeholder": "un nombre",
        "tolerance": 0.00001,
        "acceptees": ["0,7625", "0.7625", "1-0,2375"],
        "refusees": ["0,2375", "0,7", "0,76", "0,8"],
        "explication": r"""$\{X \ge 5\}$ est l'événement contraire de $\{X \le 4\}$.

$$P(X \ge 5) = 1 - P(X \le 4) \approx 1 - 0{,}2375$$

::: resultat
$P(X \ge 5) \approx 0{,}7625$
:::

::: attention Erreur fréquente
Écrire $1 - P(X \le 5)$ : le contraire de « au moins $5$ » est « au plus $4$ ».
:::""",
    },
    {
        "id": "b5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Seuil sur n",
        "partie": "Probabilités cumulées et seuils",
        "enonce": r"Une épreuve réussit avec la probabilité $0{,}1$. Combien de répétitions indépendantes faut-il au minimum pour que la probabilité d'obtenir **au moins un succès** soit au moins $0{,}9$ ?",
        "nature": "nombre",
        "reponses": ["22"],
        "placeholder": "un entier",
        "acceptees": ["22"],
        "refusees": ["21", "9", "10", "23"],
        "explication": r"""$$
\begin{aligned}
1 - 0{,}9^{n} \ge 0{,}9 &\iff 0{,}9^{n} \le 0{,}1 \\
&\iff n\ln 0{,}9 \le \ln 0{,}1 \\
&\iff n \ge \frac{\ln 0{,}1}{\ln 0{,}9} \approx 21{,}85
\end{aligned}
$$

(le sens change car $\ln 0{,}9 \lt 0$).

::: resultat
Il faut au moins $n = 22$ répétitions ($1 - 0{,}9^{21} \approx 0{,}891$ et $1 - 0{,}9^{22} \approx 0{,}902$).
:::

::: attention Erreur fréquente
Arrondir $21{,}85$ à $21$ : on cherche le premier entier qui **dépasse** le seuil.
:::""",
    },

    # ================================================================ quiz 3 : méthodes du bac
    {
        "id": "c1",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Traduire les mots",
        "partie": "Méthodes du bac",
        "enonce": r"$X$ est un nombre de succès (entier). Associer chaque phrase à l'événement correspondant.",
        "gauche": ["au moins 3 succès", "au plus 3 succès", "plus de 3 succès", "moins de 3 succès"],
        "droite": [r"$X \ge 3$", r"$X \le 3$", r"$X \ge 4$", r"$X \le 2$"],
        "explication": r"""- « Au moins $3$ » : $3$ ou plus, $X \ge 3$.
- « Au plus $3$ » : $3$ ou moins, $X \le 3$.
- « Plus de $3$ » : strictement plus, $X \gt 3$, soit $X \ge 4$ pour un entier.
- « Moins de $3$ » : strictement moins, $X \lt 3$, soit $X \le 2$.

::: resultat
$X \ge 3$ ; $X \le 3$ ; $X \ge 4$ ; $X \le 2$.
:::

::: attention Erreur fréquente
Traduire « plus de $3$ » par $X \ge 3$ : « plus de » est **strict**.
:::""",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Arbre puis loi binomiale",
        "partie": "Méthodes du bac",
        "enonce": r"$70\,\%$ des pièces viennent de la machine A ($2\,\%$ de défauts), les autres de la machine B ($5\,\%$ de défauts). Quelle est la probabilité $p$ qu'une pièce prise au hasard soit défectueuse ?",
        "nature": "nombre",
        "reponses": ["0.029"],
        "placeholder": "un nombre",
        "acceptees": ["0,029", "0.029", "0,014+0,015"],
        "refusees": ["0,07", "0,035", "0,02", "0,05"],
        "explication": r"""Formule des probabilités totales (arbre) :

$$p = 0{,}7 \times 0{,}02 + 0{,}3 \times 0{,}05 = 0{,}014 + 0{,}015$$

::: resultat
$p = 0{,}029$. Pour $10$ pièces indépendantes, le nombre de pièces défectueuses suit alors $\mathcal{B}(10\,;0{,}029)$.
:::

::: attention Erreur fréquente
Faire la moyenne $\frac{0{,}02 + 0{,}05}{2} = 0{,}035$ : il faut pondérer par la part de chaque machine.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Gain affine",
        "partie": "Méthodes du bac",
        "enonce": r"Un jeu coûte $30$ euros ; chaque succès rapporte $15$ euros. Le nombre de succès $X$ suit $\mathcal{B}(8\,;0{,}25)$ et le gain est $G = 15X - 30$. $E(G)$ vaut :",
        "choix": [r"$0$", r"$30$", r"$-30$", r"$15$"],
        "bonne": 0,
        "explication": r"""$E(X) = 8 \times 0{,}25 = 2$, puis par linéarité $E(G) = 15 \times 2 - 30$.

::: resultat
$E(G) = 0$ euro : le jeu est équitable.
:::

::: attention Erreur fréquente
Oublier la mise de $30$ euros (on trouve $30$).
:::""",
    },
    {
        "id": "c4",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Probabilité d'un encadrement",
        "partie": "Méthodes du bac",
        "enonce": r"$X$ suit $\mathcal{B}(6\,;0{,}5)$. Calculer la valeur exacte de $P(2 \le X \le 4)$.",
        "nature": "nombre",
        "reponses": ["25/32"],
        "placeholder": "une fraction",
        "acceptees": ["25/32", "50/64", "0,78125"],
        "refusees": ["35/64", "1/2", "15/64", "57/64"],
        "explication": r"""$P(X = k) = \binom{6}{k} \times 0{,}5^{6} = \dfrac{\binom{6}{k}}{64}$.

$$P(2 \le X \le 4) = \frac{\binom{6}{2} + \binom{6}{3} + \binom{6}{4}}{64} = \frac{15 + 20 + 15}{64} = \frac{50}{64}$$

::: resultat
$P(2 \le X \le 4) = \dfrac{25}{32}$
:::

::: attention Erreur fréquente
Écrire $P(X \le 4) - P(X \le 2)$ : on retirerait la valeur $2$, qui fait partie de l'encadrement ; c'est $P(X \le 4) - P(X \le 1)$.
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
            r"Si $X \sim \mathcal{B}(20\,;0{,}5)$, alors $P(X \ge 10) = 0{,}5$.",
            r"Pour $n$ fixé, l'écart-type $\sqrt{np(1 - p)}$ est maximal pour $p = 0{,}5$.",
            r"On lance $8$ fois une pièce équilibrée : il est plus probable d'obtenir $4$ « pile » que $3$.",
            r"Le nombre de boules rouges obtenues en tirant $3$ boules sans remise dans une urne de $6$ boules suit une loi binomiale.",
            r"Si $X \sim \mathcal{B}(n\,;p)$, alors $P(X \ge 1) = 1 - (1 - p)^{n}$.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""- Par symétrie, $P(X \le 9) = P(X \ge 11)$ ; avec $P(X = 10) \gt 0$, on obtient $P(X \ge 10) \gt 0{,}5$ (environ $0{,}588$).
- $p(1 - p)$ est maximal pour $p = 0{,}5$ (sommet de la parabole).
- $\binom{8}{4} = 70 \gt \binom{8}{3} = 56$, avec le même facteur $0{,}5^{8}$.
- Sans remise dans une petite urne : tirages non indépendants, pas de loi binomiale.
- L'événement contraire de « au moins un succès » est « aucun succès », de probabilité $(1 - p)^{n}$.

::: resultat
Vraies : l'écart-type maximal en $p = 0{,}5$, $4$ « pile » plus probable que $3$, et $P(X \ge 1) = 1 - (1 - p)^{n}$.
:::

::: attention Erreur fréquente
Penser que « la moitié » vaut toujours $0{,}5$ : la valeur centrale elle-même a une probabilité non nulle.
:::""",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice97", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Bernoulli et loi binomiale",
        "intro": "Loi de Bernoulli, reconnaître un schéma de Bernoulli, calculer et démontrer P(X = k).",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Espérance, diagrammes et seuils",
        "intro": "Espérance et écart-type, lire un diagramme, probabilités cumulées et seuil sur n.",
        "duree": 7,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Méthodes du bac",
        "intro": "Traduire « au moins » et « au plus », arbre puis loi binomiale, gain, encadrement et vrai-faux.",
        "duree": 7,
        "parties": _P[4:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
