# 515 — Signaux et capteurs (Seconde, physique-chimie)

Notion 515, cours 517, fiche 455, contexte 57, thème 142 « Ondes et signaux ». Créée INACTIVE le 23/11 (creer_pc_seconde.py 17,
simulation puis application), exportée. GO PERMANENT du propriétaire : « fais chapitre par chapitre sans attendre mon go, même règle ».

Programme (Seconde 2019) : loi des nœuds, loi des mailles (au plus deux mailles) ; mesure d’une tension et d’une intensité ;
caractéristique d’un dipôle, point de fonctionnement, modélisation U = f(I) ; loi d’Ohm ; capacité numérique (nuage de points et
modèle en Python) ; capteurs de la vie quotidienne, capteur résistif, courbe d’étalonnage ; microcontrôleur et capteur.
Hors programme : générateur réel U = E − rI (Première : la pile est donnée par sa courbe seulement), association de résistances
(l’ex. 11 Q5 passe par les lois des mailles et d’Ohm), diviseur de tension.

## État d’avancement
- [x] notion créée en base, dossier exporté, etat.json en_cours
- [x] figures/figures.py (48 schémas) ; [x] compilation ; [x] relecture à l’œil (2 passes)
- [x] cours_517.txt (14 338 car.) ; [x] fiche_455.txt
- [x] exercices : brouillon/e515a (1–4), e515b (5–8), e515c (9–12) → exercices.txt
- [x] figures/plan.json + alt
- [x] brouillon/v515_milieu.py → verif_515.py : TOUT EST JUSTE (1 251 contrôles)
- [x] pédagogie ; questions_sans_schema ; MathJax ; assembler
- [x] publie.sh ; controle_base (COURS=517) ; activer_pc.py 515 --appliquer
- [x] FILE_PC_SECONDE.md, mémoire, message au propriétaire (tableau)

## Bilan (23/11 15 h 12)
En ligne et actif. 12 exos 6613–6624 (plan.json converti en Id). 48 schémas (6 cours, 13 énoncés, 29 corrigés). Symboles
normalisés ; ampèremètre en série, voltmètre en dérivation ; courant sortant par la borne + ; flèches de tension en convention
récepteur (opposées au courant) et générateur (même sens) : la vérif contrôle ces sens dans le TikZ. Courbes calculées : lampes
U = aI + bI³, piles données par leur droite, CTN R25·exp(B(1/T − 1/298,15)), photorésistance R10·(E/10)^(−0,7).
Relecture : étiquettes déplacées (valeur de R contre le voltmètre, « lampe retirée » contre R2, I et I1 collés, titre des chaînes
recouvert) ; sens de parcours des mailles déplacé hors des étiquettes ; schémas ajoutés pour ex. 7 Q1 et ex. 9 Q2.
verif_515 : 1 251 contrôles ; cours 14 338 car. ; corrigé moyen 3 224 car. ; MathJax 818 formules, 0 erreur ; controle_base : 12 OK,
6 images au cours.
