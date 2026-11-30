# -*- coding: utf-8 -*-
# Vérification complète (29/11) : le verif d'origine, puis les contrôles de la transition texte → images.
import subprocess
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent


def lancer(nom):
    r = subprocess.run([sys.executable, str(ICI / nom)], cwd=ICI, capture_output=True, text=True, encoding='utf-8',
                       env={**__import__('os').environ, 'PYTHONUTF8': '1'})
    sortie = r.stdout.strip()
    mauvais = r.returncode != 0 or any(m in sortie for m in ('ERREUR', '✗', 'ÉCHEC', 'Traceback'))
    if mauvais:
        print(sortie[-3000:])
        print(r.stderr[-3000:])
        print('ÉCHEC dans ' + nom)
        sys.exit(1)
    return (sortie.splitlines() or [''])[-1]


a = lancer('verif_252_origine.py')
b = lancer('verif_transition_252.py')
print(f'TOUT EST JUSTE : {a} ; {b}')
