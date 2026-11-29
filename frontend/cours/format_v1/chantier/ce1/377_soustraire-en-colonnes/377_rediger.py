from pathlib import Path
import importlib.util
import json
import re
import shutil

D=Path(__file__).resolve().parent
B=D/'377_sauvegarde_avant_refonte_20261122';B.mkdir(exist_ok=True)
for n in ['cours_378.txt','fiche_316.txt','exercices.txt','etat.json']:
 if (D/n).exists() and not (B/n).exists():shutil.copy2(D/n,B/n)
def write(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('etat.json',json.dumps({'statut':'en_cours','agent':'Codex principal seul','maj':'2026-11-22'},ensure_ascii=False))
write('cours_378.txt',(D/'377_cours.txt').read_text(encoding='utf-8'))
write('fiche_316.txt',r'''Titre: Résumé : Soustraire en colonnes

<!-- optitab:1 -->
::: objectifs
- Poser une soustraction, échanger des groupes et contrôler le résultat.
:::

## I. Aligner les rangs
- Écrire le départ au-dessus du nombre retiré.
- Placer les unités sous les unités, les dizaines sous les dizaines et les centaines sous les centaines.
- Pour $741-68$, le 6 de 68 est dans les dizaines ; il n’y a aucune centaine à retirer.
- Commencer les retraits à droite, par les unités.

## II. Échanger sans changer le départ
- Une dizaine donne dix unités ; une centaine donne dix dizaines.
- En haut, diminuer d’un le groupe échangé, puis ajouter dix au rang juste à droite.
- Pour $325-147$, passer à 3 centaines, 1 dizaine et 15 unités ; puis à 2 centaines, 11 dizaines et 15 unités.
- $200+110+15=325$ : le départ n’a pas changé.

## III. Traverser un zéro
- Pour $402-168$, échanger une centaine : 3 centaines, 10 dizaines et 2 unités.
- Échanger ensuite une de ces dizaines : 3 centaines, 9 dizaines et 12 unités.
- Retirer : $12-8=4$, $9-6=3$, $3-1=2$. Donc $402-168=234$.
- Depuis $1\,000$, on peut obtenir 9 centaines, 9 dizaines et 10 unités avant les retraits.

[IMAGE_1]

## IV. Vérifier une différence
- Réunir ce qui reste et ce qui a été retiré : on doit retrouver le départ.
- $234+168=402$ vérifie $402-168=234$.
- Au même départ, retirer un de moins laisse un de plus : $402-167=235$.
- Un contrôle par addition repère une erreur ; reprendre ensuite les colonnes pour la corriger.

## V. Les pièges à éviter

::: attention Les 5 erreurs classiques
1. Aligner les nombres par leur premier chiffre : les aligner par la droite, selon les unités.
2. Inverser deux chiffres pour faciliter le retrait : conserver le départ au-dessus.
3. Ajouter dix unités sans enlever une dizaine : chaque échange conserve la quantité totale.
4. Oublier la dizaine utilisée en traversant zéro : les dix dizaines deviennent neuf après le second échange.
5. Ajouter le départ au reste pour vérifier : réunir le reste et la quantité retirée doit redonner le départ.
:::''')

spec=importlib.util.spec_from_file_location('fig377',D/'figures/figures.py')
FM=importlib.util.module_from_spec(spec);spec.loader.exec_module(FM)
NAMES=['milliers','centaines','dizaines','unités'];SING=['millier','centaine','dizaine','unité']
def rangs(v):return ', '.join(f'{n} {NAMES[j] if n!=1 else SING[j]}' for j,n in enumerate(v) if n or j==3)
def valeur(v):return '+'.join(str(n*p) for n,p in zip(v,FM.POWERS) if n)
def retrait(a,b):
 data=FM.prepare(a,b);s=[]
 for e in data['exchanges']:
  j=e['source'];v=e['after']
  s.append(f'J’échange 1 {SING[j]} contre 10 {NAMES[j+1]}. Le départ est maintenant réparti en {rangs(v)}. Sa valeur reste ${valeur(v)}={a}$.')
 for j in range(3,-1,-1):
  if a>=FM.POWERS[j]:s.append(f'Dans les {NAMES[j]}, je retire ${data["available"][j]}-{data["bottom"][j]}={data["result"][j]}$.')
 return '\n\n'.join(s)
def addition(a,b):
 carry=0;s=[]
 for j,p in enumerate([1,10,100,1000]):
  if a+b<p:break
  x,y=a//p%10,b//p%10;total=x+y+carry
  eq=f'{x}+{y}'+(f'+{carry}' if carry else '')
  text=f'Au rang des {NAMES[3-j]}, ${eq}={total}$.'
  if total>=10:text+=f' J’écris {total%10} à ce rang et j’échange dix groupes contre un groupe du rang suivant.'
  else:text+=f' J’écris {total} à ce rang.'
  s.append(text);carry=total//10
 return '\n\n'.join(s)
cases=[(5020,468,235),(5021,325,147),(5022,602,278),(5024,741,68),(5023,500,186),(5025,1000,375),(5026,420,287),(5027,603,258),(5028,402,168),('nouveau-1',704,286)]
old=(B/'exercices.txt').read_text(encoding='utf-8');oldblocks={re.search(r'^Id: (\d+)',b,re.M)[1]:b for b in re.split(r'^===[ \t]*$',old,flags=re.M) if b.strip()}
blocks=[]
for k,(ident,a,b) in enumerate(cases,1):
 r=a-b
 if ident=='nouveau-1':
  title='Synthèse - Préparer une commande';diff='hard'
  qs=[f'Un stock contient {a} cahiers. Une commande en prend {b}. Pose et calcule le nombre de cahiers restants.',f'Vérifie ton résultat par l’addition ${r}+{b}$.','Au départ, peut-on retirer les unités sans échange ? Explique avec les chiffres de ce calcul.',f'Complète ${r}+\\ldots={a}$.',f'On prend finalement un cahier de moins : calcule ${a}-{b-1}$.']
 else:
  block=oldblocks[str(ident)];title=block.strip().splitlines()[0].removeprefix('=== ').strip();diff=re.search(r'Difficulté: (\w+)',block)[1]
  en=block.split('Énoncé:')[1].split('Étapes:')[0]
  qs=[m[1].strip() for m in re.finditer(r'^\d\. (.*?)(?=^\d\. |\Z)',en,re.M|re.S)]
  if ident==5028:title=title.replace('Problème','Synthèse',1)
 units=a%10;u=b%10;possible=units>=u
 answers=[f'${a}-{b}={r}$.'+(f' Il reste {r} places libres.' if ident==5026 else f' Il reste {r} crayons.' if ident==5027 else f' Il reste {r} cahiers.' if ident=='nouveau-1' else ''),f'${r}+{b}={a}$ : le résultat est vérifié.',f'Oui : ${units}-{u}={units-u}$, sans échange aux unités.' if possible else f'Non : {units} unités ne suffisent pas pour retirer {u} unités ; un échange est nécessaire.',f'Le nombre manquant est {b} : ${r}+{b}={a}$.',f'${a}-{b-1}={r+1}$.' ]
 if ident==5028:answers[0]=f'Noé se trompe : $366+168=534$, qui ne vaut pas 402. Le résultat correct est $402-168=234$.'
 method1='Aligner les rangs, conserver le départ au-dessus et retirer de droite à gauche en échangeant les groupes nécessaires.'
 first=f'Le départ est {a} et la quantité retirée est {b}. J’écris unités sous unités, dizaines sous dizaines et centaines sous centaines. '+('Le nombre retiré n’a que deux chiffres : la colonne des centaines du bas est vide et représente zéro.' if b<100 else 'Chaque chiffre garde ainsi sa valeur, même quand un rang du départ contient zéro.')
 if ident==5028:first='Pour contrôler l’annonce de Noé, je réunis son reste 366 et la quantité retirée 168 : $366+168=534$. Le total obtenu ne redonne pas le départ 402. Son résultat est donc incorrect. Je reprends le calcul posé en gardant 402 au-dessus de 168.'
 details=[
 (method1,first,retrait(a,b)+'\n\nJe lis les chiffres du résultat de gauche à droite. Les échanges ont changé les groupes disponibles en haut, mais jamais le départ ni le nombre retiré.', 'Soustraire le plus petit chiffre au plus grand dans chaque colonne modifierait le sens du calcul. Le nombre retiré reste en bas ; lorsqu’il manque des unités d’un rang, je les rends disponibles par un échange en haut.'),
 ('Reconstituer le départ en additionnant le reste et la quantité retirée.',f'Le reste trouvé est {r}, et la quantité retirée est {b}. Ces deux parties doivent ensemble redonner {a}. Je pose leur addition en alignant les rangs. Il s’agit de contrôler le retrait avec une autre opération, en tenant compte des retenues de l’addition.',addition(r,b)+f'\n\nLa somme obtenue est {a}, exactement le départ. Le résultat de la soustraction est donc confirmé par la réunion de ses deux parties.','Additionner le reste au départ ne vérifie pas le retrait : on réunirait une partie et le total. Pour retrouver le départ, on doit réunir les deux parties séparées, c’est-à-dire le reste et la quantité retirée.'),
 ('Comparer uniquement les unités disponibles au départ avec les unités à retirer, puis expliquer un échange éventuel.',f'Je lis les nombres avant tout échange : {a} possède {units} unités isolées, et {b} demande d’en retirer {u}. Les dizaines et les centaines contiennent aussi des unités, mais elles sont encore groupées. La question porte sur le retrait des unités sans modifier cette répartition initiale.',f'Je peux directement retirer {u} des {units} unités isolées : ${units}-{u}={units-u}$. Aucun échange n’est nécessaire dans cette colonne. Pour les rangs suivants, il faut encore examiner séparément les chiffres correspondants ; ce constat porte seulement sur les unités.' if possible else f'Les {units} unités isolées ne suffisent pas pour en retirer {u}. Il faut transformer une dizaine en dix unités. '+('Comme il n’y a aucune dizaine au départ, je transforme d’abord une centaine en dix dizaines, puis une de ces dizaines en dix unités. ' if a//10%10==0 and a<1000 else 'Je prélève cette dizaine dans les groupes du départ, en traversant les rangs nuls si nécessaire. ')+f'Je dispose alors de {units+10} unités pour retirer {u} : ${units+10}-{u}={units+10-u}$. La quantité totale de départ reste {a}.','Répondre qu’un retrait est impossible dès qu’un chiffre du haut est plus petit oublie les groupes disponibles aux autres rangs. Il faut distinguer « impossible sans échange aux unités » et « soustraction impossible ». Ici le départ entier suffit pour retirer le nombre demandé.'),
 ('Identifier le trou comme la seconde partie à réunir au reste pour retrouver le départ.',f'Le nombre {r} est déjà écrit dans l’addition à compléter. Il représente le reste et ne doit pas être remplacé par le départ. Le trou demande uniquement la quantité qui manque pour rejoindre {a}. Dans le retrait de départ, cette quantité était précisément celle que l’on enlevait, soit {b}.',f'Je remplace le trou par {b} puis je contrôle : ${r}+{b}={a}$. Cette égalité reconstitue le départ. Elle décrit le même partage que ${a}-{b}={r}$, mais l’addition part du reste et remet ce qui avait été retiré. Le nombre à écrire dans le trou est donc bien {b}.','Placer le départ dans le trou compterait trop : le reste est déjà présent à gauche. Le trou représente une partie manquante, et non le total. On peut le vérifier en calculant l’addition complète après le remplacement.'),
 ('Comparer au retrait initial : au même départ, retirer un de moins laisse un de plus.',f'Le départ reste {a}. Le premier retrait enlevait {b}, alors que le nouveau enlève {b-1}. La différence entre ces quantités est une unité : ${b}-1={b-1}$. Cette unité reste dans la collection au lieu d’être retirée. Le reste précédent {r} gagne donc une unité : ${r}+1={r+1}$.',retrait(a,b-1)+f'\n\nLe calcul posé confirme ${a}-{b-1}={r+1}$. Je peux aussi revenir au départ avec l’addition ${r+1}+{b-1}={a}$. Le résultat est bien une unité après {r}, ce qui correspond à la comparaison initiale.','Diminuer le reste parce que le nombre retiré diminue inverse la situation. Le départ est fixé : si un objet de moins est enlevé, cet objet reste dans la collection. Le résultat augmente donc d’une unité.')]
 t=f'=== {title}\nId: {ident}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n'
 t+='Observe le calcul posé, puis réponds en expliquant les échanges nécessaires.\n\n[IMAGE_1]\n\n'+'\n\n'.join(f'{j}. {q}' for j,q in enumerate(qs,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for j,((method,s1,s2,error),answer) in enumerate(zip(details,answers),1):
  heading=['Calculer la différence','Vérifier par addition','Examiner les unités initiales','Retrouver la quantité retirée','Retirer une unité de moins'][j-1]
  t+=f'\n## Question {j} : {heading}\n\n::: methode\n{method}\n:::\n\n::: etape Lire les quantités\n{s1}\n:::\n\n::: etape Calculer et contrôler\n'+('[IMAGE_2]\n\n' if j==1 else '')+f'{s2}\n:::\n\n::: resultat\n{answer}\n:::\n\n::: attention Erreur fréquente\n{error}\n:::\n'
 t+='\n::: retenir\nAligner les rangs, échanger sans changer le départ et retirer de droite à gauche. Le reste réuni à la quantité retirée redonne le départ. Un retrait plus petit d’une unité laisse une unité de plus.\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{j}. {a}' for j,a in enumerate(answers,1))
 blocks.append(t)
write('exercices.txt','\n\n===\n\n'.join(blocks))
print('377 rédigé : cours',len((D/'cours_378.txt').read_text(encoding='utf-8')),'caractères ; dix exercices.')
