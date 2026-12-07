# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Hasard et probabilités » (5e, notion 279).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (quatre expériences, cartes de l'alphabet, roue numérotée, sacs de jetons, boules
numérotées, deux roues, roue aux secteurs inégaux, lancers d'une punaise, lancers d'un dé, jeu de billes).
Vérifications : verif_quiz.py (issues, probabilités et fréquences recalculées sur les données des figures ;
égalités des corrigés recalculées ; données absentes des sources).
Parties = sections I à III du cours (cours_274.txt) ; quiz _P[0:1] et _P[1:3].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_279", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 279,
    "titre": "Hasard et probabilités",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : expériences aléatoires
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une expérience aléatoire",
        "partie": _P[0],
        "enonce": r"Voici quatre expériences (figure). Laquelle est une expérience aléatoire ?",
        "figure": "a1_enonce",
        "choix": [r"Tirer au hasard un ticket de tombola dans une urne", r"Peser son cartable sur une balance",
                  r"Compter les fenêtres de la classe", r"Calculer $7 \times 8$"],
        "bonne": 0,
        "explication": r"""1. **La définition** : une expérience est aléatoire quand on connaît les résultats possibles sans pouvoir prévoir lequel sortira (figure).
2. **Le ticket de tombola** : tous les numéros peuvent sortir, et c’est le hasard qui décide ; on ne peut pas le prévoir.
3. **Les trois autres** : la masse du cartable, le nombre de fenêtres et $7 \times 8 = 56$ ne dépendent pas du hasard ; on obtient une seule expérience aléatoire, le tirage du ticket.

::: resultat
Tirer au hasard un ticket de tombola est une expérience aléatoire.
:::

::: attention Erreur fréquente
Croire qu’une expérience est aléatoire parce qu’on ne connaît pas encore son résultat : on ignore la masse du cartable avant de le peser, mais elle ne dépend pas du hasard.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Les voyelles de Kenza",
        "partie": _P[0],
        "enonce": r"Kenza mélange les $26$ cartes des lettres de l’alphabet, puis en tire une au hasard (figure). Elle affirme : « L’événement “obtenir une voyelle” a $6$ issues favorables. »",
        "figure": "a2_enonce",
        "reponse": True,
        "explication": r"""1. **Les issues** : chaque carte est une issue ; il y en a $26$ (figure).
2. **Les issues favorables** : les cartes qui réalisent l’événement sont les voyelles A, E, I, O, U et Y.
3. **Compter** : on obtient $6$ issues favorables ; Kenza a raison.

::: resultat
Vrai : les six voyelles A, E, I, O, U et Y sont les issues favorables.
:::

::: attention Erreur fréquente
Oublier le Y, qui est aussi une voyelle, et ne compter que $5$ issues favorables.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Compter les issues favorables",
        "partie": _P[0],
        "enonce": r"Une roue est partagée en $9$ secteurs de même angle, numérotés de $1$ à $9$ (figure). On la fait tourner. Combien l’événement « obtenir un nombre pair » a-t-il d’issues favorables ?",
        "figure": "a3_enonce",
        "reponses": ["4"],
        "nature": "nombre",
        "unite": "issues",
        "acceptees": ["4"],
        "refusees": ["9", "5", "8"],
        "explication": r"""1. **Les issues** : les $9$ numéros de $1$ à $9$ (figure).
2. **Trier** : les numéros pairs sont $2$, $4$, $6$ et $8$ ; les numéros $1$, $3$, $5$, $7$ et $9$ sont impairs.
3. **Compter** : on obtient $4$ issues favorables sur $9$.

::: resultat
L’événement « obtenir un nombre pair » a $4$ issues favorables.
:::

::: attention Erreur fréquente
Compter les nombres impairs ($5$), donner le plus grand nombre pair ($8$), ou donner le nombre total d’issues ($9$) au lieu des seules issues favorables.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Certain, impossible ou possible",
        "partie": _P[0],
        "enonce": r"Un sac contient $4$ jetons jaunes et $3$ jetons bleus, indiscernables au toucher (figure). On tire un jeton au hasard. Cocher toutes les affirmations justes.",
        "figure": "a4_enonce",
        "choix": [
            r"« Obtenir un jeton jaune ou bleu » est un événement certain.",
            r"« Obtenir un jeton rouge » est un événement impossible.",
            r"« Obtenir un jeton jaune » est un événement certain, car les jetons jaunes sont plus nombreux.",
            r"« Obtenir un jeton bleu » n’est ni certain ni impossible.",
            r"« Obtenir un jeton bleu » est impossible, car les jetons bleus sont moins nombreux.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Certain** : les $7$ jetons sont jaunes ou bleus ; toutes les issues réalisent « jaune ou bleu » (figure).
2. **Impossible** : aucun jeton n’est rouge ; aucune issue ne réalise « rouge ».
3. **Ni l’un ni l’autre** : « jaune » est réalisé par $4$ jetons sur $7$ et « bleu » par $3$ ; chacun peut se réaliser ou non ; on obtient trois affirmations justes.

::: resultat
Vraies : « jaune ou bleu » est certain ; « rouge » est impossible ; « bleu » n’est ni certain ni impossible.
:::

::: attention Erreur fréquente
Confondre « plus probable » et « certain » : avec $4$ jetons jaunes sur $7$, on peut quand même tirer un jeton bleu.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "associer",
        "niveau": "Approfondissement",
        "theme": "Les boules numérotées",
        "partie": _P[0],
        "enonce": r"Une urne contient $16$ boules indiscernables au toucher, numérotées de $1$ à $16$ (figure). On tire une boule au hasard. Associer chaque événement à ses issues favorables.",
        "figure": "a5_enonce",
        "gauche": [r"« obtenir un nombre pair »", r"« obtenir un multiple de $5$ »", r"« obtenir un nombre supérieur à $16$ »",
                   r"« obtenir un nombre inférieur ou égal à $16$ »"],
        "droite": [r"$8$ issues favorables", r"$3$ issues favorables", r"aucune issue : impossible", r"les $16$ issues : certain"],
        "explication": r"""1. **Les nombres pairs** : $2$, $4$, $6$, $8$, $10$, $12$, $14$ et $16$, soit $8$ issues favorables (figure).
2. **Les multiples de $5$** : $5$, $10$ et $15$ ; le suivant, $20$, dépasse $16$ : $3$ issues favorables.
3. **Plus de $16$, au plus $16$** : aucune boule ne porte un nombre supérieur à $16$ (impossible) ; toutes portent un nombre inférieur ou égal à $16$ (certain) ; on obtient les quatre associations.

::: resultat
Nombre pair : $8$ issues ; multiple de $5$ : $3$ issues ; supérieur à $16$ : impossible ; inférieur ou égal à $16$ : certain.
:::

::: attention Erreur fréquente
Compter la boule $16$ dans « supérieur à $16$ » : $16$ n’est pas supérieur à $16$, il lui est égal.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : probabilité, fréquence
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Tirer un jeton rouge",
        "partie": _P[1],
        "enonce": r"Un sac contient $25$ jetons indiscernables au toucher : $7$ rouges et $18$ bleus (figure). On tire un jeton au hasard. Quelle est la probabilité de tirer un jeton rouge ?",
        "figure": "b1_enonce",
        "choix": [r"$0{,}28$", r"$\dfrac{7}{18}$", r"$\dfrac{1}{2}$", r"$7\,\%$"],
        "bonne": 0,
        "explication": r"""1. **Équiprobabilité** : les $25$ jetons sont indiscernables au toucher ; chacun a la même chance d’être tiré (figure).
2. **Compter** : $7$ issues favorables, les jetons rouges, sur $25$ issues possibles.
3. **Calculer** : $P(\text{rouge}) = \dfrac{7}{25} = 0{,}28$ ; on obtient $0{,}28$, soit $28\,\%$.

::: resultat
La probabilité de tirer un jeton rouge est $0{,}28$.
:::

::: attention Erreur fréquente
Diviser par le nombre de jetons bleus ($\dfrac{7}{18}$) au lieu du nombre total de jetons, ou dire « une chance sur deux » parce qu’il y a deux couleurs.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Les deux roues de Léna",
        "partie": _P[1],
        "enonce": r"La roue 1 est partagée en $10$ secteurs de même angle, dont $4$ jaunes ; la roue 2, en $5$ secteurs de même angle, dont $2$ jaunes (figure). Léna affirme : « Avec la roue 1, on a plus de chances d’obtenir jaune, car elle a plus de secteurs jaunes. »",
        "figure": "b2_enonce",
        "reponse": False,
        "explication": r"""1. **Équiprobabilité** : sur chaque roue, les secteurs ont le même angle ; ils ont tous la même chance (figure).
2. **Les deux probabilités** : roue 1, $\dfrac{4}{10} = 0{,}4$ ; roue 2, $\dfrac{2}{5} = 0{,}4$.
3. **Comparer** : on obtient la même probabilité, $0{,}4$, avec les deux roues ; Léna se trompe.

::: resultat
Faux : la probabilité d’obtenir jaune vaut $0{,}4$ avec chacune des deux roues.
:::

::: attention Erreur fréquente
Comparer les nombres de secteurs jaunes ($4$ et $2$) sans tenir compte du nombre total de secteurs : on compare les probabilités.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Une roue aux secteurs inégaux",
        "partie": _P[1],
        "enonce": r"Une roue est formée d’un secteur bleu de $225^\circ$, d’un secteur rouge de $90^\circ$ et d’un secteur jaune de $45^\circ$ (figure). Remettre dans l’ordre les étapes pour calculer la probabilité d’obtenir bleu.",
        "figure": "b3_enonce",
        "etapes": [
            r"Choisir un angle qui partage chaque secteur en parts égales : $45^\circ$, car $225 = 5 \times 45$ et $90 = 2 \times 45.$",
            r"Partager la roue en secteurs de $45^\circ$ : $360 \div 45 = 8.$",
            r"Compter, parmi ces $8$ secteurs égaux, ceux qui sont bleus : $225 \div 45 = 5.$",
            r"Écrire la probabilité : $P(\text{bleu}) = \dfrac{5}{8}.$",
        ],
        "explication": r"""1. **Des secteurs égaux** : les trois secteurs n’ont pas le même angle ; on cherche un angle qui divise $225$, $90$ et $45$ : $45^\circ$ convient (figure).
2. **Compter** : $360 \div 45 = 8$ secteurs de $45^\circ$, dont $225 \div 45 = 5$ bleus.
3. **Conclure** : $P(\text{bleu}) = \dfrac{5}{8} = 0{,}625$ ; on obtient $\dfrac{5}{8}$.

::: resultat
Choisir $45^\circ$, partager la roue en $8$ secteurs égaux, compter les $5$ secteurs bleus, puis écrire $P(\text{bleu}) = \dfrac{5}{8}$.
:::

::: attention Erreur fréquente
Répondre $\dfrac{1}{3}$ parce que la roue a trois couleurs : les trois secteurs n’ont pas le même angle, ils ne sont pas équiprobables.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Les lancers de punaise",
        "partie": _P[2],
        "enonce": r"Inaya lance $50$ fois une punaise et note sa position à chaque fois (figure). Quelle est la fréquence de la position « pointe en haut », en pourcentage ?",
        "figure": "b4_enonce",
        "reponses": ["36"],
        "nature": "nombre",
        "unite": "%",
        "acceptees": ["36"],
        "refusees": ["18", "0,36", "3,6"],
        "explication": r"""1. **La formule** : fréquence $= \dfrac{\text{nombre de fois où l’issue est obtenue}}{\text{nombre total d’essais}}$ (figure).
2. **Remplacer** : $\dfrac{18}{50} = 18 \div 50 = 0{,}36$.
3. **En pourcentage** : $0{,}36 = \dfrac{36}{100}$ ; on obtient $36\,\%$.

::: resultat
La fréquence de la position « pointe en haut » est $36\,\%$.
:::

::: attention Erreur fréquente
Donner l’effectif ($18$) au lieu de la fréquence, ou s’arrêter à $0{,}36$ alors que la question demande un pourcentage.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Les lancers de dé de Noé",
        "partie": _P[2],
        "enonce": r"Noé lance $30$ fois un dé équilibré et note les résultats (figure). Le $6$ est sorti $8$ fois. Cocher toutes les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"La fréquence du $6$ est $\dfrac{8}{30}$, soit environ $0{,}27$.",
            r"Le dé est forcément truqué, car $\dfrac{8}{30}$ n’est pas égal à $\dfrac{1}{6}$.",
            r"Au prochain lancer, la probabilité d’obtenir $6$ est $\dfrac{1}{6}$.",
            r"En relançant $30$ fois le dé, Noé obtiendra exactement $5$ fois le $6$.",
            r"Sur $3\,000$ lancers, la fréquence du $6$ serait en général proche de $\dfrac{1}{6}$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **La fréquence** : $\dfrac{8}{30} = \dfrac{4}{15}$, environ $0{,}27$ ; la probabilité, elle, vaut $\dfrac{1}{6}$, environ $0{,}17$ (figure).
2. **Peu d’essais** : sur $30$ lancers, la fréquence peut s’éloigner de la probabilité ; cela ne prouve pas que le dé est truqué, et rien n’oblige le $6$ à sortir exactement $5$ fois.
3. **Le hasard n’a pas de mémoire** : à chaque lancer, la probabilité d’obtenir $6$ reste $\dfrac{1}{6}$ ; sur un très grand nombre de lancers, la fréquence s’en rapproche en général ; on obtient trois affirmations justes.

::: resultat
Vraies : la fréquence du $6$ est $\dfrac{8}{30}$, environ $0{,}27$ ; au prochain lancer, la probabilité d’obtenir $6$ est $\dfrac{1}{6}$ ; sur $3\,000$ lancers, la fréquence du $6$ serait en général proche de $\dfrac{1}{6}$.
:::

::: attention Erreur fréquente
Conclure, après $30$ lancers seulement, que le dé est truqué : un écart entre fréquence et probabilité est normal sur peu d’essais.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Expériences aléatoires, issues et événements",
        "intro": "Reconnaître une expérience aléatoire, compter les issues favorables, distinguer un événement certain, impossible ou seulement possible.",
        "duree": 6,
        "parties": _P[0:1],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Calculer une probabilité et la comparer à une fréquence",
        "intro": "Calculer une probabilité avec des issues équiprobables, comparer deux roues, traiter une roue aux secteurs inégaux, calculer une fréquence et l'interpréter.",
        "duree": 6,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
