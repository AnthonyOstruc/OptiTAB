# Notion 146 — Solides et patrons (6e) — refonte du 2026-11-16

Fait directement par le coordinateur (consigne du 11/11 : plus d'agents), règles de FILE_6E.md / FILE_5E.md.

## Programme (BO n° 16 du 17/04/2025)
6e : connaissance des solides du cours moyen entretenue en automatismes (reconnaître pyramides, boules, cubes,
cylindres, pavés, cônes, prismes droits) ; vision dans l'espace. Patrons du cube et du pavé : cours moyen, revus ici.
Les assemblages de cubes (vues, dénombrements) sont traités dans la notion 138 ; ici un seul problème de dénombrement
(le grand cube peint). Patrons de prisme, pyramide, cylindre : 5e → « Pour aller plus loin » seulement.

## Contenu
- Cours (≈ 14 100 car., 6 figures) : solides usuels (méthode pour reconnaître, objets du quotidien), faces/arêtes/sommets
  (tableau, méthode de décompte, relation d'Euler), perspective cavalière (lecture), patrons du cube (définition, critères,
  pliage en pensée, 11 patrons, faces opposées, dé), patrons du pavé (faces, construction, côtés qui se collent, aire,
  longueur de la bande), sommets qui se rejoignent, boîte ouverte.
- Fiche : solides, tableau, critères de patron, faces opposées, patron de pavé et aire, pièges ; 2 figures.
- 10 exercices (Id gardés, tous réécrits) : 3780, 3781, 3786 (Découverte) ; 3797, 3788, 3790, 3787 (Entraînement) ;
  3794, 3799 (Problème) ; 3800 (Synthèse). 11 retirés : voir exercices_retires.txt.
- 24 figures neuves : perspective cavalière avec faces visibles calculées (arêtes cachées en pointillés) ; patrons pliés
  par calcul (validité, faces opposées, sommets qui se rejoignent).

## Contrôles
- verif_146.py : 75 contrôles, 0 échec (dont : les 35 hexaminos → exactement 11 patrons du cube par pliage calculé ;
  règle des faces opposées ; verdicts, dé, sommets de 3787, aires et volumes).
- controle_pedagogie.py : conforme (76 étapes, 19 attention, 15 retenir, 9 figures dans les corrigés, corrigé moyen 3 008 car.).
- verifier_notion.py --navigateur : OK ; controle_apercu.mjs : aucun problème ; captures téléphone relues.
- Import du 16/11 09 h 59 ; retrait des 11 Id (sauvegarde retirer_exercices_146_20261116-095959.json) ; export : 10 exercices en base.

## Reprise des schémas — 17/11 8 h 55
- 1 schéma ajouté dans le cours : « Pour aller plus loin », patrons du prisme droit, de la pyramide et du cylindre.
- Contrôles : verif_146 75/0 ; controle_pedagogie conforme ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 17/11 à 8 h 55 (sauvegarde avant_import_20261117-085500.json).

## Reprise des schémas — 17/11 10 h 14
Relecture question par question : 1 schéma ajouté (3781 Q1, les trois polyèdres avec leurs sommets en vert et le décompte faces, arêtes, sommets). Patrons, dé, boîtes et cube peint avaient déjà leurs schémas. Contrôles : pédagogie conforme, notion OK, aperçu OK, verif 75/75. Mis en ligne (sauvegarde avant_import_20261117-101411.json).

## Reprise des schémas — 17/11 23 h 09
87 calculs refaits, aucun faux ; 17 schémas vérifiés (patrons, dé, cube peint), aucun à refaire ; 114 espaces insécables
