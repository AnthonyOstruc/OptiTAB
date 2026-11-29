# 513 — Réfraction et dispersion (Seconde, physique-chimie)

Notion 513, cours 515, fiche 453, contexte 57, thème 142 « Ondes et signaux ». Créée INACTIVE le 23/11 (creer_pc_seconde.py 15, simulation puis application), exportée.
GO PERMANENT du propriétaire : « fais chapitre par chapitre sans attendre mon go, même règle ».

Programme (Seconde 2019) : lois de Snell-Descartes pour la réflexion et la réfraction ; indice optique $n = \dfrac{c}{v}$ ;
tester la loi de la réfraction à partir de mesures et déterminer un indice ; dispersion de la lumière blanche par un prisme
(l’indice dépend de la longueur d’onde), description qualitative. Pas de réflexion totale (hors programme de Seconde).
Règles : un schéma dans chaque énoncé (sans la réponse) et dans chaque corrigé, plus un schéma pour chaque question qui en a
besoin ; tous les rayons tracés avec les angles calculés par $n_1 \sin i_1 = n_2 \sin i_2$ (angles mesurés à partir de la
normale) ; dispersion calculée avec une loi de Cauchy ; formules testées dans MathJax.

## État d’avancement
- [x] notion créée en base, dossier exporté, etat.json en_cours
- [x] figures/figures.py ; [x] compilation ; [x] relecture
- [x] cours_515.txt (≥ 14 000 car.)
- [x] fiche_453.txt
- [x] exercices : brouillon/e513a (1–4), e513b (5–8), e513c (9–12) → exercices.txt
- [x] figures/plan.json + alt
- [x] brouillon/v513_milieu.py → verif_513.py : TOUT EST JUSTE
- [x] pédagogie ; questions_sans_schema ; MathJax ; assembler
- [x] publie.sh seconde-pc chantier/seconde-pc/513_refraction-et-dispersion 513
- [x] controle_base (COURS=515) ; activer_pc.py 513 --appliquer
- [x] FILE_PC_SECONDE.md, mémoire, message au propriétaire (tableau)

## Plan
Cours : c_lois (réflexion et réfraction air → eau, i1 = 50°), c_droite (sin i2 en fonction de sin i1),
c_prisme (dispersion de la lumière blanche par un prisme, angles calculés), c_indice (indice du verre selon λ).
Exercices :
1. Découverte — Le rayon réfléchi par un miroir
2. Découverte — Le vocabulaire de la réfraction
3. Découverte — Indice et vitesse de la lumière
4. Entraînement — De l’air vers l’eau
5. Entraînement — L’indice d’un bloc de plexiglas
6. Entraînement — De l’eau vers l’air
7. Entraînement — Tester la loi de la réfraction
8. Problème — Le prisme et les couleurs
9. Problème — Des angles de réfraction avec Python
10. Problème — Le poisson et le pêcheur
11. Type examen — La goutte de pluie et l’arc-en-ciel
12. Type examen — L’aquarium

## Bilan (23/11 14 h 06)
En ligne et actif. 12 exos 6588–6599 (plan.json converti en Id). 33 schémas (4 cours, 12 énoncés, 17 corrigés ; périscope corrigé : deux miroirs « \ » parallèles ; ex7_cor2 ajouté pour la face courbe). verif_513 : 909 contrôles (chaque angle de réfraction, sens de dispersion du prisme, point de réfraction du poisson, programmes) ; pédagogie : cours 14 028 car. ; MathJax : 538 formules, 0 erreur ; controle_base : 12 OK, 4 images au cours.
