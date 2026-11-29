# 396 — Alignements, milieux et cercles

Travail du seul agent principal le 23 novembre 2026. Manuel et modèles appliqués. Source réexportée en lecture seule et sauvegardée dans `396_sauvegarde_avant_refonte_20261123/`. Programme et périmètre dans `COUVERTURE.md`.

Cours de 17 083 caractères : cinq parties, quatre figures, objectifs, prérequis, méthodes, exemples et retenir avec renvoi à la fiche. Fiche en cinq parties avec une figure et cinq erreurs classiques. Alignements, marques exactes des points, milieu sur le segment et deux longueurs égales, pliage, centre fixe et ouverture constante du compas, cercle/disque et contrôle des constructions. Vocabulaire rayon/diamètre non exigé.

Dix exercices de cinq questions : trois Découverte, trois Entraînement, deux Problème et deux Synthèse. Identifiants 5191 à 5199 conservés ; 5199 devient Synthèse ; ajout d’un segment de huit centimètres, de son milieu et d’un cercle passant par ses extrémités. Cinquante méthodes, cent étapes, cinquante erreurs expliquées, dix retenir ; corrigé moyen de 3 948 caractères. Solutions identiques aux résultats.

25 figures TikZ compilées et toutes regardées agrandies sur neuf planches. Alignements contrôlés par déterminants, positions des milieux proportionnelles aux longueurs, distances au centre et cercles calculés. Le tracé de Noé provient d’une pointe mobile et d’une ouverture constante ; son défaut est identifié dans le contexte et les distances à O varient réellement. Les constructions restent à effectuer dans les énoncés ; compléments en vert dans les corrigés.

Relecture : suppression d’une légende qui révélait le choix de l’outil ; décalage des étiquettes autour des cercles et trait de rappel pour la mesure du cercle extérieur ; aucune mesure numérique ajoutée au corrigé de lecture du cercle lorsque cette mesure n’était pas fournie. La figure finale a été ramenée sous la largeur conseillée. Toutes les images modifiées ont été recompilées et revues, sans avertissement final. Espaces insécables devant cm pour éviter une unité isolée sur téléphone.

`verif_396.py` : **TOUT EST JUSTE : 788 contrôles**. Égalités imprimées, cinquante réponses, longueurs et moitiés, points sur les cercles, centre commun, alignements, échantillons du tracé incorrect et coordonnées effectivement dessinées contrôlés. Profondeur conforme ; 25 emplacements assemblés ; aucune formule trop large ; structure OK. Les 64 vues finales téléphone/ordinateur sont conformes. Cours entier, fiche entière et énoncés/corrigés des exercices 1, 5 et 10 relus visuellement ; vues modifiées reconfirmées. Preuves : `396_captures/`, neuf planches et `396_qa_*.png`.

## Liste du § 10 — état réel

- [x] Titre du catalogue conservé ; programme officiel et niveau CE1 vérifiés.
- [x] Cours ≥ 14 000 caractères, quatre figures, retenir final et renvoi à la fiche.
- [x] Fiche avec une figure et « Les 5 erreurs classiques ».
- [x] Dix exercices, types dans l’ordre, cinq questions chacun.
- [x] Chaque question : méthode, deux étapes, résultat, erreur fréquente.
- [x] Retenir final dans chaque corrigé ; corrigé moyen ≥ 3 000 caractères.
- [x] Schéma sans construction recherchée dans chaque énoncé, complété dans chaque corrigé.
- [x] Chaque schéma regardé agrandi ; données, distances et positions contrôlées.
- [x] Vérification : TOUT EST JUSTE ; profondeur conforme ; structure et rendu téléphone/ordinateur OK.
- [x] Publication par `publie.sh` autorisée le 22 novembre 2026 ; sauvegarde, simulation, import et contrôle en base exécutés. Les images distantes sont identiques aux fichiers validés. Activation spécifique non requise pour ce chapitre de mathématiques.
- [x] Suivi dans `FILE_CE1.md`, présent rapport et mises à jour au propriétaire.

Suivant : 397 « Construire avec les instruments ». Aucun commit ni push.

## Publication du 23 novembre 2026

Autorisation explicite du propriétaire : publier chaque chapitre dès qu’il est prêt. Publication par `publie.sh` après les contrôles et les 64 vues téléphone/ordinateur. Sauvegarde en ligne avant écriture : `sauvegardes/avant_import_20261123-084609.json`. Simulation puis import. Contrôle en lecture seule par `chaine/controle_base.py` et comparaison intégrale : cours, fiche, dix exercices et 25 images distantes identiques aux fichiers validés. Exercice ajouté : 6463. Preuve : `396_controle_publication.json`. Vérification locale toujours reproductible après attribution des identifiants. Aucun commit ni push.
