# -*- coding: utf-8 -*-
"""Quiz du chapitre « Électrolyse et stockage de l'énergie » (physique-chimie Terminale, notion 441).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (électrolyseurs, électrolyse de l'eau, accumulateur, chaîne de rendements).
Vérifications : verif_quiz.py. Parties = sections du cours (cours_442.txt) ; autres données que le cours et les exercices.
"""

_CHAPITRE = {
    "notion": 441,
    "titre": "Électrolyse et stockage de l'énergie",
    "parties": [
        "Transformations spontanées et forcées",
        "L'électrolyseur",
        "Quantités de matière et quantité d'électricité",
        "L'électrolyse de l'eau",
        "Stocker et convertir l'énergie chimique",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : forcée, électrolyseur
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Transformation forcée",
        "partie": "Transformations spontanées et forcées",
        "enonce": r"Une électrolyse est une transformation :",
        "choix": [
            r"forcée par un générateur : $Q_\mathrm{r}$ s'éloigne de $K$",
            r"spontanée : $Q_\mathrm{r}$ se rapproche de $K$",
            r"qui produit de l'énergie électrique",
            r"qui ne nécessite aucun apport d'énergie",
        ],
        "bonne": 0,
        "explication": r"""Le générateur impose le sens inverse du sens spontané : l'énergie électrique reçue est convertie en énergie chimique, stockée dans les produits.

::: resultat
Une transformation forcée.
:::

::: attention Erreur fréquente
Confondre avec une pile, où la transformation est spontanée et fournit de l'énergie électrique.
:::""",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Anode d'un électrolyseur",
        "partie": "L'électrolyseur",
        "enonce": r"Dans un électrolyseur, l'anode est reliée à la borne $-$ du générateur.",
        "reponse": False,
        "explication": r"""L'anode est le siège de l'oxydation : la borne $+$ du générateur lui arrache des électrons. Elle est donc reliée à la borne $+$.

::: resultat
Faux.
:::""",
    },
    {
        "id": "a3",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Réaction à la cathode",
        "partie": "L'électrolyseur",
        "enonce": r"On électrolyse une solution de chlorure d'étain(II) entre deux électrodes de graphite (figure). Un dépôt gris apparaît sur l'électrode B, reliée à la borne $-$ ; un gaz à l'odeur piquante se dégage sur A. La réaction sur B est :",
        "figure": "a3_enonce",
        "choix": [
            r"$\ce{Sn^2+ + 2 e- -> Sn}$",
            r"$\ce{2 Cl- -> Cl2 + 2 e-}$",
            r"$\ce{Sn -> Sn^2+ + 2 e-}$",
            r"$\ce{Cl2 + 2 e- -> 2 Cl-}$",
        ],
        "bonne": 0,
        "explication": r"""B est reliée à la borne $-$ : c'est la cathode, siège d'une réduction. Le dépôt gris est de l'étain, formé par réduction des ions $\ce{Sn^2+}$. Sur A (anode), les ions chlorure sont oxydés en dichlore.

::: resultat
$\ce{Sn^2+ + 2 e- -> Sn}$.
:::

::: attention Erreur fréquente
Écrire une oxydation à la cathode : quel que soit le dispositif, la cathode est le siège de la **réduction**.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Pile ou électrolyseur",
        "partie": "L'électrolyseur",
        "enonce": r"Associer chaque élément à sa description.",
        "gauche": [r"Anode d'une pile", r"Anode d'un électrolyseur", r"Conversion d'énergie dans une pile", r"Conversion d'énergie dans un électrolyseur"],
        "droite": [r"pôle $-$", r"reliée à la borne $+$ du générateur", r"chimique $\to$ électrique", r"électrique $\to$ chimique"],
        "explication": r"""Dans les deux cas, l'anode est le siège de l'oxydation ; seul son signe change. La pile fournit de l'énergie électrique, l'électrolyseur en reçoit.

::: resultat
Pôle $-$ ; borne $+$ ; chimique vers électrique ; électrique vers chimique.
:::

::: attention Erreur fréquente
Raisonner sur les signes : il faut raisonner sur la réaction (oxydation ou réduction).
:::""",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Bilan d'une électrolyse",
        "partie": "Transformations spontanées et forcées",
        "enonce": r"Électrolyse du chlorure d'étain(II) de la question précédente. Cocher les affirmations **vraies**.",
        "choix": [
            r"L'équation de l'électrolyse est $\ce{Sn^2+ + 2 Cl- -> Sn + Cl2}$.",
            r"Les électrons traversent la solution, de la cathode vers l'anode.",
            r"Les anions $\ce{Cl-}$ migrent vers l'anode.",
            r"Le dichlore se reconnaît à son odeur piquante et décolore l'indigo.",
            r"Pendant l'électrolyse, $Q_\mathrm{r}$ se rapproche de $K$.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""- Somme des deux demi-équations ($2$ électrons de chaque côté).
- Faux : aucun électron ne traverse la solution ; ce sont les ions qui s'y déplacent.
- Les anions vont vers l'anode, les cations vers la cathode.
- Test du dichlore.
- Faux : la transformation est forcée, $Q_\mathrm{r}$ s'éloigne de $K$.

::: resultat
Vraies : l'équation, la migration des ions chlorure, et le test du dichlore.
:::""",
        "figure_corrige": "a3_corrige",
    },

    # ================================================================ quiz 2 : quantités d'électricité, électrolyse de l'eau
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Unité de la durée",
        "partie": "Quantités de matière et quantité d'électricité",
        "enonce": r"Dans la relation $n(\mathrm{e^-}) = \dfrac{I\,\Delta t}{F}$, la durée $\Delta t$ s'exprime en :",
        "choix": [r"secondes", r"minutes", r"heures", r"n'importe quelle unité"],
        "bonne": 0,
        "explication": r"""$I$ en ampères et $\Delta t$ en secondes donnent $Q = I\,\Delta t$ en coulombs, l'unité de $F = 96\,500\ \mathrm{C\cdot mol^{-1}}$.

::: resultat
En secondes.
:::

::: attention Erreur fréquente
Laisser $\Delta t$ en minutes : le résultat serait $60$ fois trop petit.
:::""",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Volumes de gaz",
        "partie": "L'électrolyse de l'eau",
        "enonce": r"Lors de l'électrolyse de l'eau, le volume de dihydrogène recueilli est le double de celui de dioxygène.",
        "reponse": True,
        "explication": r"""Pour $4$ électrons échangés : $2$ moles de $\ce{H2}$ ($\ce{2 H+ + 2 e- -> H2}$, deux fois) et $1$ mole de $\ce{O2}$ ($\ce{2 H2O -> O2 + 4 H+ + 4 e-}$).

::: resultat
Vrai.
:::""",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Masse déposée",
        "partie": "Quantités de matière et quantité d'électricité",
        "enonce": r"On chrome une pièce : $\ce{Cr^3+ + 3 e- -> Cr}$, avec $I = 2{,}0\ \mathrm{A}$ pendant $30\ \mathrm{min}$. Calculer la masse de chrome déposée, en grammes. Données : $M(\ce{Cr}) = 52{,}0\ \mathrm{g\cdot mol^{-1}}$ ; $F = 96\,500\ \mathrm{C\cdot mol^{-1}}$.",
        "nature": "nombre",
        "reponses": ["0.647"],
        "placeholder": "un nombre",
        "tolerance": 0.005,
        "acceptees": ["0,647", "0,65", "2*1800/96500/3*52"],
        "refusees": ["1,94", "0,97", "0,011", "0,0108"],
        "explication": r"""$Q = 2{,}0 \times 1\,800 = 3\,600\ \mathrm{C}$ ; $n(\mathrm{e^-}) = \dfrac{3\,600}{96\,500} \approx 3{,}73 \times 10^{-2}\ \mathrm{mol}$.

Trois électrons par atome de chrome : $n(\ce{Cr}) = \dfrac{n(\mathrm{e^-})}{3} \approx 1{,}24 \times 10^{-2}\ \mathrm{mol}$.

$$m = 1{,}24 \times 10^{-2} \times 52{,}0$$

::: resultat
$m \approx 0{,}65\ \mathrm{g}$.
:::

::: attention Erreur fréquente
Diviser par $2$ comme pour le cuivre ($0{,}97\ \mathrm{g}$) : ici chaque ion $\ce{Cr^3+}$ capte **trois** électrons.
:::""",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Durée d'une électrolyse",
        "partie": "L'électrolyse de l'eau",
        "enonce": r"On veut recueillir $0{,}50\ \mathrm{L}$ de dioxygène ($V_\mathrm{m} = 24\ \mathrm{L\cdot mol^{-1}}$) avec $I = 1{,}5\ \mathrm{A}$. Remettre dans l'ordre le calcul de la durée.",
        "etapes": [
            r"$n(\ce{O2}) = \dfrac{0{,}50}{24} \approx 2{,}1 \times 10^{-2}\ \mathrm{mol}$",
            r"$n(\mathrm{e^-}) = 4\,n(\ce{O2}) \approx 8{,}3 \times 10^{-2}\ \mathrm{mol}$",
            r"$\Delta t = \dfrac{n(\mathrm{e^-})\,F}{I} \approx 5{,}4 \times 10^{3}\ \mathrm{s}$",
            r"Conversion : environ $89\ \mathrm{min}$",
        ],
        "explication": r"""On passe du volume à la quantité de gaz, puis aux électrons grâce à la demi-équation ($4$ électrons par molécule de dioxygène), puis à la durée.

::: resultat
Quantité de gaz, électrons, durée en secondes, conversion.
:::

::: attention Erreur fréquente
Prendre $2$ électrons par molécule de $\ce{O2}$ (comme pour $\ce{H2}$) : la durée serait deux fois trop courte.
:::""",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Électrolyse de l'eau",
        "partie": "L'électrolyse de l'eau",
        "enonce": r"On électrolyse de l'eau acidifiée avec $I = 1{,}5\ \mathrm{A}$ pendant $20\ \mathrm{min}$ ($V_\mathrm{m} = 24\ \mathrm{L\cdot mol^{-1}}$, $F = 96\,500\ \mathrm{C\cdot mol^{-1}}$). Cocher les affirmations **vraies**.",
        "choix": [
            r"La charge qui a circulé vaut $1\,800\ \mathrm{C}$.",
            r"On recueille environ $0{,}22\ \mathrm{L}$ de dihydrogène.",
            r"On recueille environ $0{,}22\ \mathrm{L}$ de dioxygène.",
            r"À l'anode, l'eau est oxydée : $\ce{2 H2O -> O2 + 4 H+ + 4 e-}$.",
            r"Le dihydrogène ravive une bûchette incandescente.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""- $Q = 1{,}5 \times 1\,200 = 1\,800\ \mathrm{C}$, $n(\mathrm{e^-}) \approx 1{,}87 \times 10^{-2}\ \mathrm{mol}$.
- $n(\ce{H2}) = \dfrac{n(\mathrm{e^-})}{2}$, soit $V \approx 0{,}22\ \mathrm{L}$.
- Faux : $n(\ce{O2}) = \dfrac{n(\mathrm{e^-})}{4}$, soit $0{,}11\ \mathrm{L}$, deux fois moins.
- Demi-équation à l'anode (oxydation).
- Faux : c'est le test du **dioxygène** ; le dihydrogène « aboie » près d'une flamme.

::: resultat
Vraies : $1\,800\ \mathrm{C}$, $0{,}22\ \mathrm{L}$ de dihydrogène, et l'oxydation de l'eau à l'anode.
:::""",
        "figure_corrige": "b5_corrige",
    },

    # ================================================================ quiz 3 : stocker et convertir
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Accumulateur en charge",
        "partie": "Stocker et convertir l'énergie chimique",
        "enonce": r"Pendant sa charge, un accumulateur fonctionne comme :",
        "choix": [r"un électrolyseur", r"une pile", r"un conducteur ohmique", r"un générateur"],
        "bonne": 0,
        "explication": r"""Le chargeur force la transformation inverse de celle de la décharge et reconstitue les réactifs : c'est une électrolyse. Les rôles d'anode et de cathode s'échangent (figure).

::: resultat
Un électrolyseur.
:::

::: attention Erreur fréquente
Croire que les électrodes gardent leur rôle : l'anode de la décharge devient la cathode de la charge.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Photosynthèse",
        "partie": "Stocker et convertir l'énergie chimique",
        "enonce": r"La photosynthèse convertit l'énergie lumineuse en énergie chimique, stockée dans les sucres.",
        "reponse": True,
        "explication": r"""$\ce{6 CO2 + 6 H2O -> C6H12O6 + 6 O2}$ : les organismes chlorophylliens stockent l'énergie de la lumière dans le glucose.

::: resultat
Vrai.
:::""",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Énergie stockée",
        "partie": "Stocker et convertir l'énergie chimique",
        "enonce": r"La batterie d'un vélo électrique a une tension de $36\ \mathrm{V}$ et une capacité de $10\ \mathrm{A\cdot h}$. Calculer l'énergie stockée, en wattheures.",
        "nature": "nombre",
        "reponses": ["360"],
        "placeholder": "un nombre",
        "tolerance": 1,
        "acceptees": ["360", "36*10"],
        "refusees": ["3,6", "46", "1296000", "0,28"],
        "explication": r"""$E = U \times Q$ ; avec $Q$ en $\mathrm{A\cdot h}$, on obtient directement des wattheures :

$$E = 36 \times 10 = 360\ \mathrm{Wh}$$

::: resultat
$E = 360\ \mathrm{Wh}$, soit $360 \times 3\,600 \approx 1{,}3 \times 10^{6}\ \mathrm{J}$.
:::

::: attention Erreur fréquente
Additionner tension et capacité, ou diviser l'une par l'autre : l'énergie est leur **produit**.
:::""",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Convertisseurs d'énergie",
        "partie": "Stocker et convertir l'énergie chimique",
        "enonce": r"Associer chaque dispositif à la conversion qu'il réalise.",
        "gauche": [r"Pile alcaline", r"Accumulateur en charge", r"Électrolyseur à eau", r"Feuille d'une plante"],
        "droite": [r"énergie chimique $\to$ électrique, une seule fois", r"énergie électrique $\to$ chimique, de façon réversible",
                   r"énergie électrique $\to$ chimique, stockée dans le dihydrogène", r"énergie lumineuse $\to$ chimique, stockée dans les sucres"],
        "explication": r"""Une pile ne se recharge pas ; un accumulateur stocke et restitue ; l'électrolyse de l'eau produit un combustible, le dihydrogène ; la photosynthèse stocke l'énergie du Soleil.

::: resultat
Pile : une fois ; accumulateur : réversible ; électrolyseur : dihydrogène ; feuille : sucres.
:::

::: attention Erreur fréquente
Penser qu'une pile alcaline se recharge comme un accumulateur.
:::""",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Filière dihydrogène",
        "partie": "Stocker et convertir l'énergie chimique",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"Avec un électrolyseur de rendement $75\ \%$, un stockage à $90\ \%$ et une pile à combustible à $55\ \%$, on récupère environ $37\ \%$ de l'énergie électrique consommée.",
            r"Un accumulateur en décharge est le siège d'une transformation forcée.",
            r"Quand un accumulateur passe de la décharge à la charge, son anode devient sa cathode.",
            r"Une pile à combustible s'use comme une pile ordinaire, même quand on l'alimente.",
            r"L'électrolyse de l'eau salée produit du dichlore, du dihydrogène et de la soude.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""- $0{,}75 \times 0{,}90 \times 0{,}55 \approx 0{,}37$ (figure).
- Faux : en décharge, il fonctionne en pile, la transformation est spontanée.
- Chaque demi-équation s'inverse.
- Faux : alimentée en continu, elle ne s'use pas.
- $\ce{2 Cl- + 2 H2O -> Cl2 + H2 + 2 HO-}$.

::: resultat
Vraies : le rendement global de $37\ \%$, l'échange anode-cathode, et l'eau salée.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice441", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "L'électrolyseur",
        "intro": "Transformation forcée, anode et cathode, pile ou électrolyseur, bilan d'une électrolyse.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Quantités et électrolyse de l'eau",
        "intro": "Charge, quantité d'électrons, masse déposée, durée et volumes de gaz.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Stocker et convertir l'énergie",
        "intro": "Accumulateurs, énergie stockée, convertisseurs et filière dihydrogène.",
        "duree": 7,
        "parties": [_P[4]],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
