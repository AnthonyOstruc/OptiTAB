# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Horaires et durées » (6e, notion 139).
De la 6e au CE1 : 2 quiz de cours puis cette épreuve (numéro 4). Autour d'une nuit d'observation des étoiles :
horaire ou durée, semaine en heures, pose d'une photo en secondes, durée du trajet en car, heures décimales,
passage de minuit, total de trois séries de photos, retour en heures décimales.
Les huit questions couvrent les quatre parties du cours. Données différentes du cours, des exercices et de la fiche.
Tout est recalculé par verif_quiz.py.
"""
PARTIES = [
    "Horaires et durées",
    "Les unités de durée",
    "Convertir des durées",
    "Calculer avec des horaires et des durées",
]
_I, _II, _III, _IV = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la nuit des étoiles",
    "intro": "Une épreuve en 8 questions autour d'une nuit d'observation des étoiles : horaires et durées, unités, conversions, calculs avec passage de minuit.",
    "duree": 15,
    "parties": PARTIES,
    "contexte": r"""Le club d'astronomie du collège organise une nuit d'observation des étoiles sur un plateau, loin des lumières de la ville.""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Horaire ou durée",
            "partie": _I,
            "enonce": r"Voici quatre informations du programme de la nuit. Laquelle donne une durée ?",
            "choix": [
                r"L'observation dure $2\ \text{h}\ 55\ \text{min}$",
                r"Le car part du collège à $19\ \text{h}\ 40$",
                r"L'observation commence à $22\ \text{h}\ 55$",
                r"Le retour au collège est prévu à $3\ \text{h}\ 55$",
            ],
            "bonne": 0,
            "explication": r"""1. **Un horaire** répond à « à quelle heure ? » : c'est un instant, un point sur la frise (figure).
2. **Une durée** répond à « combien de temps ? » : c'est le temps écoulé entre deux instants.
3. **Trier** : le départ du car, le début de l'observation et le retour sont des instants ; « l'observation dure $2\ \text{h}\ 55\ \text{min}$ » donne un temps écoulé.

::: resultat
La durée est : l'observation dure $2\ \text{h}\ 55\ \text{min}$.
:::

::: attention Erreur fréquente
Croire que tout ce qui s'écrit avec « h » est une durée : $19\ \text{h}\ 40$ est un instant de la soirée, donc un horaire.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Une semaine en heures",
            "partie": _II,
            "enonce": r"Le club se réunit de nouveau une semaine plus tard, à la même heure. Entre les deux rendez-vous, il s'écoule $168$ heures.",
            "reponse": True,
            "explication": r"""1. **Les relations** : $1$ semaine $= 7$ jours et $1$ jour $= 24\ \text{h}$ (figure).
2. **Calculer** : $7 \times 24 = 168$.
3. **Comparer** : une semaine dure bien $168\ \text{h}$.

::: resultat
Vrai : une semaine dure $7 \times 24 = 168$ heures.
:::

::: attention Erreur fréquente
Compter $12\ \text{h}$ par jour ($7 \times 12 = 84$) : un jour complet, nuit comprise, dure $24\ \text{h}$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La pose d'une photo",
            "partie": _III,
            "enonce": r"Pour photographier une galaxie, l'appareil fait une pose de $3\ \text{min}\ 25\ \text{s}$. Combien de secondes dure cette pose ?",
            "nature": "nombre",
            "reponses": ["205"],
            "acceptees": ["205"],
            "refusees": ["325", "28", "180", "85"],
            "placeholder": "nombre de secondes",
            "unite": "s",
            "explication": r"""1. **La relation** : $1\ \text{min} = 60\ \text{s}$ (figure).
2. **Les minutes en secondes** : $3 \times 60 = 180\ \text{s}$.
3. **Ajouter les secondes** : $180 + 25 = 205\ \text{s}$.

::: resultat
La pose dure $205$ secondes.
:::

::: attention Erreur fréquente
Écrire $325\ \text{s}$ comme si une minute valait $100$ secondes, ou oublier d'ajouter les $25\ \text{s}$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La durée du trajet",
            "partie": _IV,
            "enonce": r"Le car part du collège à $19\ \text{h}\ 40$ et arrive au plateau à $21\ \text{h}\ 12$ (figure). Combien de temps dure le trajet ?",
            "figure": "x4_enonce",
            "choix": [
                r"$1\ \text{h}\ 32\ \text{min}$",
                r"$2\ \text{h}\ 28\ \text{min}$",
                r"$1\ \text{h}\ 72\ \text{min}$",
                r"$32\ \text{min}$",
            ],
            "bonne": 0,
            "explication": r"""1. **Jusqu'à l'heure ronde** : de $19\ \text{h}\ 40$ à $20\ \text{h}$, il y a $20\ \text{min}$ (figure).
2. **D'heure en heure, puis jusqu'à l'arrivée** : de $20\ \text{h}$ à $21\ \text{h}$, $1\ \text{h}$ ; de $21\ \text{h}$ à $21\ \text{h}\ 12$, $12\ \text{min}$.
3. **Additionner les étapes** : $20\ \text{min} + 1\ \text{h} + 12\ \text{min} = 1\ \text{h}\ 32\ \text{min}$.

::: resultat
Le trajet dure $1\ \text{h}\ 32\ \text{min}$.
:::

::: attention Erreur fréquente
Soustraire les horaires comme des nombres ($2\,112 - 1\,940 = 172$, lu « $1\ \text{h}\ 72$ ») : une heure compte $60$ minutes, pas $100$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "associer",
            "niveau": "Entraînement",
            "theme": "Heures décimales",
            "partie": _III,
            "enonce": r"Le club note les durées d'observation de ses membres en heures décimales. Associer chaque durée à son écriture en heures et minutes.",
            "gauche": [r"$0{,}7\ \text{h}$", r"$2{,}6\ \text{h}$", r"$3{,}9\ \text{h}$", r"$5{,}5\ \text{h}$"],
            "droite": [r"$42\ \text{min}$", r"$2\ \text{h}\ 36\ \text{min}$", r"$3\ \text{h}\ 54\ \text{min}$", r"$5\ \text{h}\ 30\ \text{min}$"],
            "explication": r"""1. **Garder les heures entières** : $2{,}6\ \text{h}$, c'est $2\ \text{h}$ et $0{,}6\ \text{h}$ (figure).
2. **La partie décimale fois $60$** : $0{,}7 \times 60 = 42$ ; $0{,}6 \times 60 = 36$ ; $0{,}9 \times 60 = 54$ ; $0{,}5 \times 60 = 30$.
3. **Écrire** : $0{,}7\ \text{h} = 42\ \text{min}$ ; $2{,}6\ \text{h} = 2\ \text{h}\ 36\ \text{min}$ ; $3{,}9\ \text{h} = 3\ \text{h}\ 54\ \text{min}$ ; $5{,}5\ \text{h} = 5\ \text{h}\ 30\ \text{min}$.

::: resultat
$0{,}7\ \text{h} = 42\ \text{min}$ ; $2{,}6\ \text{h} = 2\ \text{h}\ 36\ \text{min}$ ; $3{,}9\ \text{h} = 3\ \text{h}\ 54\ \text{min}$ ; $5{,}5\ \text{h} = 5\ \text{h}\ 30\ \text{min}$.
:::

::: attention Erreur fréquente
Lire les chiffres après la virgule comme des minutes : $2{,}6\ \text{h}$ n'est pas $2\ \text{h}\ 60\ \text{min}$, ni $2\ \text{h}\ 6\ \text{min}$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Passer minuit",
            "partie": _IV,
            "enonce": r"L'observation commence à $22\ \text{h}\ 55$ et dure $2\ \text{h}\ 55\ \text{min}$. Cocher les affirmations justes.",
            "choix": [
                r"Avant minuit, elle dure $1\ \text{h}\ 5\ \text{min}$",
                r"Après minuit, elle dure encore $1\ \text{h}\ 50\ \text{min}$",
                r"Elle se termine à $1\ \text{h}\ 50$ le lendemain",
                r"Elle se termine à $25\ \text{h}\ 50$",
                r"Elle se termine à $0\ \text{h}\ 50$ le lendemain",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Jusqu'à minuit** : de $22\ \text{h}\ 55$ à $23\ \text{h}$, $5\ \text{min}$, puis $1\ \text{h}$ jusqu'à minuit : $1\ \text{h}\ 5\ \text{min}$ (figure).
2. **Après minuit** : $2\ \text{h}\ 55\ \text{min} - 1\ \text{h}\ 5\ \text{min} = 1\ \text{h}\ 50\ \text{min}$ ; l'horaire repart de $0\ \text{h}$.
3. **La fin** : $0\ \text{h} + 1\ \text{h}\ 50\ \text{min}$, soit $1\ \text{h}\ 50$ le lendemain.

::: resultat
Justes : avant minuit, elle dure $1\ \text{h}\ 5\ \text{min}$ ; après minuit, elle dure encore $1\ \text{h}\ 50\ \text{min}$ ; elle se termine à $1\ \text{h}\ 50$ le lendemain.
:::

::: attention Erreur fréquente
Écrire $25\ \text{h}\ 50$ : après $23\ \text{h}\ 59$ vient minuit ($0\ \text{h}$) ; ou oublier l'heure obtenue avec les minutes ($55 + 55 = 110\ \text{min} = 1\ \text{h}\ 50\ \text{min}$) et trouver $0\ \text{h}\ 50$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Trois séries de photos",
            "partie": _IV,
            "enonce": r"Pendant la nuit, le club fait trois séries de photos qui durent $45\ \text{min}\ 30\ \text{s}$, $38\ \text{min}\ 50\ \text{s}$ et $52\ \text{min}\ 40\ \text{s}$. Combien de minutes durent-elles en tout ?",
            "nature": "nombre",
            "reponses": ["137"],
            "acceptees": ["137"],
            "refusees": ["135", "255", "136", "217"],
            "placeholder": "nombre de minutes",
            "unite": "min",
            "explication": r"""1. **Unité par unité** : les minutes $45 + 38 + 52 = 135\ \text{min}$ ; les secondes $30 + 50 + 40 = 120\ \text{s}$ (figure).
2. **Convertir les secondes** : $120\ \text{s} = 2 \times 60\ \text{s} = 2\ \text{min}$.
3. **Total** : $135 + 2 = 137\ \text{min}$, soit $2\ \text{h}\ 17\ \text{min}$.

::: resultat
Les trois séries durent $137$ minutes en tout.
:::

::: attention Erreur fréquente
Oublier les secondes ($135$), ou les ajouter aux minutes sans les convertir ($135 + 120 = 255$).
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Le retour en heures décimales",
            "partie": _III,
            "enonce": r"Au retour, le car roule pendant $1{,}25\ \text{h}$, c'est-à-dire $1\ \text{h}\ 25\ \text{min}$.",
            "reponse": False,
            "explication": r"""1. **Les heures entières** : $1{,}25\ \text{h}$, c'est $1\ \text{h}$ et $0{,}25\ \text{h}$ (figure).
2. **La partie décimale en minutes** : $0{,}25 \times 60 = 15$ ; $0{,}25\ \text{h}$ est un quart d'heure, $15\ \text{min}$.
3. **Comparer** : $1{,}25\ \text{h} = 1\ \text{h}\ 15\ \text{min}$, et non $1\ \text{h}\ 25\ \text{min}$.

::: resultat
Faux : $1{,}25\ \text{h} = 1\ \text{h}\ 15\ \text{min}$.
:::

::: attention Erreur fréquente
Recopier les chiffres après la virgule comme des minutes : ce serait juste seulement si une heure comptait $100$ minutes.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
