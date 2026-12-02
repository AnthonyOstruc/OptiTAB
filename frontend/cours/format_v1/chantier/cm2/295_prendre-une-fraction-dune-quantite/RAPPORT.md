# CM2 — 295 : Prendre une fraction d’une quantité

## Refonte du 9 novembre 2026

État : **prêt**, après validation mathématique, navigateur et deux passes de relecture visuelle. Publication réservée à l'orchestrateur.

Intervention locale limitée à cette notion. Conversion initiale faite une seule fois avant `en_cours`. Source fraîche laissée intacte et sauvegardée dans `sauvegardes/295_source_initiale/source_en_ligne/` ; image initiale conservée dans `images_en_ligne/`. Aucune commande Django, aucun import, aucune écriture en base, aucun git, aucune modification hors du dossier 295.

- Cours 296 et fiche 234 entièrement réécrits : situation concrète, partage puis prise de parts, quantité/grandeur et unité, produit comme addition répétée (distinct du calcul d'une partie d'un tout), fractions supérieures à un, relations usuelles, moitiés des huit impairs de 1 à 15, complément, retour à une part pour reconstituer le tout, fraction du reste et changement du tout. Mesures mixtes parenthésées. Liens décimaux détaillés laissés à 296/299. Couverture et sources dans `COUVERTURE.md`.
- **10 exercices distincts, 32 questions** : trois découvertes, trois entraînements, trois problèmes, une synthèse. Identifiants conservés : 3927, 3928, 3931, 3937, 3935, 3939, 3942, 3943, 3945, 3947. Aucun ajout. Onze variantes retirées, avec raisons précises et reprise de leurs compétences dans `exercices_retires.txt`. Chaque question possède méthode, étapes détaillées et résultat encadré ; chaque exercice une erreur fréquente ou une vérification ; solutions courtes.
- **24 figures originales, 24 emplacements** : vingt-quatre jetons avant partage et groupes de huit complétés, bandes de quantités, unités de longueur et répétitions, moitié de longueurs impaires, deux touts proportionnés de 18/36 cartes, retour au tout, douzièmes de cuve, livraisons et stocks successifs, sept rubans, réserve distincte de la consommation. Énoncés sans résultats ajoutés ; réponses complétées en vert. Une ancienne image remplacée, aucune image ancienne conservée dans le contenu final. Les trois planches de nouvelles figures et la planche initiale ont été regardées ; les 24 figures sont également approuvées par la coordination. Aucun chevauchement ni tolérance de compilation.
- `verif_295.py` : **308 contrôles exacts réussis**, comprenant les calculs intermédiaires, opérateurs, produits comme répétitions, moitiés d'impairs, compléments, reconstructions, collections de 24 = 16 + 8, comptage des parts répétées, proportions des deux touts et du stock final, cohérence des supports, structure des 32 corrections et conservation octet pour octet de la source fraîche.

## Contrôles de rendu

`verifier_notion.py --navigateur` : **OK, zéro problème**, journal `295_validation_finale.log`. Contrôle de 64 vues : cours et fiche, dix exercices × trois onglets, téléphone et ordinateur. Aucune formule en erreur, image manquante ou élément trop large.

Captures finales dans `captures_finales/`, journal `295_captures_finales.log`. Première passe : cours entier en quatre tranches, fiche, énoncés et corrigés des exercices 1, 3, 5, 8, 9 et 10. La coordination a également relu le cours entier, la fiche et les corrigés 3935/3943/3947. Une finition demandée dans 3935 : résultats Q1/Q2 et solution courte mis à une moitié par ligne, pour éviter un « m » isolé. Deux résultats de longueur ont aussi été scindés en phrases courtes dans 3931 et 3945. Aucune recompilation des figures n'était nécessaire.

Le capteur local `295_capturer.mjs` reprend celui de 293 : mêmes contrôles, avec l'en-tête d'aperçu rendu statique uniquement pendant les captures afin de ne pas masquer le haut des longues cartes. Aucun outil partagé ni code du site modifié.

Deuxième passe terminée : **51 PNG de captures**, cours et fiche, dix énoncés/corrigés à deux largeurs, plus la solution courte de 3935. Les dernières vues 3935 étapes/solution, 3931 étapes et 3945 étapes ont été regardées après les finitions : chaque moitié figure sur sa ligne et les unités restent avec leur valeur. La coordination a validé les dernières captures 3935 et 3943. Le capteur conclut **« Aucun problème détecté »** sur les 64 vues contrôlées. Fiche sous deux écrans de téléphone ; aucune formule défilante ni coupure dans les vues relues.

Dernière vérification exacte : **308 contrôles réussis** après les finitions. Aucun point en suspens. `etat.json` est passé à `pret`. Aucun import effectué.


### Publication vérifiée — 295

Mis en ligne et relu le 2026-11-09 à 18 h 31 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 24 figures distinctes à 24 emplacements. **141 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `295_integrale_avant_publication_20261109-182954.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 11 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 11}. Journaux : `295_simulation.log`, `295_publication.log`, `295_retrait.log`, `295_relecture_publication.log` et JSON de preuve.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, choix du propriétaire « tout refaire »)

- Avant : cours 6 100 car., corrigés 1 410 car. en moyenne, 0 « À retenir », 32 questions, texte de figure abîmé (« 16 pris +, 8 restants »), descriptions d'images génériques.
- Cours 296 (≈ 14 000 car., 5 figures dont la nouvelle « fraction d'heure » ; partie VI « Résoudre un problème », méthodes schéma en barres, fractions faciles, trois types de questions, deux fractions qui se suivent) ; fiche 234 (2 figures).
- Exercices : mêmes 10 Id ; 8 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout ; 3 figures de corrigé nouvelles (heure en sixièmes, billes, livraisons en barres) ; textes alternatifs précis.
- Contrôles : verif_295 400/0 ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 13 h 56 (sauvegarde avant_import_20261116-135636.json).

## Reprise des schémas — 16/11 22 h 11
- 11 schémas ajoutés : 1 dans le cours (partie VI, le fermier en deux barres : 2/3 de 90 kg puis moitié du reste) et 10 dans les corrigés de la question 4 (3927, 3928, 3931, 3937, 3935, 3939, 3942, 3943, 3945, 3947) : barres partagées avec accolades, bandes bout à bout sur une règle.
- Contrôles : verif_295 400/0 ; controle_pedagogie conforme ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 16/11 à 22 h 11 (sauvegarde avant_import_20261116-221132.json).

## Reprise des schémas — 17/11 21 h 18
179 calculs refaits justes ; 34 figures relues ; 3 erreurs fréquentes en double et 1 point recopié retirés ; 4 vraies erreurs fréquentes ajoutées ; 6 replacées ; 396 contrôles OK

## 01/12 — Transition texte → images (CM2 5/21), en ligne à 17 h 38

- Corrigés des 10 exercices réécrits en entier (transition_295.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice.
- 12 figures nouvelles : 6 dans le cours (deux tiers d'une classe, 3/8 de kilogramme, même fraction de touts différents, cinq quarts de 20 m, moitié et quart de 80, reste de pommes), 6 dans les corrigés (un tiers de 24 jetons, quatre morceaux de 2/3 m, 3/4 de deux lots, farine 600 g, cuve et arrosoirs, feuilles réservées) ; l'image du cours « 3/4 d'heure » reprise au corrigé 3928 Q2.
- Toutes les parts, restes et touts dessinés recalculés (TRX) ; mesures mixtes toujours entre parenthèses.
- Cours réécrit (14 673 → 4 050 car., 12 figures) ; fiche : quatre images (1 234 car.).
- Mesures : 0,75 image/question, 197 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_295.py = verif_295_origine.py (304) + verif_transition_295.py (240) ; MathJax 434 formules, 0 erreur ; aucun exercice retiré.
