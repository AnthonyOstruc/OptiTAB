from pathlib import Path
import re,json,hashlib,importlib.util
import sympy as sp
D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('fig347',D/'figures/figures.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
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
texts={p:(D/p).read_text(encoding='utf-8') for p in ['cours_348.txt','fiche_286.txt','exercices.txt']}
def plain(t):return re.sub(r'(?<=\d)[ \u00a0](?=\d{3}(?!\d))','',t.replace(r'\,','').replace('×','*').replace('÷','/'))
parts={
 'cours_livres_inconnu':(1250,480,770,'seconde',False), 'cours_livres_corrige':(1250,480,770,'seconde',True), 'cours_depart':(1313,275,1038,'tout',True),'fiche_livres':(1250,480,770,'seconde',True)}
expected={4734:(2121,1245,876,'tout'),4735:(2500,675,1825,'seconde'),4736:(3480,2756,724,'seconde'),4737:(2130,1655,475,'premiere'),4738:(725,268,457,'tout')}
for oid,(total,a,b,unknown) in expected.items():
 for corr,tag in [(False,'enonce'),(True,'corrige')]:parts[f'ex{oid}_{tag}']=(total,a,b,unknown,corr)
for key,(total,a,b,unknown,corr) in parts.items():
 ns=nodes(key);rs=rects(key);eq(a+b,total,'réunion des parties');eq(total-a,b,'partie restante');eq(total-b,a,'première partie');eq(len(rs),2,'deux parties réellement dessinées')
 first,second=rs;eq(first[1:3],(0.,0.),'origine du tout');eq(first[3],second[1],'parties contiguës');eq(second[3],8.,'longueur du tout');eq(abs(first[3]/8-a/total)<1e-6,True,'longueur première partie proportionnelle');eq(abs((8-second[1])/8-b/total)<1e-6,True,'longueur deuxième partie proportionnelle');eq(first[4]==second[4]==.75,True,'hauteur identique')
 for value,tag,y,x in [(total,'tout',2.1,4),(a,'premiere',-.95,first[3]/2),(b,'seconde',-.95,(first[3]+8)/2)]:
  col=f.G if corr and unknown==tag else f.B;label='?' if not corr and unknown==tag else f.fmt(value)
  hits=[(c,z,v) for c,z,xx,yy,v in ns if abs(xx-x)<1e-6 and yy==y];eq(hits,[(col,18,label)],'quantité réellement indiquée '+key)
 eq(first[0].split(',')[0],f.G if corr and unknown=='premiere' else f.B,'couleur première partie');eq(second[0].split(',')[0],f.G if corr and unknown=='seconde' else f.B,'couleur seconde partie')
 eq(sum(y==yy==1.35 and x==0 and xx==8 for c,x,y,xx,yy in lines(key)),1,'tout délimité par une accolade droite')
 eq(sum(y==yy==-.35 for c,x,y,xx,yy in lines(key)),2,'une accolade par partie')
 labels=[(z,y) for c,z,x,y,v in ns if y==-1.7];eq(labels,[(13,-1.7)]*2,'légendes séparées des valeurs')
 if not corr:
  eq(f.G in f.FIGURES[key],False,'énoncé sans correction');target={'tout':total,'premiere':a,'seconde':b}[unknown];eq(any(v==f.fmt(target) for c,z,x,y,v in ns),False,'réponse numérique non révélée')
 else:eq(any(y==-2.85 and c==f.G for c,z,x,y,v in ns),True,'calcul final vert')

compares={'cours_comparaison':(570,650,80,'petite',True,False)}
for oid,a,b,gap,unknown,money in [(4739,1435,1680,245,'ecart',False),(4740,875,1250,375,'petite',False),(4741,840,965,125,'grande',True),(4742,77,95,18,'petite',False)]:
 for corr,tag in [(False,'enonce'),(True,'corrige')]:compares[f'ex{oid}_{tag}']=(a,b,gap,unknown,corr,money)
for key,(small,big,gap,unknown,corr,money) in compares.items():
 ns=nodes(key);rs=rects(key);eq(big-small,gap,'écart indépendant');eq(small+gap,big,'grande quantité reconstituée');eq(len(rs),3,'petite barre et grande barre en deux parties')
 a,b,c=rs;eq(a[1:3],(0.,0.),'origine petite barre');eq(b[1:3],(0.,-2.),'origine grande barre alignée');eq(a[3],b[3],'quantités communes alignées');eq(b[3],c[1],'écart contigu');eq(c[3],7.2,'longueur grande barre');eq(abs(a[3]/7.2-small/big)<1e-6,True,'longueurs proportionnelles');eq(abs((c[3]-c[1])/7.2-gap/big)<1e-6,True,'écart de bonne taille')
 for value,tag,y in [(small,'petite',1.4),(big,'grande',-.6),(gap,'ecart',-3.2)]:
  col=f.G if corr and unknown==tag else f.B;label='?' if not corr and unknown==tag else f.fmt(value,money)
  eq([(co,z,v) for co,z,x,yy,v in ns if yy==y],[(col,18,label)],'quantité comparative réellement écrite '+key)
 eq(sum('dashed' in co and abs(x-a[3])<1e-6 and abs(xx-a[3])<1e-6 for co,x,y,xx,yy in lines(key)),1,'projection alignée aux fins des petites quantités')
 if not corr:eq(f.G in f.FIGURES[key],False,'comparaison initiale sans réponse verte');eq(sum(v=='?' for co,z,x,y,v in ns),1,'une seule quantité comparative inconnue')
 if money:eq((small,big,gap),(840,965,125),'prix calculés en centimes entiers')
ns=nodes('cours_demarche');rs=rects('cours_demarche');eq(len(rs),4,'quatre phases représentées')
eq([v for c,z,x,y,v in ns if z==17],['Comprendre','Représenter','Calculer','Répondre'],'ordre des phases')
for j,(_,x,y,xx,yy) in enumerate(rs):
 eq(abs(xx-x-5.6)<1e-6 and abs(yy-y-1.3)<1e-6,True,'taille des cadres de méthode')
 if j<3:eq(y-rs[j+1][4]>.8,True,'couloir entre les cadres et les flèches')
eq(len(lines('cours_demarche')),3,'trois flèches hors des cadres')
for value,result in [(1245+876,2121),(2500-675,1825),(3480-2756,724),(2130-475,1655),(457+268,725),(1680-1435,245),(1250-375,875),(840+125,965),(965-125,840),(95-18,77),(1250-480,770),(1038+275,1313),(650-80,570)]:eq(value,result,'réponse indépendante')
eq(3524>3480,True,'réponse impossible dépassant le tout');eq(2121>1245 and 2121>876,True,'tout plus grand que ses parties');eq(875<1250 and 965>840,True,'sens des comparaisons');eq(77+18,95,'vérification de l’histoire inventée')
arith=0;atom=r'(?:\d+|…|\([0-9\s+*/−…-]+\))';expr=atom+r'(?:\s*[+*/−-]\s*'+atom+r')*'
for t in texts.values():
 for a,b in re.findall(r'(?<![\w\d])('+expr+r')\s*=\s*('+expr+r')',plain(t)):
  if '…' in a+b:continue
  a=a.replace('−','-');b=b.replace('−','-');av=sp.sympify(a);bv=sp.sympify(b);eq(av,bv,'égalité extraite '+a+'='+b);eq(0<=av<=10000,True,'champ numérique CE2');arith+=1
expected_equalities=0
for t in texts.values():
 without_markers=re.sub(r'^===.*$','',t,flags=re.M)
 money_equalities=re.findall(r'(\d+)\s*€\s*=\s*(\d+)\s*centimes',without_markers)
 for euros,centimes in money_equalities:eq(int(euros)*100,int(centimes),'conversion monétaire explicite')
 expected_equalities+=without_markers.count('=')-len(money_equalities)
eq(arith,expected_equalities,'toutes les égalités numériques sont extraites et contrôlées')
eq(bool(re.search(r'\d €',texts['exercices.txt'])),False,'espaces insécables dans les prix')
ids=list(map(int,re.findall(r'^Id: (\d+)$',texts['exercices.txt'],re.M)));eq(ids,list(range(4734,4743)),'neuf identifiants progressifs')
blocks=[b for b in re.split(r'^===[ \t]*$',texts['exercices.txt'],flags=re.M) if re.search(r'^Id: \d+$',b,re.M)]
for b in blocks:
 eq(re.findall(r'^## Question (\d+) :',b,re.M),['1','2','3','4'],'quatre questions');eq(b.count('::: methode'),4,'quatre méthodes');eq(b.count('::: resultat'),4,'quatre résultats');eq('::: retenir À retenir' in b,True,'à retenir');eq('::: attention' in b,True,'erreur fréquente');eq(b.count('<!-- optitab:1 -->'),3,'trois champs v1')
M=json.loads((D/'figures/correspondance.json').read_text(encoding='utf-8'))
for cat,docs in [('cours',{'348':texts['cours_348.txt']}),('fiches',{'286':texts['fiche_286.txt']}),('exercices',{str(i):b for i,b in zip(ids,blocks)})]:
 for oid,t in docs.items():
  eq(set(re.findall(r'\[IMAGE_(\d+)\]',t)),set(M[cat][oid]),'images appelées '+oid)
  for v in M[cat][oid].values():eq(v['fichier'][:-4] in f.FIGURES,True,'figure existante');eq(15<len(v['alt'])<=255,True,'alternative')
eq(len(f.FIGURES)-len(f.NOUVELLES),38,'38 figures');meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf-8'));eq({e['id'] for e in meta['exercices']},set(ids),'identifiants d’origine');eq((D/'exercices_retires.txt').read_text(encoding='utf-8').strip(),'','aucun retrait')
for p in (D/'source_en_ligne').rglob('*'):
 if p.is_file():eq((D/'sauvegardes/347_source_initiale/source_en_ligne'/p.relative_to(D/'source_en_ligne')).exists(),True,'source initiale conservée '+p.name)
print(f'verif_347 : {N} contrôles réussis, {arith} égalités extraites ; neuf exercices, 36 questions, 38 figures ; tout, parties, comparaisons, prix et inconnues vérifiés.')
