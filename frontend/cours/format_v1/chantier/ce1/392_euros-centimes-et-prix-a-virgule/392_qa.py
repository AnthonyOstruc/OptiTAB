from pathlib import Path
D=Path(__file__).resolve().parent
code=(D.parent/'371_decomposer-et-echanger/371_qa.py').read_text(encoding='utf-8')
code=code.replace('mobile-c372-','mobile-c393-').replace('mobile-f310-','mobile-f331-').replace('371_','392_')
exec(compile(code,str(D/'392_qa.py'),'exec'))
