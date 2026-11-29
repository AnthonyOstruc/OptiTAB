from pathlib import Path
import ast
D=Path(__file__).resolve().parent
old=D.parent/'400_enqueter-et-construire-un-graphique'
src=(old/'figures/figures.py').read_text(encoding='utf-8');tree=ast.parse(src)
code="FIGURES={};SPECS={};CURRENT=''\nB='otNavy';G='otGreenDark'\n"
code+="SERIES={'votes':(['Lecture','Dessin','Ballon'],[4,3,6],'Votes pour une activité'),'ajout':(['Lecture','Dessin','Ballon'],[4,5,6],'Après deux votes Dessin')}\n"
for node in tree.body:
 if isinstance(node,ast.FunctionDef) and node.name in ['xy','label','add','chart']:code+=ast.get_source_segment(src,node)+'\n'
code=code.replace('Nombre de personnes','Nombre de votes').replace('Une graduation = une personne','Une graduation = un vote')
code=code.replace("if cor:\n   if v:","if v:") if False else code
# Pour une activité de lecture, les barres bleues sont des données ; seuls les nombres
# au sommet et les conclusions sont réservés au corrigé.
code=code.replace("  if cor:\n   if v:t+=", "  if v:t+=")
code=code.replace("   t+=label(x,v+.5,str(v),G,11)","  if cor:t+=label(x,v+.5,str(v),G,11)")
code=code.replace("\\fill[otGreenDark!10]", "\\fill[otNavy!5]").replace("\\draw[otGreenDark,line width=.9pt]", "\\draw[otNavy,line width=.9pt]")
code+=r'''
TABLES={
 'transport':dict(rows=['À pied','À vélo'],columns=['Lundi','Mardi'],values=[[8,10],[5,7]],title='Élèves à pied ou à vélo',target=(1,1)),
 'livres':dict(rows=['BD','Albums'],columns=['Équipe A','Équipe B'],values=[[3,5],[4,2]],title='Livres empruntés par les élèves',target=(0,1))}
def double(key='transport',cor=False,mode='case'):
 data=TABLES[key];xs=[0,2.5];ys=[1,-.5];t=label(0,4.2,data['title'],B,12)
 if cor:
  r,c=data['target'];x=xs[c];y=ys[r]
  t+=rf'\fill[otGreenDark!7] ({x-1.25},{y-.75}) rectangle ({x+1.25},{y+.75});'
 for x in [-3.8,-1.25,1.25,3.8]:t+=rf'\draw[otMuted!50] ({x},-1.25)--({x},3.25);'
 for y in [-1.25,.25,1.75,3.25]:t+=rf'\draw[otMuted!50] (-3.8,{y})--(3.8,{y});'
 t+=label(-2.5,2.5,'Transport' if key=='transport' else 'Livre',B,11)
 for j,n in enumerate(data['columns']):t+=label(xs[j],2.5,n,B,11)
 for i,n in enumerate(data['rows']):
  t+=label(-2.5,ys[i],n,B,11)
  for j,v in enumerate(data['values'][i]):t+=label(xs[j],ys[i],str(v),G if cor and (i,j)==data['target'] else B,11)
 if cor:
  totals=[sum(row[j] for row in data['values']) for j in range(2)]
  t+=label(0,-2.3,(r'Lundi : 13 ; mardi : 17\\Écart des totaux : 4 élèves' if mode=='totals' else r'À vélo mardi : 7 élèves\\Lire la ligne et la colonne') if key=='transport' else r'Équipe A : 7 ; équipe B : 7\\BD : deux élèves de plus en B',G,11)
 else:t+=label(0,-2.5,'Données à lire avec leurs en-têtes',B,11)
 SPECS[CURRENT]=dict(type='double',cor=cor,key=key,rows=data['rows'],columns=data['columns'],values=data['values'],target=data['target'],xs=xs,ys=ys,mode=mode)
 return t
add('c_case',double,'transport',True)
add('c_totaux',double,'transport',True,'totals')
add('c_barres',chart,'votes',True)
add('c_ajout',chart,'ajout',True)
add('f_case',double,'transport',True)
for k in range(1,11):
 for cor,suffix in [(False,'en'),(True,'cor')]:
  if k in [1,2,3,8,9,10]:add(f'ex{k}_{suffix}',double,'livres' if k==10 else 'transport',cor,'totals' if k!=10 else 'case')
  else:add(f'ex{k}_{suffix}',chart,'votes',cor)
'''
(D/'figures').mkdir(exist_ok=True);(D/'figures/figures.py').write_text(code,encoding='utf-8')
compiler=(old/'400_compiler.py').read_text(encoding='utf-8').replace('400','401').replace("'401':['c_releve','c_tableau','c_barres','c_fruits']","'402':['c_case','c_totaux','c_barres','c_ajout']").replace("'339':['f_barres']","'340':['f_case']")
compiler=compiler.replace("['chart','table','tally']","['chart','double']").replace('Enquête : catégories, relevé et effectifs ; graphique gradué de un en un, une graduation représente une personne.','Tableau à double entrée ou barres : données lisibles, noms et unité ; croiser les deux critères ou lire les hauteurs depuis zéro.')
compiler=compiler.replace("[5228,5229,5227,5230,5231,5232,5235,5234,5233,'nouveau-1']","[5238,5236,5237,5241,5240,5239,5243,5244,5242,'nouveau-1']")
(D/'401_compiler.py').write_text(compiler,encoding='utf-8')
(D/'401_capturer.mjs').write_text((old/'400_capturer.mjs').read_text(encoding='utf-8'),encoding='utf-8')
(D/'401_qa.py').write_text((old/'400_qa.py').read_text(encoding='utf-8').replace('400','401').replace('c401-','c402-').replace('f339-','f340-'),encoding='utf-8')
print('25 figures générées.')
