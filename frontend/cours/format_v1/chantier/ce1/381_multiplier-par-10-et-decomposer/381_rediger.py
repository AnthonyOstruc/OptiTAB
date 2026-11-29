from pathlib import Path
import ast,json,re,shutil
D=Path(__file__).resolve().parent
B=D/'381_sauvegarde_avant_refonte_20261122';B.mkdir(exist_ok=True)
if not (B/'source_en_ligne').exists():shutil.copytree(D/'source_en_ligne',B/'source_en_ligne')
for name in ['cours_382.txt','fiche_320.txt','exercices.txt','etat.json']:
 if (D/name).exists() and not (B/name).exists():shutil.copy2(D/name,B/name)
def write(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('etat.json',json.dumps(dict(statut='en_cours',agent='Codex principal seul',maj='2026-11-22'),ensure_ascii=False))
write('cours_382.txt',(D/'381_cours.txt').read_text(encoding='utf-8'))
write('fiche_320.txt',r'''Titre: Résumé : Multiplier par 10 et décomposer

<!-- optitab:1 -->
::: objectifs
- Multiplier par dix et calculer un produit avec deux parties.
:::

## I. Multiplier par dix
- Les unités deviennent des dizaines ; les dizaines deviennent des centaines.
- $37\times10=370$ : trois centaines, sept dizaines et zéro unité isolée.
- Pour les entiers étudiés, le produit compte des dizaines entières.

## II. Retrouver un facteur
- 450 contient quarante-cinq dizaines, et non cinq dizaines au total.
- $45\times10=450$ ; vérifier le produit après avoir rempli un trou.
- Un groupe de dix de plus ajoute dix objets au total.

## III. Décomposer et réunir
- Treize groupes de quatre : dix groupes puis trois groupes.
- $10\times4=40$ et $3\times4=12$.
- $40+12=52$, donc $13\times4=52$.

[IMAGE_1]

## IV. Garder le sens du problème
- Changer l’ordre des facteurs conserve le produit.
- Huit boîtes de quatorze crayons : compter dix crayons dans chaque boîte, puis les quatre autres.
- $8\times10=80$ ; $8\times4=32$ ; $80+32=112$ crayons.
- Contrôler que tous les objets sont comptés, une seule fois chacun.

## V. Les pièges à éviter

::: attention Les 5 erreurs classiques
1. Ajouter dix au lieu de multiplier par dix : distinguer un ajout et dix collections identiques.
2. Confondre chiffre des dizaines et nombre de dizaines : 370 contient trente-sept dizaines.
3. Multiplier seulement la première partie : compter aussi les groupes restants.
4. Ajouter le nombre de groupes restants au lieu de leur contenu : trois groupes de quatre apportent douze objets.
5. Mélanger boîtes et crayons : les deux produits partiels doivent compter la même unité avant leur réunion.
:::''')
source=(B/'source_en_ligne/exercices.txt').read_text(encoding='utf-8')
OLD={ident:(title,diff,body) for title,ident,diff,body in re.findall(r'^=== ([^\n]+)\nId: (\d+)\nDifficulté: (\w+)\n(.*?)(?=^=== [^\n]|\Z)',source,re.M|re.S)}
blocks=[]
tree=ast.parse((D.parent/'378_multiplier-et-former-des-paires/378_rediger.py').read_text(encoding='utf-8'))
for node in tree.body:
 if isinstance(node,ast.FunctionDef) and node.name in ['original','section','exercise','addition']:
  exec(compile(ast.Module(body=[node],type_ignores=[]),'<assembleur>','exec'))
CASES=[(5056,37,10),(5057,24,10),(5058,13,4),(5059,18,5),(5060,15,7),(5061,45,10),(5062,25,10),(5063,14,8),(5064,17,3),('nouveau-1',12,6)]
FIRST={
5056:('Trente-sept se lit trois dizaines et sept unités. Je prends dix fois chacune de ces valeurs : les dizaines deviennent des centaines et les unités deviennent des dizaines. Le produit ne contient aucune unité isolée.',r'Les trois dizaines deviennent trois centaines ; les sept unités deviennent sept dizaines. Je lis donc trois cent soixante-dix : $37\times10=370$. Le zéro indique l’absence d’unité isolée, et les chiffres trois et sept ont chacun une valeur dix fois plus grande.'),
5057:('Les trois nombres demandés sont vingt-quatre, soixante et quatre-vingt-dix-neuf. Pour chacun, les unités deviennent des dizaines et les dizaines deviennent des centaines. Le zéro déjà présent dans soixante doit être pris en compte.',r'Je calcule $24\times10=240$, $60\times10=600$ et $99\times10=990$. Je relis deux centaines et quatre dizaines ; six centaines ; neuf centaines et neuf dizaines. Chacun de ces résultats contient zéro unité isolée.'),
5058:('Pour treize groupes de quatre, je sépare dix groupes et trois groupes. Pour seize groupes de trois, je sépare dix groupes et six groupes. La taille du groupe reste fixée dans chacune des deux décompositions.',r'Le premier produit se calcule avec $10\times4=40$, $3\times4=12$ et $40+12=52$. Le deuxième utilise $10\times3=30$, $6\times3=18$ et $30+18=48$. On obtient donc $13\times4=52$ et $16\times3=48$.'),
5059:('Les facteurs dix-huit, dix-sept et dix-neuf se séparent chacun en dix et une petite partie. Je conserve pour chaque calcul la taille du groupe : cinq, quatre puis six. Les produits partiels comptent tous les objets de la collection.',r'Pour dix-huit fois cinq : $50+40=90$. Pour dix-sept fois quatre : $40+28=68$. Pour dix-neuf fois six : $60+54=114$. Les produits sont donc $18\times5=90$, $17\times4=68$ et $19\times6=114$ ; chaque somme réunit les deux parties du bon produit.'),
5060:('Sept fois quinze peut se lire comme quinze groupes de sept, en échangeant les facteurs. Je sépare alors quinze groupes en dix groupes puis cinq groupes. Le total des objets est conservé dans ce changement de lecture.',r'Je compte $10\times7=70$ puis $5\times7=35$. Je réunis $70+35=105$. Ainsi $15\times7=105$ et aussi $7\times15=105$. La deuxième partie contient trente-cinq objets ; ce ne sont pas seulement les cinq groupes qu’il faut ajouter.'),
5061:('Dans le premier produit, le total quatre cent cinquante est connu et le facteur par dix manque. Dans le second, on connaît vingt-huit et l’on cherche le produit par dix. Je distingue bien le nombre de dizaines du total des unités.',r'Quatre cent cinquante contient quarante-cinq dizaines : $45\times10=450$. Vingt-huit fois dix donne deux centaines et huit dizaines : $28\times10=280$. Les deux nombres à écrire sont donc quarante-cinq puis deux cent quatre-vingts.'),
5062:('Dix paquets contiennent chacun vingt-cinq cartes. Je cherche le total des cartes, pas le nombre des paquets. Je peux échanger les facteurs et compter vingt-cinq dizaines de cartes pour utiliser la numération.',r'Vingt-cinq dizaines correspondent à deux centaines et cinq dizaines, soit deux cent cinquante. Je vérifie $10\times25=250$ et $25\times10=250$. Les dix paquets contiennent donc deux cent cinquante cartes ; la réponse compte bien les cartes.'),
5063:('Il y a huit boîtes de quatorze crayons. Dans chaque boîte, je sépare dix crayons et quatre crayons. Je compte les dix crayons des huit boîtes, puis les quatre crayons des huit boîtes, sans créer de boîte supplémentaire.',r'La première partie contient $8\times10=80$ crayons et la seconde $8\times4=32$ crayons. Je réunis $80+32=112$. On obtient donc $14\times8=112$, c’est-à-dire cent douze crayons. Les deux lectures du produit donnent le même total.'),
5064:('Noé a bien séparé dix-sept en dix et sept, mais il ne prend les sept unités qu’une seule fois. Elles doivent être prises trois fois, comme les dix premières. Il faut remplacer l’ajout de sept par le produit de sept par trois.',r'Les dix premiers groupes donnent $10\times3=30$. Les sept autres donnent $7\times3=21$. Je réunis $30+21=51$, donc $17\times3=51$. Le calcul incomplet donnait $30+7=37$ ; il oubliait encore quatorze objets de la deuxième partie.')}
for ident,a,b in CASES:
 total=a*b;r=a-10
 if ident=='nouveau-1':
  title='Synthèse - Préparer les sachets de graines';diff='hard'
  qs=['Douze sachets contiennent chacun six graines. Combien de graines y a-t-il ?',r'Calcule la partie correspondant à dix sachets.',r'Calcule la partie correspondant aux deux sachets restants.','Que manque-t-il si l’on compte seulement les dix premiers sachets ?','On retire un sachet de six graines. Combien de graines reste-t-il ?']
  answers=[r'Il y a 72 graines : $12\times6=72$.',r'$10\times6=60$.',r'$2\times6=12$.','Il manque 12 graines, correspondant à 2 sachets de 6.',r'$11\times6=66$.']
  first='Les douze sachets ont chacun six graines. Je peux séparer dix sachets puis deux sachets : cela compte bien les douze sachets de départ. Chaque graine appartient à un seul sachet et doit être comptée une fois.'
  count=r'Les dix premiers sachets donnent $10\times6=60$ graines. Les deux autres donnent $2\times6=12$ graines. Je réunis $60+12=72$. Il y a donc soixante-douze graines dans les douze sachets, soit $12\times6=72$.'
 else:
  title,diff,qs,answers=original(ident);first,count=FIRST[ident]
  if ident==5064:title=title.replace('Problème','Synthèse',1)
  if ident in [5062,5063]:diff='medium'
  if ident==5063:
   qs[1]='Pour calculer le même total, on le relit comme quatorze groupes de huit crayons. Calcule la partie correspondant à dix de ces groupes.'
   qs[2]='Calcule la partie correspondant aux quatre autres groupes de huit crayons.'
   qs[3]='Que manque-t-il si l’on ne compte que les dix premiers groupes de huit crayons ?'
   qs[4]='Dans cette organisation de calcul, enlève un groupe de huit crayons. Quel est le nouveau total ?'
  if ident==5057:qs[1]='Décompose 240 en centaines, dizaines et unités.'
  if ident==5061:qs[1]='Décompose 450 en centaines, dizaines et unités.'
  for j,q in enumerate(qs):
   if j==0 and ident in [5056,5057,5058,5059,5060,5061]:
    qs[j]={5056:r'Observe $37\times10$. Explique ce que deviennent les dizaines et les unités.',5057:r'Calcule : $24\times10$ ; $60\times10$ ; $99\times10$.',5058:r'Calcule en décomposant : $13\times4$ ; $16\times3$.',5059:r'Calcule : $18\times5$ ; $17\times4$ ; $19\times6$.',5060:r'Calcule $7\times15$ en séparant quinze en dix et cinq.',5061:r'Complète : $\ldots\times10=450$ ; $28\times10=\ldots$.'}[ident]
 details=[('Comprendre et calculer','Décrire les groupes ou les rangs, puis choisir un produit par dix ou une décomposition.',first,count,'Confondre la quantité de départ et son produit empêche de compter tous les objets. Chaque partie du nombre doit être prise le nombre de fois demandé ; contrôler les rangs ou les deux groupes de produits partiels avant de conclure.')]
 if b==10:
  c,d=divmod(a,10)
  details +=[
  ('Lire les rangs','Décomposer le résultat, en distinguant les centaines et les dizaines.',f'Le total est {total}. Multiplier {a} par dix a transformé les {c} dizaines en {c} centaines et les {d} unités en {d} dizaines. Chaque nouvelle valeur est dix fois plus grande que la valeur initiale.',f'Je lis {c} centaines, {d} dizaines et zéro unité isolée. Je vérifie avec les valeurs de position : ${c}\\times100+{d}\\times10={total}$. Les parties réunies redonnent bien le total calculé.','Lire le nombre de dizaines à la place du chiffre des dizaines mélange deux informations. La décomposition demandée doit annoncer séparément les centaines, les dizaines et les unités isolées.'),
  ('Retrouver le facteur','Compter toutes les dizaines entières contenues dans le résultat.',f'Le total imposé est {total} et chaque groupe contient dix objets. Les centaines contiennent déjà des dizaines : {c} centaines donnent {c*10} dizaines. Je dois encore y ajouter les {d} dizaines restantes.',f'Je compte ${c*10}+{d}={a}$ dizaines au total. Le facteur est donc {a}. Je contrôle en remplaçant le trou : ${a}\\times10={total}$. Il s’agit du nombre de dizaines, pas seulement du chiffre des dizaines.','Écrire seulement le chiffre des dizaines oublie les dizaines contenues dans les centaines. Un facteur à trou doit être vérifié dans le produit entier : il doit redonner le total fixé.'),
  ('Comparer deux produits','Ajouter un groupe complet de dix au total de départ.',f'Le facteur passe de {a} à {a+1}, mais chaque groupe garde dix objets. Le nouveau total doit donc dépasser {total} de dix. Je ne modifie ni la taille des groupes ni le produit initial déjà trouvé.',f'Je calcule ${(a+1)}\\times10={total+10}$. La différence vaut ${total+10}-{total}=10$. Le produit voisin contient donc exactement dix objets supplémentaires ; cela confirme le lien entre les deux calculs.','Ajouter un seul objet parce que le facteur augmente de un. Le facteur compte les groupes : un groupe de plus contient ici dix objets et augmente le total de dix.'),
  ('Expliquer le zéro','Relier le produit par dix à des dizaines complètes.',f'Le résultat représente {a} groupes de dix unités. Chaque groupe est une dizaine entière. Aucune unité ne reste en dehors des dizaines, même lorsque les dizaines se regroupent en centaines.',f'Le total {total} possède donc zéro unité isolée. Les {c} centaines et {d} dizaines utilisent déjà tous les objets. Écrire zéro au rang des unités traduit cette absence ; ce n’est pas une décoration ajoutée au nombre.','Dire que le zéro apparaît sans raison ne permet pas de contrôler les rangs. Il indique qu’aucune unité ne reste isolée après la formation des dizaines entières.')]
 else:
  details +=[
  ('Compter dix groupes','Utiliser le produit par dix pour la première partie.',f'Je relis le produit comme {a} groupes de {b}. La séparation en dix groupes puis {r} groupes conserve tous les objets. Je commence par les dix premiers groupes, sans compter les autres à ce stade.',f'Dix groupes de {b} donnent $10\\times{b}={10*b}$. Ce premier total ne représente qu’une partie de la collection. Je le garde pour la réunion avec les {r} groupes restants ; il ne faut pas le prendre pour le résultat final.','Prendre le total des dix premiers groupes pour le total de toute la collection oublie les groupes restants. Nommer la partie calculée permet de repérer ce qui manque encore.'),
  ('Compter les groupes restants','Utiliser la table correspondant à la petite partie.',f'Après dix groupes, il reste {r} groupes puisque $10+{r}={a}$. Leur taille est toujours {b}. Je cherche donc le contenu de ces {r} groupes et non le seul nombre {r}, qui ne compte que les groupes.',f'Le produit restant vaut ${r}\\times{b}={r*b}$. Chaque groupe apporte {b} objets et les {r} groupes en apportent {r*b}. Je peux maintenant réunir cette deuxième partie avec les {10*b} objets déjà comptés.','Ajouter seulement le nombre de groupes restants ne compte pas leurs objets. Il faut multiplier ce nombre par la taille de chaque groupe avant de réunir les deux parties.'),
  ('Repérer la partie oubliée','Comparer le total des dix groupes et le total complet.',f'La collection comporte {a} groupes, et non dix seulement. Les {r} groupes supplémentaires contiennent {r*b} objets. Le premier produit {10*b} ne peut donc pas être une réponse complète : il ne compte pas cette deuxième partie.',f'La partie manquante vaut ${r}\\times{b}={r*b}$. En la réunissant, on trouve ${10*b}+{r*b}={total}$. La différence entre le total complet et le premier total est bien ${total}-{10*b}={r*b}$.','Croire que la décomposition supprime les petits groupes. Elle change seulement l’organisation du calcul : tous les objets de la collection initiale doivent encore apparaître dans les deux totaux.'),
  ('Retirer un groupe','Retirer tous les objets du groupe, puis vérifier par décomposition.',f'Le calcul initial compte {a} groupes de {b}. En retirant un groupe entier, il reste {a-1} groupes de {b}. Le total diminue donc de {b} objets, et non de un. Cette nouvelle organisation conserve la même taille de groupe.',f'Je calcule ${total}-{b}={total-b}$. Je contrôle avec dix groupes et {r-1} autres : ${10*b}+{(r-1)*b}={total-b}$. Le produit ${(a-1)}\\times{b}={total-b}$ retrouve la même quantité par un autre chemin.','Retirer un objet au lieu du groupe complet laisse trop d’objets. Le second facteur donne la taille du groupe retiré ; c’est toute cette quantité qu’il faut enlever au total initial.')]
 exercise(ident,title,diff,qs,answers,details,'- Relier chaque calcul aux groupes ou aux rangs.\n- Décomposer sans oublier de partie, puis réunir les totaux.\n- Vérifier la réponse avec les données de départ.')
blocks=[t.replace('Observe les données du schéma. Explique comment tu comptes les groupes ou comment tu formes des paires.','Observe le schéma et explique les rangs ou les deux parties de ton calcul.') for t in blocks]
write('exercices.txt','\n\n===\n\n'.join(blocks))
file=D.parents[2]/'FILE_CE1.md';s=file.read_text(encoding='utf-8');s=re.sub(r'(\| 381 [^|]+\| )[^|]+(\|)',r'\g<1>EN COURS — Codex principal seul \2',s);file.write_text(s,encoding='utf-8')
print('381 rédigé',len((D/'cours_382.txt').read_text(encoding='utf-8')))
