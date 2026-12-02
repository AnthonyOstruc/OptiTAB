# CM2 — 297 : Additionner, soustraire et multiplier des entiers

## Refonte du 9 novembre 2026

État : **prêt** après contrôles exacts, navigateur et relecture visuelle. Publication réservée à l'orchestrateur.

Intervention limitée au dossier 297. Export frais préservé et sauvegardé dans `sauvegardes/297_source_initiale/source_en_ligne/`, conversion initiale exécutée une seule fois avant `en_cours`. Aucune écriture en base, aucune commande Django, aucun git, aucun travail dans un autre dossier.

- Cours 298 et fiche 236 entièrement refaits : situations concrètes et sens des opérations, vocabulaire, alignement des rangs, retenues de l'addition, échanges de la soustraction à travers les zéros, produits partiels et retenues de la multiplication, choix mental/posé, regroupements, décomposition, compensation, nombres ronds, une/deux paires de parenthèses séparées ou imbriquées, estimation et contrôle exact. Rappels explicites des tables avec égalités à trou, doubles/moitiés usuels, multiples de 25 jusqu'à 100, six paires de facteurs de 60. Division et décimaux laissés à 298/299. Sources et correspondance avec les compétences dans `COUVERTURE.md`.
- **10 exercices distincts, 34 questions**, progression 3 découvertes / 3 entraînements / 3 problèmes / 1 synthèse. Identifiants conservés : 3969, 3970, 3971, 3979, 3978, 3980, 3983, 3984, 3988, 3989. Onze variantes retirées avec raisons précises, aucun nouvel identifiant. Chaque question possède méthode, étapes détaillées et résultat encadré ; chaque exercice une erreur fréquente ou une vérification et une solution courte.
- La recherche 3988 examine tous les nombres possibles de lots A, de zéro à cinq, élimine les compléments impossibles et calcule le coût des deux commandes possibles : minimum justifié. Zéro lot est explicitement autorisé, exactement 54 cahiers sont demandés ; aucune équation à deux inconnues ni quotient posé. La synthèse précise que l'école finance toute la sortie, sans ambiguïté avec un paiement par les familles ; les groupes de calcul sont explicités par deux paires de parenthèses.
- **20 figures originales à 20 emplacements**, style livre : poses sans résultat puis complétées, retenues alignées par rang, échanges montrés dans les colonnes, calcul des produits par chacun des deux chiffres du multiplicateur, produits partiels, deux cartes séparées de décomposition, arbre des groupes imbriqués, stocks chronologiques, comparaison par trois barres égales, données et bilan de la sortie. Réponses en vert, énoncés et textes alternatifs sans résultat demandé. Une ancienne image remplacée, aucune ancienne image conservée dans le contenu final.
- Compilation 20/20 sans tolérance ni chevauchement. Les trois planches complètes ont été regardées. Après revue de la coordination : deux boîtes de calcul séparées remplacent une barre de décomposition non proportionnelle ; deux virgules parasites après les signes des flèches de bibliothèque sont supprimées. Seuls les quatre PNG concernés ont été recompilés, puis toutes les planches ont été recomposées.
- `verif_297.py` recalcule les égalités et intermédiaires, les algorithmes de l'addition/multiplication chiffre par chiffre, les échanges à travers les zéros, chaque produit partiel, les faits numériques, tous les cas de recherche et tous les coûts, les valeurs/rangs des figures, l'intégralité des identifiants et des 34 corrections, et l'intégrité de la source fraîche.

Première passe téléphone : cours entier (quatre tranches), fiche, énoncés et corrigés des opérations posées, groupes de calcul, commandes et sortie. Le tableau des six cas est lisible sans défilement horizontal. Finitions groupées : vérification de la valeur après échanges dans 3970 répartie en trois égalités courtes ; les deux petits produits de 3971 empilés dans le même PNG pour agrandir leurs chiffres ; montants et symbole € reliés par des espaces insécables pour éviter une devise isolée. Les quatre compensations de 3979 sont également expliquées en deux égalités courtes chacune, sans point isolé. Aucun résultat modifié. Dernière vérification exacte : **344 contrôles réussis**.

## Contrôles de rendu

`verifier_notion.py --navigateur` : **OK, zéro problème**, journal `297_validation_finale.log`. Contrôle des 64 vues : cours, fiche, dix exercices × trois onglets, téléphone et ordinateur.

Captures : `captures_finales/`, **53 PNG**, journal `297_captures_finales.log` (« Aucun problème détecté »). Capteur local `297_capturer.mjs` avec l'en-tête d'aperçu statique pendant les captures longues, sans modification des outils partagés ni du moteur du site. Après les deux passes groupées, la seule finition textuelle de 3979 a été recapturée à deux largeurs par `297_capturer_finition.mjs` ; journal `297_captures_finition.log`.

Relecture finale : cours entier et fiche, énoncés/corrigés des exercices1/2/3/6/9/10, faits numériques et solution de3979. Dernières captures modifiées3970/3971/3988 et3979 regardées : rangs et retenues lisibles, produits empilés plus grands, égalités courtes, tableau complet sans défilement, devises inséparables de leur montant. Fiche sous deux écrans de téléphone. La coordination a approuvé les20 figures et les captures finales des opérations, de la recherche et de la sortie. Aucun point en suspens, aucune publication effectuée ; `etat.json = pret`.


### Publication vérifiée — 297

Mis en ligne et relu le 2026-11-09 à 18 h 57 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 20 figures distinctes à 20 emplacements. **129 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `297_integrale_avant_publication_20261109-185441.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 11 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 11}. Journaux : `297_simulation.log`, `297_publication.log`, `297_retrait.log`, `297_relecture_publication.log` et JSON de preuve.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, choix du propriétaire « tout refaire »)

- Avant : cours 7 000 car., corrigés 1 540 car. en moyenne, 0 « À retenir », 34 questions, fiche sans figure.
- Cours 298 (≈ 14 000 car., 5 figures dont 2 nouvelles : sauts « compléter à la dizaine » et « compenser ») ; fiche 236 (2 figures).
- Exercices : mêmes 10 Id ; 7 questions ajoutées (41) ; « À retenir », erreurs fréquentes et points méthode partout ; figure de corrigé nouvelle pour 3979 (sauts sur une droite).
- Espaces insécables entre montants et € rétablis (contrôle de verif_297).
- Contrôles : verif_297 480/0 ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 14 h 15 (sauvegarde avant_import_20261116-141545.json).

## Reprise des schémas — 16/11 22 h 22
- 13 schémas ajoutés : 3 dans le cours (barres « trois fois plus », arbre de calcul 40 − (2 × (9 − 3)), estimation 9 000 / 9 724 sur une droite) et 10 dans les corrigés de la question 4 (3969, 3970, 3971, 3979, 3978, 3980, 3983, 3984, 3988, 3989).
- verif_297 : sommes et retenues recalculées, valeurs des nouvelles figures vérifiées.
- Contrôles : verif_297 498/0 ; controle_pedagogie conforme ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 16/11 à 22 h 22 (sauvegarde avant_import_20261116-222215.json).

## Reprise des schémas — 17/11 21 h 23
313 calculs refaits justes ; 34 figures relues (retenues vérifiées colonne par colonne) ; explication fausse corrigée (3989 : 72 élèves, pas 72 €) ; figure et texte accordés (3979) ; 3 doublons retirés, 3 erreurs fréquentes ajoutées ; 7 replacées ; 505 contrôles OK

## 01/12 — Transition texte → images (CM2 7/21), en ligne à 17 h 54

- Corrigés des 10 exercices réécrits en entier (transition_297.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 41 questions ; un « À retenir » par exercice.
- 16 figures nouvelles : 4 dans le cours (soustraction à travers les zéros 5 000 − 1 236, parenthèses qui changent le résultat, multiplier par 10, 100, 1 000, multiplier par 5), 2 dans les énoncés (graduation autour de 457, lots de cahiers), 10 dans les corrigés (estimation, addition de contrôle, 407 × 26 par 400 + 7, regroupements, produit facile, groupe d'abord, trois fois autant, recherche des commandes, coûts, places du car) ; l'image « compenser » du cours reprise au corrigé 3979 Q2.
- Nombres dessinés recalculés (TRX) ; les dictionnaires d'opérations du chapitre restent intacts (clé provisoire retirée aussitôt).
- Cours réécrit (14 739 → environ 4 050 car., 12 figures) ; fiche : quatre images.
- Mesures : 0,76 image/question, 210 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_297.py = verif_297_origine.py (356) + verif_transition_297.py (250) ; MathJax 436 formules, 0 erreur ; aucun exercice retiré.
