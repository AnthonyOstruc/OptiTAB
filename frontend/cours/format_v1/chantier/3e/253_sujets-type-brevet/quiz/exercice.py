# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Méthode : réussir l'épreuve de mathématiques du brevet » (3e, notion 253).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Le brevet blanc de Malo (session 2026, début 8 h 00) : partie 1, question 4 « 5 − 3 × (2 − 6) » ; partie 2, exercice 3
sur 4 points, rampe d'accès ABC rectangle en B, AB = 4,5 m, BC = 0,27 m : AC² = 20,3229, AC ≈ 4,51 m ;
tan = 0,06, arctan en radians 0,059 93, en degrés ≈ 3,43° ; bandes de 1,5 m : 4,508 ÷ 1,5 ≈ 3,005 → 4 bandes.
Les sept parties du cours (deux questions pour les pièges). Vérifications : verif_quiz.py.
"""
PARTIES = [
    "L'épreuve en bref",
    "Partie 1 : les automatismes",
    "Partie 2 : résoudre un problème",
    "Rédiger : la rédaction compte pour 2 points",
    "Gérer son temps",
    "Les pièges classiques",
    "Le jour J",
]
_BREF, _AUTO, _PB, _REDAC, _TEMPS, _PIEGES, _JOURJ = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le brevet blanc de Malo",
    "intro": "Une épreuve en 8 questions : déroulement, automatisme, choix de l'outil, rédaction, temps, pièges et jour J.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Malo passe un brevet blanc de mathématiques dans les conditions de la session 2026 ; l'épreuve commence à 8 h 00.

- Partie 1, question 4 : « Calculer $5 - 3 \times (2 - 6)$. »
- Partie 2, exercice 3 (noté sur $4$ points) : une rampe d'accès $[AC]$ relie le trottoir à l'entrée d'une boutique. Le triangle $ABC$ est rectangle en $B$, avec $AB = 4{,}5$ m à l'horizontale et $BC = 0{,}27$ m à la verticale (figure, à l'échelle).""",
    "contexte_figure": "x_rampe",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le ramassage de la partie 1",
            "partie": _BREF,
            "enonce": r"À quelle heure les copies de la partie 1 sont-elles ramassées ?",
            "choix": [r"8 h 20", r"8 h 30", r"8 h 40", r"10 h 00"],
            "bonne": 0,
            "explication": r"""1. **La durée de la partie 1** : $20$ minutes, sans calculatrice (figure).
2. **Le ramassage** : les copies de la partie 1 sont ramassées au bout de ces $20$ minutes : 8 h 00 $+ 20$ min $=$ 8 h 20.
3. **La suite** : la partie 2 dure 1 h 40, de 8 h 20 à 10 h 00 ; l'épreuve dure bien $2$ heures.

::: resultat
Les copies de la partie 1 sont ramassées à 8 h 20.
:::

::: attention Erreur fréquente
Croire que l'on rend tout à la fin des $2$ heures : la partie 1 est ramassée au bout de $20$ minutes.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Un automatisme",
            "partie": _AUTO,
            "enonce": r"Partie 1, question 4 : quelle est la valeur de $5 - 3 \times (2 - 6)$ ?",
            "nature": "nombre",
            "reponses": ["17"],
            "acceptees": ["17"],
            "refusees": ["-8", "-7", "8"],
            "placeholder": "résultat",
            "explication": r"""1. **Les parenthèses d'abord** : $2 - 6 = -4$ (figure).
2. **La multiplication avant la soustraction** : $3 \times (-4) = -12$, donc $5 - (-12) = 5 + 12$.
3. **Le résultat** : $5 + 12 = 17$.

::: resultat
$5 - 3 \times (2 - 6) = 17$.
:::

::: attention Erreur fréquente
Calculer $5 - 3$ en premier, puis $2 \times (-4) = -8$ : la multiplication passe avant la soustraction.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Choisir l'outil",
            "partie": _PB,
            "enonce": r"Pour calculer la longueur $AC$ de la rampe, quel outil Malo doit-il choisir ?",
            "choix": [
                r"Le théorème de Pythagore.",
                r"La réciproque du théorème de Pythagore.",
                r"Le théorème de Thalès.",
                r"Le cosinus de l'angle $\widehat{BAC}$.",
            ],
            "bonne": 0,
            "explication": r"""1. **Repérer la situation** : le triangle $ABC$ est rectangle en $B$ ; on connaît $AB$ et $BC$, on cherche le troisième côté $AC$ (figure).
2. **L'outil** : triangle rectangle, deux longueurs connues, la troisième cherchée : théorème de Pythagore.
3. **Les autres** : la réciproque sert à prouver qu'un triangle est rectangle ; Thalès demande deux droites parallèles ; le cosinus demande un angle connu, et $\widehat{BAC}$ n'est pas donné.

::: resultat
Malo utilise le théorème de Pythagore.
:::

::: attention Erreur fréquente
Choisir la réciproque : elle sert à démontrer qu'un triangle est rectangle, pas à calculer une longueur.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Rédiger le calcul de AC",
            "partie": _REDAC,
            "enonce": r"Ranger dans l'ordre les lignes de la rédaction de Malo pour calculer $AC$, arrondie au centimètre.",
            "etapes": [
                r"Dans le triangle $ABC$ rectangle en $B$, d'après le théorème de Pythagore :",
                r"$AC^2 = AB^2 + BC^2$",
                r"$AC^2 = 4{,}5^2 + 0{,}27^2 = 20{,}3229$",
                r"$AC = \sqrt{20{,}3229} \approx 4{,}51$",
                r"La rampe mesure environ $4{,}51$ m.",
            ],
            "explication": r"""1. **Les hypothèses avant le théorème** : on écrit d'abord que le triangle est rectangle en $B$, puis le nom du théorème (figure).
2. **Les calculs ligne par ligne** : l'égalité de Pythagore, les valeurs, puis la racine carrée, avec « $\approx$ » pour la valeur arrondie au centimètre.
3. **La phrase de conclusion**, avec l'unité, termine la réponse.

::: resultat
Hypothèses et théorème ; $AC^2 = AB^2 + BC^2$ ; $AC^2 = 20{,}3229$ ; $AC \approx 4{,}51$ ; phrase de conclusion.
:::

::: attention Erreur fréquente
Oublier la phrase de conclusion avec l'unité : la rédaction compte pour $2$ points sur $20$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Le temps de l'exercice 3",
            "partie": _TEMPS,
            "enonce": r"Affirmation : « En comptant $7$ minutes par point, Malo prévoit $28$ minutes pour l'exercice 3. »",
            "reponse": True,
            "explication": r"""1. **La règle** : en partie 2, on compte environ $7$ à $8$ minutes par point (figure).
2. **Le calcul** : l'exercice 3 est noté sur $4$ points : $4 \times 7 = 28$ minutes.
3. **Conclure** : l'affirmation est vraie ; avec $8$ minutes par point, Malo prévoirait $32$ minutes.

::: resultat
Vrai : $4 \times 7 = 28$ minutes.
:::

::: attention Erreur fréquente
Donner le même temps à chaque exercice : le temps se répartit selon les points de chaque exercice.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Un angle invraisemblable",
            "partie": _PIEGES,
            "enonce": r"Pour l'angle $\widehat{BAC}$, Malo calcule $\tan(\widehat{BAC}) = \dfrac{0{,}27}{4{,}5} = 0{,}06$, puis il tape $\arctan(0{,}06)$ ; sa calculatrice affiche $0{,}059\,93$. Que doit-il en conclure ?",
            "choix": [
                r"Sa calculatrice est en radians : en degrés, $\widehat{BAC} \approx 3^\circ$.",
                r"L'angle $\widehat{BAC}$ mesure environ $0{,}06^\circ$.",
                r"L'angle $\widehat{BAC}$ mesure environ $6^\circ$, car la pente vaut $6\ \%$.",
                r"Il devait utiliser le cosinus : la tangente ne convient pas.",
            ],
            "bonne": 0,
            "explication": r"""1. **Le signal d'alarme** : un angle de $0{,}06^\circ$ serait invisible, alors que la rampe monte vraiment ; la calculatrice est en radians (figure).
2. **Corriger** : en mode degrés, $\arctan(0{,}06) \approx 3{,}43^\circ$, donc $\widehat{BAC} \approx 3^\circ$. La tangente convient : le côté opposé $BC$ et le côté adjacent $AB$ sont connus.
3. **Les autres pièges** : une pente de $6\ \%$ n'est pas un angle de $6^\circ$ ; pour vérifier le mode, $\cos(60^\circ)$ doit afficher $0{,}5$.

::: resultat
La calculatrice est en radians ; en degrés, $\widehat{BAC} \approx 3^\circ$.
:::

::: attention Erreur fréquente
Recopier le nombre affiché sans se demander s'il est vraisemblable : on contrôle toujours l'ordre de grandeur.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Couvrir toute la rampe",
            "partie": _PIEGES,
            "enonce": r"On colle bout à bout, sur toute la longueur $AC$ de la rampe, des bandes antidérapantes de $1{,}5$ m de long. Combien de bandes faut-il acheter ?",
            "nature": "nombre",
            "reponses": ["4"],
            "acceptees": ["4"],
            "refusees": ["3", "3,01", "3,005"],
            "placeholder": "nombre de bandes",
            "explication": r"""1. **La longueur à couvrir** : $AC = \sqrt{20{,}3229} \approx 4{,}508$ m (figure).
2. **Le calcul** : $4{,}508 \div 1{,}5 \approx 3{,}005$ ; $3$ bandes couvrent $4{,}5$ m, il manque $8$ mm.
3. **Couvrir un besoin** : on arrondit à l'entier supérieur ; il faut $4$ bandes.

::: resultat
Il faut acheter $4$ bandes.
:::

::: attention Erreur fréquente
Arrondir $3{,}005$ à $3$ : pour couvrir toute la rampe, on prend l'entier supérieur.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le jour de l'épreuve",
            "partie": _JOURJ,
            "enonce": r"Le jour du vrai brevet, cocher les bonnes pratiques pour Malo.",
            "choix": [
                r"Vérifier avant l'épreuve que sa calculatrice est en mode examen et réglée en degrés.",
                r"Utiliser sa calculatrice pendant la partie 1 pour aller plus vite.",
                r"Commencer la partie 2 par l'exercice qu'il maîtrise le mieux.",
                r"Laisser vide une question de la partie 1 qu'il n'a pas eu le temps de vérifier.",
                r"Terminer chaque réponse de la partie 2 par une phrase de conclusion avec l'unité.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Avant l'épreuve** : matériel prêt, calculatrice en mode examen et réglée en degrés (vrai) ; mais la partie 1 se fait **sans** calculatrice (faux) (figure).
2. **Pendant la partie 1** : toutes les cases sont remplies avant le ramassage, même sans relecture ; une case vide ne rapporte rien (faux).
3. **Pendant la partie 2** : commencer par l'exercice le plus sûr (vrai) et conclure chaque réponse par une phrase avec l'unité (vrai).

::: resultat
Vraies : vérifier la calculatrice (mode examen, degrés) ; commencer par l'exercice le plus sûr ; conclure par une phrase avec l'unité.
:::

::: attention Erreur fréquente
Garder la calculatrice à portée de main en partie 1 : elle est interdite pendant ces $20$ minutes.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
