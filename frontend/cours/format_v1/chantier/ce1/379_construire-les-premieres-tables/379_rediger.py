from pathlib import Path
import ast,json,re,shutil
D=Path(__file__).resolve().parent
B=D/'379_sauvegarde_avant_refonte_20261122';B.mkdir(exist_ok=True)
if not (B/'source_en_ligne').exists():shutil.copytree(D/'source_en_ligne',B/'source_en_ligne')
for name in ['cours_380.txt','fiche_318.txt','exercices.txt','etat.json']:
 if (D/name).exists() and not (B/name).exists():shutil.copy2(D/name,B/name)
def write(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('cours_380.txt',(D/'379_cours.txt').read_text(encoding='utf-8'))
write('fiche_318.txt',r'''Titre: Résumé : Construire les premières tables

<!-- optitab:1 -->
::: objectifs
- Retrouver et mémoriser les tables de 2, 3, 4, 5 et 10.
:::

## I. Construire une table
- Garder la taille du groupe et ajouter un groupe à chaque ligne.
- Pour la table de trois, ajouter trois : $12+3=15$, puis $15+3=18$.
- Zéro groupe donne zéro ; un groupe garde toute sa quantité.
- De zéro à dix groupes : onze produits, sans oublier la ligne du zéro.

## II. Utiliser deux doubles
- Deux groupes : le double. $9+9=18$.
- Quatre groupes : doubler le double. $18+18=36$.
- Donc $4\times9=36$ ; on a doublé le résultat intermédiaire.

[IMAGE_1]

## III. Relier trois, cinq et dix
- Trois groupes : deux groupes plus un. $2\times8=16$, puis $16+8=24$.
- Cinq groupes : moitié de dix groupes. $10\times9=90$, et $45+45=90$.
- Donc $5\times9=45$.
- Six groupes de dix sont six dizaines : $6\times10=60$.
- Changer l’ordre des facteurs conserve le produit.

## IV. Chercher et mémoriser
- Pour un facteur manquant, chercher le produit qui reconstitue le total.
- $4\times6=24$ : quatre groupes de six font vingt-quatre.
- Vérifier le rôle de l’inconnu : groupes, objets par groupe ou total.
- Recto d’une carte : le produit ; verso : résultat et stratégie.
- Mélanger les cartes et reprendre celles qui font hésiter.

## V. Les pièges à éviter

::: attention Les 5 erreurs classiques
1. Ajouter un au lieu d’un groupe : le total augmente de toute la taille du groupe.
2. Doubler deux fois le même départ : le second double porte sur le résultat intermédiaire.
3. Prendre la moitié du facteur au lieu du produit connu : pour cinq fois neuf, prendre la moitié de quatre-vingt-dix.
4. Donner le nombre de paquets quand on cherche leur contenu : préciser l’unité de la réponse.
5. Se fier uniquement au dernier chiffre : plusieurs produits différents peuvent se terminer par zéro ou cinq.
:::''')

source=(B/'source_en_ligne/exercices.txt').read_text(encoding='utf-8')
OLD={ident:(title,diff,body) for title,ident,diff,body in re.findall(r'^=== ([^\n]+)\nId: (\d+)\nDifficulté: (\w+)\n(.*?)(?=^=== [^\n]|\Z)',source,re.M|re.S)}
blocks=[]
# Réemployer seulement les lecteurs et l'assembleur de blocs, sans exécuter le rédacteur voisin.
tree=ast.parse((D.parent/'378_multiplier-et-former-des-paires/378_rediger.py').read_text(encoding='utf-8'))
for node in tree.body:
 if isinstance(node,ast.FunctionDef) and node.name in ['original','section','exercise','addition']:
  exec(compile(ast.Module(body=[node],type_ignores=[]),'<assembleur de blocs>','exec'))

FIRST={
5038:('Le dessin contient cinq rangées complètes de quatre points. Je compte les rangées puis le contenu d’une rangée : cinq groupes de quatre. Les points ne se chevauchent pas et chaque point doit être compté une seule fois.','Quatre groupes de quatre donnent seize ; la cinquième rangée ajoute quatre : $16+4=20$. Le produit est $5\\times4=20$. On peut aussi compter quatre, huit, douze, seize puis vingt.'),
5039:('Les trois calculs ne demandent pas le même nombre de groupes : deux fois huit, trois fois six et quatre fois sept. Je choisis un appui pour chacun, plutôt que de prendre une seule procédure sans examiner les facteurs.','Le double de huit est seize : $2\\times8=16$. Pour trois fois six, $6+6=12$, puis $12+6=18$. Pour quatre fois sept, $7+7=14$, puis $14+14=28$. On obtient donc $3\\times6=18$ et $4\\times7=28$.'),
5040:('Pour cinq fois neuf, je peux utiliser dix groupes de neuf et prendre la moitié. Pour dix fois six et trois fois dix, je peux lire des groupes de dix après avoir échangé les facteurs si cela aide.','Dix fois neuf vaut quatre-vingt-dix : $10\\times9=90$. Comme $45+45=90$, cinq fois neuf vaut quarante-cinq : $5\\times9=45$. Six dizaines donnent $10\\times6=60$ et trois dizaines donnent $3\\times10=30$.'),
5042:('La taille de chaque groupe est trois et le nombre de groupes va de zéro à dix. Je dois écrire onze produits : le départ zéro est une ligne à part entière. Pour chaque groupe supplémentaire, le total augmente de trois.','Les produits sont :\n\n'+'\n\n'.join(f'$${a}\\times3={a*3}$$' for a in range(11))+'\n\nChaque résultat est trois de plus que le précédent. Le produit cinq fois trois est quinze et sert de point d’appui aux questions suivantes.'),
5043:('Quatre groupes de neuf peuvent être séparés en deux ensembles de deux groupes. Je commence par calculer deux groupes de neuf. Le second double devra ensuite porter sur le total obtenu, afin de réunir les quatre groupes.','Le double de neuf est $9+9=18$. Je double ensuite dix-huit : $18+18=36$. Les quatre groupes de neuf contiennent donc trente-six objets, soit $4\\times9=36$. Le schéma suit les deux résultats intermédiaires.'),
5041:('Le trou change de place dans les trois égalités. Dans la première, il manque la taille des quatre groupes. Dans la deuxième, il manque le nombre de groupes de cinq. Dans la troisième, le total dix-huit est écrit à gauche et il manque la taille des trois groupes.','Je remplace successivement les trous et je vérifie : $4\\times6=24$, puis $7\\times5=35$, puis $18=3\\times6$. Les trois nombres cherchés sont donc six, sept et six, dans l’ordre des égalités demandées.'),
5044:('Les huit boîtes contiennent chacune cinq feutres. Je cherche le total des feutres, et non le nombre de boîtes. Le contenu des boîtes est égal, donc je peux utiliser le produit huit fois cinq.','Je pars de cinq boîtes, qui contiennent $5\\times5=25$ feutres. Les trois boîtes supplémentaires apportent $3\\times5=15$ feutres. Je réunis $25+15=40$ feutres ; le contrôle donne $8\\times5=40$.'),
5045:('On connaît trente cartes et trois paquets égaux. L’inconnu est le nombre de cartes dans chaque paquet. Je cherche une même quantité qui, prise trois fois, utilise les trente cartes sans reste. Les paquets vides du schéma restent à compléter.','La quantité dix convient : $3\\times10=30$. Je vérifie en réunissant les trois paquets : $10+10+10=30$. On place donc dix cartes dans chaque paquet. Les trois paquets sont égaux et utilisent exactement les cartes disponibles.')}
for ident,a,b in [(5038,5,4),(5039,2,8),(5040,5,9),(5042,5,3),(5043,4,9),(5041,4,6),(5044,8,5),(5045,3,10)]:
 title,diff,qs,answers=original(ident);total=a*b
 if ident==5041:qs[0]=r'Complète : $4\times\ldots=24$ ; $\ldots\times5=35$ ; $18=3\times\ldots$.'
 if ident in [5044,5045]:diff='medium'
 first,count=FIRST[ident]
 # Chaque question emploie un appui adapté au produit demandé.
 near=f'Le produit de départ ${a}\\times{b}={total}$ peut servir d’appui. '
 details=[
 ('Choisir un point d’appui','Lire les quantités, puis utiliser des groupes, un double ou une décomposition adaptée.',first,count,'Additionner les deux facteurs ne compte pas les groupes égaux. Il faut relier le nombre de groupes, leur taille et leur total. Après une stratégie intermédiaire, vérifier que le produit initial a bien été retrouvé.'),
 ('Échanger les facteurs','Relire une même collection dans une autre organisation sans changer son total.',f'Le produit initial compte {a} groupes de {b}. En échangeant les facteurs, je compte {b} groupes de {a}. Une lecture par lignes et par colonnes d’un rectangle montre qu’aucun objet n’est ajouté ni retiré.',f'Je retrouve ${b}\\times{a}={total}$. '+near+f'Le changement d’organisation conserve le produit, ce qui permet d’utiliser le calcul dans l’ordre le plus facile. Le total cherché reste {total}.','Changer aussi le résultat lorsque l’ordre des facteurs change. Les groupes décrits sont différents, mais leur produit compte une même quantité ; vérifier que les deux écritures donnent le même total.'),
 ('Ajouter un groupe','Partir du produit connu et ajouter toute la taille du nouveau groupe.',f'Il y a maintenant {a+1} groupes de {b}, au lieu de {a} groupes. Le groupe ajouté contient {b} objets. Le nombre de groupes augmente de un, mais le nombre d’objets augmente de {b}.',near+f'J’ajoute le nouveau groupe : ${total}+{b}={total+b}$. Ainsi ${a+1}\\times{b}={total+b}$. Cette relation entre produits voisins est la même que celle qui permet de construire une table ligne après ligne.','Ajouter seulement un objet parce qu’un groupe arrive. Une ligne supplémentaire dans la table ajoute la taille entière d’un groupe ; elle ne change pas simplement le produit de une unité.'),
 ('Compléter le produit','Chercher le nombre de groupes de taille fixée qui reconstitue le total.',f'Le total est {total} et le second facteur est {b}. Il faut donc retrouver combien de groupes de {b} réunissent exactement {total}. Je conserve ces deux données et je cherche un produit de la table correspondante.',f'Le nombre {a} convient, car ${a}\\times{b}={total}$. Le produit retrouve bien le total demandé ; le trou représente donc {a} groupes. Je peux vérifier en comptant par bonds de {b} ou en reprenant le résultat d’appui de l’exercice.','Écrire le total dans le trou confond le nombre de groupes avec le nombre d’objets. Remplacer le trou puis calculer le produit complet permet de repérer cette confusion.'),
 ('Retirer un groupe','Utiliser le produit de départ puis enlever une seule fois la taille d’un groupe.',f'On passe de {a} à {a-1} groupes, tandis que chaque groupe garde {b} objets. Le groupe supprimé contient donc {b} objets. Je dois retrouver un total inférieur à {total}, avec exactement {b} objets de moins.',near+f'Je retire le groupe : ${total}-{b}={total-b}$. Le produit voisin est donc ${a-1}\\times{b}={total-b}$. Je contrôle que la différence entre les deux totaux est bien {b}, ce qui correspond à une seule ligne de la table.','Retirer un objet à la place d’un groupe ne respecte pas la variation demandée. La taille de chaque groupe reste fixe ; c’est cette taille entière que l’on enlève au total initial.')]
 exercise(ident,title,diff,qs,answers,details,'- Retrouver un produit avec un point d’appui compris.\n- Échanger les facteurs conserve le total.\n- Deux produits voisins d’une table diffèrent de la taille d’un groupe.')

title,diff,qs,answers=original(5046);title=title.replace('Problème','Synthèse',1)
specs=[(4,7,28,'Doubler sept, puis doubler le résultat.','Deux groupes de sept donnent quatorze. Pour compter quatre groupes, je réunis deux ensembles identiques de quatorze objets. Le second double doit porter sur quatorze, et non à nouveau sur sept.','$7+7=14$, puis $14+14=28$. Le produit est donc $4\\times7=28$. Au verso de la carte, je peux écrire le résultat vingt-huit et rappeler « deux doubles successifs ».','Doubler deux fois le même sept ne donne que deux calculs identiques de quatorze. Pour compter quatre groupes, doubler le résultat intermédiaire.'),
(3,8,24,'Calculer deux groupes de huit puis ajouter le troisième.','Le double de huit compte seulement deux groupes. Le produit demandé contient trois groupes : il faut donc ajouter encore huit au double. Chaque groupe doit être compté une seule fois.','$8+8=16$, puis $16+8=24$. Ainsi $3\\times8=24$. Le verso de la carte peut indiquer « double de huit, puis encore huit », afin de reconstruire le produit sans réciter toute la table.','S’arrêter au double oublie le troisième groupe. Le double compte deux fois la quantité, alors que la carte demande trois fois cette quantité.'),
(5,9,45,'Utiliser dix groupes de neuf puis en garder la moitié.','Dix groupes se séparent en deux ensembles de cinq groupes. Si je connais le total de dix groupes de neuf, chaque ensemble de cinq groupes contient la moitié de ce total. La taille neuf de chaque groupe ne change pas.','$10\\times9=90$. Comme $45+45=90$, la moitié du total est quarante-cinq. Le produit $5\\times9=45$ peut être rappelé avec l’appui « moitié de dix fois neuf ».','Garder le total quatre-vingt-dix compterait dix groupes au lieu des cinq demandés. La moitié porte sur le total des dix groupes, afin de ne conserver qu’un des deux ensembles égaux.'),
(4,9,36,'Doubler neuf, puis doubler dix-huit.','Je prépare le verso de la carte en séparant les quatre groupes de neuf en deux ensembles de deux groupes. Chaque ensemble contient le double de neuf. Réunir ces deux ensembles revient à doubler leur total commun.','$9+9=18$, puis $18+18=36$. Donc $4\\times9=36$. Le contrôle avec trois groupes puis un groupe donne aussi $27+9=36$.','Ajouter quatre à neuf utilise une addition des facteurs. Quatre fois neuf signifie quatre groupes complets de neuf, pas un groupe de neuf auquel on ajoute quatre objets.'),
(3,7,21,'Retrouver deux groupes de sept et ajouter le troisième.','La carte demande trois fois sept. Deux groupes de sept donnent quatorze ; il reste encore un groupe de sept à compter. Je conserve la même taille de groupe pour toute la stratégie.','$7+7=14$, puis $14+7=21$. On obtient $3\\times7=21$. Le verso porte le résultat vingt et un et l’appui « double de sept, puis encore sept ». Je peux vérifier en retirant sept à vingt-huit.','Ajouter trois au double ajoute trois objets au lieu d’un groupe de sept. La quantité à ajouter est donnée par la taille du groupe restant.')]
details=[]
for a,b,total,method,one,two,error in specs:details.append((f'Carte {a} fois {b}',method,one,two,error))
exercise(5046,title,diff,qs,answers,details,'- Une carte pose une question au recto, sans afficher la réponse.\n- Le verso donne un résultat vérifié et une stratégie.\n- Mélanger les cartes permet de travailler les produits dans le désordre.')

qs=['Six plateaux portent chacun trois verres. Combien de verres y a-t-il ?',r'Le produit $5\times3=15$ est connu. Explique comment il aide à retrouver $6\times3$.',r'Complète $\ldots\times3=18$ pour retrouver le nombre de plateaux.','Un plateau complet est retiré. Combien de verres reste-t-il ?',r'Les 18 verres sont réorganisés en trois rangées égales. Complète $3\times\ldots=18$ et explique.']
answers=['Il y a 18 verres : $6\\times3=18$.','On ajoute un groupe de 3 : $15+3=18$.','Le facteur manquant est 6.','Il reste 15 verres : $5\\times3=15$.','Il y a 6 verres par rangée : $3\\times6=18$.']
details=[
 ('Compter les verres','Utiliser des groupes égaux puis calculer le total.','Chaque plateau contient trois verres et il y a six plateaux. Je cherche le total des verres. Les plateaux ont le même contenu, donc je peux compter six groupes de trois sans compter deux fois le même verre.','Je compte de trois en trois jusqu’au sixième groupe : trois, six, neuf, douze, quinze, dix-huit. Le produit $6\\times3=18$ donne dix-huit verres. Il doit être distingué du nombre six, qui compte seulement les plateaux.','Additionner six et trois ne compte pas le contenu des six plateaux. La quantité trois doit être prise six fois, puisque chacun des six groupes en contient trois.'),
 ('Partir d’un produit voisin','Ajouter un groupe entier au résultat de cinq groupes.','Le résultat connu quinze correspond à cinq plateaux de trois verres. Pour en compter six, il manque exactement un plateau. Les cinq premiers restent inchangés et le plateau ajouté apporte trois verres.','Je calcule $15+3=18$. Ce total correspond à six groupes de trois, soit $6\\times3=18$. Un produit voisin donne ainsi le résultat recherché sans recommencer toute la table depuis zéro.','Ajouter six au total quinze confond le nombre de plateaux avec la taille du plateau ajouté. Un plateau contient trois verres : c’est trois qu’il faut ajouter.'),
 ('Retrouver les plateaux','Chercher le nombre de groupes de trois qui donne dix-huit.','Le total dix-huit et la taille trois sont déjà connus. Le trou représente le nombre de plateaux. Je peux utiliser le comptage précédent ou retrouver dans la table de trois le produit qui a pour résultat dix-huit.','Six groupes de trois donnent dix-huit : $6\\times3=18$. Le nombre six remplit donc le trou. Je vérifie que le produit complet retrouve bien tous les verres, avec trois verres dans chacun des plateaux.','Répondre dix-huit dans le trou confond le total des verres avec le nombre de plateaux. La multiplication doit reconstruire ce total à partir de la taille de chaque groupe.'),
 ('Enlever un plateau','Retirer la quantité d’un plateau au total initial.','Le départ comprend six plateaux et dix-huit verres. En retirant un plateau complet de trois verres, je garde cinq plateaux de même taille. Je ne retire donc pas un seul verre au total.','Je calcule $18-3=15$. Le contrôle avec les plateaux restants donne $5\\times3=15$. Il reste quinze verres ; le nombre de plateaux a diminué de un et le nombre de verres de trois.','Retirer un verre à la place du plateau laisse deux verres de trop. Un plateau complet emporte les trois verres qu’il contient.'),
 ('Changer l’organisation','Repartir des dix-huit verres puis chercher le contenu de trois rangées égales.','La question reprend les dix-huit verres et ne repart pas du retrait précédent. Le nombre de rangées est fixé à trois. L’inconnu est le nombre de verres dans chaque rangée, que l’on cherche égal pour les trois groupes.','Six verres dans chacune des trois rangées donnent $3\\times6=18$. Cela confirme aussi que changer l’ordre des facteurs de six fois trois conserve le produit. La disposition change, mais on utilise exactement les dix-huit verres.','Utiliser les quinze verres de la question précédente ne respecte pas le départ annoncé. Chaque nouvelle question précise la collection à organiser : ici, les dix-huit verres initiaux.')]
exercise('nouveau-1','Synthèse - Organiser les plateaux de verres','hard',qs,answers,details,'- Garder le sens des groupes et du total.\n- Ajouter ou retirer un plateau change le total de trois verres.\n- Repartir des données annoncées dans chaque question.')

byid={re.search(r'^Id: (\S+)',b,re.M)[1]:b for b in blocks}
old_intro='Observe les données du schéma. Explique comment tu comptes les groupes ou comment tu formes des paires.'
intro='Observe le schéma et utilise les tables ou un produit connu pour justifier tes réponses.'
byid={ident:bloc.replace(old_intro,intro) for ident,bloc in byid.items()}
byid['5046']=byid['5046'].replace(intro,'Prépare cinq cartes de calcul. Au recto, écris le produit indiqué sans son résultat. Au verso, écris le résultat et une stratégie pour le retrouver. Le schéma présente les cinq produits à travailler.')
order=['5038','5039','5040','5042','5043','5041','5044','5045','5046','nouveau-1']
write('exercices.txt','\n\n===\n\n'.join(byid[n] for n in order))
print('379 rédigé : cours, fiche et dix exercices de cinq questions.')
