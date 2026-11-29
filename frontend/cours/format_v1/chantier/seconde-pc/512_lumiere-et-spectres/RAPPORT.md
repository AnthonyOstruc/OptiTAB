# 512 — Lumière et spectres (Seconde, physique-chimie)

Notion 512, cours 514, fiche 452, contexte 57, thème 142 « Ondes et signaux ». Créée INACTIVE le 23/11 (creer_pc_seconde.py 14, simulation puis application), exportée.
GO PERMANENT du propriétaire : « fais chapitre par chapitre sans attendre mon go, même règle ».

Programme (Seconde 2019, « Vision et image », première partie) : propagation rectiligne de la lumière ; vitesse de la lumière
dans le vide et dans l’air ($3{,}00 \times 10^8$ m/s) ; lumière blanche, lumière colorée ; rayonnement monochromatique et longueur
d’onde dans le vide ou l’air (visible de 400 à 800 nm, UV, IR) ; spectres d’émission : spectre continu d’origine thermique
(s’enrichit vers le bleu quand la température augmente), spectres de raies (empreinte d’un élément chimique).
Pas de spectre d’absorption ni de loi de Wien (hors programme de Seconde).
Règles : un schéma dans chaque énoncé (sans la réponse) et dans chaque corrigé, plus un schéma pour chaque question qui en a
besoin ; couleurs des spectres calculées à partir de la longueur d’onde ; ombres et chambre noire tracées avec la propagation
rectiligne (Thalès) ; formules testées dans MathJax.

## État d’avancement
- [x] notion créée en base, dossier exporté, etat.json en_cours
- [x] figures/figures.py ; [x] compilation ; [x] relecture
- [x] cours_514.txt (≥ 14 000 car.)
- [x] fiche_452.txt
- [x] exercices : brouillon/e512a (1–4), e512b (5–8), e512c (9–12) → exercices.txt
- [x] figures/plan.json + alt
- [x] brouillon/v512_milieu.py → verif_512.py : TOUT EST JUSTE
- [x] pédagogie ; questions_sans_schema ; MathJax ; assembler
- [x] publie.sh seconde-pc chantier/seconde-pc/512_lumiere-et-spectres 512
- [x] controle_base (COURS=514) ; activer_pc.py 512 --appliquer
- [x] FILE_PC_SECONDE.md, mémoire, message au propriétaire (tableau)

## Plan
Cours : c_ombre (source ponctuelle, objet, ombre portée), c_visible (spectre visible 400–800 nm, UV, IR),
c_spectres (spectre continu, spectre de raies de l’hydrogène), c_corps_chaud (profils d’émission pour trois températures).
Exercices :
1. Découverte — L’ombre d’un ballon
2. Découverte — Visible, ultraviolet ou infrarouge ?
3. Découverte — Lumière blanche et lumières colorées
4. Entraînement — La lumière du Soleil et de la Lune
5. Entraînement — La couleur des étoiles
6. Entraînement — Identifier un gaz par son spectre
7. Entraînement — L’année-lumière
8. Problème — La chambre noire
9. Problème — Classer des rayonnements avec Python
10. Problème — Les couleurs d’un feu d’artifice
11. Type examen — Mesurer la distance Terre-Lune au laser
12. Type examen — La nébuleuse d’Orion

## Bilan (23/11 13 h 41)
En ligne et actif. 12 exos 6576–6587 (plan.json converti en Id). 37 schémas (4 cours, 12 énoncés, 21 corrigés ; ex6_cor2 mélange Hg + Na ajouté ; ombre/pénombre recalculées). verif_512 : 805 contrôles ; pédagogie : cours 14 112 car. ; MathJax : 457 formules, 0 erreur ; controle_base : 12 OK, cours 14 083 car., 4 images.
