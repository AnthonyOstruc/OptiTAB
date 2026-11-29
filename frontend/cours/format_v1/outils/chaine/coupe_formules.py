"""coupe_formules.py <dossier> [--appliquer] : coupe les formules en ligne trop larges (> 28 caractères visibles)
du cours, de la fiche et des exercices au dernier signe = ou ≈ : « $A = B = C$ » devient « $A = B$, soit $C$ ».
Sans --appliquer : simple liste. Les formules qu'on ne sait pas couper sont signalées."""
import glob
import io
import os
import re
import sys


def visible(s):
    s = re.sub(r"\\(mathrm|text|ce|operatorname)\{([^{}]*)\}", r"\2", s)
    for _ in range(3):
        s = re.sub(r"\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}",
                   lambda m: m.group(1) if len(m.group(1)) > len(m.group(2)) else m.group(2), s)
    s = re.sub(r"\\(times|cdot|approx|leq|geq|le|ge|lt|gt|quad|qquad|longrightarrow|rightarrow|to|iff)\b", " x ", s)
    s = re.sub(r"\\(eta|Delta|rho|tau|lambda|sigma|mu|pi|theta|omega|alpha|beta|gamma|varphi|phi|Pi|varepsilon|ell)\b", "x", s)
    s = re.sub(r"\\(sin|cos|tan|log|ln|exp|sum)\b", "fff", s)
    s = re.sub(r"\\[a-zA-Z]+", "", s)
    s = s.replace("{,}", ",").replace("->", ">")
    s = re.sub(r"[{}&^_\\]", "", s)
    return len(s.replace(" ", ""))


def niveau0(f):
    """positions des séparateurs ' = ' et ' \\approx ' hors accolades."""
    pos, prof = [], 0
    for i, c in enumerate(f):
        if c == '{':
            prof += 1
        elif c == '}':
            prof -= 1
        elif prof == 0:
            for sep in (' = ', ' \\approx '):
                if f.startswith(sep, i):
                    pos.append((i, sep))
    return pos


def traite(p):
    t = io.open(p, encoding='utf-8').read()
    blocs = re.split(r"(```.*?```|\$\$.*?\$\$)", t, flags=re.S)
    compte, rates = [0], []

    def coupe(m):
        f = m.group(1)
        if visible(f) <= 28:
            return m.group(0)
        mce = re.fullmatch(r"\\ce\{([^{}]*) -> ([^{}]*)\}", f)
        if mce:
            a, b = mce.group(1), mce.group(2)
            ga, gb = r"\ce{" + a + "}", r"\ce{-> " + b + "}"
            if visible(ga) <= 28 and visible(gb) <= 28:
                compte[0] += 1
                return f"${ga}$ ${gb}$"
            rates.append(f)
            return m.group(0)
        seps = niveau0(f)
        if len(seps) < 2:
            rates.append(f)
            return m.group(0)
        i, sep = seps[-1]
        a, b = f[:i], f[i + len(sep):]
        if visible(a) > 28 or visible(b) > 28:
            rates.append(f)
            return m.group(0)
        compte[0] += 1
        return f"${a}$, soit ${b}$"

    for k in range(0, len(blocs), 2):
        blocs[k] = re.sub(r"\$([^$\n]+)\$", coupe, blocs[k])
    print(os.path.basename(p), compte[0], 'formule(s) coupée(s)')
    for f in rates:
        print('  À COUPER À LA MAIN :', f)
    if '--appliquer' in sys.argv and compte[0]:
        io.open(p, 'w', encoding='utf-8').write(''.join(blocs))


D = sys.argv[1]
for p in [os.path.join(D, 'exercices.txt')] + glob.glob(os.path.join(D, 'cours_*.txt')) + glob.glob(os.path.join(D, 'fiche_*.txt')):
    traite(p)
