# Notion 134 (6e) : Proportionnalité et échelles

## Refonte 10 exercices 2026-11-09

**État : prêt** (refonte-6e-134, commencée le 05/11, reprise le 09/11 après la limite d'utilisation). Référence : `source_en_ligne/` (ré-export du 04/11). 10 exercices gardés (Id inchangés, tous réécrits de zéro), 11 retirés (`exercices_retires.txt`), aucun `nouveau-N`, aucune ligne `Id:` modifiée. Sauvegarde des fichiers d'avant la refonte : `sauvegardes/avant_refonte_20261105/`.

Programme vérifié sur le texte officiel (cycle 3, arrêté du 10 avril 2025, BO n° 16 du 17 avril 2025, document d'accompagnement 2025) : définition (« multiplier par un même nombre ») reliée au « prix au kilo », reconnaître le « modèle » de la proportionnalité, linéarité multiplicative et additive, retour à l'unité, tableau (nom et unité de chaque grandeur) et flèches, initiation aux échelles (échelle graphique). Le **produit en croix n'est pas enseigné en 6e** : il n'apparaît nulle part. Les **pourcentages** (3 exercices de remise en ligne) relèvent de la notion 285 : retirés ici. Aucune mention du brevet. Couverture détaillée : `COUVERTURE.md`.

### Cours et fiche
- **Cours 136 réécrit façon manuel** (titre inchangé) : objectifs, prérequis ; I. définition (pommes à 2,40 € le kilo, tableau à coefficient), propriété fois plus / fois moins, expressions « le », « par » ; II. reconnaître (test du prix unitaire sur les baguettes ; contre-exemples : somme fixe de la piscine, prix par lot, âge et taille ; « les deux augmentent ne suffit pas ») ; III. représenter (tableau, flèches) ; IV. calculer une valeur manquante (fromage : fois plus, fois moins, addition ; yaourts : retour à l'unité, coefficient ; choisir la procédure : places de cinéma ; allure régulière du marcheur, km/h) ; V. plans et cartes (échelle graphique du parc, dans les deux sens, échelle 1/200 et 1/2 000, unités, agrandissement de la fourmi) ; VI. quatre étapes ; « À retenir ».
- **Fiche 207 refaite** : 4 parties, tableau des procédures, 2 figures, 4 erreurs classiques.
- Exemples du cours et de la fiche tous différents de ceux des exercices (contrôlé par `verif_134.py`).

### Exercices gardés (10)
| Id | Titre | Capacités |
|---|---|---|
| 3357 | Découverte - Reconnaître une situation de proportionnalité | tomates au kilo, taxi (prise en charge), âge et taille, stylos (1,50 € l'unité), bouteilles (prix par lot) |
| 3359 | Découverte - Fois plus, fois moins, additionner | croissants : × 2, × 3, ÷ 2, 14 = 12 + 2, retrouver 10 croissants avec 9 €, erreur de Lucie |
| 3362 | Découverte - Revenir à l'unité | 5 classeurs pour 13,50 € : prix d'un classeur, 3 et 7 classeurs, coefficient, maximum avec 30 € et reste |
| 3363 | Entraînement - Compléter un tableau de proportionnalité | clémentines : 4 / 1 / 0,5 kg, prix au kilo, 7 kg de deux façons, 2,5 kg, masse pour 28 € |
| 3356 | Entraînement - Adapter une recette | fiche recette (gâteau pour 6) : 2, 4, 10 personnes, 75 g de beurre, durée de cuisson non proportionnelle |
| 3364 | Entraînement - Utiliser une échelle graphique | carte (1 cm pour 500 m) : trois tronçons, total en km, sens inverse (3,5 km → 7 cm), échelle 1/50 000 |
| 3366 | Entraînement - Lire et compléter un plan à l'échelle | jardin à 1/200 : dimensions réelles, potager, bassin, abri à placer, grillage (périmètre) |
| 3376 | Problème - Comparer des prix au kilo | riz en paquets ou en vrac : prix au kilo, non-proportionnalité des paquets, quatre achats de 3 kg |
| 3369 | Problème - Une sortie à vélo | 4 km en 15 min : distances, km par heure, durées, heure d'arrivée, pause qui casse la proportionnalité |
| 3375 | Synthèse - Le stand de citronnade | recette × 6, prix (filets, sucre au kilo par étapes), bénéfice avec location fixe (non proportionnel), plan de la cour à l'échelle |

Progression : 3 Découverte, 4 Entraînement, 2 Problème, 1 Synthèse. Chaque corrigé : méthode, étapes détaillées, résultat encadré, erreur fréquente ou « À retenir » ; `Solution:` courte.

### Exercices retirés (11)
3360, 3367, 3370, 3374 (copies de « Adapter la recette ») ; 3361, 3368, 3371, 3373 (copies de « Passer du plan à la réalité ») ; 3358, 3365, 3372 (remises en pourcentage : notion 285). Les 21 exercices en ligne étaient 3 énoncés répétés avec d'autres valeurs et des corrigés très courts. Détail dans `exercices_retires.txt`.

### Figures (21 neuves, 23 emplacements, style livre, `figures/figures.py`)
- Ancienne image en ligne (1, carte du cours) remplacée ; 0 image conservée ; l'ancien `carte.png` est dans la sauvegarde.
- Tableaux de proportionnalité (nom et unité en tête de ligne) avec flèches × k / ÷ k (emboîtées si besoin) et flèche du coefficient : cours (pommes, fromage, yaourts), 3357 (deux tableaux à prix unitaire, vert / orange), 3359, 3362, 3363, 3356, 3369.
- Plans et cartes **dessinés à l'échelle** (longueurs relues et recontrôlées par `verif_134.py`) avec échelle graphique : parc (cours, fiche), carte de randonnée 3364 (énoncé / corrigé), jardin 3366 (énoncé / corrigé avec l'abri), cour 3375 (énoncé / corrigé).
- Fiches recettes (3356, 3375), étiquettes de riz (3376), barres comparant les achats (3376).
- Corrigés : réponses en vert ; énoncés sans la réponse (contrôlé). `figures_livre.py` : 0 chevauchement texte / trait, aucune tolérance ; largeurs ≤ 900 px.

### Contrôles
- `verif_134.py` : **595 contrôles, 0 échec** (`134_verification.log`) : 178 égalités et inégalités des textes recalculées en rationnels exacts (sympy, test de mutation inclus), toutes les réponses recalculées indépendamment, chaque tableau de figure relu (rapport constant = coefficient affiché, flèches justes, colonnes additionnées, contre-exemple bien non proportionnel), plans et cartes à l'échelle, barres, recettes, structure (10 + 11 = 21 Id, corrigés complets, progression), absence de « brevet », de pourcentage et de « produit en croix », images déclarées.
- `verifier_notion.py --navigateur` : **OK, 0 problème** (`134_validation.log`). `controle_apercu.mjs` : 60 vues, aucun problème (`134_captures.log`, captures dans `captures_refonte/`).
- Captures téléphone regardées en deux passes groupées (cours entier, fiche, exercices 3357, 3359, 3362, 3356, 3364, 3376, 3375). Corrigé après la 1re passe : unités collées aux nombres (espace insécable, plus de « € » seul en début de ligne), formules commençant par + ou ÷ séparées (« 300 g + 100 g »), tableaux de 3357 resserrés (en-têtes sur deux lignes) pour rester lisibles sur téléphone.

### Pour l'orchestrateur
- Après `publier_lot.ps1 6e 134`, lancer `retirer_exercices.py` (11 Id).
- Les fichiers de l'ancienne coordination (captures_mobile_2026-10-30, captures_doublons_2026-11-01, revision_20261030.json, preuves_finales_20261031.json…) concernent l'ancienne version : laissés en place, non utilisés.

---

## Historique : 31 octobre et 1er novembre 2026
Notion 134 prête le 31 octobre (autre session) : cours et fiche courts, 21 exercices (trois énoncés répétés), une figure ; doublons exacts corrigés le 1er novembre. Rapport complet dans `sauvegardes/avant_refonte_20261105/RAPPORT.md`.

## Reprise des schémas — 17/11 8 h 40
- 4 schémas ajoutés dans le cours : partie II (tableau des baguettes ; tableau de la piscine, non proportionnel), partie III (flèches 3 kg → 7,20 €), partie VI (quatre étapes de résolution).
- Contrôles : verif_134 607/0 ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 17/11 à 8 h 40 (sauvegarde avant_import_20261117-083943.json).

## 17/11 10 h 29 — Relecture question par question

11 questions des corrigés ont déjà leur schéma (tableaux à flèches, recette, échelle graphique et sentier, plan du jardin, prix au kilo, vélo, plan de la cour). Les autres sont des calculs qui s’appuient sur ces tableaux. Aucun ajout ; rien republié.

## Reprise des schémas — 17/11 22 h 34
rien de faux (77 calculs refaits ; carte, plan du jardin et plan de la cour mesurés à l'échelle) ; égalité fausse « 1 h 30 min = 1,30 h » d'une erreur fréquente réécrite en mots (3369) ; 7 erreurs fréquentes placées sous leur question, 1 ajoutée (3359) ; contrôle périmé du chapitre mis à jour ; aucun schéma à changer

## 01/12 — Transition texte → images (6e 6/26), en ligne à 11 h 17

- Corrigés des 10 exercices réécrits en entier (transition_134.py, ETAPES) : méthode, étape, résultat et erreur fréquente à chacune des 49 questions (seules 2 en avaient une avant) ; 172 relations recalculées par le verif d'origine, aucune égalité fausse ; réponses exigées mot pour mot conservées.
- 30 figures nouvelles : 5 dans les énoncés (100 % illustrés), 22 dans les corrigés (tableaux à coefficient, taxi et somme fixe, âge et taille, barres de prix, croissants, classeurs, clémentines, beurre, échelle graphique, conversion 500 m → 50 000 cm, plan 1/200, périmètre du jardin, prix au kilo du riz, double droite du vélo, frises horaires, pause, citronnade, bénéfices), 3 dans le cours (places de cinéma, marcheur, tableau plan/réalité) ; aucun vert dans les figures du cours et des énoncés (règle du verif).
- Cours réécrit (8 965 → 5 495 car. lus, 11 figures) ; fiche 1 682 car., 3 images.
- Mesures : 0,67 image/question, 260 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_134.py = verif_134_origine.py (670) + verif_transition_134.py (263) ; aucun exercice retiré.
