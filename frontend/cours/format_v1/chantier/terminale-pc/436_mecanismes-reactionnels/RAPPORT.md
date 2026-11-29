# Rapport : notion 436, Mécanismes réactionnels (Terminale, physique-chimie)

## État
Prêt — rédigé par le coordinateur (effort high). `verif_436.py` : 100 contrôles, « TOUT EST JUSTE »
(8 mécanismes additionnés et comparés à leur équation, toutes les équations équilibrées en éléments et
en charges, Δχ, calculs, largeur des formules pour le téléphone). `verifier_notion.py --navigateur` : OK ;
`controle_apercu` : aucun problème ; captures téléphone regardées.

## Programme couvert (BO 2019, « Modélisation microscopique »)
Acte élémentaire, mécanisme, intermédiaire réactionnel ; établir l'équation à partir d'un mécanisme ;
sites donneurs et accepteurs (électronégativités, Δχ ≥ 0,4) ; flèches courbes et leur sens ; catalyseur
dans un mécanisme (consommé puis régénéré) ; chocs efficaces : influence de la concentration et de la
température (fréquence et efficacité).

## Exercices (12)
Découverte : lire un mécanisme (NO2 + CO) ; charges partielles (4 molécules) ; lire des flèches (HO⁻ + NH4⁺).
Entraînement : chocs, concentration et température (√T) ; flèches de deux actes acide-base ; chambres de
plomb (catalyseur ou intermédiaire) ; addition de HBr sur le propène.
Problème : hydratation de l'éthène ; catalyse par les ions du fer ; la cinétique départage deux mécanismes.
Type bac : chlore et couche d'ozone (masse d'ozone détruite) ; pot catalytique (mécanisme en surface).

## Figures (16, TikZ pur, `figures/figures.py`)
Bibliothèque de schémas de Lewis réutilisable (classe `Schema` : atomes, liaisons, doublets non liants,
charges entourées, δ, flèches courbes calculées) ; cycles catalytiques (`cycle`). Détecteur : 0 erreur.

## Pièges
- Le nom de style TikZ « at » est réservé : utiliser « atm ».
- Sens de courbure d'une flèche (`bend left` / négatif) : vérifier qu'elle ne passe pas sur un atome.
- Schéma large (réactifs + produits sur une ligne) = rétréci au téléphone : mettre les produits dessous.

## Refonte du 2026-11-11 (soir) : profondeur pédagogique
À la demande du propriétaire (corrigés devenus trop brefs à partir du 5e chapitre) : chaque question des
12 exercices a maintenant méthode + étapes détaillées + résultat, 15 erreurs fréquentes, 12 « à retenir » ;
une 5e question ajoutée aux exercices qui n'en avaient que 4 ; cours enrichi (mécanisme en trois actes, méthode
de repérage des sites, substitution résolue avec flèches, addition sur une double liaison, types de catalyse,
exemple chiffré sur la température) ; 3 nouvelles figures (c_sites, c_substitution, ex3_inverse_cor).
Contrôle `outils/controle_pedagogie.py` : conforme. verif_436 : 117 contrôles justes.
