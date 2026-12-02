# Notion 142 (6e) : Triangles et cercle circonscrit

## Refonte 10 exercices 2026-11-09

**État : prêt** (refonte-6e-142, 2026-11-09). Référence : `source_en_ligne/` (ré-export du 04/11 : cours 283, fiche 214, 21 exercices). 10 exercices gardés (Id inchangés, tous réécrits de zéro, nouveaux titres), 11 retirés (`exercices_retires.txt`), aucun `nouveau-N`, aucune ligne `Id:` modifiée. Sauvegarde des fichiers d'avant la refonte : `sauvegardes/avant_refonte_20261109/` (avec l'`etat.json` « importe » du 01/11).

### Programme vérifié
Texte officiel (cycle 3, arrêté du 10 avril 2025, BO n° 16 du 17 avril 2025, rentrée 2026) et « Exemples de réussite 6e », copies locales dans `livre/archives/programmes-officiels/sixieme-2026/`. Partie « Triangles » de 6e : construire des triangles (trois longueurs « lorsque la construction est possible », deux longueurs et l'angle compris, une longueur et deux angles adjacents) ; « à l'aide du compas, l'élève remarque que la donnée de trois longueurs ne permet pas toujours de construire un triangle » ; propriétés angulaires des triangles particuliers ; somme des angles (accolement puis admise ; démonstration des 60° de l'équilatéral ; trois angles d'un isocèle à partir d'un seul) ; médiatrices concourantes (arguments de la preuve) et cercle circonscrit. Les deux exemples officiels sont repris : isocèle en A avec AB = 4 cm et BAC = 30° (3505), alignement de E, F, I par les angles (3517). Le nom « inégalité triangulaire » n'est pas employé (seul le constat est au programme). Couverture détaillée : `COUVERTURE.md` (réécrite).

### Cours et fiche
- **Cours 283 réécrit de zéro façon manuel** (titre inchangé) : objectifs, prérequis ; I. vocabulaire (sommet, côté, côté opposé, angle compris), figure à main levée codée, triangles particuliers (base, sommet principal, hypoténuse), « le dessin ne prouve rien » ; II. les trois constructions (méthodes pas à pas, figures avec arcs), constat « possible / aplati / impossible » ; III. somme des angles (accolement, exemple, triangle rectangle, pas deux angles droits ou obtus), isocèle et équilatéral (propriétés et réciproques, démonstration des 60°, méthode « un seul angle connu ») ; IV. rappel de la médiatrice (outil), médiatrices concourantes (démonstration), cercle circonscrit (définition, méthode, position du centre) ; « À retenir ».
- **Fiche 214 refaite** (titre « Résumé : Triangles et cercle circonscrit ») : tableau des triangles particuliers, les trois constructions, condition des trois longueurs, formule encadrée, exemples isocèles, méthode du cercle circonscrit, 4 erreurs classiques, 2 figures.
- Exemples du cours et de la fiche différents des exercices (contrôlé par `verif_142.py`).

### Exercices gardés (10)
| Id | Titre | Contenu |
|---|---|---|
| 3509 | Découverte - Vocabulaire et codage des triangles | 5 triangles codés à identifier (dont un sans codage), sommet principal, base, angles à la base, hypoténuse, côté opposé, 2 figures à main levée codées, vrai/faux |
| 3503 | Découverte - Construire un triangle connaissant ses trois longueurs | KLM (7 ; 4,5 ; 5 cm) : pourquoi un cercle, construction au compas, deux points possibles ; équilatéral de 4,5 cm ; isocèle de base 4 cm |
| 3506 | Découverte - Trois longueurs : triangle possible ou non ? | essai de Lina (3 + 4 < 8), 5 triplets (possible, impossible, aplati), troisième côté possible, ficelle de 12 cm |
| 3505 | Entraînement - Construire avec deux côtés et l'angle compris | DEF (6 cm, 4 cm, 50°, EF ≈ 4,6 cm) ; isocèle en A, AB = 4 cm, 30° (exemple officiel, angles à la base 75°) ; rectangle RST à l'équerre (ST ≈ 5,8 cm) |
| 3512 | Entraînement - Construire avec un côté et deux angles | GHI (6 cm, 40°, 65°) mesuré puis calculé (75°) ; 60° et 60° → équilatéral ; 100° et 85° → impossible |
| 3515 | Entraînement - Calculer les angles d'un triangle | quelconque, rectangle, isocèle (angle au sommet ou à la base connu), preuve des 60°, pas deux angles obtus ou droits |
| 3518 | Entraînement - Médiatrices et cercle circonscrit | ABC (6, 5, 4 cm), deux médiatrices au compas, OA = OB = OC, troisième médiatrice, rayon ≈ 3 cm ; DEF obtus : centre à l'extérieur |
| 3521 | Problème - Retrouver le centre d'une assiette cassée | morceau d'assiette sur quadrillage, O par deux médiatrices, 5 carreaux au-dessus de B, rayon 10 cm, diamètre 20 cm |
| 3517 | Problème - Trois points alignés ? | équilatéral + isocèle en F avec 30° : 60° + 120° = 180°, alignés ; avec 35° : 170°, non alignés (le dessin trompe) |
| 3520 | Synthèse - Un triangle isocèle et son cercle circonscrit | figure codée, angles 65°/65°/50°, construction (côté + deux angles), RS ≈ 5,9 cm, R sur la médiatrice de [ST], cercle circonscrit (≈ 3,3 cm), centre intérieur |

Progression : 3 Découverte, 4 Entraînement, 2 Problème, 1 Synthèse. Chaque corrigé : une partie par question avec méthode, étapes détaillées, résultat encadré ; erreur fréquente et « À retenir » dans chaque exercice ; `Solution:` courte. Aucun doublon avec 140 (distances, cercle), 141 (angles, rapporteur, bissectrice) ni 144 (la médiatrice n'apparaît que comme outil).

### Exercices retirés (11)
3504, 3507, 3508, 3510, 3511, 3513, 3514, 3516, 3519, 3522, 3523 : copies (trois questions identiques, seules les longueurs ou les angles changeaient) des séries « trois côtés », « construction impossible », « isocèle de base … », « côté et deux angles », « déduire les angles », « cercle circonscrit », « contrôler un centre ». Leur contenu est repris en plus complet dans les 10 gardés. Détail dans `exercices_retires.txt`.

### Figures (39 neuves, 43 emplacements, style livre, `figures/figures.py`)
- En ligne : 17 images (cours ×2, exercices ×15, dont 8 dans les exercices gardés), sans arcs ni codage : toutes remplacées ou retirées avec leur exercice ; 0 image conservée (le vérificateur annonce 7 images non appelées, supprimées à l'import). Les 15 anciens PNG locaux sont dans la sauvegarde.
- Cours (10) : vocabulaire + main levée codée, triangles particuliers codés, constructions trois longueurs / deux côtés et angle / côté et deux angles, possible-aplati-impossible, accolement des trois angles (angle plat), médiatrice au compas, cercle circonscrit (trois médiatrices codées), position du centre (aigu, rectangle, obtus). Fiche : 2 figures du cours.
- Exercices : énoncé = figure à main levée (trait irrégulier, données seules, triangles posés en biais pour varier le positionnement) ou figure de données ; corrigé = construction en vert avec ses arcs de compas, codages et mesures en vert. 3509 en 2 colonnes pour le téléphone.
- Toutes les constructions sont calculées en vraie grandeur puis réduites ; `verif_142.py` relit chaque coordonnée. Largeurs ≤ 900 px. `figures_livre.py` : 0 chevauchement texte / trait, aucune tolérance.

### Contrôles
- `verif_142.py` : **324 contrôles, 0 échec** (`142_verification.log`) : 76 relations des textes recalculées en rationnels exacts (sympy), test de mutation ; mesures annoncées recalculées exactement (loi des cosinus et des sinus, rayon par la formule de Héron, 120° de DEF, centre (5 ; 6) de l'assiette par `sympy.Triangle.circumcenter`) ; 19 triplets « possible / aplati / impossible » ; figures (longueurs, angles, centres équidistants, E, F, I alignés pour 30° et à 170° pour 35°) ; structure (10 + 11 = 21 Id, progression, une partie de corrigé et une réponse par question, aucun « brevet », énoncés sans réponse, exemples du cours ≠ exercices, images déclarées).
- `verifier_notion.py --navigateur` : **OK, 0 problème** (`142_validation.log`). `controle_apercu.mjs` : aucun problème (`142_captures.log`, captures dans `captures_refonte/`).
- Captures téléphone regardées en deux passes groupées (cours entier, fiche, énoncés 3509 et 3503, corrigés 3505, 3506, 3515, 3518, 3521, 3517, 3520). Corrigé après la 1re passe : figure des cinq triangles de 3509 trop petite sur téléphone, refaite en 2 colonnes. 2e passe sans défaut.

### Pour l'orchestrateur
- Après `publier_lot.ps1 6e 142`, lancer `retirer_exercices.py` (11 Id).
- La somme des angles d'un triangle et les angles des triangles particuliers sont traités ICI (partie « Triangles » du programme) ; la 141 n'en a pas en ligne. Si l'agent de la 141 en ajoute, éviter le doublon.
- Les fichiers de l'ancienne coordination (captures/, apercu_local.mjs, completer_sas.py, VALIDATION_FINALE.json, navigateur.json…) concernent l'ancienne version : laissés en place, non utilisés.

---

## Historique : 1er novembre 2026 (autre session)
Version précédente : 21 exercices de trois questions (séries de copies), figures sans arcs ni codage. Rapport complet dans `sauvegardes/avant_refonte_20261109/RAPPORT.md`.

## 17/11 10 h 00 — Reprise des schémas (question par question)

Cours : 10 schémas. Corrigés : constructions au compas et au rapporteur, inégalité triangulaire (dont le triangle aplati), angles, médiatrices, assiette cassée, alignement, cercle circonscrit : chaque question qui gagne à être vue a déjà son schéma. Aucun ajout nécessaire ; rien republié.

## Reprise des schémas — 17/11 22 h 59
60 calculs refaits, aucun faux (rayons 3 cm, 4 cm, 3,3 cm ; EF ≈ 4,6 ; ST ≈ 5,8 ; RS ≈ 5,9 recalculés) ; 2 figures : « O » décollé des médiatrices (3521, 3520) ; 1 erreur fréquente rangée (3520) ; solution « 6 = 6 » réécrite ; verif mis à jour

## 01/12 — Transition texte → images (6e 14/26), en ligne à 14 h 02

- Corrigés des 10 exercices réécrits en entier (transition_142.py, ETAPES) : méthode, étape, résultat et erreur fréquente à chacune des 51 questions ; 86 relations relues par le verif d'origine.
- 14 figures nouvelles : 1 dans le cours (isocèle 36°, 72°, 72°), 13 dans les corrigés (hypoténuse et côté opposé, équilatéral aussi isocèle, M sur deux cercles, deux triangles superposables, isocèle RST au compas, il manque 1 cm, troisième côté entre 4 et 10, triangle aplati, trois angles accolés, deux angles de 100°, rayon de l'assiette à l'échelle, E, F, I alignés, angles de RST).
- Relecture des planches : une figure corrigée avant publication (3517 : angles 60° et 120° inversés sur le dessin).
- Toutes les figures recompilées avec la règle de lisibilité.
- Cours réécrit (12 015 → 5 092 car. lus, 11 figures) ; fiche raccourcie (2 609 → 1 454 car., 3 images).
- Mesures : 0,65 image/question, 262 car./question, 90 % d'énoncés illustrés (synthèse 3520 : figure à faire par l'élève).
- Contrôles : verif_142.py = verif_142_origine.py (347) + verif_transition_142.py (258) ; aucun exercice retiré.
