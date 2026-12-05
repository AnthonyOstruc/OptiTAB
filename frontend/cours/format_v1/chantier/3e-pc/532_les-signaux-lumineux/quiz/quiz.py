# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Les signaux lumineux » (physique-chimie 3e, notion 532).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Parties = les cinq sections du cours ; quiz _P[0:2] (sources, vision, propagation),
_P[2:3] (vitesse de la lumière), _P[3:5] (couleurs, rayonnements invisibles, transmission d'informations).
Données différentes du cours (Soleil à 1,5 × 10¹¹ m, Lune à 2,56 s, 40 000 km, étoile à 4 années-lumière…),
des exercices et de la fiche : guirlande, lecture de Léna, éclipse de Soleil, théâtre d'ombres de Jade, 3 000 km
en 0,01 s, Vénus à 1,08 × 10¹¹ m, quatre distances, Sirius à 8,6 années-lumière, tomate, famille des ondes,
usages des rayonnements, radar d'aéroport (0,12 ms), fibre de 120 km. Épreuve : la route de nuit (exercice.py).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_532", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 532,
    "titre": "Les signaux lumineux",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : sources, vision, propagation
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Une source primaire",
        "partie": _P[0],
        "enonce": r"Lequel de ces objets est une source primaire de lumière ?",
        "choix": [
            r"Une guirlande lumineuse allumée.",
            r"Un miroir.",
            r"Un panneau routier réfléchissant.",
            r"La planète Jupiter.",
        ],
        "bonne": 0,
        "explication": r"""1. **La définition** : une source primaire produit elle-même la lumière qu’elle émet (figure).
2. **Le test** : dans une pièce totalement obscure, la guirlande allumée brille encore ; le miroir, le panneau et Jupiter ne renvoient que la lumière qu’ils reçoivent.
3. **Conclure** : la guirlande allumée est une source primaire ; les trois autres sont éclairés par une source.

::: resultat
La guirlande lumineuse allumée.
:::

::: attention Erreur fréquente
Prendre un objet qui brille pour une source : un panneau réfléchissant ou une planète paraissent lumineux, mais ils ne font que renvoyer la lumière reçue.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La lumière et le vide",
        "partie": _P[1],
        "enonce": r"Affirmation : « Comme le son, la lumière a besoin d’air pour se propager : elle ne traverse pas le vide. »",
        "reponse": False,
        "explication": r"""1. **Une observation** : la lumière du Soleil et des étoiles nous parvient à travers l’espace, où il n’y a pas d’air (figure).
2. **La propriété** : la lumière se propage dans le vide, et aussi dans les milieux transparents comme l’air, l’eau ou le verre.
3. **Conclure** : c’est le son qui a besoin d’un milieu matériel, pas la lumière : l’affirmation est fausse.

::: resultat
Faux : la lumière se propage dans le vide.
:::

::: attention Erreur fréquente
Attribuer à la lumière une propriété du son : le son ne traverse pas le vide, la lumière si.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Lire à la lumière d’une lampe",
        "partie": _P[0],
        "enonce": r"Le soir, Léna lit un livre éclairé par une lampe. Remettre dans l’ordre le trajet de la lumière qui lui permet de voir la page.",
        "etapes": [
            r"La lampe émet de la lumière.",
            r"La lumière atteint la page du livre.",
            r"La page diffuse la lumière dans toutes les directions.",
            r"Une partie de cette lumière entre dans l’œil de Léna.",
        ],
        "explication": r"""1. **La source** : la lampe produit la lumière (figure).
2. **L’objet diffusant** : la lumière atteint la page, qui la renvoie dans toutes les directions.
3. **Le récepteur** : une partie de la lumière diffusée entre dans l’œil de Léna : elle voit la page.

::: resultat
La lampe émet de la lumière ; la lumière atteint la page du livre ; la page diffuse la lumière dans toutes les directions ; une partie de cette lumière entre dans l’œil de Léna.
:::

::: attention Erreur fréquente
Faire partir la lumière de l’œil vers la page : l’œil reçoit la lumière, il n’en émet pas.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Une éclipse de Soleil",
        "partie": _P[1],
        "enonce": r"Lors d’une éclipse de Soleil, comment le Soleil, la Lune et la Terre sont-ils placés ?",
        "choix": [
            r"La Lune est entre le Soleil et la Terre : son ombre portée atteint la Terre.",
            r"La Terre est entre le Soleil et la Lune : son ombre portée atteint la Lune.",
            r"Le Soleil est entre la Terre et la Lune.",
            r"La Lune cesse de diffuser la lumière du Soleil.",
        ],
        "bonne": 0,
        "explication": r"""1. **Ce qu’on observe** : depuis une région de la Terre, le Soleil est caché (figure).
2. **La propagation rectiligne** : un objet opaque placé sur le trajet de la lumière arrête les rayons ; ici, c’est la Lune qui passe entre le Soleil et la Terre.
3. **Conclure** : l’ombre portée de la Lune atteint une région de la Terre ; les habitants de cette région ne voient plus le Soleil.

::: resultat
La Lune est entre le Soleil et la Terre : son ombre portée atteint la Terre.
:::

::: attention Erreur fréquente
Confondre avec l’éclipse de Lune : c’est alors la Terre qui se trouve entre le Soleil et la Lune.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Un théâtre d’ombres",
        "partie": _P[1],
        "enonce": r"Pour un spectacle d’ombres, Jade place une petite lampe, une silhouette de chat découpée dans du carton, puis un drap blanc tendu ; les spectateurs regardent le drap (figure). Cocher les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            r"Les spectateurs voient sur le drap l’ombre portée de la silhouette.",
            r"Une silhouette en verre transparent donnerait la même ombre.",
            r"Les bords de l’ombre sont donnés par les rayons qui frôlent le contour de la silhouette.",
            r"En rapprochant la silhouette du drap, Jade agrandit son ombre.",
            r"Cette ombre existe parce que la lumière se propage en ligne droite.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **L’ombre portée** : le carton opaque arrête la lumière ; derrière lui, sur le drap, se forme une zone sombre limitée par les rayons qui frôlent son contour (figure).
2. **La propagation rectiligne** : c’est parce que la lumière va en ligne droite qu’elle ne contourne pas la silhouette ; un verre transparent laisserait passer la lumière et ne donnerait pas d’ombre.
3. **La taille de l’ombre** : les rayons s’écartent en partant de la lampe ; plus la silhouette est près de la lampe, plus l’ombre est grande ; près du drap, elle rétrécit.

::: resultat
Vraies : les spectateurs voient sur le drap l’ombre portée de la silhouette ; les bords de l’ombre sont donnés par les rayons qui frôlent le contour de la silhouette ; cette ombre existe parce que la lumière se propage en ligne droite.
:::

::: attention Erreur fréquente
Croire que l’ombre grandit quand la silhouette s’approche du drap : c’est l’inverse, elle grandit quand la silhouette s’approche de la lampe.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : la vitesse de la lumière
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La vitesse de la lumière",
        "partie": _P[2],
        "enonce": r"Quelle est la valeur approchée de la vitesse de la lumière dans le vide ?",
        "choix": [
            r"$3{,}0 \times 10^{8}$ m/s",
            r"$340$ m/s",
            r"$3{,}0 \times 10^{8}$ km/s",
            r"$300\,000$ m/s",
        ],
        "bonne": 0,
        "explication": r"""1. **La valeur** : dans le vide (et presque autant dans l’air), $c \approx 300\,000$ km/s (figure).
2. **Convertir** : $300\,000$ km/s $= 300\,000 \times 1\,000$ m/s $= 3{,}0 \times 10^{8}$ m/s.
3. **Les autres valeurs** : $340$ m/s est la vitesse du son dans l’air ; $3{,}0 \times 10^{8}$ km/s et $300\,000$ m/s se trompent d’unité d’un facteur $1\,000$.

::: resultat
$c \approx 3{,}0 \times 10^{8}$ m/s.
:::

::: attention Erreur fréquente
Mélanger km/s et m/s : $300\,000$ km/s, c’est $3{,}0 \times 10^{8}$ m/s, et non $300\,000$ m/s.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Un centième de seconde",
        "partie": _P[2],
        "enonce": r"Affirmation : « En un centième de seconde, la lumière parcourt $3\,000$ km. »",
        "reponse": True,
        "explication": r"""1. **La relation** : $d = c \times t$, avec $c = 3{,}0 \times 10^{8}$ m/s et $t = 0{,}01$ s (figure).
2. **Calculer** : $d = 3{,}0 \times 10^{8} \times 0{,}01 = 3{,}0 \times 10^{6}$ m.
3. **Convertir** : $3{,}0 \times 10^{6}$ m $= 3\,000$ km : l’affirmation est vraie.

::: resultat
Vrai : en $0{,}01$ s, la lumière parcourt $3\,000$ km.
:::

::: attention Erreur fréquente
Se tromper dans les puissances de dix : $0{,}01 = 10^{-2}$, donc $3{,}0 \times 10^{8} \times 10^{-2} = 3{,}0 \times 10^{6}$ m.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Du Soleil à Vénus",
        "partie": _P[2],
        "enonce": r"La planète Vénus est à environ $1{,}08 \times 10^{11}$ m du Soleil. Calculer la durée mise par la lumière du Soleil pour l’atteindre, en s.",
        "nature": "nombre",
        "reponses": ["360"],
        "acceptees": ["360"],
        "refusees": ["720", "3,6", "0,36"],
        "placeholder": "durée en s",
        "explication": r"""1. **La relation** : $t = \dfrac{d}{c}$, avec $d = 1{,}08 \times 10^{11}$ m et $c = 3{,}0 \times 10^{8}$ m/s (figure).
2. **Les puissances de dix** : $\dfrac{1{,}08}{3{,}0} = 0{,}36$ et $\dfrac{10^{11}}{10^{8}} = 10^{3}$.
3. **Calculer** : $t = 0{,}36 \times 10^{3} = 360$ s, soit $6$ min.

::: resultat
La lumière du Soleil met $360$ s, soit $6$ min, pour atteindre Vénus.
:::

::: attention Erreur fréquente
Additionner les exposants au lieu de les soustraire dans un quotient : $\dfrac{10^{11}}{10^{8}} = 10^{11 - 8} = 10^{3}$.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre trajets de la lumière",
        "partie": _P[2],
        "enonce": r"Associer chaque distance à la durée que met la lumière pour la parcourir ($c = 3{,}0 \times 10^{8}$ m/s).",
        "gauche": [r"$3$ km", r"$4\,500$ km", r"$1{,}2 \times 10^{9}$ m", r"$2{,}4 \times 10^{11}$ m"],
        "droite": [r"$10$ µs", r"$15$ ms", r"$4$ s", r"$13$ min $20$ s"],
        "explication": r"""1. **Convertir en mètres** : $3$ km $= 3 \times 10^{3}$ m et $4\,500$ km $= 4{,}5 \times 10^{6}$ m (figure).
2. **Calculer** $t = \dfrac{d}{c}$ : $1 \times 10^{-5}$ s ; $1{,}5 \times 10^{-2}$ s ; $4$ s ; $800$ s.
3. **Exprimer** : $10^{-5}$ s $= 10$ µs ; $1{,}5 \times 10^{-2}$ s $= 15$ ms ; $800$ s $= 13$ min $20$ s.

::: resultat
$3$ km : $10$ µs ; $4\,500$ km : $15$ ms ; $1{,}2 \times 10^{9}$ m : $4$ s ; $2{,}4 \times 10^{11}$ m : $13$ min $20$ s.
:::

::: attention Erreur fréquente
Garder des kilomètres avec $c$ en m/s : le résultat serait $1\,000$ fois trop petit ; on convertit d’abord la distance en mètres.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "L’étoile Sirius",
        "partie": _P[2],
        "enonce": r"L’étoile Sirius est située à environ $8{,}6$ années-lumière de la Terre. Cocher les affirmations justes ($1$ année-lumière $\approx 9{,}5 \times 10^{15}$ m).",
        "choix": [
            r"La lumière que nous recevons aujourd’hui de Sirius est partie il y a environ $8{,}6$ ans.",
            r"L’année-lumière est une unité de durée.",
            r"Sirius est à environ $8{,}2 \times 10^{16}$ m de la Terre.",
            r"Si Sirius s’éteignait aujourd’hui, nous le verrions aussitôt.",
            r"Chaque année, la lumière parcourt environ $9{,}5 \times 10^{15}$ m.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **L’année-lumière** : c’est une distance, celle que parcourt la lumière en un an, environ $9{,}5 \times 10^{15}$ m (figure).
2. **La distance de Sirius** : $d = 8{,}6 \times 9{,}5 \times 10^{15} \approx 8{,}2 \times 10^{16}$ m.
3. **Regarder dans le passé** : la lumière de Sirius met $8{,}6$ ans à nous parvenir ; nous le voyons tel qu’il était il y a $8{,}6$ ans, et nous ne verrions son extinction que $8{,}6$ ans plus tard.

::: resultat
Vraies : la lumière que nous recevons de Sirius est partie il y a environ $8{,}6$ ans ; Sirius est à environ $8{,}2 \times 10^{16}$ m de la Terre ; chaque année, la lumière parcourt environ $9{,}5 \times 10^{15}$ m.
:::

::: attention Erreur fréquente
Prendre l’année-lumière pour une durée à cause du mot « année » : c’est une distance, utilisée pour les étoiles.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : couleurs, rayonnements, transmission
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La couleur d’une tomate",
        "partie": _P[3],
        "enonce": r"Éclairée en lumière blanche, une tomate paraît rouge. Pourquoi ?",
        "choix": [
            r"Elle diffuse surtout la lumière rouge et absorbe les autres couleurs.",
            r"Elle produit elle-même de la lumière rouge.",
            r"Elle absorbe la lumière rouge et diffuse les autres couleurs.",
            r"Elle transforme toute la lumière blanche en lumière rouge.",
        ],
        "bonne": 0,
        "explication": r"""1. **La lumière reçue** : la lumière blanche est un mélange de toutes les couleurs (figure).
2. **Ce que fait la tomate** : elle absorbe la plupart des couleurs et diffuse surtout le rouge.
3. **Ce que voit l’œil** : la lumière qui arrive de la tomate jusqu’à l’œil est surtout rouge : la tomate paraît rouge.

::: resultat
La tomate diffuse surtout la lumière rouge et absorbe les autres couleurs.
:::

::: attention Erreur fréquente
Penser qu’un objet coloré « fabrique » sa couleur : il ne fait que trier la lumière qu’il reçoit, en diffusant certaines couleurs et en absorbant les autres.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "Les ondes radio",
        "partie": _P[3],
        "enonce": r"Affirmation : « Les ondes radio sont invisibles car elles ne sont pas de même nature que la lumière : elles ne peuvent pas se propager dans le vide. »",
        "reponse": False,
        "explication": r"""1. **Une même famille** : ondes radio, micro-ondes, infrarouge, lumière visible, ultraviolet et rayons X sont des ondes électromagnétiques (figure).
2. **Leur propagation** : toutes se propagent dans le vide, à la vitesse de la lumière ; c’est ainsi qu’on communique par radio avec les satellites.
3. **Conclure** : les ondes radio sont invisibles pour l’œil, mais de même nature que la lumière : l’affirmation est fausse.

::: resultat
Faux : les ondes radio sont des ondes électromagnétiques, comme la lumière ; elles se propagent dans le vide.
:::

::: attention Erreur fréquente
Confondre « invisible » et « d’une autre nature » : l’œil ne perçoit qu’une petite partie des ondes électromagnétiques, la lumière visible.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Des rayonnements utiles",
        "partie": _P[3],
        "enonce": r"Associer chaque utilisation au rayonnement employé.",
        "gauche": [
            r"Chauffer des poussins",
            r"Stériliser l’eau",
            r"Écouter la radio",
            r"Radiographier un poignet",
        ],
        "droite": [r"Infrarouge", r"Ultraviolet", r"Ondes radio", r"Rayons X"],
        "explication": r"""1. **L’infrarouge** : il transporte de l’énergie et chauffe ; les lampes infrarouges réchauffent les poussins (figure).
2. **L’ultraviolet** : il détruit les microbes ; il sert à stériliser l’eau.
3. **Les ondes radio et les rayons X** : les ondes radio transportent les émissions de radio ; les rayons X traversent les tissus mous et révèlent les os sur une radiographie.

::: resultat
Poussins : infrarouge ; eau : ultraviolet ; radio : ondes radio ; poignet : rayons X.
:::

::: attention Erreur fréquente
Confondre infrarouge et ultraviolet : l’infrarouge chauffe (au-delà du rouge), l’ultraviolet est plus énergétique et abîme les cellules (au-delà du violet).
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Le radar de l’aéroport",
        "partie": _P[4],
        "enonce": r"Le radar d’un aéroport reçoit l’écho d’un avion $0{,}12$ ms après l’émission. Calculer la distance de l’avion, en km ($c = 3{,}0 \times 10^{8}$ m/s ; $1$ ms $= 10^{-3}$ s).",
        "nature": "nombre",
        "reponses": ["18"],
        "acceptees": ["18"],
        "refusees": ["36", "18000", "1,8"],
        "placeholder": "distance en km",
        "explication": r"""1. **Un aller-retour** : l’onde va jusqu’à l’avion et revient : $d = \dfrac{c \times t}{2}$ (figure).
2. **Convertir** : $t = 0{,}12$ ms $= 1{,}2 \times 10^{-4}$ s.
3. **Calculer** : $d = \dfrac{3{,}0 \times 10^{8} \times 1{,}2 \times 10^{-4}}{2} = 1{,}8 \times 10^{4}$ m $= 18$ km.

::: resultat
L’avion est à $18$ km du radar.
:::

::: attention Erreur fréquente
Oublier la division par $2$ ($36$ km) : la durée mesurée correspond à l’aller et au retour de l’onde.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une fibre optique",
        "partie": _P[4],
        "enonce": r"Une fibre optique de $120$ km relie deux villes ; dans son verre, la lumière se propage à environ $200\,000$ km/s. Cocher les affirmations justes.",
        "choix": [
            r"La lumière met $0{,}6$ ms pour parcourir la fibre.",
            r"Dans la fibre, la lumière va plus vite que dans le vide.",
            r"La lumière est guidée par des réflexions successives sur la paroi de la fibre.",
            r"Les données sont codées par des impulsions sonores.",
            r"Dans le vide, la lumière parcourrait ces $120$ km en $0{,}4$ ms.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **Le guidage** : la lumière reste dans le cœur de verre grâce à des réflexions successives sur sa paroi ; des impulsions lumineuses codent les données (figure).
2. **Dans le verre** : $t = \dfrac{120}{200\,000} = 6 \times 10^{-4}$ s $= 0{,}6$ ms.
3. **Dans le vide** : $t = \dfrac{120}{300\,000} = 4 \times 10^{-4}$ s $= 0{,}4$ ms : la lumière est plus lente dans le verre que dans le vide.

::: resultat
Vraies : la lumière met $0{,}6$ ms pour parcourir la fibre ; elle est guidée par des réflexions successives sur la paroi ; dans le vide, elle parcourrait ces $120$ km en $0{,}4$ ms.
:::

::: attention Erreur fréquente
Croire que la lumière va toujours à $300\,000$ km/s : c’est sa vitesse dans le vide ; dans le verre, elle est plus lente.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Voir un objet et la propagation de la lumière",
        "intro": "Sources primaires et objets diffusants, trajet de la lumière jusqu’à l’œil, propagation rectiligne, ombres et éclipses.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "La vitesse de la lumière",
        "intro": "La valeur de c, d = c × t, puissances de dix, conversions de durées, année-lumière.",
        "duree": 8,
        "parties": _P[2:3],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Couleurs, rayonnements et transmission",
        "intro": "Couleur d’un objet, ondes électromagnétiques, usages des rayonnements invisibles, radar et fibre optique.",
        "duree": 8,
        "parties": _P[3:5],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
