# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 129 (6e, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 6e avait déjà 10 exercices : aucun retrait.
# Corrigés réécrits courts (ETAPES) ; images d'énoncé ajoutées (ENONCE). verif_129_origine exige les nombres en
# lettres (LETTRES) quelque part dans les textes et l'espace insécable entre « $ » et une unité : posée à la fin.
import re as _re

SAUVEGARDE = "avant_transition_20261130"

ENONCE = {3169: "tr3169_enonce", 3171: "tr3171_enonce", 3172: "tr3172_enonce", 3173: "tr3173_enonce",
          3174: "tr3174_enonce"}

ETAPES = {}

ETAPES[3167] = r"""
## Question 1 : Placer $N$ dans le tableau

::: methode
Classes de trois chiffres, en partant de la droite.
:::

::: etape
$6 \mid 052 \mid 708 \mid 300$.
:::

[IMAGE_2]

::: resultat
$6 \mid 052 \mid 708 \mid 300$ : milliards $6$, millions $052$, mille $708$, unités $300$.
:::

::: attention Erreur fréquente
Grouper les chiffres en partant de la gauche.
:::

## Question 2 : Écrire $N$ en lettres

::: methode
On lit chaque classe, suivie de son nom (sauf les unités).
:::

::: etape
« six milliards », « cinquante-deux millions », « sept-cent-huit-mille », « trois-cents ».
:::

[IMAGE:tr3167_q2]

::: resultat
Six milliards cinquante-deux millions sept-cent-huit-mille-trois-cents.
:::

::: attention Erreur fréquente
Lire « zéro cinquante-deux » : un zéro en tête de classe ne se lit pas.
:::

## Question 3 : Écrire en chiffres

::: methode
Trois chiffres par classe ; une classe absente s'écrit $000$.
:::

::: etape
a) $40 \mid 605$ ; b) $3 \mid 200 \mid 000$ ; c) $9 \mid 018 \mid 000 \mid 700$.
:::

[IMAGE:tr3167_q3]

::: resultat
a) $40\,605$ ; b) $3\,200\,000$ ; c) $9\,018\,000\,700$.
:::

::: attention Erreur fréquente
Écrire $9\,18\,700$ en oubliant les zéros des classes.
:::

## Question 4 : Écrire en lettres

::: methode
« vingt » et « cent » prennent un « s » s'ils sont multipliés et terminent le nombre, ou devant « millions ».
:::

::: etape
$70 \mid 080$ ; $200 \mid 000 \mid 000$.
:::

[IMAGE:tr3167_q4]

::: resultat
a) soixante-dix-mille-quatre-vingts ; b) deux-cents millions.
:::

::: attention Erreur fréquente
Écrire « deux-cent millions » sans « s ».
:::

::: retenir
Un grand nombre se lit classe par classe, de gauche à droite.
:::
"""

ETAPES[3170] = r"""
## Question 1 : Les parts de l'unité

::: methode
Unité partagée en $10$ : dixièmes ; en $100$ : centièmes.
:::

::: etape
Une colonne contient $10$ petits carrés.
:::

[IMAGE:tr3170_q1]

::: resultat
Une part de la bande : $\frac{1}{10}$ ; un petit carré : $\frac{1}{100}$ ; une colonne : $\frac{1}{10} = \frac{10}{100}$.
:::

::: attention Erreur fréquente
Croire qu'une colonne vaut un centième.
:::

## Question 2 : Figures A, B et D

::: methode
On compte les parts coloriées, puis on écrit la fraction et le nombre à virgule.
:::

::: etape
A : $7$ parts sur $10$ ; B : $36$ carrés sur $100$ ; D : $4$ carrés sur $100$.
:::

[IMAGE_2]

::: resultat
A : $\frac{7}{10} = 0{,}7$ ; B : $\frac{36}{100} = 0{,}36$ ; D : $\frac{4}{100} = 0{,}04$.
:::

::: attention Erreur fréquente
Écrire $0{,}4$ pour D : quatre centièmes s'écrivent $0{,}04$.
:::

## Question 3 : Dixièmes et centièmes de la figure B

::: methode
Une colonne entière vaut un dixième ; un carré isolé, un centième.
:::

::: etape
$3$ colonnes et $6$ carrés : $30 + 6 = 36$ carrés.
:::

::: resultat
$3$ colonnes et $6$ petits carrés : $0{,}36 = 3$ dixièmes $+ 6$ centièmes.
:::

::: attention Erreur fréquente
Répondre $36$ dixièmes.
:::

## Question 4 : La figure C

::: methode
Un carré entier vaut $1$ ; on ajoute la partie du second carré.
:::

::: etape
$1$ carré plein et $45$ petits carrés.
:::

[IMAGE:tr3170_q4]

::: resultat
$1 + \frac{45}{100} = \frac{145}{100} = 1{,}45$.
:::

::: attention Erreur fréquente
Oublier le carré plein et écrire $0{,}45$.
:::

## Question 5 : Représenter $0{,}6$ et $0{,}06$

::: methode
$0{,}6 = \frac{60}{100}$ et $0{,}06 = \frac{6}{100}$.
:::

::: etape
$6$ colonnes pour $0{,}6$ ; $6$ carrés pour $0{,}06$.
:::

[IMAGE_3]

::: resultat
$60$ petits carrés pour $0{,}6$ ; $6$ pour $0{,}06$.
:::

::: attention Erreur fréquente
Colorier $6$ carrés pour $0{,}6$.
:::

::: retenir
$1$ dixième $= 10$ centièmes : une colonne vaut $10$ petits carrés.
:::
"""

ETAPES[3169] = r"""
## Question 1 : De la fraction décimale à la virgule

::: methode
Le dénominateur donne le rang du dernier chiffre : $10$ dixièmes, $100$ centièmes, $1\,000$ millièmes.
:::

::: etape
On place le dernier chiffre à ce rang, en complétant par des zéros.
:::

[IMAGE:tr3169_q1]

::: resultat
a) $0{,}3$ ; b) $0{,}27$ ; c) $0{,}009$ ; d) $4{,}7$ ; e) $23{,}05$ ; f) $0{,}06$.
:::

::: attention Erreur fréquente
Écrire $0{,}9$ pour $\frac{9}{1\,000}$ : il faut deux zéros.
:::

## Question 2 : De la virgule à la fraction décimale

::: methode
Numérateur : le nombre sans virgule ; dénominateur : le rang du dernier chiffre.
:::

::: etape
$0{,}048$ finit aux millièmes ; $12{,}09$ aux centièmes.
:::

::: resultat
a) $\frac{7}{10}$ ; b) $\frac{25}{100}$ ; c) $\frac{48}{1\,000}$ ; d) $\frac{36}{10}$ ; e) $\frac{1\,209}{100}$ ; f) $\frac{5\,002}{1\,000}$.
:::

::: attention Erreur fréquente
Oublier la partie entière dans le numérateur : $\frac{9}{100}$ pour $12{,}09$.
:::

## Question 3 : Écritures égales de $0{,}5$

::: methode
$1$ dixième $= 10$ centièmes $= 100$ millièmes.
:::

::: etape
$5$ dixièmes, $50$ centièmes, $500$ millièmes.
:::

[IMAGE:tr3169_q3]

::: resultat
$0{,}5 = \frac{5}{10} = \frac{50}{100} = \frac{500}{1\,000}$.
:::

::: attention Erreur fréquente
Écrire $\frac{5}{100}$, qui vaut $0{,}05$.
:::

## Question 4 : L'erreur de Tom

::: methode
$100$ au dénominateur : le $6$ va aux centièmes.
:::

::: etape
Il faut un zéro aux dixièmes.
:::

[IMAGE_1]

::: resultat
$\frac{6}{100} = 0{,}06$ ; Tom a placé le $6$ au rang des dixièmes.
:::

::: attention Erreur fréquente
Compter les zéros du dénominateur sans regarder les rangs.
:::

::: retenir
Le rang du dernier chiffre donne le dénominateur de la fraction décimale.
:::
"""

ETAPES[3168] = r"""
## Question 1 : Placer le nombre dans le tableau

::: methode
Les unités juste avant la virgule ; un chiffre par case.
:::

::: etape
$306$ à gauche de la virgule, $048$ à droite.
:::

[IMAGE_2]

::: resultat
Centaines $3$, dizaines $0$, unités $6$ ; dixièmes $0$, centièmes $4$, millièmes $8$.
:::

::: attention Erreur fréquente
Décaler les chiffres en oubliant le zéro des dixièmes.
:::

## Question 2 : Partie entière et partie décimale

::: methode
Partie entière : à gauche de la virgule ; partie décimale : le reste, plus petit que $1$.
:::

::: etape
$306{,}048 = 306 + 0{,}048$.
:::

::: resultat
Partie entière $306$ ; partie décimale $0{,}048$.
:::

::: attention Erreur fréquente
Donner $48$ comme partie décimale.
:::

## Question 3 : Chiffres et valeurs

::: methode
On lit le chiffre de chaque rang, puis sa valeur avec le dénominateur du rang.
:::

::: etape
$4$ aux centièmes ; $8$ aux millièmes.
:::

[IMAGE:tr3168_q3]

::: resultat
a) $0$ ; $0$ ; $8$. b) $\frac{4}{100} = 0{,}04$ ; $\frac{8}{1\,000} = 0{,}008$.
:::

::: attention Erreur fréquente
Donner $4$ comme valeur du chiffre $4$.
:::

## Question 4 : La décomposition

::: methode
Une ligne par chiffre non nul.
:::

::: etape
$3$ centaines, $6$ unités, $4$ centièmes, $8$ millièmes.
:::

::: resultat
$306{,}048 = 300 + 6 + \frac{4}{100} + \frac{8}{1\,000}$.
:::

::: attention Erreur fréquente
Écrire $\frac{4}{10}$ : le $4$ n'est pas aux dixièmes.
:::

## Question 5 : Écrire un nombre à partir de ses chiffres

::: methode
On place chaque chiffre à son rang, et des zéros aux rangs vides.
:::

::: etape
a) $5$ dizaines, $2$ unités, $0$ dixième, $7$ centièmes ; b) $4$ unités, $3$ dixièmes, $0$ centième, $9$ millièmes.
:::

[IMAGE:tr3168_q5]

::: resultat
a) $52{,}07$ ; b) $4{,}309$.
:::

::: attention Erreur fréquente
Oublier le zéro intérieur : $52{,}7$ au lieu de $52{,}07$.
:::

::: retenir
La valeur d'un chiffre dépend de son rang : $4$ centièmes $= 0{,}04$.
:::
"""

ETAPES[3171] = r"""
## Question 1 : Dans $7\,485\,213\,906$

::: methode
« Chiffre des » : un seul chiffre ; « nombre de » : tous les chiffres jusqu'à ce rang.
:::

::: etape
Rang des millions : $5$ ; à gauche, $7\,485$.
:::

[IMAGE_1]

::: resultat
a) $5$ ; $7\,485$. b) $2$ ; $7\,485\,213$. c) $7$.
:::

::: attention Erreur fréquente
Répondre $5$ pour le nombre de millions.
:::

## Question 2 : Dans $52{,}836$

::: methode
Même règle de part et d'autre de la virgule.
:::

::: etape
Jusqu'aux dixièmes : $528$ ; jusqu'aux centièmes : $5\,283$.
:::

[IMAGE:tr3171_q2]

::: resultat
a) $8$ ; $528$ dixièmes. b) $5\,283$ centièmes.
:::

::: attention Erreur fréquente
Répondre $8$ dixièmes en oubliant ceux des unités.
:::

## Question 3 : L'affirmation de Léa

::: methode
On prend tous les chiffres jusqu'au rang demandé.
:::

::: etape
Jusqu'aux dixièmes : $62$ ; jusqu'aux centièmes : $625$.
:::

[IMAGE:tr3171_q3]

::: resultat
Non : $62$ dixièmes (et $5$ centièmes), soit $625$ centièmes.
:::

::: attention Erreur fréquente
Lire seulement la partie décimale.
:::

::: retenir
Le « nombre de… » compte aussi les unités plus grandes.
:::
"""

ETAPES[3172] = r"""
## Question 1 : Les écritures de $3{,}4$

::: methode
On écrit chaque proposition avec une virgule, puis on compare à $3{,}4$.
:::

::: etape
$\frac{34}{10} = 3{,}4$ ; $3 + \frac{4}{100} = 3{,}04$ ; $\frac{34}{100} = 0{,}34$.
:::

[IMAGE_1]

::: resultat
a) $\frac{34}{10}$ ; c) $\frac{340}{100}$ ; d) $3 + \frac{4}{10}$ ; f) $3{,}40$ ; h) $3 + \frac{40}{100}$.
:::

::: attention Erreur fréquente
Garder $3{,}04$ : quatre centièmes, pas quatre dixièmes.
:::

## Question 2 : De la fraction décimale au nombre mixte

::: methode
On sort les unités entières, puis on écrit le reste.
:::

::: etape
$\frac{2\,375}{1\,000} = \frac{2\,000}{1\,000} + \frac{375}{1\,000}$.
:::

::: resultat
a) $2 + \frac{375}{1\,000} = 2{,}375$ ; b) $12 + \frac{4}{100} = 12{,}04$ ; c) $8 + \frac{9}{10} = 8{,}9$.
:::

::: attention Erreur fréquente
Écrire $12{,}4$ pour $\frac{1\,204}{100}$.
:::

## Question 3 : Du nombre mixte à la fraction décimale

::: methode
On convertit l'entier dans le même dénominateur, puis on ajoute.
:::

::: etape
$5 = \frac{500}{100}$, donc $5 + \frac{7}{100} = \frac{507}{100}$.
:::

::: resultat
a) $\frac{507}{100} = 5{,}07$ ; b) $\frac{183}{10} = 18{,}3$ ; c) $\frac{1\,025}{1\,000} = 1{,}025$.
:::

::: attention Erreur fréquente
Écrire $\frac{57}{100}$ en oubliant les zéros.
:::

## Question 4 : Les zéros inutiles

::: methode
On retire les zéros au début de la partie entière et à la fin de la partie décimale.
:::

::: etape
Les zéros intérieurs restent : $40{,}05$ garde ses zéros.
:::

[IMAGE:tr3172_q4]

::: resultat
$5{,}3$ ; $40{,}05$ ; $300$ ; $0{,}7$.
:::

::: attention Erreur fréquente
Écrire $4{,}5$ pour $40{,}050$.
:::

## Question 5 : Un entier et un pourcentage

::: methode
$14 = \frac{140}{10}$ ; un pourcentage est une fraction de dénominateur $100$.
:::

::: etape
$14 \times 10 = 140$ ; $14 \times 100 = 1\,400$ ; $35\,\% = \frac{35}{100}$.
:::

[IMAGE:tr3172_q5]

::: resultat
a) $14 = \frac{140}{10} = \frac{1\,400}{100}$. b) $35\,\% = \frac{35}{100} = 0{,}35$.
:::

::: attention Erreur fréquente
Écrire $35\,\% = 3{,}5$.
:::

::: retenir
Un même nombre a plusieurs écritures : virgule, fraction décimale, nombre mixte.
:::
"""

ETAPES[3177] = r"""
## Question 1 : Valeur des graduations

::: methode
$1$ cm partagé en $10$ : dixièmes ; une graduation de la loupe partage encore en $10$.
:::

::: etape
$\frac{1}{10}$ de $\frac{1}{10}$, c'est $\frac{1}{100}$.
:::

::: resultat
$1$ mm $= \frac{1}{10}$ cm ; une graduation de la loupe $= \frac{1}{100}$ cm.
:::

::: attention Erreur fréquente
Croire que la loupe garde des dixièmes.
:::

## Question 2 : Les points $A$, $B$ et $C$

::: methode
On compte les millimètres depuis zéro : ce sont des dixièmes de centimètre.
:::

::: etape
$A$ : $7$ mm ; $B$ : $23$ mm ; $C$ : $38$ mm.
:::

[IMAGE_2]

::: resultat
$A$ : $\frac{7}{10} = 0{,}7$ ; $B$ : $\frac{23}{10} = 2 + \frac{3}{10} = 2{,}3$ ; $C$ : $\frac{38}{10} = 3 + \frac{8}{10} = 3{,}8$ (en cm).
:::

::: attention Erreur fréquente
Compter les graduations à partir de $1$ au lieu de $0$.
:::

## Question 3 : Placer $D$ et $E$

::: methode
On écrit chaque distance avec une virgule.
:::

::: etape
$\frac{46}{10} = 4{,}6$ ; $1 + \frac{5}{10} = 1{,}5$.
:::

::: resultat
$D$ à $4{,}6$ cm, $E$ à $1{,}5$ cm du zéro.
:::

::: attention Erreur fréquente
Placer $D$ à $46$ cm.
:::

## Question 4 : Le point $F$

::: methode
Sur la loupe, chaque graduation vaut un centième.
:::

::: etape
$F$ est à $6$ graduations après $3{,}2$.
:::

[IMAGE:tr3177_q4]

::: resultat
$3{,}26 = \frac{326}{100} = 3 + \frac{26}{100}$ ; partie entière $3$.
:::

::: attention Erreur fréquente
Lire $3{,}6$ en comptant des dixièmes.
:::

## Question 5 : Le point $C$ en millimètres

::: methode
$1$ cm $= 10$ mm.
:::

::: etape
$3{,}8 \times 10 = 38$.
:::

::: resultat
$38$ mm.
:::

::: attention Erreur fréquente
Répondre $3{,}8$ mm.
:::

::: retenir
Sur une règle, $1$ mm est un dixième de centimètre.
:::
"""

ETAPES[3173] = r"""
## Question 1 : Dans la petite unité

::: methode
On convertit la grande unité, puis on ajoute.
:::

::: etape
$1\,000 + 250 = 1\,250$ ; $2\,000 + 75 = 2\,075$ ; $300 + 8 = 308$.
:::

[IMAGE:tr3173_q1]

::: resultat
$1\,250$ mL ; $2\,075$ g ; $308$ cm.
:::

::: attention Erreur fréquente
Écrire $1$ L $250$ mL $= 251$ mL.
:::

## Question 2 : Dans la grande unité

::: methode
$1$ mL et $1$ g sont des millièmes ; $1$ cm est un centième de mètre.
:::

::: etape
$\frac{1\,250}{1\,000}$ L ; $\frac{2\,075}{1\,000}$ kg ; $\frac{308}{100}$ m.
:::

::: resultat
$\frac{1\,250}{1\,000} = 1 + \frac{250}{1\,000} = 1{,}25$ L ; $\frac{2\,075}{1\,000} = 2 + \frac{75}{1\,000} = 2{,}075$ kg ; $\frac{308}{100} = 3 + \frac{8}{100} = 3{,}08$ m.
:::

::: attention Erreur fréquente
Écrire $3{,}8$ m pour $3$ m $8$ cm.
:::

## Question 3 : L'erreur d'Hugo

::: methode
$75$ g sont $75$ millièmes de kilogramme.
:::

::: etape
Le $0$ des centaines de grammes est indispensable.
:::

[IMAGE_1]

::: resultat
$2$ kg $75$ g $= 2{,}075$ kg ; $2{,}75$ kg $= 2$ kg $750$ g.
:::

::: attention Erreur fréquente
Recopier les grammes juste après la virgule.
:::

## Question 4 : La canette et le sucre

::: methode
$1$ L $= 1\,000$ mL et $1$ kg $= 1\,000$ g.
:::

::: etape
$0{,}33$ L : $3$ dL et $3$ cL ; $0{,}8$ kg : $8$ centaines de grammes.
:::

[IMAGE:tr3173_q4]

::: resultat
$330$ mL ; $800$ g.
:::

::: attention Erreur fréquente
Répondre $33$ mL ou $8$ g.
:::

## Question 5 : Le jus qui manque

::: methode
$2$ L $= 2\,000$ mL, puis soustraction.
:::

::: etape
$2\,000 - 1\,250 = 750$.
:::

[IMAGE:tr3173_q5]

::: resultat
$750$ mL, soit $0{,}75$ L.
:::

::: attention Erreur fréquente
Écrire $0{,}750$ L $= 7{,}5$ L.
:::

::: retenir
$1$ g est un millième de kilogramme : $75$ g $= 0{,}075$ kg.
:::
"""

ETAPES[3174] = r"""
## Question 1 : Les distances dans le système solaire

::: methode
$4{,}5$ milliards : $4$ milliards et $5$ dixièmes de milliard, soit $500$ millions.
:::

::: etape
« quatre milliards cinq-cents millions ».
:::

[IMAGE_1]

::: resultat
a) $150\,000\,000$ km ; $4\,500\,000\,000$ km. b) $4\,500$ millions de km. c) Quatre milliards cinq-cents millions.
:::

::: attention Erreur fréquente
Lire $4{,}5$ milliards comme $4$ milliards $5$ millions.
:::

## Question 2 : La population mondiale

::: methode
$1$ milliard $= 1\,000$ millions.
:::

::: etape
$8\,000 - 4\,000 = 4\,000$ (en millions).
:::

[IMAGE:tr3174_q2]

::: resultat
a) $8\,000\,000\,000$ ; $4\,000\,000\,000$. b) $4\,000$ millions d'habitants.
:::

::: attention Erreur fréquente
Répondre $4$ millions.
:::

## Question 3 : La population de la France

::: methode
$68{,}6$ millions : $68$ millions et $6$ dixièmes de million.
:::

::: etape
$68 \mid 600 \mid 000$ ; nombre de milliers : tous les chiffres jusqu'aux mille.
:::

::: resultat
$68\,600\,000$ ; $68\,600$ milliers.
:::

::: attention Erreur fréquente
Écrire $68\,000\,600$.
:::

## Question 4 : Les vis de l'usine

::: methode
Une boîte par paquet de $1\,000$ vis ; un carton par paquet de $1\,000$ boîtes.
:::

::: etape
$2\,450\,000\,000 \div 1\,000 = 2\,450\,000$ ; $2\,450\,000 \div 1\,000 = 2\,450$.
:::

[IMAGE:tr3174_q4]

::: resultat
$2\,450\,000$ boîtes ; $2\,450$ cartons.
:::

::: attention Erreur fréquente
Diviser une seule fois par $1\,000$ pour les cartons.
:::

::: retenir
Un milliard, c'est mille millions ; un million, c'est mille milliers.
:::
"""

ETAPES[3181] = r"""
## Question 1 : Écrire le nombre en chiffres

::: methode
Une classe par information ; la classe des unités vaut $000$.
:::

::: etape
Milliards $2$, millions $009$, mille $040$, unités $000$.
:::

[IMAGE_1]

::: resultat
$2\,009\,040\,000$.
:::

::: attention Erreur fréquente
Écrire $2\,9\,40$ en oubliant les zéros des classes.
:::

## Question 2 : Écrire en lettres

::: methode
On lit chaque classe suivie de son nom.
:::

::: etape
« deux milliards » ; « neuf millions » ; « quarante-mille » ; la classe des unités, $000$, ne se lit pas.
:::

::: resultat
Deux milliards neuf millions quarante-mille.
:::

::: attention Erreur fréquente
Écrire « quarante-milles » : mille est invariable.
:::

## Question 3 : Nombre de millions, chiffre des dizaines de mille

::: methode
« nombre de » : tous les chiffres jusqu'au rang ; « chiffre des » : un seul.
:::

::: etape
Jusqu'aux millions : $2\,009$ ; dizaines de mille : $4$.
:::

::: resultat
Nombre de millions : $2\,009$ ; chiffre des dizaines de mille : $4$.
:::

::: attention Erreur fréquente
Répondre $9$ millions.
:::

## Question 4 : Écrire le nombre avec une virgule

::: methode
On remplit le tableau rang par rang.
:::

::: etape
Unités $3$, dixièmes $4$, centièmes $0$, millièmes $2 \times 4 = 8$.
:::

[IMAGE_2]

::: resultat
$3{,}408$.
:::

::: attention Erreur fréquente
Oublier le zéro des centièmes.
:::

## Question 5 : Partie entière et partie décimale

::: methode
De part et d'autre de la virgule.
:::

::: etape
$3{,}408 = 3 + 0{,}408$.
:::

::: resultat
Partie entière $3$ ; partie décimale $0{,}408$.
:::

::: attention Erreur fréquente
Donner $408$ comme partie décimale.
:::

## Question 6 : Trois autres écritures

::: methode
Dernier chiffre aux millièmes : dénominateur $1\,000$.
:::

::: etape
$3{,}408 = \frac{3\,408}{1\,000} = 3 + \frac{408}{1\,000}$.
:::

::: resultat
$\frac{3\,408}{1\,000}$ ; $3 + \frac{408}{1\,000}$ ; $3 + \frac{4}{10} + \frac{0}{100} + \frac{8}{1\,000}$.
:::

::: attention Erreur fréquente
Écrire $\frac{3\,408}{100}$.
:::

## Question 7 : Le nombre de centièmes

::: methode
Tous les chiffres jusqu'au rang des centièmes.
:::

::: etape
$3$, $4$, $0$ : $340$.
:::

[IMAGE:tr3181_q7]

::: resultat
$340$ centièmes.
:::

::: attention Erreur fréquente
Répondre $0$, le chiffre des centièmes.
:::

## Question 8 : La proposition de Sami

::: methode
On compare les chiffres rang par rang.
:::

::: etape
Centièmes : $8$ pour $3{,}48$, $0$ pour le nombre mystère.
:::

[IMAGE:tr3181_q8]

::: resultat
$3{,}48$ a $8$ centièmes ; le nombre mystère n'en a aucun : c'est $3{,}408$.
:::

::: attention Erreur fréquente
Supprimer le zéro intérieur.
:::

::: retenir
Les zéros intérieurs d'un nombre sont indispensables.
:::
"""

ALT = {
    "tr3169_enonce": "Tableau de numération vide : partie entière (centaines, dizaines, unités), partie décimale (dixièmes, centièmes, millièmes).",
    "tr3171_enonce": "Le nombre 7 485 213 906 placé dans le tableau des classes milliards, millions, mille, unités.",
    "tr3172_enonce": "Trois grands carrés entièrement coloriés et un quatrième colorié sur 4 colonnes ; un grand carré vaut une unité.",
    "tr3173_enonce": "Une bouteille de jus (1 L 250 mL), un paquet de farine (2 kg 75 g) et un ruban (3 m 8 cm).",
    "tr3174_enonce": "Distances au Soleil à l'échelle : la Terre à 150 millions de km, tout près ; Neptune à 4,5 milliards de km.",
    "tr3167_q2": "Le nombre 6 052 708 300 coloré par classes et chaque classe lue en lettres.",
    "tr3167_q3": "Les nombres 40 605, 3 200 000 et 9 018 000 700 par classes, zéros surlignés en orange.",
    "tr3167_q4": "70 080 : soixante-dix-mille-quatre-vingts ; 200 000 000 : deux-cents millions.",
    "tr3170_q1": "Une part de la bande vaut 1/10, un petit carré 1/100, une colonne 1/10 = 10/100.",
    "tr3170_q4": "Un carré entier et 45 petits carrés : 1 + 45/100 = 145/100 = 1,45.",
    "tr3169_q1": "Tableau de numération : 2 305/100 = 23,05, le dernier chiffre aux centièmes.",
    "tr3169_q3": "Bande de 5 dixièmes et carré de 50 centièmes : 0,5 = 5/10 = 50/100 = 500/1 000.",
    "tr3168_q3": "306,048 : le chiffre 4 vaut 4/100 = 0,04, le chiffre 8 vaut 8/1 000 = 0,008.",
    "tr3168_q5": "Tableau : 52,07 et 4,309 avec un zéro aux rangs vides.",
    "tr3171_q2": "52,836 : chiffre des dixièmes 8, nombre de dixièmes 528, nombre de centièmes 5 283.",
    "tr3171_q3": "6,25 : 62 dixièmes, 625 centièmes, et non 25 dixièmes.",
    "tr3172_q4": "05,30, 40,050, 300,0 et 0,700 avec leurs zéros inutiles en gris : 5,3 ; 40,05 ; 300 ; 0,7.",
    "tr3172_q5": "35 carrés coloriés sur 100 : 35 % = 35/100 = 0,35.",
    "tr3177_q4": "Loupe graduée de 3,2 à 3,3 : le point F à 3,26 cm.",
    "tr3173_q1": "Barres : 1 L = 1 000 mL plus 250 ; 2 kg = 2 000 g plus 75 ; 3 m = 300 cm plus 8.",
    "tr3173_q4": "Tableaux de conversion : 0,33 L = 330 mL ; 0,8 kg = 800 g.",
    "tr3173_q5": "Barre de 2 000 mL : 1 250 mL de jus et 750 mL qui manquent.",
    "tr3174_q2": "Barres : 4 milliards en 1974, 8 milliards en 2022 ; 4 000 millions de plus.",
    "tr3174_q4": "2 450 000 000 vis, divisées par 1 000 : 2 450 000 boîtes, puis par 1 000 : 2 450 cartons.",
    "tr3181_q7": "3,408 : accolade sur 3, 4, 0 : 340 centièmes.",
    "tr3181_q8": "Tableau : 3,408 a 0 centième, 3,48 a 8 centièmes ; colonne des centièmes encadrée.",
    "cours_lettres": "Le nombre 4 207 350 018 coloré par classes, chaque classe lue en lettres.",
    "cours_dixiemes": "Une part d'une bande en 10 : un dixième ; un petit carré d'un carré en 100 : un centième.",
    "cours_058": "Carré de 100 avec 5 colonnes et 8 carrés coloriés : 0,58 = 58/100.",
    "cours_zeros": "Droite graduée de 3 à 4 : 3,5 = 3,50 = 3,500 au milieu ; 3,05 est un autre nombre.",
    "cours_pourcent": "Carré de 100 avec 7 carrés coloriés : 7 % = 7/100 = 0,07.",
}

# espace insécable entre « $ » et une unité (contrôle du verif d'origine sur exercices.txt)
for _k in ETAPES:
    ETAPES[_k] = _re.sub(r"\$ (mL|cL|dL|L|mg|g|kg|mm|cm|dm|m|km)\b", lambda m: "$ " + m.group(1), ETAPES[_k])
