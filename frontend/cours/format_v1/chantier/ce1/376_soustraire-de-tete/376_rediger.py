from pathlib import Path
import re,json,shutil
D=Path(__file__).resolve().parent;B=D/'376_sauvegarde_avant_refonte_20261120';B.mkdir(exist_ok=True)
for n in ['cours_377.txt','fiche_315.txt','exercices.txt','etat.json']:
 if (D/n).exists() and not (B/n).exists():shutil.copy2(D/n,B/n)
def write(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('etat.json',json.dumps({'statut':'en_cours','agent':'Codex principal seul','maj':'2026-11-20'},ensure_ascii=False))
write('cours_377.txt',(D/'376_cours.txt').read_text(encoding='utf-8'))
write('fiche_315.txt',r'''Titre: Résumé : Soustraire de tête

<!-- optitab:1 -->
::: objectifs
- Choisir un retrait simple, un découpage ou un détour.
- Vérifier la quantité restante en revenant au départ.
:::

## I. Comprendre ce qu’on retire
- Identifier le départ, la quantité enlevée et le reste.
- Retirer deux dizaines : $541-20=521$.
- Retirer deux centaines : $765-200=565$.
- Retirer une quantité positive donne un résultat plus petit que le départ.

## II. Franchir une dizaine ou partir d’un nombre rond
- Pour retirer sept à 523 : $523-3=520$, puis $520-4=516$.
- Les morceaux retirés font bien sept : $3+4=7$.
- Pour retirer quatre à 600, garder 590 et retirer quatre des dix dernières unités.
- $10-4=6$, puis $590+6=596$ : donc $600-4=596$.

## III. Retirer neuf avec un détour
- Retirer dix, puis rendre une unité : on avait retiré une unité de trop.
- $375-10=365$, puis $365+1=366$.
- Le résultat est une unité après celui du retrait de dix.

[IMAGE_1]

## IV. Vérifier et chercher ce qui manque
- Le reste réuni avec la quantité retirée doit redonner le départ.
- $425+7=432$ vérifie $432-7=425$.
- Pour passer de 700 à 695, on retire cinq : $695+5=700$.
- Au même départ, retirer un de plus laisse un de moins ; retirer un de moins laisse un de plus.

## V. Les pièges à éviter

::: attention Les 5 erreurs classiques
1. Retirer deux unités à la place de deux dizaines : nommer la valeur de la quantité enlevée.
2. Retirer toute la quantité après un premier morceau : ce morceau fait déjà partie du retrait demandé.
3. Retirer encore un après le détour par dix : on a trop retiré, il faut rendre une unité.
4. Lire le zéro d’un nombre rond comme une impossibilité de retrait : les groupes contiennent aussi des unités.
5. Confondre le reste et la quantité retirée : réunir les deux parties doit redonner le départ.
:::''')
CASES=[(5012,541,20),(5013,157,5),(5011,432,7),(5015,450,30),(5014,375,9),(5016,700,5),(5019,402,7),(5017,624,8),(5018,389,9)]
FIRST={
5012:('Les retraits représentent deux dizaines, deux centaines et six dizaines. Les autres rangs gardent leur valeur. Pour le troisième calcul, on peut compter trente-huit dizaines puis en enlever six : il reste trente-deux dizaines.','Retirer 2 au lieu de 20 ne change que les unités. Lire la quantité en groupes de dix ou de cent est nécessaire avant de calculer ; les mêmes chiffres ne représentent pas toujours la même valeur.'),
5013:('Le premier retrait utilise les unités déjà présentes. Le second passe par trois cents avant de retirer les quatre unités restantes. Le troisième garde cinq cent quatre-vingt-dix et examine les dix dernières unités : on choisit donc une stratégie différente selon le départ.','Depuis trois cent deux, retirer deux puis encore six enlèverait huit unités. Le premier morceau appartient déjà aux six demandées ; il reste quatre, et non six, à retirer après trois cents.'),
5011:('Les deux unités du premier saut conduisent à quatre cent trente. Les cinq unités du second saut terminent le retrait. Deux et cinq font sept : le découpage conserve donc exactement la quantité à retirer. Le second calcul repart du résultat du premier.','Repartir de quatre cent trente-deux pour le second retrait mélange les deux étapes. Après avoir atteint quatre cent trente, on retire les cinq unités restantes à ce nouveau nombre.'),
5015:('Le retrait de trente porte sur les dizaines ; celui de quatre cents porte sur les centaines. Pour retirer deux depuis cinq cent dix, on garde cinq cents et on retire deux parmi les dix dernières unités : il en reste huit.','Écrire 58 au lieu de 508 après le dernier retrait oublie le zéro des dizaines. Les cinq centaines sont encore présentes ; il ne reste aucune dizaine isolée, mais cette place doit être conservée.'),
5014:('Dans les deux calculs, le détour enlève dix au lieu de neuf. On a donc retiré une unité de trop. L’ajout final rend cette unité et place le résultat juste après celui du retrait de dix. Le nombre de départ change, mais la correction garde le même sens.','Retirer dix puis encore un revient à retirer onze. Ce second retrait aggrave le surplus enlevé ; il faut au contraire ajouter une unité au résultat intermédiaire.'),
5016:('Le premier trou demande un ajout jusqu’à trois cent cinquante ; le second demande un retrait depuis sept cents. Les quantités manquantes sont de petits écarts, mais les opérations ont des sens différents. La seconde quantité se vérifie en revenant du reste au départ.','Écrire le même nombre dans les deux trous parce qu’ils sont proches de nombres ronds ne convient pas. Chaque départ et chaque arrivée doivent être lus ; les écarts ne sont pas identiques.'),
5019:('Quatre cent cinq dépasse le départ quatre cent deux : le résultat proposé ne peut donc pas convenir à un retrait positif. Le découpage enlève deux jusqu’à quatre cents, puis les cinq unités restantes. L’addition du reste et des sept unités rend ensuite le départ.','Accepter une réponse plus grande que le stock initial inverse le sens du problème. Il faut d’abord repérer que l’on enlève, puis corriger le calcul exact ; dire seulement que la réponse est trop grande ne donne pas encore le bon reste.'),
5017:('Le prélèvement diminue le stock de vis. On retire quatre unités pour atteindre six cent vingt, puis quatre unités supplémentaires pour terminer le retrait de huit. Le total des morceaux est bien huit ; la phrase finale compte les vis encore disponibles.','Ajouter huit parce que le problème parle de huit vis augmenterait le stock. Ici on prend des vis dans la réserve : la quantité disponible diminue. La réponse doit compter ce qui reste, avec le mot vis.'),
5018:('Le carton perd neuf feuilles. Retirer dix est un détour facile ; on rend ensuite une feuille parce que ce détour en avait enlevé une de trop. Le total restant se termine ici par zéro, mais cela ne change pas le sens de la correction.','Garder le résultat du retrait de dix oublie de rendre une feuille. Le nombre rond obtenu après correction vient du calcul exact ; il ne permet pas de supprimer une des deux étapes.')}
blocks={int(re.search(r'^Id: (\d+)',b,re.M)[1]):b for b in (B/'exercices.txt').read_text(encoding='utf-8').split('\n===\n') if 'Id:' in b}
out=[]
for k,(ident,start,removed) in enumerate(CASES,1):
 rest=start-removed;b=blocks[ident];title=re.search(r'^=== (.+)',b,re.M)[1]
 if ident==5018:title='Synthèse - Prendre neuf feuilles'
 diff='easy' if k<=3 else 'hard' if k>=9 else 'medium'
 en=b.split('Énoncé:')[1].split('Étapes:')[0].strip();en=re.sub(r'\[IMAGE_\d+\]','',en)
 intro='Explique les morceaux retirés et les corrections utiles. '+('Les questions 2 à 5 portent sur le retrait du second trou : départ 700 et reste 695.' if ident==5016 else 'Les questions 2 à 5 portent sur le premier retrait de la question 1.')
 en=en.replace('Travaille les calculs suivants et garde les étapes utiles pour expliquer tes réponses.',intro)
 if ident==5011:en=en.replace('Explique les deux retraits du schéma.','Pour retirer sept à 432, on retire deux puis cinq. Explique ces deux étapes et calcule le reste.')
 en=en.replace('346 + … = 350 ; 700 - … = 695',r'$346+\ldots=350$ ; $700-\ldots=695$')
 en=en.replace('Combien restent ?','Combien de feuilles restent dans le carton ?')
 p=re.search(r'^1\. ',en,re.M).start();en=en[:p]+'[IMAGE_1]\n\n'+en[p:]
 et=b.split('Étapes:')[1].split('Solution:')[0];secs=re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]
 details=[FIRST[ident],
 (f'Le reste {rest} et les {removed} unités retirées forment ensemble la quantité initiale. En les réunissant, on retrouve {start}. Cette addition contrôle à la fois la taille du retrait et le résultat ; elle ne consiste pas à retirer encore une fois la même quantité.',f'Refaire un retrait de {removed} depuis {rest} diminue encore le stock et ne vérifie pas le calcul initial. Pour contrôler, on rend la quantité enlevée au reste et on doit retrouver {start}.'),
 (f'Le départ reste {start}, mais on retire {removed+1} au lieu de {removed}. Une unité supplémentaire quitte le stock : le reste initial {rest} diminue donc d’une unité et devient {rest-1}. Ce contrôle par un calcul voisin permet de suivre le changement sans recommencer tout le comptage.',f'Augmenter le reste d’une unité parce que la quantité retirée augmente inverse le sens de la situation. Au même départ, enlever davantage laisse moins : le résultat doit se situer juste avant {rest}.'),
 (f'Le trou représente la quantité à rendre au reste pour retrouver le départ. L’addition de {rest} et de {removed} redonne {start}. Ce même nombre {removed} est donc aussi la quantité enlevée dans le retrait initial : reste et retrait forment les deux parties du départ.',f'Écrire {start} dans le trou confond le total initial et la quantité manquante. Le reste {rest} est déjà présent dans l’addition ; il faut seulement ajouter ce qui manque pour rejoindre le départ.'),
 (f'Le départ reste {start}. On retire maintenant {removed-1}, soit une unité de moins que dans le calcul initial. Cette unité est laissée dans le stock : le reste {rest} gagne une unité et devient {rest+1}. On peut vérifier en réunissant ce nouveau reste et la nouvelle quantité retirée.',f'Diminuer le reste alors que l’on retire moins inverse la comparaison. Puisqu’un objet reste dans le stock au lieu d’être enlevé, le nouveau résultat doit être une unité après {rest}.')]
 t=f'=== {title}\nId: {ident}\nDifficulté: {diff}\n\nÉnoncé:\n{en}\n\nÉtapes:\n<!-- optitab:1 -->\n';results=[]
 for j,sec in enumerate(secs,1):
  def get(kind):return re.search(r'::: '+kind+r'[^\n]*\n(.*?)\n:::',sec,re.S)[1].strip()
  method,a,res=get('methode'),get('etape'),get('resultat');detail,error=details[j-1]
  a=re.sub(r'Je (?:décompose|sépare le retrait) (\d+)(?: en centaines, dizaines et unités)? : \$\1=\1\$\.\s*','',a)
  a=re.sub(r'Je conclus : [^\n]+\n?','',a).strip()
  method=['Lire ce qu’on retire et choisir des groupes, un découpage ou un détour qui conserve cette quantité.','Ajouter au reste la quantité retirée pour retrouver le départ.','Comparer au retrait initial : enlever une unité de plus laisse une unité de moins.','Chercher ce qu’il faut rendre au reste pour retrouver le départ, puis vérifier l’addition.','Comparer au retrait initial : enlever une unité de moins laisse une unité de plus.'][j-1]
  head=['Calculer le retrait','Vérifier par addition','Retirer une unité de plus','Retrouver la quantité retirée','Retirer une unité de moins'][j-1]
  if ident==5016 and j==1:
   head='Retrouver deux quantités'
   method='Distinguer l’ajout du premier trou et le retrait du second ; chercher chaque écart puis vérifier les deux opérations.'
  if j==4:
   points=[rest]
   for target in [(rest//10+1)*10,(start//10)*10,start]:
    if points[-1]<target<=start:points.append(target)
   gaps=[y-x for x,y in zip(points,points[1:])]
   a='On rejoint le départ depuis le reste : '+' ; '.join(f'${x}+{y-x}={y}$' for x,y in zip(points,points[1:]))+'. Les petits ajouts se réunissent : $'+'+'.join(map(str,gaps))+'='+str(removed)+'$.'
  t+=f'\n## Question {j} : {head}\n\n::: methode\n{method}\n:::\n\n::: etape Calculer\n{a}\n:::\n\n::: etape Vérifier et expliquer\n{detail}\n:::\n'
  if j==1:t+='\n[IMAGE_2]\n'
  t+=f'\n::: resultat\n{res}\n:::\n\n::: attention Erreur fréquente\n{error}\n:::\n';results.append(res)
 t+='\n::: retenir\n- Conserver la quantité retirée en réunissant tous les morceaux utilisés.\n- Vérifier par addition ; au même départ, retirer davantage laisse moins.\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{j}. {r}' for j,r in enumerate(results,1))+'\n\n===\n';out.append(t)

Q=[
('Retirer depuis une centaine','Une réserve contient 500 feuilles. On en prend 7. Combien de feuilles restent ?', 'Conserver quatre cent quatre-vingt-dix feuilles et retirer sept parmi les dix dernières.',r'$10-7=3$, puis $490+3=493$.','Les dix dernières feuilles font partie des cinq cents du départ. Après le prélèvement, trois de ces dix feuilles restent avec les quatre cent quatre-vingt-dix autres. Le reste doit être légèrement inférieur à cinq cents.','Il reste 493 feuilles.','Répondre 507 augmente la réserve alors qu’on y prend des feuilles. Le zéro des unités n’empêche pas le retrait : une dizaine peut être échangée contre dix unités.'),
('Contrôler le reste','Vérifie le résultat en rendant les sept feuilles.', 'Réunir le reste et les feuilles prélevées pour retrouver le stock initial.',r'$493+7=500$.','Sept feuilles rendues à la réserve complètent les trois unités du reste en une dizaine. On retrouve cinq cents feuilles au total. Cette addition vérifie la quantité prélevée ; on n’effectue pas un second prélèvement.','On retrouve 500 feuilles.','Retirer encore sept au reste ne revient pas au stock initial. Pour vérifier, on rend les sept feuilles : le stock doit augmenter jusqu’au départ.'),
('Augmenter le prélèvement','On repart de 500 feuilles et on en prend 8. Combien restent ?', 'Comparer avec le prélèvement précédent : une feuille de plus enlevée laisse une feuille de moins.',r'$493-1=492$, donc $500-8=492$.','Le départ est identique. La réserve perd une feuille supplémentaire par rapport au retrait de sept. Le nouveau reste est juste avant quatre cent quatre-vingt-treize ; on peut aussi garder quatre cent quatre-vingt-dix et deux des dix dernières feuilles.','Il reste 492 feuilles.','Ajouter une unité au premier reste ne suit pas le sens du changement. Le prélèvement augmente ; le nombre de feuilles disponibles doit diminuer d’une unité.'),
('Chercher le retrait','On part de 500 feuilles et il en reste 493. Combien a-t-on pris de feuilles ?', 'Chercher l’ajout qui ramène du reste au départ, puis interpréter cet ajout comme quantité prélevée.',r'$493+7=500$, donc $500-7=493$.','Les feuilles restantes et les feuilles prises forment ensemble les cinq cents feuilles initiales. Il manque sept feuilles pour reconstituer ce stock. Le nombre cherché est la quantité enlevée, pas la quantité encore dans la réserve.','On a pris 7 feuilles.','Donner 493 comme prélèvement confond les deux parties du stock. Quatre cent quatre-vingt-treize compte les feuilles encore présentes ; sept compte celles qu’on a prises.'),
('Diminuer le prélèvement','On repart de 500 feuilles et on en prend 6. Combien restent ?', 'Retirer une feuille de moins qu’au départ laisse une feuille de plus dans la réserve.',r'$493+1=494$, donc $500-6=494$.','Le prélèvement de six laisse une feuille qui aurait été enlevée lors du prélèvement de sept. Le reste gagne donc une unité. Pour contrôler, on rend les six feuilles : '+r'$494+6=500$.' ,'Il reste 494 feuilles.','Diminuer le reste parce que le prélèvement diminue inverse les quantités. On enlève moins de feuilles, donc on en garde davantage ; le résultat doit être une unité après quatre cent quatre-vingt-treize.')]
t='=== Synthèse - Les feuilles de la réserve\nId: nouveau-1\nDifficulté: hard\n\nÉnoncé:\n<!-- optitab:1 -->\nChaque situation repart de 500 feuilles ; les prélèvements des différentes questions ne s’additionnent pas.\n\n[IMAGE_1]\n\n'+'\n'.join(f'{j}. {q[1]}' for j,q in enumerate(Q,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
for j,(head,en,method,a,detail,res,error) in enumerate(Q,1):
 t+=f'\n## Question {j} : {head}\n\n::: methode\n{method}\n:::\n\n::: etape Calculer\n{a}\n:::\n\n::: etape Vérifier et expliquer\n{detail}\n:::\n'
 if j==1:t+='\n[IMAGE_2]\n'
 t+=f'\n::: resultat\n{res}\n:::\n\n::: attention Erreur fréquente\n{error}\n:::\n'
t+='\n::: retenir\n- Un nombre rond contient des unités regroupées que l’on peut échanger.\n- Comparer les prélèvements au même départ et vérifier en rendant ce qui a été pris.\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{j}. {q[5]}' for j,q in enumerate(Q,1))+'\n\n===\n';out.append(t)
write('exercices.txt','\n'.join(out));write('exercices_retires.txt','# Aucun exercice retiré.\n')
print('Cours',len((D/'cours_377.txt').read_text(encoding='utf-8')),'caractères ; dix exercices.')
