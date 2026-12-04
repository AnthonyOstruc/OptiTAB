# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Entiers et décimaux » (6e, notion 129).

Format : format_v1/QUIZ.md ; de la 6e au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours (consignes
des 03 et 04/12), puis l'épreuve de synthèse (exercice.py).
Figures : figures/figures.py (tableaux de numération des entiers et des décimaux, chiffre des… et nombre de…,
bande et carré partagés, rangs reliés par « × 10 », carré des centièmes, tableau des masses).
Vérifications : verif_quiz.py (nombres écrits en lettres par un programme qui suit les règles du cours, rangs et
nombres de…, fractions exactes, conversions de masses, longueurs et contenances).
Parties = sections I à VI du cours (cours_132.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_129", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 129,
    "titre": "Entiers et décimaux",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : grands nombres, chiffre et nombre de, fractions décimales
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Écrire un grand nombre en chiffres",
        "partie": _P[0],
        "enonce": r"Comment s'écrit en chiffres « trois milliards cinquante millions huit-mille-vingt » ?",
        "choix": [r"$3\,050\,008\,020$", r"$3\,050\,080\,020$", r"$3\,500\,008\,020$", r"$350\,008\,020$"],
        "bonne": 0,
        "explication": r"""1. **Repérer les classes nommées** : trois milliards, cinquante millions, huit-mille, vingt unités.
2. **Écrire chaque classe sur trois chiffres** (sauf la première) : $3$ | $050$ | $008$ | $020$ (figure).
3. **Assembler sans rien oublier** : $3\,050\,008\,020$ ; aucune classe n'est absente ici, mais les zéros à l'intérieur des classes sont indispensables.

::: resultat
« trois milliards cinquante millions huit-mille-vingt » $= 3\,050\,008\,020$.
:::

::: attention Erreur fréquente
Écrire $080$ pour « huit-mille » : la classe des mille contient $8$ mille, donc $008$ ; $080$ voudrait dire quatre-vingt-mille.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Chiffre des millions ou nombre de millions",
        "partie": _P[1],
        "enonce": r"Dans $8\,306\,452\,197$, le nombre de millions est $6$.",
        "reponse": False,
        "explication": r"""1. **Le chiffre des millions** : c'est le chiffre au rang des millions, ici $6$ (figure).
2. **Le nombre de millions** se lit avec tous les chiffres jusqu'à ce rang : $8\,306$.
3. **Contrôle** : $8$ milliards font déjà $8\,000$ millions ; avec les $306$ millions, cela fait $8\,306$ millions.

::: resultat
Faux : le nombre de millions est $8\,306$ ; c'est le **chiffre** des millions qui vaut $6$.
:::

::: attention Erreur fréquente
Confondre « chiffre des millions » (un seul chiffre) et « nombre de millions » (tous les chiffres jusqu'au rang des millions).
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le nombre de centaines",
        "partie": _P[1],
        "enonce": r"Combien y a-t-il de centaines dans $5\,280\,314$ ? Donner le nombre de centaines.",
        "nature": "nombre",
        "reponses": ["52 803"],
        "acceptees": ["52803", "52 803"],
        "refusees": ["3", "5280", "528031", "314"],
        "placeholder": "nombre entier",
        "explication": r"""1. **Repérer le rang des centaines** : dans la classe des unités $314$, le chiffre des centaines est $3$ (figure).
2. **Lire tous les chiffres jusqu'à ce rang** : $5\,280\,3$, c'est-à-dire $52\,803$.
3. **Contrôle** : $52\,803 \times 100 = 5\,280\,300$, et il reste $14$, moins d'une centaine.

::: resultat
Il y a $52\,803$ centaines dans $5\,280\,314$.
:::

::: attention Erreur fréquente
Répondre $3$ : c'est le **chiffre** des centaines ; le **nombre** de centaines compte aussi celles contenues dans les milliers et les millions.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Fractions décimales",
        "partie": _P[2],
        "enonce": r"Associer chaque quantité à la fraction décimale qui lui est égale.",
        "gauche": [r"$2$ dixièmes", r"$2$ centièmes", r"$2$ millièmes", r"$12$ millièmes"],
        "droite": [r"$\dfrac{2}{10}$", r"$\dfrac{2}{100}$", r"$\dfrac{2}{1\,000}$", r"$\dfrac{12}{1\,000}$"],
        "explication": r"""1. **Le mot donne le dénominateur** : dixièmes, sur $10$ ; centièmes, sur $100$ ; millièmes, sur $1\,000$.
2. **Le nombre devant donne le numérateur** : $2$ dixièmes $= \dfrac{2}{10}$, $2$ centièmes $= \dfrac{2}{100}$, $2$ millièmes $= \dfrac{2}{1\,000}$, $12$ millièmes $= \dfrac{12}{1\,000}$.
3. **Sur les dessins** : $2$ parts d'une bande partagée en $10$, et $2$ cases d'un carré partagé en $100$ (figure).

::: resultat
$2$ dixièmes : $\dfrac{2}{10}$ ; $2$ centièmes : $\dfrac{2}{100}$ ; $2$ millièmes : $\dfrac{2}{1\,000}$ ; $12$ millièmes : $\dfrac{12}{1\,000}$.
:::

::: attention Erreur fréquente
Associer « $12$ millièmes » à $\dfrac{12}{100}$ : le dénominateur vient du mot « millièmes », c'est $1\,000$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Liens entre les rangs",
        "partie": _P[2],
        "enonce": r"Cocher les affirmations justes.",
        "choix": [
            r"Un dixième vaut $100$ millièmes.",
            r"Un centième vaut $10$ dixièmes.",
            r"Une unité vaut $1\,000$ millièmes.",
            r"$\dfrac{50}{1\,000}$ est égal à $\dfrac{5}{100}$.",
            r"Un millième est plus grand qu'un centième.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Chaque rang vaut dix fois le rang de droite** : $1$ unité $= 10$ dixièmes ; $1$ dixième $= 10$ centièmes ; $1$ centième $= 10$ millièmes (figure).
2. **En enchaînant** : $1$ dixième $= 10 \times 10 = 100$ millièmes ; $1$ unité $= 10 \times 10 \times 10 = 1\,000$ millièmes ; $50$ millièmes $= 5 \times 10$ millièmes $= 5$ centièmes.
3. **Les affirmations fausses** : un centième est **dix fois plus petit** qu'un dixième, il n'en vaut pas $10$ ; un millième est dix fois plus petit qu'un centième.

::: resultat
Justes : un dixième vaut $100$ millièmes ; une unité vaut $1\,000$ millièmes ; $\dfrac{50}{1\,000} = \dfrac{5}{100}$.
:::

::: attention Erreur fréquente
Croire que « millième » est plus grand que « centième » parce que $1\,000$ est plus grand que $100$ : plus on partage l'unité, plus chaque part est petite.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : décimaux, changements d'écriture, mesures
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Valeur d'un chiffre",
        "partie": _P[3],
        "enonce": r"Dans $47{,}126$, que vaut le chiffre $2$ ?",
        "choix": [
            r"$2$ centièmes, soit $0{,}02$",
            r"$2$ dixièmes, soit $0{,}2$",
            r"$2$ millièmes, soit $0{,}002$",
            r"$2$ dizaines, soit $20$",
        ],
        "bonne": 0,
        "explication": r"""1. **Partie entière et partie décimale** : la virgule sépare $47$ et $126$ (figure).
2. **Les rangs après la virgule** : $1$ aux dixièmes, $2$ aux centièmes, $6$ aux millièmes.
3. **La valeur du $2$** : $2$ centièmes, c'est-à-dire $\dfrac{2}{100} = 0{,}02$.

::: resultat
Le chiffre $2$ de $47{,}126$ vaut $2$ centièmes, soit $0{,}02$.
:::

::: attention Erreur fréquente
Compter les rangs à partir de la gauche du nombre : après la virgule, on part de la virgule ; le premier rang est celui des dixièmes.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Pourcentage et décimal",
        "partie": _P[3],
        "enonce": r"$9\,\%$ est égal à $0{,}9$.",
        "reponse": False,
        "explication": r"""1. **Un pourcentage est une fraction sur $100$** : $9\,\% = \dfrac{9}{100}$.
2. **En écriture à virgule** : $\dfrac{9}{100}$ s'écrit avec le $9$ aux centièmes, $0{,}09$ (figure).
3. **Comparer** : $0{,}9 = \dfrac{9}{10} = \dfrac{90}{100}$, c'est $90\,\%$, dix fois plus.

::: resultat
Faux : $9\,\% = \dfrac{9}{100} = 0{,}09$.
:::

::: attention Erreur fréquente
Écrire le $9$ juste après la virgule : $0{,}9$ compte des dixièmes ; neuf centièmes s'écrivent $0{,}09$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Fraction décimale vers écriture à virgule",
        "partie": _P[4],
        "enonce": r"Écrire $\dfrac{3\,056}{100}$ sous la forme d'un nombre à virgule.",
        "nature": "nombre",
        "reponses": ["30,56"],
        "acceptees": ["30,56", "30.56"],
        "refusees": ["3,056", "305,6", "30,056", "3056"],
        "placeholder": "nombre à virgule",
        "explication": r"""1. **Le dénominateur $100$** : le dernier chiffre, $6$, doit se trouver au rang des centièmes.
2. **Placer les chiffres** dans le tableau, en partant du $6$ aux centièmes : $5$ aux dixièmes, $0$ aux unités, $3$ aux dizaines (figure).
3. **Lire** : $\dfrac{3\,056}{100} = 30{,}56$ ; contrôle : $30{,}56 = 30 + \dfrac{56}{100} = \dfrac{3\,000}{100} + \dfrac{56}{100}$.

::: resultat
$\dfrac{3\,056}{100} = 30{,}56$.
:::

::: attention Erreur fréquente
Écrire $3{,}056$ : avec trois chiffres après la virgule, on aurait des millièmes, donc $\dfrac{3\,056}{1\,000}$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Écriture à virgule vers nombre mixte",
        "partie": _P[4],
        "enonce": r"Remettre dans l'ordre les étapes pour écrire $12{,}305$ sous la forme d'un entier plus une fraction décimale plus petite que $1$.",
        "etapes": [
            r"Le dernier chiffre, $5$, est au rang des millièmes : le dénominateur est $1\,000.$",
            r"Écrire la fraction décimale : $12{,}305 = \dfrac{12\,305}{1\,000}.$",
            r"Séparer les milliers de millièmes : $\dfrac{12\,305}{1\,000} = \dfrac{12\,000}{1\,000} + \dfrac{305}{1\,000}.$",
            r"Conclure : $12{,}305 = 12 + \dfrac{305}{1\,000}.$",
        ],
        "explication": r"""1. **Trouver le dénominateur** : trois chiffres après la virgule, donc des millièmes, $1\,000$ (figure).
2. **Écrire toute la partie à virgule en millièmes** : $12{,}305 = \dfrac{12\,305}{1\,000}$.
3. **Séparer la partie entière** : $\dfrac{12\,000}{1\,000} = 12$, il reste $\dfrac{305}{1\,000}$, plus petit que $1$.

::: resultat
$12{,}305 = \dfrac{12\,305}{1\,000} = 12 + \dfrac{305}{1\,000}$.
:::

::: attention Erreur fréquente
Écrire $12 + \dfrac{305}{100}$ : le dénominateur dépend du rang du dernier chiffre ($5$ aux millièmes), pas du nombre de chiffres de la partie entière.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Décimaux et mesures",
        "partie": _P[5],
        "enonce": r"Cocher les égalités justes.",
        "choix": [
            r"$3$ kg $45$ g $= 3{,}045$ kg",
            r"$3$ kg $45$ g $= 3{,}45$ kg",
            r"$85$ cm $= 0{,}85$ m",
            r"$2{,}3$ L $= 2$ L $30$ mL",
            r"$6$ mL $= 0{,}006$ L",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Les masses** : $1$ kg $= 1\,000$ g, donc $45$ g $= \dfrac{45}{1\,000}$ kg $= 0{,}045$ kg et $3$ kg $45$ g $= 3{,}045$ kg ; $3{,}45$ kg vaut $3$ kg $450$ g (figure).
2. **Les longueurs** : $1$ m $= 100$ cm, donc $85$ cm $= \dfrac{85}{100}$ m $= 0{,}85$ m.
3. **Les contenances** : $1$ L $= 1\,000$ mL ; $6$ mL $= \dfrac{6}{1\,000}$ L $= 0{,}006$ L, et $2{,}3$ L $= 2$ L $300$ mL, pas $2$ L $30$ mL.

::: resultat
Justes : $3$ kg $45$ g $= 3{,}045$ kg ; $85$ cm $= 0{,}85$ m ; $6$ mL $= 0{,}006$ L.
:::

::: attention Erreur fréquente
Recopier les grammes juste après la virgule ($3{,}45$ kg) : il faut trois chiffres pour les grammes, car un gramme est un **millième** de kilogramme.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Grands nombres et fractions décimales",
        "intro": "Écrire et lire les grands nombres, chiffre des… et nombre de…, dixièmes, centièmes et millièmes.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Nombres décimaux et changements d'écriture",
        "intro": "Valeur des chiffres d'un décimal, pourcentages, fraction décimale et écriture à virgule, nombre mixte, mesures.",
        "duree": 6,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
