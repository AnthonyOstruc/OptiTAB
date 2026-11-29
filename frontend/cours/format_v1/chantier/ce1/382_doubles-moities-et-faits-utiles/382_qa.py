from pathlib import Path
D=Path(__file__).resolve().parent
code=(D.parent/'371_decomposer-et-echanger/371_qa.py').read_text(encoding='utf-8')
code=code.replace('mobile-c372-','mobile-c383-').replace('mobile-f310-','mobile-f321-').replace('371_','382_')
exec(compile(code,str(D/'382_qa.py'),'exec'))
