# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Longueurs : cm, m et km » (CE1, notion 390).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12). Format album du CE1 : énoncés courts, une image par question.
Figures : figures/figures.py (règle graduée en centimètres et segment posé dessus, mètres en blocs de 100 cm,
kilomètres en blocs de 1 000 m, lit, trajet en deux étapes, bande de tissu coupée ; au corrigé, les mesures en vert).
Vérifications : verif_quiz.py (règle relue : départ, arrivée, longueur ; conversions m → cm et km → m recalculées ;
comparaison, trajet et reste recalculés ; erreurs des élèves retrouvées : lecture de la fin seule, 7 cm pris pour
70 cm, 1 km pris pour 100 m, addition au lieu de soustraction).
Parties = sections 1 à 5 du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:5].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Mesurer avec la règle",
    "Le mètre et le centimètre",
    "Le kilomètre",
    "Choisir l’unité",
    "Comparer et calculer",
]

_CHAPITRE = {
    "notion": 390,
    "titre": "Longueurs : cm, m et km",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : la règle, le mètre et le centimètre
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une règle décalée",
        "partie": _P[0],
        "enonce": r"Un segment commence à la graduation $4$ et finit à la graduation $11$ de la règle. Combien mesure-t-il ?",
        "figure": "a1_enonce",
        "choix": [r"$7$ cm", r"$11$ cm", r"$15$ cm", r"$4$ cm"],
        "bonne": 0,
        "explication": r"""1. **Lire le départ et l'arrivée** : le segment va de $4$ à $11$ (figure).
2. **Compter les centimètres entre les deux** : $11 - 4 = 7$.
3. **Écrire l'unité** : la règle est graduée en centimètres.

::: resultat
Le segment mesure $7$ cm.
:::

::: attention Erreur fréquente
Répondre $11$ cm en lisant seulement la fin : le segment ne commence pas au $0$.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Tracer un segment",
        "partie": _P[0],
        "enonce": r"Pour tracer un segment de $6$ cm, je marque un point en face du $1$ et un autre en face du $6$.",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **Partir du zéro** : le premier point se marque en face du $0$ (figure).
2. **Mesurer le tracé proposé** : de $1$ à $6$, il y a $6 - 1 = 5$ cm.
3. **Corriger** : un point en face du $0$, l'autre en face du $6$.

::: resultat
Faux : ce segment mesurerait $5$ cm ; il faut partir du $0$.
:::

::: attention Erreur fréquente
Partir du $1$ au lieu du $0$ : il manque alors un centimètre.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Écrire en centimètres",
        "partie": _P[1],
        "enonce": r"Associer chaque longueur à son écriture en centimètres.",
        "figure": "a3_enonce",
        "gauche": [r"$3$ m", r"$1$ m et $60$ cm", r"$1$ m et $6$ cm", r"$2$ m et $40$ cm"],
        "droite": [r"$300$ cm", r"$160$ cm", r"$106$ cm", r"$240$ cm"],
        "explication": r"""1. **Un mètre, c'est $100$ cm** : chaque mètre devient $100$ cm (figure).
2. **Ajouter les centimètres** : $100 + 60 = 160$ ; $100 + 6 = 106$ ; $200 + 40 = 240$.
3. **Sans centimètres en plus** : $3$ m, c'est $100 + 100 + 100 = 300$ cm.

::: resultat
$3$ m : $300$ cm ; $1$ m et $60$ cm : $160$ cm ; $1$ m et $6$ cm : $106$ cm ; $2$ m et $40$ cm : $240$ cm.
:::

::: attention Erreur fréquente
Confondre $1$ m et $6$ cm avec $1$ m et $60$ cm : $106$ cm et $160$ cm ne sont pas la même longueur.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Des mètres en centimètres",
        "partie": _P[1],
        "enonce": r"Une ficelle mesure $5$ m. Elle mesure donc $500$ cm.",
        "figure": "a4_enonce",
        "reponse": True,
        "explication": r"""1. **Un mètre, c'est $100$ cm** (figure).
2. **Cinq mètres** : $5$ fois $100$ cm.
3. **Compter de $100$ en $100$** : $100$, $200$, $300$, $400$, $500$.

::: resultat
Vrai : $5$ m, c'est $500$ cm.
:::

::: attention Erreur fréquente
Répondre $50$ cm : un mètre vaut $100$ cm, pas $10$ cm.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Mètres et centimètres",
        "partie": _P[1],
        "enonce": r"Une corde mesure $2$ m et $7$ cm. Cocher les phrases justes.",
        "figure": "a5_enonce",
        "choix": [r"$2$ m, c'est $200$ cm.", r"La corde mesure $207$ cm.", r"La corde mesure $270$ cm.",
                  r"La corde est plus longue que $2$ m.", r"La corde mesure $27$ cm."],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Les mètres en centimètres** : $2$ m, c'est $200$ cm (figure).
2. **Ajouter les centimètres** : $200 + 7 = 207$ cm, un peu plus que $2$ m.
3. **Les autres** : $270$ cm ajoute $70$ cm au lieu de $7$ ; $27$ cm oublie les $200$ cm.

::: resultat
Justes : $2$ m, c'est $200$ cm ; La corde mesure $207$ cm ; La corde est plus longue que $2$ m.
:::

::: attention Erreur fréquente
Écrire $270$ cm : le $7$ compte des centimètres, pas des dizaines de centimètres.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : le kilomètre, choisir l'unité, comparer et calculer
    {
        "id": "b1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le kilomètre",
        "partie": _P[2],
        "enonce": r"Un chemin mesure $3$ km, c'est-à-dire $300$ m.",
        "figure": "b1_enonce",
        "reponse": False,
        "explication": r"""1. **Un kilomètre, c'est $1\,000$ m** (figure).
2. **Trois kilomètres** : $3$ fois $1\,000$ m.
3. **Compter de $1\,000$ en $1\,000$** : $1\,000$, $2\,000$, $3\,000$.

::: resultat
Faux : $3$ km, c'est $3\,000$ m.
:::

::: attention Erreur fréquente
Croire qu'un kilomètre vaut $100$ m : $300$ m, c'est seulement $3$ fois $100$ m.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Estimer une longueur",
        "partie": _P[3],
        "enonce": r"Quelle longueur convient pour un lit ?",
        "figure": "b2_enonce",
        "choix": [r"$2$ m", r"$2$ cm", r"$20$ cm", r"$2$ km"],
        "bonne": 0,
        "explication": r"""1. **Estimer** : un lit est un peu plus long qu'un adulte allongé (figure).
2. **Choisir l'unité** : pour un meuble de la maison, le mètre.
3. **Écarter les autres** : $2$ cm, c'est une gomme ; $20$ cm, une trousse ; $2$ km, une longue promenade.

::: resultat
Un lit mesure environ $2$ m.
:::

::: attention Erreur fréquente
Choisir au hasard parce que le nombre est le même : c'est l'unité qui change tout.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Comparer deux longueurs",
        "partie": _P[4],
        "enonce": r"Ranger les étapes pour comparer $1$ m et $9$ cm avec $112$ cm.",
        "figure": "b3_enonce",
        "etapes": [r"Écrire le mètre en centimètres : $1$ m, c'est $100$ cm.",
                   r"Ajouter les centimètres : $100 + 9 = 109$ cm.",
                   r"Comparer les nombres de centimètres : $109$ cm est plus court que $112$ cm.",
                   r"Conclure : $112$ cm est la plus grande longueur."],
        "explication": r"""1. **Tout écrire en centimètres** : $1$ m, c'est $100$ cm (figure).
2. **Ajouter** : $100 + 9 = 109$ cm.
3. **Comparer** : $109 < 112$, donc $112$ cm est plus long.

::: resultat
Écrire en cm, ajouter, comparer, conclure : $112$ cm est plus long que $1$ m et $9$ cm.
:::

::: attention Erreur fréquente
Comparer $1$ ou $9$ avec $112$ : on ne compare que des longueurs écrites dans la même unité.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Un trajet en deux étapes",
        "partie": _P[4],
        "enonce": r"On marche $720$ m, puis $280$ m. On a marché $1$ km en tout.",
        "figure": "b4_enonce",
        "reponse": True,
        "explication": r"""1. **Un trajet en deux étapes** : on ajoute les distances (figure).
2. **Calculer** : $720 + 280 = 1\,000$ m.
3. **Changer d'unité** : $1\,000$ m, c'est $1$ km.

::: resultat
Vrai : on a marché $1\,000$ m, c'est-à-dire $1$ km.
:::

::: attention Erreur fréquente
Répondre « faux » en oubliant qu'un kilomètre vaut $1\,000$ m : c'est la même distance.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Couper du tissu",
        "partie": _P[4],
        "enonce": r"Une bande de tissu mesure $2$ m. On en coupe $65$ cm. Combien de centimètres reste-t-il ?",
        "figure": "b5_enonce",
        "nature": "nombre",
        "reponses": ["135"],
        "acceptees": ["135"],
        "refusees": ["265", "35", "65"],
        "unite": "cm",
        "placeholder": "nombre",
        "explication": r"""1. **Écrire la bande en centimètres** : $2$ m, c'est $200$ cm (figure).
2. **Enlever le morceau coupé** : $200 - 60 = 140$, puis $140 - 5 = 135$.
3. **Vérifier** : $135 + 65 = 200$, la bande entière.

::: resultat
Il reste $135$ cm de tissu.
:::

::: attention Erreur fréquente
Ajouter au lieu d'enlever ($265$ cm) : couper un morceau, c'est soustraire.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "La règle, le mètre et le centimètre",
        "intro": "Partir du zéro, compter entre deux graduations, écrire les mètres en centimètres.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Le kilomètre, choisir, comparer",
        "intro": "Écrire les kilomètres en mètres, choisir une unité adaptée, tout écrire dans la même unité pour comparer et calculer.",
        "duree": 6,
        "parties": _P[2:5],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
]}
