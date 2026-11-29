from pathlib import Path
import json,datetime
D=Path(__file__).resolve().parent;BASE=D.parent;FMT=BASE.parents[1]
planfile=D/'audit_final_simulation_publication.json';p=json.loads(planfile.read_text(encoding='utf8'));assert p['statut']=='applique_a_relire'
proofs=[]
for nid in [314,315,317,318,319,320]:
 d=next(BASE.glob(f'{nid}_*'));proof=json.loads((d/f'{nid}_relecture_publication.json').read_text(encoding='utf8'));assert proof['statut']=='publication_verifiee'
 proofs.append(proof)
 if nid==314:details='Listes des 36 doubles à mémoriser, quatre premiers multiples de 25 et six décompositions multiplicatives de 60 ajoutés.'
 elif nid==315:details='Liste des 36 moitiés à mémoriser ajoutée, avec contrôle par le double.'
 elif nid==317:details='Exemple de recomposition du cours remplacé par quatre unités et un sixième, soit 25 sixièmes.'
 elif nid==318:details='Exemple de soustraction du cours remplacé par sept huitièmes moins un seizième, soit treize seizièmes.'
 elif nid==319:details='Exemples du cours renouvelés : 146 centièmes, boulier 5,28, distinction 0,6/0,06, point 2,6 et suites passant 24 et 6. Quatre figures de cours régénérées.'
 else:details='Exemples du cours renouvelés : 4,6/4,56, 83 dixièmes/803 centièmes, rangement 5,19/5,23/5,7, intercalation 6,25/6,29, arrondis 8,2 et 8,76. Cinq figures de cours régénérées.'
 for name in ['RAPPORT.md','COUVERTURE.md']:
  f=d/name;t=f.read_text(encoding='utf8');t+='\n\n### Audit final CM1 — 13 novembre 2026\n\n'+details+' Exercices et fiche inchangés. Calculs, figures et captures de cours sur téléphone/ordinateur relus. Mise à jour limitée à six cours et neuf images de cours, sans suppression ; sauvegarde intégrale et copie des anciens fichiers dans `_coordination_20261110/`. '+str(proof['controles'])+' contrôles en production réussis après mise à jour. Vérificateur complémentaire commun : `cm1_audit_verifier.py`. Les fichiers finaux font foi ; ne pas relancer les anciens scripts de rédaction, qui correspondent à la première version du chapitre.\n';f.write_text(t,encoding='utf8')
p['statut']='publication_verifiee';p['controles_relecture']=sum(x['controles'] for x in proofs);p['date_verification']=datetime.datetime.now().isoformat(timespec='seconds');planfile.write_text(json.dumps(p,ensure_ascii=False,indent=2),encoding='utf8')
data=json.loads((D/'audit_final_validation_locale.json').read_text(encoding='utf8'));rows=data['chapitres'];figs=data['figures'];checks=sum(r['controles_production'] for r in rows)
text=f'''# Bilan CM1 — OptiTAB v1

Terminé le 13 novembre 2026. **21 cours, 21 fiches, 210 exercices distincts et {figs} figures**, publiés et relus en production. Dix exercices au plus dans chaque chapitre, avec méthodes, étapes, résultats et solutions courtes. Les données et inconnues des figures d'énoncé sont séparées des compléments verts des corrigés.

Références : [programme officiel cycle 3](https://www.education.gouv.fr/bo/2025/Hebdo16/MENE2504620A), applicable au CM1 depuis septembre 2025, et [exemples de mise en œuvre CM1](https://eduscol.education.fr/document/64872/download). Chaque dossier comporte sa matrice `COUVERTURE.md`, ses vérifications et sa preuve de publication.

| Domaine officiel | Chapitres |
|---|---|
| Entiers jusqu'à 999 999, numération, comparaison, multiples et diviseurs | 312, 314, 315 |
| Calcul mental, faits numériques, quatre opérations, estimation et problèmes | 313–315, 321 ; problèmes répartis dans les chapitres |
| Égalités, inconnues, suites évolutives et programmes de calcul | 316 |
| Fractions : sens, représentations, comparaison, calculs et fraction unitaire d'une quantité | 317–318 |
| Fractions décimales, écriture à virgule jusqu'aux centièmes, repérage et calculs | 319–321 |
| Longueurs, périmètres, masses et contenances | 322–323 |
| Comparaison d'aires, pavage et angles | 324 |
| Horaires et durées | 325 |
| Droites, cercles, figures usuelles et programmes de construction | 326–327 |
| Symétrie, constructions horizontales et verticales | 328 |
| Solides, fabrication par faces, patrons du cube, assemblages et déplacements | 329 |
| Proportionnalité par un lien multiplicatif direct | 330 |
| Enquête, tableaux, barres, points, courbes et lecture de deux courbes | 331 |
| Expériences aléatoires, issues, vocabulaire et comparaison qualitative des chances | 332 |
| Pensée informatique transversale | Algorithmes 313–315 ; suites et programmes 316 ; constructions 326–327 ; déplacements 329 |

Le bilan final a explicité les listes de 36 doubles et 36 moitiés à mémoriser, les multiples de 25 et les décompositions de 60. Des exemples de cours trop proches des exercices ont été renouvelés dans 317–320 ; neuf figures de cours ont été recalculées et relues. Les six cours concernés ont été sauvegardés intégralement, simulés, mis à jour puis relus avec **915 contrôles en production**. Les anciens médias restent conservés. Les six vérificateurs de chapitre passent après modification, ainsi que les 377 contrôles de l'audit commun, dont 122 calculs extraits.

Relecture automatique sur téléphone et ordinateur, puis relecture visuelle des cours et figures modifiés : aucun débordement ou élément manquant détecté. L'ensemble des preuves de chapitre totalise {checks} contrôles de conformité en production (textes, titres, énoncés affichés, images et empreintes du stockage).

| Chapitre | Exercices | Figures | Contrôles production |
|---|---:|---:|---:|
'''
for r in rows:text+=f"| [{r['notion']} {r['titre']}](https://www.optitab.net/chapitre/{r['notion']}) | 10 | {r['figures']} | {r['controles_production']} |\n"
text+='\nTravail réalisé directement, sans sous-agent. Aucun commit ni push. Le propriétaire a autorisé le passage au CE2 après cette clôture.\n'
(FMT/'BILAN_CM1.md').write_text(text,encoding='utf8')
file=FMT/'FILE_CM1.md';t=file.read_text(encoding='utf8');t=t.replace('Les niveaux CE2/CE1/CP attendent le GO suivant.','GO reçu le 13 novembre pour commencer le CE2 après la fin du CM1.');t+='\n- 2026-11-13 : **CM1 TERMINÉ — 21/21 chapitres**, 210 exercices, '+str(figs)+' figures. Audit final publié et vérifié (six cours, neuf figures de cours, 915 contrôles de production). Voir `BILAN_CM1.md`. Passage au CE2 autorisé par le propriétaire.\n';file.write_text(t,encoding='utf8')
print(f'CM1 clôturé : 21 chapitres, 210 exercices, {figs} figures ; {checks} contrôles de conformité en production.')
