# Rapport : notion 432, Transformations acide-base (Terminale, physique-chimie) — PILOTE COMPLET

## État (2026-11-11, agent-pc-432-complet)
**Prêt.** Cours et fiche enrichis, **12 exercices** (11 nouveaux + 5571 conservé), 21 figures (27 emplacements).
- `verif_432.py` (sympy) : **173 contrôles, « TOUT EST JUSTE »** (46 équations extraites automatiquement des fichiers, 12 additions de demi-équations recalculées, programme Python exécuté).
- `verifier_notion.py --navigateur` : **OK, 0 problème** — lancé sur une copie temporaire (voir « Remarques », point 1).
- `controle_apercu.mjs` : aucun problème (téléphone + ordinateur), captures regardées.
- Historique : pilote réduit importé le 2026-11-03 (cours, fiche, exercice 5571).

## Cours 433 (« Transformations acide-base »)
Repris du pilote, enrichi sans rien casser :
- **Situation avant chaque loi** : expérience de la fumée blanche HCl + NH₃ (figure) avant Brönsted ; eau gazeuse avant les couples ; pH-mètre avant la définition du pH ; question « pourquoi l'acide cède / l'amine capte ? » avant les Lewis.
- Ajouts : piège H₂SO₄/SO₄²⁻ ; exemple « comprimé effervescent » (identifier un transfert d'ion H⁺ à partir d'une observation) ; figure des espèces amphotères + équations de HCO₃⁻ face à H₃O⁺ et HO⁻ ; méthode « Établir un schéma de Lewis » (ions compris) ; variation de pH ↔ facteur 10^Δ + exemple eau de pluie ; figure du protocole de dilution ; « Pourquoi diviser par 10 ? » (c₀V₀ = c₁V₁) ; « Limites du modèle » (trop concentré / très dilué).
- Données du tableau de mesures de la partie VI changées (1,08 ; 2,05 ; 3,03 ; 3,98) pour ne pas donner les réponses de l'exercice « Tester la relation… ».
- Fiche 371 : indices expérimentaux, NH₄⁺/NH₃, figure des amphotères, méthode de Lewis, règle 10^Δ, piège c ≠ [H₃O⁺] (5 erreurs classiques).

## Couverture du programme (BO 2019, partie 1.A et 1.B)
| Capacité exigible | Cours | Exercices |
|---|---|---|
| Identifier, à partir d'observations ou de données expérimentales, un transfert d'ion H⁺, les couples, établir l'équation | I, II (fumée, comprimé) | n1, n4, 5571, n6 (BBT), n7 (effervescence), n9, n10, n11 |
| Couples de l'eau, de l'acide carbonique, d'acides carboxyliques, d'amines | III | n1, n4, n5, n6, n9, n10, n11 |
| Lewis + formule semi-développée : acide carboxylique, carboxylate, amine, ion ammonium | IV | n3 (méthanoïque), 5571 (éthylamine), n10 (triméthylamine), n11 (lactate) |
| Identifier le caractère amphotère | III | n1 q4, n4 q5, n5, n6 q4, n9 q1, n11 q3 |
| pH ↔ [H₃O⁺] (log et 10^x, chiffres significatifs) | V | n2, 5571 q4, n8, n9, n11 |
| Expérimental : pH de solutions de HCl diluées ×10 pour tester la relation | VI | n8 (protocole, précautions, incertitude, Python) |
Python : aucune capacité numérique n'est rattachée à ce chapitre par le BO ; une question Python a quand même été mise (n8, traitement des mesures et quotient z, capacité transversale « Mesure et incertitudes »), programme exécuté par `verif_432.py`.

## Les 12 exercices (ordre du fichier = difficulté)
1. `nouveau-1` **Découverte - Acides, bases et couples** : nature, conjugués, demi-équations, piège H₂SO₄, l'eau amphotère.
2. `nouveau-2` **Découverte - Du pH à la concentration en ion oxonium** : calculs dans les deux sens, chiffres significatifs, facteurs 10 et 2 (figure : échelle complétée).
3. `nouveau-3` **Découverte - L'acide méthanoïque des fourmis** : Lewis, Δχ, ion méthanoate et charge (figure corrigé).
4. `nouveau-4` **Entraînement - Établir l'équation d'une réaction acide-base** : 4 réactions par addition de demi-équations, rôle de l'eau.
5. `5571` **Entraînement - Une amine et son ion ammonium** (conservé tel quel, Id inchangé).
6. `nouveau-5` **Entraînement - Reconnaître une espèce amphotère** : eau, ions phosphate, carbonate, double rôle de H₂PO₄⁻ (figure corrigé).
7. `nouveau-6` **Entraînement - Souffler dans du bleu de bromothymol** : identifier un transfert à partir d'observations + **expérience témoin** (figures énoncé + corrigé).
8. `nouveau-7` **Problème - Un ballon qui se gonfle tout seul** : équation, test à l'eau de chaux, réactif limitant, prise d'initiative (D ≈ 13 cm), quantités nécessaires (figure énoncé).
9. `nouveau-8` **Problème - Tester la relation entre pH et concentration** : **exercice expérimental et à documents** (protocole de dilution, précautions, tableau de mesures, incertitude-type, quotient z ≤ 2, **Python**, domaine de validité) (2 figures corrigé).
10. `nouveau-9` **Problème - L'acidification des océans** : 3 documents, amphotère, CO₂/carbonate, 10^ΔpH, encadrement 2100, esprit critique (figures énoncé + corrigé).
11. `nouveau-10` **Type bac - L'odeur du poisson** : documents, Lewis triméthylamine, équation, prise d'initiative (cuillère de vinaigre : 30 fois plus d'acide).
12. `nouveau-11` **Type bac - Acide lactique et effort physique** : documents santé, groupes caractéristiques, Lewis du lactate, HCO₃⁻ amphotère, acidose, bilan de matière (1,8 L de CO₂), rôle de la respiration (3 figures).
Chaque corrigé : méthode avec le POURQUOI, étapes détaillées, résultat encadré avec unité et chiffres significatifs, « Attention » ou « À retenir ».

## Figures (21 fichiers, 27 emplacements ; `figures/figures.py`)
- Conservées du pilote (revues) : `c_transfert`, `c_lewis_acide`, `c_lewis_amine`, `c_echelle_ph`, `ex_lewis_ethylamine`.
- Nouvelles, cours : `c_fumee`, `c_amphotere` (aussi fiche et corrigé n4), `c_dilution` (aussi corrigé n8).
- Nouvelles, exercices : `ex_n2_echelle`, `ex_n3_lewis`, `ex_n5_phosphates`, `ex_n6_bbt`, `ex_n6_zones`, `ex_n7_ballon`, `ex_n8_quotient`, `ex_n9_ocean`, `ex_n9_ph`, `ex_n10_lewis`, `ex_n11_sang`, `ex_n11_sang_cor`, `ex_n11_lactate`. Réponses en vert dans les corrigés ; énoncés sans la réponse.
- Détecteur de chevauchement : 0 erreur ; 1 tolérance écrite (`ex_n6_bbt`, faux positif expliqué ci-dessous). Largeurs ≤ 903 px. Chaque PNG regardé.

## Contrôles et relecture
- Captures téléphone regardées : cours (7 vues), fiche, corrigés des 12 exercices. Défauts trouvés et corrigés : équations longues coupées (acide lactique, triméthylamine, CH₃COOH + HCO₃⁻) → notations R–COOH / R₃N et équations sur deux lignes ; 2 lignes de code Python trop larges ; calculs alignés trop larges ; parenthèse isolée en début de ligne.
- Mesure Chrome 390 px (script temporaire, supprimé) : **0 formule qui défile**, aucune réduite sous 81 %.
- Relecture finale complète comme un élève : grandeurs définies, unités, chiffres significatifs, cohérence énoncé / figure / corrigé / solution.

## Remarques pour le coordinateur
1. **meta.json périmé** : `source_en_ligne/meta.json` date d'avant l'import du 03/11 (aucun exercice) ; le vérificateur signale alors « Id 5571 inconnu ». Contrôle fait sur une copie temporaire dont le meta.json contient 5571 (même titre) : OK. Le ré-export de `publier_lot.ps1` règle le problème.
2. Exercices ajoutés en `nouveau-1` à `nouveau-11` ; l'ordre du fichier suit la difficulté (5571 en 5ᵉ position).
3. À faire vérifier : valeurs « réalistes » choisies (10 mg de triméthylamine par portion, lactate 15 mmol/L après un sprint, pH 7,20, données océan 8,11 → 8,04) ; la question Python de n8, hors capacités du chapitre (choix assumé).

## Pièges utiles pour les 26 autres chapitres
- **Équations longues** : au-delà d'environ 30 caractères mhchem dans un encadré, elles défilent au téléphone sans que `verifier_notion` le signale. Écrire sur deux lignes (`&\ce{A + B} \\ &\quad \ce{-> C + D}` dans `aligned`/`array`) ou abréger (R–COOH, R₃N). `verif_432.py` recolle ces lignes avant de contrôler l'équilibre.
- `verif_432.py` est réutilisable : il extrait tous les `\ce{…}` contenant `=`, `->`, `<=>` et vérifie éléments + charges, et chaque addition `\begin{array}{rl}`.
- **Verrerie en TikZ** (bécher, fiole, pipette, sonde, afficheur, pissette, bouteille, tube, paille…) dans `PREAMBULE_EXTRA` de ce `figures.py`, réutilisable tel quel. Attention : dans la version « sans texte » du détecteur, les remplissages de ces « pics » disparaissent → faux positif si un liquide coloré contient des traits ; le tolérer avec une raison écrite.
- Code Python : lignes ≤ 36 caractères pour le téléphone.
- Ponctuation après une formule mise entre parenthèses : peut tomber seule en début de ligne → mettre l'équation en formule centrée.
- Pièges déjà connus : `{[\ce{H3O+}]} &= …` dans `aligned` ; tableaux de plus de 2 colonnes avec formules → listes ; chemfig sans `\chemmove` ; Lewis en disposition verticale.

## Complément du 2026-11-12
- 21 questions sans encadré « Méthode » complétées : controle_pedagogie conforme ; verif_432 juste ; affichage vérifié.
