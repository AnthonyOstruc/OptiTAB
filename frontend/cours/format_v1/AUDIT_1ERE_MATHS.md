# Audit Première — Mathématiques (spécialité)

Fait le 2026-11-26, en lecture seule (aucune modification du site). Demande du propriétaire : « recherches approfondies ; vérifier que j’ai tous les schémas nécessaires, que les exercices sont vraiment de type lycée, s’il y a des problèmes ou des noms de chapitres mal faits ; des exercices complets et un cours complet, mais pas hyper long ».

## 1. Sources

- **Nouveau programme de spécialité de Première** : arrêté du 26 février 2026, BO n° 14 du 2 avril 2026, **en vigueur depuis la rentrée 2026** (élèves de Première de cette année). Lu en entier dans la version annotée de l’académie de Bordeaux (nouveautés en vert, suppressions barrées en rouge, couleurs lues directement dans le PDF), complétée par la présentation officielle de l’académie de Normandie (juin 2026 : nouveautés, allègements, consignes pour les années de transition).
- **Épreuve anticipée de mathématiques** : note de service du 11 septembre 2026 (BO spécial n° 4 du 17 septembre 2026), valable pour l’épreuve de **juin 2027** (élèves de Première de cette année, bac 2028) : **2 heures, sans calculatrice ; première partie sur 6 points = automatismes en « questions à réponses courtes » (plus de QCM) ; seconde partie sur 14 points = deux ou trois exercices** ; 2 points de maîtrise de la langue. Sujet 0 de spécialité (Eduscol) lu : automatismes (pourcentages, évolutions, fractions, équation de droite, parabole, inéquations, moyenne pondérée) ; exercice de géométrie repérée (produit scalaire, projeté orthogonal, cercle) ; exercice second degré + suite + dérivée et variations.
- **Site** : export du 26/11 des 11 chapitres et 171 exercices du contexte « Mathématiques — Première » (base de production, lecture seule).

## 2. Ce qui change avec le programme 2026 (spécialité de Première)

### 2.1 Nouveau

| Partie | Nouveau |
|---|---|
| **Automatismes** (nouvelle partie) | évolutions (taux, valeur initiale ou finale, évolutions successives, taux réciproque) ; équation produit nul, signe d’une expression du premier degré ou d’un second degré factorisé, développer / factoriser ; résolution graphique de f(x) = k, f(x) < k, signe et variations lus sur un graphique, droites (tracer, lire l’équation réduite, coefficient directeur) ; lire tout graphique statistique, indicateurs ; probabilités conditionnelles par tableau croisé ou arbre, distinguer P(A ∩ B), P_A(B), P_B(A). **S’ajoutent les automatismes de Seconde.** |
| Logique | ensemble vide, Card(A), **contraposée** |
| Suites | cas d’une suite **sans limite** |
| Dérivation | **approximation linéaire** : fonction affine tangente, f(a + h) ≈ f(a) + f′(a)h |
| Variations | **fonctions paires et impaires** (passées de la Seconde à la Première) |
| Exponentielle | **dérivée de t ↦ e^{at}** ; lien avec les suites géométriques |
| Produit scalaire | coordonnées dans une base orthonormée exprimées par des produits scalaires ; développement de ‖u − v‖² |
| Géométrie repérée | **projection orthogonale d’un point sur une droite** (coordonnées du projeté) |
| Probabilités | **indépendance** (justifier) ; succession de deux épreuves indépendantes par arbre ou tableau ; **répétition de n ≤ 4 épreuves de Bernoulli** avec un arbre |
| Variables aléatoires | **linéarité de l’espérance** ; **formule de König-Huygens** (était en approfondissement) ; simulation avec Python **ou un tableur** |

### 2.2 Supprimé (allègements)

| Partie | Supprimé |
|---|---|
| Trigonométrie | **fonctions cosinus et sinus** (parité, périodicité, courbes) ; il reste le cercle trigonométrique, le radian, cosinus et sinus d’un réel, les valeurs remarquables, les angles associés |
| Dérivation | **dérivée de x ↦ g(ax + b)** ; calcul du nombre dérivé « à partir de la définition » comme capacité (les démonstrations des dérivées de carré et inverse restent) ; courbe de la valeur absolue |
| Géométrie repérée | **parabole : axe de symétrie et sommet** |
| Exponentielle | « pour tout réel a, la suite (e^{na}) est géométrique » (remplacé par « lien avec les suites géométriques ») |
| Probabilités | définition de P_A(B), arbres pondérés, tableau croisé, faux positifs : **passés en Seconde** |

**Années de transition** (académie de Normandie) : les élèves de Première de cette année n’ont pas eu le nouveau programme de Seconde. Il faut donc **encore traiter les probabilités conditionnelles** (« obligation de traiter les nouveaux contenus, notamment probabilités conditionnelles, pour préparer l’épreuve anticipée ») et **introduire la fonction racine carrée**.

## 3. Ce qui existe sur le site (Première, contexte 44)

11 chapitres, 171 exercices, en 5 thèmes. Noms des chapitres : conformes au programme, **sauf « Fonctions trigonométriques »** (le programme 2026 dit « Trigonométrie » et retire les fonctions).

| Id | Chapitre | Exos | Cours | Corrigés sans schéma |
|---|---|---|---|---|
| 153 | Suites numériques, modèles discrets | 22 | 9 951 | 5 |
| 154 | Équations, fonctions polynômes du second degré | 22 | 9 857 | 5 |
| 155 | Dérivation, variations et courbes représentatives | 13 | 13 801 | 0 |
| 182 | Fonction exponentielle | 15 | 12 720 | 3 |
| 157 | Fonctions trigonométriques | 11 | 11 202 | 0 |
| 158 | Calcul vectoriel et produit scalaire | 16 | 12 933 | 3 |
| 159 | Géométrie repérée dans le plan | 19 | 10 001 | 0 |
| 183 | Probabilités conditionnelles et indépendance | 14 | 13 814 | 0 |
| 161 | Variables aléatoires réelles | 16 | 15 038 | 6 |
| 163 | Algorithmes du programme de Première | 11 | 16 437 | 4 |
| 164 | Notion de liste | 12 | 12 776 | 2 |

Points forts : corrigés par étapes avec méthode et résultat, schémas dans la plupart des corrigés (149 sur 171), géométrie bien illustrée, Python présent dans 8 chapitres, sujets « DS » et « Type examen » nombreux et longs.

## 4. Ce qui ne va pas

### 4.1 Forme (tous les chapitres)

1. **Erreur fréquente** : une seule par exercice (214 questions sur environ 980 en ont une). Il en faut une à **chaque question**.
2. **« À retenir »** : absent de presque tous les exercices.
3. **Moins de 4 questions** : 20 exercices (dont 1367, 1372, 1373, 1368 en dérivation ; 1384, 1386, 1387, 1392, 1388 en trigonométrie ; 1406, 1407, 1408, 1410, 1411, 1412 en géométrie repérée ; 1331, 1332, 1333 en variables aléatoires ; 4285 ; 4951, 1059).
4. **Cours trop courts** (règle : au moins 14 000 caractères, sans être trop longs) : 8 chapitres sur 11.
5. **Titres d’exercices vagues ou mal écrits** : « Produit Scalaire - Type 1 », « Produit Scalaire - Grand Problème », « Variables Aléatoires - Type 1 / 2 / 3 / 4 »… (majuscules à chaque mot, aucun contenu annoncé).
6. **Étiquettes** : « Type examen » et « DS » mélangés ; à harmoniser (le « Type examen » de Première est en réalité un devoir surveillé).
7. **Trop d’exercices** dans certains chapitres (22 en suites et en second degré, 19 en géométrie repérée), souvent en doublon.

### 4.2 Types d’exercices de l’épreuve anticipée absents

1. **Questions flash d’automatismes (réponses courtes, sans calculatrice)** : **aucune** sur tout le niveau, alors que c’est 6 points sur 20 de l’épreuve. **Manque majeur.**
2. **Exercices « type épreuve anticipée »** (sans calculatrice, 2 heures pour l’ensemble) : aucun sujet complet ; aucun chapitre de préparation à l’épreuve.
3. **Vrai ou faux justifié, QCM** : aucun.

### 4.3 Notions du programme 2026 absentes du site

| Notion | Sur le site |
|---|---|
| Liste des automatismes de Première | **absente** |
| Répétition de n ≤ 4 épreuves de Bernoulli (arbre) | **absente** |
| Approximation linéaire f(a + h) ≈ f(a) + f′(a)h | **absente** (évoquée seulement en algorithmique) |
| Fonctions paires et impaires (chapitre dérivation / variations) | **absentes** de ce chapitre |
| Coordonnées dans une base orthonormée par produits scalaires | **absente** |
| Card(A), contraposée, ensemble vide (logique) | **absents** |
| Suite sans limite | à peine évoquée |

### 4.4 Contenus devenus hors programme (encore en ligne)

- **Trigonométrie** : 4607 (courbes de cosinus et sinus), 1389 (parité, périodicité, courbe de 2 cos x − 1), 1390 (étude d’une fonction trigonométrique) et la partie « fonctions » du cours.
- **Dérivation** : 1372 « Dérivées de g(ax + b) ».
- **Géométrie repérée** : 1411 « Axe de symétrie et sommet d’une parabole », 1415, 1418, 4932 (paraboles) et 1423 en partie.
- **Second degré** : les questions de sommet par la forme canonique restent au programme (forme canonique), seule la « parabole » de géométrie repérée sort.

Recommandation : comme pour la Seconde, **ne rien supprimer de ce qui peut servir** : le contenu sorti du programme est gardé et signalé « Pour aller plus loin » (ou remplacé quand l’exercice est en doublon).

## 5. Plan de travail proposé (chapitre par chapitre, publication au fil de l’eau)

Pour **chaque** chapitre : erreur fréquente à chaque question, « À retenir », au moins 4 questions, schémas dans les corrigés où ils aident (et dans les énoncés de géométrie), cours d’environ 14 000 caractères (complet sans être trop long), titres d’exercices clairs, **une série de questions flash d’automatismes (réponses courtes, sans calculatrice)**, **un DS** de type contrôle ou épreuve anticipée, 10 exercices au plus (comme en Seconde), nouvelles notions ajoutées, contenus supprimés signalés « Pour aller plus loin ».

| Ordre | Chapitre | Ajouts propres au programme 2026 |
|---|---|---|
| 1 | 153 Suites | suite sans limite ; automatismes d’évolutions (taux réciproque, évolutions successives) |
| 2 | 154 Second degré | signe d’un second degré factorisé, produit nul (automatismes) ; forme canonique par complétion du carré |
| 3 | 155 Dérivation | **approximation linéaire**, **fonctions paires / impaires** ; g(ax + b) en approfondissement ; fonction racine carrée introduite |
| 4 | 182 Exponentielle | dérivée de e^{at}, lien suites géométriques (déjà présents) ; compléments |
| 5 | 157 Trigonométrie | **titre « Trigonométrie »** ; fonctions cos / sin en approfondissement |
| 6 | 158 Produit scalaire | coordonnées par produits scalaires, ‖u − v‖² |
| 7 | 159 Géométrie repérée | projeté orthogonal (renforcé) ; parabole en approfondissement |
| 8 | 183 Probabilités conditionnelles | **répétition de n ≤ 4 épreuves de Bernoulli**, indépendance ; rappels de Seconde gardés (transition) |
| 9 | 161 Variables aléatoires | linéarité, König-Huygens (déjà présents) ; simulation au tableur |
| 10 | 163, 164 Algorithmique | au moins 4 questions, erreurs fréquentes |
| 11 | **Nouveau chapitre « Automatismes »** (liste de Première + Seconde, réponses courtes, sans calculatrice) | |
| 12 | **Nouveau chapitre « Vocabulaire ensembliste et logique »** (Card, contraposée, négations, raisonnements) | |
| 13 | **Nouveau chapitre « Épreuve anticipée : sujets types »** (3 sujets complets au format 2027 : 6 points de questions à réponses courtes + 2 ou 3 exercices, sans calculatrice, barème) | |
