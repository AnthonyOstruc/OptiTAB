# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Probabilités » (MPSI, notion 474).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (positions du zéro d'un code, loi d'une cible pondérée, essais de clés, zones de deux
événements, arbre bus-vélo ; diagramme de la loi binomiale, événements disjoints, loi conjointe et marges, couple de
variables de Bernoulli indépendantes, trois parties de {1, …, 8} ; espérance, variance d'une transformation affine,
formule de transfert, écarts à la moyenne, droite des bornes de concentration ; épreuve : couples de deux lancers
d'une roue, loi du maximum, espérances, variance d'une somme, loi exacte de la somme de 100 lancers).
Vérifications : verif_quiz.py (probabilités exactes en fractions, par énumération des univers et par les formules).
Parties = sections I à VIII du cours (cours_475.txt) ; quiz _P[0:3], _P[3:5], _P[5:8].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Consigne du 04/12 : les choix sont mélangés à l'affichage, aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_474", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 474,
    "titre": "Probabilités",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : modèle, probabilités, conditionnement
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Événements et variables aléatoires",
        "partie": _P[0],
        "enonce": r"Un digicode accepte les codes de $3$ chiffres (de $0$ à $9$, répétitions permises) ; un code tapé au hasard est modélisé par l'univers $\Omega = \{0, 1, \dots, 9\}^3$. On note $Z$ le nombre de zéros du code. Combien d'issues réalisent l'événement $(Z = 1)$ ?",
        "choix": [r"$243$", r"$81$", r"$300$", r"$271$"],
        "bonne": 0,
        "explication": r"""1. **L'événement** : $(Z = 1)$ est la partie de $\Omega$ formée des codes qui contiennent exactement un $0$ ; $\Omega$ compte $10^3 = 1000$ issues.
2. **Construire une issue** : on choisit la place du $0$ ($3$ possibilités), puis chacun des deux autres chiffres parmi les $9$ chiffres non nuls (figure).
3. **Compter** : $3 \times 9 \times 9 = 243$.

::: resultat
$243$ issues réalisent l'événement $(Z = 1)$.
:::

::: attention Erreur fréquente
Oublier de choisir la place du zéro ($9^2 = 81$) ou laisser les deux autres chiffres libres ($3 \times 10^2 = 300$) : un code comme $(0, 0, 5)$ n'a pas exactement un zéro ; et $1000 - 729 = 271$ compte les codes ayant **au moins** un zéro.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Distribution de probabilités",
        "partie": _P[1],
        "enonce": r"Un joueur de fléchettes atteint toujours l'une des zones numérotées de $1$ à $4$ ; la zone $k$ est atteinte avec une probabilité proportionnelle à $5 - k$. Alors la probabilité d'atteindre une zone de numéro pair vaut $\dfrac{2}{5}$.",
        "reponse": True,
        "explication": r"""1. **La constante** : $p_k = c\,(5 - k)$ et $p_1 + p_2 + p_3 + p_4 = c\,(4 + 3 + 2 + 1) = 10c = 1$, donc $c = \dfrac{1}{10}$.
2. **Réunion d'issues** : l'événement « zone paire » est $\{2, 4\}$, de probabilité $p_2 + p_4$ (figure).
3. **Calcul** : $\dfrac{3}{10} + \dfrac{1}{10} = \dfrac{4}{10} = \dfrac{2}{5}$.

::: resultat
Vrai : la probabilité d'atteindre une zone paire vaut $\dfrac{2}{5}$.
:::

::: attention Erreur fréquente
Répondre $\dfrac{1}{2}$ « parce que $2$ zones sur $4$ sont paires » : les zones ne sont pas équiprobables, la formule $\dfrac{|A|}{|\Omega|}$ ne s'applique pas.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Probabilités composées",
        "partie": _P[2],
        "enonce": r"Un gardien possède un trousseau de $6$ clés, dont une seule ouvre une porte. Il essaie les clés au hasard, l'une après l'autre, en mettant de côté chaque clé qui a échoué. Quelle est la probabilité que la porte s'ouvre au troisième essai exactement ?",
        "nature": "nombre",
        "reponses": ["1/6"],
        "acceptees": ["1/6", "2/12"],
        "refusees": ["25/216", "1/4", "1/2"],
        "placeholder": "fraction",
        "explication": r"""1. **Les événements** : $E_i$ « l'essai $i$ échoue » ; on cherche $P\big(E_1 \cap E_2 \cap \overline{E_3}\big)$, une suite d'étapes : formule des probabilités composées.
2. **Chaque étape sachant les précédentes** : $P(E_1) = \dfrac{5}{6}$ ; sachant $E_1$, il reste $5$ clés dont la bonne, $P(E_2 \mid E_1) = \dfrac{4}{5}$ ; sachant $E_1 \cap E_2$, il en reste $4$, $P\big(\overline{E_3} \mid E_1 \cap E_2\big) = \dfrac{1}{4}$ (figure).
3. **Produit** : $\dfrac{5}{6} \times \dfrac{4}{5} \times \dfrac{1}{4} = \dfrac{1}{6}$.

::: resultat
La porte s'ouvre au troisième essai avec la probabilité $\dfrac{1}{6}$.
:::

::: attention Erreur fréquente
Calculer $\left(\dfrac{5}{6}\right)^2 \times \dfrac{1}{6} = \dfrac{25}{216}$ : ce serait juste si chaque clé essayée revenait dans le trousseau ; ici, chaque échec change la composition.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Règles de calcul",
        "partie": _P[1],
        "enonce": r"Soient $A$ et $B$ deux événements tels que $P(A) = 0{,}6$, $P(B) = 0{,}5$ et $P(A \cap B) = 0{,}2$. Associer chaque événement à sa probabilité.",
        "gauche": [r"$A \cup B$", r"$A \setminus B$", r"$\overline{A} \cap \overline{B}$", r"$\overline{A} \cup \overline{B}$"],
        "droite": [r"$0{,}9$", r"$0{,}4$", r"$0{,}1$", r"$0{,}8$"],
        "explication": r"""1. **Réunion** : $P(A \cup B) = P(A) + P(B) - P(A \cap B) = 0{,}6 + 0{,}5 - 0{,}2 = 0{,}9$.
2. **Différence** : $A$ est la réunion disjointe de $A \setminus B$ et de $A \cap B$, donc $P(A \setminus B) = 0{,}6 - 0{,}2 = 0{,}4$ (figure).
3. **Contraires** : $\overline{A} \cap \overline{B} = \overline{A \cup B}$, de probabilité $1 - 0{,}9 = 0{,}1$ ; $\overline{A} \cup \overline{B} = \overline{A \cap B}$, de probabilité $1 - 0{,}2 = 0{,}8$.

::: resultat
$A \cup B$ : $0{,}9$ ; $A \setminus B$ : $0{,}4$ ; $\overline{A} \cap \overline{B}$ : $0{,}1$ ; $\overline{A} \cup \overline{B}$ : $0{,}8$.
:::

::: attention Erreur fréquente
Confondre $\overline{A} \cap \overline{B}$ et $\overline{A \cap B}$ : « ni $A$ ni $B$ » ($0{,}1$) n'est pas « pas les deux à la fois » ($0{,}8$).
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Probabilités totales et Bayes",
        "partie": _P[2],
        "enonce": r"Une étudiante prend le bus avec la probabilité $\dfrac{3}{5}$, le vélo sinon. Elle arrive en retard avec la probabilité $\dfrac{1}{4}$ si elle prend le bus, $\dfrac{1}{10}$ si elle prend le vélo. On note $B$, $V$ et $R$ les événements « bus », « vélo » et « retard ». Cocher les égalités vraies.",
        "choix": [
            r"$P(R) = \dfrac{19}{100}$",
            r"$P(B \mid R) = \dfrac{15}{19}$",
            r"$P(B \cap R) = \dfrac{1}{4}$",
            r"$P\big(V \mid \overline{R}\big) = \dfrac{4}{9}$",
            r"$P(B \mid R) = P(R \mid B)$",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Probabilités totales** : $(B, V)$ est un système complet, donc $P(R) = \dfrac{3}{5} \times \dfrac{1}{4} + \dfrac{2}{5} \times \dfrac{1}{10} = \dfrac{15}{100} + \dfrac{4}{100} = \dfrac{19}{100}$ (figure).
2. **Bayes** : $P(B \cap R) = \dfrac{3}{20}$, et non $\dfrac{1}{4}$ ; $P(B \mid R) = \dfrac{P(B \cap R)}{P(R)} = \dfrac{15}{100} \times \dfrac{100}{19} = \dfrac{15}{19}$, bien différent de $P(R \mid B) = \dfrac{1}{4}$.
3. **Sachant $\overline{R}$** : $P\big(V \cap \overline{R}\big) = \dfrac{2}{5} \times \dfrac{9}{10} = \dfrac{36}{100}$ et $P\big(\overline{R}\big) = \dfrac{81}{100}$, d'où $P\big(V \mid \overline{R}\big) = \dfrac{36}{81} = \dfrac{4}{9}$.

::: resultat
Justes : $P(R) = \dfrac{19}{100}$, $P(B \mid R) = \dfrac{15}{19}$ et $P\big(V \mid \overline{R}\big) = \dfrac{4}{9}$.
:::

::: attention Erreur fréquente
Lire la branche $\dfrac{1}{4}$ de l'arbre comme $P(B \cap R)$ : c'est la probabilité de $R$ **sachant** $B$ ; le chemin vaut $\dfrac{3}{5} \times \dfrac{1}{4} = \dfrac{3}{20}$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : lois, couples, indépendance
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Loi binomiale",
        "partie": _P[3],
        "enonce": r"Soit $X$ une variable aléatoire de loi binomiale $\mathcal{B}\left(5, \dfrac{1}{3}\right)$. Que vaut $P(X = 2)$ ?",
        "choix": [r"$\dfrac{80}{243}$", r"$\dfrac{8}{243}$", r"$\dfrac{40}{243}$", r"$\dfrac{2}{5}$"],
        "bonne": 0,
        "explication": r"""1. **La formule** : $P(X = k) = \dbinom{5}{k}\left(\dfrac{1}{3}\right)^k\left(\dfrac{2}{3}\right)^{5 - k}$ : $k$ succès de probabilité $\dfrac{1}{3}$ et $5 - k$ échecs de probabilité $\dfrac{2}{3}$.
2. **Pour $k = 2$** : $\dbinom{5}{2} = 10$ choix des rangs des deux succès, chaque suite ayant la probabilité $\left(\dfrac{1}{3}\right)^2\left(\dfrac{2}{3}\right)^3 = \dfrac{8}{243}$ (figure).
3. **Produit** : $10 \times \dfrac{8}{243} = \dfrac{80}{243} \approx 0{,}33$.

::: resultat
$P(X = 2) = \dfrac{80}{243}$.
:::

::: attention Erreur fréquente
Oublier le coefficient $\dbinom{5}{2}$ : $\dfrac{8}{243}$ est la probabilité d'**une** suite précise, comme deux succès puis trois échecs ; échanger les exposants donne $\dfrac{40}{243}$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Indépendance et incompatibilité",
        "partie": _P[4],
        "enonce": r"Si $A$ et $B$ sont deux événements incompatibles tels que $P(A) = 0{,}3$ et $P(B) = 0{,}4$, alors $A$ et $B$ sont indépendants.",
        "reponse": False,
        "explication": r"""1. **Incompatibles** : $A \cap B = \varnothing$, donc $P(A \cap B) = 0$ (figure).
2. **Le produit** : $P(A)\,P(B) = 0{,}3 \times 0{,}4 = 0{,}12$.
3. **Comparer** : $0 \ne 0{,}12$, donc $A$ et $B$ ne sont pas indépendants ; savoir que $A$ est réalisé rend $B$ impossible : $P(B \mid A) = 0 \ne P(B)$.

::: resultat
Faux : deux événements incompatibles de probabilités non nulles ne sont jamais indépendants.
:::

::: attention Erreur fréquente
Confondre « incompatibles » (ils ne peuvent pas se produire ensemble) et « indépendants » (l'un ne renseigne pas sur l'autre) : ici, l'un exclut l'autre, c'est le contraire de l'indépendance.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Loi conjointe et loi conditionnelle",
        "partie": _P[3],
        "enonce": r"""La loi conjointe d'un couple $(X, Y)$ est donnée par le tableau ci-dessous.

| | $Y = 0$ | $Y = 1$ |
|---|---|---|
| $X = 0$ | $0{,}10$ | $0{,}20$ |
| $X = 1$ | $0{,}25$ | $0{,}15$ |
| $X = 2$ | $0{,}05$ | $0{,}25$ |

Calculer $P(X = 1 \mid Y = 1)$.""",
        "nature": "nombre",
        "reponses": ["0,25"],
        "acceptees": ["0,25", "1/4", "0.25"],
        "refusees": ["0,15", "0,375", "0,4"],
        "tolerance": 0,
        "placeholder": "valeur",
        "explication": r"""1. **Loi marginale de $Y$** : $P(Y = 1) = 0{,}20 + 0{,}15 + 0{,}25 = 0{,}60$, somme de la colonne $Y = 1$ (figure).
2. **Définition** : $P(X = 1 \mid Y = 1) = \dfrac{P(X = 1, Y = 1)}{P(Y = 1)} = \dfrac{0{,}15}{0{,}60}$.
3. **Calcul** : $\dfrac{0{,}15}{0{,}60} = 0{,}25$ ; la loi conditionnelle de $X$ sachant $(Y = 1)$ est $\left(\dfrac{1}{3}, \dfrac{1}{4}, \dfrac{5}{12}\right)$, de somme $1$.

::: resultat
$P(X = 1 \mid Y = 1) = 0{,}25$.
:::

::: attention Erreur fréquente
Diviser par $P(X = 1) = 0{,}40$ au lieu de $P(Y = 1)$ et trouver $0{,}375$ : on divise par la probabilité de l'événement **connu**, ici $(Y = 1)$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Couple de variables indépendantes",
        "partie": _P[4],
        "enonce": r"Soient $X$ et $Y$ deux variables de Bernoulli indépendantes, avec $P(X = 1) = 0{,}3$ et $P(Y = 1) = 0{,}6$. Associer chaque événement à sa probabilité.",
        "gauche": [r"$(X = 1, Y = 1)$", r"$(X = 0, Y = 0)$", r"$(X + Y = 1)$", r"$\big(\max(X, Y) = 1\big)$"],
        "droite": [r"$0{,}18$", r"$0{,}28$", r"$0{,}54$", r"$0{,}72$"],
        "explication": r"""1. **Indépendance** : la loi conjointe est le produit des lois marginales, $P(X = x, Y = y) = P(X = x)\,P(Y = y)$ (figure).
2. **Les cases** : $0{,}3 \times 0{,}6 = 0{,}18$ ; $0{,}7 \times 0{,}4 = 0{,}28$ ; $(X + Y = 1)$ réunit deux cases disjointes : $0{,}3 \times 0{,}4 + 0{,}7 \times 0{,}6 = 0{,}12 + 0{,}42 = 0{,}54$.
3. **Contraire** : $\big(\max(X, Y) = 1\big)$ est le contraire de $(X = 0, Y = 0)$, de probabilité $1 - 0{,}28 = 0{,}72$.

::: resultat
$(X = 1, Y = 1)$ : $0{,}18$ ; $(X = 0, Y = 0)$ : $0{,}28$ ; $(X + Y = 1)$ : $0{,}54$ ; $\big(\max(X, Y) = 1\big)$ : $0{,}72$.
:::

::: attention Erreur fréquente
Additionner $0{,}3 + 0{,}6 = 0{,}9$ pour « au moins un $1$ » : la case $(1, 1)$ serait comptée deux fois ; on passe au contraire.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Familles indépendantes",
        "partie": _P[4],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Si trois événements sont indépendants deux à deux, ils sont mutuellement indépendants.",
            r"Sur $\{1, \dots, 8\}$ muni de la probabilité uniforme, les événements $\{1, 2, 3, 4\}$, $\{1, 2, 5, 6\}$ et $\{1, 3, 5, 7\}$ sont mutuellement indépendants.",
            r"Si $X$ et $Y$ sont indépendantes et de même loi, alors $X = Y$.",
            r"Si $X$ et $Y$ sont indépendantes, alors $X^2$ et $\mathrm{e}^Y$ sont indépendantes.",
            r"Si $X \sim \mathcal{B}\left(3, \frac{1}{4}\right)$ et $Y \sim \mathcal{B}\left(4, \frac{1}{4}\right)$ sont indépendantes, alors $X + Y \sim \mathcal{B}\left(7, \frac{1}{4}\right)$.",
        ],
        "bonnes": [1, 3, 4],
        "explication": r"""1. **Mutuelle indépendance** : il faut la formule produit pour toute sous-famille ; pour les trois parties de $\{1, \dots, 8\}$, de probabilité $\dfrac{1}{2}$ chacune, deux d'entre elles ont toujours $2$ éléments communs ($\dfrac{1}{4} = \dfrac{1}{2} \times \dfrac{1}{2}$) et les trois ont $\{1\}$ en commun ($\dfrac{1}{8} = \left(\dfrac{1}{2}\right)^3$) (figure) ; l'indépendance deux à deux, elle, ne garantit pas la formule pour les trois.
2. **Fonctions et sommes** : $X^2$ ne dépend que de $X$ et $\mathrm{e}^Y$ que de $Y$, elles restent indépendantes ; $X + Y$ compte les succès de $3 + 4 = 7$ épreuves de Bernoulli indépendantes de paramètre $\dfrac{1}{4}$ (lemme des coalitions), donc $X + Y \sim \mathcal{B}\left(7, \frac{1}{4}\right)$.
3. **Même loi n'est pas égalité** : deux variables indépendantes de loi $\mathcal{B}\left(\frac{1}{2}\right)$ sont différentes avec la probabilité $\dfrac{1}{2}$.

::: resultat
Justes : les trois parties de $\{1, \dots, 8\}$ sont mutuellement indépendantes ; $X^2$ et $\mathrm{e}^Y$ sont indépendantes ; $X + Y \sim \mathcal{B}\left(7, \frac{1}{4}\right)$.
:::

::: attention Erreur fréquente
Vérifier seulement les paires : sur $\{1, 2, 3, 4\}$ muni de la probabilité uniforme, $\{1, 2\}$, $\{1, 3\}$ et $\{2, 3\}$ sont indépendants deux à deux, mais leur intersection est vide, de probabilité $0 \ne \dfrac{1}{8}$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : espérance, variance, concentration
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Espérance",
        "partie": _P[5],
        "enonce": r"Une variable aléatoire $X$ prend les valeurs $-1$, $2$ et $5$ avec les probabilités $0{,}5$, $0{,}3$ et $0{,}2$. Que vaut $\mathrm{E}(X)$ ?",
        "choix": [r"$1{,}1$", r"$2$", r"$2{,}1$", r"$6{,}7$"],
        "bonne": 0,
        "explication": r"""1. **Définition** : $\mathrm{E}(X) = \displaystyle\sum_x x\,P(X = x)$, moyenne des valeurs pondérée par leurs probabilités.
2. **Les produits** : $-1 \times 0{,}5 = -0{,}5$ ; $2 \times 0{,}3 = 0{,}6$ ; $5 \times 0{,}2 = 1$ (figure).
3. **Somme** : $\mathrm{E}(X) = -0{,}5 + 0{,}6 + 1 = 1{,}1$.

::: resultat
$\mathrm{E}(X) = 1{,}1$.
:::

::: attention Erreur fréquente
Faire la moyenne simple des valeurs, $\dfrac{-1 + 2 + 5}{3} = 2$ : les valeurs n'ont pas la même probabilité ; oublier le signe de $-1$ donne $2{,}1$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Variance d'une transformation affine",
        "partie": _P[6],
        "enonce": r"Si $\mathrm{V}(X) = 4$, alors $\mathrm{V}(5 - 2X) = 16$.",
        "reponse": True,
        "explication": r"""1. **La formule** : $\mathrm{V}(aX + b) = a^2\,\mathrm{V}(X)$ pour tous réels $a$ et $b$.
2. **Ici** : $a = -2$ et $b = 5$ ; la constante $5$ décale les valeurs sans changer leur dispersion (figure).
3. **Calcul** : $\mathrm{V}(5 - 2X) = (-2)^2 \times 4 = 16$, et $\sigma(5 - 2X) = 2\,\sigma(X) = 4$.

::: resultat
Vrai : $\mathrm{V}(5 - 2X) = 16$.
:::

::: attention Erreur fréquente
Écrire $\mathrm{V}(5 - 2X) = 5 - 2\,\mathrm{V}(X)$ : une variance n'est jamais négative ; le coefficient sort au carré et la constante disparaît.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Formule de transfert",
        "partie": _P[5],
        "enonce": r"Soit $X$ une variable aléatoire de loi uniforme sur $\{0, 1, 2, 3\}$. Calculer $\mathrm{E}\left(2^X\right)$.",
        "nature": "nombre",
        "reponses": ["15/4"],
        "acceptees": ["15/4", "3,75"],
        "refusees": ["15", "3/2", "2,83"],
        "placeholder": "fraction",
        "explication": r"""1. **Formule de transfert** : $\mathrm{E}\left(2^X\right) = \displaystyle\sum_{k=0}^{3} 2^k\,P(X = k)$ ; inutile de chercher la loi de $2^X$.
2. **Les termes** : chaque $P(X = k)$ vaut $\dfrac{1}{4}$, et $2^0 + 2^1 + 2^2 + 2^3 = 1 + 2 + 4 + 8 = 15$ (figure).
3. **Calcul** : $\mathrm{E}\left(2^X\right) = \dfrac{15}{4} = 3{,}75$.

::: resultat
$\mathrm{E}\left(2^X\right) = \dfrac{15}{4}$.
:::

::: attention Erreur fréquente
Calculer $2^{\mathrm{E}(X)} = 2^{1{,}5} \approx 2{,}83$ : en général, $\mathrm{E}\big(f(X)\big) \ne f\big(\mathrm{E}(X)\big)$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Variance et écart type",
        "partie": _P[6],
        "enonce": r"La variable $X$ prend les valeurs $0$, $2$ et $5$ avec les probabilités $\dfrac{1}{2}$, $\dfrac{1}{4}$ et $\dfrac{1}{4}$. Remettre dans l'ordre les étapes du calcul de son écart type.",
        "etapes": [
            r"Calculer l'espérance : $\mathrm{E}(X) = 0 \times \dfrac{1}{2} + 2 \times \dfrac{1}{4} + 5 \times \dfrac{1}{4} = \dfrac{7}{4}.$",
            r"Écrire les écarts à l'espérance : $-\dfrac{7}{4}$, $\dfrac{1}{4}$ et $\dfrac{13}{4}.$",
            r"Faire la moyenne pondérée de leurs carrés : $\mathrm{V}(X) = \dfrac{49}{32} + \dfrac{1}{64} + \dfrac{169}{64} = \dfrac{67}{16}.$",
            r"Prendre la racine carrée : $\sigma(X) = \dfrac{\sqrt{67}}{4}.$",
        ],
        "explication": r"""1. **L'espérance d'abord** : les écarts se mesurent à partir de $\mathrm{E}(X) = \dfrac{7}{4}$, qu'il faut donc calculer en premier.
2. **La variance** : $\mathrm{V}(X) = \mathrm{E}\Big(\big(X - \mathrm{E}(X)\big)^2\Big)$, moyenne pondérée des carrés des écarts, vaut $\dfrac{67}{16}$ (figure) ; la formule de König-Huygens le confirme : $\dfrac{29}{4} - \dfrac{49}{16} = \dfrac{67}{16}$.
3. **L'écart type** : $\sigma(X) = \sqrt{\mathrm{V}(X)} = \dfrac{\sqrt{67}}{4} \approx 2{,}05$.

::: resultat
Espérance, écarts, moyenne pondérée des carrés des écarts, racine carrée : $\sigma(X) = \dfrac{\sqrt{67}}{4}$.
:::

::: attention Erreur fréquente
Oublier les carrés : la moyenne pondérée des écarts eux-mêmes vaut toujours $0$, les écarts positifs compensant les négatifs.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Inégalités de concentration",
        "partie": _P[7],
        "enonce": r"Soit $X$ une variable aléatoire à valeurs positives, d'espérance $10$ et de variance $4$. Cocher les affirmations vraies pour toute variable de ce type.",
        "choix": [
            r"$P(|X - 10| \lt 5) \le \dfrac{4}{25}$",
            r"$P(X \ge 40) \le \dfrac{1}{4}$",
            r"$P(|X - 10| \ge 5) \le \dfrac{4}{25}$",
            r"$P(|X - 10| \ge 2) \le \dfrac{1}{2}$",
            r"$P(6 \lt X \lt 14) \ge \dfrac{3}{4}$",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Markov** : $X$ est positive, donc $P(X \ge 40) \le \dfrac{\mathrm{E}(X)}{40} = \dfrac{10}{40} = \dfrac{1}{4}$.
2. **Bienaymé-Tchebychev** : $P(|X - 10| \ge \varepsilon) \le \dfrac{4}{\varepsilon^2}$ ; pour $\varepsilon = 5$, la borne vaut $\dfrac{4}{25}$ ; pour $\varepsilon = 4$, $P(|X - 10| \ge 4) \le \dfrac{1}{4}$, donc $P(6 \lt X \lt 14) \ge \dfrac{3}{4}$ (figure).
3. **Les fausses** : la variable qui vaut $8$ ou $12$ avec la probabilité $\dfrac{1}{2}$ chacune est positive, d'espérance $10$ et de variance $4$ ; pour elle, $P(|X - 10| \lt 5) = 1$ et $P(|X - 10| \ge 2) = 1$.

::: resultat
Justes : $P(X \ge 40) \le \dfrac{1}{4}$, $P(|X - 10| \ge 5) \le \dfrac{4}{25}$ et $P(6 \lt X \lt 14) \ge \dfrac{3}{4}$.
:::

::: attention Erreur fréquente
Retourner l'inégalité : Bienaymé-Tchebychev **majore** la probabilité d'un grand écart $|X - 10| \ge \varepsilon$ ; elle **minore** donc celle d'un petit écart.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Modèle, probabilités et conditionnement",
        "intro": "Événements et variables aléatoires, distribution de probabilités, règles de calcul, probabilités composées, formule des probabilités totales et formule de Bayes.",
        "duree": 9,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Lois, couples et indépendance",
        "intro": "Loi binomiale, loi conjointe et loi conditionnelle, incompatibilité et indépendance, couples de variables indépendantes, familles mutuellement indépendantes.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Espérance, variance et concentration",
        "intro": "Espérance, formule de transfert, variance d'une transformation affine, écart type, inégalités de Markov et de Bienaymé-Tchebychev.",
        "duree": 9,
        "parties": _P[5:8],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
