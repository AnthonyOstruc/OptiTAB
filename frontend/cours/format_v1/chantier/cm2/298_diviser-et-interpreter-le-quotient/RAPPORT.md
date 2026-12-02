# CM2 — 298 Diviser et interpréter le quotient

## Refonte dix exercices — 10 novembre 2026

**État : prêt pour relecture et publication par l'orchestrateur.** Aucun import ni accès à Django ou à la base. Source exportée et sauvegarde initiale conservées intégralement. Reprise du brouillon du 9 novembre, sans nouvelle conversion.

Cours réécrit depuis des situations de jetons, de boîtes et de ruban ; fiche courte avec les deux contrôles, les échanges et les décisions à prendre. La division euclidienne est une consolidation ; la nouveauté CM2 est le partage décimal d'un entier par un entier à un chiffre. Arrêt dès le reste nul, au dixième ou au centième. L'unité et le sens du reste sont explicités avant de poursuivre les partages.

**Dix exercices, vingt-six questions**, de la découverte à la synthèse. Identifiants conservés : 3990,3991,3993,3997,4002,4000,4006,4007,4010,4004. Chaque question possède méthode, étapes détaillées et résultat ; chaque exercice ajoute une erreur fréquente et une solution courte. Onze retraits motivés dans `exercices_retires.txt` : dividendes décimaux attribués à 299 ou variantes remplacées par une tâche plus complète. Aucun nouvel identifiant.

Principales améliorations : sens du partage/groupement ; zéro interne ; estimation ; diagnostic d'égalités et de restes invalides ; reconstitution d'une potence à dividende de cinq chiffres ; quotient exact au dixième dans 4007 pour éviter la répétition des partages par quatre ; choix du contenant supplémentaire ; distinction tickets indivisibles/euros partageables ; synthèse équipes/places/volume.

**Figures : 21**, soit une ancienne figure refaite et vingt ajoutées ; aucune conservée, aucune retirée sans remplacement. Trois figures de cours et neuf paires énoncé/corrigé. Potences françaises alignées, virgules entre les colonnes, pas des chiffres constant jusque dans les calculs intermédiaires. Dessins en vert au corrigé ; aucun résultat ou calcul intermédiaire dans les énoncés. Largeurs 419 à 756 px. Tous les PNG ont été regardés ; trois planches finales et les figures complexes en pleine taille. La synthèse utilise de vrais dessins (équipes, sièges, distributeurs), et non une image de texte.

**Contrôles terminés :**

- `verif_298.py` : 377 contrôles exacts, dont chaque étape de potence, les quantités dessinées, les quatre niveaux des distributeurs, l'alignement, les identifiants, les 26 corrections et l'intégrité de `source_en_ligne`.
- Compilation via `figures_livre.py --jobs 2`, verrous partagés respectés : 21 figures valides ; finition ciblée 10/10, sans avertissement ni tolérance.
- `verifier_notion.py --navigateur` : OK, zéro problème.
- Captures finales : 47 vues téléphone/ordinateur, contrôle automatique « Aucun problème détecté ». Téléphone 390 px : cours intégral, fiche et dix exercices (énoncé/étapes) relus en une passe, sans chevauchement ni coupure. En-tête local `.ap-top` statique. Mesures et unités inséparables dans les textes.

Programme et couverture détaillés dans `COUVERTURE.md`, avec les liens BO 2025 et Éduscol vérifiés le 10 novembre 2026. Aucun point bloquant restant.


### Publication vérifiée — 298

Mis en ligne et relu le 2026-11-10 à 09 h 24 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 21 figures distinctes à 21 emplacements. **132 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `298_integrale_avant_publication_20261110-092257.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 11 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 11}. Journaux : `298_simulation.log`, `298_publication.log`, `298_retrait.log`, `298_relecture_publication.log` et JSON de preuve.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, choix du propriétaire « tout refaire »)

- Avant : cours ≈ 7 000 car., corrigés 1 420 car. en moyenne, 0 « À retenir », 25 questions (tous les exercices sous 4 questions), fiche sans figure.
- Cours 299 (≈ 14 000 car., 4 figures dont la nouvelle droite des multiples de 4 ; méthodes potence pas à pas, nombre de chiffres du quotient, problèmes de division, interprétation du reste) ; fiche 237 (2 figures).
- Exercices : mêmes 10 Id ; 15 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout ; figure de corrigé nouvelle pour 4002 (507 entre 504 et 512).
- Contrôles : verif_298 526/0 ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 14 h 23 (sauvegarde avant_import_20261116-142351.json).

## Reprise des schémas — 16/11 22 h 26
- 11 schémas ajoutés : 1 dans le cours (partie IV, les six minibus pour 45 élèves) et 10 dans les corrigés de la question 4 (3990, 3991, 3993, 3997, 4002, 4000, 4006, 4007, 4010, 4004) : paquets, multiples sur une droite, parts égales, potence, rectangle de produit, ruban, distributeurs.
- verif_298 : 34 figures, valeurs et potence vérifiées.
- Contrôles : verif_298 539/0 ; controle_pedagogie conforme ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 16/11 à 22 h 26 (sauvegarde avant_import_20261116-222641.json).

## Reprise des schémas — 17/11 21 h 25
247 calculs refaits justes (l'égalité fausse de 4002 est volontaire : on demande de la vérifier) ; 33 figures relues (potences refaites à la main) ; « proche du double » corrigé en « exactement le double » (3997) ; vérification inutile retirée (4006) ; 2 doublons retirés, 1 erreur fréquente ajoutée ; 7 replacées ; 540 contrôles OK

## 01/12 — Transition texte → images (CM2 8/21), en ligne à 18 h 03

- Corrigés des 10 exercices réécrits en entier (transition_298.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice.
- 18 figures nouvelles : 7 dans le cours (paquets de 5, mots de la division, ordre de grandeur, potence 75 ÷ 4 = 18,75, zéro au quotient 816 ÷ 4, contrôle 6 × 209 + 4, trois réponses pour 83 ÷ 6), 1 dans l'énoncé 4002 (les trois propositions), 10 dans les corrigés (partage de 23, quotient de Léa, ruban de 27 m, ordre de grandeur, tableau des propositions, encadrement de 12 345, dernier pack, rubans de 10 m, cagnotte, tables du stage).
- Quotients, restes et produits recalculés (TRX) ; verif_298_origine lit désormais la correspondance publiée (figures/correspondance.json) et ne compte que les figures « 298_ ».
- Cours réécrit (14 568 → environ 4 000 car., 12 figures) ; fiche : quatre images.
- Mesures : 0,75 image/question, 186 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_298.py = verif_298_origine.py (395) + verif_transition_298.py (245) ; MathJax 409 formules, 0 erreur ; aucun exercice retiré.
