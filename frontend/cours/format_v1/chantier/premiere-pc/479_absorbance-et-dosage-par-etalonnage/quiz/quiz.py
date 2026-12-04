# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Absorbance et dosage par étalonnage » (physique-chimie Première, notion 479).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (spectres, cercle chromatique, droites d'étalonnage, spectrophotomètre, conductimètre).
Vérifications : verif_quiz.py (fractions exactes). Parties = sections I à IV du cours (cours_481.txt).
Données différentes du cours (permanganate 525 nm, bleu brillant 630 nm, chlorophylle, gamme 50-300 µmol/L,
solution mère 500 µmol/L, chlorure de sodium k = 0,126) et des exercices (permanganate, tartrazine 430 nm,
gamme 1,0-6,0 × 10⁻⁴ mol/L, sel d'un bouillon, diiode 450 nm, bleu brillant d'une boisson, eau de mer) :
jaune de quinoléine (E104) 420 nm ; sulfate de cuivre ; ε = 2,4 × 10⁴, A = 0,72 ; cuve de 0,50 cm ; dilution 4 fois ;
A = 2,8 ; solution mère 800 µmol/L, étalon 40 µmol/L ; colorant rouge k = 0,016 L/µmol, A = 0,56 ;
0,64 mS/cm ; chlorure de potassium k = 0,150, σ = 0,57 ; 42 µmol/L dilué 10 fois ; solution d'hydroponie diluée
50 fois, σ = 0,51 ; épreuve : bétanine (E162) d'une boisson à la betterave.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_479", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 479,
    "titre": "Absorbance et dosage par étalonnage",
    "parties": [
        "La couleur d’une solution",
        "Absorbance et loi de Beer-Lambert",
        "Dosage spectrophotométrique par étalonnage",
        "Dosage conductimétrique par étalonnage",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : couleur et absorbance
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Prévoir la couleur à partir du spectre",
        "partie": _P[0],
        "enonce": r"Voici le spectre d'absorption d'une solution de jaune de quinoléine (colorant E104). Cette solution apparaît :",
        "figure": "a1_enonce",
        "choix": ["jaune", "bleue", "violette", "rouge"],
        "bonne": 0,
        "explication": r"""1. **Lire le spectre** : le maximum d'absorption est à $\lambda_{\max} = 420\ \mathrm{nm}$ (figure de l'énoncé).
2. **Couleur absorbée** : vers $420\ \mathrm{nm}$, c'est le violet-bleu.
3. **Couleur perçue** : la couleur diamétralement opposée au bleu sur le cercle chromatique est le jaune (figure).

::: resultat
La solution apparaît **jaune** : elle absorbe le bleu et laisse passer le reste.
:::

::: attention Erreur fréquente
Répondre « bleue » ou « violette » : c'est la couleur **absorbée**, donc justement celle qui ne nous parvient pas.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Couleur absorbée et couleur perçue",
        "partie": _P[0],
        "enonce": r"Une solution de sulfate de cuivre est bleue : elle absorbe donc surtout la lumière bleue.",
        "reponse": False,
        "explication": r"""1. **Ce que l'on voit** : la lumière qui traverse la solution **sans** être absorbée.
2. **Couleur absorbée** : la solution laisse passer le bleu ; elle absorbe donc surtout le rouge-orangé, la couleur opposée sur le cercle chromatique (figure).
3. **Conclusion** : l'affirmation confond couleur perçue et couleur absorbée.

::: resultat
Faux : une solution bleue absorbe surtout le **rouge-orangé** et laisse passer le bleu.
:::

::: attention Erreur fréquente
Croire qu'une solution a la couleur qu'elle absorbe : on voit ce qui **n'est pas** absorbé, c'est-à-dire la couleur complémentaire de la couleur absorbée.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Calculer une concentration avec Beer-Lambert",
        "partie": _P[1],
        "enonce": r"À $420\ \mathrm{nm}$, le jaune de quinoléine a un coefficient d'absorption molaire $\varepsilon = 2{,}4 \times 10^{4}\ \mathrm{L\cdot mol^{-1}\cdot cm^{-1}}$. Une solution placée dans une cuve de $\ell = 1{,}00\ \mathrm{cm}$ a une absorbance $A = 0{,}72$. Calculer sa concentration, en $\mathrm{\mu mol\cdot L^{-1}}$.",
        "nature": "nombre",
        "reponses": ["30"],
        "acceptees": ["30", "30,0"],
        "refusees": ["0,00003", "17280", "3", "300"],
        "tolerance": 0.05,
        "unite": "µmol/L",
        "placeholder": "concentration",
        "explication": r"""1. **Isoler $c$** : $A = \varepsilon\,\ell\,c$, donc $c = \dfrac{A}{\varepsilon\,\ell}$.
2. **Calculer** : $c = \dfrac{0{,}72}{2{,}4 \times 10^{4} \times 1{,}00} = 3{,}0 \times 10^{-5}\ \mathrm{mol\cdot L^{-1}}$ (figure).
3. **Convertir** : $1\ \mathrm{\mu mol} = 10^{-6}\ \mathrm{mol}$, donc $3{,}0 \times 10^{-5}\ \mathrm{mol\cdot L^{-1}} = 30\ \mathrm{\mu mol\cdot L^{-1}}$.

::: resultat
$c = 3{,}0 \times 10^{-5}\ \mathrm{mol\cdot L^{-1}} = 30\ \mathrm{\mu mol\cdot L^{-1}}$.
:::

::: attention Erreur fréquente
Multiplier au lieu de diviser ($0{,}72 \times 2{,}4 \times 10^{4}$) : on trouve une concentration absurde ; $\varepsilon$ et $\ell$ passent au **dénominateur**.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Les unités de la loi de Beer-Lambert",
        "partie": _P[1],
        "enonce": r"Dans la loi de Beer-Lambert $A = \varepsilon\,\ell\,c$, associer chaque grandeur à son unité usuelle.",
        "gauche": [r"L'absorbance $A$", r"Le coefficient d'absorption molaire $\varepsilon$", r"La largeur de cuve $\ell$", r"La concentration $c$"],
        "droite": ["sans unité", r"$\mathrm{L\cdot mol^{-1}\cdot cm^{-1}}$", r"$\mathrm{cm}$", r"$\mathrm{mol\cdot L^{-1}}$"],
        "explication": r"""1. **Absorbance** : c'est un nombre lu sur le spectrophotomètre, sans unité.
2. **Largeur et concentration** : $\ell$ en centimètres, $c$ en moles par litre.
3. **Coefficient** : $\varepsilon = \dfrac{A}{\ell\,c}$ a pour unité $\dfrac{1}{\mathrm{cm} \times \mathrm{mol\cdot L^{-1}}} = \mathrm{L\cdot mol^{-1}\cdot cm^{-1}}$ (figure).

::: resultat
$A$ : sans unité ; $\varepsilon$ : $\mathrm{L\cdot mol^{-1}\cdot cm^{-1}}$ ; $\ell$ : $\mathrm{cm}$ ; $c$ : $\mathrm{mol\cdot L^{-1}}$.
:::

::: attention Erreur fréquente
Donner une unité à l'absorbance, ou prendre $\ell$ en mètres alors que $\varepsilon$ est en $\mathrm{L\cdot mol^{-1}\cdot cm^{-1}}$ : le résultat serait cent fois trop petit.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Ce qui fait varier l'absorbance",
        "partie": _P[1],
        "enonce": r"Une solution diluée d'une espèce colorée a une absorbance $A$ mesurée dans une cuve de $1{,}00\ \mathrm{cm}$. Cocher les affirmations justes.",
        "choix": [
            r"Dans une cuve de $0{,}50\ \mathrm{cm}$, l'absorbance serait $\dfrac{A}{2}$",
            r"Après une dilution par $4$, l'absorbance serait $\dfrac{A}{4}$",
            r"Une absorbance de $2{,}8$ s'exploite directement avec la loi de Beer-Lambert",
            r"Le coefficient $\varepsilon$ dépend de la longueur d'onde",
            r"Une solution d'absorbance $1$ laisse passer la moitié de la lumière",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Cuve** : $A = \varepsilon\,\ell\,c$ est proportionnelle à $\ell$ : $\ell$ divisée par $2$ donne $\dfrac{A}{2}$ : juste.
2. **Dilution** : $c$ divisée par $4$ donne $\dfrac{A}{4}$ : juste.
3. **Domaine de validité** : au-delà de $1{,}5$ à $2$, la loi n'est plus vérifiée ; il faut diluer : faux.
4. **Coefficient** : $\varepsilon$ dépend de l'espèce, du solvant **et** de la longueur d'onde : juste.
5. **Absorbance $1$** : la solution ne laisse passer qu'un **dixième** de la lumière (figure) : faux.

::: resultat
Justes : cuve de $0{,}50\ \mathrm{cm}$ : $\dfrac{A}{2}$ ; dilution par $4$ : $\dfrac{A}{4}$ ; $\varepsilon$ dépend de $\lambda$.
:::

::: attention Erreur fréquente
Croire que $A = 1$ signifie « la moitié de la lumière passe » : $A = 1$ laisse passer $10\ \%$ de la lumière, $A = 2$ seulement $1\ \%$.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : dosage spectrophotométrique
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le rôle du blanc",
        "partie": _P[2],
        "enonce": r"Avant les mesures, on « fait le blanc » du spectrophotomètre. Cela consiste à :",
        "choix": [
            "placer une cuve remplie de solvant seul et régler l'appareil pour qu'il affiche $A = 0$",
            "placer la solution la plus concentrée et régler l'appareil pour qu'il affiche $A = 1$",
            "nettoyer les cuves à l'eau distillée",
            "mesurer la solution à doser sans cuve",
        ],
        "bonne": 0,
        "explication": r"""1. **But** : la cuve et le solvant absorbent un peu de lumière ; on veut mesurer **seulement** l'absorbance de l'espèce dosée.
2. **Réglage** : avec une cuve de solvant seul, l'appareil est réglé pour afficher $A = 0$ (figure).
3. **Conséquence** : les absorbances s'ajoutent ; une fois le blanc fait, l'appareil retranche la part de la cuve et du solvant.

::: resultat
Faire le blanc : cuve remplie de **solvant seul**, réglage à $A = 0$.
:::

::: attention Erreur fréquente
Faire le blanc avec la solution à doser : l'appareil afficherait alors $A = 0$ pour elle, et toute la mesure serait faussée.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Proportionnalité",
        "partie": _P[1],
        "enonce": r"Pour une solution diluée, mesurée à la même longueur d'onde et dans la même cuve, doubler la concentration double l'absorbance.",
        "reponse": True,
        "explication": r"""1. **Loi** : à $\lambda$ et $\ell$ fixées, $A = k\,c$ avec $k = \varepsilon\,\ell$.
2. **Proportionnalité** : si $c$ devient $2c$, alors $A$ devient $k \times 2c = 2A$ (figure).
3. **Condition** : la solution doit rester diluée, dans le domaine où la loi est vérifiée.

::: resultat
Vrai : l'absorbance est proportionnelle à la concentration.
:::

::: attention Erreur fréquente
Oublier la condition « solution diluée » : pour une solution trop concentrée, les points s'écartent de la droite et le doublement n'est plus vérifié.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Préparer un étalon",
        "partie": _P[2],
        "enonce": r"On dispose d'une solution mère à $c_0 = 800\ \mathrm{\mu mol\cdot L^{-1}}$. Quel volume faut-il prélever pour préparer $100{,}0\ \mathrm{mL}$ d'étalon à $40\ \mathrm{\mu mol\cdot L^{-1}}$ ?",
        "nature": "nombre",
        "reponses": ["5"],
        "acceptees": ["5", "5,0", "5,00", "40*100/800"],
        "refusees": ["20", "2000", "0,05", "320"],
        "tolerance": 0.01,
        "unite": "mL",
        "placeholder": "volume",
        "explication": r"""1. **Conservation du soluté** : $c_0\,V_0 = c\,V_{\mathrm{f}}$, donc $V_0 = \dfrac{c\,V_{\mathrm{f}}}{c_0}$.
2. **Calculer** : $V_0 = \dfrac{40 \times 100{,}0}{800} = 5{,}0\ \mathrm{mL}$ ; les concentrations ont la même unité, le volume sort en $\mathrm{mL}$.
3. **Verrerie** : pipette jaugée de $5{,}0\ \mathrm{mL}$, puis fiole jaugée de $100{,}0\ \mathrm{mL}$ complétée au trait de jauge (figure).

::: resultat
$V_0 = 5{,}0\ \mathrm{mL}$ de solution mère.
:::

::: attention Erreur fréquente
Donner le facteur de dilution ($\dfrac{800}{40} = 20$) au lieu du volume : le facteur dit combien de fois on dilue, le volume se calcule ensuite : $\dfrac{100{,}0}{20} = 5{,}0\ \mathrm{mL}$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Les étapes d'un dosage spectrophotométrique",
        "partie": _P[2],
        "enonce": r"Remettre dans l'ordre les étapes d'un dosage spectrophotométrique par étalonnage.",
        "etapes": [
            "Préparer une gamme d'étalons par dilution d'une solution mère",
            r"Régler le spectrophotomètre à $\lambda_{\max}$ et faire le blanc",
            "Mesurer l'absorbance des étalons, du moins concentré au plus concentré",
            r"Tracer la droite d'étalonnage $A = f(c)$",
            r"Mesurer l'absorbance de l'échantillon et en déduire $c = \dfrac{A}{k}$",
        ],
        "explication": r"""1. **Préparer** : les étalons se font avec pipettes et fioles jaugées.
2. **Régler** : longueur d'onde $\lambda_{\max}$, puis blanc avec le solvant.
3. **Mesurer et tracer** : les étalons, du moins au plus concentré, donnent la droite d'étalonnage (figure).
4. **Doser** : l'échantillon est mesuré dans les **mêmes conditions**, puis $c = \dfrac{A}{k}$.

::: resultat
Gamme, réglage et blanc, mesures des étalons, droite d'étalonnage, mesure de l'échantillon.
:::

::: attention Erreur fréquente
Mesurer l'échantillon avant d'avoir fait le blanc, ou à une autre longueur d'onde que les étalons : il ne peut plus être comparé à la droite.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Exploiter une droite d'étalonnage",
        "partie": _P[2],
        "enonce": r"La figure donne la droite d'étalonnage d'un colorant rouge, mesurée à sa longueur d'onde $\lambda_{\max}$ avec cinq étalons de $10$ à $50\ \mathrm{\mu mol\cdot L^{-1}}$. Cocher les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"Le coefficient directeur vaut $k = 1{,}6 \times 10^{-2}\ \mathrm{L\cdot \mu mol^{-1}}$",
            r"Un échantillon d'absorbance $1{,}20$ a une concentration de $75\ \mathrm{\mu mol\cdot L^{-1}}$, lue en prolongeant la droite",
            r"Un échantillon d'absorbance $0{,}56$ a une concentration de $35\ \mathrm{\mu mol\cdot L^{-1}}$",
            r"La droite ne doit pas passer par l'origine",
            r"Une solution à $25\ \mathrm{\mu mol\cdot L^{-1}}$ aurait une absorbance de $0{,}40$",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Coefficient directeur** : $k = \dfrac{0{,}80}{50} = 0{,}016 = 1{,}6 \times 10^{-2}\ \mathrm{L\cdot \mu mol^{-1}}$ : juste.
2. **Hors gamme** : $1{,}20$ dépasse l'absorbance du dernier étalon ($0{,}80$) ; on ne prolonge pas la droite, on dilue l'échantillon : faux.
3. **Lecture** : $c = \dfrac{0{,}56}{0{,}016} = 35\ \mathrm{\mu mol\cdot L^{-1}}$ (figure) : juste.
4. **Origine** : sans colorant, $A = 0$ (le blanc est fait) ; la droite passe par l'origine, comme le prévoit Beer-Lambert : faux.
5. **Calcul** : $A = 0{,}016 \times 25 = 0{,}40$ : juste.

::: resultat
Justes : $k = 1{,}6 \times 10^{-2}\ \mathrm{L\cdot \mu mol^{-1}}$ ; $A = 0{,}56$ donne $35\ \mathrm{\mu mol\cdot L^{-1}}$ ; $25\ \mathrm{\mu mol\cdot L^{-1}}$ donne $A = 0{,}40$.
:::

::: attention Erreur fréquente
Prolonger la droite au-delà du dernier étalon : rien ne garantit que la loi y est encore vérifiée ; on dilue l'échantillon pour revenir dans la gamme.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : conductimétrie et choix de la méthode
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Unités de conductivité",
        "partie": _P[3],
        "enonce": r"Une eau a une conductivité $\sigma = 0{,}64\ \mathrm{mS\cdot cm^{-1}}$. En $\mathrm{S\cdot m^{-1}}$, cela fait :",
        "choix": [r"$0{,}064\ \mathrm{S\cdot m^{-1}}$", r"$6{,}4\ \mathrm{S\cdot m^{-1}}$", r"$64\ \mathrm{S\cdot m^{-1}}$", r"$6{,}4 \times 10^{-4}\ \mathrm{S\cdot m^{-1}}$"],
        "bonne": 0,
        "explication": r"""1. **Préfixes** : $1\ \mathrm{mS} = 10^{-3}\ \mathrm{S}$ et $1\ \mathrm{cm} = 10^{-2}\ \mathrm{m}$.
2. **Conversion** : $1\ \mathrm{mS\cdot cm^{-1}} = \dfrac{10^{-3}\ \mathrm{S}}{10^{-2}\ \mathrm{m}} = 0{,}1\ \mathrm{S\cdot m^{-1}}$ (figure).
3. **Calcul** : $\sigma = 0{,}64 \times 0{,}1 = 0{,}064\ \mathrm{S\cdot m^{-1}}$.

::: resultat
$\sigma = 0{,}064\ \mathrm{S\cdot m^{-1}}$.
:::

::: attention Erreur fréquente
Ne convertir que les millisiemens ($6{,}4 \times 10^{-4}$) en oubliant que le centimètre est au **dénominateur** : diviser par $10^{-2}\ \mathrm{m}$ revient à multiplier par $100$.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Concentration par conductimétrie",
        "partie": _P[3],
        "enonce": r"Pour des solutions diluées de chlorure de potassium à $25\ ^\circ\mathrm{C}$, l'étalonnage donne $\sigma = k\,c$ avec $k = 0{,}150\ \mathrm{mS\cdot cm^{-1}}$ par $\mathrm{mmol\cdot L^{-1}}$. Une solution de chlorure de potassium mesurée à $25\ ^\circ\mathrm{C}$ affiche la valeur de la figure. Calculer sa concentration, en $\mathrm{mmol\cdot L^{-1}}$.",
        "figure": "c2_enonce",
        "nature": "nombre",
        "reponses": ["3,8"],
        "acceptees": ["3,8", "3,80", "0,57/0,15"],
        "refusees": ["0,0855", "0,26", "85,5", "38"],
        "tolerance": 0.01,
        "unite": "mmol/L",
        "placeholder": "concentration",
        "explication": r"""1. **Relation** : $\sigma = k\,c$, donc $c = \dfrac{\sigma}{k}$.
2. **Calculer** : $c = \dfrac{0{,}57}{0{,}150} = 3{,}8\ \mathrm{mmol\cdot L^{-1}}$ (figure).
3. **Conditions** : même soluté et même température ($25\ ^\circ\mathrm{C}$) que l'étalonnage : la droite s'applique.

::: resultat
$c = 3{,}8\ \mathrm{mmol\cdot L^{-1}}$.
:::

::: attention Erreur fréquente
Multiplier $\sigma$ par $k$ ($0{,}0855$) : $k$ est la conductivité **par** $\mathrm{mmol\cdot L^{-1}}$ ; pour retrouver la concentration, on divise.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Tenir compte d'une dilution",
        "partie": _P[2],
        "enonce": r"Un échantillon trop concentré est dilué $10$ fois avant la mesure ; la droite d'étalonnage donne $42\ \mathrm{\mu mol\cdot L^{-1}}$ pour la solution diluée. L'échantillon a donc une concentration de $4{,}2\ \mathrm{\mu mol\cdot L^{-1}}$.",
        "reponse": False,
        "explication": r"""1. **Ce que donne la droite** : la concentration de la solution **diluée**, celle qui était dans la cuve.
2. **Dilution** : l'échantillon est $10$ fois plus concentré que la solution diluée (figure).
3. **Calcul** : $c_{\mathrm{échantillon}} = 10 \times 42 = 420\ \mathrm{\mu mol\cdot L^{-1}}$.

::: resultat
Faux : l'échantillon a une concentration de $420\ \mathrm{\mu mol\cdot L^{-1}}$.
:::

::: attention Erreur fréquente
Diviser par le facteur de dilution au lieu de multiplier : l'échantillon de départ est toujours **plus** concentré que la solution diluée mesurée.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Approfondissement",
        "theme": "Choisir la méthode de dosage",
        "partie": _P[3],
        "enonce": r"Associer chaque espèce à doser à la méthode qui convient.",
        "gauche": ["Un colorant alimentaire bleu", "Du chlorure de potassium dissous dans une eau", "Des ions fer(III), presque incolores", "Une saumure très salée"],
        "droite": [
            r"Spectrophotométrie, à $\lambda_{\max}$",
            "Conductimétrie",
            "Formation d'un complexe coloré, puis spectrophotométrie",
            "Dilution, puis conductimétrie",
        ],
        "explication": r"""1. **Espèce colorée** : le colorant absorbe la lumière : spectrophotométrie à $\lambda_{\max}$.
2. **Ions incolores** : le chlorure de potassium donne des ions qui conduisent le courant : conductimétrie.
3. **Rendre dosable** : les ions fer(III) forment avec les ions thiocyanate un complexe rouge, que l'on dose par spectrophotométrie.
4. **Trop concentré** : la saumure sort du domaine où $\sigma = k\,c$ ; on la dilue d'abord (figure).

::: resultat
Colorant : spectrophotométrie ; chlorure de potassium : conductimétrie ; fer(III) : complexe coloré puis spectrophotométrie ; saumure : dilution puis conductimétrie.
:::

::: attention Erreur fréquente
Vouloir doser une espèce incolore par spectrophotométrie sans la transformer d'abord : une espèce qui n'absorbe pas dans le visible donne $A \approx 0$ quelle que soit sa concentration.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un dosage conductimétrique complet",
        "partie": _P[3],
        "enonce": r"Une solution nutritive pour culture hors sol (hydroponie) contient du chlorure de potassium. On la dilue $50$ fois ; à $25\ ^\circ\mathrm{C}$, la solution diluée a une conductivité $\sigma = 0{,}51\ \mathrm{mS\cdot cm^{-1}}$. Étalonnage à $25\ ^\circ\mathrm{C}$ : $k = 0{,}150\ \mathrm{mS\cdot cm^{-1}}$ par $\mathrm{mmol\cdot L^{-1}}$ ; $M(\ce{KCl}) = 74{,}6\ \mathrm{g\cdot mol^{-1}}$. Cocher les affirmations justes.",
        "choix": [
            r"La dilution est inutile : $\sigma = k\,c$ est valable à toute concentration",
            r"La solution diluée a une concentration de $3{,}4\ \mathrm{mmol\cdot L^{-1}}$",
            r"La solution nutritive a une concentration de $0{,}17\ \mathrm{mol\cdot L^{-1}}$",
            r"Mesurer à $30\ ^\circ\mathrm{C}$ avec l'étalonnage fait à $25\ ^\circ\mathrm{C}$ ne change rien",
            r"La concentration en masse de la solution nutritive vaut environ $13\ \mathrm{g\cdot L^{-1}}$",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Dilution** : la relation $\sigma = k\,c$ n'est valable que pour des solutions **diluées** : faux.
2. **Solution diluée** : $c = \dfrac{0{,}51}{0{,}150} = 3{,}4\ \mathrm{mmol\cdot L^{-1}}$ : juste.
3. **Solution nutritive** : $50 \times 3{,}4 = 170\ \mathrm{mmol\cdot L^{-1}} = 0{,}17\ \mathrm{mol\cdot L^{-1}}$ (figure) : juste.
4. **Température** : $k$ dépend de la température ; étalonnage et mesure doivent se faire à la même température : faux.
5. **En masse** : $t = c \times M = 0{,}17 \times 74{,}6 \approx 12{,}7$, soit environ $13\ \mathrm{g\cdot L^{-1}}$ : juste.

::: resultat
Justes : $3{,}4\ \mathrm{mmol\cdot L^{-1}}$ (diluée) ; $0{,}17\ \mathrm{mol\cdot L^{-1}}$ (solution nutritive) ; environ $13\ \mathrm{g\cdot L^{-1}}$.
:::

::: attention Erreur fréquente
S'arrêter à la concentration lue sur la droite ($3{,}4\ \mathrm{mmol\cdot L^{-1}}$) : c'est celle de la solution diluée ; il faut multiplier par le facteur de dilution $50$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Couleur et absorbance",
        "intro": "Couleur perçue et couleur absorbée, loi de Beer-Lambert, unités, ce qui fait varier l'absorbance.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Le dosage spectrophotométrique",
        "intro": "Le blanc, la proportionnalité, préparer un étalon, les étapes du dosage, lire une droite d'étalonnage.",
        "duree": 8,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Conductimétrie et choix de la méthode",
        "intro": "Unités de conductivité, concentration par conductimétrie, facteur de dilution, choisir la méthode, un dosage complet.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
