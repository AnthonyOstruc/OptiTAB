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

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, choix du propriétaire « tout refaire »)

- Avant : cours 6 900 car., corrigés 1 370 car. en moyenne, 0 « À retenir », 9 exercices à 3 questions, descriptions d'images génériques.
- Cours 294 (≈ 14 300 car., 7 figures dont 2 nouvelles : comparer à 1, fraction égale à un entier ; section VII « trois façons de voir une fraction ») ; fiche 232 (2 figures).
- Exercices : mêmes 10 Id ; question 4 ajoutée à 9 exercices ; « À retenir », erreurs fréquentes et points méthode dans chaque exercice ; 2 figures de corrigé nouvelles (partie blanche de A, rangement de trois fractions) ; rubans réespacés ; textes alternatifs précis.
- Contrôles : verif_293 396/0 ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 12 h 56 (sauvegarde avant_import_20261116-125614.json).

## Reprise des schémas — 16/11 22 h 03
- 11 schémas ajoutés : 3 dans le cours (26/7 = 3 + 5/7 en bandes, encadrement 3 < 26/7 < 4 sur la demi-droite, les trois rôles de 7/4) et 8 dans les corrigés de la question 4 (3886, 3889, 3892, 3893, 3891, 3899, 3903, 3901).
- verif_293 : références des anciens Id et de la source initiale adaptées (copie en ligne rafraîchie à chaque import).
- Contrôles : verif_293 396/0 ; controle_pedagogie conforme ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 16/11 à 22 h 03 (sauvegarde avant_import_20261116-220318.json).

## Reprise des schémas — 17/11 21 h 14
170 calculs refaits justes ; 33 figures relues (bandes, graduations, mosaïques) ; titre qui touchait la bande remonté (3891) ; « Association juste » corrigé en « Égalité juste » ; 2 points répétés et 4 erreurs fréquentes en double retirés ; 6 replacées ; 395 contrôles OK

## 01/12 — Transition texte → images (CM2 3/21), en ligne à 17 h 23

- Corrigés des 10 exercices réécrits en entier (transition_293.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice.
- 10 figures nouvelles : 2 dans le cours (comparer à même dénominateur et à même numérateur ; pizza en huitièmes et tablette en douzièmes), 2 dans les énoncés (bandes-unités vides en sixièmes, douzièmes, huitièmes, quinzièmes ; demi-droite de 0 à 5 et les trois fractions à encadrer), 6 dans les corrigés (5/4 en bandes, 29/6 = 4 + 5/6, 18/6 = 3, 23/8 entre 2 et 3, 36/12 sur 3, un huitième de kilomètre).
- Fractions dessinées recalculées en fractions exactes (TRX) ; les erreurs fréquentes n'écrivent plus d'égalité fausse.
- Cours réécrit (14 728 → 4 206 car., 12 figures) ; fiche : quatre images (1 190 car.).
- Mesures : 0,75 image/question, 221 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_293.py = verif_293_origine.py (286) + verif_transition_293.py (239) ; MathJax 401 formules, 0 erreur ; aucun exercice retiré.
