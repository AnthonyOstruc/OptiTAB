# -*- coding: utf-8 -*-
r"""Quiz 4 « Épreuve de synthèse » du chapitre « La matière dans l'Univers » (PC 3e, notion 522).

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), 30 min au plus.
Direction Titan (mission de drone prévue par la NASA pour les années 2030) : Titan, satellite de Saturne,
diamètre 5 150 km, masse 1,35 × 10²³ kg (valeur admise 1,345 × 10²³), volume 7,2 × 10¹⁹ m³
(4/3 π × 2 575³ km³ = 7,15 × 10¹⁰ km³), soit ρ ≈ 1 875 kg/m³ (valeur admise 1,88 g/cm³) ; atmosphère : diazote
environ 95 %, méthane environ 5 % ; distance Terre-Saturne choisie 1,44 × 10⁹ km = 9,6 ua (entre 8,5 et 10,5 ua
avec les distances moyennes du cours). Les six parties du cours dans l'ordre. Vérifications : verif_quiz.py.
"""
PARTIES = [
    "De l’Univers à la Terre : des structures emboîtées",
    "Le système solaire",
    "Mesurer les distances : unité astronomique et année-lumière",
    "Du noyau à la galaxie : l’échelle des tailles",
    "La matière de l’Univers : partout les mêmes éléments",
    "La masse volumique des planètes",
]
_STRUCT, _SYST, _DIST, _TAILLES, _ELEM, _RHO = PARTIES

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : direction Titan",
    "intro": "Une épreuve en 8 questions : nature de Titan, famille de Saturne, durée d’un signal, unité astronomique, tailles, éléments chimiques et masse volumique.",
    "duree": 25,
    "parties": list(PARTIES),
    "contexte": r"""Une agence spatiale prépare l’envoi d’un drone sur Titan, le plus gros des astres qui tournent autour de Saturne. Titan possède une épaisse atmosphère. Le drone communiquera avec la Terre par des signaux radio, qui se propagent dans le vide à la vitesse de la lumière.

Les données sur Titan sont dans le tableau (figure). On rappelle : $c = 3{,}0 \times 10^{5}$ km/s ; $1 \text{ ua} = 1{,}5 \times 10^{8}$ km ; $\rho = \dfrac{m}{V}$.""",
    "contexte_figure": "x_contexte",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "La nature de Titan",
            "partie": _STRUCT,
            "enonce": r"Titan tourne autour de Saturne. Quelle est la nature de Titan ?",
            "choix": [
                r"Un satellite naturel.",
                r"Une planète.",
                r"Une étoile.",
                r"Une galaxie.",
            ],
            "bonne": 0,
            "explication": r"""1. **La définition** : un satellite naturel est un astre qui tourne autour d’une planète (figure).
2. **Appliquer** : Titan tourne autour de Saturne, qui est une planète ; Titan est donc un satellite naturel, comme la Lune pour la Terre.
3. **Écarter les autres** : une planète tourne autour d’une étoile, une étoile produit sa propre lumière, une galaxie regroupe des milliards d’étoiles.

::: resultat
Titan est un satellite naturel de Saturne.
:::

::: attention Erreur fréquente
Appeler Titan une planète parce qu’il est gros et possède une atmosphère : ce qui compte, c’est l’astre autour duquel il tourne.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "vf",
            "niveau": "Découverte",
            "theme": "La famille de Saturne",
            "partie": _SYST,
            "enonce": r"Affirmation : « Saturne, autour de laquelle tourne Titan, est une planète géante gazeuse. »",
            "reponse": True,
            "explication": r"""1. **Les deux familles** : les planètes telluriques (Mercure, Vénus, Terre, Mars) et les géantes gazeuses (Jupiter, Saturne, Uranus, Neptune) (figure).
2. **Saturne** : très grosse, formée surtout de gaz (dihydrogène, hélium), éloignée du Soleil et entourée d’anneaux.
3. **Conclure** : Saturne appartient aux géantes gazeuses ; l’affirmation est vraie.

::: resultat
Vrai : Saturne est une planète géante gazeuse.
:::

::: attention Erreur fréquente
Confondre Saturne et son satellite : Titan est un astre solide, Saturne une planète géante faite surtout de gaz.
:::""",
            "figure_corrige": "x2_corrige",
        },
        {
            "id": "x3",
            "type": "saisie",
            "niveau": "Entraînement",
            "theme": "La durée d’un signal radio",
            "partie": _DIST,
            "enonce": r"À l’arrivée du drone, la distance Terre-Saturne vaut $1{,}44 \times 10^{9}$ km. Combien de secondes un signal radio met-il pour aller de Titan à la Terre ?",
            "nature": "nombre",
            "reponses": ["4800"],
            "acceptees": ["4800", "4 800", "4,8*10^3"],
            "refusees": ["480", "48000", "80", "0,00021"],
            "placeholder": "durée en secondes",
            "explication": r"""1. **La relation** : le signal se propage à la vitesse de la lumière, donc $t = \dfrac{d}{c}$ (figure).
2. **Calculer** : $t = \dfrac{1{,}44 \times 10^{9}}{3{,}0 \times 10^{5}} = 0{,}48 \times 10^{4} = 4\,800$ s.
3. **Interpréter** : $4\,800$ s, soit $80$ min : impossible de piloter le drone en direct, il doit voler seul.

::: resultat
Le signal met $4\,800$ s, soit $80$ minutes.
:::

::: attention Erreur fréquente
Calculer $\dfrac{c}{d}$ au lieu de $\dfrac{d}{c}$ : une durée s’obtient en divisant la distance par la vitesse.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "La distance en unités astronomiques",
            "partie": _DIST,
            "enonce": r"Exprimer la distance Terre-Saturne de $1{,}44 \times 10^{9}$ km en unités astronomiques.",
            "choix": [
                r"$9{,}6$ ua.",
                r"$0{,}10$ ua.",
                r"$96$ ua.",
                r"$2{,}2 \times 10^{17}$ ua.",
            ],
            "bonne": 0,
            "explication": r"""1. **La conversion** : pour passer des km aux ua, on divise par $1{,}5 \times 10^{8}$ km (figure).
2. **Calculer** : $\dfrac{1{,}44 \times 10^{9}}{1{,}5 \times 10^{8}} = 0{,}96 \times 10^{1} = 9{,}6$ ua.
3. **Vérifier l’ordre de grandeur** : Saturne est à environ $9{,}5$ ua du Soleil et la Terre à $1$ ua : la distance Terre-Saturne varie entre $8{,}5$ et $10{,}5$ ua environ ; $9{,}6$ ua est cohérent.

::: resultat
La distance Terre-Saturne vaut $9{,}6$ ua.
:::

::: attention Erreur fréquente
Multiplier par $1{,}5 \times 10^{8}$ au lieu de diviser : on obtient un nombre absurde de l’ordre de $10^{17}$.
:::""",
            "figure_corrige": "x4_corrige",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Du méthane à Titan",
            "partie": _TAILLES,
            "enonce": r"Une molécule de méthane mesure environ $10^{-10}$ m ; Titan, environ $10^{7}$ m. Combien de fois Titan est-il plus grand qu’une molécule de méthane ?",
            "choix": [
                r"$10^{17}$ fois.",
                r"$10^{3}$ fois.",
                r"$10^{-3}$ fois.",
                r"$10^{-17}$ fois.",
            ],
            "bonne": 0,
            "explication": r"""1. **Diviser** la plus grande taille par la plus petite : $\dfrac{10^{7}}{10^{-10}}$ (figure).
2. **Soustraire les exposants** : $7 - (-10) = 7 + 10 = 17$, d’où $10^{17}$.
3. **Conclure** : Titan est environ $10^{17}$ fois, soit cent millions de milliards de fois, plus grand qu’une molécule de méthane.

::: resultat
Titan est environ $10^{17}$ fois plus grand qu’une molécule de méthane.
:::

::: attention Erreur fréquente
Écrire $7 - 10 = -3$ en oubliant le signe de l’exposant $-10$ : soustraire $-10$, c’est ajouter $10$.
:::""",
            "figure_corrige": "x5_corrige",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Les éléments de l’atmosphère de Titan",
            "partie": _ELEM,
            "enonce": r"L’atmosphère de Titan contient du diazote $\text{N}_2$ et du méthane $\text{CH}_4$. Cocher les affirmations justes.",
            "choix": [
                r"Elle contient les éléments azote, carbone et hydrogène.",
                r"Le méthane $\text{CH}_4$ est un élément chimique.",
                r"L’hydrogène du méthane s’est formé lors du Big Bang.",
                r"Le carbone et l’azote ont été fabriqués au cœur d’étoiles disparues.",
                r"Ces éléments sont différents de ceux de la Terre, car Titan est très loin.",
            ],
            "bonnes": [0, 2, 3],
            "explication": r"""1. **Lire les formules** : $\text{N}_2$ contient l’élément azote, $\text{CH}_4$ les éléments carbone et hydrogène ; le méthane est une molécule, pas un élément (figure).
2. **L’origine des éléments** : l’hydrogène est né lors du Big Bang ; le carbone et l’azote ont été fabriqués au cœur d’étoiles, puis dispersés quand elles ont explosé.
3. **Partout les mêmes** : ce sont les mêmes éléments que sur Terre ; la distance n’y change rien.

::: resultat
Vraies : l’atmosphère contient les éléments azote, carbone et hydrogène ; l’hydrogène date du Big Bang ; le carbone et l’azote viennent d’étoiles disparues.
:::

::: attention Erreur fréquente
Confondre molécule et élément : $\text{CH}_4$ est une molécule formée de deux éléments, le carbone et l’hydrogène.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "La masse volumique de Titan",
            "partie": _RHO,
            "enonce": r"D’après le tableau, calculer la masse volumique de Titan, en kg/m$^3$.",
            "nature": "nombre",
            "reponses": ["1875"],
            "acceptees": ["1875", "1 875", "1880", "1,875*10^3"],
            "tolerance": 6,
            "refusees": ["0,00053", "1,875", "187,5", "18750"],
            "placeholder": "masse volumique en kg/m³",
            "explication": r"""1. **La relation** : $\rho = \dfrac{m}{V}$, avec la masse en kg et le volume en m$^3$ (figure).
2. **Calculer** : $\rho = \dfrac{1{,}35 \times 10^{23}}{7{,}2 \times 10^{19}} = 0{,}1875 \times 10^{4} = 1\,875$ kg/m$^3$.
3. **Convertir** pour comparer : $1\,875$ kg/m$^3$ $\approx 1{,}9$ g/cm$^3$.

::: resultat
La masse volumique de Titan vaut environ $1\,875$ kg/m$^3$, soit environ $1{,}9$ g/cm$^3$.
:::

::: attention Erreur fréquente
Diviser le volume par la masse : $\dfrac{V}{m}$ donne un nombre minuscule, sans rapport avec une masse volumique.
:::""",
            "figure_corrige": "x7_corrige",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "De quoi Titan est-il fait ?",
            "partie": _RHO,
            "enonce": r"Masses volumiques : glace d’eau $0{,}92$ g/cm$^3$ ; roches environ $3$ g/cm$^3$ ; fer $7{,}9$ g/cm$^3$. Que peut-on déduire de la masse volumique de Titan ?",
            "choix": [
                r"Titan est un mélange de roches et de glace : sa masse volumique est comprise entre celles de la glace et des roches.",
                r"Titan est formé surtout de fer, comme le noyau de la Terre.",
                r"Titan est formé surtout de gaz, comme Saturne.",
                r"Titan flotterait sur l’eau.",
            ],
            "bonne": 0,
            "explication": r"""1. **Placer Titan** : environ $1{,}9$ g/cm$^3$, entre la glace ($0{,}92$) et les roches ($3$), très loin du fer ($7{,}9$) (figure).
2. **Interpréter** : une masse volumique intermédiaire s’explique par un mélange de roches et de glace.
3. **Écarter les pièges** : $1{,}9 > 1$, Titan ne flotterait pas ; une géante gazeuse comme Saturne a une masse volumique proche de $1$, voire moins.

::: resultat
Titan est un mélange de roches et de glace.
:::

::: attention Erreur fréquente
Croire que Titan est rocheux comme la Terre ($5{,}5$ g/cm$^3$) : sa masse volumique est presque trois fois plus faible.
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
