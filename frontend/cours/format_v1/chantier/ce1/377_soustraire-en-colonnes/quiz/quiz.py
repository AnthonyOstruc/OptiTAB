# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Soustraire en colonnes » (CE1, notion 377).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12). Format album du CE1 : énoncés courts, une image par question.
Figures : figures/figures.py (soustractions posées dans des colonnes M, C, D, U teintées ; chiffres barrés et
nouvelles valeurs écrites au-dessus ; additions de vérification avec retenues ; ardoise ; livre).
Vérifications : verif_quiz.py (soustractions refaites colonne par colonne avec les échanges ; échanges, retenues et
alignement relus sur les figures ; erreurs des élèves recalculées : bas moins haut, échange non décompté, zéros
comptés pour 10).
Parties = sections 1 à 5 du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Poser la soustraction",
    "Quand le chiffre du haut est trop petit",
    "Un zéro au milieu",
    "Retirer à 1 000",
    "Vérifier avec une addition",
]

_CHAPITRE = {
    "notion": 377,
    "titre": "Soustraire en colonnes",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : poser, échanger, zéro au milieu
    {
        "id": "r1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Unités sous unités",
        "partie": _P[0],
        "enonce": r"Pour poser $496 - 52$, sous quel chiffre de $496$ écrit-on le $2$ de $52$ ?",
        "figure": "r1_enonce",
        "choix": [r"Sous le $6$", r"Sous le $9$", r"Sous le $4$", r"À droite du $6$"],
        "bonne": 0,
        "explication": r"""1. **Unités sous unités** : le $2$ de $52$ est un chiffre des unités, comme le $6$ de $496$ (figure).
2. **Dizaines sous dizaines** : le $5$ de $52$ va sous le $9$.
3. **Calculer** : $6 - 2 = 4$ ; $9 - 5 = 4$ ; il reste $4$ centaines. Donc $496 - 52 = 444$.

::: resultat
Sous le $6$ : unités sous unités.
:::

::: attention Erreur fréquente
Écrire $52$ à gauche, le $2$ sous le $9$ : on mélange alors les dizaines et les unités.
:::""",
        "figure_corrige": "r1_corrige",
    },
    {
        "id": "r2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Sans échange",
        "partie": _P[0],
        "enonce": r"Pour calculer $687 - 254$ en colonnes, aucun échange n'est nécessaire.",
        "figure": "r2_enonce",
        "reponse": True,
        "explication": r"""1. **Bien poser** : $687$, le plus grand, en haut ; $254$ en bas, unités sous unités (figure).
2. **Chaque colonne** : en haut, $7 > 4$, $8 > 5$ et $6 > 2$ : on peut toujours retirer.
3. **Calculer** : $7 - 4 = 3$ ; $8 - 5 = 3$ ; $6 - 2 = 4$. Donc $687 - 254 = 433$.

::: resultat
Vrai : aucun échange, et $687 - 254 = 433$.
:::

::: attention Erreur fréquente
Écrire le plus petit nombre en haut : le plus grand nombre va toujours en haut.
:::""",
        "figure_corrige": "r2_corrige",
    },
    {
        "id": "r3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Repérer les échanges",
        "partie": _P[1],
        "enonce": r"Associer chaque soustraction aux échanges qu'il faut faire.",
        "figure": "r3_enonce",
        "gauche": [r"$784 - 361$", r"$784 - 356$", r"$784 - 391$", r"$784 - 396$"],
        "droite": [r"aucun échange", r"un échange, pour les unités", r"un échange, pour les dizaines", r"deux échanges"],
        "explication": r"""1. **Les unités** : en haut, $4$ ; on ne peut pas retirer $6$ : on ouvre une dizaine pour $784 - 356$ et $784 - 396$ (figure).
2. **Les dizaines** : en haut, $8$ ; on ne peut pas retirer $9$ : on ouvre une centaine pour $784 - 391$ et $784 - 396$.
3. **Les résultats** : $784 - 361 = 423$ ; $784 - 356 = 428$ ; $784 - 391 = 393$ ; $784 - 396 = 388$.

::: resultat
$784 - 361$ : aucun échange ; $784 - 356$ : les unités ; $784 - 391$ : les dizaines ; $784 - 396$ : deux échanges.
:::

::: attention Erreur fréquente
Penser qu'il n'y a pas d'échange parce que le nombre du bas est plus petit : on regarde chaque colonne, une par une.
:::""",
        "figure_corrige": "r3_corrige",
    },
    {
        "id": "r4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le haut moins le bas",
        "partie": _P[1],
        "enonce": r"Dans $652 - 138$, pour la colonne des unités, on calcule $8 - 2 = 6$.",
        "figure": "r4_enonce",
        "reponse": False,
        "explication": r"""1. **Le haut moins le bas** : en haut, $2$ ; en bas, $8$ : $2$ est trop petit (figure).
2. **Ouvrir une dizaine** : $5$ dizaines deviennent $4$, et j'ai $12$ unités : $12 - 8 = 4$.
3. **La suite** : $4 - 3 = 1$ ; $6 - 1 = 5$. Donc $652 - 138 = 514$.

::: resultat
Faux : on ouvre une dizaine, puis $12 - 8 = 4$.
:::

::: attention Erreur fréquente
Calculer le bas moins le haut ($8 - 2$) : on n'inverse jamais, on échange.
:::""",
        "figure_corrige": "r4_corrige",
    },
    {
        "id": "r5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un zéro au milieu",
        "partie": _P[2],
        "enonce": r"Pour calculer $705 - 248$, cocher les phrases justes.",
        "figure": "r5_enonce",
        "choix": [r"Il n'y a pas de dizaine à ouvrir : on ouvre une centaine.",
                  r"Après les échanges, il reste $6$ centaines et $9$ dizaines.",
                  r"On a $15$ unités : $15 - 8 = 7$.",
                  r"Le $0$ des dizaines reste $0$.",
                  r"Le résultat est $543$."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Le zéro** : pas de dizaine à ouvrir ; j'ouvre une centaine : $7$ devient $6$, et j'ai $10$ dizaines (figure).
2. **Les unités** : j'échange une de ces dizaines : il reste $9$ dizaines, et j'ai $15$ unités ; $15 - 8 = 7$.
3. **La suite** : $9 - 4 = 5$ ; $6 - 2 = 4$. Donc $705 - 248 = 457$.

::: resultat
Justes : on ouvre une centaine ; il reste $6$ centaines et $9$ dizaines ; $15 - 8 = 7$.
:::

::: attention Erreur fréquente
Calculer le bas moins le haut dans chaque colonne ($543$), ou laisser le $0$ des dizaines sans le changer.
:::""",
        "figure_corrige": "r5_corrige",
    },
    # ================================================================ quiz 2 : 1 000, vérifier
    {
        "id": "s1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Ouvrir le mille",
        "partie": _P[3],
        "enonce": r"$1\,000 - 263 = 847$",
        "figure": "s1_enonce",
        "reponse": False,
        "explication": r"""1. **Ouvrir le mille** : $1\,000$, c'est $9$ centaines, $9$ dizaines et $10$ unités (figure).
2. **Calculer** : $10 - 3 = 7$ ; $9 - 6 = 3$ ; $9 - 2 = 7$.
3. **Le résultat** : $1\,000 - 263 = 737$.

::: resultat
Faux : $1\,000 - 263 = 737$.
:::

::: attention Erreur fréquente
Compter chaque zéro pour $10$ ($847$) : seules les unités deviennent $10$ ; les dizaines et les centaines deviennent $9$.
:::""",
        "figure_corrige": "s1_corrige",
    },
    {
        "id": "s2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L'addition qui vérifie",
        "partie": _P[4],
        "enonce": r"Pour vérifier $815 - 349 = 466$, quelle addition faut-il faire ?",
        "figure": "s2_enonce",
        "choix": [r"$466 + 349$", r"$815 + 349$", r"$815 + 466$", r"$466 - 349$"],
        "bonne": 0,
        "explication": r"""1. **La règle** : résultat + nombre retiré = nombre de départ (figure).
2. **Ici** : le résultat est $466$ et le nombre retiré est $349$ : on calcule $466 + 349$.
3. **Calculer** : $466 + 349 = 815$ : on retrouve le départ, la soustraction est juste.

::: resultat
$466 + 349$.
:::

::: attention Erreur fréquente
Ajouter le nombre de départ ($815 + 349$) : on ajoute le résultat et le nombre retiré.
:::""",
        "figure_corrige": "s2_corrige",
    },
    {
        "id": "s3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Retirer à 1 000",
        "partie": _P[3],
        "enonce": r"Pour calculer $1\,000 - 584$, ranger les étapes dans l'ordre.",
        "figure": "s3_enonce",
        "etapes": [r"Ouvrir le mille : $9$ centaines, $9$ dizaines et $10$ unités.",
                   r"Les unités : $10 - 4 = 6.$",
                   r"Les dizaines : $9 - 8 = 1.$",
                   r"Les centaines : $9 - 5 = 4.$"],
        "explication": r"""1. **D'abord ouvrir** : il n'y a ni unités, ni dizaines, ni centaines : on ouvre le mille (figure).
2. **De droite à gauche** : les unités, puis les dizaines, puis les centaines.
3. **Le résultat** : $1\,000 - 584 = 416$.

::: resultat
Ouvrir le mille, puis les unités, les dizaines, les centaines : $1\,000 - 584 = 416$.
:::

::: attention Erreur fréquente
Commencer par les centaines : on calcule toujours de droite à gauche.
:::""",
        "figure_corrige": "s3_corrige",
    },
    {
        "id": "s4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "La vérification de Tom",
        "partie": _P[4],
        "enonce": r"Tom calcule $623 - 185$ et trouve $448$. Il vérifie : $448 + 185 = 633$. Tom s'est trompé.",
        "figure": "s4_enonce",
        "reponse": True,
        "explication": r"""1. **La vérification** : on doit retrouver $623$ ; Tom trouve $633$ : il s'est trompé (figure).
2. **Refaire** : $13 - 5 = 8$ ; le $2$ des dizaines devient $1$ : $11 - 8 = 3$ ; $5 - 1 = 4$. Donc $623 - 185 = 438$.
3. **Vérifier** : $438 + 185 = 623$ : cette fois, on retrouve le départ.

::: resultat
Vrai : $623 - 185 = 438$, pas $448$.
:::

::: attention Erreur fréquente
Oublier d'enlever $1$ à la colonne qui a donné : Tom a gardé $2$ dizaines au lieu de $1$.
:::""",
        "figure_corrige": "s4_corrige",
    },
    {
        "id": "s5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Le livre de Lina",
        "partie": _P[4],
        "enonce": r"Un livre a $512$ pages. Lina en a déjà lu une partie. Il lui reste $276$ pages à lire. Combien de pages Lina a-t-elle déjà lues ?",
        "figure": "s5_enonce",
        "nature": "nombre",
        "reponses": ["236"],
        "acceptees": ["236"],
        "refusees": ["364", "246", "788"],
        "unite": "pages",
        "placeholder": "nombre",
        "explication": r"""1. **La soustraction** : pour trouver les pages déjà lues, on calcule $512 - 276$ (figure).
2. **Les échanges** : $12 - 6 = 6$ ; le $1$ des dizaines devient $0$ ; j'ouvre une centaine : $10 - 7 = 3$ ; $4 - 2 = 2$. Donc $512 - 276 = 236$.
3. **Vérifier** : $236 + 276 = 512$ : on retrouve le livre entier.

::: resultat
$236$ pages.
:::

::: attention Erreur fréquente
Calculer le bas moins le haut ($364$), ou oublier d'enlever $1$ aux dizaines ($246$).
:::""",
        "figure_corrige": "s5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Poser et échanger",
        "intro": "Bien poser une soustraction, repérer quand il faut échanger, et traverser un zéro au milieu.",
        "duree": 6,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("r1", "r2", "r3", "r4", "r5")],
    },
    {
        "titre": "Le mille et la vérification",
        "intro": "Retirer un nombre à 1 000, puis vérifier une soustraction avec une addition.",
        "duree": 6,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("s1", "s2", "s3", "s4", "s5")],
    },
]}
