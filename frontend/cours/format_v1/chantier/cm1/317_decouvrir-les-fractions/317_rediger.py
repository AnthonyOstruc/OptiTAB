from pathlib import Path
import re
D=Path(__file__).resolve().parent
def save(n,t): (D/n).write_text(t.strip()+'\n',encoding='utf8')
save('cours_318.txt',r'''
Titre: Découvrir les fractions

<!-- optitab:1 -->
::: objectifs
- Lire, écrire et représenter une fraction en précisant l'unité.
- Comprendre le numérateur et le dénominateur.
- Décomposer et recomposer une fraction, même supérieure à 1.
- Encadrer une fraction entre deux entiers consécutifs.
:::

## I. Partager une unité en parts égales

Une tablette entière sert d'**unité**. On la partage en six morceaux de même aire. Un morceau représente **un sixième** de tablette. Cinq de ces morceaux représentent **cinq sixièmes**, notés $\frac{5}{6}$.

[IMAGE_1]

::: definition Lire une fraction
Dans $\frac{5}{6}$, le **dénominateur**, 6, indique en combien de parts égales on partage une unité. Le **numérateur**, 5, indique combien de ces parts on prend. Le trait sépare les deux nombres : on ne lit pas « cinquante-six ».
:::

::: exemple Nommer les parts
$\frac{1}{2}$ se lit « un demi », $\frac{1}{3}$ « un tiers », $\frac{3}{4}$ « trois quarts » et $\frac{7}{10}$ « sept dixièmes ». On lit $\frac{11}{12}$ « onze douzièmes ». Le dénominateur est toujours non nul.
:::

::: attention Compter des morceaux ne suffit pas
Les parts doivent avoir la **même aire** pour un partage de surface, ou la **même longueur** pour un partage de bande. Dans le dessin suivant, le grand morceau colorié est une moitié, même s'il y a trois morceaux au total.
:::

[IMAGE_2]

Des parts de même aire peuvent avoir des formes différentes : dans le rectangle ci-dessous, le rectangle colorié et chacun des deux triangles représentent un tiers de l'unité.

[IMAGE_3]

## II. Compter plusieurs parts, même au-delà de 1

::: propriete Répéter une fraction unitaire
$\frac{7}{4}$, c'est **sept fois un quart de la même unité**. Une fraction est un nombre ; elle peut dépasser 1. Quatre quarts reconstituent une unité.

$$\frac{7}{4}=7\times\frac{1}{4}$$
:::

Avec treize cinquièmes, on remplit deux bandes entières et trois cinquièmes d'une troisième bande. Chaque bande entière représente la même unité.

[IMAGE_4]

::: methode Comparer à 1
- Si le numérateur est inférieur au dénominateur, la fraction est inférieure à 1.
- S'ils sont égaux, la fraction vaut 1.
- Si le numérateur est supérieur au dénominateur, la fraction est supérieure à 1.

Ainsi $\frac{2}{5}<1$, $\frac{5}{5}=1$ et $\frac{8}{5}>1$. Zéro cinquième s'écrit $\frac{0}{5}=0$.
:::

::: attention Garder la même unité
Dans une série de bandes, le dénominateur décrit le partage d'**une bande unité**, pas le nombre total de cases de toutes les bandes. Deux unités contiennent dix cinquièmes : $\frac{10}{5}=2$.
:::

## III. Décomposer et recomposer

::: methode Trouver les unités complètes
Pour décomposer $\frac{17}{6}$, chercher des paquets de six sixièmes. Deux paquets utilisent douze sixièmes ; il en reste cinq.

$17=2\times6+5$, donc $\frac{17}{6}=2+\frac{5}{6}$.

La fraction restante est inférieure à 1 : ici $5<6$.
:::

[IMAGE_5]

::: methode Revenir à une seule fraction
Pour écrire $3+\frac{2}{5}$ en cinquièmes, remplacer chaque unité par cinq cinquièmes. Trois unités font quinze cinquièmes ; on ajoute les deux cinquièmes.

$$3+\frac{2}{5}=\frac{17}{5}$$
:::

::: exemple Une fraction peut être un entier
Douze quarts font trois unités : $\frac{12}{4}=3$. Il ne reste aucune part après les trois paquets de quatre.
:::

## IV. Encadrer entre deux entiers consécutifs

Un encadrement indique entre quels **deux entiers voisins** se situe une fraction.

::: methode Utiliser des paquets complets
Pour $\frac{14}{5}$, dix cinquièmes font 2 et quinze cinquièmes font 3. Quatorze cinquièmes se trouvent entre ces deux quantités.

$$2<\frac{14}{5}<3$$
:::

[IMAGE_6]

La décomposition $\frac{14}{5}=2+\frac{4}{5}$ donne le même encadrement : deux unités sont complètes et la troisième ne l'est pas.

::: attention Cas d'un entier exact
$\frac{12}{4}$ vaut exactement 3 : écrire $3<\frac{12}{4}<4$ serait faux. On peut écrire $3\leq\frac{12}{4}<4$ ; le signe $\leq$ signifie « inférieur ou égal ».
:::

## V. Construire une longueur avec une bande unité

Pour construire une longueur de $\frac{7}{4}$ d'unité, plier une bande unité en quatre parts égales. Reporter une bande entière, puis trois quarts de la même bande. Les reports se touchent, sans espace ni superposition.

[IMAGE_7]

::: retenir
Préciser l'unité, vérifier l'égalité des parts, puis compter les parts prises. Pour dépasser 1, garder la même taille de part. Pour décomposer, former des unités complètes ; pour recomposer, écrire les unités avec le dénominateur demandé. Un encadrement utilise des entiers voisins.
:::
''')
save('fiche_256.txt',r'''
Titre: Découvrir les fractions

<!-- optitab:1 -->
::: retenir Lire et représenter
L'unité est le tout choisi. Dans $\frac{3}{5}$, 5 indique le partage en parts égales et 3 compte les parts prises : « trois cinquièmes ».
:::

[IMAGE_1]

::: methode Dépasser l'unité
Une unité fait cinq cinquièmes. Sept cinquièmes font une unité et deux cinquièmes : $\frac{7}{5}=1+\frac{2}{5}$. C'est aussi sept fois un cinquième.
:::

::: methode Décomposer, recomposer, encadrer
- $\frac{11}{4}=2+\frac{3}{4}$ : deux paquets de quatre, puis trois quarts.
- $2+\frac{3}{4}=\frac{11}{4}$ : huit quarts, puis trois quarts.
- $2<\frac{11}{4}<3$ : entre deux entiers consécutifs.
:::

::: attention
Parts égales et même unité ! Le dénominateur ne change pas quand on utilise plusieurs unités. Une fraction peut valoir un entier : $\frac{8}{4}=2$. Ne pas écrire un encadrement strict autour d'une valeur égale à une borne.
:::
''')

EX=[]
def q(title,method,steps,result):
 return '\n'.join(['## Question '+str(q.n)+' : '+title,'','::: methode',method,':::','']+sum((['::: etape '+h,t,':::',''] for h,t in steps),[])+['::: resultat',result,':::',''])
def ex(id,title,diff,statement,questions,answers,error):
 parts=[]
 for i,args in enumerate(questions,1): q.n=i;parts.append(q(*args))
 EX.append(f'=== {title}\nId: {id}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{statement.strip()}\n\nÉtapes:\n<!-- optitab:1 -->\n'+ '\n'.join(parts)+'\n::: attention Erreur fréquente\n'+error+'\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{i}. {a}' for i,a in enumerate(answers,1)))

ex(4362,'Découverte - Lire une surface partagée','easy',r'''
Le disque entier est l'unité. Ses secteurs ont tous la même aire ; certains sont bleus.

[IMAGE_1]

1. Écrire la fraction bleue, puis nommer son numérateur et son dénominateur.
2. Lire cette fraction en lettres. Écrire aussi « trois quarts » et « huit sixièmes » en chiffres.
3. Quelle fraction du disque n'est pas colorée ? Justifier avec le nombre de secteurs.
''',[
('Identifier le partage',"Compter toutes les parts égales, puis seulement les parts bleues.",[("Deux nombres",r"Le disque comporte huit secteurs égaux et trois sont bleus. Chaque secteur vaut $\frac{1}{8}$ du disque.\n\n[IMAGE_2]".replace(r'\n','\n'))],r'La fraction bleue est $\frac{3}{8}$ : numérateur 3, dénominateur 8.'),
('Lire et écrire',"Le nom des parts donne le dénominateur ; leur nombre donne le numérateur.",[("Des noms particuliers",r'$\frac{3}{8}$ se lit « trois huitièmes ». « Quarts » indique un partage en quatre et « sixièmes » un partage en six.')],r'Trois huitièmes ; $\frac{3}{4}$ ; $\frac{8}{6}$.'),
('Compter les parts restantes',"Le partage reste le même pour la zone non colorée.",[("Secteurs blancs",r'Il reste $8-3=5$ secteurs. Chacun vaut encore un huitième de disque.')],r'$\frac{5}{8}$ du disque ne sont pas colorés.')],
[r'$\frac{3}{8}$ ; numérateur 3, dénominateur 8.',r'Trois huitièmes ; $\frac{3}{4}$ et $\frac{8}{6}$.',r'$\frac{5}{8}$.'],"Ne pas inverser 3 et 8 : huit décrit le partage de l'unité, trois compte les parts bleues.")

ex(4363,'Découverte - Colorier et compter des cinquièmes','easy',r'''
Chaque bande entière est une unité identique. Les cinq cases d'une bande sont égales.

[IMAGE_1]

1. Reproduire la première bande et colorier $\frac{2}{5}$ de sa surface.
2. Sur la seconde bande, colorier la même fraction à d'autres places. La quantité coloriée change-t-elle ?
3. Quelle fraction reste blanche sur chaque bande ? Combien de cases faut-il encore colorier pour la remplir ?
''',[
('Suivre le numérateur',"Le dénominateur donne les cinq cases ; le numérateur demande d'en prendre deux.",[("Coloriage",'On colorie deux cases entières de la première bande. Chaque case représente un cinquième.')],r'Deux cases sur cinq représentent $\frac{2}{5}$.'),
('Changer les places',"Comparer les aires des cases, pas leur position.",[("Un autre choix",'On peut choisir, par exemple, les deuxième et cinquième cases de la seconde bande. Deux cases égales à celles de la première donnent la même aire.\n\n[IMAGE_2]')],r'Non : les deux coloriages représentent $\frac{2}{5}$ de la même unité.'),
('Compléter une unité',"Compter les cases encore blanches parmi les cinq.",[("Trois manquantes",r'$5-2=3$. Il reste trois cases, donc trois cinquièmes de bande.')],r'Il reste $\frac{3}{5}$ ; il faut colorier trois cases.')],
[r'Deux cases sur cinq.',r'Non : même fraction $\frac{2}{5}$.',r'$\frac{3}{5}$ ; trois cases.'],"On compte des cases de même aire ; leur emplacement ne change pas la fraction.")

ex(4365,'Découverte - Vérifier que les parts sont égales','easy',r'''
Le rectangle entier est l'unité. Il est découpé en trois morceaux : une grande zone bleue et deux petits rectangles blancs.

[IMAGE_1]

1. Peut-on dire que la zone bleue représente un tiers parce qu'un morceau sur trois est bleu ? Expliquer.
2. Quelle fraction du rectangle représente la zone bleue ? Et chaque petit rectangle blanc ?
3. Ajouter un seul trait pour obtenir quatre parts de même aire. Quelle fraction représentent alors les deux parts bleues réunies ?
''',[
('Contrôler les aires',"Avant de compter des parts, vérifier qu'elles sont égales.",[("Une grande part",'La zone bleue occupe autant de place que les deux petits rectangles blancs réunis. Les trois morceaux ne sont donc pas égaux.')],'Non : un partage en tiers exige trois parts de même aire.'),
('Reconnaître des moitiés et des quarts',"La séparation centrale donne deux moitiés ; la moitié droite est partagée en deux.",[("Deux tailles",r'La zone bleue couvre une moitié. Chaque petit rectangle blanc couvre la moitié de cette moitié, donc un quart.')],r'Bleu : $\frac{1}{2}$ ; chaque petit rectangle blanc : $\frac{1}{4}$.'),
('Créer un partage équitable',"Couper la grande part en deux rectangles égaux aux petits.",[("Le trait ajouté",'On ajoute une séparation verticale au milieu de la zone bleue. Le rectangle entier contient maintenant quatre rectangles de même aire.\n\n[IMAGE_2]')],r'Les deux quarts bleus représentent $\frac{2}{4}=\frac{1}{2}$.')],
['Non : les trois parts ne sont pas égales.',r'$\frac{1}{2}$ ; $\frac{1}{4}$.',r'Couper la zone bleue en deux : $\frac{2}{4}=\frac{1}{2}$.'],"Le nombre de morceaux ne donne le dénominateur que si ces morceaux ont la même aire.")

ex(4366,'Entraînement - Dépasser une unité','medium',r'''
Chaque bande entière représente la même unité, partagée en quatre parts égales.

[IMAGE_1]

1. Combien de quarts sont bleus ? Écrire la fraction et l'écrire comme plusieurs fois un quart.
2. Décomposer cette fraction en un entier et une fraction inférieure à 1.
3. Sans division posée, comparer à 1 : $\frac{9}{8}$, $\frac{5}{6}$, $\frac{12}{12}$ et $\frac{20}{19}$. Expliquer la règle.
''',[
('Compter des quarts',"Le dénominateur reste quatre, même avec plusieurs bandes.",[("Toutes les parts bleues",r'Il y a quatre quarts sur la première bande, quatre sur la deuxième et un sur la troisième : $4+4+1=9$.')],r'$\frac{9}{4}=9\times\frac{1}{4}$.'),
('Former des unités complètes',"Regrouper quatre quarts pour chaque unité.",[("Deux paquets",'Huit quarts font deux unités. Il reste un quart.\n\n[IMAGE_2]')],r'$\frac{9}{4}=2+\frac{1}{4}$.'),
('Comparer les deux nombres de la fraction',"Un numérateur supérieur au dénominateur indique plus d'une unité.",[("Quatre cas",r'$9>8$ et $20>19$ : ces deux fractions dépassent 1. Comme $5<6$, cinq sixièmes sont inférieurs à 1. Douze douzièmes reconstituent une unité.')],r'$\frac{9}{8}>1$ ; $\frac{5}{6}<1$ ; $\frac{12}{12}=1$ ; $\frac{20}{19}>1$.')],
[r'$\frac{9}{4}=9\times\frac{1}{4}$.',r'$2+\frac{1}{4}$.',r'$\frac{9}{8}>1$ ; $\frac{5}{6}<1$ ; $\frac{12}{12}=1$ ; $\frac{20}{19}>1$.'],"Le dénominateur est le nombre de parts d'une seule unité : neuf quarts ne deviennent pas neuf douzièmes.")

ex(4368,'Entraînement - Passer des unités aux fractions','medium',r'''
La bande unité est partagée en cinq parts égales.

[IMAGE_1]

1. Écrire $3+\frac{2}{5}$ comme une seule fraction. Représenter cette quantité avec les bandes.
2. Décomposer $\frac{23}{6}$ en un entier et une fraction inférieure à 1. Vérifier en recomposant.
3. Donner les valeurs de $\frac{15}{5}$ et de $\frac{0}{5}$. Expliquer pourquoi il ne reste aucune part dans ces deux cas.
''',[
('Transformer les unités',"Chaque unité devient cinq cinquièmes.",[("Quinze, puis deux",r'Trois unités font $3\times5=15$ cinquièmes. On en ajoute deux : $15+2=17$.'+'\n\n[IMAGE_2]')],r'$3+\frac{2}{5}=\frac{17}{5}$.'),
('Regrouper par six',"Chercher les paquets complets de six, puis le reste.",[("Trois unités",r'$23=3\times6+5$. Il y a trois unités complètes et cinq sixièmes. La fraction restante est inférieure à 1 car $5<6$.'),("Retour",r'Trois unités font dix-huit sixièmes ; $18+5=23$. On retrouve $\frac{23}{6}$.')],r'$\frac{23}{6}=3+\frac{5}{6}$.'),
('Reconnaître un entier',"Si les paquets sont complets, le reste vaut zéro.",[("Quinze parts ou aucune",r'Quinze cinquièmes font trois paquets de cinq : $15=3\times5$. Zéro cinquième signifie que l’on ne prend aucune part.')],r'$\frac{15}{5}=3$ et $\frac{0}{5}=0$.')],
[r'$\frac{17}{5}$.',r'$3+\frac{5}{6}$.',r'3 et 0.'],r'Ne pas écrire $3+\frac{2}{5}=\frac{5}{5}$ : les trois unités représentent quinze cinquièmes, pas trois cinquièmes.')

ex(4369,'Entraînement - Trouver deux entiers voisins','medium',r'''
Une unité est représentée par une bande divisée en quarts.

[IMAGE_1]

1. Décomposer $\frac{11}{4}$, puis l'encadrer strictement entre deux entiers consécutifs.
2. Encadrer de même $\frac{17}{5}$ et $\frac{16}{3}$ en justifiant les paquets complets.
3. Inès écrit « $3<\frac{12}{4}<4$ ». Est-ce vrai ? Donner la valeur exacte et un encadrement correct avec $\leq$ et $<$.
''',[
('Compter les unités pleines',"Former des paquets de quatre quarts.",[("Deux unités et trois quarts",r'$11=2\times4+3$. Ainsi $\frac{11}{4}=2+\frac{3}{4}$ : c’est plus que 2, mais moins que 3.'+'\n\n[IMAGE_2]')],r'$2<\frac{11}{4}<3$.'),
('Changer le partage',"Utiliser les multiples du dénominateur voisins du numérateur.",[("Cinquièmes",r'$15=3\times5$ et $20=4\times5$. Dix-sept cinquièmes se situent entre trois et quatre unités.'),("Tiers",r'$15=5\times3$ et $18=6\times3$. Seize tiers se situent entre cinq et six unités.')],r'$3<\frac{17}{5}<4$ et $5<\frac{16}{3}<6$.'),
('Respecter une égalité à la borne',"Vérifier si les parts remplissent exactement des unités.",[("Douze quarts",r'$12=3\times4$, donc $\frac{12}{4}=3$. Le signe strict $<$ ne convient pas entre deux valeurs égales.')],r'La proposition est fausse. On écrit $3\leq\frac{12}{4}<4$.')],
[r'$\frac{11}{4}=2+\frac{3}{4}$ ; entre 2 et 3.',r'$3<\frac{17}{5}<4$ ; $5<\frac{16}{3}<6$.',r'Faux : $\frac{12}{4}=3$ ; $3\leq\frac{12}{4}<4$.'],"Des entiers consécutifs se suivent : 2 et 4 ne conviennent pas pour l'encadrement demandé.")

ex(4370,'Problème - Partager sept galettes','hard',r'''
Quatre enfants se partagent équitablement sept galettes identiques. On peut découper les galettes.

[IMAGE_1]

1. Donner d'abord une galette entière à chaque enfant. Combien de galettes reste-t-il ?
2. Partager les galettes restantes pour que les quatre enfants reçoivent la même quantité. Quelle fraction de galette chacun reçoit-il en plus ?
3. Écrire la part totale de chaque enfant de deux façons et vérifier que les sept galettes ont toutes été distribuées.
''',[
('Distribuer des unités entières',"Servir une galette à chacun des quatre enfants.",[("Les premières galettes",r'On distribue quatre galettes. Il reste $7-4=3$ galettes.')],'Il reste trois galettes.'),
('Couper équitablement le reste',"Partager chacune des trois galettes en quatre parts égales.",[("Douze quarts",r'Les trois galettes donnent $3\times4=12$ quarts. Chaque enfant en reçoit $12\div4=3$.'+'\n\n[IMAGE_2]')],r'Chaque enfant reçoit encore $\frac{3}{4}$ de galette.'),
('Réunir la part individuelle',"Compter une galette entière comme quatre quarts.",[("Deux écritures",r'Une galette et trois quarts font sept quarts : $1+\frac{3}{4}=\frac{7}{4}$.'),("Vérifier le total",r'Les quatre enfants reçoivent en tout $4\times7=28$ quarts. Sept galettes contiennent aussi $7\times4=28$ quarts.')],r'Chaque enfant reçoit $\frac{7}{4}=1+\frac{3}{4}$ de galette ; tout est distribué.')],
['Trois galettes.',r'$\frac{3}{4}$ de galette en plus.',r'$\frac{7}{4}=1+\frac{3}{4}$ de galette chacun.'],"Une part individuelle peut dépasser une galette : le nombre de galettes entières disponibles ne limite pas la fraction à 1.")

ex(4373,'Problème - Peindre le quart d’une frise','hard',r'''
Une frise est constituée de vingt carreaux carrés identiques. La frise entière est l'unité. On veut en peindre un quart.

[IMAGE_1]

1. Partager la frise en quatre groupes de même taille. Combien de carreaux contient un groupe ?
2. Combien de carreaux faut-il peindre ? Quelle fraction de la frise représente un seul carreau ?
3. Combien de carreaux restent blancs ? Écrire la fraction blanche en vingtièmes, puis en quarts, et expliquer pourquoi les deux écritures désignent la même quantité.
''',[
('Former quatre groupes',"Répartir les vingt carreaux équitablement.",[("Un groupe",r'$20\div4=5$. On peut entourer quatre groupes de cinq carreaux.')],'Chaque groupe contient cinq carreaux.'),
('Prendre un seul groupe',"Un quart est un des quatre groupes égaux.",[("Peindre",r'Il faut peindre cinq carreaux. Un carreau est une des vingt parts égales de la frise : il vaut $\frac{1}{20}$ de la frise.'+'\n\n[IMAGE_2]')],r'Cinq carreaux ; chaque carreau représente $\frac{1}{20}$ de la frise.'),
('Nommer la même zone de deux façons',"Compter les carreaux blancs, puis les groupes blancs.",[("Deux partages",r'Il reste $20-5=15$ carreaux, soit quinze vingtièmes. Ce sont les trois groupes non peints sur les quatre groupes égaux, donc trois quarts.')],r'$\frac{15}{20}=\frac{3}{4}$ de la frise restent blancs.')],
['Cinq carreaux par groupe.',r'Cinq carreaux ; $\frac{1}{20}$ par carreau.',r'Quinze carreaux ; $\frac{15}{20}=\frac{3}{4}$.'],"Le quart de la frise ne signifie pas quatre carreaux : il faut former quatre groupes égaux.")

ex(4376,'Problème - Choisir le tout de référence','hard',r'''
Deux plaques sont faites de carreaux carrés tous identiques. La petite plaque A contient deux carreaux ; la grande plaque B en contient douze. Chaque plaque entière sert d'unité pour la fraction qui la concerne.

[IMAGE_1]

1. Combien de carreaux représente la moitié de A ? Et le quart de B ?
2. Comparer les deux portions obtenues. Peut-on affirmer que la moitié d'une plaque est toujours plus grande que le quart d'une autre plaque ?
3. Si les deux fractions concernent la même plaque B, quelle portion est la plus grande : sa moitié ou son quart ? Justifier en carreaux.
''',[
('Partager chaque plaque',"Utiliser le nombre de carreaux de la plaque concernée.",[("Deux calculs",r'Pour A : $2\div2=1$ carreau. Pour B : $12\div4=3$ carreaux.'+'\n\n[IMAGE_2]')],'La moitié de A vaut un carreau ; le quart de B vaut trois carreaux.'),
('Comparer avec la même petite unité',"Les carreaux identiques permettent de comparer les aires.",[("Trois contre un",'Trois carreaux couvrent plus de surface qu’un seul. Ici, le quart de B est plus grand que la moitié de A.')],'Non : tout dépend de la taille des plaques entières.'),
('Garder un même tout',"Sur B, compter les carreaux pour les deux fractions.",[("La même plaque",r'La moitié de B contient $12\div2=6$ carreaux. Son quart contient trois carreaux. Six carreaux couvrent plus d’aire que trois.')],r'Pour la même plaque, la moitié est plus grande que le quart : $\frac{1}{2}>\frac{1}{4}$.')],
['Un carreau ; trois carreaux.','Le quart de B est plus grand ; la comparaison dépend du tout.',r'Sur B : six contre trois, donc $\frac{1}{2}>\frac{1}{4}$.'],"Comparer les fractions d'un même tout et comparer les aires de portions de touts différents sont deux questions différentes.")

ex(4374,'Synthèse - Construire puis nommer une longueur','hard',r'''
Une bande entière sert d'unité de longueur ; elle est pliée en quatre parts égales. On veut construire un ruban de longueur $5+\frac{3}{4}$ unités. Le modèle ci-dessous montre seulement la bande unité.

[IMAGE_1]

1. Expliquer comment construire le ruban par reports de la bande unité et de ses quarts, sans trou ni superposition.
2. Écrire la longueur du ruban comme une seule fraction. L'écrire aussi comme plusieurs fois un quart d'unité.
3. Encadrer cette longueur entre deux entiers consécutifs. Noé propose $\frac{8}{4}$ ; expliquer ce qu'il a oublié.
''',[
('Reporter une unité puis des quarts',"Juxtaposer cinq bandes entières, puis trois quarts de la même bande.",[("Construction",'Tracer un départ, reporter cinq fois la bande unité bout à bout, puis trois de ses quarts. Garder la taille de la bande et celle des quarts. Le schéma est un modèle : les mesures sur écran ne sont pas des centimètres.\n\n[IMAGE_2]')],'Cinq reports entiers, puis trois quarts d’unité.'),
('Tout compter en quarts',"Chaque unité entière contient quatre quarts.",[("Vingt puis trois",r'Cinq unités font $5\times4=20$ quarts. Avec les trois derniers quarts : $20+3=23$.')],r'$5+\frac{3}{4}=\frac{23}{4}=23\times\frac{1}{4}$.'),
('Situer et contrôler',"Cinq unités sont complètes ; la sixième ne l'est pas.",[("Deux voisins",r'Il y a plus que cinq unités et moins que six : $5<\frac{23}{4}<6$.'),("L’oubli",r'Noé a fait $5+3=8$ comme si cinq unités étaient cinq quarts. Or cinq unités font vingt quarts.')],r'$5<\frac{23}{4}<6$ ; il fallait convertir les unités en quarts.')],
['Cinq bandes entières puis trois quarts.',r'$\frac{23}{4}=23\times\frac{1}{4}$.',r'$5<\frac{23}{4}<6$ ; cinq unités font vingt quarts.'],"Ne pas ajouter directement des unités et un nombre de quarts ; commencer par exprimer toutes les longueurs en quarts.")

save('exercices.txt','\n\n===\n\n'.join(EX)+'\n\n===')
save('exercices_retires.txt','''4364 # Vocabulaire intégré à 4362.
4367 # Décomposition intégrée à 4366 et 4368.
4371 # Fractions entières intégrées à 4368 ; comparaison à 1 dans 4366.
4372 # Réunion et retrait de parts repris dans 318, utiliser les fractions.
4375 # Comparaisons à 1 intégrées à 4366.''')
