# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json,importlib.util
from collections import Counter
_liens=json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel,_logique in _liens.items():EXOS=re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique,EXOS,flags=re.M)
TOUT=COURS+FICHE+EXOS
TYPES_ATTENDUS=['Découverte']*3+['Entraînement']*3+['Problème']*2+['Synthèse']*2
IDS=['5228','5229','5227','5230','5231','5232','5235','5234','5233','nouveau-1']
TA='| Choix | Effectif |\n|---|---|\n| Lecture | 4 |\n| Dessin | 3 |\n| Ballon | 5 |'
TF='| Choix | Effectif |\n|---|---|\n| Pomme | 6 |\n| Poire | 4 |\n| Banane | 3 |'
PERSONAL='Un relevé personnel de 6 à 12 marques, une par personne. Exemple fourni :\n\n| Choix | Marques |\n|---|---|\n| Lecture | I I I I |\n| Dessin | I I I |\n| Ballon | I I I I I |'
ANSWER=[
[TA,'12 personnes.','Barres de hauteurs 4, 3, 5, dans l’ordre des choix.','Ballon : 5 réponses.','2 réponses.'],
[TA,'12 personnes.','Barres de hauteurs 4, 3, 5, dans l’ordre des choix.','Ballon : 5 réponses.','2 réponses.'],
[PERSONAL,'12 personnes.','Barres de hauteurs 4, 3, 5, dans l’ordre des choix.','Ballon : 5 réponses.','2 réponses.'],
['Ballon : 5 réponses.','12 personnes.','Barres de hauteurs 4, 3, 5, dans l’ordre des choix.','Non : Dessin a 3 réponses et Lecture 4.','2 réponses.'],
[TA,'12 personnes.','Barres de hauteurs 4, 3, 5, dans l’ordre des choix.','Ballon : 5 réponses.','Non : il doit y avoir 12 cases coloriées, il manque 1 case.'],
['Lui demander de choisir une seule activité ; compter ensuite une seule réponse.','12 personnes.','Barres de hauteurs 4, 3, 5, dans l’ordre des choix.','Ballon : 5 réponses.','Lecture : 5 ; Dessin : 3 ; Ballon : 5 ; total : 13.'],
['La hauteur 6 représente les 6 personnes qui ont choisi Pomme.','13 personnes.','Barres de hauteurs 6, 4, 3, dans l’ordre des choix.','Pomme : 6 réponses.','3 réponses.'],
[TF,'13 personnes.','Barres de hauteurs 6, 4, 3, dans l’ordre des choix.','Pomme : 6 réponses.','Pomme : 6 ; Poire : 4 ; Banane : 3 ; total : 13.'],
['Quel fruit préfères-tu : pomme, poire ou banane ?','13 personnes.','Barres de hauteurs 6, 4, 3, dans l’ordre des choix.','Pomme : 6 réponses.','3 réponses.'],
['À pied : 4 ; Vélo : 0 ; Bus : 4.','8 élèves.','Barres de hauteurs 4, 0, 4, dans l’ordre des choix.','À pied et Bus : 4 réponses chacun.','Aucun des huit élèves interrogés n’a choisi Vélo.']]
raw=['Lecture','Ballon','Dessin','Ballon','Lecture','Dessin','Lecture','Ballon','Dessin','Ballon','Lecture','Ballon'];counts=Counter(raw)
ok(counts=={'Lecture':4,'Dessin':3,'Ballon':5},'dénombrement indépendant des réponses brutes')
blocks=[b for b in EXOS.split('\n===\n') if 'Id:' in b]
ok([re.search(r'^Id: (\S+)',b,re.M)[1] for b in blocks]==IDS,'identifiants et ordre pédagogique')
for k,b in enumerate(blocks):
 en=b.split('Énoncé:')[1].split('Étapes:')[0];et=b.split('Étapes:')[1].split('Solution:')[0];sol=b.split('Solution:')[1]
 a=re.findall(r'::: resultat\n(.*?)\n:::',et,re.S);s=[v.strip() for v in re.findall(r'^\d+\. (.*?)(?=^\d+\. |\Z)',sol,re.M|re.S)]
 ok(a==ANSWER[k],IDS[k]+' cinq réponses indépendantes');ok(a==s,IDS[k]+' résultats identiques solutions multilignes')
 ok(len(re.findall(r'^\d+\. ',en,re.M))==5,IDS[k]+' cinq questions')
 secs=re.split(r'^## Question \d+ : ',et,flags=re.M)[1:]
 for sec in secs:ok(sec.count('::: etape ')==2 and '::: attention Erreur fréquente' in sec,IDS[k]+' détail par question')
 ok('[IMAGE_2]' in secs[4 if k==5 else 2],IDS[k]+' image dans question utile')
 if k<6:ok(', '.join(raw)+'.' in en,IDS[k]+' même liste de douze réponses')
 if k==5:ok('douze réponses validées initiales' in en,'treizième réponse distinguée du relevé initial')
meta=json.loads((ICI/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
meta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]
ok({str(e['id']) for e in meta['exercices']}==set(IDS)-{'nouveau-1'},'anciens identifiants conservés')
from sympy import sympify
for f in re.findall(r'(?<!\$)\$(?!\$)(.*?)\$(?!\$)',TOUT,re.S):
 parts=f.split('=');ok(len(parts)==2,'égalité du texte')
 if len(parts)==2:egal(float(sympify(parts[0]))-float(sympify(parts[1])),0,8,'calcul indépendant '+f)
EXPECTED={'activites':(['Lecture','Dessin','Ballon'],[4,3,5]),'fruits':(['Pomme','Poire','Banane'],[6,4,3]),'ajout':(['Lecture','Dessin','Ballon'],[5,3,5]),'zero':(['À pied','Vélo','Bus'],[4,0,4])}
for key,(names,values) in EXPECTED.items():
 egal(sum(values),{'activites':12,'fruits':13,'ajout':13,'zero':8}[key],0,key+' total')
 egal(max(values)-min(values),{'activites':2,'fruits':3,'ajout':2,'zero':4}[key],0,key+' écart extrêmes')
ok([n for n,v in zip(*EXPECTED['zero']) if v==4]==['À pied','Bus'],'deux choix plus fréquents à égalité')
ok([n for n,v in zip(*EXPECTED['ajout']) if v==5]==['Lecture','Ballon'],'égalité après nouvelle réponse')
egal(12-11,1,0,'case manquante');egal(4+1,5,0,'nouvelle réponse Lecture')
sp=importlib.util.spec_from_file_location('f400',ICI/'figures/figures.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
ok(F.RAW==raw,'données brutes figures identiques au relevé')
ok(len(F.FIGURES)==25,'25 figures')
for name,d in F.SPECS.items():
 code=F.FIGURES[name];names,values=EXPECTED[d['key']]
 if d['type']=='chart':
  ok((d['names'],d['values'])==(names,values),name+' catégories et effectifs indépendants')
  ok(d['unit']==1 and d['limit']==7 and d['xs']==[1.2,3.4,5.6] and d['width']==.96,name+' échelle et largeur communes')
  for y in range(8):ok(f'(0,{y})--(6.7,{y})' in code,name+' graduation un en un '+str(y))
  ok('(0,0)--(0,7.6)' in code and '(0,0)--(6.7,0)' in code,name+' origine zéro commune')
  for x,n,v in zip(d['xs'],names,values):
   ok(F.label(x,-1,n,F.B,11) in code,name+' nom à sa place')
   rect=f'({x-.48},0) rectangle ({x+.48},{v})'
   if d['cor']:
    if v:ok(rect in code,name+' hauteur exacte depuis zéro')
    else:ok(rect not in code,name+' zéro sans fausse case coloriée')
    ok(F.label(x,v+.5,str(v),F.G,11) in code,name+' effectif annoté au sommet')
   else:ok('rectangle' not in code and 'otGreenDark' not in code,name+' barres laissées à construire')
 elif d['type']=='table':
  ok((d['names'],d['values'])==(names,values),name+' données tableau')
  for k,(n,v) in enumerate(zip(names,values)):
   y=-.4-1.3*k;ok(F.label(0,y,n,F.B,11) in code,name+' nom ligne')
   ok(F.label(3,y,str(v) if d['cor'] else '?',F.G if d['cor'] else F.B,11) in code,name+' nombre même ligne ou à compléter')
 elif d['type']=='tally':
  ok([(r['name'],r['count']) for r in d['rows']]==list(zip(names,values)),name+' marques attendues')
  for row in d['rows']:
   for j in range(row['count']):
    x=1+.45*j;y=row['y'];segment=f'({x},{y-.23})--({x},{y+.23})'
    ok((segment in code)==d['cor'],name+' marques seules dans relevé complété')
 else:ok(False,name+' type reconnu')
 if d['cor']:ok(F.G in code,name+' annotations vertes')
ok(F.SPECS['ex6_cor']['key']=='ajout','figure ajout uniquement après treizième réponse')
ok(len(COURS)>=14000 and COURS.count('[IMAGE_')==4,'cours complet')
ok(FICHE.count('[IMAGE_')==1 and 'Les 5 erreurs classiques' in FICHE,'fiche complète')
