# -*- coding: utf-8 -*-
"""Quiz du chapitre « Titrages pH-métriques et conductimétriques » (physique-chimie Terminale, notion 434).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (courbes CALCULÉES par le modèle chimique du cours). Vérifications : verif_quiz.py.
Parties = sections du cours (cours_435.txt) ; autres données que le cours et les exercices.
"""

_CHAPITRE = {
    "notion": 434,
    "titre": "Titrages pH-métriques et conductimétriques",
    "parties": [
        "Préparer une solution à partir d'une solution commerciale",
        "Principe d'un titrage",
        "Composition du système au cours du titrage",
        "Titrage avec suivi pH-métrique",
        "Titrage avec suivi conductimétrique",
        "Exploiter un titrage et évaluer l'incertitude",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : solution commerciale, principe
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Titre massique",
        "partie": "Préparer une solution à partir d'une solution commerciale",
        "enonce": r"L'étiquette d'un flacon d'acide nitrique indique « $65\ \%$ en masse ». Cela signifie que :",
        "choix": [
            r"$100\ \mathrm{g}$ de solution contiennent $65\ \mathrm{g}$ d'acide nitrique.",
            r"$100\ \mathrm{mL}$ de solution contiennent $65\ \mathrm{g}$ d'acide nitrique.",
            r"$1\ \mathrm{L}$ de solution contient $65\ \mathrm{g}$ d'acide nitrique.",
            r"la concentration vaut $65\ \mathrm{mol\cdot L^{-1}}$.",
        ],
        "bonne": 0,
        "explication": r"""Le titre massique est un quotient de **masses** : $t = \dfrac{m_\text{soluté}}{m_\text{solution}} = 0{,}65$.

::: resultat
$65\ \mathrm{g}$ d'acide nitrique pour $100\ \mathrm{g}$ de solution.
:::

::: attention Erreur fréquente
Le lire comme une masse par volume : pour passer au volume, il faut la densité.
:::""",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Sécurité de la dilution",
        "partie": "Préparer une solution à partir d'une solution commerciale",
        "enonce": r"Pour diluer une solution commerciale concentrée d'acide, on verse l'eau dans l'acide.",
        "reponse": False,
        "explication": r"""C'est l'inverse : on verse toujours l'acide **dans l'eau**. La dilution dégage de la chaleur ; de l'eau versée sur l'acide concentré pourrait bouillir et provoquer des projections. C'est pourquoi la fiole jaugée contient déjà de l'eau.

::: resultat
Faux.
:::""",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Concentration d'une solution commerciale",
        "partie": "Préparer une solution à partir d'une solution commerciale",
        "enonce": r"Acide nitrique commercial : titre massique $t = 65\ \%$, densité $d = 1{,}40$, $M(\ce{HNO3}) = 63{,}0\ \mathrm{g\cdot mol^{-1}}$ et $\rho_\text{eau} = 1{,}00 \times 10^{3}\ \mathrm{g\cdot L^{-1}}$. Calculer sa concentration, en $\mathrm{mol\cdot L^{-1}}$ (trois chiffres significatifs).",
        "nature": "nombre",
        "reponses": ["14.4"],
        "placeholder": "un nombre",
        "tolerance": 0.05,
        "acceptees": ["14,4", "14,44", "0,65*1,40*1000/63"],
        "refusees": ["1444", "0,0144", "1,44", "22,2"],
        "explication": r"""$$c = \frac{t \times d \times \rho_\text{eau}}{M}$$

$$c = \frac{0{,}65 \times 1{,}40 \times 1{,}00 \times 10^{3}}{63{,}0}$$

::: resultat
$c \approx 14{,}4\ \mathrm{mol\cdot L^{-1}}$.
:::

::: attention Erreur fréquente
Écrire $t = 65$ au lieu de $0{,}65$ ($1\,444$), ou prendre $\rho_\text{eau}$ en $\mathrm{kg\cdot L^{-1}}$ ($0{,}0144$).
:::""",
    },
    {
        "id": "a4",
        "figure_corrige": "a4_corrige",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Protocole de dilution",
        "partie": "Préparer une solution à partir d'une solution commerciale",
        "enonce": r"Remettre dans l'ordre les étapes de la dilution d'une solution commerciale (gants, lunettes, hotte).",
        "etapes": [
            r"Verser un peu de solution commerciale dans un bécher propre et sec",
            r"Prélever le volume $V_0$ dans ce bécher avec une pipette jaugée munie d'une propipette",
            r"Verser ce prélèvement dans la fiole jaugée, qui contient déjà de l'eau distillée",
            r"Compléter avec de l'eau distillée jusqu'au trait de jauge",
            r"Boucher la fiole et la retourner plusieurs fois pour homogénéiser",
        ],
        "explication": r"""On ne pipette jamais directement dans le flacon commercial (on le contaminerait) ; la fiole contient déjà de l'eau pour que l'acide soit versé dans l'eau ; on ajuste au trait **avant** d'homogénéiser.

::: resultat
Bécher, pipette jaugée, fiole avec de l'eau, trait de jauge, homogénéisation.
:::

::: attention Erreur fréquente
Prélever avec une éprouvette graduée : le volume $V_0$ serait trop imprécis pour une solution de concentration connue.
:::""",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Relation à l'équivalence",
        "partie": "Principe d'un titrage",
        "enonce": r"On titre $V = 10{,}0\ \mathrm{mL}$ d'acide oxalique par la soude à $c_\mathrm{B} = 0{,}100\ \mathrm{mol\cdot L^{-1}}$ ; réaction support : $\ce{H2C2O4 + 2 HO-}$ $\ce{-> C2O4^2- + 2 H2O}$ ; $V_\mathrm{E} = 12{,}0\ \mathrm{mL}$. Cocher les affirmations **vraies**.",
        "choix": [
            r"À l'équivalence, l'acide oxalique et les ions $\ce{HO-}$ versés sont entièrement consommés.",
            r"À l'équivalence, $c \times V = 2\,c_\mathrm{B} \times V_\mathrm{E}$.",
            r"Avant l'équivalence, les ions $\ce{HO-}$ versés sont le réactif limitant.",
            r"Ajouter de l'eau distillée dans le bécher augmente $V_\mathrm{E}$.",
            r"La concentration en acide oxalique vaut $c = 6{,}0 \times 10^{-2}\ \mathrm{mol\cdot L^{-1}}$.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""- Proportions stœchiométriques : les deux réactifs sont épuisés.
- Faux : $\dfrac{c\,V}{1} = \dfrac{c_\mathrm{B}\,V_\mathrm{E}}{2}$, soit $2\,c\,V = c_\mathrm{B}\,V_\mathrm{E}$.
- L'espèce titrée est en excès avant l'équivalence.
- Faux : l'eau ne change pas la quantité d'acide, donc pas $V_\mathrm{E}$.
- $c = \dfrac{c_\mathrm{B}\,V_\mathrm{E}}{2\,V} = \dfrac{0{,}100 \times 12{,}0}{2 \times 10{,}0} = 6{,}0 \times 10^{-2}\ \mathrm{mol\cdot L^{-1}}$.

::: resultat
Vraies : les réactifs épuisés, le réactif limitant, et $c = 6{,}0 \times 10^{-2}\ \mathrm{mol\cdot L^{-1}}$.
:::""",
    },

    # ================================================================ quiz 2 : composition, suivi pH-métrique
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Réactif limitant",
        "partie": "Composition du système au cours du titrage",
        "enonce": r"On titre de l'acide chlorhydrique par la soude. **Avant** l'équivalence, le réactif limitant est :",
        "choix": [r"les ions $\ce{HO-}$ versés", r"les ions $\ce{H3O+}$ du bécher", r"les ions $\ce{Na+}$ versés", r"l'eau"],
        "bonne": 0,
        "explication": r"""Avant l'équivalence, chaque ion $\ce{HO-}$ versé est consommé par les ions $\ce{H3O+}$, encore en excès. Les ions $\ce{Na+}$ sont spectateurs.

::: resultat
Les ions $\ce{HO-}$ versés.
:::

::: attention Erreur fréquente
Désigner l'espèce titrée : elle est en **excès** jusqu'à l'équivalence ; elle ne devient limitante qu'après.
:::""",
    },
    {
        "id": "b2",
        "figure_corrige": "b2_corrige",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Protocole pH-métrique",
        "partie": "Titrage avec suivi pH-métrique",
        "enonce": r"Au voisinage du saut de pH, on verse la solution titrante par petits volumes (par exemple $0{,}2\ \mathrm{mL}$).",
        "reponse": True,
        "explication": r"""Le pH y varie très vite : des ajouts resserrés donnent assez de points pour placer précisément l'équivalence.

::: resultat
Vrai.
:::""",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Méthode de la dérivée",
        "partie": "Titrage avec suivi pH-métrique",
        "enonce": r"On titre $20{,}0\ \mathrm{mL}$ d'acide benzoïque par la soude à $2{,}00 \times 10^{-2}\ \mathrm{mol\cdot L^{-1}}$. Le logiciel trace le pH et sa dérivée. Lire le volume à l'équivalence $V_\mathrm{E}$, en $\mathrm{mL}$.",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["13.0"],
        "placeholder": "un nombre",
        "tolerance": 0.15,
        "acceptees": ["13", "13,0"],
        "refusees": ["8", "12", "17,3", "6,5"],
        "explication": r"""$V_\mathrm{E}$ est l'abscisse de l'**extremum** de $\dfrac{\mathrm{d}\,\mathrm{pH}}{\mathrm{d}V}$ : le pic est à $13{,}0\ \mathrm{mL}$, au milieu du saut de pH.

::: resultat
$V_\mathrm{E} = 13{,}0\ \mathrm{mL}$, avec $\mathrm{pH_E} \approx 8{,}0$ (base faible formée).
:::

::: attention Erreur fréquente
Lire la hauteur du pic ($17$) ou le pH à l'équivalence ($8$) au lieu de l'abscisse.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "figure_corrige": "b4_corrige",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Choisir un indicateur coloré",
        "partie": "Titrage avec suivi pH-métrique",
        "enonce": r"Associer à chaque titrage, repéré par son pH à l'équivalence, l'indicateur coloré qui convient.",
        "gauche": [r"$\mathrm{pH_E} \approx 8{,}7$", r"$\mathrm{pH_E} \approx 5{,}3$", r"$\mathrm{pH_E} = 7{,}0$", r"$\mathrm{pH_E} \approx 3{,}8$"],
        "droite": [r"phénolphtaléine ($8{,}2$ à $10{,}0$)", r"rouge de méthyle ($4{,}2$ à $6{,}2$)",
                   r"bleu de bromothymol ($6{,}0$ à $7{,}6$)", r"hélianthine ($3{,}1$ à $4{,}4$)"],
        "explication": r"""On choisit l'indicateur dont la **zone de virage contient** $\mathrm{pH_E}$ : sa couleur change alors pour une goutte versée, à l'équivalence. Chaque $\mathrm{pH_E}$ n'est ici que dans une seule zone.

::: resultat
$8{,}7$ : phénolphtaléine ; $5{,}3$ : rouge de méthyle ; $7{,}0$ : BBT ; $3{,}8$ : hélianthine.
:::

::: attention Erreur fréquente
Choisir le BBT « parce que l'équivalence est neutre » : ce n'est vrai que pour un acide fort titré par une base forte.
:::""",
    },
    {
        "id": "b5",
        "figure_corrige": "b5_corrige",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Composition du bécher",
        "partie": "Composition du système au cours du titrage",
        "enonce": r"Le bécher contient $0{,}300\ \mathrm{mmol}$ d'ions $\ce{H3O+}$ (et autant d'ions $\ce{Cl-}$). On verse de la soude à $5{,}00 \times 10^{-2}\ \mathrm{mol\cdot L^{-1}}$, donc $V_\mathrm{E} = 6{,}00\ \mathrm{mL}$. Cocher les affirmations **vraies**.",
        "choix": [
            r"Après $4{,}00\ \mathrm{mL}$ versés : $n(\ce{H3O+}) = 0{,}100\ \mathrm{mmol}$.",
            r"Après $4{,}00\ \mathrm{mL}$ versés : $n(\ce{Na+}) = 0{,}200\ \mathrm{mmol}$.",
            r"Après $8{,}00\ \mathrm{mL}$ versés : $n(\ce{HO-}) = 0{,}400\ \mathrm{mmol}$.",
            r"La quantité d'ions $\ce{Cl-}$ reste égale à $0{,}300\ \mathrm{mmol}$ pendant tout le titrage.",
            r"À l'équivalence, le bécher ne contient plus aucun ion.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""On calcule en $\mathrm{mmol}$ : $n(\ce{HO-})_\text{versé} = 0{,}0500 \times V$.
- $4{,}00\ \mathrm{mL}$ : $0{,}200\ \mathrm{mmol}$ versés, tous consommés ; il reste $0{,}300 - 0{,}200 = 0{,}100\ \mathrm{mmol}$ de $\ce{H3O+}$.
- $\ce{Na+}$ spectateur : $0{,}200\ \mathrm{mmol}$, tout ce qui a été versé.
- Faux : $0{,}400\ \mathrm{mmol}$ versés, dont $0{,}300$ consommés : $n(\ce{HO-}) = 0{,}100\ \mathrm{mmol}$.
- $\ce{Cl-}$ spectateur, jamais consommé.
- Faux : il reste les ions spectateurs $\ce{Na+}$ et $\ce{Cl-}$.

::: resultat
Vraies : $0{,}100\ \mathrm{mmol}$ de $\ce{H3O+}$, $0{,}200\ \mathrm{mmol}$ de $\ce{Na+}$, et $\ce{Cl-}$ constant.
:::""",
    },

    # ================================================================ quiz 3 : conductimétrie, exploitation et incertitude
    {
        "id": "c1",
        "figure_corrige": "c1_corrige",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Pente avant l'équivalence",
        "partie": "Titrage avec suivi conductimétrique",
        "enonce": r"On titre de l'acide nitrique $(\ce{H3O+}, \ce{NO3-})$ par la potasse $(\ce{K+}, \ce{HO-})$, avec suivi conductimétrique. Avant l'équivalence, la conductivité :",
        "choix": [
            r"diminue, car des ions $\ce{H3O+}$ sont remplacés par des ions $\ce{K+}$, moins conducteurs.",
            r"augmente, car on ajoute des ions dans le bécher.",
            r"diminue, car les ions $\ce{NO3-}$ disparaissent.",
            r"reste constante, car le nombre d'ions ne change pas.",
        ],
        "bonne": 0,
        "explication": r"""Chaque ion $\ce{HO-}$ versé consomme un ion $\ce{H3O+}$ ($\lambda = 35{,}0$) ; l'ion $\ce{K+}$ qui l'accompagne ($\lambda = 7{,}35$) reste. Le nombre d'ions ne change pas, mais ils conduisent moins bien.

::: resultat
$\sigma$ diminue.
:::

::: attention Erreur fréquente
Compter seulement les ions sans regarder leurs conductivités molaires ioniques.
:::""",
    },
    {
        "id": "c2",
        "figure_corrige": "c2_corrige",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Grand volume d'eau",
        "partie": "Titrage avec suivi conductimétrique",
        "enonce": r"Dans un titrage conductimétrique, on ajoute un grand volume d'eau dans le bécher pour que les points s'alignent sur deux droites.",
        "reponse": True,
        "explication": r"""Avec $200\ \mathrm{mL}$ dans le bécher, les quelques millilitres versés changent à peine le volume : les concentrations, donc $\sigma$, varient de façon affine avec $V$.

::: resultat
Vrai ; l'eau ajoutée ne modifie pas $V_\mathrm{E}$.
:::""",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Intersection des deux droites",
        "partie": "Titrage avec suivi conductimétrique",
        "enonce": r"On titre $V_\mathrm{A} = 10{,}0\ \mathrm{mL}$ d'acide nitrique, additionnés de $190\ \mathrm{mL}$ d'eau, par la potasse à $c_\mathrm{B} = 0{,}100\ \mathrm{mol\cdot L^{-1}}$. Déterminer la concentration $c_\mathrm{A}$ de l'acide, en $\mathrm{mol\cdot L^{-1}}$.",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["0.084"],
        "placeholder": "un nombre",
        "tolerance": 0.002,
        "acceptees": ["0,084", "0,100*8,4/10"],
        "refusees": ["0,119", "0,84", "0,0084", "0,08"],
        "explication": r"""On trace une droite par les points d'avant l'équivalence et une par ceux d'après : elles se coupent en $V_\mathrm{E} = 8{,}4\ \mathrm{mL}$. Puis $c_\mathrm{A}\,V_\mathrm{A} = c_\mathrm{B}\,V_\mathrm{E}$ :

$$c_\mathrm{A} = \frac{0{,}100 \times 8{,}4}{10{,}0}$$

::: resultat
$c_\mathrm{A} = 8{,}4 \times 10^{-2}\ \mathrm{mol\cdot L^{-1}}$.
:::

::: attention Erreur fréquente
Prendre le point le plus bas de la courbe ($8\ \mathrm{mL}$) au lieu de l'intersection des droites, ou ajouter les $190\ \mathrm{mL}$ d'eau à $V_\mathrm{A}$.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "figure_corrige": "c1_corrige",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Justifier les pentes",
        "partie": "Titrage avec suivi conductimétrique",
        "enonce": r"Titrage de l'acide nitrique par la potasse : associer chaque description aux ions concernés.",
        "gauche": [r"Ions qui disparaissent avant l'équivalence", r"Ions qui apparaissent avant l'équivalence",
                   r"Ions qui s'accumulent après l'équivalence", r"Ions en quantité constante du début à la fin"],
        "droite": [r"$\ce{H3O+}$", r"$\ce{K+}$", r"$\ce{K+}$ et $\ce{HO-}$", r"$\ce{NO3-}$"],
        "explication": r"""Réaction support : $\ce{H3O+ + HO- -> 2 H2O}$. Avant l'équivalence, $\ce{HO-}$ est consommé dès qu'il est versé : seul $\ce{K+}$ apparaît, $\ce{H3O+}$ disparaît. Après, plus rien ne réagit : $\ce{K+}$ et $\ce{HO-}$ s'accumulent. $\ce{NO3-}$ est spectateur.

::: resultat
$\ce{H3O+}$ ; $\ce{K+}$ ; $\ce{K+}$ et $\ce{HO-}$ ; $\ce{NO3-}$.
:::

::: attention Erreur fréquente
Croire que les ions $\ce{HO-}$ apparaissent dès le début : ils réagissent tant qu'il reste des ions $\ce{H3O+}$.
:::""",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Incertitude et compatibilité",
        "partie": "Exploiter un titrage et évaluer l'incertitude",
        "enonce": r"Cocher les affirmations **vraies**.",
        "choix": [
            r"L'incertitude relative sur $c_\mathrm{A}$ combine les incertitudes relatives sur $c_\mathrm{B}$, $V_\mathrm{E}$ et $V_\mathrm{A}$.",
            r"Une incertitude-type s'écrit avec un seul chiffre significatif.",
            r"Avec $c = 4{,}85 \times 10^{-2}$, $c_\text{réf} = 5{,}00 \times 10^{-2}$ et $u(c) = 0{,}06 \times 10^{-2}\ \mathrm{mol\cdot L^{-1}}$, le résultat est compatible avec la référence.",
            r"La concentration de la solution titrante doit être connue avec précision.",
            r"Si $u(V_\mathrm{E})$ double, l'incertitude relative sur $c_\mathrm{A}$ double forcément.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""- Somme des carrés des incertitudes relatives, puis racine carrée.
- Règle d'écriture du résultat.
- Faux : $z = \dfrac{|4{,}85 - 5{,}00|}{0{,}06} = 2{,}5 \gt 2$, résultat non compatible.
- Elle intervient dans $c_\mathrm{A} = \dfrac{c_\mathrm{B}\,V_\mathrm{E}}{V_\mathrm{A}}$.
- Faux : les termes s'ajoutent en carrés ; l'incertitude relative augmente, sans doubler.

::: resultat
Vraies : la combinaison des incertitudes relatives, un chiffre significatif, et $c_\mathrm{B}$ connue avec précision.
:::""",
    },
]

# Quiz 4 « Épreuve de synthèse » (consigne du 2026-12-02) : fichier exercice.py, dans le même dossier
import importlib.util as _ilu
from pathlib import Path as _Path
_spec = _ilu.spec_from_file_location("exercice434", _Path(__file__).with_name("exercice.py"))
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
EXERCICE = _mod.EXERCICE

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Solutions commerciales et équivalence",
        "intro": "Titre massique et densité, dilution, réaction support et relation à l'équivalence.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Composition et suivi pH-métrique",
        "intro": "Réactif limitant, quantités au cours du titrage, méthode de la dérivée et indicateurs colorés.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Suivi conductimétrique et incertitude",
        "intro": "Pentes d'une courbe conductimétrique, intersection des droites, incertitude et compatibilité.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
