from pathlib import Path
D=Path(__file__).resolve().parent
code=(D.parent/'371_decomposer-et-echanger/371_qa.py').read_text(encoding='utf-8')
code=code.replace('mobile-c372-','mobile-c391-').replace('mobile-f310-','mobile-f329-').replace('371_','390_')
exec(compile(code,str(D/'390_qa.py'),'exec'))
