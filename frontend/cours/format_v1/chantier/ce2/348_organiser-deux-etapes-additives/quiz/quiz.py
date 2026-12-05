# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Organiser deux étapes additives » (CE2, notion 348).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (deux barres comparées avec l'écart en pointillés et une accolade pour le total ;
chaînes de deux actions successives, départ -> étape 1 -> étape 2 ; tableau « de plus » / « de moins »).
Vérifications : verif_quiz.py (chaque étape refaite, résultat intermédiaire et final distingués, schémas relus :
largeurs proportionnelles, écart et total recalculés ; pièges recalculés : s'arrêter au résultat intermédiaire,
comparaison lue à l'envers, ordre des actions oublié, une seule coupe retirée).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Préparer deux étapes",
    "Comparer puis chercher le total",
    "Respecter les changements successifs",
    "Lire les comparaisons dans le bon sens",
    "Vérifier",
]

_CHAPITRE = {
    "notion": 348,
    "titre": "Organiser deux étapes additives",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : comparer puis réunir
    {
        "id": "h1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le résultat intermédiaire",
        "partie": _P[0],
        "enonce": r"Lou a $154$ perles. Max en a $36$ de plus. Combien de perles ont-ils ensemble ? Que faut-il calculer d'abord ?",
        "choix": [r"Le nombre de perles de Max",
                  r"Le nombre de perles de Lou",
                  r"L'écart entre Lou et Max",
                  r"Le total des perles"],
        "bonne": 0,
        "explication": r"""1. **Lire la question finale** : on cherche les perles des deux enfants ensemble (figure).
2. **Le résultat intermédiaire** : il manque les perles de Max : $154 + 36 = 190$ perles.
3. **L'étape 2** : ensemble, $154 + 190 = 344$ perles.

::: resultat
D'abord les perles de Max : $154 + 36 = 190$ ; puis ensemble : $154 + 190 = 344$ perles.
:::

::: attention Erreur fréquente
Chercher le total tout de suite : $154 + 36$ ne compte que les perles de Max, pas celles des deux enfants.
:::""",
        "figure_corrige": "h1_corrige",
    },
    {
        "id": "h2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Comparer puis réunir",
        "partie": _P[1],
        "enonce": r"Rémi a $213$ timbres et Inès en a $46$ de plus. Inès a donc $259$ timbres, et à eux deux ils en ont $472$.",
        "reponse": True,
        "explication": r"""1. **Étape 1, Inès** : $46$ de plus que Rémi : $213 + 46 = 259$ timbres (figure).
2. **Étape 2, ensemble** : $213 + 259 = 472$ timbres.
3. **Vérifier** : $472 - 213 = 259$ ; on retrouve les timbres d'Inès.

::: resultat
Vrai : Inès a $259$ timbres et ils en ont $472$ à eux deux.
:::

::: attention Erreur fréquente
Prendre l'écart pour une quantité : $46$ n'est pas le nombre de timbres d'Inès, c'est ce qu'elle a de plus que Rémi.
:::""",
        "figure_corrige": "h2_corrige",
    },
    {
        "id": "h3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Étape 1 ou étape 2 ?",
        "partie": _P[1],
        "enonce": r"Ana a $179$ billes. Associer chaque question à sa réponse.",
        "gauche": [r"Bob a $37$ billes de plus qu'Ana : combien à eux deux ?",
                   r"Bob a $37$ billes de moins qu'Ana : combien à eux deux ?",
                   r"Bob a $37$ billes de plus qu'Ana : combien pour Bob ?",
                   r"Bob a $37$ billes de moins qu'Ana : combien pour Bob ?"],
        "droite": [r"$395$", r"$321$", r"$216$", r"$142$"],
        "explication": r"""1. **Étape 1, Bob** : $37$ de plus, $179 + 37 = 216$ ; $37$ de moins, $179 - 37 = 142$ (figure).
2. **Étape 2, à eux deux** : $179 + 216 = 395$ ou $179 + 142 = 321$.
3. **Lire la question** : « combien pour Bob ? » s'arrête à l'étape 1 ; « à eux deux » demande l'étape 2.

::: resultat
De plus, à eux deux : $395$ ; de moins, à eux deux : $321$ ; de plus, Bob : $216$ ; de moins, Bob : $142$.
:::

::: attention Erreur fréquente
Répondre avec le résultat intermédiaire : $216$ compte seulement les billes de Bob, pas celles des deux enfants.
:::""",
        "figure_corrige": "h3_corrige",
    },
    {
        "id": "h4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le milieu n'est pas la fin",
        "partie": _P[0],
        "enonce": r"Nina a $245$ cartes ; Yann en a $56$ de plus. Pour savoir combien ils en ont ensemble, Nina calcule $245 + 56 = 301$ et répond : « Nous avons $301$ cartes à nous deux. »",
        "reponse": False,
        "explication": r"""1. **Nommer le résultat** : $245 + 56 = 301$ compte les cartes de Yann seulement : c'est l'étape 1 (figure).
2. **L'étape 2** : à eux deux, $245 + 301 = 546$ cartes.
3. **Vérifier** : $546 - 245 = 301$ ; on retrouve les cartes de Yann.

::: resultat
Faux : ils ont $546$ cartes à eux deux ; $301$ est le nombre de cartes de Yann.
:::

::: attention Erreur fréquente
S'arrêter au milieu : le résultat intermédiaire ne répond pas encore à la question finale.
:::""",
        "figure_corrige": "h4_corrige",
    },
    {
        "id": "h5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Avec « de moins »",
        "partie": _P[1],
        "enonce": r"Zoé a $184$ images. Tim en a $49$ de moins. Cocher les affirmations justes.",
        "choix": [r"Tim a $184 - 49 = 135$ images.",
                  r"Ensemble, ils ont $184 + 135 = 319$ images.",
                  r"On vérifie : $319 - 184 = 135$.",
                  r"Tim a $184 + 49 = 233$ images.",
                  r"Ensemble, ils ont $135$ images."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Étape 1, Tim** : $49$ de moins que Zoé : $184 - 49 = 135$ images (figure).
2. **Étape 2, ensemble** : $184 + 135 = 319$ images ; $135$ ne compte que les images de Tim.
3. **Vérifier** : $319 - 184 = 135$ ; on retrouve les images de Tim.

::: resultat
Justes : Tim a $184 - 49 = 135$ images ; ensemble, ils en ont $184 + 135 = 319$ ; on vérifie : $319 - 184 = 135$.
:::

::: attention Erreur fréquente
Ajouter l'écart : avec $233$ images, Tim en aurait plus que Zoé, alors qu'il en a moins.
:::""",
        "figure_corrige": "h5_corrige",
    },
    # ================================================================ quiz 2 : actions successives et comparaisons
    {
        "id": "k1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Deux actions dans l'ordre",
        "partie": _P[2],
        "enonce": r"Une boulangerie a $280$ croissants. Elle en cuit encore $135$, puis elle en vend $318$. Il lui reste $97$ croissants.",
        "reponse": True,
        "explication": r"""1. **Étape 1, la cuisson** : $280 + 135 = 415$ croissants avant la vente (figure).
2. **Étape 2, la vente** : $415 - 318 = 97$ croissants.
3. **Vérifier** : $97 + 318 = 415$ ; on retrouve le stock entre les deux actions.

::: resultat
Vrai : il reste $97$ croissants, car $280 + 135 = 415$, puis $415 - 318 = 97$.
:::

::: attention Erreur fréquente
Vouloir retirer $318$ de $280$ : c'est impossible, car la vente a lieu après la cuisson ; on suit l'ordre des actions.
:::""",
        "figure_corrige": "k1_corrige",
    },
    {
        "id": "k2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Retrouver la petite quantité",
        "partie": _P[3],
        "enonce": r"Hugo a $157$ cartes, soit $26$ cartes de plus que Léo. Combien de cartes ont-ils ensemble ?",
        "choix": [r"$288$ cartes", r"$340$ cartes", r"$183$ cartes", r"$131$ cartes"],
        "bonne": 0,
        "explication": r"""1. **Lire la comparaison** : Hugo a $26$ cartes de plus : Léo a la petite quantité (figure).
2. **Étape 1, Léo** : $157 - 26 = 131$ cartes.
3. **Étape 2, ensemble** : $157 + 131 = 288$ cartes ; contrôle : $288 - 157 = 131$.

::: resultat
Ils ont $288$ cartes ensemble : $157 - 26 = 131$, puis $157 + 131 = 288$.
:::

::: attention Erreur fréquente
Lire « de plus » à l'envers : Léo aurait $183$ cartes, plus que Hugo, et le total deviendrait $340$.
:::""",
        "figure_corrige": "k2_corrige",
    },
    {
        "id": "k3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Un stock qui change deux fois",
        "partie": _P[2],
        "enonce": r"Une réserve contient $520$ litres d'eau. On en ajoute $275$, puis on en utilise $390$. Remettre dans l'ordre les étapes pour trouver ce qui reste.",
        "etapes": [r"Lire la question : on cherche l'eau qui reste après les deux actions.",
                   r"Étape 1, l'ajout : $520 + 275 = 795$ litres.",
                   r"Étape 2, l'utilisation : $795 - 390 = 405$ litres.",
                   r"Répondre : il reste $405$ litres d'eau dans la réserve."],
        "explication": r"""1. **Lire la question** : deux actions se suivent, un ajout puis une utilisation (figure).
2. **Les deux étapes dans l'ordre** : $520 + 275 = 795$, puis $795 - 390 = 405$.
3. **Répondre et vérifier** : il reste $405$ litres ; $405 + 390 = 795$.

::: resultat
Lire, ajouter ($520 + 275 = 795$), utiliser ($795 - 390 = 405$), puis répondre : $405$ litres.
:::

::: attention Erreur fréquente
Oublier une action : $795$ litres n'est que le stock entre les deux actions, pas ce qui reste à la fin.
:::""",
        "figure_corrige": "k3_corrige",
    },
    {
        "id": "k4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "« De moins » dans le bon sens",
        "partie": _P[3],
        "enonce": r"Ilan a $136$ points, soit $34$ points de moins que Maé. Ensemble, ils ont $238$ points.",
        "reponse": False,
        "explication": r"""1. **Lire la comparaison** : Ilan a $34$ points de moins que Maé : Maé a la grande quantité (figure).
2. **Étape 1, Maé** : $136 + 34 = 170$ points.
3. **Étape 2, ensemble** : $136 + 170 = 306$ points ; contrôle : $306 - 136 = 170$.

::: resultat
Faux : ensemble, ils ont $306$ points.
:::

::: attention Erreur fréquente
Lire la comparaison à l'envers : $136 - 34$ donnerait à Maé moins de points qu'Ilan, et un total faux de $238$.
:::""",
        "figure_corrige": "k4_corrige",
    },
    {
        "id": "k5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Deux coupes",
        "partie": _P[4],
        "enonce": r"Une corde mesure $760$ cm. On en coupe $186$ cm, puis $232$ cm. Quelle longueur de corde reste-t-il ?",
        "nature": "nombre",
        "reponses": ["342"],
        "acceptees": ["342"],
        "refusees": ["574", "418"],
        "placeholder": "nombre",
        "unite": "cm",
        "explication": r"""1. **Étape 1** : après la coupe de $186$ cm, $760 - 186 = 574$ cm (figure).
2. **Étape 2** : après la coupe de $232$ cm, $574 - 232 = 342$ cm.
3. **Vérifier autrement** : on réunit les morceaux coupés, $186 + 232 = 418$, puis $760 - 418 = 342$ ; même résultat.

::: resultat
Il reste $342$ cm de corde.
:::

::: attention Erreur fréquente
Répondre $574$ cm : c'est la longueur après la coupe de $186$ cm seulement ; il reste encore à couper $232$ cm.
:::""",
        "figure_corrige": "k5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Comparer puis réunir",
        "intro": "Trouver le résultat intermédiaire, le nommer, puis répondre à la question finale.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("h1", "h2", "h3", "h4", "h5")],
    },
    {
        "titre": "Actions successives et vérification",
        "intro": "Enchaîner deux actions dans l'ordre, lire une comparaison dans le bon sens et vérifier sa réponse.",
        "duree": 8,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("k1", "k2", "k3", "k4", "k5")],
    },
]}
