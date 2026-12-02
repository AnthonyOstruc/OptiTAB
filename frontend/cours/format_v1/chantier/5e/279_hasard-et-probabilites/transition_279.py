# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 279 (01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 5e avait déjà 10 exercices : aucun retrait.
# Corrigés réécrits courts (ETAPES) : exactement une méthode et un résultat par question (verif_279_origine) ;
# écritures exigées gardées mot pour mot (blocs aligned) ; interdits : « contraire », « premier », « brevet ».
SAUVEGARDE = "avant_transition_20261130"

ETAPES = {}

ETAPES[3084] = r"""
## Question 1 : Reconnaître une expérience aléatoire

::: methode
Aléatoire : on connaît les résultats possibles, sans pouvoir prévoir lequel sortira.
:::

::: etape
Pièce, carte, roue : le hasard décide. $25 \times 4$ et le jour après lundi sont connus d'avance.
:::

::: resultat
a), c) et e) sont aléatoires ; b) et d) ne le sont pas.
:::

::: attention Erreur fréquente
Croire qu'une calculatrice donne un résultat au hasard.
:::

## Question 2 : Les issues du lancer de dé

::: methode
Une issue est un résultat possible.
:::

::: etape
Le dé peut montrer $1$, $2$, $3$, $4$, $5$ ou $6$.
:::

::: resultat
$6$ issues : $1$, $2$, $3$, $4$, $5$ et $6$.
:::

::: attention Erreur fréquente
Oublier une face.
:::

## Question 3 : Issues favorables à $A$, $B$ et $C$

::: methode
On garde les faces qui vérifient la phrase.
:::

::: etape
Pairs : $2$, $4$, $6$ ; multiples de $3$ : $3$, $6$ ; strictement inférieurs à $3$ : $1$, $2$.
:::

[IMAGE_2]

::: resultat
$A$ : $2$, $4$, $6$ ; $B$ : $3$, $6$ ; $C$ : $1$, $2$.
:::

::: attention Erreur fréquente
Mettre $3$ dans $C$ : « strictement » l'exclut.
:::

## Question 4 : Événement certain, événement impossible

::: methode
Certain : toutes les issues sont favorables ; impossible : aucune.
:::

::: etape
Les $6$ faces sont inférieures ou égales à $6$ ; aucune ne porte $7$.
:::

[IMAGE:tr3084_q4]

::: resultat
$D$ est certain ; $E$ est impossible.
:::

::: attention Erreur fréquente
Confondre « impossible » et « peu probable ».
:::

## Question 5 : Quels événements sont réalisés ?

::: methode
Un événement est réalisé si l'issue obtenue est l'une de ses issues favorables.
:::

::: etape
$6$ est pair, multiple de $3$, inférieur ou égal à $6$ ; il n'est pas inférieur à $3$ et n'est pas $7$.
:::

::: resultat
$A$, $B$ et $D$.
:::

::: attention Erreur fréquente
Croire qu'un résultat ne réalise qu'un seul événement.
:::

## Question 6 : Comparer les chances de $A$ et de $C$

::: methode
On compte les issues favorables de chaque événement.
:::

::: etape
$A$ : $3$ issues ; $C$ : $2$ issues.
:::

[IMAGE:tr3084_q6]

::: resultat
$A$ : $3$ issues favorables contre $2$ pour $C$.
:::

::: attention Erreur fréquente
Comparer les plus grands nombres des listes au lieu de les compter.
:::

::: retenir
Une issue est un résultat possible ; un événement regroupe ses issues favorables.
:::
"""

ETAPES[3087] = r"""
## Question 1 : Événements impossibles et certains

::: methode
Impossible : aucune issue favorable ; certain : toutes les issues.
:::

::: etape
Le dé n'a pas de face $0$ ; l'urne ne contient que du rouge et du bleu.
:::

::: resultat
$D$ est impossible ; $E$ est certain.
:::

::: attention Erreur fréquente
Classer $F$ ou $G$ parmi les certains ou les impossibles.
:::

## Question 2 : Probabilités de $A$, $B$ et $C$

::: methode
Issues équiprobables : favorables $\div$ possibles.
:::

::: etape
Pièce : $1$ sur $2$ ; dé : $1$ sur $6$ ; urne : $3$ rouges sur $4$ boules.
:::

[IMAGE:tr3087_q2]

::: resultat
$P(A) = \dfrac{1}{2}$ ; $P(B) = \dfrac{1}{6}$ ; $P(C) = \dfrac{3}{4}$.
:::

::: attention Erreur fréquente
Compter $2$ couleurs dans l'urne au lieu de $4$ boules.
:::

## Question 3 : Écritures décimales et pourcentages

::: methode
Dénominateur $100$, puis décimal et pourcentage.
:::

::: etape
$$
\begin{aligned}
P(A) = \frac{1}{2} &= \frac{50}{100} = 0{,}5 = 50\ \% \\
P(C) = \frac{3}{4} &= \frac{75}{100} = 0{,}75 = 75\ \%
\end{aligned}
$$
Et $1 \div 6 = 0{,}166\ldots$, donc $P(B) \approx 0{,}17$.
:::

::: resultat
$P(A) = 0{,}5 = 50\ \%$ ; $P(C) = 0{,}75 = 75\ \%$ ; $P(B) \approx 0{,}17$, soit environ $17\ \%$.
:::

::: attention Erreur fréquente
Lire $\dfrac{1}{6}$ comme $0{,}6$ : il faut diviser $1$ par $6$.
:::

## Question 4 : Une chance sur quatre

::: methode
« Une chance sur quatre » : probabilité $\dfrac{1}{4}$.
:::

::: etape
Une seule boule bleue sur $4$ boules.
:::

::: resultat
« Tirer la boule bleue » : probabilité $\dfrac{1}{4}$.
:::

::: attention Erreur fréquente
Répondre « tirer une rouge » : c'est trois chances sur quatre.
:::

## Question 5 : Placer $A$, $B$, $C$, $D$ et $E$

::: methode
On place chaque probabilité, écrite en décimal, sur l'échelle.
:::

::: etape
$D$ : $0$ ; $B$ : $0{,}17$ ; $A$ : $0{,}5$ ; $C$ : $0{,}75$ ; $E$ : $1$.
:::

[IMAGE_3]

::: resultat
$D$ en $0$, $B$ vers $0{,}17$, $A$ en $0{,}5$, $C$ en $0{,}75$, $E$ en $1$.
:::

::: attention Erreur fréquente
Placer $B$ vers $0{,}6$.
:::

## Question 6 : Les événements $F$ et $G$

::: methode
Très peu probable n'est pas impossible ; très probable n'est pas certain.
:::

::: etape
Au loto, presque toutes les grilles perdent ; dix « $1$ » de suite peut arriver, très rarement.
:::

[IMAGE:tr3087_q6]

::: resultat
$F$ tout près de $1$, $G$ tout près de $0$ ; ni certains, ni impossibles.
:::

::: attention Erreur fréquente
Placer $G$ exactement en $0$.
:::

::: retenir
Sur l'échelle : $0$ pour l'impossible, $1$ pour le certain, les autres entre les deux.
:::
"""

ETAPES[3083] = r"""
## Question 1 : Justifier l'équiprobabilité

::: methode
Équiprobabilité : rien ne favorise une boule plutôt qu'une autre.
:::

::: etape
Mêmes boules au toucher, bien mélangées, tirées sans regarder.
:::

::: resultat
Boules indiscernables au toucher, mélangées, tirage sans regarder.
:::

::: attention Erreur fréquente
Croire que la couleur la plus nombreuse « attire » la main.
:::

## Question 2 : L'erreur de Tom

::: methode
On compte les boules, pas les couleurs.
:::

::: etape
$6$ boules rouges sur $10$ : les couleurs n'ont pas la même chance.
:::

[IMAGE:tr3083_q2]

::: resultat
Il faut compter les boules, pas les couleurs : il y a $6$ rouges sur $10$ boules.
:::

::: attention Erreur fréquente
Mettre le nombre de couleurs au dénominateur.
:::

## Question 3 : Les trois probabilités

::: methode
Boules favorables $\div 10$, puis simplifier, décimal, pourcentage.
:::

::: etape
$$
\begin{aligned}
P(\text{rouge}) &= \frac{6}{10} = \frac{3}{5} \\
&= 0{,}6 = 60\ \%
\end{aligned}
$$
Bleue : $\dfrac{3}{10} = 0{,}3 = 30\ \%$ ; jaune : $\dfrac{1}{10} = 0{,}1 = 10\ \%$.
:::

[IMAGE_2]

::: resultat
Rouge : $\dfrac{3}{5} = 0{,}6 = 60\ \%$ ; bleue : $\dfrac{3}{10} = 0{,}3 = 30\ \%$ ; jaune : $\dfrac{1}{10} = 0{,}1 = 10\ \%$.
:::

::: attention Erreur fréquente
Oublier de simplifier $\dfrac{6}{10}$.
:::

## Question 4 : Boule verte, boule qui n'est pas jaune

::: methode
Aucune boule verte : impossible ; « pas jaune » : les rouges et les bleues.
:::

::: etape
$6 + 3 = 9$ boules ne sont pas jaunes : $\frac{9}{10} = 0{,}9 = 90\ \%$.
:::

[IMAGE:tr3083_q4]

::: resultat
Verte : $0$ ; pas jaune : $\dfrac{9}{10} = 90\ \%$.
:::

::: attention Erreur fréquente
Donner $\dfrac{1}{10}$, la probabilité de la jaune.
:::

## Question 5 : Ranger les couleurs

::: methode
On compare $10\ \%$, $30\ \%$ et $60\ \%$, puis on compare à $50\ \%$.
:::

::: etape
$10 < 30 < 50 < 60$.
:::

::: resultat
Jaune, bleue, rouge ; le rouge ($60\ \%$).
:::

::: attention Erreur fréquente
Ranger d'après le nombre de couleurs au lieu des probabilités.
:::

::: retenir
On compte les objets équiprobables, jamais les couleurs.
:::
"""

ETAPES[3096] = r"""
## Question 1 : Les issues

::: methode
Une issue par carte ; cartes identiques au dos et mélangées.
:::

::: etape
$12$ cartes, donc $12$ issues équiprobables.
:::

::: resultat
$12$ issues équiprobables (cartes identiques et mélangées) ; $P(\text{carte } 7) = \dfrac{1}{12}$.
:::

::: attention Erreur fréquente
Oublier de justifier l'équiprobabilité.
:::

## Question 2 : Les quatre événements

::: methode
Lister les cartes favorables, diviser par $12$, simplifier.
:::

::: etape
$A$ : $2, 4, 6, 8, 10, 12$ ; $B$ : $3, 6, 9, 12$ ; $C$ : $1, 2, 3, 4, 6, 12$ ; $D$ : $10, 11, 12$, donc $P(D) = \frac{3}{12} = \frac{1}{4}$.
:::

[IMAGE:tr3096_q2]

::: resultat
$P(A) = \dfrac{6}{12} = \dfrac{1}{2}$ ; $P(B) = \dfrac{4}{12} = \dfrac{1}{3}$ ; $P(C) = \dfrac{6}{12} = \dfrac{1}{2}$ ; $P(D) = \dfrac{3}{12} = \dfrac{1}{4}$.
:::

::: attention Erreur fréquente
Oublier $1$ et $12$ parmi les diviseurs de $12$.
:::

## Question 3 : Une chance sur…

::: methode
On lit les fractions simplifiées.
:::

::: etape
$\dfrac{1}{4}$ : $D$ ; $\dfrac{1}{3}$ : $B$ ; $\dfrac{1}{2}$ : $A$ et $C$.
:::

::: resultat
$D$ : une chance sur quatre ; $B$ : une chance sur trois ; $A$ et $C$ : une chance sur deux.
:::

::: attention Erreur fréquente
Croire que $\dfrac{1}{3}$ est plus petit que $\dfrac{1}{4}$ parce que $3$ est plus petit que $4$.
:::

## Question 4 : Ranger les événements

::: methode
Même dénominateur $12$ : on compare les cartes favorables.
:::

::: etape
$3 < 4 < 6$.
:::

::: resultat
$D$, $B$, puis $A$ et $C$.
:::

::: attention Erreur fréquente
Ranger d'après l'ordre des lettres.
:::

## Question 5 : Même probabilité, même événement ?

::: methode
Deux événements sont les mêmes s'ils ont les mêmes issues favorables.
:::

::: etape
$A$ : $2, 4, 6, 8, 10, 12$ ; $C$ : $1, 2, 3, 4, 6, 12$ : les listes diffèrent.
:::

[IMAGE_2]

::: resultat
Non : mêmes probabilités, mais issues différentes.
:::

::: attention Erreur fréquente
Croire que deux événements de même probabilité sont identiques.
:::

## Question 6 : Après le retrait de la carte $12$

::: methode
Il reste $11$ cartes ; on compte les paires.
:::

::: etape
Paires : $2, 4, 6, 8, 10$, soit $5$ cartes : $P(\text{pair}) = \frac{5}{11}$.
:::

[IMAGE:tr3096_q6]

::: resultat
$\dfrac{5}{11}$, un peu moins qu'une chance sur deux.
:::

::: attention Erreur fréquente
Garder $12$ au dénominateur.
:::

::: retenir
Même probabilité ne veut pas dire même événement.
:::
"""

ETAPES[3103] = r"""
## Question 1 : Roue 1, les probabilités des couleurs

::: methode
Secteurs de même angle : équiprobables ; on compte par couleur.
:::

::: etape
$360 \div 8 = 45$ : $8$ secteurs de $45°$ ; rouges $3$, bleus $2$, jaunes $2$, blanc $1$.
:::

[IMAGE_2]

::: resultat
$8$ secteurs de $45°$, équiprobables ; rouge $\dfrac{3}{8}$, bleu $\dfrac{1}{4}$, jaune $\dfrac{1}{4}$, blanc $\dfrac{1}{8}$.
:::

::: attention Erreur fréquente
Ne pas simplifier $\dfrac{2}{8}$.
:::

## Question 2 : Roue 1, le rouge et les autres couleurs

::: methode
$3 \div 8$ pour le décimal ; les autres couleurs : $8 - 3 = 5$ secteurs.
:::

::: etape
$$
\begin{aligned}
P(\text{autre que rouge}) &= \frac{5}{8} \\
&= 0{,}625 = 62{,}5\ \%
\end{aligned}
$$
:::

::: resultat
$P(\text{rouge}) = 0{,}375 = 37{,}5\ \%$ ; autre que rouge : $\dfrac{5}{8}$.
:::

::: attention Erreur fréquente
Oublier le secteur blanc.
:::

## Question 3 : L'erreur de Léo

::: methode
Secteurs d'angles différents : on partage en secteurs égaux.
:::

::: etape
$180° = 2 \times 90°$ : en quarts, rouge $2$, bleu $1$, jaune $1$.
:::

[IMAGE_3]

::: resultat
Les secteurs ne sont pas égaux : en quarts, le rouge en occupe $2$, le bleu $1$, le jaune $1$.
:::

::: attention Erreur fréquente
Compter les couleurs comme des issues.
:::

## Question 4 : Roue 2, les probabilités des couleurs

::: methode
Quatre quarts équiprobables : on compte.
:::

::: etape
Rouge : $\dfrac{2}{4} = \dfrac{1}{2}$ ; bleu et jaune : $\dfrac{1}{4}$.
:::

::: resultat
Rouge $\dfrac{1}{2} = 50\ \%$ ; bleu $\dfrac{1}{4} = 25\ \%$ ; jaune $\dfrac{1}{4} = 25\ \%$.
:::

::: attention Erreur fréquente
Donner $\dfrac{1}{3}$ à chaque couleur.
:::

## Question 5 : Quelle roue pour le rouge ?

::: methode
Même dénominateur : en huitièmes.
:::

::: etape
Roue 2 : $\dfrac{1}{2} = \dfrac{4}{8}$, contre $\dfrac{3}{8}$ pour la roue 1.
:::

[IMAGE:tr3103_q5]

::: resultat
La roue 2 : $\dfrac{4}{8} > \dfrac{3}{8}$.
:::

::: attention Erreur fréquente
Comparer les nombres de secteurs rouges, $3$ contre $1$.
:::

## Question 6 : Quelle roue pour le bleu ?

::: methode
On compare les deux probabilités du bleu.
:::

::: etape
Roue 1 : $\dfrac{2}{8} = \dfrac{1}{4}$ ; roue 2 : $\dfrac{1}{4}$.
:::

[IMAGE:tr3103_q6]

::: resultat
Même chance : $\dfrac{1}{4}$ avec les deux roues.
:::

::: attention Erreur fréquente
Choisir la roue 1 parce qu'elle a deux secteurs bleus.
:::

::: retenir
Une roue aux secteurs inégaux se partage en secteurs égaux avant de compter.
:::
"""

ETAPES[3089] = r"""
## Question 1 : Expérience et issues

::: methode
Résultats connus, mais dus au hasard : expérience aléatoire.
:::

::: etape
La pièce tombe sur pile ou sur face.
:::

::: resultat
Oui ; $2$ issues : pile et face.
:::

::: attention Erreur fréquente
Compter « la tranche » comme une issue.
:::

## Question 2 : Le tableau des effectifs

::: methode
On compte les P et les F, puis on vérifie le total.
:::

::: etape
$8 + 12 = 20$.
:::

[IMAGE:tr3089_q2]

::: resultat
Pile : $8$ ; face : $12$.
:::

::: attention Erreur fréquente
Ne pas vérifier que le total fait $20$.
:::

## Question 3 : Les fréquences

::: methode
Fréquence $=$ effectif $\div$ nombre de lancers.
:::

::: etape
$$
\begin{aligned}
f(\text{pile}) &= \frac{8}{20} = \frac{2}{5} \\
&= \frac{40}{100} = 0{,}4 = 40\ \%
\end{aligned}
$$
Face : $\dfrac{12}{20} = \dfrac{3}{5} = 0{,}6 = 60\ \%$.
:::

::: resultat
Pile : $\dfrac{2}{5} = 0{,}4 = 40\ \%$ ; face : $\dfrac{3}{5} = 0{,}6 = 60\ \%$.
:::

::: attention Erreur fréquente
Diviser par $2$, le nombre d'issues.
:::

## Question 4 : Probabilité et fréquence

::: methode
La probabilité est le modèle ; la fréquence est ce que l'on observe.
:::

::: etape
$P(\text{pile}) = \dfrac{1}{2}$ ; sur $20$ lancers, $40\ \%$ au lieu de $50\ \%$ n'a rien d'étonnant.
:::

::: resultat
$\dfrac{1}{2}$ ; non, $20$ lancers ne suffisent pas pour conclure.
:::

::: attention Erreur fréquente
Attendre exactement $10$ piles sur $20$.
:::

## Question 5 : Les résultats de la classe

::: methode
Fréquence sur les $500$ lancers.
:::

::: etape
$$
\begin{aligned}
f &= \frac{243}{500} = \frac{486}{1\,000} \\
&= 0{,}486 = 48{,}6\ \%
\end{aligned}
$$
:::

[IMAGE_1]

::: resultat
$0{,}486 = 48{,}6\ \%$ : plus proche de $0{,}5$ que $0{,}4$.
:::

::: attention Erreur fréquente
Comparer les effectifs $243$ et $8$ au lieu des fréquences.
:::

## Question 6 : Après deux « face »

::: methode
Chaque lancer ne dépend pas des précédents.
:::

::: etape
La pièce n'a pas de mémoire : pile garde $1$ chance sur $2$.
:::

[IMAGE:tr3089_q6]

::: resultat
Non, toujours $\dfrac{1}{2}$.
:::

::: attention Erreur fréquente
Croire que le hasard « compense » les deux face.
:::

::: retenir
Sur beaucoup d'essais, la fréquence se rapproche de la probabilité.
:::
"""

ETAPES[3101] = r"""
## Question 1 : Les trois probabilités

::: methode
Jetons jaunes $\div$ nombre total de jetons du sac.
:::

::: etape
A : $3$ sur $8$ ; B : $7$ sur $16$ ; C : $5$ sur $10$, soit $\dfrac{1}{2}$.
:::

[IMAGE_2]

::: resultat
$P_A = \dfrac{3}{8}$ ; $P_B = \dfrac{7}{16}$ ; $P_C = \dfrac{1}{2}$.
:::

::: attention Erreur fréquente
Mettre les bleus au dénominateur au lieu du total.
:::

## Question 2 : Comparer en seizièmes

::: methode
Même dénominateur $16$ : on multiplie en haut et en bas.
:::

::: etape
$$
\begin{aligned}
\frac{3}{8} &= \frac{3 \times 2}{8 \times 2} = \frac{6}{16} \\
\frac{1}{2} &= \frac{1 \times 8}{2 \times 8} = \frac{8}{16}
\end{aligned}
$$
:::

[IMAGE:tr3101_q2]

::: resultat
$\dfrac{6}{16}$, $\dfrac{7}{16}$, $\dfrac{8}{16}$ : A, B, C.
:::

::: attention Erreur fréquente
Multiplier seulement le numérateur.
:::

## Question 3 : L'affirmation de Max

::: methode
On compare des probabilités, pas des nombres de jetons.
:::

::: etape
B : $7$ jaunes sur $16$ ; C : $5$ sur $10$, soit $\dfrac{8}{16}$.
:::

::: resultat
Non : le sac C ($\dfrac{8}{16}$) est meilleur que le sac B ($\dfrac{7}{16}$).
:::

::: attention Erreur fréquente
Oublier les jetons bleus.
:::

## Question 4 : Une chance sur deux et pourcentages

::: methode
Une chance sur deux : $\dfrac{1}{2}$ ; pourcentage : division, puis $\times 100$.
:::

::: etape
$3 \div 8 = 0{,}375$ ; $7 \div 16 = 0{,}437\,5$.
:::

::: resultat
Le sac C ; A : $37{,}5\ \%$, B : $43{,}75\ \%$, C : $50\ \%$.
:::

::: attention Erreur fréquente
Arrondir trop tôt $43{,}75\ \%$.
:::

## Question 5 : Modifier le sac A

::: methode
Une chance sur deux : autant de jaunes que de bleus.
:::

::: etape
$5$ bleus : il faut $5$ jaunes, donc $5 - 3 = 2$ ; $\dfrac{5}{10} = \dfrac{1}{2}$.
:::

[IMAGE:tr3101_q5]

::: resultat
$2$ jetons jaunes.
:::

::: attention Erreur fréquente
Oublier que le total change aussi.
:::

## Question 6 : Modifier le sac B

::: methode
Une chance sur deux : autant de bleus que de jaunes.
:::

::: etape
$7$ jaunes : il faut $7$ bleus, donc $9 - 7 = 2$ ; $\dfrac{7}{14} = \dfrac{1}{2}$.
:::

[IMAGE:tr3101_q6]

::: resultat
$2$ jetons bleus.
:::

::: attention Erreur fréquente
Retirer des jaunes au lieu des bleus.
:::

::: retenir
Pour comparer des probabilités, on les écrit avec le même dénominateur.
:::
"""

ETAPES[3094] = r"""
## Question 1 : Le modèle du dé équilibré

::: methode
Dé équilibré : $\dfrac{1}{6}$ ; nombre attendu : $600 \div 6$.
:::

::: etape
$\dfrac{1}{6} \approx 0{,}17$ ; $600 \div 6 = 100$.
:::

::: resultat
$P(6) = \dfrac{1}{6} \approx 0{,}17$ ; environ $100$ fois.
:::

::: attention Erreur fréquente
Croire qu'on obtiendra exactement $100$ six.
:::

## Question 2 : Les fréquences du $6$

::: methode
Fréquence du $6$ : nombre de $6$ divisé par $600$.
:::

::: etape
$\frac{101}{600} \approx 0{,}168 \approx 0{,}17$ ; $\frac{181}{600} \approx 0{,}302 \approx 0{,}30$.
:::

[IMAGE:tr3094_q2]

::: resultat
Malik : $\dfrac{101}{600} \approx 0{,}17$, soit $17\ \%$ ; Nora : $\dfrac{181}{600} \approx 0{,}30$, soit $30\ \%$.
:::

::: attention Erreur fréquente
Diviser par $6$ au lieu de $600$.
:::

## Question 3 : Lire le graphique

::: methode
On regarde où la courbe se stabilise, à la fin.
:::

::: etape
Malik : autour de $0{,}17$ ; Nora : autour de $0{,}3$.
:::

[IMAGE_2]

::: resultat
Vers $0{,}17$ pour Malik, vers $0{,}3$ pour Nora.
:::

::: attention Erreur fréquente
Lire le début de la courbe, qui varie beaucoup.
:::

## Question 4 : Quel dé semble truqué ?

::: methode
Sur $600$ lancers, la fréquence d'un dé équilibré reste proche de $\dfrac{1}{6}$.
:::

::: etape
Nora : $181$ six, presque le double des $100$ attendus.
:::

::: resultat
Le dé de Nora : le $6$ sort beaucoup trop souvent.
:::

::: attention Erreur fréquente
Accuser le dé de Malik pour un écart de quelques lancers.
:::

## Question 5 : Après seulement $12$ lancers

::: methode
Fréquence sur $12$ lancers.
:::

::: etape
$\dfrac{4}{12} = \dfrac{1}{3} \approx 0{,}33$.
:::

::: resultat
$\dfrac{4}{12} = \dfrac{1}{3} \approx 0{,}33$ ; non, $12$ lancers ne suffisent pas.
:::

::: attention Erreur fréquente
Conclure après très peu d'essais.
:::

## Question 6 : La probabilité du $6$ pour le dé de Nora

::: methode
« Favorables $\div$ possibles » exige des issues équiprobables.
:::

::: etape
Le dé de Nora semble truqué : ses faces n'ont pas la même chance.
:::

::: resultat
Non : les faces ne sont pas équiprobables.
:::

::: attention Erreur fréquente
Répondre $\dfrac{1}{6}$ par habitude.
:::

::: retenir
Un dé truqué se repère sur beaucoup de lancers, pas sur quelques-uns.
:::
"""

ETAPES[3092] = r"""
## Question 1 : Le stand A

::: methode
$12$ secteurs égaux : $12$ issues ; on cherche les multiples de $4$.
:::

::: etape
$4$, $8$, $12$ : $\dfrac{3}{12} = \dfrac{1}{4}$.
:::

[IMAGE_2]

::: resultat
$12$ issues ; favorables : $4$, $8$, $12$ ; $P = \dfrac{3}{12} = \dfrac{1}{4}$.
:::

::: attention Erreur fréquente
Oublier $12$, qui est aussi un multiple de $4$.
:::

## Question 2 : Le stand B

::: methode
Boules dorées $\div$ total, puis dénominateur $100$.
:::

::: etape
$$
\begin{aligned}
P &= \frac{3}{20} = \frac{15}{100} \\
&= 0{,}15 = 15\ \%
\end{aligned}
$$
:::

[IMAGE:tr3092_q2]

::: resultat
$\dfrac{3}{20} = 0{,}15 = 15\ \%$.
:::

::: attention Erreur fréquente
Diviser par $17$, le nombre de boules blanches.
:::

## Question 3 : Le stand C

::: methode
Faces $5$ et $6$, sur $6$ faces.
:::

::: etape
$\dfrac{2}{6} = \dfrac{1}{3}$.
:::

[IMAGE:tr3092_q3]

::: resultat
$\dfrac{2}{6} = \dfrac{1}{3}$ : une chance sur trois.
:::

::: attention Erreur fréquente
Compter seulement la face $6$.
:::

## Question 4 : Comparer sur l'échelle

::: methode
On compare les trois probabilités en décimal.
:::

::: etape
B : $0{,}15$ ; A : $0{,}25$ ; C : $\approx 0{,}33$.
:::

[IMAGE_3]

::: resultat
B ($0{,}15$), A ($0{,}25$), C ($\approx 0{,}33$) : le stand C.
:::

::: attention Erreur fréquente
Choisir B parce qu'il y a beaucoup de boules.
:::

## Question 5 : Les parties du stand A

::: methode
Fréquence : parties gagnées $\div$ parties jouées.
:::

::: etape
$$
\begin{aligned}
f &= \frac{57}{240} = \frac{19}{80} \\
&= 0{,}2375 = 23{,}75\ \%
\end{aligned}
$$
:::

::: resultat
$\dfrac{57}{240} = \dfrac{19}{80} = 0{,}2375 = 23{,}75\ \%$ : cohérent avec $25\ \%$.
:::

::: attention Erreur fréquente
Exiger exactement $25\ \%$.
:::

## Question 6 : L'affirmation d'Hugo

::: methode
Chaque partie ne dépend pas des précédentes.
:::

::: etape
Le dé n'a pas de mémoire : la probabilité reste $\dfrac{1}{3}$.
:::

::: resultat
Non, la probabilité reste $\dfrac{1}{3}$.
:::

::: attention Erreur fréquente
Croire qu'une série de pertes annonce un gain.
:::

::: retenir
Pour choisir un jeu, on compare les probabilités de gagner.
:::
"""

ETAPES[3102] = r"""
## Question 1 : Règle 1, les issues favorables

::: methode
On répartit les $6$ faces entre les deux joueurs.
:::

::: etape
Zoé : $1$, $2$ ; tout le reste pour Yanis.
:::

[IMAGE:tr3102_q1]

::: resultat
Zoé : $1$, $2$ ; Yanis : $3$, $4$, $5$, $6$.
:::

::: attention Erreur fréquente
Oublier une face.
:::

## Question 2 : Règle 1, les probabilités

::: methode
Issues favorables $\div 6$, puis on compare.
:::

::: etape
$$
\begin{aligned}
P(\text{Zoé gagne}) &= \frac{2}{6} = \frac{1}{3} \\
P(\text{Yanis gagne}) &= \frac{4}{6} = \frac{2}{3}
\end{aligned}
$$
:::

::: resultat
Zoé $\dfrac{1}{3}$, Yanis $\dfrac{2}{3}$ : pas équitable.
:::

::: attention Erreur fréquente
Croire qu'un jeu à deux joueurs est toujours équitable.
:::

## Question 3 : Règle 2

::: methode
Diviseurs de $10$ parmi $1$ à $6$ : $1$, $2$, $5$.
:::

::: etape
$$
\begin{aligned}
P(\text{Zoé gagne}) &= \frac{3}{6} = \frac{1}{2} \\
P(\text{Yanis gagne}) &= \frac{3}{6} = \frac{1}{2}
\end{aligned}
$$
:::

[IMAGE_2]

::: resultat
Zoé : $1$, $2$, $5$ ; Yanis : $3$, $4$, $6$ ; $\dfrac{1}{2}$ chacun : équitable.
:::

::: attention Erreur fréquente
Oublier $1$, qui divise $10$.
:::

## Question 4 : Sur l'échelle des probabilités

::: methode
On place les probabilités écrites en décimal.
:::

::: etape
$\dfrac{1}{3} \approx 0{,}33$ ; $\dfrac{2}{3} \approx 0{,}67$ ; $\dfrac{1}{2} = 0{,}5$.
:::

[IMAGE_3]

::: resultat
Règle 1 : $0{,}33$ et $0{,}67$ ; règle 2 : $0{,}5$ pour les deux.
:::

::: attention Erreur fréquente
Placer $\dfrac{1}{3}$ exactement à $0{,}3$.
:::

## Question 5 : Quarante parties avec la règle 2

::: methode
Fréquence : victoires $\div$ parties.
:::

::: etape
$23 \div 40 = 0{,}575$.
:::

::: resultat
$0{,}575 = 57{,}5\ \%$ ; non, $40$ parties ne suffisent pas, la règle est équitable.
:::

::: attention Erreur fréquente
Juger une règle sur un petit nombre de parties.
:::

## Question 6 : Règle 3

::: methode
On compte les issues de chacun ; avec $4$ et $5$, personne ne gagne.
:::

::: etape
Zoé : $3$, $6$ ; Yanis : $1$, $2$ ; $\dfrac{2}{6} = \dfrac{1}{3}$ chacun.
:::

[IMAGE:tr3102_q6]

::: resultat
Oui : $\dfrac{1}{3}$ chacun.
:::

::: attention Erreur fréquente
Croire la règle injuste parce que certaines parties n'ont pas de gagnant.
:::

::: retenir
Une règle est équitable si les joueurs ont la même probabilité de gagner.
:::
"""

ALT = {
    "tr3084_q4": "Les six faces du dé en vert : D est certain ; aucune face ne porte 7, E est impossible.",
    "tr3084_q6": "Faces du dé : A (2, 4, 6) et C (1, 2) en vert ; 3 issues contre 2.",
    "tr3087_q2": "Urne de 3 boules rouges cerclées de vert et 1 bleue ; P(A) = 1/2, P(B) = 1/6, P(C) = 3/4.",
    "tr3087_q6": "Échelle des probabilités : G tout près de 0, F tout près de 1.",
    "tr3083_q2": "Les 10 boules en rangée : 6 rouges, 3 bleues, 1 jaune ; on compte les boules, pas les couleurs.",
    "tr3083_q4": "Urne : les 9 boules rouges et bleues cerclées de vert ; aucune verte.",
    "tr3096_q2": "Cartes 1 à 12 : B (3, 6, 9, 12) et D (10, 11, 12) en vert ; 4/12 = 1/3 et 3/12 = 1/4.",
    "tr3096_q6": "Les 11 cartes restantes : 2, 4, 6, 8, 10 en vert ; 5/11.",
    "tr3103_q5": "Bandes de huit cases : rouge 3/8 pour la roue 1, 4/8 pour la roue 2.",
    "tr3103_q6": "Bandes de huit cases : bleu 2/8 pour chacune des deux roues.",
    "tr3089_q2": "Les 20 lancers en cartes : 8 pile en vert, 12 face.",
    "tr3089_q6": "Deux face, puis un lancer « ? » : pile 1/2, face 1/2.",
    "tr3101_q2": "Bandes de 16 cases : 6, 7 et 8 cases jaunes pour les sacs A, B, C ; la moitié en pointillés.",
    "tr3101_q5": "Sac A avec 2 jaunes de plus : 5 jaunes et 5 bleus, 5/10 = 1/2.",
    "tr3101_q6": "Sac B avec 2 bleus de moins : 7 jaunes et 7 bleus, 7/14 = 1/2.",
    "tr3094_q2": "Barres des fréquences du 6 : Malik environ 0,17, Nora environ 0,3 ; 1/6 en pointillés.",
    "tr3092_q2": "Urne de 20 boules : 3 dorées cerclées de vert ; 3/20 = 15 %.",
    "tr3092_q3": "Faces du dé : 5 et 6 en vert ; 2/6 = 1/3.",
    "tr3102_q1": "Faces du dé : Zoé 1 et 2 en vert, Yanis 3 à 6 en orange.",
    "tr3102_q6": "Faces du dé : Zoé 3 et 6, Yanis 1 et 2, personne avec 4 et 5 ; 1/3 chacun.",
    "cours_de_pair": "Les six faces d'un dé, faces 2, 4 et 6 en vert : 3 issues favorables sur 6.",
    "cours_quadrillage": "Quadrillage de 100 cases dont 25 vertes : 1/4 = 25/100 = 0,25 = 25 %.",
    "cours_sac_proba": "Huit jetons : les 5 rouges cerclés de vert ; P(rouge) = 5/8.",
    "cours_sans_memoire": "Quatre lancers sans 6, puis un lancer « ? » : P(6) reste 1/6.",
}
