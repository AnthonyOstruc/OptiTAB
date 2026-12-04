# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Titrages colorimétriques » (notion 482).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Le fixateur photographique : thiosulfate de sodium annoncé à 200 g/L ; dilution 20 fois (5,0 mL → 100,0 mL) ;
V1 = 10,0 mL titrés par le diiode à c2 = 2,50 × 10⁻² mol/L avec empois d'amidon ; VE = 12,4 mL ;
I2 + 2 S2O3²⁻ → 2 I⁻ + S4O6²⁻ ; nE = 0,310 mmol ; n = 0,620 mmol ; c1 = 0,0620 mol/L ; c0 = 1,24 mol/L ;
t0 = 1,24 × 158,1 ≈ 196 g/L ; écart relatif 2,0 % < 5 % : conforme.
Vérifications : verif_quiz.py.
"""

_PR = "Le principe d’un titrage"
_EQ = "L’équivalence"
_CO = "Repérer l’équivalence par un changement de couleur"
_QU = "Exploiter un titrage : contrôle de qualité"

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : le fixateur photographique",
    "intro": "Une épreuve en 8 questions : verrerie, rôle de l'amidon, volume équivalent, relation à l'équivalence, dilution, concentration en masse, conformité et qualité de la mesure.",
    "duree": 30,
    "parties": [_PR, _EQ, _CO, _QU],
    "contexte": r"""Pour développer un film argentique, on utilise un **fixateur** : une solution de thiosulfate de sodium $\ce{Na2S2O3}$. L'étiquette du flacon annonce une concentration en masse de $200\ \mathrm{g\cdot L^{-1}}$. On contrôle cette valeur par un titrage colorimétrique (figure).

- **Dilution** : on verse $5{,}0\ \mathrm{mL}$ de fixateur $S_0$ dans une fiole jaugée de $100{,}0\ \mathrm{mL}$, que l'on complète avec de l'eau distillée : on obtient la solution $S_1$, diluée $20$ fois.
- **Titrage** : on prélève $V_1 = 10{,}0\ \mathrm{mL}$ de $S_1$, on ajoute quelques gouttes d'empois d'amidon, puis on verse à la burette une solution de diiode de concentration $c_2 = 2{,}50 \times 10^{-2}\ \mathrm{mol\cdot L^{-1}}$.
- **Résultat** : le volume équivalent vaut $V_{\mathrm{E}} = 12{,}4\ \mathrm{mL}$.

$$\ce{I2 + 2 S2O3^2- -> 2 I- + S4O6^2-}$$

Données : $M(\ce{Na2S2O3}) = 158{,}1\ \mathrm{g\cdot mol^{-1}}$ ; l'étiquette est jugée conforme si l'écart relatif est inférieur à $5\ \%$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Prélever la prise d'essai",
            "partie": _PR,
            "enonce": r"Pour prélever les $V_1 = 10{,}0\ \mathrm{mL}$ de solution $S_1$ à titrer, on utilise :",
            "choix": [
                r"une pipette jaugée de $10{,}0\ \mathrm{mL}$",
                r"une éprouvette graduée de $25\ \mathrm{mL}$",
                r"la burette graduée de $25\ \mathrm{mL}$",
                "un bécher gradué",
            ],
            "bonne": 0,
            "explication": r"""1. **Précision** : le résultat du titrage est proportionnel à $V_1$ ; ce volume doit être connu très précisément.
2. **Verrerie jaugée** : la pipette jaugée délivre $10{,}0\ \mathrm{mL}$ à environ $0{,}02\ \mathrm{mL}$ près (figure).
3. **Les autres** : éprouvette et bécher sont bien moins précis ; la burette est réservée à la solution titrante.

::: resultat
On prélève la prise d'essai avec une **pipette jaugée** de $10{,}0\ \mathrm{mL}$.
:::

::: attention Erreur fréquente
Prendre une éprouvette graduée « parce qu'elle a des graduations » : elle sert à mesurer un volume approximatif, pas une prise d'essai.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Le rôle de l'empois d'amidon",
            "partie": _CO,
            "enonce": r"Pourquoi ajoute-t-on quelques gouttes d'empois d'amidon dans le bécher ?",
            "choix": [
                "Le premier excès de diiode, très dilué, est à peine jaune ; avec l'amidon, il donne une couleur bleu foncé bien visible",
                "L'amidon accélère la réaction entre le diiode et les ions thiosulfate",
                "L'amidon réagit avec les ions thiosulfate restants",
                "L'amidon rend la réaction support totale",
            ],
            "bonne": 0,
            "explication": r"""1. **Avant l'équivalence** : le diiode versé est aussitôt consommé ; la solution reste incolore.
2. **À l'équivalence** : le premier excès de diiode est en très faible quantité ; sa teinte jaune pâle se voit mal.
3. **Amidon** : il forme avec le diiode une espèce **bleu foncé**, visible même à l'état de traces (figure).

::: resultat
L'amidon rend visible le premier excès de diiode : la solution, incolore, devient bleu foncé et le reste.
:::

::: attention Erreur fréquente
Croire que l'indicateur participe à la réaction de titrage : il ne fait que **signaler** l'équivalence, sans changer $V_{\mathrm{E}}$.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Diiode versé à l'équivalence",
            "partie": _EQ,
            "enonce": r"Quelle quantité de diiode $n_{\mathrm{E}}(\ce{I2})$ a-t-on versée à l'équivalence, en millimoles ?",
            "nature": "nombre",
            "reponses": ["0,310"],
            "acceptees": ["0,310", "0,31", "0,025*12,4"],
            "refusees": ["0,620", "0,62", "3,10", "310", "0,0310", "0,155"],
            "tolerance": 0.003,
            "unite": "mmol",
            "placeholder": "quantité de diiode",
            "explication": r"""1. **Formule** : $n_{\mathrm{E}} = c_2 \times V_{\mathrm{E}}$.
2. **Unités** : avec $c_2$ en $\mathrm{mol\cdot L^{-1}}$ et $V_{\mathrm{E}}$ en mL, on obtient des millimoles.
3. **Calcul** : $n_{\mathrm{E}} = 2{,}50 \times 10^{-2} \times 12{,}4 = 0{,}310\ \mathrm{mmol}$ (figure).

::: resultat
$n_{\mathrm{E}}(\ce{I2}) = 0{,}310\ \mathrm{mmol}$, soit $3{,}10 \times 10^{-4}\ \mathrm{mol}$.
:::

::: attention Erreur fréquente
Multiplier déjà par $2$ à cette étape : le facteur $2$ concerne les ions thiosulfate, pas le diiode versé.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La relation à l'équivalence",
            "partie": _EQ,
            "enonce": r"À l'équivalence, quelle relation lie la quantité $n_1$ d'ions thiosulfate de la prise d'essai et la quantité $n_{\mathrm{E}}$ de diiode versée ?",
            "choix": [
                r"$n_1 = 2\,n_{\mathrm{E}}$",
                r"$n_1 = n_{\mathrm{E}}$",
                r"$n_1 = \dfrac{n_{\mathrm{E}}}{2}$",
                r"$n_1 = 20\,n_{\mathrm{E}}$",
            ],
            "bonne": 0,
            "explication": r"""1. **Équivalence** : les réactifs ont été introduits dans les proportions stœchiométriques.
2. **Nombres stœchiométriques** : $1$ pour $\ce{I2}$, $2$ pour $\ce{S2O3^2-}$ : $\dfrac{n_1}{2} = \dfrac{n_{\mathrm{E}}}{1}$.
3. **Relation** : $n_1 = 2\,n_{\mathrm{E}} = 2 \times 0{,}310 = 0{,}620\ \mathrm{mmol}$ (figure).

::: resultat
$n_1 = 2\,n_{\mathrm{E}}$ : il faut deux ions thiosulfate pour une molécule de diiode.
:::

::: attention Erreur fréquente
Placer le $2$ du mauvais côté ($n_1 = \dfrac{n_{\mathrm{E}}}{2}$) : l'espèce dont le nombre stœchiométrique est le plus grand est celle dont il faut la plus grande quantité.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Concentration du fixateur",
            "partie": _QU,
            "enonce": r"En déduire la concentration $c_0$ en ions thiosulfate du fixateur commercial $S_0$.",
            "nature": "nombre",
            "reponses": ["1,24"],
            "acceptees": ["1,24", "20*0,062", "20*0,0620"],
            "refusees": ["0,0620", "0,062", "0,62", "0,31", "2,48", "0,0031"],
            "tolerance": 0.01,
            "unite": "mol/L",
            "placeholder": "concentration de S0",
            "explication": r"""1. **Solution $S_1$** : $c_1 = \dfrac{n_1}{V_1} = \dfrac{0{,}620\ \mathrm{mmol}}{10{,}0\ \mathrm{mL}} = 0{,}0620\ \mathrm{mol\cdot L^{-1}}$.
2. **Dilution** : $S_1$ est $20$ fois moins concentrée que $S_0$ ($100{,}0 / 5{,}0 = 20$).
3. **Retour à $S_0$** : $c_0 = 20 \times 0{,}0620 = 1{,}24\ \mathrm{mol\cdot L^{-1}}$ (figure).

::: resultat
$c_0 = 1{,}24\ \mathrm{mol\cdot L^{-1}}$.
:::

::: attention Erreur fréquente
S'arrêter à $0{,}0620\ \mathrm{mol\cdot L^{-1}}$ : c'est la concentration de la solution **diluée**, pas celle du flacon.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Concentration en masse",
            "partie": _QU,
            "enonce": r"La concentration en masse $t_0$ en thiosulfate de sodium du fixateur vaut environ :",
            "choix": [
                r"$196\ \mathrm{g\cdot L^{-1}}$",
                r"$98\ \mathrm{g\cdot L^{-1}}$",
                r"$9{,}8\ \mathrm{g\cdot L^{-1}}$",
                r"$1{,}24\ \mathrm{g\cdot L^{-1}}$",
            ],
            "bonne": 0,
            "explication": r"""1. **Relation** : $t_0 = c_0 \times M(\ce{Na2S2O3})$ ; une mole de $\ce{Na2S2O3}$ apporte une mole d'ions thiosulfate.
2. **Calcul** : $t_0 = 1{,}24 \times 158{,}1 \approx 196\ \mathrm{g\cdot L^{-1}}$ (figure).
3. **Les pièges** : $98$ oublie le facteur $2$ ; $9{,}8$ oublie la dilution ; $1{,}24$ confond concentrations molaire et en masse.

::: resultat
$t_0 \approx 196\ \mathrm{g\cdot L^{-1}}$.
:::

::: attention Erreur fréquente
Écrire $t_0 = \dfrac{c_0}{M}$ : une concentration en masse s'obtient en **multipliant** la concentration molaire par la masse molaire.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Conforme ou non ?",
            "partie": _QU,
            "enonce": r"Le fixateur est conforme à son étiquette.",
            "reponse": True,
            "explication": r"""1. **Écart relatif** : $\dfrac{|196 - 200|}{200} = 0{,}020$, soit $2{,}0\ \%$.
2. **Critère** : l'étiquette est jugée conforme si l'écart est inférieur à $5\ \%$.
3. **Conclusion** : $2{,}0\ \% \lt 5\ \%$ : la valeur annoncée est confirmée (figure).

::: resultat
Vrai : l'écart relatif vaut $2{,}0\ \%$, moins que les $5\ \%$ tolérés.
:::

::: attention Erreur fréquente
Conclure « non conforme » parce que $196 \neq 200$ : une mesure n'est jamais exactement égale à la valeur annoncée ; on compare l'**écart relatif** au critère.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "La qualité de la mesure",
            "partie": _QU,
            "enonce": r"Quelles affirmations sur ce titrage sont justes ?",
            "choix": [
                r"Sans dilution, il aurait fallu environ $248\ \mathrm{mL}$ de diiode : la dilution était nécessaire",
                "Noter le volume à la première teinte bleue fugace aurait surestimé la concentration",
                "Ajouter de l'eau distillée dans le bécher avant le titrage ne change pas le volume équivalent",
                r"Une goutte de $0{,}05\ \mathrm{mL}$ représente environ $0{,}4\ \%$ du volume équivalent",
                "L'empois d'amidon est un catalyseur de la réaction de titrage",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Sans dilution** : la prise d'essai contiendrait $20$ fois plus d'ions thiosulfate : $20 \times 12{,}4 = 248\ \mathrm{mL}$, bien plus que la burette : juste.
2. **Teinte fugace** : elle apparaît **avant** l'équivalence ; le volume noté serait trop petit et la concentration **sous-estimée** : faux.
3. **Eau ajoutée** : elle ne change pas la quantité d'ions thiosulfate de la prise d'essai, donc pas $V_{\mathrm{E}}$ : juste.
4. **Une goutte** : $\dfrac{0{,}05}{12{,}4} \approx 0{,}004$, soit $0{,}4\ \%$ : juste (figure).
5. **Amidon** : c'est un indicateur de fin de réaction, pas un catalyseur : faux.

::: resultat
Justes : la dilution était nécessaire ($248\ \mathrm{mL}$ sinon) ; l'eau ajoutée ne change pas $V_{\mathrm{E}}$ ; une goutte pèse environ $0{,}4\ \%$.
:::

::: attention Erreur fréquente
Penser que l'eau ajoutée dans le bécher « dilue la prise d'essai » et change $V_{\mathrm{E}}$ : le titrage dose une **quantité de matière**, que l'eau ne modifie pas.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
