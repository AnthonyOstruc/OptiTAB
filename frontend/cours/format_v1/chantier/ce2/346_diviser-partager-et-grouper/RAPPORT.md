# 346 — Diviser, partager et grouper

## Refonte du 14 novembre 2026

Agent principal seul, après publication vérifiée du chapitre 345. Source initiale sauvegardée avant conversion unique. Cours 347, fiche 285, neuf identifiants 4725 à 4733 conservés, 27 questions. Aucun ajout ni retrait d’exercice. Les fichiers finaux relus font foi ; ne pas relancer le rédacteur initial après retouches.

Progression : partage équitable, groupements, divisions exactes inverses d’une multiplication, tables et cas zéro/une part, restes à interpréter. Mise en évidence de deux erreurs différentes : une bonne quantité totale avec des parts inégales, ou une bonne quantité totale mais des groupes non terminés. Les problèmes des pages et bracelets conduisent à des réponses différentes pour le même principe de reste ; partage monétaire en centimes et pièces réelles, sans division décimale ni division posée.

25 figures natives : toutes les quantités sont réellement dessinées, y compris photos, perles et pièces. Les schémas initiaux ne donnent pas les résultats cherchés ; la proposition erronée de Lina est une donnée bleue. Méthodes, étapes, résultats, erreurs fréquentes et solutions courtes pour les neuf exercices.

Compilation initiale **24/25** : une couleur composée invalide dans le remplissage des emplacements vides de photos a empêché une image. Remplissage blanc explicite corrigé, recompilation ciblée **1/1**, puis planches régénérées. Relecture native : espace vertical trop court entre une quantité de part et le titre de la suivante ; distance agrandie et test de séparation ajouté, recompilation des sept images concernées **7/7**. Élargissement des disques des pièces et adaptation de la taille « 20 c » pour éviter tout texte sur le contour, nouvelle compilation **2/2**. Les 25 images sont produites avec succès ; trois planches finales complètes regardées, images modifiées également regardées individuellement.

`verif_346.py` : **18 327 contrôles réussis**, dont **92 égalités extraites**. Comptage des objets réellement dessinés et de leur répartition dans les cadres, conservation des quantités, restes, espace entre chaque paire d’objets et entre les cadres. Vingt-quatre, trente-cinq, quarante-deux, quarante-huit, cinquante-trois ou soixante objets selon la situation. Pour les pages : cinq pages et quarante emplacements, trente-cinq photos et cinq emplacements vides ; pour les bracelets : huit cercles portant chacun six perles, cinq à côté. Douze pièces avant et après le partage : neuf euros et trois pièces de vingt centimes, somme 960 centimes, trois parts réelles de 320 ; contrôle des diamètres, distances et contours des porte-monnaie. Identifiants, correspondances et empreintes de source sauvegardée vérifiés.

Format et navigateur : contrôles finaux **58 vues ordinateur/téléphone sans problème** après les finitions graphiques. Relecture visuelle du cours entier sur trois captures, fiche entière, neuf énoncés et neuf corrigés détaillés sur téléphone, plus solutions 1 et 9. Montants liés au symbole euro par une espace insécable après détection d’un euro isolé à la ligne ; contrôle numérique et format relancés, six vues ciblées de 4732 sans problème, énoncé et corrigé finaux relus. Aucun chevauchement ni objet coupé constaté après finition. Les découpes des captures longues servent uniquement à la relecture et se recouvrent ; les contenus sont continus.

Chapitre prêt pour sauvegarde intégrale et simulation de publication. Les fichiers finaux font foi ; ne pas relancer le rédacteur initial.


### Publication vérifiée — 346

Mis en ligne et relu le 2026-11-14 à 19 h 03 (Paris). 1 cours, 1 fiche(s), 9 exercices ; 25 figures distinctes à 25 emplacements. **138 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `346_integrale_avant_publication_20261114-190225.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 0 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {}. Journaux : `346_simulation.log`, `346_publication.log`, `346_retrait.log`, `346_relecture_publication.log` et JSON de preuve.

## Refonte niveau 6e et schémas partout — 18/11 12 h 06
Cours 4 011 → 14 000+ car. (prérequis, méthodes partager/grouper, signe ÷, reste, problèmes, réflexes) ; 8 schémas de cours (4 ajoutés : rangement en boîtes de 8, partage de 12 €, 45 billes, 50 œufs). Fiche : 3 schémas (2 ajoutés). Exercices : Q4 avec schéma partout, 5 schémas ajoutés dans d'autres questions (0 ÷ 5, parts inégales/équitables, boîtes de 7, pages, bracelets) ; € liés par insécable ; corrigé moyen 1 104 → 3 000+. 20 schémas ajoutés (45). verif_346 : 34 178 contrôles ; pédagogie conforme.

## 02/12 — Transition texte → images (CE2 14/36), en ligne à 00 h 13

- Corrigés des 9 exercices réécrits en entier (transition_346.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 36 questions ; un « À retenir » par exercice. Les restes sont écrits « total = (groupes × taille) + reste », jamais comme une fausse division.
- 12 figures nouvelles : 4 dans le cours (36 jetons en 4 parts, groupes de 5 sans reste, 23 jetons avec reste, 800 centimes en 4 parts), 8 dans les corrigés (deux divisions d'un produit, facteurs manquants, reste et nombre d'enfants, emplacements vides, perle manquante, 9,60 euros en centimes, partage de 960 centimes, groupement de Lina).
- Cours réécrit (→ 3 222 car., 12 figures) ; fiche raccourcie à 1 076 car., cinq images. Trois exemples du cours qui donnaient des réponses d'exercices ont été remplacés.
- Mesures : 0,92 image/question, 175 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_346.py = verif_346_origine.py (35 304, 120 égalités extraites) + verif_transition_346.py (239) ; aucun exercice retiré.
