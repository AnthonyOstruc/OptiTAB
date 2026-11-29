# Notion 290 (4e) : Algorithmique et programmation

**État : prêt** (agent-290, 2026-11-04).

Programme de 4e (cycle 4, programmation par blocs) : variables, entrées et sorties ; programmes de calcul ; instructions conditionnelles (conditions composées, valeur frontière) ; boucles bornées (« répéter n fois ») et conditionnelles (« répéter jusqu'à »), boucles imbriquées ; déplacements et stylo du lutin (repère de la scène, orientation « s'orienter » / « tourner ») ; blocs personnalisés simples ; événements (drapeau, touches) et messages entre lutins. Le hasard n'apparaît que dans le jeu du nombre mystère : la simulation d'expériences aléatoires est traitée dans la notion 281 (Probabilités) et les expériences à deux épreuves relèvent de la 3e.

## Texte
- **Titres** : cours « Algorithmique et programmation », fiche « Résumé : Algorithmique et programmation » (inchangés, conformes à la notion).
- **Cours 289 réécrit façon manuel** (la conversion avait des puces « • » collées, un renvoi « onglet Fiches », une partie « Pour aller plus loin » en vrac) : objectifs, prérequis ; I. algorithme, programme, script (familles de blocs, formes) ; II. variables et programmes de calcul (entrée/sortie, tableau d'exécution, méthode « exécuter à la main », méthode « traduire par une expression », affectation) ; III. conditions (si … alors … sinon, et / ou / non, valeur frontière, « supérieur ou égal » avec « non ») ; IV. boucles (bornée et conditionnelle, chacune avec son tableau d'exécution, boucle infinie) ; V. lutin et stylo (scène, orientation imposée / rotation ajoutée, carré tracé, polygones réguliers, angle extérieur) ; VI. bloc personnalisé « triangle (côté) » ; VII. événements (touches) et messages ; À retenir.
- **Fiche 224 réécrite** : scripts et variables, programme de calcul, conditions, tableau des trois boucles, lutin et stylo, blocs / événements / messages, 5 erreurs classiques, réflexe.
- **Exercices : les 21 réécrits** (méthode, étapes détaillées avec **tableau d'exécution** ou liste pas à pas dès qu'on suit un script, résultat encadré, erreur fréquente ou à retenir, solution courte). Titres « Type - Sujet » (le « Programmation - 1. » répété est supprimé). Progression : 7 Découverte, 7 Entraînement, 5 Problème, 2 Type brevet. Balises `Image:` retirées (figures par correspondance.json).
  - **Remplacés (même Id)** :
    - 3719 « Vrai ou faux » (doublon de 3713 : triangle, hexagone, « mettre / ajouter ») → « Découverte - Orientation et déplacements du lutin » : « s'orienter à » / « tourner ↻ », positions pas à pas, tracé, différence orientation imposée / rotation ;
    - 3724 « Simuler un dé » (doublon de l'exercice Scratch de la notion 281 Probabilités) → « Entraînement - Piloter le lutin au clavier » : **événements** (5 scripts déclenchés par des touches), positions, tracé, plus court chemin et distance à vol d'oiseau, 6e script à écrire, touche « relever le stylo » ;
    - 3732 « Un tableau de valeurs » (faible ; bloc « regroupe » hors outillage) → **Type brevet** « Des carrés emboîtés » : bloc personnalisé + variable, choix entre trois dessins, longueur tracée, côté du $n$-ième carré $30n - 10$, la figure tient-elle sur la scène, nouveau point de départ ;
    - 3733 « La somme de deux dés » (deux épreuves = 3e) → **Type brevet** « Un programme de calcul à deux lutins » : messages « envoyer à tous et attendre », tableau d'exécution sur deux lutins, conjecture, démonstration $(x + 4)x - x^2 = 4x$, équation, rôle de « et attendre ».
  - **Corrigés ou complétés** : 3713 (question hexagone, doublon de 3720, remplacée par « tourner ↺ » : de quel côté est tracé le carré) ; 3716 (réponse fausse « non ⟨réponse 18⟩ » corrigée en « non (réponse < 18) », question 5 redondante retirée) ; 3717 (ordre des points A, C, B clarifié) ; 3726 (chronologie des répliques détaillée) ; 3727 (règle du milieu « arrondi à l'unité inférieure » précisée : sans elle, la suite 50, 75, 88, 81 était ambiguë) ; 3729 et 3732 (bloc « regroupe » inexistant dans le module → deux blocs « dire ») ; 3730 (script en deux blocs pour le tableau d'exécution, programme inverse écrit en blocs) ; tous les autres enrichis (méthode, tableaux, erreurs fréquentes).
  - Aucune erreur de calcul trouvée dans les résultats en ligne.

## Figures
- Module `figures/scratch.py` **copié de la notion 3e 248 sans modification** (même empreinte md5), ainsi que `controle_scratch.py`. Ajouts dans `figures.py` seulement : scène avec contenu (`figure_scene`), dessins candidats (`figure_dessins`).
- **62 positions** (cours 12, fiche 2, exercices 48) pour **60 figures neuves** ; les **39 images en ligne** (matplotlib, blocs dessinés à la main, tableaux en image) sont toutes remplacées ; 0 conservée ; les tableaux en image (3715, 3718, 3732, 3733) sont devenus des tableaux du texte.
  - 40 figures de blocs Scratch (énoncés ; corrigés avec cases ou blocs ajoutés en vert) ; 19 tracés exécutés (repère de la scène, tracé en vert, départ, flèche orange d'orientation finale, ancien tracé en pointillés quand on compare) ; 1 planche « dessins A, B, C ».
  - Tous les tracés des corrigés sont **produits par l'exécution des scripts** (`executer`).
- `figures_livre.py` : 0 texte sur un trait sur les repères ; figures de blocs en `TOLERE` (texte blanc sur fond coloré) **et** contrôlées par `controle_scratch.py` : **40 figures, 0 erreur**. Toutes les figures ≤ 900 px sauf le script du nombre mystère (3727 : 1 063 px, < 1 100), à cause du bloc « nombre aléatoire entre 1 et 100 » imbriqué (même cas que 2455/2461 en 3e et 281).

## Contrôles
- `verif_290.py` : **206 contrôles OK**. Les **56 scripts** (cours, exercices, variantes des corrigés) sont traduits en Python et exécutés ; traductions dans `programmes_290.txt`. Expressions vérifiées avec sympy par exécution symbolique ($5n - 10$, $3x - 5$, $2x + 6$, $1{,}8C + 32$, $4x$) ; équations résolues par sympy ; boucle infinie détectée (3718) ; nombre mystère joué par dichotomie pour les 100 (et 1 000) valeurs : au plus 7 (et 10) essais ; rendu de monnaie vérifié de 0 à 59 € ; ordre chronologique des répliques (3726) ; trajets au clavier (3724).
- `verifier_notion.py --navigateur` : **OK, 0 problème**.
- `controle_apercu.mjs` avec captures : **130 vues sur 130 sans défaut** (0 débordement, 0 erreur de formule, 0 image manquante, 0 élément trop large), téléphone et ordinateur. Chrome reste bloqué à la fermeture (cas connu) : seuls mes processus node (30928, puis 41448) ont été arrêtés après la dernière vue, et mes verrous `chrome_*.lock` libérés.
- Vues regardées sur téléphone (deux passes groupées) : cours (I à VII), fiche, énoncés 3713 et 3714, corrigés 3713, 3717, 3724, 3727, 3728, 3732, 3733. Corrections faites après la première passe : 8 formules longues (Pythagore en 3717, 3724, 3728, 3731 ; sommes en 3728, 3732) coupées ou réduites → chaînes alignées une égalité par ligne ; point isolé en 3733 (question 2 → tableau d'exécution ; question 3 → liste) ; tableau de 3727 allégé (comparaisons en liste) ; question du script 3729 raccourcie (917 → 775 px).

## Remarques pour l'orchestrateur
- 1 image en ligne non appelée (ancien tableau de 3718) sera supprimée à l'import : voulu.

## Reprise des schémas — 17/11 13 h 48
Vérifié question par question : scripts et tracés déjà présents partout ; aucun ajout nécessaire

## Passe finale — 18/11 09 h 27
21 exercices, 206 contrôles justes, 56 scripts retraduits en Python : tout est juste. Méthode et étape ajoutées à 3 questions (3721 Q4, 3725 Q3, 3726 Q6). 62 schémas relus (tracés de lutin vérifiés point par point) : aucun défaut. FIN DE LA 4e.
