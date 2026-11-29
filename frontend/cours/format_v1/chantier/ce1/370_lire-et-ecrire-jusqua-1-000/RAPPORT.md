# Reprise du 20 novembre 2026 — notion 370

**Notion 370 en ligne et contrôlée le 22 novembre 2026.** Reprise du brouillon autorisée explicitement par le propriétaire. Manuel lu en entier ; structure, corrigés et rigueur des figures examinés dans les modèles 494 à 498.

- Cours réécrit : 17 918 caractères, cinq parties, prérequis, méthodes, exemples et six figures. Fiche réécrite en cinq parties, avec une figure et les cinq erreurs classiques.
- Dix exercices, cinquante questions : trois Découverte, trois Entraînement, deux Problème, deux Synthèse. Chaque question comporte une méthode, deux étapes, un résultat et une erreur expliquée. Dix bilans finaux ; corrigé moyen de 3 312 caractères.
- Identifiants 4957 à 4965 conservés ; ajout local `nouveau-1`. Aucune suppression. Résultats et solutions identiques mot pour mot.
- 29 figures compilées avec le moteur des livres ; quantités et surfaces des pièces calculées. Relecture de chaque image sur les planches nommées, puis nouvelle lecture des deux cartes corrigées après suppression d’un chevauchement. Aucune ancienne image en ligne conservée. L’avertissement de largeur étroite d’une carte initiale correspond à une simple liste de trois nombres, lisible à sa taille naturelle.
- `verif_370.py`, assemblé avec `chaine/creer_verif.py` : **TOUT EST JUSTE : 869 contrôles**. `controle_pedagogie.py` : **profondeur pédagogique conforme**. Assemblage : 29 emplacements ; aucune formule trop large ; `verifier_notion.py --navigateur` : OK.
- Contrôle de toutes les vues sur téléphone 390 px et ordinateur 1 280 px : aucun débordement, aucune formule en erreur et aucune image manquante. Relecture visuelle du cours entier, de la fiche et des exercices 1, 5 et 10, ainsi que des énoncés 1, 2, 5 et 10. Captures dans `370_captures/`, montages de relecture `370_qa_*.png`. Espaces insécables ajoutées pour empêcher la coupure de 1 000.
- Sauvegarde locale avant réécriture : `370_sauvegarde_avant_refonte_20261120/`. Aucune commande Django, aucune écriture en base ou stockage distant, aucune publication, aucun commit ni push.

## Liste du § 10 — état réel

- [x] Titre de la notion conservé ; objectifs officiels concernés et niveau CE1 vérifiés ; détail dans `COUVERTURE.md`.
- [x] Cours ≥ 14 000 caractères, six figures, retenir final et renvoi à la fiche.
- [x] Fiche avec une figure et « Les 5 erreurs classiques ».
- [x] Dix exercices dans l’ordre attendu, cinq questions chacun.
- [x] Chaque question : méthode, deux étapes, résultat, erreur fréquente.
- [x] Retenir dans chaque corrigé ; corrigé moyen ≥ 3 000 caractères.
- [x] Figure dans chaque énoncé, sans solution révélée ; figure complétée dans chaque corrigé.
- [x] Chaque figure regardée en taille lisible ; géométrie et quantités contrôlées avec les données du texte.
- [x] Vérification : « TOUT EST JUSTE » ; profondeur : « conforme » ; structure et téléphone : OK.
- [x] Publication par `publie.sh` autorisée le 22 novembre 2026 ; sauvegarde, simulation, import et contrôle en base exécutés. Les images distantes sont identiques aux fichiers validés. Activation spécifique non requise pour ce chapitre de mathématiques.
- [x] Suivi local dans `FILE_CE1.md`, présent rapport et compte rendu au propriétaire.

Le statut est désormais `importe` : la publication a été autorisée et contrôlée le 22 novembre 2026.

Suivant dans la file : 371 « Décomposer et échanger ».

## Publication du 22 novembre 2026

Autorisation explicite du propriétaire : publier chaque chapitre dès qu’il est prêt. Publication par `publie.sh` après les contrôles et les 64 vues téléphone/ordinateur. Sauvegarde en ligne avant écriture : `sauvegardes/avant_import_20261122-114336.json`. Simulation puis import. Contrôle en lecture seule par `chaine/controle_base.py` et comparaison intégrale : cours, fiche, dix exercices et 29 images distantes identiques aux fichiers validés. Exercice ajouté : 6413. Preuve : `370_controle_publication.json`. Vérification locale toujours reproductible après attribution des identifiants. Aucun commit ni push.
