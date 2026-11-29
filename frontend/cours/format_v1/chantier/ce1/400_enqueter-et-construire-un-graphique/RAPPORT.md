# 400 — Enquêter et construire un graphique

Travail du seul agent principal le 23 novembre 2026. Manuel et modèles appliqués. Source réexportée en lecture seule et sauvegardée dans `400_sauvegarde_avant_refonte_20261123/`. Programme et périmètre dans `COUVERTURE.md`.

Cours de 19 300 caractères en cinq parties avec quatre figures : question, recueil unique, effectifs, tableau, barres graduées de un en un, comparaisons et contrôles. Retenir et renvoi à la fiche. Fiche avec une figure et cinq erreurs classiques. Les groupes personnels sont distingués des exemples imposés ; l’ajout de la treizième réponse de l’exercice 5232 est explicitement séparé des douze réponses initiales. Effectif nul, égalité et portée limitée des conclusions sont traités.

Dix exercices de cinq questions : trois Découverte, trois Entraînement, deux Problème et deux Synthèse. Identifiants 5227–5235 conservés dans l’ordre pédagogique de la source ; 5233 devient Synthèse ; ajout « Zéro réponse et égalité ». Cinquante méthodes, cent étapes, cinquante erreurs expliquées, dix retenir ; corrigé moyen de 4 681 caractères. Résultats et solutions, y compris les tableaux multilignes, sont identiques.

25 figures TikZ compilées sans refus ni avertissement, toutes regardées agrandies sur neuf planches. Catégories et données définies une seule fois, graduation un par un et zéro commun, mêmes largeurs et hauteurs exactes. Les énoncés proposent tableaux ou graphiques à compléter, sans afficher les effectifs cherchés. Les corrections affichent les hauteurs en vert ; l’exercice 5232 montre la mise à jour cinq, trois, cinq après sa dernière question. Le zéro Vélo n’est représenté par aucune case inventée.

`verif_400.py` : **TOUT EST JUSTE : 916 contrôles**. Liste brute recomptée, cinquante réponses indépendantes, toutes les égalités du texte recalculées, totaux, écarts, égalités, ajout d’une réponse, graduations et rectangles effectivement tracés vérifiés. Profondeur conforme, aucune formule trop large, 25 emplacements assemblés et structure OK. Les 64 vues téléphone/ordinateur sont conformes. Cours et fiche entiers, énoncés et corrigés des exercices 1, 5 et 10 relus visuellement. Preuves : `400_captures/`, `400_qa_*.png` et neuf planches. Une formulation grammaticale du premier paragraphe a été corrigée à la relecture.

## Liste du § 10 — état réel

- [x] Titre du catalogue conservé ; programme officiel et niveau CE1 vérifiés.
- [x] Cours ≥ 14 000 caractères, quatre figures, retenir final et renvoi à la fiche.
- [x] Fiche avec une figure et « Les 5 erreurs classiques ».
- [x] Dix exercices, types dans l’ordre, cinq questions chacun.
- [x] Chaque question : méthode, deux étapes, résultat, erreur fréquente.
- [x] Retenir final dans chaque corrigé ; corrigé moyen ≥ 3 000 caractères.
- [x] Schéma avec les données seules dans chaque énoncé, complété dans chaque corrigé.
- [x] Chaque schéma regardé agrandi ; données, hauteurs, graduations et positions contrôlées.
- [x] Vérification : TOUT EST JUSTE ; profondeur conforme ; structure et rendu téléphone/ordinateur OK.
- [x] Publication par `publie.sh` autorisée le 22 novembre 2026 ; sauvegarde, simulation, import et contrôle en base exécutés. Les images distantes sont identiques aux fichiers validés. Activation spécifique non requise pour ce chapitre de mathématiques.
- [x] Rapport rédigé ; suivi et compte rendu actualisés à la publication.

Suivant : 401 « Lire les tableaux et les graphiques ». Aucun commit ni push.

## Publication du 23 novembre 2026

Autorisation explicite du propriétaire : publier chaque chapitre dès qu’il est prêt. Publication par `publie.sh` après les contrôles et les 64 vues téléphone/ordinateur. Sauvegarde en ligne avant écriture : `sauvegardes/avant_import_20261123-093725.json`. Simulation puis import. Contrôle en lecture seule par `chaine/controle_base.py` et comparaison intégrale : cours, fiche, dix exercices et 25 images distantes identiques aux fichiers validés. Exercice ajouté : 6491. Preuve : `400_controle_publication.json`. Vérification locale toujours reproductible après attribution des identifiants. Aucun commit ni push.
