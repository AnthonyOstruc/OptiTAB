# Point de reprise — pause demandée le 15 novembre 2026

**POINT ACTUEL FAISANT FOI : PAUSE demandée par le propriétaire après le chapitre 366, terminé et publié le 15 novembre 2026. CE2 : 34/36 publiés et vérifiés (333–366), 2 restants. Dernier terminé : 366 Solides et patrons du cube, neuf exercices et 27 questions, 25 figures, 2 488 contrôles géométriques et 138 contrôles de production. Publication et images du stockage vérifiées, preuve 366_relecture_publication.json. Aucun chapitre actif. NE PAS CONTINUER avant nouvel ordre. Prochain chapitre au feu vert : 367 Découvrir la symétrie, puis 368 Enquêter, lire et construire des graphiques. 367 et 368 non commencés. CM2 21/21 et CM1 21/21 terminés ; CE1 et CP non commencés. Travail direct par un seul agent, sans sous-agent ; aucun git commit ni push. Ne jamais toucher chantier/6e ou chantier/mpsi. Les paragraphes suivants sont historiques.**

**Reprise autorisée le 14 novembre 2026. Mise à jour : CE2 333 à 347 publiés et vérifiés, soit 15/36. Dernier terminé : 347 « Résoudre un problème en une étape », neuf exercices, 24 figures, 135 contrôles de production. Travail actif sur 348 « Organiser deux étapes additives » : source sauvegardée et conversion unique effectuée, état en_cours ; rédacteur initial en cours d’écriture, pas encore exécuté. Ne pas relancer la conversion. Les sections ci-dessous sont le point d’arrêt historique de la veille et ne remplacent pas cette mise à jour ; voir FILE_CE2.md et les rapports. Travail direct par l’agent principal seul, sans sous-agent. Renforcer les représentations concrètes adaptées au CE2, ne pas dévoiler une réponse dans une question suivante et relire tous les schémas sur téléphone.**

## Avancement vérifié

- CM2 : 21/21 chapitres terminés et publiés.
- CM1 : 21/21 chapitres terminés, publiés et audit final effectué ; voir `BILAN_CM1.md` et `FILE_CM1.md`.
- CE2 : **2/36 chapitres refaits et publiés**, 333 et 334. Chacun contient 9 exercices et 24 figures ; sauvegarde intégrale et simulation avant écriture ; 135 contrôles après publication, textes et fichiers du stockage conformes. Preuves dans leurs dossiers : `<id>_relecture_publication.json`. Publications consignées dans `FILE_CE2.md` et leurs rapports.
- CE1 et CP : refonte chapitre par chapitre non commencée.

## Reprendre exactement ici : CE2 335

Dossier : `chantier/ce2/335_comparer-ranger-et-graduer/`.

**Statut en_cours. Chapitre NON PUBLIÉ, ne pas le présenter comme terminé.** Cours 336, fiche 274 et neuf exercices 4626 à 4634 réécrits ; 27 questions et 24 figures natives. Aucun retrait ni nouvel identifiant. Sauvegarde de la source avant conversion unique dans `sauvegardes/335_source_initiale/source_en_ligne/` ; ne pas relancer la conversion ni le script de rédaction initiale.

Programme officiel relu : comparaison =/< /> et vocabulaire, ordre croissant/décroissant jusqu'à cinq nombres, encadrer/intercaler, graduations de 1/10/100/1 000 et lien point/distance à l'origine. Sources et affectations dans `COUVERTURE.md`.

### Déjà réalisé

- `verif_335.py` : **707 contrôles réussis**, 14 calculs extraits ; quantités, comparaisons, rangements, intervalles et positions réellement dessinés.
- Compilation : premier passage 23/24 à cause du cache LuaTeX ; reprise ciblée `cent_corrige` réussie 1/1. Les 24 PNG sont présents. Trois planches régénérées et regardées : aucun chevauchement observé.
- `335_verification.log` : format + navigateur OK.
- Finition des espaces insécables entre milliers : script `335_typographie.py` exécuté UNE FOIS après sauvegarde locale ; ne pas le rejouer. Aucun changement des titres ou du LaTeX. Les fichiers finaux font foi, pas `335_rediger.py`.
- `335_verification_finale.log` : OK après cette finition.
- `335_captures_finales.log` : **58 vues téléphone et ordinateur, aucun problème détecté**, processus terminé. Captures dans `captures_finales/` ; découpe locale `335_decouper_captures.py` exécutée.
- Relecture visuelle déjà effectuée : cours complet (trois parties) et fiche ; exercices 1 et 2 énoncé/étapes et solution 1 ; captures finales après espaces insécables des exercices 3, 4, 5 et 6 (énoncé et étapes), sans problème observé.

### Ce qui reste AVANT publication

1. Regarder les captures finales des exercices **7, 8 et 9** (énoncé + étapes), ainsi que la **solution 9**. Recontrôler la capture finale de l'exercice 1 pour les nombres désormais insécables si nécessaire. Les figures sont propres à la taille native ; vérifier encore la lisibilité des petites étiquettes des axes dans les corrigés sur téléphone et les agrandir si besoin, puis recompiler/recapturer seulement les éléments modifiés.
2. Relire les textes finaux comme un élève. Corriger uniquement les défauts réels ; relancer les contrôles concernés si modification.
3. Compléter `RAPPORT.md` avec les contrôles et la relecture finale ; passer l'état à `pret` seulement alors.
4. Sauvegarde intégrale + simulation scoppée avec `chantier/ce2/_coordination_20261113/ce2_controle_publication.py`, mode `preparer 335` via le Python Django. Vérifier la simulation : 9 identifiants conservés, aucun retrait, 4 images remplacées, 20 ajoutées, aucune suppression imprévue.
5. Publier avec `outils/publier_lot.ps1 ce2 335`, puis `retirer_exercices.py` (liste vide) ; relecture de production via `ce2_controle_publication.py`, mode `verifier 335`. Preuve attendue : `335_relecture_publication.json`.
6. Consigner avec `ce2_clore.py 335`, annoncer le chapitre entièrement terminé dans un tableau court en français, puis continuer 336 et les suivants, chapitre par chapitre. Une fois le CE2 fini et audité, passer au CE1 puis CP conformément à l'autorisation du propriétaire.

## Règles persistantes

Un seul agent : travailler directement, sans sous-agents. Aucun git ni commit/push. Ne jamais toucher `chantier/6e` et `chantier/mpsi`. La base et le stockage du backend sont en production : sauvegarde et simulation avant toute écriture. Respecter les verrous de compilation des figures, au plus deux jobs, un seul compilateur à la fois. Toujours lire les consignes primaires et le guide avant reprise si le contexte a été perdu.

Les anciens dossiers CE2 du lot du 2 novembre sont archivés dans `chantier/ce2/_ancien_lot_20261102/`. L'export actuel de tout le CE2 a déjà été réalisé (333 à 368) : ne pas réexporter le niveau. Les helpers de publication CE2 sont dans `_coordination_20261113/`. Domaine correct du site : `https://www.optitab.net/chapitre/<id>`.

À l'arrêt : aucun import 335 lancé, aucune publication 335 préparée, aucun compilateur ou navigateur de cette tâche encore en cours.
