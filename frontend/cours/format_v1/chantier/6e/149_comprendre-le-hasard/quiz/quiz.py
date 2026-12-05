# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Comprendre le hasard » (6e, notion 149).

Format : format_v1/QUIZ.md ; de la 6e au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours (consignes
des 03 et 04/12), puis l'épreuve de synthèse (exercice.py).
Figures : figures/figures.py (bocal de jetons, dés, bandes et grilles de cases, cartons, échelles de probabilité,
sachet de bonbons, cartes, roues à secteurs égaux, boîte de jetons, tableaux).
Vérifications : verif_quiz.py (issues et évènements recomptés, probabilités en fractions exactes, comparaisons,
fréquences, appariements uniques, ordres testés dans tous les rangements).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_149", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 149,
    "titre": "Comprendre le hasard",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : issues, évènements, échelle des probabilités
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un évènement et ses issues",
        "partie": _P[0],
        "enonce": r"Un bocal contient cinq jetons identiques au toucher, numérotés $3$, $5$, $8$, $11$ et $14$ (figure). On tire un jeton sans regarder. Quel évènement est réalisé exactement par les issues $8$ et $14$ ?",
        "figure": "a1_enonce",
        "choix": [r"« Obtenir un nombre pair »", r"« Obtenir un nombre plus grand que $8$ »",
                  r"« Obtenir un multiple de $4$ »", r"« Obtenir un nombre à deux chiffres »"],
        "bonne": 0,
        "explication": r"""1. **Les issues** : les cinq résultats possibles sont $3$, $5$, $8$, $11$ et $14$ (figure).
2. **Tester chaque évènement** : « plus grand que $8$ » est réalisé par $11$ et $14$ ; « multiple de $4$ » par $8$ seulement ; « à deux chiffres » par $11$ et $14$.
3. **Le bon évènement** : les nombres pairs du bocal sont $8$ et $14$, et eux seuls.

::: resultat
L'évènement « obtenir un nombre pair » est réalisé exactement par les issues $8$ et $14$.
:::

::: attention Erreur fréquente
S'arrêter à un évènement réalisé par $8$ (« multiple de $4$ ») sans vérifier qu'il l'est aussi par $14$, et par aucune autre issue.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le hasard n'a pas de mémoire",
        "partie": _P[0],
        "enonce": r"Sacha lance un dé équilibré à six faces et obtient $6$ trois fois de suite (figure). Au quatrième lancer, il a moins de chances d'obtenir $6$ que d'obtenir $1$.",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **Le dé** : il est équilibré : à chaque lancer, ses six faces ont la même chance de sortir (figure).
2. **Les lancers précédents** : le dé ne garde aucune trace des trois $6$ ; le quatrième lancer se fait dans les mêmes conditions.
3. **Conclure** : au quatrième lancer, le $6$ et le $1$ ont chacun $1$ chance sur $6$ : autant de chances.

::: resultat
Faux : le hasard n'a pas de mémoire ; le $6$ a toujours $1$ chance sur $6$, comme le $1$.
:::

::: attention Erreur fréquente
Croire que le dé « rattrape » les autres faces après une série : chaque lancer ne dépend pas des précédents.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Trois écritures",
        "partie": _P[1],
        "enonce": r"Le bulletin météo annonce « $3$ chances sur $20$ » qu'il neige demain (figure). Écrire cette probabilité en pourcentage.",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["15"],
        "acceptees": ["15"],
        "refusees": ["3", "20", "0,15"],
        "placeholder": "pourcentage",
        "unite": "%",
        "explication": r"""1. **La fraction** : « $3$ chances sur $20$ » s'écrit $\dfrac{3}{20}$ (figure).
2. **Sur $100$** : $20 \times 5 = 100$, donc $\dfrac{3}{20} = \dfrac{3 \times 5}{20 \times 5} = \dfrac{15}{100}$.
3. **Les trois écritures** : $\dfrac{15}{100} = 0{,}15 = 15\,\%$.

::: resultat
La probabilité qu'il neige est de $15\,\%$.
:::

::: attention Erreur fréquente
Écrire $3\,\%$ en recopiant le numérateur : un pourcentage compte les chances sur $100$, pas sur $20$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Des cartons et des lettres",
        "partie": _P[1],
        "enonce": r"On écrit chaque lettre du mot CHAMEAU sur un carton ; les sept cartons sont identiques au dos (figure). On tire un carton au hasard. Associer chaque évènement à sa probabilité.",
        "figure": "a4_enonce",
        "gauche": [r"Tirer la lettre Z", r"Tirer la lettre M", r"Tirer une voyelle", r"Tirer une lettre de l'alphabet"],
        "droite": [r"$0$", r"$\dfrac{1}{7}$", r"$\dfrac{4}{7}$", r"$1$"],
        "explication": r"""1. **Les issues** : $7$ cartons de même chance : C, H, A, M, E, A, U (figure).
2. **Compter** : aucun Z, donc $0$ (impossible) ; un seul M, donc $\dfrac{1}{7}$ ; quatre voyelles (A, E, A et U), donc $\dfrac{4}{7}$.
3. **Le certain** : chaque carton porte une lettre de l'alphabet : probabilité $1$.

::: resultat
La lettre Z : $0$ ; la lettre M : $\dfrac{1}{7}$ ; une voyelle : $\dfrac{4}{7}$ ; une lettre de l'alphabet : $1$.
:::

::: attention Erreur fréquente
Compter les lettres différentes (C, H, A, M, E, U : $6$) au lieu des $7$ cartons : le A est écrit deux fois.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Est-ce une probabilité ?",
        "partie": _P[1],
        "enonce": r"Cocher les nombres qui peuvent être la probabilité d'un évènement (figure).",
        "figure": "a5_enonce",
        "choix": [r"$0{,}8$", r"$65\,\%$", r"$\dfrac{9}{9}$", r"$\dfrac{7}{5}$", r"$1{,}2$"],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **La règle** : une probabilité est un nombre compris entre $0$ (impossible) et $1$ (certain) (figure).
2. **Comparer à $1$** : $0{,}8 < 1$ ; $65\,\% = 0{,}65 < 1$ ; $\dfrac{9}{9} = 1$, la probabilité d'un évènement certain.
3. **Trop grands** : $\dfrac{7}{5} = 1{,}4$ et $1{,}2$ dépassent $1$ : aucune probabilité ne peut valoir plus que $1$.

::: resultat
Justes : $0{,}8$ ; $65\,\%$ ; $\dfrac{9}{9}$.
:::

::: attention Erreur fréquente
Rejeter $\dfrac{9}{9}$ parce que « $9$ chances sur $9$ » paraît étrange : c'est $1$, la probabilité d'un évènement certain.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : calculer, comparer, observer
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un bonbon au citron",
        "partie": _P[2],
        "enonce": r"Un sachet contient $15$ bonbons de même forme : $7$ à la fraise, $3$ au citron et $5$ à la menthe (figure). On en prend un sans regarder. Quelle est la probabilité qu'il soit au citron ?",
        "figure": "b1_enonce",
        "choix": [r"$\dfrac{1}{5}$", r"$\dfrac{1}{3}$", r"$\dfrac{3}{12}$", r"$\dfrac{5}{15}$"],
        "bonne": 0,
        "explication": r"""1. **Toutes les issues** : $7 + 3 + 5 = 15$ bonbons, qui ont tous la même chance d'être pris (figure).
2. **Les issues favorables** : les $3$ bonbons au citron.
3. **Le quotient** : $\dfrac{3}{15} = \dfrac{3 \div 3}{15 \div 3} = \dfrac{1}{5}$, bien entre $0$ et $1$.

::: resultat
La probabilité de prendre un bonbon au citron est $\dfrac{1}{5}$.
:::

::: attention Erreur fréquente
Répondre $\dfrac{1}{3}$ parce qu'il y a trois parfums : les parfums n'ont pas la même chance, car ils n'ont pas le même nombre de bonbons.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un jeu équitable ?",
        "partie": _P[3],
        "enonce": r"Dix cartes identiques sont numérotées de $1$ à $10$ (figure). On en tire une au hasard. Jade gagne si le numéro est plus petit que $5$ ; Malik gagne s'il est plus grand que $6$ ; sinon, on rejoue. Le jeu est équitable.",
        "figure": "b2_enonce",
        "reponse": True,
        "explication": r"""1. **Les cartes de Jade** : $1$, $2$, $3$ et $4$, soit $4$ cartes sur $10$ (figure).
2. **Les cartes de Malik** : $7$, $8$, $9$ et $10$, soit $4$ cartes sur $10$ aussi ; avec $5$ ou $6$, personne ne gagne et on rejoue.
3. **Comparer** : Jade et Malik ont tous les deux une probabilité de $\dfrac{4}{10}$ de gagner à chaque tirage.

::: resultat
Vrai : Jade et Malik ont chacun $4$ chances sur $10$ de gagner ; le jeu est équitable.
:::

::: attention Erreur fréquente
Compter $5$ pour Jade ou $6$ pour Malik : « plus petit que $5$ » ne compte pas le $5$, « plus grand que $6$ » ne compte pas le $6$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La fréquence de la punaise",
        "partie": _P[4],
        "enonce": r"Une classe a lancé une punaise $25$ fois ; elle est retombée $9$ fois la pointe en haut (figure). Quelle est la fréquence de « pointe en haut » ? Donner un nombre décimal.",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["0,36"],
        "acceptees": ["0,36", "0.36", "9/25", "36/100"],
        "refusees": ["9", "0,09", "36", "0,9"],
        "placeholder": "nombre décimal",
        "unite": "",
        "explication": r"""1. **La formule** : fréquence $= \dfrac{\text{nombre d'apparitions}}{\text{nombre d'essais}}$ (figure).
2. **Les nombres** : $9$ fois « pointe en haut » sur $25$ lancers : $\dfrac{9}{25}$.
3. **En nombre décimal** : $25 \times 4 = 100$, donc $\dfrac{9}{25} = \dfrac{36}{100} = 0{,}36$, bien entre $0$ et $1$.

::: resultat
La fréquence de « pointe en haut » est $0{,}36$.
:::

::: attention Erreur fréquente
Répondre $0{,}09$ : $9$ sur $25$ n'est pas $9$ sur $100$ ; on multiplie d'abord les deux nombres par $4$ : $36$ sur $100$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Quatre boîtes",
        "partie": _P[3],
        "enonce": r"Quatre boîtes contiennent des jetons gagnants et des jetons perdants, identiques au toucher (figure). On tire un jeton dans une boîte. Ranger les boîtes de la moins favorable à la plus favorable pour gagner.",
        "figure": "b4_enonce",
        "etapes": [
            r"La boîte D : $13$ gagnants sur $20$ jetons.",
            r"La boîte B : $7$ gagnants sur $10$ jetons.",
            r"La boîte A : $3$ gagnants sur $4$ jetons.",
            r"La boîte C : $9$ gagnants sur $10$ jetons.",
        ],
        "explication": r"""1. **Chaque probabilité** : A $\dfrac{3}{4}$, B $\dfrac{7}{10}$, C $\dfrac{9}{10}$, D $\dfrac{13}{20}$ (figure).
2. **Même dénominateur** : $\dfrac{3}{4} = \dfrac{15}{20}$, $\dfrac{7}{10} = \dfrac{14}{20}$, $\dfrac{9}{10} = \dfrac{18}{20}$ et $\dfrac{13}{20}$.
3. **Ranger** : $13 < 14 < 15 < 18$ : D, puis B, puis A, puis C.

::: resultat
D ($0{,}65$), B ($0{,}7$), A ($0{,}75$), C ($0{,}9$).
:::

::: attention Erreur fréquente
Ranger d'après le nombre de jetons gagnants : la boîte D en a le plus ($13$), mais c'est la moins favorable ; seule la proportion compte.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Fréquence ou probabilité ?",
        "partie": _P[4],
        "enonce": r"Une roue a quatre secteurs de même taille, numérotés de $1$ à $4$. Nina l'a fait tourner $20$ fois ; le tableau donne ses résultats (figure). Cocher les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [r"La probabilité d'obtenir $4$ est $\dfrac{1}{4}$.",
                  r"La fréquence du $4$ obtenue par Nina est $0{,}4$.",
                  r"Sur $2\,000$ tours, la fréquence du $4$ serait sans doute proche de $0{,}25$.",
                  r"Comme la fréquence du $4$ n'est pas $0{,}25$, la roue est forcément truquée.",
                  r"Au tour suivant, le $4$ a plus de chances de sortir que le $3$."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **La probabilité** : $4$ secteurs de même taille, un seul porte le $4$ : $\dfrac{1}{4} = 0{,}25$ (figure).
2. **La fréquence** : $8$ fois sur $20$ tours : $\dfrac{8}{20} = \dfrac{40}{100} = 0{,}4$.
3. **Relier les deux** : sur $20$ tours seulement, la fréquence peut s'écarter de la probabilité ; sur un grand nombre de tours, elle s'en rapproche. À chaque tour, chaque numéro garde $1$ chance sur $4$.

::: resultat
Justes : la probabilité d'obtenir $4$ est $\dfrac{1}{4}$ ; la fréquence observée par Nina est $0{,}4$ ; sur $2\,000$ tours, elle serait sans doute proche de $0{,}25$.
:::

::: attention Erreur fréquente
Confondre fréquence et probabilité : la fréquence dépend des tours déjà faits, la probabilité ne change pas.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Issues, évènements et probabilités",
        "intro": "Lister les issues d'une expérience, reconnaître l'impossible et le certain, placer une probabilité entre 0 et 1 et l'écrire de trois façons.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Calculer, comparer et observer",
        "intro": "Calculer une probabilité avec des issues de même chance, comparer des chances, relier la fréquence observée à la probabilité.",
        "duree": 6,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
