# -*- coding: utf-8 -*-
r"""Quiz du chapitre « États et changements d'état de la matière » (physique-chimie 3e, notion 516).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Parties = les cinq sections du cours ; quiz _P[0:2] (états, modèle particulaire),
_P[2:3] (changements d'état), _P[3:5] (corps pur ou mélange, conservation).
Données différentes du cours (caillou, lait, huile, seringue, beurre, lave, linge, canette, givre du pare-brise,
courbes de l'eau pure et salée, éthanol, mercure, fer, flacon 48,6 g / 68,6 g, bouteille de 2,0 L), de la fiche et des
exercices (récipients A B C, triangle A-F, flacon de Lina, Tom, eau salée, acides gras, bouteille de Sacha, linge,
glaçons d'Inès, sel sur les routes, cycle de l'eau, gallium) : sirop 250 mL ; parfum ; ballon gonflé ; étain ;
lunettes, naphtaline, bonhomme de neige ; casserole et verre ; palier à 15 °C ; solide blanc à 120 °C ; glace de −30 °C
à 130 °C ; 120 g de glace ; gourde de 600 mL. Épreuve : la glace minute du chef Hugo, azote liquide (exercice.py).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_516", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 516,
    "titre": "États et changements d'état de la matière",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : états et modèle particulaire
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un liquide change de récipient",
        "partie": _P[0],
        "enonce": r"On verse $250$ mL de sirop d’un verre haut et étroit dans un bol large. Qu’est-ce qui change ?",
        "choix": [
            r"Sa forme seulement : son volume reste $250$ mL.",
            r"Son volume seulement : sa forme reste la même.",
            r"Sa forme et son volume.",
            r"Rien : un liquide garde sa forme.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le sirop est un liquide** : il a un volume propre mais pas de forme propre (figure).
2. **Sa forme** : il prend celle du récipient, étroite et haute dans le verre, large et basse dans le bol.
3. **Son volume** : il reste $250$ mL ; aucune goutte n’a été ajoutée ni perdue.

::: resultat
Seule la forme change ; le volume reste $250$ mL.
:::

::: attention Erreur fréquente
Croire que le volume diminue parce que le niveau baisse dans le bol : le liquide est simplement plus étalé.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un parfum dans toute la pièce",
        "partie": _P[0],
        "enonce": r"On ouvre un flacon de parfum dans une pièce fermée ; au bout d’un moment, on sent le parfum partout. Affirmation : « Le parfum, à l’état gazeux, occupe tout l’espace disponible de la pièce. »",
        "reponse": True,
        "explication": r"""1. **L’état du parfum que l’on sent** : il est gazeux ; ses particules arrivent jusqu’au nez (figure).
2. **La propriété d’un gaz** : il n’a ni forme propre ni volume propre ; il occupe tout l’espace disponible.
3. **Conclure** : le parfum gazeux se répand dans toute la pièce ; l’affirmation est vraie.

::: resultat
Vrai : un gaz occupe tout l’espace disponible.
:::

::: attention Erreur fréquente
Croire qu’un gaz reste au-dessus de son flacon : il n’a pas de volume propre et se répand partout.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Expliquer avec le modèle",
        "partie": _P[1],
        "enonce": r"Associer chaque propriété à son explication par le modèle particulaire.",
        "gauche": [
            r"Un gaz est compressible.",
            r"Un solide a une forme propre.",
            r"Un liquide prend la forme du récipient.",
            r"Un liquide est presque incompressible.",
        ],
        "droite": [
            r"Ses particules sont éloignées : il y a du vide entre elles.",
            r"Ses particules sont rangées et vibrent sur place.",
            r"Ses particules glissent les unes sur les autres.",
            r"Ses particules se touchent déjà.",
        ],
        "explication": r"""1. **Le gaz** : ses particules sont éloignées ; on peut les rapprocher, d’où la compression (figure).
2. **Le solide** : ses particules sont rangées et ne changent pas de place ; il garde sa forme.
3. **Le liquide** : ses particules glissent les unes sur les autres, d’où la forme du récipient ; mais elles se touchent déjà, on ne peut presque pas le comprimer.

::: resultat
Compressible : particules éloignées ; forme propre : particules rangées ; forme du récipient : particules qui glissent ; presque incompressible : particules qui se touchent.
:::

::: attention Erreur fréquente
Dire que les particules d’un liquide sont éloignées : elles se touchent, seul leur désordre le distingue d’un solide.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Gonfler un ballon",
        "partie": _P[1],
        "enonce": r"Un ballon de football est déjà rond, mais mou. Avec une pompe, on y fait entrer de l’air : il devient dur, sans grossir (figure). Comment décrire l’air du ballon après le gonflage ?",
        "figure": "a4_enonce",
        "choix": [
            r"Plus de particules, plus rapprochées, toujours en désordre.",
            r"Les mêmes particules, devenues plus grosses.",
            r"Des particules rangées en lignes, comme dans un solide.",
            r"Le même nombre de particules, plus éloignées.",
        ],
        "bonne": 0,
        "explication": r"""1. **Ce que fait la pompe** : elle ajoute de l’air, donc des particules, dans un volume qui ne change presque pas (figure).
2. **Le modèle** : plus de particules dans le même volume, elles sont plus rapprochées ; c’est possible car un gaz est compressible.
3. **L’état** : l’air reste un gaz, ses particules restent en désordre ; elles ne grossissent pas et ne se rangent pas.

::: resultat
Après le gonflage : plus de particules, plus rapprochées, toujours en désordre.
:::

::: attention Erreur fréquente
Penser que les particules « gonflent » : leur taille ne change jamais, seuls leur nombre et leur écartement changent.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Vrai ou faux sur les molécules d’eau",
        "partie": _P[1],
        "enonce": r"Cocher les affirmations justes.",
        "choix": [
            r"Dans un glaçon, les molécules d’eau vibrent sur place.",
            r"Les molécules de la vapeur d’eau sont plus grosses que celles de l’eau liquide.",
            r"Les particules d’un gaz se déplacent dans tout le récipient.",
            r"Dans un liquide, les particules sont éloignées les unes des autres.",
            r"La glace, l’eau liquide et la vapeur d’eau sont formées des mêmes molécules.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Le solide et le gaz** : dans la glace, les molécules sont rangées et vibrent sur place (vrai) ; dans un gaz, elles se déplacent dans tout le récipient (vrai) (figure).
2. **Les erreurs** : une molécule garde la même taille d’un état à l’autre (faux) ; dans un liquide, les particules se touchent (faux).
3. **Les mêmes molécules** : glace, eau liquide et vapeur sont formées de molécules d’eau ; seuls leur disposition et leur mouvement changent (vrai).

::: resultat
Vraies : dans un glaçon, les molécules vibrent sur place ; les particules d’un gaz se déplacent dans tout le récipient ; glace, eau liquide et vapeur sont formées des mêmes molécules.
:::

::: attention Erreur fréquente
Confondre « éloignées » et « désordonnées » : le liquide est désordonné, mais ses particules restent rapprochées.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : les six changements d'état
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Couler une figurine",
        "partie": _P[2],
        "enonce": r"Un artisan coule de l’étain liquide dans un moule ; en refroidissant, l’étain devient solide. Comment s’appelle ce changement d’état ?",
        "choix": [r"La solidification", r"La fusion", r"La condensation", r"La liquéfaction"],
        "bonne": 0,
        "explication": r"""1. **L’état de départ** : l’étain est liquide (figure).
2. **L’état d’arrivée** : il devient solide ; il faut le refroidir.
3. **Le nom** : liquide → solide, c’est une solidification.

::: resultat
C’est une solidification.
:::

::: attention Erreur fréquente
Confondre avec la fusion, qui est le sens inverse : solide → liquide, quand on chauffe.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Nommer un changement d’état",
        "partie": _P[2],
        "enonce": r"Associer chaque situation à son changement d’état.",
        "gauche": [
            r"Des lunettes froides se couvrent de buée en entrant dans une pièce chaude.",
            r"Une boule de naphtaline disparaît peu à peu dans l’armoire, sans laisser de liquide.",
            r"Des cristaux de glace se forment sur les parois du congélateur, à partir de la vapeur d’eau de l’air.",
            r"Un bonhomme de neige fond au soleil.",
        ],
        "droite": [r"Liquéfaction", r"Sublimation", r"Condensation", r"Fusion"],
        "explication": r"""1. **La buée** : la vapeur d’eau de l’air (gaz) devient de l’eau liquide sur le verre froid : liquéfaction (figure).
2. **La naphtaline** : solide → gaz, sans passer par le liquide : sublimation.
3. **Les cristaux de glace** : gaz → solide directement : condensation ; **le bonhomme de neige** : solide → liquide : fusion.

::: resultat
Buée : liquéfaction ; naphtaline : sublimation ; cristaux de glace : condensation ; bonhomme de neige : fusion.
:::

::: attention Erreur fréquente
Appeler « condensation » la buée : la buée est liquide, c’est une liquéfaction.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Le mot exact",
        "partie": _P[2],
        "enonce": r"Affirmation : « En physique-chimie, le passage de l’état gazeux à l’état liquide s’appelle la condensation. »",
        "reponse": False,
        "explication": r"""1. **Gaz → liquide** : c’est une liquéfaction (la buée sur un miroir) (figure).
2. **Gaz → solide** : c’est une condensation (le givre).
3. **Conclure** : dans la vie courante, on dit souvent « condensation » pour la buée, mais en physique-chimie le mot exact est liquéfaction ; l’affirmation est fausse.

::: resultat
Faux : gaz → liquide s’appelle la liquéfaction ; la condensation est le passage gaz → solide.
:::

::: attention Erreur fréquente
Reprendre le mot de la vie courante : au brevet, on attend « liquéfaction » pour le passage gaz → liquide.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Chauffer ou refroidir ?",
        "partie": _P[2],
        "enonce": r"Cocher les changements d’état pour lesquels il faut, en général, chauffer.",
        "choix": [r"La fusion", r"La solidification", r"La vaporisation", r"La liquéfaction", r"La sublimation"],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Le sens de chaque changement** : fusion s → l, solidification l → s, vaporisation l → g, liquéfaction g → l, sublimation s → g (figure).
2. **Vers le gaz** (fusion, vaporisation, sublimation) : la matière reçoit de l’énergie, il faut chauffer.
3. **Vers le solide** (solidification, liquéfaction) : la matière cède de l’énergie, il faut refroidir.

::: resultat
Vraies : la fusion, la vaporisation et la sublimation.
:::

::: attention Erreur fréquente
Penser que la liquéfaction demande de chauffer parce qu’elle produit un liquide : on part d’un gaz, il faut le refroidir.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "Deux façons de se vaporiser",
        "partie": _P[2],
        "enonce": r"Dans une casserole sur le feu, des bulles naissent dans toute l’eau, à $100$ °C. Dans un verre oublié sur une étagère, le niveau de l’eau baisse lentement en une semaine, à $20$ °C. Que se passe-t-il ?",
        "choix": [
            r"Deux vaporisations : une ébullition dans la casserole, une évaporation dans le verre.",
            r"Deux vaporisations : une évaporation dans la casserole, une ébullition dans le verre.",
            r"Une vaporisation dans la casserole, une sublimation dans le verre.",
            r"Une ébullition dans la casserole ; dans le verre, l’eau disparaît sans changer d’état.",
        ],
        "bonne": 0,
        "explication": r"""1. **Dans les deux cas**, l’eau liquide devient de la vapeur : ce sont deux vaporisations (figure).
2. **La casserole** : des bulles de vapeur dans tout le liquide, à une température précise ($100$ °C) : ébullition.
3. **Le verre** : lente, à la surface, à $20$ °C : évaporation ; l’eau ne disparaît pas, elle passe dans l’air sous forme de vapeur.

::: resultat
Une ébullition dans la casserole et une évaporation dans le verre : deux vaporisations.
:::

::: attention Erreur fréquente
Croire que l’eau ne se vaporise qu’à $100$ °C : l’évaporation se produit à toute température.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : corps pur, mélange, conservation
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Lire un palier",
        "partie": _P[3],
        "enonce": r"On laisse refroidir un liquide inconnu et on relève sa température (figure). Que peut-on conclure ?",
        "figure": "c1_enonce",
        "choix": [
            r"C’est un corps pur, qui se solidifie à $15$ °C.",
            r"C’est un mélange, car sa température reste constante pendant $9$ minutes.",
            r"C’est un corps pur, qui bout à $15$ °C.",
            r"Le refroidissement s’est arrêté entre $t = 5$ min et $t = 14$ min.",
        ],
        "bonne": 0,
        "explication": r"""1. **Chercher une partie horizontale** : de $t = 5$ min à $t = 14$ min, la température reste à $15$ °C ; c’est un palier (figure).
2. **Un palier, donc un corps pur** : un mélange n’a pas de palier.
3. **Nommer le changement d’état** : on refroidit un liquide, qui devient solide ; le palier est une solidification, à $15$ °C. Pendant le palier, le corps cède toujours de l’énergie.

::: resultat
C’est un corps pur, qui se solidifie à $15$ °C.
:::

::: attention Erreur fréquente
Croire que le refroidissement s’arrête pendant le palier : le corps continue de céder de l’énergie, mais il change d’état sans que sa température varie.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La durée d’une fusion",
        "partie": _P[3],
        "enonce": r"On chauffe régulièrement un solide blanc et on relève sa température (figure). Combien de minutes dure sa fusion ?",
        "figure": "c2_enonce",
        "nature": "nombre",
        "reponses": ["8"],
        "acceptees": ["8"],
        "refusees": ["4", "12", "120", "14"],
        "placeholder": "durée en min",
        "explication": r"""1. **Repérer le palier** : la température reste à $120$ °C, c’est la fusion (figure).
2. **Lire le début et la fin** sur l’axe du temps : le palier va de $t = 4$ min à $t = 12$ min.
3. **Calculer la durée** : $12 - 4 = 8$ min.

::: resultat
La fusion dure $8$ minutes.
:::

::: attention Erreur fréquente
Donner l’instant de fin ($12$ min) au lieu de la durée : on fait la différence entre la fin et le début du palier.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "De la glace à la vapeur",
        "partie": _P[3],
        "enonce": r"On chauffe régulièrement de la glace prise à $-30$ °C jusqu’à obtenir de la vapeur d’eau à $130$ °C. Ranger les étapes dans l’ordre.",
        "etapes": [
            r"La glace se réchauffe de $-30$ °C à $0$ °C.",
            r"La glace fond à $0$ °C : la température reste constante.",
            r"L’eau liquide se réchauffe de $0$ °C à $100$ °C.",
            r"L’eau bout à $100$ °C : la température reste constante.",
            r"La vapeur d’eau se réchauffe au-dessus de $100$ °C.",
        ],
        "explication": r"""1. **Avant chaque palier**, la température monte : d’abord la glace, de $-30$ °C à $0$ °C (figure).
2. **Les deux paliers de l’eau pure** : la fusion à $0$ °C, puis, après le réchauffement de l’eau liquide, l’ébullition à $100$ °C.
3. **À la fin**, il ne reste que de la vapeur, dont la température monte jusqu’à $130$ °C.

::: resultat
Glace qui se réchauffe ; fusion à $0$ °C ; eau liquide qui se réchauffe ; ébullition à $100$ °C ; vapeur qui se réchauffe.
:::

::: attention Erreur fréquente
Oublier que la température reste constante pendant chaque changement d’état : la courbe d’un corps pur a deux paliers.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Un glaçon qui fond",
        "partie": _P[4],
        "enonce": r"Dans un flacon fermé, $120$ g de glace fondent complètement. Affirmation : « On obtient $120$ g d’eau liquide, qui occupe un volume plus petit que celui de la glace. »",
        "reponse": True,
        "explication": r"""1. **La masse se conserve** : les molécules d’eau sont les mêmes et aussi nombreuses ; on obtient $120$ g d’eau liquide (figure).
2. **Le volume change** : $120$ g d’eau liquide occupent $120$ mL ; en glace, ils occupaient $120 \times 1{,}09 = 130{,}8$ mL.
3. **Conclure** : l’eau est une exception, elle prend moins de place liquide que solide ; l’affirmation est vraie.

::: resultat
Vrai : $120$ g d’eau liquide, de volume $120$ mL, plus petit que les $130{,}8$ mL de glace.
:::

::: attention Erreur fréquente
Penser que le volume reste le même, comme la masse : seule la masse est conservée.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "saisie",
        "niveau": "Approfondissement",
        "theme": "La gourde au congélateur",
        "partie": _P[4],
        "enonce": r"Noé met au congélateur une gourde contenant $600$ mL d’eau liquide. Sachant que $1{,}00$ L d’eau liquide donne $1{,}09$ L de glace, quel volume, en mL, occupe la glace obtenue ?",
        "nature": "nombre",
        "reponses": ["654"],
        "acceptees": ["654"],
        "refusees": ["600", "550", "6,54", "609"],
        "placeholder": "volume en mL",
        "explication": r"""1. **La donnée** : chaque litre d’eau liquide donne $1{,}09$ L de glace ; le volume est multiplié par $1{,}09$ (figure).
2. **Le calcul** : $600 \times 1{,}09 = 654$ mL.
3. **Contrôle** : la glace prend plus de place que l’eau ($654 > 600$), et sa masse reste $600$ g.

::: resultat
La glace occupe $654$ mL.
:::

::: attention Erreur fréquente
Diviser par $1{,}09$ (on trouverait environ $550$ mL) : l’eau augmente de volume en gelant, on multiplie.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Les états de la matière et le modèle particulaire",
        "intro": "Forme et volume propres, gaz qui occupe tout l’espace, particules rapprochées ou éloignées, rangées ou en désordre.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Les six changements d’état",
        "intro": "Nommer un changement d’état, choisir le mot exact, chauffer ou refroidir, évaporation ou ébullition.",
        "duree": 8,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Corps pur, mélange et conservation de la masse",
        "intro": "Lire un palier, mesurer une durée, ordonner les étapes d’un chauffage, masse conservée et volume qui change.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
