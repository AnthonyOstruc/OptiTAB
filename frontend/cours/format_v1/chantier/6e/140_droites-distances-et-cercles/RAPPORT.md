# Notion 140 (6e) : Droites, distances et cercles

## Refonte 10 exercices 2026-11-09

**État : prêt** (refonte-6e-140, 2026-11-09). Référence : `source_en_ligne/` (ré-export du 04/11). 10 exercices gardés (Id inchangés, tous réécrits de zéro, nouveaux titres), 11 retirés (`exercices_retires.txt`), aucun `nouveau-N`, aucune ligne `Id:` modifiée. Sauvegarde des fichiers d'avant la refonte : `sauvegardes/avant_refonte_20261109/`.

Programme vérifié sur le texte officiel (cycle 3, arrêté du 10 avril 2025, BO n° 16 du 17 avril 2025, document d'accompagnement 2025 ; copies locales dans `livre/archives/programmes-officiels/sixieme-2026/`) : notations et codages, perpendicularité et parallélisme (équerre, règle), distance entre deux points et plus court chemin ($AC + CB \geqslant AB$, égalité seulement sur le segment), milieu (définition et construction), cercle et disque comme ensembles de points, rayon, diamètre, corde, problèmes de distances à un point (exemple officiel de la chèvre), programme de construction. La distance d'un point à une droite n'est plus écrite telle quelle dans le texte 2025 : traitée comme application de la perpendicularité (classique des manuels de 6e). Aucune mention du brevet. Couverture détaillée : `COUVERTURE.md`.

### Cours et fiche
- **Cours 148 réécrit de zéro façon manuel** (titre = intitulé) : objectifs, prérequis ; I. points, droites, demi-droites, segments (définitions, tableau des notations avec $\in$ / $\notin$, points alignés, objet ou longueur) ; II. sécantes, perpendiculaires, parallèles (définitions, deux pièges, méthodes à l'équerre pour la perpendiculaire et la parallèle, trois propriétés, rédaction « on sait que / or / donc ») ; III. distances (distance entre deux points, plus court chemin, milieu à la règle graduée et par pliage, distance d'un point à une droite) ; IV. cercle et disque (définitions en ensembles de points, rayon, diamètre, corde, arc, $d = 2r$, tracer au compas, tableau des positions, une ou deux conditions de distance) ; V. programme de construction (méthode et exemple) ; « À retenir ». 12 figures.
- **Fiche 211 refaite** : 4 parties, tableau des notations, trois propriétés encadrées, distances et milieu, cercle et disque, 4 erreurs classiques, 2 figures.
- L'ancien cours (court, sans perpendiculaires tracées ni propriétés, ni distance point-droite, ni programme de construction) est remplacé. Exemples du cours différents de ceux des exercices (milieu 6,8 cm / exercice 7,4 cm ; deux cercles 5-3-4 / trésor 6-4-5).

### Exercices gardés (10)
| Id | Titre | Capacités |
|---|---|---|
| 3440 | Découverte - Points, droites, demi-droites et segments | reconnaître et noter une demi-droite ($[BE)$ ≠ $[EB)$), points alignés, noms d'une droite, $\in$ / $\notin$, objet ou longueur, une droite n'a pas de longueur |
| 3446 | Découverte - Droites sécantes, perpendiculaires et parallèles | sur quadrillage : parallèles, perpendiculaires, sécantes non perpendiculaires, droites qui ne se coupent pas sur le dessin sans être parallèles (écart 2 → 3 → 4 carreaux), vrai / faux |
| 3455 | Découverte - Le cercle et son vocabulaire | rayon, diamètre, corde, arcs ; $d = 2r$ ; corde < diamètre ; points sur le cercle / dans le disque |
| 3447 | Entraînement - Tracer des perpendiculaires et des parallèles | perpendiculaires à l'équerre (point sur / hors de la droite), parallèle par deux perpendiculaires, trois justifications |
| 3448 | Entraînement - Justifier avec les propriétés des droites | les trois propriétés, quadrilatère à main levée avec angles droits codés, justification de Léa (« ça se voit ») |
| 3452 | Entraînement - Distance entre deux points et milieu | milieu à la règle graduée, $CB$, $CM$, $PA = PB = 4$ mais $PA + PB > AB$, point sur le segment ou non, $RS = 2 \times RI$ |
| 3451 | Entraînement - Distance d'un point à une droite | ranger, distance = $AH$, aucun point à 2,8 cm, deux points à 5 cm (compas), nageur et plage à l'échelle |
| 3458 | Problème - Le trésor de l'île | carte à l'échelle, deux cercles (deux solutions), disque pour choisir, cas 0 et 1 point avec $PX + XR \geqslant PR$ |
| 3456 | Problème - La chèvre dans l'enclos | exemple officiel : disque, demi-disque dans l'enclos, distances aux côtés, distance de $P$ à $(CD)$, corde minimale, corde de 6 m |
| 3457 | Synthèse - Suivre et écrire un programme de construction | partie A : programme (milieu, cercle, perpendiculaire, parallèle), diamètre, propriété, distance point-droite, un seul point commun ; partie B : écrire le programme d'une figure à trois cercles |

Progression : 3 Découverte, 4 Entraînement, 2 Problème, 1 Synthèse. Chaque corrigé : une partie par question avec méthode, étapes détaillées, résultat encadré ; « erreur fréquente » ou « à retenir » dans chaque exercice ; `Solution:` courte, une ligne par question.

### Exercices retirés (11)
3441, 3442, 3443, 3444, 3445, 3449, 3450, 3453, 3454 : copies (7 énoncés recopiés trois fois, seules trois petites questions changeaient) ; 3459, 3460 : points à 5 cm de $A$ et de $B$, c'est-à-dire l'équidistance, qui relève de la notion 144 « Médiatrice et équidistance ». Leur contenu utile est repris dans les exercices gardés. Détail dans `exercices_retires.txt`.

### Figures (34 neuves, 36 emplacements, style livre, `figures/figures.py`)
- Les 11 images en ligne (7 dessins, chacun recopié dans 3 exercices, sans corrigé distinct) ne sont plus appelées et seront supprimées à l'import ; 0 image conservée. Les anciens PNG de la version précédente restent dans la sauvegarde et dans `figures/images/` (non utilisés).
- Cours (12) : objets, positions de deux droites, équerre posée sur $(d)$, parallèle par deux perpendiculaires, trois propriétés, plus court chemin, milieu, distance point-droite, vocabulaire du cercle, disque, deux cercles (arcs de compas), programme. Fiche : 2 figures du cours.
- Exercices : énoncé (données ou figure à main levée, sans la réponse) et corrigé avec la construction en vert, arcs de compas et codages d'angle droit, pour les 10 exercices (3452 : énoncé en données, deux figures de corrigé ; 3458 : trois figures ; 3457 : trois figures).
- Constructions calculées en vraie grandeur (intersections de cercles, pieds de perpendiculaires) puis réduites ; `figures_livre.py` : 0 chevauchement texte / trait, aucune tolérance (seuls avertissements : cotes à fond blanc) ; largeurs ≤ 900 px.

### Contrôles
- `verif_140.py` : **216 contrôles, 0 échec** (`140_verification.log`) : géométrie de chaque figure recalculée en valeurs exactes avec sympy (alignements, appartenances à un segment, produits scalaires nuls pour les perpendiculaires, déterminants nuls pour les parallèles, distances, milieux, intersections de cercles : 2, 1 ou 0 point), coordonnées dessinées = valeurs exactes ; 41 égalités et inégalités numériques des textes recalculées en rationnels exacts (test de mutation inclus) ; réponses recalculées (mesures arrondies $CT_1 \approx 2{,}3$ et $CT_2 \approx 6{,}7$ comprises) ; structure (10 + 11 = 21 Id, progression, question = partie du corrigé = réponse courte, images appelées = déclarées, énoncés sans tracé vert, aucune mention du brevet, ni de la médiatrice dans les exercices).
- `verifier_notion.py --navigateur` : **OK, 0 problème** (`140_validation.log`). `controle_apercu.mjs` : aucun problème (`140_captures.log`, captures dans `captures_refonte/`).
- Captures téléphone regardées en deux passes groupées (cours et fiche entiers ; exercices 3440, 3446, 3458, 3456, 3457, énoncés et corrigés). Corrigé après relecture : légendes de la figure du disque retirées (trop petites sur téléphone, le tableau qui suit les donne).

### Pour l'orchestrateur
- Après `publier_lot.ps1 6e 140`, lancer `retirer_exercices.py` (11 Id).
- Les fichiers de l'ancienne coordination (`captures/`, `VALIDATION_FINALE.json`, `navigateur.json`, `chantier_6e.py`, `finaliser_geometrie.py`, `rapports_geometrie.py`, `verif_geometrie.py`, `apercu_local.mjs`, `controle_apercu_local.mjs`, `verification_*.json`) concernent l'ancienne version : laissés en place, non utilisés.

---

## Historique : 1er novembre 2026
Version précédente (autre session, importée le 01/11) : cours et fiche courts, 21 exercices à 3 questions formés de 7 énoncés recopiés, 7 figures partagées. Rapport complet dans `sauvegardes/avant_refonte_20261109/RAPPORT.md`.

## 17/11 9 h 56 — Reprise des schémas (question par question)

Cours : 12 schémas, un par notion. Corrigés : chaque question qui gagne à être vue a déjà son schéma (alignements, parallèles, cercle, milieu, distance à une droite, trésor, chèvre et abreuvoir, programme de construction). Aucun ajout nécessaire ; rien republié.

## Reprise des schémas — 17/11 22 h 52
calculs refaits (trésor : CT1 ≈ 2,3 cm et CT2 ≈ 6,7 cm recalculés), aucun faux ; 7 erreurs fréquentes rangées sous leur question ; 4 figures corrigées (étiquettes E, P, E, N, N', « 3 cm », « diamètre » qui touchaient un trait) ; 219 espaces insécables nombre-unité ; verif mis à jour

## 01/12 — Transition texte → images (6e 12/26), en ligne à 13 h 34

- Corrigés des 10 exercices réécrits en entier (transition_140.py, ETAPES) : méthode, étape, résultat et erreur fréquente à chacune des 51 questions ; géométrie recalculée (sympy) par le verif d'origine.
- 22 figures nouvelles : 1 dans l'énoncé du 3452 (segment de 7,4 cm, sans le milieu), 21 dans les corrigés (demi-droites [BE) et [EB), droite sans longueur, sécantes non perpendiculaires, droites qui se coupent hors du dessin, distances au centre, deux arcs, équerre qui glisse, parallèle par deux perpendiculaires, trois propriétés, milieu, D sur [AB] et E dehors, cercle qui ne touche pas la droite, échelle de la carte, chèvre et corde de 5 m puis 6 m, deux diamètres, droite qui touche le cercle).
- Toutes les figures recompilées avec la règle de lisibilité ; les nouvelles cotes ont leur texte à côté de la flèche, jamais dessus.
- Cours réécrit (10 897 → 5 409 car. lus, 12 figures) ; fiche raccourcie (2 721 → 1 612 car., 3 images).
- Mesures : 0,67 image/question, 278 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_140.py = verif_140_origine.py (221) + verif_transition_140.py (276) ; nouvel outil outils/chaine/verif_insecables.py (le verif d'origine lit les espaces insécables comme des espaces) ; aucun exercice retiré.
