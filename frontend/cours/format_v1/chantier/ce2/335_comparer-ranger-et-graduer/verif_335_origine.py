from pathlib import Path
import importlib.util,json,re,hashlib
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig335',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
N=0
def eq(a,b,msg):
 global N
 assert a==b,(msg,a,b)
 N+=1
texts={n:(D/n).read_text(encoding='utf8') for n in ['cours_336.txt','fiche_274.txt','exercices.txt']}
for a,b,op in [(4250,4280,'<'),(4280,4250,'>'),(4250,4000+250,'='),(1002,998,'>'),(4098,4108,'<'),(7060,7006,'>'),(10000,9999,'>'),(4000+98,4098,'='),(4087,4700,'<')]:
 eq({'<':a<b,'>':a>b,'=':a==b}[op],True,'comparaison')
for vals,want in [([5218,5182,4999,5210,5201],[4999,5182,5201,5210,5218]),([6243,6234,6300,5999,6239],[5999,6234,6239,6243,6300])]:
 eq(sorted(vals),want,'cinq cartes croissantes');eq(sorted(vals,reverse=True),list(reversed(want)),'décroissantes');eq(len(vals),len(set(vals)),'pas de doublon')
for v,bounds in [(6473,[(6470,6480),(6400,6500),(6000,7000)]),(3786,[(3780,3790),(3700,3800),(3000,4000)])]:
 for scale,(a,b) in zip([10,100,1000],bounds):
  eq(a<v<b,True,'nombre intérieur');eq(b-a,scale,'bornes consécutives');eq(a%scale,0,'borne multiple');eq(v//scale*scale,a,'borne inférieure')
eq(3786-3780,6,'écart inférieur');eq(3790-3786,4,'écart supérieur');eq(3700<3790<3800,True,'centaines inchangées');eq(6239<6240<6243,True,'intercalation cartes');eq(4098<4100<4108,True,'intercalation comparaison');eq(4087<4100<4700,True,'intercalation synthèse');eq(4700-4087,613,'écart synthèse');eq(4100-4087,13,'premier saut');eq(4700-4100,600,'second saut')
for a,b,expected in [(2405,2410,[2406,2407,2408,2409]),(2407,2409,[2408]),(2408,2409,[]),(6470,6474,[6471,6472,6473]),(6472,6473,[])]:eq(list(range(a+1,b)),expected,'tous les entiers strictement intérieurs')
eq(list(range(4970,5011,10)),[4970,4980,4990,5000,5010],'bande A');eq(list(range(4998,5003)),[4998,4999,5000,5001,5002],'bande B');eq(4970-10,4960,'avant A');eq(4998-1,4997,'avant B');eq(5002+1,5003,'après B')
for start,step,end,idx,want in [(3000,100,3800,2,3200),(3000,100,3800,5,3500),(3000,100,3800,7,3700),(6000,100,7000,5,6500),(6000,100,7000,7,6700),(2430,10,2480,2,2450),(2430,1,2435,2,2432),(0,1000,10000,7,7000),(0,1000,10000,3,3000),(4000,100,4500,2,4200)]:
 eq(start+step*idx,want,'nombre à la graduation');eq((end-start)%step,0,'intervalles entiers');eq(0<=idx<=(end-start)//step,True,'position sur la portion')
eq(6500-6000,7000-6500,'milieu');eq(6500-100,6400,'trait précédent');eq((6700-6500)//100,2,'distance A B en intervalles');eq((3500-3000)//100,5,'cinq intervalles');eq(3400<3450<3500,True,'nombre entre graduations');eq(3450-3400,3500-3450,'milieu entre traits');eq(3700+100,3800,'trait suivant');eq(7*1000,7000,'distance depuis zéro');eq(7-3,4,'grands intervalles AB');eq(4*1000,4000,'unités AB');eq(6*1000,6000,'distance C');eq(2*1000,2000,'distance D');eq((6-2)*1000,4000,'distance CD')
np=r'\\node\[text=([^]]+)\] at \(([-\d.]+),([-\d.]+)\) \{([^{}]*)\};'
tp=r'\\draw\[[^]]+\] \(([-\d.]+),-.13\)--\(([-\d.]+),.13\);'
def checkaxis(t,start,step,count,wrong=None):
 ticks=[float(a) for a,b in re.findall(tp,t)];eq(len(ticks),count+1,'traits réels');eq(ticks[0],0,'premier trait')
 for j,x in enumerate(ticks):eq(abs(x-j*.78)<1e-6,True,'intervalles graphiques égaux')
 for c,x,y,v in re.findall(np,t):
  x,y=float(x),float(y)
  if y<0 and re.fullmatch(r'\d[\d ]*',v):
   i=round(x/.78);want=wrong[i] if wrong and i in wrong else start+step*i
   eq(int(v.replace(' ','')),want,'valeur sous le trait réel')
   eq(abs(x-ticks[i])<1e-6,True,'nombre aligné au trait')
 for j,x in enumerate(ticks[:-1]):eq(ticks[j+1]>x,True,'axe orienté croissant')
for key,start,step,count in [('cours_origine',0,1000,8),('fiche_pas',2430,10,5)]+[(a+suf,start,step,count) for suf in ['_enonce','_corrige'] for a,start,step,count in [('cent',3000,100,8),('bornes',3780,1,10),('point',6000,100,10),('jeu',2405,1,5),('origine',0,1000,10),('lina',4000,100,5)]]:
 checkaxis(f.FIGURES[key],start,step,count,{2:4300} if key=='lina_enonce' else None)
parts=re.findall(r'\\begin\{scope\}\[yshift=[^]]+\](.*?)\\end\{scope\}',f.FIGURES['cours_pas'],re.S);eq(len(parts),2,'deux pas dans le cours');checkaxis(parts[0],2430,10,5);checkaxis(parts[1],2430,1,5)
for key,want in [('cartes_enonce',[6243,6234,6300,5999,6239]),('cartes_corrige',[5999,6234,6239,6243,6300]),('cours_ranger',[4999,5182,5201,5210,5218])]:
 vals=[int(v.replace(' ','')) for c,x,y,v in re.findall(np,f.FIGURES[key]) if re.fullmatch(r'\d[\d ]*',v)]
 eq(vals,want,'cartes réellement dessinées')
for key,point,target in [('point_enonce','A',5),('point_corrige','A',5),('point_corrige','B',7),('origine_enonce','A',7),('origine_corrige','A',7),('origine_corrige','B',3),('cours_origine','C',6),('cours_origine','D',2)]:
 nodes=[(float(x),float(y)) for c,x,y,v in re.findall(np,f.FIGURES[key]) if v==point];eq(len(nodes),1,'point nommé une fois');eq(nodes[0],(round(target*.78,6),.65),'position réelle du point')
for key in ['point_enonce','origine_enonce']:eq(any(v=='B' for c,x,y,v in re.findall(np,f.FIGURES[key])),False,'B reste à placer')
for key,t in f.FIGURES.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'TikZ propre')
 if key.endswith('_enonce'):eq(f.G in t,False,'énoncé sans réponse verte')
 if key.endswith('_corrige'):eq(f.G in t,True,'réponses vertes')
arith=0
for t in texts.values():
 for m in re.findall(r'\$+([^$]+)\$+',t):
  z=m.strip().replace(r'\,','').replace(r'\times','*');ps=re.split(r'(=|<|>)',z)
  for j in range(1,len(ps)-1,2):
   a,op,b=ps[j-1:j+2]
   if all(re.fullmatch(r'[0-9+*/(). \-]+',v) for v in [a,b]):
    x,y=(sp.sympify(v,rational=True) for v in [a,b]);eq(bool({'=':x==y,'<':x<y,'>':x>y}[op]),True,'calcul extrait '+m);arith+=1
eq(arith>=10,True,'calculs extraits')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,list(range(4626,4635)),'identifiants progressifs')
for h in ['Énoncé','Étapes','Solution']:eq(len(re.findall(r'^'+h+r':[ \t]*$',texts['exercices.txt'],re.M)),9,'rubrique importable '+h)
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)]
for oid,b in zip(ids,blocks):
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente');eq(b.count('<!-- optitab:1 -->'),3,'rubriques')
Cmap=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'))
for cat,docs in [('cours',{'336':texts['cours_336.txt']}),('fiches',{'274':texts['fiche_274.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for oid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(Cmap[cat].get(oid,{})),'correspondance '+oid)
  for a in Cmap[cat].get(oid,{}).values():eq(a['fichier'][:-4] in f.FIGURES,True,'figure présente');eq(15<len(a['alt'])<=255,True,'alternative')
eq(len(f.FIGURES)-len(f.NOUVELLES),36,'36 figures');meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf8'));eq(set(ids),{e['id'] for e in meta['exercices']},'identifiants conservés');eq((D/'exercices_retires.txt').read_text(encoding='utf8').strip(),'','aucun retrait')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/335_source_initiale/source_en_ligne'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_335 : {N} contrôles réussis, {arith} calculs extraits ; 9 exercices, 36 questions et 36 figures.')
