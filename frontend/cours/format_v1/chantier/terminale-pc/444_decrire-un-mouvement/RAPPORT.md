# Rapport : notion 444, Décrire un mouvement (Terminale, physique-chimie)

## État
Prêt — rédigé par le coordinateur (effort high). `verif_444.py` : 567 contrôles justes (dérivées par sympy,
tous les calculs refaits, données des chronophotographies recalculées, programmes exécutés : celui à compléter
et le tracé matplotlib du cours, sans écran, avec contrôle que les accélérations pointent vers le centre ;
largeur des formules centrées et en ligne). verifier_notion : OK ; controle_apercu : aucun problème ; captures
regardées. Une incohérence d'arrondi corrigée (8,77/9,81).

## Programme couvert (BO 2019, « Décrire un mouvement »)
Vecteurs position, vitesse (dérivée), accélération (dérivée) ; coordonnées cartésiennes ; repère de Frenet,
a = dv/dt u_t + v²/R u_n ; caractérisation de l'accélération : rectiligne, uniforme, uniformément accéléré,
circulaire, circulaire uniforme ; exploitation d'une chronophotographie ou d'une vidéo (exercices 2, 6, 8, 11) ;
capacité numérique : représenter des vecteurs accélération avec Python (cours + exercice 8) ; capacité
mathématique : dériver une fonction.

## Exercices (12)
Découverte : dériver ; trois chronophotographies ; chaises volantes. Entraînement : sprinteur (v(t), pente,
aire) ; distance d'arrêt ; chute filmée (vitesses et accélération approchées) ; ISS. Problème : accélération
d'un lancer en Python ; centrifugeuse (Frenet, a_t et a_n) ; looping. Type bac : démarrage d'un scooter
(vidéo) ; TGV dans les courbes.

## Figures : 15
Positions calculées à partir des lois horaires. Fonction `frenet` réutilisable (446, 447) : étiquettes
décalées perpendiculairement aux vecteurs pour ne jamais être posées sur un trait.

## Refonte du 2026-11-11 (soir) — profondeur pédagogique au niveau du 432
- Cours enrichi (14,2 k au lieu de 7,1 k) : référentiel, vitesse moyenne → instantanée, exemples résolus
  (vitesse à partir des équations horaires, chronophotographie chiffrée, freinage d'un train par
  v² − v0² = 2a(x − x0) démontrée, virage avec a_t et a_n, mouvement de la Lune), méthode « identifier
  un mouvement », lecture pente/aire, démonstration de l'accélération centripète par les coordonnées,
  accélération en « g ».
- Exercices : chaque question = méthode + étape(s) + résultat ; ~100 étapes (7 avant) ; 12 questions
  ajoutées ; corrigé moyen ≥ 3 000 caractères.
- verif_444 : 964 contrôles justes ; aperçu : aucun problème. Piège : heredoc + Python → « \t » de
  \times devenu tabulation (corrigé, scan des caractères de contrôle ajouté à la routine).

## 2026-11-12 — correctif de mise en page
- Encadré « À retenir » replacé à la fin des corrigés auxquels une question avait été ajoutée (outils/retenir_a_la_fin.py) ; contrôles relancés, conformes.
