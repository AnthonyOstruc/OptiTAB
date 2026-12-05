# -*- coding: utf-8 -*-
r"""Quiz du chapitre « La matière dans l'Univers » (physique-chimie 3e, notion 522).

Format : format_v1/QUIZ.md (3 quiz de 5 questions qui couvrent ensemble tout le cours, consigne du 2026-12-02).
Figures : figures/figures.py. Parties = les six sections du cours ; quiz _P[0:2] (structures, système solaire),
_P[2:4] (ua et année-lumière, échelle des tailles), _P[4:6] (éléments, masses volumiques).
Données différentes du cours (Sirius, Jupiter, Europe, Lune, tableau des distances, Neptune, Mars, Proxima,
Andromède, atome / noyau, être humain, Voie lactée, corps humain, Saturne 0,69, Terre 5 500 kg/m³) et des
exercices (astres A à E, objets A à E, maquette, Voyager 1, Proxima, sonde de Jupiter, planète X, Mars, James
Webb, Sirius) : Vénus « étoile du berger », Bételgeuse, Triton, galaxie M33, exoplanète de 9 000 km à 5,0 g/cm³ ;
Véga (25 a.l.), Altaïr (16,7 a.l.), Cérès (2,77 ua), Phobos, bactérie et affiche ; hydrogène de l'eau,
calcium, silicium, exoplanètes A et B (1,2 g/cm³, masse × 3), exoplanète à 0,4 g/cm³.
Épreuve : direction Titan (exercice.py).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_522", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 522,
    "titre": "La matière dans l'Univers",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]

_LISTE = [
    # ================================================================ quiz 1 : structures, système solaire
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le Soleil dans l’Univers",
        "partie": _P[0],
        "enonce": r"Quelle phrase décrit correctement le Soleil ?",
        "choix": [
            r"C’est une étoile parmi plus de $100$ milliards d’étoiles de la Voie lactée.",
            r"C’est une planète qui tourne autour de la Terre.",
            r"C’est une galaxie formée de milliards d’étoiles.",
            r"C’est l’astre central de l’Univers.",
        ],
        "bonne": 0,
        "explication": r"""1. **Sa nature** : le Soleil est une énorme boule de gaz très chaude qui produit sa propre lumière : c’est une étoile (figure).
2. **Sa place** : il appartient à notre galaxie, la Voie lactée, qui compte plus de $100$ milliards d’étoiles.
3. **Les structures emboîtées** : le système solaire est dans la Voie lactée, elle-même une galaxie parmi des centaines de milliards dans l’Univers.

::: resultat
Le Soleil est une étoile ordinaire, l’une des plus de $100$ milliards d’étoiles de la Voie lactée.
:::

::: attention Erreur fréquente
Croire que le Soleil tourne autour de la Terre : c’est la Terre qui tourne autour du Soleil, en un an.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "L’étoile du berger",
        "partie": _P[0],
        "enonce": r"Le soir, on voit briller Vénus, que l’on surnomme « l’étoile du berger ». Affirmation : « Vénus est une étoile. »",
        "reponse": False,
        "explication": r"""1. **Ce que fait une étoile** : elle produit sa propre lumière, comme le Soleil (figure).
2. **Ce que fait Vénus** : elle tourne autour du Soleil et renvoie une partie de la lumière qu’il lui envoie ; elle ne produit pas de lumière.
3. **Conclure** : Vénus est une planète, malgré son surnom ; l’affirmation est fausse.

::: resultat
Faux : Vénus est une planète, qui brille parce qu’elle est éclairée par le Soleil.
:::

::: attention Erreur fréquente
Prendre tout point brillant du ciel pour une étoile : les planètes et la Lune brillent aussi, en renvoyant la lumière du Soleil.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre astres",
        "partie": _P[0],
        "enonce": r"Associer chaque astre, décrit en quelques mots, à sa nature.",
        "gauche": [
            r"Bételgeuse : une énorme boule de gaz très chaude qui produit sa propre lumière.",
            r"Neptune : un astre qui tourne autour du Soleil et renvoie sa lumière.",
            r"Triton : un astre qui tourne autour de Neptune.",
            r"M33 : un regroupement de dizaines de milliards d’étoiles, de gaz et de poussières.",
        ],
        "droite": [r"Une étoile.", r"Une planète.", r"Un satellite naturel.", r"Une galaxie."],
        "explication": r"""1. **Produit sa lumière** : Bételgeuse est une étoile ; tourne autour d’une étoile : Neptune est une planète (figure).
2. **Tourne autour d’une planète** : Triton, qui tourne autour de Neptune, est un satellite naturel.
3. **Un regroupement d’étoiles** : M33 est une galaxie, comme la Voie lactée.

::: resultat
Bételgeuse : étoile ; Neptune : planète ; Triton : satellite naturel ; M33 : galaxie.
:::

::: attention Erreur fréquente
Confondre planète et satellite : une planète tourne autour d’une étoile, un satellite autour d’une planète.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Cinq planètes dans l’ordre",
        "partie": _P[1],
        "enonce": r"Ranger ces planètes de la plus proche à la plus éloignée du Soleil.",
        "etapes": [r"Mercure", r"Vénus", r"Mars", r"Jupiter", r"Neptune"],
        "explication": r"""1. **L’ordre des huit planètes** : Mercure, Vénus, Terre, Mars, Jupiter, Saturne, Uranus, Neptune (figure).
2. **Les telluriques d’abord** : Mercure, Vénus et Mars sont proches du Soleil, avec la Terre entre Vénus et Mars.
3. **Puis les géantes** : Jupiter est la première des géantes gazeuses, Neptune la plus lointaine.

::: resultat
Mercure, Vénus, Mars, Jupiter, Neptune.
:::

::: attention Erreur fréquente
Placer Mars avant Vénus : Vénus est entre Mercure et la Terre, Mars juste après la Terre.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Une exoplanète",
        "partie": _P[1],
        "enonce": r"Des astronomes découvrent une planète qui tourne autour d’une autre étoile que le Soleil. Son diamètre vaut $9\,000$ km et sa masse volumique $5{,}0$ g/cm$^3$. Cocher les affirmations justes.",
        "choix": [
            r"Par sa masse volumique, elle ressemble aux planètes telluriques.",
            r"Elle est sûrement formée surtout de gaz, comme Jupiter.",
            r"Elle est plus petite que la Terre.",
            r"Elle produit sa propre lumière.",
            r"C’est une exoplanète.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **La masse volumique** : $5{,}0$ g/cm$^3$, comme les planètes telluriques ($4$ à $5{,}5$ g/cm$^3$) ; une géante gazeuse serait proche de $1$ g/cm$^3$ (figure).
2. **La taille** : $9\,000$ km $< 12\,760$ km, elle est plus petite que la Terre.
3. **Sa nature** : c’est une planète, qui renvoie la lumière de son étoile ; tournant autour d’une autre étoile que le Soleil, c’est une exoplanète.

::: resultat
Vraies : elle ressemble aux planètes telluriques ; elle est plus petite que la Terre ; c’est une exoplanète.
:::

::: attention Erreur fréquente
Penser qu’une planète lointaine est forcément gazeuse : c’est la masse volumique qui renseigne sur sa composition.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : distances, tailles
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La lumière de Véga",
        "partie": _P[2],
        "enonce": r"L’étoile Véga est à $25$ années-lumière de la Terre. Quand on la regarde, comment la voit-on ?",
        "choix": [
            r"Telle qu’elle était il y a $25$ ans.",
            r"Telle qu’elle est au même instant.",
            r"Telle qu’elle était il y a $25$ secondes.",
            r"Telle qu’elle sera dans $25$ ans.",
        ],
        "bonne": 0,
        "explication": r"""1. **L’année-lumière** : c’est la distance parcourue par la lumière en un an (figure).
2. **Appliquer** : Véga est à $25$ a.l., sa lumière met donc $25$ ans à nous parvenir.
3. **Conclure** : la lumière reçue aujourd’hui est partie il y a $25$ ans ; regarder loin, c’est regarder dans le passé.

::: resultat
On voit Véga telle qu’elle était il y a $25$ ans.
:::

::: attention Erreur fréquente
Prendre l’année-lumière pour une durée : c’est une distance, et la lumière met autant d’années à la parcourir.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "La distance d’Altaïr",
        "partie": _P[2],
        "enonce": r"L’étoile Altaïr est à $16{,}7$ a.l. de la Terre ($1$ a.l. $\approx 9{,}5 \times 10^{12}$ km). Affirmation : « Altaïr est à environ $1{,}6 \times 10^{14}$ km de la Terre. »",
        "reponse": True,
        "explication": r"""1. **Convertir** : une distance en a.l. se multiplie par $9{,}5 \times 10^{12}$ km pour l’avoir en km (figure).
2. **Calculer** : $16{,}7 \times 9{,}5 \times 10^{12} = 158{,}65 \times 10^{12} \approx 1{,}59 \times 10^{14}$ km.
3. **Comparer** : $1{,}59 \times 10^{14}$ km arrondi au dixième donne $1{,}6 \times 10^{14}$ km ; l’affirmation est vraie.

::: resultat
Vrai : Altaïr est à environ $1{,}6 \times 10^{14}$ km de la Terre.
:::

::: attention Erreur fréquente
Mal écrire le résultat en notation scientifique : $158{,}65 \times 10^{12} = 1{,}5865 \times 10^{14}$, l’exposant augmente de $2$.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "La distance de Cérès",
        "partie": _P[2],
        "enonce": r"Cérès, la plus grosse planète naine de la ceinture d’astéroïdes, est à $2{,}77$ ua du Soleil. Exprimer cette distance en millions de km ($1$ ua $= 150$ millions de km).",
        "nature": "nombre",
        "reponses": ["415,5"],
        "acceptees": ["415,5", "416", "415"],
        "tolerance": 0.6,
        "refusees": ["152,77", "54", "0,018", "41,55"],
        "placeholder": "millions de km",
        "explication": r"""1. **La conversion** : des ua vers les km, on multiplie par $150$ millions de km (figure).
2. **Calculer** : $2{,}77 \times 150 = 415{,}5$ millions de km.
3. **Vérifier l’ordre de grandeur** : Cérès est entre Mars ($1{,}52$ ua) et Jupiter ; un peu moins de $3$ ua, soit environ $400$ millions de km.

::: resultat
Cérès est à environ $415{,}5$ millions de km du Soleil.
:::

::: attention Erreur fréquente
Diviser par $150$ au lieu de multiplier : une distance de plusieurs ua vaut beaucoup plus de $150$ millions de km.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "Du plus petit au plus grand",
        "partie": _P[3],
        "enonce": r"Ranger ces astres du plus petit au plus grand : Saturne ($1{,}2 \times 10^{8}$ m) ; la Voie lactée ($10^{21}$ m) ; Phobos, un satellite de Mars ($2 \times 10^{4}$ m) ; le Soleil ($1{,}4 \times 10^{9}$ m) ; la Lune ($3{,}5 \times 10^{6}$ m).",
        "etapes": [r"Phobos", r"La Lune", r"Saturne", r"Le Soleil", r"La Voie lactée"],
        "explication": r"""1. **Comparer les exposants** : plus l’exposant de $10$ est grand, plus l’objet est grand (figure).
2. **Ranger** : $10^{4}$ (Phobos), $10^{6}$ (la Lune), $10^{8}$ (Saturne), $10^{9}$ (le Soleil), $10^{21}$ (la Voie lactée).
3. **Vérifier** : un satellite est plus petit qu’une planète géante, elle-même plus petite que son étoile, elle-même minuscule devant une galaxie.

::: resultat
Phobos, la Lune, Saturne, le Soleil, la Voie lactée.
:::

::: attention Erreur fréquente
Comparer les nombres devant la puissance de dix ($3{,}5$ contre $1{,}2$) : c’est d’abord l’exposant qui décide.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "Un atome sur une affiche",
        "partie": _P[3],
        "enonce": r"Sur une affiche, on représente un atome ($10^{-10}$ m) par un rond de $1$ cm. À la même échelle, quelle taille aurait une bactérie ($10^{-6}$ m) ?",
        "choix": [
            r"$100$ m.",
            r"$10$ cm.",
            r"$1$ mm.",
            r"$4$ cm.",
        ],
        "bonne": 0,
        "explication": r"""1. **Comparer les tailles réelles** : $\dfrac{10^{-6}}{10^{-10}} = 10^{-6-(-10)} = 10^{4}$ : la bactérie est $10\,000$ fois plus grande que l’atome (figure).
2. **Garder le même rapport** sur l’affiche : $10^{4} \times 1$ cm $= 10\,000$ cm.
3. **Convertir** : $10\,000$ cm $= 100$ m ; l’affiche serait bien trop petite !

::: resultat
La bactérie mesurerait $100$ m sur l’affiche.
:::

::: attention Erreur fréquente
Répondre $4$ cm en soustrayant les exposants sans faire la puissance de dix : l’écart de $4$ signifie $10^{4}$ fois plus grand.
:::""",
        "figure_corrige": "b5_corrige",
    },
    # ================================================================ quiz 3 : éléments, masses volumiques
    {
        "id": "c1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "L’hydrogène de l’eau",
        "partie": _P[4],
        "enonce": r"D’où vient l’hydrogène des molécules d’eau $\text{H}_2\text{O}$ des océans ?",
        "choix": [
            r"Il s’est formé lors du Big Bang.",
            r"Il a été fabriqué au cœur des étoiles.",
            r"Il a été fabriqué par les volcans.",
            r"Il a été fabriqué par les plantes.",
        ],
        "bonne": 0,
        "explication": r"""1. **Le Big Bang** : dans les premières minutes de l’Univers se sont formés les noyaux des éléments les plus légers, l’hydrogène et l’hélium (figure).
2. **Les étoiles** : elles ont fabriqué les éléments plus lourds, comme l’oxygène de la molécule d’eau.
3. **Conclure** : l’hydrogène de l’eau date du Big Bang, il y a environ $13{,}8$ milliards d’années.

::: resultat
L’hydrogène de l’eau s’est formé lors du Big Bang.
:::

::: attention Erreur fréquente
Penser que tous les éléments viennent des étoiles : l’hydrogène et l’hélium sont nés lors du Big Bang.
:::""",
        "figure_corrige": "c1_corrige",
    },
    {
        "id": "c2",
        "type": "multi",
        "niveau": "Entraînement",
        "theme": "Fabriqués dans les étoiles",
        "partie": _P[4],
        "enonce": r"Cocher les éléments qui ont été fabriqués au cœur d’étoiles, et non lors du Big Bang.",
        "choix": [
            r"L’hydrogène de l’eau.",
            r"Le calcium de nos os.",
            r"Le silicium du sable.",
            r"L’hydrogène du méthane $\text{CH}_4$.",
            r"Le fer du noyau de la Terre.",
        ],
        "bonnes": [1, 2, 4],
        "explication": r"""1. **Le Big Bang** n’a formé que les éléments les plus légers, l’hydrogène et l’hélium (figure).
2. **Les étoiles** ont fabriqué les autres éléments par fusion nucléaire : calcium, silicium, fer…
3. **Trier** : l’hydrogène, qu’il soit dans l’eau ou dans le méthane, date du Big Bang ; le calcium, le silicium et le fer viennent des étoiles.

::: resultat
Vraies : le calcium de nos os, le silicium du sable et le fer du noyau de la Terre ont été fabriqués dans des étoiles.
:::

::: attention Erreur fréquente
Croire que l’origine dépend de la molécule : l’hydrogène a la même origine, le Big Bang, dans l’eau comme dans le méthane.
:::""",
        "figure_corrige": "c2_corrige",
    },
    {
        "id": "c3",
        "type": "vf",
        "niveau": "Entraînement",
        "theme": "La matière des étoiles lointaines",
        "partie": _P[4],
        "enonce": r"Affirmation : « Les éléments chimiques des étoiles lointaines sont différents de ceux que l’on trouve sur Terre. »",
        "reponse": False,
        "explication": r"""1. **Analyser la lumière** : chaque élément laisse sa trace dans la lumière des étoiles, ce qui permet de l’identifier (figure).
2. **Le résultat** : on retrouve dans les étoiles lointaines l’hydrogène, l’hélium, le carbone, l’oxygène, le fer… comme sur Terre.
3. **Conclure** : les $118$ éléments de la classification périodique suffisent à décrire toute la matière ordinaire de l’Univers ; l’affirmation est fausse.

::: resultat
Faux : les éléments chimiques sont les mêmes partout dans l’Univers.
:::

::: attention Erreur fréquente
Croire qu’une matière lointaine est forcément étrange : les proportions varient, mais les éléments sont les mêmes.
:::""",
        "figure_corrige": "c3_corrige",
    },
    {
        "id": "c4",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Deux exoplanètes de même taille",
        "partie": _P[5],
        "enonce": r"Deux exoplanètes A et B ont le même diamètre. B est $3$ fois plus massive que A, dont la masse volumique vaut $1{,}2$ g/cm$^3$. Quelle est la masse volumique de B, en g/cm$^3$ ?",
        "nature": "nombre",
        "reponses": ["3,6"],
        "acceptees": ["3,6", "3.6"],
        "refusees": ["0,4", "1,2", "4,2", "10,8"],
        "placeholder": "masse volumique en g/cm³",
        "explication": r"""1. **Même diamètre** : les deux planètes ont le même volume $V$ (figure).
2. **$\rho = \dfrac{m}{V}$** : à volume égal, la masse volumique est proportionnelle à la masse ; masse $3$ fois plus grande, masse volumique $3$ fois plus grande.
3. **Calculer** : $3 \times 1{,}2 = 3{,}6$ g/cm$^3$.

::: resultat
La masse volumique de B vaut $3{,}6$ g/cm$^3$.
:::

::: attention Erreur fréquente
Diviser par $3$ ($0{,}4$ g/cm$^3$) : plus de masse dans le même volume donne une masse volumique plus grande.
:::""",
        "figure_corrige": "c4_corrige",
    },
    {
        "id": "c5",
        "type": "qcm",
        "niveau": "Approfondissement",
        "theme": "Une exoplanète très peu dense",
        "partie": _P[5],
        "enonce": r"Une exoplanète a une masse volumique de $0{,}4$ g/cm$^3$. Que peut-on en déduire sur sa composition ?",
        "choix": [
            r"Elle est formée surtout de gaz légers, comme Saturne.",
            r"Elle est formée de roches et de métaux, comme la Terre.",
            r"Elle est formée surtout de fer.",
            r"On ne peut rien en déduire.",
        ],
        "bonne": 0,
        "explication": r"""1. **Comparer à l’eau** : $0{,}4 < 1$ g/cm$^3$, elle est moins dense que l’eau (figure).
2. **Les repères du cours** : les planètes telluriques, faites de roches et de métaux, ont de $4$ à $5{,}5$ g/cm$^3$ ; les géantes gazeuses sont proches de $1$ g/cm$^3$, Saturne à $0{,}69$.
3. **Conclure** : une masse volumique aussi faible indique une planète formée surtout de gaz légers (hydrogène, hélium).

::: resultat
Elle est formée surtout de gaz légers, comme Saturne.
:::

::: attention Erreur fréquente
Croire qu’on ne peut rien savoir d’une planète lointaine : sa masse volumique renseigne sur ce dont elle est faite.
:::""",
        "figure_corrige": "c5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}

QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "L’organisation de l’Univers et le système solaire",
        "intro": "Étoile, planète, satellite, galaxie, place du Soleil, ordre des planètes, telluriques et géantes, exoplanètes.",
        "duree": 8,
        "parties": _P[0:2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Les distances et les tailles",
        "intro": "Regarder dans le passé, année-lumière et unité astronomique, ranger des tailles, comparer avec les puissances de dix.",
        "duree": 8,
        "parties": _P[2:4],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    {
        "titre": "Les éléments et la masse volumique des planètes",
        "intro": "Big Bang ou étoiles, la même matière partout, masse volumique à diamètre égal, deviner la composition d’une planète.",
        "duree": 8,
        "parties": _P[4:6],
        "questions": [_Q[i] for i in ("c1", "c2", "c3", "c4", "c5")],
    },
    EXERCICE,
]}
