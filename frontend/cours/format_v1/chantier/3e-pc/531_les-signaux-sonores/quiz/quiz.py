# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Les signaux sonores » (physique-chimie 3e, notion 531).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Parties = les cinq sections du cours ; quiz _P[0:2] (production et propagation),
_P[2:3] (fréquence et hauteur), _P[3:5] (niveau sonore, écho).
Données différentes du cours (orage à 6 s, la du diapason à 440 Hz, T = 2,5 ms, sonar à 0,060 s, falaise à 2 s…),
des exercices et de la fiche : triangle, feu d'artifice à 2,2 s, rail de 680 m, 2 kHz et 800 Hz, flûte à
T = 0,8 ms, 12 Hz / 65 Hz / 9 500 Hz / 48 kHz, sons A (2 ms) et B (5 ms), tronçonneuse à 98 dB, gymnase à
0,25 s, échographie (1 540 m/s, 0,13 ms). Épreuve : la sirène de la mairie (exercice.py).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_531", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 531,
    "titre": "Les signaux sonores",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : production et propagation du son
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "D’où vient un son ?",
        "partie": _P[0],
        "enonce": r"Quand on frappe un triangle (instrument de musique) avec sa baguette, il produit un son. Que fait le triangle ?",
        "choix": [
            r"Il vibre.",
            r"Il chauffe.",
            r"Il émet de la lumière.",
            r"Il se déforme définitivement.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le principe** : un son est toujours produit par un objet qui vibre (figure).
2. **Le triangle** : frappé par la baguette, le métal vibre très vite ; si l’on pose la main dessus, la vibration s’arrête et le son s’éteint.
3. **La transmission** : la vibration du triangle fait vibrer l’air autour de lui, de proche en proche, jusqu’à nos oreilles.

::: resultat
Le triangle vibre.
:::

::: attention Erreur fréquente
Croire que le son « sort » de l’objet comme une matière qui voyage : c’est une vibration qui se transmet de proche en proche, l’air ne se déplace pas jusqu’à l’oreille.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Le son et le vide",
        "partie": _P[1],
        "enonce": r"Affirmation : « Un son peut se propager dans le vide, comme la lumière. »",
        "reponse": False,
        "explication": r"""1. **La cloche à vide** : quand on retire l’air de la cloche, on n’entend plus la sonnerie, alors qu’on la voit toujours (figure).
2. **L’explication** : le son est une vibration qui se transmet de proche en proche dans un milieu matériel (gaz, liquide ou solide) ; dans le vide, il n’y a rien à faire vibrer.
3. **Conclure** : la lumière traverse le vide, pas le son ; l’affirmation est fausse.

::: resultat
Faux : le son a besoin d’un milieu matériel, il ne se propage pas dans le vide.
:::

::: attention Erreur fréquente
Penser que, puisqu’on voit encore la sonnerie dans la cloche vidée, on doit l’entendre : la lumière et le son ne se propagent pas de la même façon.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le feu d’artifice",
        "partie": _P[1],
        "enonce": r"Noah voit éclater une fusée de feu d’artifice, puis entend la détonation $2{,}2$ s plus tard ; la lumière lui parvient presque instantanément. Calculer la distance entre Noah et la fusée, en m (vitesse du son dans l’air : $340$ m/s).",
        "nature": "nombre",
        "reponses": ["748"],
        "acceptees": ["748"],
        "refusees": ["154,5", "3300", "374"],
        "placeholder": "distance en m",
        "explication": r"""1. **Ce qui se passe** : la lumière arrive presque tout de suite ; le retard de $2{,}2$ s est la durée du trajet du son (figure).
2. **La relation** : $d = v \times t$, avec $v = 340$ m/s et $t = 2{,}2$ s.
3. **Calculer** : $d = 340 \times 2{,}2 = 748$ m.

::: resultat
La fusée a éclaté à $748$ m de Noah.
:::

::: attention Erreur fréquente
Diviser la vitesse par la durée ($340 \div 2{,}2$), ou diviser par $2$ comme pour un écho : ici, le son ne fait qu’un aller, de la fusée jusqu’à Noah.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "De la guitare à l’oreille",
        "partie": _P[0],
        "enonce": r"Zoé pince une corde de sa guitare ; son frère, assis à côté, entend la note. Remettre dans l’ordre les étapes, de la guitare jusqu’à la sensation sonore.",
        "etapes": [
            r"La corde vibre.",
            r"L’air vibre de proche en proche.",
            r"Le tympan vibre.",
            r"Le cerveau interprète le signal.",
        ],
        "explication": r"""1. **L’émetteur** : la corde pincée vibre ; c’est elle qui produit le son (figure).
2. **La propagation** : la vibration se transmet à l’air, qui vibre de proche en proche jusqu’à l’oreille.
3. **Le récepteur** : l’air fait vibrer le tympan, et le cerveau interprète ce signal comme un son.

::: resultat
La corde vibre ; l’air vibre de proche en proche ; le tympan vibre ; le cerveau interprète le signal.
:::

::: attention Erreur fréquente
Placer le cerveau avant le tympan, ou oublier l’air : sans milieu pour transmettre la vibration, le son n’arriverait pas jusqu’à l’oreille.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "L’oreille contre le rail",
        "partie": _P[1],
        "enonce": r"Sur une voie désaffectée, on frappe un rail d’acier avec un marteau. Tom se trouve à $680$ m, l’oreille collée contre le rail (vitesse du son : $340$ m/s dans l’air, environ $5\,000$ m/s dans l’acier). Cocher les affirmations justes.",
        "choix": [
            r"Tom entend d’abord le son transmis par le rail.",
            r"Le son se propage plus vite dans l’air que dans l’acier.",
            r"Le son transmis par l’air met $2$ s pour arriver.",
            r"Les deux sons arrivent en même temps, car ils sont produits au même instant.",
            r"Le son transmis par le rail arrive en environ $0{,}14$ s.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Les durées** : $t = \dfrac{d}{v}$ ; par le rail, $t = 680 \div 5\,000 \approx 0{,}14$ s ; par l’air, $t = 680 \div 340 = 2$ s (figure).
2. **Comparer** : le son est bien plus rapide dans l’acier que dans l’air ; Tom entend donc deux coups, d’abord celui du rail, puis celui de l’air.
3. **Les affirmations fausses** : les deux sons partent ensemble, mais pas à la même vitesse : ils n’arrivent donc pas en même temps.

::: resultat
Vraies : Tom entend d’abord le son transmis par le rail ; le son transmis par l’air met $2$ s pour arriver ; le son transmis par le rail arrive en environ $0{,}14$ s.
:::

::: attention Erreur fréquente
Croire que le son va plus vite dans l’air que dans les solides : c’est l’inverse, il est environ quinze fois plus rapide dans l’acier.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : fréquence et hauteur
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L’unité de fréquence",
        "partie": _P[2],
        "enonce": r"Dans quelle unité s’exprime la fréquence d’un son ?",
        "choix": [
            r"Le hertz (Hz).",
            r"Le décibel (dB).",
            r"La seconde (s).",
            r"Le mètre par seconde (m/s).",
        ],
        "bonne": 0,
        "explication": r"""1. **La définition** : la fréquence $f$ est le nombre de vibrations par seconde ; elle se calcule par $f = \dfrac{1}{T}$ (figure).
2. **Son unité** : le hertz (Hz) ; $1$ Hz correspond à une vibration par seconde, et $1$ kHz $= 1\,000$ Hz.
3. **Les autres unités** : le décibel mesure le niveau sonore, la seconde une durée (comme la période), le mètre par seconde une vitesse.

::: resultat
La fréquence s’exprime en hertz (Hz).
:::

::: attention Erreur fréquente
Confondre fréquence et niveau sonore : les hertz disent si le son est grave ou aigu, les décibels s’il est faible ou fort.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Lequel est le plus aigu ?",
        "partie": _P[2],
        "enonce": r"Affirmation : « Un son de $2$ kHz est plus aigu qu’un son de $800$ Hz. »",
        "reponse": True,
        "explication": r"""1. **La même unité** : $2$ kHz $= 2 \times 1\,000 = 2\,000$ Hz (figure).
2. **La règle** : plus la fréquence est grande, plus le son est aigu.
3. **Comparer** : $2\,000$ Hz $> 800$ Hz ; le son de $2$ kHz est le plus aigu : l’affirmation est vraie.

::: resultat
Vrai : $2$ kHz $= 2\,000$ Hz, une fréquence plus grande que $800$ Hz.
:::

::: attention Erreur fréquente
Comparer $2$ et $800$ sans convertir : $2$ kHz n’est pas « plus petit » que $800$ Hz, il vaut $2\,000$ Hz.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La note d’une flûte",
        "partie": _P[2],
        "enonce": r"Sur l’oscillogramme du son d’une flûte à bec, on mesure une période $T = 0{,}8$ ms. Calculer la fréquence de ce son, en Hz.",
        "nature": "nombre",
        "reponses": ["1250"],
        "acceptees": ["1250"],
        "refusees": ["1,25", "800", "0,0008"],
        "placeholder": "fréquence en Hz",
        "explication": r"""1. **Convertir la période** : $T = 0{,}8$ ms $= 0{,}000\,8$ s, car $1$ ms $= 0{,}001$ s (figure).
2. **La relation** : $f = \dfrac{1}{T}$, avec $T$ en secondes et $f$ en hertz.
3. **Calculer** : $f = \dfrac{1}{0{,}000\,8} = 1\,250$ Hz.

::: resultat
La fréquence vaut $1\,250$ Hz.
:::

::: attention Erreur fréquente
Garder $T$ en millisecondes : $\dfrac{1}{0{,}8} = 1{,}25$ donne des kilohertz, pas des hertz ; on convertit d’abord la période en secondes.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Infrasons, sons audibles, ultrasons",
        "partie": _P[2],
        "enonce": r"Associer chaque fréquence au type de son correspondant, pour l’oreille humaine.",
        "gauche": [r"$12$ Hz", r"$65$ Hz", r"$9\,500$ Hz", r"$48$ kHz"],
        "droite": [r"Infrason", r"Son audible grave", r"Son audible aigu", r"Ultrason"],
        "explication": r"""1. **Les limites** : l’oreille humaine perçoit de $20$ Hz à $20\,000$ Hz ; en dessous, ce sont des infrasons ; au-dessus, des ultrasons (figure).
2. **Convertir** : $48$ kHz $= 48\,000$ Hz, au-dessus de $20\,000$ Hz.
3. **Classer** : $12$ Hz $< 20$ Hz, c’est un infrason ; $65$ Hz est audible et grave ; $9\,500$ Hz est audible et aigu ; $48\,000$ Hz est un ultrason.

::: resultat
$12$ Hz : infrason ; $65$ Hz : son audible grave ; $9\,500$ Hz : son audible aigu ; $48$ kHz : ultrason.
:::

::: attention Erreur fréquente
Classer $48$ kHz parmi les sons audibles en lisant « $48$ » : il faut convertir en hertz avant de comparer aux limites $20$ Hz et $20\,000$ Hz.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Deux oscillogrammes",
        "partie": _P[2],
        "enonce": r"Deux sons A et B ont été enregistrés avec les mêmes réglages (figure). Cocher les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"Le son A est plus grave que le son B.",
            r"La période du son A vaut $2$ ms.",
            r"La fréquence du son B vaut $0{,}2$ Hz.",
            r"La fréquence du son B vaut $200$ Hz.",
            r"Les deux sons sont audibles par l’oreille humaine.",
        ],
        "bonnes": [1, 3, 4],
        "explication": r"""1. **Lire les périodes** : le son A fait $5$ motifs en $10$ ms, donc $T_A = 2$ ms ; le son B en fait $2$, donc $T_B = 5$ ms (figure).
2. **Calculer les fréquences** : $f_A = \dfrac{1}{0{,}002} = 500$ Hz et $f_B = \dfrac{1}{0{,}005} = 200$ Hz ; calculer $1 \div 5 = 0{,}2$ sans convertir les millisecondes ne donne pas des hertz.
3. **Comparer et classer** : $500$ Hz $> 200$ Hz, le son A est le plus aigu ; les deux fréquences sont comprises entre $20$ Hz et $20\,000$ Hz : les deux sons sont audibles.

::: resultat
Vraies : la période du son A vaut $2$ ms ; la fréquence du son B vaut $200$ Hz ; les deux sons sont audibles par l’oreille humaine.
:::

::: attention Erreur fréquente
Croire que le son aux motifs les plus longs est le plus aigu : une période plus longue signifie une fréquence plus petite, donc un son plus grave.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : niveau sonore et écho
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Mesurer un niveau sonore",
        "partie": _P[3],
        "enonce": r"Avec quel appareil mesure-t-on un niveau sonore, et dans quelle unité ?",
        "choix": [
            r"Avec un sonomètre, en décibels (dB).",
            r"Avec un oscilloscope, en hertz (Hz).",
            r"Avec un sonomètre, en hertz (Hz).",
            r"Avec un voltmètre, en décibels (dB).",
        ],
        "bonne": 0,
        "explication": r"""1. **L’appareil** : le sonomètre capte le son avec un micro et affiche le niveau sonore (figure).
2. **L’unité** : le niveau sonore s’exprime en décibels (dB) ; plus l’amplitude de la vibration est grande, plus il est élevé.
3. **Les autres propositions** : l’oscilloscope montre le signal (on y lit une période, d’où une fréquence en hertz) ; le voltmètre mesure une tension.

::: resultat
On mesure un niveau sonore avec un sonomètre, en décibels (dB).
:::

::: attention Erreur fréquente
Confondre le hertz et le décibel : la fréquence (Hz) fixe la hauteur du son, le niveau sonore (dB) sa force.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Quel bruit est dangereux ?",
        "partie": _P[3],
        "enonce": r"Lequel de ces bruits devient dangereux pour l’oreille si l’on y reste exposé longtemps ?",
        "choix": [
            r"Une tronçonneuse à $98$ dB.",
            r"Une conversation à $62$ dB.",
            r"Un lave-vaisselle à $47$ dB.",
            r"Une bibliothèque à $35$ dB.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le seuil de danger** : à partir de $85$ dB environ, une exposition prolongée abîme l’oreille (figure).
2. **Comparer** : $98$ dB $> 85$ dB ; $62$ dB, $47$ dB et $35$ dB restent en dessous.
3. **Conclure** : seule la tronçonneuse est dangereuse ; la personne qui l’utilise doit porter un casque antibruit.

::: resultat
La tronçonneuse à $98$ dB.
:::

::: attention Erreur fréquente
Penser que le danger commence seulement quand le bruit fait mal : la douleur n’arrive que vers $120$ dB, mais l’oreille s’abîme dès $85$ dB si l’exposition dure.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Aigu ou fort ?",
        "partie": _P[3],
        "enonce": r"Affirmation : « Un son très aigu peut être faible, et un son grave peut être très fort. »",
        "reponse": True,
        "explication": r"""1. **La hauteur** : grave ou aigu, elle dépend de la fréquence, c’est-à-dire de la durée d’un motif (figure).
2. **Le niveau sonore** : faible ou fort, il dépend de l’amplitude de la vibration.
3. **Conclure** : ce sont deux grandeurs indépendantes ; un léger sifflement est aigu et faible, le grondement d’un camion est grave et fort : l’affirmation est vraie.

::: resultat
Vrai : la hauteur dépend de la fréquence, le niveau sonore de l’amplitude.
:::

::: attention Erreur fréquente
Confondre « aigu » et « fort » : monter le volume ne rend pas un son plus aigu, cela augmente seulement son amplitude.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "L’écho du gymnase",
        "partie": _P[4],
        "enonce": r"Dans un gymnase vide, Inès frappe dans ses mains face au mur du fond et entend l’écho $0{,}25$ s plus tard. Calculer la distance entre Inès et le mur, en m (vitesse du son dans l’air : $340$ m/s).",
        "nature": "nombre",
        "reponses": ["42,5"],
        "acceptees": ["42,5"],
        "refusees": ["85", "187,5", "1360"],
        "placeholder": "distance en m",
        "explication": r"""1. **Le trajet** : en $0{,}25$ s, le son va jusqu’au mur et revient : il parcourt deux fois la distance $d$ (figure).
2. **La relation** : $d = \dfrac{v \times t}{2}$.
3. **Calculer** : $d = \dfrac{340 \times 0{,}25}{2} = \dfrac{85}{2} = 42{,}5$ m.

::: resultat
Le mur est à $42{,}5$ m d’Inès.
:::

::: attention Erreur fréquente
Oublier de diviser par $2$ : $340 \times 0{,}25 = 85$ m est la longueur de l’aller-retour, pas la distance jusqu’au mur.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une échographie",
        "partie": _P[4],
        "enonce": r"Lors d’une échographie, la sonde émet des ultrasons qui se propagent à $1\,540$ m/s dans le corps ; l’écho renvoyé par un organe revient $0{,}13$ ms après l’émission (figure). Cocher les affirmations justes.",
        "figure": "c5_enonce",
        "choix": [
            r"L’organe est à $1\,540 \times 0{,}13 \approx 200$ m de la sonde.",
            r"Les ultrasons utilisés sont inaudibles pour l’oreille humaine.",
            r"Pendant ces $0{,}13$ ms, les ultrasons font l’aller et le retour.",
            r"On ne divise par $2$ que pour un écho dans l’air.",
            r"L’organe se trouve à environ $10$ cm sous la sonde.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Le trajet** : pendant $0{,}13$ ms, les ultrasons vont jusqu’à l’organe et reviennent : $d = \dfrac{v \times t}{2}$, quel que soit le milieu (figure).
2. **Convertir et calculer** : $t = 0{,}13$ ms $= 0{,}000\,13$ s ; $d = \dfrac{1\,540 \times 0{,}000\,13}{2} \approx 0{,}10$ m, soit environ $10$ cm ; garder les millisecondes et oublier la division donnerait $200$ m, absurde pour un corps humain.
3. **Les ultrasons** : leur fréquence dépasse $20$ kHz ; ils sont donc inaudibles et ne gênent pas le patient.

::: resultat
Vraies : les ultrasons utilisés sont inaudibles pour l’oreille humaine ; pendant ces $0{,}13$ ms, les ultrasons font l’aller et le retour ; l’organe se trouve à environ $10$ cm sous la sonde.
:::

::: attention Erreur fréquente
Oublier de convertir les millisecondes en secondes : un résultat de plusieurs centaines de mètres dans un corps humain doit alerter.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "La production et la propagation du son",
        "intro": "Un son naît d’une vibration, il a besoin d’un milieu matériel ; vitesse du son dans l’air et dans l’acier, calcul d’une distance.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Fréquence et hauteur d’un son",
        "intro": "Le hertz, période et fréquence, grave ou aigu, infrasons, sons audibles et ultrasons, lecture d’oscillogrammes.",
        "duree": 8,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Le niveau sonore et l’écho",
        "intro": "Sonomètre et décibels, seuil de danger, hauteur et niveau, distance mesurée par un écho, échographie.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
