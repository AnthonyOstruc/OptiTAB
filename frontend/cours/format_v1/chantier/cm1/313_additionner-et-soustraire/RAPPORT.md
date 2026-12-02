# 313 — Additionner et soustraire

## Reprise du 11 novembre 2026

Travail direct de Codex, sans sous-agent. AGENTS, consigne primaire, GUIDE, FORMAT et consigne de chapitre de 5e appliqués. Aucune intervention dans les chantiers 6e et MPSI ; aucun git. Programme officiel CM1 et chapitre/corrigé du livre interne relus ; capacités et répartition dans `COUVERTURE.md`.

État initial issu de l’export en lecture seule du contexte 51, conservé intégralement dans `sauvegardes/313_source_initiale/`. Conversion unique ; les deux encadrés non fermés de la source ont été remplacés par la nouvelle rédaction. Cours 314 et fiche 252 réécrits, même titre que la notion.

Dix exercices gardés et réécrits : 4302, 4303, 4305, 4307, 4306, 4311, 4310, 4313, 4312, 4315. Cinq retraits explicitement motivés dans `exercices_retires.txt` : 4304, 4308, 4309, 4314, 4316. Capacités réintégrées aux tâches conservées ou attribuées à leur notion de calcul ; aucun nouvel identifiant.

## Pédagogie et figures

Trois découvertes, trois entraînements, trois problèmes, une synthèse ; trente questions corrigées. Le cours explique les chiffres de retenue et les quantités après échanges, au lieu de montrer seulement le résultat. Les problèmes font distinguer un tout et ses parties, la quantité la plus grande et la plus petite, l’ajout et le retrait, l’histoire suivie puis inversée. Les parenthèses et les limites d’une estimation sont explicitement travaillées.

Trente figures produites et relues : six cours, vingt-quatre exercices. Trois anciennes images à remplacer, vingt-sept créations ; aucun ancien propriétaire d’image retiré. Compilation native avec `figures_livre.py --jobs 2`, verrous partagés respectés. Schémas d’énoncé sans valeurs réponses, corrections en vert. Les colonnes des opérations sont alignées par les unités ; les quantités supérieures à neuf sont nommées « après échanges ».

## Contrôles

`verif_313.py` : 513 contrôles exacts, dont 120 calculs extraits des textes. Vérification indépendante des résultats, des compléments, des compensations, des deux expressions à parenthèses, des bornes, des places, des collections, des mouvements de stock et du parcours. Extraction des valeurs TikZ : chiffres, retenues, quantités après échanges, rangées, résultats verts ; recomposition de la valeur initiale ; proportions et continuité des barres ; positions et valeurs des chaînes de calcul. Sources initiales et correspondances vérifiées.

`verifier_notion.py --navigateur` : zéro problème. `313_capturer.mjs` : 64 vues contrôlées sur téléphone 390 px et ordinateur 1280 px, zéro débordement, formule cassée, image absente ou bloc en erreur. Captures dans `captures_finales/` ; journaux `313_calculs.log`, `313_verification.log`, `313_captures.log`.

Première passe visuelle complète : quatre planches des trente figures, quatre parties du cours, fiche, dix énoncés et dix corrigés téléphone, solutions extrêmes. Espacement suffisant, aucune étiquette sur un trait, aucun chevauchement ni figure tronquée. Une chaîne du cours trop réduite a été découpée en trois lignes alignées ; seconde passe limitée aux parties concernées et à une précision de vocabulaire sur l’estimation. Recalcul et contrôles navigateur finaux réussis. Les limites des captures successives ne sont pas des coupures de la page.

Publication autorisée par le propriétaire, limitée à 313 et précédée d’une sauvegarde intégrale et d’une simulation. Preuve de conformité des textes et des images stockées à ajouter après la mise en ligne.


### Publication vérifiée — 313

Mis en ligne et relu le 2026-11-11 à 09 h 25 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 30 figures distinctes à 30 emplacements. **159 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `313_integrale_avant_publication_20261111-092307.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 5 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 5}. Journaux : `313_simulation.log`, `313_publication.log`, `313_retrait.log`, `313_relecture_publication.log` et JSON de preuve.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, choix du propriétaire « tout refaire » + « des schémas partout » pour les petites classes)

- Avant : cours 6 240 car., corrigés 1 190 car. en moyenne, 0 « À retenir », 30 questions, fiche sans figure.
- Figures : 30 conservées (toutes recalculées ; signe moins typographique corrigé dans les schémas de stock) + **13 nouvelles** : cours (soustraction par sauts, arrondir pour estimer, parenthèses en deux chaînes) et un schéma vert dans le corrigé de chaque question 4 (4 658 + 3 495 posée, 7 000 − 3 456 posée, 478 + 99 par 500, complément 2 860 → 5 000, vérification 8 049 − 2 067 par sauts, 5 274 − 1 896 posée, barres 980/220, comparaison Mila/Lou, stock avec livraison de 3 000, parcours 700/580/720) ; fiche 252 : soustraction posée et sauts.
- Cours 314 (≈ 14 000 car.).
- Exercices : mêmes 10 Id ; 10 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout (corrigé moyen 3 132 car., 22 figures dans les corrigés).
- Contrôles : verif_313 689/0 (247 calculs) ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 16 h 32 (sauvegarde avant_import_20261116-163236.json).

## Reprise des schémas — 17/11 20 h 14
Calculs : 254 refaits, 0 faux (seule égalité fausse : la proposition de Sami, voulue). 1 schéma corrigé (4313 Q4 affichait « Ensemble : 844 », hors sujet → comparaison Noé/Lou) ; unité km et valeur calculée en vert (4315 Q4) ; 9 erreurs fréquentes replacées ; 2 doublons retirés (4315).

## 01/12 — Transition texte → images (CM1 2/21), en ligne à 20 h 13

- Corrigés des 10 exercices réécrits en entier (transition_313.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice ; 131 formules vérifiées par le contrôle.
- 14 figures nouvelles : 3 dans le cours (vérifier par l'addition, compléter par sauts, échanges à travers les zéros), 11 dans les corrigés (estimation et contrôle, addition de vérification, même écart, regroupement, plausibilité, ≈ ou =, bornes, places restantes, cartes, stock remonté, étapes du parcours).
- figures.py : écriture de correspondance.json réservée au lancement direct ; une figure d'origine recompilée seule après une erreur du cache des polices.
- Cours réécrit (14 046 → 3 652 car., 12 figures) ; fiche : quatre images.
- Mesures : 0,82 image/question, 199 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_313.py = verif_313_origine.py (626) + verif_transition_313.py (261) ; aucun exercice retiré.
