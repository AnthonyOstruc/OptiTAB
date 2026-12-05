# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Théorème de Pythagore » (4e, notion 283).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
La tyrolienne du parc de loisirs : tour verticale TP = 9 m, sol horizontal, PA = 40 m, câble TA = 41 m ;
câble de retenue TB = 12 m, PB = √63 ≈ 7,9 m ; contrôle de la verticalité (2,8 m ; 4,5 m ; 5,3 m : rectangle) ;
second poteau (3,9 m ; 8 m ; 8,8 m : pas rectangle, il faudrait 8,9 m) ; zone d'arrivée rectangulaire 35 m × 12 m,
diagonale 37 m ; seconde tyrolienne PC = 60 m, TC = √3 681 ≈ 60,7 m.
Les cinq parties du cours dans l'ordre : I, II, III, III, IV, IV, V, V.
"""
PARTIES = [
    "Le triangle rectangle",
    "Le théorème de Pythagore",
    "Calculer une longueur",
    "Démontrer qu'un triangle est rectangle ou non",
    "Dans les situations concrètes",
]
_TRI, _THE, _CAL, _DEM, _SIT = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la tyrolienne du parc",
    "intro": "Une épreuve en 8 questions : hypoténuse, égalité de Pythagore, calculs de longueurs, démonstrations par la réciproque et la contraposée, puis des situations concrètes.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Dans un parc de loisirs, une tyrolienne est un câble tendu entre le sommet $T$ d'une tour verticale et un point d'arrivée $A$ au sol. Le pied de la tour est $P$, et le sol est horizontal :

- $TP = 9$ m (hauteur de la tour) ;
- $PA = 40$ m.

La figure ci-dessous est un schéma de la situation.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "L'hypoténuse du triangle TPA",
            "partie": _TRI,
            "enonce": r"La tour est verticale et le sol horizontal : le triangle $TPA$ est rectangle en $P$. Quelle est son hypoténuse ?",
            "choix": [
                r"$[TA]$, le câble",
                r"$[TP]$, la tour",
                r"$[PA]$, le sol",
                r"Il n'y en a pas : le triangle n'est pas rectangle.",
            ],
            "bonne": 0,
            "explication": r"""1. **Repérer l'angle droit** : la tour verticale et le sol horizontal sont perpendiculaires, l'angle droit est en $P$ (figure).
2. **Prendre le côté opposé** : l'hypoténuse est le seul côté qui ne passe pas par $P$, soit $[TA]$.
3. **Contrôler** : c'est le plus long côté ; le câble est plus long que la tour et que la distance au sol.

::: resultat
L'hypoténuse est $[TA]$, le câble.
:::

::: attention Erreur fréquente
Choisir le côté qui paraît le plus long sur le dessin sans repérer l'angle droit : l'hypoténuse est toujours en face de l'angle droit.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "L'égalité de Pythagore",
            "partie": _THE,
            "enonce": r"D'après le théorème de Pythagore, $TA^2 = TP^2 + PA^2$.",
            "reponse": True,
            "explication": r"""1. **Vérifier l'hypothèse** : le triangle $TPA$ est rectangle en $P$ (figure).
2. **Appliquer le théorème** : le carré de l'hypoténuse $[TA]$ est égal à la somme des carrés des deux autres côtés.
3. **Conclure** : on écrit $TA^2 = TP^2 + PA^2$ ; l'affirmation est vraie.

::: resultat
Vrai : $TA^2 = TP^2 + PA^2$, car $TPA$ est rectangle en $P$.
:::

::: attention Erreur fréquente
Écrire $PA^2 = TP^2 + TA^2$ : seul le carré de l'**hypoténuse** est égal à la somme des carrés des deux autres côtés.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La longueur du câble",
            "partie": _CAL,
            "enonce": r"Calculer la longueur $TA$ du câble, en m.",
            "nature": "nombre",
            "reponses": ["41"],
            "acceptees": ["41"],
            "refusees": ["49", "1681", "39", "31"],
            "unite": "m",
            "placeholder": "une longueur en m",
            "explication": r"""1. **Repérer l'hypoténuse** : $[TA]$, en face de l'angle droit en $P$ (figure).
2. **Additionner les carrés** : $TA^2 = 9^2 + 40^2$, soit $81 + 1\,600 = 1\,681$.
3. **Prendre la racine carrée** : $TA = \sqrt{1\,681} = 41$ m.

::: resultat
$TA = 41$ m.
:::

::: attention Erreur fréquente
Additionner les longueurs ($9 + 40 = 49$ m) : on additionne les **carrés**, puis on prend la racine carrée.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le câble de retenue",
            "partie": _CAL,
            "enonce": r"Un câble de retenue relie aussi $T$ à un point $B$ du sol, de l'autre côté de la tour, avec $TB = 12$ m. Calculer $PB$, en m, arrondie au dixième.",
            "nature": "nombre",
            "reponses": ["7,9"],
            "acceptees": ["7,9", "7.9"],
            "refusees": ["15", "3", "8", "21"],
            "unite": "m",
            "placeholder": "une longueur en m",
            "explication": r"""1. **Repérer l'hypoténuse** : le triangle $TPB$ est rectangle en $P$, son hypoténuse est $[TB]$ (figure).
2. **Soustraire les carrés** : $PB^2 = TB^2 - TP^2 = 12^2 - 9^2$, soit $144 - 81 = 63$.
3. **Prendre la racine, puis arrondir** : $PB = \sqrt{63}$ m (valeur exacte) ; la calculatrice donne $7{,}937\ldots$, soit $PB \approx 7{,}9$ m.

::: resultat
$PB = \sqrt{63} \approx 7{,}9$ m.
:::

::: attention Erreur fréquente
Additionner les carrés ($\sqrt{144 + 81} = 15$) : on cherche un côté de l'angle droit, on **soustrait** les carrés.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "La tour est-elle verticale ?",
            "partie": _DEM,
            "enonce": r"Pour vérifier que la tour est verticale, l'installateur marque un point $M$ sur la tour à $2{,}8$ m du sol et un point $N$ au sol à $4{,}5$ m du pied $P$ ; il mesure $MN = 5{,}3$ m. Ranger les étapes de sa démonstration dans l'ordre.",
            "etapes": [
                r"Repérer le plus long côté du triangle $MPN$ : $[MN]$.",
                r"Calculer séparément $MN^2 = 28{,}09$ et $PM^2 + PN^2 = 7{,}84 + 20{,}25 = 28{,}09$.",
                r"Constater l'égalité $MN^2 = PM^2 + PN^2$.",
                r"D'après la réciproque du théorème de Pythagore, $MPN$ est rectangle en $P$ : la tour est perpendiculaire au sol.",
            ],
            "explication": r"""1. **Repérer le plus long côté** : $[MN]$, de $5{,}3$ m (figure).
2. **Calculer séparément** : $MN^2 = 5{,}3^2 = 28{,}09$ ; $PM^2 + PN^2 = 2{,}8^2 + 4{,}5^2$, soit $7{,}84 + 20{,}25 = 28{,}09$.
3. **Conclure** : les deux résultats sont égaux ; d'après la réciproque du théorème de Pythagore, $MPN$ est rectangle en $P$, le sommet opposé au plus long côté.

::: resultat
Ordre : plus long côté ; les deux calculs séparés ; l'égalité constatée ; la conclusion avec la réciproque.
:::

::: attention Erreur fréquente
Écrire $MN^2 = PM^2 + PN^2$ dès le début : on calcule d'abord les deux membres séparément, on compare ensuite.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Un second poteau",
            "partie": _DEM,
            "enonce": r"Un second poteau $[CD]$ doit lui aussi être vertical. On mesure $CD = 3{,}9$ m, $DE = 8$ m le long du sol, et $CE = 8{,}8$ m. Cocher les affirmations vraies.",
            "choix": [
                r"Le plus long côté du triangle $CDE$ est $[CE]$.",
                r"On a $CE^2 = CD^2 + DE^2$, donc le poteau est vertical.",
                r"$8{,}8^2 = 77{,}44$ et $3{,}9^2 + 8^2 = 79{,}21$ : d'après la contraposée, le triangle $CDE$ n'est pas rectangle.",
                r"Sur un dessin, l'angle en $D$ a l'air droit : le poteau est donc vertical.",
                r"Pour avoir un angle droit en $D$, il faudrait $CE = 8{,}9$ m.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **Repérer le plus long côté** : $[CE]$, de $8{,}8$ m (figure).
2. **Calculer séparément** : $CE^2 = 77{,}44$ et $CD^2 + DE^2 = 15{,}21 + 64 = 79{,}21$ ; pas d'égalité, donc pas d'angle droit (contraposée).
3. **Chercher la bonne longueur** : un angle droit en $D$ demanderait $CE^2 = 79{,}21$, soit $CE = \sqrt{79{,}21} = 8{,}9$ m.

::: resultat
Vraies : le plus long côté est $[CE]$ ; $77{,}44 \neq 79{,}21$, le triangle n'est pas rectangle ; il faudrait $CE = 8{,}9$ m.
:::

::: attention Erreur fréquente
Se fier au dessin : un angle qui « a l'air droit » ne prouve rien ; seul le calcul décide.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Le filet de la zone d'arrivée",
            "partie": _SIT,
            "enonce": r"La zone d'arrivée est un rectangle de $35$ m sur $12$ m. On tend un filet de sécurité le long d'une de ses diagonales. Quelle est la longueur de ce filet, en m ?",
            "nature": "nombre",
            "reponses": ["37"],
            "acceptees": ["37"],
            "refusees": ["47", "1369", "33", "23"],
            "unite": "m",
            "placeholder": "une longueur en m",
            "explication": r"""1. **Trouver l'angle droit** : les côtés d'un rectangle sont perpendiculaires ; la diagonale est l'hypoténuse d'un triangle rectangle de côtés $35$ m et $12$ m (figure).
2. **Additionner les carrés** : $d^2 = 35^2 + 12^2$, soit $1\,225 + 144 = 1\,369$.
3. **Prendre la racine carrée** : $d = \sqrt{1\,369} = 37$ m.

::: resultat
Le filet mesure $37$ m.
:::

::: attention Erreur fréquente
Additionner les côtés ($35 + 12 = 47$ m) : c'est le trajet le long des bords, pas la diagonale.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Une seconde tyrolienne",
            "partie": _SIT,
            "enonce": r"Le parc installe une seconde tyrolienne depuis le même sommet $T$, vers un point $C$ du sol aligné avec $P$ et $A$, tel que $PC = 60$ m. Quelle est la longueur du câble $TC$, arrondie au dixième ?",
            "choix": [
                r"$60{,}7$ m",
                r"$69$ m",
                r"$60$ m",
                r"$59{,}3$ m",
            ],
            "bonne": 0,
            "explication": r"""1. **Repérer le triangle rectangle** : $TPC$ est rectangle en $P$, d'hypoténuse $[TC]$ (figure).
2. **Additionner les carrés** : $TC^2 = 9^2 + 60^2$, soit $81 + 3\,600 = 3\,681$.
3. **Prendre la racine et arrondir à la fin** : $TC = \sqrt{3\,681} \approx 60{,}7$ m, un peu plus que $PC$, comme il se doit pour une hypoténuse.

::: resultat
$TC = \sqrt{3\,681} \approx 60{,}7$ m.
:::

::: attention Erreur fréquente
Additionner les longueurs ($69$ m), soustraire les carrés ($59{,}3$ m) ou négliger la tour ($60$ m) : on additionne les carrés, puis on prend la racine.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
