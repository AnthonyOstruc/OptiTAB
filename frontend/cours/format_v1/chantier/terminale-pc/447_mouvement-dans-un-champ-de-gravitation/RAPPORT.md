# Rapport : notion 447, Mouvement dans un champ de gravitation (Terminale, physique-chimie)

## État
Prêt — rédigé par le coordinateur (effort high). `verif_447.py` : 406 contrôles justes (troisième loi établie
par sympy, tous les calculs refaits, positions de l'exercice 10 recalculées par l'équation de Kepler,
programmes exécutés dont celui à compléter, lignes de code ≤ 36 caractères, largeur des formules). Valeurs
intermédiaires des calculs découpés (2,93e37 ; 1,47e17 ; 3,26e22 ; 5,06e-2) vérifiées. verifier_notion : OK ;
controle_apercu : aucun problème. Arrondis corrigés par le vérificateur : rayon géostationnaire 42 100 km
(avec les données, 42 150 km), Europe 6,72e5 km, huitième planète 0,0846 UA.

## Programme couvert (BO 2019, « Mouvement dans un champ de gravitation »)
Vitesse et accélération en orbite circulaire (mouvement uniforme, v = √(GM/r)) ; lois de Kepler ; troisième loi
établie et exploitée (masse d'un astre) ; période ; satellite géostationnaire ; capacité numérique : tester
les deuxième et troisième lois de Kepler avec Python (cours, exercices 8 et 10).

## Exercices (12)
Découverte : Terre-Lune ; orbite basse ; comète (lois 1 et 2). Entraînement : géostationnaire ; peser Jupiter ;
comète de Halley ; satellites GPS. Problème : troisième loi en Python ; lunes de Mars ; deuxième loi en Python
(aires). Type bac : Hubble ; TRAPPIST-1.

## Figures : 5
Ellipses calculées par l'équation de Kepler (secteurs d'aires réellement égales).

## 2026-11-11 — refonte « profondeur pédagogique »
- Cours 448 réécrit (14,1 k caractères, 12 méthodes/exemples) : champ terrestre au sol et à 400 km, poids = gravitation, boulet de Newton, démonstration de v et T pas à pas, « plus loin, plus lent » (nouvelle figure c_vitesse_rayon), Lune, ISS en exemple résolu, comparaison par rapport, impesanteur, méthode générale, ellipse, Terre au périhélie/aphélie, troisième loi démontrée, « peser » le Soleil, unités de la Terre, Python inchangé, géostationnaire (nouvelle figure c_geostationnaire), méthode « rayon d’une orbite », orbite basse ou haute.
- Exercices 5993–6004 réécrits : chaque question = méthode + étape(s) + résultat ; une question ajoutée par exercice ; 102 étapes, 22 « attention », 12 « à retenir ».
- Figures nouvelles de corrigé : ex1_cor, ex7_cor, ex9_cor, ex12_cor (+ c_geostationnaire et c_vitesse_rayon réutilisées) : 7 figures dans les corrigés.
- Contrôles : verif_447 925 contrôles, controle_pedagogie conforme, verifier_notion --navigateur sans problème, captures mobiles relues.
