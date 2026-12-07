# -*- coding: utf-8 -*-
r"""Épreuve de synthèse du chapitre « Inconnues et équations simples » (5e, notion 270).

Consigne du 2026-12-05 : en 5e, 2 quiz de cours + l'épreuve (8 questions, 25 min, parties dans l'ordre du cours).
La kermesse de la 5e B : panneau des prix (figure). Tombola 2n = 86 ; pop-corn 45p = 36, 0,80 solution ;
crêpes 1,5c = 72, c = 48 ; chamboule-tout b/3 = 64, b = 192 ; lots de tombola x − 28 = 95, x = 123 (et non 67) ;
maquillage 5x + 3 = 38, x = 7 ; gâteaux 2,5g = 65, g = 26 parts ; « Devine mon nombre » ×5 puis +8 → 63, n = 11.
Trois parties du cours, dans l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Équation, inconnue, solution",
    "Résoudre avec les opérations inverses",
    "Résoudre un problème",
]
_EQ, _INV, _PB = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la kermesse de la 5e B",
    "intro": "Une épreuve en 8 questions : mettre en équation, tester une solution, défaire une opération, résoudre un problème en une ou deux étapes.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""La classe de 5e B tient six stands à la kermesse du collège. Les prix sont affichés sur un panneau (figure) ; deux d’entre eux ne sont pas encore connus.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Mettre la tombola en équation",
            "partie": _EQ,
            "enonce": r"La tombola a rapporté $86$ €. On note $n$ le nombre de tickets vendus. Quelle équation traduit la situation ?",
            "choix": [r"$2n = 86$", r"$n + 2 = 86$", r"$\frac{n}{2} = 86$", r"$86n = 2$"],
            "bonne": 0,
            "explication": r"""1. **L’inconnue** : $n$ est le nombre de tickets vendus (figure).
2. **Traduire** : chaque ticket rapporte $2$ € ; $n$ tickets rapportent $2 \times n$ €, soit $2n$ €.
3. **Écrire l’égalité** : la tombola a rapporté $86$ €, donc $2n = 86$.

::: resultat
$2n = 86$
:::

::: attention Erreur fréquente
Écrire $n + 2 = 86$ : les $2$ € ne sont pas ajoutés une seule fois, ils sont comptés pour chaque ticket : c’est une multiplication.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le prix du pop-corn",
            "partie": _EQ,
            "enonce": r"Le stand de pop-corn a vendu $45$ cornets et encaissé $36$ €. Avec $p$ le prix d’un cornet en euros, on a $45p = 36$. Yanis affirme que $0{,}80$ est solution de cette équation.",
            "reponse": True,
            "explication": r"""1. **Remplacer** : on remplace $p$ par $0{,}80$ dans le membre de gauche (figure).
2. **Calculer** : $45 \times 0{,}80 = 36$.
3. **Comparer** : le membre de droite vaut aussi $36$ ; les deux membres sont égaux, donc $0{,}80$ est solution : Yanis a raison.

::: resultat
Vrai : $45 \times 0{,}80 = 36$ ; un cornet coûte $0{,}80$ €.
:::

::: attention Erreur fréquente
Se tromper de virgule et trouver $3{,}6$ : $45 \times 0{,}8 = 45 \times 8 \div 10 = 360 \div 10 = 36$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le nombre de crêpes",
            "partie": _INV,
            "enonce": r"Le stand des crêpes a encaissé $72$ €. On note $c$ le nombre de crêpes vendues, de sorte que $1{,}5c = 72$. Combien de crêpes ont été vendues ?",
            "nature": "nombre",
            "reponses": ["48"],
            "placeholder": "nombre de crêpes",
            "acceptees": ["48"],
            "refusees": ["108", "70,5", "73,5"],
            "explication": r"""1. **L’opération à défaire** : $c$ est multiplié par $1{,}5$ (figure).
2. **Résoudre** : on défait la multiplication par une division : $c = 72 \div 1{,}5 = 48$.
3. **Vérifier** : $1{,}5 \times 48 = 72$, et $48$ est bien un nombre entier de crêpes.

::: resultat
$48$ crêpes
:::

::: attention Erreur fréquente
Multiplier au lieu de diviser et trouver $108$ : la vérification donne $1{,}5 \times 108 = 162$, et non $72$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Les balles du chamboule-tout",
            "partie": _INV,
            "enonce": r"Au chamboule-tout, une partie coûte $1$ € et donne $3$ balles. On note $b$ le nombre de balles lancées : il y a eu $\frac{b}{3}$ parties. Le stand a encaissé $64$ €. Combien de balles ont été lancées ?",
            "choix": [r"$192$", r"$67$", r"$61$", r"$\frac{64}{3}$"],
            "bonne": 0,
            "explication": r"""1. **L’équation** : $64$ € encaissés, c’est $64$ parties : $\frac{b}{3} = 64$ (figure).
2. **Résoudre** : on défait la division par une multiplication : $b = 64 \times 3 = 192$.
3. **Vérifier** : $192 \div 3 = 64$ parties, soit $64$ €.

::: resultat
$192$ balles
:::

::: attention Erreur fréquente
Diviser $64$ par $3$ : on trouverait moins de balles que de parties, alors que chaque partie utilise $3$ balles.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "vf",
            "niveau": "Entraînement",
            "theme": "Les lots de la tombola",
            "partie": _INV,
            "enonce": r"Après avoir distribué $28$ lots de tombola, il en reste $95$. Avec $x$ le nombre de lots au départ, on a $x - 28 = 95$. Sacha trouve $x = 67$.",
            "reponse": False,
            "explication": r"""1. **Défaire la soustraction** : $28$ lots ont été retirés ; pour retrouver le stock de départ, on les rajoute : $x = 95 + 28 = 123$ (figure).
2. **Tester la réponse de Sacha** : $67 - 28 = 39$, et $39 \neq 95$.
3. **Conclure** : $67$ n’est pas solution ; Sacha a soustrait au lieu d’ajouter. Il y avait $123$ lots.

::: resultat
Faux : $x = 95 + 28 = 123$ lots.
:::

::: attention Erreur fréquente
Soustraire $28$ parce que l’énoncé parle de lots retirés : pour défaire une soustraction, on ajoute.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Le prix d’un maquillage",
            "partie": _PB,
            "enonce": r"Le stand de maquillage a fait $5$ maquillages, tous au même prix, et vendu un pot de paillettes à $3$ €. Il a encaissé $38$ € en tout. Quel est le prix d’un maquillage ?",
            "nature": "nombre",
            "reponses": ["7"],
            "placeholder": "prix en €",
            "unite": "€",
            "acceptees": ["7"],
            "refusees": ["35", "7,6", "8,2"],
            "explication": r"""1. **Traduire** : avec $x$ le prix d’un maquillage, $5$ maquillages et le pot font $38$ € : $5x + 3 = 38$ (figure).
2. **Défaire en partant de la fin** : sans les paillettes, $38 - 3 = 35$ € ; puis $x = 35 \div 5 = 7$.
3. **Vérifier** : $5 \times 7 + 3 = 35 + 3 = 38$.

::: resultat
$7$ €
:::

::: attention Erreur fréquente
Diviser d’abord $38$ par $5$ : on partagerait aussi le prix des paillettes entre les maquillages ; on enlève d’abord les $3$ €.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Les parts de gâteau",
            "partie": _PB,
            "enonce": r"Le stand des gâteaux a encaissé $65$ €. On note $g$ le nombre de parts vendues. Cocher toutes les affirmations justes.",
            "choix": [
                r"L’équation $2{,}5g = 65$ traduit la situation.",
                r"On trouve $g = 65 - 2{,}5 = 62{,}5$.",
                r"On trouve $g = 65 \div 2{,}5 = 26$.",
                r"On vérifie : $2{,}5 \times 26 = 65$.",
                r"Conclusion : le stand a vendu $26$ € de gâteaux.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Traduire** : $g$ parts à $2{,}50$ € rapportent $65$ € : $2{,}5g = 65$, une multiplication à trou (figure).
2. **Résoudre et vérifier** : on défait la multiplication par une division : $g = 65 \div 2{,}5 = 26$ ; contrôle : $2{,}5 \times 26 = 65$.
3. **Conclure avec la bonne unité** : $g$ compte des parts, pas des euros : le stand a vendu $26$ parts. Soustraire $2{,}5$ ne défait pas une multiplication.

::: resultat
Vraies : l’équation $2{,}5g = 65$ ; $g = 65 \div 2{,}5 = 26$ ; la vérification $2{,}5 \times 26 = 65$.
:::

::: attention Erreur fréquente
Conclure avec la mauvaise unité : la réponse est $26$ parts de gâteau ; les $65$ € sont la recette.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Devine mon nombre",
            "partie": _PB,
            "enonce": r"Au jeu « Devine mon nombre », Malo choisit un nombre, le multiplie par $5$, puis ajoute $8$. Il annonce $63$. Quel nombre a-t-il choisi ?",
            "choix": [r"$11$", r"$14{,}2$", r"$4{,}6$", r"$55$"],
            "bonne": 0,
            "explication": r"""1. **Le programme** : avec $n$ le nombre choisi, $n \times 5 + 8 = 63$ (figure).
2. **Remonter en partant de la fin** : on défait d’abord « $+ 8$ » : $63 - 8 = 55$ ; puis « $\times 5$ » : $55 \div 5 = 11$.
3. **Vérifier** : $11 \times 5 + 8 = 55 + 8 = 63$.

::: resultat
Malo a choisi $11$.
:::

::: attention Erreur fréquente
Défaire les opérations dans l’ordre du programme : $63 \div 5 = 12{,}6$, puis $12{,}6 - 8 = 4{,}6$ ; la vérification donne $4{,}6 \times 5 + 8 = 31$, et non $63$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
