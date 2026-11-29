# CM2 — 293 : Les fractions, du tout au nombre

## Refonte du 9 novembre 2026

Intervention locale limitée à cette notion. Source fraîche conservée en lecture seule, copie dans `sauvegardes/293_source_initiale/source_en_ligne/`, quatre images d'origine conservées dans `images_en_ligne/`. Conversion initiale exécutée une fois avant `en_cours`. Aucun git, aucune commande Django, aucun accès en écriture à la base, aucun import. Rien modifié dans les chantiers 6e ou MPSI ni dans les outils partagés.

- Cours 294 et fiche 232 entièrement réécrits : situation de partage, parts égales, unité explicite, numérateur et dénominateur, lecture en lettres, fractions supérieures à un, fractions entières, décomposition et recomposition, encadrement par deux entiers consécutifs, lecture et placement sur demi-droite, fenêtres décalées et mesure de longueur. Fiche inférieure à deux écrans de téléphone. Références officielles et limites des notions 294/295/296 dans `COUVERTURE.md`.
- **10 exercices distincts, 31 questions** : 3 découvertes, 3 entraînements, 3 problèmes, 1 synthèse. Identifiants conservés : 3885, 3886, 3889, 3892, 3893, 3895, 3891, 3899, 3903, 3901. Aucun nouvel identifiant. Onze variantes redondantes retirées avec raisons dans `exercices_retires.txt`. Chaque question a sa méthode, ses étapes détaillées et son résultat encadré ; chaque exercice comporte une vérification ou une erreur fréquente ; solutions courtes.
- **28 figures originales à 28 emplacements**, style livre : bandes fractionnées, unités identiques au-delà de un, comparaison d'unités de longueurs différentes, droites en quarts/sixièmes/huitièmes/cinquièmes, portions sans zéro, mesures avec reports, mosaïques. Énoncés sans réponse ajoutée ; réponses en vert dans les corrigés. Aucun ancien schéma conservé dans le contenu final. Trois anciennes positions remplacées ; une ancienne image sur exercice retiré n'est plus appelée. Compilation **28/28**, sans tolérance, aucun chevauchement signalé. Les quatre planches ont été regardées ; relecture indépendante des planches par la coordination.
- `verif_293.py` : **283 contrôles exacts réussis**. Décompositions et recompositions, fractions entières, encadrements, égalités numériques des cours et corrigés, longueurs et rapports d'unités, coordonnées des droites, nombre exact de parts/carreaux colorés, structure des 31 corrections, dix identifiants conservés et onze retirés, sources initiales identiques à leur copie de sauvegarde.
- `verifier_notion.py --navigateur` : **OK, zéro problème**, après compilation complète. Journal : `293_validation_finale.log`. Contrôles téléphone et ordinateur des cours, fiche et dix exercices × trois onglets, soit **64 vues**.

## Relecture visuelle

Captures finales dans `captures_finales/`, journal `293_captures_finales.log`. Copie locale du capteur du pilote 291 (`293_capturer.mjs`) : mêmes contrôles et captures ; l'en-tête d'aperçu est rendu statique uniquement pendant la capture pour éviter qu'il masque le haut des longues cartes. Aucun outil partagé modifié.

Première passe : cours entier en quatre tranches, fiche, énoncés des exercices 3, 4, 7, 8, 9 et 10. Lecture des 28 figures sur les quatre planches. Correction d'une coquille de dénombrement dans l'énoncé 3892 ; titre 3886 changé pour ne pas annoncer la réponse de sa première question. Deuxième passe finale : cours, fiche et énoncés/corrigés des exercices représentatifs (graduations, unité, mesure, mosaïque, portion décalée et synthèse). Aucun débordement ni formule défilante, aucune image illisible ou étiquette posée sur un trait dans les vues relues.

Une première vérification lancée avant la fin de compilation avait signalé les deux dernières mosaïques absentes ; ces contrôles prématurés ont été remplacés par la validation finale complète. Aucun problème de fond ou point en suspens. Publication réservée à l'orchestrateur, avec sauvegarde et simulation.


### Publication vérifiée — 293

Mis en ligne et relu le 2026-11-09 à 11 h 59 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 28 figures distinctes à 28 emplacements. **153 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `293_integrale_avant_publication_20261109-115813.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 11 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 11, 'curriculum.ExerciceImage': 1}. Journaux : `293_simulation.log`, `293_publication.log`, `293_retrait.log`, `293_relecture_publication.log` et JSON de preuve.
