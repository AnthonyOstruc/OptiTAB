# 310 — Comprendre et comparer des chances

## Refonte du 10 novembre 2026

Travail direct par Codex, sans sous-agent. Sauvegarde préalable `sauvegardes/310_source_initiale/`, conversion unique, état et file en cours. Aucun git ; aucune écriture en production pendant la rédaction.

Cours 311 et fiche 249 entièrement réécrits : issues et évènements, dé/couleurs/cartes, équiprobabilité, comparaison et moitié, indépendance, arbre de deux lancers, tableau de deux tours de roue. Dix tâches distinctes : 4242, 4243, 4246, 4249, 4255, 4251, 4252, 4254, 4257, 4262. Trente questions, corrigés méthode/étapes/résultat, erreur fréquente et solution courte. Onze variantes retirées avec motifs, aucune création.

26 figures à 26 positions : six de cours et dix paires. Énoncés : second niveau d'arbre et couples à compléter, tableaux de couples sans valeurs, huit jetons à colorier ; figures de données sans comptes-réponses. Corrigés : constructions et chances ajoutées en vert ; le prochain résultat aléatoire demeure inconnu, même dans le corrigé. Lettres R/V/B pour distinguer les couleurs, y compris sans vision des couleurs. Roue inégale découpée en quarts égaux pour justifier les chances.

`verif_310.py` : 285 contrôles réussis, dont 21 égalités extraites. Énumération indépendante des 52 cartes et de toutes les listes favorables ; produits cartésiens pour les lancers et les tours de roue ; indépendance par prolongements des mêmes passés ; cas contraire, moitié, modification minimale et règle finale vérifiés par fractions exactes. Secteurs TikZ, nombres de jetons, seize couples et positions réelles ligne/colonne contrôlés. Un caractère de formule mal encodé dans la rédaction initiale a été détecté et corrigé dans le rédacteur avant validation. Structure exacte de l'importeur, rubriques et intégrité des sources contrôlées.

Première compilation 26/26, trois planches intégralement inspectées. Finition de onze images : en-tête de case raccourci pour dégager le quadrillage, légendes d'arbres repliées sur deux lignes, jetons alignés en rangées équilibrées. Reprise 11/11 sans collision et sans tolérance ajoutée ; figures concernées revues en pleine taille, planches finales régénérées.

Vérification finale `verifier_notion.py --navigateur` : zéro problème sur 64 vues téléphone et ordinateur. Captures finales enregistrées et passe téléphone complète : les quatre parties du cours, la fiche, les dix énoncés et les dix corrigés, ainsi que les solutions courtes initiale et finale, tous inspectés. Aucun chevauchement de texte et trait, débordement, image manquante ni erreur de formule repéré. Les comptes sont justifiés par des listes et les conditions d'équiprobabilité sont précisées. Dossier prêt pour sauvegarde intégrale et simulation avant publication.


### Publication vérifiée — 310

Mis en ligne et relu le 2026-11-10 à 20 h 09 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 26 figures distinctes à 26 emplacements. **147 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `310_integrale_avant_publication_20261110-200813.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 11 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 11, 'curriculum.ExerciceImage': 4}. Journaux : `310_simulation.log`, `310_publication.log`, `310_retrait.log`, `310_relecture_publication.log` et JSON de preuve.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, choix du propriétaire « tout refaire »)

- Avant : cours 5 930 car., corrigés 1 240 car. en moyenne, 0 « À retenir », 30 questions, fiche sans figure.
- Figures : 26 conservées (comptes vérifiés) + 1 nouvelle (ligne des chances : impossible, peu de chances, une chance sur deux, beaucoup de chances, certain, avec exemples du dé et de la pièce) ; fiche 249 : cette ligne et l'arbre de deux lancers.
- Cours 311 (≈ 14 000 car. : hasard courant, évènement à plusieurs issues, lister sans oublier, vérifier les conditions, roue inégale, cartes rouges, tirage au sort, contraire, construire un sac, sacs de totaux différents par copies, situer un évènement, dix lancers, expérience en classe, dé sans mémoire, avec ou sans remise, compter les chemins, pièce puis dé, arbre ou tableau, somme 4, doubles, jeu équitable, au moins/exactement/aucun), conforme à COUVERTURE.md (chances en mots, ni nombre entre 0 et 1, ni pourcentage, ni produit de probabilités).
- Exercices : mêmes 10 Id ; 10 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout (corrigé moyen 3 052 car.).
- Contrôles : verif_310 321/0 ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 16 h 04 (sauvegarde avant_import_20261116-160401.json).

## Reprise des schémas — 16/11 23 h 26
- 10 schémas ajoutés dans les corrigés de la question 4 (4242, 4243, 4246, 4249, 4255, 4251, 4252, 4254, 4257, 4262) : dé, sacs de jetons, roue, cartes, lancers, arbre, tableau des doubles.
- Contrôles : verif_310 342/0 ; controle_pedagogie conforme ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 16/11 à 23 h 26 (sauvegarde avant_import_20261116-232558.json).

## Reprise des schémas — 17/11 22 h 15
listes ambiguës corrigées dans les solutions (« 2,4,6 », « 1,2,3,4 » lisibles comme des nombres à virgule ; « V,V,V,B… ») ; erreur incohérente réécrite (4242 « 6 issues : pair ou impair ») ; erreur sur l'as replacée sous la question des figures (4249) ; 10 erreurs générales en double retirées ; 26 redites retirées, 26 vraies vérifications ou erreurs ajoutées ; schémas tous contrôlés, aucun à changer

## 01/12 — Transition texte → images (CM2 20/21), en ligne à 19 h 51

- Corrigés des 10 exercices réécrits en entier (transition_310.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice.
- 15 figures nouvelles : 5 dans le cours (compter les favorables, pair et impair, même total, avec ou sans remise, comparer à la moitié), 10 dans les corrigés (certain et impossible, bleu et pas bleu, roue inégale, piques et as, deux sacs et la moitié, dix lancers, exactement et au moins, tableau des sommes, un jeton recolorié, deux jeux sur 16).
- Issues listées et comptées, chances comparées en fractions exactes (TRX) ; écriture de correspondance.json réservée au lancement direct de figures.py.
- Cours réécrit (14 137 → 4 131 car., 12 figures) ; fiche : quatre images.
- Mesures : 0,75 image/question, 207 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_310.py = verif_310_origine.py (376) + verif_transition_310.py (254) ; aucun exercice retiré.
