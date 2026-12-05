# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Poser les calculs en euros » (CE2, notion 361).

Format : format_v1/QUIZ.md ; du CM2 au CE1, 2 quiz de 5 questions qui couvrent ensemble tout le cours, sans épreuve
de synthèse (consigne du 04/12).
Figures : figures/figures.py (additions et soustractions posées en colonnes euros | virgule | centimes, retenues
et échanges en orange ; tableaux des écritures et des calculs en centimes ; achats de la tirelire).
Vérifications : verif_quiz.py (chaque opération posée refaite en centimes, retenues et échanges recalculés colonne par
colonne ; chaque montant relu ; pièges recalculés : zéro des centimes oublié, centimes pris pour des euros, retenue
oubliée à la virgule, chiffres soustraits à l'envers, vérification qui ne redonne pas le départ).
Parties = sections I à IV du cours (cours_*.txt) ; quiz _P[0:2] et _P[2:4].
Données différentes du cours, des exercices et de la fiche (relevé dans verif_quiz.py).
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""

PARTIES = [
    "Préparer et aligner",
    "Additionner",
    "Soustraire",
    "Vérifier",
]

_CHAPITRE = {
    "notion": 361,
    "titre": "Poser les calculs en euros",
    "parties": PARTIES,
}
_P = PARTIES

_LISTE = [
    # ================================================================ quiz 1 : préparer, aligner, additionner
    {
        "id": "m1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Des centimes écrits en euros",
        "partie": _P[0],
        "enonce": r"Avant de poser un calcul en euros, comment écrire $6$ c ?",
        "choix": [r"$0{,}06$ €", r"$0{,}60$ €", r"$6{,}00$ €", r"$0{,}6$ €"],
        "bonne": 0,
        "explication": r"""1. **Zéro euro** : $6$ c, c'est moins d'un euro ; on écrit $0$ avant la virgule (figure).
2. **Deux chiffres de centimes** : six centimes s'écrivent $06$ après la virgule.
3. **Conclure** : $6$ c s'écrivent $0{,}06$ € ; $0{,}60$ €, ce sont soixante centimes.

::: resultat
$0{,}06$ €.
:::

::: attention Erreur fréquente
Écrire $6{,}00$ € : ce sont six euros, cent fois plus que six centimes.
:::""",
        "figure_corrige": "m1_corrige",
    },
    {
        "id": "m2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Préparer un montant entier",
        "partie": _P[0],
        "enonce": r"Pour poser $14{,}20$ € $+$ $3$ €, on écrit $3$ € sous la forme $3{,}00$ €, puis on place les virgules l'une sous l'autre.",
        "reponse": True,
        "explication": r"""1. **Préparer** : un montant entier reçoit deux zéros de centimes : $3$ € s'écrivent $3{,}00$ € (figure).
2. **Aligner** : virgule sous virgule, le $3$ se place sous le $4$ des euros, pas sous les centimes.
3. **Calculer** : de droite à gauche, on obtient $17{,}20$ €.

::: resultat
Vrai : on pose $14{,}20$ € $+$ $3{,}00$ €, virgules alignées.
:::

::: attention Erreur fréquente
Placer le $3$ sous le dernier chiffre de $14{,}20$ : on ajouterait $3$ centimes au lieu de $3$ euros.
:::""",
        "figure_corrige": "m2_corrige",
    },
    {
        "id": "m3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Additions et retenues",
        "partie": _P[1],
        "enonce": r"Associer chaque addition à son total.",
        "gauche": [r"$4{,}25$ € $+$ $3{,}50$ €", r"$4{,}25$ € $+$ $3{,}85$ €", r"$4{,}65$ € $+$ $3{,}50$ €", r"$4{,}25$ € $+$ $3{,}58$ €"],
        "droite": [r"$7{,}75$ €", r"$8{,}10$ €", r"$8{,}15$ €", r"$7{,}83$ €"],
        "explication": r"""1. **En centimes** : on écrit chaque montant en centimes pour calculer avec des nombres entiers (figure).
2. **Additionner** : $425 + 350 = 775$ ; $425 + 385 = 810$ ; $465 + 350 = 815$ ; $425 + 358 = 783$.
3. **Revenir aux euros** : $775$ c font $7{,}75$ € ; $810$ c, $8{,}10$ € ; $815$ c, $8{,}15$ € ; $783$ c, $7{,}83$ €.

::: resultat
$4{,}25 + 3{,}50$ : $7{,}75$ € ; $4{,}25 + 3{,}85$ : $8{,}10$ € ; $4{,}65 + 3{,}50$ : $8{,}15$ € ; $4{,}25 + 3{,}58$ : $7{,}83$ €.
:::

::: attention Erreur fréquente
Oublier la retenue qui passe la virgule : avec $25 + 85$, les centimes dépassent cent et donnent un euro de plus.
:::""",
        "figure_corrige": "m3_corrige",
    },
    {
        "id": "m4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "La retenue passe la virgule",
        "partie": _P[1],
        "enonce": r"Léa a posé $8{,}75$ € $+$ $2{,}50$ € et trouvé $10{,}25$ €. Son résultat est juste.",
        "figure": "m4_enonce",
        "reponse": False,
        "explication": r"""1. **Les centimes** : $5 + 0 = 5$ ; les dizaines de centimes : $7 + 5 = 12$, on écrit $2$ et l'on retient $1$ € (figure).
2. **Les euros** : $8 + 2 + 1 = 11$.
3. **Conclure** : le total est $11{,}25$ € ; Léa a oublié la retenue qui passe la virgule.

::: resultat
Faux : $8{,}75$ € $+$ $2{,}50$ € font $11{,}25$ €.
:::

::: attention Erreur fréquente
Ne pas reporter la retenue dans la colonne des euros : il manque alors $1$ €.
:::""",
        "figure_corrige": "m4_corrige",
    },
    {
        "id": "m5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Préparer trois montants",
        "partie": _P[0],
        "enonce": r"On veut calculer $23$ € $+$ $7{,}60$ € $+$ $45$ c. Cocher les affirmations justes.",
        "choix": [r"On écrit $23$ € sous la forme $23{,}00$ €.",
                  r"On écrit $45$ c sous la forme $0{,}45$ €.",
                  r"Le total est $31{,}05$ €.",
                  r"On écrit $45$ c sous la forme $45{,}00$ €.",
                  r"Le total est $75{,}60$ €."],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Préparer** : $23$ € s'écrivent $23{,}00$ € et $45$ c s'écrivent $0{,}45$ € (figure).
2. **Poser et additionner** : virgules alignées, de droite à gauche, avec deux retenues : $2\,300 + 760 + 45 = 3\,105$.
3. **Conclure** : $3\,105$ c, c'est $31{,}05$ €.

::: resultat
Justes : $23$ € s'écrivent $23{,}00$ €, $45$ c s'écrivent $0{,}45$ €, et le total est $31{,}05$ €.
:::

::: attention Erreur fréquente
Écrire $45$ c comme $45{,}00$ € : on ajouterait $45$ euros et l'on trouverait $75{,}60$ €.
:::""",
        "figure_corrige": "m5_corrige",
    },
    # ================================================================ quiz 2 : soustraire, vérifier
    {
        "id": "n1",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une soustraction sans échange",
        "partie": _P[2],
        "enonce": r"En posant $9{,}80$ € $-$ $4{,}30$ €, on trouve $5{,}50$ €.",
        "reponse": True,
        "explication": r"""1. **Les centimes** : $0 - 0 = 0$ (figure).
2. **Les dizaines de centimes, puis les euros** : $8 - 3 = 5$ et $9 - 4 = 5$.
3. **Conclure** : il reste $5{,}50$ € ; aucun échange n'est nécessaire.

::: resultat
Vrai : $9{,}80$ € $-$ $4{,}30$ € $=$ $5{,}50$ €.
:::

::: attention Erreur fréquente
Oublier d'écrire le zéro des centimes : $5{,}5$ € se lit mal ; on écrit $5{,}50$ €.
:::""",
        "figure_corrige": "n1_corrige",
    },
    {
        "id": "n2",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un échange dans les centimes",
        "partie": _P[2],
        "enonce": r"Quel est le résultat de $7{,}50$ € $-$ $2{,}15$ € ?",
        "choix": [r"$5{,}35$ €", r"$5{,}45$ €", r"$9{,}65$ €", r"$4{,}35$ €"],
        "bonne": 0,
        "explication": r"""1. **Échanger** : dans $7{,}50$, on ne peut pas retirer $5$ de $0$ : on échange une dizaine de centimes contre $10$ centimes (figure).
2. **Calculer de droite à gauche** : $10 - 5 = 5$ ; $4 - 1 = 3$ ; $7 - 2 = 5$.
3. **Conclure** : il reste $5{,}35$ €.

::: resultat
$5{,}35$ €.
:::

::: attention Erreur fréquente
Calculer $5 - 0$ au lieu d'échanger ($5{,}45$ €), ou additionner au lieu de soustraire ($9{,}65$ €).
:::""",
        "figure_corrige": "n2_corrige",
    },
    {
        "id": "n3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Soustraire à partir de 30 euros",
        "partie": _P[2],
        "enonce": r"Remettre dans l'ordre les étapes du calcul de $30{,}00$ € $-$ $7{,}45$ €.",
        "etapes": [r"Écrire $30{,}00$ €, puis $7{,}45$ € dessous, virgule sous virgule.",
                   r"Échanger : $30{,}00$ €, c'est $29$ €, $9$ dizaines de centimes et $10$ centimes.",
                   r"Retirer les centimes et les dizaines de centimes : il reste $55$ c.",
                   r"Retirer les euros : $29 - 7 = 22$, donc il reste $22{,}55$ €."],
        "explication": r"""1. **Poser** : on aligne d'abord les virgules (figure).
2. **Échanger avant de retirer** : $30{,}00$ € n'a ni centimes ni dizaines de centimes ; on échange à travers les zéros.
3. **De droite à gauche** : $10 - 5 = 5$, $9 - 4 = 5$, puis $29 - 7 = 22$ : il reste $22{,}55$ €.

::: resultat
Poser, échanger, retirer les centimes, puis les euros : $22{,}55$ €.
:::

::: attention Erreur fréquente
Commencer par les euros : on découvre trop tard qu'il faut échanger.
:::""",
        "figure_corrige": "n3_corrige",
    },
    {
        "id": "n4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Vérifier par l'addition",
        "partie": _P[3],
        "enonce": r"Malo a posé $12{,}00$ € $-$ $4{,}70$ € et trouvé $8{,}30$ €. Son résultat est juste, car $8{,}30$ € $+$ $4{,}70$ € redonnent $12{,}00$ €.",
        "figure": "n4_enonce",
        "reponse": False,
        "explication": r"""1. **Vérifier** : on ajoute le résultat et le montant retiré : $830 + 470 = 1\,300$ (figure).
2. **Comparer au départ** : on trouve $13{,}00$ € au lieu de $12{,}00$ € : il y a $1$ € de trop.
3. **Corriger** : $1\,200 - 470 = 730$ ; le bon résultat est $7{,}30$ €, et $730 + 470 = 1\,200$.

::: resultat
Faux : la vérification donne $13{,}00$ € ; le bon résultat est $7{,}30$ €.
:::

::: attention Erreur fréquente
Affirmer qu'une vérification est juste sans la poser : il faut retrouver exactement le montant de départ.
:::""",
        "figure_corrige": "n4_corrige",
    },
    {
        "id": "n5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "Ce qui reste dans la tirelire",
        "partie": _P[3],
        "enonce": r"Sami a $18{,}40$ € dans sa tirelire. Il achète un livre à $6{,}75$ € et un feutre à $2{,}50$ €. Combien d'argent lui reste-t-il ?",
        "figure": "n5_enonce",
        "nature": "nombre",
        "reponses": ["9,15"],
        "acceptees": ["9,15", "9.15"],
        "refusees": ["9,25", "27,65"],
        "placeholder": "nombre à virgule",
        "unite": "€",
        "explication": r"""1. **Les dépenses** : $6{,}75$ € $+$ $2{,}50$ € font $9{,}25$ €, car $675 + 250 = 925$ (figure).
2. **Ce qui reste** : on pose $18{,}40$ € $-$ $9{,}25$ € avec deux échanges ; en centimes, $1\,840 - 925 = 915$.
3. **Vérifier** : $915 + 925 = 1\,840$ : on retrouve les $18{,}40$ € de départ.

::: resultat
Il reste $9{,}15$ € à Sami.
:::

::: attention Erreur fréquente
Donner le prix des achats ($9{,}25$ €) au lieu de ce qui reste, ou tout additionner ($27{,}65$ €).
:::""",
        "figure_corrige": "n5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Préparer et additionner",
        "intro": "Écrire chaque montant avec deux chiffres de centimes, aligner les virgules et additionner avec les retenues.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("m1", "m2", "m3", "m4", "m5")],
    },
    {
        "titre": "Soustraire et vérifier",
        "intro": "Soustraire avec des échanges, puis vérifier par l'addition ou en centimes.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("n1", "n2", "n3", "n4", "n5")],
    },
]}
