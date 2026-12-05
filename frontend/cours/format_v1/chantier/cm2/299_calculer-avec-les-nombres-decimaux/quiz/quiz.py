# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Calculer avec les nombres décimaux » (CM2, notion 299).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (opérations posées en tableau de rangs avec la virgule en trait épais, retenues et
échanges, chaîne « petite unité », partage rang par rang, tableau de contrôle, chiffres qui changent de rang,
calculs de tête rangés, ticket estimé).
Vérifications : verif_quiz.py (calculs exacts en fractions, tableaux relus chiffre par chiffre, échanges qui gardent
la même quantité, partages refaits, pièges expliqués, appariement unique, ordre unique, données absentes des
sources).
Parties = sections I à VI du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Additionner et soustraire",
    "Multiplier un décimal par un entier",
    "Diviser un décimal par un entier",
    "Multiplier ou diviser par $10$, $100$, $1\\,000$",
    "Calculer de tête",
    "Estimer et vérifier avec l'unité",
]

_CHAPITRE = {
    "notion": 299,
    "titre": "Calculer avec les nombres décimaux",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : poser les opérations
    {
        "id": "s1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Aligner les virgules",
        "partie": _P[0],
        "enonce": r"Calculer $23{,}6 + 9{,}48$.",
        "choix": [r"$33{,}08$", r"$11{,}84$", r"$32{,}08$", r"$33{,}8$"],
        "bonne": 0,
        "explication": r"""1. **Aligner les virgules** : dixièmes sous dixièmes ; on complète $23{,}6$ en $23{,}60$ (figure).
2. **Calculer de droite à gauche** : centièmes $0 + 8 = 8$ ; dixièmes $6 + 4 = 10$, on écrit $0$ et on retient $1$ ; unités $3 + 9 + 1 = 13$, on écrit $3$ et on retient $1$ ; dizaines $2 + 1 = 3$.
3. **Contrôler par une estimation** : $24 + 9 = 33$, proche de $33{,}08$.

::: resultat
$23{,}6 + 9{,}48 = 33{,}08$.
:::

::: attention Erreur fréquente
Coller les nombres à droite (on trouverait $11{,}84$) : ce sont les virgules qu'on aligne, pas les derniers chiffres.
:::""",
        "figure_corrige": "s1_corrige",
    },
    {
        "id": "s2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Retirer un décimal d'un entier",
        "partie": _P[0],
        "enonce": r"$15 - 6{,}37 = 9{,}37$.",
        "reponse": False,
        "explication": r"""1. **Compléter avec des zéros** : $15 = 15{,}00$, pour avoir des centièmes en face des centièmes (figure).
2. **Faire les échanges** : une unité devient $9$ dixièmes et $10$ centièmes, une dizaine devient $10$ unités ; puis $10 - 7 = 3$, $9 - 3 = 6$ et $14 - 6 = 8$.
3. **Contrôler** : $15 - 6{,}37 = 8{,}63$ et $8{,}63 + 6{,}37 = 15$.

::: resultat
Faux : $15 - 6{,}37 = 8{,}63$.
:::

::: attention Erreur fréquente
Retirer seulement les unités ($15 - 6 = 9$) et recopier $37$ : les centièmes doivent eux aussi être retirés, avec des échanges.
:::""",
        "figure_corrige": "s2_corrige",
    },
    {
        "id": "s3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Passer par les centimes",
        "partie": _P[1],
        "enonce": r"Un cahier coûte $2{,}85\ \text{€}$. Combien coûtent $6$ cahiers, en euros ?",
        "nature": "nombre",
        "reponses": ["17.1"],
        "acceptees": ["17,1", "17.1", "17,10"],
        "refusees": ["1710", "8,85", "12,85"],
        "placeholder": "prix en euros",
        "explication": r"""1. **Passer aux centimes** : $2{,}85\ \text{€}$, c'est $285$ centimes (figure).
2. **Multiplier des entiers** : $285 \times 6 = 1\,710$ centimes.
3. **Revenir aux euros** : $1\,710$ centimes, c'est $17{,}10\ \text{€}$. Estimation : $3 \times 6 = 18$, c'est proche.

::: resultat
$6$ cahiers coûtent $17{,}10\ \text{€}$.
:::

::: attention Erreur fréquente
Oublier de revenir aux euros ($1\,710$) ou ne multiplier que les euros ($12{,}85$) : tout le prix est multiplié, puis on revient à l'unité de départ.
:::""",
        "figure_corrige": "s3_corrige",
    },
    {
        "id": "s4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Partager jusqu'au reste nul",
        "partie": _P[2],
        "enonce": r"$27{,}3 \div 6 = 4{,}55$.",
        "reponse": True,
        "explication": r"""1. **Partager les unités** : $27 = 6 \times 4 + 3$ ; on écrit $4$, puis la virgule (figure).
2. **Continuer dans les rangs décimaux** : $3$ unités et $3$ dixièmes font $33$ dixièmes, et $33 = 6 \times 5 + 3$ ; puis $3$ dixièmes font $30$ centièmes, et $30 = 6 \times 5$.
3. **Contrôler** : $4{,}55 \times 6 = 27{,}3$.

::: resultat
Vrai : $27{,}3 \div 6 = 4{,}55$.
:::

::: attention Erreur fréquente
S'arrêter aux dixièmes : il reste encore $3$ dixièmes, qu'on échange contre $30$ centièmes pour continuer le partage.
:::""",
        "figure_corrige": "s4_corrige",
    },
    {
        "id": "s5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Contrôler par l'opération inverse",
        "partie": _P[2],
        "enonce": r"Cocher les égalités justes.",
        "choix": [r"$0{,}56 \div 8 = 0{,}07$",
                  r"$5{,}4 \div 9 = 6$",
                  r"$3{,}15 \times 6 = 18{,}9$",
                  r"$11{,}2 \div 7 = 1{,}6$",
                  r"$1{,}75 \times 4 = 0{,}7$"],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Contrôler par l'opération inverse** : la multiplication défait la division, et la division défait la multiplication (figure).
2. **Les justes** : $0{,}07 \times 8 = 0{,}56$ ; $315 \times 6 = 1\,890$ centièmes, soit $18{,}9$ ; $1{,}6 \times 7 = 11{,}2$.
3. **Les fausses** : $0{,}6 \times 9 = 5{,}4$, donc $5{,}4 \div 9 = 0{,}6$ ; $175 \times 4 = 700$ centièmes, donc $1{,}75 \times 4 = 7$.

::: resultat
Justes : $0{,}56 \div 8 = 0{,}07$ ; $3{,}15 \times 6 = 18{,}9$ ; $11{,}2 \div 7 = 1{,}6$.
:::

::: attention Erreur fréquente
Oublier la valeur des rangs : $5{,}4$ partagé en $9$ donne moins que $1$, puisque $5{,}4$ est plus petit que $9$.
:::""",
        "figure_corrige": "s5_corrige",
    },
    # ================================================================ quiz 2 : rangs, calcul de tête, vérifier
    {
        "id": "t1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Multiplier par cent",
        "partie": _P[3],
        "enonce": r"$0{,}38 \times 100 = 0{,}3800$.",
        "reponse": False,
        "explication": r"""1. **Des zéros à droite ne changent rien** : $0{,}3800 = 0{,}38$ (figure).
2. **Multiplier par $100$** : chaque chiffre avance de deux rangs vers la gauche ; le $3$ des dixièmes devient $3$ dizaines, le $8$ des centièmes devient $8$ unités.
3. **Conclure** : $0{,}38 \times 100 = 38$.

::: resultat
Faux : $0{,}38 \times 100 = 38$.
:::

::: attention Erreur fréquente
Écrire deux zéros à la fin, comme pour un entier : avec un décimal, ce sont les chiffres qui changent de rang.
:::""",
        "figure_corrige": "t1_corrige",
    },
    {
        "id": "t2",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Les chiffres changent de rang",
        "partie": _P[3],
        "enonce": r"Associer chaque calcul à son résultat.",
        "gauche": [r"$6{,}05 \times 10$", r"$6{,}05 \div 10$", r"$6{,}05 \times 1\,000$", r"$6{,}05 \times 100$"],
        "droite": [r"$60{,}5$", r"$0{,}605$", r"$6\,050$", r"$605$"],
        "explication": r"""1. **Multiplier** : les chiffres avancent vers la gauche, d'un rang pour $10$, de deux pour $100$, de trois pour $1\,000$ (figure).
2. **Calculer** : $6{,}05 \times 10 = 60{,}5$ ; $6{,}05 \times 100 = 605$ ; $6{,}05 \times 1\,000 = 6\,050$.
3. **Diviser** : les chiffres reculent d'un rang vers la droite : $6{,}05 \div 10 = 0{,}605$, plus petit que $6{,}05$.

::: resultat
$6{,}05 \times 10$ : $60{,}5$. $6{,}05 \div 10$ : $0{,}605$. $6{,}05 \times 1\,000$ : $6\,050$. $6{,}05 \times 100$ : $605$.
:::

::: attention Erreur fréquente
Oublier le zéro du milieu : $6{,}05 \times 10$ vaut $60{,}5$, pas $65$ ; ce zéro garde sa place entre le $6$ et le $5$.
:::""",
        "figure_corrige": "t2_corrige",
    },
    {
        "id": "t3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Calculer de tête et ranger",
        "partie": _P[4],
        "enonce": r"Calculer de tête chaque résultat, puis ranger du plus petit au plus grand.",
        "etapes": [r"$36 \div 8$", r"La moitié de $15.$", r"$1{,}6 \times 5$", r"$6{,}6 + 1{,}7$", r"Le double de $4{,}45.$"],
        "explication": r"""1. **Des moitiés** : $36 \div 8$, c'est trois moitiés successives : $18$, puis $9$, puis $4{,}5$ ; la moitié de $15$ est $7 + 0{,}5 = 7{,}5$ (figure).
2. **Multiplier par $5$, additionner des dixièmes** : $1{,}6 \times 10 = 16$, puis la moitié : $8$ ; $66 + 17 = 83$ dixièmes, soit $8{,}3$.
3. **Doubler, puis ranger** : le double de $4{,}45$ est $8{,}9$ ; $4{,}5 < 7{,}5 < 8 < 8{,}3 < 8{,}9$.

::: resultat
$36 \div 8 = 4{,}5$ ; la moitié de $15$ vaut $7{,}5$ ; $1{,}6 \times 5 = 8$ ; $6{,}6 + 1{,}7 = 8{,}3$ ; le double de $4{,}45$ vaut $8{,}9$.
:::

::: attention Erreur fréquente
Prendre $7$ pour la moitié de $15$ : la moitié d'un nombre impair est décimale ; c'est $7{,}5$.
:::""",
        "figure_corrige": "t3_corrige",
    },
    {
        "id": "t4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Multiplier par cinq",
        "partie": _P[4],
        "enonce": r"$7{,}6 \times 5 = 38$.",
        "reponse": True,
        "explication": r"""1. **Multiplier par $5$, c'est multiplier par $10$, puis prendre la moitié** : $5$ est la moitié de $10$ (figure).
2. **Multiplier par $10$** : $7{,}6 \times 10 = 76$.
3. **Prendre la moitié** : $76 \div 2 = 38$. Estimation : $8 \times 5 = 40$, c'est proche.

::: resultat
Vrai : $7{,}6 \times 5 = 38$.
:::

::: attention Erreur fréquente
Multiplier seulement les unités ($7 \times 5$) : les $6$ dixièmes comptent aussi, ils ajoutent $3$.
:::""",
        "figure_corrige": "t4_corrige",
    },
    {
        "id": "t5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Un ticket de caisse",
        "partie": _P[5],
        "enonce": r"On achète trois classeurs à $3{,}95\ \text{€}$ et deux trousses à $6{,}9\ \text{€}$. Combien paie-t-on en tout, en euros ?",
        "nature": "nombre",
        "reponses": ["25.65"],
        "acceptees": ["25,65", "25.65"],
        "refusees": ["10,85", "18,75", "2565"],
        "placeholder": "prix en euros",
        "explication": r"""1. **Estimer** : $3 \times 4 + 2 \times 7 = 26$ ; on attend environ $26\ \text{€}$ (figure).
2. **Calculer chaque achat** : $395 \times 3 = 1\,185$ centimes, soit $11{,}85\ \text{€}$ ; $69 \times 2 = 138$ dixièmes, soit $13{,}8\ \text{€}$.
3. **Additionner et comparer** : $11{,}85 + 13{,}8 = 25{,}65$ ; c'est proche de l'estimation.

::: resultat
On paie $25{,}65\ \text{€}$.
:::

::: attention Erreur fréquente
Additionner un seul classeur et une seule trousse ($10{,}85\ \text{€}$) : chaque prix doit être multiplié par le nombre d'articles.
:::""",
        "figure_corrige": "t5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Poser les opérations avec des décimaux",
        "intro": "Additionner et soustraire en alignant les virgules, multiplier un décimal par un entier en passant par une petite unité, diviser jusqu'au reste nul.",
        "duree": 7,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("s1", "s2", "s3", "s4", "s5")],
    },
    {
        "titre": "Rangs, calcul de tête et vérification",
        "intro": "Multiplier ou diviser par 10, 100, 1 000, calculer de tête avec des moitiés et des doubles, estimer puis vérifier avec l'unité.",
        "duree": 7,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("t1", "t2", "t3", "t4", "t5")],
    },
]}
