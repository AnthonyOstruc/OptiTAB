# Rapport : notion 446, Mouvement dans un champ uniforme (Terminale, physique-chimie)

## État
Prêt — rédigé par le coordinateur (effort high). `verif_446.py` : 529 contrôles justes (équations horaires et
trajectoire vérifiées par sympy, tous les calculs refaits, programmes exécutés : affichage du cours comparé et
programme à compléter exécuté avec matplotlib sans écran, largeur des formules centrées et en ligne).
verifier_notion : OK ; controle_apercu : aucun problème ; captures regardées. Le vérificateur a corrigé un
numéro de ligne dans l'énoncé de l'exercice 8.

## Programme couvert (BO 2019, « Mouvement dans un champ uniforme »)
Mouvement plan ; équations horaires ; équation de la trajectoire ; champ d'un condensateur plan E = U/d
(influence de U et d) ; particule chargée dans un champ électrique (accélération, déviation) ; principe de
l'accélérateur linéaire ; conservation de l'énergie mécanique et théorème de l'énergie cinétique ; capacité
numérique : évolution des énergies avec Python (cours + exercice 8, données expérimentales) ; capacités
mathématiques : primitives, représentation paramétrique.

## Exercices (12)
Découverte : chute libre verticale ; condensateur plan ; bille qui quitte la table. Entraînement : énergies
d'une balle ; accélérer un électron ; lancer du poids ; déviation d'un faisceau d'électrons. Problème : énergies
d'un volant de badminton en Python ; tir au basket ; accélérateur linéaire. Type bac : service au tennis ;
gouttelette de Millikan.

## Figures : 11
Trajectoires calculées. Fonction `condensateur` (plaques, champ, déviation, gouttelette).

## 2026-11-11 — refonte « profondeur pédagogique »
- Cours 447 réécrit (14,6 k caractères, 10 méthodes/exemples) : équations horaires pas à pas, erreur sur les conditions initiales, exemple résolu chiffré (ballon : sommet, portée), portée maximale à 45° (nouvelle figure c_portee), condensateur avec ordres de grandeur, méthode générale, électron accéléré (équations horaires) et dévié (exemple chiffré), accélérateur (figure ex10_accel dans le cours, v ∝ √n), théorème de l’énergie cinétique, méthode « énergie ou équations horaires ? », programme Python inchangé.
- Exercices 5981–5992 réécrits : chaque question = méthode + étape(s) + résultat ; une question ajoutée par exercice (mi-hauteur, proton, vitesse d’impact, frottements à la descente, durée du trajet de l’électron, vitesse de la boule, tension maximale, volant sans frottement, durée du tir, v ∝ √n, vitesse minimale au filet, tension doublée chez Millikan) ; 115 étapes, 13 « attention », 12 « à retenir ».
- Figures nouvelles de corrigé : ex3_cor, ex7_cor, ex9_cor, ex11_cor, ex12_cor (7 figures dans les corrigés).
- Contrôles : verif_446 1 155 contrôles (dont sympy et programmes exécutés, chaque question complète), controle_pedagogie conforme, verifier_notion --navigateur sans problème, captures mobiles relues.
