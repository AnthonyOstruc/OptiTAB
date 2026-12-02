from pathlib import Path
import hashlib,importlib.util,json,re,math
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig325',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
R=sp.Rational;N=0
def eq(a,b,m):
 global N
 assert a==b,(m,a,b)
 N+=1
def M(h,m=0):return h*60+m
for h,m,total in [(2,10,130),(2,25,145),(2,35,155),(3,5,185),(1,25,85),(1,40,100),(2,45,165),(1,28,88),(2,16,136),(1,45,105)]:eq(M(h,m),total,'conversion en minutes');eq(divmod(total,60),(h,m),'conversion inverse')
for a,d,b in [(M(10,25),50,M(11,15)),(M(12,25),40,M(13,5)),(M(7,45),95,M(9,20)),(M(7,46),88,M(9,14)),(M(9,14),48,M(10,2)),(M(8,23),37,M(9)),(M(9),10,M(9,10)),(M(8,35),37,M(9,12)),(M(14,50),105,M(16,35)),(M(16,35),15,M(16,50)),(M(23,45),25,M(24,10)),(M(23,40),35,M(24,15))]:eq(a+d,b,'départ plus durée');eq(b-a,d,'durée écoulée');eq(b-d,a,'retour au départ')
eq(M(11,37)-M(8,52),165,'durée entre deux cadrans');eq(8+120+37,165,'paliers durée');eq(170-165,5,'proposition trop longue');eq(55+45,100,'durées successives');eq(100-85,15,'écart de durées');eq(85+15,100,'contrôle écart');eq(60//4,15,'quart');eq(60//2,30,'demi-heure');eq(3*15,45,'trois quarts');eq(24+4,28,'jour et heures');eq(divmod(52,24),(2,4),'heures en jours');eq(60-40,20,'jusqu’à minuit');eq(35-20,15,'après minuit');eq(divmod(M(24,15),1440),(1,15),'lendemain à 00 h 15');eq(M(16,50)>M(16,45),True,'bus manqué');eq(M(9,12)>M(9,10),True,'rendez-vous en retard')
bus=list(range(M(7,10),M(8,30)+1,20));eq(bus,[430,450,470,490,510],'planning réel');eq(len(bus),5,'départs');eq(len(bus)-1,4,'intervalles');eq(bus[-1]-bus[0],80,'durée premier-dernier');eq(min(v for v in bus if v>=M(7,42)),M(7,50),'prochain bus');eq(M(7,50)-M(7,42),8,'attente')
np=r'\\node\[text=([^]]+)\] at \(([-\d.]+),([-\d.]+)\) \{(.*?)\};'
lp=r'\\draw\[([^,]+),line width=.85pt([^]]*)\] \(([-\d.]+),([-\d.]+)\)--\(([-\d.]+),([-\d.]+)\);'
hp=r'\\draw\[([^,]+),line width=(1.4|1.05)pt,->\] \(([-\d.]+),([-\d.]+)\)--\(([-\d.]+),([-\d.]+)\);'
rp=r'\\draw\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);'
def nodes(k):return [(c,float(x),float(y),t) for c,x,y,t in re.findall(np,f.FIGURES[k])]
def lines(k):return [(c,opt,*map(float,[x,y,xx,yy])) for c,opt,x,y,xx,yy in re.findall(lp,f.FIGURES[k])]
def rects(k):return [(c,*map(float,[x,y,xx,yy])) for c,x,y,xx,yy in re.findall(rp,f.FIGURES[k])]
for k,expected in [('cours_lire',[(0,0,6,35)]),('cours_placer',[(0,0,14,40)]),('lire_enonce',[(0,0,9,25)]),('lire_corrige',[(0,0,9,25)]),('placer_corrige',[(0,0,17,50)]),('duree_enonce',[(0,3,8,52),(0,-2.5,11,37)])]:
 hands=[(c,w,*map(float,[x,y,xx,yy])) for c,w,x,y,xx,yy in re.findall(hp,f.FIGURES[k])];eq(len(hands),2*len(expected),'nombre réel d’aiguilles')
 for cx,cy,h,m in expected:
  for w,want,length in [('1.4',(h%12)+m/60,.82),('1.05',m,1.18)]:
   found=[v for v in hands if v[1]==w and v[2]==cx and v[3]==cy];eq(len(found),1,'aiguille unique au bon cadran');c,_,x,y,xx,yy=found[0];deg=(90-math.degrees(math.atan2(yy-y,xx-x)))%360;value=deg/(30 if w=='1.4' else 6);eq(abs(value-want)<1e-4,True,'heure ou minute réellement dessinée');eq(abs(math.hypot(xx-x,yy-y)-length)<1e-6,True,'longueur distinctive')
  ticks=[l for l in lines(k) if abs(math.hypot(l[4]-cx,l[5]-cy)-1.8)<1e-6];eq(len(ticks),60,'soixante graduations réelles')
  digits=[t for c,x,y,t in nodes(k) if re.fullmatch(r'\d{1,2}',t) and abs(math.hypot(x-cx,y-cy)-1.42)<1e-6];eq(sorted(map(int,digits)),list(range(1,13)),'douze nombres du cadran')
eq(len(re.findall(hp,f.FIGURES['placer_enonce'])),0,'aucune aiguille déjà placée')
for k,total,n,rem in [('cours_conversion',130,2,10),('fiche_conversion',130,2,10),('convertir_corrige',185,3,5)]:
 rr=rects(k);eq(len(rr),n+1,'partitions de la durée');durations=[(xx-x)*total/6 for c,x,y,xx,yy in rr]
 for value,want in zip(durations,[60]*n+[rem]):eq(abs(value-want)<1e-4,True,'largeur proportionnelle au temps')
 eq(any(t==f'{n} h {rem:02d} min' and c==f.G for c,x,y,t in nodes(k)),True,'conversion finale verte')
expected_tl={'cours_duree':[465,480,540,560],'cours_arrivee':[625,660,675],'cours_minuit':[1425,1440,1450],'voyage':[466,554,602],'depart':[503,540,550],'bus':[430,450,470,490,510],'minuit':[1420,1440,1455]}
for key,times in expected_tl.items():
 for suffix in [''] if key.startswith('cours_') else ['_enonce','_corrige']:
  k=key+suffix;ticks=[l for l in lines(k) if abs(l[3]+.15)<1e-6 and abs(l[5]-.15)<1e-6];eq(len(ticks),len(times),'points chronologiques réels')
  for l,t in zip(ticks,times):eq(abs(l[2]-6.4*(t-times[0])/(times[-1]-times[0]))<1e-6,True,'frise à l’échelle des durées')
for k,answers in [('voyage_enonce',2),('depart_enonce',2),('bus_enonce',3),('minuit_enonce',1)]:eq(sum(t=='?' for c,x,y,t in nodes(k)),answers,'horaires inconnus non dévoilés')
eq([t for c,x,y,t in nodes('duree_corrige') if c==f.G and abs(y-.375)<1e-6],['8 h 52','9 h 00','11 h 00','11 h 37'],'paliers réels du trajet');eq(any(t=='00 h 15 le lendemain' and c==f.G for c,x,y,t in nodes('minuit_corrige')),True,'changement de jour explicite')
for k,t in f.FIGURES.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'TikZ propre')
 if k.endswith('_enonce'):eq('otGreenDark' in t,False,'énoncé sans réponse verte')
 if k.endswith('_corrige'):eq('otGreenDark' in t,True,'corrigé complété en vert')
texts={n:(D/n).read_text(encoding='utf8') for n in ['cours_326.txt','fiche_264.txt','exercices.txt']};arith=0
for name,t in texts.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'texte propre')
 for m in re.findall(r'\$([^$\n]+)\$',t):
  z=m.replace('{,}','.').replace(r'\,','').replace(r'\times','*').replace(r'\div','/')
  ps=re.split(r'(=|<|>)',z)
  for j in range(1,len(ps)-1,2):
   a,op,b=ps[j-1:j+2]
   if all(re.fullmatch(r'[0-9+*/(). \-]+',v) for v in [a,b]):
    x,y=(sp.sympify(v,rational=True) for v in [a,b]);eq(bool({'=':x==y,'<':x<y,'>':x>y}[op]),True,'calcul extrait '+m);arith+=1
eq(arith>=30,True,'calculs extraits')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,[4482,4487,4483,4488,4484,4489,4494,4495,4491,4496],'dix exercices et progression')
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)]
for b in blocks:
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'quatre questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente');eq(b.count('<!-- optitab:1 -->'),3,'trois rubriques')
C=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'))
for cat,docs in [('cours',{'326':texts['cours_326.txt']}),('fiches',{'264':texts['fiche_264.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for id,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(C[cat][id]),'correspondance '+id)
  for a in C[cat][id].values():eq(a['fichier'][:-4] in f.FIGURES,True,'figure existe');eq(len(a['alt'])>=15,True,'description')
eq(len(f.FIGURES)-len(f.NOUVELLES),40,'40 figures')
meta=json.loads((D/'sauvegardes/325_source_initiale/meta.json').read_text(encoding='utf8'));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)));eq(ret,set(e['id'] for e in meta['exercices'])-set(ids),'retraits exacts')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/325_source_initiale'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_325 : {N} contrôles réussis, {arith} calculs extraits, 40 questions et 40 figures.')
