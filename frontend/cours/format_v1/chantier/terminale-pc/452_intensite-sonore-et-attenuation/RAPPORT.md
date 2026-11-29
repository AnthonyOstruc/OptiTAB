# Rapport : notion 452, Intensité sonore et atténuation (Terminale, physique-chimie)

## État
Prêt — rédigé par le coordinateur (effort high). `verif_452.py` : 415 contrôles justes (intensités, niveaux
en dB, addition de sources, atténuations géométrique et par absorption, durées d'exposition, sirène, concert ;
programme du cours exécuté et sortie comparée ; programme à compléter exécuté). verifier_notion : OK ;
controle_apercu : aucun problème ; captures regardées.

## Programme couvert (BO 2019, « Caractériser les phénomènes ondulatoires »)
Intensité sonore, source ponctuelle ; niveau d'intensité sonore L = 10 log(I/I0), échelle logarithmique,
addition des intensités ; atténuation (dB), géométrique et par absorption ; mesure d'une atténuation au
sonomètre ; risques auditifs et protections.

## Exercices (12)
Découverte : des watts aux décibels ; deux scooters ; le haut-parleur. Entraînement : s'éloigner du chantier ;
bouchons au concert ; tester un panneau isolant ; deux machines. Problème : distance en Python ; mur anti-bruit ;
sirène d'alerte. Type bac : casque à réduction de bruit ; concert en plein air.

## Figures : 9
c_spheres (cours + ex. 3), c_echelle (cours + fiche), c_attenuation, ex4_cor, ex6_dispositif, ex8_cor,
ex9_cor, ex10_cor, ex12_cor.

## 2026-11-12 — refonte « profondeur pédagogique »
- Cours 453 réécrit (14,0 k caractères, 12 méthodes/exemples) : démonstration de I = P/(4πr²), haut-parleur de 1 W, limites de l’oreille, méthode I ↔ L, niveaux usuels, pourquoi « déci-bel », deux sources différentes, perception, salle de classe, démonstration de l’atténuation géométrique, absorption proportionnelle à l’épaisseur, atténuations successives, puissance d’une source à partir d’une mesure, Python inchangé, durée d’exposition, partie V « Mesurer un niveau sonore » (sonomètre, dBA, bruit de fond).
- Exercices 6053–6064 réécrits : chaque question = méthode + étape(s) + résultat ; deux questions ajoutées par exercice en moyenne ; 127 étapes, 18 « attention », 12 « à retenir » (placés en fin de corrigé).
- Contrôles : verif_452 1 131 contrôles, controle_pedagogie conforme, verifier_notion --navigateur sans problème, captures mobiles relues.
