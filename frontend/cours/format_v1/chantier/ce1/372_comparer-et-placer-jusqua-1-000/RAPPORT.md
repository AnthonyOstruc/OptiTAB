# Préparation locale — 20 novembre 2026

**Notion 372 en ligne et contrôlée le 22 novembre 2026.** Poursuite autonome après le 371, seul, sans demande d’accord intermédiaire.

- Cours réécrit : 18 191 caractères, cinq parties, quatre figures, prérequis et retenir final. Fiche réécrite : cinq parties, une figure et cinq erreurs classiques.
- Dix exercices, cinquante questions : trois Découverte, trois Entraînement, deux Problème, deux Synthèse. Chaque question : méthode, deux étapes, résultat et erreur expliquée. Dix bilans ; corrigé moyen de 3 081 caractères. Résultats et solutions identiques mot pour mot.
- Id 4975–4983 conservés ; ajout local `nouveau-1`. Aucune suppression. La conversion initiale avait abîmé la première comparaison de 4976 : les trois relations correctes sont rétablies et contrôlées. La notion de voisin dans une liste est distinguée du prédécesseur dans la suite entière. Les insertions restent sur cinq cartes.
- 25 figures TikZ nouvelles : positions calculées depuis les bornes et le pas, intervalles réguliers, distances à l’échelle. Toutes relues ; étiquettes alternées pour éviter les contacts. Les figures d’énoncé ne révèlent pas les valeurs inconnues ou les signes demandés. Le zoom des distances autour de 568 est placé dans le corrigé de la question où il sert.
- Chaîne utilisée : `creer_verif.py`, `assembler.py`, `coupe_formules.py`, `planche_noms.py`, `pret.py`. **TOUT EST JUSTE : 948 contrôles**. Profondeur pédagogique conforme ; syntaxe et images OK ; aucune formule trop large.
- Toutes les vues téléphone 390 px et ordinateur 1 280 px contrôlées : aucun débordement, aucune formule en erreur, aucune image manquante. Cours entier, fiche et énoncés/corrigés 1, 5 et 10 relus visuellement ; exercice 3 contrôlé de nouveau après adaptation à cinq cartes. Captures : `372_captures/`, montages `372_qa_*.png`.
- Sauvegarde locale : `372_sauvegarde_avant_refonte_20261120/`. Source exportée inchangée. Aucun accès Django, aucune publication, écriture distante, commit ou push.

## Liste du § 10

- [x] Titre de la notion conservé ; capacités officielles et niveau CE1 contrôlés dans `COUVERTURE.md`.
- [x] Cours ≥ 14 000 caractères, quatre figures et retenir final avec renvoi à la fiche.
- [x] Fiche avec une figure et « Les 5 erreurs classiques ».
- [x] Dix exercices dans l’ordre attendu, cinq questions chacun.
- [x] Chaque question : méthode, deux étapes, résultat, erreur fréquente.
- [x] Retenir à la fin de chaque corrigé ; corrigé moyen ≥ 3 000 caractères.
- [x] Figure d’énoncé sans réponse révélée et figure de corrigé complétée.
- [x] Chaque figure regardée ; données, positions et distances calculées et contrôlées.
- [x] Vérification juste, profondeur conforme ; structure et téléphone sans défaut détecté.
- [x] Publication par `publie.sh` autorisée le 22 novembre 2026 ; sauvegarde, simulation, import et contrôle en base exécutés. Les images distantes sont identiques aux fichiers validés. Activation spécifique non requise pour ce chapitre de mathématiques.
- [x] Suivi local dans `FILE_CE1.md`, présent rapport et point d’avancement au propriétaire.

Le statut est désormais `importe` : la publication a été autorisée et contrôlée le 22 novembre 2026.

## Publication du 22 novembre 2026

Autorisation explicite du propriétaire : publier chaque chapitre dès qu’il est prêt. Publication par `publie.sh` après les contrôles et les 64 vues téléphone/ordinateur. Sauvegarde en ligne avant écriture : `sauvegardes/avant_import_20261122-114915.json`. Simulation puis import. Contrôle en lecture seule par `chaine/controle_base.py` et comparaison intégrale : cours, fiche, dix exercices et 25 images distantes identiques aux fichiers validés. Exercice ajouté : 6415. Preuve : `372_controle_publication.json`. Vérification locale toujours reproductible après attribution des identifiants. Aucun commit ni push.
