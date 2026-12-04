# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Signaux et capteurs » (physique-chimie Seconde, notion 515).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Une veilleuse automatique : générateur 5,0 V, conducteur ohmique R = 22 kΩ et photorésistance en série ; ampèremètre
0,10 mA, voltmètre 2,8 V aux bornes de la photorésistance ; U_R = 5,0 − 2,8 = 2,2 V (loi des mailles), vérifiée par la
loi d'Ohm (22 000 × 1,0 × 10⁻⁴ = 2,2 V) ; R_LDR = 28 kΩ, soit 8 lux sur la courbe d'étalonnage R = 28 (E/8)^(−0,7) ;
le programme allume la veilleuse au-dessus de 24 kΩ (10 lux). Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Intensité, tension et mesures",
    "Les lois des circuits électriques",
    "Caractéristique d’un dipôle",
    "Les capteurs",
]
_MES, _LOIS, _CARAC, _CAPT = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : une veilleuse automatique",
    "intro": "Une épreuve en 8 questions : mesures, lois des mailles et des nœuds, loi d'Ohm, photorésistance et courbe d'étalonnage, et le programme qui commande la veilleuse.",
    "duree": 25,
    "parties": [_MES, _LOIS, _CARAC, _CAPT],
    "contexte": r"""Une veilleuse de chambre d'enfant doit s'allumer toute seule quand la pièce devient sombre. Son circuit de mesure (figure) comporte un générateur de tension $U_G = 5{,}0$ V, un conducteur ohmique de résistance $R = 22$ k$\Omega$ et une photorésistance (notée LDR), branchés en série.

Un soir, l'ampèremètre indique $0{,}10$ mA et le voltmètre, branché aux bornes de la photorésistance, indique $U_{\text{LDR}} = 2{,}8$ V.

Un microcontrôleur calcule la résistance de la photorésistance et allume la veilleuse quand l'éclairement est trop faible.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Les appareils de mesure",
            "partie": _MES,
            "enonce": r"Comment l'ampèremètre et le voltmètre sont-ils branchés dans le circuit ?",
            "choix": [
                "l'ampèremètre en série, le voltmètre en dérivation aux bornes de la photorésistance",
                "l'ampèremètre en dérivation, le voltmètre en série avec la photorésistance",
                "les deux appareils en série",
                "les deux appareils en dérivation",
            ],
            "bonne": 0,
            "explication": r"""1. **L'ampèremètre** : il mesure le courant qui le traverse ; on ouvre le circuit pour l'insérer : il est en série (figure).
2. **Le voltmètre** : ses deux bornes sont reliées aux deux bornes de la photorésistance : il est en dérivation.
3. **Vérifier** : un ampèremètre en dérivation créerait un court-circuit, et un voltmètre en série empêcherait presque tout courant de passer.

::: resultat
L'ampèremètre est en série, le voltmètre en dérivation aux bornes de la photorésistance.
:::

::: attention Erreur fréquente
Inverser les deux branchements : l'ampèremètre, de résistance presque nulle, se met toujours en série ; le voltmètre toujours en dérivation.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Convertir l'intensité",
            "partie": _MES,
            "enonce": r"L'intensité mesurée, $0{,}10$ mA, vaut $1{,}0 \times 10^{-4}$ A.",
            "reponse": True,
            "explication": r"""1. **La conversion** : $1$ mA $= 10^{-3}$ A (figure).
2. **Calculer** : $0{,}10$ mA $= 0{,}10 \times 10^{-3}$ A $= 1{,}0 \times 10^{-4}$ A, soit $0{,}000\,10$ A.
3. **Conclure** : l'affirmation est vraie ; c'est cette valeur en ampères qu'il faudra utiliser dans la loi d'Ohm.

::: resultat
Vrai : $0{,}10$ mA $= 1{,}0 \times 10^{-4}$ A.
:::

::: attention Erreur fréquente
Multiplier par $1\,000$ au lieu de diviser : passer des milliampères aux ampères donne un nombre plus petit.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La tension aux bornes de R",
            "partie": _LOIS,
            "enonce": r"À l'aide de la loi des mailles, calculer la tension $U_R$ aux bornes du conducteur ohmique, en volts.",
            "nature": "nombre",
            "reponses": ["2,2"],
            "acceptees": ["2,2", "2,20"],
            "refusees": ["7,8", "2,8", "5"],
            "tolerance": 0.02,
            "unite": "V",
            "placeholder": "U_R",
            "explication": r"""1. **La maille** : on la parcourt dans le sens du courant ; $U_G$ est comptée positivement, $U_R$ et $U_{\text{LDR}}$, flèches en sens contraire, négativement (figure).
2. **La loi des mailles** : $U_G - U_R - U_{\text{LDR}} = 0$, donc $U_R = U_G - U_{\text{LDR}}$.
3. **Calculer** : $U_R = 5{,}0 - 2{,}8 = 2{,}2$ V.

::: resultat
$U_R = 2{,}2$ V.
:::

::: attention Erreur fréquente
Additionner les deux tensions ($5{,}0 + 2{,}8 = 7{,}8$ V) : dans un circuit en série, la tension du générateur se partage entre les récepteurs.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Le courant dans la photorésistance",
            "partie": _LOIS,
            "enonce": r"Quelle est l'intensité du courant qui traverse la photorésistance ?",
            "choix": [
                r"$0{,}10$ mA, la même intensité que dans $R$ et dans l'ampèremètre",
                r"$0{,}05$ mA, car le courant se partage entre $R$ et la photorésistance",
                r"$0{,}20$ mA, car le courant s'ajoute d'un dipôle à l'autre",
                r"$0$ mA, car la photorésistance arrête le courant dans le noir",
            ],
            "bonne": 0,
            "explication": r"""1. **Le circuit** : générateur, ampèremètre, $R$ et photorésistance sont branchés en série ; le voltmètre, en dérivation, n'est traversé par presque aucun courant (figure).
2. **La loi des nœuds** : aux bornes du voltmètre, le courant ne se partage donc pas ; il ne s'ajoute pas non plus : la même intensité traverse tous les dipôles en série.
3. **Conclure** : la photorésistance est traversée par $0{,}10$ mA, l'intensité lue sur l'ampèremètre.

::: resultat
$0{,}10$ mA, la même intensité que dans $R$ et dans l'ampèremètre.
:::

::: attention Erreur fréquente
Croire que le courant « s'use » ou se partage le long d'un circuit en série : il ne se partage qu'à un nœud, entre des branches où il circule vraiment.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "La chaîne de la veilleuse",
            "partie": _CAPT,
            "enonce": r"La nuit tombe. Ranger dans l'ordre ce qui se passe jusqu'à l'allumage de la veilleuse.",
            "etapes": [
                "l'éclairement de la chambre diminue",
                "la résistance de la photorésistance augmente",
                r"la tension $U_{\text{LDR}}$ mesurée à ses bornes augmente",
                "le programme calcule la résistance et la compare au seuil",
                "le microcontrôleur allume la veilleuse",
            ],
            "explication": r"""1. **La grandeur physique** : l'éclairement diminue ; la photorésistance, capteur résistif, voit sa résistance augmenter (figure).
2. **Le signal électrique** : le courant diminue, donc $U_R = R \times I$ aussi, et $U_{\text{LDR}} = U_G - U_R$ augmente.
3. **Le traitement** : le microcontrôleur mesure ce signal, le programme calcule la résistance, la compare au seuil, puis commande la veilleuse.

::: resultat
Éclairement en baisse → résistance en hausse → tension $U_{\text{LDR}}$ en hausse → comparaison au seuil → veilleuse allumée.
:::

::: attention Erreur fréquente
Placer le programme avant le capteur : le microcontrôleur ne fait que traiter le signal électrique fourni par le capteur.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Loi d'Ohm et résistance de la photorésistance",
            "partie": _CARAC,
            "enonce": r"On s'intéresse à la caractéristique des deux dipôles. Cocher les affirmations vraies.",
            "choix": [
                r"La caractéristique du conducteur ohmique est une droite qui passe par l'origine.",
                r"Avec $R$ en ohms et $I$ en milliampères, la loi d'Ohm $U = R \times I$ donne directement $U_R$ en volts.",
                r"Ce soir-là, le rapport $\dfrac{U}{I}$ de la photorésistance vaut $28$ k$\Omega$.",
                "Plus le courant est grand, plus la résistance du conducteur ohmique est grande.",
                r"Pour $I = 0{,}08$ mA, la tension aux bornes du conducteur ohmique vaudrait $1{,}76$ V.",
            ],
            "bonnes": [0, 2, 4],
            "explication": r"""1. **La loi d'Ohm** : $U = R \times I$, une droite qui passe par l'origine (vrai), de pente $R$ fixe, qui ne dépend pas du courant (faux) (figure).
2. **Les unités** : avec $R$ en ohms, l'intensité doit être en ampères (faux) : $U_R = 22\,000 \times 1{,}0 \times 10^{-4} = 2{,}2$ V, en accord avec la loi des mailles ; pour $0{,}08$ mA, $U_R = 22\,000 \times 8 \times 10^{-5} = 1{,}76$ V (vrai).
3. **La photorésistance** : $\dfrac{U_{\text{LDR}}}{I} = \dfrac{2{,}8}{1{,}0 \times 10^{-4}} = 28\,000\ \Omega = 28$ k$\Omega$ (vrai).

::: resultat
Vraies : la caractéristique du conducteur ohmique est une droite qui passe par l'origine ; la photorésistance a une résistance de $28$ k$\Omega$ ; pour $0{,}08$ mA, $U_R = 1{,}76$ V.
:::

::: attention Erreur fréquente
Laisser l'intensité en milliampères dans $U = R \times I$ avec $R$ en ohms : le résultat est mille fois trop grand.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "La courbe d'étalonnage",
            "partie": _CAPT,
            "enonce": r"La figure donne la courbe d'étalonnage de la photorésistance : sa résistance $R$ en fonction de l'éclairement $E$, en lux. Cocher les affirmations vraies.",
            "figure": "x7_enonce",
            "choix": [
                r"Ce soir-là, avec $28$ k$\Omega$, l'éclairement de la chambre vaut environ $8$ lux.",
                "Quand l'éclairement augmente, la résistance de la photorésistance diminue.",
                r"Pour un éclairement de $10$ lux, la résistance vaut environ $24$ k$\Omega$.",
                "La photorésistance fournit directement l'éclairement en lux.",
                "Ce capteur est plus sensible aux forts éclairements qu'aux faibles.",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Lire la courbe** : on place $28$ k$\Omega$ sur l'axe vertical, on rejoint la courbe, puis on descend : $E \approx 8$ lux (vrai) ; à $10$ lux, on lit $R \approx 24$ k$\Omega$ (vrai) (figure).
2. **Le sens de variation** : la courbe descend : plus il y a de lumière, plus la résistance est faible (vrai). Le capteur fournit une résistance, pas des lux : c'est la courbe qui permet de remonter à l'éclairement (faux).
3. **La sensibilité** : de $4$ à $8$ lux, $R$ chute d'environ $17$ k$\Omega$ ; de $40$ à $50$ lux, d'à peine $1{,}3$ k$\Omega$ : le capteur est plus sensible aux faibles éclairements (faux).

::: resultat
Vraies : avec $28$ k$\Omega$, l'éclairement vaut environ $8$ lux ; la résistance diminue quand l'éclairement augmente ; à $10$ lux, $R \approx 24$ k$\Omega$.
:::

::: attention Erreur fréquente
Lire la courbe dans le mauvais sens : on part de la résistance mesurée sur l'axe vertical, et l'on obtient l'éclairement sur l'axe horizontal.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le programme du microcontrôleur",
            "partie": _CAPT,
            "enonce": r"""Le microcontrôleur exécute le programme suivant.

```python
U = 2.8    # tension (V)
I = 0.10   # intensité (mA)
R = U / I  # résistance (kΩ)
if R > 24:
    print("veilleuse allumée")
else:
    print("veilleuse éteinte")
```

Cocher les affirmations vraies.""",
            "choix": [
                "Le programme calcule la résistance de la photorésistance, en kilohms.",
                "Ce soir-là, il affiche « veilleuse allumée ».",
                "Si l'on allume la lumière de la chambre, la résistance diminue et le programme affiche « veilleuse éteinte ».",
                "Le programme mesure directement l'éclairement de la chambre.",
                "Avec U = 2.0 et I = 0.12, la veilleuse s'allumerait.",
            ],
            "bonnes": [0, 1, 2],
            "explication": r"""1. **Le calcul** : `R = U / I`, une tension en volts divisée par une intensité en milliampères, donne la résistance en kilohms : $\dfrac{2{,}8}{0{,}10} = 28$ k$\Omega$ (vrai) (figure).
2. **La décision** : $28 > 24$, le programme affiche « veilleuse allumée » (vrai) ; si la lumière s'allume, la résistance passe sous $24$ k$\Omega$ et la veilleuse s'éteint (vrai).
3. **Les autres cas** : avec `U = 2.0` et `I = 0.12`, $R \approx 16{,}7$ k$\Omega < 24$ : la veilleuse reste éteinte (faux) ; le programme ne connaît que $U$ et $I$, l'éclairement est lu sur la courbe d'étalonnage (faux).

::: resultat
Vraies : le programme calcule la résistance en kilohms ; ce soir-là, il affiche « veilleuse allumée » ; si la lumière s'allume, il affiche « veilleuse éteinte ».
:::

::: attention Erreur fréquente
Inverser le sens du test : une grande résistance correspond à une chambre sombre ; c'est quand $R$ dépasse le seuil qu'il faut allumer.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
