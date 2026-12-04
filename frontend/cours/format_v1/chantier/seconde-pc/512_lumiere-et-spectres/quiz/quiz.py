# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Lumière et spectres » (physique-chimie Seconde, notion 512).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Vérifications : verif_quiz.py.
Parties = sections I à III du cours (cours_514.txt) ; quiz _P[0:1], _P[1:2], _P[2:3].
Données différentes du cours, des exercices et de la fiche : trois cartes percées ; étoile à 25 al ; carte de 6,5 cm à
35 cm d'une lampe, écran à 1,05 m (ombre de 19,5 cm) ; station spatiale (400 km), Paris-New York (6 000 km),
Soleil-Jupiter (7,8 × 10¹¹ m) ; sonde près de Saturne (1,35 × 10¹² m, 75 min) ; 300 nm ; fibre optique à
8,5 × 10⁻⁷ m (850 nm) ; ordre UV → IR ; prisme éclairé par une lampe puis par un laser de 520 nm ; spectre lu sur un
axe de 5,0 cm (raie à 2,7 cm : 616 nm) ; Aldébaran, Capella, Procyon, Spica ; lithium, cadmium et zinc.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_512", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 512,
    "titre": "Lumière et spectres",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : propagation de la lumière
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Trois cartes percées",
        "partie": _P[0],
        "enonce": r"Un élève place entre une petite lampe et son œil trois cartes percées chacune d'un petit trou. Il voit la lampe quand les trois trous sont alignés, et plus du tout dès qu'il décale une carte (figure). Que montre cette expérience ?",
        "figure": "a1_enonce",
        "choix": [
            "la lumière se propage en ligne droite",
            "la lumière se propage instantanément",
            "la lumière a besoin d'air pour se propager",
            "les cartes émettent de la lumière",
        ],
        "bonne": 0,
        "explication": r"""1. **Observer** : la lumière n'atteint l'œil que si les trois trous sont sur une même droite qui passe par la lampe (figure).
2. **Interpréter** : dès qu'une carte est décalée, le trajet en ligne droite est coupé et la lumière ne contourne pas l'obstacle.
3. **Conclure** : dans l'air, milieu transparent et homogène, la lumière se propage en ligne droite.

::: resultat
La lumière se propage en ligne droite.
:::

::: attention Erreur fréquente
Penser que l'œil envoie quelque chose vers la lampe : c'est la lumière de la lampe qui entre dans l'œil, en suivant une ligne droite.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Une lumière venue du passé",
        "partie": _P[0],
        "enonce": r"La lumière reçue ce soir d'une étoile située à $25$ années-lumière a quitté cette étoile il y a $25$ ans.",
        "reponse": True,
        "explication": r"""1. **La définition** : une année-lumière est la distance parcourue par la lumière, dans le vide, en un an (figure).
2. **Le trajet** : pour parcourir $25$ années-lumière, la lumière voyage donc pendant $25$ ans.
3. **La conséquence** : la lumière reçue ce soir est partie il y a $25$ ans ; on voit l'étoile telle qu'elle était alors. L'affirmation est vraie.

::: resultat
Vrai : $25$ années-lumière sont parcourues en $25$ ans.
:::

::: attention Erreur fréquente
Prendre l'année-lumière pour une durée et dire que l'étoile est « à $25$ ans » : c'est une distance ; c'est le voyage de la lumière qui dure $25$ ans.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La hauteur d'une ombre",
        "partie": _P[0],
        "enonce": r"Une petite lampe, assimilée à une source ponctuelle, éclaire une carte opaque de $6{,}5$ cm de haut, placée à $35$ cm d'elle. L'écran, parallèle à la carte, est à $1{,}05$ m de la lampe (figure). Calculer la hauteur de l'ombre sur l'écran, en cm.",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["19,5"],
        "acceptees": ["19,5", "19,50"],
        "refusees": ["2,2", "13", "3"],
        "tolerance": 0.2,
        "unite": "cm",
        "placeholder": "hauteur",
        "explication": r"""1. **Les rayons limites** : ils partent de la lampe, passent par les bords de la carte et vont jusqu'à l'écran (figure).
2. **Thalès** : $\dfrac{h_{\text{ombre}}}{6{,}5} = \dfrac{105}{35} = 3$, toutes les distances étant en cm.
3. **Calculer** : $h_{\text{ombre}} = 6{,}5 \times 3 = 19{,}5$ cm.

::: resultat
$h_{\text{ombre}} = 19{,}5$ cm.
:::

::: attention Erreur fréquente
Utiliser la distance carte-écran ($70$ cm) au lieu de la distance lampe-écran : les deux distances du rapport se mesurent depuis la source.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Des durées de propagation",
        "partie": _P[0],
        "enonce": r"Avec $c = 3{,}00 \times 10^{8}$ m/s, associer chaque distance à la durée mise par la lumière pour la parcourir.",
        "gauche": [
            r"$400$ km : de la station spatiale au sol",
            r"environ $6\,000$ km : de Paris à New York",
            r"$7{,}8 \times 10^{11}$ m : du Soleil à Jupiter",
            "une année-lumière",
        ],
        "droite": [
            r"$1{,}3$ ms",
            r"$0{,}020$ s",
            r"$43$ min",
            "un an",
        ],
        "explication": r"""1. **La méthode** : convertir la distance en mètres, puis appliquer $\Delta t = \dfrac{d}{c}$ (figure).
2. **Les distances terrestres** : $\dfrac{4{,}00 \times 10^{5}}{3{,}00 \times 10^{8}} \approx 1{,}3 \times 10^{-3}$ s $= 1{,}3$ ms ; $\dfrac{6{,}0 \times 10^{6}}{3{,}00 \times 10^{8}} = 0{,}020$ s.
3. **Les distances astronomiques** : $\dfrac{7{,}8 \times 10^{11}}{3{,}00 \times 10^{8}} = 2\,600$ s, soit environ $43$ min ; une année-lumière est parcourue en un an, par définition.

::: resultat
Station spatiale : $1{,}3$ ms ; Paris-New York : $0{,}020$ s ; Soleil-Jupiter : $43$ min ; une année-lumière : un an.
:::

::: attention Erreur fréquente
Oublier de convertir les kilomètres en mètres : $\dfrac{400}{3{,}00 \times 10^{8}}$ donnerait une durée mille fois trop petite.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une sonde près de Saturne",
        "partie": _P[0],
        "enonce": r"Une sonde en orbite autour de Saturne, à $1{,}35 \times 10^{12}$ m de la Terre, envoie ses images par radio ; les ondes radio se propagent, comme la lumière, à $3{,}00 \times 10^{8}$ m/s (figure). Une année-lumière vaut environ $9{,}5 \times 10^{15}$ m. Cocher les affirmations vraies.",
        "figure": "a5_enonce",
        "choix": [
            r"Le signal met $4\,500$ s, soit $75$ min, pour arriver sur Terre.",
            r"Une commande envoyée depuis la Terre ne peut pas recevoir de réponse moins de $2{,}5$ h plus tard.",
            r"La sonde est à environ $1{,}35$ année-lumière de la Terre.",
            r"Les images reçues montrent Saturne telle qu'elle était $75$ min plus tôt.",
            "Le signal ne peut pas traverser le vide qui sépare Saturne de la Terre.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **La durée** : $\Delta t = \dfrac{1{,}35 \times 10^{12}}{3{,}00 \times 10^{8}} = 4\,500$ s $= 75$ min (vrai) ; les images montrent donc Saturne telle qu'elle était $75$ min plus tôt (vrai) (figure).
2. **Commande et réponse** : l'aller puis le retour durent au moins $2 \times 75 = 150$ min $= 2{,}5$ h (vrai) ; les ondes radio, comme la lumière, se propagent dans le vide (faux).
3. **En années-lumière** : $\dfrac{1{,}35 \times 10^{12}}{9{,}5 \times 10^{15}} \approx 1{,}4 \times 10^{-4}$ al, bien moins que $1{,}35$ al (faux).

::: resultat
Vraies : le signal met $4\,500$ s, soit $75$ min ; une réponse arrive au plus tôt $2{,}5$ h après la commande ; les images montrent Saturne $75$ min plus tôt.
:::

::: attention Erreur fréquente
Croire qu'on peut piloter la sonde en direct : chaque ordre met $75$ min à lui parvenir ; elle doit agir seule.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : lumière blanche et lumières colorées
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Situer une radiation",
        "partie": _P[1],
        "enonce": r"Une radiation de longueur d'onde $300$ nm appartient au domaine :",
        "choix": [
            "ultraviolet",
            "visible, violet",
            "visible, rouge",
            "infrarouge",
        ],
        "bonne": 0,
        "explication": r"""1. **Les limites** : le domaine visible va d'environ $400$ nm (violet) à $800$ nm (rouge) (figure).
2. **Comparer** : $300$ nm $< 400$ nm : la radiation est en dessous du domaine visible.
3. **Conclure** : en dessous de $400$ nm, c'est le domaine ultraviolet ; l'œil ne voit pas cette radiation.

::: resultat
Ultraviolet.
:::

::: attention Erreur fréquente
Inverser ultraviolet et infrarouge : l'ultraviolet est au-delà du violet, aux courtes longueurs d'onde ; l'infrarouge au-delà du rouge, aux grandes.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La lumière blanche",
        "partie": _P[1],
        "enonce": r"La lumière blanche contient des radiations de toutes les longueurs d'onde du domaine visible.",
        "reponse": True,
        "explication": r"""1. **La définition** : la lumière blanche, celle du Soleil ou d'une lampe à incandescence, contient toutes les radiations visibles, du violet au rouge (figure).
2. **Le spectre** : décomposée, elle donne une bande colorée continue, sans interruption.
3. **Conclure** : une lumière colorée n'en contient qu'une partie ; la lumière blanche, toutes. L'affirmation est vraie.

::: resultat
Vrai : la lumière blanche contient toutes les radiations visibles.
:::

::: attention Erreur fréquente
Croire que la lumière blanche est une lumière « sans couleur » : c'est au contraire le mélange de toutes les couleurs du spectre.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La fibre optique",
        "partie": _P[1],
        "enonce": r"Les fibres optiques d'un réseau informatique transportent une radiation de longueur d'onde $\lambda = 8{,}5 \times 10^{-7}$ m. Exprimer $\lambda$ en nanomètres.",
        "nature": "nombre",
        "reponses": ["850"],
        "acceptees": ["850", "8,5×10^2"],
        "refusees": ["0,85", "85", "8500"],
        "tolerance": 1,
        "unite": "nm",
        "placeholder": "longueur d'onde",
        "explication": r"""1. **La conversion** : $1$ nm $= 10^{-9}$ m ; pour passer des mètres aux nanomètres, on divise par $10^{-9}$ (figure).
2. **Calculer** : $\dfrac{8{,}5 \times 10^{-7}}{10^{-9}} = 8{,}5 \times 10^{2} = 850$ nm.
3. **Situer** : $850$ nm $> 800$ nm : c'est une radiation infrarouge, invisible pour l'œil.

::: resultat
$\lambda = 850$ nm.
:::

::: attention Erreur fréquente
Se tromper dans les puissances de $10$ ($85$ nm ou $8\,500$ nm) : $10^{-7}$ m, c'est $100$ fois $10^{-9}$ m ; on multiplie donc $8{,}5$ par $100$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Du plus court au plus long",
        "partie": _P[1],
        "enonce": r"Ranger ces radiations par longueur d'onde croissante.",
        "etapes": [
            "ultraviolet",
            "violet",
            "vert",
            "orange",
            "rouge",
            "infrarouge",
        ],
        "explication": r"""1. **Le visible** : il s'étend d'environ $400$ nm pour le violet à $800$ nm pour le rouge, en passant par le bleu, le vert, le jaune et l'orange (figure).
2. **Avant le violet** : l'ultraviolet, en dessous de $400$ nm, vient en premier.
3. **Après le rouge** : l'infrarouge, au-dessus de $800$ nm, vient en dernier.

::: resultat
Ultraviolet → violet → vert → orange → rouge → infrarouge.
:::

::: attention Erreur fréquente
Placer l'infrarouge au début de la liste : malgré son préfixe « infra », sa longueur d'onde est plus grande que celle du rouge ; il vient en dernier.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un prisme, deux lumières",
        "partie": _P[1],
        "enonce": r"On éclaire un prisme avec la lumière d'une lampe à incandescence, puis avec celle d'un laser de longueur d'onde $520$ nm, et l'on observe la lumière sortante sur un écran (figure). Cocher les affirmations vraies.",
        "figure": "b5_enonce",
        "choix": [
            "Avec la lampe, on obtient sur l'écran une bande colorée allant du violet au rouge.",
            "Avec le laser, on obtient sur l'écran une seule tache, verte.",
            "Le prisme ajoute des couleurs à la lumière blanche.",
            "Un second prisme décomposerait la tache du laser en plusieurs couleurs.",
            "La lumière du laser est monochromatique ; celle de la lampe contient toutes les radiations visibles.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **La lampe** : sa lumière blanche contient toutes les radiations visibles ; le prisme les sépare : bande colorée du violet au rouge (vrai) ; il ne crée aucune couleur, il sépare celles qui sont déjà présentes (faux) (figure).
2. **Le laser** : sa lumière est monochromatique, de $520$ nm (vrai) : le prisme la dévie sans la décomposer : une seule tache verte (vrai).
3. **Un second prisme** : une radiation unique ne peut pas être décomposée davantage, comme l'avait montré Newton (faux).

::: resultat
Vraies : la lampe donne une bande colorée du violet au rouge ; le laser donne une seule tache verte ; la lumière du laser est monochromatique et celle de la lampe contient toutes les radiations visibles.
:::

::: attention Erreur fréquente
Croire que le prisme colore la lumière : il ne fait que séparer les radiations qu'elle contient déjà.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : spectres d'émission
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Un gaz qui brille",
        "partie": _P[2],
        "enonce": r"Le spectre de la lumière émise par un gaz à basse pression traversé par une décharge électrique est :",
        "choix": [
            "un spectre de raies : quelques raies colorées sur fond noir",
            "un spectre continu, du violet au rouge",
            "une bande colorée étroite, sans raies",
            "invisible, car un gaz n'émet que de l'infrarouge",
        ],
        "bonne": 0,
        "explication": r"""1. **La source** : un gaz à basse pression, excité par une décharge électrique, n'est pas un corps chaud et dense (figure).
2. **Le spectre** : il n'émet que quelques radiations de longueurs d'onde précises : des raies fines sur un fond noir.
3. **L'intérêt** : l'ensemble de ces raies est caractéristique de l'élément chimique : c'est son empreinte.

::: resultat
Un spectre de raies : quelques raies colorées sur fond noir.
:::

::: attention Erreur fréquente
Confondre avec le spectre d'un corps chaud : un filament ou une braise donnent un spectre continu ; un gaz à basse pression, un spectre de raies.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Chauffer davantage",
        "partie": _P[2],
        "enonce": r"Quand la température d'un corps chaud augmente, son spectre s'enrichit en radiations de grande longueur d'onde : sa lumière devient plus rouge.",
        "reponse": False,
        "explication": r"""1. **Ce qui change** : quand sa température augmente, un corps chaud émet davantage à toutes les longueurs d'onde (figure).
2. **Le sens** : son spectre s'enrichit en radiations de courte longueur d'onde, du côté du bleu.
3. **La couleur** : elle passe du rouge sombre à l'orange, au jaune, puis au blanc et au blanc bleuté. L'affirmation est fausse.

::: resultat
Faux : le spectre s'enrichit en radiations de courte longueur d'onde ; la lumière devient plus blanche, puis bleutée.
:::

::: attention Erreur fréquente
Associer le rouge au plus chaud : une braise rouge sombre est bien moins chaude qu'un filament blanc.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Lire une raie",
        "partie": _P[2],
        "enonce": r"Sur le spectre de raies d'une lampe, l'axe des longueurs d'onde va de $400$ nm à $800$ nm sur une longueur de $5{,}0$ cm. La raie étudiée se trouve à $2{,}7$ cm du bord gauche (figure). Calculer sa longueur d'onde, en nm.",
        "figure": "c3_enonce",
        "nature": "nombre",
        "reponses": ["616"],
        "acceptees": ["616", "616,0"],
        "refusees": ["216", "670", "270"],
        "tolerance": 2,
        "unite": "nm",
        "placeholder": "longueur d'onde",
        "explication": r"""1. **L'échelle** : $800 - 400 = 400$ nm sont représentés par $5{,}0$ cm, soit $\dfrac{400}{5{,}0} = 80$ nm par cm (figure).
2. **L'écart au bord gauche** : $2{,}7 \times 80 = 216$ nm.
3. **La longueur d'onde** : le bord gauche correspond à $400$ nm : $\lambda = 400 + 216 = 616$ nm, une raie orange.

::: resultat
$\lambda = 616$ nm.
:::

::: attention Erreur fréquente
Oublier que l'axe commence à $400$ nm et répondre $216$ nm : cette valeur serait dans l'ultraviolet, hors du spectre tracé.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "La couleur des étoiles",
        "partie": _P[2],
        "enonce": r"Les étoiles sont assimilées à des corps chauds. Associer chaque étoile, d'après sa couleur, à la température de sa surface.",
        "gauche": [
            "Aldébaran, orangée",
            "Capella, jaune",
            "Procyon, blanche",
            "Spica, bleutée",
        ],
        "droite": [
            r"$3\,900$ K",
            r"$4\,900$ K",
            r"$6\,500$ K",
            r"$22\,000$ K",
        ],
        "explication": r"""1. **Le principe** : plus un corps chaud est chaud, plus son spectre est riche en radiations de courte longueur d'onde (figure).
2. **Classer les couleurs** : de la plus froide à la plus chaude : orangée, jaune, blanche, bleutée.
3. **Associer** : dans le même ordre, les températures croissantes : $3\,900$ K, $4\,900$ K, $6\,500$ K et $22\,000$ K.

::: resultat
Aldébaran : $3\,900$ K ; Capella : $4\,900$ K ; Procyon : $6\,500$ K ; Spica : $22\,000$ K.
:::

::: attention Erreur fréquente
Attribuer la plus haute température à l'étoile orangée : en physique, le bleu correspond aux plus hautes températures.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Identifier des éléments",
        "partie": _P[2],
        "enonce": r"On compare le spectre de raies d'une lampe à ceux de trois éléments, tracés sur la même échelle (figure). Lectures (en nm) : lampe : $460$, $468$, $480$, $509$, $610$, $644$, $671$ ; lithium : $460$, $610$, $671$ ; cadmium : $468$, $480$, $509$, $644$ ; zinc : $468$, $472$, $636$. Cocher les affirmations vraies.",
        "figure": "c5_enonce",
        "choix": [
            "La lampe contient du cadmium.",
            "La lampe contient du lithium.",
            r"La lampe contient du zinc, car la raie à $468$ nm est présente.",
            "Le spectre de la lampe est continu, car il comporte de nombreuses raies.",
            "Toutes les raies de la lampe s'expliquent par le lithium et le cadmium.",
        ],
        "bonnes": [0, 1, 4],
        "explication": r"""1. **Cadmium et lithium** : les quatre raies du cadmium ($468$, $480$, $509$, $644$ nm) et les trois du lithium ($460$, $610$, $671$ nm) sont toutes présentes : la lampe contient ces deux éléments (vrai, vrai) (figure).
2. **Le zinc** : ses raies à $472$ et $636$ nm manquent : une seule raie commune ne suffit pas (faux) ; les $3 + 4 = 7$ raies de la lampe sont celles du lithium et du cadmium (vrai).
3. **Le type de spectre** : des raies fines sur fond noir, même nombreuses, forment un spectre de raies, émis par un gaz (faux).

::: resultat
Vraies : la lampe contient du cadmium ; elle contient du lithium ; toutes ses raies s'expliquent par le lithium et le cadmium.
:::

::: attention Erreur fréquente
Conclure qu'un élément est présent dès qu'une de ses raies apparaît : il faut retrouver toutes ses raies.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "La propagation de la lumière",
        "intro": "Propagation rectiligne, ombres et théorème de Thalès, vitesse de la lumière et année-lumière.",
        "duree": 7,
        "parties": _P[0:1],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Lumière blanche et lumières colorées",
        "intro": "Longueur d'onde, domaines ultraviolet, visible et infrarouge, lumière blanche, colorée ou monochromatique.",
        "duree": 7,
        "parties": _P[1:2],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Les spectres d’émission",
        "intro": "Spectre continu d'un corps chaud, spectres de raies et identification d'éléments chimiques.",
        "duree": 7,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
