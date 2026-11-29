from pathlib import Path
import re
D=Path(__file__).resolve().parent
for name in ['cours_302.txt','fiche_240.txt','exercices.txt']:
 p=D/name;s=p.read_text(encoding='utf8')
 s=re.sub(r'(?<=\$) (?=(?:mm|cm|dm|dam|hm|km|m|mg|cg|dg|dag|hg|kg|g|t|mL|cL|dL|daL|hL|L)\b)','\u00a0',s)
 p.write_text(s,encoding='utf8')
