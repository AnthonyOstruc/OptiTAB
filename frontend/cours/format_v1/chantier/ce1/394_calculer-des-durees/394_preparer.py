from pathlib import Path
D=Path(__file__).resolve().parent
code=(D.parent/'390_longueurs-cm-m-et-km/390_preparer.py').read_text(encoding='utf-8').replace('390','394').replace('20261122','20261123').replace('2026-11-22','2026-11-23')
exec(compile(code,str(__file__),'exec'))
