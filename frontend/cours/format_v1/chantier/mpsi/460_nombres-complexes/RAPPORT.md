# Rapport — MPSI / MP2I, notion 460 « Nombres complexes »

**État : prêt** (agent mpsi-460-nombres-complexes, 2026-11-09). Troisième chapitre MPSI au format v1, sur le modèle des
chapitres 114 (validé « excellent ») et 459.

Source : livre OptiTAB MPSI, chapitre 03 (essentiel, 24 exercices, corrigés, défi « Napoléon », `verifications/chapitre_03.py`),
entièrement réécrit et développé pour le site ; programme officiel MPSI/MP2I (BO spécial n° 1 du 11/02/2021, lignes 494 à 586
de `PROGRAMME_OFFICIEL_MPSI.txt`), couvert en entier (a à h), sans hors-programme : construction de ℂ admise, étude générale
des similitudes non abordée (seules les applications z ↦ az + b et leurs cas particuliers).
Cours (461) et fiche (399) en ligne : vides (« En préparation ») → écrits de zéro, titre = intitulé officiel.
`meta.json` du 09/11 : cours 461 et fiche 399 rattachés, aucun exercice → 12 blocs `nouveau-1` … `nouveau-12`.
Le chapitre 2 (formules d’addition, linéarisation de cos², sin², produits en sommes) n’est pas recopié : ces formules sont
**retrouvées** par les complexes (exponentielle d’une somme, angle moitié), sans reprendre ses exemples ni ses exercices
(cos π/12, sin 3x cos x, cos 3a, cos π/5, Machin, Σcos(kx) par télescopage, √3 cos x + sin x = √2, tan(t/2)).

## Cours (`cours_461.txt`)
Objectifs, prérequis, phrase d’entrée historique (trois points de vue : algébrique, trigonométrique, géométrique), puis :
- **I. ℂ et plan complexe** : forme algébrique (existence admise), identification, opérations, inverse (démontré), corps ℂ,
  pas d’ordre (justifié) ; extension de Σzᵏ, aⁿ − bⁿ, binôme (exemples Σiᵏ = 0, (1 + i)⁴ = −4) ; plan complexe, affixe d’un
  point, d’un vecteur, de AB, milieu, somme = diagonale du parallélogramme.
- **II. Conjugaison et module** : conjugué (symétrie), compatibilité (démontrée), Re/Im, réel ⇔ z̄ = z, imaginaire pur ⇔
  z̄ = −z, méthode du quotient ; module, |z|² = zz̄, produit, quotient (démontrés) ; inégalité triangulaire **avec cas
  d’égalité** et seconde inégalité (démontrées) ; |z − a|, cercles, disques ouverts/fermés, médiatrice ; méthode « mettre le
  coefficient en facteur » (exemple |iz + 2 + i| ≤ 3).
- **III. Module 1 et trigonométrie** : 𝕌 = cercle trigonométrique, e^{it}, exponentielle d’une somme (démontrée, formules
  d’addition retrouvées), e^{it} = e^{it'} ⇔ t ≡ t′ [2π], rotation ; Euler, Moivre (n ∈ ℤ, démontrées) ; angle moitié
  (losange, 4 factorisations démontrées) ; cos p ± cos q, sin p ± sin q **retrouvées** ; linéarisation (cos³ t, primitive) ;
  cos(4t), sin(4t) par Moivre ; Σcos(kt), Σsin(kt) (somme géométrique + angle moitié, cas t ≡ 0).
- **IV. Forme trigonométrique** : existence/unicité (démontrées), arguments, argument principal, méthode, pièges (r > 0) ;
  arguments d’un produit, quotient, conjugué, puissance ; nature lue sur l’argument ; (−1 + i)⁶ = 8i ; a cos t + b sin t =
  A cos(t − φ) démontré par les complexes (exemple −cos t + sin t, courbe).
- **V. Équations algébriques** : racines carrées (théorème démontré, méthode algébrique, exemple 8 − 6i, piège √−1) ; second
  degré dans ℂ (démontré, cas réel) ; somme et produit (démontrés, réciproque) ; factorisation par z − a (démontrée par
  aⁿ − bⁿ) et méthode pour le degré 3.
- **VI. Racines n-ièmes** : 𝕌ₙ (description démontrée, polygone régulier), j, Σωᵏ = 0 ; racines n-ièmes d’un complexe non nul
  (démontré, exemple z³ = 4√2(−1 + i)), pièges.
- **VII. Exponentielle complexe** : définition motivée, module, argument, exp d’une somme, conjugué ; e^z = e^{z′} ⇔
  z − z′ ∈ 2iπℤ (démontré) ; non-injectivité ; résolution de exp(z) = a (exemple 1 − i√3, figure des solutions).
- **VIII. Géométrie** : module et argument de (c − a)/(b − a) (démontré via Chasles), alignement, orthogonalité, triangle
  équilatéral direct, exemple rectangle ; translations, homothéties, rotations (écritures démontrées) ; z ↦ az + b (point
  fixe, similitude directe = rotation ∘ homothétie, cas particuliers), conservation des angles, exemple 2iz + 1 − 2i ;
  conjugaison = réflexion qui renverse les angles. « À retenir ».

## Fiche (`fiche_399.txt`)
Forme algébrique, conjugué, encadré module/inégalité triangulaire ; encadrés Euler-Moivre et angle moitié (+ figure du
losange) ; retrouver, linéariser, délinéariser, sommes ; forme trigonométrique et a cos t + b sin t ; racines carrées, second
degré, somme-produit, factorisation ; 𝕌ₙ (+ figure) ; exponentielle ; deux tableaux de géométrie (traductions, nature de
z ↦ az + b) (+ figure du quotient) ; 6 pièges ; réflexe.

## Exercices (12, `nouveau-1` … `nouveau-12`)
| Id | Type - Sujet | Rôle dans le programme |
|---|---|---|
| nouveau-1 | Découverte - Forme algébrique, conjugué et points du plan complexe | calculs (produit, cube, quotient, i²⁰²⁷, z/z̄ de module 1), affixes de AB et d’un milieu, 4e sommet d’un parallélogramme, symétriques (z̄, −z̄, −z), module sans développer, z² = z̄ par identification |
| nouveau-2 | Découverte - Forme trigonométrique, puissances et amplitude d’une oscillation | 5 formes trigonométriques (dont le piège −3e^{iπ/6} et sin θ + i cos θ), z₁⁴/z₂³ = −8 (deux méthodes), (1 − i√3)ⁿ réel / positif / jamais imaginaire pur, 3cos t − √3 sin t = 2√3 cos(t + π/6) et extremums |
| nouveau-3 | Découverte - Module, distances, cercles et cas d’égalité de l’inégalité triangulaire | identité du parallélogramme, 5 ensembles (cercle, disque ouvert, médiatrice, couronne, piège de |z̄ − 1 − i|), \|z − 1\| + \|z + 1\| = 2 ⇔ segment (cas d’égalité), 3 ≤ \|z² + 1\| ≤ 5 pour \|z\| = 2 avec cas d’égalité |
| nouveau-4 | Découverte - Racines carrées, second degré et factorisation par z − a | racines carrées algébriques (−15 + 8i, −2i), équation à coefficients complexes et contrôle somme/produit, z² − 2cos θ z + 1, cubique à racine imaginaire pure 2i → (z − 2i)(z² + z + 1) |
| nouveau-5 | Entraînement - Angle moitié : cordes, angle droit inscrit et valeurs exactes | 1 − e^{it} et longueur de corde 2 sin(t/2), discussion de 1 + e^{it} selon le signe de cos(t/2), (z + 1)/(z − 1) imaginaire pur (conjugué et angle moitié) ⇒ théorème de Thalès, i + e^{iπ/4} ⇒ cos(π/8) et tan(3π/8) |
| nouveau-6 | Entraînement - Linéarisation, formule de Moivre et polynômes de Tchebychev | sin⁴ et ∫₀^{π/2} sin⁴ = 3π/16, cos² sin³ (astuce (u² − v²)²), cos(nt) par Moivre, Tₙ et coefficient 2ⁿ⁻¹, T₅, racines cos((2k + 1)π/(2n)) |
| nouveau-7 | Entraînement - Sommes trigonométriques et sommes binomiales | Σ C(n,k)cos(kt), Σ C(n,k)sin(kt) par (1 + e^{it})ⁿ, somme alternée Σ(−1)ᵖC(n,2p) = √2ⁿ cos(nπ/4), Σcos²(kt) et Σcos²(kπ/(n + 1)) = (n + 1)/2 |
| nouveau-8 | Entraînement - Alignement et orthogonalité : le triangle de sommets 1, z, z² | points distincts, alignement ⇔ z réel, rectangle en A (droite x = −1), en M (axe imaginaire), en N (cercle de centre −1/2), équilatéral ⇔ z ∈ {j, j²} |
| nouveau-9 | Approfondissement - Racines n-ièmes : polygones réguliers et sommes de puissances | z⁴ = −8 + 8i√3 (carré), Σωᵏᵖ selon n \| p, filtre des multiples de 3 : Σ C(m,3q) = (2ᵐ + 2cos(mπ/3))/3, z⁶ + z³ + 1 = 0 ⇔ 𝕌₉ ∖ 𝕌₃ (deux méthodes) |
| nouveau-10 | Approfondissement - Exponentielle complexe : équations et image des droites | e^z réel / positif / de module 1, e^{3z} = 8i (écart 2π/3), e^{2z} − 2e^z + 2 = 0, images des verticales (cercles) et des horizontales (demi-droites), bijection de la bande −π < y ≤ π sur ℂ* |
| nouveau-11 | Type concours - Similitudes directes et théorème de Napoléon | nature de 3 applications az + b, composée (rapports multipliés, angles ajoutés, nouveau centre), critère a + jb + j²c = 0, sommets extérieurs, p + jq + j²r = 0, P, Q, R distincts (sinon ABC indirect), même centre de gravité |
| nouveau-12 | Type concours - L’heptagone régulier et une somme de Gauss | S + T = −1, ST = 2, T = S̄, Im S > 0, S = (−1 + i√7)/2, Σsin = √7/2, Σcos = −1/2, cos(2π/7) racine de 8x³ + 4x² − 4x − 1 |

Progression 4 + 4 + 2 + 2 ; difficultés easy × 4, medium × 4, hard × 4. Aucun exercice ne répète une méthode ou un contexte
(ex. : z² = z̄ par identification en ex. 1 ≠ racines n-ièmes en ex. 9 ; angle moitié en ex. 5 ≠ (1 + e^{it})ⁿ en ex. 7 ;
filtre par j en ex. 9 ≠ heptagone en ex. 12), et aucun exemple du cours n’est repris (exemples du cours : (3 + 2i)(1 − 4i),
1/(3 + 4i), (3 + i)/(1 − 2i), |iz + 2 + i| ≤ 3, cos³ t, cos 4t, −√3 + i, (−1 + i)⁶, −cos t + sin t, 8 − 6i,
z² − (4 + 3i)z + 1 + 7i, z³ − 3z² + 4z − 2, z³ = 4√2(−1 + i), e^z = 1 − i√3, triangle A(2), B(1 + i), C(4 + 2i),
2iz + 1 − 2i). Chaque corrigé : `methode` (pourquoi cette méthode), étapes détaillées, `resultat`, et `attention` ou
`retenir` ; `Solution:` courte.

## Figures (56 emplacements, 53 fichiers, toutes nouvelles, style livre)
- Cours (20) : point et vecteur d’affixe z, somme (parallélogramme), conjugué et symétriques, module (Pythagore), inégalité
  triangulaire (cas général et d’égalité), disque, e^{it}, rotation par e^{ib}, losange de l’angle moitié, somme des e^{ikt}
  (sommets cocycliques), forme trigonométrique, courbe de −cos t + sin t, 𝕌₃ et 𝕌₆, racines cubiques, solutions de
  e^z = a (espacées de 2π), quotient (c − a)/(b − a), triangle rectangle de l’exemple, homothétie et rotation, similitude,
  conjugaison (orientation renversée). Fiche (3, réutilisées).
- Exercices (33) : énoncés sans réponse (points A, B, C ; triangle AMI dans le cercle ; triangle 1, z, z² ; quadrillage du
  plan et bande B ; configuration de Napoléon ; heptagone) et corrigés complétés en vert (parallélogramme, symétriques,
  solutions de z² = z̄, arguments et demi-tour, courbe et extremums, parallélogramme des diagonales, 5 ensembles, segment,
  cercle de z² + 1, solutions conjuguées, racines 2i, j, j², corde, angle droit, losange 3π/8, aire de sin⁴, T₅ et ses
  racines, chaîne des vecteurs binomiaux, trois lieux, triangle 𝕌₃, carré, ennéagone, solutions de e^{3z} = 8i, cercles et
  demi-droites images, composée de similitudes, triangle de Napoléon, S et T).
- `figures_livre.py` : 53/53, aucun texte sur un trait ; largeurs ≤ 656 px (affichage en taille réelle dans le cadre de
  328 px du téléphone) ; chaque PNG regardé (planches, 3 passes de corrections : étiquettes déplacées, figures resserrées).

## Contrôles
- `verif_460.py` : **17 020 contrôles, 0 échec** (≈ 40 s) — sympy pour toutes les formes algébriques, modules, arguments,
  formes trigonométriques, identités (Euler, Moivre pour n de −6 à 9, angle moitié, sommes en produits, linéarisations,
  Tchebychev T₀…T₁₂ comparés à `chebyshevt`, polynôme minimal de cos(2π/7)) ; formules dépendant de n contrôlées pour de
  nombreuses valeurs (Σe^{ikt}, sommes binomiales jusqu’à n = 40, filtre des multiples de 3 jusqu’à m = 40, Σωᵏᵖ pour n ≤ 12) ;
  propriétés géométriques sur des échantillons aléatoires (inégalités, cas d’égalité, ensembles de points, lieux de l’ex. 8,
  Napoléon sur 300 triangles directs, extériorité des sommets) ; valeurs des figures recalculées depuis `figures/figures.py`.
  Aucun programme Python dans ce chapitre.
- `verifier_notion.py --navigateur` : **OK, 0 problème** (cours 461, fiche 399, 12 exercices, 56 emplacements de figures).
- `controle_apercu.mjs` (version finale) : **76 vues (38 téléphone 390 px + 38 ordinateur), 0 débordement, 0 erreur de
  formule, 0 $ brut, 0 image manquante, 0 élément trop large** ; 58 captures dans `captures/`, journal dans
  `captures_log.txt`. Comme pour le chapitre 459, le processus est resté bloqué à la fermeture de Chrome après la dernière vue :
  arrêté par la limite de temps, mon verrou `chrome_0.lock` libéré.
- Mesure à 390 px (script temporaire, toutes les formules, tableaux et images, panneau par panneau) : **0 formule qui
  défile, 0 formule réduite, 0 tableau qui défile, 0 image réduite** après 2 passes (≈ 40 formules découpées ; 4 figures
  resserrées).
- Captures téléphone regardées (cours en entier, fiche, énoncés et corrigés des 12 exercices) ; une correction de structure :
  formules centrées des énoncés indentées pour rester dans leur question (sinon les sous-questions a), b) sortaient de la
  numérotation).

## Relecture finale (comme un étudiant qui découvre)
Cours, fiche et 12 exercices relus en entier (texte source puis captures téléphone). Corrections faites :
- conjugaison : condition « z₁, z₂, z₃ deux à deux distincts » ajoutée avant l’égalité d’arguments (quotient défini) ;
- ex. 12, question 5 : calcul de u³ + u² − 2u − 1 réécrit avec v = ω² + ω⁵ et w = ω³ + ω⁴ (u² = v + 2, u³ = w + 3u,
  u + v + w = −1) : plus court et sans ligne illisible ; « À retenir » précisé (renvoi au chapitre Polynômes) ;
- ex. 6, question 2 : passage au résultat détaillé (N, puis 2i/(−32i) = −1/16) ;
- ex. 3 : équation de la médiatrice détaillée en phrases ; ex. 8 : équivalences « A = M, A = N, M = N » écrites en mots ;
  ex. 4 : discriminant Δ = −4 sin²θ = (2i sin θ)² en deux temps ; ex. 11 : coefficient de a explicité (j − j = 0),
  somme (1 − j²) + (1 − j) = 3 justifiée par j + j² = −1 ;
- énoncés des ex. 1, 3, 4, 6 : formules centrées indentées (sous-questions a), b)… correctement imbriquées) ;
- figures : étiquettes déplacées (3π/4, t, π/2, Ω₁, ω, −π/2 de la composée, « rectangle en N »), arc du cercle arrêté avant
  l’axe dans le losange de l’ex. 5, graduations superflues supprimées.
Aucune notation utilisée sans définition (δ, j, ω, m, d, W, N, Tₙ, T, Γ, Dₐ, H_b, B, p, q, r, u, v, w, c sont introduits avant
usage) ; aucun « on voit facilement » ; chaque démonstration annonce son idée.

## Points d’attention pour l’import
- 12 exercices nouveaux (`nouveau-1` … `nouveau-12`) à relier ; cours 461 et fiche 399 rattachés dans `meta.json`.
- Toutes les figures sont nouvelles (aucune image en ligne).
- Renvois à des chapitres suivants seulement signalés : relations coefficients-racines en degré quelconque et « toutes les
  racines de Tₙ » (chapitre « Polynômes et fractions rationnelles ») ; intégrale de sin⁴ calculée avec les primitives de
  Terminale.

## Remarques pour les chapitres suivants
- `figures/figures.py` : `repere()` (grille, axes, graduations, remplissages sous les axes via `avant=`), `cercle_u()`
  (cercle unité, étiquettes radiales), `_polygone()` (racines de l’unité, étiquettes au-dessus de l’axe réel), `_P()`/`_Pv()`
  (points pleins/exclus), configuration de Napoléon.
- Moteur : une formule `$$…$$` à l’intérieur d’une question numérotée doit être **indentée** (3 espaces, 6 pour une
  sous-question) ; sinon la liste est coupée et les sous-questions suivantes perdent leur imbrication.
- Mesure 390 px : une formule en ligne de plus de ~32 caractères est réduite ; découper les égalités en chaîne (« vaut … »,
  « c’est-à-dire … ») ou passer en `aligned` aligné à gauche (`&… \\ &= …`).

## Reprise des schémas — 17/11 18 h 29
1 schéma au cours (V.1) : racines carrées de 8 − 6i, opposées, sur le cercle de rayon racine de 10 ; verif_460 mis à 54 figures
