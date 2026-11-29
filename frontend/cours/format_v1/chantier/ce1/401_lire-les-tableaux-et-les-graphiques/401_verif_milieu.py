# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json,importlib.util
_liens=json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel,_logique in _liens.items():EXOS=re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique,EXOS,flags=re.M)
TOUT=COURS+FICHE+EXOS
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
IDS=['5238','5236','5237','5241','5240','5239','5243','5244','5242','nouveau-1']
ANSWER=[['Mardi, avec 2 élèves de plus.','13 élèves.','17 élèves.','7 élèves.','4 élèves.'],['7 élèves.','13 élèves.','17 élèves.','Mardi, avec 2 élèves de plus.','4 élèves.'],['13 élèves.','7 élèves.','17 élèves.','Mardi, avec 2 élèves de plus.','4 élèves.'],['3 votes.','13 personnes.','Ballon : 6 votes ; Dessin : 3 votes.','4 votes.','15 votes.'],['13 personnes.','Ballon : 6 votes ; Dessin : 3 votes.','3 votes.','4 votes.','15 votes.'],['Ballon : 6 votes ; Dessin : 3 votes.','13 personnes.','3 votes.','4 votes.','15 votes.'],['Il manque les noms des choix sous les barres.','13 personnes.','3 votes.','4 votes.','15 votes.'],['Combien d’élèves viennent à vélo lundi ? 5 élèves.','Combien viennent à pied ou à vélo mardi ? 17 élèves.','17 élèves.','Mardi, avec 2 élèves de plus.','4 élèves.'],['17 élèves.','13 élèves.','7 élèves.','Mardi, avec 2 élèves de plus.','4 élèves.'],['5 élèves.','4 élèves.','7 élèves.','7 élèves.','Équipe B, avec 2 élèves de plus.']]
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok([re.search(r'^Id: (\S+)',b,re.M)[1] for b in blocks]==IDS,'identifiants et ordre pédagogique')
for k,b in enumerate(blocks):
 en=b.split('Énoncé:')[1].split('Étapes:')[0];et=b.split('Étapes:')[1].split('Solution:')[0]
 a=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S);sol=re.findall(r'^\d+\. (.*)',b.split('Solution:')[1],re.M)
 ok(a==ANSWER[k],IDS[k]+' cinq réponses indépendantes');ok(a==sol,IDS[k]+' solutions identiques')
 ok(len(re.findall(r'^\d+\. ',en,re.M))==5,IDS[k]+' cinq questions')
 secs=re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]
 for sec in secs:ok(sec.count('::: etape ')==2 and '::: attention Erreur fréquente' in sec,IDS[k]+' raisonnement complet')
 iq=4 if k==9 else 5 if k in [0,1,2,7,8] else 3
 ok('[IMAGE_2]' in secs[iq-1],IDS[k]+' figure à la question utile')
 if k in [0,1,2,7,8]:
  ok('| À pied | 8 | 10 |' in en and '| À vélo | 5 | 7 |' in en,IDS[k]+' valeurs originales du tableau')
  ok('autres modes éventuels ne sont pas donnés' in en,IDS[k]+' portée du total précisée')
 if k in [3,4,5,6]:ok('Une seule réponse est comptée par personne.' in en and 'vote initial' in en,IDS[k]+' règle vote et ajout distingués')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(IDS)-{'nouveau-1'},'anciens identifiants conservés')
from sympy import sympify
for f in re.findall(r'(?<!\$)\$(?!\$)(.*?)\$(?!\$)',TOUT,re.S):
 parts=f.split('=');ok(len(parts)==2,'égalité vérifiable du texte')
 if len(parts)==2:egal(float(sympify(parts[0]))-float(sympify(parts[1])),0,8,'recalcul '+f)
transport=[[8,10],[5,7]];books=[[3,5],[4,2]];votes=[4,3,6];updated=[4,5,6]
egal(transport[1][1],7,0,'vélo mardi');egal(sum(row[0] for row in transport),13,0,'total lundi');egal(sum(row[1] for row in transport),17,0,'total mardi')
egal(transport[1][1]-transport[1][0],2,0,'écart vélo');egal(sum(row[1]-row[0] for row in transport),4,0,'écart des totaux')
egal(sum(votes),13,0,'nombre de votants');egal(votes[2]-votes[1],3,0,'écart des jeux');egal(votes[0],4,0,'Lecture')
egal(sum(updated),15,0,'nouveau total');ok(updated==[votes[0],votes[1]+2,votes[2]],'seule catégorie Dessin changée')
ok(max(votes)==votes[2]==6 and max(updated)==updated[2]==6,'Ballon reste plus fréquent')
egal(books[0][1],5,0,'BD B');egal(books[1][0],4,0,'Albums A')
for j in range(2):egal(sum(row[j] for row in books),7,0,'effectif équipe '+str(j))
egal(sum(map(sum,books)),14,0,'quatorze élèves distincts');egal(books[0][1]-books[0][0],2,0,'écart BD')
sp=importlib.util.spec_from_file_location('f401',ICI/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
ok(len(F.FIGURES)==25,'25 figures')
for name,d in F.SPECS.items():
 code=F.FIGURES[name];cor=d['cor']
 if d['type']=='chart':
  expected=updated if d['key']=='ajout' else votes
  ok(d['names']==['Lecture','Dessin','Ballon'] and d['values']==expected,name+' valeurs indépendantes')
  ok(d['unit']==1 and d['limit']==7 and d['xs']==[1.2,3.4,5.6] and d['width']==.96,name+' échelle et largeur communes')
  for y in range(8):ok(f'(0,{y})--(6.7,{y})' in code,name+' graduations un en un')
  ok('(0,0)--(0,7.6)' in code and '(0,0)--(6.7,0)' in code,name+' zéro commun')
  for x,n,v in zip(d['xs'],d['names'],expected):
   ok(f'({x-.48},0) rectangle ({x+.48},{v})' in code,name+' barre de donnée réellement tracée')
   ok(F.label(x,-1,n,F.B,11) in code,name+' bon nom sous bonne barre')
   annotation=F.label(x,v+.5,str(v),F.G,11)
   ok((annotation in code)==cor,name+' valeurs annotées seulement au corrigé')
  if not cor:ok('otGreenDark' not in code,name+' données seules sans réponse annotée')
 elif d['type']=='double':
  book=d['key']=='livres';expected=books if book else transport;rows=['BD','Albums'] if book else ['À pied','À vélo'];cols=['Équipe A','Équipe B'] if book else ['Lundi','Mardi'];target=(0,1) if book else (1,1)
  ok(d['values']==expected and d['rows']==rows and d['columns']==cols,name+' double entrée exacte')
  ok(d['xs']==[0,2.5] and d['ys']==[1,-.5] and d['target']==target,name+' positions et cible indépendantes')
  for j,col in enumerate(cols):ok(F.label([0,2.5][j],2.5,col,F.B,11) in code,name+' en-tête colonne')
  for i,row in enumerate(rows):
   y=[1,-.5][i];ok(F.label(-2.5,y,row,F.B,11) in code,name+' en-tête ligne')
   for j,v in enumerate(expected[i]):
    colour=F.G if cor and (i,j)==target else F.B
    ok(F.label([0,2.5][j],y,str(v),colour,11) in code,name+' bonne valeur dans vraie case')
  if cor:
   i,j=target;x=[0,2.5][j];y=[1,-.5][i]
   ok(f'({x-1.25},{y-.75}) rectangle ({x+1.25},{y+.75})' in code,name+' mise en évidence exacte sans déplacer les nombres')
  else:ok('otGreenDark' not in code and 'Écart des totaux' not in code,name+' données seules sans résultat')
 else:ok(False,name+' type reconnu')
 if cor:ok(F.G in code,name+' correction verte')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours complet')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche complète')
ok('pas connaître le nombre d’élèves différents' in COURS,'ne pas additionner deux jours comme personnes distinctes')
