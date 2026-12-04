# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Calculer avec les décimaux » (6e, notion 131).

Format : format_v1/QUIZ.md ; de la 6e au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours (consignes
des 03 et 04/12), puis l'épreuve de synthèse (exercice.py).
Figures : figures/figures.py (additions, soustractions, multiplications et divisions posées dans le style du cours,
tableaux de numération où les chiffres avancent ou reculent, tableaux de calculs, schéma en barres d'un achat).
Vérifications : verif_quiz.py (tous les calculs refaits en nombres décimaux exacts, opérations posées relues chiffre
par chiffre, appariements et rangements uniques).
Parties = sections I à VII du cours (cours_134.txt) ; quiz _P[0:4] et _P[4:7].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_131", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 131,
    "titre": "Calculer avec les décimaux",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : additionner, multiplier
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Additionner des décimaux",
        "partie": _P[0],
        "enonce": r"Combien vaut $24{,}7 + 8{,}56$ ?",
        "choix": [r"$33{,}26$", r"$32{,}63$", r"$11{,}03$", r"$32{,}26$"],
        "bonne": 0,
        "explication": r"""1. **Poser virgule sous virgule** : on écrit $24{,}70$ pour avoir deux chiffres après la virgule, puis $8{,}56$ en dessous (figure).
2. **Additionner de droite à gauche** : centièmes $0 + 6 = 6$ ; dixièmes $7 + 5 = 12$, on écrit $2$ et on retient $1$ ; unités $4 + 8 + 1 = 13$, on écrit $3$ et on retient $1$ ; dizaines $2 + 1 = 3$.
3. **Contrôler** : ordre de grandeur $25 + 9 = 34$, proche de $33{,}26$.

::: resultat
$24{,}7 + 8{,}56 = 33{,}26$.
:::

::: attention Erreur fréquente
Aligner les nombres à droite comme des entiers, $247 + 856$ : on trouve $11{,}03$, très loin de l'ordre de grandeur $34$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Multiplier par 100",
        "partie": _P[1],
        "enonce": r"$4{,}9 \times 100 = 4{,}900$.",
        "reponse": False,
        "explication": r"""1. **La règle** : multiplier par $100$, c'est faire avancer chaque chiffre de $2$ rangs vers la gauche (figure).
2. **Appliquer** : les $4$ unités deviennent $4$ centaines, les $9$ dixièmes deviennent $9$ dizaines ; on écrit $0$ aux unités.
3. **Conclure** : $4{,}9 \times 100 = 490$ ; or $4{,}900 = 4{,}9$, le nombre n'a pas changé.

::: resultat
Faux : $4{,}9 \times 100 = 490$.
:::

::: attention Erreur fréquente
« Ajouter deux zéros » à la fin, comme pour un entier : pour un décimal, cela ne change rien, $4{,}900 = 4{,}9$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Diviser par 1 000",
        "partie": _P[1],
        "enonce": r"Une pile de $1\,000$ feuilles de papier mesure $108$ mm de haut. Quelle est l'épaisseur d'une feuille, en mm ?",
        "nature": "nombre",
        "reponses": ["0,108"],
        "acceptees": ["0,108", "0.108"],
        "refusees": ["1,08", "10,8", "0,0108", "108000"],
        "placeholder": "nombre à virgule",
        "explication": r"""1. **Le calcul** : les $1\,000$ feuilles ont la même épaisseur, donc une feuille mesure $108 \div 1\,000$ mm.
2. **Diviser par $1\,000$** : chaque chiffre recule de $3$ rangs vers la droite ; la centaine devient $1$ dixième, les $8$ unités deviennent $8$ millièmes (figure).
3. **Écrire et contrôler** : $108 \div 1\,000 = 0{,}108$ ; contrôle, $0{,}108 \times 1\,000 = 108$.

::: resultat
Une feuille a une épaisseur de $0{,}108$ mm.
:::

::: attention Erreur fréquente
Ne reculer que d'un ou deux rangs, ce qui donne $10{,}8$ ou $1{,}08$ : diviser par $1\,000$, c'est reculer de $3$ rangs, autant que de zéros dans $1\,000$.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Multiplier par 0,1 ; 0,01 ; 0,001",
        "partie": _P[2],
        "enonce": r"Associer chaque calcul à son résultat.",
        "gauche": [r"$6{,}9 \times 0{,}1$", r"$6{,}9 \times 0{,}01$", r"$6{,}9 \times 0{,}001$", r"$6{,}9 \times 10$"],
        "droite": [r"$0{,}69$", r"$0{,}069$", r"$0{,}006\,9$", r"$69$"],
        "explication": r"""1. **La règle** : multiplier par $0{,}1$, $0{,}01$, $0{,}001$, c'est diviser par $10$, $100$, $1\,000$ ; chaque chiffre recule de $1$, $2$ ou $3$ rangs (figure).
2. **Appliquer** : $6{,}9 \times 0{,}1 = 0{,}69$ ; $6{,}9 \times 0{,}01 = 0{,}069$ ; $6{,}9 \times 0{,}001 = 0{,}006\,9$.
3. **Ne pas confondre** : $6{,}9 \times 10 = 69$, les chiffres avancent d'un rang ; multiplier par $10$ agrandit, multiplier par $0{,}1$ rend plus petit.

::: resultat
$6{,}9 \times 0{,}1 = 0{,}69$ ; $6{,}9 \times 0{,}01 = 0{,}069$ ; $6{,}9 \times 0{,}001 = 0{,}006\,9$ ; $6{,}9 \times 10 = 69$.
:::

::: attention Erreur fréquente
Croire que multiplier rend toujours plus grand : multiplier par un nombre plus petit que $1$ donne un résultat plus petit, $0{,}69 < 6{,}9$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Multiplier deux décimaux",
        "partie": _P[3],
        "enonce": r"Cocher les égalités justes.",
        "choix": [
            r"$1{,}4 \times 0{,}6 = 0{,}84$",
            r"$2{,}5 \times 0{,}8 = 2$",
            r"$3{,}2 \times 1{,}1 = 3{,}52$",
            r"$0{,}6 \times 0{,}4 = 2{,}4$",
            r"$1{,}5 \times 0{,}06 = 0{,}9$",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Multiplier sans les virgules** : $14 \times 6 = 84$ ; $25 \times 8 = 200$ ; $32 \times 11 = 352$ ; $6 \times 4 = 24$ ; $15 \times 6 = 90$ (figure).
2. **Compter les chiffres après la virgule** dans les deux facteurs réunis : $1 + 1 = 2$ pour $1{,}4 \times 0{,}6$, $2{,}5 \times 0{,}8$, $3{,}2 \times 1{,}1$ et $0{,}6 \times 0{,}4$ ; $1 + 2 = 3$ pour $1{,}5 \times 0{,}06$.
3. **Placer la virgule** : $0{,}84$ ; $2{,}00 = 2$ ; $3{,}52$ ; $0{,}24$ et non $2{,}4$ ; $0{,}090 = 0{,}09$ et non $0{,}9$.

::: resultat
Justes : $1{,}4 \times 0{,}6 = 0{,}84$ ; $2{,}5 \times 0{,}8 = 2$ ; $3{,}2 \times 1{,}1 = 3{,}52$.
:::

::: attention Erreur fréquente
Ne compter que les chiffres après la virgule d'un seul facteur : $0{,}6 \times 0{,}4$ en demande $2$, d'où $0{,}24$. Contrôle : le produit de deux nombres plus petits que $1$ est plus petit que $1$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : diviser, calculer de tête, résoudre
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Diviser par un entier",
        "partie": _P[4],
        "enonce": r"Combien vaut $8{,}52 \div 4$ ?",
        "choix": [r"$2{,}13$", r"$21{,}3$", r"$2{,}013$", r"$0{,}213$"],
        "bonne": 0,
        "explication": r"""1. **Diviser la partie entière** : $8 \div 4 = 2$, reste $0$ (figure).
2. **Abaisser les dixièmes et écrire la virgule au quotient** : $5 \div 4 = 1$, reste $1$ ; on abaisse les centièmes, $12 \div 4 = 3$, reste $0$.
3. **Vérifier** : $2{,}13 \times 4 = 8{,}52$.

::: resultat
$8{,}52 \div 4 = 2{,}13$.
:::

::: attention Erreur fréquente
Oublier la virgule au quotient au moment d'abaisser les dixièmes : on écrit $213$ ou $21{,}3$. L'ordre de grandeur $8 \div 4 = 2$ montre que le quotient est proche de $2$.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Multiplier par 5 de tête",
        "partie": _P[5],
        "enonce": r"De tête : $4{,}6 \times 5 = 23$.",
        "reponse": True,
        "explication": r"""1. **L'astuce** : multiplier par $5$, c'est multiplier par $10$ puis prendre la moitié, car $5$ est la moitié de $10$ (figure).
2. **Multiplier par $10$** : $4{,}6 \times 10 = 46$.
3. **Prendre la moitié** : $46 \div 2 = 23$.

::: resultat
Vrai : $4{,}6 \times 5 = 23$.
:::

::: attention Erreur fréquente
Ne multiplier que la partie entière, $4 \times 5 = 20$, en oubliant les $6$ dixièmes : $0{,}6 \times 5 = 3$, et $20 + 3 = 23$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Diviser en ajoutant des zéros",
        "partie": _P[4],
        "enonce": r"Combien vaut $7{,}8 \div 4$ ? Donner le quotient exact.",
        "nature": "nombre",
        "reponses": ["1,95"],
        "acceptees": ["1,95", "1.95"],
        "refusees": ["1,9", "19,5", "0,195", "2"],
        "placeholder": "nombre à virgule",
        "explication": r"""1. **Diviser la partie entière** : $7 \div 4 = 1$, reste $3$ (figure).
2. **Abaisser les dixièmes, écrire la virgule** : $38 \div 4 = 9$, reste $2$.
3. **Ajouter un zéro** : le reste n'est pas nul, on écrit $7{,}80$ et on abaisse ce $0$ ; $20 \div 4 = 5$, reste $0$. Vérification : $1{,}95 \times 4 = 7{,}8$.

::: resultat
$7{,}8 \div 4 = 1{,}95$.
:::

::: attention Erreur fréquente
S'arrêter alors qu'il reste $2$ : $1{,}9$ n'est pas le quotient exact, car $1{,}9 \times 4 = 7{,}6$. On ajoute des zéros tant que le reste n'est pas nul.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Calculer de tête et comparer",
        "partie": _P[5],
        "enonce": r"Calculer de tête, puis ranger ces calculs du plus petit résultat au plus grand.",
        "etapes": [r"$8{,}8 \times 0{,}1$", r"$8{,}8 \times 0{,}25$", r"$8{,}8 \times 0{,}5$", r"$8{,}8 + 9{,}9$", r"$8{,}8 \times 5$"],
        "explication": r"""1. **Diviser par $10$, $2$ ou $4$** : $8{,}8 \times 0{,}1 = 0{,}88$ ; $\times 0{,}5$, c'est la moitié, $4{,}4$ ; $\times 0{,}25$, c'est le quart, $2{,}2$ (figure).
2. **Les deux autres** : $8{,}8 \times 5 = 88 \div 2 = 44$ ; $8{,}8 + 9{,}9 = 8{,}8 + 10 - 0{,}1 = 18{,}7$.
3. **Ranger** : $0{,}88 < 2{,}2 < 4{,}4 < 18{,}7 < 44$.

::: resultat
$8{,}8 \times 0{,}1 < 8{,}8 \times 0{,}25 < 8{,}8 \times 0{,}5 < 8{,}8 + 9{,}9 < 8{,}8 \times 5$.
:::

::: attention Erreur fréquente
Confondre $\times 0{,}5$ et $\times 5$ : multiplier par $0{,}5$, c'est prendre la moitié, $4{,}4$ ; multiplier par $5$ donne dix fois plus, $44$.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Résoudre un problème d'achat",
        "partie": _P[6],
        "enonce": r"Mia achète $6$ roses à $1{,}45$ € l'une et paie avec un billet de $10$ € (figure). Cocher les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"Les $6$ roses coûtent $8{,}70$ €",
            r"Mia reçoit $1{,}30$ € de monnaie",
            r"Un ordre de grandeur de la dépense est $6 \times 1{,}5 = 9$ €",
            r"Les $6$ roses coûtent $7{,}45$ €",
            r"Avec $10$ €, Mia pourrait acheter $7$ roses",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Calculer la dépense** : $6$ fois $1{,}45$ €, soit $6 \times 1{,}45 = 8{,}70$ € ; ordre de grandeur $6 \times 1{,}5 = 9$ € (figure).
2. **La monnaie** : $10 - 8{,}70 = 1{,}30$ € ; contrôle, $8{,}70 + 1{,}30 = 10$.
3. **Les affirmations fausses** : $7{,}45$ € vient de l'addition $6 + 1{,}45$ au lieu d'une multiplication ; $7$ roses coûteraient $8{,}70 + 1{,}45 = 10{,}15$ €, plus que $10$ €.

::: resultat
Justes : les $6$ roses coûtent $8{,}70$ € ; Mia reçoit $1{,}30$ € ; l'ordre de grandeur $9$ €.
:::

::: attention Erreur fréquente
Additionner le nombre de roses et le prix d'une rose : « $6$ roses à $1{,}45$ € l'une » se traduit par une multiplication.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Additionner, multiplier",
        "intro": "Poser une addition, multiplier et diviser par 10, 100, 1 000, multiplier par 0,1 ; 0,01 ; 0,001, multiplier deux décimaux.",
        "duree": 6,
        "parties": _P[0:4],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Diviser, calculer de tête, résoudre",
        "intro": "Diviser un décimal par un entier, calculer de tête avec les bonnes astuces, résoudre un problème d'achat.",
        "duree": 6,
        "parties": _P[4:7],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
