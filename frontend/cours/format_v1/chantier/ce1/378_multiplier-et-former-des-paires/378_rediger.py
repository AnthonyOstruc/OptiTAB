from pathlib import Path
import json,re,shutil
D=Path(__file__).resolve().parent
B=D/'378_sauvegarde_avant_refonte_20261122';B.mkdir(exist_ok=True)
if not (B/'source_en_ligne').exists():shutil.copytree(D/'source_en_ligne',B/'source_en_ligne')
for n in ['cours_379.txt','fiche_317.txt','exercices.txt','etat.json']:
 if (D/n).exists() and not (B/n).exists():shutil.copy2(D/n,B/n)
def write(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('cours_379.txt',(D/'378_cours.txt').read_text(encoding='utf-8'))
write('fiche_317.txt',r'''Titre: Résumé : Multiplier et former des paires

<!-- optitab:1 -->
::: objectifs
- Compter des groupes égaux et reconnaître les nombres pairs.
:::

## I. Des groupes égaux au produit
- Distinguer le nombre de groupes et le nombre d’objets dans chacun.
- Trois groupes de quatre donnent $4+4+4=12$.
- On écrit $3\times4=12$ : trois fois quatre font douze.
- Un groupe supplémentaire ajoute quatre objets, et non un seul.

[IMAGE_1]

## II. Lignes et colonnes
- Quatre lignes de six points : $4\times6=24$.
- Six colonnes de quatre points : $6\times4=24$.
- Changer l’ordre des facteurs conserve le total ; les groupes décrits changent.
- Les deux lectures comptent les mêmes objets, sans ajout ni retrait.

## III. Zéro et un
- Un groupe de huit : $1\times8=8$.
- Huit groupes d’un objet : $8\times1=8$.
- Aucun groupe de six : $0\times6=0$.
- Cinq boîtes vides : $5\times0=0$ objet à l’intérieur.

## IV. Former des paires
- Une paire contient deux objets.
- Pair : aucun objet isolé après les paires ; unités 0, 2, 4, 6 ou 8.
- Impair : un objet isolé ; unités 1, 3, 5, 7 ou 9.
- $8\times2=16$ ; avec un cube de plus, 17 est impair.
- Ajouter deux conserve le caractère pair ou impair ; ajouter un le change.
- Pour passer au nombre pair suivant, ajouter deux ; au précédent, retirer deux. Zéro est pair.

## V. Les pièges à éviter

::: attention Les 5 erreurs classiques
1. Additionner les facteurs : pour trois groupes de quatre, répéter quatre trois fois.
2. Compter les signes plus à la place des termes : quatre termes sont séparés par trois signes plus.
3. Ajouter un objet quand on ajoute un groupe : le groupe apporte tous ses objets.
4. Confondre boîtes et contenu : plusieurs boîtes vides contiennent zéro objet.
5. Lire le premier chiffre pour décider si un nombre est pair : regarder le chiffre des unités et penser aux paires.
:::''')
source=(B/'source_en_ligne/exercices.txt').read_text(encoding='utf-8')
OLD={ident:(title,diff,body) for title,ident,diff,body in re.findall(r'^=== ([^\n]+)\nId: (\d+)\nDifficulté: (\w+)\n(.*?)(?=^=== [^\n]|\Z)',source,re.M|re.S)}
def original(ident):
 title,diff,body=OLD[str(ident)]
 en=body.split('Énoncé:')[1].split('Étapes:')[0]
 qs=[m[1].strip() for m in re.finditer(r'^\d\. (.*?)(?=^\d\. |\Z)',en,re.M|re.S)]
 # Retirer l'ancienne image, qui précède les questions, n'altère aucune question.
 ans=[m[1].strip() for m in re.finditer(r'^\d\. (.*)',body.split('Solution:')[1],re.M)]
 return title,diff,qs,ans
def section(j,title,method,one,two,answer,error):
 return f'\n## Question {j} : {title}\n\n::: methode\n{method}\n:::\n\n::: etape Comprendre les données\n{one}\n:::\n\n::: etape Compter et vérifier\n{two}\n:::\n\n::: resultat\n{answer}\n:::\n\n::: attention Erreur fréquente\n{error}\n:::\n'
def addition(a,b):return '+'.join([str(b)]*a) if a else '0'
blocks=[]
def exercise(ident,title,diff,qs,answers,details,retain):
 t=f'=== {title}\nId: {ident}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\nObserve les données du schéma. Explique comment tu comptes les groupes ou comment tu formes des paires.\n\n[IMAGE_1]\n\n'
 t+='\n\n'.join(f'{j}. {q}' for j,q in enumerate(qs,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for j,(data,ans) in enumerate(zip(details,answers),1):
  head,method,one,two,error=data
  if j==1:two+='\n\n[IMAGE_2]'
  t+=section(j,head,method,one,two,ans,error)
 t+=f'\n::: retenir\n{retain}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{j}. {a}' for j,a in enumerate(answers,1))
 blocks.append(t)

for ident,a,b in [(5029,4,6),(5030,4,7),(5031,5,3),(5034,1,8),(5035,6,4),(5037,3,8)]:
 title,diff,qs,answers=original(ident);total=a*b
 if ident==5037:title=title.replace('Problème','Synthèse',1)
 if ident==5035:diff='medium'
 first=f'Le schéma montre {a} groupes de {b} points. Je distingue {a}, qui compte les groupes, et {b}, qui compte les points d’un groupe. Tous les groupes ont le même effectif ; chaque point appartient à un seul groupe.'
 count=f'Je répète {b} exactement {a} fois : ${addition(a,b)}={total}$. Le produit correspondant est ${a}\\times{b}={total}$. Le résultat compte tous les objets, tandis que les facteurs décrivent leur organisation.'
 if ident==5029:count+=f' En regardant les colonnes du même rectangle, je compte {b} groupes de {a} : ${b}\\times{a}={total}$. Aucun point n’a été ajouté ni retiré.'
 if ident==5030:first='L’addition contient quatre termes égaux à sept. Les trois signes plus séparent ces quatre termes : ce ne sont pas eux que je compte pour trouver le nombre de groupes. Chaque terme représente un paquet de sept objets.'
 if ident==5031:first='Je dessine cinq contours séparés et je place trois points dans chacun. Je vérifie chaque contour : il doit toujours contenir trois points. Il y a cinq groupes, et aucun point ne se trouve dans deux groupes différents.'
 if ident==5035:first='Chaque table offre quatre places et il y a six tables. Je cherche le nombre total de places, et non le nombre de tables. Les tables forment six groupes de quatre places ; le schéma représente chaque place par un point.'
 if ident==5037:
  first='Aya compare trois groupes de huit et huit groupes de trois. Les groupes n’ont pas la même taille et ne sont pas aussi nombreux. Cela ne permet pourtant pas de conclure que les deux collections contiennent des quantités différentes.'
  count='Le rectangle contient trois lignes de huit points, soit $3\\times8=24$. Les mêmes points forment huit colonnes de trois, soit $8\\times3=24$. L’organisation change mais on compte exactement la même collection : les deux produits ont la même valeur.'
 if ident==5034:
  first='Je distingue trois situations : une boîte de huit objets, aucune boîte de six objets et cinq boîtes contenant chacune zéro objet. Le résultat doit compter les objets à l’intérieur, et non les boîtes. Le schéma montre le premier cas.'
  count='Une seule boîte de huit contient huit objets : $1\\times8=8$. Sans boîte choisie, aucun objet n’est réuni : $0\\times6=0$. Cinq boîtes vides ne contiennent aucun objet non plus : $5\\times0=0$. Zéro et un ont donc des effets différents dans un produit.'
 details=[
 ('Lire les groupes','Distinguer le nombre de groupes de leur taille, puis compter tous les objets.',first,count,'Additionner les deux facteurs confond le nombre de groupes avec leur contenu. Pour obtenir le total, il faut prendre toute la quantité de chaque groupe ; compter seulement les groupes ne compte pas tous les objets.'),
 ('Changer l’ordre des facteurs','Lire les mêmes objets dans une autre organisation sans en ajouter ni en retirer.',f'Le calcul initial décrit {a} groupes de {b}. Dans le nouveau produit, il y a {b} groupes de {a}. Le nombre de groupes et leur taille sont échangés ; je ne modifie pas les objets de la collection.',f'Je calcule ${b}\\times{a}={total}$. Je peux contrôler avec l’addition ${addition(b,a)}={total}$. Les groupes sont décrits autrement, mais le total reste {total}. Cela correspond à la lecture par lignes ou par colonnes d’un rectangle.','Croire que deux organisations différentes imposent deux totaux différents. Le rectangle se lit dans deux sens : chaque objet est compté une seule fois dans les deux lectures, donc le produit est conservé.'),
 ('Ajouter un groupe','Ajouter la taille d’un groupe au total déjà connu.',f'Le nombre de groupes passe de {a} à {a+1}, mais chaque groupe garde {b} objets. Le groupe ajouté contient donc {b} objets. Je peux utiliser le total initial {total} au lieu de recommencer le comptage de toute la collection.',f'Je réunis le total initial et le nouveau groupe : ${total}+{b}={total+b}$. Je vérifie avec le nouveau produit : ${a+1}\\times{b}={total+b}$. L’augmentation du nombre d’objets est {b}, même si le nombre de groupes n’a augmenté que de un.','Ajouter un seul objet parce que l’on ajoute un groupe. Un groupe contient plusieurs objets : il faut ajouter toute sa quantité. Le nombre de groupes et le nombre d’objets ne varient pas de la même façon.'),
 ('Trouver le facteur manquant','Reconstituer le total par groupes de taille connue, puis vérifier le produit.',f'Le total demandé est {total} et chaque groupe contient {b} objets. Le trou représente le nombre de groupes, pas la taille d’un groupe ni le nombre total d’objets. Je compte les groupes nécessaires pour atteindre exactement {total}.',f'Je retrouve {a} groupes, car ${a}\\times{b}={total}$. Le produit utilise bien la taille {b} imposée et redonne le total {total}. Le facteur à écrire dans le trou est donc {a} ; la vérification porte sur l’opération entière.','Écrire le total dans le trou confond le nombre de groupes avec le nombre d’objets. Une fois le trou rempli, recalculer le produit : il doit redonner le total demandé avec la taille de groupe déjà fixée.'),
 ('Retirer un groupe','Retirer toute la quantité d’un groupe au total initial.',f'On conserve {b} objets dans chaque groupe, mais on prend {a-1} groupes au lieu de {a}. Le groupe retiré emporte {b} objets. Le nouveau total doit donc être plus petit que {total} de exactement {b}.',f'Je retire ce groupe : ${total}-{b}={total-b}$. Je contrôle par multiplication : ${a-1}\\times{b}={total-b}$. '+('Il n’y a plus aucun groupe, donc aucun objet.' if a==1 else f'Le résultat compte les objets des {a-1} groupes restants, sans changer leur taille.'),'Retirer un seul objet à la place d’un groupe laisse trop d’objets. La taille du groupe est indiquée par le second facteur ; c’est cette quantité entière que l’on doit enlever au total de départ.')]
 exercise(ident,title,diff,qs,answers,details,'- Distinguer nombre de groupes, taille d’un groupe et total.\n- Échanger les facteurs conserve le produit.\n- Ajouter ou retirer un groupe change le total de toute la taille de ce groupe.')

# Trois exercices où les questions portent sur les paires, pas sur un même produit répété.
title,diff,qs,answers=original(5032)
details=[
 ('Classer les quatre nombres','Regarder le chiffre des unités et le relier à la possibilité de former des paires.','Les dizaines entières se rangent toutes en paires. Il suffit donc d’examiner les unités restantes. Je lis les derniers chiffres : quatre pour 124, cinq pour 305, huit pour 678 et un pour 911.','Quatre et huit se rangent deux par deux sans objet isolé. Cinq et un laissent chacun un objet sans partenaire. Je classe donc 124 et 678 parmi les pairs, 305 et 911 parmi les impairs.','Décider à partir du premier chiffre : ce sont les unités qui peuvent laisser un objet isolé après les paires des dizaines et des centaines.'),
 ('Compter les paires de 124 objets','Décomposer en centaines, dizaines et unités, puis compter les paires de chaque partie.','Cent objets forment cinquante paires, vingt objets dix paires et quatre objets deux paires. Chaque partie est entière et aucune ne laisse d’objet isolé. Je dois réunir les nombres de paires, sans compter une paire pour un seul objet.','J’additionne $50+10+2=62$. Je vérifie en comptant les deux objets de chaque paire : $62\\times2=124$. Les 124 objets sont donc tous utilisés, sans objet restant.','Répondre 124 paires confond objets et paires : chaque paire utilise deux objets. Le produit du nombre de paires par deux doit redonner le nombre d’objets.'),
 ('Compter avec un objet isolé','Prendre le nombre pair juste avant 305 puis ranger cette partie en paires.','Le nombre juste avant 305 est 304. Trois cents objets forment cent cinquante paires ; les quatre autres en forment deux. Le dernier objet, qui permet de passer de 304 à 305, reste sans partenaire.','Je réunis $150+2=152$ paires. Je contrôle $152\\times2=304$, puis $304+1=305$. Il y a donc 152 paires complètes et un objet isolé.','Former une paire avec l’objet isolé seul ne respecte pas la définition : une paire doit contenir deux objets distincts. Il faut annoncer séparément les paires complètes et l’objet restant.'),
 ('Ajouter un objet à 678','Calculer le nouveau total et examiner la dernière paire.','Les 678 objets formaient des paires sans reste, car le chiffre des unités est huit. L’objet ajouté ne possède aucun partenaire supplémentaire : toutes les paires déjà formées utilisent les objets initiaux.','Le nouveau nombre est $678+1=679$. Son chiffre des unités est neuf, donc il est impair. On peut conserver les paires initiales et laisser le nouvel objet isolé.','Croire qu’ajouter un objet conserve toujours le caractère pair. Ajouter un seul objet à une collection paire introduit précisément un objet sans partenaire.'),
 ('Ajouter un objet à 911','Compléter la dernière paire puis vérifier le nombre de paires.','Avec 911 objets, un objet reste seul. Le nouvel objet peut lui servir de partenaire : il ne dérange pas les paires déjà complètes. Le total augmente de un, et tous les objets peuvent alors être associés.','Je calcule $911+1=912$. Huit cents objets font quatre cents paires, cent objets cinquante paires et douze objets six paires : $400+50+6=456$. Le contrôle $456\\times2=912$ confirme le résultat.','Dire que le nombre reste impair parce qu’il reste supérieur à neuf cents. La taille du nombre ne décide pas : c’est l’absence d’objet isolé, ou le chiffre des unités, qui compte.')]
exercise(5032,title,diff,qs,answers,details,'- Une paire contient deux objets.\n- Regarder les unités pour décider si un nombre est pair.\n- Vérifier : deux fois le nombre de paires, plus l’éventuel objet isolé, redonne le total.')

title,diff,qs,answers=original(5033)
details=[
 ('Écrire les pairs entre deux bornes','Commencer à la première borne paire et ajouter deux sans dépasser la dernière.','La borne de départ est 768 et la borne finale 778. Les deux sont paires et incluses dans la liste. Chaque ajout de deux correspond à une paire entière : on reste parmi les nombres pairs, y compris lors du passage de 768 à 770.','Je calcule successivement $768+2=770$, $770+2=772$, $772+2=774$, $774+2=776$ et $776+2=778$. Je m’arrête à 778 car le prochain pair dépasserait la borne finale.','Oublier une borne alors qu’elles sont incluses. Il faut garder le premier et le dernier nombres demandés avant de compter les éléments de la liste.'),
 ('Trouver le pair suivant','Ajouter une paire entière au dernier nombre pair.','Le nombre 778 est pair. Le nombre immédiatement suivant, 779, laisse un objet isolé. Pour atteindre le nombre pair suivant, je dois ajouter deux à 778 et non un.','Je calcule $778+2=780$. Le chiffre des unités de 780 est zéro, ce qui confirme qu’il est pair. Il vient après 778 mais n’appartient plus à la liste initiale, limitée à 778.','Répondre 779 donne le nombre entier suivant, mais pas le nombre pair suivant. Un pas entre deux pairs consécutifs vaut deux.'),
 ('Trouver le pair précédent','Retirer deux pour revenir au pair juste avant la première borne.','Le départ 768 est pair. Retirer un donnerait 767, qui est impair. Je retire donc une paire entière pour trouver le nombre pair précédent, sans m’arrêter au premier entier rencontré.','Je calcule $768-2=766$. Le chiffre des unités est six : le résultat est bien pair. Il est plus petit que 768 et se trouve donc en dehors de la liste initialement demandée.','Retirer dix au lieu de deux saute plusieurs nombres pairs. Pour obtenir le précédent immédiat dans la suite des pairs, on enlève une seule paire.'),
 ('Expliquer l’absence de 773','Tester le nombre sur les paires, puis vérifier le chiffre des unités.','Le nombre 773 se situe bien entre les deux bornes, mais la liste ne contient que les nombres pairs. Être compris entre 768 et 778 est une condition nécessaire ; il faut aussi pouvoir former des paires sans reste.','Les 772 premiers objets forment 386 paires : $386\\times2=772$. Un objet supplémentaire donne $772+1=773$. Il reste donc un objet isolé ; le dernier chiffre trois confirme que 773 est impair.','Inclure tous les entiers de l’intervalle oublie la consigne « pairs ». La place d’un nombre entre les bornes ne suffit pas à le rendre pair.'),
 ('Compter les nombres de la liste','Compter les éléments écrits en gardant les deux bornes.','Je repère chacun des nombres : 768 est le premier, 770 le deuxième, 772 le troisième, 774 le quatrième, 776 le cinquième et 778 le sixième. Les nombres sont les éléments de la liste ; les passages entre eux sont les intervalles.','Il y a cinq ajouts de deux entre le départ et l’arrivée, mais il faut aussi compter le nombre de départ. Cela donne $5+1=6$ nombres. Ce contrôle explique pourquoi cinq passages ne signifient pas cinq éléments.','Compter seulement les pas oublie le premier nombre, qui existe avant le premier ajout de deux. Toujours distinguer le nombre d’intervalles et le nombre de nombres.')]
exercise(5033,title,diff,qs,answers,details,'- Entre deux pairs consécutifs, on ajoute ou retire deux.\n- Garder les bornes incluses.\n- Compter les nombres écrits, pas seulement les passages.')

title,diff,qs,answers=original(5036);diff='medium'
details=[
 ('Associer les dix-sept cubes','Former le maximum de groupes de deux sans utiliser deux fois un cube.','Je choisis deux cubes, puis encore deux, et je poursuis jusqu’à ce qu’il reste moins de deux cubes. Une paire doit contenir deux cubes distincts. Le schéma de départ donne les dix-sept cubes sans imposer leurs associations.','Huit paires utilisent $8\\times2=16$ cubes. Comme $17-16=1$, il reste un cube isolé. Le contrôle $16+1=17$ retrouve tous les cubes, sans oubli ni double comptage.','Compter le cube isolé comme une neuvième paire donne une paire incomplète. On doit annoncer huit groupes complets et le cube qui n’a pas de partenaire.'),
 ('Ajouter un cube','Donner un partenaire au cube isolé de la collection initiale.','Les dix-sept cubes comprenaient huit paires et un cube seul. Le nouveau cube complète ce dernier groupe : il forme une paire supplémentaire. Les huit anciennes paires restent complètes et ne sont pas comptées deux fois.','Le total devient $17+1=18$. On a neuf paires, et $9\\times2=18$ vérifie qu’elles utilisent tous les cubes. Aucun cube ne reste isolé : dix-huit est pair.','Ajouter une paire entière alors qu’un seul cube arrive. Ce cube complète une paire commencée ; le total augmente de un, tandis que le nombre de paires complètes augmente aussi de un.'),
 ('Retirer un cube','Revenir au départ de dix-sept cubes puis retirer le cube isolé.','Chaque question repart ici de la collection initiale de dix-sept cubes. Je ne repars pas des dix-huit cubes de la question précédente. Retirer le cube isolé permet de garder intactes les huit paires déjà constituées.','Le nouveau total est $17-1=16$. Les huit paires utilisent $8\\times2=16$ cubes : il n’en reste aucun seul. La collection obtenue est paire, comme l’indique aussi son chiffre des unités six.','Continuer à partir du résultat précédent changerait la situation demandée. Relire le départ : on retire un cube aux dix-sept cubes initiaux, pas aux dix-huit obtenus auparavant.'),
 ('Ajouter deux cubes','Ajouter une paire complète et suivre le cube isolé.','Je repars de dix-sept cubes, soit huit paires et un cube seul. Les deux nouveaux cubes forment une paire entre eux. Il y a donc une paire complète de plus, mais toujours un cube sans partenaire.','Le total devient $17+2=19$. Neuf paires utilisent $9\\times2=18$ cubes ; $19-18=1$ cube reste seul. Ajouter deux a conservé le caractère impair de la collection.','Croire que l’ajout de deux rend toute collection paire. Il conserve les paires existantes mais ne fournit pas un seul partenaire supplémentaire à l’objet isolé : celui-ci reste après un rangement maximal.'),
 ('Chercher le plus petit ajout','Compléter l’unique cube sans partenaire avec le moins de cubes possible.','Le départ dix-sept est impair : sans ajout, le cube isolé reste seul. Ajouter un cube suffit à lui donner un partenaire. Comme les ajouts sont des nombres entiers de cubes, il n’existe aucun ajout positif plus petit que un.','On obtient $17+1=18$ cubes, qui se rangent en neuf paires. Le plus petit ajout demandé est donc un cube. Ajouter davantage pourrait parfois convenir, mais ne répondrait plus à la recherche du plus petit ajout.','Répondre deux parce qu’une paire contient deux cubes oublie que l’un des partenaires est déjà présent. Un seul cube nouveau suffit pour compléter le groupe inachevé.')]
exercise(5036,title,diff,qs,answers,details,'- Former des groupes de deux puis annoncer l’éventuel cube isolé.\n- Chaque question repart de la collection indiquée.\n- Ajouter un change le caractère pair ou impair ; ajouter deux le conserve.')

qs=['Huit sachets contiennent chacun deux bracelets. Combien de bracelets y a-t-il au total ?','Avec tous ces bracelets, combien de paires complètes peut-on former ?','On ajoute un bracelet au total de départ. Combien de paires complètes et de bracelets isolés obtient-on ?',r'Complète $\ldots\times2=16$ pour retrouver le nombre de sachets.','À partir de 17 bracelets, quel plus petit ajout permet de tout ranger en paires ?']
answers=['Il y a 16 bracelets : $8\\times2=16$.','On forme 8 paires complètes, sans bracelet isolé.','On obtient 8 paires complètes et 1 bracelet isolé ; 17 est impair.','Le facteur manquant est 8.','Il faut ajouter 1 bracelet : on obtient 18 bracelets, soit 9 paires.']
details=[
 ('Compter les bracelets','Repérer les groupes égaux et leur taille.','Il y a huit sachets et chaque sachet contient deux bracelets. Le premier nombre compte les sachets ; le second compte les bracelets dans chacun. Les huit groupes ont donc tous la même taille, ce qui permet une multiplication.','Je compte de deux en deux : deux, quatre, six, huit, dix, douze, quatorze, seize. Le produit $8\\times2=16$ compte tous les bracelets. Il y en a seize, et non huit : huit est seulement le nombre de sachets.','Additionner huit et deux ne compte pas les huit sachets remplis. La quantité deux doit être prise huit fois, une fois pour chaque sachet.'),
 ('Ranger les bracelets par deux','Utiliser le contenu de chaque sachet comme une paire.','Chaque sachet contient exactement deux bracelets : son contenu forme déjà une paire. Les huit sachets fournissent donc huit groupes complets. Je ne dois pas compter deux paires dans un sachet, car deux bracelets constituent ensemble une seule paire.','Huit paires utilisent $8\\times2=16$ bracelets, exactement le total initial. Aucun bracelet ne reste seul : seize est pair. Le contrôle porte sur tous les bracelets, pas seulement sur le nombre de sachets.','Confondre seize bracelets et seize paires doublerait la quantité nécessaire. Pour vérifier un nombre de paires, il faut compter les deux objets de chacune.'),
 ('Ajouter un bracelet','Conserver les paires du départ et examiner le nouvel objet.','Les seize bracelets du départ formaient huit paires. On ajoute un seul bracelet, sans ajouter un partenaire pour lui. Les anciennes paires peuvent rester inchangées ; le bracelet arrivé reste isolé après le rangement.','Le nouveau total est $16+1=17$. Les huit paires utilisent encore seize bracelets : $17-16=1$ bracelet reste seul. Le total est donc impair ; son dernier chiffre sept confirme ce constat.','Former une paire avec le seul bracelet ajouté est impossible : il manque un second objet. On doit compter séparément les paires complètes et le bracelet isolé.'),
 ('Retrouver les sachets','Chercher le nombre de groupes de deux qui produit le total demandé.','Le nombre deux est la quantité dans chaque sachet et seize est le total à obtenir. Le trou porte sur le nombre de sachets. Je peux compter les groupes de deux jusqu’à seize ou utiliser l’organisation initiale.','Huit groupes de deux donnent seize : $8\\times2=16$. Le facteur manquant est huit. Cette vérification utilise le total fixé par l’égalité, même si une autre question a étudié une collection de dix-sept bracelets.','Reprendre le total de dix-sept de la question précédente ne respecte pas l’égalité à compléter. Le total demandé est explicitement seize ; chaque question précise ses propres données.'),
 ('Compléter la dernière paire','Ajouter un partenaire au bracelet isolé en utilisant le moins d’objets possible.','Le départ est maintenant dix-sept bracelets : huit paires et un bracelet seul. Sans ajout, ce bracelet reste sans partenaire. Un seul bracelet nouveau suffit pour former une neuvième paire et utiliser toute la collection.','Le total devient $17+1=18$. Le contrôle $9\\times2=18$ confirme neuf paires sans objet isolé. Un est le plus petit ajout positif d’un nombre entier d’objets, donc il répond à la question du minimum.','Ajouter deux formerait une paire de plus, mais laisserait encore un objet isolé avec dix-neuf bracelets. Pour compléter une paire déjà commencée, un seul partenaire manque.')]
exercise('nouveau-1','Synthèse - Préparer les sachets de bracelets','hard',qs,answers,details,'- Chaque sachet est un groupe de deux, donc une paire.\n- Vérifier le total avec le produit.\n- Un objet isolé devient une paire lorsqu’on lui ajoute un partenaire.')

# Garder l’ordre pédagogique, indépendant de l’ordre alphabétique de la base.
byid={re.search(r'^Id: (\S+)',b,re.M)[1]:b for b in blocks}
order=[str(n) for n in range(5029,5038)]+['nouveau-1']
write('exercices.txt','\n\n===\n\n'.join(byid[n] for n in order))
print('378 rédigé : cours, fiche et dix exercices de cinq questions.')
