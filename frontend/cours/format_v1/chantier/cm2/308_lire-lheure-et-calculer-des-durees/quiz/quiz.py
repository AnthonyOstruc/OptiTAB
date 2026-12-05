# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Lire l’heure et calculer des durées » (CM2, notion 308).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (horloge à trois aiguilles, frise de vingt-quatre heures, tableaux de conversion et de
comparaison, bande de 150 secondes, frises par étapes vers l'avant, vers l'arrière et à travers minuit, addition
de durées).
Vérifications : verif_quiz.py (angles des aiguilles recalculés, heures et durées recalculées en secondes, sauts des
frises, conversions, comparaisons, regroupement des secondes, ordre des étapes, données absentes des sources).
Parties = sections I à VI du cours (cours_*.txt) ; quiz _P[0:3] et _P[3:6].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Lire l'heure",
    "Les unités de temps",
    "Comparer des durées",
    "Calculer une durée",
    "Trouver une fin ou un début",
    "Minuit et sommes de durées",
]

_CHAPITRE = {
    "notion": 308,
    "titre": "Lire l’heure et calculer des durées",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : lire l'heure, convertir, comparer
    {
        "id": "o1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Les trois aiguilles",
        "partie": _P[0],
        "enonce": r"Quelle heure indique cette horloge, le matin ?",
        "figure": "o1_enonce",
        "choix": [r"$4$ h $35$ min $15$ s", r"$5$ h $35$ min $15$ s", r"$7$ h $20$ min $15$ s", r"$4$ h $7$ min $3$ s"],
        "bonne": 0,
        "explication": r"""1. **La petite aiguille** : elle est entre le $4$ et le $5$ : il est $4$ h passées (figure).
2. **La grande aiguille** : elle montre le $7$ ; on compte de $5$ en $5$ : $7 \times 5 = 35$ min.
3. **La trotteuse** : elle montre le $3$ : $3 \times 5 = 15$ s.

::: resultat
L'horloge indique $4$ h $35$ min $15$ s.
:::

::: attention Erreur fréquente
Lire $5$ h parce que la petite aiguille est près du $5$ : tant qu'elle ne l'a pas atteint, il est $4$ h passées.
:::""",
        "figure_corrige": "o1_corrige",
    },
    {
        "id": "o2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Sur vingt-quatre heures",
        "partie": _P[0],
        "enonce": r"Le soir, $9$ h $15$ s'écrit $21$ h $15$ sur vingt-quatre heures.",
        "reponse": True,
        "explication": r"""1. **Après midi** : l'après-midi et le soir, on compte les heures à partir de midi, $12$ h (figure).
2. **Ajouter $12$** : $9 + 12 = 21$.
3. **Les minutes** : elles ne changent pas, ce sont toujours $15$ minutes.

::: resultat
Vrai : $9$ h $15$ du soir s'écrit $21$ h $15$.
:::

::: attention Erreur fréquente
Ajouter $10$ au lieu de $12$ et écrire $19$ h $15$ : de minuit à midi, il y a $12$ heures.
:::""",
        "figure_corrige": "o2_corrige",
    },
    {
        "id": "o3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Des heures aux minutes",
        "partie": _P[1],
        "enonce": r"Associer chaque durée à sa valeur en minutes.",
        "gauche": [r"$4$ h", r"$2$ h $25$ min", r"$1$ h $38$ min", r"$3$ h $5$ min"],
        "droite": [r"$240$ min", r"$145$ min", r"$98$ min", r"$185$ min"],
        "explication": r"""1. **La règle** : $1$ h, c'est $60$ min ; on multiplie le nombre d'heures par $60$, puis on ajoute les minutes (figure).
2. **Les heures seules** : $4$ h, c'est $4 \times 60 = 240$ min.
3. **Avec des minutes** : $2 \times 60 + 25 = 145$ ; $60 + 38 = 98$ ; $3 \times 60 + 5 = 185$.

::: resultat
$4$ h : $240$ min. $2$ h $25$ min : $145$ min. $1$ h $38$ min : $98$ min. $3$ h $5$ min : $185$ min.
:::

::: attention Erreur fréquente
Compter $100$ minutes dans une heure : on croirait que $1$ h $38$ min font $138$ min.
:::""",
        "figure_corrige": "o3_corrige",
    },
    {
        "id": "o4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Des paquets de soixante",
        "partie": _P[1],
        "enonce": r"$140$ secondes, c'est $1$ min $40$ s.",
        "reponse": False,
        "explication": r"""1. **La règle** : $1$ min, c'est $60$ s, et non $100$ s (figure).
2. **Faire des paquets de $60$** : $60 + 60 + 20 = 140$ : deux minutes entières, puis $20$ secondes.
3. **Conclure** : $140$ secondes, c'est $2$ min $20$ s.

::: resultat
Faux : $140$ secondes, c'est $2$ min $20$ s.
:::

::: attention Erreur fréquente
Couper le nombre comme s'il y avait $100$ secondes dans une minute : $1$ min $40$ s ne font que $100$ secondes.
:::""",
        "figure_corrige": "o4_corrige",
    },
    {
        "id": "o5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Plus long que",
        "partie": _P[2],
        "enonce": r"Cocher les durées plus longues que $1$ h $20$ min.",
        "choix": [r"$92$ min", r"$4\,500$ s", r"$5\,040$ s", r"$1$ h $8$ min", r"Une heure et demie"],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Une même unité** : $1$ h $20$ min, c'est $60 + 20 = 80$ min ; on convertit tout en minutes (figure).
2. **Les secondes en minutes** : on divise par $60$ : $4\,500 \div 60 = 75$ et $5\,040 \div 60 = 84$.
3. **Comparer à $80$** : $92$, $84$ et $90$ dépassent $80$ ; $75$ non, et $68$ non plus, car $1$ h $8$ min, c'est $60 + 8 = 68$ min.

::: resultat
Justes : $92$ min, $5\,040$ s et une heure et demie.
:::

::: attention Erreur fréquente
Comparer $4\,500$ à $80$ sans convertir : des secondes et des minutes ne se comparent qu'une fois dans la même unité.
:::""",
        "figure_corrige": "o5_corrige",
    },
    # ================================================================ quiz 2 : durées, fins, débuts, minuit
    {
        "id": "p1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La durée d'un film",
        "partie": _P[3],
        "enonce": r"Un film commence à $14$ h $25$ et se termine à $16$ h $10$. Combien de temps dure-t-il ?",
        "choix": [r"$1$ h $45$ min", r"$2$ h $15$ min", r"$2$ h $45$ min", r"$1$ h $35$ min"],
        "bonne": 0,
        "explication": r"""1. **Jusqu'à l'heure ronde** : de $14$ h $25$ à $15$ h, il y a $35$ min, car $25 + 35 = 60$ (figure).
2. **D'heure en heure, puis la fin** : de $15$ h à $16$ h, $1$ h ; de $16$ h à $16$ h $10$, $10$ min.
3. **Additionner les sauts** : $35 + 10 = 45$ min, plus $1$ h : $1$ h $45$ min.

::: resultat
Le film dure $1$ h $45$ min.
:::

::: attention Erreur fréquente
Soustraire séparément les heures et les minutes, $16 - 14$ et $25 - 10$ : on trouve $2$ h $15$ min, alors que le film n'a même pas duré deux heures.
:::""",
        "figure_corrige": "p1_corrige",
    },
    {
        "id": "p2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une heure de fin",
        "partie": _P[4],
        "enonce": r"Un gâteau entre au four à $11$ h $42$ et cuit $35$ min. Il sort du four à $12$ h $17$.",
        "reponse": True,
        "explication": r"""1. **Avancer jusqu'à l'heure ronde** : de $11$ h $42$ à $12$ h, il y a $18$ min, car $42 + 18 = 60$ (figure).
2. **Le reste de la cuisson** : $35 - 18 = 17$ : il reste $17$ min après midi.
3. **Conclure** : le gâteau sort à $12$ h $17$.

::: resultat
Vrai : le gâteau sort du four à $12$ h $17$.
:::

::: attention Erreur fréquente
Ajouter les minutes sans passer par l'heure ronde : $42 + 35 = 77$, et écrire $11$ h $77$, alors qu'une heure n'a que $60$ minutes.
:::""",
        "figure_corrige": "p2_corrige",
    },
    {
        "id": "p3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Retrouver le début",
        "partie": _P[4],
        "enonce": r"Un spectacle se termine à $15$ h $05$ et dure $1$ h $40$ min. Remettre dans l'ordre les étapes pour trouver l'heure de début.",
        "etapes": [r"Découper la durée : $1$ h $40$ min, c'est $1$ h, puis $5$ min, puis $35$ min.",
                   r"Reculer d'une heure depuis la fin : on arrive à $14$ h $05.$",
                   r"Reculer de $5$ min pour atteindre l'heure ronde, $14$ h.",
                   r"Reculer des $35$ min qui restent : le spectacle commence à $13$ h $25.$",
                   r"Contrôler en avançant de $1$ h $40$ min depuis $13$ h $25$ : on retrouve $15$ h $05.$"],
        "explication": r"""1. **Découper la durée** : $1$ h $40$ min, c'est $1$ h, puis $5$ min pour tomber sur une heure ronde, puis $35$ min, car $5 + 35 = 40$ (figure).
2. **Reculer par étapes** : de $15$ h $05$, on recule d'une heure jusqu'à $14$ h $05$, puis de $5$ min jusqu'à $14$ h, puis de $35$ min jusqu'à $13$ h $25$.
3. **Contrôler en avançant** : depuis $13$ h $25$, $35$ min mènent à $14$ h, puis $1$ h $5$ min mènent à $15$ h $05$.

::: resultat
On découpe la durée, on recule d'une heure, puis de $5$ min, puis de $35$ min, et on contrôle : le spectacle commence à $13$ h $25$.
:::

::: attention Erreur fréquente
Avancer au lieu de reculer : on trouverait $16$ h $45$, une heure qui vient après la fin du spectacle.
:::""",
        "figure_corrige": "p3_corrige",
    },
    {
        "id": "p4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Passer minuit",
        "partie": _P[5],
        "enonce": r"Un bateau part le samedi à $21$ h $40$ et navigue $2$ h $35$ min. Il arrive le samedi à $0$ h $15$.",
        "reponse": False,
        "explication": r"""1. **Avancer jusqu'à minuit** : $20$ min jusqu'à $22$ h, puis $2$ h jusqu'à minuit ; il reste $15$ min de trajet, car $20 + 15 = 35$ (figure).
2. **Après minuit** : à minuit commence un nouveau jour, le dimanche ; $15$ min plus tard, il est $0$ h $15$.
3. **Conclure** : l'heure d'arrivée est juste, mais pas le jour.

::: resultat
Faux : le bateau arrive le dimanche à $0$ h $15$.
:::

::: attention Erreur fréquente
Oublier de changer de jour en passant minuit : $0$ h $15$ vient après minuit, donc le lendemain.
:::""",
        "figure_corrige": "p4_corrige",
    },
    {
        "id": "p5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Additionner des durées",
        "partie": _P[5],
        "enonce": r"Les trois épreuves d'un relais durent $3$ min $42$ s, $4$ min $44$ s et $2$ min $38$ s. La durée totale est de $11$ min et combien de secondes ?",
        "nature": "nombre",
        "reponses": ["4"],
        "acceptees": ["4"],
        "refusees": ["124"],
        "placeholder": "nombre de secondes",
        "explication": r"""1. **Additionner les secondes** : $42 + 44 + 38 = 124$ (figure).
2. **Regrouper** : $124 = 2 \times 60 + 4$ : $124$ secondes, c'est $2$ min $4$ s.
3. **Additionner les minutes** : $3 + 4 + 2 + 2 = 11$ : la durée totale est $11$ min $4$ s.

::: resultat
La durée totale est $11$ min $4$ s : il faut écrire $4$.
:::

::: attention Erreur fréquente
Garder $124$ secondes sans regrouper : dans une durée écrite en minutes et secondes, il y a toujours moins de $60$ secondes.
:::""",
        "figure_corrige": "p5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Lire l'heure, convertir, comparer",
        "intro": "Lire l'heure sur une horloge, l'écrire sur vingt-quatre heures, convertir des durées et les comparer.",
        "duree": 7,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("o1", "o2", "o3", "o4", "o5")],
    },
    {
        "titre": "Durées, fins, débuts et minuit",
        "intro": "Calculer une durée par étapes, trouver une heure de fin ou de début, passer minuit et additionner des durées.",
        "duree": 7,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("p1", "p2", "p3", "p4", "p5")],
    },
]}
