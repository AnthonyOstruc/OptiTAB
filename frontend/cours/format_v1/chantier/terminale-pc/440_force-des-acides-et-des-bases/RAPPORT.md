# Rapport : notion 440, Force des acides et des bases (Terminale, physique-chimie)

## État
Prêt — rédigé par le coordinateur (effort high). `verif_440.py` : toutes les valeurs du texte recalculées
(pH, Ka, pKa et incertitude, équation du second degré, fractions, tampon, titrage simulé, glycine),
équations équilibrées, 6 blocs Python contrôlés (≤ 36 caractères, programmes exécutés, y compris ceux à
compléter avec la ligne du corrigé), largeur des formules. verifier_notion : OK ; controle_apercu : aucun
problème ; captures téléphone regardées (deux passages de l'exercice 5 remis en formule centrée,
diagrammes de prédominance resserrés). Relecture complète comme un élève.

## Programme couvert (BO 2019, partie B « Comparer la force des acides et des bases »)
Ke et KA associés à leurs équations ; estimer KA par une mesure de pH ; acides et bases forts (réaction
quasi totale, pH = −log c, pH = 14 + log c) ; composition d'une solution d'acide fort ou faible ; comparer
les forces ; mesurer un pH pour conclure fort/faible ; solutions courantes (HCl, HNO3, CH3COOH, soude,
NH3) ; capacité numérique : taux d'avancement (cours + exercice 8) ; capacité mathématique : second degré
(exercices 5 et 8) ; prédominance et distribution, indicateurs colorés, acides α-aminés ; capacité
numérique : tracer le diagramme de distribution (cours + exercice 10) ; solution tampon.

## Exercices (12)
Découverte : produit ionique (eau à 37 °C) ; acide fort ou faible (mesures de pH) ; NH4+/NH3.
Entraînement : pKa de l'acide benzoïque (protocole + incertitude) ; acide chloroéthanoïque (second degré) ;
chlore des piscines (document de distribution) ; choix d'un indicateur (titrage de l'ammoniac simulé).
Problème : dilution d'un acide faible en Python ; préparer une solution tampon ; diagramme de distribution
en Python (acide lactique). Type bac : pH du sang ; glycine.

## Figures : 12
Données et courbes calculées dans `figures/acides_440.py` (source unique, lue par verif_440.py). Fonction
`predominance` réutilisable. Diagrammes de distribution : axes décalés (AXES_BAS) pour que les paliers à 0 %
et 100 % ne se confondent pas avec un axe ; étiquette « pH » décalée de 4 pt (sinon le détecteur voit la
flèche sous le texte).

## Refonte du 2026-11-11 (soir) — profondeur pédagogique au niveau du 432
- Cours enrichi (14,9 k au lieu de 10,3 k) : démonstrations (pH de l'eau pure, pH d'une base forte,
  relation pH/pKA, K = KA1/KA2), exemple résolu de dilution d'un acide fort, limites du modèle,
  constante d'une réaction acide-base (CH3COOH + NH3 : K ≈ 2,5 × 10^4), exemple résolu des proportions à
  un pH donné (9 % à pKA + 1), exemple résolu tampon ammoniacal (8,9 → 9,0), schéma c_virage (BBT).
- Exercices : chaque question = méthode + étape(s) + résultat ; 85 étapes, 15 « attention »,
  corrigé moyen ≥ 3 000 caractères (1 879 avant) ; 6 figures dans les corrigés.
- verif_440 : 281 contrôles justes ; controle_apercu : aucun problème.
