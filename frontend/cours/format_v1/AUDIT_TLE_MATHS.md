# Audit Terminale — Mathématiques (spécialité + maths expertes)

Fait le 2026-11-25, en lecture seule (aucune modification du site). Demande du propriétaire : « voir tous les annales, les livres officiels, vérifier que tous les types d’exercices existent, que les noms de chapitres sont bons, et qu’on distingue bien les maths expertes des maths normales ».

## 1. Sources utilisées

- **Programmes officiels** (BO spécial n° 8 du 25 juillet 2019), lus en entier : spécialité de terminale (capacités attendues, démonstrations, algorithmes de chaque chapitre), maths expertes, maths complémentaires.
- **Annales du bac de spécialité** : les **90 sujets** de 2021 à 2025 publiés par l’APMEP (sources LaTeX), soit **364 exercices** classés automatiquement par thème et par type de question (outil de classement dans le scratchpad de la session).
  - Attention : de 2021 à 2023, l’épreuve avait lieu au printemps et plusieurs chapitres n’étaient pas évalués (intégrales, équations différentielles, sommes de variables, Bienaymé-Tchebychev). **Depuis 2024, tout le programme est évalué** : les sujets 2024–2025 (39 sujets, 155 exercices) sont la référence.
- **Manuels** : sommaires Sésamath Terminale spécialité et maths expertes (les sites Hachette, Nathan, Bordas n’ont pas pu être lus).
- **Site** : les 26 chapitres et 274 exercices du contexte « Mathématiques — Terminale » (base de production, lecture seule).

## 2. Ce que demande le bac (sujets 2024–2025)

Structure : **4 exercices, 20 points, 4 heures**. Dans presque chaque sujet :

| Ce qui revient | Fréquence (2024–2025) |
|---|---|
| Un exercice de **probabilités** (arbre, probabilités totales, Bayes, loi binomiale, « au moins un » avec seuil n, espérance ; souvent somme / moyenne de variables et Bienaymé-Tchebychev) | dans presque tous les sujets |
| Un exercice de **géométrie dans l’espace** (vecteur normal, équation cartésienne, représentation paramétrique, intersection, projeté orthogonal et distance, volume d’un tétraèdre, angle) | dans presque tous les sujets |
| Une **étude de fonction exp / ln** avec **lecture graphique** (courbes de f, f′ ou f″ données), convexité, tangente, TVI et valeur approchée de α | dans presque tous les sujets |
| Un **Vrai / Faux justifié** (4 ou 5 affirmations) | 29 exercices, ≈ 3 sujets sur 4 |
| Un **programme Python** à compléter ou à lire (seuil, dichotomie, simulation) | 41 exercices sur 155, ≈ 1 par sujet |
| **Suites** (récurrence, encadrement, suite auxiliaire géométrique, u(n+1) = f(u(n)), modélisation) | ≈ 1 sujet sur 2 |
| **Intégrales** (primitive, aire, intégration par parties, suite d’intégrales) | 36 exercices |
| **Équations différentielles** (y′ = ay + b, solution particulière donnée, condition initiale, modèle logistique par 1/f) | 26 exercices |
| QCM (4 questions) | en recul depuis 2024 |
| Dénombrement (codes, tirages), fonctions sinus / cosinus | occasionnels |

## 3. Ce qui existe sur le site (Terminale maths, contexte 25)

26 chapitres, 274 exercices, en 6 thèmes : Algèbre et géométrie (3), Analyse (10), Probabilités (5), Algorithmique (2), **Maths expertes (3)**, Préparation au bac (1 chapitre « Sujets type bac » avec **1 seul sujet**).

Points forts : géométrie dans l’espace complète (tous les types du bac sont présents), probabilités complètes (arbres, Bayes, binomiale, seuil, sommes, Bienaymé-Tchebychev, fréquences), intégrales et primitives très fournies, continuité / TVI / point fixe, algorithmique riche (seuil, dichotomie, Newton, rectangles, surréservation, simulation).

## 4. Ce qui manque ou ne va pas

### 4.1 Types d’exercices du bac absents ou trop rares

1. **Vrai / Faux justifié** : 1 seul sur tout le site (dans le sujet type bac), alors qu’il est dans 3 sujets sur 4. **Manque majeur.**
2. **QCM** : 3 seulement.
3. **Lecture graphique** (courbes de f, f′, f″ données ; lire convexité, signe, inflexion) : 3 ou 4 exercices seulement, alors que c’est dans presque toutes les études de fonctions du bac.
4. **Python dans les chapitres d’analyse et de probabilités** : le code est presque toujours concentré dans les deux chapitres d’algorithmique ; le bac en met dans les exercices de suites, fonctions, probabilités.
5. **Suites (chapitre 81)** : 10 exercices surtout de calcul de limites ; il manque les exercices types du bac : suite auxiliaire géométrique en contexte (population, médicament, abonnés), suite arithmético-géométrique modélisée, u(n+1) = f(u(n)) avec étude de f et Python dans le chapitre lui-même, divergence par comparaison et inégalité de Bernoulli (démonstration au programme), suite définie par une somme ou une moyenne.
6. **Fonction exponentielle (85) et logarithme (86)** : beaucoup de listes de calculs, aucun exercice « type bac » complet ; il manque le seuil qⁿ < ε résolu avec ln (et vérifié en Python), les fonctions avec paramètre (famille f_k), la lecture graphique.
7. **Équations différentielles (90)** : 8 exercices de modélisation presque identiques (y′ = ay + b) ; il manque la solution particulière de forme donnée à identifier (ex. (ax + b)e^(−x)) et l’exercice complet ED + étude de fonction + convexité (bac 2025).
8. **Calcul intégral (89)** : il manque la fonction définie par une intégrale F(x) = ∫ₐˣ f(t) dt et l’aire entre une courbe et sa tangente (bac 2025).
9. **Sujets type bac (369)** : un seul sujet complet. Il en faudrait au moins 5 au format 2024–2025 (avec Vrai/Faux et Python).
10. **Vocabulaire ensembliste et logique** (partie officielle du programme : contre-exemple, contraposée, absurde, négation, condition nécessaire / suffisante, quantificateurs) : **aucun chapitre ni exercice**.

### 4.2 Noms et rangement des chapitres

| Chapitre actuel | Programme officiel | Proposition |
|---|---|---|
| Limites et convergence des suites | Suites (capacité clé : raisonner par récurrence) | **Suites : récurrence, limites et convergence** |
| Fonction exponentielle | (programme de 1re, revu en terminale) | **Fonction exponentielle : rappels et compléments** |
| Probabilités conditionnelles et indépendance | Succession d’épreuves (arbres, probabilités totales) | **Probabilités conditionnelles et succession d’épreuves** |
| Combinatoire et dénombrement (rangé en Probabilités) | rangé en **Algèbre et géométrie** | le ranger en Algèbre et géométrie (facultatif) |
| — | Vocabulaire ensembliste et logique | **nouveau chapitre « Logique et raisonnement »** |
| Les autres (Limites des fonctions, Continuité…, Fonctions sinus et cosinus, Fonction logarithme népérien, Dérivation et convexité, Primitives, Calcul intégral, Équations différentielles, Manipulation des vecteurs…, Orthogonalité et distances…, Représentations paramétriques…, Schéma de Bernoulli et loi binomiale, Sommes de variables aléatoires, Concentration, loi des grands nombres, Notion de liste, Algorithmes…) | conformes | inchangés |

**Étiquettes d’exercices incohérentes** : selon le chapitre, l’exercice final s’appelle « Type bac », « Type examen » ou « DS ». À uniformiser : **« Type bac »** en spécialité ; en maths expertes (pas d’épreuve au bac), **« Synthèse »**.

### 4.3 Maths expertes : mal distinguées et trop peu découpées

- Aujourd’hui, les maths expertes sont un **simple thème** au milieu des chapitres de spécialité, dans le même espace « Mathématiques — Terminale ». Un élève de spécialité ne peut pas savoir qu’il s’agit d’une **option** facultative.
- Le programme officiel découpe l’option en 7 blocs (complexes algébriques, géométriques, trigonométrie, équations polynomiales, complexes et géométrie, arithmétique, graphes et matrices avec chaînes de Markov) ; les manuels en font **7 à 10 chapitres**. Le site n’en a que **3** (42 exercices).
- Manques de contenu : équations polynomiales (factorisation par z − a, degré 3 avec racine connue), équations avec z et z̄, formule du binôme, suites de complexes, petit théorème de Fermat (une seule question), codes de contrôle (ISBN, clé RIB), algorithmes (Euclide, crible), graphes non orientés et connexité (1 exercice), chaînes de Markov (2 exercices).
- **L’accès des abonnés se fait par classe** (contenu → chapitre → thème → contexte → classe) : on peut sortir l’option dans un espace à part, au niveau Terminale (comme « Maths – Bases »), **sans aucune perte d’accès** ni perte de la progression des élèves (les exercices gardent leurs numéros).

## 5. Plan de correction proposé (Terminale maths)

1. **Maths expertes** : nouvel espace « Maths expertes (option) » en Terminale, en 8 chapitres :
   1. Nombres complexes : point de vue algébrique et équations polynomiales
   2. Nombres complexes : module, argument, formes trigonométrique et exponentielle
   3. Nombres complexes et géométrie (configurations, racines n-ièmes de l’unité)
   4. Divisibilité, division euclidienne et congruences
   5. PGCD, théorèmes de Bézout et de Gauss
   6. Nombres premiers et petit théorème de Fermat
   7. Matrices et graphes
   8. Chaînes de Markov
   Les 42 exercices existants sont répartis (sans perte), chaque chapitre est complété à 10 exercices avec cours et fiche (≈ 40 exercices et 5 cours nouveaux).
2. **Spécialité** : renommages du § 4.2, étiquettes uniformisées, puis ajout d’environ **30 exercices** ciblés (Vrai/Faux et QCM dans chaque grand chapitre, lecture graphique, suites types du bac, seuil avec ln, ED et intégrales types 2025), un chapitre **Logique et raisonnement** (10 exercices), et **5 sujets complets type bac** au format 2024–2025.
3. Même méthode ensuite pour la physique-chimie de Terminale, puis Première et Seconde (maths, puis physique).

Toute écriture en base se fera avec sauvegarde préalable, chapitre par chapitre, avec les contrôles habituels (vérification, pédagogie, MathJax, aperçu).
