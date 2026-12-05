# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Les nombres décimaux jusqu'aux millièmes » (CM2, notion 296).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (chaîne des échanges, tableaux de rangs avec zéros complétés, chiffres et nombre de
groupes, comparaison rang par rang, suite qui change de rang, graduation au pas de 0,02, tableau des arrondis).
Vérifications : verif_quiz.py (valeurs exactes en fractions, échanges, rangs relus chiffre par chiffre, comparaisons et
rangement recalculés, pas de la graduation, arrondis, ordre unique, appariement unique, figures relues).
Parties = sections I à VI du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Partager l'unité de plus en plus finement",
    "Lire, écrire et décomposer",
    "Les zéros n'ont pas tous le même rôle",
    "Comparer, ranger, encadrer, intercaler",
    "Graduations et suites",
    "Partie entière ou arrondi ?",
]

_CHAPITRE = {
    "notion": 296,
    "titre": "Les nombres décimaux jusqu'aux millièmes",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : rangs, écritures, zéros
    {
        "id": "m1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Des millièmes dans un dixième",
        "partie": _P[0],
        "enonce": r"Combien de millièmes y a-t-il dans un dixième ?",
        "choix": [r"$100$ millièmes", r"$10$ millièmes", r"$1\,000$ millièmes", r"$1$ millième"],
        "bonne": 0,
        "explication": r"""1. **Premier échange** : un dixième, c'est $10$ centièmes (figure).
2. **Deuxième échange** : chaque centième, c'est $10$ millièmes.
3. **Multiplier** : $10 \times 10 = 100$ : un dixième vaut $100$ millièmes ; c'est bien $\dfrac{1}{10} = \dfrac{100}{1\,000}$.

::: resultat
Un dixième vaut $100$ millièmes.
:::

::: attention Erreur fréquente
Répondre $10$ : c'est le nombre de **centièmes** dans un dixième ; les millièmes sont encore dix fois plus petits.
:::""",
        "figure_corrige": "m1_corrige",
    },
    {
        "id": "m2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Des zéros à droite",
        "partie": _P[2],
        "enonce": r"$7{,}6 = 7{,}600$.",
        "reponse": True,
        "explication": r"""1. **Écrire les rangs** : $7{,}6$ a $7$ unités et $6$ dixièmes ; $7{,}600$ aussi, avec $0$ centième et $0$ millième (figure).
2. **Le rôle des zéros** : des zéros tout à droite ne déplacent aucun chiffre : ils ne changent pas le nombre.
3. **Contrôler en millièmes** : $7{,}6 = \dfrac{7\,600}{1\,000}$ et $7{,}600 = \dfrac{7\,600}{1\,000}$.

::: resultat
Vrai : $7{,}6 = 7{,}60 = 7{,}600$.
:::

::: attention Erreur fréquente
Croire que $7{,}600$ est plus grand parce qu'il a plus de chiffres : seuls les zéros de position (comme dans $7{,}06$) changent le nombre.
:::""",
        "figure_corrige": "m2_corrige",
    },
    {
        "id": "m3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un nombre dicté",
        "partie": _P[1],
        "enonce": r"Écrire avec une virgule le nombre « huit unités et trente-six millièmes ».",
        "nature": "nombre",
        "reponses": ["8.036"],
        "acceptees": ["8,036", "8.036"],
        "refusees": ["8,36", "8,0036", "836", "8,360"],
        "placeholder": "nombre à virgule",
        "explication": r"""1. **Les unités** : $8$ avant la virgule (figure).
2. **Les millièmes occupent trois rangs** : trente-six millièmes s'écrivent $036$ après la virgule : $0$ dixième, $3$ centièmes, $6$ millièmes.
3. **Écrire et contrôler** : $8{,}036 = 8 + \dfrac{36}{1\,000}$.

::: resultat
Le nombre est $8{,}036$.
:::

::: attention Erreur fréquente
Écrire $8{,}36$ : ce sont trente-six **centièmes** ; il faut le zéro des dixièmes pour que le $6$ soit au rang des millièmes.
:::""",
        "figure_corrige": "m3_corrige",
    },
    {
        "id": "m4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Chiffre ou nombre de dixièmes ?",
        "partie": _P[1],
        "enonce": r"Dans $6{,}218$, il y a $2$ dixièmes en tout.",
        "reponse": False,
        "explication": r"""1. **Le chiffre des dixièmes** : c'est $2$, le premier chiffre après la virgule (figure).
2. **Les unités se changent aussi en dixièmes** : $6$ unités font $6 \times 10 = 60$ dixièmes.
3. **Le nombre de dixièmes complets** : $60 + 2 = 62$ dixièmes ; le reste, $18$ millièmes, ne fait pas un dixième entier.

::: resultat
Faux : le chiffre des dixièmes est $2$, mais $6{,}218$ contient $62$ dixièmes complets.
:::

::: attention Erreur fréquente
Confondre le **chiffre** des dixièmes avec le **nombre** de dixièmes : on compte aussi les dixièmes contenus dans les unités.
:::""",
        "figure_corrige": "m4_corrige",
    },
    {
        "id": "m5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Quatre écritures d'un nombre",
        "partie": _P[1],
        "enonce": r"Cocher les écritures égales à $5{,}072$.",
        "choix": [r"$\dfrac{5\,072}{1\,000}$",
                  r"$5 + \dfrac{72}{100}$",
                  r"$5 + \dfrac{7}{100} + \dfrac{2}{1\,000}$",
                  r"$5 + \dfrac{72}{1\,000}$",
                  r"$\dfrac{5\,072}{100}$"],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Lire les rangs** : $5{,}072$ a $5$ unités, $0$ dixième, $7$ centièmes et $2$ millièmes (figure).
2. **Décomposer** : $5{,}072 = 5 + \dfrac{7}{100} + \dfrac{2}{1\,000} = 5 + \dfrac{72}{1\,000} = \dfrac{5\,072}{1\,000}$.
3. **Écarter les autres** : $5 + \dfrac{72}{100} = 5{,}72$ et $\dfrac{5\,072}{100} = 50{,}72$ : ce ne sont pas des millièmes.

::: resultat
Justes : $\dfrac{5\,072}{1\,000}$ ; $5 + \dfrac{7}{100} + \dfrac{2}{1\,000}$ ; $5 + \dfrac{72}{1\,000}$.
:::

::: attention Erreur fréquente
Lire « $72$ » comme des centièmes : le $2$ est au rang des **millièmes**, donc on compte $72$ millièmes.
:::""",
        "figure_corrige": "m5_corrige",
    },
    # ================================================================ quiz 2 : comparer, graduer, arrondir
    {
        "id": "n1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Pas comme des entiers",
        "partie": _P[3],
        "enonce": r"$6{,}47 < 6{,}407$, car $47 < 407$.",
        "reponse": False,
        "explication": r"""1. **Aligner les virgules et compléter** : $6{,}47 = 6{,}470$ à comparer avec $6{,}407$ (figure).
2. **Comparer rang par rang** : mêmes unités ($6$), mêmes dixièmes ($4$) ; aux centièmes, $7 > 0$.
3. **Conclure** : $6{,}470 > 6{,}407$, donc $6{,}47 > 6{,}407$.

::: resultat
Faux : $6{,}47 > 6{,}407$.
:::

::: attention Erreur fréquente
Comparer les parties décimales comme des entiers ($47 < 407$) : on compare les chiffres **de même rang**, de gauche à droite.
:::""",
        "figure_corrige": "n1_corrige",
    },
    {
        "id": "n2",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Arrondir à l'unité",
        "partie": _P[5],
        "enonce": r"Associer chaque nombre à son arrondi à l'unité.",
        "gauche": [r"$7{,}49$", r"$7{,}5$", r"$8{,}61$", r"$5{,}93$"],
        "droite": [r"$7$", r"$8$", r"$9$", r"$6$"],
        "explication": r"""1. **Regarder le chiffre des dixièmes** : $7{,}49$ a $4$ dixièmes ; $7{,}5$ en a $5$ ; $8{,}61$ en a $6$ ; $5{,}93$ en a $9$ (figure).
2. **Appliquer la règle** : de $0$ à $4$, on garde la partie entière ; de $5$ à $9$, on prend l'entier suivant.
3. **Conclure** : $7{,}49$ s'arrondit à $7$ ; $7{,}5$ à $8$ ; $8{,}61$ à $9$ ; $5{,}93$ à $6$.

::: resultat
$7{,}49$ : $7$. $7{,}5$ : $8$. $8{,}61$ : $9$. $5{,}93$ : $6$.
:::

::: attention Erreur fréquente
Arrondir $7{,}49$ à $8$ à cause du $9$ des centièmes : pour l'arrondi à l'unité, seul le chiffre des **dixièmes** décide.
:::""",
        "figure_corrige": "n2_corrige",
    },
    {
        "id": "n3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Ranger cinq décimaux",
        "partie": _P[3],
        "enonce": r"Ranger ces nombres dans l'ordre croissant, du plus petit au plus grand.",
        "etapes": [r"$7{,}08$", r"$7{,}1$", r"$7{,}105$", r"$7{,}15$", r"$7{,}9$"],
        "explication": r"""1. **Compléter avec des zéros** : $7{,}080$ ; $7{,}100$ ; $7{,}105$ ; $7{,}150$ ; $7{,}900$ (figure).
2. **Comparer les dixièmes** : $0 < 1 < 9$ : $7{,}08$ est le plus petit et $7{,}9$ le plus grand.
3. **Départager les trois du milieu** : ils ont $1$ dixième ; aux centièmes, $0 < 5$ : $7{,}100 < 7{,}105 < 7{,}150$.

::: resultat
$7{,}08 < 7{,}1 < 7{,}105 < 7{,}15 < 7{,}9$.
:::

::: attention Erreur fréquente
Ranger selon le nombre de chiffres ($7{,}9$ en premier, $7{,}105$ en dernier) : un nombre n'est pas plus grand parce qu'il est plus long.
:::""",
        "figure_corrige": "n3_corrige",
    },
    {
        "id": "n4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Une suite qui change de rang",
        "partie": _P[4],
        "enonce": r"On compte de $0{,}01$ en $0{,}01$ à partir de $3{,}97$. Le troisième nombre écrit après $3{,}97$ est $4$.",
        "reponse": True,
        "explication": r"""1. **Avancer d'un centième** : $3{,}97 + 0{,}01 = 3{,}98$, puis $3{,}98 + 0{,}01 = 3{,}99$ (figure).
2. **Le passage délicat** : $3{,}99 + 0{,}01 = 4$ : dix centièmes font un dixième, et dix dixièmes font une unité.
3. **Compter les nombres écrits** : $3{,}98$, $3{,}99$, puis $4$ : c'est bien le troisième.

::: resultat
Vrai : la suite est $3{,}98$ ; $3{,}99$ ; $4$.
:::

::: attention Erreur fréquente
Écrire $3{,}100$ après $3{,}99$ : $3{,}100$ vaut $3{,}1$, plus petit que $3{,}99$ ; il faut faire l'échange jusqu'aux unités.
:::""",
        "figure_corrige": "n4_corrige",
    },
    {
        "id": "n5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Une graduation au pas inhabituel",
        "partie": _P[4],
        "enonce": r"Entre $8{,}4$ et $8{,}5$, la graduation compte $5$ intervalles égaux (figure). Quel nombre le point $M$ repère-t-il ?",
        "figure": "n5_enonce",
        "nature": "nombre",
        "reponses": ["8.46"],
        "acceptees": ["8,46", "8.46", "8,460"],
        "refusees": ["8,43", "8,403", "8,7", "846"],
        "placeholder": "nombre à virgule",
        "explication": r"""1. **L'écart entre les deux nombres écrits** : $8{,}5 - 8{,}4 = 0{,}1$, soit $10$ centièmes (figure).
2. **Le pas** : $5$ intervalles se partagent $10$ centièmes : un pas vaut $2$ centièmes, soit $0{,}02$.
3. **Lire $M$** : $M$ est $3$ pas après $8{,}4$ : $8{,}4 + 3 \times 0{,}02 = 8{,}46$.

::: resultat
$M$ repère $8{,}46$.
:::

::: attention Erreur fréquente
Supposer que chaque pas vaut $0{,}01$ (on trouverait $8{,}43$) : il faut d'abord **calculer** le pas à partir des deux nombres écrits.
:::""",
        "figure_corrige": "n5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Rangs, écritures et zéros",
        "intro": "Échanger dixièmes, centièmes et millièmes, écrire un nombre dicté, passer d'une écriture à une autre et reconnaître le rôle des zéros.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("m1", "m2", "m3", "m4", "m5")],
    },
    {
        "titre": "Comparer, graduer et arrondir",
        "intro": "Comparer et ranger rang par rang, continuer une suite qui change de rang, lire une graduation et arrondir à l'unité.",
        "duree": 6,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("n1", "n2", "n3", "n4", "n5")],
    },
]}
