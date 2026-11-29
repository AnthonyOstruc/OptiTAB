from pathlib import Path
import sys
D=Path(__file__).resolve().parent
base=D.parent/'371_decomposer-et-echanger/371_qa.py'
code=base.read_text(encoding='utf-8').replace("D=Path(__file__).resolve().parent","D=Path(__file__).resolve().parent")
code=code.replace("mobile-c372-","mobile-c373-").replace("mobile-f310-","mobile-f311-")
code=code.replace("371_","372_").replace("'371_captures'","'372_captures'")
exec(compile(code,str(D/'372_qa.py'),'exec'))
