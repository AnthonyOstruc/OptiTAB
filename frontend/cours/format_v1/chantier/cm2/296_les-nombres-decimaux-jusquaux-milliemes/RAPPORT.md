# CM2 — 296 Les nombres décimaux jusqu’aux millièmes

## Refonte du 9 novembre 2026

État : **prêt pour publication par l'orchestrateur**. Aucune écriture en base, aucun Django/`manage.py`, aucune commande git, aucune modification hors du dossier 296. Source initiale conservée intacte et sauvegardée dans `sauvegardes/296_source_initiale/`. Conversion exécutée une seule fois avant verrou `en_cours`.

- Cours 297 et fiche 235 entièrement réécrits : situation de mesure concrète, parts et échanges 10/100/1000, quatre écritures du même nombre, rangs, lectures, chiffre et groupes complets, zéros utiles et finaux, comparaisons, ordres, trois niveaux d'encadrement, intercalation sous précision imposée, suites de 0,1/0,01/0,001 franchissant une unité, lecture/placement et zooms, partie entière et arrondi à l'entier. Tableau des **neuf faits numériques** officiels, dont 3/2 = 1,5, 4/2 = 2 et 5/2 = 2,5. Fiche de moins de deux écrans de téléphone. Sources officielles et répartition des compétences dans `COUVERTURE.md`.
- **10 tâches distinctes, 28 questions** : 3 Découverte, 3 Entraînement, 3 Problème et 1 Synthèse. Identifiants conservés : 3948, 3949, 3950, 3958, 3954, 3960, 3965, 3966, 3968, 3967. Aucun ajout ; onze variantes retirées avec motifs dans `exercices_retires.txt`. Chaque question possède méthode, étapes détaillées et résultat encadré ; erreur fréquente dans chaque exercice ; solutions courtes. Les problèmes demandent classement et décision sur un record, recherche complète d'étiquettes admissibles, interprétation d'un affichage arrondi, lecture de bornes sur des zooms et recherche de positions intermédiaires.
- **17 figures originales, 18 emplacements** : quatre dans le cours et sept paires énoncé/corrigé, avec tableau vierge partagé entre deux exercices. Agrandissements des dixièmes/centièmes/millièmes, tableaux de rangs, deux carrés unités de cent cases, trois échelles de graduation, quatre étiquettes admissibles, directions de l'arrondi et trois zooms du parcours. Énoncés sans valeur de réponse ; corrigés verts. Textes alternatifs des énoncés limités aux données et supports. Trois images anciennes remplacées (cours, 3960, 3967), une supprimée avec l'exercice retiré 3953 ; aucune ancienne image conservée.
- Compilation style livre : **17/17**, aucune tolérance de chevauchement. Première lecture des deux planches : espacement augmenté entre les légendes et les titres des agrandissements du cours ; intitulé du dernier zoom corrigé en « de 33,91 à 33,92 ». C déplacé à 4,234 pour ne pas reprendre l'exemple 4,235 du cours ; D reste à 4,238, quatre pas plus loin. Corrigé d'arrondi enrichi de deux flèches vers 9 et vers 10 sans déplacer artificiellement 9,499 ou 9,501 sur le dessin. PNG corrigés relus en pleine taille ; deux planches finales régénérées sans recompilation générale. L'orchestrateur a validé les 17 figures.
- `verif_296.py` : **345 contrôles exacts réussis**. Calculs en rationnels exacts, conversions, neuf faits numériques, rangs et groupes complets, ordres, suites, tous les encadrements/intercalations, arrondis à mi-chemin, points et pas des figures, nombre de cases coloriées et caractères des tableaux. Contrôle des égalités numériques réellement écrites, des identifiants conservés/retirés, des 28 corrections, des appels d'images et de l'intégrité des sources octet par octet.
- `verifier_notion.py --navigateur` : **OK, zéro problème**, journal `296_validation.log`. Un premier passage a repéré deux appels de figures manquants dans 3966 : ils ont été ajoutés avant la génération des captures finales ; contrôle final relancé complet et réussi.
- `296_capturer.mjs` reprend le capteur local 294 avec en-tête statique pendant les captures. **64 vues vérifiées**, téléphone et ordinateur : cours, fiche, dix exercices × trois onglets ; aucun débordement, formule erronée, texte brut ou image manquante. **49 captures PNG** dans `captures_finales/`, journal `296_captures.log`. Relecture groupée : cours entier en quatre tranches, fiche, énoncés et corrigés 3948/3960/3967, puis corrigé de recherche 3966. Débuts des cartes entièrement visibles, figures lisibles et aucune formule coupée ou défilante visible. L'orchestrateur a également relu le cours, la fiche et les exercices représentatifs et donné son accord final.

Pas de point bloquant. Aucune opération détaillée sur les décimaux anticipant 299. Le cas d'intercalation impossible précise explicitement « avec au plus trois chiffres après la virgule » ; il ne prétend pas qu'il n'existe aucun décimal entre deux millièmes. Partie entière, valeur exacte et arrondi approché sont distingués, y compris au cas x,5 et au changement de dizaine. Publication et retrait des onze variantes laissés à l'orchestrateur.


### Publication vérifiée — 296

Mis en ligne et relu le 2026-11-09 à 18 h 50 (Paris). 1 cours, 1 fiche(s), 10 exercices ; 17 figures distinctes à 18 emplacements. **123 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `296_integrale_avant_publication_20261109-184816.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 11 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {'curriculum.Exercice': 11, 'curriculum.ExerciceImage': 1}. Journaux : `296_simulation.log`, `296_publication.log`, `296_retrait.log`, `296_relecture_publication.log` et JSON de preuve.

## Refonte au niveau 6e du 16 novembre 2026 (coordinateur, choix du propriétaire « tout refaire »)

- Avant : cours 6 700 car., corrigés 1 390 car. en moyenne, 0 « À retenir », 28 questions, zooms du parcours non reliés entre eux.
- Cours 297 (≈ 14 000 car., 5 figures dont le tableau de comparaison 4,35 / 4,305) ; fiche 235 (2 figures, aucune avant).
- Exercices : mêmes 10 Id ; 12 questions ajoutées (40) ; « À retenir », erreurs fréquentes et points méthode partout ; erreurs volontaires écrites en mots.
- Figures : segment orange montrant la portion agrandie à chaque zoom ; 3 figures de corrigé nouvelles (tableaux de rangs alignés pour 3958 et 3965, suite 0,97 → 1,03 pour 3954).
- Contrôles : verif_296 422/0 ; controle_pedagogie conforme ; verifier_notion --navigateur OK ; controle_apercu aucun problème.
- MISE EN LIGNE le 16/11 à 14 h 06 (sauvegarde avant_import_20261116-140641.json).

## Reprise des schémas — 16/11 22 h 16
- 11 schémas ajoutés : 1 dans le cours (partie III, tableau aligné 5,4 / 5,40 / 5,04) et 10 dans les corrigés de la question 4 (3948, 3949, 3950, 3958, 3954, 3960, 3965, 3966, 3968, 3967) : grilles de cent cases, tableaux de rangs, graduations en millièmes.
- verif_296 : 32 figures, chiffres et valeurs des nouvelles figures vérifiés.
- Contrôles : verif_296 444/0 ; controle_pedagogie conforme ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 16/11 à 22 h 16 (sauvegarde avant_import_20261116-221600.json).

## Reprise des schémas — 17/11 21 h 20
31 calculs refaits justes ; 30 figures relues ; égalité fausse « 9,501 = 10 » mise en mots ; « dix centièmes ajoutés » corrigé (un seul centième) ; « colonnes » remplacé par « lignes » comme sur la figure ; 1 point répété et 1 doublon retirés ; 8 replacées ; 444 contrôles OK

## 01/12 — Transition texte → images (CM2 6/21), en ligne à 17 h 46

- Corrigés des 10 exercices réécrits en entier (transition_296.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 40 questions ; un « À retenir » par exercice.
- 15 figures nouvelles : 6 dans le cours (1/2, 1/4, 3/4 en centièmes ; valeur du chiffre 5 selon son rang ; 2,37 en grilles ; zooms d'encadrement de 4,736 ; groupes de 3,047 ; intercaler entre 4,305 et 4,309), 3 dans les énoncés (étiquettes à ranger, suites à continuer, performances et record), 6 dans les corrigés (2,37 dans le tableau, groupes de 12,305, passages à 3 et à 1,000, comparaison au record, zooms de 1,996) ; 4 images du cours reprises dans les corrigés où elles répondent exactement (parts de l'unité, zéros, comparaison 4,35 / 4,305, arrondi de 3,8).
- Toutes les valeurs dessinées en millièmes entiers, recalculées (TRX) ; verif_296_origine ne compte plus que les figures « 296_ ».
- Cours réécrit (14 685 → 4 000 car. environ, 12 figures) ; fiche : quatre images.
- Mesures : 0,78 image/question, 222 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_296.py = verif_296_origine.py (381) + verif_transition_296.py (245) ; MathJax 522 formules, 0 erreur ; aucun exercice retiré.
