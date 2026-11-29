from pathlib import Path
import re
D=Path(__file__).resolve().parent
t=''.join((D/n).read_text(encoding='utf-8') for n in ['cours_375.txt','fiche_313.txt','exercices.txt'])
s=re.sub(r'\$\$(.*?)\$\$|\$([^$\n]+)\$','',t,flags=re.S)
print('\n'.join(l for l in s.splitlines() if '=' in l and not l.startswith('===')))
