# CM2 — 299 Calculer avec les nombres décimaux

## Refonte du 9 novembre, reprise et finition du 10 novembre 2026

État : **prêt pour relecture et publication par l'orchestrateur**. Aucun import, aucune commande Django, aucune écriture en base, aucun git. Toutes les modifications sont limitées au dossier 299. Source initiale du 9 novembre et sauvegarde `sauvegardes/299_source_initiale/` conservées octet pour octet ; conversion non relancée.

- Textes originaux rédigés le 9 novembre repris et contrôlés, sans nouvelle rédaction générale : cours 300, fiche 238 et dix exercices distincts. Le cours part de rubans, prix et partage de litres, explique les rangs, échanges, petite unité, quotient exact et contrôles. Formulations précisées le 10 : valeur représentée par les chiffres lors de ×10 ; décomposition explicite des unités et dixièmes de 8,6+7,8.
- Dix identifiants conservés : **4011, 4012, 4023, 4020, 4018, 4022, 4026, 4025, 4029, 4031**. Trois découvertes, trois entraînements, trois problèmes et une synthèse. Chaque question possède méthode, étapes et résultat ; chaque exercice contient un avertissement pédagogique et une solution courte. Onze retraits motivés dans `exercices_retires.txt`, aucun nouvel identifiant.
- Programme officiel et exemples Éduscol vérifiés : voir `COUVERTURE.md`. Produit décimal par entier à plusieurs chiffres, cinq divisions à dividende décimal et diviseur à un chiffre (dont exemple de cours), résultats exacts au centième maximum. Pas de produit de deux décimaux, de division par un décimal ni d'arrondi au dixième/centième. Moitiés des huit impairs 1–15 et toutes les procédures mentales ciblées explicitement couvertes.
- **25 figures originales** à **25 emplacements** : une ancienne image de cours remplacée et vingt-quatre emplacements ajoutés, aucune ancienne image conservée. Style des livres : additions, échanges de soustractions, produit entier en dixièmes, cinq potences complétées et une vierge, tableaux de rangs et schémas des problèmes. Énoncés sans réponse ; éléments calculés en vert. Virgule des potences entre colonnes, pas constant des chiffres, opérations empilées, signe + devant le second produit partiel. Toutes les figures ont été vues, ainsi que les trois planches finales ; figures également relues et validées par l'orchestrateur. Aucun chevauchement restant ni tolérance ajoutée. La première compilation a signalé un point d'interrogation sur la barre de séparation des rangs : déplacé puis recompilé avec succès. Compilation finale des huit supports corrigés : 8/8, les dix-sept autres étaient déjà validés.
- `verif_299.py` : **399 contrôles exacts réussis** avec fractions rationnelles et SymPy : résultats, intermédiaires, échanges, retenues, produits partiels, moitiés, changements de rang, coordonnées de chaque chiffre des potences, identifiants, structure pédagogique et préservation des sources.
- `verifier_notion.py --navigateur` : **OK, zéro problème** (`299_verification.log`). Contrôle des 64 vues du cours, de la fiche et des dix exercices × trois onglets, en téléphone 390 px et ordinateur 1280 px.
- Captures finales : **53 PNG** dans `captures_finales/`, journal `299_captures.log` : **aucun problème détecté**. Une passe finale de captures, avec `.ap-top` statique pour ne pas masquer les cartes. Cours entier en quatre vues, fiche entière (390 × 1 431 px, moins de deux écrans), énoncés et corrigés représentatifs 4011, 4023 et 4031 regardés à l'œil : formules complètes, poses lisibles, figures sans débordement.

Remarque de moteur : l'aperçu affiche un badge « Entraînement » pour le titre « Synthèse » ; le titre final du fichier est bien « Synthèse - Préparer des achats et vérifier la monnaie ». Aucun fichier d'outil ou de rendu modifié.

**Aucune publication réalisée par cet agent.** L'orchestrateur garde la relecture finale et la publication avec sauvegarde, simulation, import et retrait des onze exercices.


### Publication vérifiée — 299

Mis en ligne et relu le 2026-11-10 à 09 h 26 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 25 figures distinctes à 25 emplacements. **144 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `299_integrale_avant_publication_20261110-091946.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 11 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 11}. Journaux : `299_simulation.log`, `299_publication.log`, `299_retrait.log`, `299_relecture_publication.log` et JSON de preuve.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, choix du propriétaire « tout refaire »)

- Avant : cours 7 000 car., corrigés 1 410 car. en moyenne, 0 « À retenir », 8 exercices sous 4 questions, fiche sans figure, signe « − » dans une étiquette de schéma.
- Cours 300 (≈ 14 000 car., 6 figures dont les moitiés successives ; tableau des rangs, ticket de caisse, recette, choix de l'opération) ; fiche 238 (2 figures).
- Exercices : mêmes 10 Id ; 8 questions ajoutées ; « À retenir », erreurs fréquentes et points méthode partout ; figures de corrigé nouvelles (moitiés successives 260 → 32,5, rouleau en six morceaux avec chutes).
- Contrôles : verif_299 543/0 ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 14 h 32 (sauvegarde avant_import_20261116-143224.json).

## Reprise des schémas — 16/11 22 h 35
- 11 schémas ajoutés : 2 dans le cours (partie V, sauts en dixièmes 3,8 + 4,7 ; partie VII, étapes du problème des ballons) et 9 dans les corrigés de la question 4 (4011, 4012, 4023, 4020, 4018, 4022, 4026, 4025, 4029) : addition posée, tableaux de rangs, divisions posées, chaînes de calcul, budget sur une droite.
- Quotients des potences écrits avec la virgule décimale serrée (1,9 et non 1, 9), y compris dans les potences existantes.
- verif_299 : contrôles des potences généralisés, source initiale conservée.
- Contrôles : verif_299 555/0 ; controle_pedagogie conforme ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 16/11 à 22 h 35 (sauvegarde avant_import_20261116-223518.json).

## Reprise des schémas — 17/11 21 h 28
131 calculs refaits justes ; 37 figures relues (retenues, échanges, potences) ; « erreur » qui disait « ce n'est pas faux » remplacée par une vraie erreur (4022) ; 6 doublons retirés, 8 erreurs fréquentes utiles ajoutées ; 4 replacées ; 555 contrôles OK

## 01/12 — Transition texte → images (CM2 9/21), en ligne à 18 h 10

- Corrigés des 10 exercices réécrits en entier (transition_299.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice.
- 14 figures nouvelles : 4 dans le cours (estimer avant de calculer, division par 10, 100, 1 000, multiplier par 5, multiplier en millimètres), 2 dans les énoncés (tableau de numération des nombres à calculer, moitiés successives à trouver), 8 dans les corrigés (estimation des rubans, dixièmes sur une graduation, échange de millièmes, double et moitié, bobines, attaches, achats, addition des graines) ; l'image « division par 10, 100, 1 000 » reprise au corrigé 4020 Q2.
- Valeurs recalculées en fractions exactes (TRX).
- Cours réécrit (14 747 → environ 4 030 car., 12 figures) ; fiche : quatre images.
- Mesures : 0,80 image/question, 202 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_299.py = verif_299_origine.py (394) + verif_transition_299.py (245) ; MathJax 480 formules, 0 erreur ; aucun exercice retiré.
