# 510 — Le principe d’inertie (Seconde, physique-chimie)

Notion 510, cours 512, fiche 450, contexte 57, thème 141. Créée INACTIVE le 23/11 (creer_pc_seconde.py 12, simulation puis application), exportée.
GO PERMANENT du propriétaire, confirmé le 23/11 après-midi : « fais chapitre par chapitre sans attendre mon go, même règle ».

Programme (Seconde 2019) : modèle du point matériel ; principe d’inertie (forces qui se compensent ⇔ immobilité ou
mouvement rectiligne uniforme, dans un référentiel terrestre) ; contraposée ; somme de forces ; variation du vecteur
vitesse Δv = v(i+1) − v(i) de même direction et même sens que la somme des forces ; chute libre à une dimension ;
Python : relation approchée entre Δv et la somme des forces.
Règles : un schéma dans chaque énoncé (sans la réponse) et dans chaque corrigé, plus un schéma pour chaque question
qui en a besoin ; forces depuis leur point d’application, à l’échelle, une couleur par force ; Δv construit à partir
de v(i) et v(i+1) tracés depuis le même point ; formules testées dans MathJax.

## État d’avancement
- [x] notion créée en base, dossier exporté, etat.json en_cours
- [x] figures/figures.py ; [x] compilation ; [x] relecture
- [x] cours_512.txt (≥ 14 000 car.)
- [x] fiche_450.txt
- [x] exercices : brouillon/e510a (1–4), e510b (5–8), e510c (9–12) → exercices.txt
- [x] figures/plan.json + alt
- [x] brouillon/v510_milieu.py → verif_510.py : TOUT EST JUSTE
- [x] pédagogie ; larges ; MathJax ; assembler
- [x] publie.sh seconde-pc chantier/seconde-pc/510_le-principe-d-inertie 510
- [x] controle_base (COURS=512) ; activer_pc.py 510 --appliquer
- [x] FILE_PC_SECONDE.md, mémoire, message au propriétaire (tableau)

## Plan
Cours : c_somme (somme de deux forces), c_inertie (palet en mouvement rectiligne uniforme, P et R qui se compensent),
c_deltav (construction de Δv pour une balle lancée), c_chute (chute libre : vecteurs vitesse croissants, Δv constant, P).
Exercices :
1. Découverte — Les forces se compensent-elles ? (3 situations, forces données)
2. Découverte — Le palet sur coussin d’air
3. Découverte — Une sonde dans l’espace lointain
4. Entraînement — Une péniche tirée par deux remorqueurs (somme de forces)
5. Entraînement — La variation du vecteur vitesse (balle lancée)
6. Entraînement — La chute libre verticale
7. Entraînement — Le parachutiste (graphique v(t))
8. Problème — L’ascenseur (trois phases)
9. Problème — La variation de vitesse avec Python
10. Problème — La voiture dans un rond-point
11. Type examen — Une balle lancée sur la Lune
12. Type examen — La voiture sur l’autoroute

## Bilan (23/11 12 h 46)
En ligne et actif. 12 exos 6552–6563 (plan.json converti en Id). 46 schémas (4 cours, 12 énoncés, 30 corrigés) ; 6 schémas de corrigé ajoutés après questions_sans_schema.py (ex1_cor2, ex5_cor2, ex8_cor3, ex8_cor4, ex10_cor3, ex11_cor4). verif_510 : 1507 contrôles ; pédagogie : corrigé moyen 4 006 car. ; MathJax : 998 formules, 0 erreur ; controle_base : 12 OK, cours 15 184 car., 4 images.
