# Rapport : notion 433, Méthodes physiques d'analyse (Terminale, physique-chimie)

## État
Prêt (agent-pc-433, 2026-11-11). Chapitre écrit de zéro : cours 434, fiche 372, 12 exercices `nouveau-1` à `nouveau-12`.
Matériau de départ : chapitre 02 du livre de Terminale (cours, 15 exercices, corrigés, figures), entièrement réécrit et adapté au site et au téléphone ; données refaites et toutes recalculées.

## Découpage
- Ici : absorbance et spectre UV-visible, couleur perçue, loi de Beer-Lambert et additivité, dosage par étalonnage (spectrophotométrie et conductimétrie), conductance, conductivité, loi de Kohlrausch, mesure d'une conductance, équation d'état du gaz parfait pour une quantité de matière (mesure de pression), spectroscopie IR, identification par UV-visible, domaines de validité.
- Laissé à 432 : pH et relation pH / $[\ce{H3O+}]$ (déjà traités dans le pilote 432).
- Laissé à 434 : titre massique et densité, titrages pH-métriques et conductimétriques (équivalence, courbes). Le cours 433 annonce seulement que la forte conductivité de $\ce{H3O+}$ et $\ce{HO-}$ servira dans les titrages.
- Renvoi vers 449 « Modèle du gaz parfait » pour l'interprétation microscopique.

## Couverture du programme (BO 2019, partie 1.B « Analyser un système chimique par des méthodes physiques »)
| Capacité | Cours | Exercices |
|---|---|---|
| Exploiter la loi de Beer-Lambert pour une concentration | II | 1, 4, 8, 11 |
| Exploiter la loi de Kohlrausch | III | 2, 9, 10 |
| Exploiter l'équation d'état du gaz parfait pour une quantité de matière | IV | 7 |
| Citer les domaines de validité de ces relations | II, III, IV, VII | 1 (A > 1,5), 2 (1 mol/L), 5, 7, 9 (écart à la loi), 10 |
| Mesurer une conductance, tracer une courbe d'étalonnage | III (montage, méthode) | 5 (G = I/U, droite), 4, 10, 11 |
| Exploiter un spectre IR (groupe caractéristique, espèce) | V | 6, 12 (zone d'empreinte, impureté) |
| Exploiter un spectre UV-visible pour identifier une espèce | I, VI | 3, 11 |
| Capacités expérimentales : préparer une solution par dilution, mesures d'absorbance et de conductivité (blanc, notice), courbe d'étalonnage | I, II, III | 1, 4 (protocole de dilution), 5 (montage, dilution) |
| Mesure et incertitudes (quotient $z$, incertitude-type de type A, incertitude relative) | — | 5 ($z = 0{,}5$), 11 ($u = s/\sqrt{n}$, propagation) |
| Capacité numérique (traitement de données, Python) | II (programme exécuté) | 10 (ligne à compléter, programme exécuté) |

## Les 12 exercices
1. Découverte - Appliquer la loi de Beer-Lambert : $A = \varepsilon\ell c$, fraction transmise, effet de l'épaisseur, A trop grande → diluer.
2. Découverte - Conductance et loi de Kohlrausch : conversions mmol/L → mol/m³, mS/m → mS/cm, $G = \sigma S/L$, comparaison de sels, validité.
3. Découverte - Identifier un colorant par son spectre : lecture de λmax (document), cercle chromatique, identification par table, choix de λ.
4. Entraînement - Doser un colorant par étalonnage : protocole de dilution, vérification de la loi, k et ε, facteur de dilution, DJA.
5. Entraînement - Mesurer une conductance pour contrôler un sérum : tension alternative, G = I/U, droite, dilution 20 fois, comparaison à l'étiquette avec $z$ (question expérimentale + incertitude).
6. Entraînement - Trois isomères, trois spectres infrarouges : propanal, propanone, prop-2-én-1-ol (documents).
7. Entraînement - Doser un comprimé par une mesure de pression : démonstration $n = \Delta p V/(RT)$, validité du modèle, biais du gaz dissous.
8. Problème - Deux colorants dans un sirop de menthe : longueur d'onde sélective puis additivité des absorbances, erreur relative.
9. Problème - La conductivité d'une eau minérale : six ions, électroneutralité, Kohlrausch, écart à la mesure (limite de validité), intérêt industriel.
10. Problème - Salinité de l'eau de mer avec Python : modèle affine `np.polyfit`, ligne à compléter, dilution, validité, discussion.
11. Type bac - Contrôle qualité d'un antiseptique : 4 documents, sélectivité de 525 nm, étalonnage, moyenne et incertitude de type A, conformité (prise d'initiative).
12. Type bac - Synthèse d'un arôme de banane contrôlée par spectroscopie IR : familles, conservation, attribution des spectres, acide / ester, impureté du produit brut (prise d'initiative), zone d'empreinte.

Progression 3 Découverte + 4 Entraînement + 3 Problème + 2 Type bac. Chaque corrigé : méthode (et pourquoi), étapes détaillées, résultat encadré avec unité et chiffres significatifs, erreur fréquente ou « À retenir ».

## Figures (25 fichiers, 31 emplacements, `figures/figures.py`)
- Cours (9) : spectrophotomètre, spectre du permanganate (bande des couleurs du visible), cercle chromatique, droite d'étalonnage A = f(c), montage de mesure d'une conductance, droite σ = f(c), mesure de pression, spectre IR annoté de l'éthanol (zones), spectres IR acide / cétone / ester. Fiche : 3 figures du cours.
- Exercices (16) : énoncés sans réponse (spectres, montages, spectres IR anonymes) et corrigés complétés en vert (λmax lu, droites d'étalonnage avec lecture, spectres IR annotés, contributions des ions en barres).
- Verrerie reprise des « pics » de `pc-livre.sty` (adaptés : polices du site) ; spectres schématiques en gaussiennes (`\bandeIR`, `\bandeUV`), positions des bandes conformes à la table du cours.
- Contrôle des chevauchements : 0 erreur sur les 25 figures.

## Contrôles
- `verif_433.py` (sympy) : 165 contrôles, « TOUT EST JUSTE » (valeurs arrondies écrites, chiffres significatifs, calculs refaits avec les valeurs arrondies que l'élève utilise ; les deux programmes Python sont exécutés et leur texte est comparé à celui des fichiers).
- `verifier_notion.py --navigateur` : OK, 0 problème (téléphone 390 px et ordinateur).
- Captures téléphone regardées : cours (10 vues), fiche (2), chaque exercice (énoncé, étapes, solution ; captures `captures/tel-exNN-*.png` faites en plus, car l'outil ne capture que deux énoncés).
- Corrections après captures : lignes de code trop larges (programmes reformatés, ≤ 40 caractères) ; une trentaine de formules qui défilaient ou étaient réduites par MathJax découpées en `aligned` ; ponctuation orpheline en fin de formule supprimée ; figures des corrigés sorties des encadrés « étape » (elles y étaient réduites) ; figures resserrées (axes plus étroits, graduations IR tous les 1 000 cm⁻¹) pour rester lisibles au téléphone.
- Relecture finale complète (comme un élève qui découvre) : faite ; corrigés : incohérences d'arrondi supprimées (sérum, antiseptique, eau minérale), position de la bande C=O de l'acide alignée sur la table (1 710 cm⁻¹), domaine de Beer-Lambert reformulé, conversions d'unités détaillées.

## Pièges et remarques pour le coordinateur
- Cohérence des arrondis : les corrigés calculent avec les valeurs que l'élève a sous les yeux (ex. k = 2,40 × 10⁻³ → c = 62,5 µmol/L ; contributions de l'eau minérale avec concentrations à 3 chiffres) ; quand une valeur non arrondie est utilisée, c'est dit.
- Domaine de Beer-Lambert : formulé en absorbance (A ≲ 1,5), pas en concentration (les ions Cu²⁺, très peu absorbants, se dosent à 5 × 10⁻² mol/L).
- Code Python au téléphone : ≈ 40 caractères par ligne au plus (sinon « élément trop large »).
- **Défaut d'outil à signaler** : `controle_apercu.mjs` ne voit pas les formules RÉDUITES par MathJax (`minScale: 0.5`) ni celles qui défilent dans leur cadre ; il ne capture que les énoncés des deux premiers exercices. Un [IMAGE_N] placé dans un encadré `::: etape` est affiché plus petit qu'à pleine largeur : mettre les figures de corrigé juste après l'encadré.
- Le chapitre 434 (titrages) peut renvoyer au cours 433 pour la loi de Kohlrausch, le tableau des λ et la mesure d'une conductance (non répétés ici côté titrage).
- Les IR et UV-visible sont des spectres schématiques (allure réaliste, positions des bandes justes), comme dans le livre.
