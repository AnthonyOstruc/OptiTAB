from pathlib import Path
import ast,json,re,shutil
D=Path(__file__).resolve().parent
B=D/'380_sauvegarde_avant_refonte_20261122';B.mkdir(exist_ok=True)
if not (B/'source_en_ligne').exists():shutil.copytree(D/'source_en_ligne',B/'source_en_ligne')
for name in ['cours_381.txt','fiche_319.txt','exercices.txt','etat.json']:
 if (D/name).exists() and not (B/name).exists():shutil.copy2(D/name,B/name)
def write(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('cours_381.txt',(D/'380_cours.txt').read_text(encoding='utf-8'))
write('fiche_319.txt',r'''Titre: Résumé : Construire les autres tables

<!-- optitab:1 -->
::: objectifs
- Retrouver les tables de 6, 7, 8 et 9 avec des produits connus.
:::

## I. Partir de cinq groupes
- Six groupes : cinq groupes plus un. $5\times7=35$, puis $35+7=42$.
- Sept groupes : cinq groupes plus deux. $5\times8=40$, $2\times8=16$, puis $40+16=56$.
- Garder la même taille de groupe et compter chaque groupe une seule fois.

## II. Doubler pour huit groupes
- Huit groupes : deux ensembles de quatre groupes.
- $4\times6=24$, puis $24+24=48$.
- Donc $8\times6=48$ ; doubler le résultat intermédiaire.

## III. Dix groupes moins un
- Neuf groupes : dix groupes moins un groupe complet.
- $10\times7=70$, puis $70-7=63$.
- Donc $9\times7=63$ ; contrôler avec $63+7=70$.

[IMAGE_1]

## IV. Produits repères et facteurs manquants
- $7\times7=49$, $8\times8=64$, $9\times9=81$.
- Changer l’ordre des facteurs conserve le produit.
- Pour un trou, chercher le facteur qui reconstitue exactement le total.
- $7\times8=56$ : sept équipes de huit utilisent cinquante-six enfants.
- Répondre avec la bonne unité : équipes, objets par groupe ou total.

## V. Les pièges à éviter

::: attention Les 5 erreurs classiques
1. Ajouter deux objets pour deux groupes : ajouter deux fois la taille d’un groupe.
2. Doubler le facteur au lieu du total intermédiaire : pour huit groupes de six, doubler vingt-quatre.
3. Retirer un objet pour passer de dix à neuf groupes : retirer toute la taille du groupe.
4. Confondre huit fois huit et huit plus huit : huit groupes ne sont pas deux groupes.
5. S’arrêter au produit d’appui : vérifier qu’il compte bien tous les groupes demandés.
:::''')
source=(B/'source_en_ligne/exercices.txt').read_text(encoding='utf-8')
OLD={ident:(title,diff,body) for title,ident,diff,body in re.findall(r'^=== ([^\n]+)\nId: (\d+)\nDifficulté: (\w+)\n(.*?)(?=^=== [^\n]|\Z)',source,re.M|re.S)}
blocks=[]
tree=ast.parse((D.parent/'378_multiplier-et-former-des-paires/378_rediger.py').read_text(encoding='utf-8'))
for node in tree.body:
 if isinstance(node,ast.FunctionDef) and node.name in ['original','section','exercise','addition']:
  exec(compile(ast.Module(body=[node],type_ignores=[]),'<assembleur de blocs>','exec'))
FIRST={
5047:('Je compte six rangées de sept points. La ligne pointillée sépare les cinq premières rangées de la dernière, sans ajouter ni enlever de point. Je peux donc compter cinq groupes de sept puis encore un groupe de sept.','Les cinq premières rangées contiennent $5\\times7=35$ points. La dernière ajoute sept : $35+7=42$. Le produit représenté est donc $6\\times7=42$. Le résultat compte toutes les rangées, une seule fois chacune.'),
5048:('Les trois produits demandent des appuis différents. Pour six fois six, je peux prendre cinq groupes puis un. Pour sept fois huit, je prends cinq groupes puis deux. Pour neuf fois quatre, je pars de dix groupes puis j’en enlève un.','Pour six fois six : $5\\times6=30$ puis $30+6=36$. Pour sept fois huit : $5\\times8=40$, $2\\times8=16$ puis $40+16=56$. Pour neuf fois quatre : $10\\times4=40$ puis $40-4=36$.'),
5049:('Je distingue la place des trous : dans huit fois un nombre et sept fois un nombre, il manque la taille des groupes. Dans un nombre fois neuf, il manque le nombre de groupes de neuf. Les totaux quarante-huit, soixante-trois et soixante-douze restent fixés.','Six convient dans la première égalité : $8\\times6=48$. Neuf convient dans la deuxième : $7\\times9=63$. Huit convient dans la dernière : $8\\times9=72$. Les nombres à écrire sont donc six, neuf et huit, dans cet ordre.'),
5050:('Je dois compter neuf groupes de sept. Dix groupes de sept constituent un produit d’appui facile. Pour revenir à neuf groupes, il faut enlever un groupe complet de sept, et non un seul objet.','Je calcule d’abord $10\\times7=70$. Je retire sept : $70-7=63$. Ainsi $9\\times7=63$. Je contrôle en remettant le groupe retiré : $63+7=70$. Le schéma montre le passage entre les deux totaux.'),
5051:('Huit groupes de six peuvent être séparés en quatre groupes puis encore quatre groupes. Les deux parties contiennent exactement la même quantité d’objets. Doubler le total de quatre groupes permet donc de compter les huit groupes.','Quatre groupes de six contiennent $4\\times6=24$ objets. Je double ce total : $24+24=48$. Le produit demandé est donc $8\\times6=48$. Je n’ai pas doublé le seul nombre six : j’ai réuni deux ensembles de vingt-quatre objets.'),
5052:('Les deux facteurs sont égaux dans chacun des trois produits, mais il faut toujours multiplier. Sept fois sept, huit fois huit et neuf fois neuf ne représentent pas les mêmes collections. Je choisis pour chacun une stratégie déjà comprise.','Pour huit fois huit, je double trente-deux : $32+32=64$. Pour neuf fois neuf, je retire neuf à quatre-vingt-dix : $90-9=81$. Pour sept fois sept, je réunis cinq groupes et deux groupes : $35+14=49$. Les trois produits valent donc soixante-quatre, quatre-vingt-un et quarante-neuf.'),
5053:('Les sept sacs contiennent chacun neuf balles. Je cherche le total des balles, pas le nombre de sacs. Je peux calculer sept fois neuf en échangeant les facteurs : neuf groupes de sept permettent d’utiliser dix groupes moins un groupe.','Dix groupes de sept donnent $10\\times7=70$. Je retire un groupe de sept : $70-7=63$. Donc $9\\times7=63$ et $7\\times9=63$. Il y a soixante-trois balles dans les sept sacs ; l’échange des facteurs a seulement aidé au calcul.'),
5054:('On connaît cinquante-six enfants et la taille huit de chaque équipe. L’inconnu est le nombre d’équipes complètes. Je cherche un nombre de groupes de huit qui utilise exactement tous les enfants, sans enfant oublié ou compté deux fois.','Sept groupes de huit conviennent, puisque $7\\times8=56$. Il y a donc sept équipes. Je vérifie que huit enfants dans chacune des sept équipes redonnent le total annoncé : le résultat compte des équipes et non des enfants.'),
5055:('Lina connaît le total de sept groupes de huit. Le produit huit fois sept décrit une autre organisation, avec huit groupes de sept. Lire un rectangle par lignes puis par colonnes montre que l’on compte exactement les mêmes objets.','Le résultat connu est $7\\times8=56$. En changeant l’ordre des facteurs, on obtient aussi $8\\times7=56$. Lina peut donc réutiliser cinquante-six ; aucun objet ne disparaît lorsque les lignes et les colonnes échangent leur rôle.')}
cases=[(5047,6,7),(5048,6,6),(5049,8,6),(5050,9,7),(5051,8,6),(5052,8,8),(5053,7,9),(5054,7,8),(5055,8,7),('nouveau-1',9,8)]
for ident,a,b in cases:
 total=a*b
 if ident=='nouveau-1':
  title='Synthèse - Préparer les boîtes de billes';diff='hard'
  qs=['Neuf boîtes contiennent chacune huit billes. Combien de billes y a-t-il au total ?',r'Change l’ordre des facteurs et calcule $8\times9$.',r'On ajoute une boîte de huit billes. Calcule $10\times8$.',r'Complète $\ldots\times8=72$ pour retrouver le nombre de boîtes.',r'On retire une boîte au départ de neuf boîtes. Calcule $8\times8$.']
  answers=['Il y a 72 billes : $9\\times8=72$.','$8\\times9=72$.','$10\\times8=80$.','Le facteur manquant est 9.','$8\\times8=64$.']
  first='Il y a neuf boîtes de huit billes. Chaque boîte possède le même contenu et chaque bille appartient à une seule boîte. Je cherche le total, que je peux retrouver en prenant dix boîtes de huit puis en retirant le contenu d’une boîte.'
  count='Dix boîtes contiendraient $10\\times8=80$ billes. J’enlève les huit billes de la boîte en trop : $80-8=72$. Le produit est donc $9\\times8=72$ ; il y a soixante-douze billes dans les neuf boîtes.'
 else:
  title,diff,qs,answers=original(ident);first,count=FIRST[ident]
  if ident==5049:qs[0]=r'Complète : $8\times\ldots=48$ ; $7\times\ldots=63$ ; $\ldots\times9=72$.'
  if ident==5055:
   title=title.replace('Problème','Synthèse',1)
   qs[0]=r'Lina sait $7\times8=56$ mais hésite sur $8\times7$. Comment l’aider ?'
  if ident in [5053,5054]:diff='medium'
 details=[
 ('Choisir un appui','Décrire les groupes, puis utiliser une séparation, un double ou dix groupes moins un.',first,count,'Utiliser un produit d’appui sans terminer la transformation ne compte pas forcément les groupes demandés. Après le calcul intermédiaire, vérifier qu’aucun groupe n’a été oublié et qu’aucun n’a été compté deux fois.'),
 ('Échanger les facteurs','Relire la même quantité avec les facteurs dans l’autre ordre.',f'Le produit initial correspond à {a} groupes de {b}. Dans l’ordre échangé, on compte {b} groupes de {a}. Un rectangle de points permet de passer des lignes aux colonnes : les groupes décrits changent, mais chaque objet est conservé.',f'Le produit connu ${a}\\times{b}={total}$ donne aussi ${b}\\times{a}={total}$. Le résultat {total} peut donc être repris dans le nouvel ordre. On peut utiliser l’écriture qui fait apparaître un appui plus facile, tout en gardant le même total.','Croire que l’échange des facteurs modifie le produit. Il change l’organisation décrite, mais ne modifie pas le nombre d’objets ; lire le même rectangle dans les deux sens permet de le vérifier.'),
 ('Ajouter un groupe','Ajouter toute la taille d’un groupe au résultat de départ.',f'Le nombre de groupes passe de {a} à {a+1}. Le groupe ajouté contient {b} objets, comme les autres. Le produit initial {total} compte déjà tous les anciens groupes ; je dois seulement y réunir les objets du nouveau groupe.',f'Je calcule ${total}+{b}={total+b}$. Le produit voisin vaut donc ${a+1}\\times{b}={total+b}$. Le total augmente bien de {b}, et non de un. Cette relation permet de reconstruire le résultat à partir d’un produit déjà connu.','Ajouter un seul objet parce qu’un groupe est ajouté. Le groupe contient plusieurs objets : il faut ajouter sa quantité entière. Le nombre de groupes et le total des objets n’augmentent pas de la même valeur.'),
 ('Retrouver le facteur','Chercher le nombre de groupes de taille donnée qui reconstitue exactement le total.',f'Le total fixé est {total} et la taille de chaque groupe est {b}. Le trou représente le nombre de groupes. Je cherche dans les produits connus ou reconstruits combien de groupes de {b} donnent {total}, sans modifier ces deux données.',f'Le nombre {a} convient puisque ${a}\\times{b}={total}$. Je remplace le trou par {a} puis je vérifie le produit complet. La quantité cherchée compte les groupes ; elle doit être distinguée du total {total} qui compte tous les objets.','Écrire le total dans le trou confond le nombre de groupes et le nombre d’objets. Recalculer la multiplication une fois le trou rempli permet de vérifier que le total annoncé est bien retrouvé.'),
 ('Retirer un groupe','Enlever la taille d’un groupe au total initial en gardant les autres groupes intacts.',f'On garde {a-1} groupes au lieu de {a}. Chaque groupe contient toujours {b} objets. Le groupe retiré emporte donc {b} objets ; la nouvelle collection doit contenir exactement {b} objets de moins que le total initial {total}.',f'Je calcule ${total}-{b}={total-b}$. Le produit des groupes restants vaut ${a-1}\\times{b}={total-b}$. Je peux contrôler en remettant le groupe retiré : ${total-b}+{b}={total}$. Le résultat retrouve alors bien le total de départ.','Retirer un seul objet au lieu d’un groupe ne respecte pas l’organisation demandée. La taille du groupe est donnée par le second facteur ; c’est cette quantité entière qui quitte la collection.')]
 exercise(ident,title,diff,qs,answers,details,'- Retrouver les produits avec des groupes déjà connus.\n- Échanger les facteurs conserve le total.\n- Ajouter ou retirer un groupe change le total de toute la taille du groupe.')
intro='Observe les données du schéma. Explique comment tu comptes les groupes ou comment tu formes des paires.'
blocks=[t.replace(intro,'Observe le schéma, choisis un produit connu comme appui et explique tes calculs.') for t in blocks]
write('exercices.txt','\n\n===\n\n'.join(blocks))
print('380 rédigé : cours',len((D/'cours_381.txt').read_text(encoding='utf-8')),'caractères ; dix exercices.')
