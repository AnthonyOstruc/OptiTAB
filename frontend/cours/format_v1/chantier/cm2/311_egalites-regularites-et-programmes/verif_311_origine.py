# -*- coding: utf-8 -*-
"""Calculs indépendants, programmes exécutés, parcours simulés et TikZ relu."""
from pathlib import Path
import hashlib,importlib.util,json,re
import sympy as sp
D=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('fig311',D/'figures/figures.py');f=importlib.util.module_from_spec(spec);spec.loader.exec_module(f)
N=0
def eq(a,b,m):
 global N
 assert a==b,(m,a,b)
 N+=1
def near(a,b,m):eq(abs(a-b)<1e-6,True,m)
x=sp.Symbol('x')
for left,right,answer in [(20+x,347,327),(x-1,3999,4000),(x*10,24*5,12),(x+239,144+237,142),(2*x-5,23,14),(x-57,142-54,145),(3*x-4,20,8)]:eq(sp.solve(sp.Eq(left,right),x),[answer],'égalité indépendante');eq(left.subs(x,answer),right,'substitution')
eq([(s,c) for s in range(51) for c in range(51) if 2*s+c==50 and s+c==30],[(20,10)],'pesées résolution exhaustive');eq(50-30,20,'ciseaux');eq(30-20,10,'crayon');eq(20+20+10,50,'pesée un');eq(20+10,30,'pesée deux');eq(18//2,9,'triangle');eq(14-9,5,'rond');eq(9+9,18,'triangles');eq(9+5,14,'triangle et rond')
eq((34-6)//2,14,'petite part cours');eq(14+6,20,'grande part cours');eq(14+20,34,'total cours');eq(20-14,6,'différence cours')
add=[5]
for _ in range(99):add.append(add[-1]+3)
eq(add[:7],[5,8,11,14,17,20,23],'suite additive');eq(add[99],302,'centième terme');eq(5+99*3,302,'quatre-vingt-dix-neuf ajouts');eq(2+100*3,302,'autre organisation')
mult=[4]
for _ in range(6):mult.append(mult[-1]*3)
eq(mult,[4,12,36,108,324,972,2916],'suite multiplicative');eq([2,4,6,8],[2+2*k for k in range(4)],'règle additive possible');eq([2,4,8,16],[2*2**k for k in range(4)],'règle double possible')
zig=[50]
for k in range(8):zig.append(zig[-1]+(9 if k%2==0 else -3))
eq(zig,[50,59,56,65,62,71,68,77,74],'alternance')
doub=[7]
for _ in range(6):doub.append(2*doub[-1]+1)
eq(doub,[7,15,31,63,127,255,511],'double plus un');eq([b-a for a,b in zip(doub,doub[1:])],[8,16,32,64,128,256],'écarts doubles')
# Programme exécuté en conservant les intermédiaires.
def prog(n):
 a=n+2;b=a*4;c=b-3;return [a,b,c]
eq(prog(6),[8,32,29],'programme six');eq(prog(10),[12,48,45],'programme dix');eq([6*4,6*4+2,6*4+2-3],[24,26,23],'programme ordre modifié');eq((77+3)//4-2,18,'inverse');eq(prog(18),[20,80,77],'vérification inverse')
for n in [1,2,3,4,8,10,100]:eq(4*n+1,len(f.cross_cells(n)),'motif exact par cellules')
eq(4*4+1,17,'étape quatre');eq(4*10+1,41,'étape dix');eq(4*100+1,401,'étape cent');eq((33-1)//4,8,'rang inverse');eq(5+99*4,401,'ajouts inverse')
# Analyse des carreaux réellement dessinés : coordonnées et nombre, pas un simple titre.
rectpat=r'\(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\)'
for key,groups in [('311_motifs_enonce',[(1,0),(2,1.8),(3,4.2)]),('311_cours_motifs',[(1,0),(2,1.8),(3,4.2)]),('311_motifs_corrige',[(4,2)])]:
 rs=[tuple(map(float,z)) for z in re.findall(rectpat,f.FIGURES[key])];eq(len(rs),sum(4*r+1 for r,cx in groups),'nombre carreaux TikZ '+key)
 for r,cx in groups:
  expected={(round(cx+.3*i,6),round(.3*j,6)) for i in range(-r,r+1) for j in range(-r,r+1) if i==0 or j==0}
  actual={(round((a+c)/2,6),round((b+d)/2,6)) for a,b,c,d in rs if (round((a+c)/2,6),round((b+d)/2,6)) in expected}
  eq(actual,expected,'croix exacte '+key)
 for a,b,c,d in rs:near(c-a,.3,'largeur carreau');near(d-b,.3,'hauteur carreau')
for n,out in [(3,17),(5,27),(8,42),(20,102)]:eq(n*5+2,out,'machine');eq(n*5+2-out,0,'écart machine')
eq([4*5,4*5+3],[20,23],'programme A pour quatre');eq([4*6,4*6-1],[24,23],'programme B pour quatre');eq(5*5+3,28,'A pour cinq');eq(5*6-1,29,'B pour cinq')
eq((161-11)//6,25,'part verte');eq(25*4,100,'rouges');eq(25+11,36,'bleues');eq(25+100+36,161,'total billes');eq(36-25,11,'relation additive');eq(100//25,4,'relation multiplicative')
# Tous les chemins sont simulés case par case, sans dépendre de figures.py.
dirs=[(1,0),(0,1),(-1,0),(0,-1)]
def simulate(pos,direction,commands):
 visited=[pos];states=[(pos,direction)]
 for op,n in commands:
  if op=='L':direction=(direction+1)%4
  elif op=='R':direction=(direction-1)%4
  elif op=='H':direction=(direction+2)%4
  else:
   dx,dy=dirs[direction];sign=1 if op=='F' else -1
   for _ in range(n):pos=(pos[0]+sign*dx,pos[1]+sign*dy);visited.append(pos)
  states.append((pos,direction))
 return visited,states
go=[('F',1),('L',1),('F',2),('R',1),('F',2)];back=[('H',1),('F',2),('L',1),('F',2),('R',1),('F',1)]
vis,states=simulate((1,1),0,go);eq(vis,[(1,1),(2,1),(2,2),(2,3),(3,3),(4,3)],'aller toutes cases');eq(states[-1],((4,3),0),'E4 vers droite');eq((2,3) in vis,True,'passage C4');eq(set(vis).isdisjoint({(3,1),(3,2)}),True,'évite D2 D3')
vb,sb=simulate((4,3),0,back);eq(vb,list(reversed(vis)),'retour même chemin inversé');eq(sb[-1],((1,1),2),'B2 vers gauche');eq(set(vb).isdisjoint({(3,1),(3,2)}),True,'retour obstacles')
vr,sr=simulate((4,3),0,[('L',1),('B',1)]);eq(sr[-1],((4,2),1),'E3 regard haut');eq(vr,[(4,3),(4,2)],'recul sans tourner')
vc,sc=simulate((1,1),0,[('F',2),('L',1),('F',1)]);eq(sc[-1],((3,2),1),'cours D3 vers haut')
def notation(p):return chr(65+p[0])+str(p[1]+1)
eq(list(map(notation,vis)),f.GO_ROUTE,'trajet déclaré figure');eq(list(map(notation,vb)),f.BACK_ROUTE,'retour déclaré');eq(list(map(notation,vc)),f.COURSE_ROUTE,'trajet cours déclaré')
for p in vis+vb+vr+vc:eq(all(0<=z<5 for z in p),True,'reste dans quadrillage')
for s in ['A1','B2','C4','D2','D3','E3','E4']:
 expected=(ord(s[0])-65+.5,int(s[1])-.5);eq(f.cell(s),expected,'coordonnées de case')
for key,expected in [('311_chemin_corrige',[(('B2'),('C2')),(('C2'),('C4')),(('C4'),('E4'))]),('311_cours_quadrillage',[('B2','D2'),('D2','D3')]),('311_recul_corrige',[('E4','E3')])]:
 t=f.FIGURES[key];segments=re.findall(r'\\draw\[otGreenDark,[^]]*\] \(([-\d.]+),([-\d.]+)\)--\(([-\d.]+),([-\d.]+)\);',t);eq(len(segments),len(expected),'segments verts réels '+key)
 for z,(a,b) in zip(segments,expected):eq(tuple(map(float,z)),f.cell(a)+f.cell(b),'segment TikZ exact')
eq('otGreenDark' in f.FIGURES['311_chemin_enonce'],False,'pas de chemin réponse')
eq('×2' in f.FIGURES['311_commande_enonce'],False,'opération de prix non révélée')
eq('+5' in f.FIGURES['311_commande_enonce'],False,'complément fixe non révélé')
for value in ['18','14','9','5']:eq(' {'+value+'};' in f.FIGURES['311_cours_symboles'],True,'valeur dans la figure de symboles')
for key,direction,box in [('311_cours_quadrillage','haut',(3,2,4,3)),('311_recul_corrige','haut',(4,2,5,3)),('311_chemin_corrige','droite',(4,3,5,4))]:
 arrows=re.findall(r'\\draw\[otNavy,[^]]*->\] \(([-\d.]+),([-\d.]+)\)--\(([-\d.]+),([-\d.]+)\);',f.FIGURES[key]);a,b,c,d=map(float,arrows[-1]);xmin,ymin,xmax,ymax=box
 eq(xmin<a<xmax and xmin<c<xmax and ymin<b<ymax and ymin<d<ymax,True,'flèche de regard reste dans la case')
 eq((c>a and d==b) if direction=='droite' else (c==a and d>b),True,'regard final dans le bon sens')
# Chaînes de calcul effectivement dessinées.
for key,vals in [('311_cours_egalite',[8,24,20]),('311_egalite_corrige',[14,28,23]),('311_cours_programme',[6,8,32,29]),('311_programme_corrige',[6,8,32,29]),('311_commande_corrige',[12,24,29])]:
 got=re.findall(r' at \(0\.0000000,[-\d.]+\) \{(\d+)\};',f.FIGURES[key]);eq(list(map(int,got)),vals,'valeurs TikZ '+key)
eq([12*2,12*2+5],[24,29],'commande douze');eq((45-5)//2,20,'commande inverse');eq(20*2+5,45,'commande vérifiée');eq(max(n for n in range(1,101) if n*2+5<=50),22,'maximum budget');eq(22*2+5,49,'prix maximum');eq(23*2+5,51,'lot suivant');eq([22+3,(22+3)*2,(22+3)*2-1],[25,50,49],'trois instructions maximum');eq(sp.expand((x+3)*2-1),2*x+5,'programme équivalent')
texts={p.name:p.read_text(encoding='utf8') for p in [D/'cours_312.txt',D/'fiche_250.txt',D/'exercices.txt']};arith=0
for name,t in texts.items():
 eq(any(ord(c)<32 and c not in '\n\r' for c in t),False,'pas de contrôle '+name);eq(bool(re.search(r'(?<![\\a-z])imes|rac\{|qrt\{',t)),False,'commandes intactes '+name)
 for m in re.findall(r'\$([^$\n]+)\$',t):
  ps=m.replace(r'\times','*').replace(r'\div','/').split('=')
  for a,b in zip(ps,ps[1:]):
   if all(re.fullmatch(r'[0-9+*/() .\-]+',s) for s in [a,b]):eq(sp.sympify(a,rational=True),sp.sympify(b,rational=True),'calcul extrait '+m);arith+=1
eq(arith>=100,True,'calculs extraits');ex=texts['exercices.txt'];ids=list(map(int,re.findall(r'^Id: (\d+)$',ex,re.M)));eq(ids,[4263,4264,4265,4267,4273,4275,4278,4279,4283,4282],'progression')
blocks=[b for b in re.split(r'^===[ \t]*$',ex,flags=re.M) if re.search(r'^Id: \d+$',b,re.M)];eq(len(blocks),10,'dix tâches importables')
for b in blocks:
 eq(set(re.findall(r'^(Énoncé|Étapes|Solution):[ \t]*$',b,re.M)),{'Énoncé','Étapes','Solution'},'rubriques');eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'questions');eq(b.count('::: methode'),4,'méthodes');eq(b.count('::: resultat'),4,'résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente')
meta=json.loads((D/'sauvegardes/311_source_initiale/meta.json').read_text(encoding='utf8'));ret=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)));eq(ret,set(e['id'] for e in meta['exercices'])-set(ids),'retraits exacts');eq(len(ret),11,'onze variantes');eq(len([k for k in f.FIGURES if k.startswith('311_')]),40,'40 figures (29 + 11 de la reprise des schémas)');eq(all(('311_q4_%s'%k) in f.FIGURES for k in ('4263', '4264', '4265', '4267', '4273', '4275', '4278', '4279', '4283', '4282')),True,'figures de question 4 présentes')
C=json.loads((D/'figures/correspondance.json').read_text(encoding='utf8'));eq(isinstance(C,dict),True,'correspondance lue')
for cat,docs in [('cours',{'312':texts['cours_312.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for eid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(C[cat][eid]),'appels image '+eid)
  for z in C[cat][eid].values():eq(z['fichier'][:-4] in f.FIGURES,True,'figure définie');eq(len(z['alt'])>=15,True,'alt explicite')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/311_source_initiale'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_311 : {N} contrôles réussis ; {arith} calculs extraits, 40 questions et 29 figures.')
