from pathlib import Path
p=Path(__file__).resolve().parent/'372_rediger.py'
t=p.read_text(encoding='utf-8')
t=t.replace("'$900 < 970", "r'$900 < 970")
t=t.replace("'On contrôle : $1", "r'On contrôle : $1")
p.write_text(t,encoding='utf-8')
