from pathlib import Path
import re
D=Path(__file__).resolve().parent
def write(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('cours_388.txt',(D/'387_cours.txt').read_text(encoding='utf-8'))
write('fiche_326.txt',r'''Titre: Résumé : Découvrir les fractions

<!-- optitab:1 -->
::: objectifs
- Nommer une part d’un tout partagé en parts égales et vérifier le dessin.
:::

## I. Observer le tout
- Le tout est la bande entière, le disque entier ou tout le contenu initial.
- Les parts doivent représenter la même quantité de ce tout.
- Compter des morceaux ne suffit pas à prouver l’égalité des parts.

## II. Lire les deux nombres
- Le nombre du bas, dénominateur, compte toutes les parts égales du tout.
- Le nombre du haut, numérateur, compte les parts choisies.
- Une part sur cinq parts égales : $\frac{1}{5}$, un cinquième.

[IMAGE_1]

## III. Connaître les noms
- $\frac{1}{2}$ : un demi ; $\frac{1}{3}$ : un tiers ; $\frac{1}{4}$ : un quart.
- $\frac{1}{5}$ : un cinquième ; $\frac{1}{6}$ : un sixième.
- $\frac{1}{8}$ : un huitième ; $\frac{1}{10}$ : un dixième.

## IV. Construire et vérifier
- Pour une moitié de bande : superposer les extrémités et marquer le milieu.
- Pour des quarts : partager en deux, puis chaque moitié en deux parts égales.
- Choisir une part entière du partage, même si elle est située au milieu.
- Toutes les parts réunies donnent le tout : $\frac{4}{4}=1$.

## V. Les pièges à éviter

::: attention Les 5 erreurs classiques
1. Oublier le tout : toujours dire de quelle quantité la fraction est une partie.
2. Nommer des quarts en comptant seulement quatre morceaux : vérifier leurs quantités égales.
3. Inverser les nombres : le haut compte les parts choisies, le bas décrit le partage entier.
4. Compter les traits de séparation : compter les parts, coloriées ou non.
5. Changer de nom quand la couleur change de place : des parts égales du même tout représentent la même fraction.
:::''')
source=(D/'387_sauvegarde_avant_refonte_20261122/source_en_ligne/exercices.txt').read_text(encoding='utf-8')
old={i:(t,d,b) for t,i,d,b in re.findall(r'^=== ([^\n]+)\nId: (\d+)\nDifficulté: (\w+)\n(.*?)(?=^=== [^\n]|\Z)',source,re.M|re.S)}
def section(j,head,m,one,two,ans,err,image=False):
 if image:two+='\n\n[IMAGE_2]'
 return f'\n## Question {j} : {head}\n\n::: methode\n{m}\n:::\n\n::: etape Observer le tout\n{one}\n:::\n\n::: etape Expliquer et vérifier\n{two}\n:::\n\n::: resultat\n{ans}\n:::\n\n::: attention Erreur fréquente\n{err}\n:::\n'
NAMES={2:'demi',3:'tiers',4:'quart',5:'cinquième',6:'sixième',8:'huitième',10:'dixième'}
DENOMS=[5,2,3,5,10,6,4,4,8,4]
blocks=[]
for k,ident in enumerate([str(x) for x in range(5110,5119)]+['nouveau-1'],1):
 den=DENOMS[k-1];name=NAMES[den]
 if ident=='nouveau-1':
  title='Synthèse - Le disque de papier';diff='hard';context='Un disque de papier représente un tout. Quatre secteurs identiques le recouvrent exactement. Un secteur est colorié.'
  qs=['Quel est le tout dans cette situation ?','Pourquoi ce partage permet-il de parler de quarts ?','Écris et lis la fraction du disque qui est coloriée.','Combien de parts de cette taille reconstituent le disque entier ?','Si l’on colorie un autre secteur à la place du premier, la fraction change-t-elle ?']
  answers=['Le disque entier.','Le disque est partagé en quatre parts égales.',r'$\frac{1}{4}$ : un quart.','4 quarts.','Non : une part sur quatre parts égales reste un quart.']
 else:
  title,diff,body=old[ident];en=body.split('Énoncé:')[1].split('Étapes:')[0]
  context=re.split(r'^1\. ',en,flags=re.M)[0];context=re.sub(r'\[IMAGE_\d+\]|<!-- optitab:1 -->','',context).strip()
  qs=re.findall(r'^\d+\. (.*)',en,re.M);answers=re.findall(r'^\d+\. (.*)',body.split('Solution:')[1],re.M)
  if k in [7,8]:diff='medium'
  if k==9:title=title.replace('Problème','Synthèse',1)
  if k in [1,2,3,4,5,6,9]:qs[4]='Un camarade découpe le tout en morceaux inégaux. Peut-il nommer chaque morceau en comptant seulement les morceaux ?'
  if k==8:qs[3]='Combien de parts a-t-on versées quand chacun des quatre verres a reçu sa part ?'
 if k in [1,2,3,4,5,6,9]:
  if k==2:
   first1='La bande entière représente le tout. Je superpose ses deux extrémités et je marque le pli au milieu. En ouvrant la bande, les deux morceaux obtenus sont superposables : ils représentent la même quantité de papier.'
   first2=r'Je colorie une seule des deux parts et je laisse l’autre sans couleur. Le partage comporte deux parts égales, dont une choisie. J’écris donc $\frac{1}{2}$, qui se lit « un demi ». La part coloriée est une moitié de la bande initiale.'
  elif k in [4,5]:
   ds=[2,3,4,5] if k==4 else [6,8,10]
   first1='Dans chaque écriture proposée, le nombre du haut est un : une seule part du tout est choisie. Je lis ensuite le nombre du bas pour connaître le nombre de parts égales et choisir le nom de cette part.'
   first2=' '.join(rf'$\frac{{1}}{{{d}}}$ se lit « un {NAMES[d]} ».' for d in ds)+f' Pour la suite, je garde seulement le partage en {den} parts égales indiqué dans l’énoncé. Les autres lectures ne changent pas cette référence.'
  else:
   first1=f'Le tout est la bande entière, partagée en {den} rectangles identiques. '+('Une seule part est déjà coloriée : je distingue la part choisie des autres parts du même tout.' if k in [1,6] else 'Aucune part n’est coloriée au départ. Pour exécuter la consigne, je choisis un seul rectangle entier, puis je le colorie sans déborder sur les autres.')
   first2=rf'Il y a une part choisie sur {den} parts égales. J’écris un au-dessus de la barre et {den} au-dessous : $\frac{{1}}{{{den}}}$. Le nom de cette part est « un {name} ». Je vérifie que le coloriage porte sur une part entière du partage.'
  details=[
   ('Nommer ou construire une part','Relier le tout, son partage régulier et une part choisie.',first1,first2,'Nommer une fraction avec seulement la taille apparente de la zone coloriée peut tromper. Vérifier le nombre de parts égales et lire l’écriture proposée, ou construire le partage demandé avant de colorier.'),
   ('Lire le nombre du bas','Compter toutes les parts égales du tout, y compris celle qui est choisie.',f'Le tout étudié contient {den} parts égales. Je parcours le partage entier, d’un bord à l’autre, en comptant les surfaces des morceaux et non les traits de séparation. La part choisie appartient elle aussi au tout.',f'Le nombre {den}, placé en bas, indique ce partage. On l’appelle le dénominateur. Il reste {den} même quand une seule part est coloriée : le coloriage ne retire aucune part du tout et ne crée aucun nouveau morceau.','Compter seulement les parts non coloriées oublierait la part choisie. Le dénominateur décrit tout le partage ; il faut aussi compter cette part parmi les parts égales.'),
   ('Lire le nombre du haut','Compter les parts choisies dans le partage, sans compter leur position.',f'Une seule part entière est choisie dans le tout partagé en {den} parts égales. Je distingue le nombre de parts choisies, qui vaut un, du nombre de parts dans le tout, qui vaut {den}.',f'Le nombre du haut est donc un. On l’appelle le numérateur. Choisir la première part ou une autre part de même taille ne changerait pas ce nombre : il y aurait toujours une seule part choisie. Le dessin complété montre précisément cette part.','Mettre en haut le nombre total de parts confond le choix avec le partage. Le numérateur compte uniquement les parts choisies, même si toutes les parts restent visibles sur le dessin.'),
   ('Reconstituer le tout','Réunir toutes les parts du partage sans trou ni recouvrement.',f'Chaque part est un {name} du tout étudié. Pour retrouver la bande entière, je remets ensemble les {den} parts égales, y compris celles qui n’étaient pas coloriées. Aucune ne doit être oubliée ni comptée deux fois.',rf'Les {den} parts sur les {den} parts du tout donnent $\frac{{{den}}}{{{den}}}=1$. Le nombre un représente ici le tout entier. Une seule part ne recouvre pas le tout ; il faut toutes les parts de cette taille pour le retrouver.','Répondre avec le nombre de parts non coloriées laisse de côté la part choisie. Pour reconstituer le tout, réunir toutes les parts du partage, quelle que soit leur couleur.'),
   ('Vérifier l’égalité des parts','Exiger des parts de même quantité avant de leur donner le même nom.',f'Le nom « {name} » correspond à une part d’un partage en {den} parts égales. Dans le partage du camarade, les morceaux ont des tailles différentes. Leur nombre ne suffit donc pas à justifier ce nom pour chaque morceau.',f'Pour pouvoir nommer chaque part un {name}, il faudrait un partage régulier en {den} parts égales. On peut reprendre une nouvelle bande et construire ce partage. Une écriture de fraction ne remplace pas la vérification de l’égalité des parts.','Déduire le nom de chaque morceau seulement du nombre de morceaux oublie l’égalité des quantités. Compter et vérifier les tailles sont deux contrôles nécessaires pour justifier ce partage.')]
  imageq=3
 elif k==7:
  details=[
   ('Examiner les morceaux','Vérifier la taille des parts avant de parler de quarts.','Le tout est la bande initiale. Elle est découpée en quatre rectangles de même hauteur mais de largeurs différentes. Les quatre surfaces ne représentent donc pas la même quantité de papier.','Le nombre de morceaux est bien quatre, mais il manque la condition des parts égales. On ne peut pas attribuer le nom de quart à chaque morceau de ce partage. Il faut d’abord reconstruire un partage régulier du même tout.','Affirmer que quatre morceaux sont forcément quatre quarts oublie leur quantité. Des rectangles de même hauteur mais de largeurs différentes n’ont pas la même aire.'),
   ('Dire ce qui doit changer','Garder quatre parts et corriger leur égalité.','Le nombre attendu pour des quarts est déjà quatre. Le défaut se trouve dans les tailles différentes des morceaux, pas dans le nombre de morceaux. Il ne suffit donc pas d’ajouter une étiquette « quart » au dessin.','On doit obtenir quatre parts de même aire qui recouvrent toute une nouvelle bande. Pour une bande de hauteur constante, quatre largeurs égales conviennent. Les quatre parts pourront alors être nommées des quarts du tout.','Modifier seulement le nom des morceaux ne change pas leur quantité. La correction doit porter sur la construction du partage pour rendre les quatre parts égales.'),
   ('Construire les quatre parts','Partager une bande en deux moitiés, puis chaque moitié en deux.','Je prends une nouvelle bande et je la plie en superposant ses extrémités. J’obtiens deux moitiés de même taille. Je partage ensuite chacune des deux moitiés en deux morceaux de même taille, avec le même pliage régulier.',r'Le partage forme $2\times2=4$ rectangles identiques. Ils recouvrent la bande initiale sans trou ni recouvrement. La nouvelle construction corrige l’inégalité du premier dessin et permet de parler de quatre quarts.','Placer trois séparations au hasard peut conserver quatre morceaux inégaux. Utiliser les pliages ou un quadrillage pour justifier les largeurs égales et vérifier toute la bande.'),
   ('Écrire une part','Compter une part choisie parmi les quatre parts égales.','Dans la nouvelle construction, le tout est partagé en quatre parts égales. Le nombre du bas est donc quatre. Je choisis une seule part entière ; le nombre du haut est un.',r'J’écris $\frac{1}{4}$. La fraction se lit « un quart » et concerne la nouvelle bande entière. La part choisie peut être n’importe lequel des quatre rectangles identiques ; sa place ne change pas la fraction.','Inverser un et quatre ne décrit plus une seule part d’un partage en quatre. Relire « une part sur quatre parts égales » pour vérifier les deux positions.'),
   ('Retrouver la bande entière','Réunir tous les quarts construits.','Les quatre parts de même taille proviennent toutes de la nouvelle bande. Je les remets côte à côte sans les superposer. Elles doivent recouvrir toute la bande, sans morceau supplémentaire.',r'Il faut quatre quarts. On écrit $\frac{4}{4}=1$ : toutes les parts sur les quatre parts égales donnent le tout. Cette vérification concerne la construction corrigée et ne rend pas égal le partage initial.','Réunir seulement trois quarts laisse une partie de la bande découverte. Pour retrouver tout le papier, compter toutes les parts du partage corrigé.')]
  imageq=3
 elif k==8:
  details=[
   ('Nommer la quantité reçue','Prendre le contenu initial comme tout et compter les parts égales.','Le tout est la quantité de liquide présente au départ dans la bouteille. Tout ce liquide est distribué entre quatre verres identiques, avec autant de liquide dans chaque verre. Il y a donc quatre parts égales de ce tout.',r'Chaque verre reçoit une de ces quatre parts. La fraction est $\frac{1}{4}$ : un quart du contenu initial. Ce n’est pas un quart de la capacité d’un verre ; la référence reste tout le liquide de la bouteille avant le partage.','Prendre un verre comme nouveau tout change la question. La fraction demandée décrit une part du contenu initial, pas le remplissage par rapport à la capacité du verre.'),
   ('Identifier le tout','Revenir à la quantité présente avant le versement.','La bouteille sert à conserver le liquide au départ. Les verres servent à recevoir les parts. Le tout recherché n’est donc ni le plastique de la bouteille ni un seul de ces récipients.','Le tout est exactement le contenu initial de la bouteille. Après le versement, les quatre quantités de liquide réunies doivent retrouver ce contenu. Cette référence reste la même pendant les quatre premières questions.','Confondre le récipient avec son contenu empêche de dire quelle quantité est partagée. Nommer le liquide initial plutôt que la bouteille vide ou la taille d’un verre.'),
   ('Justifier les quantités égales','Rappeler que quatre quarts sont quatre parts égales du même tout.','Un quart est une part d’un partage en quatre parts égales. S’il y avait davantage de liquide dans un verre que dans un autre, les parts ne représenteraient plus la même quantité du contenu initial.','Verser autant dans chaque verre permet de donner à chacune des quatre parts le nom de quart. Les verres identiques du schéma donnent des quantités égales pour une même hauteur de liquide ; on doit aussi distribuer tout le contenu.','Croire que quatre verres suffisent à garantir quatre quarts oublie les quantités versées. Quatre récipients recevant des quantités différentes ne forment pas ce partage équitable.'),
   ('Compter les parts versées','Compter les verres ayant reçu une part du contenu initial.','Chacun des quatre verres reçoit un quart. Après le versement de tout le liquide, quatre parts de ce même tout ont donc été distribuées. Les verres n’ont pas besoin d’être pleins jusqu’au bord pour avoir reçu leur part.',r'Les quatre parts représentent quatre quarts du contenu initial : $\frac{4}{4}=1$. En les réunissant, on retrouve tout le liquide de départ. Ce contrôle n’ajoute pas les places encore libres dans les verres à la quantité réellement versée.','Compter la capacité des verres au lieu du liquide versé change la quantité étudiée. Une part est la quantité reçue ; elle peut laisser de la place vide dans le verre.'),
   ('Changer le nombre de parts','Recompter les verres qui se partagent réellement tout le liquide.','Dans cette nouvelle situation, trois verres reçoivent la même quantité et tout le liquide est distribué entre eux. Le quatrième verre reste vide : il ne représente pas une quatrième part égale de liquide.',r'Le contenu initial est partagé en trois parts égales. Chaque verre utilisé reçoit donc $\frac{1}{3}$, un tiers. Le verre vide ne reçoit rien ; le compter parmi les parts égales donnerait une description incorrecte du partage.','Garder le nom de quart parce que quatre verres sont posés sur la table oublie le partage réel. Compter les parts de liquide égales effectivement formées, et non tous les récipients visibles.')]
  imageq=1
 else:
  details=[
   ('Identifier la référence','Nommer la figure entière avant de regarder la couleur.','Le disque de papier entier est présent avant le partage et le coloriage. Le secteur colorié n’est qu’une partie de cette surface ; il ne remplace pas la figure entière comme référence.','Le tout est le disque entier, y compris les secteurs non coloriés. Toutes les questions utilisent ce même disque comme référence. En gardant le contour complet, on peut comparer le choix avec le partage du tout.','Prendre seulement la partie coloriée comme tout change le sens de la fraction. Le tout doit rester la figure initiale, même si une seule de ses parties est mise en couleur.'),
   ('Vérifier le partage','Contrôler le nombre de parts et leur égalité.','Le disque comporte quatre secteurs identiques. Ils ont le même centre, le même rayon et la même ouverture ; ils représentent donc la même quantité de papier. Ils recouvrent tout le disque sans trou ni recouvrement.','Quatre parts égales d’un même tout permettent de parler de quarts. Le nombre quatre et l’égalité des quantités sont tous les deux nécessaires. On ne s’appuie pas seulement sur le nombre de traits visibles dans la figure.','Dire « quatre traits donc quatre quarts » confond les séparations et les parts. Vérifier les surfaces des secteurs et leur recouvrement de la figure entière.'),
   ('Écrire et lire la fraction','Compter toutes les parts égales puis la seule part choisie.','Le partage du disque donne quatre parts égales, donc quatre en bas de la fraction. Un seul secteur est colorié, donc un en haut. Les secteurs non coloriés font aussi partie du partage.',r'J’écris $\frac{1}{4}$ et je lis « un quart ». Le dessin complété relie cette écriture à la surface du secteur choisi. Si je tourne la feuille, la taille des secteurs et la quantité coloriée ne changent pas.','Compter seulement les trois secteurs non coloriés donnerait le mauvais nombre du bas. Inclure aussi le secteur colorié parmi les quatre parts du tout.'),
   ('Reconstituer la surface','Réunir toutes les parts égales du disque.','Un secteur seul est un quart ; il reste une partie du disque non couverte. Pour recouvrir le disque entier, on réunit les quatre secteurs identiques sans en superposer un à un autre.',r'Il faut quatre quarts, car $\frac{4}{4}=1$. Le nombre un désigne le disque entier. Le contrôle conserve la même taille de secteur : on ne l’agrandit pas pour couvrir artificiellement toute la surface.','Réunir seulement les secteurs sans couleur oublie la partie déjà choisie. La reconstitution du tout utilise les quatre parts, quelle que soit leur couleur.'),
   ('Changer la position du choix','Garder le même tout et une seule part de même taille.','On efface le premier coloriage et on colorie un autre secteur entier à sa place. Le partage reste formé des mêmes quatre secteurs identiques. Le nombre de parts choisies reste un.',r'La fraction reste $\frac{1}{4}$, un quart du disque. Seule la position du choix change ; sa quantité ne change pas. Colorier un second secteur en conservant le premier serait une autre situation, car il y aurait alors deux parts choisies.','Confondre remplacer le secteur colorié avec ajouter un second secteur colorié change le nombre de parts choisies. Ici on remplace le coloriage : une seule part reste choisie.')]
  imageq=3
 t=f'=== {title}\nId: {ident}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{context}\n\n[IMAGE_1]\n\n'+'\n\n'.join(f'{j}. {q}' for j,q in enumerate(qs,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for j,(detail,ans) in enumerate(zip(details,answers),1):t+=section(j,*detail[:4],ans,detail[4],image=j==imageq)
 t+='\n::: retenir\n- Nommer le tout et vérifier les parts égales avant de lire la fraction.\n- Le nombre du bas décrit tout le partage ; le nombre du haut compte les parts choisies.\n- Toutes les parts réunies reconstituent exactement le tout.\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{j}. {ans}' for j,ans in enumerate(answers,1))
 blocks.append(t)
write('exercices.txt','\n\n===\n\n'.join(blocks))
print('387 :',len((D/'cours_388.txt').read_text(encoding='utf-8')),'caractères de cours, dix exercices.')
