# -*- coding: utf-8 -*-
"""Quiz du chapitre « Chaînes de Markov » (maths expertes, notion 567).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (calcul matriciel exact en fractions, sympy).
Parties = sections du cours (cours_569.txt) ; autres données que le cours et les exercices.
"""

_CHAPITRE = {
    "notion": 567,
    "titre": "Chaînes de Markov",
    "parties": [
        "Matrice de transition et graphe",
        "Distribution après n étapes",
        "Distribution invariante",
        "Marche aléatoire sur un graphe",
    ],
}
_P = _CHAPITRE["parties"]


def _m(*lignes):
    return r"\begin{pmatrix} " + r" \\ ".join(" & ".join(str(c) for c in l) for l in lignes) + r" \end{pmatrix}"


_SITUATION = r"Chaque soir, Léa lit le journal ($L$) ou regarde la télévision ($T$). Si elle a lu, elle relit le lendemain avec la probabilité $0{,}6$ ; si elle a regardé la télévision, elle lit le lendemain avec la probabilité $0{,}1$."
_PLT = r"$P = " + _m(("0{,}6", "0{,}4"), ("0{,}1", "0{,}9")) + r"$"

_LISTE = [
    # ================================================================ quiz 1 : matrice, distributions
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Écrire la matrice",
        "partie": "Matrice de transition et graphe",
        "enonce": _SITUATION + r" La matrice de transition, dans l'ordre $L$, $T$, est :",
        "choix": [r"$" + _m(("0{,}6", "0{,}4"), ("0{,}1", "0{,}9")) + r"$", r"$" + _m(("0{,}6", "0{,}1"), ("0{,}4", "0{,}9")) + r"$",
                  r"$" + _m(("0{,}6", "0{,}4"), ("0{,}9", "0{,}1")) + r"$", r"$" + _m(("0{,}4", "0{,}6"), ("0{,}1", "0{,}9")) + r"$"],
        "bonne": 0,
        "explication": r"""Ligne $=$ état de départ, colonne $=$ état d'arrivée. Depuis $L$ : $0{,}6$ vers $L$, donc $0{,}4$ vers $T$ (complément à $1$). Depuis $T$ : $0{,}1$ vers $L$, donc $0{,}9$ vers $T$.

::: resultat
$P = \begin{pmatrix} 0{,}6 & 0{,}4 \\ 0{,}1 & 0{,}9 \end{pmatrix}$ : chaque ligne a pour somme $1$.
:::

::: attention Erreur fréquente
Écrire la transposée : ce sont les **lignes**, pas les colonnes, qui ont pour somme $1$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Sommes dans P",
        "partie": "Matrice de transition et graphe",
        "enonce": r"Dans une matrice de transition, chaque **colonne** a pour somme $1$.",
        "reponse": False,
        "explication": r"""Ce sont les **lignes** : la ligne $i$ contient les probabilités d'aller de l'état $i$ vers chacun des états, et leur somme vaut $1$.

::: resultat
Faux. Par exemple, la première colonne de $\begin{pmatrix} 0{,}6 & 0{,}4 \\ 0{,}1 & 0{,}9 \end{pmatrix}$ a pour somme $0{,}7$.
:::""",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une étape",
        "partie": "Distribution après n étapes",
        "enonce": r"Avec " + _PLT + r" (ordre $L$, $T$) et $\pi_0 = \begin{pmatrix} 0{,}5 & 0{,}5 \end{pmatrix}$, calculer $P(X_1 = L)$.",
        "nature": "nombre",
        "reponses": ["0.35"],
        "placeholder": "un nombre",
        "acceptees": ["0,35", "0.35", "0,5*0,6+0,5*0,1"],
        "refusees": ["0,6", "0,65", "0,5", "0,7"],
        "explication": r"""$\pi_1 = \pi_0P$ ; sa première coordonnée est obtenue avec la première **colonne** de $P$ :

$$P(X_1 = L) = 0{,}5 \times 0{,}6 + 0{,}5 \times 0{,}1$$

::: resultat
$P(X_1 = L) = 0{,}35$, et $\pi_1 = \begin{pmatrix} 0{,}35 & 0{,}65 \end{pmatrix}$.
:::

::: attention Erreur fréquente
Utiliser la première **ligne** de $P$ ($0{,}5 \times 0{,}6 + 0{,}5 \times 0{,}4 = 0{,}5$) : avec $\pi_0$ à gauche, on multiplie par les colonnes.
:::""",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Deux étapes",
        "partie": "Distribution après n étapes",
        "enonce": r"Avec " + _PLT + r", associer chaque probabilité (en deux soirées) à sa valeur.",
        "gauche": [r"de $L$ à $L$", r"de $L$ à $T$", r"de $T$ à $L$", r"de $T$ à $T$"],
        "droite": [r"$0{,}4$", r"$0{,}6$", r"$0{,}15$", r"$0{,}85$"],
        "explication": r"""Ce sont les coefficients de $P^2$ : on additionne les probabilités des chemins de longueur $2$.

- $L \to L$ : $0{,}6 \times 0{,}6 + 0{,}4 \times 0{,}1 = 0{,}4$ ;
- $L \to T$ : $0{,}6 \times 0{,}4 + 0{,}4 \times 0{,}9 = 0{,}6$ ;
- $T \to L$ : $0{,}1 \times 0{,}6 + 0{,}9 \times 0{,}1 = 0{,}15$ ;
- $T \to T$ : $0{,}1 \times 0{,}4 + 0{,}9 \times 0{,}9 = 0{,}85$.

::: resultat
$P^2 = \begin{pmatrix} 0{,}4 & 0{,}6 \\ 0{,}15 & 0{,}85 \end{pmatrix}$.
:::

::: attention Erreur fréquente
Élever chaque coefficient au carré ($0{,}6^2 = 0{,}36$) : il faut tous les chemins passant par chaque état intermédiaire.
:::""",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Distribution et chemins",
        "partie": "Distribution après n étapes",
        "enonce": r"Cocher les affirmations **vraies** (" + _PLT + r", ordre $L$, $T$).",
        "choix": [
            r"$\pi_{n+1} = \pi_nP$ pour tout $n$.",
            r"$\pi_n = P^n\pi_0$ pour tout $n$.",
            r"Partant de $L$, la probabilité du chemin $L \to L \to T$ est $0{,}6 \times 0{,}4 = 0{,}24$.",
            r"$(P^n)_{ij}$ est la probabilité de passer de l'état $i$ à l'état $j$ en $n$ étapes.",
            r"Si $\pi_0 = \begin{pmatrix} 1 & 0 \end{pmatrix}$, alors $\pi_2$ est la première **colonne** de $P^2$.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""- Formule des probabilités totales.
- Faux : la distribution est une matrice **ligne**, à gauche : $\pi_n = \pi_0P^n$.
- On multiplie les probabilités le long du chemin.
- C'est le sens des coefficients des puissances de $P$.
- Faux : c'est la première **ligne** de $P^2$.

::: resultat
Vraies : $\pi_{n+1} = \pi_nP$, le chemin $0{,}24$, et le sens de $(P^n)_{ij}$.
:::""",
    },

    # ================================================================ quiz 2 : distribution invariante
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Distribution invariante",
        "partie": "Distribution invariante",
        "enonce": r"La distribution invariante de " + _PLT + r" est :",
        "choix": [r"$\begin{pmatrix} 0{,}2 & 0{,}8 \end{pmatrix}$", r"$\begin{pmatrix} 0{,}8 & 0{,}2 \end{pmatrix}$",
                  r"$\begin{pmatrix} 0{,}5 & 0{,}5 \end{pmatrix}$", r"$\begin{pmatrix} 0{,}1 & 0{,}4 \end{pmatrix}$"],
        "bonne": 0,
        "explication": r"""Pour $P = \begin{pmatrix} 1 - a & a \\ b & 1 - b \end{pmatrix}$ avec $a = 0{,}4$ et $b = 0{,}1$ : $\pi = \begin{pmatrix} \frac{b}{a + b} & \frac{a}{a + b} \end{pmatrix} = \begin{pmatrix} \frac{0{,}1}{0{,}5} & \frac{0{,}4}{0{,}5} \end{pmatrix}$.

Vérification : $0{,}2 \times 0{,}6 + 0{,}8 \times 0{,}1 = 0{,}2$.

::: resultat
$\pi = \begin{pmatrix} 0{,}2 & 0{,}8 \end{pmatrix}$ : à long terme, Léa lit $20\,\%$ des soirs.
:::

::: attention Erreur fréquente
Échanger les deux coordonnées : vérifiez toujours $\pi P = \pi$.
:::""",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Définition",
        "partie": "Distribution invariante",
        "enonce": r"Une distribution invariante $\pi$ vérifie $\pi P = \pi$ et ses coefficients, positifs, ont pour somme $1$.",
        "reponse": True,
        "explication": r"""C'est la définition : si la chaîne a la distribution $\pi$ à une étape, elle la garde aux étapes suivantes.

::: resultat
Vrai. L'équation $\pi P = \pi$ seule ne suffit pas : il faut ajouter la condition « somme égale à $1$ ».
:::""",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Suite p(n)",
        "partie": "Distribution invariante",
        "enonce": r"Avec " + _PLT + r", on note $p_n = P(X_n = L)$, avec $p_0 = 1$. On a $p_{n+1} = 0{,}5\,p_n + 0{,}1$. Calculer $p_3$.",
        "nature": "nombre",
        "reponses": ["0.3"],
        "placeholder": "un nombre",
        "acceptees": ["0,3", "0.3", "3/10"],
        "refusees": ["0,4", "0,25", "0,2", "0,6"],
        "explication": r"""$p_1 = 0{,}5 + 0{,}1 = 0{,}6$, $p_2 = 0{,}3 + 0{,}1 = 0{,}4$, $p_3 = 0{,}2 + 0{,}1 = 0{,}3$.

(La relation vient des probabilités totales : $p_{n+1} = 0{,}6\,p_n + 0{,}1\,(1 - p_n)$.)

::: resultat
$p_3 = 0{,}3$ ; la suite décroît vers $0{,}2$.
:::

::: attention Erreur fréquente
S'arrêter à $p_2 = 0{,}4$ (un calcul de moins) : $p_0 = 1$ est le premier terme.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Méthode",
        "partie": "Distribution invariante",
        "enonce": r"Remettre dans l'ordre la recherche de la distribution invariante de " + _PLT + r".",
        "etapes": [
            r"On pose $\pi = \begin{pmatrix} p & q \end{pmatrix}$ et on écrit $\pi P = \pi$",
            r"Première équation : $0{,}6p + 0{,}1q = p$, soit $0{,}1q = 0{,}4p$",
            r"Donc $q = 4p$ ; avec $p + q = 1$ : $5p = 1$",
            r"$\pi = \begin{pmatrix} 0{,}2 & 0{,}8 \end{pmatrix}$",
        ],
        "explication": r"""Système $\pi P = \pi$ (ses deux équations sont équivalentes), plus la condition $p + q = 1$.

::: resultat
$\pi = \begin{pmatrix} 0{,}2 & 0{,}8 \end{pmatrix}$.
:::

::: attention Erreur fréquente
Oublier $p + q = 1$ : l'équation $\pi P = \pi$ seule a une infinité de solutions ($q = 4p$).
:::""",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Long terme",
        "partie": "Distribution invariante",
        "enonce": r"Avec " + _PLT + r" et $p_n = P(X_n = L)$, cocher les affirmations **vraies**.",
        "choix": [
            r"$p_n = 0{,}2 + (p_0 - 0{,}2) \times 0{,}5^n$.",
            r"$p_n$ tend vers $0{,}2$, quelle que soit $p_0$.",
            r"Pour $P = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, la distribution $\pi_n$ converge toujours.",
            r"La limite de $p_n$ dépend de la distribution initiale.",
            r"Avec $p_0 = 1$, le plus petit $n$ tel que $p_n \leqslant 0{,}21$ est $7$.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""- $\ell = 0{,}5\ell + 0{,}1$ donne $\ell = 0{,}2$ ; $(p_n - 0{,}2)$ est géométrique de raison $0{,}5$.
- $0{,}5^n$ tend vers $0$.
- Faux : en partant de $L$, $\pi_n$ alterne entre $(1\ \ 0)$ et $(0\ \ 1)$.
- Faux : la limite $0{,}2$ ne dépend pas de $p_0$.
- $0{,}8 \times 0{,}5^n \leqslant 0{,}01 \iff 0{,}5^n \leqslant 0{,}0125$ : $0{,}5^6 \approx 0{,}0156$ et $0{,}5^7 \approx 0{,}0078$.

::: resultat
Vraies : la formule explicite, la limite $0{,}2$, et le seuil $n = 7$.
:::""",
    },

    # ================================================================ quiz 3 : marche aléatoire
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Probabilité d'un pas",
        "partie": "Marche aléatoire sur un graphe",
        "enonce": r"Dans une marche aléatoire sur un graphe, le marcheur est sur un sommet de degré $4$. La probabilité d'aller vers un voisin donné est :",
        "choix": [r"$\dfrac{1}{4}$", r"$\dfrac{1}{2}$", r"$4$", r"$\dfrac{1}{8}$"],
        "bonne": 0,
        "explication": r"""Le voisin est choisi au hasard parmi les $4$ voisins, avec la même probabilité.

::: resultat
$\dfrac{1}{4}$.
:::

::: attention Erreur fréquente
Diviser par le nombre total de sommets du graphe : seuls les **voisins** comptent.
:::""",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Loi invariante",
        "partie": "Marche aléatoire sur un graphe",
        "enonce": r"Pour une marche aléatoire sur un graphe connexe, la distribution invariante est proportionnelle aux degrés des sommets.",
        "reponse": True,
        "explication": r"""Si le graphe a $m$ arêtes, $\pi_i = \dfrac{d_i}{2m}$ est invariante.

::: resultat
Vrai : les sommets les plus reliés sont les plus visités.
:::""",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Loi invariante d'une marche",
        "partie": "Marche aléatoire sur un graphe",
        "enonce": r"On considère la marche aléatoire sur le graphe ci-dessous (un carré $ABCD$ et sa diagonale $[AC]$). Donner $\pi_A$, la probabilité invariante du sommet $A$.",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["0.3"],
        "placeholder": "un nombre",
        "acceptees": ["0,3", "3/10", "0.3"],
        "refusees": ["0,6", "0,25", "0,2", "3/5"],
        "explication": r"""Le graphe a $m = 5$ arêtes ; les degrés sont $3$, $2$, $3$, $2$ pour $A$, $B$, $C$, $D$ (somme $10 = 2m$).

$$\pi_A = \frac{d_A}{2m} = \frac{3}{10}$$

::: resultat
$\pi_A = 0{,}3$.
:::

::: attention Erreur fréquente
Diviser par $m = 5$ au lieu de $2m = 10$ (on trouverait $0{,}6$, et la somme ne vaudrait plus $1$).
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Probabilités de la marche",
        "partie": "Marche aléatoire sur un graphe",
        "enonce": r"Sur le même graphe (carré $ABCD$ et diagonale $[AC]$), associer chaque grandeur à sa valeur.",
        "gauche": [r"$p_{AB}$", r"$p_{BC}$", r"$p_{BD}$", r"$\pi_B$"],
        "droite": [r"$\dfrac{1}{3}$", r"$\dfrac{1}{2}$", r"$0$", r"$\dfrac{1}{5}$"],
        "explication": r"""- $A$ a $3$ voisins : $p_{AB} = \frac{1}{3}$.
- $B$ a $2$ voisins ($A$ et $C$) : $p_{BC} = \frac{1}{2}$.
- $B$ et $D$ ne sont pas reliés : $p_{BD} = 0$.
- $\pi_B = \frac{2}{10} = \frac{1}{5}$.

::: resultat
$\frac{1}{3}$ ; $\frac{1}{2}$ ; $0$ ; $\frac{1}{5}$.
:::

::: attention Erreur fréquente
Croire que $p_{AB} = p_{BA}$ : $p_{BA} = \frac{1}{2}$ dépend du degré de $B$.
:::""",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Bilan sur la marche",
        "partie": "Distribution invariante",
        "enonce": r"Pour la marche aléatoire sur le carré $ABCD$ et sa diagonale $[AC]$, cocher les affirmations **vraies**.",
        "choix": [
            r"La somme des degrés vaut $2m = 10$.",
            r"$\pi = \begin{pmatrix} 0{,}3 & 0{,}2 & 0{,}3 & 0{,}2 \end{pmatrix}$ vérifie $\pi P = \pi$ (ordre $A$, $B$, $C$, $D$).",
            r"À long terme, le marcheur passe autant de temps en $A$ qu'en $C$.",
            r"$\pi_D = \dfrac{2}{5}$.",
            r"La distribution invariante est uniforme.",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""- $3 + 2 + 3 + 2 = 10$.
- Par exemple, coefficient $A$ de $\pi P$ : $\pi_B \times \frac{1}{2} + \pi_C \times \frac{1}{3} + \pi_D \times \frac{1}{2} = 0{,}1 + 0{,}1 + 0{,}1 = 0{,}3$.
- $\pi_A = \pi_C = 0{,}3$ (même degré).
- Faux : $\pi_D = \frac{2}{10} = \frac{1}{5}$.
- Faux : les degrés ne sont pas tous égaux.

::: resultat
Vraies : la somme des degrés, l'invariance de $\pi$, et le temps égal en $A$ et en $C$.
:::""",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice567", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Matrice de transition et distributions",
        "intro": "Écrire la matrice, calculer une distribution, probabilités en deux étapes.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Distribution invariante",
        "intro": "Résoudre πP = π, suite p(n) et comportement à long terme.",
        "duree": 8,
        "parties": [_P[2]],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Marche aléatoire sur un graphe",
        "intro": "Probabilités de transition et loi invariante proportionnelle aux degrés.",
        "duree": 7,
        "parties": [_P[3], _P[2]],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
