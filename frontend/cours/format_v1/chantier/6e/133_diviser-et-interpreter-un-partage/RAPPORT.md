# Notion 133 (6e) : Diviser et interpréter un partage

## Refonte 10 exercices 2026-11-05

**État : prêt** (refonte-6e-133, 2026-11-05). Référence : `source_en_ligne/` (ré-export du 04/11). 10 exercices gardés (Id inchangés, tous réécrits de zéro), 11 retirés (`exercices_retires.txt`), aucun `nouveau-N`, aucune ligne `Id:` modifiée. Sauvegarde des fichiers d'avant la refonte : `sauvegardes/avant_refonte_20261105/`.

Programme vérifié sur le texte officiel (cycle 3, arrêté du 10 avril 2025, BO n° 16 du 17 avril 2025, et document d'accompagnement 2025, copies locales dans `livre/archives/programmes-officiels/sixieme-2026/`) : sens partition / quotition, division euclidienne par un entier inférieur à 100 (vocabulaire, posée, vérifiée), interprétation (quotient, quotient + 1, reste), lien avec les durées, division d'un décimal par un entier inférieur à 10 en situation, divisions qui ne s'arrêtent pas (valeur approchée), multiples et diviseurs. **Critères de divisibilité : seulement par 2, 5 et 10 en 6e** (le texte officiel l'écrit) ; ceux par 3 et 9, présents dans l'ancienne version, deviennent un simple « Pour aller plus loin » (5e). Aucune mention du brevet. Couverture détaillée : `COUVERTURE.md`.

### Cours et fiche
- **Cours 279 réécrit façon manuel** (titre inchangé) : objectifs, prérequis ; I. deux sens de la division (schéma en barres) ; II. division euclidienne (paquets de jetons, définition, encadrement, reste trop grand) ; III. poser une division (853 ÷ 4 annotée, 875 ÷ 23 avec la table de 23, zéro au quotient, calculatrice) ; IV. interpréter (102 personnes à des tables de 8 : tableau quotient / quotient + 1 / reste / places libres, durées, lien avec les fractions) ; V. poursuivre après la virgule (13 € entre 4, 2 L de jus, 25 ÷ 6 qui ne s'arrête pas, arrondir selon la situation) ; VI. multiples et diviseurs (critères 2, 5, 10, autres diviseurs, tous les diviseurs de 18) ; VII. problème en quatre étapes ; « À retenir ».
- **Fiche 202 refaite** : 5 parties denses, formule encadrée, tableau d'interprétation, 2 figures, 5 erreurs classiques.
- Exemples du cours et de la fiche tous différents de ceux des exercices (contrôlé par `verif_133.py`).

### Exercices gardés (10)
| Id | Titre | Capacités |
|---|---|---|
| 3251 | Découverte - Partager ou faire des groupes | valeur d'une part / nombre de parts, 4 situations, même calcul deux sens, inventer deux problèmes |
| 3253 | Découverte - Comprendre le quotient et le reste | 47 billes en sachets de 6, encadrement, égalité et vocabulaire, reste trop grand (Léo), ce qui manque |
| 3256 | Découverte - Poser une division euclidienne | 917 ÷ 4, 1 432 ÷ 7 (zéro au quotient), 6 048 ÷ 8 (reste nul), vérification, erreur de Tom, multiple / diviseur |
| 3258 | Entraînement - Diviser par un nombre à deux chiffres | table de 24, 1 000 ÷ 24, 3 785 ÷ 37, calculatrice (7 000 ÷ 58), 1 010 ÷ 24 déduit |
| 3260 | Entraînement - Interpréter le quotient et le reste | album (q, q + 1, reste, places libres), bouquets, ruban, 500 min en h min, cartes |
| 3262 | Entraînement - Multiples, diviseurs et critères de divisibilité | tableau critères 2 / 5 / 10, diviseurs par division, diviseurs de 28, équipes de 36, vrai / faux |
| 3261 | Entraînement - Poursuivre un partage après la virgule | 23 € entre 4, 1,8 L dans 8 verres (cL), verres de 25 cL, 10 m en 3 (non décimal, arrondi, ≈) |
| 3267 | Problème - Organiser une sortie au zoo | cars (q + 1), places libres, guides, coût par élève à la calculatrice et arrondi au centime supérieur, durée du trajet |
| 3268 | Problème - Le potager du collège | rangs de salades (diviseurs de 84), graines multiples de 10 et de 7, 13,5 kg ÷ 6, radis (ce qui manque) |
| 3271 | Synthèse - La course solidaire du collège | dossards (347 ÷ 25, q + 1), bouteilles (partage avec reste), 12,5 tours, dons 2 082 ÷ 4, équipes de relais |

Progression : 3 Découverte, 4 Entraînement, 2 Problème, 1 Synthèse. Chaque corrigé : méthode, étapes détaillées, résultat encadré, erreur fréquente ou « À retenir » ; `Solution:` courte.

### Exercices retirés (11)
3252, 3254, 3255, 3257, 3259, 3263, 3264, 3265, 3266, 3269, 3270 : les 21 exercices en ligne étaient 7 énoncés répétés en « Parcours 1, 2, 3 » (mêmes quatre questions, autres valeurs), avec des corrigés génériques (« Raisonnement et calcul ») ; la famille « Tester un partage sans reste » utilisait en plus les critères par 3 et 9, hors programme de 6e. Leurs idées utiles sont reprises dans les 10 exercices gardés (détail dans `exercices_retires.txt`).

### Figures (25 neuves, 27 emplacements, style livre, `figures/figures.py`)
- Il n'y avait aucune image en ligne ; 0 image conservée.
- Cours (6) : deux sens en barres, paquets de jetons, potence annotée 853 ÷ 4, 875 ÷ 23, tables de 8 places, 25 ÷ 6 (reste qui revient en orange). Fiche (2) : barres, potence annotée.
- Exercices : 3251 barres corrigées ; 3253 billes (énoncé, sans la réponse) et sachets (corrigé) ; 3256 trois divisions posées ; 3258 deux divisions ; 3260 pages d'album ; 3262 rectangles de 28 ; 3261 1,8 ÷ 8, verres de 25 cL, 10 ÷ 3 ; 3267 232 ÷ 56 et cars ; 3268 rangs de salades ; 3271 347 ÷ 25, tours de stade, 2 082 ÷ 4.
- Divisions posées **générées par l'algorithme** (pas de chiffre tapé à la main) : quotient et reste en vert gras dans les corrigés, égalité a = b × q + r sous la potence, zéros ajoutés en gris.
- `figures_livre.py` : 0 chevauchement texte / trait, aucune tolérance ; largeurs 400 à 787 px.

### Contrôles
- `verif_133.py` : **836 contrôles**, 0 échec (`133_verification.log`) : 238 égalités et inégalités des textes recalculées en rationnels exacts (sympy), 144 réponses (divisions euclidiennes, arrondis, interprétations, diviseurs, critères), 3 erreurs citées vérifiées fausses, chaque division posée refaite indépendamment ligne par ligne, comptage des jetons / tables / photos / salades / parts des barres, énoncé sans la réponse, structure des corrigés, progression, 10 + 11 = 21 Id, absence de « brevet », critères 3 et 9 seulement en « Pour aller plus loin ». Test de mutation : une égalité fausse est bien détectée.
- `verifier_notion.py --navigateur` : **OK, 0 problème** (`133_validation.log`). `controle_apercu.mjs` : 64 vues sur 64 sans problème (`133_captures.log`, captures dans `captures_refonte/`).
- Captures téléphone regardées en deux passes groupées (cours entier, fiche, exercices 3251, 3253, 3260, 3261, 3267, 3271). Corrigé après la 1re passe : 5 figures resserrées (barres, verres, tours, tables en rangées de 4), note trop petite du schéma en barres remplacée par une accolade, exposant « e » droit dans les figures ; 2e passe : encadrement de 3260 découpé (virgule orpheline), formulation de l'erreur fréquente.

### Pour l'orchestrateur
- Après `publier_lot.ps1 6e 133`, lancer `retirer_exercices.py` (11 Id).
- Les fichiers de l'ancienne coordination (captures_6e, verif_math_6e.py, revision_pedagogique_6e.json…) concernent l'ancienne version : laissés en place, non utilisés.

---

## Historique : 1er novembre 2026
Notion 133 prête le 1er novembre 2026 (autre session) : cours réécrit, fiche compacte, 21 exercices (sept familles × trois parcours), aucune figure. Rapport complet dans `sauvegardes/avant_refonte_20261105/RAPPORT.md`.

## Reprise des schémas — 17/11 8 h 36
- 2 schémas ajoutés dans le cours : partie VI (rectangles de 18 carreaux, diviseurs de 18) et partie VII (paquets de 12 cahiers, reste 6).
- Contrôles : verif_133 838/0 ; verifier_notion OK ; controle_apercu OK.
- MISE EN LIGNE le 17/11 à 8 h 36 (sauvegarde avant_import_20261117-083548.json).

## 17/11 10 h 27 — Relecture question par question

16 questions des corrigés ont déjà leur schéma (sachets de billes, divisions posées, album, diviseurs de 28, jus et ruban, cars et places libres, potager, dossards, tours du stade, dons). Les autres questions sont des calculs ou des interprétations écrites, sans besoin de dessin. Aucun ajout ; rien republié.

## Reprise des schémas — 17/11 22 h 32
rien de faux (211 calculs refaits) ; égalité fausse « 10 ÷ 3 = 3,33 » d'une erreur fréquente réécrite en mots (3261) ; 5 erreurs fréquentes placées sous leur question, 2 ajoutées (3253, 3271) ; contrôle périmé du chapitre mis à jour ; schémas tous contrôlés, aucun à changer

## 01/12 — Transition texte → images (6e 5/26), en ligne à 11 h 02

- Corrigés des 10 exercices réécrits en entier (transition_133.py, ETAPES) : méthode, étape, résultat et erreur fréquente à chaque question ; toutes les égalités recalculées par le verif d'origine (aucune égalité fausse écrite) ; exemples du cours jamais repris dans les exercices.
- 23 figures nouvelles : 9 dans les énoncés (100 % illustrés), 11 dans les corrigés (sachets, erreur de Tom, encadrement à la calculatrice, durée, équipes, partage de 23 €, guides, graines, radis, bouteilles, relais), 3 dans le cours (encadrement de 29, critères de divisibilité, arrondi de 25/6 au centième).
- Cours réécrit (10 822 → 6 919 car. lus, 11 figures) ; fiche 1 518 car., 4 images.
- Mesures : 0,63 image/question, 286 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_133.py = verif_133_origine.py (905) + verif_transition_133.py (250) ; aucun exercice retiré.
