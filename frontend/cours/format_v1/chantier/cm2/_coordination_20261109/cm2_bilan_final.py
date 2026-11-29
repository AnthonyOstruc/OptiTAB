# -*- coding: utf-8 -*-
"""Audit final strictement en lecture seule de la base CM2 ; bilan écrit localement."""
from pathlib import Path
from collections import defaultdict
import datetime,json,sys
from zoneinfo import ZoneInfo
from cours.models import Cours,CoursImage
from curriculum.models import Notion,Exercice,ExerciceImage
from synthesis.models import SynthesisSheet,SynthesisImage
ROOT=Path(r'C:/Users/SWEELCO-AT/Desktop/SWINDER/OptiTABV2/frontend/cours/format_v1')
BASE=ROOT/'chantier/cm2';OUT=BASE/'_coordination_20261109'
sys.path.insert(0,str(ROOT/'outils'));sys.argv=['x']
import importer_v1 as imp
N=0
def ok(test,msg):
 global N
 assert test,msg
 N+=1
notions=list(Notion.objects.filter(theme__contexte_id=50).order_by('id'));ids=[n.id for n in notions]
ok(ids==list(range(291,312)),'21 notions de CM2')
courses=list(Cours.objects.filter(notion_id__in=ids));sheets=list(SynthesisSheet.objects.filter(notion_id__in=ids));exs=list(Exercice.objects.filter(notion_id__in=ids))
docs={};byex=defaultdict(list)
for typ,objs in [('cours',courses),('fiches',sheets)]:
 group=defaultdict(list)
 for o in objs:group[o.notion_id].append(o)
 docs[typ]=group
for e in exs:byex[e.notion_id].append(e)
images={}
for typ,model,owner,owners in [('cours',CoursImage,'cours_id',[c.id for c in courses]),('fiches',SynthesisImage,'sheet_id',[s.id for s in sheets]),('exercices',ExerciceImage,'exercice_id',[e.id for e in exs])]:
 group=defaultdict(list)
 for im in model.objects.filter(**{owner+'__in':owners}):group[getattr(im,owner)].append(im)
 images[typ]=group
bilan=[]
for n in notions:
 nid=n.id;ds=list(BASE.glob(f'{nid}_*'));ok(len(ds)==1,f'{nid} dossier unique');d=ds[0]
 ok(json.loads((d/'etat.json').read_text(encoding='utf8'))['statut']=='importe',f'{nid} importé')
 for name in ['RAPPORT.md','COUVERTURE.md']:ok((d/name).is_file() and len((d/name).read_text(encoding='utf8'))>200,f'{nid} {name}')
 proof=json.loads((d/f'{nid}_relecture_publication.json').read_text(encoding='utf8'))
 ok(proof.get('statut')=='publication_verifiee' or proof.get('resultat')=='OK',f'{nid} preuve de publication')
 ok(proof.get('images_stockage_conformes',proof.get('images_stockage_identiques_aux_png_valides',False)),f'{nid} preuve de contrôle des images du stockage')
 for typ,prefix,champ in [('cours','cours','contenu'),('fiches','fiche','summary')]:
  ok(len(docs[typ][nid])==1,f'{nid} un {typ}')
  for obj in docs[typ][nid]:
   p=d/f'{prefix}_{obj.id}.txt';txt=p.read_text(encoding='utf8')
   ok(obj.titre==txt.splitlines()[0].split(':',1)[1].strip(),f'{nid} titre {typ}')
   ok(getattr(obj,champ)==imp.corps_doc(p),f'{nid} texte {typ}')
 finaux=imp.exercices_finaux(d/'exercices.txt');ok(len(finaux)==len(byex[nid])==10,f'{nid} dix exercices')
 ok({e.id for e in byex[nid]}==set(finaux),f'{nid} identifiants exacts')
 for e in byex[nid]:
  f=finaux[e.id];ok(e.titre==f['titre'] and e.difficulty==f['difficulty'],f'{nid} titre et difficulté {e.id}')
  for champ,v in f['champs'].items():ok(getattr(e,champ)==v,f'{nid} {e.id}/{champ}')
  ok(e.contenu==e.question,f'{nid} énoncé affiché {e.id}')
 mapping=json.loads((d/'figures/correspondance.json').read_text(encoding='utf8'));files=set();placements=0
 for typ,objects in [('cours',docs['cours'][nid]),('fiches',docs['fiches'][nid]),('exercices',byex[nid])]:
  for obj in objects:
   mapped=mapping.get(typ,{}).get(str(obj.id),{});actual=images[typ][obj.id]
   ok({im.position for im in actual}==set(map(int,mapped)),f'{nid} positions {typ}/{obj.id}')
   for im in actual:
    z=mapped[str(im.position)];png=d/'figures/images'/z['fichier'];files.add(z['fichier']);placements+=1
    ok((im.width,im.height)==imp.taille_affichage(png),f'{nid} dimensions {im.id}')
    ok(im.alt_text==z['alt'][:255],f'{nid} alternative {im.id}')
 ok(len(files)==proof['figures_distinctes'] and placements==proof['images_en_base'],f'{nid} totaux figures')
 bilan.append({'id':nid,'titre':n.titre,'exercices':10,'figures':len(files),'emplacements':placements,'preuves_publication':proof.get('controles',proof.get('controles_relecture'))})
ok(len(exs)==210,'210 exercices au total')
stamp=datetime.datetime.now(ZoneInfo('Europe/Paris')).isoformat(timespec='seconds')
result={'statut':'cm2_termine_verifie','date':stamp,'chapitres':len(bilan),'exercices':len(exs),'figures_distinctes':sum(x['figures'] for x in bilan),'emplacements_images':sum(x['emplacements'] for x in bilan),'controles_finaux_base':N,'production_modifiee':False,'details':bilan}
(OUT/'CM2_BILAN_FINAL.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
md=f"# CM2 — bilan final\n\nVérifié le {stamp}. **21 chapitres publiés, 210 exercices, {result['figures_distinctes']} figures distinctes à {result['emplacements_images']} emplacements.**\n\n{N} contrôles finaux en lecture seule : ensemble des chapitres, états, titres, textes des cours/fiches, identifiants et champs des exercices, énoncés affichés, positions, dimensions et textes alternatifs des images. Les empreintes des fichiers du stockage ont été contrôlées lors de chaque publication et leurs preuves sont conservées dans chaque dossier. Aucune nouvelle écriture en production pendant ce bilan.\n\nLa couverture détaillée et les limites de programme sont documentées dans les 21 fichiers `COUVERTURE.md`, avec le plan global `COUVERTURE_CM2_PLAN.md`. Les figures ont été inspectées après compilation, puis les pages sur téléphone à chaque chapitre ; les contrôles de calcul et de navigateur sont consignés dans les rapports. Sauvegarde intégrale et simulation avant chaque publication ; aucune commande git exécutée.\n\n| Chapitre | Exercices | Figures | Emplacements |\n|---|---:|---:|---:|\n"
for z in bilan:md+=f"| {z['id']} — {z['titre']} | 10 | {z['figures']} | {z['emplacements']} |\n"
md+='\nLe travail s’arrête au CM2. Le CM1 attend la consigne du propriétaire. Aucun dossier des chantiers 6e ou MPSI n’a été modifié.\n'
(OUT/'CM2_BILAN_FINAL.md').write_text(md,encoding='utf8')
print(json.dumps({k:v for k,v in result.items() if k!='details'},ensure_ascii=False))
