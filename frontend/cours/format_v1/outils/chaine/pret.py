"""pret.py <dossier> : etat.json -> pret (UTF-8 sans BOM)."""
import json
import os
import sys
import datetime

D = sys.argv[1]
p = os.path.join(D, 'etat.json')
e = json.load(open(p, encoding='utf-8-sig'))
agent = e.get('agent') or ('coordinateur-' + os.path.basename(D).split('_')[0])
open(p, 'w', encoding='utf-8').write(json.dumps({'statut': 'pret', 'agent': agent, 'maj': datetime.date.today().isoformat()}, ensure_ascii=False) + '\n')
print('pret', agent)
