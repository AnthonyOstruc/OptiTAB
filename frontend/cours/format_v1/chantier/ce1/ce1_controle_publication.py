"""Contrôle strict en lecture seule, lancé par manage.py shell après import."""
import ast
import concurrent.futures
import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import struct
import urllib.request

from cours.models import Cours, CoursImage
from curriculum.models import Exercice, ExerciceImage
from synthesis.models import SynthesisSheet, SynthesisImage

root = Path(__file__).resolve().parent if '__file__' in globals() else Path(os.environ['CE1_ROOT'])
root = Path(os.environ.get('CE1_ROOT', str(root)))
ident = int(os.environ['CE1_NOTION'])
d = next(root.glob(f'{ident}_*'))
outils = root.parent.parent / 'outils'
# Charger uniquement les deux lecteurs purs, sans exécuter le main de l'importeur.
tree = ast.parse((outils / 'importer_v1.py').read_text(encoding='utf-8'))
ns = {'re': re}
for node in tree.body:
    if isinstance(node, ast.FunctionDef) and node.name in ('corps_doc', 'exercices_finaux'):
        exec(compile(ast.Module(body=[node], type_ignores=[]), '<lecteur importeur>', 'exec'), ns)
meta = json.loads((d / 'source_en_ligne/meta.json').read_text(encoding='utf-8'))
correspondance = json.loads((d / 'figures/correspondance.json').read_text(encoding='utf-8'))
exos = ns['exercices_finaux'](d / 'exercices.txt')
os.environ['ATTENDUS'] = json.dumps({str(k): v['titre'] for k, v in exos.items()})
os.environ['COURS'] = str(meta['cours'][0]['id'])
exec(compile((outils / 'chaine/controle_base.py').read_text(encoding='utf-8'), 'controle_base.py', 'exec'))
assert len(exos) == 10 and all(isinstance(k, int) for k in exos), '10 identifiants réels requis'
assert set(Exercice.objects.filter(notion_id=ident).values_list('id', flat=True)) == set(exos), 'liste exercices différente'
for eid, attendu in exos.items():
    e = Exercice.objects.get(id=eid)
    assert e.titre == attendu['titre'] and e.difficulty == attendu['difficulty'], f'titre/difficulté {eid}'
    for champ, texte in attendu['champs'].items():
        assert getattr(e, champ) == texte, f'{eid} {champ}'
    assert e.contenu == attendu['champs']['question'], f'{eid} contenu'
for genre, modele, champ in [('cours', Cours, 'contenu'), ('fiches', SynthesisSheet, 'summary')]:
    for item in meta[genre]:
        prefix = 'cours' if genre == 'cours' else 'fiche'
        path = d / f'{prefix}_{item["id"]}.txt'
        obj = modele.objects.get(id=item['id'])
        assert getattr(obj, champ) == ns['corps_doc'](path), f'{genre} texte'
        titre = path.read_text(encoding='utf-8').splitlines()[0].removeprefix('Titre: ').strip()
        assert obj.titre == titre, f'{genre} titre'

jobs = []
models = {'cours': (CoursImage, 'cours_id'), 'fiches': (SynthesisImage, 'sheet_id'), 'exercices': (ExerciceImage, 'exercice_id')}
for genre, proprietaires in correspondance.items():
    modele, champ = models[genre]
    for oid, figures in proprietaires.items():
        images = {str(im.position): im for im in modele.objects.filter(**{champ: int(oid)})}
        assert set(images) == set(figures), f'positions {genre} {oid}'
        for pos, attendu in figures.items():
            im = images[pos]
            fichier = d / 'figures/images' / attendu['fichier']
            data = fichier.read_bytes()
            w, h = struct.unpack('>II', data[16:24])
            assert (im.width, im.height) == (round(w / 2), round(h / 2)), f'dimensions {oid}/{pos}'
            assert im.alt_text == attendu['alt'][:255], f'alternative {oid}/{pos}'
            jobs.append((im.image.url, hashlib.sha256(data).hexdigest()))

def controle_image(job):
    url, attendu = job
    with urllib.request.urlopen(url, timeout=45) as response:
        contenu = response.read()
    assert hashlib.sha256(contenu).hexdigest() == attendu, f'image distante différente {url}'
    return True

with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    assert all(pool.map(controle_image, jobs))
rapport = {'notion': ident, 'date': datetime.datetime.now().isoformat(), 'lecture_seule': True,
           'cours_et_fiche_identiques': True, 'exercices_identiques': len(exos),
           'images_distantes_identiques': len(jobs), 'identifiants': list(exos)}
(d / f'{ident}_controle_publication.json').write_text(json.dumps(rapport, ensure_ascii=False, indent=2), encoding='utf-8')
print(f'PUBLICATION VÉRIFIÉE {ident} : cours, fiche, 10 exercices et {len(jobs)} images en ligne identiques.')
