# Rapport — MPSI / MP2I, notion 464 « Arithmétique dans l'ensemble des entiers relatifs »

**État : prêt** (agent mpsi-464-arithmetique, 2026-11-09). Septième chapitre MPSI au format v1, sur le modèle des
chapitres 114 (validé « excellent »), 459, 460, 461 et 462.

Source : livre OptiTAB MPSI, chapitre 07 (essentiel, 24 exercices, corrigés, défi RSA, `verifications/chapitre_07.py`,
figures TikZ), entièrement réécrit et développé pour le site ; programme officiel MPSI/MP2I (BO spécial n° 1 du 11/02/2021,
lignes 987 à 1044 de `PROGRAMME_OFFICIEL_MPSI.txt`), couvert en entier (a à e), sans hors-programme : approche élémentaire,
sans langage des structures, ℤ/nℤ non abordé (réservé au chapitre 8).
Cours (465) et fiche (403) en ligne : vides (« En préparation ») → écrits de zéro, titre = intitulé officiel.
`meta.json` du 09/11 : cours 465 et fiche 403 rattachés, aucun exercice → 12 blocs `nouveau-1` … `nouveau-12`.
Déjà traité ailleurs et seulement utilisé (sans en reprendre exemples ni exercices) : congruence modulo n comme relation
d’équivalence et ordre de divisibilité sur ℕ* (chapitre 1 ; « tout n ≥ 2 a un diviseur premier » y est démontré par
récurrence forte, ici retrouvé autrement), partie entière (chapitre 2, utilisée pour l’existence de la division euclidienne).
Écarts volontaires avec les exemples des chapitres 1 et 2 : pas de D₁₂ (treillis de D₇₂), pas de « 2 et 3 ⇒ 6 » (4 et 9 ⇒ 36),
pas de triplets pythagoriciens, pas d’écriture en base 2.

## Cours (`cours_465.txt`)
Objectifs, prérequis, phrase d’entrée sur le fil du chapitre + **schéma du fil** (division euclidienne → Euclide → Bézout →
Gauss → décomposition ; congruences → inverse modulo n → Fermat), puis :
- **I. Divisibilité et division euclidienne** : définition, 𝒟(b), aℤ ; règles de calcul démontrées (combinaison, |a| ≤ |b|) ;
  méthode « faire apparaître une constante » (n − 2 | n + 5) ; **entiers associés** (caractérisation démontrée, lien avec
  l’ordre de divisibilité du chapitre 1) ; **division euclidienne** (intuition sur la droite graduée + figure, existence par
  la partie entière, unicité démontrées), piège du reste pour a < 0, `divmod` en Python (exécuté) ; raisonnement sur les
  restes (carrés modulo 3).
- **II. PGCD et algorithme d’Euclide** : PGCD (pavage d’un rectangle), lemme clé démontré, **algorithme d’Euclide**
  (terminaison et caractérisation « diviseurs communs = diviseurs du PGCD » démontrées, figure du pavage 26 × 10, exemple
  1 037 ∧ 799 = 17), PGCD plus grand élément pour la divisibilité, **(ka) ∧ (kb) = k(a ∧ b)** (démontré par l’algorithme),
  extension à ℤ ; **relation de Bézout** (remontée, démonstration par récurrence double), **Euclide étendu** (méthode,
  tableau en figure, non-unicité, programme Python exécuté) ; **PPCM** (définition, multiples communs démontrés).
- **III. Entiers premiers entre eux** : définition, **théorème de Bézout** (démontré, piège au + bv = d), quotients par le
  PGCD ; **lemme de Gauss** (intuition, contre-exemple, démonstration) et ses deux conséquences (ab | n ; ab premier à n,
  démontrées), extension aux entiers deux à deux premiers entre eux ; **forme irréductible** (existence et unicité
  démontrées) ; (a ∧ b)(a ∨ b) = |ab| (démontré) ; **équations ax + by = c** (méthode complète, exemple 15x + 21y = 9,
  figure de la droite et des points entiers) ; **PGCD de plusieurs entiers** (de proche en proche, Bézout, démontrés),
  premiers entre eux dans leur ensemble / deux à deux (exemple 10, 14, 35).
- **IV. Nombres premiers** : définition, plus petit diviseur premier (≤ √n), test de primalité (221, 223), **crible
  d’Ératosthène** (justification du départ à p² et de l’arrêt, figure 1–100, programme exécuté : 25 et 168 premiers),
  **infinité** (Euclide, démontrée ; 30 031 = 59 × 509), **lemme d’Euclide**, **décomposition** (existence et unicité
  démontrées, arbre de 3 960), **valuations p-adiques** (définition, v_p(ab) démontrée, divisibilité/PGCD/PPCM par min et
  max démontrés, treillis des diviseurs de 72, nombre de diviseurs).
- **V. Congruences** : horloge (figure), définition, lien avec le reste (démontré), **compatibilité** somme/produit/puissance
  (démontrée), méthode des grandes puissances (2²⁰²⁶ mod 9), critère par 9, pièges (on ne divise pas) ; **inverse modulo n**
  (existence ⇔ a ∧ n = 1 et unicité démontrées, méthode, exemple 8x ≡ 5 [27], `pow(a, -1, n)`, cas a ∧ n = d > 1) ;
  **petit théorème de Fermat** (intuition modulo 7, démonstration par permutation des restes + figure), réduction de
  l’exposant (2²⁰²⁶ mod 13), **exponentiation rapide** (programme exécuté), réciproque fausse (341) ; « À retenir ».

## Fiche (`fiche_403.txt`)
Divisibilité et division euclidienne (encadré), tableau PGCD/Euclide/PPCM, encadré Bézout + Euclide étendu (figure du
tableau), encadré des trois théorèmes clés (Bézout, Gauss, Euclide) et conséquences, méthode ax + by = c (figure de la
droite), nombres premiers, encadré des valuations (figure du treillis), congruences, inverse, encadré Fermat, 6 pièges,
réflexe.

## Exercices (12, `nouveau-1` … `nouveau-12`)
| Id | Type - Sujet | Rôle dans le programme |
|---|---|---|
| nouveau-1 | Découverte - Division euclidienne, divisibilité et entiers associés | division de ±2 026 par 9 et cas général −a (figure), quotient = reste (unicité), division de n² + 5n + 9 par n + 2 selon n, n + 2 \| n² + 5n + 9, a et 2a + 3 associés |
| nouveau-2 | Découverte - Algorithme d’Euclide étendu, PPCM et PGCD de trois entiers | Euclide 1 560 / 559, tableau étendu à compléter (énoncé vierge, corrigé en vert), PPCM, forme irréductible, (ka) ∧ (kb), PGCD et Bézout de 1 560, 559, 86 (ensemble mais pas deux à deux) |
| nouveau-3 | Découverte - Décomposition en facteurs premiers, valuations et nombre de diviseurs | 2 700 et 3 150, PGCD/PPCM par min/max (figure des exposants), nombre de diviseurs, diviseurs communs, diviseurs carrés, compléter en carré/cube, a \| b² mais b ∤ a² |
| nouveau-4 | Découverte - Congruences : grandes puissances, critères de divisibilité et sommes de trois carrés | 7²⁰²⁶ se termine par 49, 7 \| 3²ⁿ⁺¹ + 2ⁿ⁺², critère 7/11/13 par 1 001 (314 159 265), carrés modulo 8 et entiers 8k + 7 |
| nouveau-5 | Entraînement - Équation diophantienne et points à coordonnées entières d’une droite | 323x − 391y = 612 : PGCD 17, Bézout, Gauss, solutions (14 + 23k, 10 + 19k), points entiers dans [0 ; 100]² (énoncé/corrigé) |
| nouveau-6 | Entraînement - Premiers entre eux : PGCD dépendant d’un paramètre, lemme de Gauss et racines rationnelles | (2n + 3) ∧ (n + 4) ∈ {1, 5} (figure), (a + b) ∧ ab = 1, théorème des racines rationnelles, 3x³ + x² + x − 2, irrationalité de √12 et ∛2 |
| nouveau-7 | Entraînement - Inverse modulo n : congruences linéaires et partage d’un trésor | inversibles modulo 12, 11x ≡ 7 [30], 12x ≡ 18 / 20 [30] (cas d > 1, horloge à 30 positions), système de congruences (trésor de 202 pièces) |
| nouveau-8 | Entraînement - Petit théorème de Fermat : restes, divisibilité universelle et inverses | 3²⁰²⁶ mod 17 (cycle des puissances), 2 730 \| n¹³ − n, 7 \| 2 222⁵⁵⁵⁵ + 5 555²²²², inverse a^{p−2} et exponentiation rapide à la main |
| nouveau-9 | Approfondissement - Formule de Legendre : valuations de n! et du coefficient binomial central | multiples de m, Legendre par double comptage (figure énoncé/corrigé), 505 zéros de 2 026!, ⌊2x⌋ − 2⌊x⌋, v_p(c_n), c_n \| PPCM(1, …, 2n) |
| nouveau-10 | Approfondissement - Nombres premiers : forme 4k + 3, nombres de Fermat et grands écarts | infinité des premiers 4k + 3, nombres de Fermat deux à deux premiers entre eux (Pólya), n! + 2 … n! + n (figure 719–727) |
| nouveau-11 | Type concours - Théorème de Sylvester : les montants réalisables avec deux pièces | pièces de 5 et 8 (grille à colorier / coloriée), écriture réduite (Bézout + Gauss), g = ab − a − b, (a − 1)(b − 1)/2 non réalisables, programme exécuté |
| nouveau-12 | Type concours - Le chiffrement RSA : pourquoi il fonctionne, pourquoi il est sûr | clé privée = inverse, a^φ ≡ 1 [pq] (Fermat + recollement), m^{ed} ≡ m pour tout m, exemple p = 47, q = 59, e = 17, d = 157, c = 741 (programme exécuté), connaître φ ⇔ factoriser |

Progression 4 + 4 + 2 + 2 ; difficultés easy × 4, medium × 4, hard × 4. Aucun exercice ne répète une méthode ou un contexte
(ex. : Euclide étendu en tableau seulement en ex. 2 ; inverse par Euclide/essai en ex. 7, par Fermat en ex. 8, comme clé RSA
en ex. 12 ; infinité des premiers par construction en ex. 10, valuations de factorielles en ex. 9), et aucun exemple du cours
n’est repris (exemples du cours : n − 2 | n + 5, −17 par 5, 26 ∧ 10, 1 037 ∧ 799, 6 ∨ 10, 15x + 21y = 9, 10/14/35, 221/223,
30 031, 3 960, 72, 3 960/1 050, 2²⁰²⁶ mod 9 et mod 13, 8x ≡ 5 [27], 341, 3k mod 7). Chaque corrigé : `methode` (pourquoi
cette méthode), étapes détaillées, `resultat`, et `attention` ou `retenir` ; `Solution:` courte.

## Figures (28 emplacements, 25 fichiers, toutes nouvelles, style livre)
- Cours (10) : fil du chapitre, division de −17 par 5 sur la droite graduée, pavage 26 × 10 (Euclide), tableau d’Euclide
  étendu (1 037, 799), droite 5x + 7y = 3 et points entiers verts, crible 1–100 (couleur = plus petit facteur premier),
  arbre de 3 960, treillis des diviseurs de 72 (PGCD/PPCM de 12 et 18), horloge modulo 12, permutation k ↦ 3k mod 7
  (Fermat). Fiche (3, réutilisées).
- Exercices (15 emplacements) : énoncés sans la réponse (tableau vierge, droite sans points, points de Legendre sans
  totaux, grille 0–39 à colorier, protocole RSA) et corrigés complétés en vert (division de ±2 026, tableau rempli,
  exposants min/max, points entiers, barres de dₙ, solutions modulo 30, cycle des puissances de 3 modulo 17, totaux de
  Legendre, intervalle 719–727, grille coloriée).
- `figures_livre.py` : 25/25, aucun texte sur un trait (seul avertissement : les deux cotes du pavage, normales) ; toutes
  ≤ 656 px de large (affichage en taille réelle dans le cadre de 328 px) ; chaque PNG regardé (planches, 3 passes :
  chevauchement des feuilles de l’arbre, légende du crible, nombres serrés de 719–727, largeurs réduites).

## Contrôles
- `verif_464.py` : **224 contrôles, 0 échec** (≈ 15 s). Théorèmes du cours vérifiés **exhaustivement** sur des plages
  (règles de divisibilité, associés, division euclidienne, lemme clé, Euclide, (ka)∧(kb), Bézout, Gauss et conséquences,
  forme irréductible, PGCD·PPCM, valuations, divisibilité par les valuations, nombre de diviseurs, compatibilité des
  congruences, inverses, cas d > 1, Fermat pour p < 200) ; chaque PGCD, division, coefficient de Bézout (chaque ligne des
  tableaux), décomposition, congruence et équation diophantienne recalculé, les équations par **recherche exhaustive** des
  solutions ; racines rationnelles contrôlées sur 300 polynômes aléatoires ; Sylvester vérifié pour tous les a, b ≤ 12 ;
  RSA vérifié pour tous les messages ; valeurs des figures relues dans `figures/figures.py`. Les **6 programmes** (4 du
  cours, 1 de l’ex. 11, 1 de l’ex. 12) sont extraits des fichiers, exécutés, et leur sortie comparée au bloc `console`
  (lignes ≤ 35 caractères contrôlées).
- `verifier_notion.py --navigateur` : **OK, 0 problème** (cours 465, fiche 403, 12 exercices, 28 emplacements de figures).
- `controle_apercu.mjs` (version finale, avec captures) : **76 vues (38 téléphone 390 px + 38 ordinateur), 0 débordement,
  0 erreur de formule, 0 $ brut, 0 image manquante, 0 élément trop large** ; 57 captures dans `captures/`, journal dans
  `captures_log.txt`. Comme pour les chapitres 459 et 460, le processus est resté bloqué à la fermeture de Chrome après la
  dernière vue : arrêté par moi, mon verrou `chrome_0.lock` libéré (une première exécution bloquée de la même façon a été
  arrêtée et relancée). `chrome_2.lock` n’existait déjà plus à 19 h 09, avant tout lancement de Chrome de ma part.
- Mesure à 390 px (script temporaire, panneau par panneau, toutes les formules, tableaux et images) : **0 formule qui
  défile, 0 formule réduite, 0 tableau qui défile, 0 image réduite, 0 page trop large**, après 4 passes (≈ 35 formules
  découpées en `aligned` ou en phrases, 2 tableaux transposés, 9 figures resserrées).
- Captures téléphone regardées en 2 passes : cours en entier (28 vues), fiche (4), énoncés et corrigés des 12 exercices.

## Relecture finale (comme un étudiant qui découvre)
Cours, fiche et 12 exercices relus en entier (texte source puis captures). Corrections faites : fractions des démonstrations
en grand format (`\dfrac`) ; notation L_i définie avant usage (méthode d’Euclide étendu et fiche) ; méthode « grande
puissance » précisée (division euclidienne de l’exposant par m) ; intuition de Fermat réécrite étape par étape ; cas
a ∧ n = d > 1 en formule centrée ; ex. 3 (complément en carré : « les autres valuations doivent être paires », et non « rien
n’est imposé ») ; ex. 6 (tableau des P(r) au lieu d’une ligne de fractions) ; ex. 9 (notation cₙ = C(2n, n) pour supprimer les
exposants illisibles, parties entières écrites n/pʲ) ; ex. 5 et 11 (ponctuation isolée en fin de ligne, fractions) ;
formules centrées des listes numérotées indentées. Aucune notation utilisée sans définition (𝒟, Div, δ, μ, L_i, r_i, u_i,
v_i, e_p, L_n, c_n, g, φ, F_n sont introduits avant usage) ; aucun « on voit facilement » ; chaque démonstration annonce son
idée ; chaque corrigé dit pourquoi la méthode est choisie.

## Points d’attention pour l’import
- 12 exercices nouveaux (`nouveau-1` … `nouveau-12`) à relier ; cours 465 et fiche 403 rattachés dans `meta.json`.
- Toutes les figures sont nouvelles (aucune image en ligne).
- Renvois seulement signalés : congruence comme relation d’équivalence et diviseur premier par récurrence forte
  (chapitre 1), partie entière (chapitre 2) ; ℤ/nℤ, groupes et anneaux non abordés (chapitre 8) ; estimations de
  Tchebychev mentionnées en une phrase dans un « À retenir » (ex. 9), sans contenu hors programme.
- Dans l’aperçu, le badge des exercices « Type concours » affiche « Approfondissement » (badge calculé d’après la
  difficulté, comme pour les chapitres précédents) : sans effet sur le contenu.

## Remarques pour les chapitres suivants
- `figures/figures.py` : `_table()` (tableau d’Euclide étendu en TikZ, modes cours / énoncé vierge / corrigé vert),
  `_horloge()` (cercle à n positions, marques et couleurs), `_repere_dioph()` (droite et points entiers), crible coloré par
  plus petit facteur, arbre de décomposition, treillis 2^i 3^j, grille de Sylvester.
- Une formule centrée indentée dans une liste numérotée est plus étroite : la découper davantage (mesure 390 px).
- Ponctuation après une formule en ligne longue : elle peut passer seule à la ligne ; préférer une phrase (« … dont la
  différence est 36 »).
- Le script de mesure à 390 px prend son propre verrou (`chrome_6.lock`) et force la fermeture de Chrome ; aucun verrou
  d’un autre agent n’a été touché.
