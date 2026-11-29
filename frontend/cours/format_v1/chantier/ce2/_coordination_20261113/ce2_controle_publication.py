# -*- coding: utf-8 -*-
"""Prévol et relecture CE2 : aucun appel n'écrit en production.

À lancer par manage.py shell avec sys.argv=['x','preparer'|'verifier','292',...].
La publication reste confiée à outils/publier_lot.ps1 puis retirer_exercices.py.
"""
import datetime
import hashlib
import json
import re
import shutil
import sys
from collections import Counter
from pathlib import Path

from django.contrib.admin.utils import NestedObjects
from django.core import serializers
from django.db import router
from cours.models import Cours, CoursImage
from curriculum.models import Exercice, ExerciceImage, Notion
from synthesis.models import SynthesisSheet, SynthesisImage

RACINE=Path(r'C:/Users/SWEELCO-AT/Desktop/SWINDER/OptiTABV2')
FORMAT=RACINE/'frontend/cours/format_v1'
CE2=FORMAT/'chantier/ce2'
mode,*ids=sys.argv[1:]
assert mode in ('preparer','verifier') and ids
assert all(333<=int(i)<=368 for i in ids),'Périmètre CE2 uniquement'
sys.path.insert(0,str(FORMAT/'outils'))
sys.argv=['x']
import importer_v1 as imp  # main sans dossier, donc lecture seule et sans effet

def dossier(nid):
    ds=list(CE2.glob(f'{nid}_*'))
    assert len(ds)==1,f'dossier unique attendu pour {nid}'
    d=ds[0].resolve()
    assert d.parent==CE2.resolve()
    n=Notion.objects.select_related('theme').get(id=nid)
    assert n.theme.contexte_id==52,f'contexte CE2 attendu pour {nid}'
    return d

def preparer(nid):
    d=dossier(nid)
    etat=json.loads((d/'etat.json').read_text(encoding='utf-8'))
    assert etat['statut']=='pret',f'{nid} doit être prêt et relu'
    assert (d/'RAPPORT.md').exists() and (d/'COUVERTURE.md').exists()
    finaux=imp.exercices_finaux(d/'exercices.txt')
    assert 1<=len(finaux)<=10
    assert len({e['titre'] for e in finaux.values()})==len(finaux)
    ids_actuels=set(Exercice.objects.filter(notion_id=nid).values_list('id',flat=True))
    gardes={i for i in finaux if isinstance(i,int)}
    retires=set(map(int,re.findall(r'^\s*(\d+)',(d/'exercices_retires.txt').read_text(encoding='utf-8'),re.M))) if (d/'exercices_retires.txt').exists() else set()
    assert gardes<=ids_actuels and ids_actuels-gardes==retires,'Retraits explicitement listés, sans autre suppression'
    a_retirer=list(Exercice.objects.filter(notion_id=nid,id__in=retires))
    collecteur=NestedObjects(using=router.db_for_write(Exercice))
    collecteur.collect(a_retirer)
    assert not collecteur.protected,'Objets protégés : arrêt'
    descendants=[obj for valeurs in collecteur.data.values() for obj in valeurs]
    modeles=[(Notion,{'id':nid}),(Cours,{'notion_id':nid}),(CoursImage,{'cours__notion_id':nid}),
             (SynthesisSheet,{'notion_id':nid}),(SynthesisImage,{'sheet__notion_id':nid}),
             (Exercice,{'notion_id':nid}),(ExerciceImage,{'exercice__notion_id':nid})]
    objets=[obj for model,filtre in modeles for obj in model.objects.filter(**filtre).order_by('id')]
    uniques={(o._meta.label,o.pk):o for o in objets+descendants}
    stamp=datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    sauves=d/'sauvegardes';sauves.mkdir(exist_ok=True)
    sauvegarde=sauves/f'{nid}_integrale_avant_publication_{stamp}.json'
    sauvegarde.write_text(serializers.serialize('json',list(uniques.values()),indent=1),encoding='utf-8')
    assert len(json.loads(sauvegarde.read_text(encoding='utf-8')))==len(uniques)
    copie=sauves/f'{nid}_source_avant_publication_{stamp}'
    shutil.copytree(d/'source_en_ligne',copie)
    prep,refus=imp.preparer(d)
    assert not refus and prep is not None,refus
    changements_titres=[]
    for model,prefix in [(Cours,'cours'),(SynthesisSheet,'fiche')]:
        for f in d.glob(f'{prefix}_*.txt'):
            oid=int(f.stem.split('_')[1]);obj=model.objects.get(id=oid,notion_id=nid)
            nouveau=f.read_text(encoding='utf-8').splitlines()[0].split(':',1)[1].strip()
            if obj.titre!=nouveau:changements_titres.append({'modele':model.__name__,'id':oid,'avant':obj.titre,'apres':nouveau})
    bilan={'notion':nid,'statut':'simulation_validee','exercices_finaux':len(finaux),'gardes':sorted(gardes),
           'retires':sorted(retires),'cascade':dict(Counter(o._meta.label for o in descendants)),
           'nouvelles_images':len(prep['plan']['creer']),'images_remplacees':len(prep['plan']['remplacer']),
           'images_supprimees_import':len(prep['plan']['supprimer']),'titres':changements_titres,
           'sauvegarde':str(sauvegarde),'production_modifiee':False}
    (d/f'{nid}_simulation.json').write_text(json.dumps(bilan,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(bilan,ensure_ascii=False))

def verifier(nid):
    d=dossier(nid)
    count=0
    def ok(c,msg):
        nonlocal count
        assert c,f'{nid} : {msg}'
        count+=1
    meta=json.loads((d/'source_en_ligne/meta.json').read_text(encoding='utf-8'))
    for genre,model,prefix,champ in [('cours',Cours,'cours','contenu'),('fiches',SynthesisSheet,'fiche','summary')]:
        for entree in meta[genre]:
            oid=entree['id'];obj=model.objects.get(id=oid,notion_id=nid)
            f=d/f'{prefix}_{oid}.txt'
            ok(getattr(obj,champ)==imp.corps_doc(f),f'{prefix} contenu {oid}')
            ok(obj.titre==f.read_text(encoding='utf-8').splitlines()[0].split(':',1)[1].strip(),f'{prefix} titre {oid}')
    finaux=imp.exercices_finaux(d/'exercices.txt')
    ok(all(isinstance(i,int) for i in finaux),'IDs nouveaux reliés')
    exs=list(Exercice.objects.filter(notion_id=nid))
    ok(len(exs)==len(finaux)<=10 and {e.id for e in exs}==set(finaux),'ensemble exact des exercices')
    for e in exs:
        f=finaux[e.id]
        ok(e.titre==f['titre'] and e.difficulty==f['difficulty'],f'titre/difficulté {e.id}')
        for champ,valeur in f['champs'].items():ok(getattr(e,champ)==valeur,f'{e.id}/{champ}')
        ok(e.contenu==e.question,f'énoncé affiché {e.id}')
    correspondance=json.loads((d/'figures/correspondance.json').read_text(encoding='utf-8'))
    images_total=0;fichiers=set()
    for genre,model,champ in [('cours',CoursImage,'cours_id'),('fiches',SynthesisImage,'sheet_id'),('exercices',ExerciceImage,'exercice_id')]:
        proprietaires=[e['id'] for e in meta[genre]] if genre!='exercices' else list(finaux)
        for oid in proprietaires:
            positions=correspondance.get(genre,{}).get(str(oid),{})
            ims=list(model.objects.filter(**{champ:int(oid)}).order_by('position'))
            # Toutes les figures de cette refonte doivent être explicitement mappées.
            ok({i.position for i in ims}==set(map(int,positions)),f'positions {genre}/{oid}')
            for im in ims:
                fig=positions[str(im.position)]
                png=d/'figures/images'/fig['fichier']
                fichiers.add(fig['fichier'])
                ok((im.width,im.height)==imp.taille_affichage(png),f'taille {genre}/{oid}/{im.position}')
                ok(im.alt_text==fig['alt'][:255],f'alternative {genre}/{oid}/{im.position}')
                with im.image.open('rb') as fh:contenu=fh.read()
                ok(hashlib.sha256(contenu).digest()==hashlib.sha256(png.read_bytes()).digest(),f'image stockage {genre}/{oid}/{im.position}')
                images_total+=1
    ok(json.loads((d/'etat.json').read_text(encoding='utf-8'))['statut']=='importe','état importé')
    bilan={'notion':nid,'statut':'publication_verifiee','cours':len(meta['cours']),'fiches':len(meta['fiches']),
           'exercices':len(exs),'figures_distinctes':len(fichiers),'images_en_base':images_total,
           'controles':count,'textes_conformes':True,'images_stockage_conformes':True,'date':datetime.datetime.now().isoformat(timespec='seconds')}
    (d/f'{nid}_relecture_publication.json').write_text(json.dumps(bilan,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(bilan,ensure_ascii=False))

for nid in map(int,ids):
    (preparer if mode=='preparer' else verifier)(nid)
