from pathlib import Path
D=Path(__file__).resolve().parent;(D/'figures').mkdir(exist_ok=True)
source=(D.parent/'384_comparer-deux-quantites/figures/figures.py').read_text(encoding='utf-8').split('def comparison(')[0]
source+=r'''
import math
def xy(p):return f'({p[0]:.6f},{p[1]:.6f})'
def project(p):return (p[0]+.55*p[1],p[2]+.4*p[1])
def geometry(kind):
 if kind=='pyramid':
  a=4;H=math.sqrt(12);v=[(-2,-2,0),(2,-2,0),(2,2,0),(-2,2,0),(0,0,H)]
  faces=[[0,3,2,1],[0,1,4],[1,2,4],[2,3,4],[3,0,4]];visible=[1,2]
 else:
  w,d,h=(2.5,2.5,2.5) if kind=='cube' else (4,2,2.5)
  v=[(0,0,0),(w,0,0),(w,d,0),(0,d,0),(0,0,h),(w,0,h),(w,d,h),(0,d,h)]
  faces=[[0,1,5,4],[1,2,6,5],[4,5,6,7],[0,3,2,1],[0,4,7,3],[3,7,6,2]];visible=[0,1,2]
 edges=sorted(set(tuple(sorted((f[i],f[(i+1)%len(f)]))) for f in faces for i in range(len(f))))
 ev=set(tuple(sorted((faces[j][i],faces[j][(i+1)%len(faces[j])]))) for j in visible for i in range(len(faces[j])))
 pp=[project(p) for p in v];cx=(min(x for x,y in pp)+max(x for x,y in pp))/2;cy=(min(y for x,y in pp)+max(y for x,y in pp))/2
 pp=[(x-cx,y-cy) for x,y in pp]
 return dict(kind=kind,vertices=v,faces=faces,visible_faces=visible,edges=edges,visible_edges=sorted(ev),points=pp,offset=(cx,cy))

def draw_poly(g,cor=False,skeleton=False,hidden=True):
 pts=g['points'];t=''
 if not skeleton:
  for k,j in enumerate(g['visible_faces']):
   t+=rf'\fill[otNavy!{4+4*k}] '+'--'.join(xy(pts[i]) for i in g['faces'][j])+r'--cycle;'
 for e in g['edges']:
  vis=e in g['visible_edges']
  if not vis and not hidden:continue
  t+=rf'\draw[otNavy,line width=.85pt{",dashed" if not vis else ""}] {xy(pts[e[0]])}--{xy(pts[e[1]])};'
 if cor or skeleton:
  for p in pts:t+=rf'\fill[{G if cor else B}] {xy(p)} circle (.065);'
 return t

def poly(kind='cube',cor=False,skeleton=False,detail=False,hidden=True):
 g=geometry(kind);pts=g['points'];top=max(y for x,y in pts);bottom=min(y for x,y in pts)
 t=label(0,top+1,'Observer le modèle',B,12)+draw_poly(g,cor,skeleton,hidden)
 anchors={}
 if detail and cor and kind=='cube':
  v=g['vertices'];cx,cy=g['offset'];w=v[1][0];h=v[4][2]
  anchors={'Face':(w/2,0,h/2),'Arête':(w/2,0,h),'Sommet':v[1]}
  labels={'Face':(-3,-.2),'Arête':(2.9,top+.4),'Sommet':(2.9,bottom-.6)}
  for name,p in anchors.items():
   q=project(p);q=(q[0]-cx,q[1]-cy);z=labels[name]
   t+=rf'\fill[otGreenDark] {xy(q)} circle (.04);\draw[otGreenDark] {xy(q)}--({z[0]-.3 if z[0]>0 else z[0]+.3},{z[1]});'
   t+=label(z[0],z[1]+.4,name,G,10)
 if cor:
  caption=((r'8 tiges ; 5 boules\\4 tiges à la pointe' if kind=='pyramid' else r'12 tiges ; 8 boules\\3 tiges à chaque sommet') if skeleton else (r'1 carré et 4 triangles\\5 faces ; 8 arêtes ; 5 sommets' if kind=='pyramid' else r'6 faces ; 12 arêtes\\8 sommets'))
  t+=label(0,bottom-1.5,caption,G,11)
 else:t+=label(0,bottom-1,'Compter sans doublon',B,10)
 SPECS[CURRENT]=dict(type='poly',cor=cor,geometry=g,skeleton=skeleton,detail=detail,anchors=anchors,hidden=hidden)
 return t

def rounded(kind):
 a=1.5;b=.42;H=3;t=''
 if kind=='ball':
  t+=r'\shade[ball color=otNavy!14] (0,0) circle (1.5);\draw[otNavy,line width=.85pt] (0,0) circle (1.5);'
  data=dict(kind=kind,radius=a,center=(0,0))
 elif kind=='cylinder':
  t+=rf'\fill[otNavy!5] (-{a},0) arc[start angle=180,end angle=360,x radius={a},y radius={b}]--({a},{H}) arc[start angle=0,end angle=180,x radius={a},y radius={b}]--cycle;'
  t+=rf'\fill[otNavy!10] (0,{H}) ellipse ({a} and {b});\draw[otNavy,line width=.85pt] (0,{H}) ellipse ({a} and {b});'
  t+=rf'\draw[otNavy,line width=.85pt] (-{a},0)--(-{a},{H}) ({a},0)--({a},{H});'
  t+=rf'\draw[otNavy,line width=.85pt] (-{a},0) arc[start angle=180,end angle=360,x radius={a},y radius={b}];'
  t+=rf'\draw[otNavy,dashed] ({a},0) arc[start angle=0,end angle=180,x radius={a},y radius={b}];'
  t=r'\begin{scope}[shift={(0,-1.5)}]'+t+r'\end{scope}'
  data=dict(kind=kind,a=a,b=b,height=H)
 else:
  theta=math.asin(b/H);deg=math.degrees(theta);right=(a*math.cos(theta),b*math.sin(theta));left=(-right[0],right[1]);apex=(0,H)
  t+=rf'\fill[otNavy!6] {xy(apex)}--{xy(left)} arc[start angle={180-deg:.8f},end angle={360+deg:.8f},x radius={a},y radius={b}]--cycle;'
  t+=rf'\draw[otNavy,line width=.85pt] {xy(left)}--{xy(apex)}--{xy(right)};'
  t+=rf'\draw[otNavy,line width=.85pt] {xy(left)} arc[start angle={180-deg:.8f},end angle={360+deg:.8f},x radius={a},y radius={b}];'
  t+=rf'\draw[otNavy,dashed] {xy(right)} arc[start angle={deg:.8f},end angle={180-deg:.8f},x radius={a},y radius={b}];'
  t=r'\begin{scope}[shift={(0,-1.5)}]'+t+r'\end{scope}'
  data=dict(kind=kind,a=a,b=b,height=H,theta=theta,tangents=[left,right],apex=apex)
 return t,data

def six(cor=False):
 kinds=['cube','pave','ball','cylinder','cone','pyramid'];names=['Cube','Pavé droit','Boule','Cylindre','Cône',r'Pyramide\\base carrée'];t='';items=[]
 for k,kind in enumerate(kinds):
  cx=-2.3 if k%2==0 else 2.3;cy=-5.2*(k//2)
  if kind in ['cube','pave','pyramid']:g=geometry(kind);drawing=draw_poly(g,False,False,True);data=g
  else:drawing,data=rounded(kind)
  t+=rf'\begin{{scope}}[shift={{({cx},{cy})}},x=.55cm,y=.55cm]'+drawing+r'\end{scope}'
  t+=label(cx,cy+2.15,'ABCDEF'[k],B,12)
  if cor:t+=label(cx,cy-2.15,names[k],G,11)
  items.append(dict(kind=kind,cx=cx,cy=cy,data=data))
 SPECS[CURRENT]=dict(type='six',cor=cor,items=items)
 return t

def materials(cor=False):
 if cor:return poly('cube',True,True)
 t=label(2.5,1.5,'Exemples de pièces',B,12)
 t+=r'\draw[otNavy,line width=3pt] (0,0)--(3,0);\fill[otNavy!12] (5,0) circle (.28);\draw[otNavy] (5,0) circle (.28);'
 t+=label(1.5,-.8,'Une tige',B,11)+label(5,-.8,r'Une boule\\de pâte',B,11)
 SPECS[CURRENT]=dict(type='materials',cor=False,tige=[(0,0),(3,0)],boule=(5,0))
 return t

def faces(cor=False):
 base=[(-2,-2),(2,-2),(2,2),(-2,2)]
 triangles=[[(-2,2),(2,2),(0,6)],[(2,2),(2,-2),(6,0)],[(2,-2),(-2,-2),(0,-6)],[(-2,-2),(-2,2),(-6,0)]]
 t=label(0,7.4,'Faces du modèle à assembler',B,12)
 t+=r'\begin{scope}[x=.5cm,y=.5cm]'
 for k,pts in enumerate([base]+triangles):
  t+=r'\fill[otNavy!4] '+'--'.join(xy(p) for p in pts)+r'--cycle;'
  t+=r'\draw[otNavy,line width=.85pt] '+'--'.join(xy(p) for p in pts)+r'--cycle;'
  if cor:
   x=sum(p[0] for p in pts)/len(pts);y=sum(p[1] for p in pts)/len(pts)
   t+=label(x,y,'Base' if k==0 else 'T'+str(k),G,10)
 t+=r'\end{scope}'
 if cor:t+=label(0,-4.2,r'Un carré et quatre triangles\\Pointes réunies au sommet',G,11)
 else:t+=label(0,-4.2,'Reproduire les mesures données',B,11)
 # Le titre est dans les unités d’affichage, le patron réduit occupe de -3 à 3.
 t=t.replace('(0.00000,7.40000)','(0.00000,4.10000)')
 SPECS[CURRENT]=dict(type='faces',cor=cor,base=base,triangles=triangles,base_side=4,face_height=4,solid_height=math.sqrt(12))
 return t

def objects(cor=False):
 t='';items=[]
 for k,kind in enumerate(['cylinder','ball']):
  cy=-6.5*k;drawing,data=rounded(kind)
  t+=rf'\begin{{scope}}[shift={{(0,{cy})}}]'+drawing+r'\end{scope}'
  t+=label(0,cy+2.4,'Objet '+str(k+1),B,12)
  if cor:t+=label(0,cy-2.8,r'Cylindre\\Deux bases en disque' if k==0 else r'Boule\\Aucune face plane',G,11)
  items.append(data)
 SPECS[CURRENT]=dict(type='objects',cor=cor,items=items)
 return t

def hidden(cor=False):
 t=poly('pave',cor,False,False,False)
 if cor:t+=label(0,-4,r'3 faces visibles\\3 faces cachées',G,11)
 SPECS[CURRENT]['hidden_question']=True
 return t

def assembly(cor=False):
 cells=[(0,0,0),(1,0,0),(0,0,1)];polys=[];s=2
 for cell in cells:
  x,y,z=cell
  for neighbor,face in [((x,y-1,z),[(0,0,0),(1,0,0),(1,0,1),(0,0,1)]),((x+1,y,z),[(1,0,0),(1,1,0),(1,1,1),(1,0,1)]),((x,y,z+1),[(0,0,1),(1,0,1),(1,1,1),(0,1,1)])]:
   if neighbor in cells:continue
   points=[(s*(x+a),s*(y+b),s*(z+c)) for a,b,c in face]
   depth=sum(.55*p[0]-p[1]+.4*p[2] for p in points)/4
   polys.append(dict(points=points,depth=depth,cell=cell))
 t=label(2.2,6,'Comparer les positions',B,12)
 for f in sorted(polys,key=lambda r:r['depth']):
  pts=[project(p) for p in f['points']]
  t+=r'\fill[otNavy!7] '+'--'.join(xy(p) for p in pts)+r'--cycle;'
  t+=r'\draw[otNavy,line width=.85pt] '+'--'.join(xy(p) for p in pts)+r'--cycle;'
 if cor:
  for k,(x,y,z) in enumerate(cells,1):
   p=project((s*(x+.5),s*y,s*(z+.5)));t+=label(*p,str(k),G,11)
  t+=label(2.2,-1.1,r'3 cubes : deux en bas\\Le troisième sur celui de gauche',G,11)
 SPECS[CURRENT]=dict(type='assembly',cor=cor,cells=cells,scale=s,faces=polys)
 return t

add('c_six',six,True)
add('c_cube',poly,'cube',True,False,True)
add('c_pyramide',poly,'pyramid',True)
add('c_assemblage',assembly,True)
add('f_cube',poly,'cube',True)
for k in range(1,11):
 for cor,suffix in [(False,'en'),(True,'cor')]:
  name=f'ex{k}_{suffix}'
  if k==1:add(name,six,cor)
  elif k==2:add(name,poly,'cube',cor)
  elif k==3:add(name,poly,'pave',cor)
  elif k==4:add(name,poly,'pyramid',cor)
  elif k==5:add(name,materials,cor)
  elif k==6:add(name,faces,cor)
  elif k==7:add(name,objects,cor)
  elif k==8:add(name,hidden,cor)
  elif k==9:add(name,assembly,cor)
  elif k==10:add(name,poly,'pyramid',cor,True)
'''
(D/'figures/figures.py').write_text(source,encoding='utf-8')
compiler=(D.parent/'397_construire-avec-les-instruments/397_compiler.py').read_text(encoding='utf-8').replace('397','398')
compiler=compiler.replace("'398':['c_quadrillage','c_rectangle','c_partage','c_assemblage']","'399':['c_six','c_cube','c_pyramide','c_assemblage']").replace("'336':['f_rectangle']","'337':['f_cube']")
a=compiler.index(' descriptions=');b=compiler.index(" plan['alt']",a)
compiler=compiler[:a]+" descriptions={k:'Vue ou modèle de solides : positions dans l’espace, faces et liaisons calculées ; observer les parties visibles et cachées.' for k in ['poly','six','materials','faces','objects','assembly']}\n"+compiler[b:]
compiler=compiler.replace('5200,5201,5202,5203,5204,5205,5206,5207,5208','5209,5210,5211,5212,5213,5214,5215,5216,5217')
compiler=compiler.replace("data['kind']","data['type']")
(D/'398_compiler.py').write_text(compiler,encoding='utf-8')
qa=(D.parent/'397_construire-avec-les-instruments/397_qa.py').read_text(encoding='utf-8').replace('397','398').replace('mobile-c398-','mobile-c399-').replace('mobile-f336-','mobile-f337-')
(D/'398_qa.py').write_text(qa,encoding='utf-8')
capture=(D.parent/'397_construire-avec-les-instruments/397_capturer.mjs').read_text(encoding='utf-8')
(D/'398_capturer.mjs').write_text(capture,encoding='utf-8')
print('25 figures préparées.')
