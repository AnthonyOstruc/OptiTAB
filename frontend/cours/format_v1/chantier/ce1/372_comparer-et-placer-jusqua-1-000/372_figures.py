from pathlib import Path
D=Path(__file__).resolve().parent
(D/'figures/images').mkdir(parents=True,exist_ok=True)
source=r'''from pathlib import Path
B='otNavy';G='otGreenDark';FIGURES={};SPECS={};CURRENT=''
def rec(kind,**kw):SPECS.setdefault(CURRENT,[]).append(dict(kind=kind,**kw))
def note(x,y,t,c=B,size=10):return rf'\node[text={c},font=\otRegular\fontsize{{{size}}}{{{size+2}}}\selectfont,align=center] at ({x:.5f},{y:.5f}) {{{t}}};'
def draw(x,y,a,b,c=B):return rf'\draw[{c},line width=.8pt] ({x:.5f},{y:.5f})--({a:.5f},{b:.5f});'
def pic(t):return '\\begin{tikzpicture}\n'+t+'\n\\end{tikzpicture}'
def num(n):return r'$1\,000$' if n==1000 else str(n)
def axis(start,end,step,known,points=(),cor=False,y=0):
 assert (end-start)%step==0
 x=lambda n:6.6*(n-start)/(end-start)
 t=draw(0,y,6.85,y)
 t+=draw(6.85,y,6.69,y+.08)+draw(6.85,y,6.69,y-.08)
 vals=list(range(start,end+1,step))
 for j,v in enumerate(vals):
  t+=draw(x(v),y-.10,x(v),y+.10)
  if v in known:t+=note(x(v),y-.5-(.55 if j%2 else 0),num(v))
 for j,(name,v) in enumerate(points):
  assert start<=v<=end
  c=G if cor else B
  t+=rf'\fill[{c}] ({x(v):.5f},{y:.5f}) circle (.045);'
  label=name if name==str(v) else name+(f' : {num(v)}' if cor else '')
  t+=note(x(v),y+.65+.8*(j%2),label,c)
 rec('axis',start=start,end=end,step=step,known=list(known),points=list(points),width=6.6,cor=cor)
 return t
def linefig(start,end,step,known,points=(),cor=False,title=None):
 t=note(3.3,1.6,title) if title else ''
 return pic(t+axis(start,end,step,known,points,cor))
def distance(start,end,mid,cor=False):
 t=axis(start,end,1,[start,end],[(str(mid),mid)],False)
 if cor:
  for a,b,lab in [(start,mid,mid-start),(mid,end,end-mid)]:
   x1=6.6*(a-start)/(end-start);x2=6.6*(b-start)/(end-start)
   t+=draw(x1,1.5,x2,1.5,G)+draw(x1,1.38,x1,1.62,G)+draw(x2,1.38,x2,1.62,G)
   t+=note((x1+x2)/2,2.0,f'{lab} unités',G,9)
  rec('distances',values=[start,mid,end],distances=[mid-start,end-mid])
 return pic(t)
def cards(values,cor=False):
 seq=sorted(values) if cor else list(values)
 t=''
 if cor:
  for j,v in enumerate(seq):
   x=1.55*j;t+=note(x,0,str(v),G,11)
   if j<len(seq)-1:t+=note(x+.775,0,'$<$',G,11)
 else:
  for j,v in enumerate(seq):
   x=2.1*(j%3);y=-1.4*(j//3)
   t+=rf'\draw[otNavy,line width=.7pt] ({x-.7:.4f},{y-.4:.4f}) rectangle ({x+.7:.4f},{y+.4:.4f});'
   t+=note(x,y,str(v),B,11)
 rec('cards',values=seq,cor=cor)
 return pic(t)
def pairs(cor=False):
 t='';vals=[(306,360),(721,719),(500,500)]
 for j,(a,b) in enumerate(vals):
  y=-1.5*j;t+=note(0,y,str(a),B,11)+note(3,y,str(b),B,11)
  t+=note(1.5,y,'$'+('<' if a<b else '>' if a>b else '=')+'$' if cor else '?',G if cor else B,12)
 rec('pairs',values=vals,cor=cor)
 return pic(t)
def compare_course():
 t=''
 for j,n in enumerate([347,374]):
  y=-2.1*j
  t+=note(-.2,y,str(n),B,11)
  for k,(word,digit) in enumerate(zip(['centaines','dizaines','unités'],[n//100,n//10%10,n%10])):
   t+=note(1.4+2*k,y,rf'{digit}\\{word}',G)
 t+=note(3,-3.3,'$347 < 374$',G,12)
 rec('compare',values=[347,374])
 return pic(t)
def bound_course():
 t=axis(600,700,10,[600,650,700],[('647',647)],False)
 t+=axis(640,650,1,[640,650],[('647',647)],False,y=-3.0)
 t+=note(3.3,-4.8,'Les deux encadrements de 647',G)
 rec('bounds',value=647,pairs=[(600,700),(640,650)])
 return pic(t)
def add(name,fn):
 global CURRENT
 CURRENT=name;FIGURES[name]=fn()
add('c_comparer',compare_course)
add('c_encadrer',bound_course)
add('c_pas',lambda:linefig(320,360,10,[320,330,340,350,360],title='Quatre intervalles de dix'))
add('c_distance',lambda:distance(640,650,647,True))
add('f_graduation',lambda:linefig(320,360,10,[320,330,340,350,360],[('A',350)],True))
for c in [False,True]:
 suffix='cor' if c else 'en'
 add(f'ex1_{suffix}',lambda c=c:linefig(400,500,10,[400,500],[('A',420),('B',450),('C',480)],c))
 add(f'ex2_{suffix}',lambda c=c:pairs(c))
 add(f'ex3_{suffix}',lambda c=c:cards([423,342,432,324,400],c))
 add(f'ex4_{suffix}',lambda c=c:distance(560,570,568,True) if c else linefig(550,580,1,[550,580],[('568',568)]))
 add(f'ex5_{suffix}',lambda c=c:linefig(798,803,1,[798,799,802,803], [('800',800),('801',801)] if c else [],c))
 add(f'ex6_{suffix}',lambda c=c:linefig(0,1000,100,[0,1000],[('A',600)]+([('B',400)] if c else []),c))
 add(f'ex7_{suffix}',lambda c=c:linefig(396,405,1,[396,400,405],[('École A',398),('École B',403)],c))
 add(f'ex8_{suffix}',lambda c=c:linefig(238,248,1,[240,241,242],[('Avant',238),('Après',246)] if c else [],c))
 add(f'ex9_{suffix}',lambda c=c:cards([509,490],c))
 add(f'ex10_{suffix}',lambda c=c:linefig(940,1000,10,[940,960,1000],[('A',970)],c))
'''
(D/'figures/figures.py').write_text(source,encoding='utf-8')
print('25 figures définies avec positions calculées.')
