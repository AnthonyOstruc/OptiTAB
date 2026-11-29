from pathlib import Path
D=Path(__file__).resolve().parent
s=(D.parent/'326_droites-cercles-et-constructions/326_capturer.mjs').read_text(encoding='utf8').replace("['4497', '4507']","['4512', '4522']")
(D/'327_capturer.mjs').write_text(s,encoding='utf8')
