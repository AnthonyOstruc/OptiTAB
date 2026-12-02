# -*- coding: utf-8 -*-
"""Contrôles exacts des nombres, échanges, rangs, figures et structure."""
from pathlib import Path
from fractions import Fraction as F
import re,json,importlib.util
from sympy import sympify
D=Path(__file__).resolve().parent
N=0
def eq(a,b,label):
 global N
 assert a==b,(label,a,b)
 N+=1
def val(s):return F(s.replace(',','.'))
def calc(a,op,b,c):
 a,b,c=map(val,[a,b,c]);r={'+':lambda:a+b,'-':lambda:a-b,'*':lambda:a*b,'/':lambda:a/b}[op]()
 eq(r,c,f'{a}{op}{b}')
for a,op,b,c in [
('14.68','+','5.7','20.38'),('20','-','8.75','11.25'),('11.25','+','8.75','20'),('348','*','7','2436'),('2.35','*','12','28.2'),('235','*','12','2820'),('2.35','*','10','23.5'),('2.35','*','2','4.7'),('23.5','+','4.7','28.2'),('18.6','/','4','4.65'),('0.6','/','3','0.2'),('3.04','*','100','304'),('6.3','/','100','0.063'),('4.6','*','10','46'),('3.8','+','4.7','8.5'),('38','+','47','85'),('3','+','4','7'),('0.8','+','0.7','1.5'),('7','+','1.5','8.5'),('5.423','+','0.02','5.443'),('0.458','+','0.006','0.464'),('12.345','+','3','15.345'),('4.35','*','2','8.7'),('12.6','/','2','6.3'),('180','/','2','90'),('90','/','2','45'),('100','/','2','50'),('50','/','2','25'),('25','/','2','12.5'),('2.46','*','10','24.6'),('24.6','/','2','12.3'),('3.24','*','100','324'),('324','/','2','162'),('20','/','4','5'),
('13','+','9','22'),('12.75','+','8.6','21.35'),('30','-','21.35','8.65'),('21.35','+','8.65','30'),('25','*','12','300'),('126','*','4','504'),('126','*','20','2520'),('504','+','2520','3024'),('12.6','*','24','302.4'),('4.08','*','100','408'),('4.08','*','3','12.24'),('408','+','12.24','420.24'),('4.08','*','103','420.24'),('14.82','/','6','2.47'),('8.7','/','6','1.45'),('0.84','/','7','0.12'),
('2.7','+','3.7','6.4'),('8.6','+','7.8','16.4'),('27','+','37','64'),('86','+','78','164'),('4.452','+','0.03','4.482'),('0.457','-','0.003','0.454'),('0.457','+','0.007','0.464'),('13.625','+','2','15.625'),('13.625','-','3','10.625'),('6.35','*','2','12.7'),('13.6','/','2','6.8'),('140','/','2','70'),('70','/','2','35'),('260','/','2','130'),('130','/','2','65'),('65','/','2','32.5'),
('6.8','*','10','68'),('68','/','2','34'),('1.24','*','100','124'),('124','/','2','62'),('34','-','33','1'),('62','-','60','2'),('3.75','+','2.6','6.35'),('6.35','-','1.85','4.5'),('4.8','-','4.5','0.3'),('4.5','+','0.3','4.8'),('64.8','/','6','10.8'),('10.8','-','1.25','9.55'),('9.55','*','6','57.3'),('1.25','*','6','7.5'),('57.3','+','7.5','64.8'),('3.5','*','6','21'),('9','*','4','36'),('21','+','36','57'),('345','*','6','2070'),('875','*','4','3500'),('20.7','+','35','55.7'),('60','-','55.7','4.3'),('55.7','+','4.3','60')]:calc(a,op,b,c)
for factor,result in [(10,'4.07'),(100,'40.7'),(1000,'407')]:eq(val('0.407')*factor,val(result),'rangs multiplication')
for div,result in [(10,'6.3'),(100,'0.63'),(1000,'0.063')]:eq(F(63)/div,val(result),'rangs division')
eq(val('5.2')/100,val('0.052'),'millièmes')
for a in range(1,16,2):eq(F(a)/2,F(a//2)+F(1,2),'huit moitiés impaires')
for a,b in [(20,875),(30,2135)]:
 # Valeur conservée de l'échange à travers les zéros (en centièmes).
 top=[a//10-1,9,9,10]
 eq(sum(v*p for v,p in zip(top,[1000,100,10,1])),a*100,'échanges')
 eq(a*100-b,(1125 if a==20 else 865),'retrait par rangs')
spec=importlib.util.spec_from_file_location('f299',D/'figures/figures.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
for key,(a,b,q,steps) in m.DIVISIONS.items():
 eq(val(a)/b,val(q),'potence '+key)
 eq(len(a.replace(',',''))<=5,True,'dividende cinq chiffres maximum')
 eq(len(q.split(',')[-1])<=2,True,'quotient exact au centième')
 eq(steps[-1][0],'0','reste nul')
 for j in range(0,len(steps)-1,2):eq(int(steps[j][0])%b,0,'produit soustrait '+key)
for key,expected in [('cours',[16,26,24,20,20,0]),('a',[12,28,24,42,42,0]),('b',[6,27,24,30,30,0]),('c',[0,8,7,14,14,0]),('rouleau',[6,4,0,48,48,0])]:eq([int(s) for s,p in m.DIVISIONS[key][3]],expected,'intermédiaires potence')
for key,cols in [('cours',[[0,1],[1,2],[1,2],[2,3],[2,3],[3]]),('a',[[0,1],[1,2],[1,2],[2,3],[2,3],[3]]),('b',[[0],[0,1],[0,1],[1,2],[1,2],[2]]),('c',[[0],[1],[1],[1,2],[1,2],[2]]),('rouleau',[[0],[1],[1],[1,2],[1,2],[2]])]:
 code=m.FIGURES['299_cours_div' if key=='cours' else '299_div_'+key]
 for j,((digits,start),columns) in enumerate(zip(m.DIVISIONS[key][3],cols)):
  y=-.8-j*.73
  for digit,col in zip(digits,columns):eq(m.n(col*.64,y,'$'+digit+'$','otGreenDark') in code,True,'alignement exact de chaque chiffre de potence')
for name,a,b,total in [('299_cours_add',1468,570,2038),('299_add_corrige',1275,860,2135)]:
 carry=0;record=[]
 for power in range(4):
  s=(a//10**power)%10+(b//10**power)%10+carry;carry=s//10
  if carry:record.append(power+1)
 eq(record,[2,3],'retenues dans les unités et dizaines')
 eq(a+b,total,'total figure en centièmes')
eq(7*8,56,'retenue cinq du produit');eq(7*4+5,33,'retenue trois du produit');eq(7*3+3,24,'deux derniers chiffres du produit')
eq(m.n(-.7,-2.4,'$+$','otGreenDark') in m.FIGURES['299_mul_corrige'],True,'signe plus du second produit partiel')
for name,code in m.FIGURES.items():
 if name.endswith('_enonce'):eq('otGreenDark' in code,False,'aucune réponse verte '+name)
 if name.endswith('_corrige'):eq('otGreenDark' in code,True,'corrigé vert '+name)
text=(D/'exercices.txt').read_text(encoding='utf8')
ids=set(map(int,re.findall(r'^Id: (\d+)',text,re.M)));removed=set(map(int,re.findall(r'^(\d+)',(D/'exercices_retires.txt').read_text(encoding='utf8'),re.M)))
eq(len(ids),10,'dix distincts');eq(len(removed),11,'onze retraits');eq(ids&removed,set(),'ids disjoints')
eq(ids|removed,{x['id'] for x in json.loads((D/'sauvegardes/299_source_initiale/source_en_ligne/meta.json').read_text(encoding='utf8'))['exercices']},'tous ids justifiés')
for block in re.split(r'^===\s*$',text,flags=re.M):
 if 'Id:' not in block:continue
 eno,steps=block.split('Étapes:\n');steps,sol=steps.split('Solution:\n');count=len(re.findall(r'^\d+\.',eno,re.M))
 for pattern in ['^## Question','^::: methode','^::: resultat']:eq(len(re.findall(pattern,steps,re.M)),count,'chaque question accompagnée')
 eq('::: attention' in steps,True,'erreur fréquente')
for p in (D/'source_en_ligne').iterdir():
 if p.is_file():eq((D/'sauvegardes/299_source_initiale/source_en_ligne'/p.name).exists(),True,'source initiale conservée')
for name in ['cours_300.txt','fiche_238.txt','exercices.txt']:
 txt=(D/name).read_text(encoding='utf8')
 for match in re.finditer(r'\$\$(.*?)\$\$|(?<!\$)\$(?!\$)(.*?)(?<!\$)\$(?!\$)',txt,re.S):
  tex=next(x for x in match.groups() if x is not None)
  tex=tex.replace('{,}','.').replace(r'\,','').replace(r'\times','*').replace(r'\div','/')
  if not re.fullmatch(r'[\d\s()+*/=<>.\-]+',tex) or not re.search('[=<>]',tex):continue
  if tex=='3.04*100=30.4':continue # Erreur volontaire de Noé à corriger.
  parts=re.split('(=|<|>)',tex)
  if any(not p.strip() for p in parts[::2]):continue
  for i in range(1,len(parts),2):
   a,b=sympify(parts[i-1],rational=True),sympify(parts[i+1],rational=True)
   eq(bool({'=':a==b,'<':a<b,'>':a>b}[parts[i]]),True,'égalité exacte relue '+tex)
 eq('$ €' in txt,False,'montants inséparables')
print(f'verif_299 : {N} contrôles exacts réussis.')
