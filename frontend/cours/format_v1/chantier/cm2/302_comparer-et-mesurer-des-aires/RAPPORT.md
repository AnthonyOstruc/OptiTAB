# CM2 — 302 Comparer et mesurer des aires

## Refonte du 10 novembre 2026

Rédaction menée directement par Codex, sans sous-agent, suivant la nouvelle consigne du propriétaire. Le préparatif initial avait sauvegardé l'export dans `sauvegardes/302_source_initiale/` et converti une seule fois les contenus. Cette conversion n'a pas été relancée. Aucun accès à Django ou à la base pendant la rédaction ; aucun git.

Cours et fiche entièrement réécrits : couvrir une surface ou suivre un bord, comparer sans nombres, compter des carreaux et des moitiés, encadrer une surface courbe, construire les unités carrées et les conversions, justifier les formules du rectangle/carré et décomposer une surface. L'encadrement par quadrillage, explicitement demandé par Éduscol, a été ajouté à la couverture initiale de la notion.

Dix exercices distincts et 28 questions. Identifiants : 4078,4085,4074,4076,4083,4075,4080,4077,4092,4093 ; onze variantes retirées avec motif, aucun nouvel identifiant. Chaque question a méthode, étapes et résultat encadré ; chaque exercice a erreur fréquente et solution courte. La synthèse vérifie le pavage matériel avant l'achat de boîtes entières, puis le budget.

23 figures originales à 24 emplacements : trois images de cours remplacées, une image d'exercice remplacée, vingt emplacements ajoutés. Les deux autres anciennes images d'exercices se trouvent dans les variantes retirées. Toutes les figures utiles sont présentes dans l'énoncé et complétées en vert dans la correction. Comparaisons sans mesures, pavages exacts, ovale encadré, contours et surfaces séparés. Compilation 23/23, sans avertissement ni tolérance ; largeurs 317 à 664 px. Trois planches de relecture inspectées intégralement, aucun chevauchement ni coupure observé.

`verif_302.py` : 254 contrôles exacts réussis, dont 56 égalités extraites des textes et recalculées, conversions, aire de chaque polygone par une méthode indépendante, inclusion après rotation, recomposition du L, comptage géométrique exact des carreaux et demi-carreaux de l'ovale, minimum de boîtes et budget. Les sources sauvegardées sont identiques octet pour octet. Le contrôle vérifie aussi l'absence de caractères de contrôle et de commandes LaTeX tronquées.

Contrôle navigateur final : zéro problème. 64 vues testées sur téléphone 390 px et ordinateur 1280 px, 51 captures finales conservées. Première passe : cours intégral, fiche et les dix énoncés/corrigés mobiles relus ; figures sans chevauchement, coupure ou réponse dans l'énoncé. Deux signes de multiplication mal échappés dans le script de rédaction ont été repérés visuellement puis corrigés ; contrôle ciblé ajouté. Le titre de synthèse a été simplifié. Seconde passe finale terminée sans problème ; les vues modifiées ont été relues. Nombres et unités liés par des espaces insécables, fiche courte. Journaux : `302_verification.log`, `302_captures.log`.

**État : prêt**, aucun point bloquant. Publication après sauvegarde et simulation, puis vérification de la production.


### Publication vérifiée — 302

Mis en ligne et relu le 2026-11-10 à 14 h 26 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 23 figures distinctes à 24 emplacements. **141 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `302_integrale_avant_publication_20261110-142442.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 11 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 11, 'curriculum.ExerciceImage': 2}. Journaux : `302_simulation.log`, `302_publication.log`, `302_retrait.log`, `302_relecture_publication.log` et JSON de preuve.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, choix du propriétaire « tout refaire »)

- Avant : cours 4 900 car., corrigés 1 200 car. en moyenne, 0 « À retenir », 28 questions, fiche sans figure ; expressions « 4 + 2 ÷ 2 » dans deux figures (priorités opératoires = 5e).
- Figures : « 4 + 2 ÷ 2 » remplacé par « 4 + 1 = 5 cm² (deux demis font un carreau) », idem pour le corrigé ; fiche 241 : 2 figures.
- Cours 303 (≈ 14 000 car. : découpage, quadrillage, encadrement, unités carrées et facteur 100, rectangles de même aire, ajout/retrait, dallage, peinture, pelouse, aire ≠ périmètre).
- Exercices : mêmes 10 Id ; 12 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout ; espaces insécables avant les unités.
- Contrôles : verif_302 339/0 ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 15 h 03 (sauvegarde avant_import_20261116-150256.json).

## Reprise des schémas — 16/11 22 h 51
- 10 schémas ajoutés : 1 dans le cours (partie I, aire et périmètre d'un même rectangle) et 9 dans les corrigés de la question 4 (4078, 4085, 4074, 4076, 4075, 4080, 4077, 4092, 4093). 4083 (raisonnement sur la finesse du quadrillage) garde ses trois figures.
- Contrôles : verif_302 360/0 ; controle_pedagogie conforme ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 16/11 à 22 h 51 (sauvegarde avant_import_20261116-225116.json).

## Reprise des schémas — 17/11 21 h 48
erreur écrite comme fausse égalité réécrite en mots (4077 « 3+2=5 m² ») ; erreur mal formulée corrigée (4075 « carré de même périmètre qu'un autre ») ; 4 erreurs placées sous leur question (4076, 4083, 4077, 4085) ; ovale (4083) redessiné : un demi-carreau compté intérieur touchait la courbe, comptages 5 / 16 / 21 inchangés ; figure des périmètres (4085) : étiquettes 1 et 2 qui se lisaient « 12 » ou posées dans la figure, replacées ; 20 remarques en double retirées, 25 vraies erreurs ou vérifications ajoutées

## 01/12 — Transition texte → images (CM2 12/21), en ligne à 18 h 37

- Corrigés des 10 exercices réécrits en entier (transition_302.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice.
- 17 figures nouvelles : 7 dans le cours (superposer, découper un parallélogramme, demi-carreaux, pièce en L, conversion dm² → cm², carreau de 4 cm², mètre carré), 1 dans les énoncés (timbre, dalle, sol d'une salle), 9 dans les corrigés (surface tournée puis découpée, unité de 4 cm², conversion, encadrement, coin retiré, dalles et boîtes).
- Aires recalculées en fractions exactes (TRX) ; nombres et unités d'aire inséparables.
- Cours réécrit (14 812 → 4 503 car., 12 figures) ; fiche : quatre images.
- Mesures : 0,72 image/question, 217 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_302.py = verif_302_origine.py (328) + verif_transition_302.py (238) ; aucun exercice retiré.
