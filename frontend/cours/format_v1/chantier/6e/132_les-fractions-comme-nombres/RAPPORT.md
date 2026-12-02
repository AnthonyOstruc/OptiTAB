# Notion 132 (6e) : Les fractions comme nombres

## Refonte 10 exercices 2026-11-05

**État : prêt** (refonte-6e-132, 2026-11-05). Référence : `source_en_ligne/` (ré-export du 04/11). 10 exercices gardés (Id inchangés, tous réécrits de zéro), 11 retirés (`exercices_retires.txt`), aucun `nouveau-N`, aucune ligne `Id:` modifiée. Sauvegarde des fichiers finaux et des figures d'avant la refonte : `sauvegardes/avant_refonte_20261105/`.

Programme vérifié sur le texte officiel (cycle 3, arrêté du 10 avril 2025, BO n° 16 du 17 avril 2025, rubrique « Les fractions » de 6e) : sens quotient (relier une fraction au résultat exact de la division ; définition du quotient de a par b ; égalités à trous multiplicatives ; placer une fraction sur une demi-droite graduée ; graduer un segment, guide-âne ; une fraction peut être un entier, un décimal non entier ou un non-décimal), fraction opérateur (appliquer une fraction à un nombre entier : « 2/3 de 12 œufs, 3/4 de 10 m »), automatismes (représentations variées, relations entre 1/4, 1/2, 3/4 et 1, écritures décimales usuelles), nombres mixtes (fraction > 1 = entier + fraction < 1, encadrement entre deux entiers), égalités de fractions (simplification simple). Rien des classes suivantes, aucune mention du brevet, pas d'équation.
Pas de doublon avec la notion 284 : comparer, ranger, additionner, soustraire et multiplier des fractions y restent (renvoi dans le cours). 1/3 non décimal est traité ici (renvoi de la 129).

### Cours et fiche
- **Cours 135 réécrit façon manuel** (titre inchangé) : objectifs, prérequis ; I. fraction partage (vocabulaire, lecture, parts égales, quarts / demis / unité) ; II. fraction quotient (le quart de 3 par deux partages, définition b × a/b = a, deux lectures de 3/4, égalités à trous, erreur « inverser ») ; III. demi-droite graduée (méthode, exemple en cinquièmes, intervalles / traits, guide-âne avec longueur exacte 4/3 cm) ; IV. comparer à 1 et nombres mixtes (division euclidienne, encadrement, retour à une fraction) ; V. fractions égales (bandes, multiplier / diviser, simplifier, erreur « ajouter ») ; VI. fractions et décimaux (fractions décimales, deux méthodes, entier / décimal / non décimal, pourquoi 1/3 n'est pas décimal, tableau des écritures à connaître) ; VII. fraction d'une quantité (méthode, deux ordres de calcul, erreur fréquente) ; « À retenir ».
- **Fiche 203 refaite** : 6 parties denses (formule encadrée, tableau entier / décimal / non décimal), 2 figures, 5 erreurs classiques.
- Exemples du cours et de la fiche tous différents de ceux des exercices (contrôlé).

### Exercices gardés (10)
| Id | Titre | Capacités |
|---|---|---|
| 3272 | Découverte - Lire et représenter des fractions | disque, bande, rectangle, 5/4 sur deux disques, lecture en lettres, comparer à 1, quarts / demis / unité, parts inégales (erreur de Léo) |
| 3274 | Découverte - Partager des bandes : la fraction quotient | 3 bandes pour 5 enfants : un cinquième de chaque bande = le cinquième de 3, 3 ÷ 5 = 3/5, 5 × 3/5 = 3, 0,6 ; 7 bandes → 7/5 = 1 + 2/5 |
| 3273 | Découverte - Lire et placer des fractions sur une demi-droite graduée | graduation en tiers, lire et placer, 6/3 = 2, encadrer, erreur de Sam (traits / intervalles) |
| 3275 | Entraînement - Compléter des égalités à trous | b × … = a, quotients entiers ou décimaux, écrire un quotient, vrai / faux, erreur d'Inès, le quart de 7 (1/4 × 7) |
| 3285 | Entraînement - Fractions supérieures à 1 et nombres mixtes | comparer à 1, nombres mixtes, encadrements, retour à une fraction, placer en quarts, ruban de 13/4 m |
| 3279 | Entraînement - Reconnaître et écrire des fractions égales | bandes 3/5 = 6/10, écriture décimale, compléter, simplifier, erreur de Léa (2/3 ≠ 3/4) |
| 3278 | Entraînement - Entier, décimal ou non décimal ? | fractions décimales, fraction décimale égale, classer, 2/3 non décimal (division posée, produits, argument du dernier chiffre), calculatrice 5/6 |
| 3280 | Problème - Graduer une bande avec un guide-âne | 3 cm en 7 : pas de mm entiers, 3/7 cm, droite 7, 6 points, abscisses en septièmes, 12/7 cm, 0,43 approché |
| 3286 | Problème - Préparer la fête du collège | 2/3 de 12 œufs, 3/4 de 10 m (deux façons), 3/7 de 28, 2/5 de 45 €, retrouver le tout (3/5 = 9 m) |
| 3291 | Synthèse - La randonnée du club nature | demi-droite en km (7/4, 5/2 = 10/4), nombre mixte et décimal, distance 3/4 km ; partages 5/4 L et 5/3 km (non décimal, 1,667) ; 2/5 de 30 ; 30/4 baguettes → 8 |

Progression : 3 Découverte, 4 Entraînement, 2 Problème, 1 Synthèse. Chaque corrigé : méthode, étapes détaillées, résultat encadré, erreur fréquente ou « À retenir » ; `Solution:` courte. Couverture : `COUVERTURE.md`.

### Exercices retirés (11)
3276, 3277, 3281, 3282, 3283, 3284, 3288, 3289, 3290 : le même exercice « Partager des tartes sans en perdre » (six questions identiques, seuls les nombres changeaient). 3287 (même fraction de deux tartes différentes : relève de la comparaison, notion 284) et 3292 (graduation décimale : déjà couverte par 3278, 3273, 3285 et la notion 130).

### Figures (30 neuves, 32 emplacements, style livre, `figures/figures.py`)
- Les 3 images du cours et les 2 des exercices 3273 et 3280 sont remplacées ; 0 image en ligne conservée.
- Cours (8) : représentations (disque, bande, rectangle), le quart de 3 (deux partages), demi-droite en cinquièmes, guide-âne, nombre mixte 11/4, fractions égales 1/2 = 2/4 = 4/8, division posée 1 ÷ 3 (reste qui revient en orange), 3/4 de 20 €. Fiche (2) : demi-droite et quantité.
- Exercices (énoncé sans la réponse, corrigé en vert) : 3272 figures a–e + bande des quarts ; 3274 bandes de Nina et de Tom ; 3273 et 3285 demi-droites ; 3275 bande de 7 unités ; 3279 bandes A/B + bandes de Léa ; 3278 division posée 2 ÷ 3 ; 3280 guide-âne (M1 à M6) ; 3286 œufs et banderole ; 3291 parcours en km.
- `figures_livre.py` : 0 chevauchement texte / trait, aucune tolérance ; largeurs 442 à 728 px (resserrées après la 1re passe téléphone).

### Contrôles
- `verif_132.py` : **715 contrôles**, 0 échec (`132_verification.log`) : 249 égalités et inégalités des textes recalculées en fractions exactes (sympy), 160 réponses, 4 erreurs citées vérifiées fausses, abscisses des points des demi-droites = fractions écrites, divisions posées refaites pas à pas, points du guide-âne équidistants, parts des barres, figures d'énoncé sans la réponse, structure des corrigés, progression, 10 + 11 = 21 Id, absence de « brevet ».
- `verifier_notion.py --navigateur` : **OK, 0 problème** (`132_validation.log`). `controle_apercu.mjs` : 64 vues sur 64 sans problème (`132_captures.log`, captures dans `captures_refonte/`).
- Captures téléphone regardées en deux passes groupées (cours, fiche, exercices 3272, 3274, 3275, 3278, 3280, 3286, 3291…). Corrigé après la 1re passe : 13 figures resserrées, tableau des écritures usuelles passé en 2 colonnes, chaînes de calcul de 3280 et 3291 découpées, méthodes en sous-listes, « entre 1 km et 2 km ».

### Pour l'orchestrateur
- Après `publier_lot.ps1 6e 132`, lancer `retirer_exercices.py` (11 Id).
- Les anciennes images `figures/images/droite_quarts.png`, `guide_ane.png`, `trois_quarts.png` ne sont plus appelées (copie dans la sauvegarde) ; les fichiers de l'ancienne coordination (scripts, journaux, captures) sont laissés en place.

---

## Historique : 31 octobre et 1er novembre 2026
Notion 132 prête le 31 octobre 2026 (autre session) : cours et fiche relus, 21 exercices (dont 11 « Partager des tartes sans en perdre »), 3 figures ; complément du 1er novembre (3279, 3286, 3287, 3292 remplacés). Rapport complet dans `sauvegardes/avant_refonte_20261105/RAPPORT.md`.

## Reprise des schémas — 17/11 9 h 41
Reprise des schémas question par question : 5 schémas ajoutés dans les étapes des corrigés (3274 Q6 sept bandes pour cinq enfants, 3285 Q6 ruban de 13/4 m, 3286 Q3 stands de la classe, 3291 Q6 enfants et adultes, 3291 Q7 baguettes). Le cours avait déjà un schéma par partie. Contrôles : notion OK, aperçu OK, verif 725/725 ; contrôle de pédagogie toujours sous les seuils (cours 11 419 car., 2 « à retenir »), comme avant la reprise : à revoir. Mis en ligne (sauvegarde avant_import_20261117-094032.json).

## Reprise des schémas — 17/11 22 h 30
rien de faux (207 calculs refaits ; les égalités fausses repérées sont des « vrai ou faux » de l'énoncé) ; égalité fausse « 2/3 = 0,67 » d'une erreur fréquente réécrite en mots et placée sous sa question (3278) ; 1 erreur fréquente ajoutée (3274) ; contrôle périmé du chapitre mis à jour (exercices retirés) ; schémas tous contrôlés, aucun à changer

## 01/12 — Transition texte → images (6e 4/26), en ligne à 10 h 48

- Corrigés des 10 exercices réécrits en entier (transition_132.py, ETAPES) : méthode, étape, résultat et erreur fréquente à chaque question ; 249 relations recalculées par le verif d'origine ; exemples du cours jamais repris dans les exercices.
- 20 figures nouvelles : 17 dans les corrigés (comparaison à 1, parts inégales, bandes bout à bout, fractions égales, traits et intervalles, groupes de parts, nombre mixte, classement entier/décimal/non décimal, guide-âne, fraction d'une quantité, gourdes, sentier), 3 dans le cours.
- Cours réécrit (11 419 → 5 016 car. lus, 11 figures) ; fiche 1 154 car., 3 images.
- Mesures : 0,62 image/question, 222 car./question, 90 % d'énoncés illustrés.
- Contrôles : verif_132.py = verif_132_origine.py (733) + verif_transition_132.py ; aucun exercice retiré.
