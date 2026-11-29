# Rapport — MPSI / MP2I, notion 475 « Espaces préhilbertiens réels »

**État : prêt** (agent mpsi-475-prehilbertiens, 2026-11-10). Chapitre 18 du programme, deuxième semestre, sur le modèle
des chapitres 114 (validé « excellent »), 459 à 469, 472 et 473.

Source : livre OptiTAB MPSI, chapitre 18 (`chapitres/18-prehilbertiens.tex`, corrigés, défi, `verifications/chapitre_18.py`),
entièrement réécrit et très développé pour le site (le livre ne donnait qu’un « essentiel » de 4 pages) ; programme officiel
MPSI/MP2I (BO spécial n° 1 du 11/02/2021, lignes 2016 à 2073 de `PROGRAMME_OFFICIEL_MPSI.txt`), couvert en entier :
a) produit scalaire, préhilbertien, euclidien, notations ⟨x, y⟩, (x | y), x · y, canoniques XᵀY et tr(AᵀB), intégral sur
C([a, b]) et sur ℝ[X] ; b) norme, distance, polarisation, Cauchy-Schwarz et triangulaire avec cas d’égalité, identité
‖x + y‖² = ‖x‖² + ‖y‖² + 2⟨x, y⟩, exemples sommes finies et intégrales ; c) orthogonal d’une partie (sous-espace, notation
X^⊥), familles orthogonales / orthonormées, liberté, Pythagore, Gram-Schmidt ; d) existence de bases orthonormées, base
orthonormée incomplète, coordonnées, produit scalaire et norme en BON ; e) supplémentaire orthogonal, dimension de F^⊥,
vecteur normal à un hyperplan, projeté en BON, d(x, F), le projeté réalise la distance, cas de la droite et de l’hyperplan
Vect(u)^⊥. Introduction du programme respectée : « nombreuses figures » (48), polynômes orthogonaux en illustration.
Rien hors programme : pas de matrices orthogonales, pas d’isométries, pas de théorème de représentation de Riesz (seulement
« tout hyperplan d’un euclidien est u^⊥ »), endomorphismes symétriques seulement nommés dans une remarque (« deuxième année »).
Cours (476) et fiche (414) en ligne : vides (« En préparation ») → écrits de zéro, titre « Espaces préhilbertiens réels ».
`meta.json` : cours 476 et fiche 414 rattachés, aucun exercice → 12 blocs `nouveau-1` … `nouveau-12`.

Articulation (rien n’est refait, aucun exemple ni exercice repris) :
- chapitre 12 (469) : sev, bases, dimension, supplémentaires, projecteurs, hyperplans, théorème du rang utilisés ; l’exemple
  P : x + 2y + 3z = 0 ⊕ Vect(1, 1, 1) du chapitre 12 est repris **comme point de comparaison** (projection oblique contre
  projection orthogonale de (6, 0, 0), figure) ; le projecteur oblique (x, y) ↦ (x − y, 0) du chapitre 12 sert de
  contre-exemple dans l’exercice 12 ;
- chapitre 15 (472) : l’inégalité de Cauchy-Schwarz intégrale y était démontrée ; ici elle est citée comme cas particulier
  du théorème général (preuve par le trinôme t ↦ ‖x + ty‖² dans le cadre général). Ni ∫h∫1/h ≥ (b − a)², ni ∫f² ≤ ½∫f′² ;
- chapitre 9 (466) : transposée, 𝒮ₙ ⊕ 𝒜ₙ ; la forme quadratique x² + 4xy + 3y² de l’exercice 466 n’est pas reprise
  (autres matrices dans l’exercice 1) ; trace citée au chapitre « Matrices » (470, en cours) ;
- chapitre 6 (463) : l’exercice « Polynômes de Legendre » (Rolle, Leibniz, racines) n’est pas refait : l’exercice 11 traite
  un autre angle (orthogonalité par intégrations par parties, normes par une intégrale de Wallis, polynôme unitaire de norme
  minimale, équivalent par Stirling) et rappelle seulement, en deux lignes justifiées, degré et racines multiples de U_n ;
- chapitre 10 (467) : interpolation de Lagrange utilisée (base orthonormée pour Σ P(k)Q(k), exercice 1) ;
- chapitre 11 (468) : formule de Stirling citée (exercice 11).

## Cours (`cours_476.txt`, 18 figures)
Objectifs, prérequis, introduction (ce que le produit scalaire du lycée permet, fil du chapitre en 4 points) + carte, puis :
- **I. Produit scalaire** : du plan à la définition (u · v = xx′ + yy′ = ‖u‖‖v‖cos θ, exemple (3, 1), (1, 2) → π/4, ombre,
  figure) ; définition ; méthode (le caractère défini en dernier) ; règles de calcul (démontrées) ; produits de référence :
  canonique de ℝⁿ = XᵀY, canonique de 𝓜ₙ,ₚ(ℝ) = tr(AᵀB) = Σ aᵢⱼbᵢⱼ (démontrés, exemple) ; intégral sur C([a, b])
  (démontré par « continue, positive, d’intégrale nulle ») ; attention (continuité, a < b) ; sur ℝ[X], avec poids ; remarque
  sur le nom.
- **II. Norme** : norme, distance, vecteur unitaire, séparation et homogénéité (démontrées), normes de référence ;
  **identités remarquables** et Al-Kashi, losange ; **polarisation et parallélogramme** (démontrées, figure, à quoi elles
  servent) ; **Cauchy-Schwarz** (intuition, preuve par le trinôme annoncée, cas d’égalité, figure du vecteur x + t₀y le plus
  court), seconde lecture de la preuve (minimum du trinôme = première projection) ; écart angulaire ; angle π/6 entre 1 et t ;
  « une inégalité, trois mondes » (sommes, intégrales, matrices) ; méthode (choisir les vecteurs, couper un terme en deux) ;
  **inégalité triangulaire** et cas d’égalité (démontrés, figure), conséquences, norme associée.
- **III. Orthogonalité** : vecteurs orthogonaux, orthogonal d’une partie, parties orthogonales ; exemples (vecteur nul,
  paire ⊥ impaire, cos ⊥ sin sur [0, 2π], figure des aires) ; **propriétés de l’orthogonal** (sous-espace même si A n’en est
  pas un, A^⊥ = Vect(A)^⊥, F ∩ F^⊥ = {0}, F ⊂ (F^⊥)^⊥ — démontrées) ; méthode (une équation par générateur) ; exemple
  D = Vect(1, 2, 3) et P : x + 2y + 3z = 0 (figure), lien avec le chapitre 12 ; familles orthogonales / orthonormées,
  δᵢⱼ, exemples (bases canoniques, Eᵢⱼ, famille trigonométrique avec linéarisation) ; **orthogonale ⇒ libre** (démontré,
  à quoi ça sert) ; **Pythagore** (2 vecteurs : équivalence ; p vecteurs ; démontré ; figure du pavé ; contre-exemple de la
  réciproque à 3 vecteurs) ; **Gram-Schmidt** (intuition dans le plan puis l’espace, 2 figures ; théorème avec unicité sous
  ⟨eₖ, vₖ⟩ > 0, démontré ; méthode sans racines carrées ; exemple (1, 2, 2), (1, 1, 0), (1, 0, 0) → (1, 2, 2)/3, (2, 1, −2)/3,
  (2, −2, 1)/3 ; **programme Python** en fractions exactes, exécuté).
- **IV. Bases orthonormées** : existence, **base orthonormée incomplète** (démontrées) ; **coordonnées, produit scalaire et
  norme en BON** (démontrés, à quoi ça sert, exemple x = (0, 3, 0) = 2e₁ + e₂ − 2e₃, figure) ; attention (base non orthonormée).
- **V. Projection orthogonale** : intuition (un seul supplémentaire perpendiculaire, figure) ; **supplémentaire orthogonal**
  (F de dimension finie, analyse-synthèse, unicité — démontré) ; **dim F^⊥ = n − dim F, (F^⊥)^⊥ = F** (démontré) ; attention
  (dimension finie indispensable, renvoi à l’exercice « Approfondissement ») ; **vecteur normal à un hyperplan** (démontré,
  lien avec le lycée) ; **projection orthogonale** : définition, caractérisation, formules en BON et en base orthogonale,
  propriétés, ‖p_F(x)‖ ≤ ‖x‖ (démontrées) ; **droite et hyperplan** (démontrées, figure) ; méthode (4 façons) ; exemple
  (6, 0, 0) sur x + 2y + 3z = 0 → (39/7, −6/7, −9/7), distance 3√14/7 ≈ 1,60 contre √3 ≈ 1,73 pour le projeté oblique du
  chapitre 12 (figure) ; **distance**, définition, **le projeté réalise la distance** (Pythagore, démontré, figure),
  distances à une droite et à un hyperplan (démontrées, figure), formule du lycée ; **approximation** : méthode « reconnaître
  une distance et projeter », la constante la plus proche = valeur moyenne (t² → 1/3, minimum 4/45, figure), remarque sur les
  moindres carrés (figure, renvoi à l’exercice 9) ; « À retenir ».

## Fiche (`fiche_414.txt`, 3 figures reprises du cours)
Produit scalaire (définition, méthode, tableau des produits de référence) ; norme, identités, polarisation, parallélogramme
(figure) ; encadré Cauchy-Schwarz et triangulaire avec cas d’égalité ; orthogonalité, Pythagore ; encadré Gram-Schmidt
(figure) ; bases orthonormées ; encadrés supplémentaire orthogonal, droite, hyperplan ; distance (figure) ; méthode
d’approximation ; 6 pièges ; réflexe.

## Exercices (12, `nouveau-1` … `nouveau-12`) — classiques de colle, de TD et d’écrit
| Id | Type - Sujet | Rôle dans le programme |
|---|---|---|
| nouveau-1 | Découverte - Reconnaître un produit scalaire : matrices symétriques, valeurs en des points, dérivées | a) : XᵀSY (S = [[2,1],[1,1]] oui par forme canonique, T = [[1,2],[2,1]] non : ψ(1,−1) = −2), base orthonormée pour φ = complétion du carré (ellipse) ; Σ P(k)Q(k) sur ℝ₂[X] oui, sur ℝ₃[X] non, base de Lagrange orthonormée, X² = L₁ + 4L₂, ‖X²‖ = √17 ; f(0)g(0) + ∫f′g′ oui, ∫f′g′ seul non |
| nouveau-2 | Découverte - Dans l’espace : vecteur normal, projections sur une droite et sur un plan, distances | c), e) en ℝ³ : P = D^⊥, D = P^⊥, base orthogonale de P ; angle π/4 ; p_D(a) = (2, 3, 6), p_P(a) = (6, 2, −3), distances 7 et 7, Pythagore ; vecteurs équidistants de P et D : cône d’axe D et de demi-angle π/4 |
| nouveau-3 | Découverte - Calculer avec la norme : parallélogramme, normes non euclidiennes, barycentre et segment | b) : ‖x − y‖ = √10, ⟨x, y⟩ = 3/2, cos θ = 1/4 ; N₁ et N∞ non euclidiennes ; identité de Leibniz du barycentre (minimum en g ; application à 1, t, t² : minimum 3/10) ; cas d’égalité de la triangulaire ⇔ x ∈ [a, b] |
| nouveau-4 | Découverte - Gram-Schmidt dans ℝ₂[X] : base orthonormée, coordonnées et meilleure approximation de t² | c), d), e) : tableau 1/(i + j + 1), Gram-Schmidt de (1, X, X²) pour ∫₀¹ → √3(2X − 1), √5(6X² − 6X + 1), coordonnées de X² et norme en BON, min ∫(t² − a − bt)² = 1/180 en t − 1/6 |
| nouveau-5 | Entraînement - Inégalité de Cauchy-Schwarz : choisir les bons vecteurs, puis le cas d’égalité | b) : (Σaₖ)² ≤ (Σk aₖ²)(Σ1/k), égalité aₖ = λ/k ; min x² + y² + z² sous 2x − y + 2z = 6 (4, distance au plan) ; (∫tf)² ≤ ∫f ∫t²f, égalité seulement f = 0 (variance) ; max de P(2) pour ‖P‖ = 1 : √21 |
| nouveau-6 | Entraînement - Le produit scalaire tr(AᵀB) : matrices symétriques, antisymétriques et distances | a), c), e) dans 𝓜ₙ(ℝ) : ⟨Aᵀ, Bᵀ⟩ = ⟨A, B⟩, ⟨A, Aᵀ⟩ = tr(A²), 𝒜ₙ = 𝒮ₙ^⊥, d(A, 𝒮ₙ)² = ½(‖A‖² − tr A²) ⇒ tr(A²) ≤ tr(AᵀA) ; H = Iₙ^⊥, d(A, H) = |tr A|/√n ⇒ |tr A| ≤ √n‖A‖ ; M donnée : √21, 9, 3/7, √6, √3 |
| nouveau-7 | Entraînement - Dans ℝ⁴ : orthogonal d’un plan, Gram-Schmidt et base orthonormée incomplète | c), d), e) : F^⊥ par un système, dim F^⊥ = 4 − 2, Gram-Schmidt dans F puis dans F^⊥, base orthonormée complétée, coordonnées de (1, 2, 3, 4), p_F(x) = (1, 5/2, 5/2, 4), d(x, F) = √2/2 |
| nouveau-8 | Entraînement - La meilleure approximation affine de √t : équations normales et comparaison avec la corde | e) : existence/unicité par projection, équations normales, a = 4/15, b = 4/5, minimum 1/450 ; corde : 1/30 = 15 × 1/450, écarts maximaux 1/4 et 4/15 (la meilleure approximation dépend de la distance) |
| nouveau-9 | Approfondissement - La droite des moindres carrés : une projection orthogonale dans ℝⁿ | e) + Gram-Schmidt + Pythagore : S(a, b) = ‖Y − aX − bU‖², base orthogonale (U, X − x̄U) (« centrer »), â = cov/var, droite par le point moyen, Σrᵢ = 0, décomposition des carrés, coefficient de détermination ; données : 1,7 ; −0,1 ; 1,1 ; 289/300 ; **programme Python exécuté** |
| nouveau-10 | Approfondissement - En dimension infinie : un hyperplan sans vecteur normal et une distance non atteinte | c), e) : H = {∫f = 0} = 𝟏^⊥ et H^⊥ = Vect(𝟏) ; K = {f(0) = 0} : K^⊥ = {0} (test h = t g), K ⊕ K^⊥ ≠ E, (K^⊥)^⊥ ≠ K, pas de vecteur normal ; d(𝟏, K) = 0 non atteinte (fₙ = min(nt, 1), ‖𝟏 − fₙ‖² = 1/(3n)) |
| nouveau-11 | Type concours - Polynômes de Legendre : orthogonalité par intégrations par parties et polynôme unitaire de norme minimale | polynômes orthogonaux : n IPP, base orthogonale, Wallis W_n, ‖L_n‖² = 2^{2n+1}(n!)²/(2n + 1), δ_n = d(Xⁿ, ℝ_{n−1}[X]) atteint seulement en L_n/c_n (X, X² − 1/3, X³ − 3X/5), δ_n ∼ √π/2ⁿ par Stirling |
| nouveau-12 | Type concours - Projecteurs orthogonaux : trois caractérisations | e) + chapitre 12 : Ker p ⊥ Im p ⇔ Ker p = (Im p)^⊥ (théorème du rang) ⇔ ⟨p(x), y⟩ = ⟨x, p(y)⟩ ⇔ ‖p(x)‖ ≤ ‖x‖ (réciproque par un polynôme en t) ; Bessel ; projecteur oblique q(x₁, x₂) = (x₁ − x₂, 0) qui allonge (1, −1) |

Progression 4 + 4 + 2 + 2 ; difficultés easy × 4, medium × 4, hard × 4 ; 46 questions. Aucune méthode ni aucun contexte
répétés : reconnaissance d’un produit scalaire en ex. 1 seulement ; géométrie concrète de ℝ³ en ex. 2 ; identités de la norme
en ex. 3 ; Gram-Schmidt explicite sur des polynômes en ex. 4, dans ℝ⁴ avec complétion en ex. 7, comme « centrage » en ex. 9 ;
Cauchy-Schwarz comme outil d’inégalités en ex. 5 seulement ; espace des matrices en ex. 6 ; équations normales (sans base
orthonormée) en ex. 8 ; projection en BON en ex. 4 et 7 (contextes différents : polynômes, ℝ⁴) ; dimension infinie en ex. 10 ;
orthogonalité par IPP en ex. 11 ; caractérisations des projecteurs en ex. 12. Aucun exemple du cours repris (exemples du cours :
(3, 1)/(1, 2), A et B 2 × 2, 1 et t sur [0, 1], cos ⊥ sin, (1, 2, 3), famille de Gram-Schmidt (1, 2, 2)…, x = (0, 3, 0), base
(1, 0), (1, 1), (6, 0, 0), t² → 1/3, (Σaₖ)² ≤ nΣaₖ²). Chaque corrigé : `methode` (pourquoi cette méthode), étapes détaillées,
`resultat`, et `attention`, `retenir` ou `remarque` ; `Solution:` courte.

## Figures (51 emplacements, 48 fichiers, toutes nouvelles, style livre)
- Cours (18) : carte, angle et ombre, parallélogramme, vecteur le plus court de x + ty, inégalité triangulaire (2 cas), aires de
  cos·sin, droite D et plan D^⊥, pavé de Pythagore, Gram-Schmidt dans le plan et dans l’espace, coordonnées en BON,
  supplémentaires (oblique / orthogonal), projection sur une droite, projetés orthogonal et oblique de (6, 0, 0), triangle de la
  distance, distance à un hyperplan, valeur moyenne de t², droite des moindres carrés. Fiche (3, reprises).
- Exercices (30 emplacements) : énoncés **sans la réponse** (D, P et a ; parallélogramme 3, 2, 4, ? ; t² ; √t ; nuage de points ;
  fonctions fₙ ; axes Im q et Ker q) et corrigés **complétés en vert** (ellipse et hyperbole, base orthonormée pour φ, base de
  Lagrange, projetés de a, coupe du cône, √10 et θ, boules unité, barycentre, segment, base orthonormée de ℝ₂[X], t − 1/6,
  point du plan le plus proche de O, schémas 𝒮ₙ ⊥ 𝒜ₙ et H = Iₙ^⊥, décomposition dans ℝ⁴, projeté de √t et corde, écarts h et k,
  Y projeté sur Vect(U, X), droite et résidus, zone 𝟏 − f₄, Legendre unitaires, preuve « p allonge z », projecteur oblique).
- Projections orthogonales de l’espace dessinées dans un **repère orthonormé adapté** (plan horizontal, normale verticale :
  rotation, longueurs et angles conservés) ; parties cachées en pointillés (classe `Vue3D` du chapitre 469).
- Toutes les valeurs dessinées sont calculées dans `figures/figures.py` ; `verif_475.py` les relit.
- `figures_livre.py` : 48/48, **aucun texte sur un trait** ; toutes ≤ 650 px de large (affichage en taille réelle sur
  téléphone, cadre de 328 px) ; chaque figure regardée sur planches et montages, en 4 passes (plans 3D approfondis, étiquettes
  sorties des traits ou raccourcies et expliquées dans les notes, notes descendues sous les graduations, figures resserrées).

## Contrôles
- `verif_475.py` : **2 836 contrôles, 0 échec** (≈ 20 s) — sympy exact : toutes les valeurs du cours, de la fiche et des
  12 corrigés (produits scalaires, normes, angles, Gram-Schmidt, bases orthonormées, coordonnées, projetés, distances, minima
  1/180, 1/450, 4/45, 3/10, √6, √3, √21, √2/2, 289/300…) ; identités (polarisation, parallélogramme, trinôme, barycentre) ;
  théorèmes testés sur tirages aléatoires (Cauchy-Schwarz et triangulaire avec cas d’égalité, Gram-Schmidt, Pythagore,
  supplémentaire orthogonal, (F^⊥)^⊥ = F, distance, formules droite/hyperplan, équations normales, moindres carrés,
  projecteurs orthogonaux et obliques) ; Legendre pour n ≤ 7 (orthogonalité, Wallis, normes, δ_n par résolution directe du
  minimum, équivalent de Stirling) ; **2 programmes Python** (cours, ex. 9) extraits des fichiers, exécutés, sortie identique
  au bloc `console` ; valeurs des figures ; forme (12 exercices, Id, types, difficultés, titres, méthode et résultat par
  question, autant de « ## Question » que de questions et de lignes de solution, formules centrées indentées dans les
  questions, aucun < ou > nu, aucun `\qquad`, aucune ligne d’`aligned` commençant par « [ », code ≤ 35 caractères, images
  numérotées et déclarées, chaque figure utilisée).
- `verifier_notion.py --navigateur` : **OK, 0 problème** (cours 476, fiche 414, 12 exercices à créer, 51 emplacements de
  figures, 0 image en ligne).
- Mesure à 390 px (script de session `475_mesure.mjs`, cours + fiche + 12 exercices × 3 onglets) : première passe 106 défauts
  (formules réduites ou qui défilent, 3 tableaux, 1 bloc de code dans un encadré, 12 figures de 660 à 726 px) → **0 formule
  réduite, 0 qui défile, 0 tableau, 0 figure, 0 code** après découpage (une égalité par ligne en `aligned`, tableaux
  transposés, code sorti de l’encadré, figures ramenées à ≤ 650 px).
- Captures téléphone regardées en 2 passes (cours en entier, fiche, énoncés et corrigés découpés en morceaux) : corrections
  faites (point isolé en début de ligne dans la méthode du I.1, fractions en ligne qui se chevauchaient → formules centrées,
  étiquette « x − y » du parallélogramme, plan de l’exemple (6, 0, 0) élargi, note de la valeur moyenne descendue).
- Captures officielles (`controle_apercu.mjs`, dossier `captures/`, journal `captures_log.txt`) : **76 vues sur 76 à 0**
  (téléphone 390 px et ordinateur : cours, fiche, 12 exercices × 3 onglets) — débordement 0 px, 0 erreur de formule,
  0 « $ » brut, 0 image manquante, 0 bloc en erreur, 0 élément trop large ; 57 captures. Le script est resté bloqué à la
  fermeture de Chrome après la dernière vue (problème connu) : seul mon processus a été arrêté et seul mon verrou
  `chrome_0.lock` (créé par lui) a été retiré.

## Relecture finale (comme un étudiant qui découvre)
Cours, fiche et 12 exercices relus en entier (texte source, puis captures). Corrections faites :
- ex. 12 : **erreur de raisonnement corrigée** dans la méthode de la question 4 (le vecteur le plus allongé par q est
  orthogonal au noyau, direction (1, −1), et non « presque parallèle » au noyau) ;
- notations qui se télescopaient : ex. 2 (coordonnées de c notées c₁, c₂, c₃, x désignant un vecteur), ex. 6 (matrice
  antisymétrique notée K, A désignant la matrice étudiée), ex. 7 (coordonnées de w notées w₁…w₄, x = (1, 2, 3, 4)), ex. 3
  (l’isobarycentre g de u₀, u₁, u₂ est la fonction f cherchée) ;
- justifications ajoutées : ex. 6 (tr M² = Σ mᵢⱼmⱼᵢ par le coefficient diagonal de M²), ex. 8 (écart maximal = plus grand
  des trois nombres), ex. 9 (ŷᵢ − ȳ = â(xᵢ − x̄)), ex. 11 (dérivée de (1 − t²)ⁿ dans l’IPP, crochet nul) ;
- précisions : ex. 1 (« au moins n + 1 points distincts » pour Σ P(aₖ)Q(aₖ) sur ℝₙ[X] ; figure réduite à l’hyperbole ψ = 1),
  ex. 3 (cercle unité des normes), cours (a < b : la positivité est perdue ; exemple de coordonnées en BON remplacé par
  x = (0, 3, 0), l’ancien ayant les mêmes coordonnées dans les deux bases).
Vérifié : aucune notation utilisée sans définition, aucun « on voit facilement », chaque théorème dit à quoi il sert, chaque
démonstration annonce son idée, chaque corrigé dit pourquoi la méthode est choisie.

## Points d’attention pour l’import
- 12 exercices nouveaux (`nouveau-1` … `nouveau-12`) à relier ; cours 476 et fiche 414 rattachés dans `meta.json`.
- Toutes les figures sont nouvelles (aucune image en ligne) ; la fiche réutilise 3 figures du cours (mêmes fichiers).
- Renvois seulement cités : chapitres « Espaces vectoriels et applications linéaires » (469), « Calcul matriciel et systèmes
  linéaires » (466), « Matrices » (470, trace — **en cours chez un autre agent** : renvoi fait par le titre), « Intégration »
  (472), « Polynômes et fractions rationnelles » (467), « Analyse asymptotique » (468, Stirling).
- Le cours renvoie aux exercices par leur type (« un exercice Approfondissement de ce chapitre ») et non par un numéro.
- Verrous : je n’ai pris que des emplacements libres (`lualatex_k` via `figures_livre.py`, `chrome_k` via les outils et mon
  script de mesure, numéros 3 à 7), tous libérés ; aucun verrou d’un autre agent touché ; dossiers 470 et 474 jamais ouverts
  en écriture (lecture seule de `cours_471.txt` pour vérifier que la trace y est définie).

## Remarques pour les chapitres suivants
- `figures/figures.py` : `Vue3D` enrichie (`angle_droit` en 3D, `trait`, choix de `kx`, `ky` par figure) ; `_repere_adapte()`
  pour dessiner une projection orthogonale dans un repère orthonormé où le plan est horizontal ; `Repere.param()` (courbes
  paramétrées) et `Repere.aire_entre()`.
- Mesure à 390 px : une capture d’encadré `etape` n’a que 278 px utiles ; les tableaux à 6 colonnes et les blocs de code y
  débordent : transposer les tableaux, sortir le code de l’encadré.
- Une formule centrée `$$…$$` suivie de texte sur la même ligne casse l’encadré (« $$ non fermée ») : toujours un retour à la
  ligne après `$$`.
