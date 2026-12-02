# Notion 131 (6e) : Calculer avec les décimaux

## Refonte 10 exercices 2026-11-05

**État : prêt** (refonte-6e-131, 2026-11-05). Référence : `source_en_ligne/` (ré-export du 04/11). 10 exercices gardés (Id inchangés, tous réécrits de zéro), 11 retirés (`exercices_retires.txt`), aucun `nouveau-N`, aucune ligne `Id:` modifiée. Sauvegarde des fichiers finaux et des figures d'avant la refonte : `sauvegardes/avant_refonte_20261105/`.

Programme vérifié sur le texte officiel (cycle 3, arrêté du 10 avril 2025, BO n° 16 du 17 avril 2025, en vigueur en 6e) : additionner et soustraire des décimaux ; multiplier et diviser par 10, 100, 1 000 (automatismes, « glisse-nombre ») ; multiplier par 0,1 ; 0,01 ; 0,001 et lien avec la division ; sens du produit de deux décimaux (aire d'un rectangle, conversions, décomposition avec commutativité et associativité), puis placement automatisé de la virgule ; contrôle par un ordre de grandeur ; diviser un décimal par un entier inférieur à 10 ; problèmes ; résolution en quatre phases (Comprendre, Modéliser, Calculer, Répondre). Rien des classes suivantes (pas de division par un décimal, qui relève de la 5e), aucune mention du brevet.
Pas de doublon : numération et conversions → 129 ; définition de l'ordre de grandeur, comparer et arrondir → 130 ; sens de la division, reste et quotient approché → 133 (renvoi dans le cours).

### Cours et fiche
- **Cours 134 réécrit façon manuel** (titre inchangé) : objectifs, prérequis ; I. addition et soustraction (propriété des rangs, méthode, exemple posé avec retenues, vérification, calcul en ligne, erreur de l'alignement à droite) ; II. ×/÷ 10, 100, 1 000 (deux tableaux glisse-nombre, piège « ajouter un zéro ») ; III. ×0,1 ; 0,01 ; 0,001 (lien avec la division, changement d'unité, « multiplier ne rend pas toujours plus grand ») ; IV. produit de deux décimaux (carré unité 0,7 × 0,4 = 0,28, décomposition 3,6 × 1,5 = 540 × 0,01, règle, multiplication posée, erreurs) ; V. division d'un décimal par un entier (méthode, division posée, vérification) ; VI. calcul mental (regrouper, ×5, ×0,5, ×0,25, +9,9, ×9, ×11) ; VII. problème en quatre étapes avec schéma en barres ; « À retenir ».
- **Fiche 201 refaite** : 6 parties denses, 2 figures, 5 erreurs classiques.
- L'ancienne figure du cours (rectangle 2,3 × 1,4) avait deux étiquettes inversées (0,8 et 0,3) : supprimée.
- Exemples du cours et de la fiche tous différents de ceux des exercices (contrôlé).

### Exercices gardés (10)
| Id | Titre | Capacités |
|---|---|---|
| 3230 | Découverte - Additionner et soustraire des nombres décimaux | additions et soustractions posées (zéros, retenues), calcul en ligne, erreur de Lina (alignement à droite), vérification par l'addition |
| 3231 | Découverte - Multiplier et diviser par 10, 100 et 1 000 | tableau de numération, valeur d'un chiffre, ÷10/100/1 000, égalités à trous, règle fausse « ajouter un zéro » |
| 3232 | Découverte - Comprendre le produit de deux nombres décimaux | carré unité (0,3 × 0,6 = 0,18), rectangle 2,4 × 1,3 découpé, conversion en mm², 24 × 13 × 0,01 |
| 3238 | Entraînement - Multiplier par 0,1 ; 0,01 et 0,001 | lien avec ÷10/100/1 000, calculs, erreurs de Sami, nombres manquants, changements d'unité |
| 3239 | Entraînement - Calculer le produit de deux nombres décimaux | placer la virgule à partir de 47 × 32, ordre de grandeur + multiplication posée, résultat sans virgule de Noé, « le produit agrandit toujours » |
| 3240 | Entraînement - Calculer mentalement avec des décimaux | regrouper, ×5, ×50, ×0,5, ×0,25, +9,9, −1,9, ×11, ×9, erreur d'Inès |
| 3241 | Entraînement - Diviser un nombre décimal par un nombre entier | divisions posées (avec zéros ajoutés), vérification, zéro oublié au quotient, côté d'un carré |
| 3250 | Problème - Les courses au marché | prix au kg (produits de décimaux), ordre de grandeur, total, monnaie, virgule mal placée sur une étiquette |
| 3249 | Problème - Aménager un jardin | périmètre, conversion cm → m, prix du grillage, aires, différence, compost, graines |
| 3244 | Synthèse - Le stand de crêpes de la fête du collège | calcul mental, produits, total, recette, bénéfice, partage par 3, ×100 et quantité de lait |

Progression : 3 Découverte, 4 Entraînement, 2 Problème, 1 Synthèse (4 Entraînement pour couvrir à part ×0,1, le produit posé, le calcul mental et la division). Chaque corrigé : méthode, étapes détaillées, résultat encadré, erreur fréquente ou « À retenir » ; `Solution:` courte. Couverture détaillée : `COUVERTURE.md`.

### Exercices retirés (11)
3233, 3234, 3235, 3236, 3237, 3242, 3243, 3245, 3246, 3247, 3248 : les 21 exercices en ligne étaient 7 énoncés répétés en « Parcours 1, 2, 3 » (mêmes questions, autres valeurs), avec des corrigés génériques (« Raisonnement et calcul », même phrase copiée dans les quatre questions de 3231). Leurs idées utiles sont reprises dans les 10 exercices gardés.

### Figures (27 neuves, style livre, `figures/figures.py`)
- Cours (7) : addition et soustraction posées, glisse-nombre ×100 et ÷10, carré unité 0,7 × 0,4, multiplication posée 4,25 × 3,6, division posée 9,45 ÷ 7, schéma en barres du marché. Fiche (2) : glisse-nombre, multiplication posée.
- Exercices (18) : 3230 additions, soustractions et pose de Lina ; 3231 tableau énoncé (vide) / corrigé, glisse ÷100 ; 3232 carré et rectangle énoncé / corrigé ; 3238 glisse ×0,01 ; 3239 deux multiplications posées ; 3240 droite des sauts +10 −0,1 ; 3241 deux divisions posées ; 3250 barres (monnaie) ; 3249 plan du jardin énoncé / corrigé ; 3244 barres (recette, dépenses, bénéfice, partage).
- Opérations posées : virgules alignées, zéros ajoutés en gris, retenues en orange, résultats en vert ; multiplications alignées à droite avec le nombre de chiffres après la virgule.
- `figures_livre.py` : 0 chevauchement texte / trait, aucune tolérance ; largeurs 344 à 724 px (resserrées après la 1re passe téléphone). 0 image en ligne conservée ; l'ancienne image du cours sera remplacée.

### Contrôles
- `verif_131.py` : **855 contrôles**, 0 échec (`131_verification.log`) : 315 égalités des textes recalculées en rationnels exacts (sympy), 180 réponses, 4 erreurs d'élèves citées vérifiées fausses, opérations posées des figures refaites chiffre par chiffre (sommes, retenues, produits partiels, lignes des divisions), tableaux de numération, énoncés sans la réponse, structure des corrigés, progression, 10 + 11 = 21 Id, absence de « brevet ».
- `verifier_notion.py --navigateur` : **OK, 0 problème** (`131_validation.log`). `controle_apercu.mjs` : 64 vues sur 64 sans problème (`131_captures.log`, captures dans `captures_refonte/`).
- Captures téléphone regardées en deux passes groupées (cours, fiche, exercices 3230, 3232, 3249, 3244…). Corrigé après la 1re passe : 9 figures trop larges resserrées (carré : notes passées sous la figure ; tableaux : légendes sur deux lignes), ligne « Regrouper » du cours découpée ; 2e passe : exposant « ² » orphelin → unités d'aire écrites « cm² ».

### Pour l'orchestrateur
- Après `publier_lot.ps1 6e 131`, lancer `retirer_exercices.py` (11 Id).
- Les anciens fichiers de l'autre session (captures_6e, verif_math_6e.py, revision_pedagogique_6e.json…) concernent l'ancienne version : laissés en place, non utilisés.

---

## Historique : 1er novembre 2026
Notion 131 — prête le 1er novembre 2026 (autre session) : cours réécrit, fiche compacte, 21 exercices (sept familles × trois parcours), 1 figure. Sauvegardes dans `sauvegardes/avant_revision_20261030`.

## Reprise des schémas — 17/11 8 h 33
- 2 schémas ajoutés dans le cours : partie III (52 × 0,1 = 5,2 dans le tableau de numération) et partie VI (regrouper 1,7 et 0,3).
- Contrôles : verif_131 855/0 ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 17/11 à 8 h 33 (sauvegarde avant_import_20261117-083259.json).

## Reprise des schémas — 17/11 10 h 25
Relecture question par question : 1 schéma ajouté (3241 Q3, division posée de 0,72 par 8 avec le 0 des dixièmes, vérifiée par le contrôle automatique des divisions). verif mis à jour (les 11 exercices retirés ne sont plus en ligne). Contrôles : notion OK, aperçu OK, verif 861/861. Mis en ligne (sauvegarde avant_import_20261117-102446.json).

## Reprise des schémas — 17/11 22 h 28
rien de faux (115 calculs refaits, prix et aires vérifiés) ; égalité fausse « 0,4 × 0,2 = 0,8 » d'une erreur fréquente réécrite en mots (3239) ; 6 erreurs fréquentes placées sous leur question, 2 ajoutées (3232, 3240) ; schémas tous contrôlés (opérations posées, échelles), aucun à changer

## 01/12 — Transition texte → images (6e 3/26), en ligne à 10 h 40

- Corrigés des 10 exercices réécrits en entier (transition_131.py, ETAPES) : méthode, étape, résultat et erreur fréquente à chaque question ; chaque calcul de la liste REP du verif d'origine écrit en égalité (261 égalités recalculées, 180 réponses retrouvées dans les textes).
- 23 figures nouvelles (figures/figures_transition.py) : 6 dans les énoncés (addition de Lina, objets à convertir, rectangle 4,7 × 3,2, carré de périmètre 9,8 cm, étals du marché et du stand de crêpes), 15 dans les corrigés (tableaux de numération, rectangle en mm², virgule du produit, ×5, ×11 et ×9, carré de côté 2,45 cm, étiquette fausse, grillage, compost, recette et bénéfice, partage, lait), 2 dans le cours.
- Cours réécrit (10 792 → 4 559 car. lus, 11 figures) ; fiche 1 175 car., 3 images.
- Mesures : 0,63 image/question, 240 car./question, 90 % d'énoncés illustrés.
- Contrôles : verif_131.py = verif_131_origine.py (803) + verif_transition_131.py ; aucun exercice retiré.
