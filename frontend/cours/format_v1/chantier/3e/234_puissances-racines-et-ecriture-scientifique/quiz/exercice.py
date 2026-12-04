# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Puissances, racines et écriture scientifique » (3e, notion 234).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Une centrale solaire : terrain carré de 168 100 m² (côté 410 m) ; 2^7 rangées de 2^7 panneaux (2^14 = 16 384) ;
panneaux carrés de 3,24 m² (côté 1,8 m) et de 650 W ; puissance totale 1,06496 × 10^7 W ≈ 10,6 MW ;
1 300 Wh par watt et par an : 1,384448 × 10^10 Wh ≈ 14 GWh ; cellules de 160 µm (pile de 2 500 : 0,4 m) ;
local technique carré de 55 m² (côté √55 ≈ 7,42 m). Ordre de grandeur réaliste : 33 % du terrain couvert,
128 rangées espacées de 3 m dans 410 m, 200 W/m². Vérifications : verif_quiz.py.
"""
PARTIES = [
    "Puissances d’un nombre",
    "Puissances de 10 et ordres de grandeur",
    "Notation scientifique",
    "Racine carrée",
]
_PUI, _DIX, _SCI, _RAC = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : une centrale solaire",
    "intro": "Une épreuve en 8 questions : produit de puissances, racines carrées, préfixes, notation scientifique, énergie produite et équation x² = a.",
    "duree": 25,
    "parties": [_PUI, _DIX, _SCI, _RAC],
    "contexte": r"""Une centrale solaire occupe un terrain carré de $168\,100$ m². Ses panneaux sont rangés en $2^7$ rangées de $2^7$ panneaux.

Chaque panneau est un carré de $3{,}24$ m² et a une puissance de $650$ W ($1$ MW $= 10^6$ W, $1$ GW $= 10^9$ W).""",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le nombre de panneaux",
            "partie": _PUI,
            "enonce": r"Combien la centrale compte-t-elle de panneaux ?",
            "choix": [
                r"$2^{14}$, soit $16\,384$ panneaux",
                r"$2^{49}$ panneaux",
                r"$4^{14}$ panneaux",
                r"$2^8$, soit $256$ panneaux",
            ],
            "bonne": 0,
            "explication": r"""1. **Un produit** : $2^7$ rangées de $2^7$ panneaux, cela fait $2^7 \times 2^7$ panneaux (figure).
2. **Additionner les exposants** : $7 + 7 = 14$ facteurs égaux à $2$, donc $2^7 \times 2^7 = 2^{14}$.
3. **Calculer** : $2^{14} = 128 \times 128 = 16\,384$ panneaux ; $2^8 = 256$ serait la somme $2^7 + 2^7$.

::: resultat
La centrale compte $2^{14} = 16\,384$ panneaux.
:::

::: attention Erreur fréquente
Multiplier les exposants ($2^{49}$) ou les bases ($4^{14}$) : pour un produit de puissances d'un même nombre, on garde la base et on additionne les exposants.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Le côté du terrain",
            "partie": _RAC,
            "enonce": r"Le terrain carré a un côté de $410$ m.",
            "reponse": True,
            "explication": r"""1. **Le côté d'un carré** : un carré d'aire $A$ a pour côté $\sqrt{A}$ (figure).
2. **Calculer** : $\sqrt{168\,100} = 410$, car $410^2 = 168\,100$ et $410 \ge 0$.
3. **Conclure** : le côté mesure bien $410$ m ; l'affirmation est vraie.

::: resultat
Vrai : le côté du terrain mesure $\sqrt{168\,100} = 410$ m.
:::

::: attention Erreur fréquente
Diviser l'aire par $2$ ou par $4$ : le côté d'un carré est la racine carrée de son aire.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Le côté d'un panneau",
            "partie": _RAC,
            "enonce": r"Quelle est la longueur du côté d'un panneau, en mètres ?",
            "nature": "nombre",
            "reponses": ["1,8"],
            "acceptees": ["1,8", "1,80"],
            "refusees": ["1,62", "10,4976", "0,18"],
            "tolerance": 0.005,
            "unite": "m",
            "placeholder": "côté du panneau",
            "explication": r"""1. **Le côté d'un carré** : le côté d'un panneau d'aire $3{,}24$ m² vaut $\sqrt{3{,}24}$ m (figure).
2. **Chercher le carré** : $18^2 = 324$, donc $1{,}8^2 = 3{,}24$.
3. **Conclure** : $\sqrt{3{,}24} = 1{,}8$ m, car $1{,}8 \ge 0$.

::: resultat
Le côté d'un panneau mesure $1{,}8$ m.
:::

::: attention Erreur fréquente
Diviser par $2$ ($1{,}62$ m) ou mal placer la virgule ($0{,}18$ m, dont le carré vaut $0{,}0324$) : on contrôle toujours en élevant au carré.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La puissance en mégawatts",
            "partie": _DIX,
            "enonce": r"La puissance totale vaut $16\,384 \times 650 = 10\,649\,600$ W. Quelle est cette puissance en mégawatts, arrondie au dixième ?",
            "choix": [
                r"$10{,}6$ MW",
                r"$10\,649{,}6$ MW",
                r"$1{,}1$ MW",
                r"$0{,}0106$ MW",
            ],
            "bonne": 0,
            "explication": r"""1. **Le préfixe** : méga signifie $10^6$, donc $1$ MW $= 1\,000\,000$ W (figure).
2. **Convertir** : $10\,649\,600 \div 10^6 = 10{,}6496$ ; la virgule recule de $6$ rangs.
3. **Arrondir** : au dixième, $10{,}6496 \approx 10{,}6$ MW.

::: resultat
La puissance totale vaut environ $10{,}6$ MW.
:::

::: attention Erreur fréquente
Diviser par $10^3$ au lieu de $10^6$ ($10\,649{,}6$ MW) : c'est la conversion en kilowatts.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "La puissance en notation scientifique",
            "partie": _SCI,
            "enonce": r"Ranger dans l'ordre les étapes du calcul de la puissance totale $16\,384 \times 650$ W en notation scientifique.",
            "etapes": [
                r"$16\,384 \times 650 = (1{,}6384 \times 10^4) \times (6{,}5 \times 10^2)$",
                r"$= (1{,}6384 \times 6{,}5) \times 10^{4 + 2}$",
                r"$= 10{,}6496 \times 10^6$",
                r"$= 1{,}06496 \times 10^1 \times 10^6$",
                r"$= 1{,}06496 \times 10^7$ W",
            ],
            "explication": r"""1. **Écrire chaque facteur** sous la forme $a \times 10^n$, puis regrouper les nombres d'un côté et les puissances de $10$ de l'autre (figure).
2. **Calculer** : $1{,}6384 \times 6{,}5 = 10{,}6496$ et $10^4 \times 10^2 = 10^6$.
3. **Normaliser** : $10{,}6496 \ge 10$, donc $10{,}6496 = 1{,}06496 \times 10^1$ et le résultat est $1{,}06496 \times 10^7$ W.

::: resultat
Écritures $a \times 10^n$ → regroupement → produits → normalisation → $1{,}06496 \times 10^7$ W.
:::

::: attention Erreur fréquente
S'arrêter à $10{,}6496 \times 10^6$ : c'est juste, mais ce n'est pas une notation scientifique, car $10{,}6496 \ge 10$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "L'énergie produite en un an",
            "partie": _SCI,
            "enonce": r"En un an, chaque watt de puissance de la centrale produit environ $1{,}3 \times 10^3$ Wh. Cocher les affirmations vraies.",
            "choix": [
                r"Le calcul s'écrit $(1{,}06496 \times 1{,}3) \times 10^{7 + 3}$ Wh.",
                r"L'énergie produite vaut environ $1{,}4 \times 10^{10}$ Wh.",
                r"L'énergie produite vaut environ $1{,}4 \times 10^{21}$ Wh.",
                r"L'énergie produite vaut environ $14$ GWh.",
                r"L'énergie produite vaut environ $14$ MWh.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Regrouper** : $(1{,}06496 \times 10^7) \times (1{,}3 \times 10^3) = (1{,}06496 \times 1{,}3) \times 10^{7 + 3}$ (vrai) (figure).
2. **Calculer** : $1{,}06496 \times 1{,}3 = 1{,}384\,448$, donc environ $1{,}4 \times 10^{10}$ Wh (vrai) ; $10^{21}$ vient d'exposants multipliés (faux).
3. **Le préfixe** : $1{,}4 \times 10^{10} = 14 \times 10^9$ Wh $= 14$ GWh (vrai) ; $14$ MWh serait mille fois moins (faux).

::: resultat
Vraies : le calcul s'écrit $(1{,}06496 \times 1{,}3) \times 10^{7 + 3}$ ; l'énergie vaut environ $1{,}4 \times 10^{10}$ Wh ; soit environ $14$ GWh.
:::

::: attention Erreur fréquente
Multiplier les exposants : $10^7 \times 10^3 = 10^{7 + 3} = 10^{10}$, et non $10^{21}$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "L'épaisseur d'une cellule",
            "partie": _DIX,
            "enonce": r"Les panneaux sont faits de cellules de silicium de $160$ µm d'épaisseur ($1$ µm $= 10^{-6}$ m). Cocher les affirmations vraies.",
            "choix": [
                r"$160$ µm $= 1{,}6 \times 10^{-4}$ m",
                r"$160$ µm $= 1{,}6 \times 10^{-8}$ m",
                r"$160$ µm $= 0{,}16$ mm",
                r"Une pile de $2\,500$ cellules mesure $0{,}4$ m de haut.",
                r"Une pile de $2\,500$ cellules mesure $4$ m de haut.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Convertir en mètres** : $160$ µm $= 160 \times 10^{-6}$ m $= 1{,}6 \times 10^2 \times 10^{-6}$ m $= 1{,}6 \times 10^{-4}$ m (vrai) ; $10^{-8}$ vient de $2 + 6$ au lieu de $2 - 6$ (faux) (figure).
2. **En millimètres** : $1$ mm $= 1\,000$ µm, donc $160$ µm $= 0{,}16$ mm (vrai).
3. **La pile** : $2\,500 \times 1{,}6 \times 10^{-4} = 4\,000 \times 10^{-4} = 0{,}4$ m (vrai) ; $4$ m est dix fois trop (faux).

::: resultat
Vraies : $160$ µm $= 1{,}6 \times 10^{-4}$ m ; $160$ µm $= 0{,}16$ mm ; une pile de $2\,500$ cellules mesure $0{,}4$ m.
:::

::: attention Erreur fréquente
Se tromper de signe dans les exposants : $10^2 \times 10^{-6} = 10^{2 + (-6)} = 10^{-4}$.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Le local technique",
            "partie": _RAC,
            "enonce": r"Le local technique de la centrale est un carré d'aire $55$ m². Cocher les affirmations vraies.",
            "choix": [
                r"Le côté du local mesure $\sqrt{55}$ m.",
                r"$7 \lt \sqrt{55} \lt 8$",
                r"Le côté du local mesure $27{,}5$ m.",
                r"L'équation $x^2 = 55$ a deux solutions, $\sqrt{55}$ et $-\sqrt{55}$.",
                r"Le côté du local peut mesurer $-\sqrt{55}$ m.",
            ],
            "bonnes": [0, 1, 3],
            "explication": r"""1. **Le côté** : un carré d'aire $55$ m² a pour côté $\sqrt{55}$ m (vrai) ; $27{,}5$ m est la moitié de l'aire (faux) (figure).
2. **Encadrer** : $49 \lt 55 \lt 64$, donc $7 \lt \sqrt{55} \lt 8$ (vrai) ; $\sqrt{55} \approx 7{,}42$.
3. **L'équation** : $x^2 = 55$ a deux solutions, $\sqrt{55}$ et $-\sqrt{55}$ (vrai) ; mais une longueur est positive, le côté ne peut pas valoir $-\sqrt{55}$ (faux).

::: resultat
Vraies : le côté mesure $\sqrt{55}$ m ; $7 \lt \sqrt{55} \lt 8$ ; $x^2 = 55$ a deux solutions, $\sqrt{55}$ et $-\sqrt{55}$.
:::

::: attention Erreur fréquente
Garder la solution négative pour une longueur : on ne retient que $\sqrt{55}$.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
