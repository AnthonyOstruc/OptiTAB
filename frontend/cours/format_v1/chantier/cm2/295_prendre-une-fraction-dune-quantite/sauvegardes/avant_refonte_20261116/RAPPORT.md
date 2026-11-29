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
