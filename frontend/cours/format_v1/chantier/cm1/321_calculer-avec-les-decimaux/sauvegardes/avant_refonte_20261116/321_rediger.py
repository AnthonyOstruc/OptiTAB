from pathlib import Path
D=Path(__file__).resolve().parent
def save(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf8')
save('cours_322.txt',r'''
Titre: Calculer avec les décimaux

<!-- optitab:1 -->
::: objectifs
- Calculer mentalement en agissant sur le bon rang.
- Poser des additions et des soustractions, avec des échanges si nécessaire.
- Multiplier ou diviser par 10 en expliquant les changements de rang.
- Multiplier un décimal par un entier inférieur à 10.
- Résoudre un problème, estimer et contrôler son résultat.
:::

## I. Calculer de tête avec les rangs

Ajouter trois unités à $6{,}23$ change les unités : $6{,}23+3=9{,}23$. Les deux dixièmes et les trois centièmes restent identiques.

[IMAGE_1]

::: methode Modifier la bonne unité de numération
Sans retenue, ajouter ou retirer la quantité demandée au bon rang : unités, dizaines, centaines, dixièmes ou centièmes.

$12{,}45+30=42{,}45$ : on ajoute trois dizaines.

$6{,}23+0{,}4=6{,}63$ : on ajoute quatre dixièmes.

$0{,}45+\frac{3}{100}=0{,}48$ : on ajoute trois centièmes.
:::

::: conseil Chercher un regroupement simple
$3{,}7+0{,}3=4$. Pour calculer $3{,}7+4{,}65+0{,}3$, réunir d'abord $3{,}7$ et $0{,}3$, puis ajouter $4{,}65$ : la somme vaut $8{,}65$.
:::

## II. Poser une addition ou une soustraction

::: methode Aligner les mêmes rangs
Placer les unités sous les unités, les dixièmes sous les dixièmes et les centièmes sous les centièmes : **les virgules sont alignées**. On peut ajouter un zéro final sans changer la valeur : $4{,}8=4{,}80$.
:::

Pour $4{,}8+3{,}65$, les centièmes donnent 5. Les dixièmes donnent $8+6=14$ : garder quatre dixièmes et échanger dix dixièmes contre une unité. Les unités donnent alors $4+3+1=8$.

[IMAGE_2]

::: propriete Les échanges
Dix centièmes forment un dixième ; dix dixièmes forment une unité. Les techniques des entiers s'appliquent rang par rang. La virgule du résultat reste alignée avec celles des nombres de départ.
:::

Pour calculer $12-4{,}76$, écrire $12{,}00$. Échanger une unité contre dix dixièmes, puis un dixième contre dix centièmes. Les douze unités deviennent onze unités, neuf dixièmes et dix centièmes. On peut alors retirer six centièmes, sept dixièmes et quatre unités.

[IMAGE_3]

::: methode Contrôler
Une différence se vérifie par une addition : $7{,}24+4{,}76=12$. Pour une somme, estimer d'abord : $4{,}8+3{,}65$ est proche de $5+4=9$, ce qui permet de repérer une erreur de rang importante.
:::

## III. Multiplier ou diviser par 10

::: propriete Chaque chiffre change de rang
Multiplier par 10 rend chaque valeur dix fois plus grande : un centième devient un dixième, un dixième devient une unité et une unité devient une dizaine.

$$4{,}26\times10=42{,}6$$
:::

[IMAGE_4]

Diviser par 10 fait l'inverse : une dizaine devient une unité, une unité devient un dixième et un dixième devient un centième.

$$63{,}4\div10=6{,}34$$

[IMAGE_5]

::: attention La virgule n'est pas un objet qu'on déplace sans réfléchir
Ce sont les chiffres qui changent de rang. Ajouter un zéro final à $2{,}4$ ne multiplie pas ce nombre par 10 : $2{,}40=2{,}4$, tandis que $2{,}4\times10=24$.
:::

## IV. Multiplier par un petit entier

Quatre morceaux de $6{,}24$ m mesurent en tout quatre fois cette longueur. On peut compter en centièmes de mètre : $624\times4=2496$ centièmes, soit $24{,}96$ m.

[IMAGE_6]

::: methode Poser et expliquer le produit
On peut calculer d'abord avec les dixièmes ou les centièmes, comme avec des entiers, puis revenir aux unités. Si le nombre de départ a deux chiffres après la virgule, on écrit d'abord le résultat en centièmes, avec deux chiffres après la virgule. Un zéro final peut ensuite disparaître.
:::

::: exemple Un résultat plus grand que cent
Pour sept objets fictifs à $46{,}55$ euros chacun, compter les centimes : $4\,655\times7=32\,585$. Le prix total est donc $325{,}85$ euros. L'estimation $7\times47=329$ euros confirme l'ordre de grandeur.
:::

Dans ce chapitre, le multiplicateur entier est inférieur à 10 ; on ne pose pas de multiplication de deux nombres à virgule.

## V. Compléter, choisir les opérations et vérifier

Pour rendre la monnaie sur 10 euros après un achat fictif de $8{,}65$ euros, avancer par paliers : de $8{,}65$ à $8{,}70$, puis à 9 et à 10.

[IMAGE_7]

Les ajouts valent $0{,}05$, $0{,}30$ et 1 euro. Leur total est $1{,}35$ euro ; on vérifie avec $8{,}65+1{,}35=10$.

::: methode Une démarche de problème
1. Repérer ce qu'on cherche et les données utiles.
2. Choisir les opérations : réunir, retirer, répéter une quantité ou chercher un complément.
3. Estimer, puis calculer avec les rangs bien alignés.
4. Écrire l'unité et vérifier le résultat dans la situation.
:::

::: retenir
Même rang sous même rang. Les échanges se font par dix. Pour multiplier par un entier, compter en dixièmes ou centièmes si cela aide. Une estimation repère les grosses erreurs ; une addition de contrôle ou une recomposition vérifie le résultat exact.
:::
''')
save('fiche_260.txt',r'''
Titre: Calculer avec les décimaux

<!-- optitab:1 -->
::: methode Calcul mental et opérations posées
Agir sur le rang demandé. Pour poser, aligner les virgules et compléter les rangs vides avec des zéros : $10=10{,}00$.

Dix centièmes font un dixième ; dix dixièmes font une unité. Pour une soustraction, effectuer les échanges nécessaires.
:::

[IMAGE_1]

::: methode Par 10 et par un petit entier
Multiplier par 10 : chaque chiffre prend une valeur dix fois plus grande. Diviser par 10 fait l'inverse.

$6{,}2\times10=62$ et $63{,}4\div10=6{,}34$.

Pour $6{,}24\times4$, calculer $624\times4=2496$ centièmes : résultat $24{,}96$.
:::

::: attention Vérifier
Ne pas aligner seulement les derniers chiffres. Estimer avant de calculer, puis contrôler une différence par une addition. Dans un problème, préciser l'unité et vérifier que le résultat répond à la question.
:::
''')
EX=[]
def ex(id,title,diff,statement,qs,answers,error):
 steps=[]
 for i,(t,m,ss,r) in enumerate(qs,1):
  steps+=['## Question '+str(i)+' : '+t,'','::: methode',m,':::','']
  for h,v in ss:steps+=['::: etape '+h,v,':::','']
  steps+=['::: resultat',r,':::','']
 EX.append(f'=== {title}\nId: {id}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n'+statement.strip()+'\n\nÉtapes:\n<!-- optitab:1 -->\n'+'\n'.join(steps)+'\n::: attention Erreur fréquente\n'+error+'\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{i}. {a}' for i,a in enumerate(answers,1)))

ex(4424,'Découverte - Calculer de tête au bon rang','easy',r'''
Calculer mentalement, sans poser. Le boulier représente $5{,}34$ avec ses unités U, dixièmes d et centièmes c.

[IMAGE_1]

1. Calculer $5{,}34+2$ et $7{,}89-4$. Expliquer quels rangs changent.
2. Calculer $14{,}25+30$ et $345{,}67-200$. Expliquer les dizaines et centaines ajoutées ou retirées.
3. Calculer $5{,}34+0{,}2$, puis $0{,}45-\frac{3}{100}$. Nommer les petites parts concernées.
''',[
('Ajouter ou retirer des unités',"Les dixièmes et centièmes ne changent pas dans ces deux calculs.",[("Deux calculs",r'$5{,}34+2=7{,}34$ ; $7{,}89-4=3{,}89$.'+'\n\n[IMAGE_2]')],r'$7{,}34$ et $3{,}89$.'),
('Agir sur les dizaines ou les centaines',"Trente vaut trois dizaines ; deux cents valent deux centaines.",[("Deux rangs",r'$14{,}25+30=44{,}25$. On ajoute trois dizaines. $345{,}67-200=145{,}67$. On retire deux centaines.')],r'$44{,}25$ et $145{,}67$.'),
('Agir sur les dixièmes ou centièmes',"Deux dixièmes s'ajoutent aux dixièmes ; trois centièmes se retirent aux centièmes.",[("Petites parts",r'$5{,}34+0{,}2=5{,}54$. Puis $\frac{3}{100}=0{,}03$, donc $0{,}45-0{,}03=0{,}42$.')],r'$5{,}54$ et $0{,}42$.')],
[r'$7{,}34$ ; $3{,}89$.',r'$44{,}25$ ; $145{,}67$.',r'$5{,}54$ ; $0{,}42$.'],"Le nombre à ajouter ou retirer indique le rang utile ; ajouter deux dixièmes ne revient pas à ajouter deux centièmes.")

ex(4422,'Découverte - Poser une addition avec des échanges','easy',r'''
On calcule $4{,}7+2{,}85$. Le modèle aide à aligner les rangs ; la ligne du résultat reste vide.

[IMAGE_1]

1. Écrire $4{,}7$ avec des centièmes et expliquer l'alignement des virgules.
2. Poser et effectuer l'addition, en expliquant la retenue.
3. Poser et calculer aussi $56{,}75+234+0{,}8$. Donner une estimation de chaque somme pour contrôler son ordre de grandeur.
''',[
('Compléter un rang sans changer la valeur',"Un zéro final permet d'afficher les centièmes absents.",[("Même valeur",r'$4{,}7=4{,}70$. Les unités sont sous les unités, les dixièmes sous les dixièmes et les centièmes sous les centièmes.')],r'On écrit $4{,}70$ et on aligne les virgules.'),
('Échanger dix dixièmes contre une unité',"Additionner de droite à gauche et garder la valeur des rangs.",[("Les colonnes",r'Centièmes : $0+5=5$. Dixièmes : $7+8=15$, soit cinq dixièmes et une unité de retenue. Unités : $4+2+1=7$.'+'\n\n[IMAGE_2]')],r'$4{,}7+2{,}85=7{,}55$.'),
('Aligner trois nombres de longueurs différentes',"Écrire les rangs absents avec des zéros avant d'ajouter.",[("Trois termes",r'On écrit $56{,}75$, $234{,}00$ et $0{,}80$. Centièmes : $5+0+0=5$. Dixièmes : $7+0+8=15$, on écrit cinq dixièmes et on retient une unité. Unités : $6+4+0+1=11$, on écrit une unité et on retient une dizaine. Dizaines : $5+3+1=9$. Centaines : 2. Résultat : $291{,}55$.'),("Estimations",r'La première somme est proche de $5+3=8$. La seconde est proche de $57+234+1=292$, ce qui est cohérent avec les résultats exacts.')],r'$56{,}75+234+0{,}8=291{,}55$.')],
[r'$4{,}70$ ; virgules alignées.',r'$7{,}55$.',r'$291{,}55$ ; estimations 8 et 292.'],"Aligner les derniers chiffres décalerait les rangs : un entier comme 234 doit garder son 4 au rang des unités.")

ex(4423,'Découverte - Soustraire en échangeant des petites parts','easy',r'''
Calculer $10-3{,}48$. Le modèle montre les rangs et laisse le résultat à trouver.

[IMAGE_1]

1. Écrire 10 avec des centièmes. Expliquer les échanges nécessaires pour retirer 8 centièmes et 4 dixièmes.
2. Effectuer la soustraction et contrôler par une addition.
3. Noé annonce que « huit moins deux virgule trente-cinq font six virgule trente-cinq ». Vérifier son résultat par une addition, puis corriger le calcul.
''',[
('Échanger une unité, puis un dixième',"Un zéro au rang des centièmes peut recevoir un échange du rang précédent.",[("Des unités aux centièmes",r'$10=10{,}00$. Une unité devient dix dixièmes : il reste neuf unités et dix dixièmes. Un de ces dixièmes devient dix centièmes : neuf unités, neuf dixièmes et dix centièmes.')],'On travaille avec neuf unités, neuf dixièmes et dix centièmes.'),
('Retirer de droite à gauche',"Soustraire des parts de même taille après les échanges.",[("Trois rangs",r'Centièmes : $10-8=2$. Dixièmes : $9-4=5$. Unités : $9-3=6$.'+'\n\n[IMAGE_2]'),("Contrôle",r'$6{,}52+3{,}48=10$.')],r'$10-3{,}48=6{,}52$.'),
('Vérifier la différence proposée',"Le résultat d'une soustraction, ajouté à ce qui a été retiré, doit reconstituer le départ.",[("Test de Noé",r'$6{,}35+2{,}35=8{,}70$ : on ne retrouve pas 8. La proposition est fausse.'),("Correction",r'En effectuant les échanges, $8{,}00-2{,}35=5{,}65$. Vérification : $5{,}65+2{,}35=8$.')],r'Noé se trompe ; $8-2{,}35=5{,}65$.')],
['Écrire 10,00 ; échanger une unité puis un dixième.',r'$6{,}52$ ; contrôle $6{,}52+3{,}48=10$.',r'$5{,}65$.'],"Ne pas soustraire séparément les parties entières et les chiffres après la virgule sans effectuer les échanges.")

ex(4425,'Entraînement - Multiplier et diviser par dix','medium',r'''
Pour chaque calcul, expliquer les changements de rang des chiffres. Le schéma prépare $0{,}85\times10$ ; les rangs d'arrivée restent à compléter.

[IMAGE_1]

1. Calculer $3{,}7\times10$ et $0{,}85\times10$.
2. Calculer $45{,}2\div10$ et $0{,}6\div10$. Contrôler chaque résultat par une multiplication par 10.
3. Lila propose $3{,}70$ pour $3{,}7\times10$. Expliquer son erreur et donner la bonne valeur.
''',[
('Donner dix fois plus de valeur à chaque chiffre',"Un dixième devient une unité et un centième devient un dixième.",[("Deux produits",r'Trois unités et sept dixièmes deviennent trois dizaines et sept unités : $3{,}7\times10=37$. Huit dixièmes et cinq centièmes deviennent huit unités et cinq dixièmes.'+'\n\n[IMAGE_2]')],r'$3{,}7\times10=37$ ; $0{,}85\times10=8{,}5$.'),
('Effectuer le changement inverse',"Chaque chiffre prend une valeur dix fois plus petite.",[("Deux quotients",r'Quatre dizaines deviennent quatre unités, cinq unités deviennent cinq dixièmes et deux dixièmes deviennent deux centièmes : $45{,}2\div10=4{,}52$. Six dixièmes deviennent six centièmes : $0{,}6\div10=0{,}06$.'),("Retour",r'$4{,}52\times10=45{,}2$ et $0{,}06\times10=0{,}6$.')],r'$4{,}52$ et $0{,}06$.'),
('Distinguer un zéro final d’un changement de rang',"Un zéro final laisse le même nombre de dixièmes.",[("Même valeur ou valeur dix fois plus grande",r'$3{,}70=3{,}7$ : le nombre n’a pas été multiplié. Sept dixièmes doivent devenir sept unités et les trois unités devenir trois dizaines.')],r'Le bon résultat est 37, pas $3{,}70$.')],
[r'37 ; $8{,}5$.',r'$4{,}52$ ; $0{,}06$.','37 ; ajouter un zéro final ne multiplie pas un décimal par 10.'],"Ne pas déplacer une virgule sans nommer les rangs. Les chiffres prennent une nouvelle valeur.")

ex(4428,'Entraînement - Multiplier par un petit entier','medium',r'''
On veut calculer $3{,}45\times6$. La multiplication est préparée sans résultat. On peut raisonner en centièmes avant de revenir aux unités.

[IMAGE_1]

1. Combien de centièmes contient $3{,}45$ ? Calculer six fois ce nombre de centièmes en détaillant la multiplication.
2. Écrire le résultat dans l'unité de départ. Estimer avec $3{,}5\times6$ et expliquer pourquoi $2{,}07$ ne convient pas.
3. Un parcours de $17{,}3$ km est effectué huit fois. Calculer la distance totale, en posant le produit si nécessaire, puis l'estimer avec $8\times17$.
''',[
('Compter des centièmes',"Trois unités et quarante-cinq centièmes font trois cent quarante-cinq centièmes.",[("Produit entier",r'$345\times6$ : $5\times6=30$, on écrit 0 et retient 3 ; $4\times6+3=27$, on écrit 7 et retient 2 ; $3\times6+2=20$. On obtient 2070 centièmes.')],'Le produit représente 2070 centièmes.'),
('Revenir aux unités',"Cent centièmes forment une unité entière.",[("Virgule et zéro final",r'2070 centièmes font $20{,}70$, soit $20{,}7$.'+'\n\n[IMAGE_2]'),("Estimation",r'$3{,}5\times6=21$, proche de $20{,}7$. Le résultat doit aussi dépasser $3{,}45$ puisqu’on en prend six fois : $2{,}07$ est impossible.')],r'$3{,}45\times6=20{,}70=20{,}7$.'),
('Répéter une longueur',"Compter en dixièmes de kilomètre.",[("Huit parcours",r'$173\times8$ : $3\times8=24$, on écrit 4 et retient 2 ; $7\times8+2=58$, on écrit 8 et retient 5 ; $1\times8+5=13$. Cela fait 1384 dixièmes, soit $138{,}4$ km.'),("Estimation",r'$8\times17=136$, proche de $138{,}4$.')],r'Distance totale : $138{,}4$ km.')],
['345 centièmes ; produit 2070 centièmes.',r'$20{,}70=20{,}7$ ; estimation 21.',r'$138{,}4$ km ; estimation 136.'],"Le calcul entier donne des centièmes ou des dixièmes : nommer cette unité avant de placer la virgule.")

ex(4427,'Entraînement - Chercher des compléments et regrouper','medium',r'''
Une bande entière représente une unité. La partie bleue représente $0{,}35$ unité ; la partie manquante reste à trouver.

[IMAGE_1]

1. Compléter $0{,}35+\square=1$, puis $7{,}2+\square=10$. Vérifier les deux réponses.
2. Calculer $2{,}6+4{,}85+0{,}4$ en choisissant un regroupement simple.
3. Calculer de même $1{,}75+3{,}6+0{,}25$, puis compléter $4{,}76+\square=5$.
''',[
('Compléter jusqu’à une quantité entière',"Chercher les centièmes ou dixièmes manquants.",[("Deux compléments",r'$100-35=65$ centièmes, donc le premier complément est $0{,}65$. Pour aller de $7{,}2$ à 10, il faut $2{,}8$.'+'\n\n[IMAGE_2]'),("Vérifier",r'$0{,}35+0{,}65=1$ et $7{,}2+2{,}8=10$.')],r'$0{,}65$ et $2{,}8$.'),
('Former une somme entière',"Changer l'ordre des termes sans en oublier.",[("Trois unités d’abord",r'$2{,}6+0{,}4=3$, puis $3+4{,}85=7{,}85$.')],r'$2{,}6+4{,}85+0{,}4=7{,}85$.'),
('Réutiliser le même raisonnement',"Un regroupement ou un complément évite une opération longue.",[("Deux calculs",r'$1{,}75+0{,}25=2$, puis $2+3{,}6=5{,}6$. Enfin, pour aller de $4{,}76$ à 5, il manque $0{,}24$, car $4{,}76+0{,}24=5$.')],r'$5{,}6$ ; complément $0{,}24$.')],
[r'$0{,}65$ ; $2{,}8$.',r'$7{,}85$.',r'$5{,}6$ ; $0{,}24$.'],"Regrouper des termes ne change pas leurs valeurs : on ne supprime pas une virgule pour faciliter un calcul.")

ex(4431,'Problème - Rendre la monnaie par étapes','hard',r'''
Dans une situation fictive, un achat coûte $7{,}45$ euros. On paie avec un billet de 10 euros. Le schéma représente des paliers de calcul ; les longueurs des flèches ne mesurent pas les montants.

[IMAGE_1]

1. Trouver les montants à ajouter pour passer de $7{,}45$ à $7{,}50$, puis de $7{,}50$ à 8, puis de 8 à 10 euros.
2. Calculer la monnaie rendue et vérifier avec une addition.
3. Le vendeur propose 3,55 euros. Est-ce correct ? Justifier en reconstituant la somme payée.
''',[
('Avancer par paliers simples',"Compléter d'abord les centimes, puis les euros.",[("Trois ajouts",r'De $7{,}45$ à $7{,}50$ : $0{,}05$ euro. De $7{,}50$ à 8 : $0{,}50$ euro. De 8 à 10 : 2 euros.'+'\n\n[IMAGE_2]')],r'Ajouts : $0{,}05$, $0{,}50$ et 2 euros.'),
('Réunir les ajouts',"La monnaie est le total de ce qui complète le prix jusqu'au billet.",[("Monnaie",r'$0{,}05+0{,}50+2=2{,}55$ euros.'),("Contrôle",r'$7{,}45+2{,}55=10$.')],r'Il faut rendre $2{,}55$ euros.'),
('Tester une proposition',"Ajouter la monnaie annoncée au prix de l'achat.",[("Onze au lieu de dix",r'$7{,}45+3{,}55=11$ euros. Le vendeur rendrait un euro de trop.')],r'Non : la monnaie correcte est $2{,}55$ euros.')],
[r'$0{,}05$ ; $0{,}50$ ; 2 euros.',r'$2{,}55$ euros.','Non : 7,45 + 3,55 fait 11 euros.'],"La monnaie complète le prix jusqu'à la somme payée : ne pas additionner le prix et le billet pour la trouver.")

ex(4435,'Problème - Couper puis compléter un ruban','hard',r'''
Un ruban mesure $2{,}75$ m. On coupe deux morceaux de $0{,}9$ m chacun. Le schéma montre le ruban entier ; la longueur restante n'est pas indiquée.

[IMAGE_1]

1. Quelle longueur a été coupée au total ?
2. Quelle longueur reste-t-il ? Vérifier en reconstituant le ruban initial.
3. Peut-on couper encore un morceau de $0{,}9$ m ? Si oui, quelle longueur restera-t-il ? Vérifier après les trois coupes.
''',[
('Répéter la longueur d’un morceau',"Deux morceaux identiques correspondent à une multiplication par 2.",[("Deux fois neuf dixièmes",r'$0{,}9\times2=1{,}8$ m. Cela fait dix-huit dixièmes de mètre.')],r'On a coupé $1{,}8$ m.'),
('Retirer la longueur utilisée',"Aligner les dixièmes et centièmes avant de soustraire.",[("Reste",r'$2{,}75-1{,}80=0{,}95$ m.'+'\n\n[IMAGE_2]'),("Contrôle",r'$1{,}8+0{,}95=2{,}75$ m.')],r'Il reste $0{,}95$ m.'),
('Comparer avant de couper à nouveau',"Le reste doit mesurer au moins autant que le nouveau morceau.",[("Une coupe possible",r'$0{,}95>0{,}9$ : la coupe est possible. Il restera $0{,}95-0{,}90=0{,}05$ m.'),("Total",r'Les trois morceaux mesurent $0{,}9\times3=2{,}7$ m. Avec le reste : $2{,}7+0{,}05=2{,}75$ m.')],r'Oui ; il restera $0{,}05$ m.')],
[r'$1{,}8$ m.',r'$0{,}95$ m.',r'Oui ; $0{,}05$ m.'],"Deux morceaux de 0,9 m ne mesurent pas 0,18 m : dix-huit dixièmes font 1,8 m.")

ex(4433,'Problème - Préparer trois sorties de course','hard',r'''
Un coureur parcourt $4{,}5$ km lundi. Mardi, il parcourt $1{,}8$ km de moins que lundi. Il veut totaliser 10 km sur trois jours.

[IMAGE_1]

1. Quelle distance parcourt-il mardi ? Expliquer l'opération choisie.
2. Quelle distance a-t-il parcourue sur les deux premiers jours ?
3. Quelle distance doit-il parcourir le troisième jour pour atteindre son objectif ? Vérifier le total des trois jours.
''',[
('Interpréter « de moins »',"La distance du mardi est plus petite que celle du lundi.",[("Retirer l’écart",r'$4{,}5-1{,}8=2{,}7$ km. Vérification de l’écart : $2{,}7+1{,}8=4{,}5$.')],r'Mardi : $2{,}7$ km.'),
('Réunir les distances effectuées',"Additionner lundi et mardi après avoir trouvé la donnée manquante.",[("Deux jours",r'$4{,}5+2{,}7=7{,}2$ km.'+'\n\n[IMAGE_2]')],r'Sur deux jours : $7{,}2$ km.'),
('Chercher le complément à l’objectif',"Retirer la distance déjà parcourue de l'objectif de dix kilomètres.",[("Troisième jour",r'$10-7{,}2=2{,}8$ km.'),("Vérification",r'$4{,}5+2{,}7+2{,}8=10$ km.')],r'Troisième jour : $2{,}8$ km.')],
[r'$2{,}7$ km.',r'$7{,}2$ km.',r'$2{,}8$ km.'],"Les 1,8 km sont l'écart entre les deux premiers jours, pas la distance courue mardi.")

ex(4436,'Synthèse - Vérifier les calculs d’un achat','hard',r'''
Dans une situation fictive, un cahier coûte $5{,}6$ euros et un stylo $2{,}14$ euros. Tom aligne les derniers chiffres et annonce $2{,}70$ euros pour les deux objets. Une autre élève achète trois carnets identiques à $2{,}45$ euros chacun et paie avec 10 euros.

[IMAGE_1]

1. Expliquer l'erreur de Tom, calculer le prix exact du cahier et du stylo, puis estimer la somme avec les euros entiers les plus proches.
2. Calculer le prix des trois carnets et la monnaie rendue sur 10 euros. Vérifier le paiement.
3. Avec 10 euros, pourrait-on acheter quatre carnets ? Calculer le prix et la monnaie pour justifier.
''',[
('Aligner les rangs et contrôler la taille du résultat',"Un total de deux prix positifs dépasse chacun des deux prix.",[("Correction",r'Il faut aligner les virgules : $5{,}60+2{,}14=7{,}74$ euros. Les centièmes donnent 4, les dixièmes donnent 7 et les unités donnent 7.'+'\n\n[IMAGE_2]'),("Estimation",r'$6+2=8$ euros est proche du résultat exact. $2{,}70$ euros est impossible : c’est déjà moins que le cahier seul.')],r'Prix exact : $7{,}74$ euros ; estimation : 8 euros.'),
('Multiplier puis chercher le complément',"Les trois carnets ont le même prix.",[("Prix et monnaie",r'$245\times3=735$ centimes, donc $2{,}45\times3=7{,}35$ euros. La monnaie vaut $10-7{,}35=2{,}65$ euros.'),("Contrôle",r'$7{,}35+2{,}65=10$.')],r'Trois carnets : $7{,}35$ euros ; monnaie : $2{,}65$ euros.'),
('Calculer avant de conclure',"Le prix total doit rester inférieur ou égal à la somme disponible.",[("Quatre carnets",r'$245\times4=980$ centimes, donc quatre carnets coûtent $9{,}80$ euros. Comme $9{,}80<10$, on peut payer. Il reste $10-9{,}80=0{,}20$ euro.')],r'Oui ; prix $9{,}80$ euros et monnaie $0{,}20$ euro.')],
[r'$7{,}74$ euros ; estimation 8 euros.',r'$7{,}35$ euros ; monnaie $2{,}65$ euros.',r'Oui ; $9{,}80$ euros et $0{,}20$ euro de monnaie.'],"Des nombres de longueurs différentes gardent les mêmes rangs. Pour un achat répété, multiplier le prix d'un objet avant de calculer la monnaie.")

save('exercices.txt','\n\n===\n\n'.join(EX)+'\n\n===')
save('exercices_retires.txt','''4426 # Produit en dixièmes et sens de la répétition intégrés à 4428 et 4435.
4429 # Regroupements intégrés à 4427.
4430 # Contrôle et correction de soustraction intégrés à 4423.
4432 # Dépense, total et monnaie intégrés à 4431 et à la synthèse 4436.
4434 # Achat de trois et quatre carnets intégré à 4436.''')
