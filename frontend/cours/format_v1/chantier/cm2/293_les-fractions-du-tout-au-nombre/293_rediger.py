# -*- coding: utf-8 -*-
"""Rédaction locale originale de la notion 293 ; aucune connexion à la base."""
from pathlib import Path
import json,re
D=Path(__file__).resolve().parent
def write(name,s): (D/name).write_text(s.strip()+'\n',encoding='utf-8')
write('cours_294.txt',r'''
Titre: Les fractions, du tout au nombre

<!-- optitab:1 -->
::: objectifs
- Lire, écrire et représenter une fraction en choisissant l'unité.
- Mesurer une longueur avec des fractions de l'unité.
- Passer d'une fraction à un entier et une fraction, et revenir en arrière.
- Encadrer, lire et placer des fractions sur une demi-droite graduée.
:::

## I. Partager une unité en parts égales

Pour décorer un carnet, Mila utilise une bande. **La bande entière est l'unité.** Elle la partage en huit morceaux de même longueur, puis en colorie cinq.

[IMAGE_1]

::: definition Une fraction
Une part vaut **un huitième**, noté $\dfrac18$. Cinq de ces parts représentent **cinq huitièmes**, noté $\dfrac58$.

Dans $\dfrac58$ :
- le nombre du bas, $8$, est le **dénominateur** : il indique en combien de parts égales on partage **une unité** ;
- le nombre du haut, $5$, est le **numérateur** : il compte les parts prises.
:::

::: methode Lire et écrire
On lit d'abord le numérateur, puis le nom des parts : $\dfrac37$ se lit « trois septièmes » ; $\dfrac{11}{12}$, « onze douzièmes ».

Noms particuliers : $\dfrac12$ = un demi ; $\dfrac13$ = un tiers ; $\dfrac14$ = un quart ; $\dfrac34$ = trois quarts.
:::

::: attention Deux vérifications indispensables
Les parts doivent avoir **la même taille**. Trois morceaux parmi cinq ne représentent pas forcément $\dfrac35$ si les morceaux sont inégaux.

Il faut aussi préciser **l'unité**. La même petite bande peut être une moitié d'une unité courte ou un quart d'une unité deux fois plus longue.
:::

## II. Une fraction peut dépasser une unité

On peut prendre des parts dans plusieurs bandes identiques. Chacune représente toujours **la même unité**, partagée de la même façon.

[IMAGE_2]

::: exemple Treize cinquièmes
On a pris $13$ parts qui valent chacune $\dfrac15$ d'unité. On remplit deux unités, soit $2\times5=10$ cinquièmes ; il reste $13-10=3$ cinquièmes.

$$\dfrac{13}{5}=2+\dfrac35$$
:::

::: propriete Se repérer par rapport à un
Pour un dénominateur non nul :
- numérateur plus petit que dénominateur : fraction inférieure à $1$ ;
- numérateur égal au dénominateur : fraction égale à $1$ ;
- numérateur plus grand que dénominateur : fraction supérieure à $1$.

Ainsi, $\dfrac45<1$, $\dfrac55=1$ et $\dfrac{13}{5}>1$.
:::

::: exemple Une fraction égale à un entier
$\dfrac{15}{5}=3$, car $15=3\times5$ : trois groupes complets de cinq cinquièmes. De même, $\dfrac06=0$ : aucune part prise.
:::

## III. Décomposer et recomposer

::: methode Fraction vers entier et fraction
1. Chercher combien de groupes complets du dénominateur on peut faire dans le numérateur.
2. Compter les parts restantes : il doit en rester **moins que dans une unité**.
3. Garder le même dénominateur pour ces parts.
:::

::: exemple
$26=3\times7+5$, avec $5<7$.

$$\dfrac{26}{7}=3+\dfrac57$$
Les trois unités entières contiennent $21$ septièmes ; les cinq parts restantes valent $\dfrac57$.
:::

::: methode Entier et fraction vers une fraction
Transformer chaque unité entière en autant de parts que l'indique le dénominateur, puis ajouter les parts restantes.
:::

::: exemple
Pour $2+\dfrac49$, deux unités font $2\times9=18$ neuvièmes. Avec les quatre autres, cela fait $18+4=22$ neuvièmes.

$$2+\dfrac49=\dfrac{22}{9}$$
:::

::: attention On compte des parts de même taille
On ne fait pas $2+4=6$ pour obtenir le numérateur : les deux unités contiennent chacune **neuf** neuvièmes.
:::

## IV. Encadrer par deux entiers consécutifs

::: definition
Deux entiers sont **consécutifs** si le second est le suivant du premier, comme $3$ et $4$.
:::

::: methode
Décomposer la fraction. Si une fraction non nulle reste après les unités complètes, le nombre est entre cet entier et le suivant.
:::

::: exemple
$\dfrac{26}{7}=3+\dfrac57$ et $0<\dfrac57<1$, donc :

$$3<\dfrac{26}{7}<4$$

Autre vérification : $3\times7=21$ et $4\times7=28$ ; $26$ est entre $21$ et $28$.
:::

::: attention Si la fraction est un entier
$\dfrac{21}{7}=3$ est exactement sur $3$. On peut écrire $3\leq\dfrac{21}{7}<4$ ; on ne doit pas écrire une inégalité stricte entre $3$ et cette fraction. Le symbole $\leq$ signifie « inférieur ou égal à ».
:::

## V. Les fractions sont des nombres

Sur une demi-droite graduée, l'intervalle de $0$ à $1$ représente une unité. On peut le partager en parts égales et poursuivre le même pas au-delà de $1$.

[IMAGE_3]

::: methode Lire ou placer une fraction
1. Repérer une unité entre deux entiers consécutifs.
2. Compter ses **intervalles égaux** : six intervalles donnent des sixièmes.
3. Pour lire un point, compter les sixièmes depuis $0$, ou partir d'un entier connu.
4. Pour placer une fraction, avancer du nombre de parts indiqué par le numérateur depuis $0$.
:::

::: exemple
$A$ est au huitième pas de $\dfrac16$ depuis $0$ : il repère $\dfrac86=1+\dfrac26$.

Pour placer $B$ au nombre $2+\dfrac16=\dfrac{13}{6}$, partir de $2$ puis avancer d'un sixième.
:::

### Quand le zéro n'est pas visible

[IMAGE_4]

::: exemple
Cette portion montre l'intervalle de $4$ à $5$, partagé en quatre intervalles. Un pas vaut $\dfrac14$.

$C$ est au troisième pas après $4$ : il repère $4+\dfrac34=\dfrac{19}{4}$. On compte les quarts **à partir de 4**, et non comme si le premier trait était zéro.
:::

::: attention Les traits ne sont pas les intervalles
Cinq traits délimitent quatre intervalles. C'est le nombre d'intervalles **dans une unité** qui donne le dénominateur, pas le nombre de traits sur toute la figure.
:::

## VI. Mesurer une longueur

Une longueur n'est pas toujours un nombre entier d'unités. On peut partager l'unité de longueur pour mesurer ce qui dépasse.

[IMAGE_5]

::: methode Reporter une unité puis une de ses fractions
1. Choisir et garder la même unité de longueur $u$.
2. Reporter des unités complètes sans trou ni chevauchement.
3. Partager l'unité pour mesurer le morceau restant.
:::

::: exemple
Le segment mesure une unité et trois quarts d'unité. Une unité contient quatre quarts : $4+3=7$ quarts.

$$AB=\dfrac74\,u=\left(1+\dfrac34\right)u$$
On n'a pas besoin de connaître sa longueur en centimètres : on mesure avec l'unité $u$ donnée.
:::

::: retenir
- Je choisis l'unité et je vérifie que les parts sont égales.
- Le dénominateur décrit une unité ; le numérateur compte les parts prises, même au-delà de $1$.
- Je regroupe les parts en unités complètes pour décomposer et encadrer.
- Sur une graduation, je repère l'unité avant de compter les intervalles.
- Une fraction peut représenter une partie d'un tout, une mesure ou un nombre.
:::
''')
write('fiche_232.txt',r'''
Titre: Les fractions, du tout au nombre

<!-- optitab:1 -->
::: retenir Comprendre une fraction
Dans $\dfrac58$ : $8$ parts **égales dans une unité**, $5$ parts prises. Lecture : « cinq huitièmes ». Noms particuliers : demi, tiers, quart.

$\dfrac58<1$ ; $\dfrac88=1$ ; $\dfrac{13}{8}>1$.
:::

::: methode Regrouper les parts
$13=2\times5+3$, donc $\dfrac{13}{5}=2+\dfrac35$.

Dans l'autre sens : $2\times5+3=13$, donc $2+\dfrac35=\dfrac{13}{5}$.

Une fraction est un entier quand il ne reste aucune part : $\dfrac{15}{5}=3$.
:::

::: methode Encadrer et graduer
$\dfrac{13}{5}=2+\dfrac35$, donc $2<\dfrac{13}{5}<3$.

Sur une demi-droite, cinq intervalles égaux **par unité** donnent des cinquièmes. Partir de $2$ et avancer de trois pas place $2+\dfrac35$.

[IMAGE_1]
:::

::: retenir Mesurer
Une unité et trois quarts d'unité font $\dfrac74$ d'unité. On garde la même unité et la même taille de part.
:::

::: attention Mes vérifications
Parts égales ; unité identifiée ; intervalles comptés entre deux entiers consécutifs. Le premier trait visible n'est pas toujours zéro. Une fraction peut dépasser $1$ ; si elle vaut un entier, je garde l'égalité.
:::
''')

EX=[]
def q(n,t,m,etapes,res):
    s=f'## Question {n} : {t}\n\n::: methode\n{m}\n:::\n\n'
    for titre,texte in etapes:s+=f'::: etape {titre}\n{texte}\n:::\n\n'
    return s+f'::: resultat\n{res}\n:::\n'
def ex(id,t,d,eno,questions,attention,sol):
    EX.append(f'=== {t}\nId: {id}\nDifficulté: {d}\n\nÉnoncé:\n<!-- optitab:1 -->\n{eno}\n\nÉtapes:\n<!-- optitab:1 -->\n'+ '\n'.join(questions)+f'\n::: attention À vérifier\n{attention}\n:::\n\nSolution:\n<!-- optitab:1 -->\n{sol}\n\n===')

ex(3885,'Découverte - Une bande, des parts et des mots','easy',r'''
Chaque bande entière représente une unité. Les parts de la bande A ont la même longueur.

[IMAGE_1]

1. Quelle fraction de A est colorée ? Nommer le numérateur et le dénominateur et expliquer leur rôle.
2. Écrire en lettres $\dfrac34$ et $\dfrac{7}{12}$ ; écrire en chiffres « cinq sixièmes ».
3. Recopier la bande B, partagée en six parts égales, et colorier $\dfrac56$ de l'unité.
''',[
q(1,'Lire la bande A','On compte toutes les parts égales de l’unité, puis les parts colorées.', [('Compter',r'La bande entière contient $8$ parts égales ; $5$ sont colorées. Chaque part vaut $\dfrac18$ de cette bande.'),('Voir la lecture',r'[IMAGE_2]')],r'$\dfrac58$ : numérateur $5$ (parts prises), dénominateur $8$ (parts égales dans une unité).'),
q(2,'Lire et écrire','Le haut se lit comme un nombre ; le bas donne le nom des parts.', [('Nommer les parts',r'Pour $4$, on dit « quarts ». Pour $12$, on dit « douzièmes ». « Sixièmes » indique le dénominateur $6$ ; « cinq » donne le numérateur $5$.')],r'« Trois quarts » ; « sept douzièmes » ; $\dfrac56$.'),
q(3,'Colorier la bande B','Cinq sixièmes, ce sont cinq des six parts égales de l’unité.', [('Colorier sans changer l’unité',r'On colorie $5$ cases sur les $6$ de B. Il reste $6-5=1$ case blanche.'),('Le coloriage',r'[IMAGE_3]')],r'$5$ cases coloriées sur $6$.')],r'Le dénominateur compte toutes les parts de l’unité, y compris celles qui restent blanches.',r'''1. $\dfrac58$ ; numérateur $5$, dénominateur $8$.
2. Trois quarts ; sept douzièmes ; $\dfrac56$.
3. Cinq cases sur six.''')

ex(3886,'Découverte - Regrouper des quarts','easy',r'''
Chaque bande représente la même unité, partagée en quatre parts égales.

[IMAGE_1]

1. Écrire la fraction représentée par toutes les parts colorées. Est-elle inférieure ou supérieure à $1$ ?
2. Combien d'unités complètes peut-on former ? Écrire la fraction comme un entier plus une fraction inférieure à $1$.
3. Dessiner deux bandes identiques partagées en quarts et représenter $\dfrac74$ d'unité.
''',[
q(1,'Compter tous les quarts','Chaque bande est une unité : quatre parts font un entier.', [('Compter les parts colorées',r'On compte $4$ parts dans la première bande, $4$ dans la deuxième et $3$ dans la troisième : $4+4+3=11$ quarts.')],r'$\dfrac{11}{4}>1$ : la quantité dépasse une bande entière.'),
q(2,'Former des unités','On fait des groupes de quatre quarts.', [('Faire deux groupes',r'$2\times4=8$ quarts forment deux unités. Il reste $11-8=3$ quarts, et $3<4$.'),('La décomposition',r'[IMAGE_2]')],r'$\dfrac{11}{4}=2+\dfrac34$.'),
q(3,'Dessiner sept quarts','On remplit une unité, puis les quarts restants.', [('Préparer le dessin',r'Une bande pleine utilise $4$ quarts. Il en reste $7-4=3$ : on colorie trois cases de la deuxième bande.'),('Le dessin complété',r'[IMAGE_3]')],r'$\dfrac74=1+\dfrac34$ : une bande pleine et trois quarts d’une autre.')],r'Le $4$ ne compte pas les trois bandes dessinées : il compte les parts égales dans UNE bande.',r'''1. $\dfrac{11}{4}>1$.
2. $2+\dfrac34$.
3. Une bande pleine et trois quarts de la suivante.''')

ex(3889,'Découverte - Lire et placer des quarts','easy',r'''
La demi-droite ci-dessous est graduée régulièrement.

[IMAGE_1]

1. Combien d'intervalles y a-t-il entre $0$ et $1$ ? Quelle est la valeur d'un pas ?
2. Quel nombre le point $A$ repère-t-il ? Donner une fraction, puis un entier plus une fraction inférieure à $1$.
3. Recopier la figure et placer $B$ au nombre $\dfrac94$ et $C$ au nombre $2+\dfrac34$.
''',[
q(1,'Trouver le pas','On étudie une seule unité entre deux entiers consécutifs.', [('Compter les intervalles',r'Entre $0$ et $1$, il y a quatre intervalles égaux. Chacun représente un quart d’unité.')],r'Un pas vaut $\dfrac14$.'),
q(2,'Lire A','On compte les quarts depuis zéro, puis on forme une unité.', [('Compter puis regrouper',r'$A$ est au cinquième pas : il repère $\dfrac54$. Comme $5=1\times4+1$, on a une unité et un quart.')],r'$A$ repère $\dfrac54=1+\dfrac14$.'),
q(3,'Placer B et C','On part de l’entier $2$ puis on ajoute les quarts restants.', [('Placer B',r'$9=2\times4+1$, donc $\dfrac94=2+\dfrac14$. $B$ est au premier trait après $2$.'),('Placer C',r'$C$ est au troisième trait après $2$ : $2+\dfrac34=\dfrac{11}{4}$.'),('La demi-droite complétée',r'[IMAGE_2]')],r'$B$ au premier pas après $2$ ; $C$ au troisième.')],r'On compte les espaces entre les traits : cinq traits de $0$ à $1$ forment quatre intervalles.',r'''1. Quatre intervalles ; pas $\dfrac14$.
2. $\dfrac54=1+\dfrac14$.
3. $B$ : $\dfrac94$ ; $C$ : $\dfrac{11}{4}$.''')

ex(3892,'Entraînement - Vérifier le partage et choisir l’unité','medium',r'''
On considère les bandes ci-dessous. A et B ont la même longueur. En bas, les unités $u$ et $v$ sont partagées en parts égales.

[IMAGE_1]

1. Tom dit que la partie colorée de la bande A représente $\dfrac35$ de A, car trois morceaux sur cinq sont colorés. A-t-il raison ?
2. Quelle fraction de la bande B est colorée ? Expliquer ce qui rend la lecture possible.
3. La partie colorée en bas est une des deux moitiés de la petite unité $u$. La grande unité $v$ mesure deux fois $u$. Exprimer la longueur colorée avec l'unité $u$, puis avec l'unité $v$.
''',[
q(1,'Examiner les parts de A','Avant de compter les morceaux, on vérifie qu’ils sont égaux.', [('Regarder les largeurs',r'Les cinq morceaux de A n’ont pas tous la même longueur. Le dénominateur $5$ exigerait cinq parts égales. Compter trois morceaux ne suffit donc pas.')],r'Non : les parts de A sont inégales, la justification de Tom ne convient pas.'),
q(2,'Lire le partage régulier','On choisit B entière comme unité et on compte ses parts égales.', [('Compter les douzièmes',r'B contient $12$ parts égales ; $7$ sont colorées. Chaque part vaut $\dfrac1{12}$ de B.'),('La lecture vérifiée',r'[IMAGE_2]')],r'La partie colorée représente $\dfrac7{12}$ de B.'),
q(3,'Changer d’unité','On compare la longueur colorée à chacune des deux unités.', [('Avec u',r'La longueur colorée est une des deux moitiés de $u$ : elle mesure $\dfrac12\,u$.'),('Avec v',r'$v$ contient deux longueurs $u$. Chacune contient deux petits morceaux comme celui qui est coloré. Donc $v$ contient $2\times2=4$ de ces morceaux.'),('Les deux mesures',r'[IMAGE_3]')],r'La même longueur mesure $\dfrac12\,u$ ou $\dfrac14\,v$.')],r'Une fraction dépend de l’unité choisie. Quand on change d’unité, la longueur du morceau ne change pas.',r'''1. Non, les morceaux sont inégaux.
2. $\dfrac7{12}$ de B.
3. $\dfrac12\,u=\dfrac14\,v$.''')

ex(3893,'Entraînement - Échanger des parts et des unités','medium',r'''
1. Écrire $\dfrac{29}{6}$ et $\dfrac{59}{12}$ comme un entier plus une fraction inférieure à $1$. Expliquer les groupes formés.
2. Écrire sous la forme d'une seule fraction : $3+\dfrac58$ et $2+\dfrac7{15}$.
3. Lina écrit $\dfrac{18}{6}=2+\dfrac66$. Cette égalité est-elle juste ? Sa décomposition répond-elle à la consigne « un entier plus une fraction inférieure à $1$ » ? Donner l'écriture la plus simple.
''',[
q(1,'Décomposer deux fractions','On cherche les unités complètes, puis les parts restantes.', [('Les sixièmes',r'$4\times6=24$, puis $29-24=5$ et $5<6$. On a quatre unités et cinq sixièmes.'),('Les douzièmes',r'$4\times12=48$, puis $59-48=11$ et $11<12$. On a quatre unités et onze douzièmes.')],r'$\dfrac{29}{6}=4+\dfrac56$ ; $\dfrac{59}{12}=4+\dfrac{11}{12}$.'),
q(2,'Recomposer deux fractions','On transforme les unités entières en parts avant de les compter.', [('Les huitièmes',r'Trois unités contiennent $3\times8=24$ huitièmes. Avec $5$ de plus : $24+5=29$ huitièmes.'),('Les quinzièmes',r'Deux unités contiennent $2\times15=30$ quinzièmes. Avec $7$ de plus : $30+7=37$ quinzièmes.')],r'$3+\dfrac58=\dfrac{29}{8}$ ; $2+\dfrac7{15}=\dfrac{37}{15}$.'),
q(3,'Terminer le regroupement','Une fraction restante égale à un peut encore devenir une unité.', [('Vérifier l’égalité',r'$\dfrac66=1$, donc $2+\dfrac66=2+1=3$. L’égalité de Lina est juste.'),('Vérifier la consigne',r'$\dfrac66$ n’est pas inférieure à $1$ : le regroupement n’est pas terminé. Comme $18=3\times6$, il ne reste aucune part.')],r'Association juste, mais consigne non respectée ; $\dfrac{18}{6}=3$ (ou $3+\dfrac06$).')],r'Le reste doit être plus petit que le dénominateur. Si on peut encore faire une unité, il faut la regrouper.',r'''1. $4+\dfrac56$ ; $4+\dfrac{11}{12}$.
2. $\dfrac{29}{8}$ ; $\dfrac{37}{15}$.
3. Égalité juste ; décomposition inachevée ; $3$.''')

ex(3895,'Entraînement - Deux entiers voisins ou une égalité','medium',r'''
1. Encadrer $\dfrac{23}{8}$ entre deux entiers consécutifs, en expliquant les multiples de $8$ utilisés.
2. Encadrer de même $\dfrac{119}{30}$, puis $\dfrac{61}{60}$.
3. Noé écrit $2<\dfrac{36}{12}<4$. La fraction est-elle un entier ? Les bornes choisies sont-elles consécutives ? Donner sa valeur et un encadrement avec deux bornes entières consécutives, en utilisant $\leq$ si nécessaire.
''',[
q(1,'Encadrer des huitièmes','On cherche les deux groupes complets voisins de vingt-trois huitièmes.', [('Les multiples voisins',r'$2\times8=16$ et $3\times8=24$. Comme $16<23<24$, la fraction dépasse deux unités mais n’atteint pas trois unités.')],r'$2<\dfrac{23}{8}<3$.'),
q(2,'Encadrer deux fractions','On cherche combien d’unités complètes chacune contient.', [('Trentièmes',r'$3\times30=90$ et $4\times30=120$ ; $90<119<120$.'),('Soixantièmes',r'$1\times60=60$ et $2\times60=120$ ; $60<61<120$. Un seul soixantième dépasse la première unité.')],r'$3<\dfrac{119}{30}<4$ ; $1<\dfrac{61}{60}<2$.'),
q(3,'Reconnaître une fraction entière','On vérifie s’il reste des parts après les unités complètes.', [('Calculer sa valeur',r'$3\times12=36$, donc $\dfrac{36}{12}=3$ exactement.'),('Examiner les bornes',r'$2$ et $4$ ne sont pas consécutifs : $4-2=2$. On choisit $3$ et $4$, dont l’écart vaut $1$. La fraction égale la borne $3$.')],r'$\dfrac{36}{12}=3$ ; $3\leq\dfrac{36}{12}<4$. L’inégalité de Noé est vraie, mais ses bornes ne sont pas consécutives.')],r'« Entre deux entiers consécutifs » impose un écart de $1$. Une fraction entière exige une égalité avec l’une des bornes.',r'''1. $2<\dfrac{23}{8}<3$.
2. $3<\dfrac{119}{30}<4$ ; $1<\dfrac{61}{60}<2$.
3. $3$ ; par exemple $3\leq\dfrac{36}{12}<4$.''')

ex(3891,'Problème - Mesurer les rubans avec une unité','medium',r'''
Pour fabriquer une maquette, Inès mesure deux rubans avec l'unité de longueur $u$ donnée ci-dessous. Les petits intervalles ont tous la même longueur. Les segments se mesurent sur le dessin avec $u$, sans utiliser les centimètres.

[IMAGE_1]

1. En combien de petits intervalles l'unité $u$ est-elle partagée ? Quelle fraction de $u$ vaut un petit intervalle ?
2. Donner la longueur du ruban $AB$ sous la forme d'une fraction de $u$, puis d'unités complètes et d'une fraction de $u$.
3. Faire de même pour $CD$. Combien de reports complets de $u$ y a-t-il dans ce ruban ?
''',[
q(1,'Choisir la petite longueur','On compte les intervalles du segment qui définit l’unité.', [('Identifier l’unité',r'Le segment marqué $u$ contient six petits intervalles égaux. Six de ces intervalles reconstituent une unité.')],r'Un petit intervalle mesure $\dfrac16\,u$.'),
q(2,'Mesurer AB','On compte les sixièmes, puis on regroupe six parts en une unité.', [('Compter et regrouper',r'$AB$ contient $8$ petits intervalles. On fait un groupe de $6$ ; il reste $8-6=2$ intervalles.'),('Voir les reports',r'[IMAGE_2]')],r'$AB=\dfrac86\,u=\left(1+\dfrac26\right)u$.'),
q(3,'Mesurer CD','On reporte la même unité sans changer la taille des sixièmes.', [('Compter et regrouper',r'$CD$ contient $13$ petits intervalles. Deux unités utilisent $2\times6=12$ intervalles ; il en reste $13-12=1$.'),('Les deux unités et le reste',r'[IMAGE_3]')],r'$CD=\dfrac{13}{6}\,u=\left(2+\dfrac16\right)u$ : deux reports complets de $u$.')],r'Un segment dessiné plus long n’est pas une nouvelle unité : on garde le segment $u$ de référence pour les deux rubans.',r'''1. Six intervalles ; $\dfrac16\,u$.
2. $\dfrac86\,u=\left(1+\dfrac26\right)u$.
3. $\dfrac{13}{6}\,u=\left(2+\dfrac16\right)u$ ; deux reports complets.''')

ex(3899,'Problème - La mosaïque de vingt-quatre carreaux','medium',r'''
Le rectangle entier est une mosaïque de $24$ carreaux de même aire. Il représente une unité. Pour son projet, Sami veut colorier **dix-sept vingt-quatrièmes** de cette mosaïque.

[IMAGE_1]

1. Écrire la fraction annoncée. Expliquer ce que représentent ses deux nombres.
2. Reproduire le quadrillage et réaliser le projet de Sami. Combien de carreaux resteront blancs ?
3. Sami affirme : « Je peux représenter $\dfrac{25}{24}$ en coloriant seulement dans cette mosaïque. » Est-ce possible ? Expliquer ce qu'il faudrait ajouter au dessin pour représenter cette fraction.
''',[
q(1,'Traduire le projet','Le nom des parts donne le dénominateur ; leur nombre donne le numérateur.', [('Choisir le tout',r'La mosaïque entière est l’unité, partagée en $24$ carreaux égaux. Sami veut prendre $17$ de ces carreaux.')],r'$\dfrac{17}{24}$ : $24$ parts égales dans l’unité ; $17$ parts à colorier.'),
q(2,'Réaliser le coloriage','On colorie dix-sept carreaux sans changer leur taille.', [('Organiser le coloriage',r'On peut colorier les deux premières lignes de $6$ carreaux : $2\times6=12$. Puis on colorie encore $17-12=5$ carreaux. Il reste $24-17=7$ carreaux blancs.'),('Une réalisation possible',r'[IMAGE_2]')],r'$17$ carreaux colorés et $7$ blancs. Leur disposition peut varier.'),
q(3,'Dépasser une mosaïque','On regarde si le nombre de parts demandé dépasse celles d’une unité.', [('Compter ce qui manque',r'Une mosaïque contient au plus $24$ vingt-quatrièmes. Pour en montrer $25$, on colorie une unité entière et encore $25-24=1$ carreau d’une seconde mosaïque identique.'),('Prolonger le dessin',r'[IMAGE_3]')],r'Impossible avec une seule mosaïque ; $\dfrac{25}{24}=1+\dfrac1{24}$. Il faut une seconde unité identique.')],r'On ne transforme pas le vingt-cinquième carreau en une part plus petite : chaque part garde l’aire d’un vingt-quatrième de l’unité.',r'''1. $\dfrac{17}{24}$.
2. $17$ colorés, $7$ blancs.
3. Non ; une mosaïque pleine et un carreau d’une autre.''')

ex(3903,'Problème - Les balises de la promenade','medium',r'''
Sur un plan de promenade, les nombres indiquent les distances en kilomètres depuis le départ. La portion ci-dessous montre seulement le chemin entre $2$ km et $3$ km. Les balises sont régulièrement espacées.

[IMAGE_1]

1. Quelle fraction de kilomètre sépare deux balises voisines ?
2. À quelle distance du départ se trouve la balise $P$ ? Donner un entier plus une fraction, puis une seule fraction.
3. Une fontaine $F$ est à $2+\dfrac78$ km du départ. Reproduire la portion et placer $F$. Léa veut la placer au septième pas depuis $0$ : expliquer ce qu'elle oublie.
''',[
q(1,'Trouver l’écart entre deux balises','On partage la distance entre deux entiers consécutifs.', [('Observer une unité',r'De $2$ à $3$, la distance vaut $3-2=1$ km. Elle est partagée en huit intervalles égaux.')],r'Un intervalle vaut $\dfrac18$ km.'),
q(2,'Lire la distance de P','On part du nombre $2$ au début de la portion visible.', [('Ajouter les parts à 2',r'$P$ est au troisième pas après $2$ : il est à $2+\dfrac38$ km.'),('Compter tous les huitièmes',r'Les deux kilomètres entiers contiennent $2\times8=16$ huitièmes ; $16+3=19$.')],r'$P$ est à $2+\dfrac38=\dfrac{19}{8}$ km du départ.'),
q(3,'Placer la fontaine','On avance de sept huitièmes à partir du kilomètre $2$.', [('Trouver la balise',r'$F$ se place au septième pas après $2$, donc un pas avant $3$. En une fraction : $2\times8+7=23$, soit $\dfrac{23}{8}$ km.'),('Corriger Léa',r'Léa oublie les deux kilomètres déjà parcourus : le septième pas depuis $0$ représente seulement $\dfrac78$ km.'),('La portion complétée',r'[IMAGE_2]')],r'$F$ est à $\dfrac{23}{8}$ km ; septième pas après $2$, et non après $0$.')],r'Le premier trait visible indique $2$ km. La portion ne commence pas au départ de la promenade.',r'''1. $\dfrac18$ km.
2. $2+\dfrac38=\dfrac{19}{8}$ km.
3. Septième pas après $2$ ; $\dfrac{23}{8}$ km.''')

ex(3901,'Synthèse - L’atelier des bandes graduées','medium',r'''
L'unité de longueur $u$ est partagée en six parts égales. Lila assemble **$23$ petits morceaux**, chacun long d'un sixième de $u$.

1. Écrire la longueur totale sous la forme d'une fraction de $u$, puis d'un entier et d'une fraction de $u$. Combien de bandes entières de longueur $u$ peut-elle remplir ?
2. Encadrer la fraction obtenue entre deux entiers consécutifs.
3. Reproduire la portion de demi-droite ci-dessous. Placer $L$ au nombre correspondant à la longueur de Lila et $M$ au nombre $4+\dfrac16$. Écrire aussi le nombre de $M$ sous la forme d'une fraction.

[IMAGE_1]

4. Malo possède $24$ morceaux de la même longueur. Sa longueur totale est-elle un nombre entier d'unités $u$ ? Justifier.
''',[
q(1,'Regrouper les vingt-trois morceaux','Six morceaux font une unité complète.', [('Compter les sixièmes',r'Les $23$ morceaux représentent $\dfrac{23}{6}\,u$. Trois bandes entières utilisent $3\times6=18$ morceaux.'),('Compter le reste',r'$23-18=5$ morceaux restent, et $5<6$. On ne peut pas remplir une quatrième bande entière.'),('Le regroupement en bandes',r'[IMAGE_2]')],r'$\dfrac{23}{6}\,u=\left(3+\dfrac56\right)u$ ; trois bandes entières.'),
q(2,'Encadrer la longueur en unités','On utilise les trois unités complètes et le reste inférieur à une unité.', [('Les unités voisines',r'$3\times6=18$ et $4\times6=24$ ; $18<23<24$. La longueur dépasse trois unités sans atteindre quatre unités.')],r'$3<\dfrac{23}{6}<4$.'),
q(3,'Placer deux nombres','La graduation garde un pas de un sixième de part et d’autre de $4$.', [('Placer L',r'$L$ est au cinquième pas après $3$, donc au trait juste avant $4$.'),('Placer M',r'$M$ est au premier pas après $4$. Quatre unités contiennent $4\times6=24$ sixièmes ; $24+1=25$.'),('La portion complétée',r'[IMAGE_3]')],r'$L$ repère $\dfrac{23}{6}$ ; $M$ repère $4+\dfrac16=\dfrac{25}{6}$.'),
q(4,'La longueur de Malo','On vérifie si tous ses morceaux forment des groupes complets de six.', [('Faire les groupes',r'$24=4\times6$ : les morceaux remplissent exactement quatre bandes de longueur $u$, sans reste.')],r'Oui : $\dfrac{24}{6}\,u=4\,u$.')],r'Le dénominateur reste $6$, même quand le dessin montre plusieurs unités. Il décrit le partage d’une unité, pas le nombre total de morceaux.',r'''1. $\dfrac{23}{6}\,u=\left(3+\dfrac56\right)u$ ; trois bandes.
2. $3<\dfrac{23}{6}<4$.
3. $L$ juste avant $4$ ; $M$ juste après ; $M$ : $\dfrac{25}{6}$.
4. Oui, $4\,u$.''')
write('exercices.txt','\n\n'.join(EX))
kept={3885,3886,3889,3892,3893,3895,3891,3899,3903,3901}
meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf8'))
write('exercices_retires.txt','\n'.join(f"{e['id']} # {e['titre']} — variante redondante ; compétence reprise dans les dix exercices conservés." for e in meta['exercices'] if e['id'] not in kept))
print('Cours, fiche et dix exercices rédigés.')
