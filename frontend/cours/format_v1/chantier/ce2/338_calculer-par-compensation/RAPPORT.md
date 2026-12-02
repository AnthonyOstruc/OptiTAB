# 338 — Calculer par compensation

## Refonte du 14 novembre 2026

Travail direct par l’agent principal seul, après publication vérifiée de 337. Source exportée sauvegardée avant la conversion unique. Réécriture du cours 339, de la fiche 277 et des neuf exercices 4653–4661 ; aucun ajout ni retrait d’identifiant. 27 questions pédagogiques, chacune avec méthode, raisonnement, résultat et erreur fréquente. Les familles officielles de huit et de neuf sont toutes présentes ; la borne 10 000 est travaillée sans dépassement, même intermédiaire. Les répétitions artificielles des anciens corrigés sont supprimées. Les nombres du cours diffèrent de ceux des exercices.

27 figures prévues. Pour répondre à l’importance des schémas au primaire : plateaux de vingt objets, jetons en trop à reprendre ou feuille à rendre, droites numériques proportionnelles, chemins en deux actions et barres de stock. Énoncés sans résultat ; réponses et gestes correcteurs verts. Les chemins gardent volontairement leurs cases inconnues lorsque l’élève doit déterminer les étapes.

## Ajustements de lisibilité

La première compilation a repéré des flèches verticales sous les libellés des étapes : 9 figures sur 27 seulement étaient validées. Ces PNG provisoires ne sont pas considérés comme validés. Flèches raccourcies, titres espacés et repère de la petite livraison corrigé pour viser exactement la partie de 38 livres. Nouvelle compilation complète et relecture nécessaires avant publication.

`verif_338.py` : 1 008 contrôles réussis, dont 81 calculs extraits. Contrôle des nombres effectivement dessinés, des signes de chaque détour et correction, des positions proportionnelles, des cases et objets barrés, du repère de livraison, de toutes les familles officielles, des résultats annexes, des identifiants et des empreintes de sauvegarde. Relecture visuelle et navigateur en cours ; chapitre non publié.

## Validation finale avant publication

Nouvelle compilation complète : **27/27 figures produites**, aucun échec. Trois planches complètes regardées. Les deux droites de cours ont des largeurs natives de 987 et 1 025 pixels, au-dessus du conseil de 900 mais sous la limite de contrôle de 1 100 : leur rendu réel sur téléphone a été regardé, avec valeurs décalées verticalement, sans chevauchement ni découpe. Les flèches des chemins sont maintenant séparées des libellés.

`338_verification.log` : format et navigateur OK. `338_captures.log` : **58 vues téléphone et ordinateur, aucun problème détecté**. Relecture visuelle des deux parties du cours, de la fiche, des neuf énoncés et des neuf corrigés détaillés, des solutions du premier et du dernier exercice. Captures longues découpées pour la lecture ; chiffres et signes lisibles, tableaux sans débordement, objets bien séparés, schémas sans réponse dans les énoncés et complétés en vert dans les corrigés. Aucun changement supplémentaire nécessaire. Prêt pour sauvegarde intégrale, simulation et publication vérifiée.


### Publication vérifiée — 338

Mis en ligne et relu le 2026-11-14 à 10 h 00 (Paris). 1 cours, 1 fiche(s), 9 exercices ; 27 figures distinctes à 27 emplacements. **144 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `338_integrale_avant_publication_20261114-095928.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 0 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {}. Journaux : `338_simulation.log`, `338_publication.log`, `338_retrait.log`, `338_relecture_publication.log` et JSON de preuve.

## Reprise des schémas — 17/11 19 h 36
Cours → 14 000+ car. (parties V « Compenser pour compléter » et VI « Problèmes ») ; 9 questions 4 avec schéma en trois cases ; corrigé moyen → 3 021 car. ; 9 « À retenir » ; 11 schémas ajoutés ; verif_338 1 167/0

## 01/12 — Transition texte → images (CE2 6/36), en ligne à 23 h 27

- Corrigés des 9 exercices réécrits en entier (transition_338.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 36 questions ; un « À retenir » par exercice.
- 18 figures nouvelles : 7 dans le cours (argent, passer une centaine, passer un millier, retirer 18, retirer 39, vérifier par addition, deux familles d'ajouts), 11 dans les corrigés (détours et corrections, correction dans le mauvais sens, vérifications, nombre manquant, comparaison des stocks, calcul de Noé).
- Cours réécrit (→ 3 176 car., 12 figures) ; fiche : cinq images (1 031 car.).
- Mesures : 0,92 image/question, 180 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_338.py = verif_338_origine.py (1 153, 104 calculs extraits) + verif_transition_338.py (246) ; aucun exercice retiré.
