# -*- coding: utf-8 -*-
"""Rédaction locale originale, notion CM2 297."""
from pathlib import Path
import json
D=Path(__file__).resolve().parent
def write(n,s):
    s=s.replace('$ €', '$ €')
    (D/n).write_text(s.strip()+'\n',encoding='utf8')
write('cours_298.txt',r'''
Titre: Additionner, soustraire et multiplier des entiers

<!-- optitab:1 -->
::: objectifs
- Choisir entre addition, soustraction et multiplication selon la situation.
- Calculer de tête ou poser une opération en expliquant les échanges.
- Estimer et contrôler un résultat.
- Respecter une ou deux paires de parenthèses et résoudre des problèmes à étapes.
:::

## I. Comprendre ce que l'on cherche

Une école possède $1\,548$ livres et en reçoit $276$. Pour trouver le nouveau total, on **réunit** les deux quantités : on calcule une addition.

::: definition Trois opérations
- **Additionner** : réunir des quantités ou ajouter une quantité. Le résultat est une **somme**.
- **Soustraire** : chercher ce qui reste, ce qui manque ou l'écart entre deux quantités. Le résultat est une **différence**.
- **Multiplier** : répéter une même quantité. Le résultat est un **produit** ; les nombres multipliés sont les **facteurs**.
:::

::: exemple Choisir avec le sens
Trois cartons de $24$ livres contiennent $3\times24=72$ livres. Si on en distribue $19$, il en reste $72-19=53$.

« Trois fois autant » signifie trois quantités identiques ; « trois de plus » signifie ajouter trois unités.
:::

## II. Additionner en colonnes

::: methode Aligner les rangs
1. Placer les unités sous les unités, les dizaines sous les dizaines, etc.
2. Additionner de droite à gauche.
3. Dès que l'on a dix unités d'un rang, les échanger contre une unité du rang suivant : c'est une **retenue**.
:::

[IMAGE_1]

::: exemple Les livres de l'école
- Unités : $8+6=14$ unités, soit $1$ dizaine et $4$ unités. On écrit $4$ et on retient $1$ dizaine.
- Dizaines : $4+7+1=12$. On écrit $2$ et on retient $1$ centaine.
- Centaines : $5+2+1=8$ ; milliers : $1$.

$$1\,548+276=1\,824$$
:::

::: attention Une retenue a une valeur
La retenue au-dessus des dizaines vaut une dizaine, pas une unité. On la compte dans la bonne colonne, une seule fois.
:::

## III. Soustraire en faisant des échanges

::: methode Conserver la même quantité
On aligne les rangs. Si une colonne ne contient pas assez d'unités pour retirer la quantité demandée, on échange une unité du rang supérieur contre dix unités du rang courant. On poursuit ces échanges à travers un zéro si nécessaire.
:::

::: exemple Calculer $6\,402-1\,785$
Pour retirer $5$ unités, on a seulement $2$ unités et aucune dizaine disponible. On échange une centaine contre $10$ dizaines, puis une dizaine contre $10$ unités : on a $3$ centaines, $9$ dizaines et $12$ unités.

Pour retirer $7$ centaines, il faut encore échanger un millier contre $10$ centaines. On réécrit donc $6\,402$ comme **$5$ milliers, $13$ centaines, $9$ dizaines et $12$ unités**. La valeur totale ne change pas.

[IMAGE_2]

On retire colonne par colonne : $12-5=7$, $9-8=1$, $13-7=6$, $5-1=4$.

$$6\,402-1\,785=4\,617$$
Contrôle par l'addition : $4\,617+1\,785=6\,402$.
:::

::: attention Le zéro n'est pas une réserve de dix
Un zéro ne donne pas une dizaine tout seul. Il faut d'abord faire un échange avec un rang où une unité est disponible. On explique d'où viennent les unités ajoutées.
:::

## IV. Multiplier : décomposer pour poser

Pour calculer $286\times34$, on répète $286$ **$30$ fois puis $4$ fois**, car $34=30+4$.

[IMAGE_3]

::: exemple Les deux produits partiels
Pour $286\times4$ :
- $6\times4=24$ : écrire $4$, retenir $2$ dizaines ;
- $8\times4+2=34$ : écrire $4$, retenir $3$ centaines ;
- $2\times4+3=11$ : on obtient $1\,144$.

Pour $286\times30$, on calcule $286\times3=858$, puis $858\times10=8\,580$.

On réunit les produits partiels : $1\,144+8\,580=9\,724$.
:::

::: retenir Le rang de chaque ligne
Dans la ligne correspondant à $30$, on compte des dizaines : son chiffre des unités est $0$. Ce zéro n'est pas décoratif ; il traduit la multiplication par $10$.
:::

## V. Choisir un calcul mental efficace

::: methode Des faits à mémoriser
Connaître les tables d'addition et de multiplication aide à compléter des égalités : $8+7=15$, $7\times8=56$ et $9\times6=54$.

Les doubles et les moitiés se répondent : $75+75=150$ et $600+600=1\,200$. La moitié de $150$ est $75$ ; celle de $1\,200$ est $600$.

Les quatre premiers multiples non nuls de $25$ : $25$, $50$, $75$, $100$.

Les paires de facteurs de $60$ : $1\times60$, $2\times30$, $3\times20$, $4\times15$, $5\times12$, $6\times10$.
:::

### Regrouper et décomposer

::: exemple Des groupes commodes
Pour $38+47+62$, on réunit $38$ et $62$ : $38+62=100$, puis $100+47=147$.

Pour $4\times23\times25$, on regroupe $4\times25=100$, puis $23\times100=2\,300$.

Pour $16\times103$, on calcule $16\times100=1\,600$ et $16\times3=48$, puis $1\,600+48=1\,648$.
:::

### Passer par un nombre rond

::: exemple Compenser ce que l'on a ajouté ou retiré en trop
- Ajouter $29$ : ajouter $30$, puis retirer $1$. Ainsi $346+29=376-1=375$.
- Retirer $98$ : retirer $100$, puis remettre $2$. Ainsi $725-98=625+2=627$.

La même idée fonctionne avec $8$, $9$, $18$, $19$, $28$, $29$, jusqu'à $98$ et $99$.
:::

::: exemple Produits de nombres ronds
$600\times70$, c'est $6\times7=42$ groupes de $100\times10=1\,000$ : on obtient $42\,000$.

On explique les rangs avant d'écrire les zéros.
:::

## VI. Les parenthèses indiquent les groupes

::: methode Respecter les groupes de calcul
Calculer d'abord l'intérieur d'une paire de parenthèses. Quand une paire est dans une autre, commencer par **la plus intérieure**. Recopier le reste sans le changer et écrire une ligne par étape.
:::

::: exemple Deux groupes séparés
$$
\begin{aligned}
(18+12)\times(11-7)&=30\times4\\
&=120
\end{aligned}
$$
:::

::: exemple Deux groupes emboîtés
$$
\begin{aligned}
40-(2\times(9-3))&=40-(2\times6)\\
&=40-12\\
&=28
\end{aligned}
$$
:::

::: attention Répéter tout le groupe
Trois achats comprenant chacun un carnet à $5$ € et un crayon à $2$ € coûtent $3\times(5+2)=21$ €. Calculer $3\times5+2=17$ € ne compterait qu'un seul crayon.
:::

## VII. Estimer, calculer, vérifier

::: methode Avant et après le calcul
1. Choisir l'opération d'après le sens ; dessiner les relations si cela aide.
2. **Estimer** avec des nombres proches et faciles. Le symbole $\approx$ signifie « est approximativement égal à ».
3. Choisir le mental si les nombres se prêtent à un regroupement ; sinon, poser.
4. Contrôler : addition pour une soustraction, autre décomposition pour un produit, comparaison à l'estimation.
5. Répondre avec une phrase et une unité.
:::

::: exemple
$286\times34$ est proche de $300\times30=9\,000$. Le résultat exact $9\,724$ est cohérent. $972$ serait beaucoup trop petit ; $97\,240$, beaucoup trop grand. Une estimation aide à repérer une erreur, mais ne remplace pas un contrôle exact.
:::

::: retenir
- Je choisis une opération pour ce qu'elle représente.
- Je garde les rangs alignés ; une retenue ou un échange conserve la quantité.
- Dans un produit posé, chaque ligne correspond à un rang du multiplicateur.
- Pour calculer de tête : tables, regroupements, décompositions et compensations.
- Je respecte les parenthèses, j'estime et je vérifie le résultat.
:::
''')
write('fiche_236.txt',r'''
Titre: Additionner, soustraire et multiplier des entiers

<!-- optitab:1 -->
::: retenir Choisir et poser
**Somme** : réunir ; **différence** : retirer, compléter ou comparer ; **produit** : répéter une même quantité.

Aligner unités, dizaines, centaines… Une retenue échange dix unités d'un rang contre une unité du rang suivant. En soustraction, les échanges gardent la même quantité.
:::

::: methode Multiplier
$34=30+4$ : pour $286\times34$, calculer $286\times4=1\,144$ et $286\times30=8\,580$ ; puis réunir : $9\,724$.
:::

::: methode Calculer de tête
- Regrouper : $4\times23\times25=2\,300$.
- Décomposer : $16\times103=1\,600+48=1\,648$.
- Ajouter $29$ : ajouter $30$, retirer $1$.
- Retirer $98$ : retirer $100$, remettre $2$.
- Nombres ronds : $600\times70=42\,000$.
:::

::: methode Parenthèses
Commencer par le groupe le plus intérieur.

$$
\begin{aligned}
40-(2\times(9-3))&=40-(2\times6)\\
&=40-12\\
&=28
\end{aligned}
$$
:::

::: attention Vérifier
Une estimation donne un résultat proche, pas exact. Pour $6\,402-1\,785=4\,617$, vérifier $4\,617+1\,785=6\,402$. « Trois fois autant » est différent de « trois de plus ». Répondre avec l'unité demandée.
:::
''')
EX=[]
def q(n,t,m,st,r):
    s=f'## Question {n} : {t}\n\n::: methode\n{m}\n:::\n\n'
    for h,b in st:s+=f'::: etape {h}\n{b}\n:::\n\n'
    return s+f'::: resultat\n{r}\n:::\n'
def ex(i,t,d,eno,qs,att,sol):EX.append(f'=== {t}\nId: {i}\nDifficulté: {d}\n\nÉnoncé:\n<!-- optitab:1 -->\n{eno.strip()}\n\nÉtapes:\n<!-- optitab:1 -->\n'+'\n'.join(qs)+f'\n::: attention À vérifier\n{att}\n:::\n\nSolution:\n<!-- optitab:1 -->\n{sol.strip()}\n\n===')
ex(3969,'Découverte - Une somme et ses retenues','easy',r'''
Une imprimerie a produit $38\,476$ affiches le matin et $7\,859$ l'après-midi.

[IMAGE_1]

1. Estimer le total en remplaçant $38\,476$ par $38\,500$ et $7\,859$ par $7\,900$.
2. Poser et calculer le nombre exact d'affiches. Expliquer les retenues des unités et des dizaines, puis terminer les autres colonnes.
3. Comparer à l'estimation. Quelle soustraction permet de vérifier le total ? Donner son résultat.
''',[
q(1,'Prévoir le total','On remplace les deux nombres par les nombres proches indiqués.', [('Additionner les nombres approchés',r'$38\,500+7\,900=46\,400$.')],r'On attend environ $46\,400$ affiches.'),
q(2,'Additionner et échanger','On aligne chaque rang et on avance de droite à gauche.', [('Unités et dizaines',r'$6+9=15$ unités : écrire $5$, retenir $1$ dizaine. Puis $7+5+1=13$ dizaines : écrire $3$, retenir $1$ centaine.'),('Centaines et milliers',r'$4+8+1=13$ centaines : écrire $3$, retenir $1$ millier. $8+7+1=16$ milliers : écrire $6$, retenir $1$ dizaine de mille. Enfin $3+1=4$ dizaines de mille.'),('La somme posée',r'[IMAGE_2]')],r'L’imprimerie a produit $46\,335$ affiches.'),
q(3,'Contrôler la somme','En retirant une partie du total, on doit retrouver l’autre partie.', [('Comparer et contrôler',r'$46\,335$ est proche de $46\,400$. Le contrôle exact est $46\,335-7\,859=38\,476$ : on retrouve la production du matin.')],r'Contrôle : $46\,335-7\,859=38\,476$.')],r'Une retenue compte dans la colonne immédiatement à gauche ; oublier celle qui vient des milliers modifierait les dizaines de mille.',r'''
1. Environ $46\,400$ affiches.
2. $46\,335$ affiches.
3. $46\,335-7\,859=38\,476$.
''')
ex(3970,'Découverte - Soustraire à travers les zéros','easy',r'''
Un entrepôt possède $70\,200$ étiquettes et en utilise $2\,460$.

[IMAGE_1]

1. Poser la soustraction. Expliquer les échanges nécessaires dans les dizaines, puis dans les centaines.
2. Calculer le nombre d'étiquettes restantes.
3. Vérifier le résultat par une addition et expliquer pourquoi ce contrôle convient.
''',[
q(1,'Préparer les échanges','On échange des unités de rang supérieur sans modifier le nombre de départ.', [('Pour les dizaines',r'On retire $0$ unité à $0$ unité. Pour retirer $6$ dizaines, on échange une des $2$ centaines contre $10$ dizaines : il reste $1$ centaine.'),('Pour les centaines',r'Pour retirer $4$ centaines, la centaine restante ne suffit pas. Les milliers valent $0$ : on échange une dizaine de mille contre $10$ milliers, puis un de ces milliers contre $10$ centaines.'),('La même quantité dans les rangs',r'''On a désormais $6$ dizaines de mille, $9$ milliers, $11$ centaines, $10$ dizaines et $0$ unité. Vérification :

$$
\begin{aligned}
60\,000+9\,000&=69\,000\\
1\,100+100&=1\,200\\
69\,000+1\,200&=70\,200
\end{aligned}
$$
''')],r'Le nombre $70\,200$ est réécrit sans changer sa valeur ; les colonnes permettent maintenant de soustraire.'),
q(2,'Retirer dans chaque rang','On soustrait les valeurs du second nombre aux quantités préparées.', [('Calculer de droite à gauche',r'Unités : $0-0=0$. Dizaines : $10-6=4$. Centaines : $11-4=7$. Milliers : $9-2=7$. Dizaines de mille : $6-0=6$.'),('Les rangs et le résultat',r'[IMAGE_2]')],r'Il reste $67\,740$ étiquettes.'),
q(3,'Reconstituer le stock initial','Le reste et les étiquettes utilisées doivent redonner le stock de départ.', [('Réunir les deux parties',r'$67\,740+2\,460=70\,200$. La quantité initiale est bien retrouvée.')],r'La soustraction est vérifiée par l’addition $67\,740+2\,460=70\,200$.')],r'On ne remplace pas un zéro par $10$ sans chercher d’où vient l’échange. Chaque quantité prise à un rang doit être retirée de ce rang.',r'''
1. Après échanges : $6$ dizaines de mille, $9$ milliers, $11$ centaines, $10$ dizaines, $0$ unité.
2. $67\,740$ étiquettes.
3. $67\,740+2\,460=70\,200$.
''')
ex(3971,'Découverte - Construire un produit posé','easy',r'''
On veut calculer $407\times26$. Le schéma est à compléter.

[IMAGE_1]

1. Calculer $407\times6$, puis $407\times20$. Expliquer la retenue pour $407\times6$ et le rôle du zéro dans $407\times20$.
2. Poser le produit complet et calculer $407\times26$.
3. Vérifier le résultat en décomposant cette fois $407$ en $400+7$.
''',[
q(1,'Calculer les deux produits partiels','Vingt-six répétitions, c’est vingt répétitions et six répétitions.', [('Six fois 407',r'$7\times6=42$ : écrire $2$ unités, retenir $4$ dizaines. Puis $0\times6+4=4$ dizaines. Enfin $4\times6=24$ centaines : le produit vaut $2\,442$.'),('Vingt fois 407',r'$407\times2=814$, puis $814\times10=8\,140$. La ligne de vingt répétitions finit par $0$ unité.'),('Les calculs des deux chiffres',r'[IMAGE_2]')],r'$407\times6=2\,442$ ; $407\times20=8\,140$.'),
q(2,'Réunir les produits partiels','On additionne les deux résultats en respectant leurs rangs.', [('Calculer le total',r'$2\,442+8\,140=10\,582$.'),('Le produit posé',r'[IMAGE_3]')],r'$407\times26=10\,582$.'),
q(3,'Changer de décomposition','Quatre cent sept fois vingt-six, c’est quatre cents fois vingt-six et encore sept fois vingt-six.', [('Les deux contributions',r'$400\times26=10\,400$ et $7\times26=182$.'),('Réunir et comparer',r'$10\,400+182=10\,582$. On retrouve exactement le résultat posé.')],r'Le produit est vérifié : $10\,582$.')],r'La seconde ligne représente $407\times20$, pas seulement $407\times2$. Aligner $814$ comme des unités au lieu de dizaines donnerait un faux total.',r'''
1. $2\,442$ ; $8\,140$.
2. $10\,582$.
3. $10\,400+182=10\,582$.
''')
ex(3979,'Entraînement - Des calculs de tête expliqués','medium',r'''
Calculer sans poser les opérations. Écrire les étapes utiles ; il n'y a pas de limite de temps.

1. Calculer $457+8$ et $457+19$ en passant par une dizaine ronde.
2. Calculer $623-18$ et $623-99$ en compensant ce qui a été retiré en trop.
3. Calculer $178+42+22+58$ avec des regroupements commodes.
4. Compléter avec des faits connus : $8+\ldots=15$ ; $10=7+\ldots$ ; $7\times\ldots=42$ ; $9\times6=\ldots$. Donner aussi les doubles de $75$ et de $600$, puis les moitiés de $120$ et de $1\,200$.
5. Donner les quatre premiers multiples non nuls de $25$. Écrire toutes les paires de facteurs entiers dont le produit vaut $60$, du plus petit facteur $1$ jusqu'au plus petit facteur $6$.
''',[
q(1,'Ajouter près d’une dizaine','On ajoute un nombre rond, puis on retire le dépassement.', [('Ajouter huit',r'On ajoute $10$ : $457+10=467$. Puis on retire les $2$ unités ajoutées en trop : $467-2=465$.'),('Ajouter dix-neuf',r'On ajoute $20$ : $457+20=477$. Puis on retire l’unité ajoutée en trop : $477-1=476$.')],r'$465$ ; $476$.'),
q(2,'Retirer près d’un nombre rond','Si on retire trop, on remet la différence.', [('Retirer dix-huit',r'On retire $20$ : $623-20=603$. Puis on remet les $2$ unités retirées en trop : $603+2=605$.'),('Retirer quatre-vingt-dix-neuf',r'On retire $100$ : $623-100=523$. Puis on remet l’unité retirée en trop : $523+1=524$.')],r'$605$ ; $524$.'),
q(3,'Former des centaines','On réunit les nombres qui se complètent, sans changer la somme.', [('Faire les groupes',r'$178+22=200$ et $42+58=100$.'),('Additionner les groupes',r'$200+100=300$.')],r'La somme vaut $300$.'),
q(4,'Mobiliser les tables et les doubles','On retrouve les résultats mémorisés et on vérifie les nombres manquants.', [('Les quatre égalités',r'$8+7=15$, $10=7+3$, $7\times6=42$ et $9\times6=54$.'),('Doubles et moitiés',r'$75+75=150$ ; $600+600=1\,200$ ; $60+60=120$. La moitié de $120$ est $60$ et celle de $1\,200$ est $600$.')],r'''À compléter : $7$ ; $3$ ; $6$ ; $54$.

Doubles : $150$ ; $1\,200$.

Moitiés : $60$ ; $600$.'''),
q(5,'Reconnaître des produits utiles','On compte de vingt-cinq en vingt-cinq et on retrouve les paires de facteurs de soixante.', [('Les multiples de vingt-cinq',r'$1\times25=25$, $2\times25=50$, $3\times25=75$, $4\times25=100$.'),('Les paires de facteurs',r'''
| Petit facteur | Produit égal à $60$ |
|---|---|
| $1$ | $1\times60$ |
| $2$ | $2\times30$ |
| $3$ | $3\times20$ |
| $4$ | $4\times15$ |
| $5$ | $5\times12$ |
| $6$ | $6\times10$ |
''')],r'Les multiples sont $25$, $50$, $75$, $100$. Les six paires sont données dans le tableau.')],r'Pour retirer $18$, retirer $20$ retire deux unités de trop : il faut les remettre, pas en retirer encore deux.',r'''
1. $465$ ; $476$.
2. $605$ ; $524$.
3. $300$.
4. $7$ ; $3$ ; $6$ ; $54$. Doubles : $150$ ; $1\,200$. Moitiés : $60$ ; $600$.
5. Multiples : $25$, $50$, $75$, $100$. Produits égaux à $60$ : $1\times60$, $2\times30$, $3\times20$, $4\times15$, $5\times12$, $6\times10$.
''')
ex(3978,'Entraînement - Des produits ingénieux','medium',r'''
1. Calculer $4\times37\times25$ en choisissant d'abord un produit facile.
2. Calculer $18\times102$ en décomposant $102$ en $100+2$. Expliquer ce que représentent les deux produits obtenus.

[IMAGE_1]

3. Calculer $700\times800$ et $60\times3\,000$. Justifier les zéros à partir des centaines, dizaines et milliers.
''',[
q(1,'Regrouper les facteurs','On peut changer l’ordre et regrouper les facteurs pour faire apparaître un produit connu.', [('Former cent',r'$4\times25=100$.'),('Terminer',r'$37\times100=3\,700$.')],r'$4\times37\times25=3\,700$.'),
q(2,'Décomposer les répétitions','Cent deux fois dix-huit, c’est cent fois dix-huit et deux fois dix-huit.', [('Calculer les deux morceaux',r'$18\times100=1\,800$ et $18\times2=36$.'),('Réunir',r'$1\,800+36=1\,836$.'),('La décomposition complétée',r'[IMAGE_2]')],r'$18\times102=1\,836$.'),
q(3,'Expliquer les rangs','On multiplie les chiffres utiles puis les valeurs de leurs rangs.', [('Des centaines par des centaines',r'$7\times8=56$ ; $100\times100=10\,000$. Donc $700\times800=56\times10\,000=560\,000$.'),('Des dizaines par des milliers',r'$6\times3=18$ ; $10\times1\,000=10\,000$. Donc $60\times3\,000=18\times10\,000=180\,000$.')],r'$560\,000$ ; $180\,000$.')],r'Ajouter les zéros ne suffit pas comme explication : $700$ représente sept centaines et $800$ huit centaines. On doit conserver la valeur des rangs.',r'''
1. $3\,700$.
2. $1\,836$.
3. $560\,000$ ; $180\,000$.
''')
ex(3980,'Entraînement - Les groupes de calcul','medium',r'''
Calculer en recopiant une ligne par étape.

1. $A=6\times(14+8)$.
2. $B=(25+15)\times(9-6)$.
3. $C=50-(3\times(12-5))$. Préciser quel groupe est le plus intérieur.

[IMAGE_1]

4. Trois enfants achètent chacun un carnet à $7$ € et un feutre à $9$ €. Choisir le calcul qui donne la dépense : $3\times(7+9)$ ou $(3\times7)+9$. Calculer et expliquer le rôle des parenthèses.
''',[
q(1,'Calculer A','On calcule d’abord la quantité dans le groupe.', [('Addition puis répétition',r'$14+8=22$, puis $6\times22=132$.')],r'$A=132$.'),
q(2,'Calculer B','Les deux parenthèses donnent les deux nombres à multiplier.', [('Les deux groupes',r'$25+15=40$ et $9-6=3$.'),('Le produit',r'$40\times3=120$.')],r'$B=120$.'),
q(3,'Calculer C','On traite les groupes emboîtés du plus intérieur au plus extérieur.', [('La différence intérieure',r'Le groupe le plus intérieur est $(12-5)$ : il vaut $7$.'),('Le produit puis le retrait',r'$3\times7=21$, puis $50-21=29$.'),('Les cases complétées',r'[IMAGE_2]')],r'$C=29$.'),
q(4,'Répéter le bon groupe','Chaque enfant achète les deux objets : on répète trois fois le prix des deux objets réunis.', [('Un enfant puis trois',r'$7+9=16$ € pour un enfant. Trois enfants paient $3\times16=48$ €.'),('Comprendre l’autre écriture',r'$(3\times7)+9=21+9=30$ € ne compterait qu’un seul feutre.')],r'Le bon calcul est $3\times(7+9)=48$ €. Les parenthèses réunissent l’achat d’un enfant.')],r'Dans des parenthèses emboîtées, on ne commence pas par $50-3$ : la quantité retirée à $50$ doit d’abord être calculée entièrement.',r'''
1. $132$.
2. $120$.
3. $29$ ; groupe intérieur $(12-5)$.
4. $3\times(7+9)=48$ €.
''')
ex(3983,'Problème - Retrouver le stock de la bibliothèque','medium',r'''
Une bibliothèque reçoit $1\,250$ livres, puis en prête $875$. Après ces deux actions, il lui reste $2\,840$ livres dans ses rayons.

[IMAGE_1]

1. Combien de livres étaient en rayon juste avant les prêts ?
2. Combien étaient en rayon au début, avant la livraison ?
3. Vérifier en refaisant les deux actions dans l'ordre du récit.
''',[
q(1,'Remonter les prêts','On remet les livres prêtés pour retrouver la quantité juste avant les prêts.', [('Revenir en arrière',r'$2\,840+875=3\,715$ livres.')],r'Il y avait $3\,715$ livres en rayon juste avant les prêts.'),
q(2,'Remonter la livraison','On retire les livres reçus de la quantité qui suivait la livraison.', [('Retrouver le départ',r'$3\,715-1\,250=2\,465$ livres.'),('Le récit complété',r'[IMAGE_2]')],r'Le stock initial était de $2\,465$ livres.'),
q(3,'Contrôler dans le sens du récit','La livraison augmente le stock ; les prêts le diminuent.', [('Ajouter puis retirer',r'$2\,465+1\,250=3\,715$, puis $3\,715-875=2\,840$. On retrouve le stock final donné.')],r'Le résultat initial est vérifié : $2\,465$ livres.')],r'Le mot « reçoit » n’impose pas toujours une addition dans la recherche : ici, pour retrouver ce qui était présent avant la livraison, on retire les livres reçus.',r'''
1. $3\,715$ livres.
2. $2\,465$ livres.
3. $2\,465+1\,250-875=2\,840$.
''')
ex(3984,'Problème - Trois fois autant de photos','medium',r'''
Sam possède $128$ photos. Léa en possède **trois fois autant** que Sam.

[IMAGE_1]

1. Combien de photos Léa possède-t-elle ?
2. Combien Sam et Léa possèdent-ils de photos à eux deux ?
3. Combien Léa a-t-elle de photos de plus que Sam ? Un camarade propose $128+3=131$ pour son nombre de photos : expliquer son erreur.
''',[
q(1,'Les photos de Léa','Trois fois autant signifie trois groupes de même taille que la collection de Sam.', [('Répéter cent vingt-huit',r'$128\times3=384$.')],r'Léa possède $384$ photos.'),
q(2,'Les deux collections réunies','On réunit la collection de Sam et celle de Léa.', [('Additionner',r'$128+384=512$ photos.'),('Les collections représentées',r'[IMAGE_2]')],r'Ils possèdent $512$ photos à eux deux.'),
q(3,'L’écart et le sens des mots','Pour chercher « de plus », on calcule l’écart entre les deux collections.', [('Calculer l’écart',r'$384-128=256$ photos. Le schéma montre aussi deux groupes supplémentaires de $128$ : $2\times128=256$.'),('Expliquer l’erreur',r'$128+3=131$ signifierait « trois photos de plus ». Léa possède trois fois autant, donc $3\times128$, et non $128+3$.')],r'Léa possède $256$ photos de plus que Sam ; le camarade confond « fois autant » et « de plus ».')],r'On distingue le nombre de photos de Léa ($384$), l’ensemble des deux collections ($512$) et leur écart ($256$).',r'''
1. $384$ photos.
2. $512$ photos.
3. $256$ photos de plus ; il faut multiplier par $3$.
''')
ex(3988,'Problème - Commander exactement le bon nombre','medium',r'''
Une école veut acheter **exactement $54$ cahiers**. Le magasin vend seulement des lots entiers :

| Lot | Nombre de cahiers | Prix du lot |
|---|---|---|
| A | $10$ | $18$ € |
| B | $6$ | $12$ € |

On peut choisir **zéro lot d'un type**. On ne peut pas ouvrir un lot.

1. Pourquoi ne peut-on pas acheter plus de cinq lots A ?
2. Chercher toutes les commandes possibles. Pour cela, examiner successivement $0$, $1$, $2$, $3$, $4$ et $5$ lots A. Calculer combien de cahiers il reste à fournir et vérifier s'ils peuvent former des lots B entiers.
3. Calculer le coût de chaque commande possible et choisir la moins chère. Justifier que la recherche est complète.
''',[
q(1,'Limiter les possibilités','On ne doit pas dépasser le nombre exact de cahiers demandé.', [('Tester cinq et six lots',r'$5\times10=50$ cahiers ; $6\times10=60$ cahiers. Six lots A dépasseraient déjà $54$, avant tout ajout de lots B.')],r'Il faut entre $0$ et $5$ lots A.'),
q(2,'Examiner tous les cas','On compte les cahiers des lots A, puis on cherche un nombre entier de lots de six pour compléter.', [('Une liste organisée',r'''
| Lots A | Restant | Lots B |
|---|---|---|
| $0$ | $54$ | $9\times6=54$ : $9$ lots B |
| $1$ | $44$ | $7\times6=42$<br>$8\times6=48$<br>Impossible |
| $2$ | $34$ | $5\times6=30$<br>$6\times6=36$<br>Impossible |
| $3$ | $24$ | $4\times6=24$ : $4$ lots B |
| $4$ | $14$ | $2\times6=12$<br>$3\times6=18$<br>Impossible |
| $5$ | $4$ | $0\times6=0$<br>$1\times6=6$<br>Impossible |
'''),('Contrôler les commandes possibles',r'$0\times10+9\times6=54$ ; $3\times10+4\times6=30+24=54$.')],r'Deux commandes possibles : $0$ lot A et $9$ lots B ; ou $3$ lots A et $4$ lots B.'),
q(3,'Choisir le coût minimal','On calcule le coût de chacune des deux commandes qui respectent la contrainte.', [('La commande sans lot A',r'$9\times12=108$ €.'),('La commande avec trois lots A',r'$3\times18=54$ € et $4\times12=48$ €. Total : $54+48=102$ €.'),('Comparer et conclure',r'$102<108$ ; économie $108-102=6$ €. Tous les nombres possibles de lots A, de $0$ à $5$, ont été examinés : aucun autre cas n’est oublié.')],r'La commande la moins chère est $3$ lots A et $4$ lots B : $102$ €.')],r'Une commande moins chère qui donnerait moins ou plus de $54$ cahiers ne répondrait pas à la demande. Il faut d’abord respecter le nombre exact, puis comparer les coûts.',r'''
1. Six lots A donneraient déjà $60$ cahiers.
2. Neuf lots B seuls ; ou trois lots A et quatre lots B.
3. $108$ € ou $102$ € ; minimum $102$ € avec trois lots A et quatre lots B.
''')
ex(3989,'Synthèse - Préparer une sortie et son budget','medium',r'''
Trois classes de $24$ élèves partent en sortie, accompagnées de $6$ adultes. L'autocar dispose de $80$ places et coûte $420$ € pour le groupe. L'entrée coûte $4$ € par élève et l'atelier $3$ € par élève. Ces deux activités sont gratuites pour les adultes. L'école finance toute la sortie avec un budget de $1\,000$ €.

[IMAGE_1]

1. Combien d'élèves partent ? Combien de personnes occupent l'autocar ? Reste-t-il assez de places ?
2. Calculer le coût de l'entrée et de l'atelier réunis pour tous les élèves.
3. Calculer le coût total de la sortie et l'argent restant dans le budget. Écrire un calcul avec des parenthèses qui donne le coût total.
4. Un parent propose $(420+72)\times(4+3)$ pour le coût total. Expliquer ce qui est compté plusieurs fois à tort.
''',[
q(1,'Compter les voyageurs','On calcule les trois groupes d’élèves, puis on ajoute les adultes.', [('Les élèves et les personnes',r'$3\times24=72$ élèves. Avec les adultes : $72+6=78$ personnes.'),('Contrôler les places',r'$78\leq80$ : l’autocar suffit. Il reste $80-78=2$ places libres.')],r'$72$ élèves, $78$ personnes ; $2$ places libres.'),
q(2,'Le prix des activités','L’école paie les deux activités pour chaque élève ; les adultes bénéficient de la gratuité.', [('Le groupe d’un élève',r'$4+3=7$ €.'),('Répéter pour les élèves',r'$72\times7=504$ €.')],r'Les activités coûtent $504$ € pour tous les élèves.'),
q(3,'Réunir les dépenses puis calculer le reste','Le transport est payé une seule fois pour le groupe.', [('Le total',r'$420+504=924$ €. Un calcul avec parenthèses est $420+(72\times(4+3))$.'),('Le budget restant',r'$1\,000-924=76$ €.'),('Le budget décomposé',r'[IMAGE_2]')],r'Coût total : $924$ € ; reste : $76$ €.'),
q(4,'Examiner la proposition','On regarde à quoi s’applique la multiplication par sept.', [('Le transport répété à tort',r'Dans $(420+72)\times(4+3)$, on multiplie $420+72$ par $7$. On compte donc sept fois le transport de $420$ €, au lieu d’une seule fois. Ce calcul vaut $492\times7=3\,444$ €, ce qui dépasse fortement le vrai coût.')],r'Le transport est répété à tort sept fois. Le bon calcul est $420+(72\times(4+3))=924$ €.')],r'On compte les six adultes dans les places de l’autocar, mais pas dans les activités payantes. Un coût pour le groupe ne se répète pas pour chaque élève.',r'''
1. $72$ élèves ; $78$ personnes ; $2$ places libres.
2. $504$ €.
3. $924$ € au total ; $76$ € restants.
4. Le transport serait compté sept fois.
''')
write('exercices.txt','\n\n'.join(EX))
kept={3969,3970,3971,3979,3978,3980,3983,3984,3988,3989}
reasons={3972:'calcul mental repris et diversifié dans 3979',3974:'estimation travaillée dans 3969 et les contrôles du cours',3975:'sortie complète conservée en synthèse 3989',3973:'parenthèses reprises dans 3980, avec groupes imbriqués',3977:'soustraction et échanges approfondis dans 3970',3981:'choix mental ou posé travaillé dans 3978 et 3979',3982:'doublon de la sortie, conservée en 3989',3976:'addition avec retenues expliquées dans 3969',3986:'variantes mentales reprises dans 3979',3987:'parenthèses et sens des groupes repris dans 3980 et 3989',3985:'produits repris dans 3971 et dénombrement/choix dans 3988'}
m=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf8'))
write('exercices_retires.txt','\n'.join(f"{e['id']} # {e['titre']} — {reasons[e['id']]}." for e in m['exercices'] if e['id'] not in kept))
print('Cours, fiche et dix exercices rédigés.')
