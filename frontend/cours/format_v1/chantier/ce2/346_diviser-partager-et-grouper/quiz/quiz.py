# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Diviser : partager et grouper » (CE2, notion 346).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (parts égales et groupes entourés de jetons ; reste en orange ; quadrillage lu dans les
deux sens ; boîtes de livres ; tableau des divisions et de leur multiplication).
Vérifications : verif_quiz.py (chaque division refaite, chaque multiplication de contrôle refaite, groupes et restes
recomptés dans les figures, reste plus petit que le diviseur ; pièges recalculés : soustraire ou ajouter au lieu de
diviser, reste oublié, reste trop grand, ordre de la division inversé).
Parties = sections I à VI du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Chercher combien chacun reçoit",
    "Chercher combien de groupes on peut former",
    "Utiliser une multiplication connue",
    "Quand il reste des objets",
    "Revenir à la question",
    "Dans les problèmes",
]

_CHAPITRE = {
    "notion": 346,
    "titre": "Diviser : partager et grouper",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : partager et grouper
    {
        "id": "d1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Faire des parts égales",
        "partie": _P[0],
        "enonce": r"On partage $28$ jetons entre $4$ enfants, en parts égales. Combien de jetons reçoit chaque enfant ?",
        "choix": [r"$7$ jetons", r"$24$ jetons", r"$32$ jetons", r"$112$ jetons"],
        "bonne": 0,
        "explication": r"""1. **Faire $4$ parts égales** : on distribue les jetons un par un, chacun son tour, jusqu'au dernier (figure).
2. **Chercher dans la table de $4$** : $4 \times 7 = 28$.
3. **Conclure** : $28 \div 4 = 7$ ; chaque enfant reçoit $7$ jetons.

::: resultat
Chaque enfant reçoit $7$ jetons : $28 \div 4 = 7$.
:::

::: attention Erreur fréquente
Soustraire au lieu de partager : $28 - 4 = 24$ ne dit pas combien chacun reçoit.
:::""",
        "figure_corrige": "d1_corrige",
    },
    {
        "id": "d2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Faire des groupes",
        "partie": _P[1],
        "enonce": r"Avec $18$ jetons, on peut former $3$ groupes de $6$ jetons : $18 \div 6 = 3$.",
        "reponse": True,
        "explication": r"""1. **Grouper par $6$** : on entoure $6$ jetons, puis encore $6$, et ainsi de suite (figure).
2. **Compter les groupes** : on obtient $3$ groupes et il ne reste rien.
3. **Vérifier** : $3 \times 6 = 18$, donc $18 \div 6 = 3$.

::: resultat
Vrai : $18 \div 6 = 3$, car $3 \times 6 = 18$.
:::

::: attention Erreur fréquente
Confondre le nombre de groupes et la taille d'un groupe : il y a $3$ groupes, chacun de $6$ jetons.
:::""",
        "figure_corrige": "d2_corrige",
    },
    {
        "id": "d3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Le facteur manquant",
        "partie": _P[2],
        "enonce": r"Associer chaque division à son résultat.",
        "gauche": [r"$35 \div 7$", r"$27 \div 3$", r"$32 \div 8$", r"$36 \div 6$"],
        "droite": [r"$5$", r"$9$", r"$4$", r"$6$"],
        "explication": r"""1. **Chercher le facteur manquant** : pour $35 \div 7$, on cherche $7 \times \ldots = 35$ dans la table de $7$ (figure).
2. **Les tables** : $7 \times 5 = 35$ ; $3 \times 9 = 27$ ; $8 \times 4 = 32$ ; $6 \times 6 = 36$.
3. **Conclure** : $35 \div 7 = 5$ ; $27 \div 3 = 9$ ; $32 \div 8 = 4$ ; $36 \div 6 = 6$.

::: resultat
$35 \div 7$ : $5$ ; $27 \div 3$ : $9$ ; $32 \div 8$ : $4$ ; $36 \div 6$ : $6$.
:::

::: attention Erreur fréquente
Chercher dans la mauvaise table : pour $32 \div 8$, c'est la table de $8$ qui donne $8 \times 4 = 32$.
:::""",
        "figure_corrige": "d3_corrige",
    },
    {
        "id": "d4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Vérifier une division",
        "partie": _P[2],
        "enonce": r"$40 \div 5 = 9$, car $5 \times 9 = 40$.",
        "reponse": False,
        "explication": r"""1. **Vérifier la multiplication** : $5 \times 9 = 45$, pas $40$ (figure).
2. **Chercher le bon facteur** : dans la table de $5$, $5 \times 8 = 40$.
3. **Conclure** : $40 \div 5 = 8$.

::: resultat
Faux : $40 \div 5 = 8$, car $5 \times 8 = 40$.
:::

::: attention Erreur fréquente
Ne pas vérifier : on multiplie toujours le résultat par le diviseur pour retrouver le nombre de départ.
:::""",
        "figure_corrige": "d4_corrige",
    },
    {
        "id": "d5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Deux divisions pour un produit",
        "partie": _P[2],
        "enonce": r"On sait que $3 \times 7 = 21$. Cocher les affirmations justes.",
        "choix": [r"$21 \div 3 = 7$.",
                  r"$21 \div 7 = 3$.",
                  r"Avec $21$ jetons, on forme $3$ groupes de $7$.",
                  r"$21 \div 3 = 18$.",
                  r"$7 \div 21 = 3$."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Lire le quadrillage dans les deux sens** : $3$ rangées de $7$ ou $7$ colonnes de $3$, toujours $21$ jetons (figure).
2. **Deux divisions** : $21 \div 3 = 7$ et $21 \div 7 = 3$ ; $21$ jetons font $3$ groupes de $7$.
3. **Écarter les pièges** : $21 - 3 = 18$ est une soustraction ; on divise $21$, le nombre de départ, et non $7$.

::: resultat
Justes : $21 \div 3 = 7$ ; $21 \div 7 = 3$ ; avec $21$ jetons, on forme $3$ groupes de $7$.
:::

::: attention Erreur fréquente
Inverser la division : on part toujours du nombre à partager, $21$, puis on divise par $3$ ou par $7$.
:::""",
        "figure_corrige": "d5_corrige",
    },
    # ================================================================ quiz 2 : restes et problèmes
    {
        "id": "e1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Groupes complets et reste",
        "partie": _P[3],
        "enonce": r"$29$ jetons rangés par groupes de $6$ : on obtient $4$ groupes complets et il reste $5$ jetons.",
        "reponse": True,
        "explication": r"""1. **Les groupes complets** : $6 \times 4 = 24$ ; un groupe de plus ferait $6 \times 5 = 30$, trop (figure).
2. **Le reste** : $29 - 24 = 5$ jetons, moins que $6$.
3. **Vérifier** : $29 = (6 \times 4) + 5$.

::: resultat
Vrai : $29 = (6 \times 4) + 5$.
:::

::: attention Erreur fréquente
Oublier le reste : $4$ groupes de $6$ ne font que $24$ jetons ; les $5$ autres restent à compter.
:::""",
        "figure_corrige": "e1_corrige",
    },
    {
        "id": "e2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une boîte de plus",
        "partie": _P[4],
        "enonce": r"On range $34$ livres dans des boîtes de $8$ livres. Combien de boîtes faut-il pour ranger tous les livres ?",
        "choix": [r"$5$ boîtes", r"$4$ boîtes", r"$2$ boîtes", r"$26$ boîtes"],
        "bonne": 0,
        "explication": r"""1. **Les boîtes pleines** : $8 \times 4 = 32$ ; on remplit $4$ boîtes (figure).
2. **Le reste** : $34 - 32 = 2$ livres n'ont pas de place.
3. **Revenir à la question** : pour ranger tous les livres, il faut une boîte de plus : $4 + 1 = 5$ boîtes.

::: resultat
Il faut $5$ boîtes.
:::

::: attention Erreur fréquente
Répondre $4$ : les $2$ livres qui restent doivent aussi être rangés.
:::""",
        "figure_corrige": "e2_corrige",
    },
    {
        "id": "e3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Partager des cartes",
        "partie": _P[5],
        "enonce": r"On partage $41$ cartes entre $6$ joueurs. Remettre dans l'ordre les étapes pour trouver la part de chacun.",
        "etapes": [r"Lire la question : on cherche la part de chaque joueur, donc on partage en $6$ parts.",
                   r"Chercher dans la table de $6$ : $6 \times 6 = 36$ ne dépasse pas $41$, mais $6 \times 7 = 42$ le dépasse.",
                   r"Calculer le reste : $41 - 36 = 5$ cartes, trop peu pour un nouveau tour.",
                   r"Répondre : $6$ cartes par joueur, et $5$ cartes restent sur la table."],
        "explication": r"""1. **Lire la question** : la part de chacun, c'est un partage en $6$ parts égales (figure).
2. **La table de $6$** : $6 \times 6 = 36$ et $6 \times 7 = 42$ ; on garde $6$ cartes par joueur.
3. **Le reste** : $41 - 36 = 5$ cartes ; on vérifie : $41 = (6 \times 6) + 5$.

::: resultat
Lire ; chercher dans la table ; calculer le reste ; répondre : $6$ cartes chacun, reste $5$.
:::

::: attention Erreur fréquente
Distribuer $7$ cartes à chacun : il en faudrait $42$, une de plus que les $41$ cartes.
:::""",
        "figure_corrige": "e3_corrige",
    },
    {
        "id": "e4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Un reste trop grand",
        "partie": _P[3],
        "enonce": r"Léna range $31$ jetons par groupes de $4$. Elle trouve $6$ groupes et un reste de $7$ jetons. Son résultat est juste.",
        "reponse": False,
        "explication": r"""1. **Regarder le reste** : $7$ jetons, c'est plus que $4$ ; on peut encore former un groupe (figure).
2. **Les groupes complets** : $4 \times 7 = 28$ ; $4 \times 8 = 32$ dépasse $31$.
3. **Le vrai reste** : $31 - 28 = 3$, donc $7$ groupes et un reste de $3$ : $31 = (4 \times 7) + 3$.

::: resultat
Faux : $7$ groupes de $4$ et un reste de $3$.
:::

::: attention Erreur fréquente
Garder un reste plus grand que la taille d'un groupe : le reste est toujours plus petit que le diviseur.
:::""",
        "figure_corrige": "e4_corrige",
    },
    {
        "id": "e5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Des bouquets",
        "partie": _P[5],
        "enonce": r"Un fleuriste a $44$ tulipes. Il fait le plus possible de bouquets de $6$ tulipes. Combien de tulipes lui reste-t-il ?",
        "nature": "nombre",
        "reponses": ["2"],
        "acceptees": ["2"],
        "refusees": ["7", "8"],
        "placeholder": "nombre",
        "unite": "tulipes",
        "explication": r"""1. **Lire la question** : on cherche ce qui reste après les bouquets de $6$ : on groupe (figure).
2. **Les bouquets complets** : $6 \times 7 = 42$ ; $6 \times 8 = 48$ dépasse $44$ ; il fait $7$ bouquets.
3. **Le reste** : $44 - 42 = 2$ ; on vérifie : $44 = (6 \times 7) + 2$.

::: resultat
Il reste $2$ tulipes.
:::

::: attention Erreur fréquente
Répondre le nombre de bouquets, $7$ : la question demande les tulipes qui restent.
:::""",
        "figure_corrige": "e5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Partager et grouper",
        "intro": "Faire des parts égales, former des groupes et trouver le résultat d'une division avec une table.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("d1", "d2", "d3", "d4", "d5")],
    },
    {
        "titre": "Restes et problèmes",
        "intro": "Trouver les groupes complets et le reste, revenir à la question et résoudre des problèmes de partage.",
        "duree": 8,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("e1", "e2", "e3", "e4", "e5")],
    },
]}
