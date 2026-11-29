from pathlib import Path
import re,json,hashlib,importlib.util,math
import sympy as sp
D=Path(__file__).resolve().parent;BASE=D.parent;N=0
def eq(a,b,m):
 global N
 assert a==b,(m,a,b)
 N+=1
def fig(i):
 d=next(BASE.glob(f'{i}_*'));s=importlib.util.spec_from_file_location(f'audit{i}',d/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f);return f
expected_d=list(range(1,21))+[25,30,35,40,45,50,60,75,100,150,200,250,300,400,500,600]
expected_h=list(range(2,41,2))+[50,60,70,80,90,100,120,150,200,300,400,500,600,800,1000,1200]
for i,values,factor in [(314,expected_d,2),(315,expected_h,sp.Rational(1,2))]:
 d=next(BASE.glob(f'{i}_*'));t=next(d.glob('cours_*.txt')).read_text(encoding='utf8');pairs=[tuple(map(int,p)) for p in re.findall(r'(\d+) → (\d+)',t)]
 eq([a for a,b in pairs],values,'liste officielle exhaustive')
 for a,b in pairs:eq(a*factor,b,'fait mémorisé')
def expr(z):
 z=z.replace('{,}','.').replace(r'\,','').replace(r'\times','*').replace(r'\div','/').replace(r'\leq','<=')
 while re.search(r'\\(?:d?frac)\{([^{}]+)\}\{([^{}]+)\}',z):z=re.sub(r'\\(?:d?frac)\{([^{}]+)\}\{([^{}]+)\}',r'((\1)/(\2))',z)
 return z
arith=0
for i in [314,315,317,318,319,320]:
 d=next(BASE.glob(f'{i}_*'));old=D/'audit_final_sources_avant_modifications'/str(i)
 eq((d/'exercices.txt').read_bytes(),(old/'exercices.txt').read_bytes(),'exercices inchangés')
 for p in old.glob('fiche_*.txt'):eq((d/p.name).read_bytes(),p.read_bytes(),'fiche inchangée')
 oldmap=json.loads((old/'figures/correspondance.json').read_text(encoding='utf8'));newmap=json.loads((d/'figures/correspondance.json').read_text(encoding='utf8'))
 eq(oldmap['exercices'],newmap['exercices'],'images des exercices inchangées')
 t=next(d.glob('cours_*.txt')).read_text(encoding='utf8')
 for m in re.findall(r'\$+([^$]+)\$+',t):
  if m.strip()==r'3<\frac{12}{4}<4':
   eq(3<sp.Rational(12,4)<4,False,'contre-exemple explicitement annoncé faux');continue
  z=expr(m.strip());ps=re.split(r'(<=|=|<|>)',z)
  for j in range(1,len(ps)-1,2):
   a,op,b=ps[j-1:j+2]
   if all(re.fullmatch(r'[0-9+*/(). \-]+',v) for v in [a,b]):
    x,y=(sp.sympify(v,rational=True) for v in [a,b]);eq(bool({'=':x==y,'<':x<y,'>':x>y,'<=':x<=y}[op]),True,'expression exacte '+m);arith+=1
 for p in newmap['cours'].values():
  for im in p.values():eq((d/'figures/images'/im['fichier']).exists(),True,'figure présente')
f=fig(319)
def fillcount(t):return len(re.findall(r'\\fill\[otGreenDark!23\]',t))
for k,count in [('cours_centquarantetrois',146),('cours_zeros',66)]:eq(fillcount(f.FIGURES[k]),count,'cases réellement colorées '+k)
eq(len(re.findall(r'\\filldraw\[',f.FIGURES['cours_boulier'])),15,'billes du boulier 5+2+8')
for lab in [r'5+\frac{2}{10}+\frac{8}{100}=5{,}28',r'\frac{146}{100}=1{,}46']:eq(lab in '\n'.join(f.FIGURES.values()),True,'valeur cours actualisée')
eq('(3.360000,0.000000)' in f.FIGURES['cours_droite'],True,'point 2,6 sur graduation 2–3')
f=fig(320)
for k,count in [('cours_comparer',116),('cours_fractions',33),('cours_ranger',112)]:eq(fillcount(f.FIGURES[k]),count,'cases colorées '+k)
for lab in [r'4{,}6>4{,}56',r'\dfrac{83}{10}>\dfrac{803}{100}',r'5{,}19<5{,}23<5{,}7']:
 eq(lab in '\n'.join(f.FIGURES.values()),True,'résultat tracé')
for val,wanted in [('8.2',8),('8.76',9)]:eq(int(sp.floor(sp.Rational(val)+sp.Rational(1,2))),wanted,'arrondi actualisé')
for point in ['(2.800000,0.000000)','(5.040000,0.000000)']:eq(point in f.FIGURES['cours_intercaler'],True,'positions 6,25 et 6,29')
for point in ['(1.120000,0.000000)','(4.256000,0.000000)']:eq(point in f.FIGURES['cours_arrondir'],True,'positions 8,2 et 8,76')
rows=[]
for nid in range(312,333):
 d=next(BASE.glob(f'{nid}_*'));state=json.loads((d/'etat.json').read_text(encoding='utf8'));proof=json.loads((d/f'{nid}_relecture_publication.json').read_text(encoding='utf8'));eq(state['statut'],'importe','chapitre publié');eq(proof['statut'],'publication_verifiee','preuve de relecture');eq(proof['exercices'],10,'dix exercices');eq((d/'COUVERTURE.md').exists(),True,'couverture documentée')
 ids=re.findall(r'^Id: (\d+)$',(d/'exercices.txt').read_text(encoding='utf8'),re.M);eq(len(set(ids)),10,'identifiants distincts')
 rows.append({'notion':nid,'titre':json.loads((d/'source_en_ligne/meta.json').read_text(encoding='utf8'))['titre'],'exercices':10,'figures':proof['figures_distinctes'],'controles_production':proof['controles']})
out={'statut':'audit_local_valide','controles':N,'calculs_extraits':arith,'chapitres':rows,'exercices':sum(r['exercices'] for r in rows),'figures':sum(r['figures'] for r in rows),'faits_doubles':len(expected_d),'faits_moities':len(expected_h)}
(D/'audit_final_validation_locale.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf8')
print(f'Audit CM1 : {N} contrôles locaux réussis, {arith} calculs extraits ; 21 chapitres, 210 exercices.')
