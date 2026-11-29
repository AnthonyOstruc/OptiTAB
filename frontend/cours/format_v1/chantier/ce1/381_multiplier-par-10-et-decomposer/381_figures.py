from pathlib import Path
D=Path(__file__).resolve().parent
(D/'figures').mkdir(exist_ok=True)
source=(D.parent/'380_construire-les-autres-tables/figures/figures.py').read_text(encoding='utf-8').split('def groups(')[0]
source+=r'''
def add(name,fn,*args):
 global CURRENT
 CURRENT=name
 FIGURES[name]=r'\begin{tikzpicture}'+fn(*args)+r'\end{tikzpicture}'

def ranks(n,cor=False):
 c,d=divmod(n,10);total=n*10
 t=label(2,1.4,f'{n} × 10 : lire les rangs')
 for k,head in enumerate(['Centaines','Dizaines','Unités']):t+=label(k*2,0.5,head,B,10)
 for k,val in enumerate(['',str(c),str(d)]):
  t+=label(k*2,-.2,val,B,14)
 for k,val in enumerate([str(c),str(d),'0']):
  t+=label(k*2,-2.0,val if cor else '?',G if cor else B,14)
 t+=r'\draw[otNavy,->] (2,-.6)--(0,-1.6);\draw[otNavy,->] (4,-.6)--(2,-1.6);'
 t+=label(2,-2.9,f'{n} dizaines = {total} unités' if cor else 'Rangs et total à compléter',G if cor else B,10)
 SPECS[CURRENT]=dict(kind='ranks',n=n,total=total,c=c,d=d,cor=cor)
 return t

def split(a,b,cor=False):
 r=a-10;t='';coords=[]
 # Une colonne par groupe ; deux bandes conservent tous les points.
 for band,count in enumerate([10,r]):
  top=-band*(b*.34+1.45)
  t+=label(1.8,top+.55,f'{count} groupes de {b}',B,10)
  for j in range(count):
   for k in range(b):
    x=j*.4;y=top-k*.34;coords.append((x,y));t+=point(x,y)
  bottom=top-(b-1)*.34-.65
  t+=label(1.8,bottom,f'{count} × {b} = {count*b}' if cor else f'{count} × {b} = ?',G if cor else B,10)
 t+=label(1.8,bottom-.85,f'{10*b} + {r*b} = {a*b}' if cor else 'Réunir les deux parties',G if cor else B,11)
 SPECS[CURRENT]=dict(kind='split',a=a,b=b,r=r,coords=coords,cor=cor,total=a*b)
 return t

add('c_rangs',ranks,37,True)
add('c_dizaines',ranks,45,True)
add('c_parties',split,13,4,True)
add('c_crayons',split,14,8,True)
add('f_parties',split,13,4,True)
for k,n in [(1,37),(2,24),(6,45),(7,25)]:
 for cor,s in [(False,'en'),(True,'cor')]:add(f'ex{k}_{s}',ranks,n,cor)
for k,a,b in [(3,13,4),(4,18,5),(5,15,7),(8,14,8),(9,17,3),(10,12,6)]:
 for cor,s in [(False,'en'),(True,'cor')]:add(f'ex{k}_{s}',split,a,b,cor)
'''
(D/'figures/figures.py').write_text(source,encoding='utf-8')
code=(D.parent/'380_construire-les-autres-tables/380_compiler.py').read_text(encoding='utf-8')
start=code.index("plan={'cours':")
end=code.index("(D/'figures/plan.json').write_text")
code=code[:start]+'''plan={'cours':{'382':['c_rangs','c_dizaines','c_parties','c_crayons']},'fiches':{'320':['f_parties']},'exercices':{},'alt':{}}
for name,data in F.SPECS.items():
 if data['kind']=='ranks':alt=f"Multiplication de {data['n']} par dix : valeurs des chiffres dans les rangs centaines, dizaines, unités ; "
 else:alt=f"{data['a']} groupes de {data['b']} points séparés en dix groupes et {data['r']} groupes ; "
 plan['alt'][name]=alt+('résultats complétés en vert.' if data['cor'] else 'résultats à chercher, sans réponse écrite.')
ids=[5056,5057,5058,5059,5060,5061,5062,5063,5064,'nouveau-1']
for k,ident in enumerate(ids,1):plan['exercices'][str(ident)]=[f'ex{k}_en',f'ex{k}_cor']
'''+code[end:]
code=code.replace('f380','f381').replace('380_compilation','381_compilation')
(D/'381_compiler.py').write_text(code,encoding='utf-8')
code=(D.parent/'380_construire-les-autres-tables/380_qa.py').read_text(encoding='utf-8').replace("'mobile-c381-'","'mobile-c382-'").replace("'mobile-f319-'","'mobile-f320-'").replace("'380_'","'381_'").replace("D/'380_qa.py'","D/'381_qa.py'")
(D/'381_qa.py').write_text(code,encoding='utf-8')
