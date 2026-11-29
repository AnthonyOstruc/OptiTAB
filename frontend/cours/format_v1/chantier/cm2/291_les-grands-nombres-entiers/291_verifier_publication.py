# -*- coding: utf-8 -*-
"""Relecture en production, strictement en lecture seule, de la notion 291."""
import hashlib
import json
import re
import sys
from pathlib import Path
from cours.models import Cours,CoursImage
from curriculum.models import Exercice,ExerciceImage
from synthesis.models import SynthesisSheet,SynthesisImage

D=Path(r'C:/Users/SWEELCO-AT/Desktop/SWINDER/OptiTABV2/frontend/cours/format_v1/chantier/cm2/291_les-grands-nombres-entiers')
sys.path.insert(0,str(D.parents[2]/'outils'))
sys.argv=['x']
import importer_v1 as imp
nb=0
def ok(c,m):
    global nb
    assert c,m
    nb+=1
for model,id,nom,champ in [(Cours,292,'cours_292.txt','contenu'),(SynthesisSheet,230,'fiche_230.txt','summary')]:
    obj=model.objects.get(id=id,notion_id=291)
    ok(getattr(obj,champ)==imp.corps_doc(D/nom),f'contenu {nom}')
    ok(obj.titre==(D/nom).read_text(encoding='utf-8').splitlines()[0].split(':',1)[1].strip(),f'titre {nom}')
finaux=imp.exercices_finaux(D/'exercices.txt')
exs=list(Exercice.objects.filter(notion_id=291))
ok(len(exs)==10 and {e.id for e in exs}==set(finaux),'exactement les 10 exercices attendus')
for e in exs:
    f=finaux[e.id]
    ok(e.titre==f['titre'] and e.difficulty==f['difficulty'],f'titre/difficulté {e.id}')
    for champ,val in f['champs'].items():ok(getattr(e,champ)==val,f'{e.id}/{champ}')
    ok(e.contenu==e.question,f'champ affiché égal à question {e.id}')
corr=json.loads((D/'figures/correspondance.json').read_text(encoding='utf-8'))
images_total=0
for genre,model,champ in [('cours',CoursImage,'cours_id'),('fiches',SynthesisImage,'sheet_id'),('exercices',ExerciceImage,'exercice_id')]:
    for oid,positions in corr[genre].items():
        ims=list(model.objects.filter(**{champ:int(oid)}).order_by('position'))
        ok({i.position for i in ims}==set(map(int,positions)),f'positions {genre}/{oid}')
        for im in ims:
            fig=positions[str(im.position)]
            png=D/'figures/images'/fig['fichier']
            ok((im.width,im.height)==imp.taille_affichage(png),f'taille {genre}/{oid}/{im.position}')
            ok(im.alt_text==fig['alt'],f'alternative {genre}/{oid}/{im.position}')
            with im.image.open('rb') as f:
                contenu=f.read()
            ok(hashlib.sha256(contenu).digest()==hashlib.sha256(png.read_bytes()).digest(),f'image publiée {genre}/{oid}/{im.position}')
            images_total+=1
ok(images_total==24,'24 images publiées')
resultat={'notion':291,'cours':1,'fiche':1,'exercices':10,'figures_distinctes':22,'images_en_base':24,
          'controles_relecture':nb,'resultat':'OK','textes_identiques_aux_fichiers':True,
          'images_stockage_identiques_aux_png_valides':True,'ancien_champ_contenu_synchronise':True}
(D/'291_relecture_publication.json').write_text(json.dumps(resultat,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(resultat,ensure_ascii=False))
