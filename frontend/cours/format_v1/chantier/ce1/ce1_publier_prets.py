"""Rattrapage autorisé des chapitres prêts, strictement un par un, avec arrêt sur défaut."""
import json
import os
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
repo = root.parents[4]
backend = repo / 'backend'
env = dict(os.environ, PYTHONUTF8='1', PYTHONIOENCODING='utf-8', CE1_ROOT=str(root))

def lancer(args, cwd, log):
    result = subprocess.run(list(map(str,args)), cwd=cwd, env=env, capture_output=True, text=True, encoding='utf-8', errors='replace')
    with log.open('a', encoding='utf-8') as f:
        f.write(result.stdout + result.stderr)
    print(result.stdout[-1300:], flush=True)
    if result.returncode:
        print(result.stderr[-2000:], flush=True)
        raise SystemExit(f'ARRÊT code {result.returncode} : voir {log}')

for ident in map(int, sys.argv[1:]):
    d = next(root.glob(f'{ident}_*'))
    log = d / f'{ident}_publication_20261123.log'
    print(f'=== CHAPITRE {ident} ===', flush=True)
    etat = json.loads((d/'etat.json').read_text(encoding='utf-8'))
    if etat['statut'] != 'importe':
        assert etat['statut'] == 'pret'
        lancer([sys.executable, root/'ce1_prepublication_20261122.py', ident], repo, log)
        relatif = 'chantier/ce1/' + d.name
        lancer(['C:/Program Files/Git/bin/bash.exe', '-c', f'bash frontend/cours/format_v1/outils/chaine/publie.sh ce1 {relatif} {ident}'], repo, log)
        assert json.loads((d/'etat.json').read_text(encoding='utf-8'))['statut'] == 'importe', 'Import non confirmé'
    # Preuve propre au chapitre : ne jamais lire un fichier temporaire partagé
    # qu'une autre session de publication peut remplacer ou alimenter.
    rendu = subprocess.run(['node', str(d/f'{ident}_capturer.mjs'), str(d/'apercu.html'), '--rapide'], cwd=repo, env=env, capture_output=True, text=True, encoding='utf-8')
    (d/f'{ident}_controle_apercu_publication.log').write_text(rendu.stdout+rendu.stderr, encoding='utf-8')
    vues = [x for x in rendu.stdout.splitlines() if x.startswith('[mobile]') or x.startswith('[desktop]')]
    assert rendu.returncode == 0 and len(vues) == 64, 'Contrôle de rendu propre au chapitre incomplet'
    assert 'Aucun problème détecté' in rendu.stdout, 'Défaut du rendu du chapitre'
    print(f'Rendu indépendant {ident} : 64 vues conformes.', flush=True)
    env['CE1_NOTION'] = str(ident)
    cmd = f"exec(open({str(root/'ce1_controle_publication.py')!r},encoding='utf-8').read())"
    lancer([backend/'venv/Scripts/python.exe', 'manage.py', 'shell', '-c', cmd], backend, log)
    cmd = f"import sys;sys.argv=['x','{ident}'];exec(open({str(root.parent.parent/'outils/exporter.py')!r},encoding='utf-8').read())"
    lancer([backend/'venv/Scripts/python.exe', 'manage.py', 'shell', '-c', cmd], backend, log)
    lancer([sys.executable, root/'ce1_finaliser_publication.py', ident], repo, log)
    print(f'CHAPITRE {ident} EN LIGNE ET CONTRÔLÉ', flush=True)
