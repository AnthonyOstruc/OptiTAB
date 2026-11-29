from pathlib import Path
D=Path(__file__).resolve().parent;(D/'figures').mkdir(exist_ok=True)
(D/'figures/figures.py').write_text(r'''B='otNavy';G='otGreenDark';FIGURES={};SPECS={};CURRENT=''
POWERS=[1000,100,10,1]
def prepare(a,b):
 initial=[a//p%10 for p in POWERS];bottom=[b//p%10 for p in POWERS]
 available=initial[:];exchanges=[]
 for i in range(3,-1,-1):
  if available[i]<bottom[i]:
   source=i-1
   while source>=0 and available[source]==0:source-=1
   if source<0:raise ValueError((a,b,'retrait impossible'))
   for j in range(source,i):
    before=available[:];available[j]-=1;available[j+1]+=10
    exchanges.append(dict(source=j,target=j+1,before=before,after=available[:]))
 result=[x-y for x,y in zip(available,bottom)]
 return dict(a=a,b=b,initial=initial,bottom=bottom,available=available,exchanges=exchanges,result=result,total=a-b)
def note(x,y,t,c=B,size=11):return rf'\node[text={c},font=\otRegular\fontsize{{{size}}}{{{size+2}}}\selectfont,align=center] at ({x:.5f},{y:.5f}) {{{t}}};'
def subtraction(a,b,cor=False):
 data=prepare(a,b);nums=data['available'] if cor else data['initial']
 t=note(1.95,2.8,f'{a} − {b}',B,13)
 for j,h in enumerate(['M','C','D','U']):t+=note(j*1.3,2.0,h,B,10)
 label='Départ réécrit après échanges' if cor and data['exchanges'] else 'Départ'
 t+=note(1.95,1.1,label,B,10)
 for j,p in enumerate(POWERS):
  if a>=p or (cor and nums[j]):t+=note(j*1.3,0,str(nums[j]),G if cor and nums!=data['initial'] else B,13)
  if b>=p:t+=note(j*1.3,-.85,str(data['bottom'][j]),B,13)
 t+=note(-.65,-.85,'−',B,13)
 t+=r'\draw[otNavy,line width=.85pt] (-.5,-1.28)--(4.4,-1.28);'
 if cor:
  for j,p in enumerate(POWERS):
   if data['total']>=p or p==1:t+=note(j*1.3,-1.95,str(data['result'][j]),G,13)
 else:t+=note(1.95,-1.95,'Différence à calculer',B,10)
 t+=note(1.95,-2.9,'M : milliers ; C : centaines',B,9)
 t+=note(1.95,-3.45,'D : dizaines ; U : unités',B,9)
 if cor and data['exchanges']:t+=note(1.95,-4.1,'En haut : quantités disponibles.',B,9)
 data['cor']=cor;SPECS[CURRENT]=data
 return '\\begin{tikzpicture}\n'+t+'\n\\end{tikzpicture}'
def add(name,a,b,cor):
 global CURRENT
 CURRENT=name;FIGURES[name]=subtraction(a,b,cor)
add('c_sans_echange',468,235,True)
add('c_echanges',325,147,True)
add('c_zero',402,168,True)
add('c_mille',1000,375,True)
add('f_zero',402,168,True)
for j,(a,b) in enumerate([(468,235),(325,147),(602,278),(741,68),(500,186),(1000,375),(420,287),(603,258),(402,168),(704,286)],1):
 add(f'ex{j}_en',a,b,False)
 add(f'ex{j}_cor',a,b,True)
''',encoding='utf-8')
print('25 figures calculées.')
