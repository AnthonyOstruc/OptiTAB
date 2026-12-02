# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 287 (30/11) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Consigne du 30/11 : 10 exercices au plus, qui couvrent tout.
SAUVEGARDE = "avant_transition_20261130"

_D = "10 exercices max (consigne du 30/11) : "
RETIRES = {
    3651: _D + "cosinus des deux angles aigus, repris par 3654 (questions 1 à 5)",
    3655: _D + "valeurs du cosinus à la calculatrice ; la variation est reprise par 3654 (question 7 ajoutée)",
    3656: _D + "vrai ou faux : bornes et variation du cosinus reprises par 3650 (question 6) et 3654 (question 7)",
    3658: _D + "cerf-volant : côté adjacent puis Pythagore, comme 3657 et 3664",
    3659: _D + "triangle isocèle coupé par sa hauteur, même démarche que 3669 et 3664",
    3660: _D + "diagonale d'un rectangle : Pythagore puis angle, comme 3654",
    3661: _D + "hauteur qui partage le triangle : côté adjacent puis angle, comme 3663",
    3665: _D + "rampe de chargement : angle limite, comme 3657 (échelle)",
    3666: _D + "pente d'un toit : angle puis hypoténuse, comme 3663 et 3669",
    3667: _D + "route d'un bateau : côté adjacent, Pythagore et angle, comme 3664",
    3670: _D + "réciproque de Pythagore puis angle, comme 3654 ; la réciproque est travaillée au chapitre 283",
}

REMPLACE = [
    # ---------------------------------------------------------------- 3654 : question 7 ajoutée (variation du cosinus)
    (3654, r"""6. Résumer en trois étapes la méthode pour calculer un angle avec le cosinus.""",
     r"""6. Résumer en trois étapes la méthode pour calculer un angle avec le cosinus.
7. Sans calculatrice, lequel est le plus grand : $\cos 35^\circ$ ou $\cos 55^\circ$ ? Justifier avec ce triangle."""),
    (3654, r"""::: retenir
Pour calculer un angle avec le cosinus, il faut connaître le côté adjacent **et** l'hypoténuse.
:::""", r"""## Question 7 : Comparer deux cosinus

::: methode
Les deux angles aigus de ce triangle mesurent environ $55^\circ$ et $35^\circ$ : on compare leurs côtés adjacents, sur la même hypoténuse.
:::

::: etape Les côtés adjacents
Hypoténuse $BC = 7$ cm. Côté adjacent à l'angle d'environ $35^\circ$ : $AC \approx 5{,}74$ cm ; à l'angle d'environ $55^\circ$ : $AB = 4$ cm.
:::

::: etape La comparaison
$\dfrac{5{,}74}{7} > \dfrac{4}{7}$ : le plus petit angle a le plus grand cosinus.
:::

::: resultat
$\cos 35^\circ > \cos 55^\circ$ : quand l'angle aigu augmente, son cosinus diminue.
:::

::: attention Erreur fréquente
Croire que le cosinus augmente avec l'angle, comme l'angle lui-même.
:::

::: retenir
Pour calculer un angle avec le cosinus, il faut connaître le côté adjacent **et** l'hypoténuse.
:::"""),
    (3654, r"""6. Cosinus de l'angle, calcul du quotient, touche $\cos^{-1}$.""",
     r"""6. Cosinus de l'angle, calcul du quotient, touche $\cos^{-1}$.
7. $\cos 35^\circ > \cos 55^\circ$ : le cosinus diminue quand l'angle augmente."""),
]

# Moins de texte (consigne du 30/11) : phrases redondantes avec les schémas ou les méthodes
REMPLACE += [
    (3663, r"""Hypoténuse $[MP]$, côté adjacent $[MN]$. On connaît l'hypoténuse et l'angle ; on cherche le côté adjacent.""",
     r"""Hypoténuse $[MP]$ connue, côté adjacent $[MN]$ cherché."""),
    (3663, r"""Hypoténuse $[RT]$, côté adjacent $[RS]$. On connaît le côté adjacent et l'angle ; on cherche l'hypoténuse.""",
     r"""Côté adjacent $[RS]$ connu, hypoténuse $[RT]$ cherchée."""),
    (3663, r"""Hypoténuse $[UW]$, côté adjacent $[UV]$. On connaît le côté adjacent et l'hypoténuse ; on cherche l'angle.""",
     r"""Côté adjacent $[UV]$ et hypoténuse $[UW]$ connus, angle cherché."""),
    (3650, r"""L'hypoténuse est le plus long côté du triangle rectangle : le numérateur (côté adjacent) est plus petit que le dénominateur (hypoténuse), donc le quotient est inférieur à $1$.""",
     r"""Le côté adjacent (numérateur) est plus court que l'hypoténuse (dénominateur)."""),
    (3669, r"""Dans un problème de type brevet, on justifie d'abord l'angle droit, on nomme l'hypoténuse, puis on choisit l'outil : cosinus (un angle en jeu) ou Pythagore (trois longueurs en jeu).""",
     r"""Angle droit justifié, hypoténuse nommée, puis l'outil : cosinus (un angle) ou Pythagore (trois longueurs)."""),
    (3664, r"""Le cosinus et le théorème de Pythagore se complètent : le cosinus relie un angle à deux côtés, Pythagore donne le troisième côté.""",
     r"""Le cosinus relie un angle à deux côtés ; Pythagore donne le troisième côté."""),
]

# « À retenir » manquants (3652, 3657)
REMPLACE += [
    (3652, r"""$[AC]$ est bien le côté adjacent à $\widehat{ACB}$.
:::""", r"""$[AC]$ est bien le côté adjacent à $\widehat{ACB}$.
:::

::: retenir
Côté adjacent cherché : on multiplie l'hypoténuse par le cosinus de l'angle.
:::"""),
    (3657, r"""le côté adjacent à l'angle au sol est la distance au mur, le long du sol.
:::""", r"""le côté adjacent à l'angle au sol est la distance au mur, le long du sol.
:::

::: retenir
Un angle limite donne une distance limite ; on arrondit du côté sûr.
:::"""),
]

Q = {
    # ---------------------------------------------------------------- 3650
    (3650, 1): dict(a=r"""Prendre le côté opposé pour le côté adjacent : le côté adjacent touche le sommet de l'angle."""),
    (3650, 2): dict(m=r"""L'hypoténuse est en face de l'angle droit ; le côté adjacent touche $E$ sans être l'hypoténuse.""",
                    a=r"""Choisir $[DE]$ : il touche aussi $E$, mais il est en face de l'angle droit."""),
    (3650, 3): dict(m=r"""Même repérage : en face de l'angle droit, puis le côté de l'angle droit qui touche $K$.""",
                    a=r"""Se fier à la position du triangle : on repère d'abord l'angle droit."""),
    (3650, 4): dict(a=r"""Mettre l'hypoténuse au numérateur : le cosinus dépasserait $1$."""),
    (3650, 5): dict(m=r"""On change d'angle : l'hypoténuse reste la même, le côté adjacent change."""),
    (3650, 6): dict(m=r"""On compare le côté adjacent à l'hypoténuse.""",
                    a=r"""Croire qu'un cosinus peut dépasser $1$ : l'hypoténuse est le plus long côté.""", img="tr3650_q6"),
    # ---------------------------------------------------------------- 3652
    (3652, 1): dict(m=r"""L'hypoténuse est en face de l'angle droit $A$ ; le côté adjacent touche $B$.""",
                    a=r"""Prendre $[AC]$ : il est en face de l'angle $\widehat{ABC}$."""),
    (3652, 2): dict(m=r"""Cosinus $=$ côté adjacent $\div$ hypoténuse.""",
                    a=r"""Écrire $\dfrac{BC}{AB}$ : on obtiendrait un nombre plus grand que $1$."""),
    (3652, 3): dict(m=r"""On remplace l'angle et l'hypoténuse par leurs valeurs.""",
                    a=r"""Remplacer $AB$ par $10$ : $10$ cm est l'hypoténuse $BC$."""),
    (3652, 4): dict(a=r"""Diviser $10$ par $\cos 35^\circ$ : on cherche le côté adjacent, on multiplie.""", img="tr3652_q4"),
    (3652, 5): dict(m=r"""Pythagore : $AC^2 = BC^2 - AB^2$, avec la valeur non arrondie de $AB$."""),
    (3652, 6): dict(m=r"""Les angles aigus ont pour somme $90^\circ$ ; on vérifie ensuite avec le cosinus.""",
                    a=r"""Garder $[AB]$ comme côté adjacent : pour $\widehat{ACB}$, c'est $[AC]$."""),
    # ---------------------------------------------------------------- 3653
    (3653, 1): dict(m=r"""Côté adjacent à $\widehat{ABC}$ : $[AB]$ ; hypoténuse : $[BC]$.""",
                    a=r"""Écrire $\dfrac{BC}{AB}$ : le côté adjacent est au numérateur."""),
    (3653, 2): dict(m=r"""On remplace l'angle et le côté adjacent par leurs valeurs.""",
                    a=r"""Remplacer $BC$ par $6$ : $6$ cm est le côté adjacent $AB$."""),
    (3653, 4): dict(m=r"""À la calculatrice, en mode degrés : $6 \div \cos 52^\circ$.""",
                    a=r"""Calculer $6 \times \cos 52^\circ \approx 3{,}7$ : l'hypoténuse serait plus courte que $AB$."""),
    (3653, 5): dict(m=r"""L'hypoténuse doit être le plus long côté.""",
                    a=r"""Ne pas contrôler : un résultat inférieur à $6$ cm signalerait une erreur.""", img="tr3653_q5"),
    (3653, 6): dict(m=r"""Pythagore, avec la valeur non arrondie de $BC$.""",
                    a=r"""Additionner $BC^2$ et $AB^2$ : $[BC]$ est l'hypoténuse, on soustrait."""),
    # ---------------------------------------------------------------- 3654
    (3654, 1): dict(a=r"""Écrire $\dfrac{7}{4}$ : l'hypoténuse va au dénominateur."""),
    (3654, 2): dict(m=r"""La touche $\cos^{-1}$ fait le chemin inverse de la touche $\cos$.""",
                    a=r"""Rester en mode radians : on obtiendrait environ $0{,}96$."""),
    (3654, 3): dict(m=r"""On applique $\cos^{-1}$ au quotient $\dfrac{4}{7}$, puis on arrondit.""",
                    a=r"""Taper $\cos(4/7)$ au lieu de $\cos^{-1}(4/7)$.""", img="tr3654_q3"),
    (3654, 4): dict(m=r"""Les deux angles aigus d'un triangle rectangle ont pour somme $90^\circ$."""),
    (3654, 5): dict(m=r"""Pythagore pour $AC$, puis cosinus de $\widehat{ACB}$ avec le côté adjacent $[AC]$.""",
                    a=r"""Garder $[AB]$ comme côté adjacent : il touche $B$, pas $C$."""),
    (3654, 6): dict(a=r"""Oublier de vérifier le mode degrés avant d'utiliser $\cos^{-1}$."""),
    (3654, 7): dict(img="tr3654_q7"),
    # ---------------------------------------------------------------- 3657
    (3657, 1): dict(m=r"""Le mur est vertical et le sol horizontal : ils sont perpendiculaires.""",
                    a=r"""Prendre le mur pour l'hypoténuse : c'est l'échelle, en face de l'angle droit."""),
    (3657, 2): dict(a=r"""Diviser par $\cos 70^\circ$ : on cherche le côté adjacent, on multiplie."""),
    (3657, 3): dict(m=r"""Pythagore dans $ABC$, avec la valeur non arrondie de $AC$.""",
                    a=r"""Additionner $AB^2$ et $AC^2$ : l'échelle est l'hypoténuse, on soustrait."""),
    (3657, 4): dict(m=r"""$\cos \widehat{BAC} = \dfrac{AC}{AB} = \dfrac{2}{5}$, puis $\cos^{-1}$.""",
                    a=r"""Calculer $\cos^{-1}\left(\dfrac{5}{2}\right)$ : la calculatrice affiche une erreur.""", img="tr3657_q4"),
    (3657, 5): dict(m=r"""Même calcul avec $\dfrac{1}{5}$.""",
                    a=r"""Croire qu'un pied proche du mur est plus sûr : l'échelle se redresse trop."""),
    (3657, 6): dict(m=r"""On cherche la distance au mur pour $75^\circ$, puis pour $65^\circ$.""", img="tr3657_q6"),
    # ---------------------------------------------------------------- 3662
    (3662, 1): dict(a=r"""Prendre le côté opposé $[ST]$ : le dénominateur est toujours l'hypoténuse.""", img="tr3662_q1"),
    (3662, 2): dict(m=r"""$\cos^{-1}\left(\dfrac{5}{13}\right)$ en mode degrés.""",
                    a=r"""Arrondir $\dfrac{5}{13}$ trop tôt, à $0{,}4$ : on trouverait $66{,}4^\circ$."""),
    (3662, 3): dict(m=r"""On regarde si le résultat est un angle plausible, puis on vérifie le mode.""", img="tr3662_q3"),
    (3662, 4): dict(m=r"""Un cosinus est toujours plus petit que $1$ : $\dfrac{13}{12} > 1$ est impossible.""",
                    a=r"""Ne pas réagir à un cosinus plus grand que $1$."""),
    (3662, 5): dict(m=r"""$\cos^{-1}\left(\dfrac{12}{13}\right)$ en mode degrés.""",
                    a=r"""Utiliser $\dfrac{RS}{RT}$ : c'est le cosinus de l'autre angle."""),
    (3662, 6): dict(m=r"""Les deux angles aigus ont pour somme $90^\circ$.""",
                    a=r"""S'inquiéter d'un écart de $0{,}1^\circ$ : il peut venir des arrondis."""),
    # ---------------------------------------------------------------- 3663
    (3663, 1): dict(a=r"""Toujours multiplier par le cosinus : on divise quand on cherche l'hypoténuse."""),
    (3663, 2): dict(m=r"""Côté adjacent cherché : $MN = MP \times \cos 28^\circ$.""",
                    a=r"""Diviser par $\cos 28^\circ$ : on trouverait plus que l'hypoténuse."""),
    (3663, 3): dict(m=r"""Hypoténuse cherchée : $RT = \dfrac{RS}{\cos 62^\circ}$."""),
    (3663, 4): dict(m=r"""Angle cherché : $\cos^{-1}\left(\dfrac{6{,}3}{9}\right)$.""",
                    a=r"""Calculer $\cos(0{,}7)$ au lieu de $\cos^{-1}(0{,}7)$."""),
    (3663, 5): dict(m=r"""Pythagore dans $RST$, avec la valeur non arrondie de $RT$.""",
                    a=r"""Calculer avec $RT = 9{,}6$ : on garde la valeur de la calculatrice."""),
    (3663, 6): dict(m=r"""Les deux angles aigus ont pour somme $90^\circ$.""",
                    a=r"""Garder $[UV]$ comme côté adjacent : pour l'angle en $W$, c'est $[VW]$."""),
    # ---------------------------------------------------------------- 3664
    (3664, 1): dict(m=r"""La verticale et l'horizontale sont perpendiculaires.""",
                    a=r"""Prendre $[DH]$ pour l'hypoténuse : c'est le câble, en face de l'angle droit."""),
    (3664, 3): dict(m=r"""Pythagore dans $DHA$, avec la valeur non arrondie de $DA$.""",
                    a=r"""Additionner les carrés : $[DA]$ est l'hypoténuse, on soustrait."""),
    (3664, 4): dict(m=r"""Altitude d'arrivée $=$ altitude de départ $+$ dénivelé.""",
                    a=r"""Donner le dénivelé ($699$ m) comme altitude."""),
    (3664, 5): dict(m=r"""Durée $=$ distance $\div$ vitesse, puis conversion en minutes.""",
                    a=r"""Écrire $331$ s $= 3{,}31$ min : une minute compte $60$ secondes."""),
    (3664, 6): dict(m=r"""On calcule l'angle du second câble avec $\cos^{-1}$, puis on compare.""",
                    a=r"""Comparer les longueurs de câble : c'est l'angle qui dit lequel est le plus pentu.""",
                    img="tr3664_q6"),
    # ---------------------------------------------------------------- 3668
    (3668, 1): dict(a=r"""Multiplier $1{,}2$ par $30$ : on multiplie par $\cos 30^\circ$."""),
    (3668, 2): dict(m=r"""Montée $= OB_0 - OH = 1{,}2 - OH$."""),
    (3668, 3): dict(m=r"""Pythagore dans $OHB$, rectangle en $H$.""",
                    a=r"""Prendre $HB = 1{,}2 - 1{,}04$ : c'est la montée, pas l'écart horizontal."""),
    (3668, 4): dict(m=r"""$OH = 1{,}2 \times \cos 60^\circ = 0{,}6$ m, puis montée $= 1{,}2 - 0{,}6$.""",
                    a=r"""Croire que la montée double quand l'angle double : $16$ cm, puis $60$ cm."""),
    (3668, 5): dict(m=r"""$OH = 1{,}2 - 0{,}3 = 0{,}9$ m, puis $\cos^{-1}\left(\dfrac{0{,}9}{1{,}2}\right)$.""",
                    a=r"""Utiliser $\dfrac{0{,}3}{1{,}2}$ : $0{,}3$ m est la montée, pas le côté adjacent.""", img="tr3668_q5"),
    (3668, 6): dict(m=r"""$OH = 1{,}2 \times \cos(\text{angle})$ reste positif tant que l'angle est aigu.""",
                    a=r"""Oublier que le cosinus d'un angle aigu est strictement positif."""),
    # ---------------------------------------------------------------- 3669
    (3669, 1): dict(m=r"""L'échelle est verticale, le sol horizontal : ils sont perpendiculaires en $H$.""",
                    a=r"""Prendre l'échelle $[HS]$ pour l'hypoténuse : c'est la glissière $[AS]$."""),
    (3669, 2): dict(a=r"""Diviser $4{,}5$ par $\cos 32^\circ$ : on cherche le côté adjacent, on multiplie."""),
    (3669, 3): dict(m=r"""Pythagore dans $AHS$, avec la valeur non arrondie de $AH$."""),
    (3669, 4): dict(m=r"""Place nécessaire $=$ distance au sol $+$ zone libre, à comparer à $7$ m.""",
                    a=r"""Oublier la zone libre de $2$ m.""", img="tr3669_q4"),
    (3669, 5): dict(m=r"""Pythagore : $AS^2 = AH^2 + HS^2$.""",
                    a=r"""Soustraire les carrés : la glissière cherchée est l'hypoténuse, on additionne."""),
    (3669, 6): dict(m=r"""$\cos \widehat{SAH} = \dfrac{AH}{AS}$, puis $\cos^{-1}$, puis comparaison à $30^\circ$ et $40^\circ$.""",
                    a=r"""Utiliser $\dfrac{HS}{AS}$ : $[HS]$ est le côté opposé à l'angle en $A$."""),
}

ALT = {
    "tr3650_q6": "Triangle rectangle : l'hypoténuse et le côté adjacent en vert ; le côté adjacent est plus court, donc le cosinus est compris entre 0 et 1.",
    "tr3652_q4": "Triangle ABC rectangle en A : angle de 35° en B, hypoténuse BC = 10 cm, côté adjacent AB ≈ 8,2 cm en vert ; AB = 10 × cos 35°.",
    "tr3653_q5": "Deux barres : AB = 6 cm (côté adjacent) et BC ≈ 9,7 cm (hypoténuse), plus longue : le résultat est cohérent.",
    "tr3654_q3": "Écran de calculatrice en mode degrés : cos⁻¹(4/7) affiche 55,15009542, soit environ 55°.",
    "tr3654_q7": "Le même triangle vu depuis ses deux angles aigus : pour 35°, côté adjacent ≈ 5,7 cm ; pour 55°, côté adjacent 4 cm ; hypoténuse 7 cm.",
    "tr3657_q4": "Échelle de 5 m contre le mur, pied à 2 m : angle d'environ 66° avec le sol, entre 65° et 75°.",
    "tr3657_q6": "Deux positions de l'échelle : pied à 1,30 m du mur (environ 75°) et à 2,11 m (environ 65°) ; la zone sûre au sol entre les deux est en vert.",
    "tr3662_q1": "Triangle RST rectangle en S : RS = 5 cm côté adjacent et RT = 13 cm hypoténuse en vert, ST = 12 cm côté opposé en gris ; cos SRT = 5/13.",
    "tr3662_q3": "Deux écrans de calculatrice pour cos⁻¹(5/13) : 67,3801351 en mode degrés, 1,1760052 en mode radians.",
    "tr3664_q6": "Deux câbles partant de D : le premier à 25° (bleu), le second à environ 20,5° (orange), pour un dénivelé presque égal.",
    "tr3668_q5": "Pendule : fil de 1,2 m, OH = 0,9 m en vert, montée de 0,3 m en orange, angle d'environ 41,4° ; cos = 0,9 ÷ 1,2 = 0,75.",
    "tr3669_q4": "Au sol : AH ≈ 3,82 m puis la zone libre de 2 m, soit 5,82 m, à comparer à l'emplacement de 7 m jusqu'à la clôture.",
    "cos_variation": "Trois triangles rectangles d'hypoténuse 10 cm, d'angles 20°, 45° et 70° : le côté adjacent mesure environ 9,4 cm, 7,1 cm puis 3,4 cm, et le cosinus diminue.",
}
