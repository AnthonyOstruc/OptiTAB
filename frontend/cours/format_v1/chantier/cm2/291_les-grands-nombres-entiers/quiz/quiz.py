# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Les grands nombres entiers » (CM2, notion 291).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (tableaux de numération, échanges, demi-droites graduées).
Vérifications : verif_quiz.py (nombres recalculés, lectures en lettres recomposées, décompositions recalculées,
comparaisons et rangements testés, encadrements et graduations recalculés, appariement unique, chiffres des tableaux relus).
Parties = sections I à VI du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Lire et écrire par classes",
    "La valeur d'un chiffre",
    "Décomposer et recomposer",
    "Comparer et ranger",
    "Encadrer et intercaler",
    "Demi-droite graduée",
]

_CHAPITRE = {
    "notion": 291,
    "titre": "Les grands nombres entiers",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : lire, écrire, décomposer
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Écrire un nombre dicté",
        "partie": _P[0],
        "enonce": r"Comment s'écrit en chiffres le nombre « trente millions quatre cent mille dix-sept » ? Le tableau de numération peut aider (figure).",
        "figure": "c1_enonce",
        "choix": [r"$30\,400\,017$", r"$3\,400\,017$", r"$30\,417$", r"$30\,400\,170$"],
        "bonne": 0,
        "explication": r"""1. **La classe des millions** : « trente millions » : on écrit $30$ dans la classe des millions (figure).
2. **La classe des milliers** : « quatre cent mille » : on écrit $400$ dans la classe des milliers.
3. **La classe des unités simples** : « dix-sept » s'écrit $017$, car une classe placée à droite d'une autre a toujours trois chiffres. On obtient $30\,400\,017$.

::: resultat
« Trente millions quatre cent mille dix-sept » s'écrit $30\,400\,017$.
:::

::: attention Erreur fréquente
Oublier les zéros qui gardent les places : $30\,417$ n'a que cinq chiffres et se lit « trente mille quatre cent dix-sept ».
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Lire un grand nombre",
        "partie": _P[0],
        "enonce": r"Le nombre $607\,040\,009$ (figure) se lit « six cent sept millions quarante mille neuf ».",
        "figure": "c2_enonce",
        "reponse": True,
        "explication": r"""1. **Repérer les classes** : on groupe les chiffres par trois en partant de la droite : $607$, puis $040$, puis $009$ (figure).
2. **Lire chaque classe** : $607$ millions : « six cent sept millions » ; $040$ milliers : « quarante mille » ; $009$ : « neuf ».
3. **Mettre bout à bout** : « six cent sept millions quarante mille neuf ». Les zéros ne se disent pas, mais ils gardent les places.

::: resultat
Vrai : $607\,040\,009$ se lit « six cent sept millions quarante mille neuf ».
:::

::: attention Erreur fréquente
Lire « quarante » dans la mauvaise classe : $040$ est dans la classe des milliers, donc on dit « quarante mille ».
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le nombre de milliers",
        "partie": _P[1],
        "enonce": r"Dans le nombre $58\,213\,964$ (figure), quel est le **nombre** de milliers ?",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["58213"],
        "acceptees": ["58213", "58 213"],
        "refusees": ["3", "213", "58", "964"],
        "placeholder": "nombre",
        "unite": "milliers",
        "explication": r"""1. **Chiffre ou nombre ?** : le **chiffre** des milliers est un seul chiffre, ici $3$ ; la question demande le **nombre** de milliers (figure).
2. **Cacher les trois derniers chiffres** : on cache $964$, la classe des unités simples ; il reste $58\,213$.
3. **Contrôler** : $58\,213 \times 1\,000 + 964 = 58\,213\,964$.

::: resultat
Le nombre $58\,213\,964$ contient $58\,213$ milliers.
:::

::: attention Erreur fréquente
Donner le chiffre des milliers ($3$) ou la seule classe des milliers ($213$) : il faut compter aussi les milliers contenus dans les millions.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Faire un échange",
        "partie": _P[2],
        "enonce": r"Léonie a $5$ millions, $1\,030$ milliers et $26$ unités (figure). Elle dit que cela fait $51\,030\,026$.",
        "figure": "c4_enonce",
        "reponse": False,
        "explication": r"""1. **Échanger** : $1\,030$ milliers, c'est $1\,000$ milliers et $30$ milliers ; or $1\,000$ milliers font $1$ million (figure).
2. **Regrouper** : $5 + 1 = 6$ millions, puis $30$ milliers et $26$ unités.
3. **Écrire le nombre** : $6\,000\,000 + 30\,000 + 26 = 6\,030\,026$.

::: resultat
Faux : cela fait $6\,030\,026$, et non $51\,030\,026$.
:::

::: attention Erreur fréquente
Coller les morceaux les uns à côté des autres : une classe a trois chiffres au plus ; au-delà de $999$ milliers, on échange d'abord $1\,000$ milliers contre $1$ million.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "associer",
        "niveau": "Approfondissement",
        "theme": "Recomposer des nombres",
        "partie": _P[2],
        "enonce": r"Associer chaque décomposition au nombre qu'elle donne.",
        "gauche": [r"$8 \times 1\,000\,000 + 3 \times 10\,000 + 7 \times 10$", r"$8 \times 1\,000\,000 + 3 \times 100\,000 + 7 \times 10$",
                   r"$8 \times 10\,000\,000 + 3 \times 10\,000 + 7$", r"$80 \times 1\,000 + 3 \times 100 + 7$"],
        "droite": [r"$8\,030\,070$", r"$8\,300\,070$", r"$80\,030\,007$", r"$80\,307$"],
        "explication": r"""1. **Calculer chaque produit** : $8 \times 1\,000\,000 = 8\,000\,000$ ; $3 \times 10\,000 = 30\,000$ ; $3 \times 100\,000 = 300\,000$ ; $8 \times 10\,000\,000 = 80\,000\,000$ ; $80 \times 1\,000 = 80\,000$.
2. **Placer chaque chiffre à son rang** : les rangs vides reçoivent des zéros (figure).
3. **Lire les nombres** : $8\,030\,070$ ; $8\,300\,070$ ; $80\,030\,007$ ; $80\,307$.

::: resultat
$8 \times 1\,000\,000 + 3 \times 10\,000 + 7 \times 10 = 8\,030\,070$ ; $8 \times 1\,000\,000 + 3 \times 100\,000 + 7 \times 10 = 8\,300\,070$ ; $8 \times 10\,000\,000 + 3 \times 10\,000 + 7 = 80\,030\,007$ ; $80 \times 1\,000 + 3 \times 100 + 7 = 80\,307$.
:::

::: attention Erreur fréquente
Écrire les chiffres $8$, $3$ et $7$ côte à côte sans regarder les rangs : chaque rang vide doit recevoir un zéro.
:::""",
        "figure_corrige": "c5_corrige",
    },
    # ================================================================ quiz 2 : comparer, encadrer, graduer
    {
        "id": "d1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le plus grand nombre",
        "partie": _P[3],
        "enonce": r"Quatre vidéos ont été regardées $7\,089\,500$ fois, $7\,098\,050$ fois, $7\,090\,850$ fois et $798\,500$ fois. Quel est le plus grand de ces nombres ?",
        "choix": [r"$7\,098\,050$", r"$7\,089\,500$", r"$7\,090\,850$", r"$798\,500$"],
        "bonne": 0,
        "explication": r"""1. **Compter les chiffres** : $798\,500$ n'a que six chiffres : c'est le plus petit ; les trois autres en ont sept (figure).
2. **Comparer de gauche à droite** : les millions et les centaines de mille sont les mêmes ; aux dizaines de mille, $8 < 9$ : $7\,089\,500$ est battu.
3. **Le premier rang différent décide** : entre $7\,098\,050$ et $7\,090\,850$, aux milliers, $8 > 0$, donc $7\,098\,050 > 7\,090\,850$.

::: resultat
Le plus grand nombre est $7\,098\,050$.
:::

::: attention Erreur fréquente
Choisir $798\,500$ parce qu'il commence par $7$ puis $9$ : il a un chiffre de moins, il est donc plus petit que tous les nombres de sept chiffres.
:::""",
        "figure_corrige": "d1_corrige",
    },
    {
        "id": "d2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un encadrement",
        "partie": _P[4],
        "enonce": r"Sacha écrit : « $4\,000\,000 < 4\,926\,000 < 5\,000\,000$ est un encadrement de $4\,926\,000$ à la centaine de mille. »",
        "reponse": False,
        "explication": r"""1. **Regarder les bornes** : $4\,000\,000$ et $5\,000\,000$ sont deux millions qui se suivent : c'est un encadrement au million (figure).
2. **À la centaine de mille** : on garde $4$ millions et $9$ centaines de mille, puis des zéros : $4\,900\,000$ ; on ajoute une centaine de mille : $5\,000\,000$.
3. **Écrire le bon encadrement** : $4\,900\,000 < 4\,926\,000 < 5\,000\,000$.

::: resultat
Faux : c'est un encadrement au million ; à la centaine de mille, $4\,900\,000 < 4\,926\,000 < 5\,000\,000$.
:::

::: attention Erreur fréquente
Ne pas regarder l'écart entre les bornes : deux bornes séparées d'un million donnent un encadrement au million, pas à la centaine de mille.
:::""",
        "figure_corrige": "d2_corrige",
    },
    {
        "id": "d3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Les spectateurs des stades",
        "partie": _P[3],
        "enonce": r"Le tableau donne le nombre de spectateurs de quatre stades sur une saison (figure). Ranger ces nombres dans l'ordre croissant.",
        "figure": "d3_enonce",
        "etapes": [r"$998\,700$", r"$1\,205\,400$", r"$1\,250\,040$", r"$1\,250\,400$"],
        "explication": r"""1. **Compter les chiffres** : $998\,700$ a six chiffres : c'est le plus petit, même s'il commence par des $9$ (figure).
2. **Comparer les nombres de sept chiffres** : $1\,205\,400$ a $0$ dizaine de mille, les deux autres en ont $5$ : c'est le plus petit des trois.
3. **Départager les deux derniers** : $1\,250\,040$ et $1\,250\,400$ ne diffèrent qu'aux centaines : $0 < 4$, donc $1\,250\,040 < 1\,250\,400$.

::: resultat
$998\,700 < 1\,205\,400 < 1\,250\,040 < 1\,250\,400$.
:::

::: attention Erreur fréquente
Ranger d'après le premier chiffre ($9$ contre $1$) sans compter les chiffres : un nombre de six chiffres est toujours plus petit qu'un nombre de sept chiffres.
:::""",
        "figure_corrige": "d3_corrige",
    },
    {
        "id": "d4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Intercaler un entier",
        "partie": _P[4],
        "enonce": r"Il existe un seul nombre entier strictement compris entre $4\,999\,999$ et $5\,000\,001$.",
        "reponse": True,
        "explication": r"""1. **Le nombre qui suit** : $4\,999\,999 + 1 = 5\,000\,000$ ; les six chiffres $9$ deviennent des zéros (figure).
2. **Le nombre d'après** : $5\,000\,000 + 1 = 5\,000\,001$, c'est l'autre borne.
3. **Conclure** : entre les deux bornes, il n'y a qu'un entier, $5\,000\,000$.

::: resultat
Vrai : le seul entier strictement compris entre $4\,999\,999$ et $5\,000\,001$ est $5\,000\,000$.
:::

::: attention Erreur fréquente
Croire qu'il y a beaucoup d'entiers entre deux grands nombres : ici, les bornes ne sont séparées que de $2$.
:::""",
        "figure_corrige": "d4_corrige",
    },
    {
        "id": "d5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Lire une demi-droite graduée",
        "partie": _P[5],
        "enonce": r"Sur cette demi-droite graduée, les intervalles ont tous la même longueur (figure). Cocher les affirmations justes.",
        "figure": "d5_enonce",
        "choix": [r"Le pas de la graduation vaut $250\,000$.",
                  r"Le pas de la graduation vaut $200\,000$.",
                  r"Le point E repère $14\,500\,000$.",
                  r"Le point F repère $15\,600\,000$.",
                  r"Le trait qui suit $15\,000\,000$ repère $15\,250\,000$."],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Trouver le pas** : de $14\,000\,000$ à $15\,000\,000$, il y a $4$ intervalles (et $5$ traits) : $1\,000\,000 \div 4 = 250\,000$ (figure).
2. **Lire E** : E est $2$ pas après $14\,000\,000$ : $14\,000\,000 + 2 \times 250\,000 = 14\,500\,000$.
3. **Lire F et le trait suivant** : F est $3$ pas après $15\,000\,000$ : $15\,000\,000 + 3 \times 250\,000 = 15\,750\,000$, et non $15\,600\,000$ ; le trait qui suit $15\,000\,000$ repère $15\,000\,000 + 250\,000 = 15\,250\,000$.

::: resultat
Justes : le pas vaut $250\,000$ ; E repère $14\,500\,000$ ; le trait qui suit $15\,000\,000$ repère $15\,250\,000$.
:::

::: attention Erreur fréquente
Diviser par le nombre de traits ($5$) au lieu du nombre d'intervalles ($4$) : on trouve alors un pas de $200\,000$, et F semble repérer $15\,600\,000$.
:::""",
        "figure_corrige": "d5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Lire, écrire et décomposer",
        "intro": "Lire et écrire les grands nombres classe par classe, trouver la valeur d'un chiffre, décomposer, recomposer et faire des échanges.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    {
        "titre": "Comparer, encadrer et graduer",
        "intro": "Comparer et ranger les grands nombres, les encadrer au bon rang, intercaler un entier et lire une demi-droite graduée.",
        "duree": 6,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("d1", "d2", "d3", "d4", "d5")],
    },
]}
