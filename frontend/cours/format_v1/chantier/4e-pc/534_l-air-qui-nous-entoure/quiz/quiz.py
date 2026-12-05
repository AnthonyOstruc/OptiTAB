# -*- coding: utf-8 -*-
r"""Quiz du chapitre « L'air qui nous entoure » (PC 4e, notion 534).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py (molécules de l'air, cuve à eau, balance, manomètre repris du cours).
Parties = les cinq sections de contenu du cours ; la section VI « Les erreurs à éviter » récapitule les pièges des
parties I à V : chacun est repris dans les erreurs fréquentes des corrections, elle n'est donc pas une partie à part
du bilan. Quiz _P[0:2] (composition, masse), _P[2:3] (compressibilité et pression), _P[3:5] (pression
atmosphérique, gaz dissous).
Données différentes du cours (bouteille de 5 L ; modèle 12 + 3 ; ballon de basket 600,0 → 603,6 g, 3,0 L ; chambre
30 m³ ; seringue 60 → 30 mL, 1 000 → 2 000 hPa ; plongée 200 bar ; 800 hPa à 2 000 m, mont Blanc 560 hPa ;
1 030 et 980 hPa ; 9,1 et 14,6 mg/L ; limonade), des exercices (salle 10 × 8 × 2,5 m et 200 m³ ; volley 260,0 →
263,0 g ; seringue 60-50-40-30 mL ; pneu de Nora ; Lucas 18,50 g ; eau gazeuse ; truites 7 mg/L, aquarium 60 L ;
sachet de chips à 2 000 m ; eau de chaux) et de la fiche.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_534", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 534,
    "titre": "L'air qui nous entoure",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : composition et masse de l'air
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le gaz le plus abondant",
        "partie": _P[0],
        "enonce": r"Quel gaz est le plus abondant dans l’air que nous respirons ?",
        "choix": [r"Le diazote.", r"Le dioxygène.", r"Le dioxyde de carbone.", r"La vapeur d’eau."],
        "bonne": 0,
        "explication": r"""1. **Un mélange** : l’air est un mélange de plusieurs gaz (figure).
2. **Les proportions** : en volume, environ $78$ % de diazote, $21$ % de dioxygène et $1$ % d’autres gaz (argon, dioxyde de carbone…).
3. **La conclusion** : le diazote représente presque les quatre cinquièmes de l’air ; c’est le plus abondant.

::: resultat
Le gaz le plus abondant dans l’air est le diazote.
:::

::: attention Erreur fréquente
Répondre « le dioxygène » parce que c’est le gaz que l’on respire : il ne représente qu’environ un cinquième de l’air.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Un dessin de l’air",
        "partie": _P[0],
        "enonce": r"Un élève a représenté l’air d’une boîte fermée avec le modèle particulaire (figure). Affirmation : « Ce dessin représente correctement l’air. »",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **Le comptage** : le dessin montre $4$ molécules de diazote et $16$ molécules de dioxygène (figure).
2. **La composition de l’air** : environ $78$ % de diazote et $21$ % de dioxygène, soit à peu près $4$ molécules de diazote pour $1$ de dioxygène.
3. **La conclusion** : l’élève a inversé les deux gaz ; il fallait $16$ molécules de diazote et $4$ de dioxygène. L’affirmation est fausse.

::: resultat
Faux : il faudrait $4$ fois plus de molécules de diazote que de dioxygène.
:::

::: attention Erreur fréquente
Représenter l’air surtout avec du dioxygène : l’air est surtout du diazote ($78$ %).
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le dioxygène d’un coffre",
        "partie": _P[0],
        "enonce": r"Le coffre vide d’une voiture contient $450$ L d’air. Quel volume de dioxygène contient-il ? Donner la réponse en litres.",
        "nature": "nombre",
        "reponses": ["94,5"],
        "acceptees": ["94,5", "94.5", "94,50"],
        "refusees": ["351", "21", "2142,9"],
        "unite": "L",
        "placeholder": "volume en L",
        "explication": r"""1. **Le pourcentage** : l’air contient environ $21$ % de dioxygène, en volume (figure).
2. **Le calcul** : $V = 450 \times \dfrac{21}{100} = 94{,}5$ L.
3. **La vérification** : c’est un peu plus d’un cinquième de $450$ L ($450 \div 5 = 90$ L), ce qui est cohérent.

::: resultat
Le coffre contient environ $94{,}5$ L de dioxygène.
:::

::: attention Erreur fréquente
Prendre le pourcentage du diazote ($78$ %, soit $351$ L) : c’est le volume de diazote, pas celui de dioxygène.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Recueillir un gaz",
        "partie": _P[1],
        "enonce": r"Remettre dans l’ordre les étapes pour recueillir un gaz et mesurer son volume par déplacement d’eau.",
        "etapes": [
            r"Remplir complètement d’eau une éprouvette graduée.",
            r"La retourner dans une cuve à eau, sans laisser entrer d’air.",
            r"Amener le gaz sous l’ouverture de l’éprouvette avec un tube.",
            r"Lire le volume de gaz sur les graduations, le zéro étant en haut.",
        ],
        "explication": r"""1. **Préparer l’éprouvette** : on la remplit d’eau, puis on la retourne dans la cuve sans laisser entrer d’air : au départ, elle ne contient aucun gaz (figure).
2. **Recueillir le gaz** : le gaz, amené par le tube, monte dans l’éprouvette et chasse l’eau vers le bas.
3. **Mesurer** : on lit le volume de gaz sur les graduations ; l’éprouvette étant retournée, le zéro est en haut.

::: resultat
Remplir d’eau ; retourner dans la cuve ; amener le gaz ; lire le volume.
:::

::: attention Erreur fréquente
Retourner l’éprouvette en laissant entrer une bulle d’air : ce volume s’ajouterait au gaz recueilli et fausserait la mesure.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "L’air d’un garage",
        "partie": _P[1],
        "enonce": r"Un garage a la forme d’un pavé droit de $5$ m de long, $4$ m de large et $2{,}4$ m de haut. On rappelle que $1$ L d’air a une masse d’environ $1{,}2$ g. Cocher les affirmations vraies.",
        "choix": [
            r"L’air du garage a une masse d’environ $57{,}6$ g.",
            r"Le garage a un volume de $48$ m³.",
            r"Le garage contient $48\,000$ L d’air.",
            r"L’air du garage n’a pas de masse, puisqu’il ne tombe pas.",
            r"L’air du garage a une masse d’environ $57{,}6$ kg.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Le volume** : $5 \times 4 \times 2{,}4 = 48$ m³ (vrai), et $1$ m³ $= 1\,000$ L, donc $48\,000$ L d’air (vrai) (figure).
2. **La masse** : $m = 48\,000 \times 1{,}2 = 57\,600$ g, soit $57{,}6$ kg (vrai) ; $57{,}6$ g oublie la conversion des m³ en litres (faux).
3. **L’air a une masse** : comme toute matière ; il ne « tombe » pas parce qu’il est entouré d’air (faux pour « pas de masse »).

::: resultat
Vraies : $48$ m³ ; $48\,000$ L ; environ $57{,}6$ kg.
:::

::: attention Erreur fréquente
Multiplier directement les m³ par $1{,}2$ g/L ($57{,}6$ g) : il faut d’abord convertir le volume en litres.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : compressibilité et pression
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "D’où vient la pression",
        "partie": _P[2],
        "enonce": r"D’où vient la pression d’un gaz enfermé dans un récipient ?",
        "choix": [
            r"Des chocs de ses molécules sur les parois.",
            r"Du poids de ses molécules, posées au fond du récipient.",
            r"De la chaleur du récipient.",
            r"Des molécules qui grossissent quand on les enferme.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le mouvement** : les molécules d’un gaz se déplacent sans arrêt, dans tout le récipient (figure).
2. **Les chocs** : elles heurtent sans cesse les parois ; ce sont ces chocs qui font que le gaz appuie sur les parois.
3. **La pression** : plus les chocs sont nombreux, plus la pression est grande ; les molécules ne grossissent pas et ne restent pas au fond.

::: resultat
La pression vient des chocs des molécules sur les parois.
:::

::: attention Erreur fréquente
Imaginer les molécules d’un gaz posées au fond du récipient : elles sont éloignées et occupent tout l’espace, en heurtant toutes les parois.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le manomètre du compresseur",
        "partie": _P[2],
        "enonce": r"Le manomètre d’un compresseur indique la pression de l’air dans sa cuve (figure). Exprimer cette pression en hectopascals.",
        "figure": "b2_enonce",
        "nature": "nombre",
        "reponses": ["6500"],
        "acceptees": ["6500", "6 500", "6500,0"],
        "refusees": ["6,5", "650", "0,0065"],
        "unite": "hPa",
        "placeholder": "pression en hPa",
        "explication": r"""1. **La lecture** : l’aiguille est à mi-chemin entre $6$ et $7$ bar, sur la petite graduation : $6{,}5$ bar (figure).
2. **La conversion** : $1$ bar $= 1\,000$ hPa, donc on multiplie par $1\,000$ : $6{,}5 \times 1\,000 = 6\,500$ hPa.
3. **La comparaison** : c’est environ $6$ fois la pression atmosphérique ($1\,013$ hPa) : l’air de la cuve est très comprimé.

::: resultat
La pression vaut $6\,500$ hPa.
:::

::: attention Erreur fréquente
Multiplier par $100$ ($650$ hPa) : $1$ bar vaut $1\,000$ hPa, pas $100$ hPa.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Assis sur un ballon",
        "partie": _P[2],
        "enonce": r"On s’assoit sur un ballon de gymnastique fermé : son volume diminue un peu. Affirmation : « La pression de l’air dans le ballon diminue. »",
        "reponse": False,
        "explication": r"""1. **Le nombre de molécules** : le ballon est fermé, ce sont les mêmes molécules, en même nombre (figure).
2. **Le volume** : il diminue ; les molécules sont plus serrées et heurtent plus souvent la paroi.
3. **La pression** : plus de chocs, donc une pression plus grande ; l’affirmation est fausse.

::: resultat
Faux : la pression de l’air du ballon augmente.
:::

::: attention Erreur fréquente
Penser que « moins de place » veut dire « moins de pression » : pour un gaz enfermé, un volume plus petit donne une pression plus grande.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Expliquer une variation de pression",
        "partie": _P[2],
        "enonce": r"Associer chaque situation à son explication.",
        "gauche": [
            r"On pompe de l’air dans un ballon déjà gonflé, dont le volume ne change presque pas.",
            r"On enfonce le piston d’une seringue bouchée.",
            r"On ouvre la valve d’un ballon de plage : de l’air s’échappe.",
            r"On tire le piston d’une seringue bouchée.",
        ],
        "droite": [
            r"Plus de molécules dans le même volume : la pression augmente.",
            r"Les mêmes molécules dans un volume plus petit : la pression augmente.",
            r"Moins de molécules : la pression diminue.",
            r"Les mêmes molécules dans un volume plus grand : la pression diminue.",
        ],
        "explication": r"""1. **Le nombre de molécules change** : en pompant, on en ajoute dans le même volume, la pression augmente ; en ouvrant la valve, des molécules sortent, la pression diminue (figure).
2. **Le volume change** : dans la seringue bouchée, ce sont toujours les mêmes molécules ; enfoncer le piston les serre, la pression augmente ; le tirer les écarte, la pression diminue.
3. **La règle** : plus de molécules par litre, plus de chocs sur les parois, donc une pression plus grande.

::: resultat
Pomper : plus de molécules ; enfoncer : volume plus petit ; valve : moins de molécules ; tirer : volume plus grand.
:::

::: attention Erreur fréquente
Croire qu’on change le nombre de molécules en déplaçant le piston d’une seringue bouchée : ce sont les mêmes, seulement plus serrées ou plus écartées.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Regonfler un ballon de football",
        "partie": _P[2],
        "enonce": r"On regonfle un ballon de football avec une pompe : la pression de l’air qu’il contient passe de $1\,100$ hPa à $1\,800$ hPa, et son volume ne change pratiquement pas. Cocher les affirmations vraies.",
        "choix": [
            r"Il y a maintenant plus de molécules d’air dans le ballon.",
            r"Les molécules d’air sont devenues plus grosses.",
            r"Les chocs des molécules sur la paroi sont plus nombreux.",
            r"La pression vaut maintenant $1{,}8$ bar.",
            r"La masse du ballon n’a pas changé.",
        ],
        "bonnes": [0, 2, 3],
        "explication": r"""1. **Les molécules** : la pompe fait entrer de l’air ; il y a plus de molécules dans le même volume (vrai), elles ne grossissent pas (faux) (figure).
2. **Les chocs** : plus de molécules par litre, donc plus de chocs sur la paroi (vrai) : la pression augmente. En bar : $1\,800 \div 1\,000 = 1{,}8$ bar (vrai).
3. **La masse** : l’air ajouté a une masse ; le ballon est plus lourd (faux pour « pas changé »).

::: resultat
Vraies : plus de molécules ; plus de chocs sur la paroi ; $1{,}8$ bar.
:::

::: attention Erreur fréquente
Expliquer la hausse de pression par des molécules qui grossissent : c’est leur nombre, dans le même volume, qui augmente.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : pression atmosphérique et gaz dissous
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La pression en altitude",
        "partie": _P[3],
        "enonce": r"Comment varie la pression atmosphérique quand on monte en altitude ?",
        "choix": [r"Elle diminue.", r"Elle augmente.", r"Elle reste la même.", r"Elle devient nulle dès $1\,000$ m."],
        "bonne": 0,
        "explication": r"""1. **L’air en altitude** : plus on monte, plus l’air est rare : il y a moins de molécules dans chaque litre (figure).
2. **Les chocs** : moins de molécules, donc moins de chocs sur ce qu’elles touchent.
3. **La conclusion** : la pression atmosphérique diminue quand l’altitude augmente ; elle reste loin de zéro dans les montagnes.

::: resultat
La pression atmosphérique diminue quand on monte.
:::

::: attention Erreur fréquente
Croire qu’il n’y a plus d’air en montagne : il y en a moins par litre, mais il contient toujours environ $21$ % de dioxygène.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Classer selon la pression",
        "partie": _P[3],
        "enonce": r"Ranger ces lieux de la pression atmosphérique la plus forte à la plus faible.",
        "etapes": [
            r"le bord de la mer Morte, à $430$ m sous le niveau de la mer",
            r"une plage de l’océan Atlantique, au niveau de la mer",
            r"Chamonix, à $1\,035$ m d’altitude",
            r"le sommet du pic du Midi, à $2\,877$ m d’altitude",
        ],
        "explication": r"""1. **La règle** : la pression atmosphérique diminue quand l’altitude augmente ; il suffit de ranger les altitudes de la plus basse à la plus haute (figure).
2. **Les altitudes** : $-430$ m $< 0$ m $< 1\,035$ m $< 2\,877$ m.
3. **La mer Morte** : sous le niveau de la mer, il y a encore plus d’air au-dessus de soi : la pression y dépasse $1\,013$ hPa.

::: resultat
Mer Morte ; plage ; Chamonix ; pic du Midi.
:::

::: attention Erreur fréquente
Placer le niveau de la mer en tête : la mer Morte, plus basse, a une pression encore plus forte.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le dioxygène d’un bassin",
        "partie": _P[4],
        "enonce": r"À $10$ °C, un litre d’eau au contact de l’air contient au plus $11{,}3$ mg de dioxygène dissous. Quelle masse maximale de dioxygène dissous peut contenir un bassin de $400$ L d’eau à $10$ °C ? Donner la réponse en grammes.",
        "nature": "nombre",
        "reponses": ["4,52"],
        "acceptees": ["4,52", "4.52", "4,520"],
        "refusees": ["4520", "35,4", "0,0283"],
        "unite": "g",
        "placeholder": "masse en g",
        "explication": r"""1. **Pour le bassin** : la donnée est par litre ; on multiplie par le nombre de litres : $400 \times 11{,}3 = 4\,520$ mg (figure).
2. **La conversion** : $1$ g $= 1\,000$ mg, donc $4\,520$ mg $= 4{,}52$ g.
3. **L’interprétation** : c’est un maximum ; une eau qui n’est pas renouvelée en contient souvent moins.

::: resultat
Le bassin peut contenir au plus $4{,}52$ g de dioxygène dissous.
:::

::: attention Erreur fréquente
Oublier la conversion et répondre $4\,520$ : ce nombre est en milligrammes, la question demande des grammes.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Des bulles avant l’ébullition",
        "partie": _P[4],
        "enonce": r"On chauffe de l’eau du robinet dans une casserole. Bien avant l’ébullition, de petites bulles se forment sur le fond et les parois. Affirmation : « Ces bulles sont du gaz qui était dissous dans l’eau. »",
        "reponse": True,
        "explication": r"""1. **Le gaz dissous** : l’eau du robinet contient de l’air dissous, invisible (figure).
2. **La température** : quand l’eau chauffe, elle peut en garder de moins en moins dissous ; le gaz en trop quitte l’eau.
3. **Les bulles** : il forme de petites bulles sur le fond et les parois, bien avant $100$ °C ; l’affirmation est vraie.

::: resultat
Vrai : ce sont des bulles du gaz qui était dissous.
:::

::: attention Erreur fréquente
Confondre ces petites bulles avec l’ébullition : à l’ébullition, les grosses bulles sont de la vapeur d’eau, formées dans toute l’eau à $100$ °C.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "L’eau chaude d’une centrale",
        "partie": _P[4],
        "enonce": r"Une centrale électrique rejette de l’eau tiède dans une rivière : en amont, l’eau est à $12$ °C ; en aval, à $22$ °C (figure). La masse maximale de dioxygène dissous est de $10{,}8$ mg/L à $12$ °C et de $8{,}7$ mg/L à $22$ °C. Cocher les affirmations vraies.",
        "figure": "c5_enonce",
        "choix": [
            r"En aval, un litre d’eau peut contenir au plus $8{,}7$ mg de dioxygène.",
            r"En se réchauffant, l’eau peut garder plus de dioxygène dissous.",
            r"De l’amont à l’aval, la masse maximale baisse de $2{,}1$ mg par litre.",
            r"Le dioxygène dissous se voit sous forme de bulles dans la rivière.",
            r"$1\,000$ L d’eau à $22$ °C contiennent au plus $8{,}7$ g de dioxygène dissous.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **La lecture** : à $22$ °C, au plus $8{,}7$ mg par litre (vrai) ; c’est moins qu’à $12$ °C : en se réchauffant, l’eau garde moins de dioxygène (faux pour « plus ») (figure).
2. **Les calculs** : $10{,}8 - 8{,}7 = 2{,}1$ mg par litre (vrai) ; pour $1\,000$ L : $1\,000 \times 8{,}7 = 8\,700$ mg $= 8{,}7$ g (vrai).
3. **Le gaz dissous** : il est invisible, l’eau reste limpide ; on ne le voit que s’il quitte l’eau en formant des bulles (faux).

::: resultat
Vraies : au plus $8{,}7$ mg/L en aval ; baisse de $2{,}1$ mg/L ; au plus $8{,}7$ g pour $1\,000$ L.
:::

::: attention Erreur fréquente
Croire qu’une eau plus chaude dissout mieux un gaz, comme elle dissout mieux le sucre : pour un gaz, c’est l’inverse.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "La composition et la masse de l’air",
        "intro": "Connaître la composition de l’air, le dessiner avec des molécules, calculer un volume de gaz et une masse d’air.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Compressibilité et pression",
        "intro": "Expliquer la pression par les chocs des molécules, lire un manomètre, convertir des bar en hectopascals.",
        "duree": 7,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Pression atmosphérique et gaz dissous",
        "intro": "Relier la pression atmosphérique à l’altitude, calculer une masse de gaz dissous, expliquer l’effet de la température.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
