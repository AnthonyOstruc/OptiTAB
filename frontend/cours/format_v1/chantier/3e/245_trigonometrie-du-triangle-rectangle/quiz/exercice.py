# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Trigonométrie du triangle rectangle » (3e, notion 245).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
La rampe de la médiathèque : triangle RHS rectangle en H, SH = 0,54 m, alpha = angle SRH.
Projet 1 : alpha = 4°, RS = 0,54 / sin 4° ≈ 7,74 m (RH ≈ 7,72 m) ; projet 2 : RS = 9 m, sin alpha = 0,06,
alpha ≈ 3,4°, pente = tan alpha ≈ 6 % ; pente de 5 % : alpha = tan^-1(0,05) ≈ 2,9°, RH = 10,8 m,
RS = 10,8 / cos alpha ≈ 10,81 m, l'autre angle ≈ 87,1°.
Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Vocabulaire du triangle rectangle",
    "Cosinus, sinus et tangente d'un angle aigu",
    "Calculer une longueur",
    "Calculer un angle",
    "Problèmes concrets",
]
_VOC, _RAP, _LON, _ANG, _PB = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la rampe de la médiathèque",
    "intro": "Une épreuve en 8 questions : côtés d'un angle, rapports trigonométriques, longueur et angle d'une rampe, pente en pourcentage.",
    "duree": 25,
    "parties": [_VOC, _RAP, _LON, _ANG, _PB],
    "contexte": r"""L'entrée d'une médiathèque est $0{,}54$ m plus haut que le trottoir. On construit une rampe rectiligne $[RS]$ (figure, pas à l'échelle) : $R$ est le pied de la rampe, sur le trottoir, $S$ le haut de la rampe et $H$ le point du trottoir à la verticale de $S$.

Le triangle $RHS$ est rectangle en $H$, avec $SH = 0{,}54$ m. On note $\alpha$ l'angle $\widehat{SRH}$ que fait la rampe avec le trottoir.""",
    "contexte_figure": "x_rampe",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le côté adjacent à l'angle",
            "partie": _VOC,
            "enonce": r"Pour l'angle $\alpha$, quel est le côté adjacent ?",
            "choix": [r"$[RH]$", r"$[SH]$", r"$[RS]$", r"Il n'y en a pas."],
            "bonne": 0,
            "explication": r"""1. **L'hypoténuse** : le triangle est rectangle en $H$ ; le côté opposé à l'angle droit, $[RS]$, est l'hypoténuse (figure).
2. **Le côté adjacent** : c'est le côté de l'angle droit qui touche le sommet $R$ de l'angle $\alpha$ : $[RH]$.
3. **Le côté opposé** : $[SH]$ ne passe pas par $R$, il est en face de $\alpha$.

::: resultat
Pour l'angle $\alpha$, le côté adjacent est $[RH]$.
:::

::: attention Erreur fréquente
Choisir l'hypoténuse $[RS]$ parce qu'elle touche aussi $R$ : le côté adjacent est forcément un côté de l'angle droit.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le sinus de l'angle",
            "partie": _RAP,
            "enonce": r"Affirmation : « $\sin \alpha = \dfrac{RH}{RS}$ ».",
            "reponse": False,
            "explication": r"""1. **Le sinus** : $\sin \alpha = \dfrac{\text{côté opposé}}{\text{hypoténuse}}$ (SOH) (figure).
2. **Les côtés** : pour $\alpha$, le côté opposé est $[SH]$ et l'hypoténuse $[RS]$ ; donc $\sin \alpha = \dfrac{SH}{RS}$.
3. **Conclure** : $\dfrac{RH}{RS}$ est le quotient du côté adjacent par l'hypoténuse : c'est $\cos \alpha$ ; l'affirmation est fausse.

::: resultat
Faux : $\sin \alpha = \dfrac{SH}{RS}$ ; $\dfrac{RH}{RS}$ est $\cos \alpha$.
:::

::: attention Erreur fréquente
Échanger cosinus et sinus : CAH, le cosinus utilise le côté **adjacent** ; SOH, le sinus utilise le côté **opposé**.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La longueur du premier projet",
            "partie": _LON,
            "enonce": r"Un premier projet prévoit $\alpha = 4^\circ$. Calculer la longueur $RS$ de la rampe, au centimètre près.",
            "nature": "nombre",
            "reponses": ["7,74"],
            "acceptees": ["7,74"],
            "refusees": ["7,72", "0,04", "0,54"],
            "unite": "m",
            "placeholder": "au centimètre",
            "explication": r"""1. **Choisir le rapport** : on connaît le côté opposé $SH$ et on cherche l'hypoténuse $RS$ : on utilise le sinus (figure).
2. **Écrire l'égalité** : $\sin 4^\circ = \dfrac{SH}{RS} = \dfrac{0{,}54}{RS}$, donc $RS \times \sin 4^\circ = 0{,}54$.
3. **Isoler $RS$** : la longueur cherchée est au dénominateur, on divise : $RS = \dfrac{0{,}54}{\sin 4^\circ} \approx 7{,}741$, soit $7{,}74$ m.

::: resultat
$RS \approx 7{,}74$ m.
:::

::: attention Erreur fréquente
Multiplier ($0{,}54 \times \sin 4^\circ \approx 0{,}04$ m) alors que la longueur cherchée est au dénominateur ; ou utiliser la tangente, qui donne $RH \approx 7{,}72$ m et non $RS$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "L'angle du second projet",
            "partie": _ANG,
            "enonce": r"Un second projet prévoit une rampe de longueur $RS = 9$ m. Ranger dans l'ordre les étapes du calcul de l'angle $\alpha$.",
            "etapes": [
                r"On connaît le côté opposé $SH$ et l'hypoténuse $RS$ : on utilise le sinus.",
                r"$\sin \alpha = \dfrac{SH}{RS} = \dfrac{0{,}54}{9} = 0{,}06$.",
                r"Avec la touche $\sin^{-1}$ : $\alpha = \sin^{-1}(0{,}06) \approx 3{,}4^\circ$.",
                r"Contrôle : $3{,}4^\circ < 4^\circ$, la rampe plus longue est moins raide.",
            ],
            "explication": r"""1. **Choisir le rapport** : les deux côtés connus sont le côté opposé $SH$ et l'hypoténuse $RS$ : sinus (figure).
2. **Calculer le rapport** : $\sin \alpha = \dfrac{0{,}54}{9} = 0{,}06$.
3. **Retrouver l'angle** : calculatrice en mode degrés, $\alpha = \sin^{-1}(0{,}06) \approx 3{,}4^\circ$ ; c'est moins que $4^\circ$, ce qui est logique pour une rampe plus longue.

::: resultat
$\alpha \approx 3{,}4^\circ$.
:::

::: attention Erreur fréquente
Écrire $\alpha = 0{,}06^\circ$ : $0{,}06$ est la valeur du sinus ; l'angle s'obtient avec la touche $\sin^{-1}$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La pente du second projet",
            "partie": _PB,
            "enonce": r"La pente d'une rampe, en pourcentage, est $100 \times \tan \alpha$. Pour le second projet ($RS = 9$ m), la pente vaut environ :",
            "choix": [r"$6\ \%$", r"$3{,}4\ \%$", r"$0{,}06\ \%$", r"$60\ \%$"],
            "bonne": 0,
            "explication": r"""1. **La tangente** : avec la valeur de la calculatrice $\alpha \approx 3{,}44^\circ$, $\tan \alpha \approx 0{,}0601$ (figure).
2. **Le pourcentage** : $100 \times 0{,}0601 \approx 6\ \%$ : on monte d'environ $6$ cm pour $1$ m parcouru à l'horizontale.
3. **Un contrôle** : $RH = \sqrt{9^2 - 0{,}54^2} \approx 8{,}98$ m et $\dfrac{0{,}54}{8{,}98} \approx 0{,}06$.

::: resultat
La pente du second projet vaut environ $6\ \%$.
:::

::: attention Erreur fréquente
Confondre l'angle ($3{,}4^\circ$) et la pente ($6\ \%$) : la pente est $100 \times \tan \alpha$, pas la mesure de l'angle.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Une rampe conforme",
            "partie": _PB,
            "enonce": r"On admet qu'une rampe est conforme si sa pente est d'au plus $5\ \%$. Cocher les affirmations vraies.",
            "choix": [
                r"Le second projet n'est pas conforme.",
                r"Une pente de $5\ \%$ correspond à un angle d'environ $2{,}9^\circ$.",
                r"Une pente de $5\ \%$ correspond à un angle de $5^\circ$.",
                r"Pour monter de $0{,}54$ m avec une pente de $5\ \%$, il faut $RH = 10{,}8$ m.",
                r"Doubler la longueur d'une rampe double sa pente.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Le second projet** : sa pente vaut environ $6\ \%$, plus que $5\ \%$ : il n'est pas conforme (vrai) (figure).
2. **Pente de $5\ \%$** : $\tan \alpha = 0{,}05$, donc $\alpha = \tan^{-1}(0{,}05) \approx 2{,}9^\circ$ (vrai, et non $5^\circ$) ; $\dfrac{0{,}54}{RH} = 0{,}05$ donne $RH = \dfrac{0{,}54}{0{,}05} = 10{,}8$ m (vrai).
3. **Longueur et pente** : pour la même hauteur, une rampe plus longue est **moins** raide ; doubler la longueur divise la pente par environ $2$ (faux).

::: resultat
Vraies : le second projet n'est pas conforme ; une pente de $5\ \%$ correspond à environ $2{,}9^\circ$ ; il faut $RH = 10{,}8$ m.
:::

::: attention Erreur fréquente
Lire une pente de $5\ \%$ comme un angle de $5^\circ$ : la pente est la tangente de l'angle (multipliée par $100$).
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La longueur de la rampe conforme",
            "partie": _LON,
            "enonce": r"On retient une pente de $5\ \%$ : $RH = 10{,}8$ m et $\alpha = \tan^{-1}(0{,}05)$. Calculer la longueur $RS$ de la rampe, au centimètre près.",
            "nature": "nombre",
            "reponses": ["10,81"],
            "acceptees": ["10,81"],
            "refusees": ["10,79", "11,34", "10,8"],
            "unite": "m",
            "placeholder": "au centimètre",
            "explication": r"""1. **Choisir le rapport** : on connaît le côté adjacent $RH$ et on cherche l'hypoténuse $RS$ : cosinus (figure).
2. **Écrire et isoler** : $\cos \alpha = \dfrac{10{,}8}{RS}$, donc $RS = \dfrac{10{,}8}{\cos \alpha}$, avec la valeur de $\alpha$ gardée dans la calculatrice.
3. **Calculer** : $RS \approx 10{,}813$, soit $10{,}81$ m ; contrôle avec le théorème de Pythagore : $\sqrt{10{,}8^2 + 0{,}54^2} \approx 10{,}81$.

::: resultat
$RS \approx 10{,}81$ m.
:::

::: attention Erreur fréquente
Multiplier par le cosinus ($10{,}8 \times \cos \alpha \approx 10{,}79$ m) : l'hypoténuse doit être plus longue que $RH = 10{,}8$ m.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Les rapports de la rampe conforme",
            "partie": _RAP,
            "enonce": r"Pour la rampe conforme ($RH = 10{,}8$ m, $SH = 0{,}54$ m, $RS \approx 10{,}81$ m), cocher les affirmations vraies.",
            "choix": [
                r"$\tan \alpha = 0{,}05$.",
                r"$\cos \alpha$ est très proche de $1$.",
                r"$\sin \alpha$ est plus grand que $\tan \alpha$.",
                r"L'angle $\widehat{RSH}$ mesure environ $87{,}1^\circ$.",
                r"$\sin \alpha = \dfrac{0{,}54}{10{,}8}$.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Les rapports** : $\tan \alpha = \dfrac{SH}{RH} = \dfrac{0{,}54}{10{,}8} = 0{,}05$ (vrai) ; $\cos \alpha = \dfrac{10{,}8}{RS} \approx 0{,}999$, très proche de $1$ (vrai) (figure).
2. **Sinus et tangente** : $\sin \alpha = \dfrac{0{,}54}{RS}$ a le même numérateur que $\tan \alpha$ mais un dénominateur plus grand ($RS > RH$) : il est plus petit (faux) ; $\dfrac{0{,}54}{10{,}8}$ est la tangente, pas le sinus (faux).
3. **L'autre angle aigu** : les deux angles aigus sont complémentaires : $\widehat{RSH} = 90^\circ - \alpha \approx 90^\circ - 2{,}86^\circ \approx 87{,}1^\circ$ (vrai).

::: resultat
Vraies : $\tan \alpha = 0{,}05$ ; $\cos \alpha$ est très proche de $1$ ; l'angle $\widehat{RSH}$ mesure environ $87{,}1^\circ$.
:::

::: attention Erreur fréquente
Diviser par le mauvais côté : le sinus utilise l'hypoténuse $RS$, la tangente le côté adjacent $RH$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
