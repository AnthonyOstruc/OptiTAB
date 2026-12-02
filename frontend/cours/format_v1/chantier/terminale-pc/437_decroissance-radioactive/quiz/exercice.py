# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Décroissance radioactive » (notion 437) : une scintigraphie au technétium 99m.

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Mo 99 (β−, 66 h) -> Tc 99m (γ, 6,0 h) ; A0 = 600 MBq à l'injection ; t compté depuis l'injection.
Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : une scintigraphie au technétium 99m",
    "intro": "Une épreuve type bac en 8 questions : équation de désintégration, loi de décroissance, constante radioactive, nombre de noyaux et radioprotection.",
    "duree": 25,
    "parties": [
        "Équations des réactions nucléaires",
        "Loi de décroissance radioactive",
        "Applications médicales et radioprotection",
    ],
    "contexte": r"""À l'hôpital, le technétium 99m est produit dans un « générateur » qui contient du molybdène 99 ($^{99}_{42}\mathrm{Mo}$, émetteur $\beta^-$, $t_{1/2} = 66\ \mathrm{h}$). Le noyau de technétium formé est dans un état excité, noté $^{99}_{43}\mathrm{Tc}^\ast$ (technétium 99m) : il revient à son état fondamental en émettant un photon $\gamma$, avec une demi-vie de $6{,}0\ \mathrm{h}$.

Pour une scintigraphie osseuse, on injecte à un patient une dose d'activité $A_0 = 600\ \mathrm{MBq}$. La figure donne l'activité de la dose en fonction du temps $t$, compté depuis l'injection.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Équation de désintégration",
            "partie": "Équations des réactions nucléaires",
            "enonce": r"L'équation de la désintégration du molybdène 99 est :",
            "choix": [
                r"$^{99}_{42}\mathrm{Mo} \to {}^{99}_{43}\mathrm{Tc}^\ast + {}^{0}_{-1}\mathrm{e}$",
                r"$^{99}_{42}\mathrm{Mo} \to {}^{99}_{41}\mathrm{Nb} + {}^{0}_{-1}\mathrm{e}$",
                r"$^{99}_{42}\mathrm{Mo} \to {}^{95}_{40}\mathrm{Zr} + {}^{4}_{2}\mathrm{He}$",
                r"$^{99}_{42}\mathrm{Mo} \to {}^{99}_{43}\mathrm{Tc}^\ast + {}^{0}_{1}\mathrm{e}$",
            ],
            "bonne": 0,
            "explication": r"""Désintégration $\beta^-$ : émission d'un électron $^{0}_{-1}\mathrm{e}$, $A$ se conserve et $Z$ augmente de $1$ : $42 = 43 + (-1)$.

::: resultat
$^{99}_{42}\mathrm{Mo} \to {}^{99}_{43}\mathrm{Tc}^\ast + {}^{0}_{-1}\mathrm{e}$.
:::

::: attention Erreur fréquente
Écrire un positon $^{0}_{1}\mathrm{e}$ : la charge ne serait pas conservée ($42 \ne 43 + 1$).
:::""",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "Émission γ",
            "partie": "Équations des réactions nucléaires",
            "enonce": r"En émettant son photon $\gamma$, le technétium 99m change de numéro atomique.",
            "reponse": False,
            "explication": r"""$^{99}_{43}\mathrm{Tc}^\ast \to {}^{99}_{43}\mathrm{Tc} + \gamma$ : le noyau perd de l'énergie, mais garde ses $43$ protons et ses $56$ neutrons.

::: resultat
Faux.
:::""",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Activité à une date",
            "partie": "Loi de décroissance radioactive",
            "enonce": r"Calculer l'activité de la dose $11\ \mathrm{h}$ après l'injection, en $\mathrm{MBq}$.",
            "nature": "nombre",
            "reponses": ["168.4"],
            "placeholder": "un nombre",
            "tolerance": 2,
            "acceptees": ["168", "600*2^(-11/6)"],
            "refusees": ["300", "150", "327", "55"],
            "explication": r"""$11\ \mathrm{h}$ n'est pas un nombre entier de demi-vies : on utilise la loi.

$$A = A_0 \times 2^{-t/t_{1/2}} = 600 \times 2^{-11/6{,}0}$$

::: resultat
$A \approx 168\ \mathrm{MBq}$, entre $150$ (deux demi-vies, $12\ \mathrm{h}$) et $300\ \mathrm{MBq}$ (une demi-vie).
:::

::: attention Erreur fréquente
Diviser $600$ par $\frac{11}{6}$ ($327$) : la décroissance est exponentielle, pas inversement proportionnelle au temps.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Constante radioactive",
            "partie": "Loi de décroissance radioactive",
            "enonce": r"Calculer la constante radioactive $\lambda$ du technétium 99m, en $\mathrm{s^{-1}}$ (réponse sous la forme 3,5*10^(-5)).",
            "nature": "nombre",
            "reponses": ["0.00003209"],
            "placeholder": "ex. 3,5*10^(-5)",
            "tolerance": 2e-7,
            "acceptees": ["3,21*10^(-5)", "3,2*10^(-5)", "ln(2)/(6*3600)"],
            "refusees": ["0,1155", "1,925*10^(-3)", "3,21", "6*3600"],
            "explication": r"""$t_{1/2} = 6{,}0\ \mathrm{h} = 6{,}0 \times 3\,600 = 21\,600\ \mathrm{s}$, donc

$$\lambda = \frac{\ln 2}{21\,600}$$

::: resultat
$\lambda \approx 3{,}21 \times 10^{-5}\ \mathrm{s^{-1}}$.
:::

::: attention Erreur fréquente
Garder $t_{1/2}$ en heures : $\lambda = 0{,}116\ \mathrm{h^{-1}}$ est juste, mais ne donne pas des becquerels.
:::""",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Nombre de noyaux injectés",
            "partie": "Loi de décroissance radioactive",
            "enonce": r"Le nombre de noyaux de technétium 99m injectés vaut environ :",
            "choix": [r"$1{,}87 \times 10^{13}$", r"$1{,}93 \times 10^{4}$", r"$5{,}19 \times 10^{9}$", r"$3{,}12 \times 10^{11}$"],
            "bonne": 0,
            "explication": r"""$A_0 = \lambda N_0$, avec $A_0 = 600 \times 10^{6}\ \mathrm{Bq}$ :

$$N_0 = \frac{A_0}{\lambda} = \frac{6{,}00 \times 10^{8}}{3{,}21 \times 10^{-5}}$$

::: resultat
$N_0 \approx 1{,}87 \times 10^{13}$ noyaux.
:::

::: attention Erreur fréquente
Multiplier par $\lambda$ ($1{,}93 \times 10^{4}$), ou utiliser $\lambda$ en $\mathrm{h^{-1}}$ ($5{,}19 \times 10^{9}$) ou en $\mathrm{min^{-1}}$ ($3{,}12 \times 10^{11}$).
:::""",
        },
        {
            "id": "x6",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Se protéger par la distance",
            "partie": "Applications médicales et radioprotection",
            "enonce": r"Un manipulateur se tient à $0{,}50\ \mathrm{m}$ du patient. À quelle distance, en mètres, doit-il se placer pour recevoir une dose $16$ fois plus faible ?",
            "nature": "nombre",
            "reponses": ["2.0"],
            "placeholder": "un nombre",
            "tolerance": 0.05,
            "acceptees": ["2", "2,0", "0,5*4"],
            "refusees": ["8", "8,0", "1", "0,031"],
            "explication": r"""La dose est inversement proportionnelle au carré de la distance : pour la diviser par $16 = 4^2$, on multiplie la distance par $4$.

$$d = 4 \times 0{,}50$$

::: resultat
$d = 2{,}0\ \mathrm{m}$.
:::

::: attention Erreur fréquente
Multiplier la distance par $16$ ($8{,}0\ \mathrm{m}$) : la dose varie comme $\frac{1}{d^2}$.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Durée de décroissance",
            "partie": "Loi de décroissance radioactive",
            "enonce": r"Au bout de combien de temps l'activité de la dose est-elle devenue inférieure à $1\ \%$ de $A_0$ ?",
            "choix": [r"environ $40\ \mathrm{h}$", r"environ $600\ \mathrm{h}$", r"environ $6{,}6\ \mathrm{h}$", r"environ $12\ \mathrm{h}$"],
            "bonne": 0,
            "explication": r"""Facteur $100$ : $t = \dfrac{\ln 100}{\lambda} = \dfrac{\ln 100}{\ln 2} \times t_{1/2}$.

$$t \approx 6{,}64 \times 6{,}0 \approx 40\ \mathrm{h}$$

::: resultat
Environ $40\ \mathrm{h}$ : moins de deux jours après l'examen, l'activité est négligeable.
:::

::: attention Erreur fréquente
Penser qu'il faut $100$ demi-vies ($600\ \mathrm{h}$) : $2^{6{,}64} \approx 100$, il en faut moins de $7$.
:::""",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Bilan de radioprotection",
            "partie": "Applications médicales et radioprotection",
            "enonce": r"Cocher les affirmations **vraies**.",
            "choix": [
                r"La courte demi-vie du technétium 99m limite l'irradiation du patient après l'examen.",
                r"Une feuille de papier suffit à arrêter les photons $\gamma$.",
                r"L'activité du molybdène 99 du générateur est divisée par $2$ en $66\ \mathrm{h}$.",
                r"Rester deux fois plus longtemps près du patient double la dose reçue.",
                r"L'activité, en becquerels, mesure directement l'effet des rayonnements sur l'organisme.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""- Activité forte pendant l'examen, puis rapidement négligeable.
- Faux : il faut du plomb ou du béton épais.
- C'est la définition de la demi-vie du molybdène 99.
- La dose est proportionnelle à la durée d'exposition.
- Faux : l'activité caractérise la source ; l'effet se mesure en grays et en sieverts.

::: resultat
Vraies : la courte demi-vie, la demi-vie du molybdène, et la dose proportionnelle à la durée.
:::""",
        },
    ],
}
