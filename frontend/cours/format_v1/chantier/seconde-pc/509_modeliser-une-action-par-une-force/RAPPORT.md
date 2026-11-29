# 509 — Modéliser une action par une force (Seconde, physique-chimie)

Notion 509, cours 511, fiche 449, contexte 57, thème 141. Créée INACTIVE le 23/11 (creer_pc_seconde.py 11), exportée.
GO PERMANENT du propriétaire (23/11).

Programme (Seconde 2019) : action modélisée par une force (point d’application, direction, sens, norme) ;
actions de contact / à distance ; diagramme objet-interactions ; principe des actions réciproques ;
force d’interaction gravitationnelle F = G m_A m_B / d² ; poids P = m g, approché par la force gravitationnelle
à la surface d’une planète ; force exercée par un support et par un fil (statique, qualitatif).
Rigueur des schémas (consigne du 19/11) : chaque force part de son point d’application (poids en G, action
d’un support au centre de la surface de contact, sur la verticale de G à l’équilibre, tension au point
d’attache), longueur à l’échelle indiquée, une couleur par force, aucune force dans les schémas d’énoncé.

## État d’avancement
- [x] notion créée en base, dossier exporté, etat.json en_cours
- [x] figures/figures.py écrit (30 : + ex8_cor2, ex12_cor2, diagrammes objet-interactions) ; [x] compilation ; [x] relecture
- [x] cours_511.txt (IMAGE_1 c_doi, 2 c_caract, 3 c_reciproques, 4 c_forces)
- [x] fiche_449.txt (IMAGE_1 c_forces)
- [x] exercices : brouillon/e509a (1–4), e509b (5–8), e509c (9–12) → exercices.txt
- [x] figures/plan.json + alt
- [x] brouillon/v509_milieu.py → verif_509.py : TOUT EST JUSTE
- [x] pédagogie ; brouillon/larges.py ; outils/chaine/assembler.py
- [x] publie.sh seconde-pc chantier/seconde-pc/509_modeliser-une-action-par-une-force 509
- [x] controle_base (COURS=511) ; activer_pc.py 509 --appliquer
- [x] FILE_PC_SECONDE.md, mémoire, message au propriétaire (tableau)

## Plan
Cours : c_caract (corde qui tire une caisse, 150 N), c_doi (livre, table, Terre), c_forces (livre posé 1,2 kg ;
lampe suspendue 0,80 kg ; 1 cm pour 8 N), c_reciproques (Soleil–Terre, 3,5 × 10^22 N).
Exercices :
1. Découverte — Contact ou à distance ? (4 situations)
2. Découverte — La lampe suspendue (DOI, 1,5 kg)
3. Découverte — Représenter une force (petite voiture tirée, 6,0 N)
4. Entraînement — Le poids sur la Terre et sur la Lune (astronaute 120 kg)
5. Entraînement — L’interaction Terre–Lune (2,0 × 10^20 N)
6. Entraînement — Le poids, une force gravitationnelle (70 kg, g au sol et à l’Everest)
7. Entraînement — Deux patineurs (actions réciproques, 60 N)
8. Problème — La caisse sur une pente (statique, 5,0 kg)
9. Problème — La force de gravitation avec Python (satellite 1 000 kg)
10. Problème — Le livre et la table (pièges des actions réciproques)
11. Type examen — La Station spatiale internationale
12. Type examen — Un robot sur Mars

Terminé le 2026-11-23 à 11 h 50 : exos 6540–6551, cours 511, fiche 449, notion 509 active, 871 contrôles.
