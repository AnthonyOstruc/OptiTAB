# Rapport : notion 441, Électrolyse et stockage de l'énergie (Terminale, physique-chimie)

## État
Prêt — rédigé par le coordinateur (effort high). `verif_441.py` : 653 contrôles justes, dont 55 équations
(\ce) vérifiées en éléments et en charges, tous les calculs refaits (charges, quantités, masses, volumes,
durées, énergies, rendements), programmes exécutés (y compris celui à compléter, avec les lignes du corrigé),
largeur des formules centrées ET des formules en ligne (nouveau contrôle : au-delà de ~28 caractères
visibles, MathJax les rétrécit sur téléphone). verifier_notion : OK ; controle_apercu : aucun problème ;
captures téléphone regardées. Relecture complète comme un élève.

## Programme couvert (BO 2019, partie C « Forcer le sens d'évolution d'un système »)
Passage forcé d'un courant (Qr s'éloigne de K) ; constitution et fonctionnement d'un électrolyseur (anode
borne +, cathode borne −, électrons dans les fils, ions dans l'électrolyte) ; modéliser les transferts
d'électrons par des demi-équations à partir d'observations ; identifier les produits (tests) ; relier durée,
intensité et quantités de matière (cours avec programme Python, exercices 3 à 12) ; stockage et conversion
d'énergie chimique : piles, accumulateurs, dihydrogène, organismes chlorophylliens, enjeux sociétaux.

## Exercices (12)
Découverte : spontanée ou forcée ; électrolyse de CuCl2 ; argenture (Q, n, m). Entraînement : cuivrer une
médaille ; électrolyse de l'eau (mesures, écart relatif) ; accumulateur au plomb ; électrozingage (rendement
faradique). Problème : argenture en Python ; affinage du cuivre ; aluminium (Hall-Héroult, CO2, recyclage).
Type bac : dihydrogène vert (chaîne de rendements) ; recharge d'une voiture électrique (Li-ion, cellules en série).

## Figures : 12
Données dans `figures/elec_441.py`. Fonction `electrolyseur` réutilisable (flèches d'électrons côté
intérieur des fils, noms d'électrodes au-dessus de la paroi), `eau`, `panneau` (accumulateur).

## Refonte du 2026-11-11 (soir) — profondeur pédagogique au niveau du 432
- Cours enrichi (14,2 k au lieu de 9,3 k) : schéma c_force (spontané / forcé), exemple résolu « montrer
  qu'une électrolyse est forcée » (Qr = 0,25 ≫ K), exemple résolu électrolyse de l'iodure de zinc,
  exemple résolu durée pour 1,0 L de H2 (67 min), attention unités/électrons, rendement faradique chiffré,
  démonstration du rapport des volumes H2/O2, électrolyses industrielles, énergie d'une batterie de
  téléphone (15 Wh), exemple résolu rendement d'une batterie et de la chaîne hydrogène.
- Exercices : chaque question = méthode + étape(s) + résultat ; 93 étapes, 22 « attention », 13 « à retenir »,
  corrigé moyen ≥ 3 000 caractères (1 575 avant) ; question 4 ajoutée au 5921 ; 2 figures nouvelles dans les
  corrigés (ex5_eau_cor, ex12_liion_cor : recharge).
- verif_441 : 928 contrôles justes ; controle_apercu : aucun problème.

## 2026-11-12 — correctif de mise en page
- Encadré « À retenir » replacé à la fin des corrigés auxquels une question avait été ajoutée (outils/retenir_a_la_fin.py) ; contrôles relancés, conformes.
