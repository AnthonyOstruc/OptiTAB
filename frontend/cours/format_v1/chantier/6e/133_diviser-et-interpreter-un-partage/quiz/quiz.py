# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Diviser et interpréter un partage » (6e, notion 133).

Format : format_v1/QUIZ.md ; de la 6e au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours (consignes
des 03 et 04/12), puis l'épreuve de synthèse (exercice.py).
Figures : figures/figures.py (tulipes et vases, paquets de jetons, divisions posées en euclidien et après la virgule,
boîtes d'œufs, tableau d'encadrements, critères de divisibilité, paires de diviseurs, demi-droite des quotients,
barres de pages, de choristes et de bancs, tableaux des situations et des piles).
Vérifications : verif_quiz.py (divisions euclidiennes et décimales recalculées, divisions posées relues ligne par
ligne, objets comptés dans les figures, diviseurs, rangement et appariements uniques).
Parties = sections I à VII du cours (cours_279.txt) ; quiz _P[0:4] et _P[4:7].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_133", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 133,
    "titre": "Diviser et interpréter un partage",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : sens, division euclidienne, poser, interpréter
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le sens de la division",
        "partie": _P[0],
        "enonce": r"On répartit $36$ tulipes dans $4$ vases, autant dans chaque vase (figure) : $36 \div 4 = 9$. Que représente le nombre $9$ ?",
        "figure": "a1_enonce",
        "choix": [r"$9$ tulipes par vase", r"$9$ vases", r"$9$ bouquets de $4$ tulipes", r"$9$ tulipes en trop"],
        "bonne": 0,
        "explication": r"""1. **Ce que l'on connaît** : le nombre de parts, $4$ vases ; on cherche la valeur d'une part.
2. **Le calcul** : $36 \div 4 = 9$, car $4 \times 9 = 36$ (figure).
3. **Nommer le résultat** : c'est un partage en parts égales, donc $9$ est le nombre de tulipes dans chaque vase.

::: resultat
Il y a $9$ tulipes par vase.
:::

::: attention Erreur fréquente
Répondre « $9$ bouquets de $4$ tulipes » : ce serait le sens « faire des groupes de $4$ », or ici on connaît le nombre de vases, pas le nombre de tulipes par vase.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le reste",
        "partie": _P[1],
        "enonce": r"Sami range $58$ jetons par paquets de $7$ (figure) et écrit $58 = 7 \times 7 + 9$. C'est l'égalité de la division euclidienne de $58$ par $7$.",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **L'égalité est-elle juste ?** Oui : $7 \times 7 + 9 = 49 + 9 = 58$.
2. **Le reste est-il plus petit que le diviseur ?** Non : $9 > 7$ ; avec $9$ jetons, on fait encore un paquet de $7$ (figure).
3. **Encadrer** : $7 \times 8 = 56 \le 58 \lt 63 = 7 \times 9$ ; le quotient est $8$ et le reste $58 - 56 = 2$.

::: resultat
Faux : la division euclidienne est $58 = 7 \times 8 + 2$, avec $2 \lt 7$.
:::

::: attention Erreur fréquente
Vérifier seulement que l'égalité est juste : il faut aussi que le reste soit **plus petit que le diviseur**.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Poser une division",
        "partie": _P[2],
        "enonce": r"On pose la division euclidienne de $946$ par $26$. Quel est le reste ?",
        "nature": "nombre",
        "reponses": ["10"],
        "acceptees": ["10"],
        "refusees": ["36", "16", "0", "1", "6"],
        "placeholder": "nombre entier",
        "explication": r"""1. **Les multiples de $26$** : $26$, $52$, $78$, $104$ (figure).
2. **Dans $94$** : il y a $3$ fois $26$ ($26 \times 3 = 78$) ; il reste $94 - 78 = 16$. On abaisse le $6$ : $166$.
3. **Dans $166$** : il y a $6$ fois $26$ ($26 \times 6 = 156$) ; il reste $166 - 156 = 10$.
4. **Contrôler** : $26 \times 36 + 10 = 936 + 10 = 946$ et $10 \lt 26$.

::: resultat
Le quotient est $36$ et le reste est $10$ : $946 = 26 \times 36 + 10$.
:::

::: attention Erreur fréquente
Donner le quotient $36$ au lieu du reste, ou s'arrêter au reste $16$ sans abaisser le dernier chiffre.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Interpréter le quotient et le reste",
        "partie": _P[3],
        "enonce": r"On range $89$ œufs dans des boîtes de $6$ : $89 = 6 \times 14 + 5$. Associer chaque question à sa réponse.",
        "gauche": [r"Boîtes pleines", r"Boîtes pour ranger tous les œufs", r"Œufs dans la boîte incomplète", r"Places vides dans cette boîte"],
        "droite": [r"$14$", r"$15$", r"$5$", r"$1$"],
        "explication": r"""1. **Les boîtes pleines** : c'est le quotient, $14$ boîtes (figure).
2. **Tout ranger** : il reste $5$ œufs, il faut une boîte de plus, $14 + 1 = 15$ boîtes.
3. **Le reste et les places vides** : la dernière boîte contient $5$ œufs, le reste ; il y a $6 - 5 = 1$ place vide.

::: resultat
Boîtes pleines : $14$ ; boîtes pour tout ranger : $15$ ; œufs dans la boîte incomplète : $5$ ; places vides : $1$.
:::

::: attention Erreur fréquente
Répondre $14$ boîtes quand il faut ranger **tous** les œufs : les $5$ œufs du reste ont besoin d'une boîte de plus.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Encadrer entre deux multiples",
        "partie": _P[1],
        "enonce": r"On divise un nombre entier par $15$ (division euclidienne). Cocher les nombres pour lesquels le quotient est $21$.",
        "choix": [r"$315$", r"$322$", r"$329$", r"$330$", r"$314$"],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Les deux multiples de $15$** : $15 \times 21 = 315$ et $15 \times 22 = 330$.
2. **Le quotient vaut $21$** quand le nombre est entre $315$ (compris) et $330$ (non compris) : c'est le cas de $315$ (reste $0$), $322$ (reste $7$) et $329$ (reste $14$) (figure).
3. **Les autres** : $330 = 15 \times 22$ a pour quotient $22$ ; $314 = 15 \times 20 + 14$ a pour quotient $20$.

::: resultat
Justes : $315$ ; $322$ ; $329$.
:::

::: attention Erreur fréquente
Garder $330$ : son reste serait $15$, égal au diviseur ; on fait alors un groupe de plus et le quotient devient $22$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : après la virgule, multiples, problèmes
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Partager après la virgule",
        "partie": _P[4],
        "enonce": r"On partage $17$ € entre $5$ enfants, au centime près. Combien reçoit chacun ?",
        "choix": [r"$3{,}40$ €", r"$3{,}20$ €", r"$3$ €", r"$3{,}50$ €"],
        "bonne": 0,
        "explication": r"""1. **Les euros entiers** : $17 = 5 \times 3 + 2$ ; chacun reçoit $3$ €, il reste $2$ € (figure).
2. **Continuer après la virgule** : $2$ € font $20$ dixièmes ; $20 \div 5 = 4$ dixièmes chacun, il ne reste rien.
3. **Vérifier** : $3{,}4 \times 5 = 17$.

::: resultat
Chaque enfant reçoit $3{,}40$ €.
:::

::: attention Erreur fréquente
Écrire le reste derrière la virgule, $3{,}20$ € : les $2$ € qui restent doivent encore être partagés entre les $5$ enfants.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Critères de divisibilité",
        "partie": _P[5],
        "enonce": r"Le nombre $7\,390$ est divisible par $2$, par $5$ et par $10$.",
        "reponse": True,
        "explication": r"""1. **Le chiffre des unités** : $7\,390$ se termine par $0$ (figure).
2. **Les critères** : divisible par $2$ si le chiffre des unités est $0$, $2$, $4$, $6$ ou $8$ ; par $5$ s'il est $0$ ou $5$ ; par $10$ s'il est $0$.
3. **Conclure** : le chiffre $0$ vérifie les trois critères ; par exemple, $7\,390 = 10 \times 739$.

::: resultat
Vrai : $7\,390$ est divisible par $2$, par $5$ et par $10$.
:::

::: attention Erreur fréquente
Regarder le premier chiffre ou tout le nombre : pour $2$, $5$ et $10$, seul le **chiffre des unités** compte.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Trouver tous les diviseurs",
        "partie": _P[5],
        "enonce": r"Combien le nombre $28$ a-t-il de diviseurs ?",
        "nature": "nombre",
        "reponses": ["6"],
        "acceptees": ["6"],
        "refusees": ["3", "4", "5", "28"],
        "placeholder": "nombre entier",
        "explication": r"""1. **Tester $1$, $2$, $3$…** : $28 = 1 \times 28 = 2 \times 14 = 4 \times 7$ ; $3$, $5$ et $6$ ne divisent pas $28$ (figure).
2. **S'arrêter** quand les produits se répètent : après $4 \times 7$ viendrait $7 \times 4$.
3. **Écrire la liste** : $1$, $2$, $4$, $7$, $14$ et $28$.

::: resultat
$28$ a $6$ diviseurs : $1$, $2$, $4$, $7$, $14$ et $28$.
:::

::: attention Erreur fréquente
Oublier $1$ et $28$ : tout nombre entier est divisible par $1$ et par lui-même.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Comparer des quotients",
        "partie": _P[4],
        "enonce": r"Ranger ces quotients du plus petit au plus grand.",
        "etapes": [r"$17 \div 8$", r"$11 \div 5$", r"$9 \div 4$", r"$7 \div 3$", r"$12 \div 5$"],
        "explication": r"""1. **Calculer chaque quotient décimal** : $17 \div 8 = 2{,}125$ ; $11 \div 5 = 2{,}2$ ; $9 \div 4 = 2{,}25$ ; $12 \div 5 = 2{,}4$ (figure).
2. **La division qui ne s'arrête pas** : $7 \div 3 = 2{,}333\ldots$, entre $2{,}33$ et $2{,}34$.
3. **Ranger** : $2{,}125 < 2{,}2 < 2{,}25 < 2{,}333\ldots < 2{,}4$.

::: resultat
$17 \div 8 < 11 \div 5 < 9 \div 4 < 7 \div 3 < 12 \div 5$.
:::

::: attention Erreur fréquente
S'arrêter aux quotients entiers : ils valent tous $2$ ; il faut continuer chaque division après la virgule.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Résoudre un problème",
        "partie": _P[6],
        "enonce": r"Zoé lit un livre de $230$ pages, à raison de $12$ pages par jour. Cocher les affirmations justes.",
        "choix": [
            r"Les $19$ premiers jours, elle lit $12$ pages par jour",
            r"Le dernier jour, elle lit $2$ pages",
            r"Il lui faut $20$ jours pour finir le livre",
            r"Elle finit le livre en $19$ jours",
            r"$230$ est un multiple de $12$",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Comprendre** : on connaît la valeur d'une part ($12$ pages) et on cherche le nombre de jours ; on ne coupe pas une page, c'est une division euclidienne.
2. **Calculer** : $12 \times 19 = 228 \le 230 \lt 240 = 12 \times 20$, donc $230 = 12 \times 19 + 2$ (figure).
3. **Interpréter** : $19$ jours de $12$ pages, puis un $20^{e}$ jour pour les $2$ pages restantes ; le reste n'est pas nul, donc $230$ n'est pas un multiple de $12$.

::: resultat
Justes : les $19$ premiers jours, $12$ pages par jour ; le dernier jour, $2$ pages ; $20$ jours en tout.
:::

::: attention Erreur fréquente
Répondre $19$ jours, le quotient : il reste $2$ pages à lire, ce qui demande un jour de plus.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Deux sens, division euclidienne, interpréter",
        "intro": "Reconnaître le sens d'une division, écrire et poser une division euclidienne, interpréter le quotient et le reste.",
        "duree": 6,
        "parties": _P[0:4],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Après la virgule, multiples, problèmes",
        "intro": "Continuer un partage après la virgule, comparer des quotients, reconnaître multiples et diviseurs, résoudre un problème.",
        "duree": 6,
        "parties": _P[4:7],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
