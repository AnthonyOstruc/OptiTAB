"""Inventaire local des preuves de fin du chantier ; aucune écriture en base."""
from pathlib import Path
import json,re,datetime
root=Path(__file__).resolve().parent
rows=[];issues=[]
for ident in range(370,402):
 d=next(root.glob(f'{ident}_*'));state=json.loads((d/'etat.json').read_text(encoding='utf-8'))
 report=(d/'RAPPORT.md').read_text(encoding='utf-8')
 proofpath=d/f'{ident}_controle_publication.json'
 proof=json.loads(proofpath.read_text(encoding='utf-8')) if proofpath.exists() else {}
 checked=len(re.findall(r'^- \[x\]',report,re.M));unchecked=len(re.findall(r'^- \[ \]',report,re.M))
 source=json.loads((d/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
 text=(d/'exercices.txt').read_text(encoding='utf-8');ids=re.findall(r'^Id: (\S+)',text,re.M)
 expected=[str(i) for i in proof.get('identifiants',[])]
 backup=Path(state.get('sauvegarde','__missing__'))
 row=dict(notion=ident,dossier=d.name,statut=state['statut'],cases_cochees=checked,cases_non_cochees=unchecked,exercices=len(ids),questions=len(re.findall(r'^## Question \d+ :',text,re.M)),images=proof.get('images_distantes_identiques',0),preuve=proofpath.name,sauvegarde=state.get('sauvegarde'))
 valid=state['statut']=='importe' and checked>=11 and unchecked==0 and len(ids)==10 and len(set(ids))==10 and ids==expected and all(i.isdigit() for i in ids) and len(source['exercices'])==10 and proof.get('cours_et_fiche_identiques') is True and proof.get('exercices_identiques')==10 and proof.get('images_distantes_identiques',0)>=25 and backup.exists() and row['questions']==50
 row['conforme']=valid
 if not valid:issues.append(row)
 rows.append(row)
result=dict(date=datetime.datetime.now().isoformat(),chapitres=len(rows),chapitres_conformes=sum(r['conforme'] for r in rows),exercices=sum(r['exercices'] for r in rows),questions=sum(r['questions'] for r in rows),images=sum(r['images'] for r in rows),problemes=issues,details=rows)
(root/'BILAN_CE1_20261123.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in result.items() if k!='details'},ensure_ascii=False,indent=2))
if issues:raise SystemExit(1)
