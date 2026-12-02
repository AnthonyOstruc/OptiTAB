# 317 — Découvrir les fractions

## Refonte du 11 novembre 2026

Travail direct sans sous-agent, autorisation de poursuivre tout le CM1 chapitre par chapitre. AGENTS et consignes OptiTAB v1 appliqués. Aucun git ; aucun accès aux chantiers interdits. Source initiale copiée intégralement dans `sauvegardes/317_source_initiale/`. Une conversion initiale ; deux encadrés non fermés remplacés par une réécriture complète.

Cours 318, fiche 256 et dix exercices réécrits. Identifiants conservés : 4362, 4363, 4365, 4366, 4368, 4369, 4370, 4373, 4376, 4374. Retraits prévus : 4364, 4367, 4371, 4372, 4375 ; aucun n'a d'image initiale. Les réunions et retraits de parts de 4372 seront développés dans 318. Lecture du programme, du livre et du corrigé ; détail dans `COUVERTURE.md`.

Points pédagogiques : unité de référence explicite, égalité des aires plutôt que des formes, fractions au-delà de 1, multiples de fractions unitaires, décomposition et recomposition, encadrement strict ou avec égalité selon le cas. Les erreurs proposées aux élèves sont signalées comme fausses et contrôlées séparément. Construction de longueur avec reports sans trou ni superposition. Les unités de la petite et de la grande plaque sont distinguées.

Vingt-huit figures nouvelles : sept de cours, une de fiche et deux pour chacun des dix exercices. Bleu pour les données, vert pour les compléments du corrigé. Aucun nombre réponse inscrit sur un schéma d'énoncé. Les dessins à dénombrer conservent leurs données graphiques.

## Contrôles avant publication

`verif_317.py` : 458 contrôles réussis, dont 104 calculs extraits du texte ; fractions exactes avec Sympy, décompositions, encadrements, partages, recompositions et erreurs proposées. Les surfaces colorées du TikZ final, les rayons et secteurs du disque, l'identité des carreaux, les vingt-trois reports du ruban et les correspondances d'images sont contrôlés indépendamment.

Vingt-huit figures compilées, quatre planches intégralement relues. Un titre placé trop près de la grande plaque a été déplacé ; les deux figures de plaques et la bande unité de synthèse ont été recompilées et relues. Aucun chevauchement ni texte sur trait restant. `verifier_notion.py --navigateur` : zéro problème ; 64 vues téléphone et ordinateur : zéro débordement, formule en erreur ou image manquante. Cours entier (trois captures), fiche et dix exercices (énoncés et corrigés) relus visuellement sur téléphone : lisibles, espacés, sans réponse inscrite dans les dessins d'énoncé. Dossier prêt. Aucune écriture en production avant sauvegarde intégrale et simulation validée.


### Publication vérifiée — 317

Mis en ligne et relu le 2026-11-11 à 11 h 53 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 28 figures distinctes à 28 emplacements. **153 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `317_integrale_avant_publication_20261111-115226.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 5 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 5}. Journaux : `317_simulation.log`, `317_publication.log`, `317_retrait.log`, `317_relecture_publication.log` et JSON de preuve.


### Audit final CM1 — 13 novembre 2026

Exemple de recomposition du cours remplacé par quatre unités et un sixième, soit 25 sixièmes. Exercices et fiche inchangés. Calculs, figures et captures de cours sur téléphone/ordinateur relus. Mise à jour limitée à six cours et neuf images de cours, sans suppression ; sauvegarde intégrale et copie des anciens fichiers dans `_coordination_20261110/`. 153 contrôles en production réussis après mise à jour. Vérificateur complémentaire commun : `cm1_audit_verifier.py`. Les fichiers finaux font foi ; ne pas relancer les anciens scripts de rédaction, qui correspondent à la première version du chapitre.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, « tout refaire » + « des schémas partout »)

- Avant : cours 4 530 car., corrigés 1 170 car. en moyenne, 0 « À retenir », 30 questions, fiche avec une seule figure.
- Figures : 28 conservées (vérifiées) + **13 nouvelles** : cours (numérateur/dénominateur sur une bande, comparer 3/4, 4/4 et 5/4 à 1 avec des bandes de même taille, 3/4 d'une collection de 12 jetons) et un schéma vert dans le corrigé de chaque question 4 (disque à la moitié, 4/5, 3/6, 7/3, 11/4, 9/2, cinq galettes pour deux, 2/5 d'une frise, plaque de 8, ruban de 9/4) ; fiche 256 : deux figures.
- Cours 318 (≈ 14 000 car.), conforme à COUVERTURE.md (pas de comparaison de fractions entre elles, ni d'addition, ni de demi-droite : chapitre 318).
- Exercices : mêmes 10 Id ; 10 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout (corrigé moyen 3 148 car.).
- Contrôles : verif_317 604/0 (199 calculs) ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 18 h 53 (sauvegarde avant_import_20261116-185257.json).

## Reprise des schémas — 17/11 20 h 24
Calculs : 204 refaits, 0 faux (3 égalités fausses voulues : Inès, « Ne pas écrire »). 3 schémas refaits : disque corrigé (secteurs restés bleus, légende « bleus » cohérente) ; disque Q4 avec les mêmes secteurs que l'énoncé + 1 huitième vert ; plaque C (moitié ET quart montrés, titre juste). 1 doublon retiré ; 10 erreurs fréquentes replacées.

## 01/12 — Transition texte → images (CM1 6/21), en ligne à 20 h 46

- Corrigés des 10 exercices réécrits en entier (transition_317.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice ; 157 calculs (fractions comprises) extraits et vérifiés par le contrôle.
- 15 figures nouvelles : 2 dans le cours (onze quarts sur une demi-droite graduée, huit quarts = deux unités), 13 dans les corrigés (trois quarts et huit sixièmes, partie blanche du disque, cases restantes, morceaux inégaux contre tiers, bleu = deux blancs, comparaison à 1, vingt-trois sixièmes, quinze et zéro cinquièmes, encadrements sur la demi-droite, sept galettes distribuées, quinze vingtièmes, moitié et quart de la même plaque, ruban et erreur de Noé).
- Une figure reprise à la relecture (titres de colonnes du tableau 4366 qui se chevauchaient).
- Cours réécrit (14 009 → 3 674 car., 12 figures) ; fiche : quatre images.
- Mesures : 0,82 image/question, 211 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_317.py = verif_317_origine.py (624) + verif_transition_317.py (261) ; MathJax 333 formules, 0 erreur ; aucun exercice retiré.
