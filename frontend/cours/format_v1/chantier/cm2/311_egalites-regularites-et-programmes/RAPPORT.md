# 311 — Égalités, régularités et programmes

## Refonte du 10 novembre 2026

Rédaction directe par Codex, sans sous-agent. Sauvegarde préalable `sauvegardes/311_source_initiale/`, conversion unique, file et état en cours. Aucun git. Pas d'écriture en production pendant la rédaction.

Cours 312 et fiche 250 réécrits avec le même intitulé officiel : égalités, quantités inconnues, suites et motifs, rang lointain, programmes jusqu'à trois calculs, codages et déplacements. Dix tâches différentes : 4263, 4264, 4265, 4267, 4273, 4275, 4278, 4279, 4283, 4282. Trente questions avec méthode/étapes/résultat, erreur fréquente et solution courte. Onze variantes retirées, aucune création.

28 figures à 28 positions : sept de cours, dix paires et une figure supplémentaire du recul en correction. Énoncés : cases inconnues, premiers motifs sans motif réponse, quadrillage avec départ/passage/obstacles mais sans chemin. Corrigés : valeurs, croix, parts et trajets en vert. Position et regard sont distingués graphiquement ; le recul est en tirets et le regard en flèche séparée. Les cadres d'objets ne codent pas leurs masses ; les parts inconnues sont explicitement non à l'échelle.

`verif_311.py` : 586 contrôles réussis, 155 égalités extraites. Résolution indépendante et substitution des égalités, recherche exhaustive des deux masses, calcul exact de toutes les suites et rangs, programmes réellement exécutés avec intermédiaires/inverses, maximum sous budget vérifié par recherche entière. Analyse du nombre et des coordonnées des carreaux réellement dessinés, des chaînes de calcul TikZ et des segments de déplacement. Simulateur indépendant : chaque case, rotation, orientation, aller/retour, recul et obstacles contrôlés. Flèches finales de regard contrôlées dans leur case et leur direction, valeurs de la figure de symboles vérifiées. Structure de l'importeur, appels d'images, absence de caractères de contrôle et source intacte vérifiés.

Compilation initiale 28/28 sans collision ni tolérance ajoutée. Quatre planches inspectées. Finitions : deux flèches de regard raccourcies pour rester à l'intérieur de leur case ; triangle du cours redessiné avec des primitives TikZ pour être plus lisible. Reprise ciblée 3/3 puis 1/1 pour la figure de symboles. Contrôle visuel des figures modifiées en pleine taille. Une question de suite reformulée plus simplement. Dans l'énoncé de synthèse, les opérations du programme à produire ont été remplacées par des points d'interrogation afin de ne pas révéler la réponse ; alternative textuelle corrigée et vérification explicite ajoutée, compilation 1/1.

Contrôle final `verifier_notion.py --navigateur` : zéro problème sur 64 vues téléphone/ordinateur. Première passe complète des dix énoncés/corrigés, des quatre parties du cours et de la fiche. Seconde passe ciblée des seules pages affectées par les finitions : énoncé/corrigé du problème de suites, énoncé de la commande, symboles et flèches du cours. Solutions courtes initiale et finale également regardées. Captures finales terminées sans anomalie, aucun chevauchement ou débordement repéré. Tous les résultats sont détaillés et vérifiés, les figures d'énoncé ne donnent pas les résultats demandés. Dossier prêt pour sauvegarde intégrale, simulation et publication.


### Publication vérifiée — 311

Mis en ligne et relu le 2026-11-10 à 20 h 30 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 28 figures distinctes à 28 emplacements. **153 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `311_integrale_avant_publication_20261110-202830.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 11 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 11}. Journaux : `311_simulation.log`, `311_publication.log`, `311_retrait.log`, `311_relecture_publication.log` et JSON de preuve.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, choix du propriétaire « tout refaire »)

- Avant : cours 6 800 car., corrigés 1 340 car. en moyenne, 0 « À retenir », 30 questions, fiche sans figure.
- Figures : 28 conservées (toutes vérifiées : motifs 4n+1, suites, programmes, chemin, parts, pesées) + 1 nouvelle (balance du signe égal : 7 + 5 et ? + 4) ; fiche 250 : balance et programme de calcul.
- Cours 312 (≈ 14 000 car. : signe égal ≠ « ça fait », résultat à gauche, écarts, égalité en chaîne fausse (écrite en mots), produits, lettre pour une quantité, pesées, schéma en parts, trois quantités liées, écarts croissants, suite décroissante, règle de figures, motif répété et rang, rang d'une valeur, rang/ajouts, remonter un programme, prix, trouver un programme par essais, demi-tour, reculer, vérifier un code), conforme à COUVERTURE.md (pas de résolution formelle d'équations, programmes de calcul ≤ 3 instructions).
- Exercices : mêmes 10 Id ; 10 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout (corrigé moyen 3 024 car.).
- Contrôles : verif_311 709/0 (266 calculs) ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 16 h 13 (sauvegarde avant_import_20261116-161311.json). **CM2 TERMINÉE 21/21.**

## Reprise des schémas — 16/11 23 h 29
- 11 schémas ajoutés : 1 dans le cours (partie III, écarts qui augmentent de 1) et 10 dans les corrigés de la question 4 (4263, 4264, 4265, 4267, 4273, 4275, 4278, 4279, 4283, 4282).
- Contrôles : verif_311 732/0 ; controle_pedagogie conforme ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 16/11 à 23 h 29 (sauvegarde avant_import_20261116-232949.json).

## Reprise des schémas — 17/11 22 h 19
affirmation fausse corrigée (4283 : « la droite de la page et la droite du robot coïncident au départ » — la droite du robot est vers le bas) ; égalité fausse du cours « 3 × 8 = 24 − 4 = 20 » réécrite en mots ; suites « 8,32,29 », « 64,128,256 », « 25,50,49 » réécrites (lisibles comme des nombres à virgule) ; « étape 12,25 » écrit en décimal ; 10 erreurs générales en double retirées ou replacées (4275) ; 23 redites retirées, 28 vraies vérifications ou erreurs ajoutées ; schémas tous contrôlés (trajets du robot refaits case par case), aucun à changer

## 01/12 — Transition texte → images (CM2 21/21), en ligne à 19 h 59

- Corrigés des 10 exercices réécrits en entier (transition_311.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice ; 158 égalités vérifiées par le contrôle.
- 14 figures nouvelles : 4 dans le cours (ordre des instructions, programme inverse, suite multipliée par 3, quarts de tour), 10 dans les corrigés (bande 347, suite +3, deux ordres, croix de l'étape 10, écarts entrée-sortie, six parts et 11, alternance +9/−3, retour du robot, remonter 45 €, budget de 50 €).
- Programmes exécutés et suites recalculées (TRX) ; écriture de correspondance.json réservée au lancement direct de figures.py.
- Cours réécrit (14 142 → 4 218 car., 13 figures) ; fiche : quatre images.
- Mesures : 0,78 image/question, 202 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_311.py = verif_311_origine.py (652) + verif_transition_311.py (257) ; aucun exercice retiré.
