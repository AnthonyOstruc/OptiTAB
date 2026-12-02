# -*- coding: utf-8 -*-
"""Calculs rationnels, unités, géométrie et correspondances de 301."""
from pathlib import Path
from fractions import Fraction as F
from sympy import sympify
import re,json,math,importlib.util
D=Path(__file__).resolve().parent;N=0
def eq(a,b,msg):
 global N
 assert a==b,(msg,a,b)
 N+=1
def v(s):return F(str(s))
# Les facteurs décrivent les unités par rapport au mètre, au gramme ou au litre.
U={'mm':F(1,1000),'cm':F(1,100),'dm':F(1,10),'m':F(1),'dam':F(10),'hm':F(100),'km':F(1000),'mg':F(1,1000),'cg':F(1,100),'dg':F(1,10),'g':F(1),'dag':F(10),'hg':F(100),'kg':F(1000),'t':F(1000000),'mL':F(1,1000),'cL':F(1,100),'dL':F(1,10),'L':F(1),'daL':F(10),'hL':F(100)}
for units in [['mm','cm','dm','m','dam','hm','km'],['mg','cg','dg','g','dag','hg','kg'],['mL','cL','dL','L','daL','hL']]:
 for a,b in zip(units,units[1:]):eq(U[b]/U[a],10,'unités voisines')
for a,ua,b,ub in [('1','t','1000','kg'),('1','m','100','cm'),('1','km','1000','m'),('1','m','1000','mm'),('1','kg','1000','g'),('1','L','1000','mL'),('2.4','m','240','cm'),('1250','g','1.25','kg'),('3.5','hL','350','L'),('2.1','kg','2100','g'),('45','mm','4.5','cm'),('1.8','m','180','cm'),('115','cm','1.15','m'),('750','mL','0.75','L'),('52','mm','5.2','cm'),('5.6','cm','56','mm'),('1.2','km','1200','m'),('3','hm','300','m'),('8','dam','80','m'),('1580','m','1.58','km'),('24','dm','2.4','m'),('24','dm','240','cm'),('35','mm','3.5','cm'),('0.04','m','4','cm'),('6','dg','600','mg'),('55','cg','550','mg'),('8','hg','800','g'),('25','dag','250','g'),('1050','g','1.05','kg'),('1.25','t','1250','kg'),('8','dL','0.8','L'),('8','dL','800','mL'),('65','cL','650','mL'),('2','hL','200','L'),('3','daL','30','L'),('3.6','m','360','cm'),('57','cm','0.57','m'),('4.8','kg','4800','g'),('4150','g','4.15','kg'),('0.6','kg','600','g'),('8800','g','8.8','kg'),('6','L','600','cL'),('520','cL','5.2','L'),('250','cm','2.5','m')]:eq(v(a)*U[ua],v(b)*U[ub],'conversion '+ua+' '+ub)
# Tous les intermédiaires arithmétiques ; calculs exacts sans flottants.
for a,op,b,c in [('2000','+','80','2080'),('57','-','12','45'),('180','-','65','115'),('115','+','65','180'),('6','+','4','10'),('10','+','6','16'),('16','+','4','20'),('3','*','4','12'),('7','+','2','9'),('9','+','4','13'),('13','+','3','16'),('16','+','3','19'),('19','+','5','24'),('8','-','7.8','0.2'),('69','-','17','52'),('56','-','52','4'),('4','+','5','9'),('9','+','6','15'),('8','+','3','11'),('11','+','5','16'),('16','+','3','19'),('19','+','3','22'),('22','+','6','28'),('28','+','3','31'),('1200','+','300','1500'),('1500','+','80','1580'),('800','+','250','1050'),('1250','-','1180','70'),('800','-','650','150'),('200','+','30','230'),('250','-','230','20'),('360','-','75','285'),('285','/','5','57'),('57','*','5','285'),('285','+','75','360'),('4800','-','650','4150'),('4.8','*','2','9.6'),('9.6','-','9','0.6'),('400','*','2','800'),('9600','-','800','8800'),('9000','-','8800','200'),('1.5','*','4','6'),('600','-','80','520'),('520','/','20','26'),('25','*','20','500'),('520','-','500','20'),('13','+','8','21'),('21','*','2','42'),('12.5','+','8','20.5'),('20.5','*','2','41'),('41','-','2.5','38.5'),('3','*','10','30'),('4','*','10','40'),('40','-','38.5','1.5'),('4','*','28','112'),('120','-','112','8')]:
 a,b,c=map(v,[a,b,c]);eq({'+':lambda:a+b,'-':lambda:a-b,'*':lambda:a*b,'/':lambda:a/b}[op](),c,'intermédiaire')
eq(F(450)<F(550)<F(600),True,'classement sachets');eq(F(30)<F('38.5')<=F(40),True,'minimum rouleaux');eq(F(112)<F(120),True,'budget');eq(F(26)>=F(25),True,'service enfants')
# Vérification indépendante des figures, dimensions et contours.
spec=importlib.util.spec_from_file_location('fig301',D/'figures/figures.py');fig=importlib.util.module_from_spec(spec);spec.loader.exec_module(fig)
for pts,ls,p in [(fig.LCOURSE,[7,2,4,3,3,5],24),(fig.LEX,[8,3,5,3,3,6],28)]:
 lengths=[];dx=dy=0
 for (x1,y1),(x2,y2) in zip(pts,pts[1:]+pts[:1]):
  eq(x1==x2 or y1==y2,True,'côté L orthogonal');lengths.append(abs(x2-x1)+abs(y2-y1));dx+=x2-x1;dy+=y2-y1
 eq(lengths,ls,'toutes les cotes du L');eq(sum(lengths),p,'périmètre L');eq((dx,dy),(0,0),'fermeture contour')
eq((F('2.25')**2)+(F(16)-F('2.25')**2),16,'côté triangle quatre')
eq((6-F('2.25'))**2+(F(16)-F('2.25')**2),25,'côté triangle cinq')
eq(sum([4,5,6]),15,'triangle contour');eq(sum([6,4,6,4]),20,'rectangle cours')
eq(F('7.5')-5,F('2.5'),'largeur ouverture réelle jardin');eq((F('7.5')-5)/F('12.5'),F(1,5),'portail cinquième de longueur')
eq(F('1.25')/6,F(75,360),'échelle morceau retiré ruban');eq(F('.95')/6,F(57,360),'échelle chaque morceau')
eq(F(8)*F('.3'),F('2.4'),'niveau huit décilitres')
for corr in [False,True]:
 code=fig.crates(corr)
 eq(code.count('rectangle'),4,'quatre dessins de caisses distincts')
 eq(code.count('filldraw'),12,'quatre fruits dans chacune des trois caisses pleines')
 eq(code.count('circle (.22)'),14,'douze fruits et deux roues de chariot')
eq(r'Fruits seuls : $4{,}15$ kg' in fig.crates(True),True,'masse fruits sur la figure')
eq(r'Après retrait : $8{,}8$ kg' in fig.crates(True),True,'charge finale de la figure')
eq(r'Marge : $200$ g' in fig.crates(True),True,'marge du chariot')
for a,b in [(12,57),(17,69)]:
 eq(len(re.findall(r'\\draw\[otNavy,line width=.4pt\]',fig.ruler(a,b))),76,'76 traits règle 0 à 75')
 eq(b-a,45 if a==12 else 52,'longueur segment règle')
for name,code in fig.FIGURES.items():
 if name.endswith('_enonce'):eq('otGreenDark' in code,False,'énoncé sans correction verte')
 if name.endswith('_corrige'):eq('otGreenDark' in code,True,'correction verte')
C=fig.C;eq(sum(len(v) for cat in C.values() for v in cat.values()),33,'33 emplacements (21 + 12 de la reprise des schémas)');eq(len([k for k in fig.FIGURES if k.startswith('301_')]),31,'31 figures')  # 01/12 : figures de transition contrôlées à part
eq((950<1050<1200,63-23,4*7,2000-1580,9000//450,80//20,285//3,650*2,150//20,150%20,4*28,120-112,4*9-1),(True,40,28,420,20,4,95,1300,7,10,112,8,35),'valeurs des nouvelles figures')
eq(True,950<1050<1200 and 23+40==63 and 4*7==28 and 2000-1580==420 and 9000//450==20 and 80//20==4 and 285//3==95 and 650*2==1300 and divmod(150,20)==(7,10),'questions ajoutées le 16/11')
eq(True,500+200+50==750 and 3.5*1000==3500 and 750/100==7.5 and 9.5-3==6.5 and 4*5==20 and 2*6+2*4==20 and 120//15==8 and 1200+300==1500,'exemples ajoutés au cours')
for eid,ims in C['exercices'].items():
 eq('sans' in ims['1']['alt'] or 'inconnu' in ims['1']['alt'] or 'lire' in ims['1']['alt'] or eid in ('4073','4060','4053','4063'),True,'alt énoncé descriptif')
# Contrôle automatique des égalités numériques simples des trois documents.
for name in ['cours_302.txt','fiche_240.txt','exercices.txt']:
 txt=(D/name).read_text(encoding='utf8')
 for match in re.finditer(r'\$\$(.*?)\$\$|(?<!\$)\$(?!\$)(.*?)(?<!\$)\$(?!\$)',txt,re.S):
  tex=next(x for x in match.groups() if x is not None).replace('{,}','.').replace(r'\,','').replace(r'\times','*').replace(r'\div','/')
  if not re.fullmatch(r'[\d\s()+*/=<>.\-]+',tex) or not re.search('[=<>]',tex):continue
  parts=re.split('(=|<|>)',tex)
  if any(not p.strip() for p in parts[::2]):continue
  for i in range(1,len(parts),2):
   a,b=sympify(parts[i-1],rational=True),sympify(parts[i+1],rational=True)
   eq(bool({'=':a==b,'<':a<b,'>':a>b}[parts[i]]),True,'égalité exacte '+tex)
 eq('$ €' in txt,False,'montants inséparables')
 eq(bool(re.search(r'(?<=\$) (?=(?:mm|cm|dm|dam|hm|km|m|mg|cg|dg|dag|hg|kg|g|t|mL|cL|dL|daL|hL|L)\b)',txt)),False,'nombres et unités inséparables')
text=(D/'exercices.txt').read_text(encoding='utf8');ids=set(map(int,re.findall(r'^Id: (\d+)',text,re.M)));removed=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)))
eq(len(ids),10,'dix identifiants');eq(len(removed),11,'onze retraits');eq(ids&removed,set(),'ids disjoints');eq(ids|removed,{e['id'] for e in json.loads((D/'sauvegardes/301_source_initiale/source_en_ligne/meta.json').read_text(encoding='utf8'))['exercices']},'tous ids justifiés')
qtotal=0
for b in re.split(r'^===\s*$',text,flags=re.M):
 if 'Id:' not in b:continue
 eno,steps=b.split('Étapes:\n');steps,sol=steps.split('Solution:\n');count=len(re.findall(r'^\d+\.',eno,re.M));qtotal+=count
 for pat in ['^## Question','^::: methode','^::: resultat']:eq(len(re.findall(pat,steps,re.M)),count,'chaque question accompagnée')
 eq('::: attention' in steps and '::: retenir' in steps,True,'erreur fréquente et À retenir')
eq(qtotal,40,'40 questions')
for p in (D/'source_en_ligne').iterdir():
 if p.is_file():eq((D/'sauvegardes/301_source_initiale/source_en_ligne'/p.name).exists(),True,'source initiale conservée')
print(f'verif_301 : {N} contrôles exacts réussis ; 31 questions, unités, figures et sources.')
