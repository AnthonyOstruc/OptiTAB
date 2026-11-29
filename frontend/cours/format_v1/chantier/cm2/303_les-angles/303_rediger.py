# -*- coding: utf-8 -*-
"""Rédaction originale locale CM2, sans sous-agent et sans accès en base."""
from pathlib import Path
import re,json
D=Path(__file__).resolve().parent
def save(name,s):
 s=s.strip()+'\n'
 s=re.sub(r'(\$[^$\n]+\$|\d) +(cm|mm|degrés)\b',lambda m:m[1]+'\u00a0'+m[2],s)
 (D/name).write_text(s,encoding='utf8')
save('cours_304.txt',r'''
Titre: Les angles

<!-- optitab:1 -->
::: objectifs
- Nommer un angle, son sommet et ses côtés.
- Comparer des ouvertures avec l'équerre ou un gabarit.
- Reproduire un angle et construire une somme ou un multiple par report.
- Obtenir la moitié d'un angle par pliage.
- Savoir qu'un angle droit mesure $90^\circ$ et sa moitié $45^\circ$.
:::

## I. Regarder l'ouverture, pas la longueur des traits

Une porte qui s'ouvre tourne autour de ses charnières. Ce qui nous intéresse ici est son **ouverture**, et non la largeur de la porte.

::: definition
Deux demi-droites de même origine forment un angle. Leur origine commune est le **sommet**. Les deux demi-droites sont les **côtés** de l'angle. On dessine seulement une partie de chaque demi-droite ; elle se prolonge dans la direction de sa flèche.
:::

[IMAGE_1]

::: methode Lire et écrire un nom
Dans $\widehat{MON}$, la lettre centrale $O$ désigne le sommet. Les côtés partent de $O$ et passent par $M$ et $N$. Les écritures $[OM)$ et $[ON)$ désignent ces demi-droites : le crochet indique leur origine, la parenthèse qu'elles se prolongent.

On peut aussi écrire $\widehat{NOM}$. Sur un dessin sans ambiguïté, on peut nommer l'angle par son seul sommet $\widehat{O}$, ou par la lettre minuscule marquée sur son ouverture, par exemple $\widehat{a}$.
:::

::: attention L'ouverture ne change pas
Prolonger les côtés, tourner ou déplacer le dessin ne change pas l'angle. Des traits plus longs ne font pas un angle plus grand.
:::

## II. Comparer à un angle droit

::: definition
- Un angle **aigu** est plus petit qu'un angle droit.
- Un angle **droit** est l'ouverture d'un coin d'équerre ou d'une feuille rectangulaire.
- Un angle **obtus** est plus grand qu'un angle droit, mais plus petit qu'un angle plat.

Un angle plat a ses côtés dans des directions opposées sur une même droite. Ici, les angles étudiés restent plus petits qu'un angle plat.
:::

[IMAGE_2]

::: methode Bien poser l'équerre
Placer le coin droit exactement sur le sommet et aligner un côté de l'équerre sur un côté de l'angle. Comparer les autres côtés : l'ouverture est plus petite, égale ou plus grande que celle de l'équerre. Tourner le dessin ne change pas ce test.
:::

## III. Comparer et reproduire avec un gabarit

::: definition Un gabarit d'angle
Un gabarit conserve une ouverture. On peut le fabriquer en décalquant le sommet et les deux côtés d'un angle, ou en découpant un coin de papier. La taille du papier n'est pas la mesure de l'angle.
:::

::: methode Comparer deux angles
1. Décalquer le premier angle.
2. Placer le sommet du calque sur celui du second angle.
3. Aligner un côté du calque sur un côté du second angle ; tourner ou retourner le calque si nécessaire.
4. Comparer les autres côtés. S'ils se superposent aussi, les angles sont égaux ; sinon, regarder lequel est le plus ouvert.
:::

[IMAGE_3]

::: methode Reproduire sur une demi-droite donnée
Placer le sommet du gabarit au point de départ demandé. Aligner l'un de ses côtés sur la demi-droite donnée. Repérer un point sur l'autre côté, retirer le calque, puis tracer avec la règle la demi-droite passant par ce point. On contrôle en reposant le gabarit : les deux côtés doivent coïncider.
:::

## IV. Additionner ou répéter des ouvertures

::: methode Construire une somme
Reporter le premier angle. À partir de son dernier côté, reporter le second **au même sommet**, de l'autre côté du côté commun, sans chevaucher l'intérieur du premier. Les deux côtés extérieurs délimitent l'angle somme.
:::

[IMAGE_4]

::: methode Construire le double ou le triple
Reporter le même gabarit deux ou trois fois à la suite, en conservant le sommet. Chaque nouveau report commence sur le dernier côté tracé. Aucun espace ni chevauchement entre les ouvertures.
:::

::: attention Deux contrôles
Des angles placés côte à côte avec deux sommets différents ne forment pas la somme cherchée. Des gabarits qui se recouvrent ne donnent pas non plus la somme de leurs ouvertures.
:::

## V. Partager une ouverture par pliage

::: methode Obtenir la moitié
Sur du papier ou du calque, plier en faisant coïncider les deux côtés de l'angle, sommet sur sommet. Marquer le pli, puis déplier. Le pli passe par le sommet et sépare l'angle en deux angles égaux.
:::

[IMAGE_5]

::: propriete Un repère en degrés
Le degré est une unité pour mesurer une ouverture. Un angle droit mesure **$90^\circ$**. En le partageant en deux angles égaux par pliage, on obtient :

$$90\div2=45.$$

Chaque moitié mesure donc **$45^\circ$**. Deux de ces moitiés reconstituent un angle droit : $45+45=90$.
:::

::: exemple Une construction connue
Un angle droit et sa moitié, juxtaposés sans chevauchement, forment une ouverture de $90+45=135^\circ$. On peut la construire avec ces gabarits, sans mesurer une ouverture quelconque.
:::

::: retenir
Je repère le sommet, puis les deux côtés. Pour comparer ou reporter, je superpose les sommets et un côté. Pour additionner, je garde un sommet commun et des ouvertures sans recouvrement. Pour partager en deux, je plie en faisant coïncider les côtés. L'angle droit vaut $90^\circ$, sa moitié $45^\circ$.
:::
''')
save('fiche_242.txt',r'''
Titre: Les angles

<!-- optitab:1 -->
::: retenir Nommer et comparer
Un angle est une ouverture entre deux demi-droites de même origine, son sommet. Dans $\widehat{ABC}$, le sommet est **B** ; les côtés partent de B vers A et vers C. On peut aussi écrire $\widehat{CBA}$.

Aigu : plus petit qu'un droit. Obtus : plus grand qu'un droit et plus petit qu'un plat. La longueur dessinée des côtés et l'orientation ne changent pas l'ouverture.
:::

::: methode Poser un gabarit
Sommet sur sommet, un côté sur un côté. Comparer l'autre côté. Pour reproduire, repérer puis tracer le second côté et contrôler avec le gabarit. On peut tourner ou retourner le calque.
:::

::: methode Construire
- Somme : reporter les deux gabarits à la suite, même sommet, sans trou ni chevauchement.
- Double ou triple : reporter le même gabarit deux ou trois fois.
- Moitié : plier pour faire coïncider les côtés, marquer puis déplier ; le pli partage l'ouverture en deux angles égaux.
:::

::: retenir Les degrés connus
Angle droit : $90^\circ$. Sa moitié par pliage : $90\div2=45^\circ$. Un droit et sa moitié : $90+45=135^\circ$.
:::

::: attention
Une lettre différente au milieu change le sommet. Des traits plus longs ne signifient pas un angle plus grand. Un gabarit mal centré ou mal aligné ne permet pas de comparer.
:::
''')

EX=[]
def ex(eid,title,diff,statement,qs,warning,solution):
 s=f'=== {title}\nId: {eid}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{statement.strip()}\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for i,(h,m,steps,r) in enumerate(qs,1):
  s+=f'\n## Question {i} : {h}\n\n::: methode\n{m}\n:::\n'
  for sh,t in steps:s+=f'\n::: etape {sh}\n{t}\n:::\n'
  s+=f'\n::: resultat\n{r}\n:::\n'
 s+=f'\n::: attention Erreur fréquente\n{warning}\n:::\n\nSolution:\n<!-- optitab:1 -->\n{solution.strip()}\n'
 EX.append(s)

ex(4095,'Découverte - Nommer une ouverture','easy',r'''
L'arc repère l'angle à étudier. Les flèches indiquent que les côtés se prolongent.

[IMAGE_1]

1. Donner le sommet et décrire les deux côtés de l'angle marqué.
2. Nommer cet angle avec trois lettres dans les deux sens, puis avec la lettre minuscule indiquée.
3. $\widehat{CBA}$ et $\widehat{BAC}$ désignent-ils tous les deux l'angle marqué ? Justifier.
''',[
('Repérer le point commun','On suit les deux côtés jusqu’à leur origine commune.',[
('Sommet et côtés',r'Les deux demi-droites partent de $B$. L’une passe par $A$, l’autre par $C$. Ce sont les côtés $[BA)$ et $[BC)$.')],
r'Sommet $B$ ; côtés issus de $B$ passant par $A$ et $C$.'),
('Écrire les noms','La lettre du sommet doit être au milieu du nom à trois lettres.',[
('Deux sens de lecture',r'En gardant $B$ au milieu, on écrit $\widehat{ABC}$ ou $\widehat{CBA}$. L’arc porte aussi la lettre $a$ : on peut écrire $\widehat{a}$.'),('Le repérage complété','[IMAGE_2]')],
r'$\widehat{ABC}=\widehat{CBA}=\widehat{a}$ : trois noms de la même ouverture.'),
('Contrôler la lettre centrale','On lit le sommet avant de regarder les autres lettres.',[
('Distinguer les sommets',r'Dans $\widehat{CBA}$, le sommet est $B$ : c’est le bon angle. Dans $\widehat{BAC}$, le sommet est $A$ : ce n’est pas l’angle marqué.')],
r'$\widehat{CBA}$ convient ; $\widehat{BAC}$ ne convient pas.')],
'Lire seulement les trois lettres sans vérifier celle du milieu peut conduire à changer de sommet.',
r'''1. Sommet B, côtés vers A et C.
2. $\widehat{ABC}$, $\widehat{CBA}$, $\widehat{a}$.
3. CBA convient ; BAC a pour sommet A.''')

ex(4096,'Découverte - Comparer au coin de l’équerre','easy',r'''
Les arcs repèrent trois ouvertures dans des orientations différentes. Utiliser le coin droit d'une équerre comme gabarit ; ne pas mesurer l'image sur l'écran.

[IMAGE_1]

1. Classer A, B et C : angle aigu, droit ou obtus. Expliquer comment placer l'équerre.
2. Quel angle a la même ouverture que le coin d'une feuille rectangulaire ? Quelle est sa mesure connue en degrés ?
3. Ranger les trois angles du plus petit au plus grand.
''',[
('Poser le coin droit','On place le sommet de l’équerre sur le sommet de l’angle et on aligne un côté.',[
('Comparer les ouvertures','A s’ouvre moins que le coin droit : il est aigu. B coïncide avec ce coin : il est droit. C s’ouvre davantage, tout en restant plus petit qu’un angle plat : il est obtus.\n\n[IMAGE_2]')],
'A aigu ; B droit ; C obtus.'),
('Utiliser le repère connu','Le coin d’une feuille rectangulaire est un angle droit.',[
('Reconnaître B',r'Le test identifie B comme un angle droit. Un angle droit mesure $90^\circ$, même si le dessin est incliné.')],
r'B a la même ouverture ; sa mesure est $90^\circ$.'),
('Comparer les trois ouvertures','Un aigu est plus petit qu’un droit, lui-même plus petit qu’un obtus.',[
('Mettre dans l’ordre','On obtient A, puis B, puis C. Ce classement concerne les ouvertures, pas les longueurs dessinées des côtés.')],
'Du plus petit au plus grand : A, B, C.')],
'Un angle droit reste droit dans toutes les orientations ; il n’a pas besoin d’un côté horizontal.',
r'''1. A aigu, B droit, C obtus. 2. B, $90^\circ$. 3. A, B, C.''')

ex(4098,'Découverte - Des traits plus longs, une autre ouverture ?','easy',r'''
Comparer les angles avec un calque en déplaçant ou en retournant le gabarit. Les dessins n'ont pas tous des côtés de la même longueur.

[IMAGE_1]

1. A et B ont-ils la même ouverture ? Décrire le contrôle au calque.
2. C a des côtés plus courts que B. Son angle est-il pourtant plus petit ? Comparer les trois ouvertures.
3. Si l'on prolonge les côtés de A, son angle devient-il plus grand ? Justifier.
''',[
('Superposer les bonnes parties','On superpose les sommets et un côté, puis on regarde le second côté.',[
('Déplacer le gabarit','Après rotation du calque de A, ses deux côtés s’alignent sur ceux de B. La longueur visible des traits ne gêne pas : ce sont les directions qui doivent coïncider.')],
'A et B ont la même ouverture.'),
('Comparer sans se laisser guider par les traits','On place les angles au même sommet avec un côté commun.',[
('Comparer C aux deux autres','Le côté libre de C s’écarte davantage du côté commun. C est donc plus grand que A et B, bien que ses traits soient plus courts.\n\n[IMAGE_2]')],
'A et B sont égaux ; C est plus grand.'),
('Prolonger sans changer de direction','Allonger un côté ne le fait pas tourner.',[
('Expliquer','Le sommet et les deux directions restent les mêmes. L’ouverture ne change pas quand on prolonge les côtés.')],
'Non : prolonger les côtés conserve l’angle.')],
'Comparer la longueur des traits ou la place de la figure sur la page ne compare pas les angles.',
'1. Oui, superposition des deux côtés après rotation.\n2. C est plus grand que A et B, qui sont égaux.\n3. Non, les directions ne changent pas.')

ex(4104,'Entraînement - Compter les reports d’un gabarit','medium',r'''
Les petits arcs à l'intérieur de A et B correspondent tous à des reports du même gabarit G, sans trou ni chevauchement.

[IMAGE_1]

1. Combien de reports de G composent A et B ? Quel angle est le plus grand ?
2. Combien de reports faut-il ajouter à A pour obtenir une ouverture égale à B ?
3. Pourquoi faut-il garder le même gabarit pour cette comparaison ?
''',[
('Compter une même unité d’ouverture','On compte les secteurs délimités par les reports, pas les traits.',[
('A puis B',r'A comporte $3$ reports de G ; B en comporte $5$. Puisque les gabarits ont la même ouverture, cinq reports occupent une ouverture plus grande que trois.')],
'A : trois reports ; B : cinq reports. B est plus grand.'),
('Compléter une ouverture','On cherche le nombre de secteurs manquants.',[
('La différence',r'$5-3=2$. On ajoute deux reports de G, au même sommet et à la suite des trois premiers.\n\n[IMAGE_2]'.replace(r'\n','\n'))],
'Deux reports supplémentaires de G.'),
('Conserver l’unité de comparaison','Le nombre de parts n’est comparable que si les parts ont la même ouverture.',[
('Expliquer','Trois grands gabarits pourraient ouvrir davantage que cinq très petits. Ici, G est identique pour A et B : le comptage permet donc de conclure.')],
'Le même gabarit garantit une comparaison valable.')],
'Compter les demi-droites au lieu des secteurs ajouterait un élément : trois reports sont délimités par quatre côtés successifs.',
'1. Trois et cinq ; B est plus grand.\n2. Deux reports.\n3. Il faut une même unité d’ouverture.')

ex(4105,'Entraînement - Reproduire sur une nouvelle demi-droite','medium',r'''
Reproduire l'angle modèle en O, à partir de la demi-droite déjà tracée. On peut le décalquer ou suivre les étapes sur une feuille ; aucune mesure en degrés n'est demandée.

[IMAGE_1]

1. Décrire comment placer le gabarit sur la demi-droite de départ.
2. Expliquer puis réaliser le tracé du second côté. Comment contrôler la reproduction ?
''',[
('Placer le gabarit','On fixe d’abord le sommet et la direction du premier côté.',[
('Deux alignements indispensables','On décalque le sommet et les deux côtés du modèle. On place le sommet du calque sur O et on fait coïncider l’un de ses côtés avec la demi-droite donnée. On tourne le calque pour l’aligner, sans modifier son ouverture.')],
'Sommet sur O et premier côté aligné sur la demi-droite.'),
('Tracer et vérifier','On conserve la direction du second côté avec un point repère.',[
('Le tracé','On marque un point sur le second côté du calque. Après avoir retiré le calque, on trace à la règle la demi-droite issue de O passant par ce point.\n\n[IMAGE_2]'),
('Le contrôle','On repose le gabarit : sommet sur O, premier côté aligné. Son autre côté doit aussi coïncider avec le côté tracé. L’angle reproduit reste obtus comme le modèle.')],
'La nouvelle ouverture est égale au modèle, contrôlée par superposition.')],
'Décalquer uniquement les extrémités de traits de longueurs différentes ne suffit pas : il faut conserver le sommet et les directions.',
'1. Sommet sur O et un côté sur la demi-droite.\n2. Marquer un point, tracer depuis O, puis contrôler les deux côtés avec le calque.')

ex(4106,'Entraînement - Réunir deux ouvertures différentes','medium',r'''
Deux gabarits a et b sont donnés. Construire leur somme à partir de la demi-droite issue de O, sans mesurer leurs ouvertures en degrés.

[IMAGE_1]

1. Décrire l'ordre et le placement des deux reports pour construire la somme.
2. Quels côtés délimitent l'angle somme ? Comparer l'ouverture obtenue à un angle droit.
3. Que se passerait-il si le second gabarit était posé par-dessus l'intérieur du premier ?
''',[
('Reporter à la suite','Le sommet reste O et chaque nouveau report commence sur le dernier côté.',[
('Premier puis second','On reporte a à partir de la demi-droite donnée. On place ensuite b avec le même sommet O, un côté sur le dernier côté de a, et l’intérieur de b en dehors de celui de a. On trace le dernier côté de b.\n\n[IMAGE_2]')],
'Même sommet O, un côté commun, ouvertures juxtaposées sans recouvrement.'),
('Lire l’ouverture totale','On regarde les côtés extérieurs, puis on compare au gabarit droit.',[
('La somme et le coin droit','Le premier côté de a et le dernier côté de b délimitent la somme. Le côté commun sépare les deux morceaux. En posant le coin d’équerre, l’ouverture totale est plus grande qu’un angle droit et plus petite qu’un angle plat.')],
'La somme est un angle obtus.'),
('Éviter de compter deux fois une partie','Une somme d’ouvertures exige des intérieurs sans chevauchement.',[
('L’erreur','En recouvrant une partie du premier angle avec le second, on perd une partie de l’ouverture attendue. Les côtés extérieurs ne délimitent plus la somme des deux gabarits.')],
'Un recouvrement ne construit pas la somme demandée.')],
'Les sommets doivent coïncider ; poser seulement deux dessins côte à côte ne suffit pas.',
'1. Reporter a puis b au même sommet, sans chevauchement.\n2. Les deux côtés extérieurs ; somme obtuse.\n3. Le recouvrement fausse la somme.')

ex(4107,'Problème - Partager un angle par pliage','medium',r'''
Un atelier veut partager l'ouverture obtuse dessinée en deux ouvertures égales, sans rapporteur. On travaille sur une feuille ou un calque.

[IMAGE_1]

1. Expliquer comment plier la feuille pour obtenir la moitié de l'angle.
2. Après dépliage, où passe le pli ? Pourquoi les deux ouvertures sont-elles égales ?
3. Comparer chacune des moitiés à un angle droit. Est-elle aiguë ou obtuse ?
''',[
('Faire coïncider les côtés','On partage par superposition, pas à l’œil.',[
('Le pliage','On ramène un côté exactement sur l’autre, en maintenant le sommet commun. On marque le pli puis on déplie la feuille.\n\n[IMAGE_2]')],
'Le pli se construit en superposant les deux côtés et leur sommet.'),
('Interpréter le pli','Le pli est l’axe qui échange les deux côtés superposés.',[
('Deux parts superposables','Le pli passe par le sommet. Quand on replie, une moitié de l’ouverture recouvre exactement l’autre. Elles ont donc la même grandeur et reconstituent ensemble l’angle de départ.')],
'Le pli passe par le sommet et délimite deux angles égaux.'),
('Comparer à l’angle droit','On utilise le gabarit droit sur la moitié obtenue.',[
('Le contrôle','Le coin droit est plus ouvert que chaque moitié dessinée. Chaque moitié est donc aiguë. L’angle initial est plus petit qu’un angle plat : en le partageant en deux, on obtient une ouverture plus petite qu’un angle droit.')],
'Chaque moitié est un angle aigu.')],
'Tracer une ligne à peu près au milieu ne prouve pas l’égalité : le pliage doit faire coïncider les côtés.',
'1. Superposer les côtés et marquer le pli.\n2. Pli au sommet ; moitiés superposables.\n3. Les deux moitiés sont aiguës.')

ex(4108,'Problème - Construire un motif en éventail','medium',r'''
Le petit gabarit G sert à construire un motif. Toutes les ouvertures doivent se suivre au même sommet, sans trou ni chevauchement.

[IMAGE_1]

1. Construire le double de G, puis son triple. Décrire les reports.
2. Comparer le double et le triple de G à un angle droit à l'aide d'une équerre.
3. Un élève place trois gabarits avec trois sommets différents. A-t-il construit le triple de G ? Expliquer.
''',[
('Répéter une ouverture identique','On repart du dernier côté tracé en gardant le même sommet.',[
('Deux puis trois reports','Pour le double, on reporte G une première fois, puis une seconde fois à la suite. Pour le triple, on ajoute un troisième report de G. Les côtés intérieurs marquent la séparation des reports.\n\n[IMAGE_2]')],
'Double : deux reports ; triple : trois reports au même sommet.'),
('Utiliser le coin droit','On aligne le sommet et un côté du coin droit sur ceux du motif.',[
('Deux comparaisons','Le double est moins ouvert que l’équerre : il est aigu. Le triple dépasse l’angle droit tout en restant plus petit qu’un plat : il est obtus. Il faut comparer le motif complet, pas un seul petit secteur.')],
'Le double est aigu ; le triple est obtus.'),
('Garder un sommet commun','Un multiple est une ouverture unique formée de reports successifs.',[
('Expliquer','Trois petits angles éloignés peuvent tous être égaux à G, mais ils ne forment pas une seule ouverture au même sommet. Il faut les reporter à la suite autour d’un sommet commun.')],
'Non : trois sommets différents ne construisent pas l’angle triple demandé.')],
'Le nombre de morceaux ne suffit pas : leurs sommets et leurs côtés successifs doivent être bien placés.',
'1. Deux puis trois reports.\n2. Double aigu, triple obtus.\n3. Non, il manque un sommet commun.')

ex(4112,'Problème - Contrôler le placement d’un gabarit','medium',r'''
Trois essais montrent le même gabarit orange posé sur un angle bleu. Dans l'essai 3, le gabarit a été retourné. On veut comparer les ouvertures, sans tenir compte de la longueur des traits.

[IMAGE_1]

1. Dans quel essai les sommets ne sont-ils pas superposés ? Pourquoi ne peut-on pas conclure ainsi ?
2. Dans quel autre essai les sommets coïncident-ils, mais pas les premiers côtés ? Décrire la correction.
3. L'essai 3 permet-il de conclure à l'égalité des ouvertures ? Retourner un gabarit change-t-il son angle ?
''',[
('Contrôler les sommets','Le premier contrôle porte sur l’origine commune des côtés.',[
('Essai 1','Le sommet orange est décalé par rapport au sommet bleu. Il faut déplacer le gabarit pour superposer les sommets ; la position actuelle ne permet pas une comparaison valable.')],
'Essai 1 : sommets décalés, comparaison invalide.'),
('Contrôler un côté','Après les sommets, on doit superposer au moins un côté.',[
('Essai 2','Les sommets coïncident, mais le premier côté orange est tourné par rapport au premier côté bleu. On fait pivoter le gabarit autour du sommet jusqu’à aligner ces côtés.\n\n[IMAGE_2]')],
'Essai 2 : tourner le gabarit autour du sommet pour aligner un côté.'),
('Comprendre un retournement','On regarde si les deux côtés se superposent après placement.',[
('Essai 3','Dans l’essai 3, les sommets et les deux côtés sont superposés : les ouvertures sont égales. Retourner le gabarit change la face visible du papier, mais ne l’étire pas et ne modifie pas l’ouverture.')],
'Oui : les ouvertures sont égales. Retourner conserve l’angle.')],
'Un retournement est autorisé ; un étirement ou un mauvais alignement ne l’est pas pour comparer les angles.',
'1. Essai 1.\n2. Essai 2 : faire pivoter le gabarit.\n3. Oui ; retourner conserve l’ouverture.')

ex(4114,'Synthèse - Plier puis assembler pour une enseigne','hard',r'''
Pour dessiner le coin d'une enseigne, on dispose seulement d'un coin de feuille rectangulaire, de calque et d'une règle. Le coin de feuille est un angle droit.

[IMAGE_1]

1. Comment fabriquer un gabarit égal à la moitié du coin droit ? Quelle mesure connue obtient-on ?
2. Construire une ouverture égale à un angle droit et à sa moitié réunis. Décrire les placements et donner sa mesure.
3. Cette ouverture est-elle aiguë, droite ou obtuse ? Comment la contrôler sans rapporteur ?
4. Si l'on assemble deux moitiés du coin droit au lieu d'un droit et d'une moitié, que construit-on ?
''',[
('Fabriquer une moitié par pliage','On fait coïncider les deux côtés du coin droit.',[
('Plier puis déplier',r'On marque le pli passant par le sommet. Les deux moitiés se superposent ; chacune vaut $90\div2=45^\circ$.')],
r'Le gabarit obtenu mesure $45^\circ$.'),
('Juxtaposer les ouvertures','On garde le sommet et on place le second gabarit contre le dernier côté du premier.',[
('Construire',r'On reporte l’angle droit, puis le gabarit de $45^\circ$ à sa suite, sans chevauchement. Le premier côté et le dernier côté délimitent l’ouverture totale.\n\n[IMAGE_2]'.replace(r'\n','\n')),
('Calculer la mesure connue',r'$90+45=135^\circ$.')],
r'Le coin de l’enseigne mesure $135^\circ$.'),
('Contrôler la nature','On compare au coin droit et on vérifie la juxtaposition.',[
('Deux vérifications','L’ouverture obtenue dépasse l’angle droit et reste plus petite qu’un plat : elle est obtuse. En reposant le coin droit puis sa moitié à la suite, on doit retrouver exactement les côtés du dessin.')],
'Angle obtus, contrôlé avec le coin droit et sa moitié.'),
('Réunir deux moitiés','Deux parts égales reconstituent le tout partagé.',[
('Reconstituer le coin droit',r'$45+45=90^\circ$. Deux moitiés du coin droit redonnent un angle droit, et non le coin obtus demandé.')],
r'On construit un angle droit de $90^\circ$.')],
'Le pli doit partager le coin en deux parts égales ; une diagonale tracée à l’œil ne remplace pas le contrôle par superposition.',
r'''1. Pliage du coin droit, $45^\circ$.
2. Un droit puis sa moitié, $135^\circ$.
3. Obtus, contrôle avec les deux gabarits.
4. Deux moitiés : $90^\circ$, un angle droit.''')

save('exercices.txt','\n===\n\n'.join(EX))
kept={4095,4096,4098,4104,4105,4106,4107,4108,4112,4114}
meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf8'))
save('exercices_retires.txt','\n'.join(f"{e['id']} # {e['titre']} — variante remplacée par une tâche distincte dans les dix exercices conservés." for e in meta['exercices'] if e['id'] not in kept))
print('303 : cours, fiche, dix exercices et trente questions rédigés localement.')
