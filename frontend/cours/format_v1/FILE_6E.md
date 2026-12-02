# 6e — refonte au niveau 3e/4e/5e, 10 exercices par chapitre (2026-11-04)

Consigne du propriétaire : comme la 5e (« max 10 exercices, refaire si besoin exercices,
solutions et schémas de zéro, tout le programme officiel couvert, impeccable »).
15 h 20 : « fais les 2 premiers chapitres de la 6e et arrête-toi » → 129 et 130
seulement, puis STOP et attendre le GO.

État de départ : 26 notions (21 exercices, sauf 136 : 8 et 143 : 12), format v1 (import
de l'autre session, ~30/10). Ré-export du 04/11 = état en ligne (fait foi).
Publication : `outils/publier_lot.ps1 6e <id>` PUIS `outils/retirer_exercices.py <dossier>
--appliquer` (suppression en base des Id de `exercices_retires.txt`, avec sauvegarde).

## Consigne de chapitre (à lire par chaque agent)
La « Consigne de chapitre » de `FILE_5E.md` s'applique intégralement (§ 0 à 7 :
vrais exercices de la classe en France, 10 exercices au plus couvrant tout le programme,
`exercices_retires.txt`, corrigés complets, cours et fiche façon manuel, figures style
livres énoncé/corrigé en vert, sympy, téléphone en 2 passes, `etat.json` = « pret »),
avec ces adaptations :
- **Niveau 6e** : programme du cycle 3, attendus de fin de 6e (programme en vigueur à
  la rentrée 2026 — le vérifier). Rien des classes suivantes, sauf « Pour aller plus loin ».
- Types : Découverte, Entraînement, Problème, **Synthèse** — jamais « brevet ».
- Modèles : les notions de 5e finies (`chantier/5e/`), même structure, au niveau 6e.

## File
| Notion | Statut |
|---|---|
| 129 Entiers et décimaux | IMPORTÉ 15 h 54 (11 copies supprimées) |
| 130 Repérer, comparer et arrondir | IMPORTÉ 15 h 55 (11 copies supprimées) |
| 131 Calculer avec les décimaux | IMPORTÉ 05/11 11 h 10 (11 copies supprimées) |
| 132 Les fractions comme nombres | IMPORTÉ 11 h 47 (11 copies supprimées) |
| 133 Diviser et interpréter un partage | IMPORTÉ 12 h 20 (11 copies supprimées ; critères par 3 et 9 = 5e) |
| 134 Proportionnalité et échelles | IMPORTÉ 09/11 08 h 33 (11 copies supprimées) |
| 135 Longueurs et périmètres | IMPORTÉ 09 h 02 (11 retirés : π → 136, copies) |
| 136 Périmètres | IMPORTÉ 08 h 54 (8 réécrits + 2 créés : 5572, 5573) |
| 137 Comparer et mesurer des aires | IMPORTÉ 09 h 11 (11 copies supprimées) |
| 138 Solides, assemblages et volumes | IMPORTÉ 09 h 37 (11 retirés) — la reconnaissance des solides est ICI : la 146 doit s'en tenir aux patrons |
| 139 Horaires et durées | IMPORTÉ 09 h 39 (11 retirés) |
| 140 Droites, distances et cercles | IMPORTÉ 09 h 50 (11 retirés : copies, équidistance → 144) |
| 141 Angles et bissectrices | IMPORTÉ 10 h 12 (11 retirés : séries de copies, complémentaires = 5e) |
| 142 Triangles et cercle circonscrit | IMPORTÉ 10 h 20 (11 copies retirées ; somme des angles = ICI) |
| 143 Quadrilatères | IMPORTÉ 16/11 08 h 27 (2 retirés : 3772 fusionné, 3777 → 136/137) — fait par le coordinateur ; diagonales = 5e → « Pour aller plus loin » |
| 144 Médiatrice et équidistance | IMPORTÉ 16/11 09 h 11 (11 retirés : doublons numériques) — fait par le coordinateur |
| 145 Symétrie axiale | IMPORTÉ 16/11 09 h 36 (11 retirés : doublons numériques) — fait par le coordinateur |
| 146 Solides et patrons | IMPORTÉ 16/11 10 h 00 (11 retirés) — fait par le coordinateur ; recentré solides + patrons cube/pavé (CM entretenu), assemblages de cubes laissés à 138 |
| 147 Données et enquêtes | IMPORTÉ 16/11 10 h 15 (11 retirés) — fait par le coordinateur ; enquête complète, tableaux, filtrage (lecture des représentations : 148) |
| 148 Statistiques très simples | IMPORTÉ 16/11 10 h 38 (11 retirés) — fait par le coordinateur ; lecture barres/circulaire/courbe, proportions, esprit critique, données réelles |
| 149 Comprendre le hasard | IMPORTÉ 16/11 10 h 53 (11 retirés) — fait par le coordinateur ; probabilité entre 0 et 1, fraction/décimal/%, équiprobabilité, fréquences |
| 150 Programmes de calcul | IMPORTÉ 16/11 11 h 04 (11 retirés) — fait par le coordinateur ; étapes, parenthèses, ordre, remonter, schéma en barres (sans lettres, sans priorités) |
| 151 Chercher des inconnues et des régularités | IMPORTÉ 16/11 11 h 21 (11 retirés) — fait par le coordinateur ; schémas en barres, balance, motifs évolutifs et répétitifs |
| 152 Instructions, répétitions et chemins | IMPORTÉ 16/11 11 h 43 (11 retirés) — fait par le coordinateur ; Scratch (module scratch.py de 248, scripts exécutés), chemins sur quadrillage (plus court chemin vérifié) |
| 284 Comparer et calculer des fractions | IMPORTÉ 16/11 11 h 55 (11 retirés) — fait par le coordinateur ; égalités, comparaison, nombres mixtes, addition, ×entier, fraction d'une quantité, histoire |
| 285 Proportions et pourcentages | IMPORTÉ 16/11 12 h 10 (11 retirés) — fait par le coordinateur ; écritures, proportion, appliquer, comparer des groupes, nommer le tout, pas de signe « − » (remises écrites en toutes lettres) |

## Journal
- 15 h 20 : ré-export 6e ; 129 et 130 lancés (demande : ces deux-là puis arrêt).
- 15 h 55 : 129, 130 IMPORTÉS. ARRÊT comme demandé ; aucun agent ne tourne. Suite (131…) sur GO.
- 05/11 10 h 30 : GO « chapitre par chapitre, 1 agent max » ; 131 lancé.
- 11 h 10 : 131 IMPORTÉ → 3/26 ; 132 lancé.
- 11 h 47 : 132 IMPORTÉ → 4/26 ; 133 lancé.
- 12 h 20 : 133 IMPORTÉ → 5/26 ; 134 lancé.
- 05/11 ~12 h 40 : limite HEBDOMADAIRE atteinte (reprise le 09/11 8 h) ; 134 interrompu.
- 09/11 08 h 20 : GO « 3 agents, finir la 6e » ; 134 repris, 135 et 136 lancés (découpage 135 longueurs / 136 formules, cercle, composées).
- 08 h 33 : 134 IMPORTÉ → 6/26 ; 137 lancé (135, 136, 137 + MPSI 114 en parallèle).
- 08 h 54 : 136 IMPORTÉ → 7/26 ; 138 lancé. Piège noté : clés nouveau-N déjà reliées par d'anciens imports → prendre une clé jamais utilisée (consigne ajoutée aux agents).
- 09 h 02 : 135 IMPORTÉ → 8/26 ; 139 lancé.
- 09 h 11 : 137 IMPORTÉ → 9/26 ; 140 lancé.
- 09 h 37 : 138 IMPORTÉ → 10/26 ; 141 lancé.
- 09 h 39 : 139 IMPORTÉ → 11/26 ; 142 lancé.
- ~09 h 45 : consigne : finir 140, 141, 142 puis 6e EN PAUSE (priorité MPSI, 3 agents). Ne plus lancer de chapitre 6e sans GO.
- 09 h 50 : 140 IMPORTÉ → 12/26 ; place libérée → MPSI 459.
- 10 h 12 : 141 IMPORTÉ → 13/26 (consigne « 1 agent max » : rien de relancé).
- 10 h 20 : 142 IMPORTÉ → 14/26. **6e EN PAUSE** (reste 143–152, 284, 285 ; reprise sur GO du propriétaire).
- 16/11 : GO du propriétaire « classe 6e même règle, je te laisse finir » → reprise 143… 285, faits PAR MOI chapitre par chapitre (consigne du 11/11 : plus d'agents), effort high, contrôle pédagogique. Ensuite : refaire les schémas pas propres et ajouter ceux qui manquent en CM2, CM1, CE2.
- 16/11 08 h 28 : 143 IMPORTÉ → 15/26 (10 exos, 27 figures, verif 66/0, controle_pedagogie conforme, 76 vues OK). PIÈGE : ne jamais écrire etat.json avec Set-Content -Encoding utf8 (BOM) → publier_lot plante après l'import ; utiliser Write/Python.
- 16/11 09 h 11 : 144 IMPORTÉ → 16/26 (10 exos, 19 figures, verif 73/0, controle_pedagogie conforme, 76 vues OK). Les commandes manage.py passent par backend/venv/Scripts/python.exe.
- 16/11 09 h 37 : 145 IMPORTÉ → 17/26 (10 exos, 27 figures, verif 103/0, controle_pedagogie conforme, 76 vues OK).
- 16/11 10 h 00 : 146 IMPORTÉ → 18/26 (10 exos, 24 figures, pliage de patrons calculé : 11 patrons retrouvés, verif 75/0, controle_pedagogie conforme, 76 vues OK).
- 16/11 10 h 16 : 147 IMPORTÉ → 19/26 (10 exos, 7 figures, verif 30/0, controle_pedagogie conforme, aucune anomalie d'aperçu). Tableaux larges (≥ 6 colonnes, une ligne de données) transposés en vertical pour le téléphone.
- 16/11 10 h 39 : 148 IMPORTÉ → 20/26 (10 exos, 15 figures, verif 26/0, controle_pedagogie conforme, aperçu OK).
- 16/11 10 h 53 : 149 IMPORTÉ → 21/26 (10 exos, 12 figures, verif 29/0, controle_pedagogie conforme, aperçu OK). Chiffres blancs sur secteurs colorés : TOLERE justifié (aplat, pas un trait).
- 16/11 11 h 05 : 150 IMPORTÉ → 22/26 (10 exos, 9 figures, verif 38/0, controle_pedagogie conforme, aperçu OK).
- 16/11 11 h 21 : 151 IMPORTÉ → 23/26 (10 exos, 15 figures, verif 30/0, controle_pedagogie conforme, aperçu OK).
- 16/11 11 h 44 : 152 IMPORTÉ → 24/26 (10 exos, 25 figures, verif 22/0, controle_scratch OK sur les 12 scripts, controle_pedagogie conforme, aperçu OK).
- 16/11 11 h 56 : 284 IMPORTÉ → 25/26 (10 exos, 11 figures, verif 31/0, controle_pedagogie conforme, aperçu OK).
- 16/11 12 h 11 : 285 IMPORTÉ → **26/26 : 6e TERMINÉE** (10 exos, 8 figures, verif 34/0, controle_pedagogie conforme, aperçu OK). Suite : schémas CM2 → CM1 → CE2.
- 17/11 8 h 26 : **129 Entiers et décimaux — reprise des schémas en ligne** (6e 1/26). Suivant : 130.
- 17/11 8 h 30 : **130 Repérer, comparer et arrondir — reprise des schémas en ligne** (6e 2/26). Suivant : 131.
- 17/11 8 h 33 : **131 Calculer avec les décimaux — reprise des schémas en ligne** (6e 3/26). Suivant : 133.
- 17/11 8 h 36 : **133 Diviser et interpréter un partage — reprise des schémas en ligne** (6e 4/26). Suivant : 134.
- 17/11 8 h 40 : **134 Proportionnalité et échelles — reprise des schémas en ligne** (6e 5/26). Suivant : 135.
- 17/11 8 h 42 : **135 Longueurs et périmètres — reprise des schémas en ligne** (6e 6/26). Suivant : 139.
- 17/11 8 h 46 : **139 Horaires et durées — reprise des schémas en ligne** (6e 7/26). Suivant : 143.
- 17/11 8 h 49 : **143 Quadrilatères — reprise des schémas en ligne** (6e 8/26). Suivant : 144.
- 17/11 8 h 52 : **144 Médiatrice et équidistance — reprise des schémas en ligne** (6e 9/26). Suivant : 146.
- 17/11 8 h 55 : **146 Solides et patrons — reprise des schémas en ligne** (6e 10/26). Suivant : 147.
- 17/11 9 h 01 : **147 Données et enquêtes — reprise des schémas en ligne** (6e 11/26). Suivant : 148.
- 17/11 9 h 06 : **148 Statistiques très simples — reprise des schémas en ligne** (6e 12/26). Suivant : 149.
- 17/11 9 h 10 : **149 Comprendre le hasard — reprise des schémas en ligne** (6e 13/26). Suivant : 150.
- 17/11 9 h 14 : **150 Programmes de calcul — reprise des schémas en ligne** (6e 14/26). Suivant : 151.
- 17/11 9 h 17 : **151 Chercher des inconnues et des régularités — reprise des schémas en ligne** (6e 15/26). Suivant : 152.
- 17/11 9 h 20 : **152 Instructions, répétitions et chemins — reprise des schémas en ligne** (6e 16/26). Suivant : 284.
- 17/11 9 h 28 : **284 Comparer et calculer des fractions — reprise des schémas en ligne** (6e 17/26). Suivant : 285.
- 17/11 9 h 37 : **285 Proportions et pourcentages — reprise des schémas en ligne** (6e 18/26). Suivant : 132.
- 17/11 9 h 41 : **132 Les fractions comme nombres — reprise des schémas en ligne** (6e 19/26). Suivant : 136.
- 17/11 9 h 46 : **136 Périmètres — reprise des schémas en ligne** (6e 20/26). Suivant : 137.
- 17/11 9 h 50 : **137 Comparer et mesurer des aires — reprise des schémas en ligne** (6e 21/26). Suivant : 138.
- 17/11 9 h 53 : **138 Solides, assemblages et volumes — reprise des schémas en ligne** (6e 22/26). Suivant : 140.
- 17/11 9 h 56 : **140 Droites, distances et cercles — relu question par question, aucun schéma à ajouter** (6e 23/26 ; 12 schémas de cours, chaque question visuelle a déjà le sien ; rien republié). Suivant : 141.
- 17/11 9 h 58 : **141 Angles et bissectrices — relu question par question, aucun schéma à ajouter** (6e 24/26 ; 10 schémas de cours, chaque question visuelle a déjà le sien ; rien republié). Suivant : 142.
- 17/11 10 h 00 : **142 Triangles et cercle circonscrit — relu question par question, aucun schéma à ajouter** (6e 25/26 ; 10 schémas de cours, chaque construction et chaque cas visuel ont déjà le leur ; rien republié). Suivant : 145.
- 17/11 9 h 57 : **145 Symétrie axiale — reprise des schémas en ligne** (6e 26/26). Suivant : relecture 129–152.
- 17/11 10 h 02 : **148 Statistiques très simples (relecture question par question) — reprise des schémas en ligne** (relecture 6e 1/16). Suivant : 151.
- 17/11 10 h 05 : **151 Chercher des inconnues et des régularités (relecture question par question) — reprise des schémas en ligne** (relecture 6e 2/16). Suivant : 149.
- 17/11 10 h 08 : **149 Comprendre le hasard (relecture question par question) — reprise des schémas en ligne** (relecture 6e 3/16). Suivant : 152.
- 17/11 10 h 11 : **152 Instructions, répétitions et chemins (relecture question par question) — reprise des schémas en ligne** (relecture 6e 4/16). Suivant : 146.
- 17/11 10 h 14 : **146 Solides et patrons (relecture question par question) — reprise des schémas en ligne** (relecture 6e 5/16). Suivant : 129.
- 17/11 10 h 17 : **129 Entiers et décimaux (relecture question par question) — reprise des schémas en ligne** (relecture 6e 6/16). Suivant : 130.
- 17/11 10 h 20 : **130 Repérer, comparer et arrondir (relecture question par question) — reprise des schémas en ligne** (relecture 6e 7/16). Suivant : 131.
- 17/11 10 h 25 : **131 Calculer avec les décimaux (relecture question par question) — reprise des schémas en ligne** (relecture 6e 8/16). Suivant : 133.
- 17/11 10 h 27 : **133 Diviser et interpréter un partage — relu question par question, aucun schéma à ajouter** (relecture 6e 9/16 ; 16 schémas dans les corrigés, aux questions qui en ont besoin ; rien republié). Suivant : 134.
- 17/11 10 h 29 : **134 Proportionnalité et échelles — relu question par question, aucun schéma à ajouter** (relecture 6e 10/16 ; 11 schémas dans les corrigés, aux questions qui en ont besoin ; rien republié). Suivant : 135.
- 17/11 10 h 31 : **135 Longueurs et périmètres — relu question par question, aucun schéma à ajouter** (relecture 6e 11/16 ; 11 schémas dans les corrigés : règles, conversions, polygones, compas, terrain, circuit, cross ; rien republié). Suivant : 139.
- 17/11 10 h 28 : **139 Horaires et durées (relecture question par question) — reprise des schémas en ligne** (relecture 6e 12/16). Suivant : 143.
- 17/11 10 h 31 : **143 Quadrilatères — relu question par question, aucun schéma à ajouter** (relecture 6e 13/16 ; 13 schémas dans les corrigés : diagonales, codages, diagramme carrés-rectangles-losanges, constructions, axes, plan, jardin ; rien republié). Suivant : 144.
- 17/11 10 h 32 : **144 Médiatrice et équidistance (relecture question par question) — reprise des schémas en ligne** (relecture 6e 14/16). Suivant : 147.
- 17/11 10 h 34 : **147 Données et enquêtes — relu question par question, aucun schéma à ajouter** (relecture 6e 15/16 ; 10 schémas dans les corrigés : population, diagrammes, tableau à double entrée, filtres, repère, tableaux complétés ; les autres réponses sont des tableaux écrits ; rien republié). Suivant : 150.
- 17/11 10 h 36 : **150 Programmes de calcul — relu question par question, aucun schéma à ajouter** (relecture 6e 16/16 ; 10 schémas dans les corrigés ; rien republié).

**REPRISE DES SCHÉMAS DE LA 6e TERMINÉE (17/11 10 h 36)** : 26/26 chapitres passés, puis relecture question par question des 16 chapitres faits avant la consigne de 9 h 25. Ajouts de la relecture : 148 (5), 151 (4), 152 (2), 149, 146, 129, 130, 131, 139, 144 (1 chacun) ; 133, 134, 135, 143, 147, 150 complets. Suite : 5e.

## Transition texte → images (01/12)

Barème 6e : cours 4,5–7 k et 11 figures ; 0,60 image/question ; 90 % d'énoncés illustrés ; 310 car./question ; fiche 2,1 k et 3 images.

- 01/12 10 h 21 : 129 Entiers et décimaux : transition faite (6e 1/26), corrigés réécrits ; 0,69 image/question ; 256 car./question ; 31 figures ; cours 5 084 car. (10 296 avant). Suivant : 130.
- 01/12 10 h 31 : 130 Repérer, comparer et arrondir : transition faite (6e 2/26), corrigés réécrits ; 0,64 image/question ; 248 car./question ; 28 figures ; cours 4 720 car. (9 315 avant). Suivant : 131.
- 01/12 10 h 40 : 131 Calculer avec les décimaux : transition faite (6e 3/26), corrigés réécrits ; 0,63 image/question ; 240 car./question ; 23 figures ; cours 4 559 car. (10 792 avant). Suivant : 132.
- 01/12 10 h 48 : 132 Les fractions comme nombres : transition faite (6e 4/26), corrigés réécrits ; 0,62 image/question ; 222 car./question ; 20 figures ; cours 5 016 car. (11 419 avant). Suivant : 133.
- 01/12 11 h 02 : 133 Diviser et interpréter un partage : transition faite (6e 5/26), corrigés réécrits ; 0,63 image/question ; 286 car./question ; 23 figures ; cours 6 919 car. (10 822 avant). Suivant : 134.
- 01/12 11 h 17 : 134 Proportionnalité et échelles : transition faite (6e 6/26), corrigés réécrits ; 0,67 image/question ; 260 car./question ; 30 figures ; cours 5 495 car. (8 965 avant). Suivant : 135.
- 01/12 11 h 31 : 135 Longueurs et périmètres : transition faite (6e 7/26), corrigés réécrits ; 0,66 image/question ; 270 car./question ; 30 figures ; cours 5 648 car. (8 840 avant). Suivant : 136.
- 01/12 11 h 41 : 136 Périmètres : transition faite (6e 8/26), corrigés réécrits ; 0,68 image/question ; 257 car./question ; 24 figures ; cours 5 243 car. (9 003 avant). Suivant : 137.
- 01/12 12 h 32 : 137 Comparer et mesurer des aires : transition faite (6e 9/26), corrigés réécrits ; 0,64 image/question ; 243 car./question ; 24 figures ; cours 4 849 car. (8 804 avant). Suivant : 138.
- 01/12 12 h 52 : 138 Solides, assemblages et volumes : transition faite (6e 10/26), corrigés réécrits ; 0,64 image/question ; 238 car./question ; 20 figures ; cours 5 156 car. (9 749 avant). Suivant : 139.
- 01/12 13 h 15 : 139 Horaires et durées : transition faite (6e 11/26), corrigés réécrits ; 0,69 image/question ; 285 car./question ; 30 figures ; cours 5 004 car. (9 235 avant). Suivant : 140 Droites, distances et cercles.
- 01/12 13 h 34 : 140 Droites, distances et cercles : transition faite (6e 12/26), corrigés réécrits ; 0,67 image/question ; 278 car./question ; 22 figures ; cours 5 409 car. (10 897 avant). Suivant : 141 Angles et bissectrices.
- 01/12 13 h 48 : 141 Angles et bissectrices : transition faite (6e 13/26), corrigés réécrits ; 0,70 image/question ; 260 car./question ; 13 figures ; cours 4 590 car. (9 880 avant). Suivant : 142 Triangles et cercle circonscrit.
- 01/12 14 h 02 : 142 Triangles et cercle circonscrit : transition faite (6e 14/26), corrigés réécrits ; 0,65 image/question ; 262 car./question ; 14 figures ; cours 5 092 car. (12 015 avant). Suivant : 143 Quadrilatères.
- 01/12 14 h 16 : 143 Quadrilatères : transition faite (6e 15/26), corrigés réécrits ; 0,64 image/question ; 260 car./question ; 25 figures ; cours 4 538 car. (14 301 avant). Suivant : 144 Médiatrice et équidistance.
- 01/12 14 h 32 : 144 Médiatrice et équidistance : transition faite (6e 16/26), corrigés réécrits ; 0,63 image/question ; 237 car./question ; 32 figures ; cours 4 560 car. (16 969 avant). Suivant : 145 Symétrie axiale.
- 01/12 14 h 48 : 145 Symétrie axiale : transition faite (6e 17/26), corrigés réécrits ; 0,62 image/question ; 241 car./question ; 25 figures ; cours 4 665 car. (14 272 avant). Suivant : 146 Solides et patrons.
- 01/12 15 h 02 : 146 Solides et patrons : transition faite (6e 18/26), corrigés réécrits ; 0,62 image/question ; 221 car./question ; 26 figures ; cours 4 563 car. (14 074 avant). Suivant : 147 Données et enquêtes.
- 01/12 15 h 28 : 147 Données et enquêtes : transition faite (6e 19/26), corrigés réécrits ; 0,62 image/question ; 291 car./question ; 34 figures ; cours 5 490 car. (14 200 avant). Suivant : 148 Statistiques très simples.
- 01/12 16 h 01 : 148 Statistiques très simples : transition faite (6e 20/26), corrigés réécrits ; 0,62 image/question ; 232 car./question ; 28 figures ; cours 4 657 car. (14 771 avant). Suivant : 149 Comprendre le hasard.
- 01/12 16 h 08 : 149 Comprendre le hasard : transition faite (6e 21/26), corrigés réécrits ; 0,62 image/question ; 208 car./question ; 32 figures ; cours 4 504 car. (14 814 avant). Suivant : 150 Programmes de calcul.
- 01/12 16 h 16 : 150 Programmes de calcul : transition faite (6e 22/26), corrigés réécrits ; 0,62 image/question ; 221 car./question ; 33 figures ; cours 4 939 car. (14 830 avant). Suivant : 151 Chercher des inconnues et des régularités.
- 01/12 16 h 25 : 151 Chercher des inconnues et des régularités : transition faite (6e 23/26), corrigés réécrits ; 0,62 image/question ; 190 car./question ; 31 figures ; cours 4 571 car. (14 927 avant). Suivant : 152 Instructions, répétitions et chemins.
- 01/12 16 h 35 : 152 Instructions, répétitions et chemins : transition faite (6e 24/26), corrigés réécrits ; 0,64 image/question ; 201 car./question ; 24 figures ; cours 4 627 car. (14 832 avant). Suivant : 284 Comparer et calculer des fractions.
- 01/12 16 h 43 : 284 Comparer et calculer des fractions : transition faite (6e 25/26), corrigés réécrits ; 0,64 image/question ; 169 car./question ; 25 figures ; cours 4 557 car. (14 551 avant). Suivant : 285 Proportions et pourcentages.
- 01/12 16 h 53 : 285 Proportions et pourcentages : transition faite (6e 26/26 — 6e TERMINÉE), corrigés réécrits ; 0,64 image/question ; 144 car./question ; 33 figures ; cours 4 882 car. (14 157 avant). Suivant : CM2 291 Les grands nombres entiers.
- 02/12 09 h 05 : 136 Périmètres republié (figure réparée : « \fill » corrompu), TOUT EST JUSTE.
