from pathlib import Path
import importlib.util,json,re,hashlib
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig336',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
N=0
def eq(a,b,msg):
 global N
 assert a==b,(msg,a,b)
 N+=1
texts={n:(D/n).read_text(encoding='utf8') for n in ['cours_337.txt','fiche_275.txt','exercices.txt']}
def plain(t):return re.sub(r'(?<=\d)[ \u00a0](?=\d{3}(?!\d))','',t.replace(r'\,','').replace(r'\times','*'))
full=plain('\n'.join(texts.values()))
# Réponses indépendantes, retenues entrantes rangées de gauche à droite.
cases={
 'cours_retenues':([2786,1457],4243,[1,1,1,0]),
 'cours_trois':([1328,456,1816],3600,[1,1,2,0]),
 'cours_controle':([1685,2247],3932,[0,1,1,0]),
 'fiche_retenues':([2786,1457],4243,[1,1,1,0]),
 'ex4635_corrige':([2134,1425],3559,[0,0,0,0]),
 'ex4636_corrige':([3678,2547],6225,[1,1,1,0]),
 'ex4637_corrige':([4006,875],4881,[0,0,1,0]),
 'ex4638_corrige':([1485,276,2039],3800,[0,2,2,0]),
 'ex4639_corrige':([6579,2421],9000,[1,1,1,0]),
 'ex4640_corrige':([3256,1847],5103,[1,1,1,0]),
 'ex4641_corrige':([1785,2468],4253,[1,1,1,0]),
 'ex4642_corrige':([2768,1957,875],5600,[2,2,2,0]),
 'ex4643_corrige':([3486,57],3543,[0,1,1,0]),
 'ex4639_dixmille':([9000,1000],10000,[1,0,0,0,0]),
 'ex4641_don':([4253,747],5000,[1,1,1,0]),
}
np=r'\\node\[text=([^,]+),font=\\fontsize\{(\d+)\}\{\d+\}\\selectfont\] at \(([-\d.]+),([-\d.]+)\) \{([^{}]*)\};'
def nodes(key):return [(c,int(size),float(x),float(y),v) for c,size,x,y,v in re.findall(np,f.FIGURES[key])]
for key,(nums,total,incoming) in cases.items():
 eq(sum(nums),total,'somme exacte '+key);eq(0<=total<=10000,True,'champ CE2')
 w=len(incoming);ns=nodes(key)
 for i,v in enumerate(nums):
  row={round(x):v for c,size,x,y,v in ns if abs(y+i*.9)<1e-6 and v.isdigit()}
  expected=str(v).rjust(w)
  eq(row,{j:digit for j,digit in enumerate(expected) if digit!=' '},'chiffres des termes au bon rang '+key)
 carries={round(x):int(v) for c,size,x,y,v in ns if y==.85 and v.isdigit()}
 eq(carries,{j:v for j,v in enumerate(incoming) if v},'retenues réellement dessinées '+key)
 result_y=-(len(nums)-1)*.9-1.15
 result={round(x):v for c,size,x,y,v in ns if abs(y-result_y)<1e-6 and v.isdigit()}
 eq(result,{j:v for j,v in enumerate(str(total).rjust(w))},'résultat réellement dessiné '+key)
 for j in range(w):
  value=sum(int(str(v).rjust(w,'0')[j]) for v in nums)+incoming[j]
  eq(value%10,int(str(total).rjust(w,'0')[j]),'calcul de la colonne')
  if j:eq(value//10,incoming[j-1],'échange vers le rang supérieur')
  else:eq(value<10,True,'pas de retenue perdue à gauche')
 for c,size,x,y,v in ns:
  if y==.85:eq(c,f.G,'retenue verte')
  if abs(y-result_y)<1e-6 and v.isdigit():eq(c,f.G,'résultat vert');eq(size>=18,True,'chiffre lisible')
 # Les centres de chiffres d'une même ligne restent séparés d'un centimètre.
 for i,(c,size,x,y,v) in enumerate(ns):
  if not v.isdigit():continue
  for cc,ss,xx,yy,vv in ns[i+1:]:
   if vv.isdigit() and y==yy:eq(abs(x-xx)>=1,True,'chiffres sans chevauchement')
for oid,nums in [(4635,[2134,1425]),(4636,[3678,2547]),(4637,[4006,875]),(4638,[1485,276,2039]),(4639,[6579,2421]),(4640,[3256,1847]),(4642,[2768,1957,875])]:
 ns=nodes(f'ex{oid}_enonce');eq(any(c==f.G for c,size,x,y,v in ns),False,'énoncé sans résultat vert')
 eq(sum(v=='?' for c,size,x,y,v in ns),4,'résultat vierge')
 for i,v in enumerate(nums):
  row={round(x):v for c,size,x,y,v in ns if abs(y+i*.9)<1e-6 and v.isdigit()}
  eq(row,{j:q for j,q in enumerate(str(v).rjust(4)) if q!=' '},'alignement du support')
wrong={round(x):v for c,size,x,y,v in nodes('ex4643_enonce') if y==-.9 and v.isdigit()}
eq(wrong,{0:'5',1:'7'},'brouillon erroné à réparer, pas corrigé dans l’énoncé')
eq(3486+5700,9186,'la pose erronée représenterait un autre calcul')
# Matériel réellement dessiné : treize unités, dix regroupées, puis une barre et trois unités.
rp=r'\\draw\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);'
rs=[(c.split(',')[0],*map(float,[x,y,a,b])) for c,x,y,a,b in re.findall(rp,f.FIGURES['cours_echange'])]
eq(len(rs),18,'rectangles matériel et cadre de regroupement')
eq(sum(c==f.B and abs(a-x-.24)<1e-6 for c,x,y,a,b in rs),13,'treize unités de départ')
eq(sum(c==f.G and abs(a-x-.24)<1e-6 for c,x,y,a,b in rs),3,'trois unités après échange')
eq(sum(c==f.G and abs(a-x-.22)<1e-6 and abs(b-y-1.2)<1e-6 for c,x,y,a,b in rs),1,'une dizaine après échange')
eq(13,10+3,'échange conserve la quantité');eq(20,2*10,'deux dizaines')
bars=[tuple(map(float,[x,y,a,b])) for c,x,y,a,b in re.findall(rp,f.FIGURES['ex4641_enonce'])]
eq(len(bars),2,'deux parties de la bibliothèque')
eq(abs((bars[0][2]-bars[0][0])/(bars[1][2]-bars[1][0])-1785/2468)<1e-6,True,'barres proportionnelles aux quantités')
for value in ['1 785','2 468','Total avant le don : ?']:eq(any(v==value for c,size,x,y,v in nodes('ex4641_enonce')),True,'donnée ou inconnue de la bibliothèque')
eq('4 253' in f.FIGURES['ex4641_enonce'],False,'pas de total révélé dans l’énoncé')
for expression,result in [(2134+10+1425,3569),(3700+2500,6200),(4006+800,4806),(4006+900,4906),(1485+2039,3524),(3524+276,3800),(3800-10,3790),(7998+2,8000),(4800+700,5500),(3300+1800,5100),(2800+2000+900,5700),(5600-5500,100),(3486+50,3536),(3536+7,3543),(2368+47,2415),(1700+2200,3900),(7999+1,8000)]:eq(expression,result,'contrôle indépendant des réponses annexes')
eq(4806<4881<4906,True,'encadrement de la somme');eq(4243>2786 and 4243>1457,True,'total réunit deux quantités positives')
arith=0
for t in texts.values():
 z=plain(t)
 for a,b in re.findall(r'(?<![\w\d])((?:\d+\s*[+*×−-]\s*)+\d+)\s*=\s*(\d+)',z):
  a=a.replace('×','*').replace('−','-')
  eq(sp.sympify(a),sp.Integer(b),'calcul extrait '+a+'='+b);arith+=1
eq(arith>=60,True,'calculs extraits des phrases et formules')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,list(range(4635,4644)),'neuf exercices progressifs')
for h in ['Énoncé','Étapes','Solution']:eq(len(re.findall(r'^'+h+r':[ \t]*$',texts['exercices.txt'],re.M)),9,'rubrique importable '+h)
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)]
for oid,b in zip(ids,blocks):
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente');eq(b.count('<!-- optitab:1 -->'),3,'rubriques')
Cmap=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'))
for cat,docs in [('cours',{'337':texts['cours_337.txt']}),('fiches',{'275':texts['fiche_275.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for oid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(Cmap[cat].get(oid,{})),'correspondance '+oid)
  for a in Cmap[cat].get(oid,{}).values():eq(a['fichier'][:-4] in f.FIGURES,True,'figure présente');eq(15<len(a['alt'])<=255,True,'alternative')
for key,t in f.FIGURES.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'TikZ propre')
 if key.endswith('_enonce'):eq(f.G in t,False,'aucune réponse verte dans l’énoncé')
 if key.endswith('_corrige'):eq(f.G in t,True,'correction en vert')
eq(len(f.FIGURES)-len(f.NOUVELLES),38,'38 figures');meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf8'));eq(set(ids),{e['id'] for e in meta['exercices']},'identifiants conservés');eq((D/'exercices_retires.txt').read_text(encoding='utf8').strip(),'','aucun retrait')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/336_source_initiale/source_en_ligne'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_336 : {N} contrôles réussis, {arith} calculs extraits ; 9 exercices, 36 questions et 38 figures.')
