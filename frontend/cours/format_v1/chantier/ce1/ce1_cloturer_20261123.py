"""Clôturer le suivi local uniquement après l'inventaire conforme des 32 chapitres."""
from pathlib import Path
import json,re
root=Path(__file__).resolve().parent
bilan=json.loads((root/'BILAN_CE1_20261123.json').read_text(encoding='utf-8'))
assert bilan['chapitres_conformes']==bilan['chapitres']==32 and not bilan['problemes']
assert bilan['exercices']==320 and bilan['questions']==1600
file=root.parent.parent/'FILE_CE1.md';text=file.read_text(encoding='utf-8')
headline='**Chantier CE1 terminé le 23 novembre 2026 : 32 chapitres (370–401) en ligne et contrôlés, 320 exercices et 1 600 questions. Toutes les listes du § 10 sont cochées. Aucun commit ni push.**'
if headline not in text:text=text.replace('\n\nConsignes :','\n\n'+headline+'\n\nConsignes :',1)
text=re.sub(r'(^- 23 novembre 2026 : 401 publié[^\n]*?)Suivant : 402\.',r'\1CE1 terminé : aucun chapitre restant.',text,flags=re.M)
file.write_text(text,encoding='utf-8')
report=root/'401_lire-les-tableaux-et-les-graphiques/RAPPORT.md';text=report.read_text(encoding='utf-8')
marker='## Clôture du chantier CE1'
if marker not in text:
 text+='\n'+marker+'\n\nInventaire final du 23 novembre 2026 : 32 statuts `importe`, 32 listes du § 10 cochées sans case en attente, sauvegardes présentes et 32 preuves de publication conformes. Les 320 identifiants sont numériques, uniques dans chaque chapitre et identiques à ceux des contrôles distants ; 1 600 questions et 806 images contrôlées à la publication. Aucune anomalie dans `../BILAN_CE1_20261123.json`. Suivi global : `../../../FILE_CE1.md`. Aucun chapitre CE1 restant. Aucun commit ni push.\n'
report.write_text(text,encoding='utf-8')
print('CE1 clôturé : 32/32 chapitres, 320 exercices, 1 600 questions ; aucune anomalie.')
