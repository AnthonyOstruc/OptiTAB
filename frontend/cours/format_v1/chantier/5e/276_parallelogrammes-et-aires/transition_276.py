# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 276 (01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 5e avait déjà 10 exercices : aucun retrait.
# Corrigés réécrits courts (ETAPES). verif_276_origine recalcule toute égalité numérique écrite entre $ (au moins
# 80 en tout) : les calculs restent écrits en égalités ; pas de notion de 4e (Pythagore, racine, translation).
SAUVEGARDE = "avant_transition_20261130"

ETAPES = {}

ETAPES[3020] = r"""
## Question 1 : Les côtés parallèles

::: methode
Dans un parallélogramme, les côtés opposés sont parallèles.
:::

::: etape
Côtés opposés de $ABCD$ : $[AB]$ et $[CD]$, puis $[AD]$ et $[BC]$.
:::

::: resultat
$(AB) \parallel (CD)$ et $(AD) \parallel (BC)$.
:::

::: attention Erreur fréquente
Associer deux côtés consécutifs, comme $[AB]$ et $[BC]$.
:::

## Question 2 : Les longueurs CD et BC

::: methode
Les côtés opposés d'un parallélogramme ont la même longueur.
:::

::: etape
$CD = AB$ et $BC = AD$.
:::

[IMAGE:tr3020_q2]

::: resultat
$CD = 8$ cm et $BC = 5$ cm (côtés opposés de même longueur).
:::

::: attention Erreur fréquente
Écrire $BC = AB$ : ce sont des côtés consécutifs.
:::

## Question 3 : Le périmètre

::: methode
Somme des quatre côtés.
:::

::: etape
$8 + 5 + 8 + 5 = 26$.
:::

::: resultat
$26$ cm.
:::

::: attention Erreur fréquente
Calculer $8 + 5 = 13$ et oublier les deux autres côtés.
:::

## Question 4 : La diagonale [BD]

::: methode
Les diagonales ont le même milieu $O$.
:::

::: etape
$OB = OD = 3{,}5$ et $BD = 2 \times 3{,}5 = 7$.
:::

::: resultat
$OB = 3{,}5$ cm et $BD = 7$ cm.
:::

::: attention Erreur fréquente
Croire que $AC = BD$ : les diagonales n'ont pas forcément la même longueur.
:::

## Question 5 : Les angles

::: methode
Angles opposés égaux ; deux angles consécutifs supplémentaires.
:::

::: etape
$\widehat{BCD} = \widehat{DAB}$ ; $180 - 60 = 120$.
:::

[IMAGE:tr3020_q5]

::: resultat
$\widehat{BCD} = 60^\circ$ ; $\widehat{ABC} = \widehat{ADC} = 120^\circ$.
:::

::: attention Erreur fréquente
Croire que les quatre angles sont égaux.
:::

## Question 6 : Le centre de symétrie

::: methode
Le demi-tour de centre $O$ échange les sommets opposés.
:::

::: etape
$O$ est le milieu de $[AC]$ et de $[BD]$.
:::

[IMAGE_2]

::: resultat
$C$, $D$ et $[CD]$.
:::

::: attention Erreur fréquente
Donner le sommet voisin $B$ pour l'image de $A$.
:::

::: retenir
Parallélogramme : côtés opposés égaux, diagonales de même milieu, angles opposés égaux.
:::
"""

ETAPES[3026] = r"""
## Question 1 : Construire le triangle ABC

::: methode
Deux côtés et l'angle compris en $B$.
:::

::: etape
$[AB]$ de $5$ cm, angle de $70^\circ$ en $B$, puis $BC = 3{,}5$ cm sur la demi-droite.
:::

::: resultat
Segment $[AB]$ de $5$ cm, angle de $70^\circ$ en $B$, puis $BC = 3{,}5$ cm.
:::

::: attention Erreur fréquente
Placer l'angle de $70^\circ$ en $A$.
:::

## Question 2 : Placer D au compas

::: methode
Côtés opposés de même longueur : $AD = BC$ et $CD = AB$.
:::

::: etape
Arc de centre $A$ de rayon $3{,}5$ cm ; arc de centre $C$ de rayon $5$ cm.
:::

[IMAGE_2]

::: resultat
$D$ : intersection de l'arc de centre $A$ de rayon $3{,}5$ cm et de l'arc de centre $C$ de rayon $5$ cm ; côtés opposés de même longueur deux à deux.
:::

::: attention Erreur fréquente
Inverser les rayons des deux arcs.
:::

## Question 3 : Avec le milieu de [AC]

::: methode
Les diagonales d'un parallélogramme ont le même milieu.
:::

::: etape
$O$ milieu de $[AC]$ ; $D$ sur $[BO)$ avec $OD = OB$.
:::

[IMAGE_3]

::: resultat
$D$ est le symétrique de $B$ par rapport au milieu $O$ de $[AC]$ (diagonales de même milieu).
:::

::: attention Erreur fréquente
Prendre le milieu de $[AB]$ au lieu de celui de $[AC]$.
:::

## Question 4 : Longueurs et angle sans mesurer

::: methode
Côtés opposés égaux, angles opposés égaux.
:::

::: etape
$AD = BC$, $CD = AB$, $\widehat{ADC} = \widehat{ABC}$.
:::

[IMAGE:tr3026_q4]

::: resultat
$AD = 3{,}5$ cm, $CD = 5$ cm, $\widehat{ADC} = 70^\circ$.
:::

::: attention Erreur fréquente
Donner $\widehat{ADC} = 110^\circ$ : c'est l'angle consécutif.
:::

::: retenir
Trois façons de placer le quatrième sommet : parallèles, compas, milieu des diagonales.
:::
"""

ETAPES[3024] = r"""
## Question 1 : Quatre parallélogrammes

::: methode
Diagonales de même milieu : parallélogramme.
:::

::: etape
Le codage montre que chaque point $O$ est le milieu des deux diagonales.
:::

[IMAGE:tr3024_q1]

::: resultat
Dans chaque figure, les diagonales ont le même milieu $O$ : ce sont des parallélogrammes.
:::

::: attention Erreur fréquente
Chercher des côtés parallèles qui ne sont pas tracés.
:::

## Question 2 : La nature de EFGH

::: methode
Parallélogramme à diagonales de même longueur : rectangle.
:::

::: etape
Le codage indique $EG = FH$.
:::

::: resultat
$EFGH$ est un rectangle (diagonales de même longueur).
:::

::: attention Erreur fréquente
Répondre « carré » sans angle droit entre les diagonales.
:::

## Question 3 : La nature de IJKL

::: methode
Parallélogramme à diagonales perpendiculaires : losange.
:::

::: etape
Le codage indique un angle droit en $O$.
:::

::: resultat
$IJKL$ est un losange (diagonales perpendiculaires).
:::

::: attention Erreur fréquente
Répondre « carré » sans diagonales de même longueur.
:::

## Question 4 : La nature de MNPQ

::: methode
Les deux propriétés à la fois : carré.
:::

::: etape
Diagonales de même longueur et perpendiculaires.
:::

[IMAGE_2]

::: resultat
$MNPQ$ est un carré (diagonales de même longueur et perpendiculaires).
:::

::: attention Erreur fréquente
S'arrêter à « rectangle » ou à « losange ».
:::

## Question 5 : L'affirmation de Lucas

::: methode
Un parallélogramme n'a pas forcément des diagonales de même longueur.
:::

::: etape
Les diagonales de $ABCD$ ont le même milieu : c'est un parallélogramme.
:::

::: resultat
Non : $ABCD$ est un parallélogramme, mais pas un rectangle.
:::

::: attention Erreur fréquente
Exiger des diagonales égales pour tout parallélogramme.
:::

::: retenir
Diagonales : même milieu (parallélogramme), même longueur (rectangle), perpendiculaires (losange).
:::
"""

ETAPES[3031] = r"""
## Question 1 : Le quadrilatère EFGH

::: methode
On sait que… Or… Donc…, avec les côtés opposés.
:::

::: etape
On sait que $EF = GH$ et $FG = HE$. Or un quadrilatère non croisé dont les côtés opposés ont la même longueur deux à deux est un parallélogramme.
:::

[IMAGE:tr3031_q1]

::: resultat
$EFGH$ est un parallélogramme (côtés opposés de même longueur deux à deux).
:::

::: attention Erreur fréquente
Conclure avec une seule paire de côtés égaux.
:::

## Question 2 : Le quadrilatère IJKL

::: methode
Une seule paire de côtés égaux ne suffit pas.
:::

::: etape
Un trapèze isocèle peut avoir $IJ = KL$.
:::

[IMAGE_2]

::: resultat
Non : un trapèze peut avoir $IJ = KL$ sans être un parallélogramme.
:::

::: attention Erreur fréquente
Répondre « oui » trop vite.
:::

## Question 3 : Le quadrilatère MNPR

::: methode
Deux côtés opposés à la fois parallèles et de même longueur.
:::

::: etape
$(MN) \parallel (PR)$ et $MN = PR$.
:::

::: resultat
$MNPR$ est un parallélogramme (deux côtés opposés parallèles et de même longueur).
:::

::: attention Erreur fréquente
Oublier l'une des deux conditions.
:::

## Question 4 : DOLE est un parallélogramme

::: methode
Par le demi-tour de centre $R$, $R$ est le milieu de $[DL]$ et de $[OE]$.
:::

::: etape
Diagonales $[DL]$ et $[OE]$ de même milieu $R$.
:::

::: resultat
$R$ est le milieu de $[DL]$ et de $[OE]$ : $DOLE$ est un parallélogramme.
:::

::: attention Erreur fréquente
Prendre $[DO]$ comme diagonale : c'est un côté.
:::

## Question 5 : DOLE est un losange

::: methode
Parallélogramme à diagonales perpendiculaires.
:::

::: etape
$DRO$ est rectangle en $R$ : $(DL) \perp (OE)$.
:::

[IMAGE_3]

::: resultat
Ses diagonales sont perpendiculaires : $DOLE$ est un losange.
:::

::: attention Erreur fréquente
Oublier de rappeler que c'est déjà un parallélogramme.
:::

## Question 6 : Un carré ?

::: methode
Un carré a des diagonales de même longueur.
:::

::: etape
$DL = 2 \times 3 = 6$ et $OE = 2 \times 2 = 4$.
:::

::: resultat
Non : $DL = 6$ cm et $OE = 4$ cm, ce n'est pas un carré.
:::

::: attention Erreur fréquente
Conclure « carré » parce qu'il y a un angle droit au centre.
:::

::: retenir
On démontre avec une propriété citée en entier, jamais « parce que ça se voit ».
:::
"""

ETAPES[3021] = r"""
## Question 1 : L'aire de ABCD

::: methode
Base $\times$ hauteur relative à cette base.
:::

::: etape
Base $[AB]$, hauteur $[DH]$ : $6 \times 4 = 24$.
:::

::: resultat
$24$ cm².
:::

::: attention Erreur fréquente
Prendre $AD = 5$ cm comme hauteur.
:::

## Question 2 : L'erreur de Lina

::: methode
La hauteur est perpendiculaire à la base.
:::

::: etape
$[AD]$ n'est pas perpendiculaire à $[AB]$.
:::

[IMAGE:tr3021_q2]

::: resultat
$[AD]$ est oblique, ce n'est pas une hauteur.
:::

::: attention Erreur fréquente
Multiplier deux côtés consécutifs.
:::

## Question 3 : La hauteur BK

::: methode
Même aire avec la base $[AD]$ : $5 \times BK = 24$.
:::

::: etape
$24 \div 5 = 4{,}8$.
:::

[IMAGE_3]

::: resultat
$BK = 24 \div 5 = 4{,}8$ cm.
:::

::: attention Erreur fréquente
Diviser par $6$ : la base de $[BK]$ est $[AD]$.
:::

## Question 4 : L'aire de EFGH

::: methode
Base $[EF]$ et hauteur $[HP]$, même si $P$ est sur le prolongement.
:::

::: etape
$3 \times 4 = 12$.
:::

[IMAGE_4]

::: resultat
$12$ cm².
:::

::: attention Erreur fréquente
Croire que la formule ne marche pas quand le pied est à l'extérieur.
:::

## Question 5 : Conversions

::: methode
Aires : $\times 100$ vers l'unité plus petite, $\div 100$ vers la plus grande.
:::

::: etape
$24 \times 100 = 2\,400$ ; $24 \div 100 = 0{,}24$ ; $12 \times 100 = 1\,200$ ; $12 \div 100 = 0{,}12$.
:::

[IMAGE:tr3021_q5]

::: resultat
$2\,400$ mm² $= 0{,}24$ dm² et $1\,200$ mm² $= 0{,}12$ dm².
:::

::: attention Erreur fréquente
Multiplier par $10$ au lieu de $100$.
:::

::: retenir
Aire d'un parallélogramme : base $\times$ hauteur perpendiculaire.
:::
"""

ETAPES[3033] = r"""
## Question 1 : Le triangle RST

::: methode
Base $\times$ hauteur $\div 2$.
:::

::: etape
$6 \times 4 = 24$, puis $24 \div 2 = 12$.
:::

[IMAGE_3]

::: resultat
$12$ cm².
:::

::: attention Erreur fréquente
Oublier de diviser par $2$.
:::

## Question 2 : Le triangle UVW

::: methode
Même formule, même si le pied de la hauteur est à l'extérieur.
:::

::: etape
$3 \times 4 = 12$, puis $12 \div 2 = 6$.
:::

::: resultat
$6$ cm².
:::

::: attention Erreur fréquente
Mesurer une autre hauteur que celle relative à $[UV]$.
:::

## Question 3 : Le parallélogramme ABCD

::: methode
Base $\times$ hauteur.
:::

::: etape
$6 \times 2{,}5 = 15$.
:::

::: resultat
$15$ m².
:::

::: attention Erreur fréquente
Diviser par $2$ comme pour un triangle.
:::

## Question 4 : Le triangle DCE

::: methode
$DC = AB = 6$ m (côtés opposés), puis base $\times$ hauteur $\div 2$.
:::

::: etape
$6 \times 2 = 12$, puis $12 \div 2 = 6$.
:::

::: resultat
$DC = 6$ m, donc $6$ m².
:::

::: attention Erreur fréquente
Prendre la hauteur du parallélogramme pour le triangle.
:::

## Question 5 : L'aire de la parcelle

::: methode
On additionne, puis on convertit : $1$ m² $= 100$ dm².
:::

::: etape
$15 + 6 = 21$ ; $21 \times 100 = 2\,100$.
:::

[IMAGE_4]

::: resultat
$21$ m² $= 2\,100$ dm².
:::

::: attention Erreur fréquente
Multiplier par $10$ pour la conversion.
:::

::: retenir
Figure composée : on découpe, puis on additionne les aires.
:::
"""

ETAPES[3040] = r"""
## Question 1 : La surface à daller

::: methode
Aire de la terrasse moins aire du massif.
:::

::: etape
$6 \times 4 = 24$ ; $3 \times 2 = 6$ ; $24 - 6 = 18$.
:::

[IMAGE_2]

::: resultat
$24 - 6 = 18$ m².
:::

::: attention Erreur fréquente
Diviser l'aire du massif par $2$ : c'est un parallélogramme.
:::

## Question 2 : L'aire d'une dalle

::: methode
Carré de $50$ cm de côté ; $1$ m² $= 10\,000$ cm².
:::

::: etape
$50 \times 50 = 2\,500$ ; $2\,500 \div 10\,000 = 0{,}25$.
:::

[IMAGE:tr3040_q2]

::: resultat
$2\,500$ cm² $= 0{,}25$ m².
:::

::: attention Erreur fréquente
Écrire $0{,}5$ m² en ne convertissant que la longueur.
:::

## Question 3 : Le nombre exact de dalles

::: methode
Surface $\div$ aire d'une dalle, dans la même unité.
:::

::: etape
$18 \div 0{,}25 = 72$.
:::

[IMAGE_3]

::: resultat
$18 \div 0{,}25 = 72$ dalles.
:::

::: attention Erreur fréquente
Diviser $18$ par $2\,500$ sans convertir.
:::

## Question 4 : Avec la marge

::: methode
$10\,\%$ de plus : on multiplie par $1{,}1$, puis on arrondit à l'entier supérieur.
:::

::: etape
$72 \times 1{,}1 = 79{,}2$.
:::

[IMAGE:tr3040_q4]

::: resultat
$79{,}2$, donc $80$ dalles.
:::

::: attention Erreur fréquente
Arrondir à $79$ : il manquerait une dalle.
:::

## Question 5 : Le prix

::: methode
Nombre de dalles $\times$ prix d'une dalle.
:::

::: etape
$80 \times 2{,}5 = 200$.
:::

::: resultat
$200$ €.
:::

::: attention Erreur fréquente
Calculer le prix avec $72$ dalles.
:::

::: retenir
Pour compter des carreaux, on divise des aires exprimées dans la même unité.
:::
"""

ETAPES[3038] = r"""
## Question 1 : Le rayon

::: methode
Rayon : moitié du diamètre.
:::

::: etape
$60 \div 2 = 30$.
:::

::: resultat
$30$ m.
:::

::: attention Erreur fréquente
Prendre $60$ m comme rayon.
:::

## Question 2 : Le tour de la pelouse

::: methode
Deux longueurs de $90$ m, plus deux demi-cercles, soit un cercle de diamètre $60$ m.
:::

::: etape
$2 \times 90 = 180$ ; $\pi \times 60 = 60\pi \approx 188{,}5$.
:::

[IMAGE:tr3038_q2]

::: resultat
$180 + 60\pi \approx 368{,}5$ m.
:::

::: attention Erreur fréquente
Compter les côtés de $60$ m du rectangle, qui ne sont pas sur le bord.
:::

## Question 3 : L'aire de la pelouse

::: methode
Rectangle plus un disque complet de rayon $30$ m.
:::

::: etape
$90 \times 60 = 5\,400$ ; $\pi \times 30^2 = 900\pi \approx 2\,827{,}4$.
:::

[IMAGE_2]

::: resultat
$5\,400 + 900\pi \approx 8\,227{,}4$ m².
:::

::: attention Erreur fréquente
Prendre $\pi \times 60^2$ avec le diamètre.
:::

## Question 4 : En hectares

::: methode
$1$ ha $= 10\,000$ m².
:::

::: etape
$8\,227{,}4 \div 10\,000 \approx 0{,}8$.
:::

::: resultat
Environ $0{,}8$ ha.
:::

::: attention Erreur fréquente
Diviser par $100$.
:::

## Question 5 : Les sacs d'engrais

::: methode
Aire $\div 400$, puis entier supérieur.
:::

::: etape
$8\,227{,}4 \div 400 \approx 20{,}6$.
:::

::: resultat
$21$ sacs.
:::

::: attention Erreur fréquente
Arrondir à $20$ : une partie ne serait pas traitée.
:::

::: retenir
Longueur du cercle : $\pi \times d$ ; aire du disque : $\pi \times r^2$.
:::
"""

ETAPES[3022] = r"""
## Question 1 : La nature du terrain

::: methode
Diagonales de même milieu : parallélogramme.
:::

::: etape
$OA = OC$ et $OB = OD$ : $O$ est le milieu des deux diagonales.
:::

::: resultat
Les diagonales ont le même milieu $O$ : $ABCD$ est un parallélogramme.
:::

::: attention Erreur fréquente
Conclure « rectangle » sans information sur les angles.
:::

## Question 2 : L'aire du terrain

::: methode
Base $[AB]$ et hauteur $[DH]$.
:::

::: etape
$12 \times 7 = 84$.
:::

[IMAGE:tr3022_q2]

::: resultat
$84$ m².
:::

::: attention Erreur fréquente
Diviser par $2$.
:::

## Question 3 : Le triangle ABD

::: methode
La diagonale $[BD]$ coupe le parallélogramme en deux triangles égaux.
:::

::: etape
$84 \div 2 = 42$.
:::

::: resultat
$42$ m².
:::

::: attention Erreur fréquente
Recalculer avec une mauvaise hauteur.
:::

## Question 4 : Les triangles AOB et AOD

::: methode
Même hauteur issue de $A$, bases $OB = OD$.
:::

::: etape
$42 \div 2 = 21$.
:::

[IMAGE_2]

::: resultat
Bases $OB = OD$ et même hauteur issue de $A$ : $21$ m² chacun.
:::

::: attention Erreur fréquente
Croire que les triangles doivent être superposables pour avoir la même aire.
:::

## Question 5 : Les quatre parcelles

::: methode
Le demi-tour de centre $O$ échange $AOB$ et $COD$.
:::

::: etape
$84 \div 4 = 21$.
:::

[IMAGE:tr3022_q5]

::: resultat
Le demi-tour de centre $O$ échange $AOB$ et $COD$ : chaque parcelle mesure $21$ m².
:::

::: attention Erreur fréquente
Penser que les parcelles ont des aires différentes parce qu'elles n'ont pas la même forme.
:::

## Question 6 : Les sachets de graines

::: methode
$1$ m² $= 100$ dm² ; on divise par $50$.
:::

::: etape
$21 \times 100 = 2\,100$ ; $2\,100 \div 50 = 42$.
:::

::: resultat
$42$ sachets.
:::

::: attention Erreur fréquente
Diviser $21$ par $50$ sans convertir.
:::

::: retenir
Les diagonales d'un parallélogramme le partagent en quatre triangles de même aire.
:::
"""

ETAPES[3023] = r"""
## Question 1 : La nature du massif

::: methode
Même milieu : parallélogramme ; perpendiculaires : losange.
:::

::: etape
Diagonales de même milieu $O$, puis perpendiculaires.
:::

::: resultat
Diagonales de même milieu : parallélogramme ; diagonales perpendiculaires : losange.
:::

::: attention Erreur fréquente
Conclure « losange » sans montrer d'abord le parallélogramme.
:::

## Question 2 : Les aires du triangle et du massif

::: methode
Triangle $ABC$ : base $[AC]$, hauteur $OB$ ; massif : deux triangles.
:::

::: etape
$6 \times 2 = 12$, puis $12 \div 2 = 6$ ; $2 \times 6 = 12$.
:::

[IMAGE_2]

::: resultat
$\mathcal{A}_{ABC} = 6$ m² et $\mathcal{A}_{ABCD} = 12$ m².
:::

::: attention Erreur fréquente
Prendre $BD = 4$ m comme hauteur du triangle $ABC$.
:::

## Question 3 : La fontaine

::: methode
Aire d'un disque : $\pi \times r^2$.
:::

::: etape
$\pi \times 1^2 = \pi$.
:::

::: resultat
$\pi \approx 3{,}14$ m².
:::

::: attention Erreur fréquente
Calculer $2 \times \pi \times 1$ : c'est la longueur du cercle.
:::

## Question 4 : La partie plantée

::: methode
Massif moins fontaine, puis $\times 100$ pour les dm².
:::

::: etape
$12 - \pi \approx 8{,}86$ ; $8{,}86 \times 100 = 886$.
:::

[IMAGE:tr3023_q4]

::: resultat
$12 - \pi \approx 8{,}86$ m², soit environ $886$ dm².
:::

::: attention Erreur fréquente
Additionner au lieu de soustraire la fontaine.
:::

## Question 5 : Le nombre de fleurs

::: methode
Partie plantée $\div 25$ dm², arrondi à l'entier inférieur.
:::

::: etape
$886 \div 25 \approx 35{,}4$.
:::

::: resultat
$35$ fleurs.
:::

::: attention Erreur fréquente
Arrondir à $36$ : il n'y a pas la place.
:::

## Question 6 : La bordure

::: methode
Longueur du cercle, puis nombre d'éléments de $0{,}5$ m, arrondi au-dessus.
:::

::: etape
$2 \times \pi \times 1 = 2\pi \approx 6{,}28$ ; $6{,}28 \div 0{,}5 \approx 12{,}6$.
:::

::: resultat
$2\pi \approx 6{,}28$ m, donc $13$ éléments.
:::

::: attention Erreur fréquente
Utiliser l'aire du disque au lieu de la longueur du cercle.
:::

::: retenir
Pour retirer une partie, on soustrait son aire.
:::
"""

ALT = {
    "tr3020_q2": "Parallélogramme ABCD : AB = CD = 8 cm et AD = BC = 5 cm codés.",
    "tr3020_q5": "Parallélogramme ABCD : angles de 60° en A et C, de 120° en B et D.",
    "tr3026_q4": "Parallélogramme ABCD : AD = 3,5 cm, CD = 5 cm, angles de 70° en B et en D.",
    "tr3024_q1": "Diagonales [AC] et [BD] de même milieu O : ABCD est un parallélogramme.",
    "tr3031_q1": "Quadrilatère EFGH : côtés opposés de 5 cm et de 3 cm codés.",
    "tr3021_q2": "Parallélogramme ABCD : le côté oblique AD = 5 cm et la hauteur DH = 4 cm.",
    "tr3021_q5": "Conversions d'aires : × 100 de dm² vers cm² vers mm² ; 24 cm² = 2 400 mm² = 0,24 dm².",
    "tr3040_q2": "Dalle carrée de 50 cm de côté : 2 500 cm² = 0,25 m².",
    "tr3040_q4": "Barre : 72 dalles plus 7,2 de marge, soit 79,2, arrondi à 80.",
    "tr3038_q2": "Pelouse : rectangle de 90 m et deux demi-cercles qui forment un cercle de diamètre 60 m.",
    "tr3022_q2": "Parallélogramme ABCD de base 12 m et de hauteur 7 m : 84 m².",
    "tr3022_q5": "Les quatre triangles autour de O : 21 m² chacun.",
    "tr3023_q4": "Losange ABCD percé d'un disque central : partie plantée 12 − π ≈ 8,86 m².",
    "cours_conversions": "Unités d'aire : × 100 de m² à dm², à cm², à mm² ; 1 ha = 10 000 m².",
}
