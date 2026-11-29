# 503 — Compter les entités : la mole (Seconde, physique-chimie)

Notion 503, cours 505, fiche 443, contexte 57, thème 140. Créée INACTIVE le 23/11 (creer_pc_seconde.py 5), exportée.
GO PERMANENT du propriétaire (23/11) : enchaîner tout le programme sans attendre.

## État d’avancement (à tenir à jour : c’est ici que l’on reprend après une coupure)
- [x] notion créée en base, dossier exporté, etat.json en_cours
- [x] figures : 28 compilées et relues à l’œil (23/11)
- [x] cours_505.txt (14 052 car., 4 figures : c_masse_eau, c_paquets, c_chaine, c_une_mole)
- [x] fiche_443.txt (IMAGE_1 = c_chaine)
- [x] exercices.txt assemblé puis enrichi (brouillon/enrichir.py) : exercices.txt est la version de référence, ne plus reconcaténer les brouillons
- [x] figures/plan.json + alt
- [x] verif_503.py : TOUT EST JUSTE (formules coupées : brouillon/couper.py)
- [x] pédagogie conforme (corrigé moyen 3015) ; formules au format téléphone
- [x] publié le 23/11 08 h 57 (exercices 6465–6476)
- [x] controle_base OK ; ACTIVÉ le 23/11 08 h 57
- [x] FILE_PC_SECONDE.md, mémoire, message : CHAPITRE TERMINÉ

## Plan (programme 2019 : masse d’une entité, nombre d’entités, quantité de matière, nombre d’Avogadro ;
la masse molaire n’est vue qu’en Première, on ne l’utilise pas)
Masses des atomes (données) = masse atomique moyenne × 1,66e-27 kg : H 1,67e-27 ; C 1,99e-26 ; N 2,33e-26 ;
O 2,66e-26 ; Na 3,82e-26 ; Al 4,48e-26 ; S 5,32e-26 ; Cl 5,89e-26 ; Ca 6,66e-26 ; Fe 9,27e-26 ; Cu 1,06e-25 ;
Au 3,27e-25 kg. N_A = 6,02e23 mol⁻¹.
Cours : I. Masse d’une entité (eau 2,99e-26 kg) ; II. Nombre d’entités N = m / m_entité (1,0 L d’eau : 3,34e25) ;
III. La mole, N_A, n = N / N_A (55,5 mol) ; figure « paquets » (douzaine, ramette, mole) ;
IV. Chaîne m → N → n et retour (2,0 mol de carbone : 24 g) ; figure de la chaîne ;
V. Une mole de carbone 12,0 g, d’eau 18,0 g, de soufre 32,0 g (figure) ; VI. Python.
Exercices : 1 masses de CO₂ et CH₄ ; 2 la mole, un paquet (2,0 mol ↔ 1,20e24 ; 3,01e23 ↔ 0,500 mol) ;
3 clou de fer 5,6 g (0,100 mol) ; 4 morceau de sucre C₁₂H₂₂O₁₁ 5,7 g ; 5 masse de 0,25 mol de cuivre (16 g) ;
6 10 g de fer contre 10 g d’aluminium ; 7 bouteille de dioxygène 2,0 kg ; 8 sel NaCl 6,0 g ;
9 Python éthanol 10 g (0,217 mol) ; 10 comprimé de paracétamol C₈H₉NO₂ 500 mg ; 11 TE bague en or 3,0 g ;
12 TE craie CaCO₃ 10 g (0,100 mol).
