from pathlib import Path
import subprocess,sys,ast
D=Path(__file__).resolve().parent
subprocess.run([sys.executable,str(D/'389_figures.py')],check=True)
tree=ast.parse((D/'389_compiler.py').read_text(encoding='utf-8'))
nodes=[]
for node in tree.body:
 if isinstance(node,ast.FunctionDef) and node.name=='build':break
 nodes.append(node)
exec(compile(ast.Module(body=nodes,type_ignores=[]),'<plan>','exec'),{'__file__':str(D/'389_compiler.py'),'__name__':'__plan__'})
for name in ['ex7_en','ex7_cor']:
 run=subprocess.run([sys.executable,str(D.parents[2]/'outils/figures_livre.py'),str(D),name],capture_output=True,text=True,encoding='utf-8')
 (D/f'389_compilation_{name}.log').write_text(run.stdout+run.stderr,encoding='utf-8')
 print(name,run.returncode,run.stdout+run.stderr,flush=True)
 run.check_returncode()
