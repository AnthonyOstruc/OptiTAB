# 573 — Mesure et incertitudes (Seconde, physique-chimie)

Notion 573, cours 575, fiche 513, contexte 57, thème 163 « Mesure et incertitudes » (ordre 0, en tête du programme).
Créée INACTIVE le 27/11 par outils/creer_pc_seconde_mesure.py (simulation puis application), exportée. Origine : audit du
27/11 (AUDIT_PC_2NDE.md) : cette partie du programme officiel n’avait aucun chapitre. GO du propriétaire : « vas-y, fais-le ».

Programme (Seconde 2019, inchangé en 2026) : variabilité d’une mesure ; série de mesures indépendantes : histogramme, moyenne,
écart-type ; influence de l’instrument et du protocole ; dispersion évaluée qualitativement ; histogramme au tableur ;
incertitude-type par approche statistique (u = σ/√n) ; écriture du résultat avec un nombre adapté de chiffres significatifs ;
comparaison QUALITATIVE à une valeur de référence. Hors programme (Première, chapitre 498) : incertitudes de type B, incertitude
composée, écart normalisé z (cité seulement comme « en Première »).

## État d’avancement
- [x] notion créée en base, dossier exporté, etat.json en_cours
- [x] figures/figures.py (49 schémas, données différentes du chapitre 498) ; [x] compilation ; [x] relecture à l’œil (3 passes)
- [x] cours_575.txt (14 490 car., 5 schémas) ; [x] fiche_513.txt (1 schéma)
- [x] exercices : brouillon/e573a (1–4), e573b (5–8), e573c (9–12) → exercices.txt
- [x] figures/plan.json + alt (converti en Id après import)
- [x] brouillon/v573_milieu.py → verif_573.py : TOUT EST JUSTE (1 250 contrôles)
- [x] pédagogie ; questions_sans_schema (2 schémas ajoutés : effectifs écrits, sortie Python annotée) ; MathJax ; assembler
- [x] publie.sh ; controle_base (COURS=575) ; activer_pc.py 573 --appliquer (thème 163 et notion actifs)
- [x] FILE_PC_SECONDE.md, mémoire, message au propriétaire

## Bilan (27/11 11 h 27)
En ligne et actif. 12 exos 7270–7281 : 3 Découverte (descente chronométrée, lire un histogramme, chiffres significatifs),
4 Entraînement (histogramme au tableur, chronomètre ou vidéo, épaisseur d’une feuille par la ramette, faut-il plus de mesures),
3 Problème (vitesse du son entre deux micros, sérum physiologique accord/désaccord, Python), 2 Type examen avec durée et barème
sur 10 points (métal d’un cylindre, pipette jaugée ou éprouvette). 49 schémas : 5 cours, 1 fiche, 12 énoncés, 31 corrigés.
Les séries sont définies une seule fois dans figures.py ; la vérif contrôle que les listes du texte, des programmes et des
figures sont identiques, que les énoncés ne montrent pas la réponse, le cylindre dessiné à l’échelle (12 mL), les sorties Python
et la somme des barèmes.
Pièges : titre d’axe au niveau du trait refusé par le détecteur (placé sous l’axe, décalé selon la dernière graduation) ;
virgule centrée verticalement quand on écrit chiffre par chiffre (anchor=base) ; points empilés de deux séries : la plus
empilée en haut ; graduations serrées si l’axe est raccourci.
