# Rapport : notion 451, Transferts thermiques et bilans (Terminale, physique-chimie)

## État
Prêt — rédigé par le coordinateur (effort high). `verif_451.py` : 466 contrôles justes (flux, résistances
thermiques en série, loi de Newton et constante de temps, Stefan-Boltzmann, bilan radiatif de la Terre, albédo,
modèle à une couche, bouteille isotherme ; programme du cours exécuté et sortie comparée ; programme à compléter
exécuté). verifier_notion : OK ; controle_apercu : aucun problème ; captures regardées.

## Programme couvert (BO 2019, « Effectuer des bilans d'énergie sur un système »)
Modes de transfert thermique ; flux thermique, résistance thermique (expression fournie), parois en série ;
loi phénoménologique de Newton, équation différentielle, solution exponentielle, constante de temps, méthode
d'Euler en Python ; loi de Stefan-Boltzmann, bilan radiatif de la Terre, albédo, effet de serre (qualitatif +
modèle à une couche en type bac).

## Exercices (12)
Découverte : modes de transfert ; flux et énergie ; mur en briques. Entraînement : isoler le mur ; le thé
refroidit (équation différentielle) ; lire une courbe (tangente à l'origine) ; rayonnement du corps humain.
Problème : méthode d'Euler ; température de la Terre ; chauffage d'une maison. Type bac : albédo et effet de
serre ; bouteille isotherme.

## Figures : 11
c_modes (cours + ex. 1), c_paroi, ex4_paroi, ex4_cor, c_newton (cours + fiche), ex6_courbe, ex6_cor, c_terre
(cours + ex. 9), ex9_disque, ex12_thermos, ex12_cor.

## 2026-11-12 — refonte « profondeur pédagogique »
- Cours 452 réécrit (14,4 k caractères, 11 méthodes/exemples) : méthode pour reconnaître le mode de transfert, conductivités usuelles, carrelage froid, sens des transferts, analogie électrique, méthode de calcul des pertes, bois ou béton, régime permanent, résolution de l’équation différentielle, lecture de τ, tasse de café, Python inchangé, du Soleil à la constante solaire (Stefan-Boltzmann), méthode du bilan radiatif, effet de serre renforcé.
- Exercices 6041–6052 réécrits : chaque question = méthode + étape(s) + résultat ; questions ajoutées dans 11 exercices ; 110 étapes environ, 20 « attention », 12 « à retenir ».
- Figure c_newton : étiquette T_ext déplacée (elle touchait la courbe).
- Contrôles : verif_451 990 contrôles, controle_pedagogie conforme, verifier_notion --navigateur sans problème, captures mobiles relues.
