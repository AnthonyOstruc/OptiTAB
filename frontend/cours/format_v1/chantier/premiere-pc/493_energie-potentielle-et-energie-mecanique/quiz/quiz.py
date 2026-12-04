# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Énergie potentielle et énergie mécanique » (physique-chimie Première, notion 493).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (énergies potentielles, énergies mécaniques, conservation,
ΔEm = W(Fnc), forces de frottement moyennes, programmes Python EXÉCUTÉS). Parties = sections I à IV du cours
(cours_495.txt) ; 4 parties → quiz _P[0:2], _P[1:3], _P[2:4].
Situations différentes du cours et des exercices : palette soulevée par une grue, gouffre, funiculaire, noix de coco,
toboggan aquatique, dauphin, parapentiste, cycliste en roue libre, téléphérique, glaçon dans un saladier, freinage,
colis sur une goulotte, piste de luge, grêlon ; épreuve : le vol d'une fusée à eau.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_493", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 493,
    "titre": "Énergie potentielle et énergie mécanique",
    "parties": [
        "L’énergie potentielle de pesanteur",
        "L’énergie mécanique",
        "Quand l’énergie mécanique ne se conserve pas",
        "Bilan énergétique avec Python",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : énergie potentielle et énergie mécanique
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une palette sur un toit",
        "partie": _P[0],
        "enonce": r"Une grue soulève une palette de briques de $350$ kg du sol jusqu'au toit d'un immeuble, à $24$ m de hauteur. Quelle est l'énergie potentielle de pesanteur de la palette posée sur le toit, avec l'origine des altitudes au sol ? ($g = 9{,}8\ \mathrm{N \cdot kg^{-1}}$)",
        "choix": [r"$8{,}4 \times 10^{3}$ J", r"$-8{,}2 \times 10^{4}$ J", r"$8{,}2 \times 10^{4}$ J", r"$3{,}4 \times 10^{3}$ J"],
        "bonne": 2,
        "explication": r"""1. **Axe et origine** : axe $(Oz)$ vertical vers le haut, origine au sol : la palette est à l'altitude $z = 24$ m.
2. **Formule** : $E_{pp} = m g z = 350 \times 9{,}8 \times 24$.
3. **Calcul** : $E_{pp} = 82\,320$ J $\approx 8{,}2 \times 10^{4}$ J ; elle est positive, car la palette est au-dessus de l'origine (figure).

::: resultat
$E_{pp} \approx 8{,}2 \times 10^{4}$ J.
:::

::: attention Erreur fréquente
Oublier $g$ : $350 \times 24 = 8\,400$ n'est pas une énergie ; $E_{pp} = m g z$ fait intervenir le poids $m g$, en newtons.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Au fond d'un gouffre",
        "partie": _P[0],
        "enonce": r"Un spéléologue descend au fond d'un gouffre, $120$ m sous l'entrée. Avec l'origine des altitudes à l'entrée du gouffre et l'axe $(Oz)$ orienté vers le haut, son énergie potentielle de pesanteur au fond est négative.",
        "reponse": True,
        "explication": r"""1. **Altitude** : l'axe est orienté vers le haut et l'origine est à l'entrée ; le fond, plus bas, a une altitude négative : $z = -120$ m.
2. **Signe** : $E_{pp} = m g z$, avec $m > 0$ et $g > 0$ : $E_{pp}$ a le signe de $z$, elle est donc négative.
3. **Sens physique** : en descendant, le spéléologue perd de l'énergie potentielle ; nulle à l'entrée, elle devient négative au fond (figure).

::: resultat
Vrai : $z = -120$ m, donc $E_{pp} = m g z < 0$.
:::

::: attention Erreur fréquente
Compter la profondeur positivement ($z = +120$ m) : l'axe est orienté vers le haut, une position située sous l'origine a une altitude négative.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La montée d'un funiculaire",
        "partie": _P[0],
        "enonce": r"Un funiculaire de $6{,}0$ t, passagers compris, gravit $300$ m de voie rectiligne inclinée de $20°$ sur l'horizontale (figure). De combien son énergie potentielle de pesanteur augmente-t-elle ? Donner le résultat en mégajoules ($1$ MJ $= 10^{6}$ J ; $g = 9{,}8\ \mathrm{N \cdot kg^{-1}}$).",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["6,0"],
        "acceptees": ["6,0", "6", "6,03"],
        "refusees": ["17,6", "17,64", "16,6", "0,62"],
        "tolerance": 0.05,
        "unite": "MJ",
        "placeholder": "énergie",
        "explication": r"""1. **Dénivellation** : le long des $300$ m de voie, le funiculaire s'élève de $h = 300 \times \sin 20° \approx 103$ m (figure).
2. **Variation** : $m = 6{,}0 \times 10^{3}$ kg, donc $\Delta E_{pp} = m g h = 6{,}0 \times 10^{3} \times 9{,}8 \times 103 \approx 6{,}0 \times 10^{6}$ J.
3. **Conversion et signe** : $\Delta E_{pp} \approx 6{,}0$ MJ ; elle est positive, car le funiculaire monte.

::: resultat
$\Delta E_{pp} \approx 6{,}0$ MJ.
:::

::: attention Erreur fréquente
Utiliser la longueur de la voie ($300$ m) au lieu de la dénivellation : on trouverait $17{,}6$ MJ, presque trois fois trop.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Les énergies d'une noix de coco qui tombe",
        "partie": _P[1],
        "enonce": r"Une noix de coco de $1{,}5$ kg se détache d'un cocotier et tombe sans vitesse initiale d'une hauteur de $15$ m ; on néglige les frottements de l'air et on prend l'origine des altitudes au sol (figure). Associer chaque position de la noix de coco à ses énergies ($g = 9{,}8\ \mathrm{N \cdot kg^{-1}}$).",
        "figure": "a4_enonce",
        "gauche": [r"Au départ, à $z = 15$ m", r"À $z = 12$ m", r"À mi-hauteur, à $z = 7{,}5$ m", r"Juste avant le sol, à $z = 0$"],
        "droite": [
            r"$E_c = 0$ et $E_{pp} \approx 220$ J",
            r"$E_c \approx 44$ J et $E_{pp} \approx 176$ J",
            r"$E_c = E_{pp} \approx 110$ J",
            r"$E_c \approx 220$ J et $E_{pp} = 0$",
        ],
        "explication": r"""1. **Énergie mécanique** : au départ, $E_m = E_{pp} = 1{,}5 \times 9{,}8 \times 15 \approx 220$ J ; sans frottements, elle reste égale à $220$ J pendant toute la chute.
2. **À chaque altitude** : $E_{pp} = m g z$, puis $E_c = E_m - E_{pp}$ ; à $12$ m, $E_{pp} \approx 176$ J et $E_c \approx 44$ J.
3. **Mi-hauteur et sol** : à $7{,}5$ m, $E_{pp}$ vaut la moitié de $220$ J, donc $E_c = E_{pp} \approx 110$ J ; au sol, toute l'énergie est cinétique (figure).

::: resultat
$15$ m : $E_c = 0$ ; $12$ m : $44$ J et $176$ J ; $7{,}5$ m : $110$ J chacune ; sol : $E_c \approx 220$ J.
:::

::: attention Erreur fréquente
Croire qu'à mi-hauteur la noix a la moitié de sa vitesse finale : c'est l'énergie cinétique qui vaut la moitié ; la vitesse, elle, vaut environ $71\ \%$ de la vitesse finale.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un toboggan aquatique",
        "partie": _P[1],
        "enonce": r"Un enfant de $30$ kg s'élance du haut $A$ d'un toboggan aquatique, à $8{,}0$ m au-dessus de l'eau, avec une vitesse de $1{,}0\ \mathrm{m \cdot s^{-1}}$ ; il arrive en $B$, au ras de l'eau (figure). On néglige les frottements, car le toboggan est arrosé ; l'origine des altitudes est au niveau de l'eau. Quelles affirmations sont justes ? ($g = 9{,}8\ \mathrm{N \cdot kg^{-1}}$)",
        "figure": "a5_enonce",
        "choix": [
            "La réaction du toboggan ne modifie pas l'énergie mécanique de l'enfant",
            r"Son énergie mécanique en $A$ vaut environ $2{,}4 \times 10^{3}$ J",
            r"Un enfant de $60$ kg, parti dans les mêmes conditions, arriverait deux fois plus vite",
            r"Sa vitesse en $B$ dépend de la forme du toboggan",
            r"Il arrive dans l'eau à environ $12{,}6\ \mathrm{m \cdot s^{-1}}$",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Forces** : le poids et la réaction du toboggan, perpendiculaire à la piste, dont le travail est nul ; sans frottements, l'énergie mécanique se conserve : juste.
2. **En $A$** : $E_m(A) = \dfrac{1}{2} \times 30 \times 1{,}0^2 + 30 \times 9{,}8 \times 8{,}0 = 15 + 2\,352 = 2\,367$ J $\approx 2{,}4 \times 10^{3}$ J : juste.
3. **En $B$** : $z_B = 0$, donc $E_c(B) = E_m(A)$ et $v_B = \sqrt{\dfrac{2 \times 2\,367}{30}} \approx 12{,}6\ \mathrm{m \cdot s^{-1}}$ : juste ; seules les altitudes comptent, pas la forme du toboggan : faux.
4. **Masse** : $v_B = \sqrt{v_A^2 + 2 g h}$ ne dépend pas de la masse ; un enfant plus lourd n'arrive pas plus vite : faux (figure).

::: resultat
Justes : la réaction ne modifie pas $E_m$, $E_m(A) \approx 2{,}4 \times 10^{3}$ J, $v_B \approx 12{,}6\ \mathrm{m \cdot s^{-1}}$.
:::

::: attention Erreur fréquente
Croire qu'un enfant plus lourd va plus vite : la masse se simplifie dans $E_m(A) = E_m(B)$ ; sans frottements, tous arrivent à la même vitesse.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : conservation ou non de l'énergie mécanique
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le saut d'un dauphin",
        "partie": _P[1],
        "enonce": r"Le centre de gravité d'un dauphin quitte la surface de l'eau verticalement, à $11\ \mathrm{m \cdot s^{-1}}$. Sans frottements, jusqu'à quelle hauteur au-dessus de l'eau peut-il monter ? ($g = 9{,}8\ \mathrm{N \cdot kg^{-1}}$)",
        "choix": [r"$0{,}56$ m", r"$6{,}2$ m", r"$12$ m", r"$1{,}1$ m"],
        "bonne": 1,
        "explication": r"""1. **Conservation** : hors de l'eau, sans frottements, seul le poids travaille ; avec l'origine à la surface, $\dfrac{1}{2} m v^2 + 0 = 0 + m g h$, car la vitesse est nulle au sommet.
2. **Hauteur** : la masse se simplifie : $h = \dfrac{v^2}{2 g}$.
3. **Calcul** : $h = \dfrac{11^2}{2 \times 9{,}8} \approx 6{,}2$ m (figure).

::: resultat
$h \approx 6{,}2$ m.
:::

::: attention Erreur fréquente
Oublier le carré de la vitesse : $\dfrac{11}{2 \times 9{,}8} \approx 0{,}56$, qui n'est même pas une longueur.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un parapentiste à vitesse constante",
        "partie": _P[2],
        "enonce": r"Un parapentiste descend en ligne droite, à vitesse constante. Son énergie mécanique se conserve.",
        "reponse": False,
        "explication": r"""1. **Énergie cinétique** : la vitesse est constante, donc $E_c$ ne varie pas.
2. **Énergie potentielle** : il descend, son altitude diminue, donc $E_{pp} = m g z$ diminue.
3. **Énergie mécanique** : $E_m = E_c + E_{pp}$ diminue ; l'air exerce sur la voile des forces non conservatives, qui dissipent cette énergie (figure).

::: resultat
Faux : $E_m$ diminue, car $E_{pp}$ diminue alors que $E_c$ reste constante.
:::

::: attention Erreur fréquente
Confondre « vitesse constante » et « énergie mécanique constante » : seule l'énergie cinétique est constante.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Une cycliste en roue libre",
        "partie": _P[2],
        "enonce": r"Une cycliste de $80$ kg, vélo compris, descend une route en roue libre, sans pédaler. Elle passe en $A$ à $5{,}0\ \mathrm{m \cdot s^{-1}}$ et arrive en $B$, $24$ m plus bas, à $15\ \mathrm{m \cdot s^{-1}}$, après $400$ m de route (figure). Quelle est la valeur moyenne de la force de frottement (air et route) qui s'oppose à son mouvement ? ($g = 9{,}8\ \mathrm{N \cdot kg^{-1}}$)",
        "figure": "b3_enonce",
        "nature": "nombre",
        "reponses": ["27"],
        "acceptees": ["27", "27,0", "27,04"],
        "refusees": ["24,5", "25", "10816", "72"],
        "tolerance": 0.5,
        "unite": "N",
        "placeholder": "force",
        "explication": r"""1. **Énergies mécaniques** (origine en $B$) : $E_m(A) = \dfrac{1}{2} \times 80 \times 5{,}0^2 + 80 \times 9{,}8 \times 24 = 1\,000 + 18\,816 = 19\,816$ J et $E_m(B) = \dfrac{1}{2} \times 80 \times 15^2 = 9\,000$ J.
2. **Variation** : $\Delta E_m = 9\,000 - 19\,816 = -10\,816$ J : c'est le travail des frottements.
3. **Force moyenne** : $W(\vec f) = -f \times L$, donc $f = \dfrac{10\,816}{400} \approx 27$ N (figure).

::: resultat
$f \approx 27$ N.
:::

::: attention Erreur fréquente
Oublier l'énergie cinétique en $A$ : la cycliste n'y est pas arrêtée ; on trouverait $24{,}5$ N.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "La méthode du bilan avec frottements",
        "partie": _P[2],
        "enonce": r"On veut calculer la force de frottement moyenne subie par un système entre deux positions $A$ et $B$. Remettre dans l'ordre les étapes de la méthode.",
        "etapes": [
            "Faire le bilan des forces et repérer les forces non conservatives",
            "Choisir l'origine des altitudes et la garder pendant tout le calcul",
            r"Calculer $E_m(A)$ et $E_m(B)$ à partir des vitesses et des altitudes",
            r"Écrire $\Delta E_m = W(\vec f) = -f \times L$ et en déduire $f$",
        ],
        "explication": r"""1. **Bilan des forces** : il dit si l'énergie mécanique se conserve ; ici, les frottements sont les forces non conservatives qui travaillent.
2. **Origine** : la même pour $A$ et pour $B$, sinon les énergies potentielles ne sont pas comparables.
3. **Énergies mécaniques** : $E_m = \dfrac{1}{2} m v^2 + m g z$ en $A$ puis en $B$.
4. **Force** : la variation $\Delta E_m$ est le travail des frottements, $-f \times L$ ; on isole $f$ (figure).

::: resultat
Bilan des forces, origine des altitudes, énergies mécaniques, force moyenne.
:::

::: attention Erreur fréquente
Ajouter le travail du poids dans $\Delta E_m = W(\vec F_{nc})$ : il est déjà compté dans la variation de l'énergie potentielle.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La montée d'un téléphérique",
        "partie": _P[2],
        "enonce": r"Une cabine de téléphérique de $2{,}4$ t, passagers compris, monte à vitesse constante de la gare de départ, à $850$ m d'altitude, à la gare d'arrivée, à $1\,450$ m (figure). Le câble tracteur la tire ; on néglige les frottements. Quelles affirmations sont justes ? ($g = 9{,}8\ \mathrm{N \cdot kg^{-1}}$)",
        "figure": "b5_enonce",
        "choix": [
            "Son énergie cinétique ne varie pas",
            "Son énergie mécanique se conserve, puisque sa vitesse est constante",
            r"Son énergie potentielle augmente d'environ $1{,}4 \times 10^{7}$ J",
            r"Le travail du câble tracteur vaut environ $+1{,}4 \times 10^{7}$ J",
            r"Le travail du poids vaut environ $+1{,}4 \times 10^{7}$ J",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Énergie cinétique** : la vitesse est constante, donc $\Delta E_c = 0$ : juste.
2. **Énergie potentielle** : $\Delta E_{pp} = m g (z_B - z_A) = 2{,}4 \times 10^{3} \times 9{,}8 \times 600 \approx 1{,}4 \times 10^{7}$ J : juste ; $E_m$ augmente d'autant, elle ne se conserve pas : faux.
3. **Câble tracteur** : c'est la force non conservative qui travaille : $W(\vec T) = \Delta E_m \approx +1{,}4 \times 10^{7}$ J : juste.
4. **Poids** : $W(\vec P) = -\Delta E_{pp} \approx -1{,}4 \times 10^{7}$ J, travail résistant : faux (figure).

::: resultat
Justes : $\Delta E_c = 0$, $\Delta E_{pp} \approx 1{,}4 \times 10^{7}$ J, $W(\vec T) \approx +1{,}4 \times 10^{7}$ J.
:::

::: attention Erreur fréquente
Croire que l'énergie mécanique se conserve dès que la vitesse est constante : ici, le câble fournit de l'énergie, stockée sous forme d'énergie potentielle.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : frottements et programmes
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un glaçon dans un saladier",
        "partie": _P[2],
        "enonce": r"Un glaçon de $20$ g est lâché sans vitesse sur le bord d'un saladier, à $6{,}0$ cm au-dessus du fond ; il glisse et remonte de l'autre côté jusqu'à $5{,}4$ cm seulement (figure). Quelle énergie mécanique a-t-il perdue ? ($g = 9{,}8\ \mathrm{N \cdot kg^{-1}}$)",
        "figure": "c1_enonce",
        "choix": [r"$0{,}12$ J", r"$1{,}2 \times 10^{-3}$ J", r"$1{,}1 \times 10^{-2}$ J", r"$0$ J : l'énergie mécanique se conserve"],
        "bonne": 1,
        "explication": r"""1. **Aux deux sommets** : la vitesse est nulle, donc $E_m = E_{pp} = m g z$, avec l'origine au fond du saladier.
2. **Variation** : $\Delta E_m = m g (z_2 - z_1) = 0{,}020 \times 9{,}8 \times (0{,}054 - 0{,}060) \approx -1{,}2 \times 10^{-3}$ J.
3. **Interprétation** : le glaçon a perdu $1{,}2 \times 10^{-3}$ J, soit $10\ \%$ de son énergie mécanique, dissipés par les frottements (figure).

::: resultat
Le glaçon a perdu environ $1{,}2 \times 10^{-3}$ J.
:::

::: attention Erreur fréquente
Garder les hauteurs en centimètres : on trouverait $0{,}12$ J, cent fois trop.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Où passe l'énergie d'un freinage ?",
        "partie": _P[2],
        "enonce": r"Quand une voiture freine jusqu'à l'arrêt sur une route horizontale, l'énergie mécanique qu'elle perd disparaît.",
        "reponse": False,
        "explication": r"""1. **Énergie mécanique** : la route est horizontale, $E_{pp}$ ne change pas ; $E_c$ passe de $\dfrac{1}{2} m v^2$ à $0$ : $E_m$ diminue.
2. **Forces non conservatives** : les frottements des plaquettes sur les disques de frein ont un travail négatif.
3. **Transfert** : l'énergie perdue devient de l'énergie thermique ; disques, plaquettes, pneus et air s'échauffent : l'énergie totale se conserve (figure).

::: resultat
Faux : l'énergie mécanique perdue est transférée sous forme d'énergie thermique.
:::

::: attention Erreur fréquente
Dire que l'énergie mécanique « se transforme en énergie potentielle » : la voiture ne monte pas ; elle se transforme en énergie thermique.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Un colis sur une goulotte",
        "partie": _P[2],
        "enonce": r"Dans un entrepôt, un colis de $15$ kg descend une goulotte, un toboggan à colis. Il entre en $A$ à $2{,}0\ \mathrm{m \cdot s^{-1}}$ et sort en $B$, $4{,}0$ m plus bas (figure) ; pendant la descente, les frottements dissipent $300$ J. Avec quelle vitesse sort-il en $B$ ? ($g = 9{,}8\ \mathrm{N \cdot kg^{-1}}$)",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["6,5"],
        "acceptees": ["6,5", "6,51"],
        "refusees": ["9,1", "6,2", "11,1", "42,4"],
        "tolerance": 0.05,
        "unite": "m/s",
        "placeholder": "vitesse",
        "explication": r"""1. **En $A$** (origine en $B$) : $E_m(A) = \dfrac{1}{2} \times 15 \times 2{,}0^2 + 15 \times 9{,}8 \times 4{,}0 = 30 + 588 = 618$ J.
2. **En $B$** : $\Delta E_m = W(\vec f) = -300$ J, donc $E_m(B) = 618 - 300 = 318$ J, entièrement sous forme cinétique ($z_B = 0$).
3. **Vitesse** : $v_B = \sqrt{\dfrac{2 \times 318}{15}} \approx 6{,}5\ \mathrm{m \cdot s^{-1}}$ (figure).

::: resultat
$v_B \approx 6{,}5\ \mathrm{m \cdot s^{-1}}$.
:::

::: attention Erreur fréquente
Ignorer les frottements : on trouverait $9{,}1\ \mathrm{m \cdot s^{-1}}$ ; les $300$ J dissipés doivent être retirés de l'énergie mécanique.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Les frottements sur une piste de luge",
        "partie": _P[3],
        "enonce": r"""Une luge de $40$ kg, enfant compris, part sans vitesse du haut $A$ d'une piste et arrive en $B$, $12$ m plus bas, après $150$ m de piste. Sa vitesse d'arrivée a été mesurée lors de trois descentes, sur des neiges différentes. Ce programme calcule la force de frottement moyenne pour chaque vitesse mesurée (origine des altitudes en $B$).

```python
m, g, h, L = 40, 9.8, 12, 150
for v in [12, 10, 8]:
    Em_A = m * g * h
    Em_B = 0.5 * m * v**2
    f = (Em_A - Em_B) / L
    print(v, round(f, 1))
```

Associer chaque morceau du programme à son rôle.""",
        "gauche": [r"`for v in [12, 10, 8]:`", r"`m * g * h`", r"`0.5 * m * v**2`", r"`(Em_A - Em_B) / L`"],
        "droite": [
            "Reprendre le calcul pour chaque vitesse d'arrivée mesurée",
            r"Énergie mécanique en $A$, où la vitesse est nulle",
            r"Énergie mécanique en $B$, à l'altitude zéro",
            r"Force de frottement moyenne, tirée de $\Delta E_m = -f \times L$",
        ],
        "explication": r"""1. **Boucle** : `for v in [12, 10, 8]:` reprend le calcul pour chacune des trois vitesses d'arrivée, en $\mathrm{m \cdot s^{-1}}$.
2. **Départ** : en $A$, $v = 0$, donc $E_m(A) = m g h$, calculée par `m * g * h`.
3. **Arrivée** : en $B$, $z = 0$, donc $E_m(B) = \dfrac{1}{2} m v^2$, calculée par `0.5 * m * v**2`.
4. **Force** : $\Delta E_m = -f \times L$ donne $f = \dfrac{E_m(A) - E_m(B)}{L}$ ; le programme affiche `12 12.2`, `10 18.0` et `8 22.8` : plus la luge arrive lentement, plus les frottements ont été forts (figure).

::: resultat
Boucle : les vitesses ; `m * g * h` : $E_m(A)$ ; `0.5 * m * v**2` : $E_m(B)$ ; `(Em_A - Em_B) / L` : force moyenne.
:::

::: attention Erreur fréquente
Prendre `Em_A - Em_B` pour le travail des frottements : c'en est l'opposé ; le travail des frottements, $-f \times L$, est négatif.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "La chute d'un grêlon",
        "partie": _P[3],
        "enonce": r"""Un grêlon de $4{,}0$ g tombe sans vitesse initiale d'une altitude de $300$ m. Ce programme simule sa chute sans frottements ($k = 0$), puis avec le frottement de l'air, de valeur $k v^2$, et affiche son énergie mécanique à l'arrivée au sol (origine au sol).

```python
m, g = 0.004, 9.8
for k in [0, 0.0001]:
    z, v, dt = 300.0, 0.0, 0.001
    while z > 0:
        a = -g + k * v**2 / m
        v = v + a * dt
        z = z + v * dt
    Em = 0.5 * m * v**2
    print(k, round(Em, 1))
```

Il affiche `0 11.8` et `0.0001 0.8`. Quelles affirmations sont justes ?""",
        "choix": [
            r"Sans frottements, l'énergie mécanique à l'arrivée est égale à celle du départ, $m g z = 11{,}8$ J",
            r"La ligne `a = -g + k * v**2 / m` montre que le frottement est dirigé vers le bas",
            r"Avec frottements, plus de $90\ \%$ de l'énergie mécanique de départ est dissipée",
            "Avec frottements, la vitesse du grêlon augmente sans limite jusqu'au sol",
            r"Sans frottements, le grêlon arriverait au sol à environ $77\ \mathrm{m \cdot s^{-1}}$",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Sans frottements** : au départ, $E_m = m g z = 0{,}004 \times 9{,}8 \times 300 \approx 11{,}8$ J ; le programme affiche la même valeur à l'arrivée : juste ; la vitesse vaudrait alors $\sqrt{2 g z} \approx 77\ \mathrm{m \cdot s^{-1}}$ : juste.
2. **Avec frottements** : il ne reste que $0{,}8$ J sur $11{,}8$ J ; environ $93\ \%$ ont été dissipés en énergie thermique : juste.
3. **Signe** : le grêlon descend, `v` est négative ; le terme `+ k * v**2 / m` est positif : le frottement est dirigé vers le haut, opposé au poids : faux.
4. **Vitesse limite** : le frottement grandit avec la vitesse jusqu'à compenser le poids ; le grêlon atteint alors une vitesse constante d'environ $20\ \mathrm{m \cdot s^{-1}}$ : faux (figure).

::: resultat
Justes : conservation sans frottements ($11{,}8$ J), plus de $90\ \%$ dissipés avec frottements, $77\ \mathrm{m \cdot s^{-1}}$ sans frottements.
:::

::: attention Erreur fréquente
Croire qu'un grêlon tombé de haut arrive à une vitesse énorme : les frottements de l'air limitent sa vitesse à environ $20\ \mathrm{m \cdot s^{-1}}$, soit $70\ \mathrm{km \cdot h^{-1}}$.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Énergie potentielle et énergie mécanique",
        "intro": "Une palette sur un toit, un gouffre, un funiculaire, une noix de coco qui tombe, un toboggan aquatique.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Conservation ou non de l'énergie mécanique",
        "intro": "Le saut d'un dauphin, un parapentiste, une cycliste en roue libre, la méthode du bilan, un téléphérique.",
        "duree": 8,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Frottements et bilans avec Python",
        "intro": "Un glaçon dans un saladier, un freinage, un colis sur une goulotte, une piste de luge et un grêlon en Python.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
