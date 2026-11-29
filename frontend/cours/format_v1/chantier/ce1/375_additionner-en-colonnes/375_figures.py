from pathlib import Path
D=Path(__file__).resolve().parent;(D/'figures').mkdir(exist_ok=True)
(D/'figures/figures.py').write_text(r'''B='otNavy';G='otGreenDark';FIGURES={};SPECS={};CURRENT=''
def note(x,y,t,c=B,size=11):return rf'\node[text={c},font=\otRegular\fontsize{{{size}}}{{{size+2}}}\selectfont,align=center] at ({x:.5f},{y:.5f}) {{{t}}};'
def addition(nums,cor=False):
 total=sum(nums);powers=[1000,100,10,1];carries={};rows=[];incoming=0
 for p in [1,10,100]:
  ds=[n//p%10 for n in nums];s=sum(ds)+incoming
  rows.append(dict(power=p,digits=ds,incoming=incoming,total=s,digit=s%10,outgoing=s//10))
  incoming=s//10
  if incoming:carries[p*10]=incoming
 t=note(1.95,2.5,'Colonnes de numération',B,11)
 for j,head in enumerate(['M','C','D','U']):
  x=j*1.3;t+=note(x,1.7,head,B,10)
  if cor and powers[j] in carries:t+=note(x,.8,str(carries[powers[j]]),G,9)
  for k,n in enumerate(nums):
   if n>=powers[j]:t+=note(x,-k*.8,str(n//powers[j]%10),B,13)
 y=-(len(nums)-1)*.8
 t+=note(-.75,y,'+',B,12)
 t+=rf'\draw[otNavy,line width=.85pt] (-.55,{y-.43:.5f})--(4.4,{y-.43:.5f});'
 if cor:
  for j,p in enumerate(powers):
   if total>=p:t+=note(j*1.3,y-1.05,str(total//p%10),G,13)
 else:t+=note(1.95,y-1.05,'Somme à calculer',B,10)
 t+=note(1.95,y-2.0,'M : milliers ; C : centaines',B,9)
 t+=note(1.95,y-2.55,'D : dizaines ; U : unités',B,9)
 if cor and carries:t+=note(1.95,y-3.2,'Petits chiffres verts : groupes reportés.',B,9)
 SPECS[CURRENT]=dict(nums=list(nums),total=total,rows=rows,carries=carries,cor=cor)
 return '\\begin{tikzpicture}\n'+t+'\n\\end{tikzpicture}'
def add(name,nums,cor):
 global CURRENT
 CURRENT=name;FIGURES[name]=addition(nums,cor)
add('c_alignement',[405,78],False)
add('c_sans_retenue',[234,125],True)
add('c_deux_retenues',[386,257],True)
add('c_trois_nombres',[186,47,238],True)
add('c_mille',[642,358],True)
add('f_retenues',[386,257],True)
for j,nums in enumerate([[234,125],[405,78],[368,247],[642,358],[579,321],[186,47,238],[234,7],[278,146],[185,76,239],[307,286]],1):
 add(f'ex{j}_en',nums,False)
 add(f'ex{j}_cor',nums,True)
''',encoding='utf-8')
print('26 figures calculées.')
