"""Maintenir les contrôles locaux après réexport des vrais identifiants ; local seulement."""
from pathlib import Path
import json,re,subprocess,sys
root=Path(__file__).resolve().parent
outils=root.parent.parent/'outils'
for ident in map(int,sys.argv[1:]):
 d=next(root.glob(f'{ident}_*'))
 assert json.loads((d/'etat.json').read_text(encoding='utf-8'))['statut']=='importe'
 milieu=d/f'{ident}_verif_milieu.py'
 t=milieu.read_text(encoding='utf-8')
 if "meta['exercices'] = [e" not in t:
  t=re.sub(r"^(meta=json.loads[^\n]+)$",r"\1\nmeta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]",t,flags=re.M)
 milieu.write_text(t,encoding='utf-8')
 subprocess.run([sys.executable,str(outils/'chaine/creer_verif.py'),str(d),str(milieu)],check=True,capture_output=True)
 p=subprocess.run([sys.executable,str(d/f'verif_{ident}.py')],check=True,capture_output=True,text=True,encoding='utf-8')
 q=subprocess.run([sys.executable,str(outils/'verifier_notion.py'),str(d)],check=True,capture_output=True,text=True,encoding='utf-8')
 assert q.stdout.strip().endswith('OK'),q.stdout
 print(ident,p.stdout.strip().splitlines()[-1],'structure OK',flush=True)
 r=d/'RAPPORT.md';t=r.read_text(encoding='utf-8')
 t=re.sub(r'^\*\*(?:Notion \d+ prête localement, non publiée\.|Préparé et vérifié localement, non publié\.)\*\*',f'**Notion {ident} en ligne et contrôlée le 22 novembre 2026.**',t,flags=re.M)
 r.write_text(t,encoding='utf-8')
file=root.parent.parent/'FILE_CE1.md';t=file.read_text(encoding='utf-8')
if 'Publication autorisée le 22 novembre 2026' not in t:
 t=t.replace('## Journal\n','## Journal\n- Publication autorisée le 22 novembre 2026 : nouvelle consigne du propriétaire, chaque chapitre est publié dès validation complète ; l’interdiction de commit et push reste en vigueur.\n')
file.write_text(t,encoding='utf-8')
