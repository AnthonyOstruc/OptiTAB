# 309 — Organiser, représenter et lire des données

## Refonte du 10 novembre 2026

Rédaction directe par Codex, sans sous-agent. Copie préalable dans `sauvegardes/309_source_initiale/`, conversion unique puis état et file en cours. Aucun git. Les sources exportées restent intactes jusqu'à la publication ciblée.

Cours 310 et fiche 248 réécrits : collecte, dépouillement, tableaux, barres, points, deux courbes et légende, disque, choix du document, problèmes et lecture critique. Dix exercices distincts : 4226, 4222, 4223, 4230, 4231, 4232, 4236, 4238, 4241, 4240. Trente questions, méthode/étapes/résultat pour chaque question, erreur fréquente et solution courte pour chaque exercice. Onze variantes listées dans `exercices_retires.txt` ; aucune création.

26 figures originales à 26 positions : quatre de cours, neuf paires et quatre graphiques pour le problème environnemental. Repères de construction sans barres ni points réponses dans les énoncés ; valeurs ajoutées et constructions en vert dans les corrigés. Les tableaux à remplir gardent les données utiles et des points d'interrogation. Deux séries temporelles distinguées par ronds/carrés et traits pleins/tirets, légende séparée des axes. Disque avec lettres et légende. Toutes les données sont fictives.

`verif_309.py` : 456 contrôles réussis dont 65 égalités extraites ; comptages indépendants, tableaux/totaux, problèmes, parts et effectifs, croissance et comparaisons. Analyse des coordonnées TikZ des rectangles et des points : hauteurs proportionnelles, mêmes largeurs, origine, abscisses/ordonnées des deux séries, angles exacts et rayon commun des secteurs. Aucun point ni barre réponse dans les repères d'énoncé. Structure importable, appels d'images et intégrité des sources contrôlés.

Compilation 26/26 sans collision ni tolérance ajoutée. Trois planches inspectées, plus les figures principales en pleine taille. Finition de trois images : catégorie de l'axe des pluies corrigée en mois, valeurs explicites ajoutées en vert sur la courbe des températures du corrigé ; reprise 3/3. Planches finales régénérées. Le premier contrôle de structure a révélé des séparateurs d'exercices manquants ; correction du rédacteur et ajout d'une vérification du découpage exact de l'importeur, puis reprise complète des contrôles.

Contrôle final `verifier_notion.py --navigateur` : zéro problème sur 64 vues téléphone/ordinateur. Captures finales enregistrées et passe visuelle complète : les quatre parties du cours, la fiche, les dix énoncés et les dix corrigés regardés. Graphiques lisibles, légendes et titres dégagés, tableaux sans chevauchement, aucune formule coupée ni image absente. Cours pédagogique relu, cas d'égalité, unités, inconnues et limites des mesures explicités. Dossier prêt pour sauvegarde intégrale et simulation avant toute écriture.


### Publication vérifiée — 309

Mis en ligne et relu le 2026-11-10 à 19 h 55 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 26 figures distinctes à 26 emplacements. **147 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `309_integrale_avant_publication_20261110-195411.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 11 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 11, 'curriculum.ExerciceImage': 4}. Journaux : `309_simulation.log`, `309_publication.log`, `309_retrait.log`, `309_relecture_publication.log` et JSON de preuve.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, choix du propriétaire « tout refaire »)

- Avant : cours 6 460 car., corrigés 1 270 car. en moyenne, 0 « À retenir », 30 questions, fiche sans figure.
- Figures : 26 conservées (valeurs vérifiées : disque moitié/quart/huitièmes, ventes, courbes) + 1 nouvelle (lire une case : ligne CM2 B et colonne Forêt surlignées, case 15 entourée) ; fiche 248 : cette figure et le diagramme en barres.
- Cours 310 (≈ 14 000 car. : population et catégorie, comptage par traits, une réponse par personne, question imprécise, totaux d'un tableau à double entrée, case manquante, case/total, lire entre deux graduations, choisir le pas, construire une barre, barres horizontales, lire un point, évolution, plusieurs courbes, relier ou non, autre total pour le disque, choisir une représentation, contrôler un graphique, information absente, réponse rédigée), conforme à COUVERTURE.md (ni pourcentage ni rapporteur, données fictives annoncées).
- Exercices : mêmes 10 Id ; 10 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout (corrigé moyen 3 038 car.).
- Contrôles : verif_309 535/0 (132 calculs) ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 15 h 56 (sauvegarde avant_import_20261116-155611.json).

## Reprise des schémas — 16/11 23 h 22
- 11 schémas ajoutés : 1 dans le cours (partie VI, problème en deux étapes sur les barres des prêts) et 10 dans les corrigés de la question 4 (4226, 4222, 4223, 4230, 4231, 4232, 4236, 4238, 4241, 4240) : tableaux complétés, barres, courbes, disque à 80 élèves.
- Contrôles : verif_309 558/0 ; controle_pedagogie conforme ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 16/11 à 23 h 22 (sauvegarde avant_import_20261116-232212.json).

## Reprise des schémas — 17/11 22 h 12
erreur inexacte corrigée (4241 : « 10 et 20 graduations » alors que la graduation va de 5 en 5) ; 10 erreurs générales en double retirées ou replacées (4226, 4230, 4236) ; 19 redites retirées, 25 vraies vérifications ou erreurs ajoutées ; tableau de contrôle 4240 : en-têtes serrés élargis, « Rayon » remplacé par « Catégorie » comme dans l'énoncé, légende recentrée

## 01/12 — Transition texte → images (CM2 19/21), en ligne à 19 h 44

- Corrigés des 10 exercices réécrits en entier (transition_309.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice ; 90 égalités vérifiées par le contrôle.
- 16 figures nouvelles : 6 dans le cours (bâtons, lire entre deux graduations, comparer à la moitié, axe tronqué, choisir un graphique, écart), 10 dans les corrigés (moitié de 12, colonne Musée, lecture des barres, moitié de 20, croissance de B, deux huitièmes, bande des ventes, partie cachée sous 50, demande de livres, seuil de pluie).
- figures.py : l'écriture de correspondance.json est désormais réservée au lancement direct (if __name__ == '__main__'), pour qu'un contrôle n'efface plus les images ajoutées.
- Cours réécrit (14 063 → 4 260 car., 12 figures) ; fiche : quatre images.
- Mesures : 0,78 image/question, 214 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_309.py = verif_309_origine.py (547) + verif_transition_309.py (257) ; aucun exercice retiré.
