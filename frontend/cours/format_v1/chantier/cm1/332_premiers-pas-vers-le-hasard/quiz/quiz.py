# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Premiers pas vers le hasard » (CM1, notion 332).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (roues à secteurs égaux ou à zones inégales, sacs de jetons et de boules, faces d'un dé,
segment de l'impossible au certain, groupes « pour » et « contre »).
Vérifications : verif_quiz.py (issues relistées sans doublon, évènements classés par leurs issues, jetons et secteurs
recomptés dans les schémas, comparaisons recalculées, zones de la roue mesurées).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Connaître les possibilités sans prévoir le résultat",
    "Dire ce qui peut arriver",
    "Comparer quand les possibilités ont la même chance",
    "Se repérer entre impossible et certain",
    "Deux résultats ne donnent pas toujours une chance sur deux",
]

_CHAPITRE = {
    "notion": 332,
    "titre": "Premiers pas vers le hasard",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : issues et évènements
    {
        "id": "r1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Lister les issues",
        "partie": _P[0],
        "enonce": r"On tourne cette roue et on annonce la lettre désignée par la flèche. Quelle liste donne toutes les issues, sans oubli ni doublon ?",
        "figure": "r1_enonce",
        "choix": [r"E, F, G, H", r"E, F, G, F, H", r"E, F, G", r"E, F, G, H, I"],
        "bonne": 0,
        "explication": r"""1. **Lire chaque secteur** : les secteurs portent E, F, G, F et H ; la lettre F est écrite sur deux secteurs (figure).
2. **Sans doublon** : F est une seule issue, même si deux secteurs la portent.
3. **Sans oubli** : on garde chaque lettre présente sur la roue : E, F, G et H ; aucun secteur ne porte I.

::: resultat
Les issues sont E, F, G et H.
:::

::: attention Erreur fréquente
Écrire F deux fois parce que deux secteurs le portent : une issue s'écrit une seule fois dans la liste.
:::""",
        "figure_corrige": "r1_corrige",
    },
    {
        "id": "r2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une expérience aléatoire",
        "partie": _P[0],
        "enonce": r"On tire sans regarder une bille dans un sac qui contient une bille rouge, une bille bleue et une bille jaune. C'est une expérience aléatoire.",
        "reponse": True,
        "explication": r"""1. **Les résultats possibles** : on les connaît : rouge, bleu ou jaune (figure).
2. **Prévoir le résultat ?** : sans regarder, on ne peut pas savoir quelle bille sortira.
3. **Conclure** : on connaît les issues sans pouvoir prévoir laquelle arrivera : l'expérience est aléatoire.

::: resultat
Vrai : c'est une expérience aléatoire.
:::

::: attention Erreur fréquente
Croire qu'il faut un dé ou une pièce pour parler de hasard : un tirage sans regarder est aussi une expérience aléatoire.
:::""",
        "figure_corrige": "r2_corrige",
    },
    {
        "id": "r3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Classer des évènements",
        "partie": _P[1],
        "enonce": r"On tire sans regarder une boule de ce sac et on lit son numéro. Associer chaque évènement à ce qu'on peut en dire.",
        "figure": "r3_enonce",
        "gauche": [r"obtenir un nombre impair", r"obtenir $4$", r"obtenir un nombre plus petit que $10$", r"obtenir un nombre pair"],
        "droite": [r"réalisé par $1$, $3$, $5$ et $9$", r"impossible : aucune issue", r"certain : toutes les issues", r"réalisé par $6$ seulement"],
        "explication": r"""1. **Les issues** : les boules portent $1$, $3$, $5$, $6$ et $9$ (figure).
2. **Les issues de chaque évènement** : impairs : $1$, $3$, $5$ et $9$ ; pair : $6$ seulement ; aucune boule ne porte $4$.
3. **Toutes les issues** : les cinq numéros sont plus petits que $10$ : cet évènement est certain.

::: resultat
Impair : $1$, $3$, $5$ et $9$ ; obtenir $4$ : impossible ; plus petit que $10$ : certain ; pair : $6$ seulement.
:::

::: attention Erreur fréquente
Dire « impossible » pour « obtenir un nombre pair » parce qu'une seule boule convient : une seule issue suffit pour que l'évènement soit possible.
:::""",
        "figure_corrige": "r3_corrige",
    },
    {
        "id": "r4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Probable n'est pas certain",
        "partie": _P[1],
        "enonce": r"Un sac contient $9$ jetons bleus et $1$ jeton jaune, identiques au toucher. Tirer un jeton bleu sans regarder est certain.",
        "figure": "r4_enonce",
        "reponse": False,
        "explication": r"""1. **Les issues** : bleu ou jaune ; le jeton jaune peut sortir (figure).
2. **Pas toutes les issues** : l'évènement « bleu » n'est pas réalisé quand on tire le jeton jaune.
3. **Conclure** : tirer un jeton bleu est très probable, mais pas certain.

::: resultat
Faux : tirer un jeton bleu est possible et très probable, mais pas certain.
:::

::: attention Erreur fréquente
Confondre « très probable » et « certain » : il suffit d'un seul jeton jaune pour que le bleu puisse ne pas sortir.
:::""",
        "figure_corrige": "r4_corrige",
    },
    {
        "id": "r5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un dé spécial",
        "partie": _P[0],
        "enonce": r"Voici les six faces d'un dé spécial. On le lance et on lit le nombre de la face du dessus. Cocher les affirmations justes.",
        "figure": "r5_enonce",
        "choix": [r"Les issues sont $1$, $2$ et $5$.",
                  r"Obtenir $3$ est impossible.",
                  r"Obtenir un nombre plus petit que $6$ est certain.",
                  r"Obtenir $5$ est impossible, car une seule face le porte.",
                  r"Il y a six issues."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Les issues** : les faces portent $1$, $1$, $2$, $2$, $2$ et $5$ ; sans doublon, les issues sont $1$, $2$ et $5$ : trois issues, et non six (figure).
2. **Impossible ou certain** : aucune face ne porte $3$ : impossible ; toutes les faces portent un nombre plus petit que $6$ : certain.
3. **Une face suffit** : une face porte $5$ ; obtenir $5$ est donc possible, même si c'est peu probable.

::: resultat
Justes : les issues sont $1$, $2$ et $5$ ; obtenir $3$ est impossible ; obtenir un nombre plus petit que $6$ est certain.
:::

::: attention Erreur fréquente
Compter une issue par face : deux faces qui portent le même nombre donnent la même issue.
:::""",
        "figure_corrige": "r5_corrige",
    },
    # ================================================================ quiz 2 : comparer les chances
    {
        "id": "s1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une chance sur deux",
        "partie": _P[2],
        "enonce": r"Un sac contient $6$ billes jaunes et $6$ billes bleues, identiques au toucher et bien mélangées. Tirer une bille jaune a une chance sur deux.",
        "figure": "s1_enonce",
        "reponse": True,
        "explication": r"""1. **Même chance** : les billes sont identiques et bien mélangées : chacune a la même chance d'être tirée (figure).
2. **Pour et contre** : $6$ billes jaunes réalisent l'évènement, $6$ billes bleues ne le réalisent pas.
3. **Comparer** : $6 = 6$ : autant de billes pour que contre.

::: resultat
Vrai : tirer une bille jaune a une chance sur deux.
:::

::: attention Erreur fréquente
Comparer les billes jaunes à toutes les billes, $6$ et $12$ : on compare les billes pour à celles contre.
:::""",
        "figure_corrige": "s1_corrige",
    },
    {
        "id": "s2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Placer sur le segment",
        "partie": _P[3],
        "enonce": r"Sur ce segment, l'impossible est à gauche et le certain à droite. On tire une carte parmi $10$ cartes numérotées de $1$ à $10$. Où placer « tirer un numéro plus petit que $11$ » ?",
        "figure": "s2_enonce",
        "choix": [r"au point H", r"au point G", r"au point F", r"au point E"],
        "bonne": 0,
        "explication": r"""1. **Chercher les issues** : les dix cartes portent toutes un numéro plus petit que $11$ (figure).
2. **Toutes les issues** : l'évènement est certain.
3. **Placer** : le certain est tout à droite du segment, au point H.

::: resultat
On place cet évènement au point H.
:::

::: attention Erreur fréquente
Le placer au milieu parce qu'il y a beaucoup de cartes : le milieu correspond à une chance sur deux ; un évènement certain va tout à droite.
:::""",
        "figure_corrige": "s2_corrige",
    },
    {
        "id": "s3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Comparer pour et contre",
        "partie": _P[2],
        "enonce": r"Un sac contient $10$ jetons identiques bien mélangés : $3$ jaunes et les autres rouges. Remettre dans l'ordre les étapes pour situer « tirer un jeton jaune » par rapport à une chance sur deux.",
        "etapes": [r"Vérifier que les jetons ont tous la même chance : ils sont identiques et bien mélangés.",
                   r"Compter les jetons qui réalisent l'évènement : $3$ jaunes.",
                   r"Compter les autres jetons : $10 - 3 = 7.$",
                   r"Comparer les deux groupes : $3 < 7.$",
                   r"Conclure : moins d'une chance sur deux, l'évènement est peu probable."],
        "explication": r"""1. **La même chance d'abord** : on vérifie que chaque jeton a la même chance d'être tiré (figure).
2. **Pour et contre** : $3$ jetons jaunes pour, $10 - 3 = 7$ jetons rouges contre.
3. **Comparer et conclure** : $3 < 7$ : moins d'une chance sur deux, c'est peu probable.

::: resultat
Vérifier la même chance ; compter $3$ jaunes ; compter $7$ autres ; comparer $3 < 7$ ; conclure : peu probable.
:::

::: attention Erreur fréquente
Conclure « impossible » parce qu'il y a peu de jaunes : $3$ jetons jaunes peuvent sortir ; c'est peu probable, pas impossible.
:::""",
        "figure_corrige": "s3_corrige",
    },
    {
        "id": "s4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Des zones inégales",
        "partie": _P[4],
        "enonce": r"Cette roue a une zone jaune et une zone violette. Comme il y a deux couleurs, chacune a une chance sur deux d'être désignée par la flèche.",
        "figure": "s4_enonce",
        "reponse": False,
        "explication": r"""1. **Comparer les zones** : la zone violette occupe trois quarts de la roue, la zone jaune un seul quart (figure).
2. **Pas la même chance** : la flèche s'arrête plus souvent dans la plus grande zone.
3. **Conclure** : le violet a plus d'une chance sur deux, le jaune moins d'une chance sur deux.

::: resultat
Faux : deux couleurs ne donnent pas forcément une chance sur deux ; ici, le violet est plus probable.
:::

::: attention Erreur fréquente
Compter seulement les couleurs : il faut aussi comparer la taille des zones.
:::""",
        "figure_corrige": "s4_corrige",
    },
    {
        "id": "s5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Plus d'une chance sur deux",
        "partie": _P[2],
        "enonce": r"Un sac contient $4$ jetons jaunes et des jetons bleus, identiques au toucher et bien mélangés. Tirer un jeton jaune a plus d'une chance sur deux. Combien de jetons bleus y a-t-il au plus ?",
        "nature": "nombre",
        "reponses": ["3"],
        "acceptees": ["3"],
        "refusees": ["4", "5", "8"],
        "placeholder": "nombre de jetons",
        "unite": "jetons bleus",
        "explication": r"""1. **Plus d'une chance sur deux** : il faut plus de jetons jaunes que de jetons bleus (figure).
2. **Tester** : avec $4$ bleus, $4 = 4$ : une chance sur deux seulement ; avec $3$ bleus, $4 > 3$ : plus d'une chance sur deux.
3. **Conclure** : avec $4$ bleus ou plus, le jaune n'a pas plus d'une chance sur deux ; il y a donc au plus $3$ bleus.

::: resultat
Il y a au plus $3$ jetons bleus.
:::

::: attention Erreur fréquente
Répondre $4$ : avec autant de bleus que de jaunes, le jaune a une chance sur deux, pas plus.
:::""",
        "figure_corrige": "s5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Issues et évènements",
        "intro": "Reconnaître une expérience aléatoire, lister ses issues sans oubli ni doublon, dire si un évènement est impossible, possible ou certain.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("r1", "r2", "r3", "r4", "r5")],
    },
    {
        "titre": "Comparer les chances",
        "intro": "Comparer les possibilités pour et contre, se repérer de l'impossible au certain, se méfier des zones inégales.",
        "duree": 8,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("s1", "s2", "s3", "s4", "s5")],
    },
]}
