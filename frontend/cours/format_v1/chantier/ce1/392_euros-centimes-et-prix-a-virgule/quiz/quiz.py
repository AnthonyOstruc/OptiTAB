# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Euros, centimes et prix à virgule » (CE1, notion 392).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12). Format album du CE1 : énoncés courts, une image par question.
Figures : figures/figures.py (pièces et billets dessinés, étiquettes de prix, cases « euros , centimes » d'un prix à
virgule, sauts du prix jusqu'à la somme payée ; au corrigé, les calculs et les centimes en vert).
Vérifications : verif_quiz.py (pièces relues et ajoutées ; prix écrits avec deux chiffres de centimes ; conversions en
centimes, comparaisons, totaux et monnaie recalculés ; erreurs des élèves retrouvées : pièces comptées au lieu de leur
valeur, zéro des centimes oublié, euros oubliés, prix payé confondu avec la monnaie).
Parties = sections 1 à 4 du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:4].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Pièces et billets",
    "Lire un prix à virgule",
    "Tout écrire en centimes",
    "Calculer avec des prix",
]

_CHAPITRE = {
    "notion": 392,
    "titre": "Euros, centimes et prix à virgule",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : pièces et billets, lire un prix à virgule
    {
        "id": "e1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Compter des pièces",
        "partie": _P[0],
        "enonce": r"Combien valent ensemble ces pièces ?",
        "figure": "e1_enonce",
        "choix": [r"$82$ centimes", r"$4$ centimes", r"$80$ centimes", r"$82$ €"],
        "bonne": 0,
        "explication": r"""1. **Lire chaque pièce** : $50$ c, $20$ c, $10$ c et $2$ c (figure).
2. **Ajouter les valeurs** : $50 + 20 + 10 + 2 = 82$.
3. **Écrire l'unité** : ce sont des centimes.

::: resultat
Les pièces valent $82$ centimes.
:::

::: attention Erreur fréquente
Compter les pièces ($4$) au lieu d'ajouter leurs valeurs.
:::""",
        "figure_corrige": "e1_corrige",
    },
    {
        "id": "e2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un euro en centimes",
        "partie": _P[0],
        "enonce": r"Deux pièces de $50$ centimes valent autant qu'une pièce de $1$ €.",
        "figure": "e2_enonce",
        "reponse": True,
        "explication": r"""1. **Ajouter les deux pièces** : $50 + 50 = 100$ centimes (figure).
2. **Se souvenir** : $1$ €, c'est $100$ centimes.
3. **Comparer** : $100$ centimes de chaque côté.

::: resultat
Vrai : les deux pièces de $50$ centimes valent $1$ €.
:::

::: attention Erreur fréquente
Croire que la grosse pièce vaut plus parce qu'elle est seule : on compare les valeurs, pas le nombre de pièces.
:::""",
        "figure_corrige": "e2_corrige",
    },
    {
        "id": "e3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Écrire un prix",
        "partie": _P[1],
        "enonce": r"Associer chaque somme à son prix écrit avec une virgule.",
        "figure": "e3_enonce",
        "gauche": [r"$4$ € et $7$ centimes", r"$4$ € et $70$ centimes", r"$7$ € et $40$ centimes", r"$7$ € et $4$ centimes"],
        "droite": [r"$4{,}07$ €", r"$4{,}70$ €", r"$7{,}40$ €", r"$7{,}04$ €"],
        "explication": r"""1. **Avant la virgule** : les euros (figure).
2. **Après la virgule** : les centimes, toujours avec deux chiffres ; $7$ centimes s'écrit $07$.
3. **Placer** : $4$ et $07$ ; $4$ et $70$ ; $7$ et $40$ ; $7$ et $04$.

::: resultat
$4$ € et $7$ centimes : $4{,}07$ € ; $4$ € et $70$ centimes : $4{,}70$ € ; $7$ € et $40$ centimes : $7{,}40$ € ; $7$ € et $4$ centimes : $7{,}04$ €.
:::

::: attention Erreur fréquente
Oublier le zéro : $4{,}7$ € voudrait dire $4$ € et $70$ centimes.
:::""",
        "figure_corrige": "e3_corrige",
    },
    {
        "id": "e4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le zéro des centimes",
        "partie": _P[1],
        "enonce": r"$6$ € et $5$ centimes s'écrit $6{,}5$ €.",
        "figure": "e4_enonce",
        "reponse": False,
        "explication": r"""1. **Les euros** : trois pièces de $2$ €, $6$ € avant la virgule (figure).
2. **Les centimes avec deux chiffres** : $5$ centimes s'écrit $05$.
3. **Écrire** : $6{,}05$ €.

::: resultat
Faux : on écrit $6{,}05$ €.
:::

::: attention Erreur fréquente
Écrire $6{,}5$ € : cela voudrait dire $6$ € et $50$ centimes.
:::""",
        "figure_corrige": "e4_corrige",
    },
    {
        "id": "e5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Lire une étiquette",
        "partie": _P[1],
        "enonce": r"Une étiquette affiche $3{,}60$ €. Cocher les phrases justes.",
        "figure": "e5_enonce",
        "choix": [r"Il y a $3$ euros.", r"Il y a $60$ centimes en plus des euros.", r"C'est $3$ € et $6$ centimes.",
                  r"Ce prix vaut $360$ centimes.", r"C'est moins de $3$ €."],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Avant la virgule** : $3$ euros ; **après** : $60$ centimes (figure).
2. **Tout en centimes** : $300 + 60 = 360$ centimes.
3. **Les autres** : $6$ centimes s'écrirait $3{,}06$ € ; et $3$ € et $60$ centimes, c'est plus que $3$ €.

::: resultat
Justes : Il y a $3$ euros ; Il y a $60$ centimes en plus des euros ; Ce prix vaut $360$ centimes.
:::

::: attention Erreur fréquente
Lire $3$ € et $6$ centimes : les deux chiffres après la virgule forment $60$ centimes.
:::""",
        "figure_corrige": "e5_corrige",
    },
    # ================================================================ quiz 2 : tout écrire en centimes, calculer avec des prix
    {
        "id": "f1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Écrire en centimes",
        "partie": _P[2],
        "enonce": r"$2{,}15$ €, c'est $215$ centimes.",
        "figure": "f1_enonce",
        "reponse": True,
        "explication": r"""1. **Les euros** : $2$ €, c'est $200$ centimes (figure).
2. **Les centimes** : $15$ centimes.
3. **Ajouter** : $200 + 15 = 215$.

::: resultat
Vrai : $2{,}15$ €, c'est $215$ centimes.
:::

::: attention Erreur fréquente
Oublier les euros et répondre $15$ centimes.
:::""",
        "figure_corrige": "f1_corrige",
    },
    {
        "id": "f2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Comparer des prix",
        "partie": _P[2],
        "enonce": r"Quelle étiquette affiche le prix le plus petit ?",
        "figure": "f2_enonce",
        "choix": [r"$0{,}90$ €", r"$1{,}10$ €", r"$1$ €", r"$1{,}01$ €"],
        "bonne": 0,
        "explication": r"""1. **Tout écrire en centimes** : $90$, $110$, $100$ et $101$ centimes (figure).
2. **Comparer** : $90 < 100 < 101 < 110$.
3. **Conclure** : le plus petit est $90$ centimes, moins d'un euro.

::: resultat
Le prix le plus petit est $0{,}90$ €.
:::

::: attention Erreur fréquente
Choisir $1$ € parce qu'il a moins de chiffres : on compare les montants en centimes.
:::""",
        "figure_corrige": "f2_corrige",
    },
    {
        "id": "f3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Rendre la monnaie",
        "partie": _P[3],
        "enonce": r"Un jouet coûte $3{,}70$ €. On paie avec un billet de $5$ €. Ranger les étapes pour trouver la monnaie.",
        "figure": "f3_enonce",
        "etapes": [r"Écrire en centimes : le jouet $370$ centimes, le billet $500$ centimes.",
                   r"Compter de $370$ jusqu'à $400$ : $30$ centimes.",
                   r"Compter de $400$ jusqu'à $500$ : encore $100$ centimes.",
                   r"Ajouter : $30 + 100 = 130$ centimes, soit $1{,}30$ €."],
        "explication": r"""1. **Tout en centimes** : $370$ et $500$ (figure).
2. **Compter du prix jusqu'au billet** : $30$ centimes, puis $100$ centimes.
3. **Ajouter les sauts** : $30 + 100 = 130$ centimes.

::: resultat
Écrire en centimes, compter jusqu'à $400$, puis jusqu'à $500$, ajouter : on rend $1{,}30$ €.
:::

::: attention Erreur fréquente
Rendre le prix du jouet au lieu de la différence : on compte du prix jusqu'à la somme payée.
:::""",
        "figure_corrige": "f3_corrige",
    },
    {
        "id": "f4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Assez d'argent ?",
        "partie": _P[3],
        "enonce": r"Avec $2$ €, on peut payer un cahier à $1{,}40$ € et une gomme à $0{,}80$ €.",
        "figure": "f4_enonce",
        "reponse": False,
        "explication": r"""1. **Tout en centimes** : $140$ et $80$ ; $2$ €, c'est $200$ centimes (figure).
2. **Ajouter les prix** : $140 + 80 = 220$ centimes.
3. **Comparer** : $220 > 200$, il manque $20$ centimes.

::: resultat
Faux : les deux objets coûtent $2{,}20$ €, plus que $2$ €.
:::

::: attention Erreur fréquente
Ajouter seulement les euros ($1 + 0 = 1$) et oublier les centimes.
:::""",
        "figure_corrige": "f4_corrige",
    },
    {
        "id": "f5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Ce qui reste",
        "partie": _P[3],
        "enonce": r"J'ai $5$ €. J'achète un jus à $1{,}15$ € et une pomme à $0{,}60$ €. Combien de centimes me reste-t-il ?",
        "figure": "f5_enonce",
        "nature": "nombre",
        "reponses": ["325"],
        "acceptees": ["325"],
        "refusees": ["175", "385", "675"],
        "unite": "centimes",
        "placeholder": "nombre",
        "explication": r"""1. **Le total des achats** : $115 + 60 = 175$ centimes (figure).
2. **Compter jusqu'à $500$** : de $175$ à $200$, $25$ centimes ; de $200$ à $500$, $300$ centimes.
3. **Ajouter les sauts** : $25 + 300 = 325$.

::: resultat
Il me reste $325$ centimes, soit $3{,}25$ €.
:::

::: attention Erreur fréquente
Répondre $175$ : c'est ce que l'on dépense ; la question demande ce qui reste.
:::""",
        "figure_corrige": "f5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Pièces, billets et prix à virgule",
        "intro": "Ajouter la valeur des pièces, savoir qu'un euro vaut cent centimes, écrire les centimes avec deux chiffres.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("e1", "e2", "e3", "e4", "e5")],
    },
    {
        "titre": "En centimes, comparer et calculer",
        "intro": "Tout écrire en centimes pour comparer, ajouter des prix et rendre la monnaie.",
        "duree": 6,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("f1", "f2", "f3", "f4", "f5")],
    },
]}
