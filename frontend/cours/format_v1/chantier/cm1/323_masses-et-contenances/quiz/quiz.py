# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Masses et contenances » (CM1, notion 323).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (tableaux de grandeurs et d'unités, balance en équilibre, barre pot plein = pot vide +
contenu, verre gradué, transvasement, bouteilles remplies et reste).
Vérifications : verif_quiz.py (grandeurs reconnues par leur unité, conversions recalculées, équilibre de la balance
recalculé, graduation lue, contenances rangées, reste recalculé, données absentes des sources).
Parties = sections I à VI du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Deux grandeurs à reconnaître",
    "Les unités de masse",
    "Comparer et mesurer des masses",
    "Les unités de contenance",
    "Transvaser et lire une graduation",
    "Résoudre et contrôler",
]

_CHAPITRE = {
    "notion": 323,
    "titre": "Masses et contenances",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : des masses
    {
        "id": "u1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Masse ou contenance",
        "partie": _P[0],
        "enonce": r"Quelle phrase parle d'une contenance ?",
        "choix": [r"Un aquarium peut contenir $60$ L d'eau.",
                  r"Une citrouille pèse $3$ kg.",
                  r"Un chien a une masse de $12$ kg.",
                  r"Une brique de lait pèse $1$ kg."],
        "bonne": 0,
        "explication": r"""1. **Repérer l'unité** : le litre (L) mesure une contenance ; le gramme et le kilogramme mesurent une masse (figure).
2. **Repérer le verbe** : « contenir » parle de ce qu'un récipient peut recevoir ; « pèse » et « a une masse » parlent d'une balance.
3. **Le piège du lait** : la brique contient du lait, mais la phrase donne sa masse, $1$ kg.

::: resultat
La phrase sur l'aquarium, qui peut contenir $60$ L, parle d'une contenance.
:::

::: attention Erreur fréquente
Penser « liquide », donc « contenance » : la brique de lait est pesée en kilogrammes, c'est une masse.
:::""",
        "figure_corrige": "u1_corrige",
    },
    {
        "id": "u2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Des kilogrammes aux grammes",
        "partie": _P[1],
        "enonce": r"Un sac de $3{,}6$ kg pèse $3\,600$ g.",
        "reponse": True,
        "explication": r"""1. **La relation** : $1$ kg vaut $1\,000$ g (figure).
2. **Décomposer** : $3{,}6$ kg, c'est $3$ kg et $6$ hg, soit $3\,000$ g et $600$ g.
3. **Recomposer** : $3\,000 + 600 = 3\,600$.

::: resultat
Vrai : $3{,}6$ kg, c'est $3\,600$ g.
:::

::: attention Erreur fréquente
Écrire $360$ g : le $6$ vaut $6$ hectogrammes, soit $600$ g, et non $60$ g.
:::""",
        "figure_corrige": "u2_corrige",
    },
    {
        "id": "u3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Changer d'unité de masse",
        "partie": _P[1],
        "enonce": r"Associer chaque masse à la même masse écrite dans une autre unité.",
        "gauche": [r"$0{,}45$ kg", r"$4\,500$ g", r"$450$ mg", r"$4{,}5$ t"],
        "droite": [r"$450$ g", r"$4{,}5$ kg", r"$0{,}45$ g", r"$4\,500$ kg"],
        "explication": r"""1. **Les relations** : $1$ t vaut $1\,000$ kg, $1$ kg vaut $1\,000$ g et $1$ g vaut $1\,000$ mg (figure).
2. **Multiplier vers une unité plus petite** : $0{,}45 \times 1\,000 = 450$, donc $0{,}45$ kg font $450$ g ; $4{,}5 \times 1\,000 = 4\,500$, donc $4{,}5$ t font $4\,500$ kg.
3. **Diviser vers une unité plus grande** : $4\,500 \div 1\,000 = 4{,}5$, donc $4\,500$ g font $4{,}5$ kg ; $450 \div 1\,000 = 0{,}45$, donc $450$ mg font $0{,}45$ g.

::: resultat
$0{,}45$ kg : $450$ g ; $4\,500$ g : $4{,}5$ kg ; $450$ mg : $0{,}45$ g ; $4{,}5$ t : $4\,500$ kg.
:::

::: attention Erreur fréquente
Associer d'après les chiffres $4$ et $5$ seulement : $450$ mg et $450$ g ne sont pas la même masse.
:::""",
        "figure_corrige": "u3_corrige",
    },
    {
        "id": "u4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Une balance en équilibre",
        "partie": _P[2],
        "enonce": r"La balance est en équilibre : un melon sur un plateau, des masses de $500$ g, $200$ g et $50$ g sur l'autre. Le melon pèse $700$ g.",
        "figure": "u4_enonce",
        "reponse": False,
        "explication": r"""1. **L'équilibre** : les deux plateaux portent la même masse (figure).
2. **Additionner les masses marquées** : $500 + 200 + 50 = 750$.
3. **Conclure** : le melon pèse $750$ g, et non $700$ g.

::: resultat
Faux : le melon pèse $750$ g.
:::

::: attention Erreur fréquente
Oublier la petite masse de $50$ g : toutes les masses du plateau comptent.
:::""",
        "figure_corrige": "u4_corrige",
    },
    {
        "id": "u5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Pot plein, pot vide",
        "partie": _P[2],
        "enonce": r"Un pot de confiture plein pèse $580$ g ; vide, il pèse $165$ g. Cocher les affirmations justes.",
        "choix": [r"La confiture pèse $415$ g.",
                  r"La confiture pèse $745$ g.",
                  r"La confiture pèse $0{,}415$ kg.",
                  r"Le pot vide est plus lourd que la confiture.",
                  r"Le pot plein pèse $0{,}58$ kg."],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Retirer la masse du pot** : $580 - 165 = 415$ : la confiture pèse $415$ g (figure).
2. **Convertir** : $415 \div 1\,000 = 0{,}415$ et $580 \div 1\,000 = 0{,}58$ : $415$ g, c'est $0{,}415$ kg ; $580$ g, c'est $0{,}58$ kg.
3. **Comparer** : $165 < 415$ : le pot vide est plus léger que la confiture ; $745$ est une somme, pas la masse de la confiture.

::: resultat
Justes : la confiture pèse $415$ g ; la confiture pèse $0{,}415$ kg ; le pot plein pèse $0{,}58$ kg.
:::

::: attention Erreur fréquente
Additionner les deux pesées ($580 + 165$) : la masse du pot plein contient déjà celle du pot vide.
:::""",
        "figure_corrige": "u5_corrige",
    },
    # ================================================================ quiz 2 : des contenances
    {
        "id": "v1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Des litres aux centilitres",
        "partie": _P[3],
        "enonce": r"Une bouteille de $2{,}9$ L contient $290$ cL.",
        "reponse": True,
        "explication": r"""1. **La relation** : $1$ L vaut $100$ cL (figure).
2. **Multiplier** : $2{,}9 \times 100 = 290$.
3. **Contrôler en décomposant** : $2$ L font $200$ cL et $9$ dL font $90$ cL ; $200 + 90 = 290$.

::: resultat
Vrai : $2{,}9$ L, c'est $290$ cL.
:::

::: attention Erreur fréquente
Écrire $29$ cL : $2{,}9 \times 10$ donne des décilitres, pas des centilitres.
:::""",
        "figure_corrige": "v1_corrige",
    },
    {
        "id": "v2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Lire une graduation",
        "partie": _P[4],
        "enonce": r"Combien d'eau contient ce verre gradué ?",
        "figure": "v2_enonce",
        "choix": [r"$340$ mL", r"$320$ mL", r"$302$ mL", r"$400$ mL"],
        "bonne": 0,
        "explication": r"""1. **La valeur d'un intervalle** : de $300$ à $400$ mL, il y a $5$ intervalles : $100 \div 5 = 20$ mL chacun (figure).
2. **Compter les traits** : le niveau est $2$ traits au-dessus de $300$ : $2 \times 20 = 40$.
3. **Lire** : $300 + 40 = 340$, en regardant la surface de l'eau à hauteur des yeux.

::: resultat
Le verre contient $340$ mL.
:::

::: attention Erreur fréquente
Compter $10$ mL par trait et lire $320$ mL : on calcule d'abord la valeur d'un intervalle.
:::""",
        "figure_corrige": "v2_corrige",
    },
    {
        "id": "v3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Ranger des contenances",
        "partie": _P[3],
        "enonce": r"Ranger ces contenances de la plus petite à la plus grande.",
        "etapes": [r"$42\ \text{cL}$", r"$0{,}57\ \text{L}$", r"$6{,}1\ \text{dL}$", r"$680\ \text{mL}$", r"$1{,}35\ \text{L}$"],
        "explication": r"""1. **Choisir une unité commune** : le centilitre ; $1$ L vaut $100$ cL, $1$ dL vaut $10$ cL et $10$ mL font $1$ cL (figure).
2. **Convertir** : $0{,}57 \times 100 = 57$ ; $6{,}1 \times 10 = 61$ ; $680 \div 10 = 68$ ; $1{,}35 \times 100 = 135$.
3. **Ranger les nombres de centilitres** : $42 < 57 < 61 < 68 < 135$.

::: resultat
De la plus petite à la plus grande : $42$ cL ; $0{,}57$ L ; $6{,}1$ dL ; $680$ mL ; $1{,}35$ L.
:::

::: attention Erreur fréquente
Ranger les nombres écrits sans convertir ($0{,}57$, puis $1{,}35$, puis $6{,}1$…) : les unités sont différentes.
:::""",
        "figure_corrige": "v3_corrige",
    },
    {
        "id": "v4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Comparer par transvasement",
        "partie": _P[4],
        "enonce": r"On remplit la carafe A, puis on verse tout son contenu dans la carafe B, vide : B déborde. Donc B a une plus grande contenance que A.",
        "reponse": False,
        "explication": r"""1. **Ce que dit le débordement** : B est pleine avant que A soit vide (figure).
2. **Comparer** : A contenait plus que ce que B peut recevoir.
3. **Conclure** : la contenance de A est plus grande que celle de B.

::: resultat
Faux : c'est A qui a la plus grande contenance.
:::

::: attention Erreur fréquente
Croire que la carafe qui déborde est la plus grande : elle déborde parce qu'elle est trop petite.
:::""",
        "figure_corrige": "v4_corrige",
    },
    {
        "id": "v5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Des bouteilles et un reste",
        "partie": _P[5],
        "enonce": r"Un bidon contient $4{,}2$ L d'eau. On remplit le plus possible de bouteilles de $75$ cL. Combien de centilitres reste-t-il dans le bidon ?",
        "nature": "nombre",
        "reponses": ["45"],
        "acceptees": ["45"],
        "refusees": ["30", "345", "5"],
        "placeholder": "nombre",
        "explication": r"""1. **Une seule unité** : $4{,}2 \times 100 = 420$ : le bidon contient $420$ cL (figure).
2. **Remplir les bouteilles** : $5 \times 75 = 375$ et $6 \times 75 = 450$ ; $450 > 420$, donc $5$ bouteilles pleines.
3. **Le reste** : $420 - 375 = 45$ ; contrôle : $375 + 45 = 420$.

::: resultat
Il reste $45$ cL dans le bidon.
:::

::: attention Erreur fréquente
Calculer $75 - 45 = 30$, ce qui manquerait pour une sixième bouteille : on demande ce qui reste dans le bidon.
:::""",
        "figure_corrige": "v5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Reconnaître et mesurer des masses",
        "intro": "Distinguer masse et contenance, convertir des masses, lire une balance, retirer la masse d'un récipient.",
        "duree": 8,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("u1", "u2", "u3", "u4", "u5")],
    },
    {
        "titre": "Contenances, graduations, problèmes",
        "intro": "Convertir et ranger des contenances, lire un verre gradué, comparer par transvasement, résoudre un problème.",
        "duree": 8,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("v1", "v2", "v3", "v4", "v5")],
    },
]}
