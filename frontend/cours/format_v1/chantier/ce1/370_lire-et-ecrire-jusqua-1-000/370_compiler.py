from pathlib import Path
import importlib.util
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
D=Path(__file__).resolve().parent
O=D.parents[2]/'outils'
spec=importlib.util.spec_from_file_location('fig370',D/'figures/figures.py')
f=importlib.util.module_from_spec(spec);spec.loader.exec_module(f)
def compile_one(name):
 p=subprocess.run([sys.executable,str(O/'figures_livre.py'),str(D),name],capture_output=True,text=True,encoding='utf-8')
 (D/f'370_compilation_{name}.log').write_text(p.stdout+p.stderr,encoding='utf-8')
 return name,p.returncode,(p.stdout+p.stderr)[-1400:]
with ThreadPoolExecutor(max_workers=4) as pool:
 for name,code,output in pool.map(compile_one,[n for n in f.FIGURES if n!='cours_materiel']):
  print(name,code,output,flush=True)
