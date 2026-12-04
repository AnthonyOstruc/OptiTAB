# -*- coding: utf-8 -*-
"""Quiz 4 « Épreuve de synthèse » du chapitre « Mouvement dans un champ de gravitation » (notion 447) : 51 Pegasi b.

Consigne du 2026-12-02 : un vrai exercice type examen (une situation, questions enchaînées), jusqu'à 30 min.
Exoplanète découverte en 1995 (M. Mayor et D. Queloz, prix Nobel 2019) : r = 7,8 × 10⁹ m, T = 4,23 j,
m = 8,7 × 10²⁶ kg. v = 2πr/T ≈ 134 km/s ; a = v²/r ≈ 2,3 m/s² ; M = 4π²r³/(GT²) ≈ 2,1 × 10³⁰ kg ≈ 1,06 M_S ;
F ≈ 2,0 × 10²⁷ N ; Mercure : r = 5,79 × 10¹⁰ m, T = 88,0 j ; orbite 9 fois plus grande : T' = 27 T ≈ 114 j.
Vérifications : verif_quiz.py.
"""

EXERCICE = {
    "exercice": True,
    "titre": "Épreuve de synthèse : 51 Pegasi b, la première exoplanète",
    "intro": "Une épreuve type bac en 8 questions : référentiel et force, vitesse, accélération, troisième loi, masse de l'étoile, comparaison avec Mercure.",
    "duree": 25,
    "parties": [
        "La force de gravitation",
        "Mouvement circulaire d’un satellite",
        "Les lois de Kepler",
    ],
    "contexte": r"""En 1995, Michel Mayor et Didier Queloz découvrent la première planète tournant autour d'une étoile semblable au Soleil : 51 Pegasi b (prix Nobel de physique 2019). Elle décrit autour de son étoile, 51 Pegasi, une orbite quasi circulaire de rayon $r = 7{,}8 \times 10^{9}\ \mathrm{m}$, en $T = 4{,}23$ jours (figure, sans échelle).

- Masse de la planète : $m = 8{,}7 \times 10^{26}\ \mathrm{kg}$, environ la moitié de celle de Jupiter.
- $G = 6{,}67 \times 10^{-11}\ \mathrm{N\cdot m^2\cdot kg^{-2}}$ ; masse du Soleil : $M_{\mathrm{S}} = 1{,}99 \times 10^{30}\ \mathrm{kg}$.
- Mercure tourne autour du Soleil sur une orbite quasi circulaire de rayon $5{,}79 \times 10^{10}\ \mathrm{m}$, en $88{,}0$ jours.""",
    "contexte_figure": "ex_enonce",
    "questions": [
        {
            "id": "x1",
            "type": "qcm",
            "niveau": "Découverte",
            "theme": "Référentiel et force",
            "partie": "Mouvement circulaire d’un satellite",
            "enonce": r"Dans quel référentiel étudie-t-on le mouvement de 51 Pegasi b, et quelle force la planète subit-elle ?",
            "choix": [
                r"Un référentiel centré sur l'étoile 51 Pegasi ; une seule force, la gravitation de l'étoile, dirigée vers son centre",
                r"Le référentiel héliocentrique ; la gravitation du Soleil",
                r"Un référentiel centré sur l'étoile ; sa gravitation et une force qui pousse la planète le long de l'orbite",
                r"Le référentiel géocentrique ; la gravitation de la Terre",
            ],
            "bonne": 0,
            "explication": r"""1. **Référentiel** : on étudie les planètes du Soleil dans le référentiel héliocentrique ; de même, on étudie celles de 51 Pegasi dans un référentiel centré sur cette étoile et lié à des étoiles lointaines, supposé galiléen.
2. **Force** : la planète n'est soumise qu'à l'attraction gravitationnelle de son étoile, dirigée vers le centre de celle-ci ; les autres astres sont bien trop loin (figure).

::: resultat
Un référentiel centré sur 51 Pegasi ; une seule force, la gravitation de l'étoile, vers son centre.
:::

::: attention Erreur fréquente
Ajouter une force « motrice » le long de l'orbite : il n'y en a pas. La force est perpendiculaire à la vitesse ; elle courbe la trajectoire sans changer la valeur de la vitesse.
:::""",
            "figure_corrige": "x1_corrige",
        },
        {
            "id": "x2",
            "type": "saisie",
            "niveau": "Découverte",
            "theme": "Vitesse sur l'orbite",
            "partie": "Mouvement circulaire d’un satellite",
            "enonce": r"Le mouvement étant circulaire uniforme, calculer la vitesse de la planète sur son orbite, en $\mathrm{km\cdot s^{-1}}$.",
            "nature": "nombre",
            "reponses": ["134"],
            "placeholder": "en km/s",
            "tolerance": 1.5,
            "acceptees": ["134,1", "134.1", "1.34*10^2"],
            "refusees": ["21.3", "0.134", "134097"],
            "explication": r"""1. **Distance parcourue** en un tour : la circonférence, $2\pi r$.
2. **Durée** d'un tour en secondes : $T = 4{,}23 \times 86\,400 \approx 3{,}655 \times 10^{5}\ \mathrm{s}$.
3. **Vitesse** : $v = \dfrac{2\pi r}{T} = \dfrac{2\pi \times 7{,}8 \times 10^{9}}{3{,}655 \times 10^{5}} \approx 1{,}34 \times 10^{5}\ \mathrm{m\cdot s^{-1}}$.

::: resultat
$v \approx 134\ \mathrm{km\cdot s^{-1}}$.
:::

::: attention Erreur fréquente
Oublier le facteur $2\pi$ ($21{,}3\ \mathrm{km\cdot s^{-1}}$ : on a divisé le rayon, et non la longueur du tour, par la période) ou garder $T$ en jours.
:::""",
        },
        {
            "id": "x3",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Accélération de la planète",
            "partie": "Mouvement circulaire d’un satellite",
            "enonce": r"Que peut-on dire de l'accélération de 51 Pegasi b dans ce référentiel ?",
            "choix": [
                r"$a \approx 2{,}3\ \mathrm{m\cdot s^{-2}}$, dirigée vers le centre de l'étoile",
                r"$a = 0$, car le mouvement est uniforme",
                r"$a \approx 2{,}3\ \mathrm{m\cdot s^{-2}}$, tangente à l'orbite, dans le sens du mouvement",
                r"$a \approx 1{,}7 \times 10^{-5}\ \mathrm{m\cdot s^{-2}}$, dirigée vers le centre de l'étoile",
            ],
            "bonne": 0,
            "explication": r"""1. **Repère de Frenet** : $\vec{a} = \dfrac{\mathrm{d}v}{\mathrm{d}t}\,\vec{u}_t + \dfrac{v^2}{r}\,\vec{u}_n$. Le mouvement est uniforme : la composante tangentielle est nulle.
2. **Composante normale** : $a = \dfrac{v^2}{r} = \dfrac{(1{,}341 \times 10^{5})^2}{7{,}8 \times 10^{9}} \approx 2{,}3\ \mathrm{m\cdot s^{-2}}$, dirigée vers le centre de l'orbite, c'est-à-dire vers l'étoile (figure).

::: resultat
$a \approx 2{,}3\ \mathrm{m\cdot s^{-2}}$, centripète.
:::

::: attention Erreur fréquente
Croire l'accélération nulle parce que la valeur de la vitesse est constante : sa **direction** change, il y a donc une accélération. Oublier le carré de $v$ donne $1{,}7 \times 10^{-5}\ \mathrm{m\cdot s^{-2}}$.
:::""",
            "figure_corrige": "x3_corrige",
        },
        {
            "id": "x4",
            "type": "ordre",
            "niveau": "Entraînement",
            "theme": "Méthode pour « peser » l'étoile",
            "partie": "Les lois de Kepler",
            "enonce": r"Pour « peser » l'étoile 51 Pegasi à partir de l'orbite de sa planète, remettre les étapes dans l'ordre.",
            "etapes": [
                r"Écrire la deuxième loi de Newton, composante normale : $\dfrac{v^2}{r} = \dfrac{G\,M}{r^2}$",
                r"Remplacer $v$ par $\dfrac{2\pi r}{T}$",
                r"Obtenir la troisième loi de Kepler : $\dfrac{T^2}{r^3} = \dfrac{4\pi^2}{G\,M}$",
                r"Isoler la masse : $M = \dfrac{4\pi^2\,r^3}{G\,T^2}$",
                r"Calculer, avec $r$ en mètres et $T$ en secondes",
            ],
            "explication": r"""On part de la loi physique, la deuxième loi de Newton ; la vitesse s'exprime avec la période ; on obtient la troisième loi de Kepler, que l'on résout en $M$ ; on ne fait l'application numérique qu'à la fin, en unités SI.

::: resultat
Deuxième loi de Newton, $v = \dfrac{2\pi r}{T}$, troisième loi, $M = \dfrac{4\pi^2 r^3}{G\,T^2}$, calcul en unités SI.
:::

::: attention Erreur fréquente
Faire l'application numérique trop tôt : on accumule les arrondis et l'on perd de vue la formule, qui permet de contrôler les unités.
:::""",
        },
        {
            "id": "x5",
            "type": "qcm",
            "niveau": "Entraînement",
            "theme": "Masse de l'étoile",
            "partie": "Les lois de Kepler",
            "enonce": r"Calculer la masse $M$ de l'étoile 51 Pegasi.",
            "choix": [
                r"$2{,}1 \times 10^{30}\ \mathrm{kg}$",
                r"$5{,}3 \times 10^{28}\ \mathrm{kg}$",
                r"$1{,}6 \times 10^{40}\ \mathrm{kg}$",
                r"$8{,}7 \times 10^{26}\ \mathrm{kg}$",
            ],
            "bonne": 0,
            "explication": r"""1. **Formule** : $M = \dfrac{4\pi^2\,r^3}{G\,T^2}$, avec $T = 3{,}655 \times 10^{5}\ \mathrm{s}$.
2. **Calcul** : $M = \dfrac{4\pi^2 \times (7{,}8 \times 10^{9})^3}{6{,}67 \times 10^{-11} \times (3{,}655 \times 10^{5})^2} \approx 2{,}1 \times 10^{30}\ \mathrm{kg}$.
3. **Comparaison** : $\dfrac{M}{M_{\mathrm{S}}} = \dfrac{2{,}1 \times 10^{30}}{1{,}99 \times 10^{30}} \approx 1{,}06$ : 51 Pegasi a presque la masse du Soleil.

::: resultat
$M \approx 2{,}1 \times 10^{30}\ \mathrm{kg}$, environ la masse du Soleil.
:::

::: attention Erreur fréquente
Garder $T$ en jours ($1{,}6 \times 10^{40}\ \mathrm{kg}$), oublier $4\pi^2$ ($5{,}3 \times 10^{28}\ \mathrm{kg}$), ou croire que l'orbite donne la masse de la **planète** : elle se simplifie, seule la masse de l'astre central intervient.
:::""",
        },
        {
            "id": "x6",
            "type": "multi",
            "niveau": "Approfondissement",
            "theme": "Comparaison avec Mercure",
            "partie": "Les lois de Kepler",
            "enonce": r"On compare 51 Pegasi b à Mercure, la planète la plus proche du Soleil. Quelles affirmations sont justes ?",
            "choix": [
                r"L'orbite de 51 Pegasi b est environ $7{,}4$ fois plus petite que celle de Mercure.",
                r"51 Pegasi b va moins vite que Mercure, car elle est beaucoup plus massive.",
                r"Le rapport $\dfrac{T^2}{r^3}$ a presque la même valeur pour les deux planètes, car leurs étoiles ont presque la même masse.",
                r"La masse de 51 Pegasi b intervient dans le calcul de sa vitesse sur l'orbite.",
            ],
            "bonnes": [0, 2],
            "explication": r"""1. **Rayons** : $\dfrac{5{,}79 \times 10^{10}}{7{,}8 \times 10^{9}} \approx 7{,}4$.
2. **Vitesses** : $v = \sqrt{\dfrac{G\,M}{r}}$ ne dépend pas de la masse de la planète. Autour d'étoiles de masses voisines, la plus proche va la plus vite : $134\ \mathrm{km\cdot s^{-1}}$ contre $\dfrac{2\pi \times 5{,}79 \times 10^{10}}{88{,}0 \times 86\,400} \approx 47{,}8\ \mathrm{km\cdot s^{-1}}$ pour Mercure (figure).
3. **Rapports** : $\dfrac{T^2}{r^3} = \dfrac{4\pi^2}{G\,M}$ ne dépend que de la masse de l'étoile : $2{,}81 \times 10^{-19}\ \mathrm{s^2\cdot m^{-3}}$ pour 51 Pegasi b et $2{,}98 \times 10^{-19}\ \mathrm{s^2\cdot m^{-3}}$ pour Mercure. Ils diffèrent de $6\ \%$, comme les masses des deux étoiles.

::: resultat
Justes : l'orbite est $7{,}4$ fois plus petite ; les rapports $\dfrac{T^2}{r^3}$ sont presque égaux.
:::

::: attention Erreur fréquente
Penser qu'une planète lourde tourne plus lentement : sa masse se simplifie dans la deuxième loi de Newton, comme pour un satellite. Et deux rapports $\dfrac{T^2}{r^3}$ ne sont égaux que si les astres centraux ont la même masse.
:::""",
            "figure_corrige": "x6_corrige",
        },
        {
            "id": "x7",
            "type": "saisie",
            "niveau": "Approfondissement",
            "theme": "Force de gravitation",
            "partie": "La force de gravitation",
            "enonce": r"Calculer la valeur de la force de gravitation exercée par l'étoile sur la planète, en $10^{27}\ \mathrm{N}$ (prendre $M = 2{,}1 \times 10^{30}\ \mathrm{kg}$).",
            "nature": "nombre",
            "reponses": ["2.0"],
            "placeholder": "en 10²⁷ N",
            "tolerance": 0.05,
            "acceptees": ["2", "2,0", "2.00"],
            "refusees": ["20", "0.2", "1"],
            "explication": r"""1. **Loi de la gravitation** : $F = G\,\dfrac{M\,m}{r^2} = \dfrac{6{,}67 \times 10^{-11} \times 2{,}1 \times 10^{30} \times 8{,}7 \times 10^{26}}{(7{,}8 \times 10^{9})^2}$.
2. **Calcul** : numérateur $\approx 1{,}22 \times 10^{47}$, dénominateur $\approx 6{,}08 \times 10^{19}$, donc $F \approx 2{,}0 \times 10^{27}\ \mathrm{N}$.
3. **Contrôle** par la deuxième loi de Newton : $F = m\,a = 8{,}7 \times 10^{26} \times 2{,}3 \approx 2{,}0 \times 10^{27}\ \mathrm{N}$ : les deux calculs concordent.

::: resultat
$F \approx 2{,}0 \times 10^{27}\ \mathrm{N}$ : on saisit $2{,}0$.
:::

::: attention Erreur fréquente
Oublier le carré de la distance, ou se tromper de puissance de dix : écrire chaque nombre en notation scientifique, puis traiter à part les mantisses et les puissances de dix.
:::""",
        },
        {
            "id": "x8",
            "type": "qcm",
            "niveau": "Approfondissement",
            "theme": "Une seconde planète",
            "partie": "Les lois de Kepler",
            "enonce": r"Une seconde planète, hypothétique, tournerait autour de 51 Pegasi sur une orbite circulaire de rayon $r' = 9\,r$. Quelle serait sa période ?",
            "choix": [r"$114$ jours", r"$38{,}1$ jours", r"$343$ jours", r"$12{,}7$ jours"],
            "bonne": 0,
            "explication": r"""1. **Même étoile**, donc même rapport : $\dfrac{T'^2}{r'^3} = \dfrac{T^2}{r^3}$.
2. **Rapport des périodes** : $\left(\dfrac{T'}{T}\right)^2 = \left(\dfrac{r'}{r}\right)^3 = 9^3 = 729$, donc $\dfrac{T'}{T} = \sqrt{729} = 27$.
3. **Calcul** : $T' = 27 \times 4{,}23 \approx 114$ jours (figure). Inutile de connaître $G$ et $M$, ni de convertir : les unités se simplifient dans le rapport.

::: resultat
$T' \approx 114$ jours.
:::

::: attention Erreur fréquente
Croire $T$ proportionnel à $r$ ($38{,}1$ jours), élever le rapport au carré au lieu de la puissance $1{,}5$ ($343$ jours) ou prendre sa racine carrée ($12{,}7$ jours).
:::""",
            "figure_corrige": "x8_corrige",
        },
    ],
}
