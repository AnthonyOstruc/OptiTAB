from pathlib import Path
import re,json,hashlib,importlib.util
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig344',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
N=0
def eq(a,b,msg):
 global N
 assert a==b,(msg,a,b)
 N+=1
np=r'\\node\[text=([^,]+),font=\\fontsize\{(\d+)\}\{\d+\}\\selectfont\] at \(([-\d.]+),([-\d.]+)\) \{([^{}]*)\};'
rp=r'\\draw\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);'
lp=r'\\draw\[(.*?)\] \(([-\d.]+),([-\d.]+)\)--\(([-\d.]+),([-\d.]+)\);'
def nodes(k):return [(c,int(z),float(x),float(y),v) for c,z,x,y,v in re.findall(np,f.FIGURES[k])]
def rects(k):return [(c,*map(float,[x,y,a,b])) for c,x,y,a,b in re.findall(rp,f.FIGURES[k])]
def lines(k):return [(c,*map(float,[x,y,a,b])) for c,x,y,a,b in re.findall(lp,f.FIGURES[k])]
texts={p:(D/p).read_text(encoding='utf-8') for p in ['cours_345.txt','fiche_283.txt','exercices.txt']}
def plain(t):return re.sub(r'(?<=\d)[ \u00a0](?=\d{3}(?!\d))','',t.replace(r'\,','').replace('×','*').replace(r'\times','*'))
expected={4707:(123,3,369,[]),4708:(247,4,988,[(3,2),(1.5,1)]),4709:(386,4,1544,[(3,2),(1.5,3)]),4710:(507,6,3042,[(3,4)]),4711:(875,8,7000,[(3,4),(1.5,6)]),4712:(409,5,2045,[(3,4)]),4713:(248,6,1488,[(3,4),(1.5,2)]),4714:(125,7,875,[(3,3),(1.5,1)]),4715:(38,4,152,[(3,3)])}
eq(f.DATA,{i:(a,b) for i,(a,b,r,cs) in expected.items()},'facteurs prévus')
cases={'cours_246_3':(246,3,738,[(3,1),(1.5,1)],'complet'),'cours_325_4':(325,4,1300,[(3,2),(1.5,1)],'complet'),'fiche_246_3':(246,3,738,[(3,1),(1.5,1)],'complet'),'ex4708_unites':(247,4,988,[(3,2)],'unites')}
for oid,(a,b,r,cs) in expected.items():
 if oid not in (4713,4714):cases[f'ex{oid}_enonce']=(a,b,r,[],'vide')
 cases[f'ex{oid}_corrige']=(a,b,r,cs,'complet')
for key,(a,b,r,cs,mode) in cases.items():
 ns=nodes(key);eq(a*b,r,'produit indépendant');eq(10<=a<=999 and 1<=b<=9 and r<10000,True,'champ CE2')
 eq([(x,v) for c,z,x,y,v in ns if y==1.85],[(0.,'M'),(1.5,'C'),(3.,'D'),(4.5,'U')],'rangs M C D U')
 top=sorted([(x,c,z,v) for c,z,x,y,v in ns if y==0],key=lambda t:t[0]);eq(''.join(v for x,c,z,v in top),str(a),'premier facteur intact')
 for j,(x,c,z,v) in enumerate(reversed(top)):eq(x,4.5-1.5*j,'chiffre dans son rang');eq((c,z),(f.B,22),'donnée bleue lisible')
 eq([(x,c,z,v) for c,z,x,y,v in ns if y==-1.15 and v==str(b)],[(4.5,f.B,22,str(b))],'petit facteur sous U')
 result=sorted([(x,c,z,v) for c,z,x,y,v in ns if y==-2.65],key=lambda t:t[0])
 if mode=='complet':
  eq(''.join(v for x,c,z,v in result),str(r),'produit réellement écrit')
  for j,(x,c,z,v) in enumerate(reversed(result)):eq(x,4.5-1.5*j,'chiffre résultat au bon rang');eq((c,z),(f.G,22),'réponse verte lisible')
  eq(len(rects(key)),0,'pas de cases vides dans le résultat final')
 elif mode=='unites':eq(result,[(4.5,f.G,22,str(r%10))],'seules unités complétées');eq(len(rects(key)),3,'trois autres cases vides')
 else:eq(result,[],'aucun chiffre réponse dans l’énoncé');eq(len(rects(key)),4,'quatre cases vides');eq(f.G in f.FIGURES[key],False,'pas de retenues ni de vert dans l’énoncé')
 actual=[(x,int(v)) for c,z,x,y,v in ns if y==.8]
 eq(actual,cs,'retenues réellement placées '+key)
 for x,value in actual:
  j=round((4.5-x)/1.5);eq((a%(10**j))*b//(10**j),value,'retenue contrôlée par produit du bloc inférieur')
  eq([(c,z) for c,z,xx,y,v in ns if xx==x and y==.8],[(f.G,13)],'retenue petite et verte')
 cp=r'\\draw\[otGreenDark,line width=\.7pt\] \(([-\d.]+),\.800000\) circle \(\.270000\);'
 eq([float(x) for x in re.findall(cp,f.FIGURES[key])],[x for x,v in cs],'chaque retenue entourée')
 eq(sum(y==yy==-1.85 for c,x,y,xx,yy in lines(key)),1,'trait sous les deux facteurs')
 eq(.8-.27>.4,True,'retenues séparées des chiffres du facteur');eq(1.43-(.8+.27)>.3,True,'retenues sous le filet des rangs')

# Les échanges sont contrôlés sur les objets TikZ produits, pas seulement sur les paramètres.
dp=r'\\draw\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) circle \(\.075000\);'
for key,total,tens,units in [('cours_echange',18,1,8),('ex4715_echange',32,3,2)]:
 ds=[(c.split(',')[0],float(x),float(y)) for c,x,y in re.findall(dp,f.FIGURES[key])]
 eq(sum(c==f.B for c,x,y in ds),total,'unités avant échange réellement dessinées');eq(sum(c==f.G for c,x,y in ds),units,'unités restantes réellement dessinées')
 rs=rects(key);eq(len(rs),tens,'une ou trois barres de dix');eq(total,tens*10+units,'conservation de la quantité')
 for _,x,y,xx,yy in rs:
  eq(abs(xx-x-.25)<1e-6 and abs(yy-y-2.3)<1e-6,True,'taille des barres')
  inner=[l for l in lines(key) if abs(l[1]-x)<1e-6 and abs(l[3]-xx)<1e-6 and y<l[2]<yy and l[2]==l[4]]
  eq(len(inner),9,'neuf séparations font dix cellules')
 for i,(c,x,y) in enumerate(ds):
  for cc,xx,yy in ds[i+1:]:eq((x-xx)**2+(y-yy)**2>.03,True,'unités séparées sans chevauchement')
  for _,u,v,uu,vv in rs:eq(not(u-.075<x<uu+.075 and v-.075<y<vv+.075),True,'unités hors des barres de dizaines')
 eq(any(v==f'{total} = {tens*10} + {units}' and c==f.G for c,z,x,y,v in nodes(key)),True,'bilan de l’échange vert')
eq(len(rects('cours_boites')),3,'trois boîtes dessinées');eq(sum(v=='246' for c,z,x,y,v in nodes('cours_boites')),3,'même contenu dans les trois boîtes')
for key,count,value in [('ex4713_enonce',6,248),('ex4714_enonce',7,125)]:
 ns=nodes(key);rs=rects(key);eq(len(rs),count,'groupes réels des problèmes');eq(sum(v==str(value) for c,z,x,y,v in ns),count,'quantité donnée dans chaque groupe');eq(r'\times' in f.FIGURES[key],False,'opération à modéliser non révélée');eq(f.G in f.FIGURES[key],False,'aucun résultat vert dans l’énoncé')
 for i,(_,x,y,xx,yy) in enumerate(rs):
  for _,u,v,uu,vv in rs[i+1:]:eq(xx<u or uu<x or yy<v or vv<y,True,'groupes distincts sans chevauchement')

# Produits et étapes par sommes partielles indépendantes des retenues de l’algorithme.
for a,b,r in [(246,3,738),(325,4,1300)]+[(a,b,r) for a,b,r,cs in expected.values()]:
 parts=[int(c)*10**j*b for j,c in enumerate(str(a)[::-1])];eq(sum(parts),r,'somme des produits des rangs');eq(sum(parts),a*b,'contrôle distributif')
for a,b in [(300*4,1200),(400*4,1600),(15*100,1500),(30*100,3000),(70*100,7000),(3500*2,7000),(876*8,7008),(400*5+9*5,2045),(40*5,200),(1488+12,1500),(900-875,25),(875+25,900),(38*4,152),(3*4+3,15),(3*4*10+2,122)]:eq(a,b,'réponse ou erreur expliquée')
eq(1200<1544<1600,True,'encadrement exercice 4709');eq(600<738<900,True,'encadrement du cours');eq(122==38*4,False,'erreur de Noé');eq((3+3)*4==3*4+3,False,'retenue non remultipliée')
arith=0;atom=r'(?:\d+|…|\([0-9\s+*−…-]+\))';expr=atom+r'(?:\s*[+*−-]\s*'+atom+r')*'
for t in texts.values():
 for a,b in re.findall(r'(?<![\w\d])('+expr+r')\s*=\s*('+expr+r')',plain(t)):
  if '…' in a+b:continue
  a=a.replace('−','-');b=b.replace('−','-');av=sp.sympify(a);bv=sp.sympify(b);eq(av,bv,'égalité extraite '+a+'='+b);eq(0<=av<=10000,True,'champ numérique');arith+=1
eq(arith>=100,True,'calculs extraits')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,list(range(4707,4716)),'neuf identifiants progressifs')
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)]
for b in blocks:
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'quatre questions');eq(b.count('::: methode'),4,'quatre méthodes');eq(b.count('::: resultat'),4,'quatre résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente');eq(b.count('<!-- optitab:1 -->'),3,'trois rubriques v1')
M=json.loads((D/'figures/correspondance.json').read_text(encoding='utf-8'))
for cat,docs in [('cours',{'345':texts['cours_345.txt']}),('fiches',{'283':texts['fiche_283.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for oid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(M[cat][oid]),'correspondance '+oid)
  for v in M[cat][oid].values():eq(v['fichier'][:-4] in f.FIGURES,True,'figure présente');eq(15<len(v['alt'])<=255,True,'alternative')
eq(len(f.FIGURES)-len(f.NOUVELLES),44,'44 figures');meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf-8'));eq({e['id'] for e in meta['exercices']},set(ids),'identifiants conservés');eq((D/'exercices_retires.txt').read_text(encoding='utf-8').strip(),'','aucun retrait')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/344_source_initiale/source_en_ligne'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_344 : {N} contrôles réussis, {arith} égalités extraites ; neuf exercices, 36 questions, 44 figures ; produits, rangs, retenues et échanges contrôlés.')
