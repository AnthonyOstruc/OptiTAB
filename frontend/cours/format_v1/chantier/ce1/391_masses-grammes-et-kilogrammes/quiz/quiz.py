# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Masses : grammes et kilogrammes » (CE1, notion 391).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12). Format album du CE1 : énoncés courts, une image par question.
Figures : figures/figures.py (balance à plateaux en équilibre ou penchée, masses marquées empilées, paquets, sacs,
balance numérique et son écran, barres de 1 000 g partagées ; au corrigé, les calculs et les masses en vert).
Vérifications : verif_quiz.py (balances relues : masses marquées, plateau le plus bas, équilibre ; sommes,
différences et conversions kg → g recalculées ; barres proportionnelles ; erreurs des élèves retrouvées : masse
oubliée, gros pris pour lourd, 1 kg pris pour 100 g, unité mal lue, récipient compté, masse utilisée prise pour le reste).
Parties = sections 1 à 4 du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:4].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "La balance à plateaux",
    "Le kilogramme et le gramme",
    "La balance numérique",
    "Calculer avec des masses",
]

_CHAPITRE = {
    "notion": 391,
    "titre": "Masses : grammes et kilogrammes",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : balance à plateaux, kilogramme et gramme
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L'équilibre",
        "partie": _P[0],
        "enonce": r"La balance est en équilibre. Quelle est la masse du pot de miel ?",
        "figure": "c1_enonce",
        "choix": [r"$260$ g", r"$200$ g", r"$210$ g", r"$3$ g"],
        "bonne": 0,
        "explication": r"""1. **L'équilibre** : les deux plateaux portent la même masse (figure).
2. **Ajouter les masses marquées** : $200 + 50 + 10 = 260$.
3. **Écrire l'unité** : les masses marquées sont en grammes.

::: resultat
Le pot de miel pèse $260$ g.
:::

::: attention Erreur fréquente
Oublier une masse marquée, ou compter les masses au lieu d'ajouter leurs grammes.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Gros ou lourd",
        "partie": _P[0],
        "enonce": r"Le coussin est plus gros que le caillou, donc il est plus lourd.",
        "figure": "c2_enonce",
        "reponse": False,
        "explication": r"""1. **Regarder les plateaux** : le plateau du caillou est le plus bas (figure).
2. **Le plateau le plus bas** porte l'objet le plus lourd : c'est le caillou.
3. **La taille ne dit pas la masse** : un coussin est gros, mais léger.

::: resultat
Faux : le caillou est plus lourd que le coussin.
:::

::: attention Erreur fréquente
Croire qu'un gros objet est toujours lourd : on regarde le plateau qui descend.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Des paquets de grammes",
        "partie": _P[1],
        "enonce": r"Associer chaque groupe de paquets à sa masse.",
        "figure": "c3_enonce",
        "gauche": [r"deux paquets de $500$ g", r"cinq paquets de $100$ g", r"deux paquets de $200$ g", r"trois paquets de $300$ g"],
        "droite": [r"$1$ kg", r"$500$ g", r"$400$ g", r"$900$ g"],
        "explication": r"""1. **Ajouter les paquets** : $500 + 500 = 1\,000$ ; $100 + 100 + 100 + 100 + 100 = 500$ (figure).
2. **Continuer** : $200 + 200 = 400$ ; $300 + 300 + 300 = 900$.
3. **Reconnaître le kilogramme** : $1\,000$ g, c'est $1$ kg.

::: resultat
Deux paquets de $500$ g : $1$ kg ; cinq paquets de $100$ g : $500$ g ; deux paquets de $200$ g : $400$ g ; trois paquets de $300$ g : $900$ g.
:::

::: attention Erreur fréquente
Ne pas reconnaître $1$ kg dans $1\,000$ g : c'est la même masse, écrite autrement.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Comparer g et kg",
        "partie": _P[1],
        "enonce": r"Un sac de $1$ kg est plus lourd qu'un sac de $800$ g.",
        "figure": "c4_enonce",
        "reponse": True,
        "explication": r"""1. **Tout écrire en grammes** : $1$ kg, c'est $1\,000$ g (figure).
2. **Comparer les nombres de grammes** : $1\,000 > 800$.
3. **Conclure** : le sac de $1$ kg est le plus lourd.

::: resultat
Vrai : $1\,000$ g est plus lourd que $800$ g.
:::

::: attention Erreur fréquente
Comparer $1$ et $800$ sans convertir : les deux masses ne sont pas écrites dans la même unité.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Faire un kilogramme",
        "partie": _P[1],
        "enonce": r"On veut peser $1$ kg de pommes. Cocher les phrases justes.",
        "figure": "c5_enonce",
        "choix": [r"$1$ kg, c'est $1\,000$ g.", r"$600$ g et $400$ g font $1$ kg.", r"$1$ kg, c'est $100$ g.",
                  r"$500$ g et $500$ g font $1$ kg.", r"$700$ g et $200$ g font $1$ kg."],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Un kilogramme, c'est $1\,000$ g** (figure).
2. **Ajouter** : $600 + 400 = 1\,000$ et $500 + 500 = 1\,000$ : c'est $1$ kg.
3. **Les autres** : $700 + 200 = 900$, il manque $100$ g ; et $1$ kg ne vaut pas $100$ g.

::: resultat
Justes : $1$ kg, c'est $1\,000$ g ; $600$ g et $400$ g font $1$ kg ; $500$ g et $500$ g font $1$ kg.
:::

::: attention Erreur fréquente
Croire qu'un kilogramme vaut $100$ g : il vaut $1\,000$ g.
:::""",
        "figure_corrige": "c5_corrige",
    },
    # ================================================================ quiz 2 : balance numérique, calculer avec des masses
    {
        "id": "d1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Lire l'écran",
        "partie": _P[2],
        "enonce": r"L'écran de la balance affiche « $430$ g ». Le paquet pèse donc $430$ kg.",
        "figure": "d1_enonce",
        "reponse": False,
        "explication": r"""1. **Lire le nombre** : $430$ (figure).
2. **Lire l'unité** : g, le gramme.
3. **Vérifier** : $430$ kg, ce serait bien plus lourd qu'un adulte.

::: resultat
Faux : le paquet pèse $430$ g.
:::

::: attention Erreur fréquente
Lire le nombre sans regarder l'unité : $430$ g et $430$ kg ne sont pas du tout la même masse.
:::""",
        "figure_corrige": "d1_corrige",
    },
    {
        "id": "d2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Sans la tare",
        "partie": _P[2],
        "enonce": r"Un bol vide pèse $60$ g. Sans faire la tare, on y verse du riz : l'écran affiche $240$ g. Quelle est la masse du riz ?",
        "figure": "d2_enonce",
        "choix": [r"$180$ g", r"$240$ g", r"$300$ g", r"$60$ g"],
        "bonne": 0,
        "explication": r"""1. **L'écran pèse tout** : le bol et le riz ensemble, $240$ g (figure).
2. **Enlever le bol** : $240 - 60 = 180$.
3. **Vérifier** : $180 + 60 = 240$.

::: resultat
Le riz pèse $180$ g.
:::

::: attention Erreur fréquente
Répondre $240$ g : sans la tare, le bol est pesé avec le riz.
:::""",
        "figure_corrige": "d2_corrige",
    },
    {
        "id": "d3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Compléter un kilogramme",
        "partie": _P[3],
        "enonce": r"Ranger les étapes pour trouver ce qui manque à $600$ g pour faire $1$ kg.",
        "figure": "d3_enonce",
        "etapes": [r"Écrire $1$ kg en grammes : $1\,000$ g.",
                   r"Enlever ce que l'on a déjà : $1\,000 - 600 = 400$ g.",
                   r"Vérifier : $600 + 400 = 1\,000$ g.",
                   r"Conclure : il manque $400$ g."],
        "explication": r"""1. **Le but en grammes** : $1$ kg, c'est $1\,000$ g (figure).
2. **Ce qui manque** : $1\,000 - 600 = 400$.
3. **Vérifier** : $600 + 400 = 1\,000$.

::: resultat
Écrire $1$ kg en grammes, enlever, vérifier, conclure : il manque $400$ g.
:::

::: attention Erreur fréquente
Répondre $600$ g : c'est ce que l'on a déjà, pas ce qui manque.
:::""",
        "figure_corrige": "d3_corrige",
    },
    {
        "id": "d4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Ajouter deux masses",
        "partie": _P[3],
        "enonce": r"Une boîte de $460$ g et un paquet de $540$ g pèsent ensemble $1$ kg.",
        "figure": "d4_enonce",
        "reponse": True,
        "explication": r"""1. **Réunir les deux masses** : on les ajoute (figure).
2. **Calculer** : $400 + 500 = 900$ et $60 + 40 = 100$ ; $900 + 100 = 1\,000$.
3. **Changer d'unité** : $1\,000$ g, c'est $1$ kg.

::: resultat
Vrai : ensemble, ils pèsent $1\,000$ g, donc $1$ kg.
:::

::: attention Erreur fréquente
Répondre « faux » parce que $1$ kg et $1\,000$ g ne s'écrivent pas pareil : c'est la même masse.
:::""",
        "figure_corrige": "d4_corrige",
    },
    {
        "id": "d5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "La farine qui reste",
        "partie": _P[3],
        "enonce": r"Un sac de farine pèse $1$ kg. On en utilise $200$ g, puis $330$ g. Combien de grammes de farine reste-t-il ?",
        "figure": "d5_enonce",
        "nature": "nombre",
        "reponses": ["470"],
        "acceptees": ["470"],
        "refusees": ["530", "800", "670"],
        "unite": "g",
        "placeholder": "nombre",
        "explication": r"""1. **Le sac en grammes** : $1$ kg, c'est $1\,000$ g (figure).
2. **Enlever ce qui est utilisé** : $1\,000 - 200 = 800$, puis $800 - 330 = 470$.
3. **Vérifier** : $470 + 200 + 330 = 1\,000$.

::: resultat
Il reste $470$ g de farine.
:::

::: attention Erreur fréquente
Répondre $530$ g : c'est la farine utilisée ; la question demande ce qui reste.
:::""",
        "figure_corrige": "d5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Balance à plateaux, kilogramme et gramme",
        "intro": "Lire une balance en équilibre ou penchée, écrire les kilogrammes en grammes, comparer.",
        "duree": 6,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    {
        "titre": "Balance numérique et calculs",
        "intro": "Lire le nombre et l'unité, penser au récipient, ajouter et enlever des grammes jusqu'au kilogramme.",
        "duree": 6,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("d1", "d2", "d3", "d4", "d5")],
    },
]}
