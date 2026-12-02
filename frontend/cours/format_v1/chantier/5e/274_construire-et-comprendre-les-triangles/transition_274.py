# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 274 (01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 5e avait déjà 10 exercices : aucun retrait.
# Corrigés réécrits courts (ETAPES) ; verif_274_origine recalcule les résultats et contrôle la structure.
SAUVEGARDE = "avant_transition_20261130"

ETAPES = {}

ETAPES[2980] = r"""
## Question 1 : Les quatre triplets de longueurs

::: methode
On compare la plus grande longueur à la somme des deux autres.
:::

::: etape
a) $4 + 5 = 9$ ; b) $3 + 4 = 7$ ; c) $2{,}5 + 3{,}5 = 6$ ; d) $6 + 6 = 12$.
:::

[IMAGE:tr2980_q1]

[IMAGE_2]

::: resultat
a) Oui ($7 < 9$). b) Non ($8 > 7$). c) Triangle aplati ($6 = 6$). d) Oui ($6 < 12$).
:::

::: attention Erreur fréquente
Tester la plus petite longueur au lieu de la plus grande.
:::

## Question 2 : Le triangle $ABC$ existe-t-il ?

::: methode
Plus grande longueur : $AB = 6$ cm ; somme des deux autres : $4 + 5$.
:::

::: etape
$4 + 5 = 9$ et $6 < 9$.
:::

::: resultat
$6 < 4 + 5 = 9$ : le triangle $ABC$ existe.
:::

::: attention Erreur fréquente
Comparer $6$ à une seule autre longueur.
:::

## Question 3 : La construction au compas

::: methode
On trace un côté, puis deux arcs centrés à ses extrémités.
:::

::: etape
$[AB]$ de $6$ cm ; arc de centre $A$ et de rayon $4$ cm ; arc de centre $B$ et de rayon $5$ cm.
:::

[IMAGE_3]

::: resultat
$[AB]$ de $6$ cm, arc de centre $A$ de rayon $4$ cm, arc de centre $B$ de rayon $5$ cm ; $C$ à l'intersection.
:::

::: attention Erreur fréquente
Inverser les rayons : $AC = 4$ cm se trace avec le centre $A$.
:::

## Question 4 : Les deux points d'intersection

::: methode
Les deux points sont symétriques par rapport à $(AB)$.
:::

::: etape
Les deux triangles obtenus ont les mêmes longueurs : ils sont superposables.
:::

::: resultat
L'un ou l'autre : les deux triangles sont superposables.
:::

::: attention Erreur fréquente
Croire qu'un seul point convient.
:::

## Question 5 : Le troisième côté

::: methode
Le troisième côté doit être plus court que $3 + 7 = 10$ et plus long que $7 - 3 = 4$.
:::

::: etape
$4 = 7 - 3$ : aplati ; $9 < 10$ : possible ; $11 > 10$ : impossible.
:::

[IMAGE:tr2980_q5]

::: resultat
$9$ cm seulement ($4$ cm : aplati ; $11$ cm : impossible).
:::

::: attention Erreur fréquente
Oublier le cas $11$ cm, où le troisième côté est le plus grand.
:::

::: retenir
Un triangle existe si la plus grande longueur est plus petite que la somme des deux autres.
:::
"""

ETAPES[2984] = r"""
## Question 1 : Le triangle $ABC$

::: methode
Troisième angle : $180°$ moins la somme des deux autres.
:::

::: etape
$\widehat{ACB} = 180° - (47° + 68°) = 180° - 115°$.
:::

[IMAGE_2]

::: resultat
$\widehat{ACB} = 65°$.
:::

::: attention Erreur fréquente
Retirer un seul des deux angles.
:::

## Question 2 : Le triangle rectangle $DEF$

::: methode
Rectangle en $D$ : les deux autres angles font $90°$ ensemble.
:::

::: etape
$\widehat{DFE} = 90° - 34°$.
:::

::: resultat
$\widehat{DFE} = 56°$.
:::

::: attention Erreur fréquente
Calculer $180° - 34°$ en oubliant l'angle droit.
:::

## Question 3 : Le triangle $GHI$ isocèle en $G$

::: methode
Les angles à la base, en $H$ et en $I$, sont égaux.
:::

::: etape
$180° - 40° = 140°$, puis $140° \div 2 = 70°$.
:::

::: resultat
$\widehat{GHI} = \widehat{GIH} = 70°$.
:::

::: attention Erreur fréquente
Croire que l'angle en $G$ est égal aux deux autres.
:::

## Question 4 : Le triangle $JKL$ isocèle en $J$

::: methode
Angles à la base égaux, puis angle au sommet principal.
:::

::: etape
$\widehat{JLK} = \widehat{JKL} = 52°$ ; $180° - 2 \times 52° = 76°$.
:::

::: resultat
$\widehat{JLK} = 52°$ et $\widehat{KJL} = 76°$.
:::

::: attention Erreur fréquente
Diviser $180° - 52°$ par $2$ : $52°$ est un angle à la base, pas au sommet.
:::

## Question 5 : Le triangle équilatéral

::: methode
Équilatéral : isocèle en chaque sommet, donc trois angles égaux.
:::

::: etape
Trois angles égaux de somme $180°$.
:::

[IMAGE:tr2984_q5]

::: resultat
Les trois angles sont égaux et leur somme vaut $180°$ : $180° \div 3 = 60°$.
:::

::: attention Erreur fréquente
Mesurer au rapporteur au lieu de démontrer.
:::

## Question 6 : Des triangles impossibles ?

::: methode
On additionne les angles connus et on compare à $180°$.
:::

::: etape
a) $90° + 90° = 180°$ ; b) $100° + 85° = 185°$ ; c) $3 \times 50° = 150°$.
:::

[IMAGE:tr2984_q6]

::: resultat
a) Non. b) Non ($185° > 180°$). c) Non ($150° \neq 180°$).
:::

::: attention Erreur fréquente
Penser que c) convient parce que $150° < 180°$ : la somme doit être exactement $180°$.
:::

::: retenir
Somme des angles d'un triangle : $180°$.
:::
"""

ETAPES[2981] = r"""
## Question 1 : L'angle est-il compris ?

::: methode
L'angle compris a pour sommet l'extrémité commune des deux côtés.
:::

::: etape
$[DE]$ et $[DF]$ ont pour extrémité commune $D$.
:::

::: resultat
Oui : l'angle a pour sommet $D$, extrémité commune de $[DE]$ et $[DF]$.
:::

::: attention Erreur fréquente
Placer l'angle à une autre extrémité.
:::

## Question 2 : Le programme de construction

::: methode
Côté, angle, report de longueur, fermeture.
:::

::: etape
$[DE]$ de $5{,}5$ cm, puis l'angle en $D$, puis $DF = 4$ cm.
:::

::: resultat
$[DE]$, angle de $50°$ en $D$, report de $4$ cm au compas, puis $[EF]$.
:::

::: attention Erreur fréquente
Oublier de tracer $[EF]$ à la fin.
:::

## Question 3 : La construction et la longueur $EF$

::: methode
On construit, puis on mesure à la règle.
:::

::: etape
Mesure de $[EF]$ sur la construction.
:::

[IMAGE_2]

::: resultat
$EF \approx 4{,}2$ cm.
:::

::: attention Erreur fréquente
Donner une mesure exacte : une mesure est approchée.
:::

## Question 4 : Les deux autres angles

::: methode
On mesure au rapporteur, puis on contrôle avec la somme.
:::

::: etape
$50° + 46° + 84° = 180°$.
:::

::: resultat
$\widehat{DEF} \approx 46°$, $\widehat{DFE} \approx 84°$ ; $50° + 46° + 84° = 180°$.
:::

::: attention Erreur fréquente
Lire la mauvaise graduation du rapporteur.
:::

## Question 5 : Le triangle isocèle $ABC$

::: methode
Isocèle en $A$ : $AC = AB = 4$ cm ; angles à la base égaux.
:::

::: etape
$180° - 30° = 150°$, puis $150° \div 2 = 75°$.
:::

[IMAGE_3]

::: resultat
$\widehat{ABC} = \widehat{ACB} = 75°$.
:::

::: attention Erreur fréquente
Oublier que $AC = AB$ : la deuxième longueur est donnée par l'isocèle.
:::

## Question 6 : L'erreur de Lina

::: methode
L'angle doit être compris entre $[DE]$ et $[DF]$.
:::

::: etape
En $E$, l'angle n'est pas compris entre les côtés connus.
:::

[IMAGE:tr2981_q6]

::: resultat
L'angle de $50°$ doit être en $D$, pas en $E$.
:::

::: attention Erreur fréquente
Placer l'angle au bout du premier segment tracé.
:::

::: retenir
Deux côtés et l'angle compris : l'angle est à leur extrémité commune.
:::
"""

ETAPES[2978] = r"""
## Question 1 : L'angle en $U$

::: methode
Il faut les deux angles adjacents au côté $[AU]$ : on calcule l'angle en $U$.
:::

::: etape
$\widehat{AUG} = 180° - (40° + 75°) = 180° - 115°$.
:::

::: resultat
L'angle en $G$ n'est pas adjacent à $[AU]$ ; $\widehat{AUG} = 65°$.
:::

::: attention Erreur fréquente
Placer l'angle de $75°$ en $U$.
:::

## Question 2 : Construire $AUG$

::: methode
Un côté et les deux angles adjacents, du même côté.
:::

::: etape
$[AU]$ de $5$ cm, $40°$ en $A$, $65°$ en $U$.
:::

[IMAGE_3]

::: resultat
$[AU]$ de $5$ cm, $40°$ en $A$, $65°$ en $U$ du même côté ; $G$ à l'intersection.
:::

::: attention Erreur fréquente
Tracer les deux angles de part et d'autre de $(AU)$.
:::

## Question 3 : Mesures et contrôle

::: methode
On mesure, puis on contrôle l'angle en $G$.
:::

::: etape
$40° + 65° + 75° = 180°$.
:::

::: resultat
$AG \approx 4{,}7$ cm, $UG \approx 3{,}3$ cm, $\widehat{AGU} \approx 75°$.
:::

::: attention Erreur fréquente
S'étonner d'une petite différence de mesure : elle vient du tracé.
:::

## Question 4 : Les angles à la base de $EFG$

::: methode
Isocèle en $E$ : angles égaux en $F$ et en $G$.
:::

::: etape
$180° - 70° = 110°$, puis $110° \div 2 = 55°$.
:::

::: resultat
$\widehat{EFG} = \widehat{EGF} = 55°$.
:::

::: attention Erreur fréquente
Croire que l'angle de $70°$ est un angle à la base.
:::

## Question 5 : Construire $EFG$

::: methode
$[FG]$ et ses deux angles adjacents de $55°$.
:::

::: etape
$[FG]$ de $5$ cm, $55°$ en $F$ et en $G$, du même côté.
:::

[IMAGE_4]

::: resultat
$[FG]$ de $5$ cm et deux angles de $55°$ ; $EF = EG \approx 4{,}4$ cm.
:::

::: attention Erreur fréquente
Tracer un angle de $70°$ en $F$.
:::

## Question 6 : $100°$ et $85°$

::: methode
Deux angles d'un triangle font moins de $180°$ ensemble.
:::

::: etape
$100° + 85° = 185°$.
:::

[IMAGE:tr2978_q6]

::: resultat
Non : $100° + 85° = 185° > 180°$.
:::

::: attention Erreur fréquente
Essayer de construire : les demi-droites ne se coupent jamais.
:::

::: retenir
Avant de construire, on vérifie que les angles connus font moins de $180°$.
:::
"""

ETAPES[2991] = r"""
## Question 1 : Tracer la hauteur issue de $A$

::: methode
Hauteur issue de $A$ : perpendiculaire à $(BC)$ passant par $A$.
:::

::: etape
Équerre le long de $(BC)$, que l'on fait glisser jusqu'à $A$.
:::

::: resultat
Perpendiculaire à $(BC)$ passant par $A$ ; pied $H$ sur $[BC]$.
:::

::: attention Erreur fréquente
Joindre $A$ au milieu de $[BC]$ : c'est une médiane.
:::

## Question 2 : L'aire de $ABC$

::: methode
Base $\times$ hauteur correspondante $\div 2$.
:::

::: etape
$7 \times 4 = 28$, puis $28 \div 2 = 14$.
:::

::: resultat
$\mathcal{A}_{ABC} = 7 \times 4 \div 2 = 14$ cm$^2$.
:::

::: attention Erreur fréquente
Prendre $AC = 5$ cm comme hauteur.
:::

## Question 3 : La longueur $BK$

::: methode
Même aire avec la base $[AC]$ et la hauteur $[BK]$.
:::

::: etape
$5 \times BK \div 2 = 14$, donc $5 \times BK = 28$.
:::

[IMAGE:tr2991_q3]

::: resultat
$5 \times BK = 28$, donc $BK = 5{,}6$ cm.
:::

::: attention Erreur fréquente
Oublier de multiplier l'aire par $2$.
:::

## Question 4 : La troisième hauteur

::: methode
On trace la perpendiculaire à $(AB)$ passant par $C$.
:::

::: etape
Elle passe par le point où se coupent les deux premières.
:::

[IMAGE_3]

::: resultat
Les trois hauteurs sont concourantes (orthocentre).
:::

::: attention Erreur fréquente
Tracer la perpendiculaire au milieu du côté (médiatrice).
:::

## Question 5 : La hauteur dans le triangle obtus

::: methode
On prolonge le côté opposé avant de tracer la perpendiculaire.
:::

::: etape
Avec l'angle obtus en $E$, le pied tombe au-delà de $E$.
:::

[IMAGE_4]

::: resultat
$K$ est sur le prolongement de $[FE]$, à l'extérieur du triangle.
:::

::: attention Erreur fréquente
Chercher le pied à l'intérieur du côté $[EF]$.
:::

## Question 6 : L'aire de $DEF$

::: methode
Base $[EF]$ et hauteur $[DK]$ correspondante.
:::

::: etape
$4 \times 3 = 12$, puis $12 \div 2 = 6$.
:::

::: resultat
$\mathcal{A}_{DEF} = 4 \times 3 \div 2 = 6$ cm$^2$.
:::

::: attention Erreur fréquente
Prendre $FK$ comme base au lieu de $EF$.
:::

::: retenir
Aire d'un triangle : base $\times$ hauteur correspondante $\div 2$.
:::
"""

ETAPES[2987] = r"""
## Question 1 : Le triangle $ABC$

::: methode
Plus grande longueur et somme des deux autres.
:::

::: etape
$5 + 6 = 11$ et $7 < 11$.
:::

::: resultat
$7 < 5 + 6 = 11$ : le triangle existe.
:::

::: attention Erreur fréquente
Construire sans vérifier.
:::

## Question 2 : Le point $O$

::: methode
Un point de la médiatrice d'un segment est à égale distance de ses extrémités.
:::

::: etape
$O$ sur la médiatrice de $[AB]$ et sur celle de $[BC]$.
:::

::: resultat
$O$ sur la médiatrice de $[AB]$ : $OA = OB$ ; sur celle de $[BC]$ : $OB = OC$.
:::

::: attention Erreur fréquente
Mesurer au lieu de justifier.
:::

## Question 3 : Le cercle circonscrit

::: methode
$OA = OB = OC$ : le cercle de centre $O$ passe par les trois sommets.
:::

::: etape
$OA = OC$, donc $O$ est aussi sur la médiatrice de $[AC]$.
:::

[IMAGE_3]

::: resultat
Le cercle passe par $A$, $B$ et $C$ ; la médiatrice de $[AC]$ passe par $O$ ; rayon $\approx 3{,}6$ cm.
:::

::: attention Erreur fréquente
Croire qu'il faut tracer les trois médiatrices pour trouver $O$.
:::

## Question 4 : Le triangle rectangle $RST$

::: methode
Dans un triangle rectangle, le centre du cercle circonscrit est le milieu de l'hypoténuse.
:::

::: etape
L'hypoténuse est $[ST]$, face à l'angle droit.
:::

[IMAGE_4]

::: resultat
Au milieu $O$ de l'hypoténuse $[ST]$.
:::

::: attention Erreur fréquente
Prendre un côté de l'angle droit pour l'hypoténuse.
:::

## Question 5 : Le rayon

::: methode
Rayon : moitié de l'hypoténuse.
:::

::: etape
$ST = 5$ cm ; $5 \div 2 = 2{,}5$.
:::

::: resultat
$ST = 5$ cm ; rayon $2{,}5$ cm.
:::

::: attention Erreur fréquente
Donner le diamètre au lieu du rayon.
:::

## Question 6 : Le triangle isocèle $EFG$

::: methode
Un point à égale distance de $F$ et de $G$ est sur la médiatrice de $[FG]$.
:::

::: etape
$EF = EG$ car $EFG$ est isocèle en $E$.
:::

[IMAGE:tr2987_q6]

::: resultat
$EF = EG$, donc $E$ est sur la médiatrice de $[FG]$.
:::

::: attention Erreur fréquente
Dire « ça se voit » au lieu d'utiliser l'égalité des longueurs.
:::

::: retenir
Médiatrice : ensemble des points à égale distance des deux extrémités.
:::
"""

ETAPES[2982] = r"""
## Question 1 : L'aire du champ

::: methode
Base $[BC]$ et hauteur $[AH]$.
:::

::: etape
$90 \times 40 = 3\,600$, puis $3\,600 \div 2 = 1\,800$.
:::

::: resultat
$1\,800$ m$^2$.
:::

::: attention Erreur fréquente
Oublier de diviser par $2$.
:::

## Question 2 : Le partage par la hauteur

::: methode
Deux triangles de hauteur $[AH]$ : bases $BH = 30$ m et $HC = 60$ m.
:::

::: etape
$30 \times 40 \div 2 = 600$ ; $60 \times 40 \div 2 = 1\,200$.
:::

[IMAGE_2]

::: resultat
$600$ m$^2$ et $1\,200$ m$^2$ : pas équitable.
:::

::: attention Erreur fréquente
Croire que la hauteur partage toujours en deux parts égales.
:::

## Question 3 : Le partage par la médiane

::: methode
Même base ($BM = MC$) et même hauteur $AH$ : même aire.
:::

::: etape
$BM = MC = 90 \div 2 = 45$ ; $45 \times 40 \div 2 = 900$.
:::

[IMAGE_3]

::: resultat
$BM = MC = 45$ m et même hauteur $AH$ : $900$ m$^2$ chacune.
:::

::: attention Erreur fréquente
Prendre $AM$ comme hauteur.
:::

## Question 4 : $[AM]$ est-elle perpendiculaire à $(BC)$ ?

::: methode
La perpendiculaire à $(BC)$ issue de $A$ est $[AH]$ ; on compare $M$ et $H$.
:::

::: etape
$BM = 45$ m et $BH = 30$ m : $45 - 30 = 15$.
:::

::: resultat
Non : $M \neq H$ ($HM = 15$ m).
:::

::: attention Erreur fréquente
Confondre médiane et hauteur.
:::

## Question 5 : Trois parts égales

::: methode
Trois bases égales sur $[BC]$ et même hauteur.
:::

::: etape
$90 \div 3 = 30$ ; $30 \times 40 \div 2 = 600$.
:::

[IMAGE_4]

::: resultat
$BP = PQ = QC = 30$ m ; $600$ m$^2$ chacune.
:::

::: attention Erreur fréquente
Couper l'angle en $A$ en trois angles égaux.
:::

## Question 6 : Les trois médianes

::: methode
On trace les trois médianes.
:::

::: etape
Elles passent par un même point.
:::

[IMAGE_5]

::: resultat
Les trois médianes sont concourantes (centre de gravité).
:::

::: attention Erreur fréquente
Confondre centre de gravité et orthocentre.
:::

::: retenir
Une médiane partage un triangle en deux triangles de même aire.
:::
"""

ETAPES[2994] = r"""
## Question 1 : La hauteur $MK$

::: methode
$AKMD$ a quatre angles droits : c'est un rectangle.
:::

::: etape
Dans un rectangle, les côtés opposés sont égaux : $MK = AD$.
:::

::: resultat
$AKMD$ est un rectangle, donc $MK = AD = 8$ m.
:::

::: attention Erreur fréquente
Prendre $DM = 4$ m comme hauteur.
:::

## Question 2 : L'aire de $ABM$

::: methode
Base $[AB]$, hauteur $[MK]$.
:::

::: etape
$12 \times 8 = 96$, puis $96 \div 2 = 48$.
:::

::: resultat
$\mathcal{A}_{ABM} = 48$ m$^2$.
:::

::: attention Erreur fréquente
Oublier de diviser par $2$.
:::

## Question 3 : Avec le point $M'$

::: methode
Même base $[AB]$, même hauteur $8$ m.
:::

::: etape
$12 \times 8 \div 2 = 48$.
:::

[IMAGE_2]

::: resultat
$48$ m$^2$ : même base $[AB]$ et même hauteur $8$ m.
:::

::: attention Erreur fréquente
Croire que l'aire change quand $M$ glisse sur $[DC]$.
:::

## Question 4 : La fraction du jardin

::: methode
On compare à l'aire du jardin.
:::

::: etape
$12 \times 8 = 96$ et $48 \div 96 = 0{,}5$.
:::

::: resultat
La moitié du jardin ($96$ m$^2$).
:::

::: attention Erreur fréquente
Comparer à un autre triangle.
:::

## Question 5 : Les deux autres triangles

::: methode
$AMD$ : base $DM = 4$, hauteur $8$ ; $BCM$ : base $MC = 8$, hauteur $8$.
:::

::: etape
$4 \times 8 \div 2 = 16$ ; $8 \times 8 \div 2 = 32$.
:::

::: resultat
$16$ m$^2$ et $32$ m$^2$ ; $16 + 32 = 48$.
:::

::: attention Erreur fréquente
Prendre $MC = 4$ m : $MC = 12 - 4 = 8$ m.
:::

## Question 6 : Le point $N$

::: methode
Triangle rectangle en $B$ : base $[AB]$, hauteur $[BN]$.
:::

::: etape
$12 \times BN \div 2 = 18$, donc $12 \times BN = 36$.
:::

[IMAGE_3]

::: resultat
$BN = 3$ m.
:::

::: attention Erreur fréquente
Diviser $18$ par $12$ sans multiplier par $2$.
:::

::: retenir
Même base et même hauteur : même aire.
:::
"""

ETAPES[2998] = r"""
## Question 1 : L'angle $\widehat{ACB}$

::: methode
$B$, $C$, $D$ alignés : $\widehat{ACB}$ et $\widehat{ACD}$ sont supplémentaires.
:::

::: etape
$180° - 124°$.
:::

[IMAGE_2]

::: resultat
$\widehat{ACB} = 56°$.
:::

::: attention Erreur fréquente
Calculer $124° - 90°$.
:::

## Question 2 : L'angle $\widehat{ABC}$

::: methode
Isocèle en $A$ : angles à la base égaux.
:::

::: etape
$\widehat{ABC} = \widehat{ACB}$.
:::

::: resultat
$\widehat{ABC} = 56°$.
:::

::: attention Erreur fréquente
Prendre l'angle en $A$ comme angle à la base.
:::

## Question 3 : L'angle $\widehat{BAC}$

::: methode
Somme des angles : $180°$.
:::

::: etape
$180° - 2 \times 56° = 180° - 112°$.
:::

::: resultat
$\widehat{BAC} = 68°$.
:::

::: attention Erreur fréquente
Retirer un seul angle de $56°$.
:::

## Question 4 : Une propriété de l'angle extérieur

::: methode
On additionne les deux angles du triangle qui ne sont pas en $C$.
:::

::: etape
$68° + 56° = 124°$.
:::

[IMAGE:tr2998_q4]

::: resultat
$68° + 56° = 124° = \widehat{ACD}$.
:::

::: attention Erreur fréquente
Ajouter l'angle en $C$ lui-même.
:::

## Question 5 : Pour un triangle équilatéral

::: methode
Équilatéral : $\widehat{ACB} = 60°$.
:::

::: etape
$180° - 60° = 120°$.
:::

::: resultat
$\widehat{ACD} = 120°$.
:::

::: attention Erreur fréquente
Répondre $60°$ : c'est l'angle intérieur.
:::

## Question 6 : Pour un triangle rectangle en $A$

::: methode
Rectangle isocèle en $A$ : deux angles de $45°$ à la base.
:::

::: etape
$(180° - 90°) \div 2 = 45°$ ; $180° - 45° = 135°$.
:::

[IMAGE:tr2998_q6]

::: resultat
$\widehat{ACD} = 135°$.
:::

::: attention Erreur fréquente
Prendre l'angle droit en $C$.
:::

::: retenir
Deux angles supplémentaires font $180°$ ; c'est le cas de $\widehat{ACB}$ et $\widehat{ACD}$.
:::
"""

ETAPES[2996] = r"""
## Question 1 : Construire le triangle

::: methode
Deux longueurs et l'angle droit compris entre elles.
:::

::: etape
$[AB]$ de $4{,}5$ cm, perpendiculaire en $A$, puis $AC = 6$ cm.
:::

::: resultat
Deux longueurs et l'angle droit compris : $[AB]$, perpendiculaire en $A$, $AC = 6$ cm.
:::

::: attention Erreur fréquente
Placer l'angle droit en $B$.
:::

## Question 2 : Mesures et calcul d'angle

::: methode
On mesure, puis on calcule le dernier angle avec $90°$.
:::

::: etape
$90° - 53° = 37°$.
:::

::: resultat
$BC = 7{,}5$ cm, $\widehat{ABC} \approx 53°$, $\widehat{ACB} \approx 37°$.
:::

::: attention Erreur fréquente
Retirer $53°$ à $180°$ en oubliant l'angle droit.
:::

## Question 3 : Le cercle circonscrit

::: methode
Triangle rectangle : centre au milieu de l'hypoténuse $[BC]$.
:::

::: etape
Rayon : $7{,}5 \div 2 = 3{,}75$.
:::

[IMAGE_2]

::: resultat
Le cercle de centre $O$ (milieu de $[BC]$) passe par $A$, $B$ et $C$ ; rayon $3{,}75$ cm.
:::

::: attention Erreur fréquente
Prendre le rayon égal à $BC$.
:::

## Question 4 : L'aire de $ABC$

::: methode
Les deux côtés de l'angle droit sont base et hauteur.
:::

::: etape
$4{,}5 \times 6 = 27$, puis $27 \div 2 = 13{,}5$.
:::

::: resultat
$\mathcal{A}_{ABC} = 13{,}5$ cm$^2$.
:::

::: attention Erreur fréquente
Utiliser l'hypoténuse comme base avec $AB$ comme hauteur.
:::

## Question 5 : La hauteur $AH$

::: methode
Même aire avec la base $[BC]$.
:::

::: etape
$7{,}5 \times AH \div 2 = 13{,}5$, donc $7{,}5 \times AH = 27$.
:::

[IMAGE_3]

::: resultat
$AH = 3{,}6$ cm.
:::

::: attention Erreur fréquente
Oublier de multiplier l'aire par $2$.
:::

## Question 6 : Les triangles $ABO$ et $AOC$

::: methode
$[AO]$ est une médiane : elle partage l'aire en deux.
:::

::: etape
$13{,}5 \div 2 = 6{,}75$.
:::

[IMAGE:tr2996_q6]

::: resultat
$6{,}75$ cm$^2$ chacun (médiane $[AO]$).
:::

::: attention Erreur fréquente
Croire que $[AO]$ est une hauteur.
:::

::: retenir
Triangle rectangle : centre du cercle circonscrit au milieu de l'hypoténuse.
:::
"""

ALT = {
    "tr2980_q1": "Tableau des quatre triplets : a) oui, b) non, c) aplati, d) oui.",
    "tr2980_q5": "Droite graduée : le troisième côté doit être entre 4 et 10 cm ; 9 convient, 4 donne un triangle aplati, 11 non.",
    "tr2984_q5": "Triangle équilatéral : trois angles de 60°.",
    "tr2984_q6": "Cartes : 90° + 90° = 180°, 100° + 85° = 185°, 3 × 50° = 150° : aucun triangle.",
    "tr2981_q6": "À gauche, l'angle de 50° en D (juste) ; à droite, en E (erreur de Lina).",
    "tr2978_q6": "Segment de 4 cm et demi-droites à 100° et 85° qui s'écartent sans se couper.",
    "tr2991_q3": "Triangle ABC avec les hauteurs AH = 4 cm et BK = 5,6 cm ; aire 14 cm².",
    "tr2987_q6": "Triangle EFG isocèle en E et médiatrice de [FG] passant par E.",
    "tr2998_q4": "Triangle ABC : 68° en A, 56° en B et angle extérieur de 124° en C.",
    "tr2998_q6": "Cartes : équilatéral, ACD = 120° ; rectangle en A, ACD = 135°.",
    "tr2996_q6": "Triangle ABC rectangle en A et médiane [AO] : deux triangles de 6,75 cm².",
    "cours_particuliers": "Quatre triangles particuliers codés : isocèle, équilatéral, rectangle, rectangle isocèle.",
}
