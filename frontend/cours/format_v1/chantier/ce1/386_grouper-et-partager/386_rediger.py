from pathlib import Path
import re,json
D=Path(__file__).resolve().parent
def write(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('cours_387.txt',(D/'386_cours.txt').read_text(encoding='utf-8'))
write('fiche_325.txt',r'''Titre: Résumé : Grouper et partager

<!-- optitab:1 -->
::: objectifs
- Reconnaître les groupes égaux, chercher une quantité et vérifier le reste.
:::

## I. Identifier la recherche
- Partager : nombre de parts connu, contenu de chaque part à trouver.
- Grouper : contenu d’un groupe connu, nombre de groupes à trouver.
- Lire le rôle des nombres et nommer la quantité demandée.

## II. Chercher avec une multiplication
- Trente-six cartes entre quatre enfants : $4\times9=36$.
- Chaque enfant reçoit neuf cartes ; les quatre parts sont égales.
- Vérifier que toutes les parts réunies redonnent le total.

[IMAGE_1]

## III. Calculer le reste
- Quarante et un œufs par boîtes de six : $6\times6=36$.
- Il reste $41-36=5$ œufs. Sept boîtes demanderaient $7\times6=42$ œufs.
- Le reste est plus petit que le contenu d’une boîte complète.

## IV. Adapter la réponse
- Groupes complets seulement : ne pas compter le reste comme un groupe complet.
- Tout ranger : utiliser un contenant supplémentaire si le reste n’est pas nul.
- Vingt-cinq photos par pages de dix : deux pages pleines et une page incomplète, donc trois pages.
- Contrôle : $20+5=25$ photos rangées ; les places libres ne sont pas des photos.

## V. Les pièges à éviter

::: attention Les 5 erreurs classiques
1. Confondre groupes et objets par groupe : nommer les deux quantités avant de calculer.
2. Faire des parts inégales : vérifier que chaque personne reçoit le même nombre d’objets.
3. Dépasser le total : une boîte complète exige tous les objets annoncés.
4. Oublier le reste : réunir les objets groupés et ceux qui restent pour retrouver la collection.
5. Ajouter toujours une page : le contenant supplémentaire est nécessaire seulement si des objets restent à ranger.
:::''')
DATA=[
 ('5101',36,4,9,0,'partage','cartes','enfant','enfants'),
 ('5102',54,6,9,0,'groupes','enfants','équipe','équipes'),
 ('5103',80,10,8,0,'partage','perles','part','parts'),
 ('5104',120,10,12,0,'groupes','cartes','paquet','paquets'),
 ('5105',25,10,2,5,'tout','photos','page','pages'),
 ('5106',41,6,6,5,'groupes','œufs','boîte','boîtes'),
 ('5107',150,5,30,0,'partage','cartes','groupe','groupes'),
 ('5108',189,10,18,9,'tout','images','page','pages'),
 ('5109',75,6,12,3,'groupes','œufs','boîte','boîtes'),
 ('nouveau-1',27,4,6,3,'partage','billes','sachet','sachets')]
source=(D/'386_sauvegarde_avant_refonte_20261122/source_en_ligne/exercices.txt').read_text(encoding='utf-8')
old={i:(t,d,b) for t,i,d,b in re.findall(r'^=== ([^\n]+)\nId: (\d+)\nDifficulté: (\w+)\n(.*?)(?=^=== [^\n]|\Z)',source,re.M|re.S)}
blocks=[]
for k,(ident,n,f,q,r,mode,unit,one,many) in enumerate(DATA,1):
 share=mode=='partage';used=f*q;nextused=f*(q+1)
 if ident=='nouveau-1':
  title='Synthèse - Quatre sachets de billes';diff='hard'
  context='On partage équitablement vingt-sept billes dans quatre sachets. Les billes restent entières. On met le plus possible de billes dans chaque sachet et on garde les billes non distribuées à part. Combien chaque sachet contient-il de billes ?'
 else:
  title,diff,body=old[ident]
  context=re.split(r'^1\. ',body.split('Énoncé:')[1].split('Étapes:')[0],flags=re.M)[0]
  context=re.sub(r'\[IMAGE_\d+\]|<!-- optitab:1 -->','',context).strip()
  context=context.replace('Toutes les photos ou images doivent être rangées.','Toutes les photos doivent être rangées.' if unit=='photos' else 'Toutes les images doivent être rangées.')
  if ident=='5106':context+=' Combien de boîtes complètes peut-on remplir et combien d’œufs restent à part ?'
  if ident in ['5105','5108']:context+=' Combien de pages faut-il utiliser ?'
  if ident=='5109':title=title.replace('Problème','Synthèse',1)
  if k in [7,8]:diff='medium'
 kind='Le contenu d’une part.' if share else 'Le nombre de groupes.'
 fmath=rf'{q}\times{f}'
 answer4=(f'{q} {unit} par '+('enfant.' if one=='enfant' else 'part.' if one=='part' else 'groupe.' if one=='groupe' else 'sachet.')) if share else f'{q+(r>0 if mode=="tout" else 0)} {many}.'
 answers=[kind,rf'${fmath}={used}$.',f'{r} {unit} restent.',answer4,rf'${fmath}+{r}={n}$.']
 qs=['Cherche-t-on le nombre de groupes ou le contenu d’une part ?','Quel produit donne le total, ou le plus grand total qui ne le dépasse pas ?','Combien d’objets restent après ces groupes ?','Réponds à la question de départ.','Vérifie que tous les objets sont comptés.']
 role=(f'Le nombre de parts est connu : il y a {f} {many}. La quantité inconnue est le nombre de {unit} dans chaque part. Les parts doivent contenir autant d’objets les unes que les autres.' if share else f'Le contenu d’un groupe est connu : chaque {one} contient ou peut accueillir {f} {unit}. On cherche le nombre de {many} que permet la collection de {n} {unit}, et non un nouveau contenu par groupe.')
 calc=(rf'Je reconnais dans les tables ${fmath}={used}$.' if q<=10 else rf'Je décompose {q} en dizaines et unités : $10\times{f}={10*f}$ et ${q-10}\times{f}={(q-10)*f}$, puis ${10*f}+{(q-10)*f}={used}$.' if q<20 else r'Je distribue trois lots de dix à chacun des cinq groupes. Un tour utilise $5\times10=50$ cartes ; trois tours donnent $50+50=100$, puis $100+50=150$. Chaque groupe reçoit $10+10+10=30$ cartes.')
 finalreason=(f'Chaque {one} reçoit {q} {unit}, et les {f} parts sont égales. '+(f'Les {r} {unit} non distribuées restent à part : les ajouter dans un seul sachet rendrait les parts inégales.' if r else 'Il ne reste aucun objet à distribuer : le partage est exact.') if share else f'Les {q} groupes complets contiennent {used} {unit}. '+(f'Les {r} {unit} qui restent doivent aussi être rangées. Il faut donc une {one} supplémentaire, qui sera incomplète : ${q}+1={q+1}$ {many} au total.' if mode=='tout' and r else f'Le problème demande des groupes complets : les objets non placés ne comptent pas comme une {one} complète.' if r else 'Aucun objet ne reste : ces groupes suffisent pour toute la collection.'))
 if ident=='5109':finalreason+=r' La proposition de Noé exige $13\times6=78$ œufs. Elle dépasse les soixante-quinze œufs disponibles ; on ne peut donc pas vendre treize boîtes complètes.'
 details=[
 ('Nommer la quantité recherchée','Repérer le total, puis distinguer les groupes de leur contenu.',f'La collection contient {n} {unit}. '+role,f'Je réponds avec le rôle de l’inconnue : '+kind+' Cette première lecture fixe la signification du nombre à chercher. Le nombre d’objets dans un groupe et le nombre de groupes sont deux quantités différentes ; je les garde séparées dans mon raisonnement.','Confondre le nombre de groupes avec le contenu d’un groupe change le sens de la question. Dire ce que compte chaque nombre avant de choisir une multiplication.'),
 ('Chercher le produit utile','Utiliser un produit connu ou une décomposition, sans dépasser la collection.',calc+f' Le produit compte {used} {unit} utilisées.',rf'Le produit suivant serait ${q+1}\times{f}={nextused}$. Il dépasse le total {n}. '+('On ne pourrait pas donner un objet de plus à chacune des parts, car il en faudrait un pour chaque part.' if share else f'On ne pourrait donc pas remplir une {one} complète supplémentaire avec les seuls objets disponibles.')+' Je retiens le produit qui reste dans la collection.','Choisir un produit supérieur au total utilise des objets que l’on ne possède pas. Vérifier le produit utile et, si besoin, le produit suivant avant de conclure.'),
 ('Compter les objets non utilisés','Retirer du total les objets réellement placés dans les groupes complets.',rf'Les groupes complets utilisent {used} {unit}. Je calcule le reste : ${n}-{used}={r}$. '+('Le résultat nul indique que tous les objets sont placés.' if not r else 'Ce résultat compte des objets non placés, et non de nouveaux groupes.'),f'Le reste vaut {r} et le contenu fixé ou le nombre de parts vaut {f}. '+(f'Comme {r} est plus petit que {f}, il ne permet pas '+('de donner un objet supplémentaire à chaque part.' if share else f'de remplir une {one} complète supplémentaire.') if r else 'Comme le reste vaut zéro, il ne manque aucun objet à ranger et aucun objet ne reste à part.')+' Je conserve ce reste pour le contrôle du total.','Calculer le reste avec le produit suivant donnerait une quantité négative, car ce produit dépasse la collection. Retirer uniquement les objets réellement placés.'),
 ('Répondre selon la consigne','Relire si l’on cherche un contenu par part, des groupes complets ou tous les contenants.',finalreason,f'La réponse doit nommer '+('les objets reçus dans une seule part.' if share else 'toutes les pages nécessaires, y compris la dernière incomplète.' if mode=='tout' else 'les groupes complètement remplis.')+' Je ne remplace pas cette quantité par le total des objets. Le dessin complété rassemble le produit et le reste pour garder visibles les deux parties de la collection.\n\n[IMAGE_2]','Ajouter automatiquement un groupe dès qu’il reste des objets ne répond pas toujours à la question. Une page incomplète peut servir à tout ranger ; une boîte incomplète ne peut pas être vendue comme une boîte complète.'),
 ('Reconstituer le total','Réunir les objets placés et les objets non placés pour retrouver la collection initiale.',rf'Je recalcule les objets placés : ${fmath}={used}$. J’ajoute ensuite le reste : ${used}+{r}={n}$. '+('Les parts ont toutes le même contenu et les objets restants sont bien gardés à part.' if share else 'Ce contrôle compte les objets réels, pas les places libres des contenants.'),f'Je retrouve exactement {n} {unit}, le total annoncé. Le reste {r} est plus petit que {f} : la recherche ne laisse pas la possibilité '+('d’augmenter toutes les parts d’un objet.' if share else 'de former encore un groupe complet.')+' Les objets sont tous comptés une seule fois ; le contrôle confirme la réponse donnée en tenant compte de la consigne.','Vérifier seulement le produit peut oublier les objets restants. Ajouter aussi le reste et comparer au total ; dans un contenant incomplet, les places vides ne sont pas des objets.')]
 t=f'=== {title}\nId: {ident}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{context}\n\n[IMAGE_1]\n\n'+'\n\n'.join(f'{j}. {x}' for j,x in enumerate(qs,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for j,((head,m,a,b,err),ans) in enumerate(zip(details,answers),1):
  t+=f'\n## Question {j} : {head}\n\n::: methode\n{m}\n:::\n\n::: etape Lire et calculer\n{a}\n:::\n\n::: etape Interpréter et contrôler\n{b}\n:::\n\n::: resultat\n{ans}\n:::\n\n::: attention Erreur fréquente\n{err}\n:::\n'
 t+='\n::: retenir\n- Distinguer le nombre de groupes du contenu de chaque part.\n- Chercher un produit sans dépasser le total, puis calculer et vérifier le reste.\n- Relire la consigne avant de compter un contenant supplémentaire.\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{j}. {a}' for j,a in enumerate(answers,1))
 blocks.append(t)
write('exercices.txt','\n\n===\n\n'.join(blocks))
print('386 : cours',len((D/'cours_387.txt').read_text(encoding='utf-8')),'caractères, dix exercices.')
