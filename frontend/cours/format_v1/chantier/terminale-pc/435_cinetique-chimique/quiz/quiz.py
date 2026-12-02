# -*- coding: utf-8 -*-
"""Quiz du chapitre « Cinétique chimique » (physique-chimie Terminale, notion 435).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (courbes calculées, loi d'ordre 1). Vérifications : verif_quiz.py.
Parties = sections du cours (cours_436.txt) ; autres données que le cours et les exercices.
"""

_CHAPITRE = {
    "notion": 435,
    "titre": "Cinétique chimique",
    "parties": [
        "Transformations lentes et rapides",
        "Suivre l'évolution d'un système",
        "Vitesses volumiques",
        "Temps de demi-réaction",
        "Facteurs cinétiques",
        "Catalyse",
        "Loi de vitesse d'ordre 1",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : lent / rapide, suivi, vitesses
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Transformation rapide",
        "partie": "Transformations lentes et rapides",
        "enonce": r"Laquelle de ces transformations est **rapide** ?",
        "choix": [
            r"la réaction entre l'acide chlorhydrique et la soude",
            r"le brunissement d'une pomme coupée",
            r"la fermentation du jus de raisin",
            r"le noircissement d'un bijou en argent à l'air",
        ],
        "bonne": 0,
        "explication": r"""Une réaction acide-base en solution semble achevée dès que les réactifs se rencontrent. Les trois autres durent de quelques minutes à plusieurs jours : on peut les suivre au cours du temps.

::: resultat
La réaction entre l'acide chlorhydrique et la soude.
:::

::: attention Erreur fréquente
Juger d'après l'importance du changement : une transformation spectaculaire n'est pas forcément rapide.
:::""",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Choisir un capteur",
        "partie": "Suivre l'évolution d'un système",
        "enonce": r"On peut suivre la décomposition de l'eau oxygénée, $\ce{2 H2O2 -> 2 H2O + O2}$, avec un conductimètre.",
        "reponse": False,
        "explication": r"""Aucun ion n'apparaît ni ne disparaît : la conductivité ne change pas. En revanche un gaz se forme : en flacon fermé, un **capteur de pression** convient.

::: resultat
Faux.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Suivi par la pression",
        "partie": "Suivre l'évolution d'un système",
        "enonce": r"Dans un flacon fermé, le dioxygène formé occupe $V = 0{,}250\ \mathrm{L}$ à $T = 298\ \mathrm{K}$, et la pression a augmenté de $\Delta p = 8{,}0\ \mathrm{kPa}$. Calculer la quantité de dioxygène formé, en $\mathrm{mmol}$. Donnée : $R = 8{,}314\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$.",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["0.807"],
        "placeholder": "un nombre",
        "tolerance": 0.005,
        "acceptees": ["0,807", "0,81"],
        "refusees": ["807", "0,000807", "8,07", "3,23"],
        "explication": r"""On convertit : $\Delta p = 8{,}0 \times 10^{3}\ \mathrm{Pa}$ et $V = 2{,}50 \times 10^{-4}\ \mathrm{m^3}$.

$$n = \frac{\Delta p \times V}{R \times T}$$

$$n = \frac{8{,}0 \times 10^{3} \times 2{,}50 \times 10^{-4}}{8{,}314 \times 298}$$

::: resultat
$n \approx 8{,}07 \times 10^{-4}\ \mathrm{mol} = 0{,}807\ \mathrm{mmol}$.
:::

::: attention Erreur fréquente
Laisser $V$ en litres ($807\ \mathrm{mmol}$) ou $\Delta p$ en kilopascals : les unités SI sont indispensables.
:::""",
    },
    {
        "id": "a4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Vitesse par la tangente",
        "partie": "Vitesses volumiques",
        "enonce": r"La figure donne la concentration d'un produit $\mathrm{P}$ et la tangente à la courbe à $t = 0$. La vitesse volumique d'apparition de $\mathrm{P}$ à $t = 0$ vaut :",
        "figure": "a4_enonce",
        "choix": [
            r"$0{,}60\ \mathrm{mmol\cdot L^{-1}\cdot min^{-1}}$",
            r"$0{,}38\ \mathrm{mmol\cdot L^{-1}\cdot min^{-1}}$",
            r"$1{,}7\ \mathrm{mmol\cdot L^{-1}\cdot min^{-1}}$",
            r"$12\ \mathrm{mmol\cdot L^{-1}\cdot min^{-1}}$",
        ],
        "bonne": 0,
        "explication": r"""La vitesse d'apparition est le coefficient directeur de la **tangente**, qui passe par $(0\,;\,0)$ et $(20\,;\,12{,}0)$ :

$$v_\mathrm{app}(0) = \frac{12{,}0 - 0}{20 - 0}$$

::: resultat
$v_\mathrm{app}(0) = 0{,}60\ \mathrm{mmol\cdot L^{-1}\cdot min^{-1}}$.
:::

::: attention Erreur fréquente
Prendre la pente de la sécante entre $0$ et $20\ \mathrm{min}$ ($0{,}38$) : c'est une vitesse moyenne, pas la vitesse à $t = 0$.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Vitesses et nombres stœchiométriques",
        "partie": "Vitesses volumiques",
        "enonce": r"À volume constant, le pentaoxyde de diazote se décompose : $\ce{2 N2O5 -> 4 NO2 + O2}$. Cocher les affirmations **vraies**.",
        "choix": [
            r"$v_\mathrm{app}(\ce{NO2}) = 2\,v_\mathrm{disp}(\ce{N2O5})$",
            r"$v_\mathrm{app}(\ce{O2}) = 2\,v_\mathrm{disp}(\ce{N2O5})$",
            r"Une vitesse volumique de disparition est positive.",
            r"La pente de la sécante entre $0$ et $10\ \mathrm{min}$ donne la vitesse à la date $5\ \mathrm{min}$.",
            r"En général, la vitesse volumique diminue au cours du temps.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""$\dfrac{v_\mathrm{disp}(\ce{N2O5})}{2} = \dfrac{v_\mathrm{app}(\ce{NO2})}{4} = \dfrac{v_\mathrm{app}(\ce{O2})}{1}$.
- $v_\mathrm{app}(\ce{NO2}) = \frac{4}{2}\,v_\mathrm{disp}(\ce{N2O5})$.
- Faux : $v_\mathrm{app}(\ce{O2}) = \frac{1}{2}\,v_\mathrm{disp}(\ce{N2O5})$.
- Le signe moins de $-\frac{\mathrm{d}[\ce{N2O5}]}{\mathrm{d}t}$ la rend positive.
- Faux : la sécante donne une vitesse **moyenne** ; la vitesse à une date se lit sur la tangente.
- Les réactifs s'épuisent.

::: resultat
Vraies : $v_\mathrm{app}(\ce{NO2}) = 2\,v_\mathrm{disp}(\ce{N2O5})$, la vitesse positive, et la diminution au cours du temps.
:::""",
    },

    # ================================================================ quiz 2 : demi-réaction, facteurs, catalyse
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Température",
        "partie": "Facteurs cinétiques",
        "enonce": r"Pourquoi conserve-t-on le lait au réfrigérateur ?",
        "choix": [
            r"Une basse température ralentit les transformations qui l'altèrent.",
            r"Le froid détruit toutes les bactéries.",
            r"Le froid change l'état final des transformations.",
            r"Le froid joue le rôle de catalyseur.",
        ],
        "bonne": 0,
        "explication": r"""La température est un **facteur cinétique** : plus elle est basse, plus les transformations sont lentes. Le lait s'altère, mais beaucoup plus lentement.

::: resultat
La basse température ralentit les transformations.
:::

::: attention Erreur fréquente
Croire que le froid arrête tout : il ralentit, il ne stoppe pas ; le lait finit par tourner.
:::""",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Rôle d'un catalyseur",
        "partie": "Catalyse",
        "enonce": r"Un catalyseur augmente la quantité de produit formé.",
        "reponse": False,
        "explication": r"""Un catalyseur accélère la transformation sans changer l'état final : on obtient la **même** quantité de produit, plus vite. Sur la figure, les deux courbes tendent vers le même palier.

::: resultat
Faux.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Lire un temps de demi-réaction",
        "partie": "Temps de demi-réaction",
        "enonce": r"La figure montre la concentration d'un produit $\mathrm{P}$ au cours du temps (transformation totale). Lire le temps de demi-réaction $t_{1/2}$, en minutes.",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["7.5"],
        "placeholder": "un nombre",
        "tolerance": 0.3,
        "acceptees": ["7,5"],
        "refusees": ["4,5", "20", "3,75", "9"],
        "explication": r"""Le palier vaut $[\mathrm{P}]_\mathrm{f} = 9{,}0\ \mathrm{mmol\cdot L^{-1}}$. On cherche la date où $[\mathrm{P}] = \frac{9{,}0}{2} = 4{,}5\ \mathrm{mmol\cdot L^{-1}}$.

::: resultat
$t_{1/2} = 7{,}5\ \mathrm{min}$.
:::

::: attention Erreur fréquente
Prendre la moitié de la durée de la transformation : la vitesse diminue, la seconde moitié est bien plus longue.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Identifier un facteur cinétique",
        "partie": "Facteurs cinétiques",
        "enonce": r"Chaque comparaison d'expériences ne change qu'un seul paramètre. Associer chacune au facteur qu'elle met en évidence.",
        "gauche": [
            r"Même solution, à $20\ ^\circ\mathrm{C}$ puis à $35\ ^\circ\mathrm{C}$",
            r"Même température, réactif deux fois plus concentré",
            r"Quelques gouttes d'ions fer(III), retrouvés intacts à la fin",
            r"Même masse de craie, en bâton puis en poudre",
        ],
        "droite": [r"la température", r"la concentration d'un réactif", r"un catalyseur", r"la surface de contact d'un solide"],
        "explication": r"""On ne conclut que si **un seul** paramètre change entre deux expériences. Une espèce retrouvée intacte à la fin, qui accélère sans changer l'état final, est un catalyseur.

::: resultat
Température ; concentration ; catalyseur ; surface de contact.
:::

::: attention Erreur fréquente
Comparer deux expériences qui diffèrent par deux paramètres : on ne peut pas savoir lequel agit.
:::""",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Exploiter des données de catalyse",
        "partie": "Catalyse",
        "enonce": r"Sans catalyseur, $t_{1/2} = 50\ \mathrm{min}$ ; avec des ions fer(III) dissous, $t_{1/2} = 6\ \mathrm{min}$. Dans les deux cas, $[\mathrm{P}]_\mathrm{f} = 4{,}0\ \mathrm{mmol\cdot L^{-1}}$, et les ions fer(III) sont retrouvés intacts. Cocher les affirmations **vraies**.",
        "choix": [
            r"Les ions fer(III) sont un catalyseur de cette transformation.",
            r"Il s'agit d'une catalyse homogène.",
            r"Avec les ions fer(III), $[\mathrm{P}] = 4{,}0\ \mathrm{mmol\cdot L^{-1}}$ au bout de $6\ \mathrm{min}$.",
            r"Avec les ions fer(III), la transformation est terminée au bout de $12\ \mathrm{min}$.",
            r"Une enzyme est un catalyseur très sélectif.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""- Plus rapide, retrouvés intacts, même état final : les trois conditions sont réunies.
- Ions dissous dans la solution des réactifs : une seule phase.
- Faux : à $t_{1/2}$, $[\mathrm{P}] = \frac{4{,}0}{2} = 2{,}0\ \mathrm{mmol\cdot L^{-1}}$.
- Faux : à $2\,t_{1/2}$, la transformation n'est pas terminée (pour une loi d'ordre 1, il reste un quart du réactif).
- Les enzymes catalysent une transformation bien précise.

::: resultat
Vraies : catalyseur, catalyse homogène, enzyme sélective.
:::""",
        "figure_corrige": "b5_corrige",
    },

    # ================================================================ quiz 3 : loi de vitesse d'ordre 1
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Temps de demi-réaction d'ordre 1",
        "partie": "Loi de vitesse d'ordre 1",
        "enonce": r"Une transformation suit une loi de vitesse d'ordre 1 de constante $k = 0{,}035\ \mathrm{min^{-1}}$. Son temps de demi-réaction vaut :",
        "choix": [r"$19{,}8\ \mathrm{min}$", r"$28{,}6\ \mathrm{min}$", r"$0{,}024\ \mathrm{min}$", r"$14{,}3\ \mathrm{min}$"],
        "bonne": 0,
        "explication": r"""$$t_{1/2} = \frac{\ln 2}{k} = \frac{0{,}693}{0{,}035}$$

::: resultat
$t_{1/2} \approx 19{,}8\ \mathrm{min}$.
:::

::: attention Erreur fréquente
Oublier $\ln 2$ ($\frac{1}{k} \approx 28{,}6\ \mathrm{min}$) ou multiplier au lieu de diviser.
:::""",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "t1/2 et concentration initiale",
        "partie": "Loi de vitesse d'ordre 1",
        "enonce": r"Pour une loi de vitesse d'ordre 1, doubler la concentration initiale du réactif double le temps de demi-réaction.",
        "reponse": False,
        "explication": r"""$t_{1/2} = \dfrac{\ln 2}{k}$ ne dépend que de $k$ : la concentration est divisée par deux pendant chaque durée $t_{1/2}$, quelle que soit sa valeur de départ.

::: resultat
Faux.
:::""",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Régression linéaire",
        "partie": "Loi de vitesse d'ordre 1",
        "enonce": r"Les points $\left(t\,;\,\ln\frac{[\mathrm{R}]}{[\mathrm{R}]_0}\right)$ d'un suivi sont tracés ci-dessous. Déterminer la constante de vitesse $k$, en $\mathrm{min^{-1}}$.",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["0.040"],
        "placeholder": "un nombre",
        "tolerance": 0.002,
        "acceptees": ["0,040", "0,04", "1/25"],
        "refusees": ["-0,04", "25", "1", "0,4"],
        "explication": r"""Les points sont alignés sur une droite passant par l'origine : la loi est d'ordre 1, et le coefficient directeur vaut $-k$. Il passe par $(25\,;\,-1{,}00)$ :

$$-k = \frac{-1{,}00 - 0}{25 - 0}$$

::: resultat
$k = 0{,}040\ \mathrm{min^{-1}}$.
:::

::: attention Erreur fréquente
Donner le coefficient directeur lui-même ($-0{,}040$) : $k$ est positive.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Relations de l'ordre 1",
        "partie": "Loi de vitesse d'ordre 1",
        "enonce": r"Pour une loi de vitesse d'ordre 1, associer chaque expression à ce qu'elle représente.",
        "gauche": [r"$k$", r"$\dfrac{\ln 2}{k}$", r"$[\mathrm{R}]_0\,\mathrm{e}^{-k\,t}$", r"$k\,[\mathrm{R}]$"],
        "droite": [r"constante de vitesse, en $\mathrm{min^{-1}}$", r"temps de demi-réaction",
                   r"concentration du réactif à la date $t$", r"vitesse volumique de disparition"],
        "explication": r"""Loi d'ordre 1 : $v_\mathrm{disp} = k\,[\mathrm{R}]$ ; sa solution est $[\mathrm{R}] = [\mathrm{R}]_0\,\mathrm{e}^{-k\,t}$ ; elle est divisée par deux au bout de $t_{1/2} = \dfrac{\ln 2}{k}$.

::: resultat
Constante de vitesse ; $t_{1/2}$ ; $[\mathrm{R}](t)$ ; $v_\mathrm{disp}$.
:::

::: attention Erreur fréquente
Confondre $k$, une constante, avec la vitesse $k\,[\mathrm{R}]$, qui diminue au cours du temps.
:::""",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Reconnaître l'ordre 1",
        "partie": "Loi de vitesse d'ordre 1",
        "enonce": r"Mesures : à $t = 0$, $10$, $20$ et $30\ \mathrm{min}$, $[\mathrm{R}] = 12{,}0$ ; $8{,}00$ ; $5{,}33$ et $3{,}56\ \mathrm{mmol\cdot L^{-1}}$. Cocher les affirmations **vraies**.",
        "choix": [
            r"Le quotient $\dfrac{[\mathrm{R}](t + 10)}{[\mathrm{R}](t)}$ est constant : c'est compatible avec une loi d'ordre 1.",
            r"$k = \dfrac{\ln 1{,}5}{10} \approx 0{,}041\ \mathrm{min^{-1}}$.",
            r"$t_{1/2} \approx 25\ \mathrm{min}$.",
            r"La courbe ressemble à une exponentielle : cela suffit à prouver l'ordre 1.",
            r"À $t = 40\ \mathrm{min}$, on prévoit $[\mathrm{R}] \approx 2{,}37\ \mathrm{mmol\cdot L^{-1}}$.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""- Chaque quotient vaut $\frac{2}{3}$ : $\ln[\mathrm{R}]$ diminue de $\ln 1{,}5$ toutes les $10\ \mathrm{min}$, c'est une fonction affine du temps.
- $\mathrm{e}^{-10\,k} = \frac{2}{3}$, donc $k = \frac{\ln 1{,}5}{10}$.
- Faux : $t_{1/2} = \frac{\ln 2}{0{,}0405} \approx 17\ \mathrm{min}$.
- Faux : il faut un critère vérifié sur les mesures.
- $3{,}56 \times \frac{2}{3} \approx 2{,}37$.

::: resultat
Vraies : quotient constant, $k \approx 0{,}041\ \mathrm{min^{-1}}$, et $2{,}37\ \mathrm{mmol\cdot L^{-1}}$ à $40\ \mathrm{min}$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice435", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Suivi et vitesses",
        "intro": "Transformations lentes ou rapides, choix d'un capteur, vitesse par la tangente et nombres stœchiométriques.",
        "duree": 7,
        "parties": _P[0:3],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Demi-réaction, facteurs et catalyse",
        "intro": "Lire un temps de demi-réaction, identifier un facteur cinétique ou un catalyseur.",
        "duree": 7,
        "parties": _P[3:6],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Loi de vitesse d'ordre 1",
        "intro": "Temps de demi-réaction, régression linéaire, relations et critères de l'ordre 1.",
        "duree": 8,
        "parties": [_P[6]],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
