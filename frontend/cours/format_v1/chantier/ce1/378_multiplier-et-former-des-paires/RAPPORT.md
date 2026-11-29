# 378 — Multiplier et former des paires

## Préparation du 22 novembre 2026

Travail du seul agent principal, conformément au manuel relu en entier. Programme CE1 vérifié sur la source officielle ; correspondance dans `COUVERTURE.md`. Copie des sources et des textes avant réécriture : `378_sauvegarde_avant_refonte_20261122/`.

Cours de 17 522 caractères, cinq parties, objectifs, prérequis, méthodes, exemples, cinq figures et retenir final. Fiche de cinq parties, une figure et cinq erreurs classiques. Les groupes égaux précèdent l’écriture du produit ; les rectangles expliquent l’échange des facteurs ; zéro, un, les paires et les suites de nombres pairs sont reliés à des collections.

Dix exercices de cinq questions : 3 Découverte, 3 Entraînement, 2 Problème et 2 Synthèse. Identifiants 5029–5037 conservés ; 5037 devient Synthèse. Ajout `nouveau-1`, huit sachets de deux bracelets. Chaque question contient méthode, deux étapes, résultat et erreur expliquée ; solutions identiques aux résultats. Corrigé moyen : 4 557 caractères.

26 figures TikZ calculées et compilées, toutes regardées agrandies sur neuf planches nommées ; les deux figures de l’exercice 6 ont été relues séparément après correction de l’accord « 1 groupe ». Comptage effectif des points, unicité des positions, taille de chaque groupe et deux objets par contour de paire vérifiés. Les énoncés ne donnent ni produit ni total ; les paires de dix-sept objets et les termes intermédiaires de la suite restent à chercher. Les corrigés sont complétés en vert.

`verif_378.py`, assemblé par `chaine/creer_verif.py` : **TOUT EST JUSTE : 1 292 contrôles**. Toutes les égalités imprimées, les sept produits à trou, les paires, les classements, la suite et les variations d’un groupe sont recalculés. `controle_pedagogie.py` : profondeur conforme. Assemblage : 26 emplacements. Aucune formule à couper. `verifier_notion.py --navigateur` : OK.

Toutes les 64 vues téléphone 390 px et ordinateur 1 280 px : aucun débordement, formule en erreur, dollar brut, image manquante ou bloc en erreur. Relecture visuelle du cours entier, de la fiche entière et des énoncés/corrigés des exercices 1, 5 et 10 ; captures dans `378_captures/`, montages `378_qa_*.png`.

## Liste du § 10 — état réel

- [x] Titre du catalogue conservé ; programme officiel et niveau CE1 vérifiés.
- [x] Cours ≥ 14 000 caractères, cinq figures, retenir final et renvoi à la fiche.
- [x] Fiche avec une figure et « Les 5 erreurs classiques ».
- [x] Dix exercices, types dans l’ordre, cinq questions chacun.
- [x] Chaque question : méthode, deux étapes, résultat, erreur fréquente.
- [x] Retenir final ; corrigé moyen ≥ 3 000 caractères.
- [x] Schéma sans réponse dans chaque énoncé et complété dans chaque corrigé.
- [x] Chaque schéma regardé agrandi ; données, points et groupes contrôlés.
- [x] Vérification : TOUT EST JUSTE ; profondeur conforme ; structure et rendu téléphone/ordinateur OK.
- [x] Publication par `publie.sh` autorisée le 22 novembre 2026 ; sauvegarde, simulation, import et contrôle en base exécutés. Les images distantes sont identiques aux fichiers validés. Activation spécifique non requise pour ce chapitre de mathématiques.
- [x] Suivi dans `FILE_CE1.md`, présent rapport et mises à jour au propriétaire.

Suivant : 379 « Construire les premières tables ». Aucun commit ni push.

## Publication du 22 novembre 2026

Autorisation explicite du propriétaire : publier chaque chapitre dès qu’il est prêt. Publication par `publie.sh` après les contrôles et les 64 vues téléphone/ordinateur. Sauvegarde en ligne avant écriture : `sauvegardes/avant_import_20261122-123935.json`. Simulation puis import. Contrôle en lecture seule par `chaine/controle_base.py` et comparaison intégrale : cours, fiche, dix exercices et 26 images distantes identiques aux fichiers validés. Exercice ajouté : 6421. Preuve : `378_controle_publication.json`. Vérification locale toujours reproductible après attribution des identifiants. Aucun commit ni push.
