# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 291 (CM2, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le CM2 avait déjà 10 exercices : aucun retrait.
# verif_291_origine : toutes les égalités et inégalités numériques (sympy), figures des graduations, structure
# (exactement 10 « ::: attention À vérifier » et 10 « ::: retenir »).
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {3854: "tr3854_enonce"}

# 3846 : le tableau des cinq nombres devient le tableau de numération dessiné (moins de texte, même information).
REMPLACE = [
    (3846, r"""| Étiquette | Nombre |
|---|---|
| A | $3\,405\,200$ |
| B | $3\,450\,200$ |
| C | $3\,405\,020$ |
| D | $3\,400\,520$ |
| E | $3\,450\,020$ |""", r"""[IMAGE:tr3846_enonce]"""),
]

ETAPES = {}

ETAPES[3843] = r"""
## Question 1 : Écrire le nombre dicté

::: methode
Trois classes ; les places vides reçoivent des zéros.
:::

::: etape
$7$ millions, $8$ mille et $30$ : les classes sont $7\mid008\mid030$.
:::

[IMAGE_2]

::: resultat
$7\,008\,030$.
:::

::: attention Erreur fréquente
Coller les morceaux entendus : $7\,830$.
:::

## Question 2 : Lire deux nombres

::: methode
Lire chaque classe, puis dire son nom.
:::

::: etape
$206\mid045\mid018$ et $80\mid000\mid200$ : la classe $000$ ne se lit pas.
:::

[IMAGE:tr3843_q2_corrige]

::: resultat
« Deux cent six millions quarante-cinq mille dix-huit » ; « quatre-vingts millions deux cents ».
:::

::: attention À vérifier
« Mille » sans s, « millions » avec un s ; « quatre-vingts » garde son s devant « millions ».
:::

## Question 3 : Corriger l'écriture d'Adam

::: methode
Relire l'écriture à voix haute.
:::

::: etape
$9\,052$ se lit « neuf mille cinquante-deux » : la classe des milliers a disparu.
:::

::: resultat
$9\,000\,052$ : les zéros gardent la place des milliers.
:::

::: attention Erreur fréquente
Mettre les zéros au mauvais endroit : $9\,052\,000$.
:::

## Question 4 : Deux classes incomplètes

::: methode
Trois chiffres pour chaque classe placée à droite d'une autre.
:::

::: etape
$90$ millions, $300$ mille et $6$ : $90\mid300\mid006$.
:::

[IMAGE_3]

::: resultat
$90\,300\,006$.
:::

::: attention Erreur fréquente
Écrire seulement $6$ dans la dernière classe : il faut $006$.
:::

::: retenir
Une classe intérieure a toujours trois chiffres ; on n'enlève que les zéros de tête.
:::
"""

ETAPES[3844] = r"""
## Question 1 : Placer les chiffres

::: methode
Séparer les classes, puis un chiffre par case.
:::

::: etape
$406\mid072\mid018$.
:::

[IMAGE_2]

::: resultat
$4$, $0$, $6$ ; $0$, $7$, $2$ ; $0$, $1$, $8$.
:::

::: attention Erreur fréquente
Oublier le $0$ des centaines de mille : le $7$ glisse d'un rang.
:::

## Question 2 : Le rang des dizaines de mille

::: methode
Repérer le rang, puis multiplier par sa valeur.
:::

::: etape
Le $7$ est aux dizaines de mille : $7\times10\,000=70\,000$.
:::

::: resultat
Chiffre $7$ ; valeur $70\,000$.
:::

::: attention Erreur fréquente
Répondre $7$ pour la quantité.
:::

## Question 3 : Compter tous les milliers

::: methode
Cacher les trois derniers chiffres.
:::

::: etape
$406\,072\,018=406\,072\times1\,000+18$, et $18<1\,000$.
:::

[IMAGE:tr3844_q3_corrige]

::: resultat
$406\,072$ milliers ; il reste $18$ unités.
:::

::: attention À vérifier
Le chiffre des milliers est $2$, mais le nombre de milliers est $406\,072$.
:::

## Question 4 : La valeur du premier chiffre

::: methode
La classe des millions a aussi des centaines, des dizaines et des unités.
:::

::: etape
$4\times100\,000\,000=400\,000\,000$.
:::

[IMAGE_3]

::: resultat
Chiffre $4$ ; valeur $400\,000\,000$.
:::

::: attention Erreur fréquente
Répondre « $4$ millions » : le $4$ est aux **centaines** de millions.
:::

::: retenir
Le chiffre, sa valeur, le nombre de groupes : trois questions différentes.
:::
"""

ETAPES[3845] = r"""
## Question 1 : Deux écritures du même nombre

::: methode
Par classes, puis par rangs.
:::

::: etape
Classes $12\mid345\mid006$ ; chaque chiffre non nul a sa valeur.
:::

[IMAGE:tr3845_q1_corrige]

::: resultat
$$
\begin{aligned}
12\,345\,006&=12\times1\,000\,000\\
&\quad+345\times1\,000+6\\
&=10\,000\,000+2\,000\,000\\
&\quad+300\,000+40\,000+5\,000+6
\end{aligned}
$$
:::

::: attention Erreur fréquente
Écrire $1\,000\,000$ pour le $1$ : il vaut $10\,000\,000$.
:::

## Question 2 : Recomposer

::: methode
Calculer chaque produit, puis placer les chiffres.
:::

::: etape
$6\times10\,000\,000=60\,000\,000$ ; $3\times10\,000=30\,000$ ; $5\times100=500$.
:::

::: resultat
$60\,030\,500$.
:::

::: attention Erreur fréquente
Écrire $6\,030\,500$ : $6\times10\,000\,000$ fait soixante millions.
:::

## Question 3 : Regrouper les milliers

::: methode
Mille milliers font un million.
:::

::: etape
$1\,008$ milliers, c'est $1$ million et $8$ milliers ; $4+1=5$ millions.
:::

[IMAGE_2]

::: resultat
$5\,008\,075$.
:::

::: attention À vérifier
On ne colle pas $4$, $1008$ et $75$ : on échange d'abord.
:::

## Question 4 : Trois millions en petits paquets

::: methode
$1$ million $=10$ centaines de mille $=1\,000$ milliers.
:::

::: etape
$3\times10=30$ ; $3\times1\,000=3\,000$.
:::

[IMAGE_3]

::: resultat
$30$ centaines de mille ; $3\,000$ milliers.
:::

::: attention Erreur fréquente
Répondre $3$ : contrôle, $30\times100\,000=3\,000\,000$.
:::

::: retenir
Un échange ne change jamais la quantité : $1$ million, c'est $1\,000$ milliers.
:::
"""

ETAPES[3846] = r"""
## Question 1 : Choisir le bon symbole

::: methode
Compter les chiffres, puis chercher le premier rang différent.
:::

::: etape
a) $7$ chiffres contre $8$. b) Aux centaines de mille, $3>2$. c) $6\,000\,000+40\,000+20=6\,040\,020$.
:::

[IMAGE:tr3846_q1_corrige]

::: resultat
a) $<$ ; b) $>$ ; c) $=$.
:::

::: attention À vérifier
Beaucoup de $9$ ne font pas un grand nombre : on regarde d'abord la longueur.
:::

## Question 2 : L'ordre croissant

::: methode
Mêmes millions : comparer les milliers, puis les unités simples.
:::

::: etape
$400<405<450$ ; puis $020<200$, deux fois.
:::

[IMAGE_1]

::: resultat
D, C, A, E, B.
:::

::: attention Erreur fréquente
Comparer seulement les trois derniers chiffres.
:::

## Question 3 : L'ordre décroissant

::: methode
Lire le rangement à l'envers.
:::

::: etape
Le plus grand d'abord : B $>$ E $>$ A $>$ C $>$ D.
:::

::: resultat
B, E, A, C, D.
:::

::: attention Erreur fréquente
Garder le signe $<$ : en décroissant, on écrit $>$.
:::

## Question 4 : Intercaler un nombre

::: methode
Choisir, puis vérifier les deux bornes.
:::

::: etape
Milliers entre $405$ et $450$, avec un $2$ aux dizaines de mille : $420$.
:::

[IMAGE_2]

::: resultat
Par exemple $3\,420\,000$ : $3\,405\,200<3\,420\,000<3\,450\,020$.
:::

::: attention Erreur fréquente
Choisir $3\,402\,000$ : le $2$ est aux milliers, et le nombre est avant A.
:::

::: retenir
On compare de gauche à droite, classes alignées.
:::
"""

ETAPES[3854] = r"""
## Question 1 : Au million

::: methode
Garder les millions entiers, puis prendre le million suivant.
:::

::: etape
$7$ millions entiers ; le million suivant est $8\,000\,000$.
:::

[IMAGE:tr3854_q1_corrige]

::: resultat
$7\,000\,000<7\,802\,540<8\,000\,000$.
:::

::: attention Erreur fréquente
Donner seulement $7\,000\,000$ : il faut deux bornes.
:::

## Question 2 : À la dizaine de mille

::: methode
Garder les dizaines de mille, puis en ajouter une.
:::

::: etape
$7\,802\,540=7\,800\,000+2\,540$, et $2\,540<10\,000$.
:::

::: resultat
$7\,800\,000<7\,802\,540<7\,810\,000$.
:::

::: attention À vérifier
Les bornes sont séparées de $10\,000$. Avec $7\,802\,000$ et $7\,803\,000$, on encadre au millier.
:::

## Question 3 : Choisir et contrôler un entier

::: methode
Proposer un nombre, puis vérifier chaque condition.
:::

::: etape
$7\,802\,540<7\,803\,400<7\,810\,000$, et le chiffre des centaines de $7\,803\,400$ est $4$.
:::

[IMAGE_1]

::: resultat
Par exemple $7\,803\,400$.
:::

::: attention Erreur fréquente
Choisir $7\,802\,400$ : il est plus petit que $7\,802\,540$.
:::

## Question 4 : Deux voisins entiers

::: methode
Le suivant d'un entier, c'est cet entier plus $1$.
:::

::: etape
$7\,802\,540+1=7\,802\,541$.
:::

[IMAGE_2]

::: resultat
Non : ces deux entiers sont consécutifs.
:::

::: attention Erreur fréquente
Proposer $7\,802\,540{,}5$ : ce n'est pas un entier.
:::

::: retenir
Encadrer : deux bornes « rondes » consécutives au rang demandé.
:::
"""

ETAPES[3848] = r"""
## Question 1 : Une graduation de un en un

::: methode
Écart ÷ nombre d'intervalles.
:::

::: etape
$356-350=6$ et six intervalles : $6\div6=1$. Puis $350+4=354$.
:::

[IMAGE_4]

::: resultat
Pas $1$ ; $A$ repère $354$.
:::

::: attention Erreur fréquente
Compter les sept traits au lieu des six intervalles.
:::

## Question 2 : Placer le point B

::: methode
Le pas d'abord, puis le nombre de pas.
:::

::: etape
$6\,000\div6=1\,000$ ; $125\,000-120\,000=5\,000$, soit cinq pas.
:::

[IMAGE_5]

::: resultat
Pas $1\,000$ ; $B$ au cinquième trait après $120\,000$.
:::

::: attention Erreur fréquente
Compter le trait de $120\,000$ comme premier pas.
:::

## Question 3 : Lire et placer dans les millions

::: methode
Un pas peut valoir beaucoup : seule l'échelle compte.
:::

::: etape
$1\,000\,000\div5=200\,000$. $C$ : $3\,000\,000+600\,000=3\,600\,000$. $D$ : $800\,000$, soit quatre pas.
:::

[IMAGE_6]

::: resultat
Pas $200\,000$ ; $C$ : $3\,600\,000$ ; $D$ au quatrième pas.
:::

::: attention À vérifier
Six traits, cinq intervalles : diviser par $6$ donne une fausse échelle.
:::

## Question 4 : Le premier trait et le point B

::: methode
Ajouter un pas, puis compter les pas.
:::

::: etape
$120\,000+1\,000=121\,000$ ; $125\,000-121\,000=4\,000$, soit $4$ pas.
:::

[IMAGE_7]

::: resultat
$121\,000$ ; $4$ pas.
:::

::: attention Erreur fréquente
Répondre $5$ pas en partant de $120\,000$.
:::

::: retenir
Pas $=$ écart $\div$ nombre d'intervalles.
:::
"""

ETAPES[3856] = r"""
## Question 1 : Les milliers complets

::: methode
Un carton, c'est un millier : on compte les milliers entiers.
:::

::: etape
$2\,507\,350=2\,507\times1\,000+350$, et $350<1\,000$.
:::

[IMAGE_2]

::: resultat
$2\,507$ cartons pleins ; $350$ brochures à part.
:::

::: attention À vérifier
Le chiffre des milliers vaut $7$ ; le nombre de milliers est $2\,507$.
:::

## Question 2 : Le carton suivant

::: methode
Ce qu'il faudrait, moins ce qu'on a.
:::

::: etape
$2\,508\times1\,000=2\,508\,000$ ; $2\,508\,000-2\,507\,350=650$.
:::

[IMAGE:tr3856_q2_corrige]

::: resultat
Il manque $650$ brochures.
:::

::: attention Erreur fréquente
Répondre $1\,000$ : il suffit de finir le dernier carton.
:::

## Question 3 : Un autre regroupement

::: methode
Vérifier le total, puis le reste.
:::

::: etape
$2\,506\,000+1\,350=2\,507\,350$ ; mais $1\,350$ brochures remplissent encore un carton.
:::

::: resultat
Total juste, rangement non terminé : $2\,507$ cartons et $350$ brochures.
:::

::: attention Erreur fréquente
S'arrêter au total : un reste doit être plus petit que $1\,000$.
:::

## Question 4 : Des cartons aux palettes

::: methode
Une palette, c'est $1\,000$ cartons : on compte les milliers de cartons.
:::

::: etape
$2\,507=2\times1\,000+507$ ; $1\,000\times1\,000=1\,000\,000$.
:::

[IMAGE_3]

::: resultat
$2$ palettes, $507$ cartons hors palette ; $1\,000\,000$ de brochures par palette.
:::

::: attention Erreur fréquente
Croire qu'une palette contient $1\,000$ brochures : elle contient $1\,000$ cartons.
:::

::: retenir
Le nombre de groupes de mille est le nombre de milliers ; le reste est plus petit que mille.
:::
"""

ETAPES[3861] = r"""
## Question 1 : Atteindre le nombre rond

::: methode
Le complément jusqu'au nombre rond.
:::

::: etape
$10\,000\,000-9\,999\,500=500$.
:::

[IMAGE:tr3861_q1_corrige]

::: resultat
Il manque $500$ visites.
:::

::: attention Erreur fréquente
Viser $9\,999\,999$ et trouver $499$ : dix millions, c'est un de plus.
:::

## Question 2 : Passer par dix millions

::: methode
Passer le cap, puis ajouter le reste.
:::

::: etape
$9\,999\,500+500=10\,000\,000$ ; $800-500=300$ ; $10\,000\,000+300=10\,000\,300$.
:::

[IMAGE_2]

::: resultat
$10\,000\,300$ visites.
:::

::: attention Erreur fréquente
Écrire « $9\,1000\,300$ » : une classe n'a jamais quatre chiffres.
:::

## Question 3 : Les entiers voisins

::: methode
Retirer $1$, puis ajouter $1$.
:::

::: etape
$10\,000\,300-1=10\,000\,299$ ; $10\,000\,300+1=10\,000\,301$.
:::

::: resultat
$10\,000\,299$ et $10\,000\,301$.
:::

::: attention Erreur fréquente
Retirer une centaine au lieu d'une unité : $10\,000\,200$.
:::

## Question 4 : Vérifier l'affirmation

::: methode
La longueur de l'écriture d'abord.
:::

::: etape
$7$ chiffres contre $8$. Puis $9\,999\,999+2=10\,000\,001$.
:::

[IMAGE_3]

::: resultat
Lina a tort : $9\,999\,999<10\,000\,001$ ; l'écart est $2$.
:::

::: attention À vérifier
Beaucoup de $9$ ne font pas un grand nombre : le nombre de chiffres décide.
:::

::: retenir
Passer par le nombre rond ; huit chiffres battent toujours sept chiffres.
:::
"""

ETAPES[3857] = r"""
## Question 1 : Construire le plus grand numéro

::: methode
Le plus grand chiffre au rang qui vaut le plus.
:::

::: etape
De gauche à droite : $9$, $8$, $5$, $2$, $1$, $0$.
:::

::: resultat
$985\,210$.
:::

::: attention Erreur fréquente
Placer le $0$ ailleurs qu'au bout : $985\,201<985\,210$.
:::

## Question 2 : Construire le plus petit numéro

::: methode
Le plus petit chiffre non nul d'abord, puis l'ordre croissant.
:::

::: etape
$1$, puis $0$, $2$, $5$, $8$, $9$.
:::

[IMAGE_2]

::: resultat
$102\,589$.
:::

::: attention À vérifier
$012\,589$ n'a que cinq chiffres utiles : jamais de $0$ en tête.
:::

## Question 3 : Contrôler les contraintes

::: methode
Vérifier la longueur et les cartes.
:::

::: etape
$1\,025\,890$ a sept chiffres et deux $0$.
:::

::: resultat
Tom ne respecte ni les six chiffres ni les cartes uniques.
:::

::: attention Erreur fréquente
Vérifier l'ordre des chiffres sans relire les contraintes.
:::

## Question 4 : Le plus grand numéro terminé par 5

::: methode
Placer le $5$ imposé, puis les autres du plus grand au plus petit.
:::

::: etape
$5$ aux unités ; avant lui : $9$, $8$, $2$, $1$, $0$.
:::

[IMAGE_3]

::: resultat
$982\,105$.
:::

::: attention Erreur fréquente
Répondre $985\,210$ : il ne se termine pas par $5$.
:::

::: retenir
Plus grand : chiffres décroissants. Plus petit : le plus petit chiffre non nul d'abord.
:::
"""

ETAPES[3860] = r"""
## Question 1 : Classer les collections

::: methode
Mêmes millions : les milliers, puis les unités simples.
:::

::: etape
$907<970<971$. A et C : $051<105$. B et D : $015<150$.
:::

[IMAGE:tr3860_q1_corrige]

::: resultat
C, A, B, D, E.
:::

::: attention À vérifier
À milliers égaux, on regarde les unités simples, zéros compris.
:::

## Question 2 : Lire et décomposer E

::: methode
Lire les trois classes ; cacher les trois derniers chiffres.
:::

::: etape
$$
\begin{aligned}
42\,971\,005&=42\times1\,000\,000\\
&\quad+971\times1\,000+5
\end{aligned}
$$
:::

::: resultat
« Quarante-deux millions neuf cent soixante et onze mille cinq » ; $42\,971$ milliers entiers.
:::

::: attention Erreur fréquente
Oublier le « et » de « soixante et onze ».
:::

## Question 3 : Encadrer et intercaler

::: methode
Encadrer au rang demandé ; vérifier les deux bornes.
:::

::: etape
$42\,907\,105=42\,900\,000+7\,105$. Entre C et A : $42\,907\,051<42\,907\,100<42\,907\,105$.
:::

::: resultat
$42\,900\,000<42\,907\,105<43\,000\,000$ ; par exemple $42\,907\,100$.
:::

::: attention Erreur fréquente
Encadrer entre $42\,000\,000$ et $43\,000\,000$ : c'est l'encadrement au million.
:::

## Question 4 : Une dernière graduation

::: methode
Écart ÷ nombre d'intervalles.
:::

::: etape
$500\,000\div5=100\,000$ ; $P$ : $42\,500\,000+300\,000=42\,800\,000$ ; $Q$ : un pas.
:::

[IMAGE_2]

::: resultat
Pas $100\,000$ ; $P$ : $42\,800\,000$ ; $Q$ au premier trait après $42\,500\,000$.
:::

::: attention Erreur fréquente
Diviser par les six traits : le pas serait faux.
:::

::: retenir
Des nombres proches se comparent classe par classe, depuis la gauche.
:::
"""

ALT = {
    "cours_lettres": "403 020 007 en trois classes : quatre cent trois millions, vingt mille, sept.",
    "cours_cacher": "24 306 081 dans le tableau ; les trois derniers chiffres cachés : 24 306 milliers et 81 unités.",
    "cours_valeur_555": "555 555 555 : le même chiffre 5 vaut 5, 5 000 ou 500 000 000 selon sa place.",
    "cours_zeros": "Neuf millions cinquante-deux : juste 9 000 052, faux 9 052.",
    "tr3846_enonce": "Tableau de numération : A 3 405 200, B 3 450 200, C 3 405 020, D 3 400 520, E 3 450 020.",
    "tr3854_enonce": "Le nombre à encadrer, N = 7 802 540, dans le tableau de numération.",
    "tr3843_q2_corrige": "206 045 018 : deux cent six millions, quarante-cinq mille, dix-huit ; 80 000 200 : quatre-vingts millions, rien, deux cents.",
    "tr3844_q3_corrige": "406 072 018 : les trois derniers chiffres à part ; 406 072 milliers et 18 unités.",
    "tr3845_q1_corrige": "12 345 006 dans le tableau : 12 millions, 345 mille, 6 unités.",
    "tr3846_q1_corrige": "9 987 654 a 7 chiffres et 10 000 000 en a 8 : 9 987 654 < 10 000 000.",
    "tr3854_q1_corrige": "Demi-droite de 7 000 000 à 8 000 000 ; 7 802 540 entre les deux.",
    "tr3856_q2_corrige": "De 2 507 350 à 2 508 000 : il manque 650 brochures.",
    "tr3861_q1_corrige": "De 9 999 500 à 10 000 000 : il manque 500 visites.",
    "tr3860_q1_corrige": "Collections rangées : C, A, B, D, E ; C avant A car 051 < 105.",
}
