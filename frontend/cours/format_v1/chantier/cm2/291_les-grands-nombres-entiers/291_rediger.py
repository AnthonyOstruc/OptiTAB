# -*- coding: utf-8 -*-
"""Rédaction locale du chapitre pilote CM2 ; aucune connexion à la base."""
import json
from pathlib import Path

D = Path(__file__).resolve().parent
M = '<!-- optitab:1 -->\n'
(D / 'etat.json').write_text(json.dumps({'statut':'en_cours','agent':'Codex-primaire-291','maj':'2026-11-09'},ensure_ascii=False,indent=2),encoding='utf-8')

cours = r"""::: objectifs
- Lire et écrire les nombres entiers jusqu'à $999\,999\,999$.
- Comprendre la valeur des chiffres, décomposer et faire des échanges.
- Comparer, ranger, encadrer et intercaler des entiers.
- Lire et placer des nombres sur une demi-droite graduée.
:::

## I. Des milliers aux millions

Une bibliothèque numérique annonce **$24\,306\,081$ documents**. Comment lire ce grand nombre sans se perdre ? On regroupe ses chiffres par trois, en partant de la droite.

[IMAGE_1]

::: definition Les classes et les rangs
Un **chiffre** est un symbole parmi $0$, $1$, $2$, $3$, $4$, $5$, $6$, $7$, $8$, $9$. Un **nombre** représente une quantité ; on l'écrit avec des chiffres.

Une **classe** rassemble trois rangs : centaines, dizaines, unités. De droite à gauche, on trouve la classe des **unités simples**, celle des **milliers**, puis celle des **millions**.
:::

::: methode Lire et écrire par classes
1. Séparer les classes par une espace, de droite à gauche.
2. Lire de gauche à droite et nommer les millions, puis les mille.
3. Pour écrire, réserver **trois chiffres** aux classes des milliers et des unités simples dès qu'une classe se trouve à leur gauche. Compléter les rangs vides par des zéros.
:::

::: exemple
$24\,306\,081$ se lit « vingt-quatre millions trois cent six mille quatre-vingt-un ».

« Neuf millions cinquante-deux » donne les classes $9\mid000\mid052$, donc $9\,000\,052$. La classe $000$ ne se prononce pas, mais ses zéros s'écrivent.
:::

::: attention Les zéros gardent les places
$9\,000\,052$ et $9\,052$ ne désignent pas la même quantité. On peut enlever les zéros placés **tout à gauche** d'une écriture, mais pas les zéros intérieurs.
:::

::: remarque Pour écrire en lettres
« Mille » est invariable ; « million » prend un s au pluriel. « Cent » et « vingt » prennent un s lorsqu'ils sont multipliés et qu'aucun autre nombre ne les suit dans leur groupe : « deux cents », « quatre-vingts », mais « deux cent trois », « quatre-vingt-un ». L'écriture avec des traits d'union entre tous les mots est aussi admise.
:::

## II. Chaque chiffre a une valeur

::: propriete Un rang vers la gauche : dix fois plus
Dix unités font une dizaine ; dix dizaines font une centaine. La même règle continue jusqu'aux centaines de millions.

- $10$ centaines de mille font $1$ million.
- $1\,000$ milliers font $1$ million.
:::

[IMAGE_2]

::: exemple Chiffre, valeur et nombre de milliers
Dans $24\,306\,081$ :
- le **chiffre des milliers** est $6$ ;
- ce chiffre représente $6\times1\,000=6\,000$ unités ;
- le **nombre de milliers entiers** est $24\,306$, car on compte aussi les milliers contenus dans les millions.

$$24\,306\,081=24\,306\times1\,000+81$$
Il reste $81$ unités, trop peu pour former un millier de plus.
:::

::: attention Une question, une réponse
Le chiffre des milliers est un seul chiffre. Le nombre de milliers compte **tous les groupes complets de mille**. Ici, on ne répond pas $6$ aux deux questions !
:::

## III. Décomposer et recomposer

::: methode Deux décompositions utiles
**Par classes** : séparer les millions, les milliers et les unités simples.

$$
\begin{aligned}
24\,306\,081&=24\times1\,000\,000\\
&\quad+306\times1\,000+81
\end{aligned}
$$

**Par rangs** : écrire la valeur de chaque chiffre non nul.

$$
\begin{aligned}
24\,306\,081&=20\,000\,000+4\,000\,000\\
&\quad+300\,000+6\,000+80+1
\end{aligned}
$$
Pour **recomposer**, on rassemble les quantités et on fait les échanges nécessaires.
:::

::: exemple Échanger sans changer la quantité
On a $2$ millions, $1\,004$ milliers et $15$ unités. Dans $1\,004$ milliers, on échange $1\,000$ milliers contre $1$ million : il reste $4$ milliers.

$$2\,000\,000+1\,004\,000+15=3\,004\,015$$
:::

## IV. Comparer et ranger

::: methode Comparer deux entiers
1. **Compter les chiffres** : celui qui en a le plus est le plus grand (sans zéro inutile tout à gauche).
2. S'il y en a autant, comparer les chiffres **de gauche à droite**. Le premier rang différent décide.
:::

::: exemple
- $980\,000<1\,020\,000$ : six chiffres contre sept.
- $24\,306\,081<24\,360\,081$ : les millions sont égaux ; dans les milliers, $306<360$.
:::

::: definition Les mots pour comparer
- $=$ signifie « égal à » ; $<$ signifie « inférieur à » ; $>$ signifie « supérieur à ».
- **Ordre croissant** : du plus petit au plus grand.
- **Ordre décroissant** : du plus grand au plus petit.
:::

::: exemple
Ordre croissant : $980\,000<1\,020\,000<1\,200\,000$.

Ordre décroissant : $1\,200\,000>1\,020\,000>980\,000$.
:::

## V. Encadrer et intercaler

::: definition
**Encadrer** un nombre, c'est le placer entre une borne inférieure et une borne supérieure. **Intercaler** un entier, c'est en choisir un entre deux nombres donnés.
:::

::: methode Encadrer au rang demandé
Chercher les deux nombres ronds consécutifs du rang demandé, juste avant et juste après le nombre.
:::

::: exemple Le nombre $8\,246\,315$
Au million :
$$8\,000\,000<8\,246\,315<9\,000\,000$$
À la centaine de mille :
$$8\,200\,000<8\,246\,315<8\,300\,000$$
Les deux bornes sont séparées de $1\,000\,000$ dans le premier cas, de $100\,000$ dans le second.

On peut intercaler $8\,250\,000$ entre $8\,246\,315$ et $8\,300\,000$. Plusieurs réponses sont possibles.
:::

::: attention Entre deux entiers voisins
Il n'existe aucun **entier** strictement entre $57$ et $58$. « Strictement entre » exclut les deux bornes.
:::

::: exemple Le précédent et le suivant
Pour obtenir l'entier immédiatement avant, on retire $1$ ; pour obtenir celui immédiatement après, on ajoute $1$.

$$999\,999+1=1\,000\,000$$
Lors du passage à un million, les six chiffres $9$ deviennent des zéros.
:::

## VI. Lire et placer sur une demi-droite graduée

Une demi-droite graduée se poursuit vers les grands nombres. On peut en montrer seulement une portion : le zéro n'est alors pas forcément visible.

[IMAGE_3]

::: methode Toujours chercher la valeur d'un intervalle
1. Lire deux nombres connus et calculer leur écart.
2. Compter les **intervalles** entre ces nombres.
3. Partager l'écart par ce nombre d'intervalles.
4. Partir d'une graduation connue et ajouter le pas autant de fois que nécessaire.
:::

::: exemple Lire le point $A$, puis placer $B$
Il y a cinq intervalles entre $2\,000\,000$ et $3\,000\,000$.

$$1\,000\,000\div5=200\,000$$
$A$ est au deuxième pas : $2\,000\,000+400\,000=2\,400\,000$.

Pour placer $B$ à $2\,800\,000$, on avance de quatre pas depuis $2\,000\,000$.
:::

::: attention Les intervalles, pas les traits
Six traits délimitent **cinq intervalles**. Des graduations peuvent avancer de $1$, de $10$, de $1\,000$ ou davantage : on lit toujours l'échelle avant de répondre.
:::

::: retenir
- Les chiffres se regroupent par trois : millions, milliers, unités simples.
- Dix unités d'un rang font une unité du rang à gauche.
- Un chiffre a une valeur qui dépend de sa place ; le nombre de groupes compte aussi les rangs supérieurs.
- Pour comparer, partir de la gauche ; pour encadrer, respecter le rang demandé.
- Sur une graduation, compter les intervalles et déterminer leur valeur.
:::
"""
fiche = r"""::: retenir Lire et comprendre
**Millions | milliers | unités simples** : trois chiffres dans chaque classe intérieure.

[IMAGE_1]

$24\,306\,081$ : vingt-quatre millions trois cent six mille quatre-vingt-un.

$9\,000\,052$ : neuf millions cinquante-deux. Les zéros gardent les places.
:::

::: methode Rangs et décomposition
- Dix unités d'un rang font une unité du rang à gauche.
- $1$ million = $1\,000$ milliers.
- Dans $24\,306\,081$ : chiffre des milliers $6$, valeur $6\,000$, nombre de milliers $24\,306$.

$$24\,306\,081=24\,306\times1\,000+81$$
:::

::: methode Comparer, ranger, encadrer
- Comparer le nombre de chiffres, puis lire de gauche à droite.
- Croissant : du plus petit au plus grand ; décroissant : l'inverse.
- Au million : $8\,000\,000<8\,246\,315<9\,000\,000$.
- Intercaler : choisir un entier entre les bornes, sans les reprendre si l'on demande « strictement entre ».
:::

::: methode Droite graduée
**Pas = écart connu ÷ nombre d'intervalles.** Partir d'une valeur connue et compter les pas. Pour placer un nombre, chercher combien de pas le séparent d'une graduation connue.
:::

::: attention Mes vérifications
Je garde les zéros intérieurs. Je distingue chiffre et nombre de groupes. Je compte les intervalles, pas les traits. Deux entiers consécutifs n'ont aucun entier strictement entre eux.
:::
"""
(D/'cours_292.txt').write_text('Titre: Les grands nombres entiers\n\n'+M+cours,encoding='utf-8')
(D/'fiche_230.txt').write_text('Titre: Les grands nombres entiers\n\n'+M+fiche,encoding='utf-8')

blocs=[]
def question(n,titre,methode,etapes,resultat):
    s=f'## Question {n} : {titre}\n\n::: methode\n{methode}\n:::\n\n'
    for titre_e,texte in etapes:
        s+=f'::: etape {titre_e}\n{texte}\n:::\n\n'
    return s+f'::: resultat\n{resultat}\n:::\n\n'
def ex(eid,titre,diff,enonce,questions,note,solution):
    blocs.append(f'=== {titre}\nId: {eid}\nDifficulté: {diff}\n\nÉnoncé:\n'+M+enonce.strip()+'\n\nÉtapes:\n'+M+''.join(questions)+'::: attention À vérifier\n'+note+'\n:::\n\nSolution:\n'+M+solution.strip()+'\n')

ex(3843,'Découverte - Lire et écrire par classes','easy',r"""
1. Recopier le tableau de numération ci-dessous et y placer « sept millions huit mille trente ». Écrire ensuite le nombre en chiffres.

[IMAGE_1]

2. Écrire en lettres $206\,045\,018$ et $80\,000\,200$.
3. Adam écrit « neuf millions cinquante-deux » sous la forme $9\,052$. Corriger son écriture et expliquer le rôle des zéros.
""",[
question(1,'Écrire le nombre dicté','On prépare les trois classes et on remplit les places vides par des zéros.',[
('Séparer les classes','On entend $7$ millions, $8$ mille et $30$ unités. Les classes sont donc $7$, $008$ et $030$.'),
('Écrire les neuf places possibles',r'[IMAGE_2]'+'\n\nLe zéro tout à gauche est inutile. On conserve ceux qui sont entre les chiffres.')],r'$7\,008\,030$.'),
question(2,'Lire deux nombres','On lit chaque classe non nulle, suivie de son nom, sauf pour les unités simples.',[
('Le premier nombre',r'$206\mid045\mid018$ donne $206$ millions, $45$ mille et $18$ unités.'),
('Le second nombre',r'$80\mid000\mid200$ donne $80$ millions, aucun millier à nommer et $200$ unités.')],
'« Deux cent six millions quarante-cinq mille dix-huit » ; « quatre-vingts millions deux cents ».'),
question(3,"Corriger l'écriture d'Adam",'Même si on ne les prononce pas, les classes vides doivent garder leurs places.',[
('Rétablir la classe absente',r'Les classes attendues sont $9\mid000\mid052$. Adam a écrit neuf mille cinquante-deux : il a perdu toute la classe des milliers.')],r'La bonne écriture est $9\,000\,052$.')
], 'On ne supprime jamais les zéros intérieurs. « Mille » ne prend pas de s ; « millions » en prend un au pluriel.',r"""1. $7\,008\,030$.
2. Deux cent six millions quarante-cinq mille dix-huit ; quatre-vingts millions deux cents.
3. $9\,000\,052$ ; les zéros conservent les rangs vides.""")

ex(3844,'Découverte - Un chiffre, sa valeur, des groupes','easy',r"""
On étudie $406\,072\,018$.

1. Recopier et compléter le tableau de numération.

[IMAGE_1]

2. Quel est le chiffre des dizaines de mille ? Quelle quantité représente-t-il ?
3. Combien de milliers entiers contient le nombre ? Combien d'unités restent en dehors de ces milliers ?
4. Quel est le chiffre des centaines de millions ? Quelle est sa valeur ?
""",[
question(1,'Placer les chiffres','On sépare les classes, puis on place chaque chiffre dans son rang.',[
('Trois groupes de trois',r'$406\mid072\mid018$ : $406$ millions, $72$ milliers et $18$ unités simples.'),('Le tableau rempli','[IMAGE_2]')],r'Le tableau contient les chiffres $4$, $0$, $6$ ; $0$, $7$, $2$ ; $0$, $1$, $8$.'),
question(2,'Le rang des dizaines de mille','On repère le rang, puis on multiplie le chiffre par la valeur de ce rang.',[
('Lire le rang',r'Dans la classe $072$, le $7$ occupe les dizaines de mille.'),('Calculer sa valeur',r'$7\times10\,000=70\,000$.')],r'Chiffre : $7$ ; valeur : $70\,000$ unités.'),
question(3,'Compter tous les milliers','On sépare les trois derniers chiffres ; tout ce qui est à leur gauche compte les milliers complets.',[
('Faire les groupes',r'$406\,072\,018=406\,072\times1\,000+18$.'),('Vérifier',r'$18<1\,000$ : on ne peut pas former un millier de plus.')],r'$406\,072$ milliers entiers et $18$ unités restantes.'),
question(4,'La valeur du premier chiffre','La classe des millions a, elle aussi, des centaines, des dizaines et des unités.',[
('Repérer et calculer',r'Le $4$ est dans les centaines de millions : $4\times100\,000\,000=400\,000\,000$.')],r'Chiffre : $4$ ; valeur : $400\,000\,000$ unités.')
],r'Le chiffre des milliers est $2$, mais le nombre de milliers est $406\,072$ : les millions contiennent eux aussi des milliers.',r"""1. $406\mid072\mid018$.
2. $7$ ; $70\,000$ unités.
3. $406\,072$ milliers et $18$ unités.
4. $4$ ; $400\,000\,000$ unités.""")

ex(3845,'Découverte - Décomposer et faire des échanges','easy',r"""
1. Décomposer $12\,345\,006$ par classes, puis en donnant la valeur de chaque chiffre non nul.
2. Recomposer : $6\times10\,000\,000+3\times10\,000+5\times100$.
3. On possède $4$ millions, $1\,008$ milliers et $75$ unités. Compléter le schéma après avoir échangé $1\,000$ milliers contre $1$ million, puis écrire le nombre total.

[IMAGE_1]
""",[
question(1,'Deux écritures du même nombre','On peut séparer les classes ou séparer les rangs.',[
('Par classes',r'Les classes sont $12$, $345$ et $006$. On obtient : $12\times1\,000\,000+345\times1\,000+6$.'),
('Par rangs',r'Le $1$ vaut $10\,000\,000$, le $2$ vaut $2\,000\,000$, le $3$ vaut $300\,000$, le $4$ vaut $40\,000$, le $5$ vaut $5\,000$ et le $6$ vaut $6$.')],r"""$$
\begin{aligned}
12\,345\,006&=12\times1\,000\,000\\
&\quad+345\times1\,000+6\\
&=10\,000\,000+2\,000\,000\\
&\quad+300\,000+40\,000+5\,000+6
\end{aligned}
$$"""),
question(2,'Recomposer','On calcule chaque quantité, puis on remplit les classes sans perdre les zéros.',[
('Calculer les contributions',r'$6\times10\,000\,000=60\,000\,000$ ; $3\times10\,000=30\,000$ ; $5\times100=500$.'),('Rassembler',r'Les classes sont $60\mid030\mid500$.')],r'$60\,030\,500$.'),
question(3,'Regrouper les milliers','Mille milliers font un million : on échange sans changer le total.',[
('Décomposer les milliers',r'$1\,008$ milliers, c’est $1\,000$ milliers et $8$ milliers.'),('Faire un échange',r'On ajoute $1$ million aux $4$ millions : $4+1=5$. Il reste $8$ milliers et $75$ unités.'),('Compléter le schéma','[IMAGE_2]')],r'$5$ millions, $8$ milliers et $75$ unités, soit $5\,008\,075$.')
],r'On ne colle pas les groupes $4$, $1008$ et $75$. Une classe doit être regroupée avant d’écrire le nombre.',r"""1. Par classes : $12\times1\,000\,000+345\times1\,000+6$ ; par rangs : $10\,000\,000+2\,000\,000+300\,000+40\,000+5\,000+6$.
2. $60\,030\,500$.
3. $5\,008\,075$.""")

ex(3846,'Entraînement - Comparer et ranger sans oublier les zéros','medium',r"""
1. Compléter par $<$, $>$ ou $=$ et expliquer le rang qui décide.
   - a) $9\,987\,654\ \ldots\ 10\,000\,000$
   - b) $45\,320\,000\ \ldots\ 45\,230\,000$
   - c) $6\,040\,020\ \ldots\ 6\,000\,000+40\,000+20$
2. Ranger ces cinq nombres dans l'ordre croissant :

| Étiquette | Nombre |
|---|---|
| A | $3\,405\,200$ |
| B | $3\,450\,200$ |
| C | $3\,405\,020$ |
| D | $3\,400\,520$ |
| E | $3\,450\,020$ |

3. Les écrire maintenant dans l'ordre décroissant.
""",[
question(1,'Choisir le bon symbole','On compte les chiffres, puis on cherche le premier rang différent ; on calcule une décomposition avant de la comparer.',[
('a) Compter les chiffres',r'$9\,987\,654$ a sept chiffres ; $10\,000\,000$ en a huit. Le premier est donc plus petit.'),('b) Comparer de gauche à droite',r'Les classes des millions valent $45$. Dans les centaines de mille, $3>2$ : le premier nombre est plus grand.'),('c) Recomposer',r'$6\,000\,000+40\,000+20=6\,040\,020$. Les deux écritures représentent le même nombre.')],r'a) $<$ ; b) $>$ ; c) $=$.'),
question(2,"L'ordre croissant",'On compare les classes des milliers, puis les unités simples en cas d’égalité.',[
('Comparer les milliers',r'Tous ont $3$ millions. $400<405<450$ : D vient avant C et A, puis E et B.'),('Départager les égalités',r'Pour $405$ milliers : $020<200$, donc C avant A. Pour $450$ milliers : $020<200$, donc E avant B.')],r'D, C, A, E, B : $3\,400\,520<3\,405\,020<3\,405\,200<3\,450\,020<3\,450\,200$.'),
question(3,"L'ordre décroissant",'On reprend la liste en partant du plus grand.',[('Inverser le rangement','Le dernier devient le premier : B, E, A, C, D.')],r'$3\,450\,200>3\,450\,020>3\,405\,200>3\,405\,020>3\,400\,520$.')
], 'On ne compte pas le nombre de chiffres 9 présents. On compare la longueur de l’écriture, puis les rangs depuis la gauche.',r"""1. a) $<$ ; b) $>$ ; c) $=$.
2. D, C, A, E, B.
3. B, E, A, C, D.""")

ex(3854,'Entraînement - Encadrer et intercaler au bon rang','medium',r"""
1. Encadrer $7\,802\,540$ entre deux millions consécutifs.
2. Encadrer le même nombre entre deux dizaines de mille consécutives.
3. Donner un entier strictement entre $7\,802\,540$ et $7\,810\,000$, dont le chiffre des centaines est $4$. Vérifier les deux conditions.
4. Peut-on intercaler un entier strictement entre $7\,802\,540$ et $7\,802\,541$ ? Pourquoi ?
""",[
question(1,'Au million','On garde les millions entiers et on cherche le million suivant.',[
('Les deux bornes',r'Il y a $7$ millions entiers ; le million suivant est $8\,000\,000$.')],r'$7\,000\,000<7\,802\,540<8\,000\,000$.'),
question(2,'À la dizaine de mille','On garde les dizaines de mille entières et on ajoute une dizaine de mille pour la borne suivante.',[
('La borne inférieure',r'$7\,802\,540=7\,800\,000+2\,540$. Le reste $2\,540$ est plus petit que $10\,000$.'),('La borne supérieure',r'$7\,800\,000+10\,000=7\,810\,000$.')],r'$7\,800\,000<7\,802\,540<7\,810\,000$.'),
question(3,'Choisir et contrôler un entier','On propose un nombre, puis on vérifie séparément sa position et son chiffre des centaines.',[
('Un choix possible',r'On choisit $7\,803\,400$.'),('Contrôler les contraintes',r'$7\,802\,540<7\,803\,400<7\,810\,000$. Ses trois derniers chiffres sont $400$ : le chiffre des centaines est bien $4$.')],r'Par exemple $7\,803\,400$. Plusieurs réponses conviennent.'),
question(4,'Deux voisins entiers','Après un entier vient directement cet entier augmenté de $1$.',[('Regarder les bornes',r'$7\,802\,541=7\,802\,540+1$ : ces deux entiers sont consécutifs.')],'Non, aucun entier ne se trouve strictement entre ces deux nombres.')
], '« Deux dizaines de mille consécutives » demande un écart de 10 000 entre les bornes. Des bornes trop éloignées donnent un encadrement moins précis que celui demandé.',r"""1. $7\,000\,000<7\,802\,540<8\,000\,000$.
2. $7\,800\,000<7\,802\,540<7\,810\,000$.
3. Par exemple $7\,803\,400$.
4. Non : les bornes sont deux entiers consécutifs.""")

ex(3848,'Entraînement - Trois échelles sur une droite graduée','medium',r"""
Pour chaque portion de demi-droite, les intervalles ont la même longueur.

1. Trouver la valeur d'un intervalle, puis le nombre repéré par $A$.

[IMAGE_1]

2. Trouver le pas de cette nouvelle graduation. Recopier la figure et placer $B$ au nombre $125\,000$.

[IMAGE_2]

3. Trouver le pas, lire le nombre repéré par $C$, puis placer $D$ au nombre $3\,800\,000$.

[IMAGE_3]
""",[
question(1,'Une graduation de un en un','On calcule l’écart entre les deux nombres connus et on compte les intervalles.',[
('Déterminer le pas',r'$356-350=6$. Il y a six intervalles : $6\div6=1$.'),('Lire le point',r'$A$ est au quatrième pas après $350$ : $350+4=354$.'),('Voir la réponse','[IMAGE_4]')],r'Pas : $1$ ; $A$ repère $354$.'),
question(2,'Placer le point B','On détermine le pas avant de compter les déplacements.',[
('Déterminer le pas',r'$126\,000-120\,000=6\,000$. Six intervalles : $6\,000\div6=1\,000$.'),('Compter les pas',r'$125\,000-120\,000=5\,000$ : il faut cinq pas de $1\,000$. On place $B$ sur le cinquième trait après $120\,000$.'),('Voir le placement','[IMAGE_5]')],r'Pas : $1\,000$ ; $B$ est au cinquième pas.'),
question(3,'Lire et placer dans les millions','Un pas peut représenter une grande quantité : seule l’échelle compte.',[
('Calculer le pas',r'$4\,000\,000-3\,000\,000=1\,000\,000$. Cinq intervalles : $1\,000\,000\div5=200\,000$.'),('Lire C',r'$C$ est au troisième pas : $3\,000\,000+600\,000=3\,600\,000$.'),('Placer D',r'$3\,800\,000-3\,000\,000=800\,000$, soit quatre pas de $200\,000$. On place $D$ au quatrième pas.'),('Voir la figure complétée','[IMAGE_6]')],r'Pas : $200\,000$ ; $C$ repère $3\,600\,000$ ; $D$ se place au quatrième pas.')
], 'Sur la dernière figure, six traits forment cinq intervalles. Diviser par six donnerait une mauvaise échelle.',r"""1. Pas $1$ ; $A$ : $354$.
2. Pas $1\,000$ ; $B$ au cinquième pas après $120\,000$.
3. Pas $200\,000$ ; $C$ : $3\,600\,000$ ; $D$ au quatrième pas après $3\,000\,000$.""")

ex(3856,"Problème - Les cartons de l'imprimerie",'medium',r"""
Une imprimerie dispose de $2\,507\,350$ brochures. Chaque carton plein contient $1\,000$ brochures.

[IMAGE_1]

1. Combien de cartons peut-elle remplir complètement ? Combien de brochures restent en dehors des cartons pleins ?
2. Un employé annonce $2\,508$ cartons pleins. Combien de brochures lui manque-t-il ?
3. Un collègue propose une autre description : $2\,506$ cartons pleins et $1\,350$ brochures à part. Le total est-il juste ? Le rangement est-il terminé ?
""",[
question(1,'Les milliers complets','Un carton correspond à un millier. On compte les milliers entiers.',[
('Décomposer le stock',r'$2\,507\,350=2\,507\times1\,000+350$.'),('Interpréter le reste',r'$350<1\,000$ : ces brochures ne remplissent pas un autre carton.'),('Le stock regroupé','[IMAGE_2]')],r'$2\,507$ cartons pleins et $350$ brochures à part.'),
question(2,'Le carton suivant','On compare la quantité nécessaire au stock disponible.',[
('Ce qu’il faudrait',r'$2\,508\times1\,000=2\,508\,000$ brochures.'),('Ce qui manque',r'$2\,508\,000-2\,507\,350=650$.')],r'Il manque $650$ brochures pour avoir $2\,508$ cartons pleins.'),
question(3,'Un autre regroupement','Deux regroupements peuvent avoir le même total, mais laisser des cartons à remplir.',[
('Vérifier le total',r'$2\,506\,000+1\,350=2\,507\,350$ : le total est juste.'),('Finir le rangement',r'Les $1\,350$ brochures à part permettent de remplir encore un carton de $1\,000$, avec $350$ brochures restantes.')],r'Le total est juste ; le rangement n’est pas terminé. On revient à $2\,507$ cartons pleins et $350$ brochures.')
],r'Il faut compter les milliers de tout le nombre, pas seulement le chiffre des milliers, qui vaut ici $7$.',r"""1. $2\,507$ cartons ; $350$ brochures restantes.
2. $650$ brochures.
3. Total juste, mais un carton peut encore être rempli.""")

ex(3861,'Problème - Le compteur franchit dix millions','medium',r"""
Le compteur d'une exposition en ligne affiche $9\,999\,500$ visites. Il enregistre ensuite $800$ nouvelles visites.

[IMAGE_1]

1. Combien de visites manquent d'abord pour atteindre $10\,000\,000$ ?
2. Quel nombre le compteur affiche-t-il après les $800$ nouvelles visites ? Expliquer en passant par dix millions.
3. Donner l'entier immédiatement avant et l'entier immédiatement après ce nouvel affichage.
4. Lina pense que $9\,999\,999>10\,000\,001$, « parce qu'il y a beaucoup de 9 ». A-t-elle raison ? Quel est l'écart entre ces deux nombres ?
""",[
question(1,'Atteindre le nombre rond','On cherche le complément jusqu’à dix millions.',[
('Compléter les derniers rangs',r'$10\,000\,000-9\,999\,500=500$.')],r'Il manque $500$ visites.'),
question(2,'Passer par dix millions','On utilise d’abord les visites nécessaires au passage du cap, puis on ajoute celles qui restent.',[
('Atteindre le cap',r'$9\,999\,500+500=10\,000\,000$.'),('Ajouter le reste',r'Sur les $800$ nouvelles visites, il en reste $800-500=300$. Puis $10\,000\,000+300=10\,000\,300$.'),('Voir le passage','[IMAGE_2]')],r'Le compteur affiche $10\,000\,300$ visites.'),
question(3,'Les entiers voisins','Le précédent s’obtient en retirant une unité ; le suivant en ajoutant une unité.',[
('Calculer les voisins',r'$10\,000\,300-1=10\,000\,299$ et $10\,000\,300+1=10\,000\,301$.')],r'Avant : $10\,000\,299$ ; après : $10\,000\,301$.'),
question(4,'Vérifier l’affirmation','La longueur de l’écriture passe avant la valeur de chaque chiffre.',[
('Comparer les longueurs',r'$9\,999\,999$ a sept chiffres ; $10\,000\,001$ en a huit. Lina se trompe.'),('Trouver l’écart',r'Il faut $1$ pour arriver à $10\,000\,000$, puis encore $1$ : l’écart est $2$.')],r'$9\,999\,999<10\,000\,001$ ; écart : $2$.')
], 'Un grand nombre de chiffres 9 ne suffit pas à rendre un nombre plus grand. Le rang du premier chiffre est décisif.',r"""1. $500$ visites.
2. $10\,000\,300$ visites.
3. $10\,000\,299$ et $10\,000\,301$.
4. Lina a tort : $9\,999\,999<10\,000\,001$ ; l'écart vaut $2$.""")

ex(3857,'Problème - Composer des numéros avec six cartes','medium',r"""
Pour numéroter des dossiers, on utilise ces six cartes **chacune une seule fois**. Le numéro doit avoir six chiffres : il ne peut pas commencer par zéro.

[IMAGE_1]

1. Quel est le plus grand numéro possible ? Justifier le choix des chiffres de gauche à droite.
2. Quel est le plus petit numéro possible ? Pourquoi ne peut-on pas commencer par $0$ ?
3. Tom propose $1\,025\,890$ pour le plus petit numéro. Expliquer pourquoi cette réponse ne respecte pas la consigne.
""",[
question(1,'Construire le plus grand numéro','On met le plus grand chiffre disponible dans le rang qui vaut le plus.',[
('Choisir depuis la gauche',r'On prend $9$, puis $8$, puis $5$, puis $2$, puis $1$, puis $0$. Toute diminution d’un chiffre de gauche rendrait le numéro plus petit.')],r'$985\,210$.'),
question(2,'Construire le plus petit numéro','On place le plus petit chiffre non nul en premier, puis les autres dans l’ordre croissant.',[
('Choisir le premier chiffre',r'Le plus petit chiffre non nul est $1$. Commencer par $0$ donnerait une écriture qui n’a plus six chiffres utiles.'),('Placer les chiffres restants',r'Après $1$, on place $0$, puis $2$, $5$, $8$ et $9$.'),('Les deux numéros','[IMAGE_2]')],r'$102\,589$.'),
question(3,'Contrôler les contraintes','On vérifie le nombre de chiffres et l’utilisation de chaque carte.',[
('Compter les chiffres',r'$1\,025\,890$ a sept chiffres au lieu de six.'),('Compter les zéros',r'Il utilise deux fois le zéro, alors qu’on ne possède qu’une carte $0$.')],'La proposition de Tom ne respecte ni la longueur demandée ni l’utilisation unique des cartes.')
], 'Pour un minimum avec un nombre fixé de chiffres, le zéro vient dès que possible, mais jamais à la première place.',r"""1. $985\,210$.
2. $102\,589$ ; le premier chiffre ne peut pas être zéro.
3. Sept chiffres et deux zéros : les contraintes ne sont pas respectées.""")

ex(3860,'Synthèse - Le bilan des collections numériques','hard',r"""
Un musée présente cinq collections numériques. Les quantités ci-dessous sont fictives.

| Collection | Nombre de documents |
|---|---|
| A | $42\,907\,105$ |
| B | $42\,970\,015$ |
| C | $42\,907\,051$ |
| D | $42\,970\,150$ |
| E | $42\,971\,005$ |

1. Ranger les cinq collections du plus petit au plus grand nombre de documents. Expliquer comment départager A et C.
2. Pour la collection E, écrire le nombre en lettres, puis le décomposer par classes. Combien contient-il de milliers entiers ?
3. Encadrer le nombre de documents de A entre deux centaines de mille consécutives. Donner ensuite un entier strictement entre les nombres de C et de A.
4. Le point $P$ repère le nombre de documents d'une sixième collection. Trouver le pas, puis lire ce nombre. Placer $Q$ au nombre $43\,000\,000$.

[IMAGE_1]
""",[
question(1,'Classer les collections','On compare les milliers, puis les unités simples si les milliers sont égaux.',[
('Comparer les classes',r'Toutes ont $42$ millions. Les milliers donnent $907<970<971$. Pour A et C, les milliers sont égaux ; $051<105$, donc C précède A. Pour B et D, $015<150$, donc B précède D.')],r'C, A, B, D, E.'),
question(2,'Lire et décomposer E','On lit les trois classes ; pour les milliers entiers, on sépare les trois derniers chiffres.',[
('Lire',r'$42\mid971\mid005$ se lit « quarante-deux millions neuf cent soixante et onze mille cinq ».'),('Décomposer par classes',r"""$$
\begin{aligned}
42\,971\,005&=42\times1\,000\,000\\
&\quad+971\times1\,000+5
\end{aligned}
$$"""),('Compter les milliers',r'$42\,971\,005=42\,971\times1\,000+5$ ; $5<1\,000$.')],r'« Quarante-deux millions neuf cent soixante et onze mille cinq » ; $42\,971$ milliers entiers et $5$ unités.'),
question(3,'Encadrer et intercaler','On respecte le rang de l’encadrement et on contrôle les deux bornes de l’intercalation.',[
('À la centaine de mille',r'$42\,907\,105=42\,900\,000+7\,105$. La centaine de mille suivante est $43\,000\,000$.'),('Choisir un entier entre C et A',r'Par exemple $42\,907\,100$ : $42\,907\,051<42\,907\,100<42\,907\,105$.')],r'$42\,900\,000<42\,907\,105<43\,000\,000$ ; intercalation possible : $42\,907\,100$.'),
question(4,'Une dernière graduation','On calcule l’écart connu, puis on le partage par le nombre d’intervalles.',[
('Le pas',r'$43\,000\,000-42\,500\,000=500\,000$. Cinq intervalles : $500\,000\div5=100\,000$.'),('Lire P',r'$P$ est au troisième pas : $42\,500\,000+300\,000=42\,800\,000$.'),('Placer Q',r'$43\,000\,000$ est la graduation donnée à droite, au cinquième pas après $42\,500\,000$.'),('La figure complétée','[IMAGE_2]')],r'Pas : $100\,000$ ; $P$ : $42\,800\,000$ ; $Q$ sur la graduation $43\,000\,000$.')
], 'Les zéros gardent leur place même à l’intérieur de grands nombres très proches. On vérifie les unités simples lorsque les millions et les milliers sont égaux.',r"""1. C, A, B, D, E.
2. Quarante-deux millions neuf cent soixante et onze mille cinq ; $42\times1\,000\,000+971\times1\,000+5$ ; $42\,971$ milliers.
3. $42\,900\,000<42\,907\,105<43\,000\,000$ ; par exemple $42\,907\,100$ entre C et A.
4. Pas $100\,000$ ; $P$ : $42\,800\,000$ ; $Q$ au cinquième pas.""")

texte='\n===\n\n'.join(blocs)+'\n===\n'
texte=texte.replace('Le zéro tout à gauche est inutile.','Les zéros placés tout à gauche sont inutiles.')
for ancien,nouveau in [
    (r'$3\,400\,520<3\,405\,020<3\,405\,200<3\,450\,020<3\,450\,200$',
     r'$3\,400\,520$ ; $3\,405\,020$ ; $3\,405\,200$ ; $3\,450\,020$ ; $3\,450\,200$'),
    (r'$3\,450\,200>3\,450\,020>3\,405\,200>3\,405\,020>3\,400\,520$',
     r'$3\,450\,200$ ; $3\,450\,020$ ; $3\,405\,200$ ; $3\,405\,020$ ; $3\,400\,520$'),
    (r'$10\,000\,000+2\,000\,000+300\,000+40\,000+5\,000+6$.',
     r'''

$$
\begin{aligned}
12\,345\,006&=10\,000\,000+2\,000\,000\\
&\quad+300\,000+40\,000+5\,000+6
\end{aligned}
$$''')]:
    texte=texte.replace(ancien,nouveau)
(D/'exercices.txt').write_text(texte,encoding='utf-8')
meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
gardes={3843,3844,3845,3846,3854,3848,3856,3861,3857,3860}
(D/'exercices_retires.txt').write_text('\n'.join(f"{e['id']} # {e['titre']} — variante regroupée dans les dix exercices progressifs ; capacité conservée." for e in meta['exercices'] if e['id'] not in gardes)+'\n',encoding='utf-8')
print('291 : cours, fiche, 10 exercices rédigés ; 11 variantes retirées du fichier final.')
