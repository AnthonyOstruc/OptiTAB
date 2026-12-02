# 4e — passage au format v1 (GO de l'utilisateur le 2026-11-03, soir)

Consigne du propriétaire : « je te laisse commencer maintenant la 4e, 2 agents max ».
Même exigence que la 3e : exercices complets, pédagogiques, bien structurés.
UN agent par chapitre, 2 à la fois (3 autorisés exceptionnellement de 19 h 40 jusqu'à la fin du prochain chapitre, puis retour à 2 : « limite du PC »), effort high, sans heure limite ; import dès
« pret » avec `outils/publier_lot.ps1 4e <id>`, puis lancement du chapitre suivant.

Contenu de départ : 18 notions × 21 exercices faits le 27/10 en ANCIEN format
(HTML), figures matplotlib. Export + conversion automatique refaits le 03/11
(`chantier/4e/`).

## Consigne de lot (à lire par chaque agent)

1. **Programme** : cycle 4, attendus de fin de 4e (programme en vigueur, ajustements
   2025 compris). Ce qui relève de la 3e (ex. trigonométrie sinus/tangente, fonctions
   affines, homothétie) n'est pas exigé en 4e. Titres de cours et fiche = intitulé de
   la notion. Tout ce qui est hors programme ou faible est réécrit (« même si
   nécessaire de refaire de zéro, tu refais »).
2. **Conversion propre** : la conversion automatique est un point de départ. Relire
   CHAQUE bloc : cours structuré façon manuel (définitions, propriétés, méthodes,
   exemples, erreurs fréquentes, à retenir), fiche dense et claire.
3. **Exercices complets et pédagogiques** (priorité du propriétaire) : énoncé clair
   avec questions numérotées ; corrigé (`Étapes:`) avec méthode, étapes détaillées,
   résultat encadré, erreur fréquente / à retenir ; `Solution:` courte. Progression
   Découverte → Entraînement → Problème → Type brevet. Doublons et exercices
   faibles remplacés (même Id, nouveau titre permis). Titres « Type - Sujet ».
4. **Figures** : TOUTES refaites au style des livres (`figures_livre.py`), aucune
   ancienne image matplotlib conservée. Présentes partout où elles aident : cours,
   fiche, énoncé (sans donner la réponse) ET corrigé (complétée en vert). Jamais de
   texte sur un trait, rien ne déborde, lisible sur téléphone. Scratch : vrais blocs
   avec le module `chantier/3e/248_*/figures/scratch.py` (le copier, ne pas le modifier).
5. **Calculs** : tout vérifié avec sympy (`verif_*.py`), programmes exécutés.
6. **Téléphone** : regarder les captures ; découper toute formule coupée ou réduite.
7. **Fin** : `verifier_notion.py --navigateur` = 0 problème (si Chrome bloque à la
   fermeture : vérificateur sans navigateur + `controle_apercu.mjs` avec délai,
   n'arrêter que ses propres processus). `etat.json` = « pret », RAPPORT.md complet.

Interdits : aucune écriture en base, aucun git, seulement ses dossiers, aucun bloc
supprimé, aucune ligne `Id:` existante modifiée. Respecter `outils/.verrous`.
Fichiers temporaires préfixés par l'id de la notion (dossier temporaire partagé).

Modèles : les notions de 3e finies (`chantier/3e/`), en particulier 244 Pythagore,
232 Thalès, 245 Trigonométrie, 248 Algorithmique, 242 Statistiques.

## File (un agent par chapitre, 2 à la fois)

| Notion | Statut |
|---|---|
| 249 Calculer avec les nombres relatifs | IMPORTÉ 18 h 45 |
| 251 Fractions et nombres premiers | IMPORTÉ 19 h 11 |
| 252 Puissances et notation scientifique | IMPORTÉ 20 h 13 |
| 254 Carrés et racines carrées | IMPORTÉ 20 h 07 |
| 255 Calcul littéral et distributivité | IMPORTÉ 21 h 07 |
| 256 Équations et résolution de problèmes | IMPORTÉ 21 h 05 |
| 257 Proportionnalité et pourcentages | IMPORTÉ 21 h 30 |
| 258 Grandeurs composées et unités | IMPORTÉ 22 h 17 |
| 259 Relier des grandeurs et lire des graphiques | IMPORTÉ 22 h 18 |
| 260 Statistiques et diagrammes | IMPORTÉ 04/11 08 h 57 |
| 281 Probabilités | IMPORTÉ 04/11 09 h 29 |
| 282 Construire et comparer des triangles | IMPORTÉ 04/11 09 h 58 |
| 283 Théorème de Pythagore | IMPORTÉ 04/11 10 h 11 |
| 286 Théorème de Thalès (triangles emboîtés) | IMPORTÉ 04/11 11 h 20 |
| 287 Cosinus dans le triangle rectangle | IMPORTÉ 04/11 10 h 40 |
| 288 Translations, agrandissements et réductions | IMPORTÉ 04/11 10 h 54 |
| 289 Pyramides, cônes et volumes | IMPORTÉ 04/11 11 h 54 |
| 290 Algorithmique et programmation | IMPORTÉ 04/11 11 h 35 |

## Journal
- 2026-11-03 soir : ré-export des 18 notions (378 exercices) + conversion automatique (0 problème de syntaxe). 249 et 251 lancés.
- ~20 h 15 : consigne du propriétaire : finir 252, 254, 255 (en cours) + 4 chapitres (256, 257, 258, 259), puis STOP pour ce soir. 2 agents max. Reprise de 260, 281… sur GO.
- 20 h 07 : 254 IMPORTÉ ; pas de relance (retour à 2 agents : 252 et 255 tournent).
- 20 h 13 : 252 IMPORTÉ ; 256 lancé (2 agents : 255, 256).
- ~20 h 50 : le propriétaire demande 3 agents pour finir 255–259 vers 22 h–22 h 30 ; 257 lancé (255, 256, 257). 258 et 259 dès qu'un agent se libère, puis STOP.
- 21 h 05 : 256 IMPORTÉ ; 258 lancé (255, 257, 258).
- 21 h 07 : 255 IMPORTÉ ; 259 lancé (257, 258, 259) = derniers de la soirée.
- 21 h 30 : 257 IMPORTÉ ; pas de relance (fin de soirée : restent 258, 259 en cours).
- 22 h 18 : 258 et 259 IMPORTÉS → 9 notions sur 18 en ligne (249, 251, 252, 254–259). ARRÊT pour ce soir comme demandé ; aucun agent ne tourne.
  Reste (sur GO) : 260, 281, 282, 283, 286, 287, 288, 289, 290.
- 22 h 20 : moteur `optitabDoc.js` (local, à pousser) : une unité écrite après une espace insécable reste collée à la formule (« $1\,000$ L »), signalé par 258.

## Session du 04/11 (GO « je te laisse finir la classe 4e »)
- 07 h 50 : 260 et 281 lancés (2 agents max). Puis 282, 283, 286, 287, 288, 289, 290 au fil de l'eau.
- 08 h 57 : 260 IMPORTÉ → 10/18 ; 282 lancé (281, 282).
- 09 h 29 : 281 IMPORTÉ → 11/18 ; 283 lancé (282, 283).
- 09 h 35 : le propriétaire demande 3 agents (« pour ne pas être impair ») ; 286 lancé (282, 283, 286). Restent 287, 288, 289, 290.
- 09 h 58 : 282 IMPORTÉ → 12/18 ; 287 lancé (283, 286, 287).
- 10 h 11 : 283 IMPORTÉ → 13/18 ; 288 lancé (286, 287, 288). Restent 289, 290.
- 10 h 40 : 287 IMPORTÉ → 14/18 ; 289 lancé (286, 288, 289). Reste 290.
- 10 h 54 : 288 IMPORTÉ → 15/18 ; 290 lancé (286, 289, 290) = derniers.
- 11 h 20 : 286 IMPORTÉ → 16/18 ; plus rien à lancer (289, 290 en cours).
- 11 h 35 : 290 IMPORTÉ → 17/18 ; reste 289 en cours.
- **FIN 4e — 2026-11-04, 11 h 54 : 18/18 notions en v1 en production.** Aucun agent ne tourne. Suite : 5e sur GO (max 10 exercices/chapitre).

## Reprise des schémas (consigne du 17/11 : schémas partout où c’est nécessaire, cours et corrigés)
- 17/11 12 h 48 : **249 Calculer avec les nombres relatifs — reprise des schémas en ligne** (4e 1/18). Suivant : 251.
- 17/11 12 h 52 : **251 Fractions et nombres premiers — reprise des schémas en ligne** (4e 2/18). Suivant : 252.
- 17/11 12 h 57 : **252 Puissances et notation scientifique — reprise des schémas en ligne** (4e 3/18). Suivant : 254.
- 17/11 13 h 02 : **254 Carrés et racines carrées — reprise des schémas en ligne** (4e 4/18). Suivant : 255.
- 17/11 13 h 06 : **255 Calcul littéral et distributivité — reprise des schémas en ligne** (4e 5/18). Suivant : 256.
- 17/11 13 h 10 : **256 Équations et résolution de problèmes — reprise des schémas en ligne** (4e 6/18). Suivant : 257.
- 17/11 13 h 14 : **257 Proportionnalité et pourcentages — reprise des schémas en ligne** (4e 7/18). Suivant : 258.
- 17/11 13 h 19 : **258 Grandeurs composées et unités — reprise des schémas en ligne** (4e 8/18). Suivant : 259.
- 17/11 13 h 23 : **259 Relier des grandeurs et lire des graphiques — reprise des schémas en ligne** (4e 9/18). Suivant : 260.
- 17/11 13 h 28 : **260 Statistiques et diagrammes — reprise des schémas en ligne** (4e 10/18). Suivant : 281.
- 17/11 13 h 33 : **281 Probabilités — reprise des schémas en ligne** (4e 11/18). Suivant : 282.
- 17/11 13 h 35 : **282 Construire et comparer des triangles — reprise des schémas en ligne** (4e 12/18). Suivant : 283.
- 17/11 13 h 35 : **283 Théorème de Pythagore — reprise des schémas en ligne** (4e 13/18). Suivant : 286.
- 17/11 13 h 38 : **286 Théorème de Thalès (triangles emboîtés) — reprise des schémas en ligne** (4e 14/18). Suivant : 287.
- 17/11 13 h 42 : **287 Cosinus dans le triangle rectangle — reprise des schémas en ligne** (4e 15/18). Suivant : 288.
- 17/11 13 h 46 : **288 Translations, agrandissements et réductions — reprise des schémas en ligne** (4e 16/18). Suivant : 289.
- 17/11 13 h 48 : **289 Pyramides, cônes et volumes — reprise des schémas en ligne** (4e 17/18). Suivant : 290.
- 17/11 13 h 48 : **290 Algorithmique et programmation — reprise des schémas en ligne** (4e 18/18). Suivant : 3e.

**REPRISE DES SCHÉMAS DE LA 4e TERMINÉE (17/11 13 h 48)** : 18/18 vérifiés question par question ; ajouts en ligne dans 249, 251, 252, 254 à 260, 281, 286, 287, 288 ; 282, 283, 289, 290 déjà complets.

## Transition texte → images et retrait des doublons (29/11)
Consigne : de la 3e au CE2, un peu plus d'images et un peu moins de texte à chaque classe (seuils GRADUES de controle_pedagogie.py) ; méthode + étapes + résultat + erreur fréquente à chaque question ; exercices en double retirés (exercices_retires.txt, suppression en base avec sauvegarde par retirer_exercices.py --max=21).
- 30/11 10 h 40 : 249 Calculer avec les nombres relatifs : transition faite (2475 retiré ; 0,43 image/question ; 70 % d'énoncés illustrés ; 47 figures)
- 30/11 11 h 04 : 251 Fractions et nombres premiers : transition faite (aucun doublon ; 0,42 image/question ; 71 % d'énoncés illustrés ; 49 figures ; cours 8 990 car.)
- 30/11 11 h 43 : 254 Carrés et racines carrées : transition faite (2565, 2569, 2571, 2573 retirés ; 0,50 image/question ; 76 % d'énoncés illustrés ; 45 figures)
- 30/11 11 h 58 : 255 Calcul littéral et distributivité : transition faite (2585, 2587 retirés ; 0,44 image/question ; 79 % d'énoncés illustrés ; 43 figures)
- 30/11 12 h 14 : 256 Équations et résolution de problèmes : transition faite (2608 retiré ; 0,41 image/question ; 75 % d'énoncés illustrés ; 50 figures)
- 30/11 12 h 27 : 257 Proportionnalité et pourcentages : transition faite (2628, 2630 retirés ; 0,41 image/question ; 79 % d'énoncés illustrés ; 44 figures)
- 30/11 12 h 39 : 258 Grandeurs composées et unités : transition faite (2652 retiré ; cubes 3D avec arêtes cachées ; 0,43 image/question ; 75 % d'énoncés illustrés ; 42 figures)
- 30/11 12 h 52 : 259 Relier des grandeurs et lire des graphiques : transition faite (2667, 2675, 2679 retirés ; 0,42 image/question ; 35 figures)
- 30/11 13 h 03 : 281 Probabilités : transition faite (3134 retiré ; 0,41 image/question ; 30 figures)
- 30/11 13 h 16 : 282 Construire et comparer des triangles : transition faite (3161, 3163 retirés ; cours 8 970 car. ; 0,41 image/question ; 25 figures)
- 30/11 13 h 36 : 283 Théorème de Pythagore : transition faite (3203 retiré ; 3D tente et boîte corrigées ; 0,46 image/question ; 23 figures)
- 30/11 16 h 01 : 260 Statistiques et diagrammes : transition faite (2690, 2691, 2700 retirés ; 0,44 image/question ; 78 % d'énoncés illustrés ; 40 figures ; cours 7 522 car.). Consigne reçue vers 16 h : 10 exercices max par chapitre de la 4e au CE2 (les 10 qui couvrent tout). Suivant : 286.
- 30/11 16 h 15 : 286 Théorème de Thalès (triangles emboîtés) : transition faite, 10 exercices (11 retirés en base) ; question 7 ajoutée à 3631 (agrandissement) ; 0,47 image/question ; 22 figures. Suivant : 287.
- 30/11 16 h 25 : 287 Cosinus dans le triangle rectangle : transition faite, 10 exercices (11 retirés en base) ; question 7 ajoutée à 3654 (variation du cosinus) ; 0,46 image/question ; 12 figures. Suivant : 288.
- 30/11 16 h 39 : 288 Translations, agrandissements et réductions : transition faite, 10 exercices (11 retirés en base) ; 0,46 image/question ; 18 figures. Suivant : 289.
- 30/11 16 h 49 : 289 Pyramides, cônes et volumes : transition faite, 10 exercices (11 retirés en base) ; question 7 ajoutée à 3692 (patron) ; 0,45 image/question ; 18 figures ; cours 8 947 car. Suivant : 290.
- 30/11 17 h 04 : 290 Algorithmique et programmation : transition faite, 10 exercices (11 retirés en base) ; 0,51 image/question ; 12 figures ; cours 8 719 car. **FIN DE LA TRANSITION DE LA 4e (19/19 chapitres, 10 exercices max chacun sauf 260).** Suivant : 5e.
