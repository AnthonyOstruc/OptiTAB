# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Tables, facteurs et multiples » (CE2, notion 339).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (objets rangés en groupes égaux : rangées, paquets entourés, paires ; bande de dix
groupes ; tableaux des facteurs, des produits et des chiffres des unités).
Vérifications : verif_quiz.py (objets des figures recomptés groupe par groupe, produits et facteurs manquants
recalculés, méthodes de calcul refaites, pièges recalculés : un objet ajouté au lieu d'un groupe, multiple et
facteur inversés, zéro confondu avec un, double au lieu de moitié).
Parties = sections I à V du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py) ; les produits des tables
sont forcément ceux des tables du cours.
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Compter des groupes égaux",
    "Les tables",
    "Reconnaître un multiple",
    "Zéro, un et dix",
    "Pairs et impairs",
]

_CHAPITRE = {
    "notion": 339,
    "titre": "Tables, facteurs et multiples",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : groupes égaux et tables
    {
        "id": "m1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Des rangées égales",
        "partie": _P[0],
        "enonce": r"Une boîte contient $4$ rangées de $6$ œufs. Quelle multiplication donne le nombre d'œufs ?",
        "figure": "m1_enonce",
        "choix": [r"$4 \times 6$", r"$4 + 6$", r"$6 + 6 + 6$", r"$4 \times 10$"],
        "bonne": 0,
        "explication": r"""1. **Des groupes égaux** : chaque rangée contient $6$ œufs et il y a $4$ rangées (figure).
2. **Écrire la multiplication** : $6 + 6 + 6 + 6 = 24$ ; quatre groupes de $6$, c'est $4 \times 6 = 24$.
3. **Les mots** : $4$ et $6$ sont les facteurs, $24$ est le produit.

::: resultat
$4 \times 6$ : la boîte contient $24$ œufs.
:::

::: attention Erreur fréquente
Additionner les deux nombres, $4 + 6 = 10$ : on compterait les rangées et une seule rangée, pas tous les œufs.
:::""",
        "figure_corrige": "m1_corrige",
    },
    {
        "id": "m2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "D'une addition à une multiplication",
        "partie": _P[0],
        "enonce": r"$8 + 8 + 8 + 8 + 8$ s'écrit $5 \times 8$.",
        "reponse": True,
        "explication": r"""1. **Compter les termes** : on ajoute $5$ fois le nombre $8$ : ce sont cinq groupes de $8$ (figure).
2. **Écrire la multiplication** : $8 + 8 + 8 + 8 + 8 = 5 \times 8$.
3. **Calculer** : $5 \times 8 = 40$ ; on peut aussi écrire $8 \times 5 = 40$.

::: resultat
Vrai : $8 + 8 + 8 + 8 + 8 = 5 \times 8 = 40$.
:::

::: attention Erreur fréquente
Écrire $8 \times 8$ en prenant le nombre répété deux fois : il y a $5$ termes, donc $5$ groupes.
:::""",
        "figure_corrige": "m2_corrige",
    },
    {
        "id": "m3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Le facteur manquant",
        "partie": _P[1],
        "enonce": r"Associer chaque égalité à compléter à son facteur manquant.",
        "gauche": [r"$4 \times \ldots = 32$", r"$\ldots \times 7 = 42$", r"$9 \times \ldots = 27$", r"$\ldots \times 8 = 40$"],
        "droite": [r"$8$", r"$6$", r"$3$", r"$5$"],
        "explication": r"""1. **Chercher dans une table** : pour $4 \times \ldots = 32$, on récite la table de $4$ jusqu'à $32$ : $4 \times 8 = 32$ (figure).
2. **Les autres égalités** : $6 \times 7 = 42$ ; $9 \times 3 = 27$ ; $5 \times 8 = 40$.
3. **Contrôler** : chaque facteur trouvé redonne bien le produit écrit.

::: resultat
$4 \times \ldots = 32$ : $8$ ; $\ldots \times 7 = 42$ : $6$ ; $9 \times \ldots = 27$ : $3$ ; $\ldots \times 8 = 40$ : $5$.
:::

::: attention Erreur fréquente
Soustraire au lieu de chercher un facteur : $32 - 4 = 28$ ne répond pas ; on cherche combien de groupes de $4$ font $32$.
:::""",
        "figure_corrige": "m3_corrige",
    },
    {
        "id": "m4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Un groupe de plus",
        "partie": _P[1],
        "enonce": r"Léa retrouve $6 \times 8$ à partir de $6 \times 7 = 42$ : elle ajoute $1$ et trouve $43$. Son résultat est juste.",
        "reponse": False,
        "explication": r"""1. **Ce qui change** : $6 \times 7$, ce sont $7$ groupes de $6$ ; $6 \times 8$, ce sont $8$ groupes de $6$ : il y a un groupe de $6$ de plus (figure).
2. **Ajouter un groupe entier** : $42 + 6 = 48$, donc $6 \times 8 = 48$.
3. **Conclure** : Léa a ajouté un seul objet au lieu d'un groupe de $6$.

::: resultat
Faux : $6 \times 8 = 42 + 6 = 48$.
:::

::: attention Erreur fréquente
Ajouter $1$ quand on passe à un groupe de plus : on ajoute tout le contenu d'un groupe.
:::""",
        "figure_corrige": "m4_corrige",
    },
    {
        "id": "m5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Retrouver un produit oublié",
        "partie": _P[1],
        "enonce": r"On veut retrouver $7 \times 9$ sans la table. Cocher les méthodes justes.",
        "choix": [r"$7 \times 10 = 70$, puis on enlève $7$.",
                  r"$7 \times 5 = 35$, puis on ajoute $7 \times 4 = 28$.",
                  r"$7 \times 8 = 56$, puis on ajoute $7$.",
                  r"$7 \times 10 = 70$, puis on enlève $1$.",
                  r"$7 \times 8 = 56$, puis on ajoute $1$."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Partir de dix groupes** : $7 \times 10 = 70$ ; $7 \times 9$, c'est un groupe de $7$ de moins : $70 - 7 = 63$ (figure).
2. **D'autres chemins** : $7 \times 5 + 7 \times 4 = 35 + 28 = 63$ ; $7 \times 8 + 7 = 56 + 7 = 63$.
3. **Les pièges** : enlever ou ajouter $1$ ne change le produit que d'une unité ; on trouverait $69$ ou $57$ au lieu de $63$.

::: resultat
Justes : $7 \times 10 = 70$, puis on enlève $7$ ; $7 \times 5 = 35$, puis on ajoute $7 \times 4 = 28$ ; $7 \times 8 = 56$, puis on ajoute $7$.
:::

::: attention Erreur fréquente
Enlever $1$ au lieu d'un groupe : $70 - 1 = 69$ ; passer de dix groupes à neuf groupes enlève un groupe entier de $7$.
:::""",
        "figure_corrige": "m5_corrige",
    },
    # ================================================================ quiz 2 : multiples, zéro, un, dix, pairs
    {
        "id": "n1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Des paquets complets",
        "partie": _P[2],
        "enonce": r"$32$ est un multiple de $4$.",
        "reponse": True,
        "explication": r"""1. **Faire des paquets de $4$** : $4$, $8$, $12$, $16$, $20$, $24$, $28$, $32$ : on arrive à $32$ avec $8$ paquets complets (figure).
2. **Écrire la multiplication** : $4 \times 8 = 32$.
3. **Conclure** : $32$ s'obtient avec des paquets de $4$ complets, sans objet seul.

::: resultat
Vrai : $32 = 4 \times 8$, c'est un multiple de $4$.
:::

::: attention Erreur fréquente
Confondre multiple et facteur : $32$ est un multiple de $4$, mais $4$ n'est pas un multiple de $32$.
:::""",
        "figure_corrige": "n1_corrige",
    },
    {
        "id": "n2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le chiffre des unités",
        "partie": _P[4],
        "enonce": r"Lequel de ces nombres est pair ?",
        "choix": [r"$358$", r"$583$", r"$835$", r"$853$"],
        "bonne": 0,
        "explication": r"""1. **Regarder le chiffre des unités** : $358$ finit par $8$ ; $583$ et $853$ finissent par $3$ ; $835$ finit par $5$ (figure).
2. **Pair** : un nombre qui finit par $0$, $2$, $4$, $6$ ou $8$ est pair : $358 = 2 \times 179$.
3. **Impair** : $583$, $835$ et $853$ finissent par un chiffre impair : rangés par deux, il reste un objet seul.

::: resultat
$358$ est pair : $358 = 2 \times 179$.
:::

::: attention Erreur fréquente
Regarder le premier chiffre : $835$ commence par $8$ mais finit par $5$, il est impair.
:::""",
        "figure_corrige": "n2_corrige",
    },
    {
        "id": "n3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Zéro, un et dix",
        "partie": _P[3],
        "enonce": r"Ranger ces produits du plus petit au plus grand.",
        "etapes": [r"$0 \times 38$", r"$1 \times 9$", r"$10 \times 3$", r"$1 \times 38$", r"$10 \times 9$"],
        "explication": r"""1. **Zéro et un** : $0 \times 38 = 0$, aucun groupe ; $1 \times 9 = 9$ et $1 \times 38 = 38$, un seul groupe (figure).
2. **Dix** : $10 \times 3 = 30$ et $10 \times 9 = 90$ : avec dix groupes, le chiffre passe aux dizaines.
3. **Ranger** : $0 < 9 < 30 < 38 < 90$.

::: resultat
$0 \times 38$ ; $1 \times 9$ ; $10 \times 3$ ; $1 \times 38$ ; $10 \times 9$.
:::

::: attention Erreur fréquente
Croire que $0 \times 38$ vaut $38$ : multiplier par zéro, c'est prendre aucun groupe ; le produit est $0$.
:::""",
        "figure_corrige": "n3_corrige",
    },
    {
        "id": "n4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Facteur ou multiple ?",
        "partie": _P[2],
        "enonce": r"Comme $5 \times 9 = 45$, le nombre $5$ est un multiple de $45$.",
        "reponse": False,
        "explication": r"""1. **Les mots** : dans $5 \times 9 = 45$, $5$ et $9$ sont les facteurs, $45$ est le produit (figure).
2. **Le multiple** : $45$ se forme avec $9$ paquets complets de $5$ : $45$ est un multiple de $5$, et aussi de $9$.
3. **Dans l'autre sens** : avec des paquets de $45$, on obtient $0$, $45$, $90$… ; $5$ n'en fait pas partie.

::: resultat
Faux : $45$ est un multiple de $5$ ; $5$ n'est pas un multiple de $45$.
:::

::: attention Erreur fréquente
Inverser les deux mots : le multiple est le nombre formé de paquets complets ; le facteur donne la taille d'un paquet.
:::""",
        "figure_corrige": "n4_corrige",
    },
    {
        "id": "n5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Ranger par paires",
        "partie": _P[4],
        "enonce": r"Lina range $46$ chaussettes par paires. Combien de paires complètes obtient-elle ?",
        "nature": "nombre",
        "reponses": ["23"],
        "acceptees": ["23"],
        "refusees": ["92", "46", "44"],
        "placeholder": "nombre",
        "unite": "paires",
        "explication": r"""1. **Pair ou impair** : $46$ finit par $6$, il est pair : toutes les chaussettes se rangent par deux, aucune ne reste seule (figure).
2. **Compter les paires** : $46 = 40 + 6$ ; $40$ chaussettes font $20$ paires et $6$ chaussettes en font $3$ : $20 + 3 = 23$.
3. **Contrôler** : $2 \times 23 = 46$.

::: resultat
Lina obtient $23$ paires complètes.
:::

::: attention Erreur fréquente
Doubler au lieu de grouper par deux, $2 \times 46 = 92$ : une paire contient deux chaussettes, il y a moins de paires que de chaussettes.
:::""",
        "figure_corrige": "n5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Groupes égaux et tables",
        "intro": "Écrire une multiplication à partir de groupes égaux, retrouver un facteur et un produit oublié dans les tables.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("m1", "m2", "m3", "m4", "m5")],
    },
    {
        "titre": "Multiples, zéro, un, dix et pairs",
        "intro": "Reconnaître un multiple, multiplier par zéro, un et dix, distinguer les nombres pairs et impairs.",
        "duree": 8,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("n1", "n2", "n3", "n4", "n5")],
    },
]}
