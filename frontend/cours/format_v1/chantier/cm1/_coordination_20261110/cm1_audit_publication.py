"""Audit CM1 : préparation en lecture seule, puis application strictement bornée."""
from pathlib import Path
import sys,json,hashlib,datetime
from django.core import serializers
from django.core.files import File
from django.db import transaction
from cours.models import Cours,CoursImage
from curriculum.models import Notion,Exercice,ExerciceImage
from synthesis.models import SynthesisSheet,SynthesisImage
D=Path(r'C:/Users/SWEELCO-AT/Desktop/SWINDER/OptiTABV2/frontend/cours/format_v1/chantier/cm1/_coordination_20261110');BASE=D.parent
action=sys.argv[1];assert action in ['preparer','appliquer']
sys.path.insert(0,str(BASE.parents[1]/'outils'));sys.argv=['x'];import importer_v1 as imp
IDS=[314,315,317,318,319,320]
def sha(data):return hashlib.sha256(data).hexdigest()
def folder(i):return next(BASE.glob(f'{i}_*'))
def snapshot():
 specs=[(Notion,{'id__in':IDS}),(Cours,{'notion_id__in':IDS}),(CoursImage,{'cours__notion_id__in':IDS}),(SynthesisSheet,{'notion_id__in':IDS}),(SynthesisImage,{'sheet__notion_id__in':IDS}),(Exercice,{'notion_id__in':IDS}),(ExerciceImage,{'exercice__notion_id__in':IDS})]
 return serializers.serialize('json',[o for model,filtre in specs for o in model.objects.filter(**filtre).order_by('id')],indent=1)
planfile=D/'audit_final_simulation_publication.json'
if action=='preparer':
 assert json.loads((D/'audit_final_validation_locale.json').read_text(encoding='utf8'))['statut']=='audit_local_valide'
 assert set(Notion.objects.filter(id__in=IDS,theme__contexte_id=51).values_list('id',flat=True))==set(IDS)
 stamp=datetime.datetime.now().strftime('%Y%m%d-%H%M%S');backup=D/f'audit_final_sauvegarde_integrale_{stamp}';backup.mkdir()
 snap=snapshot();(backup/'base_complete.json').write_text(snap,encoding='utf8')
 plan={'statut':'simulation_validee','production_modifiee':False,'sauvegarde':str(backup),'empreinte_base':sha(snap.encode()),'cours':[],'images':[],'aucune_suppression':True,'exercices_modifies':0}
 for nid in IDS:
  d=folder(nid);c=Cours.objects.get(notion_id=nid);p=d/f'cours_{c.id}.txt';old=D/'audit_final_sources_avant_modifications'/str(nid)/p.name
  assert c.contenu==imp.corps_doc(old),'Le cours en base a changé depuis la sauvegarde locale'
  final=imp.corps_doc(p);assert final!=c.contenu
  plan['cours'].append({'notion':nid,'id':c.id,'fichier':str(p),'avant':sha(c.contenu.encode()),'apres':sha(final.encode())})
  if nid not in [319,320]:continue
  oldmap=json.loads((D/'audit_final_sources_avant_modifications'/str(nid)/'figures/correspondance.json').read_text(encoding='utf8'))['cours'][str(c.id)]
  newmap=json.loads((d/'figures/correspondance.json').read_text(encoding='utf8'))['cours'][str(c.id)]
  for pos,a in newmap.items():
   if a==oldmap[pos]:continue
   png=d/'figures/images'/a['fichier'];im=CoursImage.objects.get(cours=c,position=int(pos))
   with im.image.open('rb') as fh:data=fh.read()
   (backup/f'image_{im.id}.png').write_bytes(data)
   assert sha(data)!=sha(png.read_bytes()),'Une figure annoncée modifiée doit être différente'
   w,h=imp.taille_affichage(png)
   plan['images'].append({'notion':nid,'id':im.id,'position':int(pos),'avant_nom':im.image.name,'avant_sha':sha(data),'fichier':str(png),'apres_sha':sha(png.read_bytes()),'alt':a['alt'],'width':w,'height':h})
 assert len(plan['cours'])==6 and len(plan['images'])==9
 planfile.write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf8');print(json.dumps({k:v for k,v in plan.items() if k not in ['cours','images']},ensure_ascii=False));print('Simulation : 6 contenus de cours, 9 images de cours ; aucun exercice, titre ou accès modifié.')
else:
 plan=json.loads(planfile.read_text(encoding='utf8'));assert plan['statut']=='simulation_validee' and not plan['production_modifiee'];assert sha(snapshot().encode())==plan['empreinte_base'],'Concurrence : base différente de la simulation'
 assert (Path(plan['sauvegarde'])/'base_complete.json').exists()
 for a in plan['cours']:assert sha(imp.corps_doc(Path(a['fichier'])).encode())==a['apres']
 for a in plan['images']:assert sha(Path(a['fichier']).read_bytes())==a['apres_sha']
 stamp=datetime.datetime.now().strftime('%Y%m%d%H%M%S');uploads=[]
 with transaction.atomic():
  list(Cours.objects.select_for_update().filter(notion_id__in=IDS))
  assert sha(snapshot().encode())==plan['empreinte_base'],'Concurrence après verrouillage'
  for a in plan['images']:
   im=CoursImage.objects.select_for_update().get(id=a['id'],cours__notion_id=a['notion']);assert im.image.name==a['avant_nom']
   png=Path(a['fichier']);name=f'audit_cm1_{stamp}_{a["notion"]}_{a["position"]}_{png.name}'
   assert not im.image.storage.exists('cours_images/'+name)
   with png.open('rb') as fh:im.image.save(name,File(fh),save=False)
   im.width=a['width'];im.height=a['height'];im.alt_text=a['alt'];im.title_text='';im.legende=None;im.save();uploads.append({'id':im.id,'nom':im.image.name})
  for a in plan['cours']:
   changed=Cours.objects.filter(id=a['id'],notion_id=a['notion']).update(contenu=imp.corps_doc(Path(a['fichier'])));assert changed==1
 plan['production_modifiee']=True;plan['statut']='applique_a_relire';plan['uploads']=uploads;planfile.write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf8')
 print('Appliqué : six cours, neuf images dans de nouveaux fichiers ; anciens fichiers conservés. Relecture en production requise.')
