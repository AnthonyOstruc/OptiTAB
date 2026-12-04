# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Ondes mécaniques » (physique-chimie Première, notion 494).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py (célérités, retards, échos, périodes lues sur un
enregistrement, longueurs d'onde λ = v / f, points en phase ou en opposition, programmes Python EXÉCUTÉS). Parties =
sections I à IV du cours (cours_496.txt) ; 4 parties → quiz _P[0:2], _P[1:3], _P[2:4].
Situations différentes du cours et des exercices : train de marchandises, mouette, feu d'artifice, tuyau d'arrosage,
rail frappé au marteau, câble de tyrolienne, sirène, mesure à deux récepteurs, fil élastique, flûte, nettoyeur à
ultrasons ; épreuve : la chasse d'une chauve-souris.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_494", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 494,
    "titre": "Ondes mécaniques",
    "parties": [
        "Onde mécanique progressive",
        "Célérité et retard",
        "Ondes périodiques sinusoïdales",
        "Ondes et programmation",
    ],
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : onde progressive, célérité et retard
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Reconnaître une onde longitudinale",
        "partie": _P[0],
        "enonce": r"Laquelle de ces perturbations est une onde mécanique **longitudinale** ?",
        "choix": [
            "L'ondulation qui parcourt une corde à sauter secouée de haut en bas",
            "La lumière d'un phare qui balaie la mer",
            "La secousse qui parcourt un train de marchandises au démarrage, chaque wagon tirant le suivant",
            "Les vagues qui font monter et descendre une barque",
        ],
        "bonne": 2,
        "explication": r"""1. **Critère** : une onde est longitudinale si les points du milieu se déplacent **parallèlement** à la direction de propagation.
2. **Le train** : chaque wagon avance un peu puis tire le suivant, dans l'axe de la voie : déplacement et propagation sont parallèles (figure).
3. **Les autres cas** : la corde et la surface de l'eau se déplacent perpendiculairement à la propagation (ondes transversales) ; la lumière se propage dans le vide, ce n'est pas une onde mécanique.

::: resultat
La secousse qui parcourt le train de marchandises est une onde longitudinale.
:::

::: attention Erreur fréquente
Juger d'après la direction de propagation seule : il faut comparer la direction du déplacement des points du milieu à celle de la propagation.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une mouette sur les vagues",
        "partie": _P[0],
        "enonce": r"Une mouette posée sur la mer, loin du rivage, est entraînée vers la plage par les vagues qui passent sous elle.",
        "reponse": False,
        "explication": r"""1. **Ce qui se propage** : une onde transporte de l'énergie, mais pas la matière du milieu.
2. **Mouvement de l'eau** : au passage d'une vague, l'eau sous la mouette monte puis redescend, et revient à sa place.
3. **Conséquence** : la mouette monte et descend sur place ; elle n'avance pas avec les vagues (figure).

::: resultat
Faux : la mouette oscille sur place ; c'est l'énergie, pas l'eau, qui se propage vers la plage.
:::

::: attention Erreur fréquente
Penser qu'une onde transporte la matière : seule la perturbation avance ; chaque point du milieu revient à sa position.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "À quelle distance éclate le feu d'artifice ?",
        "partie": _P[1],
        "enonce": r"Pendant un feu d'artifice, un spectateur voit une fusée éclater, puis entend la détonation $2{,}4$ s plus tard. À quelle distance du spectateur la fusée a-t-elle éclaté ? (célérité du son dans l'air : $340\ \mathrm{m \cdot s^{-1}}$)",
        "nature": "nombre",
        "reponses": ["816"],
        "acceptees": ["816", "820"],
        "refusees": ["408", "142", "0,0071"],
        "tolerance": 5,
        "unite": "m",
        "placeholder": "distance",
        "explication": r"""1. **La lumière** : elle va environ un million de fois plus vite que le son ; on la reçoit pratiquement à l'instant de l'explosion.
2. **Le son** : il met donc $\Delta t = 2{,}4$ s pour parcourir la distance $d$ ; ici, pas d'aller-retour.
3. **Calcul** : $d = v \times \Delta t = 340 \times 2{,}4 = 816$ m, soit environ $0{,}8$ km (figure).

::: resultat
$d \approx 816$ m.
:::

::: attention Erreur fréquente
Diviser par $2$ comme pour un écho : ici, le son ne fait qu'un aller, de la fusée jusqu'au spectateur.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Le retard le long d'un tuyau",
        "partie": _P[1],
        "enonce": r"On donne un coup sec à l'extrémité $S$ d'un long tuyau d'arrosage posé au sol : une bosse le parcourt à la célérité $v = 6{,}0\ \mathrm{m \cdot s^{-1}}$ (figure). Associer chaque point du tuyau, repéré par sa distance à $S$, au retard avec lequel il reproduit le mouvement de $S$.",
        "figure": "a4_enonce",
        "gauche": [r"Point $M_1$, à $0{,}90$ m", r"Point $M_2$, à $1{,}5$ m", r"Point $M_3$, à $2{,}4$ m", r"Point $M_4$, à $4{,}5$ m"],
        "droite": [r"$\tau = 0{,}15$ s", r"$\tau = 0{,}25$ s", r"$\tau = 0{,}40$ s", r"$\tau = 0{,}75$ s"],
        "explication": r"""1. **Relation** : un point situé à la distance $d$ de la source reproduit son mouvement avec le retard $\tau = \dfrac{d}{v}$.
2. **Calculs** : $\dfrac{0{,}90}{6{,}0} = 0{,}15$ s ; $\dfrac{1{,}5}{6{,}0} = 0{,}25$ s ; $\dfrac{2{,}4}{6{,}0} = 0{,}40$ s ; $\dfrac{4{,}5}{6{,}0} = 0{,}75$ s.
3. **Proportionnalité** : le retard est proportionnel à la distance, car la célérité est la même tout le long du tuyau (figure).

::: resultat
$M_1$ : $0{,}15$ s ; $M_2$ : $0{,}25$ s ; $M_3$ : $0{,}40$ s ; $M_4$ : $0{,}75$ s.
:::

::: attention Erreur fréquente
Calculer $v \times d$ au lieu de $\dfrac{d}{v}$ : on trouverait des « retards » en $\mathrm{m^2 \cdot s^{-1}}$, ce qui n'est pas une durée.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un rail frappé au marteau",
        "partie": _P[1],
        "enonce": r"Un ouvrier frappe d'un coup de marteau l'extrémité d'un long rail d'acier. Une personne, à $850$ m de là, entend deux sons : l'un transmis par le rail, l'autre par l'air (figure). Célérité du son : $5\,000\ \mathrm{m \cdot s^{-1}}$ dans l'acier, $340\ \mathrm{m \cdot s^{-1}}$ dans l'air. Quelles affirmations sont justes ?",
        "figure": "a5_enonce",
        "choix": [
            "Le son transmis par le rail arrive le premier",
            r"Le son transmis par l'air met $2{,}5$ s pour parvenir à la personne",
            r"Les deux sons arrivent à environ $2{,}3$ s d'intervalle",
            "Le son se propage dans le rail sans que l'acier ne vibre",
            "Si l'air était retiré, le son transmis par l'air arriverait plus vite",
        ],
        "bonnes": [0, 1, 2],
        "explication": r"""1. **Par le rail** : $\Delta t_1 = \dfrac{850}{5\,000} = 0{,}17$ s ; par l'air : $\Delta t_2 = \dfrac{850}{340} = 2{,}5$ s : le son du rail arrive le premier : juste, et $2{,}5$ s : juste.
2. **Intervalle** : $2{,}5 - 0{,}17 \approx 2{,}3$ s : juste (figure).
3. **Vibrations** : le son est une onde mécanique : il se propage parce que l'acier vibre de proche en proche : faux.
4. **Sans air** : une onde mécanique ne se propage pas dans le vide ; on n'entendrait plus que le son du rail : faux.

::: resultat
Justes : le rail transmet le son en premier, $2{,}5$ s par l'air, environ $2{,}3$ s d'écart.
:::

::: attention Erreur fréquente
Croire que la célérité dépend de la force du coup : elle dépend du milieu (acier ou air), pas de l'intensité de la perturbation.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : célérité et ondes périodiques
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une bosse sur le câble d'une tyrolienne",
        "partie": _P[1],
        "enonce": r"Sur une vidéo, une bosse parcourt le câble tendu d'une tyrolienne : elle avance de $15$ m en $0{,}25$ s. Quelle est la célérité de l'onde le long du câble ?",
        "choix": [r"$3{,}8\ \mathrm{m \cdot s^{-1}}$", r"$0{,}017\ \mathrm{m \cdot s^{-1}}$", r"$15\ \mathrm{m \cdot s^{-1}}$", r"$60\ \mathrm{m \cdot s^{-1}}$"],
        "bonne": 3,
        "explication": r"""1. **Définition** : la célérité est la distance parcourue par la perturbation divisée par la durée : $v = \dfrac{d}{\Delta t}$.
2. **Calcul** : $v = \dfrac{15}{0{,}25} = 60\ \mathrm{m \cdot s^{-1}}$ (figure).
3. **Ordre de grandeur** : un câble très tendu transmet vite les perturbations, bien plus vite qu'une corde molle.

::: resultat
$v = 60\ \mathrm{m \cdot s^{-1}}$.
:::

::: attention Erreur fréquente
Multiplier la distance par la durée : $15 \times 0{,}25 \approx 3{,}8$, ce qui n'est pas une vitesse.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Du son de l'air à l'eau",
        "partie": _P[2],
        "enonce": r"Quand un son passe de l'air dans l'eau, sa fréquence change.",
        "reponse": False,
        "explication": r"""1. **Fréquence** : elle est imposée par la source, qui vibre un nombre fixe de fois par seconde ; elle ne dépend pas du milieu.
2. **Célérité** : elle dépend du milieu : environ $340\ \mathrm{m \cdot s^{-1}}$ dans l'air, $1\,500\ \mathrm{m \cdot s^{-1}}$ dans l'eau.
3. **Longueur d'onde** : $\lambda = \dfrac{v}{f}$ : à fréquence égale, elle est environ $4{,}4$ fois plus grande dans l'eau (figure).

::: resultat
Faux : la fréquence ne change pas ; ce sont la célérité et la longueur d'onde qui changent.
:::

::: attention Erreur fréquente
Confondre fréquence et longueur d'onde : la fréquence dépend de la source, la longueur d'onde du milieu.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La longueur d'onde d'une sirène",
        "partie": _P[2],
        "enonce": r"Une sirène d'alarme émet un son de fréquence $850$ Hz dans l'air, où la célérité du son vaut $340\ \mathrm{m \cdot s^{-1}}$. Quelle est la longueur d'onde de ce son ? Donner le résultat en centimètres.",
        "nature": "nombre",
        "reponses": ["40"],
        "acceptees": ["40", "40,0"],
        "refusees": ["0,40", "0,4", "2,5", "289000"],
        "tolerance": 0.5,
        "unite": "cm",
        "placeholder": "longueur d'onde",
        "explication": r"""1. **Relation** : $\lambda = \dfrac{v}{f}$, avec $v$ en $\mathrm{m \cdot s^{-1}}$ et $f$ en hertz.
2. **Calcul** : $\lambda = \dfrac{340}{850} = 0{,}40$ m.
3. **Conversion** : $0{,}40$ m $= 40$ cm (figure).

::: resultat
$\lambda = 40$ cm.
:::

::: attention Erreur fréquente
Écrire $\lambda = \dfrac{f}{v}$ : on trouverait $2{,}5$, qui n'est pas une longueur ; vérifier l'unité : $\dfrac{\mathrm{m \cdot s^{-1}}}{\mathrm{s^{-1}}} = \mathrm{m}$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Mesurer une longueur d'onde avec deux récepteurs",
        "partie": _P[2],
        "enonce": r"Un émetteur produit des ultrasons de fréquence connue ; deux récepteurs, reliés à un oscilloscope, sont placés face à lui. Remettre dans l'ordre les étapes de la mesure de la longueur d'onde.",
        "etapes": [
            "Placer les deux récepteurs côte à côte : leurs signaux sont en phase",
            "Éloigner lentement l'un des récepteurs de l'émetteur : les signaux se décalent",
            "Compter dix retours en phase et mesurer la distance parcourue par le récepteur",
            r"Diviser cette distance par dix pour obtenir $\lambda$, puis calculer $v = \lambda f$",
        ],
        "explication": r"""1. **Départ en phase** : côte à côte, les deux récepteurs reçoivent le même signal au même instant.
2. **Déplacement** : en éloignant l'un d'eux, on augmente son retard ; ses signaux se décalent sur l'écran.
3. **Dix retours en phase** : chaque retour en phase correspond à un déplacement d'une longueur d'onde ; en compter dix rend la mesure plus précise.
4. **Calcul** : $\lambda = \dfrac{\text{distance}}{10}$, puis $v = \lambda \times f$ (figure).

::: resultat
Côte à côte, éloigner, compter dix retours en phase, diviser par dix.
:::

::: attention Erreur fréquente
Mesurer la distance pour un seul retour en phase : l'erreur de lecture, de l'ordre du millimètre, pèse alors dix fois plus.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un fil élastique agité par un vibreur",
        "partie": _P[2],
        "enonce": r"Un vibreur de fréquence $20$ Hz agite l'extrémité d'un long fil élastique. La figure représente l'aspect du fil à un instant donné. Quelles affirmations sont justes ?",
        "figure": "b5_enonce",
        "choix": [
            r"La longueur d'onde vaut $0{,}60$ m",
            r"Deux points du fil distants de $0{,}30$ m vibrent en phase",
            r"La période de l'onde vaut $50$ ms",
            r"La célérité de l'onde vaut $12\ \mathrm{m \cdot s^{-1}}$",
            "Avec une amplitude deux fois plus grande, la longueur d'onde doublerait",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Longueur d'onde** : sur la figure, deux crêtes voisines sont séparées de $0{,}60$ m ; $2{,}5$ longueurs d'onde occupent $1{,}5$ m : $\lambda = 0{,}60$ m : juste.
2. **Phase** : $0{,}30$ m $= \dfrac{\lambda}{2}$ : ces points vibrent en opposition de phase : faux.
3. **Période et célérité** : $T = \dfrac{1}{20} = 0{,}050$ s $= 50$ ms : juste ; $v = \lambda f = 0{,}60 \times 20 = 12\ \mathrm{m \cdot s^{-1}}$ : juste.
4. **Amplitude** : elle ne change ni la fréquence, ni la célérité, donc ni la longueur d'onde : faux (figure).

::: resultat
Justes : $\lambda = 0{,}60$ m, $T = 50$ ms, $v = 12\ \mathrm{m \cdot s^{-1}}$.
:::

::: attention Erreur fréquente
Prendre pour $\lambda$ la distance entre une crête et le creux suivant : c'est une demi-longueur d'onde.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : ondes périodiques et programmes
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La fréquence d'une note de flûte",
        "partie": _P[2],
        "enonce": r"La figure représente l'enregistrement du son d'une flûte : la tension délivrée par un microphone en fonction du temps. On y compte $5$ périodes en $4{,}0$ ms. Quelle est la fréquence du son ?",
        "figure": "c1_enonce",
        "choix": [r"$1\,250$ Hz", r"$250$ Hz", r"$1{,}25$ Hz", r"$0{,}80$ Hz"],
        "bonne": 0,
        "explication": r"""1. **Période** : $5 T = 4{,}0$ ms, donc $T = \dfrac{4{,}0}{5} = 0{,}80$ ms $= 8{,}0 \times 10^{-4}$ s (figure).
2. **Fréquence** : $f = \dfrac{1}{T} = \dfrac{1}{8{,}0 \times 10^{-4}} = 1\,250$ Hz.
3. **Précision** : mesurer cinq périodes d'un coup divise l'erreur de lecture par cinq.

::: resultat
$f = 1\,250$ Hz.
:::

::: attention Erreur fréquente
Oublier de convertir les millisecondes : $\dfrac{1}{0{,}80} = 1{,}25$ « Hz » est mille fois trop petit.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Ce que parcourt une onde en une période",
        "partie": _P[2],
        "enonce": r"Pendant une période $T$, une onde sinusoïdale progresse d'une longueur d'onde $\lambda$.",
        "reponse": True,
        "explication": r"""1. **Relation** : $\lambda = v \times T$ : la longueur d'onde est la distance parcourue à la célérité $v$ pendant la durée $T$.
2. **Image** : après une période, chaque point a retrouvé son mouvement et l'aspect de la corde s'est décalé d'une longueur d'onde (figure).
3. **Conséquence** : l'onde atteint, une période plus tard, des points situés une longueur d'onde plus loin.

::: resultat
Vrai : en une période, l'onde avance d'une longueur d'onde.
:::

::: attention Erreur fréquente
Croire que chaque point du milieu avance de $\lambda$ en une période : c'est la perturbation qui avance, les points ne font qu'osciller.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le nettoyeur à ultrasons d'un bijoutier",
        "partie": _P[2],
        "enonce": r"Le bac de nettoyage d'un bijoutier, rempli d'eau, est traversé par des ultrasons de fréquence $35$ kHz. Quelle est leur longueur d'onde dans l'eau, où le son se propage à $1\,500\ \mathrm{m \cdot s^{-1}}$ ? Donner le résultat en centimètres.",
        "nature": "nombre",
        "reponses": ["4,3"],
        "acceptees": ["4,3", "4,29", "4,28"],
        "refusees": ["0,043", "0,97", "1,0", "23"],
        "tolerance": 0.05,
        "unite": "cm",
        "placeholder": "longueur d'onde",
        "explication": r"""1. **Conversion** : $f = 35$ kHz $= 35 \times 10^{3}$ Hz $= 35\,000$ Hz.
2. **Calcul** : $\lambda = \dfrac{v}{f} = \dfrac{1\,500}{35\,000} \approx 0{,}043$ m.
3. **Conversion** : $\lambda \approx 4{,}3$ cm (figure).

::: resultat
$\lambda \approx 4{,}3$ cm.
:::

::: attention Erreur fréquente
Prendre la célérité du son dans l'air ($340\ \mathrm{m \cdot s^{-1}}$) : on trouverait environ $1$ cm ; les ultrasons se propagent ici dans l'eau.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Des fréquences calculées en Python",
        "partie": _P[3],
        "enonce": r"""Sur trois enregistrements de sons, on a compté `n` périodes sur une durée `duree`, en millisecondes. Ce programme en déduit la fréquence de chaque son.

```python
mesures = [(4, 5.0), (8, 16.0),
           (3, 1.2)]
for n, duree in mesures:
    T = duree / n
    f = 1000 / T
    print(n, duree, round(f))
```

Associer chaque morceau du programme à son rôle.""",
        "gauche": [r"`for n, duree in mesures:`", r"`duree / n`", r"`1000 / T`", r"`round(f)`"],
        "droite": [
            "Prendre les enregistrements un par un",
            "Période, en millisecondes",
            "Fréquence en hertz, la période étant en millisecondes",
            "Arrondir la fréquence à l'unité",
        ],
        "explication": r"""1. **Boucle** : `for n, duree in mesures:` reprend le calcul pour chaque couple (nombre de périodes, durée).
2. **Période** : `duree / n` divise la durée par le nombre de périodes : $T$ en millisecondes.
3. **Fréquence** : $f = \dfrac{1}{T}$ avec $T$ en secondes, soit $\dfrac{1\,000}{T}$ avec $T$ en millisecondes : c'est `1000 / T`.
4. **Affichage** : le programme affiche `4 5.0 800`, `8 16.0 500` et `3 1.2 2500` (figure).

::: resultat
Boucle : les enregistrements ; `duree / n` : la période ; `1000 / T` : la fréquence ; `round(f)` : l'arrondi.
:::

::: attention Erreur fréquente
Écrire `f = 1 / T` avec $T$ en millisecondes : on obtiendrait des fréquences mille fois trop petites.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "En phase ou en opposition de phase ?",
        "partie": _P[3],
        "enonce": r"""Une onde sinusoïdale de longueur d'onde $\lambda = 0{,}50$ m se propage le long d'une corde. Ce programme compare à $\lambda$ la distance `d` qui sépare un point $O$ de la corde de quatre autres points.

```python
lam = 0.50
for d in [0.25, 0.50, 0.75, 1.1]:
    k = round(d / lam, 2)
    print(d, k)
```

Il affiche `0.25 0.5`, `0.5 1.0`, `0.75 1.5` et `1.1 2.2`. Quelles affirmations sont justes ?""",
        "choix": [
            r"`k` est le nombre de longueurs d'onde qui séparent les deux points",
            r"Le point situé à $0{,}50$ m de $O$ vibre en phase avec $O$",
            r"Le point situé à $0{,}75$ m de $O$ vibre en phase avec $O$, car il est plus loin qu'une longueur d'onde",
            r"Le point situé à $0{,}25$ m de $O$ vibre en opposition de phase avec $O$",
            r"Le point situé à $1{,}1$ m de $O$ vibre en opposition de phase avec $O$",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **Rôle de `k`** : `d / lam` est le nombre de longueurs d'onde contenues dans la distance `d` : juste.
2. **Entier** : $k = 1{,}0$ pour $0{,}50$ m : les points vibrent en phase : juste.
3. **Demi-entier** : $k = 0{,}5$ pour $0{,}25$ m : opposition de phase : juste ; $k = 1{,}5$ pour $0{,}75$ m : opposition de phase aussi, pas en phase : faux.
4. **Ni l'un ni l'autre** : $k = 2{,}2$ pour $1{,}1$ m n'est ni entier ni demi-entier : ces points ne sont ni en phase ni en opposition : faux (figure).

::: resultat
Justes : le sens de `k`, en phase à $0{,}50$ m, en opposition de phase à $0{,}25$ m.
:::

::: attention Erreur fréquente
Croire que deux points éloignés ne peuvent pas vibrer en phase : seule compte la distance comparée à $\lambda$, nombre entier ou demi-entier.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Onde progressive, célérité et retard",
        "intro": "Un train qui démarre, une mouette sur les vagues, un feu d'artifice, un tuyau d'arrosage, un rail frappé au marteau.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Célérité, période et longueur d'onde",
        "intro": "Un câble de tyrolienne, un son qui passe dans l'eau, une sirène, une mesure à deux récepteurs, un fil élastique.",
        "duree": 8,
        "parties": _P[1:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Ondes périodiques et programmes",
        "intro": "Une note de flûte, une onde qui avance d'une longueur d'onde, un nettoyeur à ultrasons, des fréquences et des phases en Python.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
