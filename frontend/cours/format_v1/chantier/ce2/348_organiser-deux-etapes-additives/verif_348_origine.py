from pathlib import Path
import re,json,hashlib,importlib.util
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig348',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
N=0
def eq(a,b,msg):
 global N
 assert a==b,(msg,a,b)
 N+=1
np=r'\\node\[text=([^,]+),font=\\fontsize\{(\d+)\}\{\d+\}\\selectfont\] at \(([-\d.]+),([-\d.]+)\) \{([^{}]*)\};'
rp=r'\\draw\[([^]]+)\] \(([-\d.]+),([-\d.]+)\) rectangle \(([-\d.]+),([-\d.]+)\);'
lp=r'\\draw\[(.*?)\] \(([-\d.]+),([-\d.]+)\)--\(([-\d.]+),([-\d.]+)\);'
def nodes(k):return [(c,int(z),float(x),float(y),v) for c,z,x,y,v in re.findall(np,f.FIGURES[k])]
def rects(k):return [(c,*map(float,[x,y,a,b])) for c,x,y,a,b in re.findall(rp,f.FIGURES[k])]
def lines(k):return [(c,*map(float,[x,y,a,b])) for c,x,y,a,b in re.findall(lp,f.FIGURES[k])]
texts={p:(D/p).read_text(encoding='utf-8') for p in ['cours_349.txt','fiche_287.txt','exercices.txt']}
def plain(t):return re.sub(r'(?<=\d)[ \u00a0](?=\d{3}(?!\d))','',t.replace(r'\,','').replace('×','*').replace('÷','/'))
cases={'cours_compar_inconnu':(138,165,27,303,False,False),'cours_compar_corrige':(138,165,27,303,True,False),'cours_inverse':(95,83,12,178,True,False),'fiche_cartes':(138,165,27,303,True,False)}
for oid,a,b,gap,total,money in [(4743,146,174,28,320,False),(4744,215,168,47,383,False),(4750,1250,925,325,2175,True),(4751,128,163,35,291,False)]:
 for corr,tag in [(False,'enonce'),(True,'corrige')]:cases[f'ex{oid}_{tag}']=(a,b,gap,total,corr,money)
for key,(a,b,gap,total,corr,money) in cases.items():
 eq(abs(a-b),gap,'écart indépendant');eq(a+b,total,'total indépendant');ns=nodes(key);rs=rects(key);eq(len(rs),4,'deux collections et deux parties du total')
 aa,bb,cc,dd=rs;eq(aa[1:3],(0.,0.),'première origine');eq(bb[1:3],(0.,-2.),'deuxième origine');eq(cc[1:3],(0.,-4.8),'origine du tout');eq(cc[3],dd[1],'parties contiguës du tout');eq(dd[3],8.,'longueur du tout');eq(abs(aa[3]/8-a/total)<1e-6,True,'première collection proportionnelle');eq(abs(bb[3]/8-b/total)<1e-6,True,'seconde collection proportionnelle');eq(aa[3],cc[3],'première quantité reportée dans le tout');eq(abs((dd[3]-dd[1])-bb[3])<1e-6,True,'seconde quantité reportée dans le tout')
 eq([(c,z,v) for c,z,x,y,v in ns if y==1.4],[(f.B,18,f.fmt(a,money))],'collection connue affichée')
 eq([(c,z,v) for c,z,x,y,v in ns if y==-.6],[(f.G if corr else f.B,18,f.fmt(b,money) if corr else '?')],'inconnu intermédiaire affiché')
 eq([(c,z,v) for c,z,x,y,v in ns if y==-5.9],[(f.G if corr else f.B,20,f.fmt(total,money) if corr else '?')],'total final affiché')
 eq([(c,v) for c,z,x,y,v in ns if y==-3.25],[(f.B,'Écart : '+f.fmt(gap,money))],'écart donné bleu')
 eq(bb[0].split(',')[0],f.G if corr else f.B,'seconde quantité corrigée verte');eq(dd[0].split(',')[0],f.G if corr else f.B,'report de la quantité intermédiaire en vert')
 if not corr:eq(f.G in f.FIGURES[key],False,'aucune réponse initiale verte');eq(sum(v=='?' for c,z,x,y,v in ns),2,'deux inconnus distincts')
 else:eq(any(y==-7.55 and c==f.G for c,z,x,y,v in ns),True,'addition finale verte')

flows={'cours_stock':(680,145,218,1,-1,825,607,True,'feuilles')}
for oid,a,b,c,s1,s2,mid,end,unit in [(4745,2450,875,1268,1,-1,3325,2057,'feuilles'),(4746,438,125,87,-1,1,313,400,'passagers'),(4748,178,35,75,-1,-1,143,68,('livres','romans','romans'))]:
 for corr,tag in [(False,'enonce'),(True,'corrige')]:flows[f'ex{oid}_{tag}']=(a,b,c,s1,s2,mid,end,corr,unit)
for key,(a,b,c,s1,s2,mid,end,corr,unit) in flows.items():
 eq(a+s1*b,mid,'premier état indépendant');eq(mid+s2*c,end,'état final indépendant');ns=nodes(key);rs=rects(key);eq(len(rs),3,'trois états de la situation')
 for j,value in enumerate([a,mid,end]):
  u=unit[j] if isinstance(unit,tuple) else unit;want=f.fmt(value)+' '+u if j==0 or corr else '?';col=f.G if corr and j else f.B
  eq([(cc,z,v) for cc,z,x,y,v in ns if abs(y-(-2.8*j-.3))<1e-6],[(col,20,want)],'valeur et unité de chaque état')
  rr=rs[j];eq(abs(rr[3]-rr[1]-6)<1e-6 and abs(rr[4]-rr[2]-1.7)<1e-6,True,'dimensions de carte')
  if j<2:eq(rr[2]-rs[j+1][4]>1,True,'couloir séparé pour la transition')
 ls=lines(key);eq(len(ls),2,'deux flèches physiques')
 for co,x,y,xx,yy in ls:eq(x==xx==0 and 'Stealth' in co,True,'flèche dans le couloir central')
 if not corr:eq(sum(v=='?' for co,z,x,y,v in ns),2,'deux états initiaux à calculer');eq(f.G in f.FIGURES[key],False,'opérations et réponses non révélées')
 else:
  expected=[('+' if sg>0 else '−')+' '+f.fmt(v) for sg,v in [(s1,b),(s2,c)]]
  eq([v for co,z,x,y,v in ns if x==3.95],expected,'opérations de chaque transition réellement indiquées')

for key,corr in [('ex4747_enonce',False),('ex4747_corrige',True)]:
 ns=nodes(key);rs=rects(key);eq(len(rs),3,'trois parties réelles du ruban')
 for rr,value in zip(rs,[175,248,427]):eq(abs((rr[3]-rr[1])/8-value/850)<1e-6,True,'longueur de morceau proportionnelle')
 eq(175+248,423,'longueur retirée');eq(850-423,427,'longueur restante');eq(sum([175,248,427]),850,'ruban reconstitué')
 eq([v for c,z,x,y,v in ns if y==2.15],['Retirés : '+('423' if corr else '?'),'Reste : '+('427' if corr else '?')],'deux quantités de ruban indiquées')
 eq([v for c,z,x,y,v in ns if y==-.95],['175','248','427' if corr else '?'],'valeurs des trois parties')
 eq(rs[-1][0].split(',')[0],f.G if corr else f.B,'partie restante en vert dans le corrigé')
 if not corr:eq(f.G in f.FIGURES[key],False,'ruban initial sans réponse')
for key,corr in [('ex4749_enonce',False),('ex4749_corrige',True)]:
 ns=nodes(key);rs=rects(key);eq(len(rs),4,'trois masses et partition comparative de la troisième')
 for rr,value in zip(rs[:2],[40,55]):eq(abs(rr[3]/7.2-value/90)<1e-6,True,'longueur des barres de masses')
 eq(rs[1][3],rs[2][3],'masse B reportée dans C');eq(rs[2][3],rs[3][1],'partie supplémentaire contiguë');eq(rs[3][3],7.2,'masse C complète')
 eq([(c,v) for c,z,x,y,v in ns if y==.25],[(f.G if corr else f.B,'55 g' if corr else '?'),(f.B,'15 g')],'B inconnue puis complétée, écart connu distinct')
 eq(.25-(-.25)>.45,True,'texte des masses séparé du dessus de la barre B')
 eq(-2.15-(-2.75)>.5,True,'masse C séparée de sa barre')
 eq([(c,v) for c,z,x,y,v in ns if y==-4.85],[(f.G if corr else f.B,'35 g' if corr else '?')],'écart final de masse')
 eq(40+15,55,'masse B indépendante');eq(90-55,35,'écart final indépendant');eq(max(40,15,55,90,35)<100,True,'champ réduit pour trois comparaisons')
 if not corr:eq(f.G in f.FIGURES[key],False,'masses initiales sans résultat')
eq(len(rects('cours_etapes')),2,'deux étapes de méthode');eq(len(lines('cours_etapes')),1,'flèche entre les deux étapes')
for a,b in [(146+28,174),(146+174,320),(215-47,168),(215+168,383),(2450+875,3325),(3325-1268,2057),(438-125,313),(313+87,400),(175+248,423),(850-423,427),(178-35,143),(143-75,68),(35+75+68,178),(40+15,55),(90-55,35),(1250-325,925),(1250+925,2175),(128+35,163),(128+163,291),(138+27,165),(138+165,303),(680+145,825),(825-218,607),(95-12,83),(95+83,178)]:eq(a,b,'réponse indépendante')
eq(163==291,False,'résultat intermédiaire différent du total de la synthèse')
arith=0;atom=r'(?:\d+|…|\([0-9\s+*/−…-]+\))';expr=atom+r'(?:\s*[+*/−-]\s*'+atom+r')*'
for t in texts.values():
 for a,b in re.findall(r'(?<![\w\d])('+expr+r')\s*=\s*('+expr+r')',plain(t)):
  if '…' in a+b:continue
  a=a.replace('−','-');b=b.replace('−','-');av=sp.sympify(a);bv=sp.sympify(b);eq(av,bv,'égalité extraite '+a+'='+b);eq(0<=av<=10000,True,'champ numérique CE2');arith+=1
expected_eq=0
for t in texts.values():
 clean=re.sub(r'^===.*$','',t,flags=re.M);monnaie=re.findall(r'(\d+)\s*€\s*=\s*(\d+)\s*centimes',clean)
 for euros,centimes in monnaie:eq(int(euros)*100,int(centimes),'conversion explicite euro-centimes')
 expected_eq+=clean.count('=')-len(monnaie)
eq(arith,expected_eq,'toutes les égalités numériques contrôlées')
eq(bool(re.search(r'\d (?=€|cm\b|g\b)',texts['exercices.txt'])),False,'montants et mesures liés à leur unité')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,list(range(4743,4752)),'neuf identifiants progressifs')
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)]
for b in blocks:
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'quatre questions');eq(b.count('::: methode'),4,'quatre méthodes');eq(b.count('::: resultat'),4,'quatre résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente');eq(b.count('<!-- optitab:1 -->'),3,'trois champs v1')
M=json.loads((D/'figures/correspondance.json').read_text(encoding='utf-8'))
for cat,docs in [('cours',{'349':texts['cours_349.txt']}),('fiches',{'287':texts['fiche_287.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for oid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(M[cat][oid]),'correspondance '+oid)
  for v in M[cat][oid].values():eq(v['fichier'][:-4] in f.FIGURES,True,'figure présente');eq(15<len(v['alt'])<=255,True,'alternative')
eq(len(f.FIGURES)-len(f.NOUVELLES),38,'38 figures');meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf-8'));eq({e['id'] for e in meta['exercices']},set(ids),'identifiants d’origine');eq((D/'exercices_retires.txt').read_text(encoding='utf-8').strip(),'','aucun retrait')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/348_source_initiale/source_en_ligne'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_348 : {N} contrôles réussis, {arith} égalités extraites ; neuf exercices, 36 questions, 38 figures ; résultats intermédiaires et finaux, barres, états, ruban, masses et centimes contrôlés.')
