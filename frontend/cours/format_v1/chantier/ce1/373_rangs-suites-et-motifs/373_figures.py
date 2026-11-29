from pathlib import Path
D=Path(__file__).resolve().parent;(D/'figures/images').mkdir(parents=True,exist_ok=True)
s=r'''B='otNavy';G='otGreenDark';FIGURES={};SPECS={};CURRENT=''
def rec(kind,**kw):SPECS.setdefault(CURRENT,[]).append(dict(kind=kind,**kw))
def note(x,y,t,c=B,size=10):return rf'\node[text={c},font=\otRegular\fontsize{{{size}}}{{{size+2}}}\selectfont,align=center] at ({x:.5f},{y:.5f}) {{{t}}};'
def line(x,y,a,b,c=B):return rf'\draw[{c},line width=.75pt] ({x:.5f},{y:.5f})--({a:.5f},{b:.5f});'
def box(x,y,t,c=B):
 return rf'\draw[otNavy,line width=.7pt] ({x-.43:.5f},{y-.35:.5f}) rectangle ({x+.43:.5f},{y+.35:.5f});'+note(x,y,t,c,11)
def pic(t):return '\\begin{tikzpicture}\n'+t+'\n\\end{tikzpicture}'
def motif(pattern,indices,cor=False):
 t=note(2.75,1.35,'Lecture depuis la gauche')
 for j,rank in enumerate(indices):
  x=(j%6)*1.1;y=-(j//6)*1.9
  letter=pattern[(rank-1)%len(pattern)]
  t+=box(x,y,letter,G if cor else B)
  t+=note(x,y-.70,str(rank),G if cor else B,9)
 t+=note(2.75,-1.25-1.9*((len(indices)-1)//6),'Nombres sous les cases : rangs',B,9)
 rec('motif',pattern=pattern,indices=list(indices),letters=[pattern[(n-1)%len(pattern)] for n in indices],cor=cor)
 return pic(t)
def file(total,rank,cor=False):
 t=note(3.2,2.1,f'File de {total} personnes')
 for x,head,value in [(0.8,'Devant',str(rank-1) if cor else '?'),(3.2,r'Personne\\étudiée','1 personne' if cor else f'rang {rank}e'),(5.6,'Derrière',str(total-rank) if cor else '?')]:
  t+=note(x,1.0,head)
  t+=rf'\draw[otNavy,line width=.7pt] ({x-1.1:.5f},-.45) rectangle ({x+1.1:.5f},.45);'+note(x,0,value,G if cor else B,10)
 if cor:t+=note(3.2,-1.2,f'{rank-1} + 1 + {total-rank} = {total}',G,11)
 rec('file',total=total,rank=rank,before=rank-1,after=total-rank,cor=cor)
 return pic(t)
def seq(values,known,cor=False,steps=None):
 t=note(2.75,1.4,'Cases dans l’ordre des rangs')
 for j,v in enumerate(values):
  x=(j%6)*1.1;y=-(j//6)*1.9
  t+=box(x,y,str(v) if cor or j in known else '?',G if cor else B)
  t+=note(x,y-.70,str(j+1),G if cor else B,9)
 t+=note(2.75,-1.25-1.9*((len(values)-1)//6),'Nombres sous les cases : rangs',B,9)
 if steps is not None:
  t+=note(2.75,2.3,'Pas successifs : '+', '.join(str(n) for n in steps),G,9)
 rec('seq',values=list(values),known=list(known),cor=cor,steps=steps)
 return pic(t)
def rankcourse():
 t=note(3.15,1.35,'Depuis la gauche')
 for j in range(8):
  x=j*.9;y=0
  t+=box(x,y,'X' if j==4 else r'$\bullet$',G if j==4 else B)
  t+=note(x,y-.7,f'{j+1}e',G if j==4 else B,9)
 t+=note(3.15,-1.5,'X : cinquième place',G)
 rec('rank',count=8,target=5)
 return pic(t)
def add(name,fn):
 global CURRENT
 CURRENT=name;FIGURES[name]=fn()
add('c_rangs',rankcourse)
add('c_file',lambda:file(30,24,True))
add('c_motif',lambda:motif('RST',range(1,10),True))
add('c_pas',lambda:seq([2,3,5,8,12,17],range(6),True,[1,2,3,4,5]))
add('f_motif',lambda:motif('RST',range(23,27),True))
for cor in [False,True]:
 suf='cor' if cor else 'en'
 add(f'ex1_{suf}',lambda cor=cor:motif('AB',range(37,42) if cor else range(1,7),cor))
 add(f'ex2_{suf}',lambda cor=cor:file(70,63,cor))
 add(f'ex3_{suf}',lambda cor=cor:file(105,100,cor))
 add(f'ex4_{suf}',lambda cor=cor:motif('ABC',range(58,64) if cor else range(1,10),cor))
 add(f'ex5_{suf}',lambda cor=cor:seq([125,135,145,155,165],[0,1,2],cor))
 add(f'ex6_{suf}',lambda cor=cor:seq([2,4,8,16,32,64],[0,1,2,3],cor))
 add(f'ex7_{suf}',lambda cor=cor:seq([2*j+1 for j in range(12)],[0,1,2,3],cor))
 add(f'ex8_{suf}',lambda cor=cor:seq([1,2,4,7,11,16,22],[0,1,2,3,4],cor))
 add(f'ex9_{suf}',lambda cor=cor:file(100,37,cor))
 add(f'ex10_{suf}',lambda cor=cor:motif('AAB',range(28,33) if cor else range(1,10),cor))
'''
(D/'figures/figures.py').write_text(s,encoding='utf-8')
p=D/'373_rediger.py';t=p.read_text(encoding='utf-8')
if "r'Dix motifs de trois" not in t:
 t=t.replace("'Dix motifs de trois", "r'Dix motifs de trois")
p.write_text(t,encoding='utf-8')
print('Figures prêtes pour compilation.')
