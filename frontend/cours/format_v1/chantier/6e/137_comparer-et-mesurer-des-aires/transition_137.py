# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 137 (6e, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 6e avait déjà 10 exercices : aucun retrait.
# verif_137_origine : relations recalculées (≥ 150), conversions écrites « $a\ \text{u}^2 = b\ \text{v}^2$ » (≥ 30),
# morceaux de réponse mot pour mot (contient), « ::: attention Erreur fréquente », pas de « $52$ », « $0{,}8$ »,
# « $3{,}7$ », « disque », « triangle rectangle », « 10\,000 » dans les exercices.
SAUVEGARDE = "avant_transition_20261130"

ETAPES = {}

ETAPES[3398] = r"""
## Question 1 : Le rectangle $A$ et la figure $B$

::: methode
Des morceaux recollés sans trou ni chevauchement gardent la même aire.
:::

::: etape
Le triangle découpé à gauche de $A$ est recollé à droite : on obtient $B$.
:::

[IMAGE_2]

::: resultat
$A$ et $B$ ont la **même aire**.
:::

::: attention Erreur fréquente
Croire que changer la forme change l'aire.
:::

## Question 2 : Les figures $C$ et $D$

::: methode
Superposition : la figure qui tient dans l'autre a la plus petite aire.
:::

::: etape
Le calque de $C$ tient dans $D$ et une partie de $D$ reste visible.
:::

::: resultat
L'aire de $C$ est **plus petite** que celle de $D$.
:::

::: attention Erreur fréquente
Comparer seulement les longueurs des côtés.
:::

## Question 3 : Le carré $E$ et le triangle $F$

::: methode
Découpage et recollement.
:::

::: etape
Les deux triangles du carré $E$ forment $F$, sans trou ni chevauchement.
:::

::: resultat
$E$ et $F$ ont la même aire.
:::

::: attention Erreur fréquente
Croire que $F$, plus large, a une plus grande aire.
:::

## Question 4 : L'affirmation de Noé

::: methode
Comparer les aires, pas les longueurs.
:::

::: etape
$B$ est faite des mêmes morceaux que $A$ : $8$ carreaux chacune.
:::

[IMAGE:tr3398_q4_corrige]

::: resultat
Noé a **tort** : $B$ est plus longue, mais elle a la même aire que $A$.
:::

::: attention Erreur fréquente
Confondre « plus long » et « plus grand ».
:::

::: retenir
Même aire ne veut pas dire même forme.
:::
"""

ETAPES[3399] = r"""
## Question 1 : La figure $A$

::: methode
Compter les carreaux entiers, rangée par rangée.
:::

::: etape
$4 + 2 + 1 = 7$ carreaux.
:::

[IMAGE_2]

::: resultat
L'aire de $A$ est $7$ cm².
:::

::: attention Erreur fréquente
Compter les côtés du contour au lieu des carreaux.
:::

## Question 2 : La figure $B$

::: methode
Deux demi-carreaux font un carreau.
:::

::: etape
$4$ carreaux entiers et $2$ demi-carreaux : $2 \div 2 = 1$ ; $4 + 1 = 5$, soit $4 + 2 \times \dfrac{1}{2} = 5$.
:::

::: resultat
L'aire de $B$ est $5$ cm².
:::

::: attention Erreur fréquente
Compter un demi-carreau comme un carreau entier.
:::

## Question 3 : La figure $C$

::: methode
Même méthode : entiers, puis demi-carreaux deux par deux.
:::

::: etape
$4$ carreaux entiers et $4$ demi-carreaux : $4 \div 2 = 2$ ; $4 + 2 = 6$, soit $4 + 4 \times \dfrac{1}{2} = 6$.
:::

::: resultat
L'aire de $C$ est $6$ cm².
:::

::: attention Erreur fréquente
Oublier un demi-carreau sur un bord.
:::

## Question 4 : Le rectangle $D$

::: methode
Rectangle : nombre de rangées fois nombre de carreaux par rangée.
:::

::: etape
$3$ rangées de $2$ carreaux : $3 \times 2 = 6$ ; contrôle : $2 + 2 + 2 = 6$.
:::

::: resultat
L'aire de $D$ est $6$ cm².
:::

::: attention Erreur fréquente
Compter le contour ($10$ côtés de carreaux) au lieu de la surface.
:::

## Question 5 : Ranger les figures

::: methode
Ranger les quatre aires.
:::

::: etape
$5 \lt 6 = 6 \lt 7$.
:::

[IMAGE:tr3399_q5_corrige]

::: resultat
$B < C = D < A$ ; $C$ et $D$ ont la même aire, $6$ cm².
:::

::: attention Erreur fréquente
Croire que deux figures de formes différentes ont forcément des aires différentes.
:::

::: retenir
Sur un quadrillage : carreaux entiers, puis demi-carreaux deux par deux.
:::
"""

ETAPES[3402] = r"""
## Question 1 : Avec le carreau $u$

::: methode
Compter les carreaux, rangée par rangée.
:::

::: etape
$4 + 4 + 2 + 2 = 12$.
:::

[IMAGE_2]

::: resultat
L'aire de $S$ est $12\,u$.
:::

::: attention Erreur fréquente
Oublier une rangée.
:::

## Question 2 : Avec le domino $v$ et le grand carré $w$

::: methode
Un domino vaut $2$ carreaux, un grand carré $4$ carreaux.
:::

::: etape
$12 \div 2 = 6$ ; $12 \div 4 = 3$ ; contrôle : $6 \times 2 = 12$ et $3 \times 4 = 12$.
:::

::: resultat
$6\,v$ et $3\,w$.
:::

::: attention Erreur fréquente
Multiplier au lieu de diviser.
:::

## Question 3 : Avec le demi-carreau $t$

::: methode
Un carreau contient $2$ demi-carreaux.
:::

::: etape
$12 \times 2 = 24$ ; contrôle : $24 \div 2 = 12$.
:::

::: resultat
$24\,t$.
:::

::: attention Erreur fréquente
Diviser par $2$ au lieu de multiplier.
:::

## Question 4 : La règle

::: methode
Comparer la taille des unités et les nombres trouvés.
:::

::: etape
$t$ : $24$ ; $u$ : $12$ ; $v$ : $6$ ; $w$ : $3$ ; et $24 \gt 12 \gt 6 \gt 3$.
:::

[IMAGE:tr3402_q4_corrige]

::: resultat
Plus l'unité d'aire est grande, plus le nombre trouvé est petit.
:::

::: attention Erreur fréquente
Comparer des nombres sans regarder leur unité.
:::

## Question 5 : De dominos en carreaux

::: methode
Un domino, c'est $2$ carreaux.
:::

::: etape
$9 \times 2 = 18$.
:::

[IMAGE:tr3402_q5_corrige]

::: resultat
$9 \times 2 = 18\,u$.
:::

::: attention Erreur fréquente
Répondre $9$ en oubliant de changer d'unité.
:::

::: retenir
Une aire s'écrit toujours avec son unité.
:::
"""

ETAPES[3401] = r"""
## Question 1 : Choisir l'unité

::: methode
Comparer avec des aires de référence.
:::

::: etape
Un timbre : quelques cm² ; une tablette : quelques dm² ; un terrain : des milliers de m² ; une ville : des km² ; une épingle : quelques mm².
:::

[IMAGE:tr3401_q1_corrige]

::: resultat
a) $6$ cm² ; b) $4$ dm² ; c) $7\,000$ m² ; d) $105$ km² ; e) $2$ mm².
:::

::: attention Erreur fréquente
Choisir le m² pour tout.
:::

## Question 2 : Combien de dm² dans $1$ m² ?

::: methode
$1$ m vaut $10$ dm : le carré contient $10$ rangées de $10$ carrés de $1$ dm².
:::

::: etape
$10 \times 10 = 100$.
:::

[IMAGE_2]

::: resultat
$1\ \text{m}^2 = 100\ \text{dm}^2$.
:::

::: attention Erreur fréquente
Répondre $10$ : ce n'est qu'une seule rangée.
:::

## Question 3 : Conversions

::: methode
Vers une unité plus petite : $\times 100$ ; vers une unité plus grande : $\div 100$.
:::

::: etape
$4 \times 100 = 400$ ; $2{,}6 \times 100 = 260$ ; $0{,}45 \times 100 = 45$ ; $850 \div 100 = 8{,}5$ ; $37 \div 100 = 0{,}37$ ; $7 \div 100 = 0{,}07$. Donc a) $4\ \text{dm}^2 = 400\ \text{cm}^2$ ; b) $2{,}6\ \text{m}^2 = 260\ \text{dm}^2$ ; c) $0{,}45\ \text{dm}^2 = 45\ \text{cm}^2$ ; d) $850\ \text{cm}^2 = 8{,}5\ \text{dm}^2$ ; e) $37\ \text{dm}^2 = 0{,}37\ \text{m}^2$ ; f) $7\ \text{cm}^2 = 0{,}07\ \text{dm}^2$.
:::

[IMAGE:tr3401_q3_corrige]

::: resultat
a) $400$ cm² ; b) $260$ dm² ; c) $45$ cm² ; d) $8{,}5$ dm² ; e) $0{,}37$ m² ; f) $0{,}07$ dm².
:::

::: attention Erreur fréquente
Multiplier par $10$ au lieu de $100$.
:::

## Question 4 : L'erreur de Yanis

::: methode
Entre dm² et cm², le facteur est $100$.
:::

::: etape
$5 \times 100 = 500$, donc $5\ \text{dm}^2 = 500\ \text{cm}^2$.
:::

[IMAGE:tr3401_q4_corrige]

::: resultat
Yanis a multiplié par $10$ ; la bonne réponse est $500$ cm².
:::

::: attention Erreur fréquente
Prendre le facteur des longueurs ($10$) pour les aires ($100$).
:::

## Question 5 : Ranger des aires

::: methode
Tout écrire dans la même unité, puis comparer.
:::

::: etape
$305\ \text{dm}^2 = 3{,}05\ \text{m}^2$ ; $2{,}8 \lt 2{,}95 \lt 3{,}05$.
:::

[IMAGE:tr3401_q5_corrige]

::: resultat
$2{,}8$ m², puis $2{,}95$ m², puis $305$ dm².
:::

::: attention Erreur fréquente
Comparer $305$ et $2{,}95$ sans convertir.
:::

::: retenir
Entre deux unités d'aire voisines, le facteur est $100$.
:::
"""

ETAPES[3404] = r"""
## Question 1 : Les formules

::: methode
Aire du rectangle : longueur fois largeur ; carré : côté fois côté.
:::

::: etape
Rectangle de longueur $L$ et de largeur $\ell$ ; carré de côté $c$.
:::

::: resultat
Rectangle : $\mathcal{A} = L \times \ell$ ; carré : $\mathcal{A} = c \times c$.
:::

::: attention Erreur fréquente
Écrire la formule du périmètre, $2 \times (L + \ell)$.
:::

## Question 2 : Le rectangle $A$ et le carré $B$

::: methode
Remplacer les lettres par les longueurs.
:::

::: etape
$7 \times 4 = 28$ ; $6 \times 6 = 36$.
:::

[IMAGE_2]

::: resultat
$A$ : $28$ cm² ; $B$ : $36$ cm².
:::

::: attention Erreur fréquente
Calculer $6 \times 4$ pour le carré : ses quatre côtés mesurent $6$ cm.
:::

## Question 3 : Le tapis $C$

::: methode
Les deux longueurs sont en mètres : l'aire est en m².
:::

::: etape
$3{,}5 \times 2{,}4 = 8{,}4$ ; contrôle : $8{,}4 \div 3{,}5 = 2{,}4$.
:::

[IMAGE:tr3404_q3_corrige]

::: resultat
L'aire du tapis est $8{,}4$ m².
:::

::: attention Erreur fréquente
Oublier les virgules et trouver $840$.
:::

## Question 4 : L'étagère $D$

::: methode
Même unité d'abord : on convertit en dm.
:::

::: etape
$1{,}5\ \text{m} = 15\ \text{dm}$ ; $60\ \text{cm} = 6\ \text{dm}$ ; $15 \times 6 = 90$ ; $90\ \text{dm}^2 = 0{,}9\ \text{m}^2$.
:::

::: resultat
Emma a multiplié des mètres par des centimètres. L'aire est $90$ dm², soit $0{,}9$ m².
:::

::: attention Erreur fréquente
Multiplier deux longueurs écrites dans des unités différentes.
:::

## Question 5 : Retrouver la largeur

::: methode
Chercher le nombre qui, multiplié par $9$, donne $45$.
:::

::: etape
$9 \times 5 = 45$ ; contrôle : $45 \div 9 = 5$.
:::

[IMAGE:tr3404_q5_corrige]

::: resultat
La largeur mesure $5$ cm.
:::

::: attention Erreur fréquente
Calculer $45 - 9$.
:::

## Question 6 : Retrouver le côté du carré

::: methode
Chercher le nombre qui, multiplié par lui-même, donne $49$.
:::

::: etape
$7 \times 7 = 49$ ; contrôle : $49 \div 7 = 7$.
:::

[IMAGE:tr3404_q6_corrige]

::: resultat
Le côté mesure $7$ cm.
:::

::: attention Erreur fréquente
Diviser $49$ par $4$ comme pour un périmètre.
:::

::: retenir
Aire : les deux longueurs dans la même unité.
:::
"""

ETAPES[3406] = r"""
## Question 1 : Les longueurs manquantes

::: methode
Une longueur manquante s'obtient par différence.
:::

::: etape
$11 - 5 = 6$ ; $7 - 3 = 4$.
:::

[IMAGE:tr3406_q1_corrige]

::: resultat
Les longueurs manquantes mesurent $6$ m et $4$ m.
:::

::: attention Erreur fréquente
Additionner au lieu de soustraire.
:::

## Question 2 : En découpant

::: methode
Découper en deux rectangles qui ne se chevauchent pas, puis additionner.
:::

::: etape
$11 \times 3 = 33$ ; $5 \times 4 = 20$ ; $33 + 20 = 53$ ; contrôle : $53 - 33 = 20$.
:::

[IMAGE_2]

::: resultat
L'aire de la terrasse est $53$ m².
:::

::: attention Erreur fréquente
Compter deux fois la partie commune aux deux rectangles.
:::

## Question 3 : En complétant

::: methode
Compléter en un grand rectangle, puis soustraire le coin ajouté.
:::

::: etape
$11 \times 7 = 77$ ; $6 \times 4 = 24$ ; $77 - 24 = 53$.
:::

::: resultat
On retrouve $53$ m² : les deux méthodes concordent.
:::

::: attention Erreur fréquente
Oublier de soustraire le coin ajouté.
:::

## Question 4 : Le cadre photo

::: methode
Grand rectangle moins la photo.
:::

::: etape
$30 \times 24 = 720$ ; $22 \times 16 = 352$ ; $720 - 352 = 368$.
:::

[IMAGE_3]

::: resultat
L'aire du cadre est $368$ cm².
:::

::: attention Erreur fréquente
Calculer seulement le contour du cadre.
:::

::: retenir
Découper et additionner, ou compléter et soustraire.
:::
"""

ETAPES[3411] = r"""
## Question 1 : Le tableau

::: methode
Aire : compter les carreaux ; périmètre : compter les côtés de carreaux sur le contour.
:::

::: etape
$E$ : $4 \times 3 = 12$ carreaux, contour $2 \times (4 + 3) = 14$ ; $H$ : $8 \times 1 = 8$ carreaux, contour $2 \times (8 + 1) = 18$ ; pour $F$ et $G$, on compte.
:::

[IMAGE_2]

::: resultat
| Figure | $E$ | $F$ | $G$ | $H$ |
|---|---|---|---|---|
| Aire (en cm²) | $12$ | $12$ | $10$ | $8$ |
| Périmètre (en cm) | $14$ | $16$ | $14$ | $18$ |
:::

::: attention Erreur fréquente
Compter les carreaux du bord au lieu des côtés pour le périmètre.
:::

## Question 2 : Même aire

::: methode
Comparer la ligne des aires, puis celle des périmètres.
:::

::: etape
$E$ et $F$ : $12$ cm² chacune ; périmètres : $14 \neq 16$.
:::

[IMAGE:tr3411_q2_corrige]

::: resultat
$E$ et $F$ ont la même aire, mais pas le même périmètre.
:::

::: attention Erreur fréquente
Croire que même aire veut dire même périmètre.
:::

## Question 3 : Même périmètre

::: methode
Comparer la ligne des périmètres, puis celle des aires.
:::

::: etape
$E$ et $G$ : $14$ cm chacune ; aires : $12 \neq 10$.
:::

[IMAGE:tr3411_q3_corrige]

::: resultat
$E$ et $G$ ont le même périmètre, mais pas la même aire.
:::

::: attention Erreur fréquente
Croire que même périmètre veut dire même aire.
:::

## Question 4 : L'affirmation de Clara

::: methode
Un seul contre-exemple suffit.
:::

::: etape
$E$ et $H$ : aires $12 \gt 8$, mais périmètres $14 \lt 18$.
:::

::: resultat
Clara a tort : $E$ a une plus grande aire que $H$, mais un plus petit périmètre.
:::

::: attention Erreur fréquente
Croire que l'aire et le périmètre varient toujours ensemble.
:::

::: retenir
L'aire et le périmètre sont deux grandeurs différentes.
:::
"""

ETAPES[3417] = r"""
## Question 1 : L'aire du sol

::: methode
Aire du rectangle, puis conversion : $\times 100$ vers les dm².
:::

::: etape
$4 \times 3{,}5 = 14$ ; $14\ \text{m}^2 = 1\,400\ \text{dm}^2$.
:::

::: resultat
L'aire du sol est $14$ m², soit $1\,400$ dm².
:::

::: attention Erreur fréquente
Multiplier par $10$ pour convertir.
:::

## Question 2 : L'aire d'un carreau

::: methode
Convertir le côté en dm, puis calculer.
:::

::: etape
$50\ \text{cm} = 5\ \text{dm}$ ; $5 \times 5 = 25$.
:::

[IMAGE:tr3417_q2_corrige]

::: resultat
Un carreau a une aire de $25$ dm².
:::

::: attention Erreur fréquente
Garder $50$ cm et mélanger les unités.
:::

## Question 3 : Le nombre de carreaux

::: methode
Aire du sol divisée par l'aire d'un carreau, dans la même unité.
:::

::: etape
$1\,400 \div 25 = 56$ ; contrôle : $56 \times 25 = 1\,400$.
:::

::: resultat
Il faut $56$ carreaux.
:::

::: attention Erreur fréquente
Diviser $14$ par $25$ sans convertir.
:::

## Question 4 : Vérifier en comptant

::: methode
Compter les carreaux le long de chaque mur.
:::

::: etape
$4\ \text{m} = 40\ \text{dm}$ et $40 \div 5 = 8$ ; $3{,}5\ \text{m} = 35\ \text{dm}$ et $35 \div 5 = 7$ ; $8 \times 7 = 56$.
:::

[IMAGE_2]

::: resultat
$7$ rangées de $8$ carreaux : $56$ carreaux, comme à la question 3.
:::

::: attention Erreur fréquente
Arrondir $3{,}5$ m à $3$ m et oublier une rangée.
:::

## Question 5 : Les boîtes

::: methode
Le premier nombre de boîtes suffisant, puis le prix.
:::

::: etape
$5 \times 10 = 50$ et $50 \lt 56$ ; $6 \times 10 = 60$ ; $60 - 56 = 4$ ; $6 \times 18{,}90 = 113{,}40$.
:::

[IMAGE:tr3417_q5_corrige]

::: resultat
$6$ boîtes ; il restera $4$ carreaux ; le prix est $113{,}40$ €.
:::

::: attention Erreur fréquente
Acheter $5$ boîtes : il manquerait $6$ carreaux.
:::

::: retenir
Avant de diviser deux aires, on les écrit dans la même unité.
:::
"""

ETAPES[3403] = r"""
## Question 1 : Le mur entier

::: methode
Aire du rectangle : longueur fois hauteur.
:::

::: etape
$5 \times 2{,}6 = 13$ ; contrôle : $13 \div 5 = 2{,}6$.
:::

::: resultat
L'aire du mur est $13$ m².
:::

::: attention Erreur fréquente
Calculer le périmètre du mur au lieu de son aire.
:::

## Question 2 : La porte et la fenêtre

::: methode
Même unité : $90\ \text{cm} = 0{,}9\ \text{m}$.
:::

::: etape
$0{,}9 \times 2{,}1 = 1{,}89$ ; $1{,}2 \times 1 = 1{,}2$.
:::

[IMAGE:tr3403_q2_corrige]

::: resultat
Porte : $1{,}89$ m² ; fenêtre : $1{,}2$ m².
:::

::: attention Erreur fréquente
Multiplier $90$ par $2{,}10$ sans convertir.
:::

## Question 3 : La surface à peindre

::: methode
Mur moins la porte et la fenêtre.
:::

::: etape
$13 - 1{,}89 - 1{,}2 = 9{,}91$ ; contrôle : $9{,}91 + 1{,}89 + 1{,}2 = 13$.
:::

[IMAGE_2]

::: resultat
La surface à peindre est $9{,}91$ m².
:::

::: attention Erreur fréquente
Oublier de retirer la fenêtre.
:::

## Question 4 : Le nombre de pots

::: methode
Deux couches : deux fois la surface ; puis le premier nombre de pots suffisant.
:::

::: etape
$2 \times 9{,}91 = 19{,}82$ ; $3 \times 5 = 15$ ; $4 \times 5 = 20$ ; $15 \lt 19{,}82 \lt 20$.
:::

[IMAGE:tr3403_q4_corrige]

::: resultat
Sacha doit acheter $4$ pots.
:::

::: attention Erreur fréquente
Oublier la deuxième couche.
:::

## Question 5 : Le prix

::: methode
Nombre de pots fois prix d'un pot.
:::

::: etape
$4 \times 23{,}50 = 94$ ; contrôle : $94 \div 4 = 23{,}5$.
:::

::: resultat
La peinture coûte $94$ €.
:::

::: attention Erreur fréquente
Payer des morceaux de pot : on achète des pots entiers.
:::

::: retenir
Surface à peindre : on retire ce qu'on ne peint pas.
:::
"""

ETAPES[3400] = r"""
## Question 1 : Le jardin

::: methode
Aire du rectangle : longueur fois largeur.
:::

::: etape
$12 \times 8 = 96$ ; contrôle : $96 \div 12 = 8$.
:::

[IMAGE_2]

::: resultat
L'aire du jardin est $96$ m².
:::

::: attention Erreur fréquente
Calculer le périmètre ($40$ m).
:::

## Question 2 : Le massif de fleurs

::: methode
Carreaux entiers, puis demi-carreaux deux par deux.
:::

::: etape
$6$ carreaux entiers et $4$ demi-carreaux : $4 \div 2 = 2$ ; $6 + 2 = 8$.
:::

::: resultat
Le massif mesure $8$ m².
:::

::: attention Erreur fréquente
Compter un demi-carreau comme un carreau entier.
:::

## Question 3 : Le potager

::: methode
Le potager est un rectangle de $5$ m sur $3$ m.
:::

::: etape
$5 \times 3 = 15$.
:::

::: resultat
Le potager mesure $15$ m².
:::

::: attention Erreur fréquente
Additionner $5$ et $3$.
:::

## Question 4 : La pelouse

::: methode
Jardin moins le massif et le potager.
:::

::: etape
$96 - 8 - 15 = 73$ ; contrôle : $73 + 8 + 15 = 96$.
:::

::: resultat
La pelouse mesure $73$ m².
:::

::: attention Erreur fréquente
Oublier de retirer le massif.
:::

## Question 5 : Les sachets de graines

::: methode
Le premier nombre de sachets suffisant.
:::

::: etape
$3 \times 20 = 60$ ; $4 \times 20 = 80$ ; $60 \lt 73 \lt 80$.
:::

[IMAGE:tr3400_q5_corrige]

::: resultat
Il faut $4$ sachets.
:::

::: attention Erreur fréquente
Prendre $3$ sachets : $13$ m² ne seraient pas semés.
:::

## Question 6 : Les salades

::: methode
Convertir l'aire du potager en dm², puis diviser par l'aire d'une salade.
:::

::: etape
$15\ \text{m}^2 = 1\,500\ \text{dm}^2$ ; $1\,500 \div 25 = 60$.
:::

[IMAGE:tr3400_q6_corrige]

::: resultat
On peut planter $60$ salades.
:::

::: attention Erreur fréquente
Diviser $15$ par $25$ sans convertir.
:::

## Question 7 : Le nouveau potager

::: methode
Comparer les aires, puis les périmètres.
:::

::: etape
$7{,}5 \times 2 = 15$ ; $2 \times (7{,}5 + 2) = 19$ ; $2 \times (5 + 3) = 16$.
:::

[IMAGE_3]

::: resultat
Même aire ($15$ m²), mais il faut $19$ m de bordure au lieu de $16$ m.
:::

::: attention Erreur fréquente
Croire que même aire veut dire même longueur de bordure.
:::

::: retenir
Aire et périmètre : deux calculs différents.
:::
"""

ALT = {
    "cours_reperes_aires": "Repères : mm², la tête d'une punaise ; cm², un ticket de métro (environ 20 cm²) ; dm², une feuille A4 (environ 6 dm²) ; m², une chambre ; km², une ville.",
    "cours_conversion": "De m² à dm², puis à cm² : on multiplie par 100 ; dans l'autre sens, on divise par 100.",
    "cours_etagere": "Étagère de 20 dm sur 4 dm quadrillée en dm² : 20 × 4 = 80 dm², soit 0,8 m².",
    "cours_largeur": "Rectangle de 8 m de long et 32 m² : 4 rangées de 8 m², la largeur est 4 m.",
    "tr3398_q4_corrige": "Sur quadrillage : A, rectangle de 8 carreaux, et B, plus longue, faite des mêmes morceaux : 8 carreaux aussi.",
    "tr3399_q5_corrige": "Barres des aires : B 5 cm², C 6 cm², D 6 cm², A 7 cm² ; B < C = D < A.",
    "tr3402_q4_corrige": "Les quatre unités, de la plus petite à la plus grande : t (24), u (12), v (6), w (3).",
    "tr3402_q5_corrige": "Neuf dominos de 2 carreaux : 9 × 2 = 18 carreaux u.",
    "tr3401_q1_corrige": "Unités adaptées : timbre en cm², tablette en dm², terrain de football en m², Paris en km², tête d'épingle en mm².",
    "tr3401_q3_corrige": "4 dm² multipliés par 100 donnent 400 cm² ; 850 cm² divisés par 100 donnent 8,5 dm².",
    "tr3401_q4_corrige": "Carré de 1 dm² quadrillé en 100 cm² ; une rangée ne fait que 10 cm² : 5 dm² = 500 cm², pas 50 cm².",
    "tr3401_q5_corrige": "Droite graduée de 2,7 à 3,1 m² : 2,8 m², puis 2,95 m², puis 305 dm² = 3,05 m².",
    "tr3404_q3_corrige": "Tapis de 3,5 m sur 2,4 m : 3,5 × 2,4 = 8,4 m².",
    "tr3404_q5_corrige": "Rectangle quadrillé de 9 cm sur 5 cm : 5 rangées de 9 cm², soit 45 cm².",
    "tr3404_q6_corrige": "Carré quadrillé de 7 cm de côté : 7 × 7 = 49 cm².",
    "tr3406_q1_corrige": "Terrasse en L : les côtés manquants, en vert, mesurent 11 − 5 = 6 m et 7 − 3 = 4 m.",
    "tr3411_q2_corrige": "Barres des aires : E 12, F 12, G 10, H 8 cm² ; E et F ont la même aire mais des périmètres différents.",
    "tr3411_q3_corrige": "Barres des périmètres : E 14, F 16, G 14, H 18 cm ; E et G ont le même périmètre mais des aires différentes.",
    "tr3417_q2_corrige": "Carreau de 50 cm = 5 dm de côté, quadrillé en dm² : 5 × 5 = 25 dm².",
    "tr3417_q5_corrige": "Six boîtes de 10 carreaux : 56 posés, 4 restent ; 6 × 18,90 = 113,40 €.",
    "tr3403_q2_corrige": "Porte de 0,9 m sur 2,1 m (1,89 m²) et fenêtre de 1,2 m sur 1 m (1,2 m²).",
    "tr3403_q4_corrige": "Quatre pots de 5 m² (20 m²) pour 19,82 m² à peindre ; 3 pots ne suffisent pas.",
    "tr3400_q5_corrige": "Quatre sachets de 20 m² (80 m²) pour 73 m² de pelouse ; 3 sachets ne suffisent pas.",
    "tr3400_q6_corrige": "Potager de 50 dm sur 30 dm partagé en carrés de 5 dm : 10 × 6 = 60 salades.",
}
