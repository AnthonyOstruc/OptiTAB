"""Compléments locaux de fin de niveau ; aucune écriture en base."""
from pathlib import Path
import json,shutil
D=Path(__file__).resolve().parent;BASE=D.parent
IDS=[314,315,317,318,319,320]
dirs={i:next(BASE.glob(f'{i}_*')) for i in IDS}
backup=D/'audit_final_sources_avant_modifications'
assert not backup.exists(),'Ne pas réexécuter cette rédaction : la sauvegarde existe déjà.'
plan={str(i):{'cours':str(next(d.glob('cours_*.txt'))),'figures':i in [319,320]} for i,d in dirs.items()}
(D/'audit_final_plan_local.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf8')
for i,d in dirs.items():
 dest=backup/str(i);dest.mkdir(parents=True)
 for p in list(d.glob('cours_*.txt'))+list(d.glob('fiche_*.txt'))+[d/'figures/figures.py',d/'figures/correspondance.json',d/'exercices.txt']:
  target=dest/p.relative_to(d);target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,target)
def change(i,name,old,new):
 p=dirs[i]/name;t=p.read_text(encoding='utf8');assert old in t,(i,name,old);p.write_text(t.replace(old,new),encoding='utf8')
def insert(i,title,body):
 p=next(dirs[i].glob('cours_*.txt'));t=p.read_text(encoding='utf8');assert title in t;p.write_text(t.replace(title,body+'\n\n'+title),encoding='utf8')
def facts(values,op,label):
 pairs=[f'{v} → {op(v)}' for v in values];lines=[f'| {label} | {label} |','|---|---|']
 for j in range(0,len(pairs),2):lines.append('| '+pairs[j]+' | '+(pairs[j+1] if j+1<len(pairs) else '')+' |')
 return '\n'.join(lines)
doubles=list(range(1,21))+[25,30,35,40,45,50,60,75]+[100,150,200,250,300,400,500,600]
halves=list(range(2,41,2))+[50,60,70,80,90,100,120,150]+[200,300,400,500,600,800,1000,1200]
insert(314,'## VI. Reconnaître des multiples et contrôler',r'''### Les doubles à mémoriser

Chaque flèche relie un nombre à son double. S'entraîner à répondre à l'oral et à l'écrit, puis vérifier. Reprendre les faits dans un ordre différent : les connaître évite de tout recalculer.

'''+facts(doubles,lambda n:2*n,'Double')+r'''

::: retenir Deux familles de produits utiles
Les quatre premiers multiples de 25 : $1\times25=25$, $2\times25=50$, $3\times25=75$ et $4\times25=100$.

Pour retrouver 60, mémoriser ces six paires de facteurs :

| Produit | Résultat |
|---|---|
| $1\times60$ | 60 |
| $2\times30$ | 60 |
| $3\times20$ | 60 |
| $4\times15$ | 60 |
| $5\times12$ | 60 |
| $6\times10$ | 60 |
:::
''')
insert(315,'## VI. La question décide de la réponse',r'''### Les moitiés à mémoriser

Chaque flèche relie un nombre à sa moitié. Pour vérifier, doubler la réponse. S'entraîner à l'oral et à l'écrit dans un ordre varié.

'''+facts(halves,lambda n:n//2,'Moitié'))
change(317,'cours_318.txt',r'''Pour écrire $3+\frac{2}{5}$ en cinquièmes, remplacer chaque unité par cinq cinquièmes. Trois unités font quinze cinquièmes ; on ajoute les deux cinquièmes.

$$3+\frac{2}{5}=\frac{17}{5}$$''',r'''Pour écrire $4+\frac{1}{6}$ en sixièmes, remplacer chaque unité par six sixièmes. Quatre unités font vingt-quatre sixièmes ; on ajoute un sixième.

$$4+\frac{1}{6}=\frac{25}{6}$$''')
change(318,'cours_319.txt',r'''Pour soustraire $\frac{5}{6}-\frac{1}{12}$, partager chaque sixième en deux : cinq sixièmes font dix douzièmes. On retire un douzième.

$$\frac{5}{6}-\frac{1}{12}=\frac{9}{12}$$''',r'''Pour soustraire $\frac{7}{8}-\frac{1}{16}$, partager chaque huitième en deux : sept huitièmes font quatorze seizièmes. On retire un seizième.

$$\frac{7}{8}-\frac{1}{16}=\frac{13}{16}$$''')
# Exemples du cours 319, distincts des exercices ; les fonctions d'exercices restent intactes.
p=dirs[319]/'cours_320.txt';t=p.read_text(encoding='utf8')
for a,b in [('cent quarante-trois','cent quarante-six'),('quarante-trois petites','quarante-six petites'),('Quarante centièmes font quatre dixièmes et il reste trois centièmes','Quarante centièmes font quatre dixièmes et il reste six centièmes'),('143','146'),('43','46'),('4+\\frac{1}{10}+\\frac{7}{100}','5+\\frac{2}{10}+\\frac{8}{100}'),('417','528'),('4{,}17','5{,}28'),('Quatre unités font quatre cents centièmes. Un dixième en fait dix. Avec sept centièmes','Cinq unités font cinq cents centièmes. Deux dixièmes en font vingt. Avec huit centièmes'),('| 4 | 1 | 7 |','| 5 | 2 | 8 |'),('quatre unités et dix-sept centièmes','cinq unités et vingt-huit centièmes'),('quatre unités, un dixième et sept centièmes','cinq unités, deux dixièmes et huit centièmes'),('quatre virgule dix-sept','cinq virgule vingt-huit'),('58{,}36','73{,}42'),('est 58. Le chiffre 3','est 73. Le chiffre 4'),('trois dixièmes, pas trois unités','quatre dixièmes, pas quatre unités'),('0{,}5','0{,}6'),('0{,}05','0{,}06'),('cinq dixièmes, soit cinquante centièmes','six dixièmes, soit soixante centièmes'),('cinq centièmes : ce sont deux nombres','six centièmes : ce sont deux nombres'),('quatre pas après 2','six pas après 2'),('24}{10}','26}{10}'),('2{,}4$','2{,}6$'),('45{,}8','23{,}8'),('45{,}9','23{,}9'),('46{,}0','24{,}0'),('46{,}1','24{,}1'),('2{,}98','5{,}98'),('2{,}99','5{,}99'),('3{,}00','6{,}00'),('3{,}01','6{,}01')]:t=t.replace(a,b)
# Décomposition 146 : le dernier terme est six centièmes.
t=t.replace(r'\frac{146}{100}=1+\frac{4}{10}+\frac{3}{100}',r'\frac{146}{100}=1+\frac{4}{10}+\frac{6}{100}')
p.write_text(t,encoding='utf8')
p=dirs[319]/'figures/figures.py';t=p.read_text(encoding='utf8');pos=t.index("if __name__=='__main__':")
extra=r'''
# Audit final : variantes réservées au cours, sans modifier les exercices.
FIGURES['cours_centquarantetrois']=hundred_pair(146,True,True)
FIGURES['cours_boulier']=abacus((5,2,8),True).replace(r'$4+\frac{1}{10}+\frac{7}{100}=4{,}17$',r'$5+\frac{2}{10}+\frac{8}{100}=5{,}28$')
FIGURES['cours_zeros']=pic([node(3.55,4.05,'Deux grilles de même taille unité')]+grid(60,c=G)+grid(6,x=3.9,c=G)+[node(1.6,-.65,'A'),node(5.5,-.65,'B'),node(1.6,-1.45,r'$\frac{60}{100}=0{,}6$',G),node(5.5,-1.45,r'$\frac{6}{100}=0{,}06$',G)])
FIGURES['cours_droite']=pic([node(2.8,1.5,'De 2 à 3 : dix intervalles égaux')]+axis(200,300,[('A',260,True)],corr=True)+[node(2.8,-2.1,r'$\frac{26}{10}=2{,}6$',G)])

'''
t=t[:pos]+extra+t[pos:]
t=t.replace('une entière et quarante-trois cases vertes de la seconde, soit 1,43','une entière et quarante-six cases vertes de la seconde, soit 1,46').replace('Boulier avec quatre unités, un dixième et sept centièmes ; écriture verte 4,17.','Boulier avec cinq unités, deux dixièmes et huit centièmes ; écriture verte 5,28.').replace('Deux grilles, cinquante cases vertes sur A et cinq sur B : 0,5 et 0,05.','Deux grilles, soixante cases vertes sur A et six sur B : 0,6 et 0,06.').replace('Point A quatre dixièmes après deux, repéré en vert à 2,4 et vingt-quatre dixièmes.','Point A six dixièmes après deux, repéré en vert à 2,6 et vingt-six dixièmes.')
p.write_text(t,encoding='utf8')
# Cours 320 : comparaison, rangement, intercalation et arrondis renouvelés.
p=dirs[320]/'cours_321.txt';t=p.read_text(encoding='utf8')
for a,b in [('3{,}45','4{,}56'),('3{,}50','4{,}60'),('3{,}5','4{,}6'),('valent 3. Cinq dixièmes dépassent quatre dixièmes','valent 4. Six dixièmes dépassent cinq dixièmes'),('trois unités, on compare cinquante centièmes à quarante-cinq centièmes','quatre unités, on compare soixante centièmes à cinquante-six centièmes'),('« 45 » et « 5 »','« 56 » et « 6 »'),('670','830'),('607','803'),('67','83'),('soixante-sept dixièmes en contiennent six cent soixante-dix','quatre-vingt-trois dixièmes en contiennent huit cent trente'),('six unités entières. Il reste soixante-dix centièmes','huit unités entières. Il reste trente centièmes'),('contre sept centièmes','contre trois centièmes'),('209','519'),('2{,}09','5{,}19'),('2{,}12','5{,}23'),('2{,}6','5{,}7'),('2{,}40','6{,}20'),('2{,}45','6{,}25'),('2{,}50','6{,}30'),('2{,}4','6{,}2'),('2{,}5','6{,}3'),('7{,}83','8{,}76'),('7{,}3','8{,}2'),('est 7 ; celui de $8{,}76$ est 8','est 8 ; celui de $8{,}76$ est 9'),('de $8{,}76$ est 7, mais son arrondi à l\'entier est 8','de $8{,}76$ est 8, mais son arrondi à l\'entier est 9')]:t=t.replace(a,b)
t=t.replace(r'6<\frac{83}{10}<7',r'8<\frac{83}{10}<9').replace(r'$16{,}3$ est 13',r'$12{,}5$ est 13')
p.write_text(t,encoding='utf8')
p=dirs[320]/'figures/figures.py';t=p.read_text(encoding='utf8');pos=t.index("if __name__=='__main__':")
extra=r'''
# Audit final : exemples de cours indépendants des exercices.
FIGURES['cours_comparer']=pic([node(3.55,4.1,'Après les quatre unités entières')]+grid(60,c=G)+grid(56,x=3.9,c=G)+[node(1.6,-.65,r'$4{,}6$'),node(5.5,-.65,r'$4{,}56$'),node(3.55,-1.6,r'$4{,}6>4{,}56$',G)])
FIGURES['cours_fractions']=pic([node(3.55,4.1,'Après les huit unités entières')]+grid(30,c=G)+grid(3,x=3.9,c=G)+[node(1.6,-.65,r'$\frac{83}{10}$'),node(5.5,-.65,r'$\frac{803}{100}$'),node(3.55,-1.6,r'$\frac{83}{10}>\frac{803}{100}$',G)])
L=[node(3.65,3.05,'Petites parts après cinq unités')]
for j,(value,label) in enumerate([(23,r'$5{,}23$'),(19,r'$\frac{519}{100}$'),(70,r'$5{,}7$')]):
 x=j*2.6;L+=grid(value,x=x,s=.21,c=G)+[node(x+1.05,-.65,label)]
FIGURES['cours_ranger']=pic(L+[node(3.65,-1.65,r'$5{,}19<5{,}23<5{,}7$',G)])
FIGURES['cours_intercaler']=pic([node(2.8,1.5,'Un dixième partagé en dix pas')]+axis(620,630,points=[('P',625,False),('Q',629,False)],corr=True))
L=[node(2.8,1.6,'Quel entier est le plus proche ?')]+axis(800,900,points=[('A',820,True),('B',876,True)],mid=True)
L += [node(1.12,1.05,r'$8{,}2$'),node(4.256,1.05,r'$8{,}76$'),line(1.12,-.2,1.12,-1.1,G,'dashed'),line(1.12,-1.35,0,-1.35,G,'->'),node(.56,-1.95,'Arrondi : 8',G),line(4.256,-.2,4.256,-2.15,G,'dashed'),line(4.256,-2.4,5.6,-2.4,G,'->'),node(4.9,-3.05,'Arrondi : 9',G)]
FIGURES['cours_arrondir']=pic(L)

'''
t=t[:pos]+extra+t[pos:]
for a,b in [('Cinquante centièmes et quarante-cinq centièmes après trois unités : 3,5 dépasse 3,45.','Soixante et cinquante-six centièmes après quatre unités : 4,6 dépasse 4,56.'),('Après six unités, soixante-dix centièmes dépassent sept centièmes ; comparaison de 67 dixièmes et 607 centièmes.','Après huit unités, trente centièmes dépassent trois centièmes ; comparaison de 83 dixièmes et 803 centièmes.'),('Trois grilles des petites parts après deux unités : douze, neuf et soixante centièmes, rangés en vert.','Trois grilles des petites parts après cinq unités : vingt-trois, dix-neuf et soixante-dix centièmes, rangés en vert.'),('Points verts 2,45 et 2,49 dans un intervalle de 2,4 à 2,5 partagé en centièmes.','Points verts 6,25 et 6,29 dans un intervalle de 6,2 à 6,3 partagé en centièmes.'),('Positions 7,3 et 7,83 avec flèches vertes vers leurs entiers les plus proches, 7 et 8.','Positions 8,2 et 8,76 avec flèches vertes vers les entiers les plus proches, 8 et 9.')]:t=t.replace(a,b)
p.write_text(t,encoding='utf8')
print('Compléments locaux préparés : six cours, neuf figures de cours ; exercices inchangés.')
