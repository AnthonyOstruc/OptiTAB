# 336 — Additionner en colonnes

## Refonte du 14 novembre 2026

Agent principal seul, après publication vérifiée de 335. Source exportée en lecture seule puis sauvegardée dans `336_source_initiale/source_en_ligne` avant conversion unique. Objectifs mal fermés remplacés par un cours complet ; fiche renommée comme la notion. Neuf identifiants conservés, remis dans l'ordre pédagogique, 27 questions réécrites avec méthodes, raisonnement, résultat et erreur fréquente. Les variantes répétitives sur les seules unités et la décomposition sont remplacées par des tâches complémentaires ; aucun retrait ni création.

Cours : sens et mots terme/somme, alignement, retenue représentée par du matériel, échanges de droite à gauche, trois termes et retenue de 2, estimation et choix mental. Exemples distincts des exercices. Les zéros, le passage à 10 000, l'encadrement, le regroupement, deux problèmes et une synthèse de mauvais alignement sont explicitement travaillés. Espaces insécables entre milliers dès la rédaction.

26 figures natives prévues : cinq du cours, une de fiche, deux par exercice, plus deux pour les secondes additions 9 000 + 1 000 et 4 253 + 747. Quatre anciennes images remplacées et vingt-deux ajoutées. Supports d'énoncé sans réponse ; retenues et résultats verts dans les corrigés. Les chiffres sont en 18 points pour rester lisibles sur téléphone. Le brouillon de Noé est volontairement faux et bleu dans l'énoncé, corrigé et vert ensuite. Source de rédaction initiale conservée comme historique ; les fichiers finaux priment, notamment la précision de l'encadrement de l'exercice 4637. Contrôles et relecture en cours, non publié.

## Validation avant publication

26/26 figures produites sans échec, trois planches complètes regardées. `verif_336.py` : **982 contrôles réussis**, dont **81 calculs extraits** des phrases et formules. Vérification des chiffres et retenues effectivement dessinés, de chaque somme et colonne, du matériel treize unités et de la proportion des barres de bibliothèque ; sources exportées inchangées et neuf identifiants conservés.

`336_verification.log` : format + navigateur OK. `336_captures.log` : **58 vues téléphone et ordinateur, aucun problème détecté**. Relecture visuelle des trois parties du cours, de la fiche, des neuf énoncés et corrigés détaillés ainsi que des solutions du premier et dernier exercice : chiffres lisibles, retenues correctement placées, résultats verts, aucun chevauchement ni débordement observé. Les longues captures des corrigés 3, 5 et 7 sont découpées localement pour une lecture à taille réelle. Aucun changement de contenu nécessaire après ces contrôles. Chapitre prêt à publier, avec sauvegarde intégrale et simulation préalables.


### Publication vérifiée — 336

Mis en ligne et relu le 2026-11-14 à 09 h 31 (Paris). 1 cours, 1 fiche(s), 9 exercices ; 26 figures distinctes à 26 emplacements. **141 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `336_integrale_avant_publication_20261114-092829.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 0 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {}. Journaux : `336_simulation.log`, `336_publication.log`, `336_retrait.log`, `336_relecture_publication.log` et JSON de preuve.

## Reprise des schémas — 17/11 19 h 20
Cours 4 245 → 14 000+ car. (partie VI « Les additions dans les problèmes ») ; 9 questions 4 posées avec schéma (36 questions) ; corrigé moyen 1 213 → 3 045 car. ; 9 « À retenir » ; 12 schémas ajoutés ; verif_336 1 172/0

## 01/12 — Transition texte → images (CE2 4/36), en ligne à 23 h 14

- Corrigés des 9 exercices réécrits en entier (transition_336.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 36 questions ; un « À retenir » par exercice.
- 18 figures nouvelles : 5 dans le cours (termes et somme, sens du calcul, zéros gardés, estimation, calcul de tête), 13 dans les corrigés (additions posées, estimations en barres, alignement, encadrement, trois rangs vides, sauts de tête, objectif de la collecte).
- Cours réécrit (→ 3 171 car., 12 figures) ; fiche : cinq images (1 151 car.).
- Mesures : 0,92 image/question, 197 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_336.py = verif_336_origine.py (1 134, 106 calculs extraits des phrases) + verif_transition_336.py (248) ; MathJax 18 formules, 0 erreur ; aucun exercice retiré.
