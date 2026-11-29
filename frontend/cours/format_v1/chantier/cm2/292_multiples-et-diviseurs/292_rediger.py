from pathlib import Path
import json, shutil
D=Path(__file__).resolve().parent
S=D/'sauvegardes'/'292_source_initiale'
if not S.exists(): shutil.copytree(D/'source_en_ligne',S)
(D/'etat.json').write_text(json.dumps({'statut':'en_cours','agent':'CM2 A — 292','maj':'2026-11-09'},ensure_ascii=False,indent=2),encoding='utf-8')
def write(n,t): (D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('cours_293.txt',r'''
Titre: Multiples et diviseurs

<!-- optitab:1 -->
::: objectifs
- Reconnaître un multiple et un diviseur avec les tables ou un partage sans reste.
- Utiliser les critères de divisibilité par $2$, $5$ et $10$.
- Trouver des diviseurs d'un entier jusqu'à $100$, et tous ses diviseurs jusqu'à $30$.
- Chercher des diviseurs communs et des multiples communs.
:::

## I. Des groupes sans reste

On range $20$ jetons dans $4$ sachets de même taille. Chaque sachet contient $5$ jetons : aucun jeton ne reste.

[IMAGE_1]

::: definition Deux mots pour un même produit
Comme $20=4\times5$, **$20$ est un multiple de $4$** et **$4$ est un diviseur de $20$**. On dit aussi que $20$ est **divisible par $4$**.

$5$ est lui aussi un diviseur de $20$. Un diviseur permet un partage en parts égales **sans reste**.
:::

::: methode Vérifier un diviseur
Chercher le nombre dans la table du diviseur, ou effectuer un partage. Un produit exact prouve que le nombre convient. Un reste non nul prouve qu'il ne convient pas.
:::

::: exemple Tester $7$
$84=7\times12$ : $7$ est un diviseur de $84$.

$86=7\times12+2$ : il reste $2$, donc $7$ ne divise pas $86$.
:::

::: attention Ne pas inverser les mots
$4$ divise $20$ ; $20$ est multiple de $4$. Le produit $4\times5=20$ permet de vérifier le sens des phrases.
:::

::: remarque Les cas utiles
$1$ divise tout entier. Tout entier non nul se divise lui-même. $0$ est un multiple de tout entier non nul : par exemple $0=7\times0$. Dans ce chapitre, on cherche toujours des **diviseurs positifs** : on ne divise jamais par $0$.
:::

## II. Trois tests sur le chiffre des unités

::: propriete Les critères à connaître
| Divisible par | Son chiffre des unités est… |
|---|---|
| $2$ | $0$, $2$, $4$, $6$ ou $8$ |
| $5$ | $0$ ou $5$ |
| $10$ | $0$ |
:::

::: exemple Lire la dernière unité
$2\,350$ finit par $0$ : il est divisible par $2$, par $5$ et par $10$.

$1\,275$ finit par $5$ : il est divisible par $5$, mais ni par $2$ ni par $10$.

$408$ finit par $8$ : il est divisible par $2$, mais ni par $5$ ni par $10$.
:::

::: attention Un test a son domaine
Pour tester $6$, $7$ ou $8$, on utilise les tables, une multiplication ou une division. Le chiffre des unités seul ne suffit pas.
:::

## III. Trouver des diviseurs

::: methode Quelques diviseurs d'un nombre jusqu'à $100$
Chercher des produits égaux au nombre. Chaque produit donne deux diviseurs : $70=7\times10$ donne $7$ et $10$ ; $70=2\times35$ donne $2$ et $35$.
:::

::: methode Tous les diviseurs d'un nombre jusqu'à $30$
Tester les petits nombres **dans l'ordre** et écrire les produits par paires. Garder les deux facteurs de chaque produit, puis ranger sans répétition. On a terminé quand les paires se retrouvent dans l'autre sens.
:::

::: exemple Tous les diviseurs de $12$
$12=1\times12$, $12=2\times6$ et $12=3\times4$.

La paire suivante, $4\times3$, répète la précédente. Les rectangles montrent les trois possibilités, sans compter deux fois un rectangle tourné.

[IMAGE_2]

La liste complète est **$1$ ; $2$ ; $3$ ; $4$ ; $6$ ; $12$**.
:::

::: attention Une liste complète se justifie
Pour $16$, les paires sont $1\times16$, $2\times8$ et $4\times4$ ; $3$ ne convient pas. On écrit $4$ une seule fois : les diviseurs sont $1$ ; $2$ ; $4$ ; $8$ ; $16$.
:::

## IV. Des diviseurs communs

Avec $16$ crayons bleus et $24$ crayons rouges, on veut préparer des trousses identiques et utiliser tous les crayons. Le nombre de trousses doit diviser **les deux quantités**.

::: methode Comparer deux listes
Écrire les diviseurs de chaque nombre, puis garder ceux présents dans les deux listes.
:::

[IMAGE_3]

::: exemple
Les diviseurs communs de $16$ et de $24$ sont $1$ ; $2$ ; $4$ ; $8$.

On peut faire $8$ trousses identiques : $16\div8=2$ crayons bleus et $24\div8=3$ crayons rouges par trousse.
:::

## V. Des multiples communs

Des bandes mesurent $3$ cm et d'autres $4$ cm. On aligne des bandes d'une seule sorte, sans espace ni chevauchement. Quelles longueurs peuvent être obtenues avec chacune des deux sortes ?

::: methode Comparer deux tables
Écrire les multiples de chaque nombre et garder les nombres présents dans les deux listes. Préciser une limite si l'on demande une liste finie.
:::

::: exemple Jusqu'à $24$ cm, sans compter $0$
- Multiples de $3$ : $3$, $6$, $9$, $12$, $15$, $18$, $21$, $24$.
- Multiples de $4$ : $4$, $8$, $12$, $16$, $20$, $24$.

Les longueurs communes sont $12$ cm et $24$ cm. La première longueur positive commune est $12$ cm.

[IMAGE_4]
:::

::: retenir Choisir le bon outil
- **Partager sans reste** : chercher des diviseurs.
- **Former une longueur avec des répétitions** : chercher des multiples.
- **Commun** signifie « qui convient aux deux nombres ».
- Pour $2$, $5$ et $10$, regarder le chiffre des unités ; pour les autres tests, calculer.
:::
''')
write('fiche_231.txt',r'''
Titre: Multiples et diviseurs

<!-- optitab:1 -->
::: retenir Les mots
$20=4\times5$ : **$20$ est multiple de $4$** ; **$4$ divise $20$**. Le partage est sans reste. $1$ et le nombre lui-même sont toujours des diviseurs d'un entier positif. On ne divise pas par $0$.
:::

::: propriete Lire le chiffre des unités
| Divisible par | Dernier chiffre |
|---|---|
| $2$ | $0$, $2$, $4$, $6$, $8$ |
| $5$ | $0$ ou $5$ |
| $10$ | $0$ |
Pour un autre diviseur, utiliser les tables ou un calcul.
:::

::: methode Trouver tous les diviseurs
Chercher les produits par paires, dans l'ordre, jusqu'aux paires répétées.

$12=1\times12=2\times6=3\times4$.

Diviseurs : $1$ ; $2$ ; $3$ ; $4$ ; $6$ ; $12$.
:::

::: methode Chercher des nombres communs
**Diviseurs communs** : comparer les listes de diviseurs pour partager deux collections sans reste.

**Multiples communs** : comparer les tables pour obtenir la même longueur ou retrouver un rendez-vous. $12=3\times4=4\times3$ est un multiple commun de $3$ et $4$.
:::

::: attention Avant de répondre
Je distingue multiple et diviseur. Je garde seulement les nombres qui conviennent aux **deux** listes. Si l'on demande des multiples positifs, je ne compte pas $0$.
:::
''')

EX=[]
def ex(eid,title,diff,intro,qs,cor,sol,attention):
    b=f'=== {title}\nId: {eid}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{intro}\n\n'
    b+='\n'.join(f'{i}. {q}' for i,q in enumerate(qs,1))+'\n\nÉtapes:\n<!-- optitab:1 -->\n'
    for i,(titre,meth,etapes,result) in enumerate(cor,1):
        b+=f'\n## Question {i} : {titre}\n\n::: methode\n{meth}\n:::\n'
        for t,c in etapes: b+=f'\n::: etape {t}\n{c}\n:::\n'
        b+=f'\n::: resultat\n{result}\n:::\n'
    b+=f'\n::: attention Erreur fréquente\n{attention}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'
    b+='\n'.join(f'{i}. {q}' for i,q in enumerate(sol,1))
    EX.append(b)

ex(3864,'Découverte - Les mots de la multiplication','easy',r'On dispose de $24$ jetons. Le dessin montre des sachets pouvant contenir $6$ jetons chacun.\n\n[IMAGE_1]'.replace(r'\n','\n'),[
r'Combien de sachets pleins peut-on faire sans reste ? Écrire le produit correspondant.',r'Écrire une phrase avec « multiple », puis une phrase avec « diviseur », à propos de $24$ et $6$.',r'Peut-on ranger $25$ jetons dans des sachets de $6$ sans reste ?'],[
('Former les sachets','Chercher $24$ dans la table de $6$.',[('Compter les groupes',r'$6+6+6+6=24$, donc $6\times4=24$.\n\n[IMAGE_2]'.replace(r'\n','\n'))],r'On fait **$4$ sachets** sans reste : $24=6\times4$.'),
('Employer les mots','Lire le même produit dans les deux sens.',[('Relier au partage',r'$24=6\times4$ : $24$ est fait de groupes de $6$, et le partage par $6$ est exact.')],r'**$24$ est un multiple de $6$ ; $6$ est un diviseur de $24$.**'),
('Tester $25$','Chercher les deux multiples de $6$ qui entourent $25$.',[('Calculer le reste',r'$6\times4=24$ et $6\times5=30$. Après $4$ sachets, il reste $25-24=1$ jeton.')],r'**Non** : $25=6\times4+1$, avec un reste de $1$.')],
['$4$ sachets ; $24=6\\times4$.','$24$ est multiple de $6$ ; $6$ divise $24$.','Non : reste $1$.'],r'Un partage avec un reste, même petit, ne donne pas un diviseur.')

ex(3865,'Découverte - Trois tests rapides','easy',r'On étudie les nombres $120$, $132$ et $145$.',[
r'Pour chacun, dire s’il est divisible par $2$, par $5$ et par $10$. Justifier avec son chiffre des unités.',r'Lina dit : « Un nombre divisible par $5$ est toujours divisible par $10$. » A-t-elle raison ?'],[
('Appliquer les trois critères','Lire seulement le chiffre des unités, puis utiliser chaque critère.',[('Examiner chaque nombre',r'$120$ finit par $0$ : les trois critères conviennent. $132$ finit par $2$ : seul le critère de $2$ convient. $145$ finit par $5$ : seul le critère de $5$ convient.')],r'| Nombre | Par $2$ | Par $5$ | Par $10$ |\n|---|---|---|---|\n| $120$ | oui | oui | oui |\n| $132$ | oui | non | non |\n| $145$ | non | oui | non |'.replace(r'\n','\n')),
('Vérifier une affirmation','Un seul exemple contraire suffit à réfuter « toujours ».',[('Utiliser $145$',r'$145=5\times29$ : il est divisible par $5$. Il finit par $5$, pas par $0$ : il n’est pas divisible par $10$.')],r'**Lina a tort.** $145$ est un contre-exemple.')],
[r'$120$ : les trois ; $132$ : seulement $2$ ; $145$ : seulement $5$.','Non, par exemple $145$.'],r'Finir par $5$ suffit pour être divisible par $5$, mais pas par $10$.')

ex(3866,'Découverte - Les rectangles de 18 carrés','easy',r'On assemble $18$ carrés identiques pour former un rectangle plein. Deux rectangles tournés sont considérés comme identiques.\n\n[IMAGE_1]'.replace(r'\n','\n'),[
r'Trouver toutes les paires de nombres de carrés sur les deux côtés.',r'En déduire tous les diviseurs de $18$ et le nombre de rectangles différents.'],[
('Chercher les dimensions','Tester les nombres dans l’ordre, sans répéter les paires inversées.',[('Tester les petits côtés',r'$1\times18=18$, $2\times9=18$, $3\times6=18$. $4\times4=16$ et $4\times5=20$ : $4$ ne convient pas. $5\times3=15$ et $5\times4=20$ : $5$ ne convient pas. Avec $6$, on retrouve $6\times3$.'),('Représenter les trois possibilités',r'[IMAGE_2]')],r'Les paires sont **$1$ et $18$ ; $2$ et $9$ ; $3$ et $6$**.'),
('Donner la liste complète','Prendre les deux nombres de chaque paire, puis les ranger.',[('Rassembler sans oubli',r'Les trois paires donnent $1$, $18$, $2$, $9$, $3$, $6$. Rangés du plus petit au plus grand, ils donnent six nombres.')],r'Les diviseurs sont **$1$ ; $2$ ; $3$ ; $6$ ; $9$ ; $18$**. Il y a **$3$ rectangles**.')],
[r'$1\times18$, $2\times9$, $3\times6$.',r'$1$ ; $2$ ; $3$ ; $6$ ; $9$ ; $18$. Trois rectangles.'],r'$6\times3$ et $3\times6$ représentent le même rectangle tourné : ne pas le compter deux fois.')

ex(3871,'Entraînement - Le rangement sans reste','medium',r'Une école range des objets en boîtes de même taille.',[
r'$8$ est-il un diviseur de $96$ ? Justifier.',r'$7$ est-il un diviseur de $93$ ? Justifier.',r'Donner quatre diviseurs différents de $60$, en utilisant deux produits.'],[
('Tester $8$','Décomposer $96$ en un produit contenant $8$.',[('Prolonger la table',r'$8\times10=80$ ; $96-80=16$ ; $8\times2=16$. Donc $8\times12=96$.')],r'**Oui**, $8$ divise $96$ : $96=8\times12$.'),
('Tester $7$','Chercher le multiple de $7$ juste avant $93$.',[('Encadrer par deux multiples',r'$7\times13=91$ et $7\times14=98$. On a $91<93<98$ et $93-91=2$.')],r'**Non**, $93=7\times13+2$ : reste $2$.'),
('Trouver quatre diviseurs','Chaque produit exact donne deux diviseurs.',[('Choisir deux paires',r'$60=2\times30$ et $60=5\times12$. On obtient quatre nombres différents.')],r'Par exemple : **$2$ ; $5$ ; $12$ ; $30$**.')],
[r'Oui : $96=8\times12$.',r'Non : $93=7\times13+2$.',r'Par exemple $2$, $5$, $12$, $30$.'],r'Pour $7$ ou $8$, le chiffre des unités ne suffit pas : il faut un produit exact ou un partage.')

ex(3873,'Entraînement - Toutes les paires pour 24','medium',r'Noé cherche tous les diviseurs de $24$. Il a écrit : « $1$, $2$, $3$, $4$, $6$, $24$ ».',[
r'Trouver les paires de facteurs de $24$ et corriger la liste de Noé.',r'Pour $25$, faut-il écrire deux fois $5$ dans la liste des diviseurs ? Donner la liste complète.'],[
('Compléter la recherche','Écrire les produits dans l’ordre et garder les deux facteurs.',[('Tester les paires',r'$1\times24=24$, $2\times12=24$, $3\times8=24$, $4\times6=24$. $5\times4=20$ et $5\times5=25$ : $5$ ne convient pas. Avec $6$, la paire $6\times4$ est répétée.'),('Comparer avec Noé',r'Noé a oublié $12$ dans $2\times12$ et $8$ dans $3\times8$.')],r'Diviseurs de $24$ : **$1$ ; $2$ ; $3$ ; $4$ ; $6$ ; $8$ ; $12$ ; $24$**.'),
('Étudier $25$','Un diviseur n’est écrit qu’une fois, même si les deux facteurs sont égaux.',[('Tester de $1$ à $5$',r'$1\times25=25$. $2\times12=24$ et $2\times13=26$ ; $3\times8=24$ et $3\times9=27$ ; $4\times6=24$ et $4\times7=28$ : $2$, $3$, $4$ ne conviennent pas. Enfin $5\times5=25$. Au-delà de $5$, les paires s’inversent.')],r'On écrit $5$ **une seule fois**. Diviseurs de $25$ : **$1$ ; $5$ ; $25$**.')],
[r'$1$ ; $2$ ; $3$ ; $4$ ; $6$ ; $8$ ; $12$ ; $24$.',r'Non : $1$ ; $5$ ; $25$.'],r'Ne pas oublier le deuxième facteur d’une paire. Une liste de diviseurs ne contient pas de doublon.')

ex(3874,'Entraînement - Deux collections à partager','medium',r'On compare les nombres $20$ et $30$.\n\n[IMAGE_1]'.replace(r'\n','\n'),[
r'Écrire tous les diviseurs de $20$, puis de $30$.',r'Donner tous leurs diviseurs communs. $6$ convient-il ?'],[
('Construire les deux listes','Chercher les paires pour chaque nombre séparément.',[('Pour $20$',r'$20=1\times20=2\times10=4\times5$. $3\times6=18$ et $3\times7=21$ : $3$ ne convient pas. Après $4\times5$, les paires s’inversent.'),('Pour $30$',r'$30=1\times30=2\times15=3\times10=5\times6$. $4\times7=28$ et $4\times8=32$ : $4$ ne convient pas. Après $5\times6$, les paires s’inversent.')],r'Pour $20$ : **$1$, $2$, $4$, $5$, $10$, $20$**. Pour $30$ : **$1$, $2$, $3$, $5$, $6$, $10$, $15$, $30$**.'),
('Garder les nombres communs','Comparer les deux listes, nombre par nombre.',[('Sélectionner les nombres présents deux fois',r'$1$, $2$, $5$ et $10$ sont dans les deux listes. $6$ divise $30$, mais $20=6\times3+2$.\n\n[IMAGE_2]'.replace(r'\n','\n'))],r'Diviseurs communs : **$1$ ; $2$ ; $5$ ; $10$**. **$6$ ne convient pas.**')],
[r'$20$ : $1$, $2$, $4$, $5$, $10$, $20$. $30$ : $1$, $2$, $3$, $5$, $6$, $10$, $15$, $30$.',r'$1$ ; $2$ ; $5$ ; $10$. Non pour $6$.'],r'« Commun » impose un partage exact des deux nombres, pas d’un seul.')

ex(3879,'Problème - Des étiquettes à trier','medium',r'Une imprimerie a trois commandes : $1\,240$, $1\,375$ et $2\,418$ étiquettes. Chaque commande est emballée séparément.',[
r'Quelles commandes peut-on emballer en paquets de $10$ sans reste ? en paquets de $5$ ? en paquets de $2$ ?',r'On remplace le chiffre des unités de $1\,37\square$. Quels chiffres permettent des paquets de $5$ ? Et des paquets de $10$ ?'],[
('Choisir les commandes','Utiliser les critères sur le dernier chiffre.',[('Lire les trois unités',r'$1\,240$ finit par $0$ : $2$, $5$ et $10$ conviennent. $1\,375$ finit par $5$ : seul $5$ convient. $2\,418$ finit par $8$ : seul $2$ convient.')],r'Par $10$ : **$1\,240$**. Par $5$ : **$1\,240$ et $1\,375$**. Par $2$ : **$1\,240$ et $2\,418$**.'),
('Choisir l’unité','Traduire chaque critère en chiffres possibles.',[('Compléter l’écriture',r'Pour $5$, le dernier chiffre doit être $0$ ou $5$ : on obtient $1\,370$ ou $1\,375$. Pour $10$, seul $0$ convient : $1\,370$.')],r'Paquets de $5$ : **$0$ ou $5$**. Paquets de $10$ : **$0$**.')],
[r'$10$ : $1\,240$ ; $5$ : $1\,240$ et $1\,375$ ; $2$ : $1\,240$ et $2\,418$.',r'$5$ : $0$ ou $5$ ; $10$ : $0$.'],r'La présence d’un $5$ au milieu du nombre ne suffit pas : seul le chiffre des unités intervient ici.')

ex(3881,'Problème - Des sachets identiques','medium',r'Une classe a $18$ autocollants ronds et $24$ autocollants carrés. Elle veut des sachets tous identiques, contenant les deux formes, sans rien laisser.\n\n[IMAGE_1]'.replace(r'\n','\n'),[
r'Quels sont tous les nombres possibles de sachets ?',r'Quel est le plus grand nombre possible de sachets ? Donner leur composition et vérifier.'],[
('Lister les possibilités','Le nombre de sachets doit diviser $18$ et $24$.',[('Écrire les diviseurs',r'$18=1\times18=2\times9=3\times6$ donne $1$, $2$, $3$, $6$, $9$, $18$. Pour $24$, les paires $1\times24$, $2\times12$, $3\times8$, $4\times6$ donnent $1$, $2$, $3$, $4$, $6$, $8$, $12$, $24$.'),('Comparer',r'Les nombres présents dans les deux listes sont $1$, $2$, $3$ et $6$. Chacun permet de répartir les deux formes sans reste.')],r'On peut faire **$1$, $2$, $3$ ou $6$ sachets**.'),
('Composer le plus grand nombre de sachets','Choisir la plus grande possibilité, puis partager chaque collection.',[('Calculer par sachet',r'La plus grande possibilité est $6$. $18\div6=3$ ronds ; $24\div6=4$ carrés. On vérifie : $6\times3=18$ et $6\times4=24$.\n\n[IMAGE_2]'.replace(r'\n','\n'))],r'**$6$ sachets**, avec **$3$ ronds et $4$ carrés** dans chacun.')],
[r'$1$, $2$, $3$ ou $6$ sachets.',r'$6$ sachets de $3$ ronds et $4$ carrés.'],r'On partage séparément les deux collections : partager seulement le total ne garantit pas des sachets identiques.')

ex(3882,'Problème - Des chemins de même longueur','medium',r'On aligne des baguettes de $6$ cm pour un chemin, et des baguettes de $8$ cm pour un autre. Chaque chemin utilise une seule sorte, sans espace ni chevauchement.\n\n[IMAGE_1]'.replace(r'\n','\n'),[
r'Écrire les longueurs positives possibles jusqu’à $50$ cm pour chaque chemin.',r'Quelles longueurs jusqu’à $50$ cm conviennent aux deux ? Pour la plus courte, combien faut-il de baguettes de chaque sorte ?'],[
('Écrire les longueurs','Multiplier la longueur d’une baguette par $1$, $2$, $3$…',[('Avancer de $6$ en $6$',r'$6\times1=6$, puis $12$, $18$, $24$, $30$, $36$, $42$, $48$. Le suivant, $6\times9=54$, dépasse $50$.'),('Avancer de $8$ en $8$',r'$8\times1=8$, puis $16$, $24$, $32$, $40$, $48$. Le suivant, $8\times7=56$, dépasse $50$.')],r'Pour $6$ cm : **$6$, $12$, $18$, $24$, $30$, $36$, $42$, $48$**. Pour $8$ cm : **$8$, $16$, $24$, $32$, $40$, $48$**.'),
('Comparer et construire','Garder les longueurs des deux listes, puis diviser la plus courte.',[('Retenir les longueurs communes',r'$24$ et $48$ sont les seuls nombres présents dans les deux listes.'),('Construire $24$ cm',r'$24\div6=4$ et $24\div8=3$. On vérifie : $4\times6=24$ et $3\times8=24$.\n\n[IMAGE_2]'.replace(r'\n','\n'))],r'Longueurs communes : **$24$ cm et $48$ cm**. Pour $24$ cm : **$4$ baguettes de $6$ cm ou $3$ de $8$ cm**.')],
[r'$6$ cm : $6$, $12$, $18$, $24$, $30$, $36$, $42$, $48$. $8$ cm : $8$, $16$, $24$, $32$, $40$, $48$.',r'$24$ et $48$ cm ; pour $24$ cm, $4$ baguettes de $6$ ou $3$ de $8$.'],r'Additionner $6$ et $8$ ne donne pas une longueur commune : $14$ n’est dans aucune des deux tables.')

ex(3884,'Synthèse - Préparer la fête de l’école','hard',r'Pour une fête, on prépare des lots avec $12$ rubans bleus et $20$ rubans jaunes. Deux lampes clignotent ensemble au départ : l’une toutes les $9$ secondes, l’autre toutes les $12$ secondes.',[
r'Peut-on faire $5$ lots identiques en utilisant tous les rubans ? Donner tous les nombres possibles de lots.',r'On choisit le plus grand nombre possible de lots. Combien contient chacun de rubans de chaque couleur ?',r'À quels instants strictement après le départ et jusqu’à $60$ secondes les deux lampes clignotent-elles ensemble ?',r'Un billet porte le numéro $3\,450$. Est-il divisible par $2$, par $5$ et par $10$ ?'],[
('Choisir le nombre de lots','Chercher les diviseurs communs de $12$ et $20$.',[('Tester puis comparer',r'$20=5\times4$, mais $12=5\times2+2$ : $5$ ne convient pas. Les diviseurs de $12$ sont $1$, $2$, $3$, $4$, $6$, $12$ ; ceux de $20$ sont $1$, $2$, $4$, $5$, $10$, $20$.')],r'**Pas $5$ lots.** Les possibilités sont **$1$, $2$ ou $4$ lots**.'),
('Composer les lots','Partager chaque couleur par le plus grand diviseur commun trouvé.',[('Calculer et vérifier',r'On choisit $4$ lots : $12\div4=3$ bleus et $20\div4=5$ jaunes. Vérification : $4\times3=12$ et $4\times5=20$.')],r'**$4$ lots de $3$ rubans bleus et $5$ jaunes**.'),
('Retrouver les clignotements communs','Comparer les multiples positifs de $9$ et de $12$.',[('Lister jusqu’à $60$',r'Pour $9$ : $9$, $18$, $27$, $36$, $45$, $54$ ; le suivant est $63$. Pour $12$ : $12$, $24$, $36$, $48$, $60$ ; le suivant est $72$.'),('Garder le même instant',r'Seul $36$ est dans les deux listes. $36=9\times4=12\times3$.')],r'Elles clignotent ensemble **à $36$ secondes seulement** dans l’intervalle demandé.'),
('Tester le billet','Lire le chiffre des unités.',[('Appliquer les trois critères',r'$3\,450$ finit par $0$. $0$ est une unité paire, convient au critère de $5$ et au critère de $10$.')],r'**Oui pour $2$, $5$ et $10$.**')],
[r'Non pour $5$ ; $1$, $2$ ou $4$ lots.',r'$4$ lots de $3$ bleus et $5$ jaunes.',r'$36$ secondes seulement.',r'Oui pour les trois.'],r'Pour les lots, chercher des diviseurs ; pour les instants répétés, chercher des multiples. Le départ à $0$ seconde est exclu ici.')

write('exercices.txt','\n\n===\n\n'.join(EX))
meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
gardes={3864,3865,3866,3871,3873,3874,3879,3881,3882,3884}
write('exercices_retires.txt','\n'.join(f"{e['id']} # {e['titre']} — variante remplacée par les dix situations distinctes couvrant le programme." for e in meta['exercices'] if e['id'] not in gardes))
print('Cours, fiche, 10 exercices et retraits rédigés.')
