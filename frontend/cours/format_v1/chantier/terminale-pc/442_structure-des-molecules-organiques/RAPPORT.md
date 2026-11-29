# Rapport : notion 442, Structure des molécules organiques (Terminale, physique-chimie)

## État
Prêt — rédigé par le coordinateur (effort high). `verif_442.py` : 488 contrôles justes (formules brutes
recalculées à partir des semi-développées par un analyseur de formules, isomères, bilans « ester = acide +
alcool − eau » et « motif = monomères − eau », masses molaires, degrés de polymérisation, programmes exécutés
y compris celui à compléter, largeur des formules centrées et en ligne). Les 19 formules topologiques ont été
relues une à une sur les planches. verifier_notion : OK ; controle_apercu : aucun problème ; captures regardées.

## Programme couvert (BO 2019, partie 4 « Structure et propriétés »)
Formule topologique ; familles : esters, amines, amides, halogénoalcanes (et rappel alcool, aldéhyde, cétone,
acide) ; squelettes insaturés et cycliques ; isomérie de constitution (chaîne, position, fonction) ; exploiter
des règles de nomenclature fournies (nommer, représenter) ; polymères : motif, monomère, degré de
polymérisation, polymères naturels et synthétiques, utilisations (programme Python dans le cours et l'ex. 8).

## Exercices (12)
Découverte : lire une formule topologique ; reconnaître les familles ; nommer avec des règles fournies.
Entraînement : isomères de C5H12 (températures d'ébullition) ; acides et esters C4H8O2 ; arôme de banane ;
polymères d'addition. Problème : degré de polymérisation en Python ; polyamides et polyesters (nylon, PET,
laine) ; paracétamol. Type bac : PLA biosourcé ; halogénoalcanes (solvants, CFC, isomères).

## Figures : 19 (chemfig)
Fonction `grille` : chaque molécule est composée dans une \savebox AVANT la tikzpicture (une formule chemfig
placée directement dans une cellule de \matrix a une boîte fausse), légende séparée par \noalign{\vskip}
(l'espace de \\[…] est absorbé quand la molécule descend sous sa ligne).

## Piège mhchem trouvé ici (corrigé partout)
Un tiret FINAL dans \ce{…} est lu comme une charge : \ce{-CO-NH-} s'affiche « CO–NH⁻ ». Pour une liaison
finale (fragment, motif, groupe) écrire \ce{-CO-NH\bond{-}}. Corrigé aussi dans 432 (fragment CH3-CH(OH)-)
et 433 (groupe ester -COO-), republiés.

## Refonte du 2026-11-11 (soir) — profondeur pédagogique au niveau du 432
- Cours enrichi (14,4 k au lieu de 9,1 k) : exemple résolu topologique → brute, règle CnH2n+2 (double
  liaison ou cycle : −2 H), méthode « reconnaître une famille », exemple acide 4-aminobenzoïque, exemple
  résolu « nommer pas à pas » (3-méthylbutan-1-ol), amine/amide, attention esters, isomères aux propriétés
  différentes (éthanol / méthoxyméthane), exemple résolu des 5 isomères de C4H8 avec schéma c_c4h8,
  exemple résolu polypropylène, polymères de condensation.
- Exercices : chaque question = méthode + étape(s) + résultat ; questions ajoutées (5933 Q5 nom de A,
  5935 Q5 formules de d, 5937 Q5 ébullition acide/ester) ; vérifications par la règle 2n + 2 ;
  corrigé moyen ≥ 3 000 caractères (1 367 avant).
- verif_442 : 731 contrôles justes ; controle_apercu : aucun problème.

## 2026-11-12 — correctif de mise en page
- Encadré « À retenir » replacé à la fin des corrigés auxquels une question avait été ajoutée (outils/retenir_a_la_fin.py) ; contrôles relancés, conformes.
