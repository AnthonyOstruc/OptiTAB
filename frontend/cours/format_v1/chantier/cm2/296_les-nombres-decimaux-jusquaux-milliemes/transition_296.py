# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 296 (CM2, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le CM2 avait déjà 10 exercices : aucun retrait.
# verif_296_origine : toutes les égalités et comparaisons des étapes (fractions et écritures à virgule exactes),
# graduations et tableaux dessinés, une méthode et un résultat par question.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {3958: "tr3958_enonce", 3954: "tr3954_enonce", 3965: "tr3965_enonce"}

ETAPES = {}

ETAPES[3948] = r"""
## Question 1 : Échanger des parts

::: methode
Partager l'unité en dix, puis encore en dix.
:::

::: etape
Une unité, c'est $100$ centièmes ; un dixième, $10$ centièmes ; un centième, $10$ millièmes.
:::

[IMAGE:296_cours_parts]

::: resultat
$100$ ; $10$ ; $10$.
:::

::: attention Erreur fréquente
Croire qu'un dixième contient cent centièmes.
:::

## Question 2 : Représenter une fraction supérieure à $1$

::: methode
Cent centièmes font une unité.
:::

::: etape
$143=100+43$ : une grille pleine et $43$ cases.
:::

[IMAGE_2]

::: resultat
$\frac{143}{100}=1+\frac{43}{100}=1{,}43$.
:::

::: attention Erreur fréquente
Écrire $14{,}3$ : la virgule se place juste après les unités.
:::

## Question 3 : Reconnaître les fractions usuelles

::: methode
Écrire chaque fraction en centièmes ou en dixièmes.
:::

::: etape
$\frac12=\frac{50}{100}$ ; $\frac14=\frac{25}{100}$ ; $\frac34=\frac{75}{100}$ ; $\frac32=1+\frac5{10}$.
:::

[IMAGE:cours_usuelles]

::: resultat
$0{,}5$ ; $0{,}25$ ; $0{,}75$ ; $1{,}5$ ; $2$ ; $2{,}5$.
:::

::: attention Erreur fréquente
Écrire $0{,}4$ pour un quart, en recopiant le dénominateur.
:::

## Question 4 : Sept centièmes ou sept dixièmes

::: methode
Regarder le rang du $7$.
:::

::: etape
$0{,}07=\frac7{100}$ ; $0{,}7=\frac7{10}=\frac{70}{100}$.
:::

[IMAGE_3]

::: resultat
$0{,}7>0{,}07$.
:::

::: attention Erreur fréquente
Les croire égaux parce qu'ils ont un seul $7$.
:::

::: retenir
Une unité, c'est $10$ dixièmes, $100$ centièmes ou $1\,000$ millièmes.
:::
"""

ETAPES[3949] = r"""
## Question 1 : Coder des centièmes

::: methode
Dénominateur $100$ : deux chiffres après la virgule.
:::

::: etape
$237=200+37$.
:::

[IMAGE:tr3949_q1_corrige]

::: resultat
$2{,}37=2+\frac{37}{100}=2+\frac3{10}+\frac7{100}$.
:::

::: attention Erreur fréquente
Écrire $23{,}7$.
:::

## Question 2 : Placer des millièmes

::: methode
Les millièmes occupent trois rangs.
:::

::: etape
$45$ millièmes s'écrivent $045$ après la virgule.
:::

[IMAGE_2]

::: resultat
$6{,}045=\frac{6\,045}{1\,000}=6+\frac4{100}+\frac5{1\,000}$.
:::

::: attention Erreur fréquente
Écrire $6{,}45$ : ce seraient $45$ centièmes.
:::

## Question 3 : Lire et retrouver les parts

::: methode
Lire par groupe, ou rang par rang.
:::

::: etape
$4{,}207$ : $2$ dixièmes, $0$ centième, $7$ millièmes.
:::

::: resultat
« Quatre unités et deux cent sept millièmes » ; $\frac{4\,207}{1\,000}=4+\frac{207}{1\,000}$.
:::

::: attention Erreur fréquente
Lire « quatre virgule vingt-sept » en sautant le zéro.
:::

## Question 4 : Recomposer

::: methode
Placer chaque fraction à son rang.
:::

::: etape
$3$ dixièmes, $0$ centième, $8$ millièmes.
:::

[IMAGE_3]

::: resultat
$5{,}308$.
:::

::: attention Erreur fréquente
Écrire $5{,}38$ en oubliant le zéro des centièmes.
:::

::: retenir
Le dénominateur dit combien de chiffres après la virgule.
:::
"""

ETAPES[3950] = r"""
## Question 1 : Choisir les écritures égales

::: methode
Les zéros tout à droite ne changent rien.
:::

::: etape
$5{,}4=5{,}40=5{,}400$ ; $5{,}04$ a $0$ dixième et $4$ centièmes.
:::

[IMAGE:296_cours_zeros]

::: resultat
$5{,}4$, $5{,}40$ et $5{,}400$ ; $5{,}04$ est un autre nombre.
:::

::: attention Erreur fréquente
Enlever le zéro de position de $5{,}04$.
:::

## Question 2 : Lire chaque chiffre

::: methode
Placer les chiffres dans le tableau.
:::

::: etape
Unités $2$, dixièmes $3$, centièmes $0$, millièmes $5$.
:::

[IMAGE_2]

::: resultat
$2$ ; $3$ ; $0$ ; $5$.
:::

::: attention Erreur fréquente
Donner $12$ pour le chiffre des unités.
:::

## Question 3 : Compter tous les groupes

::: methode
Garder tous les chiffres jusqu'au rang choisi.
:::

::: etape
$12$, puis $123$, puis $1\,230$, puis $12\,305$.
:::

[IMAGE:tr3950_q3_corrige]

::: resultat
$12$ unités ; $123$ dixièmes ; $1\,230$ centièmes ; $12\,305$ millièmes.
:::

::: attention Erreur fréquente
Répondre $3$ dixièmes : c'est le chiffre, pas le nombre de dixièmes.
:::

## Question 4 : Écrire à partir des rangs

::: methode
Un chiffre par rang.
:::

::: etape
$7$ unités, puis $0$, $2$, $9$.
:::

[IMAGE_3]

::: resultat
$7{,}029$.
:::

::: attention Erreur fréquente
Oublier le $0$ des dixièmes : $7{,}29$.
:::

::: retenir
Le chiffre d'un rang et le nombre de groupes : deux questions différentes.
:::
"""

ETAPES[3958] = r"""
## Question 1 : Comparer des rangs alignés

::: methode
Tout écrire avec trois chiffres après la virgule.
:::

::: etape
$4{,}305$ ; $4{,}300$ ; $4{,}309$ ; $4{,}350$ ; $4{,}030$.
:::

[IMAGE_1]

::: resultat
$4{,}03<4{,}3<4{,}305<4{,}309<4{,}35$.
:::

::: attention Erreur fréquente
Ranger selon le nombre de chiffres.
:::

## Question 2 : Inverser le rangement et vérifier une erreur

::: methode
Lire le rangement à l'envers ; comparer rang par rang.
:::

::: etape
Aux centièmes, $5>0$ : $4{,}35>4{,}305$.
:::

[IMAGE:296_cours_comparer]

::: resultat
$4{,}35>4{,}309>4{,}305>4{,}3>4{,}03$. Nino compare $35$ et $305$ comme des entiers.
:::

::: attention Erreur fréquente
Comparer les chiffres après la virgule comme un nombre entier.
:::

## Question 3 : Intercaler

::: methode
Choisir un millième entre les deux bornes.
:::

::: etape
$4{,}305<4{,}307<4{,}309$.
:::

::: resultat
Par exemple $4{,}307$.
:::

::: attention Erreur fréquente
Proposer $4{,}31$ : il dépasse $4{,}309$.
:::

## Question 4 : Juste au-dessus de $4{,}3$

::: methode
Garder les nombres plus grands que $4{,}3$, puis prendre le plus petit.
:::

::: etape
$4{,}305$, $4{,}309$ et $4{,}35$ dépassent $4{,}3$.
:::

[IMAGE_2]

::: resultat
$4{,}305$.
:::

::: attention Erreur fréquente
Répondre $\frac{43}{10}$ : il est égal à $4{,}3$, pas plus grand.
:::

::: retenir
Aligner les virgules, compléter par des zéros, comparer rang par rang.
:::
"""

ETAPES[3954] = r"""
## Question 1 : Avancer d'un dixième

::: methode
Ajouter un dixième à chaque fois.
:::

::: etape
$2{,}9+0{,}1=3$ : dix dixièmes font une unité.
:::

[IMAGE:tr3954_q1_corrige]

::: resultat
$3{,}0$ ; $3{,}1$ ; $3{,}2$.
:::

::: attention Erreur fréquente
Écrire $2{,}10$ après $2{,}9$.
:::

## Question 2 : Avancer d'un centième

::: methode
Ajouter un centième.
:::

::: etape
$0{,}99+0{,}01=1$.
:::

[IMAGE_1]

::: resultat
$1{,}00$ ; $1{,}01$ ; $1{,}02$.
:::

::: attention Erreur fréquente
Écrire $0{,}100$ après $0{,}99$.
:::

## Question 3 : Avancer d'un millième

::: methode
Ajouter un millième.
:::

::: etape
$0{,}999+0{,}001=1$.
:::

[IMAGE:tr3954_q3_corrige]

::: resultat
$1{,}000$ ; $1{,}001$ ; $1{,}002$.
:::

::: attention Erreur fréquente
Écrire $0{,}1000$ après $0{,}999$.
:::

## Question 4 : Reculer d'un millième

::: methode
Retirer un millième.
:::

::: etape
$2{,}001-0{,}001=2$ ; $2-0{,}001=1{,}999$.
:::

[IMAGE_2]

::: resultat
$2{,}000$ ; $1{,}999$ ; $1{,}998$.
:::

::: attention Erreur fréquente
Écrire $2{,}999$ en gardant la partie entière $2$.
:::

::: retenir
Dix d'un rang font un du rang à gauche, dans les deux sens.
:::
"""

ETAPES[3960] = r"""
## Question 1 : Lire des dixièmes

::: methode
Le pas : l'écart divisé par le nombre d'intervalles.
:::

::: etape
De $0{,}6$ à $1$ : quatre intervalles de $0{,}1$ ; $A$ est au deuxième pas.
:::

::: resultat
Pas $0{,}1$ ; $A=0{,}8=\frac8{10}$.
:::

::: attention Erreur fréquente
Prendre un pas de $1$.
:::

## Question 2 : Lire des centièmes

::: methode
Même méthode.
:::

::: etape
De $2{,}3$ à $2{,}4$ : dix intervalles de $0{,}01$ ; $B$ est au septième pas.
:::

::: resultat
Pas $0{,}01$ ; $B=2{,}37=\frac{237}{100}$.
:::

::: attention Erreur fréquente
Lire $2{,}307$ en prenant un pas d'un millième.
:::

## Question 3 : Lire et placer des millièmes

::: methode
Dix intervalles entre deux centièmes : des millièmes.
:::

::: etape
De $4{,}23$ à $4{,}24$ : pas $0{,}001$ ; $C$ au quatrième pas, $D$ au huitième.
:::

[IMAGE_2]

::: resultat
$C=4{,}234=\frac{4\,234}{1\,000}$ ; $D$ au huitième pas.
:::

::: attention Erreur fréquente
Lire $4{,}24$ pour $C$.
:::

## Question 4 : Le milieu

::: methode
Le milieu : cinq pas sur dix.
:::

::: etape
$4{,}230+0{,}005=4{,}235$.
:::

[IMAGE_3]

::: resultat
$4{,}235$.
:::

::: attention Erreur fréquente
Répondre $4{,}5$.
:::

::: retenir
On lit le pas avant de lire un point.
:::
"""

ETAPES[3965] = r"""
## Question 1 : Classer les performances

::: methode
Comparer rang par rang.
:::

::: etape
Même partie entière, mêmes dixièmes ; aux centièmes, $5>0$ ; puis aux millièmes, $9>5$.
:::

[IMAGE_1]

::: resultat
Lou, puis Mia, puis Aya.
:::

::: attention Erreur fréquente
Classer Mia devant Lou parce que $209$ dépasse $25$.
:::

## Question 2 : Comparer au record

::: methode
Comparer chacune au record.
:::

::: etape
$3{,}250>3{,}210$ ; $3{,}209<3{,}210$ ; $3{,}205<3{,}210$.
:::

[IMAGE:tr3965_q2_corrige]

::: resultat
Seule Lou bat le record. La même partie entière ne suffit pas.
:::

::: attention Erreur fréquente
Arrêter la comparaison à la partie entière.
:::

## Question 3 : En millimètres

::: methode
$1$ m, c'est $1\,000$ mm : on multiplie par $1\,000$.
:::

::: etape
$3{,}205\times1\,000=3\,205$ ; $3{,}25\times1\,000=3\,250$ ; $3{,}209\times1\,000=3\,209$.
:::

::: resultat
$3\,205$ mm ; $3\,250$ mm ; $3\,209$ mm.
:::

::: attention Erreur fréquente
Écrire $325$ mm pour $3{,}25$ m.
:::

## Question 4 : Une quatrième athlète

::: methode
Compléter par des zéros, puis comparer.
:::

::: etape
$3{,}2=3{,}200<3{,}205$.
:::

[IMAGE_2]

::: resultat
Elle est quatrième.
:::

::: attention Erreur fréquente
La classer première parce que son écriture est la plus courte.
:::

::: retenir
Partie entière, puis dixièmes, centièmes, millièmes.
:::
"""

ETAPES[3966] = r"""
## Question 1 : Choisir les bonnes bornes

::: methode
Bornes consécutives du rang demandé.
:::

::: etape
Aux unités, aux dixièmes, puis aux centièmes.
:::

[IMAGE:tr3966_q1_corrige]

::: resultat
$1<1{,}996<2$ ; $1{,}9<1{,}996<2{,}0$ ; $1{,}99<1{,}996<2{,}00$.
:::

::: attention Erreur fréquente
Encadrer entre $1{,}9$ et $1{,}10$.
:::

## Question 2 : Chercher toutes les étiquettes

::: methode
Les millièmes strictement entre $1{,}990$ et $2{,}000$, au chiffre final pair.
:::

::: etape
De $1{,}991$ à $1{,}999$ ; millièmes pairs : $2$, $4$, $6$, $8$.
:::

[IMAGE_2]

::: resultat
$1{,}992$ ; $1{,}994$ ; $1{,}996$ ; $1{,}998$ kg.
:::

::: attention Erreur fréquente
Garder $1{,}990$ ou $2{,}000$ : « strictement » exclut les bornes.
:::

## Question 3 : Vérifier s'il reste une place

::: methode
Au plus trois chiffres après la virgule.
:::

::: etape
$1{,}996$ et $1{,}997$ sont deux millièmes consécutifs.
:::

::: resultat
Non : aucun nombre à trois chiffres après la virgule n'est entre eux.
:::

::: attention Erreur fréquente
Proposer $1{,}9965$ : il a quatre chiffres après la virgule.
:::

## Question 4 : Partie entière et arrondi

::: methode
Partie entière : avant la virgule. Arrondi : regarder les dixièmes.
:::

::: etape
$9$ dixièmes : on passe à l'entier suivant.
:::

[IMAGE_3]

::: resultat
Partie entière $1$ ; arrondi $2$.
:::

::: attention Erreur fréquente
Donner $1$ pour l'arrondi.
:::

::: retenir
Encadrer au rang demandé ; arrondir avec le chiffre des dixièmes.
:::
"""

ETAPES[3968] = r"""
## Question 1 : Distinguer deux informations

::: methode
Partie entière : avant la virgule. Arrondi : le chiffre des dixièmes.
:::

::: etape
$3{,}8$ : $8$ dixièmes, plus proche de $4$ que de $3$.
:::

[IMAGE:296_cours_arrondi]

::: resultat
Partie entière $3$ ; arrondi $4$.
:::

::: attention Erreur fréquente
Donner la même réponse aux deux questions.
:::

## Question 2 : Arrondir autour du milieu

::: methode
Comparer au milieu, $9{,}5$.
:::

::: etape
$9{,}499<9{,}5$ ; $9{,}500$ est le milieu ; $9{,}501>9{,}5$.
:::

[IMAGE_2]

::: resultat
$9$ m ; $10$ m ; $10$ m.
:::

::: attention Erreur fréquente
Arrondir $9{,}499$ à $10$ en arrondissant chiffre après chiffre.
:::

## Question 3 : Vérifier ce que dit l'affichage

::: methode
Un arrondi est une valeur approchée.
:::

::: etape
$9{,}500$ et $9{,}501$ s'affichent tous deux $10$.
:::

::: resultat
Non : deux longueurs différentes peuvent avoir le même arrondi.
:::

::: attention Erreur fréquente
Croire que l'affichage donne la longueur exacte.
:::

## Question 4 : Une longueur à inventer

::: methode
Partie entière $6$, et au moins $5$ dixièmes.
:::

::: etape
Entre $6{,}5$ et $7$ : par exemple $6{,}8$.
:::

[IMAGE_3]

::: resultat
Par exemple $6{,}8$ m.
:::

::: attention Erreur fréquente
Proposer $6{,}2$ m : son arrondi est $6$.
:::

::: retenir
Partie entière et arrondi : deux informations différentes.
:::
"""

ETAPES[3967] = r"""
## Question 1 : Lire trois zooms

::: methode
Lire chaque zoom, du plus grand au plus fin.
:::

::: etape
$33$ km, puis $33{,}9$, puis $33{,}91$ ; $P$ au sixième pas.
:::

::: resultat
$33{,}916=\frac{33\,916}{1\,000}=33+\frac{916}{1\,000}$ km.
:::

::: attention Erreur fréquente
Lire $33{,}96$ en sautant un zoom.
:::

## Question 2 : Encadrer et arrondir

::: methode
Centièmes consécutifs ; arrondi avec les dixièmes.
:::

::: etape
$33{,}91<33{,}916<33{,}92$ ; $9$ dixièmes.
:::

::: resultat
Partie entière $33$ (exacte) ; arrondi $34$ (approché).
:::

::: attention Erreur fréquente
Arrondir à $33$ en regardant la partie entière.
:::

## Question 3 : Choisir les positions intermédiaires

::: methode
Les millièmes strictement entre $33{,}916$ et $33{,}920$.
:::

::: etape
$33{,}917$ ; $33{,}918$ ; $33{,}919$.
:::

[IMAGE_2]

::: resultat
Trois positions ; $R$ au huitième pas.
:::

::: attention Erreur fréquente
Ajouter $33{,}920$ : c'est une borne.
:::

## Question 4 : Ranger et écrire R

::: methode
Comparer les millièmes.
:::

::: etape
$33{,}916<33{,}918<33{,}920$.
:::

[IMAGE_3]

::: resultat
$P<R<33{,}92$ ; $R=\frac{33\,918}{1\,000}$ km.
:::

::: attention Erreur fréquente
Croire $33{,}92$ plus petit parce qu'il a moins de chiffres.
:::

::: retenir
Chaque zoom ajoute un rang ; on lit sur le dernier.
:::
"""

ALT = {
    "cours_usuelles": "Trois grilles de cent cases : 50, 25 et 75 centièmes, soit 1/2, 1/4 et 3/4.",
    "cours_valeur5": "Tableau : 5 ; 0,5 ; 0,05 ; 0,005 : le chiffre 5 recule d'un rang à chaque ligne.",
    "cours_237": "Deux grilles pleines et 37 cases : 2,37 = 2 + 37/100 = 237/100.",
    "cours_encadrer": "Trois zooms autour de 4,736 : entre 4 et 5, entre 4,7 et 4,8, entre 4,73 et 4,74.",
    "cours_groupes": "3,047 : 3 unités, 30 dixièmes, 304 centièmes, 3 047 millièmes.",
    "cours_intercaler": "Graduation de 4,3 à 4,31 : entre 4,305 et 4,309, les points 4,306, 4,307, 4,308.",
    "296_cours_parts": "Une unité partagée en dix, un dixième partagé en dix, un centième partagé en dix.",
    "296_cours_zeros": "5,4 et 5,40 s'écrivent pareil dans le tableau ; 5,04 a un zéro aux dixièmes.",
    "296_cours_comparer": "4,350 et 4,305 alignés : premier rang différent, les centièmes, 5 > 0.",
    "296_cours_arrondi": "3,8 sur une graduation de 3 à 4 : partie entière 3, arrondi 4.",
    "tr3958_enonce": "Cinq étiquettes : 4,305 ; 43/10 ; 4 309/1 000 ; 4,35 ; 4,03.",
    "tr3954_enonce": "Quatre suites : 2,8 et 2,9 ; 0,98 et 0,99 ; 0,998 et 0,999 ; 2,002 et 2,001, puis trois cases vides.",
    "tr3965_enonce": "Aya 3,205 m, Lou 3,25 m, Mia 3,209 m ; record du groupe 3,210 m.",
    "tr3949_q1_corrige": "Tableau de numération : 2 unités, 3 dixièmes, 7 centièmes.",
    "tr3950_q3_corrige": "12,305 : 12 unités, 123 dixièmes, 1 230 centièmes, 12 305 millièmes.",
    "tr3954_q1_corrige": "Graduation de 2,8 : après 2,9 viennent 3,0, 3,1, 3,2.",
    "tr3954_q3_corrige": "Graduation de 0,998 : après 0,999 viennent 1,000, 1,001, 1,002.",
    "tr3965_q2_corrige": "Lou 3,250, record 3,210, Mia 3,209, Aya 3,205 alignés : seule Lou dépasse le record.",
    "tr3966_q1_corrige": "Trois zooms autour de 1,996 : entre 1 et 2, entre 1,9 et 2,0, entre 1,99 et 2,00.",
}
