# Rapport — MPSI / MP2I, notion 465 « Structures algébriques usuelles »

**État : prêt** (agent mpsi-465-structures-algebriques, 2026-11-09). Huitième chapitre MPSI au format v1, sur le modèle des
chapitres 114 (validé « excellent ») et 459 à 462.

Source : livre OptiTAB MPSI, chapitre 08 (essentiel, 24 exercices, corrigés, défi « groupe du carré »,
`verifications/chapitre_08.py`), entièrement réécrit et très développé pour le site ; programme officiel MPSI/MP2I
(BO spécial n° 1 du 11/02/2021, lignes 1045 à 1084 de `PROGRAMME_OFFICIEL_MPSI.txt`), couvert en entier, sans
hors-programme : aucune loi artificielle (la loi x + y − xy du livre a été écartée, conformément au commentaire officiel
« on évite l’étude de lois artificielles ») ; tout anneau est unitaire ; corps commutatifs ; ℤ/nℤ non abordé ; S_X seulement
défini comme exemple de groupe (non-commutativité, symétries du triangle), sans cycles ni signature (chapitre 14).
Cours (466) et fiche (404) en ligne : vides (« En préparation ») → écrits de zéro, titre = intitulé officiel.
`meta.json` du 09/11 : cours 466 et fiche 404 rattachés, aucun exercice → 12 blocs `nouveau-1` … `nouveau-12`.

Articulation avec les autres chapitres (rien n’est refait) : chapitre 1 (bijections, (g∘f)⁻¹) cité ; chapitre 2 (binôme,
aⁿ − bⁿ) étendu à un anneau quand ab = ba, avec la démonstration qui repère l’unique usage de la commutation ; chapitre 3
(𝕌, 𝕌ₙ, e^{it}, exponentielle) revu comme exemples de groupes et de morphismes, sans refaire les calculs (la forme
trigonométrique devient l’isomorphisme ℝ₊* × 𝕌 ≅ ℂ*, les racines n-ièmes et e^z = a deviennent « solution particulière fois
noyau ») ; chapitre 5 (borne inférieure, densité, 1/3 ∉ 𝔻) utilisé ; chapitre 7 (PGCD) utilisé dans un seul exercice ;
aucun exemple ni exercice des chapitres 1 à 7 repris.

## Cours (`cours_466.txt`)
Objectifs, prérequis, introduction « des calculs qui se ressemblent → une structure, des théorèmes une fois pour toutes »
(figure de la hiérarchie loi interne → groupe → anneau → corps), puis :
- **I. Lois de composition interne** : définition, exemples (+, ×, ∘, ∪, ∩) et non-exemples (soustraction sur ℕ, produit
  scalaire, division) ; associativité, commutativité ; neutre (unicité démontrée, neutre « à droite » de la soustraction) ;
  inversibles (unicité démontrée, exemples ℤ, ℝ, 𝓕(E,E) → bijections, 𝒫(E)) ; inverse d’un produit (démontré, remarque
  « chaussettes et chaussures ») ; distributivité (deux côtés : (f + g)∘h et h∘(f + g)) ; parties stables, loi induite, ce
  qui se transmet ou non.
- **II. Groupes** : définition, notations multiplicative/additive, groupes usuels du programme (ℤ, ℚ, ℝ, ℂ ; ℚ*, ℚ₊*, ℝ*, ℝ₊*,
  ℂ*, 𝕌, 𝕌ₙ ; 𝓕(X, ℝ)), tableau exemples / contre-exemples ; méthode ; simplification et équations (démontré), table de
  Cayley = carré latin (figure colorée de 𝕌₄) ; puissances xⁿ (n ∈ ℤ), nx, règles, piège (xy)ⁿ ; S_X (théorème démontré,
  non-commutativité dès 3 éléments démontrée, symétries du triangle équilatéral : r∘s ≠ s∘r, figure) ; groupe produit
  (démontré, ℝ², ℝ₊* × 𝕌).
- **III. Sous-groupes** : définition, neutre et inverses (démontré), **caractérisation** (3 énoncés équivalents, démontrée),
  méthode, exemples (nℤ, chaînes ℤ ⊂ ℚ ⊂ ℝ ⊂ ℂ, 𝕌, 𝕌ₙ, 𝕌_d ⊂ 𝕌ₙ si d | n, figure 𝕌₂ ⊂ 𝕌₄ ⊂ 𝕌₈), contre-exemples (ℕ, impairs,
  ℝ₊) ; intersection (démontrée), réunion 2ℤ ∪ 3ℤ (figure).
- **IV. Morphismes de groupes** : motivation par les tables de logarithmes ; définition, f(e) = e′, f(x⁻¹), f(xⁿ) (démontrés) ;
  morphismes à connaître (exp, ln, module, e^{it}, e^z, z ↦ zⁿ, n ↦ aⁿ), composée ; image et image réciproque d’un
  sous-groupe (démontré), Ker, Im (figure) ; sous-groupes reconnus sans calcul (𝕌, 𝕌ₙ, 2πℤ) ; **injectivité ⟺ noyau trivial**
  (démontré) ; antécédents = x₀·Ker f (démontré) et résultats déjà vus expliqués (e^{it}, racines n-ièmes, équations
  différentielles linéaires ; figure de t ↦ e^{it}) ; isomorphismes (réciproque démontrée), règle à calcul (figure),
  ℝ₊* × 𝕌 ≅ ℂ* (forme trigonométrique), méthode « non isomorphes » et exemple (ℝ*, ×) ≇ (ℝ, +).
- **V. Anneaux et corps** : définition (tout anneau unitaire, anneau nul), exemples (ℤ, ℚ, ℝ, ℂ, 𝓕(X, ℝ)), non-exemples (ℕ, 2ℤ),
  𝓜₂(ℝ) non commutatif (produit donné, admis, AB = B, BA = 0) ; règles de calcul (démontrées) ; **binôme et aⁿ − bⁿ quand
  ab = ba** (démontrés) et contre-exemple matriciel ; groupe des inversibles (démontré ; ℤ^×, 𝓕(X, ℝ)^×) ; anneau intègre
  (motivé par max(x,0)·max(−x,0) = 0, figure), simplification, corps, « tout corps est intègre » (démontré) ; sous-anneaux
  (démontré, méthode ; 𝔻, ℤ[i] avec ℤ[i]^× = 𝕌₄, ℚ[√2] corps ; figure des sous-anneaux de ℂ) ; morphismes d’anneaux
  (conséquences démontrées, conjugaison, évaluation, inclusion ; pièges z ↦ 2z, application nulle, module) ; **tableau bilan**
  anneau / intègre / corps ; « À retenir ».

## Fiche (`fiche_404.txt`)
Lois internes, inverse d’un produit (encadré), groupes (exemples, non-exemples, simplification, puissances, S_X, produit),
caractérisation des sous-groupes (encadré), morphismes (encadré injectivité / antécédents), isomorphismes, anneaux (encadré
binôme et factorisation si ab = ba), inversibles, intègre, corps, sous-anneaux, morphismes d’anneaux, tableau bilan,
6 pièges, réflexe ; 4 figures réutilisées (hiérarchie, table de 𝕌₄, morphisme, sous-anneaux).

## Exercices (12, `nouveau-1` … `nouveau-12`) — classiques de colle / TD / écrit
| Id | Type - Sujet | Rôle dans le programme |
|---|---|---|
| nouveau-1 | Découverte - Lois usuelles : associativité, neutre, inversibles et distributivité | a) en entier sur des lois naturelles : puissance sur ℕ* (ni associative ni commutative, neutre à droite seulement), moyenne (commutative non associative, figure des milieux), max sur ℝ et sur ℝ₊ (neutre selon l’ensemble, seul 0 inversible), distributivité de + sur max, pas l’inverse, × sur max selon le signe |
| nouveau-2 | Découverte - Sous-groupes : reconnaître, ou trouver ce qui manque | caractérisation et défauts précis : {2ᵖ3^q}, ]0 ; 1], {\|z\| ≥ 1}, demi-plan Re z > 0 (stable par inverse mais pas par produit), fonctions bornées, croissantes, qui s’annulent, f(1) = 2f(0) (noyau) ; 2 figures |
| nouveau-3 | Découverte - Morphismes de groupes : noyau, image et injectivité | signe, z ↦ z/z̄ (double l’argument, noyau ℝ*, image 𝕌, image réciproque de 𝕌₄ = 4 droites), (x, y) ↦ x − 2y sur le groupe produit ℝ² (antécédents = droites parallèles au noyau), automorphisme de ℝ² par le noyau ; 2 figures |
| nouveau-4 | Découverte - Calcul dans un anneau : commutation, binôme et matrice nilpotente | (a + b)² = a² + 2ab + b² ⟺ ab = ba, inverse de 1 − x pour x nilpotent, matrice N (N² = 0), Mⁿ = I + nN par le binôme, M⁻¹ = I − N, Mⁿ pour n ∈ ℤ |
| nouveau-5 | Entraînement - Composition relativiste des vitesses : un groupe caché sous une loi physique | loi interne u ⊕ v = (u + v)/(1 + uv), transport de structure par φ(u) = (1 + u)/(1 − u) (associativité sans calcul), isomorphisme avec (ℝ₊*, ×), puissances itérées et limite 1, th isomorphisme (ℝ, +) → (I, ⊕) ; figure de th |
| nouveau-6 | Entraînement - Le groupe affine de la droite : un groupe non commutatif | sous-groupe de S_ℝ, non-commutativité (figure « doubler / ajouter 1 »), (u∘v)⁻¹ = v⁻¹∘u⁻¹, morphisme f_{a,b} ↦ a (noyau = translations), isomorphismes T ≅ (ℝ, +) et H ≅ (ℝ*, ×), puissances fⁿ (n ∈ ℤ) par le point fixe (figure de l’homothétie) |
| nouveau-7 | Entraînement - Groupes produits : symétries d’un rectangle et racines de l’unité | table du groupe de Klein des symétries du rectangle, isomorphisme avec 𝕌₂ × 𝕌₂ (tables colorées identiques), non-isomorphisme avec 𝕌₄ (x² = e), 𝕌₂ × 𝕌₃ ≅ 𝕌₆ par le noyau et les cardinaux ; 3 figures |
| nouveau-8 | Entraînement - L’anneau des suites réelles : inversibles, diviseurs de zéro, idempotents | ℝ^ℕ : inversibles, diviseurs de zéro (figure), non-intégrité, x² = x et x² = 1 (intègre ou non), sous-anneau des suites convergentes et son groupe des inversibles (strictement plus petit que A^× ∩ C) |
| nouveau-9 | Approfondissement - Sous-groupes finis de ℂ* : les groupes de racines de l’unité | tout sous-groupe fini de ℂ* est un 𝕌ₙ (produit des éléments, commutativité), sous-groupes de 𝕌ₙ, treillis de 𝕌₁₂ (figure), 𝕌_m ∩ 𝕌_n = 𝕌_{m∧n}, réunion de deux sous-groupes, 𝕌₄ ∪ 𝕌₆ (figure) |
| nouveau-10 | Approfondissement - Rigidité des morphismes d’anneaux : de ℤ, ℚ, ℝ et ℂ | unique morphisme ℤ → A, morphisme défini sur un corps injectif, morphismes ℚ → ℝ, seul automorphisme de ℝ (positivité par les carrés, densité de ℚ, figure), morphismes de ℂ fixant ℝ (identité, conjugaison), aucun ℂ → ℝ |
| nouveau-11 | Type concours - Sous-groupes de (ℝ, +) : monogènes ou denses | dichotomie αℤ / dense (borne inférieure, partie entière ; 2 figures), sous-groupes de ℤ, ℤ + √2ℤ dense, {e^{in}} sous-groupe dense de 𝕌 (image d’un sous-groupe, inégalité de la corde ; figure) |
| nouveau-12 | Type concours - L’anneau ℤ[√2] : inversibles et équation de Pell-Fermat | sous-anneau, automorphisme de conjugaison, norme multiplicative, inversibles ⟺ N = ±1, ℤ[√2]^× = {±(1 + √2)ⁿ} ≅ {−1, 1} × ℤ (groupe produit), E = Ker N, solutions de x² − 2y² = 1 ; figures des hyperboles (énoncé / corrigé) |

Progression 4 + 4 + 2 + 2 ; difficultés easy × 4, medium × 4, hard × 4. Aucun exercice ne répète une méthode ou un contexte,
et aucun exemple du cours n’est repris (exemples du cours : soustraction, ∘ et x + 1 / x², 𝒫(E), h∘(f + g), 𝕌₄, triangle
équilatéral, ℝ², ℝ₊* × 𝕌, nℤ, 𝕌₂ ⊂ 𝕌₄ ⊂ 𝕌₈, 2ℤ ∪ 3ℤ, exp, ln, module, e^{it}, zⁿ, n ↦ aⁿ, x + 1, (ℝ*, ×) ≇ (ℝ, +), matrices
A = E₁₁ et B = E₁₂, max(x,0)·max(−x,0), 𝔻, ℤ[i], ℚ[√2], conjugaison, évaluation). Le livre utilisait la loi artificielle
x + y − xy, (ℤ, ×), 2ℤ ∪ 3ℤ en exercice, S₃, les groupes d’ordre ≤ 4, ℤ[i], ℚ(√2) : ces sujets sont soit écartés, soit
traités autrement. Chaque corrigé : `methode` (pourquoi cette méthode), étapes détaillées, `resultat`, et `attention`,
`retenir` ou `remarque` ; `Solution:` courte.

## Figures (34 emplacements, 30 fichiers, toutes nouvelles, style livre)
- Cours (10) : hiérarchie des structures, table de Cayley colorée de 𝕌₄, symétries du triangle (axes de s, r∘s, s∘r et
  rotation r), 𝕌₂ ⊂ 𝕌₄ ⊂ 𝕌₈ sur le cercle, 2ℤ ∪ 3ℤ sur la droite, schéma noyau / image d’un morphisme, t ↦ e^{it} (points de
  même couleur = même image, noyau 2πℤ), règle à calcul (ln 2 + ln 3 = ln 6), max(x,0) et max(−x,0), diagramme des
  sous-anneaux de ℂ (corps en vert). Fiche (4, réutilisées).
- Exercices (20 emplacements) : énoncés sans réponse (rectangle et ses axes, hyperboles x² − 2y² = ±1) et corrigés
  complétés en vert (milieux de la moyenne, |z| ≥ 1 et demi-plan, x / 1 − x / 1, 4 droites de δ⁻¹(𝕌₄), droites parallèles au
  noyau, th et ⊕, composées affines, homothétie, deux tables colorées, hexagone 𝕌₃ ∪ −𝕌₃, suites u et v, treillis de 𝕌₁₂,
  carré et hexagone, flèches croisées, réseau αℤ, pas h, points e^{in}, puissances de 1 + √2 sur les hyperboles).
- Toutes les coordonnées sont calculées en Python dans `figures/figures.py` ; `verif_465.py` importe ce fichier et
  recontrôle les valeurs dessinées.
- `figures_livre.py` : 30/30, aucun texte sur un trait ; **toutes ≤ 652 px** (affichage en taille réelle dans le cadre de
  328 px du téléphone) ; chaque PNG regardé (planches, 3 passes de corrections : étiquette O supprimée sur les quatre droites,
  graduations déplacées hors des droites, Im f agrandie, t₀ = 2,3, triangle agrandi, deux cercles pour e^{in}, légendes
  ramenées à ~34 caractères par ligne, en-têtes de la table de 𝕌₂ × 𝕌₂ en petit corps).

## Contrôles
- `verif_465.py` : **298 contrôles, 0 échec** (≈ 15 s). Vérifications EXHAUSTIVES sur les petits ensembles : toutes les
  parties de 𝒫({1,2,3}) (∪, ∩, neutres, inversibles, distributivités), les 27 applications de {0,1,2} dans lui-même
  (inversibles = bijections), S₃ et S₄ (groupes, (xy)⁻¹, puissances pour m, n ∈ [−4, 4], carré latin, non-commutativité,
  (xy)² = x²y² ⟺ xy = yx), **caractérisation des sous-groupes sur toutes les parties de 𝕌₆, 𝕌₈ et S₃** (définition ⟺
  condition 2 ⟺ condition 3), les 4 096 parties de 𝕌₁₂ (sous-groupes = 𝕌_d, d | 12), puis 𝕌₈ et 𝕌₁₀, images et images
  réciproques de tous les sous-groupes par les 12 endomorphismes z ↦ z^k de 𝕌₁₂, injectivité ⟺ noyau trivial, antécédents
  = x₀·Ker f, les 24 bijections 𝕌₂ × 𝕌₂ → 𝕌₄ (aucun morphisme), 𝕌_m ∩ 𝕌_n et 𝕌_m ∪ 𝕌_n (m, n ≤ 30 et ≤ 18), H ∪ K
  dans S₃ et 𝕌₁₂, anneau des suites sur 3 et 4 indices (inversibles, diviseurs de zéro, idempotents), unités de ℤ[i]
  et de ℤ[√2] dans des boîtes, solutions de Pell (b ≤ 50 000) = puissances de 1 + √2. Calcul exact sympy : identités en
  variables non commutatives ((a + b)², 1 − xᵖ), matrices (AB = B, BA = 0, Mⁿ = I + nN pour −15 ≤ n ≤ 15, M⁻¹), binôme
  et aⁿ − bⁿ pour des matrices qui commutent (et échec sinon), loi ⊕ (factorisations, φ morphisme, associativité, u₍ₙ₎
  pour n ≤ 8, limites), th(a + b), groupe affine (composée, inverse, fⁿ exact pour −6 ≤ n ≤ 8), ℚ[√2], ℤ[√2] (norme
  multiplicative exhaustive pour |a|, |b|, |c|, |d| ≤ 5), angle moitié ; densité de ℤ + √2ℤ (150 intervalles de longueur
  0,01) et de {e^{in}} (60 points, n ≤ 20 000) ; valeurs des figures relues dans `figures/figures.py` ; forme du texte
  (12 exercices, Id, difficultés, types, titres uniques, méthode et résultat dans chaque question, aucune formule
  paresseuse, aucun < ou > nu dans une formule, titres officiels).
- `verifier_notion.py` : **OK, 0 problème** (cours 466, fiche 404, 12 exercices, 34 emplacements de figures).
- Navigateur : `verifier_notion.py --navigateur` lancé une première fois : les **76 vues (38 téléphone + 38 ordinateur)
  étaient toutes à 0** (0 débordement, 0 erreur de formule, 0 $ brut, 0 image manquante, 0 élément trop large), mais
  `controle_apercu.mjs` est resté bloqué à la fermeture de Chrome (processus node à 100 % CPU, même défaut que chez les
  agents 459 à 462) : arrêté (mon seul processus), d’où une ligne « contrôle navigateur en échec » purement technique.
  Après les dernières corrections, contrôle final par `controle_apercu.mjs` lancé directement, avec captures : **76 vues
  (38 téléphone 390 px + 38 ordinateur), 0 débordement, 0 erreur de formule, 0 $ brut, 0 image manquante, 0 élément trop
  large** (`captures_log.txt`) ; même blocage à la fermeture de Chrome après la dernière vue, processus arrêté, verrou
  `chrome_1.lock` (le mien) libéré. `verifier_notion.py` (sans navigateur) sur la version finale : OK, 0 problème.
  Le dossier `captures/` contient 112 captures (vues du contrôle + mes vues téléphone `465_*`).
- Mesure à 390 px (script temporaire de session, toutes les formules, tableaux, images et blocs de code, panneau par panneau,
  source TeX de chaque formule) : 1re passe 54 formules légèrement réduites (70 à 99 %, surtout dans les cadres d’étapes),
  1 tableau qui défilait (solution de l’exercice 1), 18 figures réduites ; après 3 passes : **0 formule qui défile, 0 formule
  réduite, 0 tableau qui défile, 0 image réduite** (chaînes découpées en `aligned` à une égalité par ligne, tableau ramené à
  3 colonnes, légendes de figures raccourcies).
- Captures téléphone regardées en 2 passes : cours (début, lois, groupes et tableau, sous-anneaux), fiche, énoncés et
  corrigés des exercices 4 et 7, toutes les figures en planches.

## Relecture finale (comme un étudiant qui découvre)
Cours, fiche et 12 exercices relus en entier (texte source puis captures). Corrections faites :
- cours : « fraction x/y » précisé (seulement quand la loi n’est pas commutative) ; stabilité de 𝕌ₙ justifiée en une ligne
  au lieu d’un renvoi vague ; accord « l’ensemble … muni » ; idée de preuve des règles de puissances réécrite (la troisième
  règle déduite proprement de la première) ; énoncé « tout corps est intègre » mis dans le cadre du théorème ;
- exercice 1 : solution présentée par question (tableau des questions 1 à 3, puis question 4) ;
- exercice 7 : table de V donnée en tableau natif dans la question 1, figure des deux tables placée en question 2 avec un
  renvoi explicite ; Φ(id), Φ(s₁)… écrits en ligne ;
- exercice 8 : renvoi « d’après a) » ; exercice 12 : notations z, z′ réintroduites avant le calcul de σ(zz′) ; la phrase de
  l’énoncé qui donnait la réponse de la question 2 (« inversible ⟺ point sur une des courbes ») remplacée par une phrase neutre ;
- titres des exercices 7 et 9 : symboles 𝕌₂, 𝕌ₙ retirés des titres (police du titre), contenu inchangé.
Aucune notation utilisée sans définition (⋆, ⊤, S_X, A^×, ℤ[i], ℚ[√2], 𝔻, 𝓜₂(ℝ), δ, φ, ⊕, u₍ₙ₎, f_{a,b}, θ, T, H, τ, V, Φ, p,
μ_g, P, H₊, α, Γ, K, z̃, N, ω, Ψ, E sont introduits avant usage) ; aucun « on voit facilement » ; chaque démonstration
annonce son idée ; chaque corrigé dit pourquoi la méthode est choisie.

## Points d’attention pour l’import
- 12 exercices nouveaux (`nouveau-1` … `nouveau-12`) à relier ; cours 466 et fiche 404 rattachés dans `meta.json`.
- Toutes les figures sont nouvelles (aucune image en ligne).
- Renvois vers d’autres chapitres seulement signalés : 𝓜₂(ℝ) admis comme anneau (chapitre « Calcul matriciel et systèmes
  linéaires »), S_n (chapitre « Groupe symétrique et déterminants ») ; l’exercice 9 utilise « diviseurs communs = diviseurs
  du PGCD » (chapitre 7, en cours d’écriture par un autre agent : à garder cohérent) ; π irrationnel admis (comme au
  chapitre 5).
- Verrous : `chrome_2.lock` (qui n’était pas à moi) avait déjà disparu avant mon premier passage dans Chrome (supprimé par
  l’outil d’un autre agent comme verrou de plus de 15 min) ; je n’ai supprimé que mon propre `chrome_1.lock`, resté après
  l’arrêt forcé du processus bloqué. Mon script de mesure ne prend que des emplacements libres de numéro ≥ 3 et ne supprime
  jamais un verrou.

## Remarques pour les chapitres suivants
- `figures/figures.py` : `cayley()` (table de Cayley colorée, une couleur par élément, largeur de colonne d’en-tête et police
  réglables), polygones de 𝕌ₙ, schéma noyau / image, treillis par la fonction `couverture(n)` (diagramme de Hasse des
  diviseurs).
- Les cadres d’étapes des corrigés sont plus étroits que le cours : une égalité de plus de ~28 caractères y est réduite ;
  écrire les chaînes en `aligned` avec une égalité par ligne, et commencer par `&expression \\ &= …` quand le membre de
  gauche est long.
- Tableaux : 5 colonnes de texte court débordent à 390 px ; 3 colonnes passent.

