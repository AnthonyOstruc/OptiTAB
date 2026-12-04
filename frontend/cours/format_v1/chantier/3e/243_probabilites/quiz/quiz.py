# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Probabilités » (3e, notion 243).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les quatre sections du cours ; quiz _P[0:1] (vocabulaire), _P[1:2] (calculer une probabilité),
_P[2:4] (deux épreuves, fréquence et probabilité).
Données différentes du cours, des exercices et de la fiche : dé à 8 faces ; 16 jetons (nombres premiers) ; dix cartes
de 11 à 20 ; dé à 10 faces de 0 à 9 ; sac de 5 boules jaunes et 7 noires ; 25 élèves dont 4 gauchers ; 30 jetons
(multiples de 7) ; 40 bonbons (14 fraise, 18 citron, 8 menthe) ; pièce et dé à 4 faces ; 50 lancers dont 14 six ;
5 jetons bleus et 2 jaunes sans remise ; écart d'un dé à 6 faces et d'un dé à 4 faces ; punaise lancée 1 000 fois.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_243", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 243,
    "titre": "Probabilités",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : vocabulaire
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Reconnaître une expérience aléatoire",
        "partie": _P[0],
        "enonce": r"Laquelle de ces expériences est une expérience aléatoire ?",
        "choix": [
            r"Tirer une carte au hasard dans un paquet bien mélangé.",
            r"Mesurer la longueur d'une table.",
            r"Calculer le produit $7 \times 8$.",
            r"Lire l'heure sur une horloge.",
        ],
        "bonne": 0,
        "explication": r"""1. **La définition** : une expérience est aléatoire si l'on connaît tous les résultats possibles sans pouvoir prévoir celui qui sortira (figure).
2. **Le tirage d'une carte** : on connaît toutes les cartes du paquet, mais on ne sait pas laquelle on tirera : c'est aléatoire.
3. **Les trois autres** : la longueur de la table, le produit $7 \times 8 = 56$ et l'heure affichée sont connus d'avance : aucun hasard.

::: resultat
Tirer une carte au hasard dans un paquet bien mélangé est une expérience aléatoire.
:::

::: attention Erreur fréquente
Penser qu'une expérience est aléatoire dès qu'on ne connaît pas encore le résultat : le résultat d'un calcul est inconnu avant de le faire, mais il est fixé d'avance.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Des événements incompatibles",
        "partie": _P[0],
        "enonce": r"On lance un dé équilibré à $8$ faces numérotées de $1$ à $8$. Affirmation : « Les événements « obtenir un multiple de $4$ » et « obtenir un nombre impair » sont incompatibles. »",
        "reponse": True,
        "explication": r"""1. **Lister les issues de chaque événement** : multiples de $4$ : $4$ et $8$ ; nombres impairs : $1$, $3$, $5$ et $7$ (figure).
2. **Chercher une issue commune** : $4$ et $8$ sont pairs, aucune issue n'est dans les deux listes.
3. **Conclure** : les deux événements ne peuvent pas se réaliser en même temps ; ils sont incompatibles, l'affirmation est vraie.

::: resultat
Vrai : aucune issue commune, les deux événements sont incompatibles.
:::

::: attention Erreur fréquente
Conclure qu'ils sont contraires : les issues $2$ et $6$ ne réalisent ni l'un ni l'autre.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Les issues de l'événement contraire",
        "partie": _P[0],
        "enonce": r"Une urne contient $16$ jetons numérotés de $1$ à $16$. Combien d'issues réalisent l'événement contraire de « obtenir un nombre premier » ?",
        "nature": "nombre",
        "reponses": ["10"],
        "acceptees": ["10"],
        "refusees": ["6", "16", "9"],
        "unite": "issues",
        "placeholder": "nombre d'issues",
        "explication": r"""1. **Les issues favorables à l'événement** : les nombres premiers jusqu'à $16$ sont $2$, $3$, $5$, $7$, $11$ et $13$, soit $6$ issues (figure).
2. **L'événement contraire** : il regroupe toutes les autres issues : $16 - 6 = 10$.
3. **Les lister** : $1$, $4$, $6$, $8$, $9$, $10$, $12$, $14$, $15$, $16$ ; $1$ en fait partie, car $1$ n'est pas un nombre premier.

::: resultat
$10$ issues réalisent l'événement contraire.
:::

::: attention Erreur fréquente
Compter $1$ parmi les nombres premiers ($9$ issues seulement) : un nombre premier a exactement deux diviseurs, $1$ n'en a qu'un.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Contraires, incompatibles ou non",
        "partie": _P[0],
        "enonce": r"On tire au hasard une carte parmi dix cartes numérotées de $11$ à $20$ (figure). Associer chaque couple d'événements, ou l'événement seul, à ce qu'il est.",
        "figure": "a4_enonce",
        "gauche": [
            r"« obtenir au plus $14$ » et « obtenir au moins $15$ »",
            r"« obtenir $17$ » et « obtenir un nombre pair »",
            r"« obtenir un multiple de $5$ » et « obtenir un nombre pair »",
            r"« obtenir un nombre à un seul chiffre »",
        ],
        "droite": [r"contraires", r"incompatibles, mais pas contraires", r"pas incompatibles", r"impossible"],
        "explication": r"""1. **Contraires** : « au plus $14$ » regroupe $11$ à $14$, « au moins $15$ » regroupe $15$ à $20$ : aucune issue commune et, à eux deux, toutes les issues (figure).
2. **Incompatibles** : $17$ est impair, donc « obtenir $17$ » et « pair » n'ont aucune issue commune ; mais $12$, par exemple, ne réalise aucun des deux : ils ne sont pas contraires. En revanche, « multiple de $5$ » ($15$ et $20$) et « pair » ont l'issue $20$ en commun : ils ne sont pas incompatibles.
3. **Impossible** : toutes les cartes portent un nombre à deux chiffres ; aucune issue ne réalise l'événement.

::: resultat
Au plus $14$ / au moins $15$ : contraires ; $17$ / pair : incompatibles, mais pas contraires ; multiple de $5$ / pair : pas incompatibles ; un seul chiffre : impossible.
:::

::: attention Erreur fréquente
Juger sans lister les issues : on écrit les issues de chaque événement, puis on cherche les issues communes et les issues oubliées.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le dé à dix faces",
        "partie": _P[0],
        "enonce": r"On lance un dé à $10$ faces numérotées de $0$ à $9$. On note $A$ : « obtenir un nombre premier », $B$ : « obtenir un multiple de $3$ » et $C$ : « obtenir un nombre supérieur ou égal à $8$ ». Cocher les affirmations vraies.",
        "choix": [
            r"$A$ et $C$ sont incompatibles.",
            r"$A$ et $B$ sont incompatibles.",
            r"Le contraire de $C$ est « obtenir un nombre inférieur ou égal à $7$ ».",
            r"$B$ est réalisé par $3$ issues.",
            r"L'issue $9$ réalise à la fois $B$ et $C$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Lister les issues** : $A$ : $2$, $3$, $5$, $7$ ; $B$ : $0$, $3$, $6$, $9$ ($0 = 3 \times 0$ est un multiple de $3$) ; $C$ : $8$, $9$ (figure).
2. **Comparer** : $A$ et $C$ n'ont aucune issue commune (vrai) ; $A$ et $B$ ont l'issue $3$ en commun (faux) ; $9$ est dans $B$ et dans $C$ (vrai).
3. **Contraire et comptage** : non $C$ regroupe $0$ à $7$, c'est « obtenir au plus $7$ » (vrai) ; $B$ est réalisé par $4$ issues, pas $3$ (faux).

::: resultat
Vraies : $A$ et $C$ sont incompatibles ; le contraire de $C$ est « obtenir un nombre inférieur ou égal à $7$ » ; l'issue $9$ réalise $B$ et $C$.
:::

::: attention Erreur fréquente
Oublier l'issue $0$ : $0$ est un multiple de tous les nombres, car $0 = 3 \times 0$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : calculer une probabilité
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une boule jaune",
        "partie": _P[1],
        "enonce": r"Un sac contient $5$ boules jaunes et $7$ boules noires, indiscernables au toucher (figure). On tire une boule au hasard. Quelle est la probabilité qu'elle soit jaune ?",
        "figure": "b1_enonce",
        "choix": [r"$\dfrac{5}{12}$", r"$\dfrac{1}{2}$", r"$\dfrac{5}{7}$", r"$\dfrac{7}{12}$"],
        "bonne": 0,
        "explication": r"""1. **Équiprobabilité** : les $5 + 7 = 12$ boules sont indiscernables, chacune a la même chance d'être tirée (figure).
2. **Compter** : $5$ boules jaunes sur $12$ boules.
3. **Calculer** : $P(\text{jaune}) = \dfrac{5}{12}$ ; $\dfrac{7}{12}$ est la probabilité de tirer une noire.

::: resultat
$P(\text{jaune}) = \dfrac{5}{12}$.
:::

::: attention Erreur fréquente
Diviser par le nombre de boules noires ($\dfrac{5}{7}$) ou par le nombre de couleurs ($\dfrac{1}{2}$) : on divise par le nombre **total** de boules.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "L'événement contraire",
        "partie": _P[1],
        "enonce": r"Affirmation : « Si $P(A) = 0{,}27$, alors $P(\text{non } A) = 0{,}73$. »",
        "reponse": True,
        "explication": r"""1. **La propriété** : $P(\text{non } A) = 1 - P(A)$ (figure).
2. **Calculer** : $1 - 0{,}27 = 0{,}73$.
3. **Contrôler** : $0{,}27 + 0{,}73 = 1$ ; un événement et son contraire se partagent toutes les issues. L'affirmation est vraie.

::: resultat
Vrai : $P(\text{non } A) = 1 - 0{,}27 = 0{,}73$.
:::

::: attention Erreur fréquente
Calculer $1 - 0{,}27 = 0{,}83$ en soustrayant mal les centièmes : on contrôle toujours que la somme fait $1$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un élève qui n'est pas gaucher",
        "partie": _P[1],
        "enonce": r"Dans une classe de $25$ élèves, $4$ sont gauchers. On choisit un élève au hasard. Quelle est la probabilité qu'il ne soit **pas** gaucher ?",
        "nature": "nombre",
        "reponses": ["0,84"],
        "acceptees": ["0,84", "21/25", "1-4/25"],
        "refusees": ["0,16", "21", "4/25"],
        "placeholder": "fraction ou décimal",
        "explication": r"""1. **Équiprobabilité** : on choisit au hasard, chacun des $25$ élèves a la même chance (figure).
2. **Le contraire** : $P(\text{gaucher}) = \dfrac{4}{25}$, donc $P(\text{non gaucher}) = 1 - \dfrac{4}{25} = \dfrac{21}{25}$.
3. **En décimal** : $\dfrac{21}{25} = \dfrac{84}{100} = 0{,}84$ ; on retrouve $25 - 4 = 21$ élèves non gauchers.

::: resultat
$P(\text{non gaucher}) = \dfrac{21}{25} = 0{,}84$.
:::

::: attention Erreur fréquente
Donner $\dfrac{4}{25} = 0{,}16$, la probabilité d'être gaucher : on lit bien la question, « **pas** gaucher ».
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "La méthode de calcul",
        "partie": _P[1],
        "enonce": r"Une boîte contient $30$ jetons numérotés de $1$ à $30$, indiscernables au toucher. Ranger dans l'ordre les étapes du calcul de la probabilité de tirer un multiple de $7$.",
        "etapes": [
            r"Les jetons sont indiscernables : les $30$ issues sont équiprobables.",
            r"On compte les issues favorables : $7$, $14$, $21$ et $28$, soit $4$.",
            r"On écrit le quotient : $P = \dfrac{4}{30}$.",
            r"On simplifie : $P = \dfrac{2}{15}$.",
            r"On contrôle : $\dfrac{2}{15}$ est bien compris entre $0$ et $1$.",
        ],
        "explication": r"""1. **Justifier** : sans équiprobabilité, on ne peut pas utiliser le quotient ; ici les $30$ jetons sont indiscernables (figure).
2. **Compter puis diviser** : $4$ multiples de $7$ entre $1$ et $30$ ($7 \times 5 = 35$ dépasse $30$), d'où $\dfrac{4}{30}$.
3. **Simplifier et contrôler** : $\dfrac{4}{30} = \dfrac{2}{15}$, un nombre entre $0$ et $1$.

::: resultat
Équiprobabilité → $4$ issues favorables → $\dfrac{4}{30}$ → $\dfrac{2}{15}$ → contrôle.
:::

::: attention Erreur fréquente
Écrire le quotient à l'envers ($\dfrac{30}{4}$) : une probabilité n'est jamais supérieure à $1$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le sachet de bonbons",
        "partie": _P[1],
        "enonce": r"Un sachet contient $40$ bonbons de même forme : $14$ à la fraise, $18$ au citron et $8$ à la menthe. On en prend un au hasard. Cocher les affirmations vraies.",
        "choix": [
            r"$P(\text{fraise}) = 0{,}35$.",
            r"$P(\text{fraise}) = \dfrac{1}{3}$, car il y a trois parfums.",
            r"$P(\text{citron ou menthe}) = 0{,}65$.",
            r"$P(\text{non citron}) = 0{,}55$.",
            r"$P(\text{menthe}) = 0{,}08$.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Les probabilités des parfums** : fraise $\dfrac{14}{40} = 0{,}35$ (vrai) ; citron $\dfrac{18}{40} = 0{,}45$ ; menthe $\dfrac{8}{40} = 0{,}2$, et non $0{,}08$ (faux) ; ce sont les bonbons qui sont équiprobables, pas les parfums (faux pour $\dfrac{1}{3}$) (figure).
2. **Citron ou menthe** : ces événements sont incompatibles, on additionne : $0{,}45 + 0{,}2 = 0{,}65$ (vrai).
3. **Non citron** : $1 - 0{,}45 = 0{,}55$ (vrai) ; on retrouve $14 + 8 = 22$ bonbons sur $40$.

::: resultat
Vraies : $P(\text{fraise}) = 0{,}35$ ; $P(\text{citron ou menthe}) = 0{,}65$ ; $P(\text{non citron}) = 0{,}55$.
:::

::: attention Erreur fréquente
Écrire l'effectif comme une probabilité ($8$ bonbons $\to 0{,}08$) : il faut diviser par le nombre total de bonbons, $40$.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : deux épreuves, fréquence
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Compter les issues de deux épreuves",
        "partie": _P[2],
        "enonce": r"On lance une pièce (pile $P$ ou face $F$), puis un dé équilibré à $4$ faces numérotées de $1$ à $4$. Combien l'expérience a-t-elle d'issues ?",
        "choix": [r"$8$", r"$6$", r"$4$", r"$16$"],
        "bonne": 0,
        "explication": r"""1. **Un arbre** : $2$ branches pour la pièce, puis $4$ branches pour le dé au bout de chacune (figure).
2. **Compter les chemins** : $2 \times 4 = 8$ issues : $P1$, $P2$, $P3$, $P4$, $F1$, $F2$, $F3$, $F4$.
3. **Écarter les autres nombres** : $2 + 4 = 6$ oublie de combiner les épreuves ; $4 \times 4 = 16$ traite la pièce comme un second dé.

::: resultat
L'expérience a $8$ issues.
:::

::: attention Erreur fréquente
Additionner les issues des deux épreuves : chaque résultat de la pièce se combine avec chaque résultat du dé, on **multiplie**.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Peu de lancers",
        "partie": _P[3],
        "enonce": r"Malo lance $50$ fois un dé à six faces et obtient $14$ fois le $6$. Affirmation : « La fréquence du $6$ est $0{,}28$ ; comme elle est loin de $\dfrac{1}{6}$, le dé est forcément truqué. »",
        "reponse": False,
        "explication": r"""1. **La fréquence** : $\dfrac{14}{50} = 0{,}28$, ce calcul est juste (figure).
2. **La probabilité** : pour un dé équilibré, $P(6) = \dfrac{1}{6} \approx 0{,}17$.
3. **Conclure** : $50$ lancers, c'est peu ; la fréquence varie beaucoup d'une série à l'autre. Cet écart ne prouve pas que le dé est truqué : l'affirmation est fausse.

::: resultat
Faux : sur $50$ lancers, la fréquence peut s'écarter de $\dfrac{1}{6}$ sans que le dé soit truqué.
:::

::: attention Erreur fréquente
Confondre fréquence et probabilité : c'est sur un **très grand** nombre de lancers que la fréquence se stabilise autour de la probabilité.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Deux tirages sans remise",
        "partie": _P[2],
        "enonce": r"Une boîte contient $5$ jetons bleus et $2$ jetons jaunes (figure). On tire un jeton, on ne le remet **pas**, puis on tire un second jeton. Quelle est la probabilité de tirer deux jetons bleus ? Donner une fraction irréductible.",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["10/21"],
        "acceptees": ["10/21", "20/42", "5/7*4/6"],
        "refusees": ["25/49", "5/7", "2/3"],
        "placeholder": "fraction",
        "explication": r"""1. **Premier tirage** : $5$ bleus sur $7$ jetons, $P(B) = \dfrac{5}{7}$ (figure).
2. **Second tirage, après un bleu** : il reste $4$ bleus sur $6$ jetons, $\dfrac{4}{6}$.
3. **Le chemin $BB$** : $\dfrac{5}{7} \times \dfrac{4}{6} = \dfrac{20}{42} = \dfrac{10}{21}$.

::: resultat
$P(BB) = \dfrac{10}{21}$.
:::

::: attention Erreur fréquente
Garder la même boîte au second tirage ($\dfrac{5}{7} \times \dfrac{5}{7} = \dfrac{25}{49}$) : sans remise, le jeton tiré n'est plus dans la boîte.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "L'écart de deux dés",
        "partie": _P[2],
        "enonce": r"On lance un dé équilibré à $6$ faces et un dé équilibré à $4$ faces (numérotées de $1$ à $4$), puis on calcule l'écart entre les deux nombres (le plus grand moins le plus petit). Ranger dans l'ordre les étapes du calcul de la probabilité que l'écart vaille $1$.",
        "etapes": [
            r"Construire un tableau à double entrée de $6 \times 4 = 24$ cases équiprobables.",
            r"Écrire dans chaque case l'écart entre les deux nombres.",
            r"Compter les cases où l'écart vaut $1$ : il y en a $7$.",
            r"Conclure : $P(\text{écart } 1) = \dfrac{7}{24}$.",
        ],
        "explication": r"""1. **Le tableau** : $6$ lignes (dé à $6$ faces) et $4$ colonnes (dé à $4$ faces), soit $24$ cases équiprobables (figure).
2. **Les écarts** : on calcule le plus grand moins le plus petit dans chaque case ; l'écart vaut $1$ pour $(1\ ;\ 2)$, $(2\ ;\ 1)$, $(2\ ;\ 3)$, $(3\ ;\ 2)$, $(3\ ;\ 4)$, $(4\ ;\ 3)$ et $(5\ ;\ 4)$.
3. **Le quotient** : $7$ cases sur $24$, d'où $\dfrac{7}{24}$, déjà irréductible.

::: resultat
Tableau de $24$ cases → écarts → $7$ cases favorables → $\dfrac{7}{24}$.
:::

::: attention Erreur fréquente
Compter les écarts possibles ($0$, $1$, $2$, $3$, $4$, $5$) comme équiprobables : ce sont les **cases** du tableau qui sont équiprobables.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Estimer une probabilité",
        "partie": _P[3],
        "enonce": r"On lance $1\,000$ fois une punaise : elle retombe $620$ fois « pointe en haut ». Cocher les affirmations vraies.",
        "choix": [
            r"La fréquence de « pointe en haut » est $0{,}62$.",
            r"La probabilité de « pointe en haut » vaut exactement $0{,}62$.",
            r"On peut estimer la probabilité de « pointe en haut » à environ $0{,}6$.",
            r"Sur $1\,000$ nouveaux lancers, on obtiendra exactement $620$ fois « pointe en haut ».",
            r"La fréquence de « pointe en bas » est $0{,}38$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Les fréquences** : $\dfrac{620}{1\,000} = 0{,}62$ (vrai) et $\dfrac{380}{1\,000} = 0{,}38$ (vrai) ; leur somme vaut $1$ (figure).
2. **Estimer** : une punaise n'a pas d'issues équiprobables ; sur un grand nombre de lancers, la fréquence donne une estimation de la probabilité, environ $0{,}6$ (vrai), pas sa valeur exacte (faux).
3. **Une nouvelle série** : la fréquence varie d'une série à l'autre ; on obtiendra un nombre proche de $620$, pas forcément $620$ (faux).

::: resultat
Vraies : la fréquence de « pointe en haut » est $0{,}62$ ; on peut estimer sa probabilité à environ $0{,}6$ ; la fréquence de « pointe en bas » est $0{,}38$.
:::

::: attention Erreur fréquente
Prendre une fréquence observée pour la probabilité exacte : elle n'en est qu'une estimation, d'autant meilleure que le nombre d'essais est grand.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Le vocabulaire des probabilités",
        "intro": "Reconnaître une expérience aléatoire, lister les issues d'un événement, repérer contraires et incompatibles.",
        "duree": 7,
        "parties": _P[0:1],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Calculer une probabilité",
        "intro": "Utiliser l'équiprobabilité, l'événement contraire et les événements incompatibles.",
        "duree": 8,
        "parties": _P[1:2],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Deux épreuves, fréquence et probabilité",
        "intro": "Organiser deux épreuves dans un arbre ou un tableau, et relier fréquence observée et probabilité.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
