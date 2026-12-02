# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 318 (CM1, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le chapitre avait déjà 10 exercices : aucun retrait.
# verif_318_origine : au moins 100 formules (fractions comprises) extraites et recalculées, une méthode et un
# résultat par question, « À retenir » par exercice, correspondance des images.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

ETAPES = {}

ETAPES[4377] = r"""
## Question 1 : Le petit pas

::: methode
Compter les intervalles entre $0$ et $1$, pas les traits.
:::

::: etape
$4$ intervalles égaux entre $0$ et $1$.
:::

::: resultat
Quatre intervalles ; un pas vaut $\frac{1}{4}$.
:::

::: attention Erreur fréquente
Compter les $5$ traits et dire « un cinquième ».
:::

## Question 2 : Lire A et B

::: methode
Compter les pas depuis $0$.
:::

::: etape
A : $3$ pas, soit $\frac{3}{4}$. B : $9$ pas, soit $\frac{9}{4}$.
:::

[IMAGE_2]

::: resultat
A : $\frac{3}{4}$ ; B : $\frac{9}{4}$.
:::

::: attention Erreur fréquente
Recommencer à compter à chaque entier et écrire $\frac{1}{4}$ pour B.
:::

## Question 3 : Deux autres écritures

::: methode
Partir de l'entier avant, puis de l'entier après.
:::

::: etape
Un pas après $2$, trois pas avant $3$.
:::

[IMAGE:tr4377_q3_corrige]

::: resultat
$\frac{9}{4}=2+\frac{1}{4}=3-\frac{3}{4}$ ; B est le plus à droite.
:::

::: attention Erreur fréquente
Écrire $3-\frac{1}{4}$ : c'est un seul pas avant $3$.
:::

## Question 4 : Placer G et H

::: methode
Décomposer, puis avancer depuis l'entier.
:::

::: etape
$\frac{5}{4}=1+\frac{1}{4}$ ; $\frac{11}{4}=2+\frac{3}{4}$.
:::

[IMAGE_3]

::: resultat
G est **un pas après 1** ; H est **trois pas après 2**.
:::

::: attention Erreur fréquente
Placer G cinq pas après $1$.
:::

::: retenir À retenir
Sur une demi-droite, on compte les petits pas depuis l'entier le plus proche.
:::
"""

ETAPES[4378] = r"""
## Question 1 : Placer C et D

::: methode
Un pas vaut $\frac{1}{3}$ ; compter depuis $0$.
:::

::: etape
C : $2$ pas. D : $8$ pas, soit deux pas après $2$.
:::

::: resultat
C à $\frac{2}{3}$ ; D à $\frac{8}{3}$.
:::

::: attention Erreur fréquente
Prendre les graduations pour des quarts.
:::

## Question 2 : Deux écritures de D

::: methode
Partir de $2$, puis revenir depuis $3$.
:::

::: etape
Deux pas après $2$, un pas avant $3$.
:::

[IMAGE:tr4378_q2_corrige]

::: resultat
$\frac{8}{3}=2+\frac{2}{3}=3-\frac{1}{3}$.
:::

::: attention Erreur fréquente
Écrire $3-\frac{2}{3}$.
:::

## Question 3 : Placer E et F

::: methode
Compter les dixièmes depuis l'entier écrit sur la portion.
:::

::: etape
E : sept pas après $5$. F : $37=3\times10+7$, sept pas après $3$.
:::

[IMAGE_2]

::: resultat
$5+\frac{7}{10}=\frac{57}{10}$ ; $\frac{37}{10}=3+\frac{7}{10}$.
:::

::: attention Erreur fréquente
Compter depuis $0$ sur une portion qui commence à $5$.
:::

## Question 4 : Placer K

::: methode
Trois pas après $4$, puis une seule fraction.
:::

::: etape
$4\times10+3=43$ dixièmes.
:::

[IMAGE_3]

::: resultat
K est trois pas après $4$ : **$\frac{43}{10}$**.
:::

::: attention Erreur fréquente
Écrire $\frac{7}{10}$ en ajoutant $4$ et $3$.
:::

::: retenir À retenir
Une portion de demi-droite se lit depuis l'entier écrit, pas depuis $0$.
:::
"""

ETAPES[4390] = r"""
## Question 1 : Trois quarts en huitièmes

::: methode
Un quart fait deux huitièmes.
:::

::: etape
$3\times2=6$ huitièmes.
:::

[IMAGE_2]

::: resultat
$\frac{3}{4}=\frac{6}{8}$.
:::

::: attention Erreur fréquente
Colorier $3$ huitièmes : deux fois trop peu.
:::

## Question 2 : Sept moitiés

::: methode
Une moitié fait $4$ huitièmes.
:::

::: etape
$7\times4=28$.
:::

[IMAGE:tr4390_q2_corrige]

::: resultat
$\frac{28}{8}=\frac{7}{2}$ : le nombre manquant est $28$.
:::

::: attention Erreur fréquente
Répondre $14$ en multipliant par $2$.
:::

## Question 3 : Égales à trois demis

::: methode
Une moitié fait $2$ quarts, $3$ sixièmes, $5$ dixièmes.
:::

::: etape
$\frac{3}{2}=\frac{6}{4}=\frac{9}{6}=\frac{15}{10}$. Mais $\frac{2}{3}<1$ et $\frac{5}{4}<\frac{6}{4}$.
:::

::: resultat
$\frac{9}{6}$, $\frac{15}{10}$ et $\frac{6}{4}$.
:::

::: attention Erreur fréquente
Garder $\frac{2}{3}$ parce qu'il contient les chiffres $2$ et $3$.
:::

## Question 4 : Deux tiers en sixièmes

::: methode
Un tiers fait deux sixièmes.
:::

::: etape
$2\times2=4$.
:::

[IMAGE_3]

::: resultat
Il faut **$4$ sixièmes** : $\frac{2}{3}=\frac{4}{6}$.
:::

::: attention Erreur fréquente
Colorier $2$ sixièmes.
:::

::: retenir À retenir
Couper chaque part en deux double le numérateur et le dénominateur : la quantité ne change pas.
:::
"""

ETAPES[4386] = r"""
## Question 1 : Même numérateur

::: methode
Mêmes nombres de parts : comparer la taille des parts.
:::

::: etape
Un douzième est plus petit qu'un huitième.
:::

[IMAGE_2]

::: resultat
$\frac{5}{12}<\frac{5}{8}$.
:::

::: attention Erreur fréquente
Croire que $12>8$ rend $\frac{5}{12}$ plus grand.
:::

## Question 2 : En douzièmes

::: methode
Écrire $\frac{7}{4}$ en douzièmes : un quart fait $3$ douzièmes.
:::

::: etape
$7\times3=21$ : $\frac{7}{4}=\frac{21}{12}$, et $21>19$.
:::

[IMAGE:tr4386_q2_corrige]

::: resultat
$\frac{7}{4}=\frac{21}{12}>\frac{19}{12}$.
:::

::: attention Erreur fréquente
Comparer $7$ et $19$ sans changer de partage.
:::

## Question 3 : Ranger des cinquièmes

::: methode
Mêmes parts : ranger les numérateurs ; $1$ vaut $\frac{5}{5}$.
:::

::: etape
$1<4<5<7$.
:::

[IMAGE:tr4386_q3_corrige]

::: resultat
$\frac{1}{5}<\frac{4}{5}<1<\frac{7}{5}$.
:::

::: attention Erreur fréquente
Placer $1$ avant $\frac{4}{5}$.
:::

## Question 4 : Trois parts prises

::: methode
Même numérateur : la part la plus grande gagne.
:::

::: etape
Un cinquième est plus grand qu'un dixième : $\frac{3}{5}=\frac{6}{10}$.
:::

[IMAGE_3]

::: resultat
$\frac{3}{5}>\frac{3}{10}$.
:::

::: attention Erreur fréquente
Choisir $\frac{3}{10}$ parce que $10>5$.
:::

::: retenir À retenir
Même dénominateur : comparer les numérateurs. Même numérateur : la part la plus grande l'emporte.
:::
"""

ETAPES[4382] = r"""
## Question 1 : Des huitièmes

::: methode
Mêmes parts : ajouter les numérateurs.
:::

::: etape
$3+2=5$ huitièmes.
:::

[IMAGE_2]

::: resultat
$\frac{3}{8}+\frac{2}{8}=\frac{5}{8}$ : les parts restent des huitièmes.
:::

::: attention Erreur fréquente
Écrire $\frac{5}{16}$ en ajoutant les dénominateurs.
:::

## Question 2 : Trois sommes

::: methode
Ajouter les numérateurs, puis simplifier si possible.
:::

::: etape
$\frac{2}{5}+\frac{3}{5}=\frac{5}{5}$ ; $\frac{1}{4}+\frac{1}{4}=\frac{2}{4}$ ; $\frac{1}{2}+\frac{1}{2}=\frac{2}{2}$.
:::

[IMAGE:tr4382_q2_corrige]

::: resultat
$1$ ; $\frac{1}{2}$ ; $1$.
:::

::: attention Erreur fréquente
Écrire $\frac{2}{8}$ pour deux quarts.
:::

## Question 3 : Moitiés et quarts

::: methode
Écrire les moitiés en quarts, puis ajouter.
:::

::: etape
$\frac{3}{2}=\frac{6}{4}$ ; $\frac{6}{4}+\frac{7}{4}=\frac{13}{4}$ ; $13=4\times3+1$.
:::

[IMAGE:tr4382_q3_corrige]

::: resultat
$\frac{3}{2}+\frac{7}{4}=\frac{13}{4}=3+\frac{1}{4}$.
:::

::: attention Erreur fréquente
Ajouter $3+7$ sans changer les moitiés en quarts.
:::

## Question 4 : Une moitié et un quart

::: methode
Une moitié fait deux quarts.
:::

::: etape
$\frac{1}{2}+\frac{1}{4}=\frac{2}{4}+\frac{1}{4}$.
:::

[IMAGE_3]

::: resultat
$\frac{1}{2}+\frac{1}{4}=\frac{3}{4}$.
:::

::: attention Erreur fréquente
Répondre $\frac{2}{6}$.
:::

::: retenir À retenir
On additionne des parts de même taille : changer de partage d'abord si besoin.
:::
"""

ETAPES[4383] = r"""
## Question 1 : Retirer et compléter

::: methode
Mêmes parts : retirer les numérateurs ; $1$ vaut $\frac{9}{9}$.
:::

::: etape
$\frac{7}{10}-\frac{4}{10}=\frac{3}{10}$ ; $1-\frac{2}{9}=\frac{7}{9}$ ; $\frac{5}{9}+\frac{4}{9}=1$.
:::

[IMAGE:tr4383_q1_corrige]

::: resultat
$\frac{3}{10}$ ; $\frac{7}{9}$ ; il faut ajouter $\frac{4}{9}$.
:::

::: attention Erreur fréquente
Retirer $2$ de $9$ au dénominateur au lieu de compter les neuvièmes.
:::

## Question 2 : Sixièmes et douzièmes

::: methode
Un sixième fait deux douzièmes.
:::

::: etape
$\frac{5}{6}=\frac{10}{12}$ ; $\frac{10}{12}-\frac{1}{12}=\frac{9}{12}$.
:::

[IMAGE_2]

::: resultat
$\frac{5}{6}-\frac{1}{12}=\frac{9}{12}$.
:::

::: attention Erreur fréquente
Retirer $1$ à $5$ sans changer de partage.
:::

## Question 3 : En vingtièmes

::: methode
Un quart fait $5$ vingtièmes.
:::

::: etape
$\frac{11}{4}=\frac{55}{20}$ ; $\frac{55}{20}-\frac{7}{20}=\frac{48}{20}$ ; $48=20\times2+8$.
:::

::: resultat
$\frac{48}{20}=2+\frac{8}{20}$.
:::

::: attention Erreur fréquente
Multiplier seulement le dénominateur par $5$.
:::

## Question 4 : Un moins trois huitièmes

::: methode
$1$ vaut $\frac{8}{8}$.
:::

::: etape
$\frac{8}{8}-\frac{3}{8}=\frac{5}{8}$.
:::

[IMAGE_3]

::: resultat
$1-\frac{3}{8}=\frac{5}{8}$.
:::

::: attention Erreur fréquente
Écrire $\frac{2}{8}$ en faisant $3-1$.
:::

::: retenir À retenir
Pour retirer, on prend les mêmes parts ; l'unité s'écrit avec le même dénominateur.
:::
"""

ETAPES[4381] = r"""
## Question 1 : Un tiers des œufs

::: methode
Trois groupes égaux.
:::

::: etape
$12\div3=4$, car $3\times4=12$.
:::

[IMAGE_2]

::: resultat
On utilise $4$ œufs.
:::

::: attention Erreur fréquente
Répondre $3$ œufs.
:::

## Question 2 : Un dixième de la farine

::: methode
Dix portions égales.
:::

::: etape
$500\div10=50$ ; contrôle $10\times50=500$.
:::

[IMAGE:tr4381_q2_corrige]

::: resultat
On utilise $50$ g de farine.
:::

::: attention Erreur fréquente
Retirer $10$ g au lieu de diviser par $10$.
:::

## Question 3 : Un quart de la corde

::: methode
La moitié, puis encore la moitié.
:::

::: etape
$10\div2=5$ m ; la moitié de $5$ m : $2$ m $50$ cm. Quatre longueurs : $10$ m.
:::

[IMAGE:tr4381_q3_corrige]

::: resultat
Un quart mesure $2$ m $50$ cm.
:::

::: attention Erreur fréquente
S'arrêter à $5$ m, qui est une moitié.
:::

## Question 4 : Un cinquième des bonbons

::: methode
Cinq groupes égaux.
:::

::: etape
$20\div5=4$.
:::

[IMAGE_3]

::: resultat
On prend **$4$ bonbons**.
:::

::: attention Erreur fréquente
Répondre $5$ bonbons.
:::

::: retenir À retenir
Un tiers, un dixième, un quart d'une quantité : diviser par $3$, par $10$, par $4$.
:::
"""

ETAPES[4387] = r"""
## Question 1 : Mesurer AB

::: methode
Compter les petits pas d'un quart.
:::

::: etape
AB contient $11$ petits pas.
:::

::: resultat
AB mesure $\frac{11}{4}$ d'unité.
:::

::: attention Erreur fréquente
Mesurer en centimètres sur l'écran.
:::

## Question 2 : Ce qui manque

::: methode
Décomposer, puis compléter jusqu'à $3$.
:::

::: etape
$11=4\times2+3$ ; $3-\frac{11}{4}=\frac{12}{4}-\frac{11}{4}=\frac{1}{4}$.
:::

[IMAGE_2]

::: resultat
$2+\frac{3}{4}$ ; il manque $\frac{1}{4}$ d'unité.
:::

::: attention Erreur fréquente
Écrire $3-\frac{3}{4}$.
:::

## Question 3 : Une demi-unité de plus

::: methode
Une demi-unité fait $2$ quarts.
:::

::: etape
$\frac{11}{4}+\frac{2}{4}=\frac{13}{4}$ ; $\frac{13}{4}>3$.
:::

[IMAGE:tr4387_q3_corrige]

::: resultat
$\frac{13}{4}=3+\frac{1}{4}$, plus que trois unités.
:::

::: attention Erreur fréquente
Ajouter $\frac{1}{2}$ comme un seul quart.
:::

## Question 4 : Sept petits pas

::: methode
Compter, puis comparer à $2$ unités, soit $\frac{8}{4}$.
:::

::: etape
$\frac{7}{4}=1+\frac{3}{4}$ et $\frac{7}{4}<2$.
:::

[IMAGE_3]

::: resultat
Le segment mesure **$\frac{7}{4}$** d'unité, **moins de 2 unités**.
:::

::: attention Erreur fréquente
Croire que $7>2$ suffit pour conclure.
:::

::: retenir À retenir
Une longueur se mesure en reportant la même petite part, sans trou.
:::
"""

ETAPES[4389] = r"""
## Question 1 : Le premier service

::: methode
Deux tartes font $12$ sixièmes.
:::

::: etape
$\frac{12}{6}-\frac{7}{6}=\frac{5}{6}$.
:::

::: resultat
Au départ $\frac{12}{6}$ ; il reste $\frac{5}{6}$ de tarte.
:::

::: attention Erreur fréquente
Partir de $\frac{6}{6}$, une seule tarte.
:::

## Question 2 : Le tiers servi ensuite

::: methode
Un tiers fait deux sixièmes.
:::

::: etape
$\frac{1}{3}=\frac{2}{6}$ ; $\frac{5}{6}-\frac{2}{6}=\frac{3}{6}$.
:::

[IMAGE_2]

::: resultat
Il reste $\frac{3}{6}=\frac{1}{2}$ tarte.
:::

::: attention Erreur fréquente
Retirer $1$ sixième pour un tiers.
:::

## Question 3 : Vérifier

::: methode
Servi plus reste : on doit retrouver deux tartes.
:::

::: etape
$\frac{7}{6}+\frac{2}{6}=\frac{9}{6}$ ; $\frac{9}{6}+\frac{3}{6}=\frac{12}{6}=2$. La moitié vaut $\frac{6}{6}$ ; $\frac{9}{6}>\frac{6}{6}$.
:::

[IMAGE:tr4389_q3_corrige]

::: resultat
Tout est retrouvé ; plus de la moitié a été servie.
:::

::: attention Erreur fréquente
Prendre la moitié d'une seule tarte.
:::

## Question 4 : Une troisième tarte

::: methode
Retirer $4$ sixièmes de $6$ sixièmes.
:::

::: etape
$\frac{6}{6}-\frac{4}{6}=\frac{2}{6}$.
:::

[IMAGE_3]

::: resultat
Il reste **$\frac{2}{6}=\frac{1}{3}$** de tarte.
:::

::: attention Erreur fréquente
Répondre $\frac{4}{6}$, ce qui est servi.
:::

::: retenir À retenir
Toutes les fractions se rapportent à la même tarte entière ; on calcule avec les mêmes parts.
:::
"""

ETAPES[4391] = r"""
## Question 1 : Nadia et Sam

::: methode
Moitié : diviser par $2$ ; quart : diviser par $4$.
:::

::: etape
$24\div2=12$ ; $24\div4=6$ ; $\frac{1}{2}+\frac{1}{4}=\frac{3}{4}$.
:::

::: resultat
Nadia $12$ m, Sam $6$ m ; ensemble $\frac{3}{4}$ du ruban.
:::

::: attention Erreur fréquente
Prendre le quart de ce qui reste après Nadia.
:::

## Question 2 : Chloé

::: methode
Retirer les deux morceaux du ruban.
:::

::: etape
$24-12-6=6$ ; $\frac{6}{24}=\frac{1}{4}$ ; $12+6+6=24$.
:::

[IMAGE_2]

::: resultat
Chloé reçoit $6$ m, soit $\frac{1}{4}$ du ruban.
:::

::: attention Erreur fréquente
Oublier de vérifier le total.
:::

## Question 3 : Après le don

::: methode
Un quart du ruban initial : $6$ m passent de Nadia à Chloé.
:::

::: etape
Nadia $12-6=6$ ; Chloé $6+6=12$ ; Sam $6$. Total : $6+6+12=24$.
:::

[IMAGE:tr4391_q3_corrige]

::: resultat
Nadia $6$ m et $\frac{1}{4}$ ; Sam $6$ m et $\frac{1}{4}$ ; Chloé $12$ m et $\frac{1}{2}$.
:::

::: attention Erreur fréquente
Prendre le quart de la part de Nadia.
:::

## Question 4 : Un ruban de 20 m

::: methode
Moitié, quart, puis le reste.
:::

::: etape
$20\div2=10$ ; $20\div4=5$ ; $20-10-5=5$.
:::

[IMAGE_3]

::: resultat
Moitié : **$10$ m** ; quart : **$5$ m** ; il reste **$5$ m**.
:::

::: attention Erreur fréquente
Penser qu'il ne reste rien après une moitié et un quart.
:::

::: retenir À retenir
On dit toujours de quel tout on prend la fraction ; le total se conserve.
:::
"""

ALT = {
    "cours_tr_dixiemes": "Portion de demi-droite de 2 à 3 en dixièmes : P sept pas après 2, vingt-sept dixièmes.",
    "cours_tr_ordre": "Demi-droite de 0 à 2 en tiers : un tiers, deux tiers, puis 1, puis quatre tiers.",
    "cours_tr_soustraire": "Bande en sixièmes : cinq coloriés dont deux barrés, trois sixièmes restent en vert.",
    "tr4377_q3_corrige": "Zoom entre 2 et 3 en quarts : B un pas après 2 et trois pas avant 3.",
    "tr4378_q2_corrige": "Zoom entre 2 et 3 en tiers : D deux pas après 2 et un pas avant 3.",
    "tr4390_q2_corrige": "Une moitié et quatre huitièmes couvrent la même longueur ; sept moitiés font vingt-huit huitièmes.",
    "tr4386_q2_corrige": "Deux bandes de deux unités en douzièmes : vingt et un douzièmes contre dix-neuf.",
    "tr4386_q3_corrige": "Demi-droite de 0 à 2 en cinquièmes : un cinquième, quatre cinquièmes, 1, sept cinquièmes.",
    "tr4382_q2_corrige": "Trois bandes : deux plus trois cinquièmes, un plus un quart, une plus une moitié.",
    "tr4382_q3_corrige": "Quatre bandes en quarts : six quarts bleus et sept quarts verts, treize quarts.",
    "tr4383_q1_corrige": "Bande en neuvièmes : cinq bleus et quatre verts complètent l'unité.",
    "tr4381_q2_corrige": "Bande de dix portions de 50 g, une portion en vert : 500 g en tout.",
    "tr4381_q3_corrige": "Corde de 10 m, deux moitiés de 5 m, quatre quarts de 2 m 50.",
    "tr4387_q3_corrige": "Demi-droite en quarts : onze quarts, puis treize quarts après 3.",
    "tr4389_q3_corrige": "Deux tartes en sixièmes : neuf parts servies en bleu, trois restantes en vert.",
    "tr4391_q3_corrige": "Ruban de 24 m après le don : Nadia 6 m, Sam 6 m, Chloé 12 m.",
}
