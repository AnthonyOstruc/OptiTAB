# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Raisonner en situation de proportionnalité » (CM2, notion 300).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (tableaux à deux lignes avec flèches « × » et « ÷ », contre-exemples, morceaux
assemblés, passage par l'unité, petit groupe, besoin exact puis achat réel).
Vérifications : verif_quiz.py (chaque flèche recalculée sur les deux lignes, contre-exemples refaits, assemblages,
passage par l'unité, pièges « + » expliqués, appariement unique, ordre des étapes, données absentes des sources).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Reconnaître une situation de proportionnalité",
    "Multiplier ou partager",
    "Assembler des quantités connues",
    "Choisir un chemin commode",
    "Résoudre un problème",
]

_CHAPITRE = {
    "notion": 300,
    "titre": "Raisonner en situation de proportionnalité",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : reconnaître, multiplier, partager
    {
        "id": "u1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Reconnaître la proportionnalité",
        "partie": _P[0],
        "enonce": r"Dans quelle situation le prix payé est-il proportionnel à la quantité achetée ?",
        "choix": [r"Des baguettes à $1{,}20\ \text{€}$ l'une : le prix et le nombre de baguettes.",
                  r"Un taxi à $3\ \text{€}$ de prise en charge, puis $2\ \text{€}$ par kilomètre : le prix et la distance.",
                  r"Un abonnement de cinéma à $30\ \text{€}$ par mois, quel que soit le nombre de séances : le prix et le nombre de séances.",
                  r"Une promotion : $1$ yaourt à $0{,}60\ \text{€}$, $4$ yaourts à $2\ \text{€}$ : le prix et le nombre de yaourts."],
        "bonne": 0,
        "explication": r"""1. **La même transformation** : $1{,}20 \times 2 = 2{,}40\ \text{€}$ pour $2$ baguettes, $1{,}20 \times 5 = 6\ \text{€}$ pour $5$ : quand le nombre de baguettes est multiplié, le prix l'est aussi (figure).
2. **Un contre-exemple pour chacune des autres** : taxi, $1\ \text{km}$ coûte $5\ \text{€}$ et $2\ \text{km}$ coûtent $7\ \text{€}$, or $7 \neq 10$ ; cinéma, le prix ne change pas ; yaourts, $0{,}60 \times 4 = 2{,}40$, or $2{,}40 \neq 2$.
3. **Conclure** : seules les baguettes, toutes au même prix, donnent une situation de proportionnalité.

::: resultat
Les baguettes à $1{,}20\ \text{€}$ l'une.
:::

::: attention Erreur fréquente
Croire que « le prix augmente avec la quantité » suffit : le prix du taxi augmente, mais les $3\ \text{€}$ de départ empêchent la proportionnalité.
:::""",
        "figure_corrige": "u1_corrige",
    },
    {
        "id": "u2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un contre-exemple suffit",
        "partie": _P[0],
        "enonce": r"Au marché, $1$ melon coûte $3\ \text{€}$ et $3$ melons coûtent $8\ \text{€}$. Le prix est proportionnel au nombre de melons.",
        "reponse": False,
        "explication": r"""1. **Le nombre de melons est multiplié par $3$** : on passe de $1$ à $3$ melons (figure).
2. **Si c'était proportionnel** : le prix serait lui aussi multiplié par $3$ : $3 \times 3 = 9\ \text{€}$.
3. **Comparer** : on paie $8\ \text{€}$, et $8 \neq 9$ : ce contre-exemple suffit pour répondre non.

::: resultat
Faux : $3$ melons devraient coûter $9\ \text{€}$ ; il y a une réduction, ce n'est pas proportionnel.
:::

::: attention Erreur fréquente
Répondre oui parce que le prix augmente avec le nombre de melons : il faut la **même** transformation sur les deux grandeurs.
:::""",
        "figure_corrige": "u2_corrige",
    },
    {
        "id": "u3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Trois fois plus",
        "partie": _P[1],
        "enonce": r"Pour $5$ bocaux de confiture, il faut $350\ \text{g}$ de sucre. Combien de grammes de sucre faut-il pour $15$ bocaux ?",
        "nature": "nombre",
        "reponses": ["1050"],
        "acceptees": ["1050", "1 050"],
        "refusees": ["360", "700", "3500"],
        "placeholder": "masse en grammes",
        "explication": r"""1. **Comparer les nombres de bocaux** : $15 = 5 \times 3$ : il y a trois fois plus de bocaux (figure).
2. **Même transformation pour le sucre** : $350 \times 3 = 1\,050\ \text{g}$.
3. **Contrôler** : $1\,050 \div 3 = 350\ \text{g}$ pour $5$ bocaux : on retrouve la donnée.

::: resultat
Il faut $1\,050\ \text{g}$ de sucre.
:::

::: attention Erreur fréquente
Ajouter $10$ aux deux grandeurs (on trouverait $360\ \text{g}$) : on ne fait pas « $+ 10$ », on multiplie les deux par le même nombre.
:::""",
        "figure_corrige": "u3_corrige",
    },
    {
        "id": "u4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Partager les deux grandeurs",
        "partie": _P[1],
        "enonce": r"$12$ brioches identiques coûtent $9\ \text{€}$. Alors $4$ brioches coûtent $3\ \text{€}$.",
        "reponse": True,
        "explication": r"""1. **Comparer les nombres de brioches** : $12 \div 3 = 4$ : on partage en trois (figure).
2. **Même transformation pour le prix** : $9 \div 3 = 3\ \text{€}$.
3. **Contrôler** : $3 \times 3 = 9\ \text{€}$, le prix des $12$ brioches.

::: resultat
Vrai : $4$ brioches coûtent $3\ \text{€}$.
:::

::: attention Erreur fréquente
Retirer $8$ aux deux grandeurs (on trouverait $1\ \text{€}$) : on partage les deux par le même nombre, on ne soustrait pas.
:::""",
        "figure_corrige": "u4_corrige",
    },
    {
        "id": "u5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une machine régulière",
        "partie": _P[1],
        "enonce": r"Une machine remplit $8$ bouteilles en $6$ minutes, toujours au même rythme. Cocher les affirmations justes.",
        "choix": [r"En $3$ minutes, elle remplit $4$ bouteilles.",
                  r"En $12$ minutes, elle remplit $16$ bouteilles.",
                  r"En $10$ minutes, elle remplit $12$ bouteilles.",
                  r"En $9$ minutes, elle remplit $12$ bouteilles.",
                  r"En $1$ minute, elle remplit $2$ bouteilles."],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Partager ou multiplier** : $6 \div 2 = 3$ minutes donnent $8 \div 2 = 4$ bouteilles ; $6 \times 2 = 12$ minutes donnent $8 \times 2 = 16$ bouteilles (figure).
2. **Assembler** : $9 = 6 + 3$, donc $8 + 4 = 12$ bouteilles en $9$ minutes.
3. **Écarter les autres** : de $6$ à $10$ minutes, on a ajouté $4$, ce n'est pas une multiplication ; en $1$ minute, ce n'est pas $2$ bouteilles, car $2 \times 6 = 12$ et $12 \neq 8$.

::: resultat
Justes : en $3$ minutes, $4$ bouteilles ; en $12$ minutes, $16$ bouteilles ; en $9$ minutes, $12$ bouteilles.
:::

::: attention Erreur fréquente
Ajouter le même nombre aux deux grandeurs ($6 + 4$ minutes et $8 + 4$ bouteilles) : en proportionnalité, on multiplie, on partage ou on assemble.
:::""",
        "figure_corrige": "u5_corrige",
    },
    # ================================================================ quiz 2 : assembler, unité, problème
    {
        "id": "v1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Réunir deux morceaux",
        "partie": _P[2],
        "enonce": r"Un tissu est vendu au même prix au mètre : $3\ \text{m}$ coûtent $12\ \text{€}$ et $4\ \text{m}$ coûtent $16\ \text{€}$. Alors $7\ \text{m}$ coûtent $28\ \text{€}$.",
        "reponse": True,
        "explication": r"""1. **Assembler deux morceaux** : $7 = 3 + 4$ (figure).
2. **Même assemblage pour les prix** : $12 + 16 = 28\ \text{€}$.
3. **Contrôler par le prix d'un mètre** : $12 \div 3 = 4\ \text{€}$ le mètre, et $4 \times 7 = 28\ \text{€}$.

::: resultat
Vrai : $7\ \text{m}$ de tissu coûtent $28\ \text{€}$.
:::

::: attention Erreur fréquente
Réunir les longueurs sans réunir les prix : quand on assemble deux morceaux, on assemble aussi leurs prix.
:::""",
        "figure_corrige": "v1_corrige",
    },
    {
        "id": "v2",
        "type": "associer",
        "niveau": "Découverte",
        "theme": "Passer par un ticket",
        "partie": _P[3],
        "enonce": r"$5$ tickets de bus coûtent $16\ \text{€}$. Associer chaque nombre de tickets à son prix.",
        "gauche": [r"$1$ ticket", r"$2$ tickets", r"$10$ tickets", r"$15$ tickets"],
        "droite": [r"$3{,}20\ \text{€}$", r"$6{,}40\ \text{€}$", r"$32\ \text{€}$", r"$48\ \text{€}$"],
        "explication": r"""1. **Passer par un ticket** : $16 \div 5 = 3{,}20\ \text{€}$ (figure).
2. **Multiplier à partir d'un ticket** : $3{,}20 \times 2 = 6{,}40\ \text{€}$.
3. **Multiplier à partir de $5$ tickets** : $10 = 5 \times 2$, donc $16 \times 2 = 32\ \text{€}$ ; $15 = 5 \times 3$, donc $16 \times 3 = 48\ \text{€}$.

::: resultat
$1$ ticket : $3{,}20\ \text{€}$. $2$ tickets : $6{,}40\ \text{€}$. $10$ tickets : $32\ \text{€}$. $15$ tickets : $48\ \text{€}$.
:::

::: attention Erreur fréquente
Ajouter : $10$ tickets, ce n'est pas $16 + 5\ \text{€}$ ; on double le nombre de tickets, donc on double le prix.
:::""",
        "figure_corrige": "v2_corrige",
    },
    {
        "id": "v3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Le passage par l'unité, dans l'ordre",
        "partie": _P[3],
        "enonce": r"$4$ pots de peinture identiques pèsent $10\ \text{kg}$. On cherche la masse de $7$ pots. Remettre les étapes dans l'ordre.",
        "etapes": [r"Nommer les deux grandeurs : le nombre de pots et la masse.",
                   r"Justifier la proportionnalité : les pots sont identiques.",
                   r"Passer par un pot : $10 \div 4 = 2{,}5\ \text{kg}.$",
                   r"Multiplier par $7$ : $2{,}5 \times 7 = 17{,}5\ \text{kg}.$",
                   r"Contrôler : $8$ pots pèseraient $20\ \text{kg}$, et $7$ pots un peu moins."],
        "explication": r"""1. **Avant de calculer** : on nomme les deux grandeurs, puis on justifie : des pots identiques ont tous la même masse (figure).
2. **Le chemin par l'unité** : $10 \div 4 = 2{,}5\ \text{kg}$ pour un pot, puis $2{,}5 \times 7 = 17{,}5\ \text{kg}$.
3. **Le contrôle à la fin** : $8$ pots pèseraient $10 \times 2 = 20\ \text{kg}$ ; $17{,}5\ \text{kg}$, un peu moins, est vraisemblable.

::: resultat
Nommer, justifier, passer par un pot, multiplier par $7$, contrôler : $7$ pots pèsent $17{,}5\ \text{kg}$.
:::

::: attention Erreur fréquente
Calculer avant d'avoir justifié : sans pots identiques, le passage par un pot n'aurait aucun sens.
:::""",
        "figure_corrige": "v3_corrige",
    },
    {
        "id": "v4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Un petit groupe commode",
        "partie": _P[3],
        "enonce": r"Une pile de $20$ pièces identiques mesure $3\ \text{cm}$ de haut. Une pile de $30$ de ces pièces mesure $4\ \text{cm}$.",
        "reponse": False,
        "explication": r"""1. **Choisir un petit groupe commode** : $10$ pièces, c'est la moitié de $20$ pièces : $3 \div 2 = 1{,}5\ \text{cm}$ (figure).
2. **Assembler** : $30 = 20 + 10$, donc $3 + 1{,}5 = 4{,}5\ \text{cm}$.
3. **Comparer** : $4{,}5 \neq 4$ : l'affirmation est fausse.

::: resultat
Faux : $30$ pièces mesurent $4{,}5\ \text{cm}$.
:::

::: attention Erreur fréquente
Ajouter $1\ \text{cm}$ parce qu'on ajoute $10$ pièces : $10$ pièces mesurent $1{,}5\ \text{cm}$, pas $1\ \text{cm}$.
:::""",
        "figure_corrige": "v4_corrige",
    },
    {
        "id": "v5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Besoin exact et achat réel",
        "partie": _P[4],
        "enonce": r"Pour une fête, on prévoit $3$ ballons pour $2$ enfants. Il y a $26$ enfants. Les ballons sont vendus par sachets de $10$. Combien de sachets faut-il acheter ?",
        "nature": "nombre",
        "reponses": ["4"],
        "acceptees": ["4"],
        "refusees": ["39", "3", "3,9"],
        "placeholder": "nombre de sachets",
        "explication": r"""1. **Le besoin exact** : $26 = 2 \times 13$, donc il faut $3 \times 13 = 39$ ballons (figure).
2. **L'achat réel** : $3$ sachets font $30$ ballons, c'est trop peu ; $4$ sachets font $40$ ballons.
3. **Vérifier** : $40 > 39$ : chaque enfant a ses ballons, et il en reste $1$.

::: resultat
Il faut acheter $4$ sachets.
:::

::: attention Erreur fréquente
Répondre $39$ (des ballons, pas des sachets) ou $3$ (seulement $30$ ballons) : on achète des sachets entiers, assez pour couvrir tout le besoin.
:::""",
        "figure_corrige": "v5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Reconnaître et transformer",
        "intro": "Reconnaître une situation de proportionnalité, trouver un contre-exemple, puis multiplier ou partager les deux grandeurs de la même façon.",
        "duree": 7,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("u1", "u2", "u3", "u4", "u5")],
    },
    {
        "titre": "Assembler, passer par l'unité, résoudre",
        "intro": "Réunir des quantités connues, passer par l'unité ou par un petit groupe, puis distinguer le besoin exact de l'achat réel.",
        "duree": 7,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("v1", "v2", "v3", "v4", "v5")],
    },
]}
