# 332 — Premiers pas vers le hasard

## Refonte du 13 novembre 2026

Agent principal seul. Source initiale conservée dans `sauvegardes/332_source_initiale/` avant conversion unique. L'ancien encadré objectifs non fermé est remplacé par une réécriture complète du cours 333 ; fiche 271 courte. Dix exercices distincts, trente questions, cinq retraits motivés.

Les clones de dé, sac, tombola, cartes et roue laissent place à une progression complète : identifier le hasard, lister les issues, justifier une chance sur deux, comparer des groupes, ranger sur un segment, construire un sac selon une croix, comparer des zones inégales et réfuter de fausses certitudes. On distingue explicitement les issues de couleur et les jetons qui réalisent chaque couleur. Les conditions de mélange, de tirage sans regarder et d'équilibre des objets sont précisées.

Vingt-cinq figures natives prévues : cours, fiche et énoncé/corrigé de chaque exercice. Les couleurs des jetons représentent les données, les réponses sont apportées en vert dans les corrigés. Les secteurs, points du segment et nombres d'objets font l'objet d'une vérification exacte. Compilation, relecture et publication encore en cours.

## Pause demandée par le propriétaire

Arrêt le 13 novembre 2026. Chapitre non publié ; statut conservé en cours. Rédaction du cours, de la fiche et de dix exercices enregistrée, générateur de vingt-cinq figures et correspondance enregistrés. Compilation interrompue à la demande d'arrêt ; aucune figure ni capture finale n'est encore déclarée validée. Le script `verif_332.py` reste à écrire et à exécuter ; compiler les figures, relire les planches et les captures téléphone, puis sauvegarder et simuler avant publication. Le générateur a été corrigé pendant la première compilation pour élargir les cadres de « Pas de pluie » : reprendre cette version pour les figures `certitudes_enonce` et `certitudes_corrige`.

Après la fin de 332, le bilan global CM1 reste à effectuer, notamment l'explicitation des faits à mémoriser (doubles et moitiés) dans 314–315 et la distinction des exemples de cours et d'exercices dans 317–320. Les chapitres déjà publiés ont leurs preuves de contrôle ; aucune nouvelle modification de leur contenu n'a été publiée pendant cette pause.

## Reprise autorisée et validation

Reprise autorisée par le propriétaire, avec passage au CE2 après le bilan CM1. Vingt-cinq figures compilées sans refus et relues sur trois planches ; cadres des situations élargis, aucun texte sur les traits. 462 contrôles exacts réussis, dont 10 calculs extraits, comptages des points des faces et des jetons, secteurs sans lacune et positions exactes des lettres. Format et navigateur : aucun problème ; 64 vues téléphone et ordinateur sans débordement, formule en erreur ni image manquante. Relecture visuelle des trois parties du cours, de la fiche, des dix énoncés et corrigés détaillés et de deux solutions sur téléphone ; longues captures découpées localement. Chapitre prêt pour sauvegarde intégrale, simulation et publication contrôlée.


### Publication vérifiée — 332

Mis en ligne et relu le 2026-11-13 à 23 h 34 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 25 figures distinctes à 25 emplacements. **144 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `332_integrale_avant_publication_20261113-233126.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 5 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 5, 'curriculum.ExerciceImage': 1}. Journaux : `332_simulation.log`, `332_publication.log`, `332_retrait.log`, `332_relecture_publication.log` et JSON de preuve.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, « tout refaire » + « des schémas partout »)

- Avant : cours ≈ 5 900 car., corrigés ≈ 1 450 car. en moyenne, 0 « À retenir », 30 questions, fiche avec une seule figure, partie II du cours sans schéma.
- Figures : 25 conservées (vérifiées) + **13 nouvelles** : cours (Z, A, T sur le segment ; huit jetons moitié-moitié ; deux jaunes et quatre violets) et un schéma vert dans le corrigé de chaque question 4 (nombre pair, pique, sac à trois couleurs, roue repeinte, tombola à 250 gagnants, évènement E, six jetons verts, roue en deux moitiés, pile ou face, sac de 12 jetons) ; fiche 271 : deux figures.
- Cours (≈ 14 050 car.), conforme à COUVERTURE.md (pas de calcul de probabilité en fraction ou pourcentage) ; schéma dans chaque partie.
- Exercices : mêmes 10 Id ; 10 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout (corrigé moyen ≈ 3 000 car.).
- Contrôles : verif_332 528/0 ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 21 h 43 (sauvegarde avant_import_20261116-214300.json). CM1 TERMINÉ : 21/21 au niveau 6e.

## Reprise des schémas — 17/11 21 h 07
25 calculs refaits justes ; 30 figures relues (positions sur les segments de probabilité vérifiées) ; question 3 du 4595 qui doublonnait la 4 réécrite ; « 2,4,6 » ambigu corrigé ; 1 doublon retiré, 1 erreur fréquente ajoutée ; 8 replacées ; 528 contrôles OK

## 01/12 — Transition texte → images (CM1 21/21), en ligne à 22 h 51

- Corrigés des 10 exercices réécrits en entier (transition_332.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice.
- 18 figures nouvelles : 5 dans le cours (expérience aléatoire, issues de couleur, impossible-possible-certain, comparer deux groupes, le hasard n'a pas de mémoire), 13 dans les corrigés (lancer ou poser, liste de Tom, pièce, cœur ou rouge, rouge peu probable, secteurs de la roue, tombola sur le segment, faces par évènement, après l'échange, tailles des zones, pièce truquée, sac de 10 jetons, noir contre pas noir).
- Cours réécrit (14 123 → 3 580 car., 12 figures) ; fiche : quatre images.
- Mesures : 0,82 image/question, 231 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_332.py = verif_332_origine.py (591, 17 calculs extraits) + verif_transition_332.py (258, positions sur le segment relues dans les figures) ; MathJax 17 formules, 0 erreur ; aucun exercice retiré.
