# Notion 129 (6e) : Entiers et décimaux

## Refonte 10 exercices 2026-11-04

**État : prêt** (refonte-6e-129, 2026-11-04). Référence : `source_en_ligne/` (ré-export du 04/11). 10 exercices gardés (Id inchangés, tous réécrits de zéro), 11 retirés (`exercices_retires.txt`), aucun `nouveau-N`, aucune ligne `Id:` modifiée. Sauvegarde des fichiers finaux et figures d'avant la refonte : `sauvegardes/avant_refonte_20261104/`.

Programme vérifié : cycle 3, arrêté du 10 avril 2025 (BO n° 16 du 17 avril 2025), en vigueur en 6e. Nouveautés de 6e intégrées : vocabulaire « nombre mixte », « un entier est un décimal », « un pourcentage est un nombre », conversions de mesures par ×10, ×100, ×1 000 (pas de tableau de conversion). Comparaison, encadrement, arrondi → notion 130 ; 1/3 non décimal → notion 132 (simple renvoi dans le cours).

### Cours et fiche
- **Cours 132 réécrit façon manuel** (titre inchangé) : objectifs, prérequis ; I. grands nombres (chiffres, rangs, classes, tableau, lecture, liens ×10 / ×1 000, écrire en chiffres, règles d'écriture en lettres — orthographe recommandée : traits d'union, million/milliard noms, mille invariable, accords de vingt et cent —, décomposition) ; II. chiffre des… / nombre de… (figure, erreur fréquente) ; III. dixièmes, centièmes, millièmes, fractions décimales ; IV. nombres décimaux (virgule, partie entière / partie décimale, valeur de chaque chiffre en tableau natif, un entier est décimal, pourcentage, erreurs) ; V. passer d'une écriture à l'autre (fraction décimale, nombre mixte, décomposition, trois méthodes, droite graduée et loupe, rôle des zéros) ; VI. mesures ; « À retenir ».
- **Fiche 198 refaite** : grands nombres, unités de numération, tableau des quatre écritures, 5 erreurs classiques ; 2 figures.
- Exemples du cours ($4\,207\,350\,018$ ; $63{,}507$ ; $2{,}47$…) tous différents de ceux des exercices. Aucune mention du brevet.

### Exercices gardés (10)
| Id | Titre | Capacités |
|---|---|---|
| 3167 | Découverte - Lire et écrire les grands nombres | tableau de numération, lettres ↔ chiffres, classes vides, accords |
| 3170 | Découverte - Dixièmes et centièmes en images | bande de 10, carrés de 100, fraction décimale, virgule, nombre mixte, 0,6 / 0,06 |
| 3169 | Découverte - Fractions décimales et écriture à virgule | fraction ↔ virgule (12 conversions), 0,5 = 5/10 = 50/100 = 500/1 000, erreur de Tom |
| 3168 | Entraînement - Partie entière et valeur des chiffres | tableau décimal, partie entière / décimale, valeur des chiffres, décomposition, zéros intérieurs |
| 3171 | Entraînement - Le chiffre des… ou le nombre de… ? | entiers et décimaux, erreur de Léa (6,25 : 62 dixièmes, 625 centièmes) |
| 3172 | Entraînement - Plusieurs écritures d'un même nombre | écritures de 3,4, fraction ↔ nombre mixte, zéros inutiles, entier décimal, 35 % |
| 3177 | Problème - Lire des longueurs sur une règle graduée | droite au dixième + loupe au centième, fractions décimales, nombres mixtes, mm |
| 3173 | Problème - Les mesures du goûter | L/mL, kg/g, m/cm, erreur 2,75 kg, canette, quantité manquante |
| 3174 | Problème - Des grands nombres pour décrire le monde | distances (150 millions, 4,5 milliards de km), population (ONU, INSEE 2025), vis en boîtes et cartons |
| 3181 | Synthèse - Enquête sur deux nombres mystères | partie A grand nombre (chiffres, lettres, nombre de…) ; partie B 3,408 (toutes les écritures, centièmes, zéro intérieur) |

Progression : 3 Découverte, 3 Entraînement, 3 Problème, 1 Synthèse. Chaque corrigé : méthode, étapes détaillées, résultat encadré, erreur fréquente ou « À retenir » ; `Solution:` courte. Couverture détaillée : `COUVERTURE.md`.

### Exercices retirés (11)
3175, 3176, 3178, 3179, 3180, 3182, 3183, 3184, 3185, 3186, 3187 : les 21 exercices en ligne étaient 7 énoncés répétés en « Parcours 1, 2, 3 » (mêmes questions, autres valeurs). Le thème « Décimal ou non décimal ? » (1/3) relève de la notion 132.

### Figures (16 neuves, style livre, `figures/figures.py`)
- L'ancienne image du cours (deux carrés quadrillés) est remplacée ; il n'y avait aucune autre image (0 conservée).
- Cours (5) : tableau de numération des entiers, chiffre / nombre de millions (accolade et flèche), unité partagée en 10 et en 100, tableau décimal (partie entière | partie décimale, en-têtes verticaux), droite graduée au dixième avec loupe au centième. Fiche (2) : unités, tableau décimal.
- Exercices : 3167 tableau vide / rempli en vert ; 3170 bandes et carrés énoncé / corrigé en vert ; 3168 tableau décimal vide / rempli ; 3171 accolade et flèche en vert ; 3177 règle + loupe énoncé / corrigé (valeurs et points placés en vert) ; 3181 deux tableaux remplis en vert.
- `figures_livre.py` : 0 chevauchement texte / trait, aucune tolérance, toutes ≤ 900 px. Après la 1re passe téléphone : tableaux rétrécis (en-têtes verticaux), légende des carrés sous la figure, droites resserrées.

### Contrôles
- `verif_129.py` : **196 contrôles** sympy en rationnels exacts (cours, fiche, chaque question, figures cohérentes avec les textes, écriture en lettres recalculée par un générateur aux règles de l'orthographe recommandée, structure des corrigés, absence de « brevet » et de caractères de contrôle) — tout juste.
- `verifier_notion.py --navigateur` : **OK, 0 problème** (notes : 10 titres changés, 11 exercices retirés volontairement). `controle_apercu.mjs` avec captures (`captures_refonte/`) : « Aucun problème détecté ».
- Captures téléphone regardées en deux passes groupées (cours, fiche, 10 exercices). Corrigé après la 1re passe : formules coupées ou réduites (classes, unités, décomposition, écritures de 63,507, chaînes des exercices 3172, 3173, 3174, 3181) découpées en lignes alignées ou en listes ; question 1 de 3172 en liste lettrée.

### Pour l'orchestrateur
- Après `publier_lot.ps1 6e 129`, lancer `retirer_exercices.py` (11 Id).
- Le dossier contient aussi des scripts et journaux de l'ancienne coordination 6e (publier_6e.py, captures_6e/…) : non modifiés.

---

## Historique : 1er novembre 2026
Notion 129 — prête le 1er novembre 2026. Cours réécrit, fiche compacte, 21 exercices (sept familles × trois parcours), 1 figure. Sauvegardes dans `sauvegardes/avant_revision_20261030`.

## Reprise des schémas — 17/11 8 h 26
- 5 schémas ajoutés : 1 dans le cours (partie VI, tableau des masses : 4 kg 60 g = 4,060 kg) et 4 dans des corrigés d'exercices qui n'en avaient pas (3169 Q4, 3172 Q1, 3173 Q3, 3174 Q1).
- Contrôles : verif_129 196/0 ; verifier_notion OK ; controle_apercu OK (controle_pedagogie : cours 10 288 car., corrigé moyen 2 923 — antérieur, à revoir).
- MISE EN LIGNE le 17/11 à 8 h 26 (sauvegarde avant_import_20261117-082550.json).

## Reprise des schémas — 17/11 10 h 17
Relecture question par question : 1 schéma ajouté (3170 Q5, deux carrés de 100 : 0,6 = 60 petits carrés contre 0,06 = 6 petits carrés). Tableaux de numération, règle graduée et grands nombres avaient déjà leurs schémas. Contrôles : notion OK, aperçu OK, verif 196/196 ; pédagogie toujours sous le seuil de longueur du cours (10 288 car.), comme avant : à revoir. Mis en ligne (sauvegarde avant_import_20261117-101726.json).

## Reprise des schémas — 17/11 22 h 24
rien de faux (79 calculs refaits, données réelles vérifiées) ; 5 erreurs fréquentes placées sous leur question, 3 ajoutées ; « 1 = 10 dixièmes » écrit « 1 unité = 10 dixièmes » (exercice et cours) ; règle à loupe (3177 et cours) : le pointillé traversait le nombre 3, il part maintenant sous les nombres. Format 6e conservé (seuils du contrôle de profondeur créés après la 6e, non visés par cette passe)

## 01/12 — Transition texte → images (6e 1/26), en ligne à 10 h 21

- Corrigés des 10 exercices réécrits en entier (transition_129.py, ETAPES) : méthode, étape, résultat et erreur fréquente à chaque question, un « à retenir » par exercice ; nombres en lettres exigés gardés ; espace insécable posée entre « $ » et les unités.
- 31 figures nouvelles (figures/figures_transition.py) : 5 dans les énoncés (tableau vierge, grand nombre dans le tableau, 3,4 en carrés, quantités du goûter, distances au Soleil à l'échelle), 21 dans les corrigés (classes lues en lettres, zéros des classes, parts de l'unité, carrés de centièmes, accolades « nombre de… », zéros inutiles, loupe, barres de conversion, chaîne ÷ 1 000…), 5 dans le cours.
- Cours réécrit (10 296 → 5 084 car. lus, 11 figures) ; fiche 1 106 car., 3 images.
- Mesures : 0,69 image/question, 256 car./question, 90 % d'énoncés illustrés.
- Contrôles : verif_129.py = verif_129_origine.py (196) + verif_transition_129.py ; aucun exercice retiré.
