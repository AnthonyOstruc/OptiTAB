from pathlib import Path
D=Path(__file__).resolve().parent
code=(D.parent/'371_decomposer-et-echanger/371_qa.py').read_text(encoding='utf-8')
code=code.replace('mobile-c372-','mobile-c390-').replace('mobile-f310-','mobile-f328-').replace('371_','389_')
code=code.replace('[1,5,10]','[1,2,5,7,10]')
exec(compile(code,str(D/'389_qa.py'),'exec'))
