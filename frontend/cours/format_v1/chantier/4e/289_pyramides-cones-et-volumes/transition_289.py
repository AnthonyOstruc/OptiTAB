# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 289 (30/11) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Consigne du 30/11 : 10 exercices au plus, qui couvrent tout.
SAUVEGARDE = "avant_transition_20261130"

_D = "10 exercices max (consigne du 30/11) : "
RETIRES = {
    3695: _D + "volume d'un cône et cylindre, repris par 3700 et 3710",
    3696: _D + "pyramide dont la hauteur est une arête : volume et Pythagore, comme 3694 et 3704",
    3698: _D + "patron d'une pyramide, repris par 3692 (question 7 ajoutée)",
    3699: _D + "pyramide du Louvre : volume d'une pyramide, comme 3707 et 3711",
    3701: _D + "tas de sable : volume d'un cône et masse, comme 3710",
    3702: _D + "hauteur à partir du volume, reprise par 3707 (question 6) et 3711 (question 5)",
    3703: _D + "choisir la formule de volume, repris par 3704, 3707 et 3710",
    3706: _D + "sablier : volume d'un cône, comme 3700",
    3708: _D + "verre à cocktail : volume d'un cône, comme 3700",
    3709: _D + "pyramide d'Égypte : volume et Pythagore, comme 3707",
    3712: _D + "gobelet : volume d'un cône et conversion, comme 3700",
}

REMPLACE = [
    (3692, r"""6. Sur le dessin, la base $ABCD$ n'a pas la forme d'un carré. Pourquoi ? Peut-on mesurer la longueur $AD$ sur le dessin ?""",
     r"""6. Sur le dessin, la base $ABCD$ n'a pas la forme d'un carré. Pourquoi ? Peut-on mesurer la longueur $AD$ sur le dessin ?
7. Le patron de cette pyramide est formé de combien de polygones ? Lesquels ?"""),
    (3692, "\n\nSolution:", r"""

## Question 7 : Le patron

::: methode
Le patron réunit toutes les faces du solide, posées à plat et reliées par des arêtes.
:::

::: etape Les faces
La pyramide a $5$ faces : la base carrée $ABCD$ et les quatre faces latérales.
:::

::: etape Leur forme
Chaque face latérale est un triangle isocèle accroché à un côté du carré.
:::

::: resultat
$5$ polygones : un carré et quatre triangles isocèles superposables.
:::

::: attention Erreur fréquente
Oublier la base : le patron d'une pyramide contient aussi le polygone de base.
:::

::: retenir
Pyramide régulière à base carrée : $5$ faces, $8$ arêtes, $5$ sommets ; patron : un carré et quatre triangles isocèles.
:::

Solution:"""),
    (3692, r"""6. Carré vu de biais ; on ne mesure pas sur le dessin ($AD = AB$).""",
     r"""6. Carré vu de biais ; on ne mesure pas sur le dessin ($AD = AB$).
7. $5$ polygones : un carré et quatre triangles isocèles superposables."""),
]

# « À retenir » à la fin des corrigés qui n'en avaient pas
_RET = {
    3693: r"""Cône : base en disque, hauteur $[SO]$, génératrice $[SA]$ ; $SA^2 = SO^2 + OA^2$.""",
    3700: r"""Volume d'un cône $= \dfrac{\pi \times r^2 \times h}{3}$ ; on garde la valeur exacte jusqu'à la fin.""",
    3705: r"""Dans un pavé, un point est repéré par (abscisse ; ordonnée ; altitude), dans cet ordre.""",
    3707: r"""Solide composé : on additionne les volumes des solides simples qui le forment.""",
    3710: r"""Cylindre : $\pi r^2 h$ ; cône de même base et même hauteur : le tiers.""",
}
REMPLACE += [(e, "\n\nSolution:", "\n\n::: retenir\n" + r + "\n:::\n\nSolution:") for e, r in _RET.items()]
ALT_COURS = {}

Q = {
    # ---------------------------------------------------------------- 3692
    (3692, 1): dict(a=r"""Prendre $O$ pour le sommet : $O$ est le centre de la base, le sommet est $S$."""),
    (3692, 2): dict(m=r"""Une face latérale relie le sommet $S$ à un côté de la base.""",
                    a=r"""Croire les faces latérales équilatérales : seuls $SA$ et $SB$ sont égaux.""", img="tr3692_q2"),
    (3692, 3): dict(a=r"""Oublier les arêtes cachées : $4$ arêtes de base et $4$ arêtes latérales."""),
    (3692, 4): dict(m=r"""La hauteur relie le sommet au centre de la base, perpendiculairement.""",
                    a=r"""Prendre l'arête $[SA]$ : elle est inclinée, ce n'est pas la hauteur."""),
    (3692, 5): dict(m=r"""On repère les arêtes situées derrière le solide.""",
                    a=r"""Tracer en plein une arête cachée : en perspective, elle est en pointillés."""),
    (3692, 6): dict(m=r"""En perspective cavalière, les fuyantes sont obliques et raccourcies.""", img="tr3692_q6"),
    (3692, 7): dict(img="tr3692_q7"),
    # ---------------------------------------------------------------- 3693
    (3693, 1): dict(m=r"""La base d'un cône de révolution est un disque.""",
                    a=r"""Donner le diamètre ($6$ cm) au lieu du rayon."""),
    (3693, 2): dict(m=r"""Hauteur : du sommet au centre de la base ; génératrice : du sommet au cercle.""",
                    a=r"""Confondre la hauteur $[SO]$ et la génératrice $[SA]$, qui est inclinée."""),
    (3693, 3): dict(m=r"""Un cône naît d'un triangle rectangle qui tourne autour d'un côté de l'angle droit.""",
                    a=r"""Faire tourner autour de $(SA)$ : l'axe est la hauteur $(SO)$.""", img="tr3693_q3"),
    (3693, 4): dict(m=r"""La hauteur $[SO]$ est perpendiculaire à la base, donc au rayon $[OA]$.""",
                    a=r"""Utiliser Pythagore sans avoir justifié l'angle droit."""),
    (3693, 6): dict(a=r"""Calculer $2 \times \pi \times 3$ : c'est le périmètre du cercle, pas l'aire.""", img="tr3693_q6"),
    # ---------------------------------------------------------------- 3694
    (3694, 1): dict(m=r"""Aire d'un carré $=$ côté $\times$ côté.""",
                    a=r"""Calculer $6 \times 4 = 24$ : c'est le périmètre.""", img="tr3694_q1"),
    (3694, 2): dict(m=r"""Aire de la base $\times$ hauteur, le tout divisé par $3$.""",
                    a=r"""Oublier le « $\div 3$ » : ce serait le volume du pavé."""),
    (3694, 4): dict(m=r"""Volume du pavé $=$ aire de la base $\times$ hauteur.""",
                    a=r"""Diviser aussi par $3$ : le $\div 3$ est pour les pyramides et les cônes."""),
    (3694, 5): dict(m=r"""On divise le volume du pavé par celui de la pyramide.""",
                    a=r"""Répondre $\dfrac{1}{3}$ : on demande combien de fois, soit $3$."""),
    (3694, 6): dict(m=r"""$1$ cm³ $= 1$ mL.""",
                    a=r"""Écrire $0{,}06$ mL : $1$ cm³ vaut exactement $1$ mL."""),
    # ---------------------------------------------------------------- 3697
    (3697, 1): dict(a=r"""Multiplier par $100$ : de dm³ à cm³, on multiplie par $1\,000$."""),
    (3697, 2): dict(m=r"""$1$ L $= 1\,000$ cm³ : on divise par $1\,000$.""",
                    a=r"""Écrire $7{,}5$ L : on divise par $1\,000$, pas par $100$."""),
    (3697, 3): dict(m=r"""$1$ m³ $= 1\,000$ L."""),
    (3697, 4): dict(m=r"""On passe en litres, puis en centilitres ($1$ L $= 100$ cL).""",
                    a=r"""Confondre cL et mL : $60$ cm³ $= 60$ mL $= 6$ cL.""", img="tr3697_q4"),
    (3697, 5): dict(a=r"""Oublier de convertir : $60\,000$ cm³ font $60$ L.""", img="tr3697_q5"),
    (3697, 6): dict(m=r"""$1$ L $= 1\,000$ cm³.""",
                    a=r"""Écrire $150$ cm³ : $1{,}5 \times 1\,000 = 1\,500$."""),
    # ---------------------------------------------------------------- 3700
    (3700, 1): dict(m=r"""Aire d'un disque $= \pi \times r^2$.""",
                    a=r"""Calculer $2 \times \pi \times 2{,}5$ : c'est le périmètre."""),
    (3700, 2): dict(a=r"""Oublier de diviser par $3$ : ce serait le volume du cylindre."""),
    (3700, 3): dict(m=r"""$1$ cm³ $= 1$ mL et $10$ mL $= 1$ cL.""",
                    a=r"""Diviser par $100$ : $78{,}54$ mL font $7{,}854$ cL."""),
    (3700, 4): dict(a=r"""Additionner $12 + 2{,}5$ : on additionne les carrés, puis on prend la racine."""),
    (3700, 5): dict(m=r"""On divise $1\,000$ cm³ par le volume d'un cornet et on garde la partie entière.""", img="tr3700_q5"),
    (3700, 6): dict(m=r"""Le rayon est au carré dans l'aire de la base.""",
                    a=r"""Croire que le volume double : il est multiplié par $2 \times 2 = 4$.""", img="tr3700_q6"),
    # ---------------------------------------------------------------- 3704
    (3704, 1): dict(a=r"""Prendre l'arête latérale ($13$ cm) pour la hauteur : la hauteur est $SO = 12$ cm."""),
    (3704, 2): dict(m=r"""On compare $576$ au volume du pavé de même base et de même hauteur.""",
                    a=r"""Prendre $576$ cm³ pour le volume de la pyramide : il est trois fois trop grand.""", img="tr3704_q2"),
    (3704, 3): dict(m=r"""On remplace l'aire de la base par le périmètre : $28 \times 12 \div 3 = 112$.""",
                    a=r"""Confondre périmètre (en cm) et aire (en cm²)."""),
    (3704, 4): dict(m=r"""On cherche la longueur qui donne $208$ : $208 \times 3 \div 48 = 13$."""),
    (3704, 5): dict(m=r"""$V = \dfrac{\pi \times r^2 \times h}{3}$ avec $r = 3$ cm.""",
                    a=r"""Oublier le carré du rayon : $\pi \times 3 \times 4 \div 3$."""),
    (3704, 6): dict(m=r"""On compare le rayon utilisé par Malo au rayon réel.""",
                    a=r"""Croire le résultat seulement doublé : le rayon est au carré.""", img="tr3704_q6"),
    # ---------------------------------------------------------------- 3705
    (3705, 1): dict(a=r"""Écrire les coordonnées dans le désordre : abscisse, ordonnée, puis altitude."""),
    (3705, 2): dict(m=r"""$0$ selon $(OA)$, $4$ selon $(OC)$, $3$ selon $(OD)$.""",
                    a=r"""Répondre $F$ : $F$ a pour abscisse $6$, pas $0$."""),
    (3705, 3): dict(m=r"""L'altitude est la troisième coordonnée."""),
    (3705, 4): dict(m=r"""Centre du rectangle : moitié de $6$ et de $4$ ; altitude de la face du dessus.""",
                    a=r"""Oublier l'altitude $3$ : $S$ est sur la face du dessus."""),
    (3705, 5): dict(m=r"""La hauteur relie $S$ à la base $OABC$, à l'altitude $0$.""",
                    a=r"""Prendre la longueur $SO$ : la hauteur est verticale et vaut $3$ cm."""),
    (3705, 6): dict(m=r"""On compare au volume du pavé, $6 \times 4 \times 3$.""",
                    a=r"""Répondre la moitié : c'est le tiers du pavé de même base et même hauteur."""),
    # ---------------------------------------------------------------- 3707
    (3707, 1): dict(m=r"""Volume d'un pavé $=$ longueur $\times$ largeur $\times$ hauteur.""",
                    a=r"""Additionner les dimensions : un volume est un produit."""),
    (3707, 2): dict(m=r"""Volume d'une pyramide $= \dfrac{\mathcal{B} \times h}{3}$, avec $\mathcal{B} = 10 \times 8$.""",
                    a=r"""Oublier le $\div 3$ : on trouverait $240$ m³."""),
    (3707, 3): dict(a=r"""Oublier les combles : la question porte sur toute la maison."""),
    (3707, 4): dict(m=r"""Pourcentage $=$ combles $\div$ total $\times 100$.""",
                    a=r"""Diviser par $200$ (l'habitable) au lieu de $280$ (le total).""", img="tr3707_q4"),
    (3707, 5): dict(m=r"""Puissance $=$ volume $\times 40$ W, puis $1$ kW $= 1\,000$ W."""),
    (3707, 6): dict(a=r"""Diviser $100$ par $80$ sans multiplier par $3$ : on trouverait $1{,}25$ m.""", img="tr3707_q6"),
    # ---------------------------------------------------------------- 3710
    (3710, 1): dict(m=r"""Volume d'un cylindre $= \pi \times r^2 \times h$.""",
                    a=r"""Diviser par $3$ : le $\div 3$ concerne le cône, pas le cylindre."""),
    (3710, 2): dict(m=r"""Volume d'un cône $= \dfrac{\pi \times r^2 \times h}{3}$.""",
                    a=r"""Oublier le $\div 3$ : on trouverait $6\pi$ m³."""),
    (3710, 3): dict(a=r"""Additionner les valeurs arrondies : on additionne $24\pi + 2\pi$, puis on arrondit."""),
    (3710, 4): dict(m=r"""Masse $=$ volume $\times 0{,}75$ t.""",
                    a=r"""Diviser par $0{,}75$ : chaque m³ pèse $0{,}75$ t, on multiplie."""),
    (3710, 5): dict(m=r"""$90\,\%$ d'une quantité, c'est $0{,}9 \times$ cette quantité.""",
                    a=r"""Retirer $0{,}9$ tonne : on prend $90\,\%$ de la masse."""),
    (3710, 6): dict(m=r"""On divise la masse par $25$ et on arrondit à l'entier supérieur.""", img="tr3710_q6"),
    # ---------------------------------------------------------------- 3711
    (3711, 1): dict(m=r"""$V = \dfrac{\mathcal{B} \times h}{3}$ avec $\mathcal{B} = 6 \times 6$.""",
                    a=r"""Oublier le $\div 3$ : on trouverait $324$ cm³."""),
    (3711, 2): dict(m=r"""Masse $=$ volume $\times 0{,}9$ g.""",
                    a=r"""Diviser par $0{,}9$ : chaque cm³ pèse $0{,}9$ g, on multiplie."""),
    (3711, 3): dict(m=r"""$1$ kg $= 1\,000$ g ; on divise par $97{,}2$ et on garde la partie entière.""", img="tr3711_q3"),
    (3711, 4): dict(m=r"""$V = \dfrac{\pi \times 3^2 \times 9}{3}$, puis sa part du volume de la pyramide.""",
                    a=r"""Calculer $108 \div 84{,}8$ : on cherche la part du cône dans la pyramide."""),
    (3711, 5): dict(img="tr3711_q5"),
}

ALT = {
    "tr3692_q2": "La face SAB en vraie grandeur : un triangle isocèle en S, les côtés SA et SB codés égaux, la hauteur en pointillés.",
    "tr3692_q6": "La base ABCD vue en perspective, un parallélogramme, et en vraie grandeur, un carré avec ses quatre angles droits.",
    "tr3692_q7": "Patron de la pyramide : un carré au centre et quatre triangles isocèles superposables accrochés à ses côtés.",
    "tr3693_q3": "Le triangle SOA rectangle en O (SO = 4 cm, OA = 3 cm) tourne autour de l'axe (SO) : il décrit le cône.",
    "tr3693_q6": "Le disque de base, de centre O et de rayon 3 cm : aire π × 3² = 9π, environ 28,27 cm².",
    "tr3694_q1": "Carré de 6 cm de côté quadrillé en 36 carreaux d'un centimètre : aire 36 cm².",
    "tr3697_q4": "Escalier des conversions : m³, dm³ et cm³, multipliés par 1 000 à chaque marche, égaux à 1 000 L, 1 L et 1 mL ; 60 cm³ = 6 cL.",
    "tr3697_q5": "L'aquarium en perspective : 50 cm sur 30 cm sur 40 cm, arêtes cachées en pointillés ; volume 60 000 cm³, soit 60 L.",
    "tr3700_q5": "Une barre de 1 L = 1 000 cm³ et, dessous, 12 cases de 25π cm³ : on remplit 12 cornets.",
    "tr3700_q6": "Deux cornets vus de face, de même hauteur, de rayons 2,5 cm et 5 cm : la base, donc le volume, est multipliée par 4.",
    "tr3704_q2": "Deux barres : 576 cm³ pour le pavé (le résultat de Léa) et 192 cm³ pour la pyramide, le tiers.",
    "tr3704_q6": "Deux disques de base : rayon 3 (aire 9π) et rayon 6 (aire 36π), quatre fois plus grande.",
    "tr3707_q4": "Barre du volume de la maison : 200 m³ habitables et 80 m³ de combles, soit environ 28,6 %.",
    "tr3707_q6": "Le toit vu de face, de hauteur h : avec une base de 80 m², h = 300 ÷ 80 = 3,75 m pour 100 m³.",
    "tr3710_q6": "Barre de 55,13 tonnes de blé et trois camions de 25 tonnes : deux ne suffisent pas, il en faut trois.",
    "tr3711_q3": "Une barre de 1 000 g de paraffine et dix cases de 97,2 g : on fabrique 10 bougies.",
    "tr3711_q5": "Deux cônes de 9 cm de haut : rayon 3 cm (environ 84,8 cm³) et rayon 3,39 cm (108 cm³).",
    "c_triangle_soa": "Le triangle SOA, rectangle en O, à l'intérieur du cône : SO = 12 cm, OA = 5 cm et l'hypoténuse SA = 13 cm en vert.",
}
