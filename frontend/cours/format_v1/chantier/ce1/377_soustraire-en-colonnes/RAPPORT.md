# 377 — Soustraire en colonnes

## Préparation du 22 novembre 2026

Travail du seul agent principal, repris à la suite du 376. Consignes du manuel et modèles 494 à 498 appliqués ; couverture du programme dans `COUVERTURE.md`. Sauvegarde des textes avant refonte dans `377_sauvegarde_avant_refonte_20261122/`.

Cours de 18 900 caractères, cinq parties, objectifs, prérequis, méthodes, exemples, quatre figures et retenir final. Fiche de cinq parties avec une figure et cinq erreurs classiques. Méthode des échanges, conservation de la valeur du départ et traversée des zéros expliquées jusqu’à mille.

Dix exercices de cinq questions dans l’ordre 3 Découverte, 3 Entraînement, 2 Problème et 2 Synthèse. Identifiants 5020–5028 conservés ; 5028 devient Synthèse. Ajout `nouveau-1`, stock de 704 cahiers. Chaque question comporte méthode, deux étapes, résultat et erreur expliquée ; les solutions reprennent exactement les résultats. Corrigé moyen : 6 417 caractères.

25 figures TikZ calculées, avec départ sans réponse dans chaque énoncé et groupes disponibles après échanges puis résultat dans chaque corrigé. Chaque image a été regardée agrandie sur les neuf planches nommées. `verif_377.py` compare les groupes à des valeurs indépendantes, contrôle chaque transfert entre rangs voisins et la conservation de la quantité, puis recalcule toutes les égalités imprimées et les dix trous : **TOUT EST JUSTE : 1 796 contrôles**. Profondeur pédagogique conforme ; assemblage de 25 emplacements ; aucune formule à couper ; structure et navigateur : OK.

Toutes les 64 vues contrôlées sur téléphone 390 px et ordinateur 1 280 px : aucun débordement, formule cassée, dollar brut, image manquante ou bloc en erreur. Relecture visuelle du cours entier, de la fiche entière et des énoncés et corrigés des exercices 1, 5 et 10. Captures dans `377_captures/` ; montages `377_qa_*.png`. Une coquille « première lettre » a été corrigée en « premier chiffre » dans la fiche, puis la fiche a été contrôlée et capturée de nouveau.

## Liste du § 10 — état réel

- [x] Titre conservé, programme officiel couvert et niveau CE1 vérifié ; voir `COUVERTURE.md`.
- [x] Cours ≥ 14 000 caractères, quatre figures, retenir final et renvoi à la fiche.
- [x] Fiche avec une figure et « Les 5 erreurs classiques ».
- [x] Dix exercices, types dans l’ordre, cinq questions chacun.
- [x] Chaque question : méthode, deux étapes, résultat, erreur fréquente.
- [x] Retenir final dans chaque corrigé ; corrigé moyen ≥ 3 000 caractères.
- [x] Figure sans réponse dans chaque énoncé et figure complétée dans chaque corrigé.
- [x] Chaque figure regardée agrandie ; données et conservation des quantités contrôlées.
- [x] `verif_377.py` : TOUT EST JUSTE ; profondeur conforme ; structure et rendu téléphone/ordinateur OK.
- [x] Publication par `publie.sh` autorisée le 22 novembre 2026 ; sauvegarde, simulation, import et contrôle en base exécutés. Les images distantes sont identiques aux fichiers validés. Activation spécifique non requise pour ce chapitre de mathématiques.
- [x] Suivi dans `FILE_CE1.md`, présent rapport et mises à jour au propriétaire.

Suivant : 378 « Multiplier et former des paires ». Aucun commit ni push.

## Publication du 22 novembre 2026

Autorisation explicite du propriétaire : publier chaque chapitre dès qu’il est prêt. Publication par `publie.sh` après les contrôles et les 64 vues téléphone/ordinateur. Sauvegarde en ligne avant écriture : `sauvegardes/avant_import_20261122-115711.json`. Simulation puis import. Contrôle en lecture seule par `chaine/controle_base.py` et comparaison intégrale : cours, fiche, dix exercices et 25 images distantes identiques aux fichiers validés. Exercice ajouté : 6420. Preuve : `377_controle_publication.json`. Vérification locale toujours reproductible après attribution des identifiants. Aucun commit ni push.
