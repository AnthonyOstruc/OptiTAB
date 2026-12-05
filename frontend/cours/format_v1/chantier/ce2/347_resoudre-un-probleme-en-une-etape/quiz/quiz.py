# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Résoudre un problème en une étape » (CE2, notion 347).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (schémas en barres « tout et parties », schémas de comparaison avec l'écart en
pointillés, l'inconnu complété en vert ; tableau des quatre problèmes).
Vérifications : verif_quiz.py (chaque calcul refait, chaque schéma relu : tout = somme des morceaux, largeurs
proportionnelles, inconnu au bon endroit ; pièges recalculés : additionner au lieu de soustraire et l'inverse, partie
plus grande que le tout, « de plus » pris pour une addition, « donné » pris pour une soustraction).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Organiser sa recherche",
    "Chercher le tout ou une partie",
    "Retrouver une quantité de départ",
    "Comparer deux quantités",
    "Calculer et contrôler",
]

_CHAPITRE = {
    "notion": 347,
    "titre": "Résoudre un problème en une étape",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : le tout et les parties
    {
        "id": "f1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Placer le « ? »",
        "partie": _P[0],
        "enonce": r"Un fermier a $236$ poules et $418$ canards. Il cherche combien de volailles il a en tout. Sur le schéma en barres, où place-t-il le « ? » ?",
        "choix": [r"Sur la barre du tout, au-dessus des deux morceaux",
                  r"Sur le morceau des poules",
                  r"Sur le morceau des canards",
                  r"Sur un écart entre deux barres"],
        "bonne": 0,
        "explication": r"""1. **Comprendre** : $236$ poules et $418$ canards sont les deux parties ; on cherche le nombre total de volailles.
2. **Représenter** : une longue barre pour le tout, deux morceaux dessous, $236$ et $418$ ; le « ? » va sur le tout (figure).
3. **Calculer** : le tout est inconnu, on réunit les parties : $236 + 418 = 654$ volailles.

::: resultat
Le « ? » se place sur la barre du tout : $236 + 418 = 654$ volailles.
:::

::: attention Erreur fréquente
Mettre le « ? » sur un morceau : les poules et les canards sont connus, c'est le total qui manque.
:::""",
        "figure_corrige": "f1_corrige",
    },
    {
        "id": "f2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une partie inconnue",
        "partie": _P[1],
        "enonce": r"Un club compte $1\,340$ membres, dont $585$ enfants. Les autres sont des adultes : il y en a $755$, car $1\,340 - 585 = 755$.",
        "reponse": True,
        "explication": r"""1. **Le tout et les parties** : les $1\,340$ membres sont les enfants et les adultes ; le « ? » est sur le morceau des adultes (figure).
2. **Calculer** : une partie est inconnue, on retire la partie connue du tout : $1\,340 - 585 = 755$.
3. **Vérifier** : $755 + 585 = 1\,340$ ; les deux parties redonnent bien le tout.

::: resultat
Vrai : le club compte $755$ adultes, car $1\,340 - 585 = 755$.
:::

::: attention Erreur fréquente
Additionner les deux nombres : on obtiendrait plus que $1\,340$, impossible pour une partie des membres.
:::""",
        "figure_corrige": "f2_corrige",
    },
    {
        "id": "f3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Le tout ou une partie ?",
        "partie": _P[1],
        "enonce": r"Associer chaque problème à sa réponse.",
        "gauche": [r"$612$ filles et $286$ garçons : combien d'élèves ?",
                   r"$530$ places, dont $148$ prises : combien de places libres ?",
                   r"$530$ adultes et $148$ enfants : combien de spectateurs ?",
                   r"$612$ élèves, dont $286$ filles : combien de garçons ?"],
        "droite": [r"$898$", r"$382$", r"$678$", r"$326$"],
        "explication": r"""1. **Chercher l'inconnu** : les élèves et les spectateurs forment un tout ; les places libres et les garçons sont une partie (figure).
2. **Le tout inconnu** : on réunit les parties : $612 + 286 = 898$ élèves et $530 + 148 = 678$ spectateurs.
3. **Une partie inconnue** : on retire la partie connue du tout : $530 - 148 = 382$ places libres et $612 - 286 = 326$ garçons.

::: resultat
Élèves : $898$ ; places libres : $382$ ; spectateurs : $678$ ; garçons : $326$.
:::

::: attention Erreur fréquente
Choisir l'opération d'après les nombres : avec $612$ et $286$, on additionne pour le tout, mais on soustrait pour une partie.
:::""",
        "figure_corrige": "f3_corrige",
    },
    {
        "id": "f4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Une partie ne dépasse pas le tout",
        "partie": _P[1],
        "enonce": r"Une école a $805$ élèves ; $368$ mangent à la cantine, les autres déjeunent à la maison. Hugo dit : « $1\,173$ élèves déjeunent à la maison, car $805 + 368 = 1\,173$. »",
        "reponse": False,
        "explication": r"""1. **Le tout et les parties** : les $805$ élèves sont le tout ; la cantine et la maison en sont les deux parties (figure).
2. **Contrôler** : $1\,173 > 805$ ; une partie ne peut pas dépasser le tout, la réponse de Hugo est donc fausse.
3. **Calculer** : une partie est inconnue : $805 - 368 = 437$ ; on vérifie : $437 + 368 = 805$.

::: resultat
Faux : $437$ élèves déjeunent à la maison, car $805 - 368 = 437$.
:::

::: attention Erreur fréquente
Additionner parce qu'il y a deux nombres : ici, le tout est déjà connu, on cherche une partie.
:::""",
        "figure_corrige": "f4_corrige",
    },
    {
        "id": "f5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Représenter avant de calculer",
        "partie": _P[0],
        "enonce": r"Samedi, une piscine a reçu $1\,420$ personnes, dont $685$ enfants. On cherche le nombre d'adultes. Cocher les affirmations justes.",
        "choix": [r"$1\,420$ est le tout.",
                  r"Le « ? » se place sur un morceau de la barre.",
                  r"On calcule $1\,420 - 685$.",
                  r"On calcule $1\,420 + 685$.",
                  r"Le nombre d'adultes dépasse $1\,420$."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Comprendre** : $1\,420$ personnes en tout, enfants et adultes ensemble ; $1\,420$ est le tout (figure).
2. **Représenter** : les adultes sont un morceau de la barre : le « ? » va sur ce morceau, à côté des $685$ enfants.
3. **Calculer et contrôler** : $1\,420 - 685 = 735$ adultes ; $735 < 1\,420$, une partie reste plus petite que le tout.

::: resultat
Justes : $1\,420$ est le tout ; le « ? » se place sur un morceau ; on calcule $1\,420 - 685 = 735$.
:::

::: attention Erreur fréquente
Additionner $1\,420 + 685$ : le résultat dépasserait le tout, alors que les adultes n'en sont qu'une partie.
:::""",
        "figure_corrige": "f5_corrige",
    },
    # ================================================================ quiz 2 : départ, comparaison et contrôle
    {
        "id": "g1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Retrouver le départ",
        "partie": _P[2],
        "enonce": r"Zoé a donné $147$ images ; il lui en reste $386$. Elle dit : « Au départ, j'avais $239$ images, car $386 - 147 = 239$. »",
        "reponse": False,
        "explication": r"""1. **Comprendre** : au départ, Zoé avait les images données et celles qui restent ; le départ est le tout (figure).
2. **Calculer** : on réunit les deux parties : $386 + 147 = 533$ images.
3. **Vérifier** : on rejoue l'histoire : $533 - 147 = 386$ ; on retrouve bien ce qui reste.

::: resultat
Faux : Zoé avait $533$ images au départ, car $386 + 147 = 533$.
:::

::: attention Erreur fréquente
Soustraire à cause du mot « donné » : le départ est forcément plus grand que ce qui reste.
:::""",
        "figure_corrige": "g1_corrige",
    },
    {
        "id": "g2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La petite quantité",
        "partie": _P[3],
        "enonce": r"Tom a $560$ billes, soit $145$ billes de plus que Léa. Combien de billes a Léa ?",
        "choix": [r"$415$ billes", r"$705$ billes", r"$425$ billes", r"$145$ billes"],
        "bonne": 0,
        "explication": r"""1. **Qui a le plus ?** Tom a $145$ billes de plus : Tom a la grande quantité, Léa la petite (figure).
2. **Calculer** : la petite quantité, c'est la grande moins l'écart : $560 - 145 = 415$.
3. **Vérifier** : $415 + 145 = 560$ ; on retrouve bien les billes de Tom.

::: resultat
Léa a $415$ billes : $560 - 145 = 415$.
:::

::: attention Erreur fréquente
Additionner à cause des mots « de plus » : avec $705$ billes, Léa en aurait plus que Tom.
:::""",
        "figure_corrige": "g2_corrige",
    },
    {
        "id": "g3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Les quatre moments",
        "partie": _P[4],
        "enonce": r"Le car A a roulé $635$ km et le car B $478$ km. Combien de kilomètres le car A a-t-il roulés de plus ? Remettre dans l'ordre les étapes de la résolution.",
        "etapes": [r"Comprendre : on compare deux distances, on cherche l'écart.",
                   r"Représenter : deux barres, $635$ et $478$ ; le « ? » est sur ce qui dépasse.",
                   r"Calculer l'écart : $635 - 478 = 157$ km.",
                   r"Répondre : le car A a roulé $157$ km de plus, et $478 + 157 = 635$ le confirme."],
        "explication": r"""1. **Comprendre et représenter** : deux distances à comparer ; l'écart est ce qui dépasse la petite barre (figure).
2. **Calculer** : l'écart se trouve par une soustraction : $635 - 478 = 157$.
3. **Répondre et contrôler** : une phrase avec l'unité, puis on rejoue : $478 + 157 = 635$.

::: resultat
Comprendre, représenter, calculer ($635 - 478 = 157$), puis répondre : $157$ km de plus.
:::

::: attention Erreur fréquente
Calculer avant de comprendre : additionner $635 + 478$ donnerait la distance des deux cars ensemble, pas l'écart.
:::""",
        "figure_corrige": "g3_corrige",
    },
    {
        "id": "g4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Chercher l'écart",
        "partie": _P[3],
        "enonce": r"L'école Jaurès a $624$ élèves et l'école Pagnol en a $851$. L'école Pagnol a $227$ élèves de plus que l'école Jaurès.",
        "reponse": True,
        "explication": r"""1. **Comparer** : $851 > 624$ ; l'école Pagnol a la grande quantité (figure).
2. **Chercher l'écart** : c'est ce qui dépasse la petite barre : $851 - 624 = 227$.
3. **Vérifier** : on complète la petite quantité : $624 + 227 = 851$.

::: resultat
Vrai : l'école Pagnol a $227$ élèves de plus, car $851 - 624 = 227$.
:::

::: attention Erreur fréquente
Additionner les deux écoles : $624 + 851$ donne le nombre total d'élèves, pas l'écart.
:::""",
        "figure_corrige": "g4_corrige",
    },
    {
        "id": "g5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "« De moins » et addition",
        "partie": _P[3],
        "enonce": r"Le pont A mesure $236$ m, soit $58$ m de moins que le pont B. Combien de mètres mesure le pont B ?",
        "nature": "nombre",
        "reponses": ["294"],
        "acceptees": ["294"],
        "refusees": ["178", "284"],
        "placeholder": "nombre",
        "unite": "m",
        "explication": r"""1. **Qui est le plus long ?** Le pont A a $58$ m de moins : le pont B est le plus long, c'est la grande quantité (figure).
2. **Calculer** : la grande quantité, c'est la petite plus l'écart : $236 + 58 = 294$.
3. **Vérifier** : $294 - 58 = 236$ ; on retrouve bien la longueur du pont A.

::: resultat
Le pont B mesure $294$ m : $236 + 58 = 294$.
:::

::: attention Erreur fréquente
Soustraire à cause des mots « de moins » : $178$ m rendrait le pont B plus court que le pont A. Oublier la retenue donne $284$.
:::""",
        "figure_corrige": "g5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Le tout et les parties",
        "intro": "Comprendre l'histoire, placer le « ? » sur un schéma en barres et choisir l'addition ou la soustraction.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("f1", "f2", "f3", "f4", "f5")],
    },
    {
        "titre": "Départ, écart et contrôle",
        "intro": "Retrouver une quantité de départ, comparer deux quantités, puis calculer et vérifier sa réponse.",
        "duree": 8,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("g1", "g2", "g3", "g4", "g5")],
    },
]}
