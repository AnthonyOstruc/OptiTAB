# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « Absorbance et dosage par étalonnage » (notion 479).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Bétanine (E162) d'une boisson à la betterave : λmax = 535 nm (vert absorbé → magenta) ; solution mère 80 µmol/L,
étalons 4,0 ; 8,0 ; 16,0 ; 20,0 µmol/L dans des fioles de 100,0 mL (pipettes 5,0 ; 10,0 ; 20,0 ; 25,0 mL) ;
A = 0,24 ; 0,48 ; 0,96 ; 1,20 → k = 0,060 L/µmol, ε = 6,0 × 10⁴ L/mol/cm (cuve 1,00 cm) ; boisson diluée 20 fois,
A = 0,84 → 14,0 µmol/L → 280 µmol/L = 2,80 × 10⁻⁴ mol/L → t ≈ 0,154 g/L (M = 550,5 g/mol) ; boisson pure : A ≈ 16,8.
Vérifications : verif_quiz.py.
"""

_CO = "La couleur d’une solution"
_BL = "Absorbance et loi de Beer-Lambert"
_DS = "Dosage spectrophotométrique par étalonnage"

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : la bétanine d'une boisson",
    "intro": "Une épreuve en 8 questions : couleur, choix de la longueur d'onde, gamme d'étalonnage, droite, dilution et loi de Beer-Lambert.",
    "duree": 30,
    "parties": [_CO, _BL, _DS],
    "contexte": r"""Une boisson à la betterave doit sa couleur à la **bétanine** (colorant E162). Un laboratoire de contrôle dose ce colorant par spectrophotométrie.

- **Spectre** : le spectre d'absorption de la bétanine présente un maximum à $\lambda_{\max} = 535\ \mathrm{nm}$ (figure).
- **Gamme** : à partir d'une solution mère à $c_0 = 80\ \mathrm{\mu mol\cdot L^{-1}}$, on prépare quatre étalons, chacun dans une fiole jaugée de $100{,}0\ \mathrm{mL}$. Absorbances mesurées à $535\ \mathrm{nm}$, dans une cuve de $\ell = 1{,}00\ \mathrm{cm}$ :

| $c$ ($\mathrm{\mu mol\cdot L^{-1}}$) | $4{,}0$ | $8{,}0$ | $16{,}0$ | $20{,}0$ |
| --- | --- | --- | --- | --- |
| $A$ | $0{,}24$ | $0{,}48$ | $0{,}96$ | $1{,}20$ |

- **Échantillon** : la boisson, trop colorée, est diluée $20$ fois ; la solution diluée a une absorbance $A = 0{,}84$.

Données : $M(\text{bétanine}) = 550{,}5\ \mathrm{g\cdot mol^{-1}}$ ; $1\ \mathrm{\mu mol} = 10^{-6}\ \mathrm{mol}$.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Couleur de la boisson",
            "partie": _CO,
            "enonce": r"D'après son spectre, la boisson apparaît :",
            "choix": ["magenta (rouge-violet)", "verte", "jaune", "cyan"],
            "bonne": 0,
            "explication": r"""1. **Couleur absorbée** : $\lambda_{\max} = 535\ \mathrm{nm}$ se situe dans le vert.
2. **Cercle chromatique** : la couleur diamétralement opposée au vert est le magenta (figure).
3. **Contrôle** : c'est bien la couleur rouge-violet du jus de betterave.

::: resultat
La boisson apparaît **magenta** (rouge-violet) : elle absorbe le vert.
:::

::: attention Erreur fréquente
Répondre « verte » : le vert est la couleur **absorbée** ; on voit la couleur complémentaire.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Choisir la longueur d'onde",
            "partie": _BL,
            "enonce": r"Pourquoi règle-t-on le spectrophotomètre à $535\ \mathrm{nm}$ ?",
            "choix": [
                "L'absorbance y est maximale : la mesure est la plus sensible",
                "La bétanine n'absorbe pas à cette longueur d'onde",
                "C'est la longueur d'onde de la couleur de la boisson",
                "La loi de Beer-Lambert n'est valable qu'à cette longueur d'onde",
            ],
            "bonne": 0,
            "explication": r"""1. **Sensibilité** : à $\lambda_{\max}$, une petite variation de concentration donne la plus grande variation d'absorbance.
2. **Précision** : le sommet du spectre est plat ; un léger défaut de réglage de $\lambda$ change peu $A$ (figure).
3. **Les autres choix** : la bétanine absorbe justement à $535\ \mathrm{nm}$ ; la couleur vue est le magenta ; Beer-Lambert vaut à toute longueur d'onde, avec un $\varepsilon$ différent.

::: resultat
On travaille à $\lambda_{\max} = 535\ \mathrm{nm}$, où l'absorbance est **maximale**.
:::

::: attention Erreur fréquente
Croire qu'on mesure à la longueur d'onde de la couleur vue : la couleur vue n'est pas absorbée, l'absorbance y serait faible.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Préparer un étalon",
            "partie": _DS,
            "enonce": r"Quel volume de solution mère faut-il prélever pour préparer l'étalon à $16{,}0\ \mathrm{\mu mol\cdot L^{-1}}$ ?",
            "nature": "nombre",
            "reponses": ["20"],
            "placeholder": "volume",
            "unite": "mL",
            "tolerance": 0.01,
            "acceptees": ["20", "20,0", "16*100/80"],
            "refusees": ["5", "500", "12,8", "0,2"],
            "explication": r"""1. **Conservation du soluté** : $c_0\,V_0 = c\,V_{\mathrm{f}}$, donc $V_0 = \dfrac{c\,V_{\mathrm{f}}}{c_0}$.
2. **Calculer** : $V_0 = \dfrac{16{,}0 \times 100{,}0}{80} = 20{,}0\ \mathrm{mL}$.
3. **Verrerie** : pipette jaugée de $20{,}0\ \mathrm{mL}$, fiole jaugée de $100{,}0\ \mathrm{mL}$ complétée au trait de jauge (figure).

::: resultat
$V_0 = 20{,}0\ \mathrm{mL}$ de solution mère.
:::

::: attention Erreur fréquente
Inverser le rapport ($V_0 = \dfrac{c_0\,V_{\mathrm{f}}}{c} = 500\ \mathrm{mL}$) : on prélèverait plus que le volume de la fiole ; le volume prélevé est toujours **plus petit** que le volume final.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Coefficient directeur",
            "partie": _DS,
            "enonce": r"La droite d'étalonnage $A = k\,c$ a pour coefficient directeur :",
            "choix": [r"$k = 0{,}060\ \mathrm{L\cdot \mu mol^{-1}}$", r"$k = 16{,}7\ \mathrm{\mu mol\cdot L^{-1}}$", r"$k = 0{,}24\ \mathrm{L\cdot \mu mol^{-1}}$", r"$k = 1{,}20\ \mathrm{L\cdot \mu mol^{-1}}$"],
            "bonne": 0,
            "explication": r"""1. **Alignement** : les quatre points sont alignés avec l'origine : $A = k\,c$ (figure).
2. **Calcul** : $k = \dfrac{A}{c} = \dfrac{1{,}20}{20{,}0} = 0{,}060\ \mathrm{L\cdot \mu mol^{-1}}$ ; même résultat avec chaque étalon, par exemple $\dfrac{0{,}24}{4{,}0}$.
3. **Unité** : $A$ est sans unité, $c$ en $\mathrm{\mu mol\cdot L^{-1}}$ : $k$ s'exprime en $\mathrm{L\cdot \mu mol^{-1}}$.

::: resultat
$k = 0{,}060\ \mathrm{L\cdot \mu mol^{-1}}$.
:::

::: attention Erreur fréquente
Calculer $\dfrac{c}{A}$ ($16{,}7$) : le coefficient directeur d'une droite $A = f(c)$ est $\dfrac{A}{c}$, ordonnée sur abscisse.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "Concentration de la solution diluée",
            "partie": _DS,
            "enonce": r"Calculer la concentration en bétanine de la solution **diluée** (absorbance $0{,}84$), en $\mathrm{\mu mol\cdot L^{-1}}$.",
            "nature": "nombre",
            "reponses": ["14"],
            "placeholder": "concentration",
            "unite": "µmol/L",
            "tolerance": 0.05,
            "acceptees": ["14", "14,0", "0,84/0,06"],
            "refusees": ["0,0504", "280", "1,4", "50,4"],
            "explication": r"""1. **Relation** : $A = k\,c$, donc $c = \dfrac{A}{k}$.
2. **Calculer** : $c = \dfrac{0{,}84}{0{,}060} = 14{,}0\ \mathrm{\mu mol\cdot L^{-1}}$ (figure).
3. **Contrôle** : $0{,}84$ est compris entre $0{,}24$ et $1{,}20$ : la mesure est bien dans la gamme d'étalonnage.

::: resultat
Solution diluée : $c = 14{,}0\ \mathrm{\mu mol\cdot L^{-1}}$.
:::

::: attention Erreur fréquente
Multiplier $A$ par $k$ ($0{,}0504$) : sur la droite, on part de l'absorbance (ordonnée) pour remonter à la concentration (abscisse) : on divise par $k$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Concentration de la boisson",
            "partie": _DS,
            "enonce": r"La concentration en bétanine de la boisson elle-même vaut :",
            "choix": [r"$280\ \mathrm{\mu mol\cdot L^{-1}}$", r"$0{,}70\ \mathrm{\mu mol\cdot L^{-1}}$", r"$14{,}0\ \mathrm{\mu mol\cdot L^{-1}}$", r"$16{,}8\ \mathrm{\mu mol\cdot L^{-1}}$"],
            "bonne": 0,
            "explication": r"""1. **Dilution** : la boisson a été diluée $20$ fois ; elle est donc $20$ fois plus concentrée que la solution mesurée.
2. **Calcul** : $c_{\mathrm{boisson}} = 20 \times 14{,}0 = 280\ \mathrm{\mu mol\cdot L^{-1}}$ (figure).
3. **En mol par litre** : $280\ \mathrm{\mu mol\cdot L^{-1}} = 2{,}80 \times 10^{-4}\ \mathrm{mol\cdot L^{-1}}$.

::: resultat
$c_{\mathrm{boisson}} = 280\ \mathrm{\mu mol\cdot L^{-1}} = 2{,}80 \times 10^{-4}\ \mathrm{mol\cdot L^{-1}}$.
:::

::: attention Erreur fréquente
Diviser par $20$ ($0{,}70$) ou oublier la dilution ($14{,}0$) : la concentration lue sur la droite est celle de la solution **diluée**.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "vf",
            "niveau": "Approfondissement",
            "theme": "Retrouver ε",
            "partie": _BL,
            "enonce": r"Avec la cuve de $1{,}00\ \mathrm{cm}$, le coefficient d'absorption molaire de la bétanine à $535\ \mathrm{nm}$ vaut $\varepsilon = 6{,}0 \times 10^{4}\ \mathrm{L\cdot mol^{-1}\cdot cm^{-1}}$.",
            "reponse": True,
            "explication": r"""1. **Identifier** : $A = \varepsilon\,\ell\,c = k\,c$, donc $k = \varepsilon\,\ell$ et $\varepsilon = \dfrac{k}{\ell}$.
2. **Convertir $k$** : $k = 0{,}060\ \mathrm{L\cdot \mu mol^{-1}} = 0{,}060 \times 10^{6}\ \mathrm{L\cdot mol^{-1}} = 6{,}0 \times 10^{4}\ \mathrm{L\cdot mol^{-1}}$ (figure).
3. **Diviser par $\ell$** : $\varepsilon = \dfrac{6{,}0 \times 10^{4}}{1{,}00} = 6{,}0 \times 10^{4}\ \mathrm{L\cdot mol^{-1}\cdot cm^{-1}}$.

::: resultat
Vrai : $\varepsilon = 6{,}0 \times 10^{4}\ \mathrm{L\cdot mol^{-1}\cdot cm^{-1}}$.
:::

::: attention Erreur fréquente
Oublier la conversion des micromoles : par micromole, $k$ vaut $0{,}060$ ; par mole, il est un million de fois plus grand, puisqu'une mole contient $10^{6}$ micromoles.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Bilan du dosage",
            "partie": _DS,
            "enonce": r"Cocher les affirmations justes.",
            "choix": [
                r"Non diluée, la boisson aurait une absorbance d'environ $17$, très loin de la gamme d'étalonnage",
                r"La concentration en masse de bétanine de la boisson vaut environ $0{,}15\ \mathrm{g\cdot L^{-1}}$",
                "On aurait pu mesurer la boisson pure et prolonger la droite",
                "Le blanc se fait avec la boisson non diluée",
                "Les étalons se mesurent du moins concentré au plus concentré",
            ],
            "bonnes": [0, 1, 4],
            "explication": r"""1. **Boisson pure** : $A = 0{,}060 \times 280 = 16{,}8$, soit environ $17$ (figure) : juste.
2. **En masse** : $t = c \times M = 2{,}80 \times 10^{-4} \times 550{,}5 \approx 0{,}154\ \mathrm{g\cdot L^{-1}}$ : juste.
3. **Prolonger** : bien au-delà du dernier étalon ($1{,}20$), la loi n'est plus vérifiée et la mesure n'a pas de sens : faux.
4. **Blanc** : il se fait avec le **solvant** (l'eau), pas avec l'échantillon : faux.
5. **Ordre des mesures** : du moins concentré au plus concentré, pour limiter l'effet des traces de la solution précédente : juste.

::: resultat
Justes : $A \approx 17$ sans dilution ; $t \approx 0{,}15\ \mathrm{g\cdot L^{-1}}$ ; étalons du moins au plus concentré.
:::

::: attention Erreur fréquente
Confondre $\mathrm{\mu mol\cdot L^{-1}}$ et $\mathrm{mol\cdot L^{-1}}$ dans $t = c \times M$ : avec $280$ au lieu de $2{,}80 \times 10^{-4}$, on trouverait plus de $150\ \mathrm{kg}$ par litre.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
