from pathlib import Path
import re,json,shutil
D=Path(__file__).resolve().parent;B=D/'374_sauvegarde_avant_refonte_20261120';B.mkdir(exist_ok=True)
for n in ['cours_375.txt','fiche_313.txt','exercices.txt','etat.json']:
 if (D/n).exists() and not (B/n).exists():shutil.copy2(D/n,B/n)
def write(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('etat.json',json.dumps({'statut':'en_cours','agent':'Codex principal seul','maj':'2026-11-20'},ensure_ascii=False))
write('cours_375.txt',(D/'374_cours.txt').read_text(encoding='utf-8'))
write('fiche_313.txt',r'''Titre: Résumé : Additionner avec une stratégie

<!-- optitab:1 -->
::: objectifs
- Choisir une stratégie et garder les étapes utiles.
- Vérifier les échanges, les morceaux ajoutés et les corrections.
:::

## I. Ajouter des groupes entiers
- Six dizaines ajoutées à 234 donnent neuf dizaines en tout : $234+60=294$.
- Deux centaines ajoutées à 407 donnent $407+200=607$.
- Dix dizaines s’échangent contre une centaine : $650+70=720$.

## II. Décomposer le nombre ajouté
- Pour ajouter 132, ajouter 100, puis 30, puis 2.
- $246+100=346$, puis $346+30=376$, puis $376+2=378$.
- Utiliser chaque morceau une seule fois et garder le nouveau total.

## III. Faire un détour par une dizaine
- Pour ajouter 9, 19 ou 29, ajouter 10, 20 ou 30 puis retirer une unité.
- $246+20=266$, puis $266-1=265$ : donc $246+19=265$.
- Après avoir ajouté trop, on retire le surplus.

[IMAGE_1]

## IV. Chercher un complément et vérifier
- De 275 à 280, ajouter 5 ; de 280 à 300, ajouter 20.
- $5+20=25$, donc $275+25=300$.
- Vérifier la quantité totale ajoutée et le sens du résultat.
- Un ajout positif donne une somme plus grande que le départ.
- Si le nombre ajouté augmente de dix, la somme augmente de dix.

## V. Les pièges à éviter

::: attention Les 5 erreurs classiques
1. Ajouter six unités à la place de six dizaines : lire la valeur du nombre ajouté.
2. Juxtaposer les chiffres après un échange : dix dizaines forment une centaine.
3. Oublier un morceau de la décomposition : vérifier que tous ont été ajoutés une seule fois.
4. Ajouter encore un après un détour par vingt : l’unité en trop doit être retirée.
5. Ne garder que le dernier saut d’un complément : réunir tous les ajouts et vérifier l’addition complète.
:::''')

# Chaque paire explique le second temps de recherche et une erreur précise.
DETAILS={
4994:[
('Les ajouts représentent six dizaines, deux centaines et sept dizaines. Le dernier calcul franchit une centaine : les soixante-cinq dizaines du départ deviennent soixante-douze dizaines. Les unités gardent leur valeur.', 'Ajouter 6 au lieu de 60 donne un changement de six unités seulement. Il faut lire six dizaines ; pour le dernier calcul, les dix dizaines formées doivent être échangées contre une centaine.'),
('Les trois dizaines du départ reçoivent six dizaines et deviennent neuf dizaines. Les deux centaines et les quatre unités restent présentes. La somme se relit donc deux centaines, neuf dizaines et quatre unités.', 'Changer les quatre unités en ajoutant les six dizaines mélange les rangs de numération. Le nombre ajouté ne contient aucune unité isolée ; on conserve donc les quatre unités.'),
('La quantité ajoutée passe de soixante à soixante et un. Le départ ne change pas ; une seule unité supplémentaire entre dans le total. Le résultat doit ainsi être juste après celui obtenu avec soixante.', 'Augmenter le résultat de dix parce que le calcul précédent utilisait des dizaines ne convient pas. La nouvelle quantité contient exactement une unité de plus, et non une dizaine de plus.'),
('Entre deux centaines trente-quatre et deux centaines quatre-vingt-quatorze, seules les dizaines changent. Six dizaines ont été ajoutées. On remplace le trou par cette quantité et on retrouve le total demandé.', 'Répondre 294 confond le total à atteindre et la quantité manquante. Le trou représente ce qu’on ajoute au départ ; ajouter tout le total donnerait une somme bien trop grande.'),
('Le départ est toujours deux centaines trente-quatre. Ajouter sept dizaines au lieu de six apporte une dizaine supplémentaire. La somme précédente augmente donc de dix et franchit trois cents.', 'Conserver 294 après avoir augmenté le nombre ajouté oublie la dizaine nouvelle. Les deux calculs ont le même départ ; la différence entre leurs sommes est la différence entre les quantités ajoutées.')],
4995:[
('Dans chaque cas, on ajoute la dizaine voisine puis on retire une unité. Les détours utilisent dix, vingt et trente. Ils représentent chacun une unité de plus que la quantité demandée ; les trois corrections sont donc des retraits.', 'Garder 178, 492 ou 381 comme réponse finale oublie la correction. Ces valeurs sont les totaux intermédiaires après un ajout trop grand ; chacune doit diminuer d’une unité.'),
('Une dizaine de plus fait passer les six dizaines du départ à sept dizaines. Les huit unités restent huit unités. Ce total sert au détour de la première addition, mais ce n’est pas encore la somme avec neuf.', 'Donner directement 177 à cette question anticipe la correction. Ici la consigne demande l’ajout de dix ; on doit d’abord écrire le total avant de retirer l’unité en trop.'),
('Retirer une unité de cent soixante-dix-huit donne son prédécesseur. Cela corrige l’ajout de dix effectué à la question précédente et transforme cet ajout en un ajout de neuf.', 'Ajouter encore une unité au total intermédiaire augmente l’erreur. Puisqu’on avait ajouté dix au lieu de neuf, il faut diminuer le total d’une unité, pas l’augmenter.'),
('Le total voulu est une unité avant celui de l’ajout de dix. La quantité ajoutée doit donc être neuf. On peut vérifier par le même détour : une dizaine de plus, puis une unité de moins.', 'Écrire 10 dans le trou conduit à 178, qui dépasse le total demandé. Un complément doit satisfaire l’égalité complète, et non seulement ressembler au nombre repère utilisé pendant le calcul.'),
('Dix-neuf représente dix de plus que neuf. Au même départ, on obtient donc une somme dix plus grande. Le détour peut aussi se faire directement par vingt, suivi du retrait d’une unité.', 'Ajouter seulement une unité à la première somme confond le changement de neuf à dix-neuf avec celui de neuf à dix. Ici la quantité ajoutée gagne une dizaine entière.')],
4993:[
('Le premier ajout est volontairement trop grand d’une unité. Le retour d’une unité garde donc dix-neuf unités ajoutées en tout. On distingue bien le nombre intermédiaire, cent quatre-vingt-quinze, et le résultat final.', 'Présenter le détour comme un ajout de vingt et un inverse le sens de correction. La seconde étape retire une unité ; elle réduit l’ajout, au lieu de l’augmenter.'),
('Ajouter vingt revient à ajouter deux dizaines. Les sept dizaines du départ deviennent neuf dizaines ; les cinq unités restent. On n’effectue pas encore le retrait de l’unité en trop à cette étape.', 'Répondre 194 à l’ajout de vingt mélange les deux étapes. Cette question demande seulement le total intermédiaire ; la correction d’une unité est l’objet de la question suivante.'),
('L’unité retirée est exactement celle ajoutée en trop par le détour. Le résultat final est le nombre juste avant cent quatre-vingt-quinze. Le départ a bien augmenté de dix-neuf en tout.', 'Retirer dix au lieu d’un corrige trop fortement le détour. Vingt ne dépasse dix-neuf que d’une seule unité : c’est cette unité précise qu’il faut enlever.'),
('On cherche la quantité qui relie cent soixante-quinze à cent quatre-vingt-quatorze. Le détour a montré qu’ajouter dix-neuf conduit à ce total. On écrit la quantité ajoutée, puis on relit l’égalité.', 'Recopier 194 dans le trou utilise l’arrivée comme quantité ajoutée. Le total existe déjà à droite du signe égal ; le trou doit seulement contenir la différence à combler.'),
('Vingt-neuf est dix de plus que dix-neuf. Avec le même départ, le résultat augmente donc de dix. On peut contrôler par trente de plus puis une unité de moins ; la nouvelle somme dépasse deux cents.', 'Répondre 194 conserve l’ancienne somme malgré la dizaine ajoutée en plus. Il faut suivre le changement du deuxième nombre, même lorsque le nombre de départ reste identique.')],
4998:[
('Pour ajouter vingt-neuf, le détour par trente puis le retrait d’une unité est court. Pour ajouter neuf à quatre cent un, le détour par dix suit la même logique ; le retrait final fait apparaître une dizaine entière.', 'Oublier le retrait final donne des sommes trop grandes d’une unité. Le fait de franchir une dizaine dans le second calcul ne supprime pas la correction nécessaire.'),
('Six dizaines réunies avec trois dizaines donnent neuf dizaines. Il n’y a aucune unité isolée. Cette somme avec trente est une unité au-dessus de celle demandée avec vingt-neuf à la première question.', 'Écrire 89 répond à l’addition avec vingt-neuf. La consigne actuelle demande trente : on garde le résultat intermédiaire avant le retour d’une unité.'),
('Le prédécesseur de quatre-vingt-dix est quatre-vingt-neuf. On échange mentalement une dizaine contre dix unités pour voir les neuf unités qui restent après le retrait d’une unité.', 'Écrire 80 retire une dizaine entière au lieu d’une unité. Le passage d’une dizaine entière à son prédécesseur demande de lire tout le nombre, pas seulement de changer un chiffre au hasard.'),
('Il faut une unité de moins que les trois dizaines qui conduisent de soixante à quatre-vingt-dix. La quantité manquante est donc vingt-neuf, que l’on peut ajouter par le détour déjà expliqué.', 'Écrire 30 dans le trou atteint quatre-vingt-dix et dépasse l’arrivée d’une unité. On vérifie le complément dans l’addition complète avant de le conserver.'),
('Trente-neuf est dix de plus que vingt-neuf. La somme augmente d’une dizaine. Le détour par quarante donne cent, puis le retrait d’une unité donne le nombre juste avant cent.', 'Donner 100 garde le résultat du détour par quarante. Il reste toujours une unité ajoutée en trop ; la correction doit apparaître même lorsque le nombre repère est une centaine.')],
4996:[
('Pour atteindre soixante-dix depuis soixante-huit, deux unités suffisent. Pour atteindre trois cents depuis deux cent soixante-quinze, on ajoute cinq puis vingt. La seconde réponse réunit bien les deux morceaux.', 'Répondre seulement 20 au second complément oublie les cinq unités utilisées avant d’atteindre deux cent quatre-vingts. Le complément correspond au trajet entier jusqu’à l’arrivée.'),
('Ajouter dix augmente le nombre de dizaines d’une unité. Les huit unités restent. Ce calcul dépasse volontairement soixante-dix ; il prépare un détour dont on étudie ensuite la correction.', 'Donner 70 à cette question répond au complément recherché auparavant, mais pas à l’ajout de dix. Il faut suivre l’opération écrite : une dizaine entière est ajoutée.'),
('Le détour de dix a conduit huit unités après soixante-dix. Le retrait de huit revient au total voulu. L’ajout réellement conservé depuis soixante-huit est de deux unités.', 'Retirer une unité par habitude après tout détour ne convient pas ici. Le surplus dépend du détour choisi : pour rejoindre soixante-dix après l’ajout de dix, huit unités sont en trop.'),
('La quantité manquante a déjà été repérée en comptant les deux unités jusqu’à la dizaine suivante. La vérification consiste à les ajouter au départ et à retrouver exactement soixante-dix.', 'Écrire 8 reprend le nombre d’unités du départ au lieu de chercher celles qui manquent. Les huit unités déjà présentes ont besoin de deux unités pour former une dizaine.'),
('Douze se décompose en dix et deux. On peut ajouter dix à soixante-huit, puis deux ; ou utiliser le complément de deux jusqu’à soixante-dix, puis ajouter les dix unités restantes.', 'Écrire 70 oublie les dix autres unités de douze. Le nombre ajouté contient deux unités et une dizaine ; les deux morceaux doivent se retrouver dans le calcul.')],
4997:[
('Dans le premier calcul, les morceaux sont une centaine, trois dizaines et deux unités. Dans le second, ils sont quatre dizaines et cinq unités. Chaque total intermédiaire devient le nouveau départ de l’étape suivante.', 'Ajouter les cinq dernières unités à 378 au lieu de les ajouter au nouveau total oublie l’ajout de quarante. On poursuit depuis le total déjà obtenu, sans repartir du départ initial.'),
('Cent quarante contient une centaine et quatre dizaines. Après la centaine, on ajoute les quatre dizaines au nouveau total. Ce détour ajoute huit unités de plus que cent trente-deux.', 'Répondre 378 correspond au calcul avec cent trente-deux, pas avec cent quarante. On vérifie le nombre ajouté avant de réutiliser le résultat d’une question précédente.'),
('Le détour précédent avait ajouté cent quarante au lieu de cent trente-deux. La différence est de huit unités. Retirer ces huit unités transforme donc le total intermédiaire en somme cherchée.', 'Retirer seulement deux unités parce que cent trente-deux se termine par deux ne corrige pas le bon surplus. On compare les quantités cent quarante et cent trente-deux : huit unités sont en trop.'),
('La décomposition utilisée à la première question relie le départ au total demandé. Le trou doit contenir toute la quantité ajoutée : une centaine, trois dizaines et deux unités.', 'Écrire 32 oublie la centaine ajoutée. Pour vérifier un complément à trois chiffres, il faut tenir compte de tous les rangs de numération, et pas seulement des dizaines et des unités.'),
('Cent quarante-deux représente dix de plus que cent trente-deux. Le départ restant le même, la nouvelle somme augmente de dix. On peut aussi décomposer directement en une centaine, quatre dizaines et deux unités.', 'Augmenter seulement le chiffre des unités ne représente pas l’ajout d’une dizaine. Le changement du deuxième nombre est de dix ; le résultat doit gagner la même quantité.')],
4999:[
('Recevoir des cahiers augmente le stock de l’école. L’opération réunit le stock initial et la livraison. Les huit dizaines reçues peuvent faire changer la centaine ; on garde les sept unités du départ.', 'Soustraire la livraison ferait diminuer le stock alors que l’école reçoit des cahiers. Le sens de la situation doit être choisi avant le calcul, puis la réponse doit préciser l’unité.'),
('Les huit dizaines de la livraison rejoignent les dizaines du stock initial. On effectue l’échange nécessaire quand dix dizaines sont réunies. La somme est la même qu’à la première question, ici sans phrase de problème.', 'Ajouter seulement huit cahiers transforme huit dizaines en huit unités. Le nombre quatre-vingts doit être lu comme huit groupes de dix cahiers avant de calculer.'),
('Une livraison de quatre-vingt-un cahiers contient un cahier de plus que celle de quatre-vingts. Le stock de départ est identique. Le nouveau stock gagne donc exactement une unité.', 'Ajouter dix au stock précédent ne suit pas la modification annoncée. La livraison a augmenté d’un cahier seulement ; le stock final augmente de la même petite quantité.'),
('La quantité manquante représente la livraison, pas le stock final. On sait que l’ajout de huit dizaines relie le stock initial au total demandé. La vérification consiste à refaire cette réunion.', 'Écrire 367 dans le trou confond les cahiers reçus et tous les cahiers disponibles. Le stock initial est déjà compté à gauche ; le trou contient seulement les nouveaux cahiers.'),
('La livraison gagne une dizaine par rapport aux quatre-vingts cahiers initiaux. Sans changer le stock de départ, le stock final gagne lui aussi dix cahiers. On conserve l’unité de comptage dans la lecture du résultat.', 'Réutiliser 367 malgré la livraison plus grande oublie les dix cahiers supplémentaires. Une même quantité de départ ne donne pas le même total si l’on ajoute une quantité différente.')],
5001:[
('Lina a bien choisi trente comme nombre repère, mais son dernier ajout va dans le mauvais sens. Vingt-neuf est une unité avant trente. On doit donc remplacer son dernier ajout par le retrait d’une unité.', 'Valider le résultat parce que le détour par trente est bien choisi oublie la seconde étape. Une méthode comporte l’ajout repère et sa correction ; les deux doivent convenir.'),
('Ajouter trois dizaines au départ donne le total intermédiaire du détour. Les sept unités restent sept unités. Ce résultat dépasse d’une unité la somme avec vingt-neuf.', 'Donner 356 à la question sur l’ajout de trente effectue déjà la correction. On distingue le résultat intermédiaire demandé ici et la somme avec vingt-neuf qui vient après.'),
('Le total intermédiaire perd une unité et devient son prédécesseur. Cet unique retrait corrige exactement le surplus du détour par trente. Il ne faut pas reprendre le calcul depuis le départ.', 'Ajouter une unité comme Lina conduit à un total encore plus grand. Le mot « trop » dans l’explication impose ici de retirer ; le surplus ne peut pas se corriger en augmentant la somme.'),
('Le complément est la quantité réellement ajoutée après correction, soit vingt-neuf. Le nombre repère trente a seulement aidé au calcul ; il ne remplace pas la quantité demandée dans l’égalité finale.', 'Mettre 30 dans le trou confond le détour et l’ajout final. Le détour conduit une unité trop loin ; seul vingt-neuf permet d’atteindre exactement le total écrit à droite.'),
('Trente-neuf est dix de plus que vingt-neuf. Avec le même départ, on obtient une somme supérieure de dix. Le détour par quarante suivi du retrait d’une unité donne un autre contrôle.', 'Corriger encore une fois la somme finale de la première question retire une unité de trop. On part d’un résultat déjà corrigé pour comparer les quantités ajoutées.')],
5000:[
('La bibliothèque possédait les livres de départ avant la livraison. Recevoir dix-neuf livres augmente ce stock. Le détour par vingt demande ensuite un retrait d’une unité pour ne compter que les livres réellement reçus.', 'Donner 476 garde le stock après une livraison de vingt livres. L’énoncé en annonce dix-neuf ; il faut retirer le livre ajouté en trop par le détour.'),
('Deux dizaines de plus augmentent les cinq dizaines du départ en sept dizaines. Les six unités restent présentes. Ce total intermédiaire sert à calculer l’arrivée après dix-neuf livres.', 'Répondre 475 anticipe le retrait d’une unité. La question demande l’ajout de vingt, donc le total avant la correction liée à la livraison de dix-neuf.'),
('Le retrait d’un livre corrige la livraison fictive de vingt livres. Le nombre obtenu est juste avant quatre cent soixante-seize. On retrouve ainsi le stock réellement disponible dans le problème.', 'Retirer une dizaine enlève dix livres alors qu’un seul était en trop. La différence entre dix-neuf et vingt est une unité ; la correction doit avoir cette taille.'),
('Le nombre cherché représente les livres livrés. Le calcul du problème montre que dix-neuf livres relient le stock initial au stock final. On remplace le trou par la livraison et on vérifie la somme.', 'Écrire 475 dans le trou additionne le stock final au stock initial. La livraison et le stock après livraison sont deux quantités différentes qu’il faut nommer.'),
('Vingt-neuf livres représentent dix livres de plus que dix-neuf. Le stock final augmente donc d’une dizaine. On peut contrôler en ajoutant trente au stock initial, puis en retirant un livre.', 'Garder l’ancienne réponse parce que le stock initial est identique oublie la livraison plus grande. Le résultat doit suivre les dix livres ajoutés en plus.')]
}
ORDER=[4994,4995,4993,4998,4996,4997,4999,5001,5000]
blocks={int(re.search(r'^Id: (\d+)',b,re.M)[1]):b for b in (B/'exercices.txt').read_text(encoding='utf-8').split('\n===\n') if 'Id:' in b}
out=[]
for k,ident in enumerate(ORDER,1):
 b=blocks[ident];title=re.search(r'^=== (.+)',b,re.M)[1]
 if ident==5000:title='Synthèse - Recevoir des livres'
 typ=title.split(' - ')[0];diff='easy' if k<=3 else 'hard' if k>=9 else 'medium'
 en=b.split('Énoncé:')[1].split('Étapes:')[0].strip();en=re.sub(r'\[IMAGE_\d+\]','',en)
 en=en.replace('Travaille les calculs suivants et garde les étapes utiles pour expliquer tes réponses.','Garde une trace des étapes utiles. Les questions 2 à 5 reprennent le nombre de départ du premier calcul ; elles changent la quantité ajoutée ou cherchent un complément.')
 if ident==4993:en=en.replace('Explique les deux étapes de ce calcul.','Explique comment ajouter 19 à 175 par un détour : ajouter 20 puis retirer 1. Calcule la somme.')
 en=en.replace('Que donne la même addition avec une unité de plus dans le nombre ajouté ?', {4994:'Calcule $234+61$ : le nombre ajouté gagne une unité.',4999:'Calcule $287+81$ : la livraison contient un cahier de plus.'}.get(ident,'Que donne la même addition avec une unité de plus dans le nombre ajouté ?'))
 en=en.replace('68 + … = 70 ; 275 + … = 300',r'$68+\ldots=70$ ; $275+\ldots=300$')
 p=re.search(r'^1\. ',en,re.M).start();en=en[:p]+'[IMAGE_1]\n\n'+en[p:]
 et=b.split('Étapes:')[1].split('Solution:')[0];secs=re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]
 t=f'=== {title}\nId: {ident}\nDifficulté: {diff}\n\nÉnoncé:\n{en}\n\nÉtapes:\n<!-- optitab:1 -->\n';results=[]
 for j,sec in enumerate(secs,1):
  def get(kind):return re.search(r'::: '+kind+r'[^\n]*\n(.*?)\n:::',sec,re.S)[1].strip()
  method,a,res=get('methode'),get('etape'),get('resultat');detail,error=DETAILS[ident][j-1]
  # Retirer les répétitions et décompositions tautologiques de l’ancien lot.
  a=re.sub(r'Je décompose (\d+) : \$\1=\1\$\.\s*','',a)
  a=re.sub(r'Je conclus : [^\n]+\n?','',a).strip()
  a=re.sub(r'Je sépare le retrait (\d+) en centaines, dizaines et unités : \$\1=\1\$\.\s*','',a)
  if ident==4996 and j==1:a=r'Pour atteindre 70 depuis 68, on ajoute deux unités : $68+2=70$. Depuis 275, on rejoint 280 avec cinq unités : $275+5=280$. Il reste vingt unités jusqu’à 300 : $280+20=300$. On réunit les ajouts : $5+20=25$.'
  if j==4:
   addends={4994:(234,60,294),4995:(168,9,177),4993:(175,19,194),4998:(60,29,89),4996:(68,2,70),4997:(246,132,378),4999:(287,80,367),5001:(327,29,356),5000:(456,19,475)}
   start,missing,total=addends[ident]
   method='Chercher la quantité à ajouter pour rejoindre le total, puis vérifier l’addition complète.'
   a=f'On part de {start} pour atteindre {total}. Les étapes des questions précédentes montrent qu’il faut ajouter {missing}. On vérifie en remplaçant le trou : ${start}+{missing}={total}$.'
  head=['Choisir et effectuer le calcul','Calculer une étape repère','Suivre la transformation','Trouver la quantité manquante','Calculer avec dix de plus'][j-1]
  if j==1:method='Lire les nombres, choisir des morceaux faciles ou un détour, puis expliquer chaque transformation.'
  if j==2:method='Lire la quantité ajoutée en dizaines ou centaines, puis effectuer cet ajout sans anticiper une autre étape.'
  if j==3:method='Suivre la transformation demandée et vérifier sa taille : une unité de plus ou le retrait du surplus indiqué.'
  if j==5:method='Comparer le nouveau nombre ajouté au précédent : dix de plus au même départ donnent dix de plus dans la somme.'
  t+=f'\n## Question {j} : {head}\n\n::: methode\n{method}\n:::\n\n::: etape Calculer\n{a}\n:::\n\n::: etape Vérifier et expliquer\n{detail}\n:::\n'
  if j==1:t+='\n[IMAGE_2]\n'
  t+=f'\n::: resultat\n{res}\n:::\n\n::: attention Erreur fréquente\n{error}\n:::\n';results.append(res)
 t+='\n::: retenir\n- Lire la quantité ajoutée et garder la valeur des dizaines et des centaines.\n- Utiliser chaque morceau une seule fois ; après un détour trop grand, retirer le surplus.\n:::\n\nSolution:\n<!-- optitab:1 -->\n'
 t+='\n'.join(f'{j}. {r}' for j,r in enumerate(results,1))+'\n\n===\n';out.append(t)

Q=[
('Ajouter par décomposition','Une association possède 238 cartes et en reçoit 47. Combien en possède-t-elle ensuite ?', 'Décomposer quarante-sept en quarante et sept, puis ajouter les deux morceaux au stock de départ.',r'On ajoute les quatre dizaines : $238+40=278$. On ajoute les sept unités : $278+7=285$.','Les sept unités franchissent deux cent quatre-vingts : deux unités y conduisent, puis cinq unités restent. On a ajouté en tout quatre dizaines et sept unités ; la somme compte toutes les cartes après réception.','L’association possède maintenant 285 cartes.','S’arrêter à 278 oublie les sept unités de la livraison. La décomposition contient deux morceaux ; les deux doivent être ajoutés avant de répondre.'),
('Changer la livraison','La livraison contient finalement 57 cartes. Quel est le nouveau total ?', 'Comparer les deux livraisons : cinquante-sept contient dix cartes de plus que quarante-sept.',r'La première somme est 285. La livraison gagne une dizaine : $285+10=295$.','Le stock initial reste deux cent trente-huit cartes. Seule la livraison change ; le total gagne donc la même dizaine. On peut aussi ajouter cinquante puis sept au stock initial pour contrôler.','Le nouveau total est 295 cartes.','Reprendre 285 conserve l’ancienne livraison. Le départ identique ne suffit pas pour garder le même total : dix cartes supplémentaires sont arrivées.'),
('Faire un détour','Calcule 238 + 29 avec un détour par trente.', 'Ajouter trente, puis retirer l’unité ajoutée en trop.',r'$238+30=268$, puis $268-1=267$.','Vingt-neuf est une unité avant trente. Le total intermédiaire est donc une unité trop grand. Le retrait ne change pas toute la dizaine ajoutée ; il corrige seulement l’unité de surplus.',r'$238+29=267$.','Ajouter un après le détour donnerait un ajout de trente et un. Après avoir ajouté trop, il faut retirer l’unité en trop pour conserver un ajout de vingt-neuf.'),
('Chercher un complément','Combien de cartes faut-il ajouter à 238 pour atteindre 300 ?', 'Rejoindre d’abord deux cent quarante, puis trois cents, et réunir les petits ajouts.',r'$238+2=240$, puis $240+60=300$. On réunit les ajouts : $2+60=62$.','Le complément est la quantité ajoutée pendant tout le trajet. Deux unités permettent d’atteindre la dizaine voisine ; six dizaines permettent ensuite d’atteindre trois cents. Aucun des deux morceaux ne doit être oublié.','Il faut ajouter 62 cartes.','Répondre 60 ne garde que le dernier saut et oublie les deux unités du début. Le complément contient les deux unités et les six dizaines, soit soixante-deux cartes.'),
('Corriger une proposition','Noé écrit : pour ajouter 29, j’ajoute 30 puis encore 1. Explique son erreur et donne la bonne somme avec 238.', 'Comparer la quantité réellement ajoutée à celle qui était demandée, puis corriger le sens du dernier geste.',r'Noé ajoute en tout $30+1=31$. La bonne correction est $268-1=267$.','Trente dépasse déjà vingt-neuf d’une unité. L’ajout final de Noé éloigne encore le total de la bonne réponse : son résultat dépasse celle-ci de deux unités. Il faut donc remplacer le dernier ajout par un retrait.',r'Il faut retirer 1 après le détour : $238+29=267$.','Dire seulement que Noé a mal calculé ne repère pas l’erreur de méthode. Son ajout de trente est utile ; c’est le sens de la correction finale qu’il faut modifier.')]
t='=== Synthèse - Les cartes de l’association\nId: nouveau-1\nDifficulté: hard\n\nÉnoncé:\n<!-- optitab:1 -->\nChaque question repart du stock initial de 238 cartes. Les livraisons des différentes questions sont des situations séparées.\n\n[IMAGE_1]\n\n'
t+='\n'.join(f'{j}. {q[1]}' for j,q in enumerate(Q,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
for j,(head,en,method,a,detail,res,error) in enumerate(Q,1):
 t+=f'\n## Question {j} : {head}\n\n::: methode\n{method}\n:::\n\n::: etape Calculer\n{a}\n:::\n\n::: etape Vérifier et expliquer\n{detail}\n:::\n'
 if j==1:t+='\n[IMAGE_2]\n'
 t+=f'\n::: resultat\n{res}\n:::\n\n::: attention Erreur fréquente\n{error}\n:::\n'
t+='\n::: retenir\n- Choisir la décomposition, le détour ou le complément selon les nombres.\n- Nommer les quantités du problème et contrôler chaque morceau ajouté.\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{j}. {q[5]}' for j,q in enumerate(Q,1))+'\n\n===\n';out.append(t)
write('exercices.txt','\n'.join(out));write('exercices_retires.txt','# Aucun exercice retiré.\n')
print('Cours',len((D/'cours_375.txt').read_text(encoding='utf-8')),'caractères ; dix exercices.')
