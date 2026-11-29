# -*- coding: utf-8 -*-
"""Prévol Django en lecture seule : sauvegarde complète et simulations pour 291."""
import datetime
import json
import sys
from pathlib import Path
from django.core import serializers
from cours.models import Cours,CoursImage
from curriculum.models import Notion,Exercice,ExerciceImage
from synthesis.models import SynthesisSheet,SynthesisImage

D=Path(__file__).resolve().parent if '__file__' in globals() and '291_' in str(__file__) else Path(r'C:/Users/SWEELCO-AT/Desktop/SWINDER/OptiTABV2/frontend/cours/format_v1/chantier/cm2/291_les-grands-nombres-entiers')
O=D.parents[2]/'outils'
n=Notion.objects.select_related('theme').get(id=291)
assert n.theme.contexte_id==50
models=[(Notion,{'id':291}),(Cours,{'notion_id':291}),(CoursImage,{'cours__notion_id':291}),
        (SynthesisSheet,{'notion_id':291}),(SynthesisImage,{'sheet__notion_id':291}),
        (Exercice,{'notion_id':291}),(ExerciceImage,{'exercice__notion_id':291})]
objects=[o for model,filtre in models for o in model.objects.filter(**filtre).order_by('id')]
destination=D/'sauvegardes'/f'291_integrale_avant_publication_{datetime.datetime.now():%Y%m%d-%H%M%S}.json'
destination.write_text(serializers.serialize('json',objects,indent=1),encoding='utf-8')
assert len(json.loads(destination.read_text(encoding='utf-8')))==len(objects)
print(f'Sauvegarde intégrale relue : {len(objects)} objets ; {destination.name}')
for nom in ['importer_v1.py','titres_docs.py','retirer_exercices.py']:
    print(f'--- Simulation {nom} (notion 291 uniquement) ---')
    sys.argv=['x',str(D)]
    exec(compile((O/nom).read_text(encoding='utf-8'),str(O/nom),'exec'),{'__name__':'__main__'})
