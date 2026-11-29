"""Sauvegarde locale avant la publication autorisée le 22 novembre 2026."""
from pathlib import Path
import datetime,hashlib,json,shutil,sys
root=Path(__file__).resolve().parent
ident=int(sys.argv[1]);d=next(root.glob(f'{ident}_*'))
stamp=datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
dest=d/f'{ident}_avant_publication_{stamp}';dest.mkdir()
shutil.copytree(d/'source_en_ligne',dest/'source_en_ligne')
for p in d.iterdir():
 if p.is_file() and (p.suffix in ['.txt','.json','.md'] or p.name.startswith('verif_')):shutil.copy2(p,dest/p.name)
(dest/'figures').mkdir()
for name in ['plan.json','correspondance.json','figures.py']:
 p=d/'figures'/name
 if p.exists():shutil.copy2(p,dest/'figures'/name)
manifest={p.relative_to(d).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in (d/'figures/images').glob('*.png')}
(dest/'figures/empreintes_images.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
print(dest)
