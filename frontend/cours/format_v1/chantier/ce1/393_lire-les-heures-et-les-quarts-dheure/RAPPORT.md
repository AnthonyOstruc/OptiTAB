# 393 — Lire les heures et les quarts d’heure

Travail du seul agent principal, terminé localement le 23 novembre 2026. Manuel et modèles appliqués. Source réexportée en lecture seule, copie préalable dans `393_sauvegarde_avant_refonte_20261122/`. Programme et périmètre détaillés dans `COUVERTURE.md`.

Cours de 17 316 caractères, cinq parties et quatre figures ; fiche avec une figure et cinq erreurs classiques. Lecture et construction des heures entières, demies et quarts, progression continue de la petite aiguille, matin/après-midi/soir, affichage sur vingt-quatre heures et expression « moins le quart ». Dix exercices de cinq questions : trois Découverte, trois Entraînement, deux Problème et deux Synthèse. Identifiants 5164 à 5172 conservés ; ajout du cadran du spectacle. Cinquante méthodes, cent étapes, cinquante erreurs expliquées, dix retenir ; corrigé moyen de 3 926 caractères.

25 figures TikZ compilées sans avertissement et regardées agrandies sur neuf planches. Angles calculés depuis les heures et minutes ; petite aiguille avançant avec les minutes ; aiguilles partant du centre, de longueurs distinctes. Cadrans de construction sans aiguilles dans les énoncés. Le dessin volontairement faux de Noé est explicitement signalé et corrigé. Les légendes longues ont été passées sur deux lignes pour agrandir les cadrans sur téléphone ; toutes les figures finales ont été revues.

`verif_393.py` : **TOUT EST JUSTE : 1 511 contrôles**. Réponses, conversions, angles, coordonnées, rayons, positions des nombres et graduations recalculés. Profondeur conforme, 25 emplacements assemblés, aucune formule trop large, structure OK. Les 64 vues finales téléphone/ordinateur sont sans défaut détecté. Cours entier, fiche entière et énoncés/corrigés des exercices 1, 5 et 10 relus visuellement. Preuves : `393_captures/`, neuf planches et `393_qa_*.png`.

## Liste du § 10 — état réel

- [x] Titre du catalogue conservé ; programme officiel et niveau CE1 vérifiés.
- [x] Cours ≥ 14 000 caractères, quatre figures, retenir final et renvoi à la fiche.
- [x] Fiche avec une figure et « Les 5 erreurs classiques ».
- [x] Dix exercices, types dans l’ordre, cinq questions chacun.
- [x] Chaque question : méthode, deux étapes, résultat, erreur fréquente.
- [x] Retenir final dans chaque corrigé ; corrigé moyen ≥ 3 000 caractères.
- [x] Schéma sans réponse recherchée dans chaque énoncé, complété dans chaque corrigé.
- [x] Chaque schéma regardé agrandi ; données et géométrie contrôlées.
- [x] Vérification : TOUT EST JUSTE ; profondeur conforme ; structure et rendu téléphone/ordinateur OK.
- [x] Publication par `publie.sh` autorisée le 22 novembre 2026 ; sauvegarde, simulation, import et contrôle en base exécutés. Les images distantes sont identiques aux fichiers validés. Activation spécifique non requise pour ce chapitre de mathématiques.
- [x] Suivi dans `FILE_CE1.md`, présent rapport et mises à jour au propriétaire.

Suivant : 394 « Calculer des durées ». Aucun commit ni push.

## Publication du 23 novembre 2026

Autorisation explicite du propriétaire : publier chaque chapitre dès qu’il est prêt. Publication par `publie.sh` après les contrôles et les 64 vues téléphone/ordinateur. Sauvegarde en ligne avant écriture : `sauvegardes/avant_import_20261123-080549.json`. Simulation puis import. Contrôle en lecture seule par `chaine/controle_base.py` et comparaison intégrale : cours, fiche, dix exercices et 25 images distantes identiques aux fichiers validés. Exercice ajouté : 6436. Preuve : `393_controle_publication.json`. Vérification locale toujours reproductible après attribution des identifiants. Aucun commit ni push.
