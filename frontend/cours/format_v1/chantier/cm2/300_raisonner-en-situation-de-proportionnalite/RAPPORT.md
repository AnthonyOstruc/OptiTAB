# CM2 — 300 Raisonner en situation de proportionnalité

## Refonte dix exercices — 10 novembre 2026

**État : prêt pour relecture et publication par l'orchestrateur.** Aucun accès à Django ou à la base ; aucun import. Export initial sauvegardé avant la conversion unique, puis conservé intact.

Cours et fiche réécrits façon manuel : situations concrètes, conditions de reconnaissance, contre-exemples, raisonnements par multiplication, partage et assemblage ; petit groupe ou passage à un objet selon les nombres. Le cours distingue une vérification réussie d'une règle valable pour toutes les quantités, puis le besoin exact de l'achat en paquets entiers.

**Dix exercices distincts, vingt-huit questions** : reconnaissance, portions, assemblage de corde, une plaque puis cinq, tarif avec remise, comparaison de deux procédures pour une pile, achat et frais fixes, stock de riz, robinet avec pause sans écoulement, synthèse sur les paquets et le budget. Chaque question possède méthode, étapes détaillées et résultat encadré ; chaque exercice ajoute une erreur fréquente et une solution courte.

Identifiants conservés : 4032, 4033, 4035, 4036, 4039, 4042, 4048, 4045, 4051, 4052. Onze variantes retirées ; motifs précis dans `exercices_retires.txt`. Aucun identifiant créé ou modifié. Couverture officielle détaillée et sources dans `COUVERTURE.md` ; aucun contenu de 6e formalisé.

**Dix-huit figures** : une ancienne figure refaite, dix-sept ajoutées, aucune conservée, aucune retirée sans remplacement. Lots de cahiers, bandes de portions et de corde, piles et plaques, carnets, stock, chronologie et caisses de bouteilles. Énoncés sans réponses ; corrections vertes. Chaque PNG a été inspecté, ainsi que les deux planches finales. Largeurs de 466 à 709 px.

Finition visuelle : deux groupes de trois cahiers clairement séparés ; six carnets en grille régulière ; blocs de corde espacés ; titres hors des caisses ; libellés et durées de la pause étagés. Tous les volumes corrigés sont verts, y compris zéro litre. Aucun chevauchement restant.

Contrôles terminés :

- `verif_300.py` : 243 contrôles exacts, sur les calculs, chaque transformation, les contre-exemples, les quantités dessinées, les durées, les identifiants, les corrections et l'intégrité de l'export.
- Compilation style livre avec deux tâches, verrous respectés : 18/18 figures, puis finition ciblée 10/10 et deux reprises unitaires, sans avertissement ni tolérance.
- `verifier_notion.py --navigateur` : zéro problème.
- Quarante-sept captures téléphone/ordinateur : « Aucun problème détecté ». Relecture groupée du cours entier, de la fiche et des dix énoncés/corrigés sur téléphone 390 px. Deux captures du corrigé de la pause actualisées après changement de la seule couleur de zéro litre ; contrôle visuel confirmé. En-tête local `.ap-top` statique ; nombres et unités liés.

Aucun point bloquant restant. Publication et suppression des onze variantes réservées à l'orchestrateur.


### Publication vérifiée — 300

Mis en ligne et relu le 2026-11-10 à 09 h 44 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 18 figures distinctes à 18 emplacements. **123 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `300_integrale_avant_publication_20261110-094255.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 11 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 11}. Journaux : `300_simulation.log`, `300_publication.log`, `300_retrait.log`, `300_relecture_publication.log` et JSON de preuve.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, choix du propriétaire « tout refaire »)

- Avant : cours 5 700 car., 2 figures, corrigés 1 270 car. en moyenne, 0 « À retenir », 28 questions, fiche sans figure.
- Cours 301 (≈ 14 000 car., 4 figures dont 2 nouvelles : schémas « même transformation » ×2 / ÷2 et passage par une plaque) ; fiche 239 (2 figures).
- Respect de la portée CM2 (COUVERTURE.md) : **aucun tableau de proportionnalité, aucun coefficient**. Une première version avec tableaux a été remplacée par des schémas en flèches avant publication ; verif_300 contrôle cette absence.
- Exercices : mêmes 10 Id ; 12 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout ; figure de corrigé nouvelle pour 4039 (le lot de 9 ne suit pas la règle).
- Contrôles : verif_300 344/0 ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 14 h 44 (sauvegarde avant_import_20261116-144443.json).

## Reprise des schémas — 16/11 22 h 39
- 10 schémas ajoutés : 1 dans le cours (partie V, besoin exact et achat par paquets) et 9 dans les corrigés de la question 4 (4032, 4033, 4035, 4036, 4042, 4048, 4045, 4051, 4052) : chaînes de transformations (même opération sur les deux grandeurs), budget en barre.
- verif_300 : 31 figures, valeurs des nouvelles chaînes vérifiées.
- Contrôles : verif_300 363/0 ; controle_pedagogie conforme ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 16/11 à 22 h 39 (sauvegarde avant_import_20261116-223918.json).

## Reprise des schémas — 17/11 21 h 34
phrase fausse corrigée (4035 : 13 m ne se compose que d'une façon avec 3 m et 5 m) ; erreur mal écrite « 17+ € » réécrite (4039) ; case « 4 euros » élargie, texte qui touchait le cadre (4048) ; 4 erreurs d'origine en double retirées, 3 remarques de méthode remplacées par de vraies erreurs, 4 points qui répétaient l'étape retirés (« Vérifier » en double en 4045)

## 01/12 — Transition texte → images (CM2 10/21), en ligne à 18 h 19

- Corrigés des 10 exercices réécrits en entier (transition_300.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice.
- 22 figures nouvelles : 7 dans le cours (frais fixes non proportionnels, âge et taille, réunir deux lots au même prix, barres de prix des places, débit, moitié, fois dix), 2 dans les énoncés (quatre situations, trois lots de cahiers), 13 dans les corrigés (chaînes de transformations et contre-exemples) ; deux schémas du cours repris aux corrigés 4033 Q1 et 4036 Q1.
- Aucun tableau ni vocabulaire de 6e (verif_300 le contrôle) ; valeurs recalculées en fractions exactes (TRX) ; verif_300_origine lit la correspondance publiée et ne compte que les figures « 300_ ».
- Cours réécrit (14 624 → 4 158 car., 12 figures) ; fiche : quatre images.
- Mesures : 0,82 image/question, 189 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_300.py = verif_300_origine.py (298) + verif_transition_300.py (250) ; aucun exercice retiré.
