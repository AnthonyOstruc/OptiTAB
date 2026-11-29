# Préparation locale — 20 novembre 2026

**Notion 375 en ligne et contrôlée le 22 novembre 2026.** Travail effectué seul dans la poursuite autonome du CE1.

- Cours réécrit : 18 959 caractères, cinq parties, cinq figures, prérequis et retenir final. Fiche : quatre sections, une figure et les cinq erreurs classiques.
- Dix exercices de cinq questions : 3 Découverte, 3 Entraînement, 2 Problème, 2 Synthèse. Id 5002–5010 conservés, ajout local `nouveau-1`. Méthode, deux étapes, résultat et erreur expliquée pour chaque question. Dix retenir ; corrigé moyen 4 776 caractères. Résultats et solutions identiques.
- Alignement à droite, valeur des retenues, absence de retenue, reports de deux dizaines et de deux centaines, zéros et passage à mille détaillés. Les sous-totaux dans les additions de trois nombres sont explicités. Les compléments passent par des dizaines et centaines repères ; les sommes voisines sont recalculées en colonnes puis contrôlées.
- 26 figures TikZ calculées : chiffres alignés, retenues au-dessus de leur colonne d’arrivée, résultats complétés en vert. Chaque figure regardée agrandie. Énoncés sans réponse ni retenue révélée. La légende des reports est retirée des calculs sans report.
- Chaîne utilisée : `creer_verif.py`, `assembler.py`, `coupe_formules.py`, `planche_noms.py`, `pret.py`. **TOUT EST JUSTE : 1 665 contrôles**. Profondeur conforme, syntaxe et images OK, aucune formule trop large. Chaque égalité et chaque complément recalculés ; toutes les colonnes, coordonnées et retenues des figures comparées aux données du texte.
- Toutes les vues téléphone 390 px et ordinateur 1 280 px contrôlées : aucun débordement, aucune formule cassée, aucune image manquante. Cours entier, fiche et énoncés/corrigés 1, 5 et 10 relus visuellement. Les corrections de langage, les compléments et les figures sans retenue ont été revus dans les captures finales. Captures `375_captures/`, montages `375_qa_*.png`.
- Sauvegarde locale `375_sauvegarde_avant_refonte_20261120/`. Source exportée inchangée. Aucune commande Django, écriture distante, publication, commit ou push.

## Liste du § 10

- [x] Titre conservé, programme officiel couvert et niveau CE1 vérifié dans `COUVERTURE.md`.
- [x] Cours ≥ 14 000 caractères, cinq figures, retenir final avec renvoi à la fiche.
- [x] Fiche avec une figure et « Les 5 erreurs classiques ».
- [x] Dix exercices dans l’ordre attendu, cinq questions chacun.
- [x] Chaque question : méthode, deux étapes, résultat, erreur fréquente.
- [x] Retenir à la fin de chaque corrigé ; corrigé moyen ≥ 3 000 caractères.
- [x] Figure d’énoncé sans réponse révélée ; figure de corrigé complétée.
- [x] Chaque figure regardée ; données, alignements, chiffres et reports recalculés.
- [x] Vérification juste, profondeur conforme ; structure et téléphone sans défaut détecté.
- [x] Publication par `publie.sh` autorisée le 22 novembre 2026 ; sauvegarde, simulation, import et contrôle en base exécutés. Les images distantes sont identiques aux fichiers validés. Activation spécifique non requise pour ce chapitre de mathématiques.
- [x] Suivi local dans `FILE_CE1.md`, présent rapport et point d’avancement au propriétaire.

Le statut est désormais `importe` : la publication a été autorisée et contrôlée le 22 novembre 2026.

## Publication du 22 novembre 2026

Autorisation explicite du propriétaire : publier chaque chapitre dès qu’il est prêt. Publication par `publie.sh` après les contrôles et les 64 vues téléphone/ordinateur. Sauvegarde en ligne avant écriture : `sauvegardes/avant_import_20261122-115324.json`. Simulation puis import. Contrôle en lecture seule par `chaine/controle_base.py` et comparaison intégrale : cours, fiche, dix exercices et 26 images distantes identiques aux fichiers validés. Exercice ajouté : 6418. Preuve : `375_controle_publication.json`. Vérification locale toujours reproductible après attribution des identifiants. Aucun commit ni push.
