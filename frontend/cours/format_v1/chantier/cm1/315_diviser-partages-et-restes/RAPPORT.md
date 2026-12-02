# 315 — Diviser : partages et restes

## Refonte du 11 novembre 2026

Travail direct par Codex uniquement, conformément au GO pour terminer tous les chapitres du CM1, un par un, avec annonce après chaque publication vérifiée. Aucun sous-agent, aucun git, aucun travail dans les chantiers 6e et MPSI. AGENTS, consigne primaire, GUIDE, FORMAT et consigne de chapitre appliqués.

Source de production conservée dans `source_en_ligne/`, copie intégrale avant rédaction dans `sauvegardes/315_source_initiale/`. Conversion unique puis réécriture des cours 316, fiche 254 et exercices ; les encadrés initialement non fermés sont remplacés. Programme officiel, exemples Eduscol, livre et corrigé CM1 relus. Voir `COUVERTURE.md`.

Exercices gardés et réécrits : 4337, 4332, 4336, 4335, 4338, 4341, 4342, 4344, 4343, 4345. Cinq variantes retirées : 4333, 4334, 4339, 4340, 4346 ; raisons et réintégration des capacités dans `exercices_retires.txt`. Aucun nouvel identifiant. Deux images anciennes à remplacer, vingt-sept créations pour vingt-neuf emplacements.

## Pédagogie et figures

Partage et regroupement distingués avec leurs unités. Quotient et reste définis avec deux conditions de contrôle ; une égalité vraie avec reste trop grand est analysée. Cas d’un quotient nul explicitement traité. Zéro au quotient et dividende à cinq chiffres expliqués rang par rang. Tables et critères reliés aux divisions exactes. Les moitiés précèdent les quarts ; les problèmes traitent contenant supplémentaire, comparaison inverse, stocks limitants et preuve d’unicité.

Vingt-neuf figures natives compilées à deux tâches, verrous partagés respectés. Les six divisions complètes utilisent une potence française avec produits soustraits, nombres abaissés et reste ; corrigés en vert. Les tableaux de contraintes et les filtres gardent des inconnues en énoncé. Les places libres de la dernière boîte sont visibles, sans réponse dans l’énoncé.

## Contrôles

`verif_315.py` : 578 contrôles exacts réussis et 123 calculs extraits des textes. Divisions et recompositions indépendantes, restes autorisés, moitiés, critères, maximum de fabrication et unicité recherchés exhaustivement. Les valeurs effectivement dessinées sont analysées : chaque ligne des six divisions, quotient avec zéro conservé, positions des produits, restes et chiffres abaissés, tous les quotients/restes du tableau, parts égales, chaînes de moitiés, limites et remplissage de la boîte. Sources initiales intactes et correspondances vérifiées.

Première passe visuelle complète des quatre planches, du cours, de la fiche, des dix énoncés et dix corrigés téléphone, ainsi que des solutions extrêmes. Aucune collision d’étiquettes, aucun texte sur un trait, aucune figure tronquée. Une précision finale distingue explicitement le quotient d’un rangement de celui d’un partage et ajoute le cas 3 objets pour 5 parts ; seconde passe limitée aux vues concernées avant publication. Les limites des captures successives du cours ne sont pas des coupures de la page.

Validation finale : `verifier_notion.py --navigateur` et `315_capturer.mjs`, zéro problème dans les 64 vues téléphone et ordinateur ; aucun débordement, formule cassée, image manquante ou bloc en erreur. Seconde passe des vues concernées réussie. Journaux et captures conservés. Publication autorisée sur cette seule notion après sauvegarde intégrale et simulation ; preuve de production à ajouter après vérification des textes et des images stockées.


### Publication vérifiée — 315

Mis en ligne et relu le 2026-11-11 à 11 h 22 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 29 figures distinctes à 29 emplacements. **156 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `315_integrale_avant_publication_20261111-111917.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 5 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 5}. Journaux : `315_simulation.log`, `315_publication.log`, `315_retrait.log`, `315_relecture_publication.log` et JSON de preuve.


### Audit final CM1 — 13 novembre 2026

Liste des 36 moitiés à mémoriser ajoutée, avec contrôle par le double. Exercices et fiche inchangés. Calculs, figures et captures de cours sur téléphone/ordinateur relus. Mise à jour limitée à six cours et neuf images de cours, sans suppression ; sauvegarde intégrale et copie des anciens fichiers dans `_coordination_20261110/`. 156 contrôles en production réussis après mise à jour. Vérificateur complémentaire commun : `cm1_audit_verifier.py`. Les fichiers finaux font foi ; ne pas relancer les anciens scripts de rédaction, qui correspondent à la première version du chapitre.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, « tout refaire » + « des schémas partout »)

- Avant : cours ≈ 6 000 car., corrigés ≈ 1 200 car. en moyenne, 0 « À retenir », 30 questions, fiche sans figure.
- Figures : 29 conservées (toutes recalculées) + **14 nouvelles** : cours (14 jetons dessinés partagés en 3 avec reste, 17 jetons en paquets de 5 avec reste, multiples de 7 autour de 50, estimation du quotient de 4 069 ÷ 8) et un schéma vert dans le corrigé de chaque question 4 (27 jetons en 4 parts, multiples de 6 autour de 50, diviseurs de 36, 87 ÷ 3 posée, 2 345 ÷ 5 posée, quart de 520, 100 objets en boîtes de 8, bracelets avec 70 rouges, boîte de 520 images, filtres jusqu'à 200) ; fiche 254 : partage des jetons et division posée.
- Cours 316 (≈ 14 000 car.), conforme à COUVERTURE.md (entiers seulement, fractions réservées à 317–318).
- Exercices : mêmes 10 Id ; 10 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout (corrigé moyen ≥ 3 000 car.).
- Contrôles : verif_315 764/0 (257 calculs) ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 16 h 58 (sauvegarde avant_import_20261116-165752.json).

## Reprise des schémas — 17/11 20 h 18
Calculs : 261 refaits, 0 faux. 45 schémas relus : justes. Explication fausse corrigée (4344 Q4 : « 12 en divisant 70 par 6 », alors que 70 = 6 × 11 + 4) ; explication du quotient à trois chiffres clarifiée (4338) ; 1 doublon retiré (4343) ; 5 erreurs fréquentes replacées.

## 01/12 — Transition texte → images (CM1 4/21), en ligne à 20 h 30

- Corrigés des 10 exercices réécrits en entier (transition_315.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice ; 171 calculs extraits et vérifiés par le contrôle.
- 14 figures nouvelles : 2 dans le cours (reste plus petit que le diviseur, vérification 50 = 6 × 8 + 2), 12 dans les corrigés (32 jetons pour 5, encadrement de 65, 36 dans trois tables, 96 par 6 et par 7, critères 2/5/10, encadrement de 95, égalité d'Alex, estimation du quart, dernière boîte d'œufs, 480 en six parts, multiples de 5 pairs, restes des perles).
- figures.py : écriture de correspondance.json réservée au lancement direct.
- Cours réécrit (≈ 14 000 → 3 947 car., 13 figures) ; fiche : quatre images.
- Mesures : 0,82 image/question, 241 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_315.py = verif_315_origine.py (732) + verif_transition_315.py (264) ; MathJax 481 formules, 0 erreur ; aucun exercice retiré.
