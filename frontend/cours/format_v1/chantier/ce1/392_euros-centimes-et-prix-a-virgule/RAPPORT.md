# 392 — Euros, centimes et prix à virgule

Travail du seul agent principal le 22 novembre 2026. Manuel et modèles appliqués. Source réexportée en lecture seule et sauvegardée dans `392_sauvegarde_avant_refonte_20261122/`. Programme et périmètre dans `COUVERTURE.md`.

Cours de 17 113 caractères : cinq parties, quatre figures, objectifs, prérequis, méthodes, exemples et retenir avec renvoi à la fiche. Fiche en cinq parties avec une figure et cinq erreurs classiques. Valeurs des pièces et billets, relation euro/centimes, écritures à virgule, zéros utiles, conversions, rangement, compositions et monnaie. Calculs sur les centimes entiers ; aucune terminologie abstraite des décimaux. La comparaison de douze euros et soixante centimes utilise un euro de référence.

Dix exercices de cinq questions, dans l’ordre trois Découverte, trois Entraînement, deux Problème et deux Synthèse. Identifiants 5155 à 5163 conservés ; 5163 devient Synthèse ; ajout `nouveau-1`, deux achats avec une pièce rendue. Cinquante méthodes, cent étapes, cinquante erreurs expliquées et dix retenir ; corrigé moyen de 3 924 caractères. Solutions identiques aux résultats. La deuxième composition de quatre-vingts centimes précise les pièces de vingt centimes pour rendre le comptage suivant univoque. La monnaie est aussi explicitée en euros et centimes dans l’exercice correspondant.

25 figures TikZ compilées sans avertissement et toutes regardées agrandies sur neuf planches. Pièces schématiques sans échelle, valeurs et espacements calculés ; bandes proportionnelles aux prix, paiements et compléments. La relecture a fait masquer les écritures décimales, la deuxième composition et la référence numérique dans trois énoncés pour ne pas donner leurs réponses. Les corrigés complètent en vert. Toutes les figures modifiées ont été recompilées et revues agrandies.

`verif_392.py` : **TOUT EST JUSTE : 667 contrôles**. Égalités imprimées avec unités, conversions, totaux, monnaies, réponses, ordre des prix, valeurs des pièces et proportions recalculés. Profondeur conforme ; 25 emplacements assemblés ; aucune formule trop large ; structure OK. Les 64 vues finales à 390 px et 1 280 px sont sans défaut détecté. Cours entier, fiche entière, énoncés/corrigés complets des exercices 1, 5 et 10 relus visuellement. Espaces insécables devant le symbole euro pour éviter une unité isolée. Preuves : `392_captures/`, neuf planches et `392_qa_*.png`.

## Liste du § 10 — état réel

- [x] Titre du catalogue conservé ; programme officiel et niveau CE1 vérifiés.
- [x] Cours ≥ 14 000 caractères, quatre figures, retenir final et renvoi à la fiche.
- [x] Fiche avec une figure et « Les 5 erreurs classiques ».
- [x] Dix exercices, types dans l’ordre, cinq questions chacun.
- [x] Chaque question : méthode, deux étapes, résultat, erreur fréquente.
- [x] Retenir final dans chaque corrigé ; corrigé moyen ≥ 3 000 caractères.
- [x] Schéma avec données sans résultat recherché dans chaque énoncé et complété dans chaque corrigé.
- [x] Chaque schéma regardé agrandi ; données, valeurs, proportions et espacements contrôlés.
- [x] Vérification : TOUT EST JUSTE ; profondeur conforme ; structure et rendu téléphone/ordinateur OK.
- [x] Publication par `publie.sh` autorisée le 22 novembre 2026 ; sauvegarde, simulation, import et contrôle en base exécutés. Les images distantes sont identiques aux fichiers validés. Activation spécifique non requise pour ce chapitre de mathématiques.
- [x] Suivi dans `FILE_CE1.md`, présent rapport et mises à jour au propriétaire.

Suivant : 393 « Lire les heures et les quarts d’heure ». Aucun commit ni push.

## Publication du 22 novembre 2026

Autorisation explicite du propriétaire : publier chaque chapitre dès qu’il est prêt. Publication par `publie.sh` après les contrôles et les 64 vues téléphone/ordinateur. Sauvegarde en ligne avant écriture : `sauvegardes/avant_import_20261122-181646.json`. Simulation puis import. Contrôle en lecture seule par `chaine/controle_base.py` et comparaison intégrale : cours, fiche, dix exercices et 25 images distantes identiques aux fichiers validés. Exercice ajouté : 6435. Preuve : `392_controle_publication.json`. Vérification locale toujours reproductible après attribution des identifiants. Aucun commit ni push.
