from pathlib import Path
D=Path(__file__).resolve().parent
p=D/'296_rediger.py';s=p.read_text(encoding='utf-8')
s=s.replace('dixièmes entiers','dixièmes complets').replace('centièmes entiers','centièmes complets')
s=s.replace('Compter les millièmes strictement après $916$ et avant $920$ dans la trente-quatrième unité.','Compter les millièmes strictement entre les deux positions en kilomètres.')
s=s.replace(r'Compléter les écritures décimales de $\frac12$, $\frac14$ et $\frac34$ en utilisant des centièmes.',r'Compléter les écritures décimales de $\frac12$, $\frac14$ et $\frac34$ en utilisant des centièmes. Écrire aussi $\frac32$, $\frac42$ et $\frac52$ avec un entier et, si besoin, des dixièmes.')
s=s.replace("'Partager les cent cases de l’unité en deux ou en quatre groupes égaux.'","'Partager l’unité en moitiés ou en quarts, puis regrouper les parts.'")
ancien=r"Trois quarts en contiennent $75$ : $\frac34=\frac{75}{100}=0{,}75$.')],r'**$\frac12=0{,}5$ ; $\frac14=0{,}25$ ; $\frac34=0{,}75$.**')"
nouveau=r"Trois quarts en contiennent $75$ : $\frac34=\frac{75}{100}=0{,}75$.'),('Regrouper des demis',r'Trois demis font une unité et un demi : $\frac32=1+\frac12=1{,}5$. Quatre demis font deux unités : $\frac42=2$. Cinq demis font deux unités et un demi : $\frac52=2+\frac12=2{,}5$.')],nl(r'**$\frac12=0{,}5$ ; $\frac14=0{,}25$ ; $\frac34=0{,}75$.**\n\n**$\frac32=1{,}5$ ; $\frac42=2$ ; $\frac52=2{,}5$.**'))"
assert ancien in s
s=s.replace(ancien,nouveau)
s=s.replace(r"r'$0{,}5$ ; $0{,}25$ ; $0{,}75$.'],",r"nl(r'$0{,}5$ ; $0{,}25$ ; $0{,}75$ ;\n$1{,}5$ ; $2$ ; $2{,}5$.')],")
s=s.replace(r'$C$ est au cinquième pas : $4{,}235$.',r'$C$ est au quatrième pas : $4{,}234$.')
s=s.replace(r'ou trois pas après $C$',r'ou quatre pas après $C$')
s=s.replace(r'$C$ repère $4{,}235=\frac{4\,235}{1\,000}$',r'$C$ repère $4{,}234=\frac{4\,234}{1\,000}$')
s=s.replace(r'$C=4{,}235=\frac{4\,235}{1\,000}$',r'$C=4{,}234=\frac{4\,234}{1\,000}$')
p.write_text(s,encoding='utf-8')
p=D/'figures/figures.py';s=p.read_text(encoding='utf-8')
s=s.replace("(4230,1,10,{'C':5},{'C':5,'D':8})","(4230,1,10,{'C':4},{'C':4,'D':8})")
s=s.replace('C à 4,235 et D à 4,238','C à 4,234 et D à 4,238')
p.write_text(s,encoding='utf-8')
print('Retouches locales appliquées.')
