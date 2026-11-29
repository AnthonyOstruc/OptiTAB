# 501 — Le modèle de l’atome (Seconde, physique-chimie)

Notion 501, cours 503, fiche 441, contexte 57, thème 140. Notion créée INACTIVE le 20/11 (creer_pc_seconde.py 3),
exportée avec exporter.py 501. GO du propriétaire : « commence le chapitre 3 ».

## État d’avancement (à tenir à jour : c’est ici que l’on reprend après une coupure)
- [x] notion créée en base, dossier exporté
- [x] figures/figures.py : 28 figures compilées sans refus et relues à l’œil (23/11)
- [x] cours_503.txt écrit (14 538 car., 4 figures : c_atome, c_tailles, c_couches, c_tableau)
- [x] fiche_441.txt (IMAGE_1 = c_couches)
- [x] exercices.txt assemblé (12 exos, depuis brouillon/e501a, b, c)
- [x] figures/plan.json + alt
- [x] verif_501.py (milieu : brouillon/v501_milieu.py) : TOUT EST JUSTE, 1533 contrôles
- [x] controle_pedagogie conforme (corrigé moyen 3134, cours 14538) ; coupe_formules : 0
- [x] publié le 23/11 08 h 07 (exercices 6437–6448)
- [x] controle_base OK (12 × 2 images, 5 EF ; cours 4 images) ; ACTIVÉ le 23/11 08 h 08
- [x] FILE_PC_SECONDE.md, mémoire, compte rendu : CHAPITRE TERMINÉ

## Plan (programme officiel 2019, enseignement commun de Seconde)
Cours : I. Constitution de l’atome (noyau : protons + neutrons ; électrons ; charges et masses ; neutralité ;
écriture conventionnelle A Z X ; exemple Na 23/11) — figure c_atome (carbone 12, échelle non respectée).
II. Masse et taille (masse ≈ celle du noyau, exemple carbone 12 ; atome ~1e-10 m, noyau ~1e-15 m, rapport 1e5,
structure lacunaire, Rutherford) — figure c_tailles (échelle des longueurs).
III. Élément chimique (Z ; isotopes 12C 13C 14C ; un ion garde son Z).
IV. Cortège électronique (1s 2s 2p 3s 3p, capacités 2 et 6, Z ≤ 18 ; exemples O et Na ; électrons de valence)
— figure c_couches (sodium).
V. Tableau périodique (période = n de la dernière couche ; colonnes 1, 2, 13 à 18 ; familles alcalins, halogènes,
gaz nobles ; H n’est pas un alcalin) — figure c_tableau (Z 1 à 18).
VI. Python : configuration électronique à partir de Z (exemple Z = 17 → 1s2 2s2 2p6 3s2 3p5).
Données : m_nucléon = 1,67e-27 kg, m_e = 9,11e-31 kg, e = 1,60e-19 C.

Exercices (Découverte ×3, Entraînement ×4, Problème ×3, Type examen ×2) :
1 Constituants de l’atome (lithium 7) ; 2 Écriture conventionnelle (O 16, Al 27, Cl 35, Fe 56) ;
3 Isotopes (C 12, 13, 14 et N 14) ; 4 Masse d’un atome d’aluminium (27/13, atomes dans 1,0 g) ;
5 Un atome presque vide (or, Rutherford) ; 6 Configurations (C, Mg, S, Ar) ; 7 Position dans le tableau (grille) ;
8 Familles chimiques ; 9 Python : masse d’un atome (cuivre 63/29) ; 10 Enquête : atome inconnu (Mg 24/12 à partir
de la charge du noyau et de la masse) ; 11 Type examen : le silicium des panneaux solaires ;
12 Type examen : le néon des enseignes.
Les exemples du cours n’utilisent PAS les nombres des exercices.
