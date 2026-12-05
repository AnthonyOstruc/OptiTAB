# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Statistiques et diagrammes » (4e, notion 260).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = les cinq sections du cours ; quiz _P[0:2] (effectifs et fréquences, moyenne), _P[2:3] (médiane et
étendue), _P[3:5] (diagrammes, tableur et regard critique).
Données différentes du cours, des exercices et de la fiche : passagers par voiture (1 → 9, 2 → 7, 3 → 6, 4 → 4,
5 → 2) ; 11 élèves sur 25 qui ont un chat ; 9 sur 36, 3 sur 20, 18 sur 24, 7 sur 35 ; notes 16 (coef. 3), 7 (coef. 2),
10 (coef. 1) ; quatre notes de moyenne 13 puis 18 ; points 17 ; 8 ; 11 ; 10 ; 20 ; 10 ; 13 ; livres 3 ; 5 ; 8 ;
10 ; 13 ; 20 ; températures −2 ; 5 ; 3 ; −4 ; 6 ; 1 ; séances 0 → 3, 1 → 5, 2 → 6, 3 → 4, 4 → 3 ; trajets
9 ; 10 ; 12 ; 13 ; 15 ; 19 ; 83 ; secteur de 45 % ; classes de masses ; fonctions du tableur sur A2:A30 ;
fruits pomme 6, banane 5, fraise 7, kiwi 2 ; scores 92 et 95 sur un axe coupé.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_260", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 260,
    "titre": "Statistiques et diagrammes",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : effectifs, fréquences et moyenne
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L'effectif total",
        "partie": _P[0],
        "enonce": r"À l'entrée d'un parking, on a compté les passagers de chaque voiture : $9$ voitures avec $1$ passager, $7$ avec $2$, $6$ avec $3$, $4$ avec $4$ et $2$ avec $5$. Quel est l'effectif total de cette série ?",
        "choix": [
            r"$28$ voitures",
            r"$5$ voitures",
            r"$15$ voitures",
            r"$9$ voitures",
        ],
        "bonne": 0,
        "explication": r"""1. **Repérer le caractère et la population** : on étudie le nombre de passagers ; chaque voiture est un individu (figure).
2. **Lire les effectifs** : $9$, $7$, $6$, $4$ et $2$ voitures.
3. **Additionner les effectifs** : $9 + 7 + 6 + 4 + 2 = 28$.

::: resultat
L'effectif total est $N = 28$ voitures.
:::

::: attention Erreur fréquente
Additionner les valeurs ($1 + 2 + 3 + 4 + 5 = 15$) ou compter les colonnes ($5$) : l'effectif total est la somme des **effectifs**, le nombre de voitures observées.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une fréquence en pourcentage",
        "partie": _P[0],
        "enonce": r"Dans un groupe de $25$ élèves, $11$ ont un chat. La fréquence des élèves qui ont un chat est $44\ \%$.",
        "reponse": True,
        "explication": r"""1. **Écrire la fréquence** : effectif $\div$ effectif total, soit $\dfrac{11}{25}$ (figure).
2. **Passer à un dénominateur $100$** : $\dfrac{11}{25} = \dfrac{11 \times 4}{25 \times 4} = \dfrac{44}{100}$.
3. **Écrire en pourcentage** : $\dfrac{44}{100} = 0{,}44$, soit $44\ \%$. L'affirmation est vraie.

::: resultat
Vrai : la fréquence est $44\ \%$.
:::

::: attention Erreur fréquente
Diviser dans le mauvais sens ($25 \div 11 \approx 2{,}27$) : une fréquence est toujours comprise entre $0$ et $1$, c'est la **partie** divisée par le **tout**.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Des fréquences en pourcentage",
        "partie": _P[0],
        "enonce": r"Associer chaque effectif, rapporté à l'effectif total, à sa fréquence en pourcentage.",
        "gauche": [
            r"$9$ sur $36$",
            r"$3$ sur $20$",
            r"$18$ sur $24$",
            r"$7$ sur $35$",
        ],
        "droite": [r"$25\ \%$", r"$15\ \%$", r"$75\ \%$", r"$20\ \%$"],
        "explication": r"""1. **Écrire chaque fréquence** : $\dfrac{9}{36}$, $\dfrac{3}{20}$, $\dfrac{18}{24}$ et $\dfrac{7}{35}$ (figure).
2. **Simplifier ou diviser** : $\dfrac{9}{36} = \dfrac{1}{4} = 0{,}25$ ; $\dfrac{3}{20} = 0{,}15$ ; $\dfrac{18}{24} = \dfrac{3}{4} = 0{,}75$ ; $\dfrac{7}{35} = \dfrac{1}{5} = 0{,}2$.
3. **Multiplier par $100$** : $25\ \%$, $15\ \%$, $75\ \%$ et $20\ \%$.

::: resultat
$9$ sur $36$ : $25\ \%$ ; $3$ sur $20$ : $15\ \%$ ; $18$ sur $24$ : $75\ \%$ ; $7$ sur $35$ : $20\ \%$.
:::

::: attention Erreur fréquente
Croire que « $7$ sur $35$ » fait $7\ \%$ : le pourcentage est l'effectif rapporté à $100$, pas l'effectif lui-même.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une moyenne avec coefficients",
        "partie": _P[1],
        "enonce": r"Inès a obtenu $16$ à un contrôle de coefficient $3$, $7$ à un devoir de coefficient $2$ et $10$ à une interrogation de coefficient $1$. Calculer sa moyenne.",
        "nature": "nombre",
        "reponses": ["12"],
        "acceptees": ["12", "12,0"],
        "refusees": ["11", "33", "72", "6"],
        "unite": "sur 20",
        "placeholder": "une note",
        "explication": r"""1. **Multiplier chaque note par son coefficient** : $16 \times 3 = 48$ ; $7 \times 2 = 14$ ; $10 \times 1 = 10$ (figure).
2. **Additionner** : la somme des produits vaut $48 + 14 + 10 = 72$ ; la somme des coefficients vaut $3 + 2 + 1 = 6$.
3. **Diviser** : $72 \div 6 = 12$.

::: resultat
La moyenne d'Inès est $12$ sur $20$.
:::

::: attention Erreur fréquente
Faire la moyenne simple $\dfrac{16 + 7 + 10}{3} = 11$ : le $16$ compte trois fois, le $7$ deux fois ; on divise par la somme des **coefficients**, $6$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Raisonner sur une moyenne",
        "partie": _P[1],
        "enonce": r"Les quatre premières notes de Malo ont une moyenne de $13$. Cocher les affirmations vraies.",
        "choix": [
            r"La somme de ses quatre notes est $52$.",
            r"S'il obtient $18$ à une cinquième note, sa moyenne passe à $14$.",
            r"S'il obtient $18$ à une cinquième note, sa moyenne passe à $15{,}5$.",
            r"Une moyenne est toujours égale à l'une des notes.",
            r"Si chacune des quatre notes augmente de $2$ points, la moyenne augmente de $2$ points.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Retrouver la somme** : somme $=$ moyenne $\times$ effectif $= 13 \times 4 = 52$ (figure).
2. **Ajouter la cinquième note** : $\dfrac{52 + 18}{5} = \dfrac{70}{5} = 14$, et non $\dfrac{13 + 18}{2} = 15{,}5$, qui donnerait à la nouvelle note autant de poids qu'aux quatre autres réunies.
3. **Les deux autres affirmations** : $2$ points de plus sur chaque note ajoutent $4 \times 2 = 8$ points à la somme, donc $8 \div 4 = 2$ points à la moyenne ; en revanche, une moyenne n'est pas forcément une des notes (celle de $11$ et $14$ vaut $12{,}5$).

::: resultat
Vraies : la somme est $52$ ; la moyenne passe à $14$ ; $2$ points de plus sur chaque note font $2$ points de plus de moyenne.
:::

::: attention Erreur fréquente
Faire la moyenne de l'ancienne moyenne et de la nouvelle note : on repasse toujours par la **somme** des notes.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : médiane et étendue
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La médiane d'une série impaire",
        "partie": _P[2],
        "enonce": r"Une basketteuse a marqué ces points lors de ses sept derniers matchs : $17$ ; $8$ ; $11$ ; $10$ ; $20$ ; $10$ ; $13$. Quelle est la médiane de cette série ?",
        "choix": [
            r"$11$ points",
            r"$10$ points",
            r"environ $12{,}7$ points",
            r"$14$ points",
        ],
        "bonne": 0,
        "explication": r"""1. **Ranger la série** dans l'ordre croissant : $8$ ; $10$ ; $10$ ; $11$ ; $13$ ; $17$ ; $20$ (figure).
2. **Trouver le rang du milieu** : $N = 7$ est impair, la médiane est la valeur de rang $\dfrac{7 + 1}{2} = 4$.
3. **Lire la $4^\text{e}$ valeur** : $11$. Trois matchs sont en dessous, trois au-dessus.

::: resultat
La médiane est $11$ points.
:::

::: attention Erreur fréquente
Prendre la valeur du milieu **sans ranger** la série ($10$) : la médiane se lit toujours sur la série rangée.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "La médiane d'une série paire",
        "partie": _P[2],
        "enonce": r"Six amis ont compté les livres lus cette année : $3$ ; $5$ ; $8$ ; $10$ ; $13$ ; $20$. La médiane de cette série est $8$.",
        "reponse": False,
        "explication": r"""1. **Vérifier que la série est rangée** : $3$ ; $5$ ; $8$ ; $10$ ; $13$ ; $20$ (figure).
2. **Repérer les rangs du milieu** : $N = 6$ est pair, la médiane est la moyenne des valeurs de rangs $3$ et $4$, soit $8$ et $10$.
3. **Calculer** : $\dfrac{8 + 10}{2} = 9$. La médiane vaut $9$, pas $8$ : l'affirmation est fausse.

::: resultat
Faux : la médiane est $9$ livres.
:::

::: attention Erreur fréquente
Prendre une seule des deux valeurs du milieu quand l'effectif est pair : il faut la **moyenne** des deux.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "L'étendue de températures",
        "partie": _P[2],
        "enonce": r"Voici les températures relevées à $7$ h pendant six jours de février, en °C : $-2$ ; $5$ ; $3$ ; $-4$ ; $6$ ; $1$. Calculer l'étendue de cette série.",
        "nature": "nombre",
        "reponses": ["10"],
        "acceptees": ["10"],
        "refusees": ["2", "8", "-10", "7"],
        "unite": "°C",
        "placeholder": "un écart en °C",
        "explication": r"""1. **Repérer la plus grande valeur** : $6$ °C (figure).
2. **Repérer la plus petite valeur** : $-4$ °C, plus froide que $-2$ °C.
3. **Calculer l'écart** : $6 - (-4) = 6 + 4 = 10$.

::: resultat
L'étendue est $10$ °C.
:::

::: attention Erreur fréquente
Calculer $6 - 4 = 2$ en oubliant le signe : de $-4$ °C à $0$ °C, il y a déjà $4$ degrés, puis $6$ de plus jusqu'à $6$ °C.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "La médiane d'un tableau d'effectifs",
        "partie": _P[2],
        "enonce": r"Le tableau donne le nombre de séances de sport par semaine des élèves d'un club. On cherche la médiane. Ranger les étapes dans l'ordre.",
        "figure": "b4",
        "etapes": [
            r"Calculer l'effectif total : $N = 21$.",
            r"$N$ est impair : la médiane est la valeur de rang $11$.",
            r"Cumuler les effectifs : $3$, puis $8$, puis $14$.",
            r"Le rang $11$ tombe dans la valeur $2$ : la médiane est $2$ séances.",
        ],
        "explication": r"""1. **Additionner les effectifs** : $3 + 5 + 6 + 4 + 3 = 21$ élèves (figure).
2. **Repérer le rang du milieu** : $N = 21$ est impair, rang $\dfrac{21 + 1}{2} = 11$.
3. **Cumuler** : la valeur $0$ occupe les rangs $1$ à $3$, la valeur $1$ les rangs $4$ à $8$, la valeur $2$ les rangs $9$ à $14$ : le rang $11$ y tombe.

::: resultat
Ordre : effectif total $21$ ; rang $11$ ; effectifs cumulés ; médiane $2$ séances.
:::

::: attention Erreur fréquente
Prendre la valeur du milieu de la première ligne ($2$, par hasard ici) ou le plus grand effectif ($6$) : on cherche la valeur de rang $11$, en tenant compte des effectifs.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Moyenne ou médiane ?",
        "partie": _P[2],
        "enonce": r"Voici la durée, en minutes, de sept trajets d'un élève entre sa maison et le collège ; un jour, une panne de bus a allongé le trajet : $9$ ; $10$ ; $12$ ; $13$ ; $15$ ; $19$ ; $83$. Cocher les affirmations vraies.",
        "choix": [
            r"La moyenne représente mieux la durée habituelle du trajet que la médiane.",
            r"La médiane vaut $13$ minutes.",
            r"La moyenne vaut $23$ minutes.",
            r"Sans le trajet de $83$ minutes, la moyenne resterait de $23$ minutes.",
            r"L'étendue vaut $74$ minutes.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Médiane et étendue** : la série est rangée, $N = 7$, la $4^\text{e}$ valeur est $13$ ; étendue $83 - 9 = 74$ minutes (figure).
2. **Moyenne** : la somme vaut $9 + 10 + 12 + 13 + 15 + 19 + 83$, soit $161$, et $161 \div 7 = 23$ minutes ; sans le $83$, elle tombe à $78 \div 6 = 13$ minutes.
3. **Conclure** : six trajets sur sept durent moins de $20$ minutes ; la moyenne, tirée vers le haut par la valeur extrême, représente mal le trajet habituel, la médiane le représente bien.

::: resultat
Vraies : médiane $13$ minutes ; moyenne $23$ minutes ; étendue $74$ minutes.
:::

::: attention Erreur fréquente
Croire que la moyenne est toujours la meilleure valeur « centrale » : elle est sensible aux valeurs extrêmes, pas la médiane.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : diagrammes, tableur et regard critique
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L'angle d'un secteur",
        "partie": _P[3],
        "enonce": r"Dans un diagramme circulaire, un secteur représente $45\ \%$ de l'effectif total. Quel est l'angle de ce secteur ?",
        "choix": [
            r"$162^\circ$",
            r"$45^\circ$",
            r"$81^\circ$",
            r"$90^\circ$",
        ],
        "bonne": 0,
        "explication": r"""1. **Rappeler la règle** : le disque entier, $360^\circ$, représente $100\ \%$ de l'effectif (figure).
2. **Multiplier la fréquence par $360^\circ$** : $0{,}45 \times 360$.
3. **Calculer** : $0{,}45 \times 360 = 162^\circ$ ; contrôle : $45\ \%$ est un peu moins de la moitié, et $162^\circ$ un peu moins de $180^\circ$.

::: resultat
Le secteur mesure $162^\circ$.
:::

::: attention Erreur fréquente
Prendre un degré par pour cent ($45^\circ$) : $1\ \%$ du disque correspond à $3{,}6^\circ$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Les classes d'un histogramme",
        "partie": _P[3],
        "enonce": r"On a regroupé les masses des élèves d'un collège en classes de $10$ kg pour tracer un histogramme. La classe $[40\ ;\ 50[$ contient les élèves qui pèsent $40$ kg, mais pas ceux qui pèsent $50$ kg.",
        "reponse": True,
        "explication": r"""1. **Lire les crochets** : dans $[40\ ;\ 50[$, le crochet tourné vers $40$ indique que $40$ est compris ; le crochet tourné vers l'extérieur indique que $50$ est exclu (figure).
2. **Placer la valeur $50$** : elle appartient à la classe suivante, $[50\ ;\ 60[$.
3. **Conclure** : chaque masse tombe dans une seule classe ; l'affirmation est vraie.

::: resultat
Vrai : $[40\ ;\ 50[$ contient $40$ kg mais pas $50$ kg.
:::

::: attention Erreur fréquente
Compter un élève de $50$ kg dans deux classes : les classes ne se chevauchent pas, la borne de droite est exclue.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Les fonctions du tableur",
        "partie": _P[4],
        "enonce": r"Une série est saisie dans les cellules A2 à A30 d'un tableur. Associer chaque calcul à la formule qui le donne.",
        "gauche": [
            r"la somme des valeurs",
            r"la moyenne",
            r"la médiane",
            r"l'étendue",
        ],
        "droite": [r"`=SOMME(A2:A30)`", r"`=MOYENNE(A2:A30)`", r"`=MEDIANE(A2:A30)`", r"`=MAX(A2:A30)-MIN(A2:A30)`"],
        "explication": r"""1. **Désigner la plage** : `A2:A30` désigne toutes les cellules de A2 à A30, soit $29$ valeurs (figure).
2. **Somme, moyenne, médiane** : chacune a sa fonction, `SOMME`, `MOYENNE` et `MEDIANE`, et la formule commence toujours par `=`.
3. **Étendue** : pas de fonction toute faite ; on écrit la plus grande valeur moins la plus petite, `=MAX(A2:A30)-MIN(A2:A30)`.

::: resultat
Somme : `=SOMME(A2:A30)` ; moyenne : `=MOYENNE(A2:A30)` ; médiane : `=MEDIANE(A2:A30)` ; étendue : `=MAX(A2:A30)-MIN(A2:A30)`.
:::

::: attention Erreur fréquente
Écrire `=MAX(A2:A30)` pour l'étendue : c'est seulement la plus grande valeur ; l'étendue est un **écart**.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une fréquence lue sur un diagramme",
        "partie": _P[3],
        "enonce": r"Le diagramme en barres donne le fruit préféré des élèves d'une classe. Quelle est la fréquence, en pourcentage, des élèves qui préfèrent la fraise ?",
        "figure": "c4",
        "nature": "nombre",
        "reponses": ["35"],
        "acceptees": ["35", "35,0"],
        "refusees": ["7", "70", "20", "28"],
        "unite": "%",
        "placeholder": "un pourcentage",
        "explication": r"""1. **Lire les effectifs** : pomme $6$, banane $5$, fraise $7$, kiwi $2$ (figure).
2. **Calculer l'effectif total** : $6 + 5 + 7 + 2 = 20$ élèves.
3. **Calculer la fréquence** : $\dfrac{7}{20} = \dfrac{35}{100} = 0{,}35$, soit $35\ \%$.

::: resultat
$35\ \%$ des élèves préfèrent la fraise.
:::

::: attention Erreur fréquente
Répondre $7\ \%$ en recopiant la hauteur de la barre : la fréquence rapporte l'effectif à l'effectif total, ici $20$.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Garder un regard critique",
        "partie": _P[4],
        "enonce": r"Cocher les affirmations vraies.",
        "choix": [
            r"Un diagramme en barres dont l'axe vertical commence à $90$ au lieu de $0$ grossit les différences entre les barres.",
            r"Deux séries qui ont la même moyenne ont forcément la même étendue.",
            r"Pour comparer deux séries, on compare une position (moyenne ou médiane) et une dispersion (étendue).",
            r"Pour comparer deux collèges d'effectifs différents, on compare des fréquences plutôt que des effectifs.",
            r"Si la moyenne d'une classe est $12$, alors exactement la moitié des élèves ont plus de $12$.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **L'axe coupé** : avec un axe qui part de $90$, une barre de $95$ paraît $2{,}5$ fois plus haute qu'une barre de $92$ ($5$ graduations contre $2$), alors que l'écart réel est de $3$ sur $92$ (figure).
2. **Position et dispersion** : deux séries de même moyenne peuvent avoir des étendues très différentes ; on compare donc les deux. Des groupes de tailles différentes se comparent avec des **fréquences**.
3. **Moyenne et moitié** : c'est la **médiane** qui partage la série en deux moitiés, pas la moyenne.

::: resultat
Vraies : l'axe qui commence à $90$ grossit les différences ; on compare position et dispersion ; on compare des fréquences.
:::

::: attention Erreur fréquente
Confondre moyenne et médiane : la moitié des valeurs est au-dessus de la **médiane**, pas forcément au-dessus de la moyenne.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Effectifs, fréquences et moyenne",
        "intro": "Calculer un effectif total et des fréquences, puis une moyenne simple ou avec coefficients, et raisonner sur une moyenne.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Médiane et étendue",
        "intro": "Trouver la médiane d'une série impaire, paire ou donnée par un tableau, calculer une étendue et choisir entre moyenne et médiane.",
        "duree": 8,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Diagrammes, tableur et regard critique",
        "intro": "Lire et construire des diagrammes, utiliser les fonctions du tableur, puis comparer des séries et repérer un graphique trompeur.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
