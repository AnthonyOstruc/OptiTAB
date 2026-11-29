from pathlib import Path
import ast,json,re,shutil
D=Path(__file__).resolve().parent
B=D/'382_sauvegarde_avant_refonte_20261122';B.mkdir(exist_ok=True)
if not (B/'source_en_ligne').exists():shutil.copytree(D/'source_en_ligne',B/'source_en_ligne')
for name in ['cours_383.txt','fiche_321.txt','exercices.txt','etat.json']:
 if (D/name).exists() and not (B/name).exists():shutil.copy2(D/name,B/name)
def write(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('etat.json',json.dumps(dict(statut='en_cours',agent='Codex principal seul',maj='2026-11-22'),ensure_ascii=False))
write('cours_383.txt',(D/'382_cours.txt').read_text(encoding='utf-8'))
write('fiche_321.txt',r'''Titre: Résumé : Doubles, moitiés et faits utiles

<!-- optitab:1 -->
::: objectifs
- Calculer doubles et moitiés avec des parts égales et des faits connus.
:::

## I. Le double
- Réunir deux quantités égales : $12+12=24$ et $2\times12=24$.
- Doubler chaque partie d’une décomposition, puis réunir.
- Pour 45 : le double de quarante est quatre-vingts et celui de cinq est dix ; le total est quatre-vingt-dix.

## II. La moitié
- Chercher une seule des deux parts égales qui utilisent tout le total.
- La moitié de 70 est 35 : $35+35=70$.
- Vérifier une moitié en calculant son double.

## III. Choisir des parties faciles
- Pour 470, séparer quatre cents et soixante-dix.
- Leurs moitiés sont deux cents et trente-cinq.
- $200+35=235$ ; $235+235=470$.

[IMAGE_1]

## IV. Des faits à réutiliser
- $2\times25=50$ ; $3\times25=75$ ; $4\times25=100$.
- Le double de 250 est 500 ; la moitié de 500 est 250.
- Le double de 500 est mille ; la moitié de mille est 500.
- Ajouter deux au total partagé ajoute un à chacune des deux moitiés.
- Ajouter dix à un nombre ajoute vingt à son double.

## V. Les pièges à éviter

::: attention Les 5 erreurs classiques
1. Doubler en ajoutant deux : prendre deux fois toute la quantité.
2. Faire deux parts différentes : vérifier leur égalité et leur réunion.
3. Oublier un morceau : partager ou doubler toutes les parties choisies.
4. Partager chaque chiffre sans échange : cinq centaines se partagent en deux parts de deux cent cinquante.
5. Accepter une moitié seulement proche : son double doit retrouver exactement le total de départ.
:::''')
source=(B/'source_en_ligne/exercices.txt').read_text(encoding='utf-8')
OLD={ident:(title,diff,body) for title,ident,diff,body in re.findall(r'^=== ([^\n]+)\nId: (\d+)\nDifficulté: (\w+)\n(.*?)(?=^=== [^\n]|\Z)',source,re.M|re.S)}
blocks=[]
tree=ast.parse((D.parent/'378_multiplier-et-former-des-paires/378_rediger.py').read_text(encoding='utf-8'))
for node in tree.body:
 if isinstance(node,ast.FunctionDef) and node.name in ['original','section','exercise','addition']:
  exec(compile(ast.Module(body=[node],type_ignores=[]),'<assembleur>','exec'))
FIRST={
5066:('Chaque double doit compter deux collections identiques. Je peux séparer les dizaines et les unités, doubler chacune de ces parties puis réunir. Pour quinze et quarante-cinq, les unités doublées forment une dizaine supplémentaire.',r'Je trouve $2\times12=24$, $2\times15=30$, $2\times25=50$ et $2\times45=90$. Pour le dernier, quarante doublé donne quatre-vingts et cinq doublé donne dix ; $80+10=90$. Chaque résultat compte deux fois le nombre demandé.'),
5065:('Je partage cinq cent soixante en deux parts égales. Je sépare cinq cents et soixante : chaque partie est paire et peut être partagée entièrement. La moitié de cinq cents est deux cent cinquante et celle de soixante est trente.',r'Une part reçoit deux cent cinquante puis trente : $250+30=280$. L’autre reçoit exactement la même chose. Je contrôle $280+280=560$. La moitié de cinq cent soixante est donc deux cent quatre-vingts, sans objet restant.'),
5067:('Je cherche, pour chaque total, une quantité qui puisse être prise deux fois pour le reconstituer. Vingt-six se sépare en vingt et six ; cinquante, soixante-dix et quatre-vingt-dix peuvent s’appuyer sur les doubles connus de vingt-cinq, trente-cinq et quarante-cinq.',r'Les contrôles sont $13+13=26$, $25+25=50$, $35+35=70$ et $45+45=90$. Les moitiés demandées sont donc treize, vingt-cinq, trente-cinq et quarante-cinq. Chacune représente une seule des deux parts égales du total correspondant.'),
5068:('Chaque nombre doit être pris deux fois, y compris toutes ses centaines et ses dizaines. Les doubles de cent cinquante et deux cent cinquante se calculent en séparant la partie en centaines et les cinquante unités restantes.',r'Je calcule $2\times150=300$, $2\times250=500$, $2\times300=600$ et $2\times500=1000$. Pour cent cinquante, deux cents et cent donnent trois cents. Pour deux cent cinquante, quatre cents et cent donnent cinq cents.'),
5069:('Je cherche deux parts égales pour chaque total. Trois cents peut se séparer en deux cents et cent : leurs moitiés sont cent et cinquante. Cinq cents se sépare en quatre cents et cent, dont les moitiés sont deux cents et cinquante.',r'Je vérifie $150+150=300$, $250+250=500$, $300+300=600$ et $500+500=1000$. Les moitiés sont donc cent cinquante, deux cent cinquante, trois cents et cinq cents. Le contrôle utilise exactement le total demandé à chaque fois.'),
5071:('Les deux classes ont le même nombre de cartes, cent trente-cinq chacune. Je cherche leur réunion, donc le double de cent trente-cinq. Je peux doubler cent, trente et cinq, puis réunir ces trois doubles en comptant toutes les cartes.',r'Le double de cent est deux cents ; celui de trente est soixante ; celui de cinq est dix. Je réunis $200+60+10=270$. Ainsi $135+135=270$ : les deux classes ont deux cent soixante-dix cartes ensemble.'),
5072:('Les quatre cent quatre-vingt-six perles doivent former deux parts égales. Je les sépare en quatre cents, quatre-vingts et six. Leurs moitiés sont deux cents, quarante et trois. Chaque part doit recevoir une moitié de chacun des trois morceaux.',r'Je réunis $200+40+3=243$ perles dans une part. La deuxième reçoit aussi deux cent quarante-trois perles. Le contrôle $243+243=486$ utilise exactement toutes les perles ; chaque part contient donc deux cent quarante-trois perles.'),
5073:('La décomposition proposée sépare six cents, cent vingt et dix-huit. Je vérifie qu’elle reconstitue le total : six cents et cent vingt donnent sept cent vingt, puis dix-huit donnent sept cent trente-huit. Les trois parties sont faciles à partager en deux.',r'La moitié de six cents est trois cents ; celle de cent vingt est soixante ; celle de dix-huit est neuf. Je réunis $300+60+9=369$. Le contrôle $369+369=738$ confirme que la moitié demandée est trois cent soixante-neuf.')}
CASES=[(5066,'double',12),(5065,'half',560),(5067,'half',26),(5068,'double',150),(5069,'half',300),(5070,'groups',25),(5071,'double',135),(5072,'half',486),(5073,'half',738),('nouveau-1','half',470)]
for ident,kind,n in CASES:
 if ident=='nouveau-1':
  title='Synthèse - Répartir les graines';diff='hard'
  qs=['On partage 470 graines entre deux jardiniers, en deux parts égales. Combien chacun reçoit-il ?',r'Vérifie la moitié trouvée en calculant son double.','Trouve la moitié de 472, soit deux graines de plus au total.','Trouve la moitié de 468, soit deux graines de moins au total.','Aya propose 236 pour la moitié de 470. Vérifie et corrige.']
  answers=['La moitié de 470 est 235. Chaque jardinier reçoit 235 graines.',r'$2\times235=470$.','La moitié de 472 est 236.','La moitié de 468 est 234.','La moitié correcte de 470 est 235.']
  first='Les quatre cent soixante-dix graines doivent former deux parts égales. Je sépare quatre cents graines puis soixante-dix graines. La moitié de quatre cents est deux cents et la moitié de soixante-dix est trente-cinq.'
  count=r'Chaque jardinier reçoit deux cents puis trente-cinq graines : $200+35=235$. Je vérifie $235+235=470$. Les deux parts sont égales et utilisent toutes les graines, sans objet oublié ni graine comptée deux fois.'
 else:
  title,diff,qs,answers=original(ident)
  if ident==5073:title=title.replace('Problème','Synthèse',1)
  if ident in [5071,5072]:diff='medium'
  if kind!='groups':first,count=FIRST[ident]
  if ident==5070:qs[0]=r'Calcule : $2\times25$ ; $3\times25$ ; $4\times25$.'
 if kind=='double':
  details=[('Réunir deux quantités égales','Doubler toutes les parties du nombre, puis réunir.',first,count,'Ajouter deux au lieu de prendre deux fois le nombre ne construit pas un double. Les deux collections doivent avoir la même taille et tous leurs objets doivent être comptés dans le total.'),
  ('Retrouver une part','Lire le double comme le total de deux parts égales.',f'Le total {2*n} a été obtenu avec deux quantités égales à {n}. Pour retrouver une part, je cherche donc la moitié de {2*n}. Le nombre de départ décrit une part ; le double décrit la réunion des deux.',f'Chaque part contient {n}, puisque ${n}+{n}={2*n}$. La moitié de {2*n} est donc {n}. Ce calcul revient exactement au nombre de départ et confirme le lien entre le double et la moitié.','Annoncer le total au lieu d’une part ne répond pas à la question. Une moitié ne compte qu’une seule des deux parts égales ; réunir ces parts doit redonner le total.'),
  ('Augmenter chaque part','Ajouter dix à chacune des deux quantités de départ.',f'Le nouveau nombre est {n+10}, soit dix de plus que {n}. Comme je le prends deux fois, les deux parts augmentent chacune de dix. Le total augmente donc de vingt objets, et non de dix seulement.',f'Je calcule ${n+10}+{n+10}={2*n+20}$. Le nouveau double est donc ${2}\\times{n+10}={2*n+20}$. Je contrôle avec l’ancien double : ${2*n}+20={2*n+20}$. Les deux chemins donnent la même quantité.','N’ajouter dix qu’une seule fois oublie l’augmentation de la deuxième part. Quand le nombre à doubler augmente de dix, chacune des deux copies du nombre doit augmenter de dix.'),
  ('Contrôler le nouveau double','Revenir du total aux deux parts identiques qui l’ont construit.',f'Le nouveau total vaut {2*n+20}. Il a été formé en réunissant deux parts identiques de {n+10}. Je cherche une seule de ces parts, sans ajouter ni retirer d’objet au total déjà trouvé.',f'Je vérifie ${n+10}+{n+10}={2*n+20}$. La moitié de {2*n+20} est donc {n+10}. Ce retour au nouveau nombre de départ contrôle le double calculé à la question précédente.','Reprendre l’ancienne moitié sans tenir compte du nouveau total confond deux calculs voisins. Le contrôle doit utiliser exactement la quantité de la question posée.'),
  ('Corriger une proposition','Comparer la proposition avec la réunion de deux parts égales.',f'Noé propose {2*n+1} comme double de {n}. Pour vérifier, je réunis deux quantités de {n}, exactement comme le demande le mot double. La proposition dépasse de un le total attendu.',f'Je calcule ${n}+{n}={2*n}$. Le double correct est {2*n}, et non {2*n+1}. Une quantité supplémentaire de un ne provient d’aucune des deux parts ; elle ne doit pas être ajoutée au total.','Accepter un résultat parce qu’il est proche ne suffit pas. Le double doit compter exactement deux collections identiques, sans objet ajouté et sans objet oublié.')]
 elif kind=='half':
  h=n//2
  details=[('Partager tout le total','Choisir des morceaux faciles à partager et réunir une moitié de chaque morceau.',first,count,'Faire deux parts inégales ne donne pas des moitiés, même si leur somme est correcte. Il faut vérifier à la fois l’égalité des parts et la réunion de tout le total initial.'),
  ('Doubler pour vérifier','Réunir deux exemplaires de la moitié calculée.',f'La moitié proposée est {h}. Si elle est juste, deux parts de {h} doivent utiliser exactement le total {n}. Je garde la même quantité pour chacune des deux parts et je ne rajoute aucun objet.',f'Je calcule ${h}+{h}={n}$, donc $2\\times{h}={n}$. Le total retrouvé est exactement celui de départ. La moitié {h} est ainsi vérifiée ; le résultat du double est le total, pas une nouvelle moitié.','Doubler le total au lieu de la moitié vérifie une autre situation. Il faut prendre deux fois la quantité proposée pour une part et comparer au total initial.'),
  ('Partager deux objets de plus','Ajouter un objet dans chacune des deux parts égales.',f'Le total passe de {n} à {n+2}. Deux objets sont ajoutés. Pour garder deux parts égales, je donne un objet supplémentaire à chaque part : les deux nouveaux objets sont ainsi tous utilisés.',f'Chaque moitié augmente de un : ${h}+1={h+1}$. Le contrôle donne ${h+1}+{h+1}={n+2}$. La moitié de {n+2} est donc {h+1} ; ajouter deux au total n’ajoute qu’un dans chaque part.','Ajouter les deux nouveaux objets à une seule part rendrait les parts différentes. Pour conserver un partage en deux parts égales, il faut répartir un nouvel objet dans chaque part.'),
  ('Partager deux objets de moins','Retirer un objet de chacune des deux parts égales.',f'Le total passe de {n} à {n-2}. On retire deux objets au total. En retirant un objet de chaque part, les parts gardent la même taille et leur réunion diminue exactement de deux.',f'Chaque moitié devient ${h}-1={h-1}$. Je contrôle ${h-1}+{h-1}={n-2}$. La moitié de {n-2} est donc {h-1}. Ce résultat est inférieur de un à la moitié initiale, comme le prévoit le partage.','Retirer deux objets dans chaque part en retirerait quatre au total. Les deux objets retirés de toute la collection doivent être répartis : un dans chacune des deux parts.'),
  ('Tester la proposition','Doubler la moitié proposée et comparer exactement au total demandé.',f'Aya propose {h+1} pour la moitié de {n}. Je dois tester deux parts de {h+1}. Cette proposition est plus grande de un que la moitié correcte ; ses deux parts vont donc ajouter deux objets en trop au total.',f'Le test donne ${h+1}+{h+1}={n+2}$, et non {n}. Je corrige avec ${h}+{h}={n}$. La moitié correcte est {h} ; les deux parts de cette taille utilisent exactement tous les objets de départ.','Accepter le total voisin ne vérifie pas la moitié demandée. Le double de la proposition doit retrouver exactement le nombre initial ; une différence de deux suffit à montrer l’erreur.')]
 else:
  details=[('Réunir des groupes de vingt-cinq','Ajouter vingt-cinq à chaque nouveau groupe.', 'Je compte des groupes qui possèdent tous vingt-cinq objets. Deux groupes peuvent utiliser le double de vingt-cinq. Pour trois et quatre groupes, je réunis encore une fois vingt-cinq à chaque étape, sans changer la taille des groupes.',r'Deux groupes donnent $25+25=50$. Trois groupes donnent $50+25=75$. Quatre groupes donnent $75+25=100$. On obtient donc $2\times25=50$, $3\times25=75$ et $4\times25=100$. La suite augmente toujours de vingt-cinq.', 'Ajouter un seul objet quand on ajoute un groupe confond le nombre de groupes et leur contenu. Chaque nouveau groupe doit apporter les vingt-cinq objets annoncés.'),
  ('Échanger les facteurs','Compter la même quantité avec les facteurs dans l’autre ordre.','Deux groupes de vingt-cinq donnent cinquante objets. Le même total peut être organisé en vingt-cinq paires : chaque paire contient deux objets et il y en a vingt-cinq. Le changement d’organisation conserve les objets.',r'Je calcule $25\times2=50$. Le contrôle $2\times25=50$ redonne le même total. Les deux produits décrivent des groupes différents mais la quantité de tous les objets réunis reste identique.','Croire qu’échanger les facteurs change automatiquement le total. Les groupes se réorganisent, mais on ne crée ni ne retire d’objet ; la multiplication conserve son résultat.'),
  ('Ajouter un groupe','Ajouter la taille du nouveau groupe au total initial.','Le produit initial compte deux groupes de vingt-cinq, soit cinquante objets. Le groupe supplémentaire apporte vingt-cinq objets. Le nombre de groupes devient trois et la taille de chaque groupe reste vingt-cinq.',r'Je réunis $50+25=75$. Le produit correspondant est $3\times25=75$. Le total augmente de vingt-cinq, ce qui permet de vérifier le résultat sans recompter séparément les objets des trois groupes.','Ajouter seulement un au total parce que le nombre de groupes augmente de un. Le groupe ajouté contient vingt-cinq objets : c’est cette quantité entière qui augmente le total.'),
  ('Trouver le nombre de groupes','Chercher combien de groupes de vingt-cinq reconstituent cinquante.','Le total cinquante est fixé. Le facteur manquant compte les groupes et chaque groupe possède vingt-cinq objets. Un seul groupe ne suffit pas ; deux groupes peuvent utiliser le double de vingt-cinq.',r'Deux convient puisque $2\times25=50$. Le facteur manquant est donc deux. Je remplace le trou et je relis le produit complet : deux groupes de vingt-cinq utilisent exactement les cinquante objets demandés.','Écrire cinquante dans le trou confond le total avec le nombre de groupes. Vérifier le produit après remplacement permet de s’assurer que les groupes donnent bien le total imposé.'),
  ('Retirer un groupe','Enlever tous les objets d’un groupe au total de départ.','Deux groupes de vingt-cinq contiennent cinquante objets. Si l’on retire un groupe, il reste un groupe complet de vingt-cinq objets. La quantité retirée vaut vingt-cinq et non un seul objet.',r'Je calcule $50-25=25$. Il reste $1\times25=25$ objets. En remettant le groupe retiré, $25+25=50$ redonne bien le total initial : le retrait est ainsi vérifié.','Enlever un seul objet au lieu de tout le groupe donnerait quarante-neuf. Ce total ne correspond pas au groupe restant, qui doit toujours contenir vingt-cinq objets.')]
 exercise(ident,title,diff,qs,answers,details,'- Distinguer le total et chacune des deux parts égales.\n- Doubler ou partager tous les morceaux choisis.\n- Contrôler une moitié avec son double et expliquer les résultats voisins.')
blocks=[t.replace('Observe les données du schéma. Explique comment tu comptes les groupes ou comment tu formes des paires.','Observe le schéma. Explique les parts égales, calcule puis vérifie ta réponse.') for t in blocks]
write('exercices.txt','\n\n===\n\n'.join(blocks))
file=D.parents[2]/'FILE_CE1.md';s=file.read_text(encoding='utf-8');s=re.sub(r'(\| 382 [^|]+\| )[^|]+(\|)',r'\g<1>EN COURS — Codex principal seul \2',s);file.write_text(s,encoding='utf-8')
print('382 rédigé',len((D/'cours_383.txt').read_text(encoding='utf-8')))
