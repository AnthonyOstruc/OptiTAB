# 511 — Émission et perception d’un son (Seconde, physique-chimie)

Notion 511, cours 513, fiche 451, contexte 57, thème 142 « Ondes et signaux ». Créée INACTIVE le 23/11 (creer_pc_seconde.py 13, simulation puis application), exportée.
GO PERMANENT du propriétaire : « fais chapitre par chapitre sans attendre mon go, même règle ».

Programme (Seconde 2019) : émission d’un son (objet qui vibre, caisse de résonance) ; propagation dans un milieu matériel,
pas dans le vide ; vitesse de propagation (air ≈ 340 m/s, eau ≈ 1 500 m/s, solides plus) ; signal périodique, période T,
fréquence f = 1/T ; hauteur ↔ fréquence ; timbre ↔ forme du signal ; domaines : infrasons < 20 Hz, audibles, ultrasons
> 20 kHz ; intensité sonore et niveau d’intensité sonore (dB, qualitatif) ; échelle des niveaux, dangers (85 dB, 120 dB) ;
mesurer une vitesse du son, une période ; microcontrôleur / Python pour produire un son.
Règles : un schéma dans chaque énoncé (sans la réponse) et dans chaque corrigé, plus un schéma pour chaque question qui en a
besoin ; oscillogrammes calculés (sinus et sommes de sinus), valeurs lisibles écrites dans l’énoncé (pas de mesure à la règle
sur téléphone) ; formules testées dans MathJax.

## État d’avancement
- [x] notion créée en base, dossier exporté, etat.json en_cours
- [x] figures/figures.py ; [x] compilation ; [x] relecture
- [x] cours_513.txt (≥ 14 000 car.)
- [x] fiche_451.txt
- [x] exercices : brouillon/e511a (1–4), e511b (5–8), e511c (9–12) → exercices.txt
- [x] figures/plan.json + alt
- [x] brouillon/v511_milieu.py → verif_511.py : TOUT EST JUSTE
- [x] pédagogie ; questions_sans_schema ; MathJax ; assembler
- [x] publie.sh seconde-pc chantier/seconde-pc/511_emission-et-perception-d-un-son 511
- [x] controle_base (COURS=513) ; activer_pc.py 511 --appliquer
- [x] FILE_PC_SECONDE.md, mémoire, message au propriétaire (tableau)

## Plan
Cours : c_emission (haut-parleur, compressions et dilatations), c_oscillo (période d’un signal sur un écran gradué),
c_hauteur_timbre (même note / timbres différents ; note plus aiguë), c_domaines (infrasons, audibles, ultrasons),
c_niveaux (échelle des niveaux d’intensité sonore et seuils).
Exercices :
1. Découverte — Le réveil sous la cloche à vide
2. Découverte — Le diapason et l’oscilloscope
3. Découverte — Infrasons, sons audibles, ultrasons
4. Entraînement — Mesurer la vitesse du son
5. Entraînement — À quelle distance est l’orage ?
6. Entraînement — Hauteur et timbre
7. Entraînement — Niveau sonore et protection auditive
8. Problème — Le sonar d’un bateau
9. Problème — Les notes de musique avec Python
10. Problème — L’écholocation de la chauve-souris
11. Type examen — Le diapason et sa caisse de résonance
12. Type examen — Un concert en plein air

## Bilan (23/11 13 h 15)
En ligne et actif (thème 142 « Ondes et signaux » activé avec la notion). 12 exos 6564–6575 (plan.json converti en Id). 40 schémas (5 cours, 12 énoncés, 23 corrigés, dont ex6_cor2 et ex11_cor3 ajoutés pour les questions de timbre et d’émission). verif_511 : 1036 contrôles ; pédagogie : cours 14 607 car., corrigé moyen 3 164 car. ; MathJax : 687 formules, 0 erreur ; controle_base : 12 OK, cours 14 566 car., 5 images.
