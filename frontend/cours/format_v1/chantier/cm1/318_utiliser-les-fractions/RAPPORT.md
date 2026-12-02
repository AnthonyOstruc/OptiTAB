# 318 — Utiliser les fractions

## Refonte du 11 novembre 2026

Travail direct par Codex, sans sous-agent, dans l'autorisation de terminer le CM1 chapitre par chapitre et d'annoncer chaque publication vérifiée. Aucun git ni intervention dans les chantiers interdits. Source initiale sauvegardée intégralement dans `sauvegardes/318_source_initiale/`. Conversion unique ; deux encadrés non fermés remplacés dans une réécriture complète du cours 319, de la fiche 257 et des exercices.

Identifiants gardés, dans l'ordre de progression : 4377, 4378, 4390, 4386, 4382, 4383, 4381, 4387, 4389, 4391. Retraits prévus : 4379, 4380, 4384, 4385, 4388 ; cinq activités fusionnées. Les deux images de 4385 doivent figurer dans la cascade simulée avant suppression. Aucun identifiant créé.

L'ancien cours du livre formulait à tort que trois demis n'étaient pas au même endroit selon le partage de la graduation : correction explicite, le nombre reste identique et correspond à six pas d'un quart. Programme officiel vérifié ; voir `COUVERTURE.md`. Ajout des capacités à dénominateurs multiples connus, absentes du cours ancien. Les changements de partage sont justifiés en mots. Pas d'algorithme de dénominateur commun quelconque. Fraction d'une quantité limitée au cas unitaire.

Vingt-sept figures natives : six de cours, une de fiche, dix couples énoncé/corrigé. Gradations en quarts, tiers et dixièmes avec valeurs d'origine conservées dans les zooms. Énoncés sans valeur réponse ajoutée, compléments des corrigés verts. Les valeurs données et les quantités nécessaires à lire restent dans les figures d'énoncé.

## Contrôles avant publication

`verif_318.py` : 418 contrôles exacts, dont 100 calculs extraits du contenu. Positions des points et abscisses, nombre des graduations, aires équivalentes des deux partages, nombres et couleurs des portions, œufs et billes réellement dessinés, intervalle du segment à mesurer, opérations sur fractions et contraintes des dénominateurs vérifiés. Les fractions de quantité et la conservation des totaux sont recalculées.

Vingt-sept figures compilées et toutes relues sur trois planches. Une compilation du segment a échoué puis a réussi lors de la relance ciblée ; le PDF et le PNG finaux sont valides et relus. Légende des parts servies/restantes ajoutée aux tartes. Le titre du schéma de lecture a été neutralisé : il ne donne plus le nombre d'intervalles demandé par la première question. Cette dernière figure a été recompilée et sa capture finale relue.

`verifier_notion.py --navigateur` : zéro problème. Contrôle des 64 vues téléphone et ordinateur : aucun débordement, erreur de formule, image manquante ou bloc en erreur. Cours intégral (trois captures), fiche, dix énoncés et dix corrigés relus sur téléphone ; figures lisibles, sans collision, espaces suffisants. Publication seulement après sauvegarde complète et simulation limitée à cette notion.


### Publication vérifiée — 318

Mis en ligne et relu le 2026-11-11 à 12 h 07 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 27 figures distinctes à 27 emplacements. **150 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `318_integrale_avant_publication_20261111-120452.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 5 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 5, 'curriculum.ExerciceImage': 2}. Journaux : `318_simulation.log`, `318_publication.log`, `318_retrait.log`, `318_relecture_publication.log` et JSON de preuve.


### Audit final CM1 — 13 novembre 2026

Exemple de soustraction du cours remplacé par sept huitièmes moins un seizième, soit treize seizièmes. Exercices et fiche inchangés. Calculs, figures et captures de cours sur téléphone/ordinateur relus. Mise à jour limitée à six cours et neuf images de cours, sans suppression ; sauvegarde intégrale et copie des anciens fichiers dans `_coordination_20261110/`. 150 contrôles en production réussis après mise à jour. Vérificateur complémentaire commun : `cm1_audit_verifier.py`. Les fichiers finaux font foi ; ne pas relancer les anciens scripts de rédaction, qui correspondent à la première version du chapitre.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, « tout refaire » + « des schémas partout »)

- Avant : cours 4 900 car., corrigés 1 240 car. en moyenne, 0 « À retenir », 30 questions, fiche avec une seule figure.
- Figures : 27 conservées (vérifiées) + **13 nouvelles** : cours (3/7 et 5/7, compléter jusqu'à 1, quart d'une corde de 10 m) et un schéma vert dans le corrigé de chaque question 4 (G et H en quarts, K en dixièmes, 2/3 = 4/6, 3/5 et 3/10, 1/2 + 1/4, 1 − 3/8, un cinquième de 20 bonbons, segment de 7 quarts, tarte en sixièmes, ruban de 20 m) ; fiche 257 : deux figures.
- Cours 319 (≈ 14 000 car.), conforme à COUVERTURE.md (fractions unitaires d'une quantité, dénominateurs multiples l'un de l'autre, pas de produit en croix).
- Exercices : mêmes 10 Id ; 10 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout (corrigé moyen 3 011 car.).
- Contrôles : verif_318 580/0 (211 calculs) ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 19 h 05 (sauvegarde avant_import_20261116-190528.json).

## Reprise des schémas — 17/11 20 h 27
Calculs : 209 refaits, 0 faux. 40 schémas relus ; 1 schéma corrigé (4391 Q4 : les parts du nouveau ruban étaient étiquetées Nadia/Sam/Chloé → moitié/quart/reste). 1 doublon retiré ; 7 erreurs fréquentes replacées.

## 01/12 — Transition texte → images (CM1 7/21), en ligne à 20 h 54

- Corrigés des 10 exercices réécrits en entier (transition_318.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice ; 144 calculs (fractions comprises) extraits et vérifiés par le contrôle.
- 16 figures nouvelles : 3 dans le cours (dixièmes de 2 à 3, rangement de tiers, retrait de sixièmes), 13 dans les corrigés (deux écritures de B et de D en zoom, sept moitiés en huitièmes, douzièmes sur deux unités, rangement de cinquièmes, trois sommes, six quarts plus sept quarts, complément à 1, farine en dix portions, moitié de la moitié, demi-unité ajoutée, tartes servies, ruban après le don).
- Relecture : deux figures refaites (zoom sur l'intervalle de 2 à 3 pour que les sauts soient lisibles) ; une erreur fréquente reformulée pour ne jamais écrire d'égalité fausse.
- Cours réécrit (14 008 → 3 718 car., 12 figures) ; fiche : quatre images.
- Mesures : 0,82 image/question, 204 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_318.py = verif_318_origine.py (578) + verif_transition_318.py (261) ; MathJax 366 formules, 0 erreur ; aucun exercice retiré.
