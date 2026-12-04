# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Travail et énergie cinétique » (physique-chimie Première, notion 492).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (énergies cinétiques, travaux F AB cos α, travaux du poids,
théorème de l'énergie cinétique, distances de freinage, programmes Python EXÉCUTÉS). Parties = sections I à V du cours
(cours_494.txt) ; 5 parties → quiz _P[0:2], _P[2:4], _P[3:5].
Situations différentes du cours et des exercices : scooter, train, poussette, péniche halée, livre, immeuble, plongeuse,
skateur, moto, pierre de curling, fontaine, tyrolienne ; épreuve : un wagon de montagnes russes.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_492", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 492,
    "titre": "Travail et énergie cinétique",
    "parties": [
        "L’énergie cinétique",
        "Le travail d’une force constante",
        "Le travail du poids",
        "Le théorème de l’énergie cinétique",
        "Calculer des vitesses avec Python",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : énergie cinétique et travail d'une force
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L'énergie cinétique d'un scooter",
        "partie": _P[0],
        "enonce": r"Un scooter de $150$ kg, conducteur compris, roule à $54\ \mathrm{km \cdot h^{-1}}$. Quelle est son énergie cinétique ?",
        "choix": [r"$2{,}2 \times 10^{5}$ J", r"$1{,}7 \times 10^{4}$ J", r"$1{,}1 \times 10^{3}$ J", r"$3{,}4 \times 10^{4}$ J"],
        "bonne": 1,
        "explication": r"""1. **Conversion** : $v = \dfrac{54}{3{,}6} = 15\ \mathrm{m \cdot s^{-1}}$.
2. **Carré de la vitesse** : $v^2 = 15^2 = 225\ \mathrm{m^2 \cdot s^{-2}}$.
3. **Énergie cinétique** : $E_c = \dfrac{1}{2} \times 150 \times 225 \approx 1{,}7 \times 10^{4}\ \mathrm{J}$ (figure).

::: resultat
$E_c \approx 1{,}7 \times 10^{4}$ J (exactement $16\,875$ J).
:::

::: attention Erreur fréquente
Garder la vitesse en $\mathrm{km \cdot h^{-1}}$ : $\dfrac{1}{2} \times 150 \times 54^2 \approx 2{,}2 \times 10^{5}$ J, environ $13$ fois trop.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Vitesse divisée par deux",
        "partie": _P[0],
        "enonce": r"Un train ralentit : sa vitesse est divisée par $2$. Son énergie cinétique est alors divisée par $4$.",
        "reponse": True,
        "explication": r"""1. **Expression** : $E_c = \dfrac{1}{2} m v^2$ : l'énergie cinétique est proportionnelle au **carré** de la vitesse.
2. **Nouvelle vitesse** : $v' = \dfrac{v}{2}$, donc $v'^2 = \dfrac{v^2}{4}$.
3. **Conclusion** : la masse du train ne change pas, donc $E_c' = \dfrac{1}{2} m \dfrac{v^2}{4} = \dfrac{E_c}{4}$ (figure).

::: resultat
Vrai : vitesse divisée par $2$, énergie cinétique divisée par $2^2 = 4$.
:::

::: attention Erreur fréquente
Croire l'énergie cinétique proportionnelle à la vitesse : elle ne serait alors divisée que par $2$.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le travail pour pousser une poussette",
        "partie": _P[1],
        "enonce": r"Sur un chemin horizontal, une personne pousse une poussette sur $40$ m avec une force constante de $50$ N, dirigée vers l'avant et inclinée de $25°$ vers le bas par rapport à l'horizontale (figure). Quel est le travail de cette force ? Donner le résultat en kilojoules.",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["1,8"],
        "acceptees": ["1,8", "1,81", "1,80"],
        "refusees": ["2,0", "2", "0,85", "0,8"],
        "tolerance": 0.05,
        "unite": "kJ",
        "placeholder": "travail",
        "explication": r"""1. **Angle** : le déplacement est horizontal ; la force fait avec lui un angle $\alpha = 25°$.
2. **Travail** : $W = F \times AB \times \cos\alpha = 50 \times 40 \times \cos 25° \approx 1\,813$ J.
3. **Conversion et signe** : $W \approx 1{,}8$ kJ ; $\alpha < 90°$ : travail moteur. La composante verticale $F \sin 25°$, qui appuie la poussette sur le sol, ne travaille pas (figure).

::: resultat
$W \approx 1{,}8$ kJ : travail moteur.
:::

::: attention Erreur fréquente
Utiliser $\sin 25°$ ($0{,}85$ kJ) : c'est la composante **parallèle** au déplacement, $F \cos\alpha$, qui travaille.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Angle et signe du travail",
        "partie": _P[1],
        "enonce": r"Une force constante de valeur $F$ s'exerce pendant un déplacement rectiligne $AB$. Associer chaque angle $\alpha$ entre la force et le déplacement au travail obtenu.",
        "gauche": [r"$\alpha = 0°$", r"$\alpha = 60°$", r"$\alpha = 90°$", r"$\alpha = 180°$"],
        "droite": [
            r"$W = F \times AB$ : travail moteur maximal",
            r"$W = 0{,}5 \times F \times AB$ : travail moteur",
            r"$W = 0$ : travail nul",
            r"$W = -F \times AB$ : travail résistant",
        ],
        "explication": r"""1. **Formule** : $W = F \times AB \times \cos\alpha$.
2. **Cosinus** : $\cos 0° = 1$, $\cos 60° = 0{,}5$, $\cos 90° = 0$, $\cos 180° = -1$.
3. **Signe** : positif pour $\alpha < 90°$ (moteur), nul pour $\alpha = 90°$, négatif au-delà (résistant) (figure).

::: resultat
$0°$ : $F \times AB$ ; $60°$ : $0{,}5 \times F \times AB$ ; $90°$ : $0$ ; $180°$ : $-F \times AB$.
:::

::: attention Erreur fréquente
Penser qu'une force perpendiculaire au déplacement « aide un peu » : son travail est exactement nul.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une péniche tirée par un cheval",
        "partie": _P[1],
        "enonce": r"Sur un canal, un cheval tire une péniche depuis le chemin de halage (vue de dessus, figure). La corde exerce sur la péniche une force $\vec T$ de valeur $1\,500$ N, qui fait un angle de $20°$ avec la direction du canal ; l'eau exerce une force de résistance $\vec f$ de valeur $1\,300$ N, opposée au déplacement. La péniche avance en ligne droite de $AB = 40$ m. Quelles affirmations sont justes ?",
        "figure": "a5_enonce",
        "choix": [
            r"Le travail de $\vec T$ vaut environ $5{,}6 \times 10^{4}$ J",
            r"Le travail de $\vec T$ vaut $1\,500 \times 40 = 6{,}0 \times 10^{4}$ J",
            r"Le travail de $\vec f$ vaut $-5{,}2 \times 10^{4}$ J",
            "Le poids de la péniche a un travail résistant",
            r"La somme des travaux de ces forces vaut environ $4{,}4 \times 10^{3}$ J",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Traction** : $W(\vec T) = 1\,500 \times 40 \times \cos 20° \approx 5{,}6 \times 10^{4}$ J : juste ; sans le cosinus, $6{,}0 \times 10^{4}$ J est faux.
2. **Résistance de l'eau** : opposée au déplacement ($\alpha = 180°$), $W(\vec f) = -1\,300 \times 40 = -5{,}2 \times 10^{4}\ \mathrm{J}$ : juste.
3. **Poids** : vertical, il est perpendiculaire au déplacement horizontal : son travail est nul, ni moteur ni résistant : faux.
4. **Somme** : $5{,}64 \times 10^{4} - 5{,}2 \times 10^{4} \approx 4{,}4 \times 10^{3}$ J : juste (figure).

::: resultat
Justes : $W(\vec T) \approx 5{,}6 \times 10^{4}$ J, $W(\vec f) = -5{,}2 \times 10^{4}$ J, somme $\approx 4{,}4 \times 10^{3}$ J.
:::

::: attention Erreur fréquente
Oublier le signe moins du travail de la résistance de l'eau : on trouverait une somme de $1{,}1 \times 10^{5}$ J, bien trop grande.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : travail du poids et théorème
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un livre qui tombe d'une étagère",
        "partie": _P[2],
        "enonce": r"Un livre de $1{,}2$ kg tombe d'une étagère située à $1{,}8$ m du sol sur un bureau de $0{,}60$ m de haut. Quel est le travail de son poids pendant la chute ? ($g = 9{,}8\ \mathrm{N \cdot kg^{-1}}$)",
        "choix": [r"$-14$ J", r"$+14$ J", r"$+21$ J", r"$+7{,}1$ J"],
        "bonne": 1,
        "explication": r"""1. **Altitudes** : axe $(Oz)$ vers le haut, origine au sol : $z_A = 1{,}8$ m (étagère) et $z_B = 0{,}60$ m (bureau).
2. **Travail du poids** : $W = m g (z_A - z_B) = 1{,}2 \times 9{,}8 \times (1{,}8 - 0{,}60) \approx 14$ J.
3. **Signe** : le livre descend, le travail de son poids est moteur, donc positif (figure).

::: resultat
$W(\vec P) \approx +14$ J : travail moteur.
:::

::: attention Erreur fréquente
Utiliser la hauteur de l'étagère seule ($1{,}8$ m) : on trouve $21$ J, ce qui correspond à une chute jusqu'au sol.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Escalier ou ascenseur",
        "partie": _P[2],
        "enonce": r"Une personne monte du rez-de-chaussée au cinquième étage d'un immeuble. Le travail de son poids n'est pas le même selon qu'elle prend l'escalier, plus long, ou l'ascenseur.",
        "reponse": False,
        "explication": r"""1. **Expression** : $W(\vec P) = m g (z_A - z_B)$ ne dépend que des altitudes de départ et d'arrivée.
2. **Deux trajets** : par l'escalier comme par l'ascenseur, la personne part de la même altitude $z_A$ et arrive à la même altitude $z_B$.
3. **Conclusion** : le travail du poids est le même, résistant dans les deux cas : le poids est une force conservative (figure).

::: resultat
Faux : le travail du poids ne dépend pas du chemin suivi.
:::

::: attention Erreur fréquente
Utiliser la longueur du trajet au lieu de la différence d'altitude : pour le poids, seule la dénivellation compte.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La vitesse d'une plongeuse",
        "partie": _P[3],
        "enonce": r"Une plongeuse se laisse tomber, sans vitesse initiale, de la plate-forme de $10$ m d'une piscine. Avec quelle vitesse atteint-elle l'eau ? On néglige les frottements de l'air ($g = 9{,}8\ \mathrm{N \cdot kg^{-1}}$).",
        "nature": "nombre",
        "reponses": ["14"],
        "acceptees": ["14", "14,0"],
        "refusees": ["196", "9,9", "98"],
        "tolerance": 0.2,
        "unite": "m/s",
        "placeholder": "vitesse",
        "explication": r"""1. **Bilan** : seul le poids travaille ; au départ, $E_c(A) = 0$.
2. **Théorème** : $\dfrac{1}{2} m v^2 - 0 = m g h$, donc $v = \sqrt{2 g h}$ : la masse se simplifie.
3. **Calcul** : $v = \sqrt{2 \times 9{,}8 \times 10} = \sqrt{196} = 14\ \mathrm{m \cdot s^{-1}}$, environ $50\ \mathrm{km \cdot h^{-1}}$ (figure).

::: resultat
$v = 14\ \mathrm{m \cdot s^{-1}}$.
:::

::: attention Erreur fréquente
Oublier la racine carrée : $2 g h = 196$ est le carré de la vitesse, pas la vitesse.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "La méthode du théorème de l'énergie cinétique",
        "partie": _P[3],
        "enonce": r"On veut calculer la vitesse d'un objet en bas d'une pente avec le théorème de l'énergie cinétique. Remettre dans l'ordre les étapes de la méthode.",
        "etapes": [
            "Définir le système et le référentiel, puis faire le bilan de toutes les forces sur un schéma",
            r"Calculer le travail de chaque force entre $A$ et $B$, avec son signe",
            r"Écrire $E_c(B) - E_c(A) = \sum W_{AB}(\vec F_i)$",
            r"Isoler la vitesse en $B$, puis vérifier son unité et son ordre de grandeur",
        ],
        "explication": r"""1. **Bilan des forces** : on ne peut calculer les travaux qu'après avoir listé toutes les forces, même celles dont le travail est nul.
2. **Travaux** : chacun avec son signe : positif s'il est moteur, négatif s'il est résistant.
3. **Théorème** : la variation de l'énergie cinétique, « état final moins état initial », est égale à la somme des travaux.
4. **Résolution** : on isole $v_B$, puis on vérifie l'unité et la vraisemblance du résultat (figure).

::: resultat
Bilan des forces, travaux, théorème, calcul de la vitesse.
:::

::: attention Erreur fréquente
Écrire le théorème avant d'avoir fait le bilan des forces : on oublie alors facilement une force, souvent les frottements.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un skateur sur une rampe",
        "partie": _P[3],
        "enonce": r"Un jeune skateur de $40$ kg, planche comprise, part sans vitesse du haut $A$ d'une rampe et arrive en bas $B$, $3{,}0$ m plus bas, à $7{,}0\ \mathrm{m \cdot s^{-1}}$ (figure). Quelles affirmations sont justes ? ($g = 9{,}8\ \mathrm{N \cdot kg^{-1}}$)",
        "figure": "b5_enonce",
        "choix": [
            r"Le travail du poids vaut $1\,176$ J",
            r"L'énergie cinétique en $B$ vaut $980$ J",
            r"Les frottements ont un travail de $+196$ J",
            r"Sans frottements, il arriverait en $B$ à environ $7{,}7\ \mathrm{m \cdot s^{-1}}$",
            "La réaction normale de la rampe a un travail moteur",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Poids** : $W(\vec P) = m g (z_A - z_B) = 40 \times 9{,}8 \times 3{,}0 = 1\,176$ J : juste.
2. **Énergie cinétique en $B$** : $E_c(B) = \dfrac{1}{2} \times 40 \times 7{,}0^2 = 980$ J : juste.
3. **Frottements** : le théorème donne $W(\vec f) = E_c(B) - E_c(A) - W(\vec P) = 980 - 0 - 1\,176 = -196$ J : $+196$ J est faux ; la réaction normale, perpendiculaire à la rampe, ne travaille pas : faux.
4. **Sans frottements** : $v = \sqrt{2 g h} = \sqrt{2 \times 9{,}8 \times 3{,}0} \approx 7{,}7\ \mathrm{m \cdot s^{-1}}$ : juste (figure).

::: resultat
Justes : $W(\vec P) = 1\,176$ J, $E_c(B) = 980$ J, $7{,}7\ \mathrm{m \cdot s^{-1}}$ sans frottements.
:::

::: attention Erreur fréquente
Donner un travail positif aux frottements : ils prélèvent de l'énergie, leur travail est toujours négatif.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : théorème et programmes
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La distance de freinage d'une moto",
        "partie": _P[3],
        "enonce": r"Une moto freine toujours avec la même force constante. Lancée à $30\ \mathrm{km \cdot h^{-1}}$, elle s'arrête sur $6{,}0$ m. Sur quelle distance s'arrête-t-elle si elle roule à $60\ \mathrm{km \cdot h^{-1}}$ ?",
        "choix": [r"$12$ m", r"$18$ m", r"$24$ m", r"$48$ m"],
        "bonne": 2,
        "explication": r"""1. **Théorème** : jusqu'à l'arrêt, $0 - \dfrac{1}{2} m v^2 = -f \times d$ (le poids et la réaction ne travaillent pas), donc $d = \dfrac{m v^2}{2 f}$.
2. **Proportionnalité** : à force égale, $d$ est proportionnelle à $v^2$ ; la vitesse est multipliée par $2$, la distance par $2^2 = 4$.
3. **Calcul** : $d = 4 \times 6{,}0 = 24$ m (figure).

::: resultat
$d = 24$ m.
:::

::: attention Erreur fréquente
Croire la distance proportionnelle à la vitesse : on trouverait $12$ m, deux fois trop peu.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Ce que donne le théorème",
        "partie": _P[3],
        "enonce": r"Le théorème de l'énergie cinétique permet de calculer la durée d'un freinage.",
        "reponse": False,
        "explication": r"""1. **Énoncé** : $E_c(B) - E_c(A) = \sum W_{AB}(\vec F_i)$ relie des vitesses, en $A$ et en $B$, à des travaux, qui font intervenir des forces et des distances.
2. **Aucune durée** : aucune grandeur de cette égalité ne fait intervenir le temps.
3. **Conclusion** : le théorème donne une vitesse, une force ou une distance, mais ni une durée ni la forme de la trajectoire (figure).

::: resultat
Faux : le théorème ne renseigne pas sur la durée du mouvement.
:::

::: attention Erreur fréquente
Confondre distance et durée de freinage : le théorème donne la distance d'arrêt, pas le temps mis pour s'arrêter.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le frottement sur une pierre de curling",
        "partie": _P[3],
        "enonce": r"Au curling, une pierre de $20$ kg est lâchée à $2{,}4\ \mathrm{m \cdot s^{-1}}$ sur une piste de glace horizontale ; elle glisse en ligne droite et s'arrête après $28{,}8$ m. On modélise l'action de la glace par une réaction normale et une force de frottement constante $\vec f$. Quelle est la valeur de $f$ ?",
        "nature": "nombre",
        "reponses": ["2,0"],
        "acceptees": ["2,0", "2"],
        "refusees": ["4,0", "4", "58", "57,6", "0,83"],
        "tolerance": 0.05,
        "unite": "N",
        "placeholder": "force",
        "explication": r"""1. **Bilan** : le poids et la réaction normale, verticaux, ne travaillent pas ; seul $\vec f$, opposé au déplacement, travaille : $W(\vec f) = -f \times d$.
2. **Énergies cinétiques** : $E_c(A) = \dfrac{1}{2} \times 20 \times 2{,}4^2 = 57{,}6$ J et $E_c(B) = 0$.
3. **Théorème** : $0 - 57{,}6 = -f \times 28{,}8$, donc $f = \dfrac{57{,}6}{28{,}8} = 2{,}0$ N, environ $1\ \%$ du poids : la glace frotte très peu (figure).

::: resultat
$f = 2{,}0$ N.
:::

::: attention Erreur fréquente
Oublier le facteur $\dfrac{1}{2}$ de l'énergie cinétique : on trouverait $4{,}0$ N, deux fois trop.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "La hauteur d'un jet d'eau",
        "partie": _P[4],
        "enonce": r"""Dans une fontaine, un jet d'eau vertical sort avec une vitesse $v$. Sans frottements, le théorème de l'énergie cinétique donne la hauteur atteinte : $h = \dfrac{v^2}{2 g}$. Ce programme la calcule pour trois vitesses de sortie.

```python
g = 9.8
for v in [4, 8, 16]:
    h = v ** 2 / (2 * g)
    print(v, round(h, 1))
```

Associer chaque morceau du programme à son rôle.""",
        "gauche": [r"`g = 9.8`", r"`for v in [4, 8, 16]:`", r"`v ** 2 / (2 * g)`", r"`round(h, 1)`"],
        "droite": [
            "Intensité de la pesanteur, en N/kg",
            "Prendre les vitesses de sortie une par une",
            "Hauteur atteinte, tirée du théorème de l'énergie cinétique",
            "Arrondir la hauteur au dixième de mètre",
        ],
        "explication": r"""1. **Donnée** : `g = 9.8` est l'intensité de la pesanteur, en $\mathrm{N \cdot kg^{-1}}$.
2. **Boucle** : `for v in [4, 8, 16]:` reprend le calcul pour chaque vitesse de sortie, en $\mathrm{m \cdot s^{-1}}$.
3. **Formule** : `v ** 2 / (2 * g)` traduit $h = \dfrac{v^2}{2 g}$, obtenue avec $0 - \dfrac{1}{2} m v^2 = -m g h$.
4. **Affichage** : `round(h, 1)` arrondit au dixième ; le programme affiche `4 0.8`, `8 3.3` et `16 13.1` : vitesse doublée, hauteur multipliée par $4$ (figure).

::: resultat
`g = 9.8` : pesanteur ; `for` : parcourir les vitesses ; `v ** 2 / (2 * g)` : hauteur ; `round(h, 1)` : arrondi.
:::

::: attention Erreur fréquente
Lire `v ** 2` comme « $v \times 2$ » : en Python, `**` est la puissance ; `v ** 2` est le carré de la vitesse.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une descente en tyrolienne",
        "partie": _P[4],
        "enonce": r"""Sur une tyrolienne, une personne de $60$ kg, harnais compris, part sans vitesse et descend de $25$ m le long d'un câble de $250$ m. On modélise les frottements par une force constante de valeur $f$, opposée au déplacement.

```python
from math import sqrt
m, g, h, L = 60, 9.8, 25, 250
for f in [0, 20, 40]:
    Ec = m * g * h - f * L
    v = sqrt(2 * Ec / m)
    print(f, round(v, 1))
```

Le programme affiche `0 22.1`, `20 18.0` et `40 12.5`. Quelles affirmations sont justes ?""",
        "choix": [
            r"Sans frottements, la personne arriverait à environ $22\ \mathrm{m \cdot s^{-1}}$, soit $80\ \mathrm{km \cdot h^{-1}}$",
            r"La ligne `Ec = m * g * h - f * L` applique le théorème de l'énergie cinétique, avec une énergie cinétique de départ nulle",
            r"Quand $f$ passe de $20$ à $40$ N, la vitesse d'arrivée est divisée par $2$",
            r"Avec $f = 60$ N, le programme s'arrête sur une erreur : l'énergie cinétique calculée est négative, la personne n'atteindrait pas l'arrivée",
            "Sans frottements, une personne plus lourde arriverait plus vite",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Ligne du théorème** : $E_c(B) - 0 = m g h - f \times L$ : le poids fournit $m g h$, les frottements prélèvent $f \times L$ : juste.
2. **Sans frottements** : $v = \sqrt{2 g h} = \sqrt{2 \times 9{,}8 \times 25} \approx 22{,}1\ \mathrm{m \cdot s^{-1}}$, environ $80\ \mathrm{km \cdot h^{-1}}$ : juste ; la masse se simplifie, donc une personne plus lourde n'arrive pas plus vite : faux.
3. **Frottements doublés** : la vitesse passe de $18{,}0$ à $12{,}5\ \mathrm{m \cdot s^{-1}}$ ; elle n'est pas divisée par $2$ : faux.
4. **Pour $f = 60$ N** : $E_c = 14\,700 - 15\,000 = -300$ J ; `sqrt` d'un nombre négatif provoque une erreur ; la personne s'arrête avant le bout du câble : juste (figure).

::: resultat
Justes : $22\ \mathrm{m \cdot s^{-1}}$ sans frottements, la ligne du théorème, l'erreur pour $f = 60$ N.
:::

::: attention Erreur fréquente
Croire que doubler les frottements divise la vitesse par $2$ : c'est l'énergie perdue $f \times L$ qui double, et la vitesse dépend d'une racine carrée.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Énergie cinétique et travail d'une force",
        "intro": "Un scooter, un train qui ralentit, une poussette, le signe du travail, une péniche tirée par un cheval.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Travail du poids et théorème de l'énergie cinétique",
        "intro": "Un livre qui tombe, escalier ou ascenseur, une plongeuse, la méthode du théorème, un skateur sur une rampe.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Théorème de l'énergie cinétique et programmes",
        "intro": "Le freinage d'une moto, ce que donne le théorème, une pierre de curling, un jet d'eau et une tyrolienne en Python.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
