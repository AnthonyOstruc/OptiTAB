"""coupe_blocs.py <dossier> [--appliquer] : coupe les formules en bloc ($$…$$) trop larges (> 30 caractères
visibles, même mesure que verif_pied.py) du cours, de la fiche et des exercices.

- « $$A = B = C$$ » sur une ligne devient un bloc aligned : « A &= B \\\\ &= C ».
  Si la première ligne reste trop large, le membre de gauche passe seul sur sa ligne.
- Une ligne trop large d'un bloc aligned (« X &= A + B + C \\\\ ») est coupée avant un « + » ou un « - »
  de niveau 0, le plus près possible du milieu : « X &= A + B \\\\ &\\quad + C ».
Sans --appliquer : simple liste. Les lignes qu'on ne sait pas couper sont signalées."""
import glob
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


LIM = 30
LIM_LIGNE = 27  # verif_pied compte aussi les retours à la ligne qui entourent les lignes d’un bloc aligned


def seps(f, motifs):
    pos, prof = [], 0
    for i, c in enumerate(f):
        if c == "{":
            prof += 1
        elif c == "}":
            prof -= 1
        elif prof == 0:
            for sep in motifs:
                if f.startswith(sep, i):
                    pos.append((i, sep))
    return pos


def coupe_somme(ligne):
    """Coupe une ligne « X &= A + B + C » avant un + ou un - de niveau 0. Renvoie une liste de lignes."""
    if visible(ligne) <= LIM_LIGNE:
        return [ligne]
    k = ligne.find("&")
    debut = k + 2 if ligne[k:k + 2] == "&=" else (k + 1 if k >= 0 else 0)
    # 1) un nouveau signe = ou ≈ après le premier : la suite passe sur une nouvelle ligne « &= … » / « &\approx … »
    for i, s in seps(ligne, (" = ", " \\approx ")):
        if i > debut:
            g, d = ligne[:i], "&" + ligne[i + 1:].lstrip()
            if visible(g) <= LIM_LIGNE:
                reste = coupe_somme(d)
                if reste is not None:
                    return [g.rstrip()] + reste
    # 2) sinon, avant un +, un - ou un × de niveau 0
    cand = [(i, s) for i, s in seps(ligne, (" + ", " - ")) if i > debut]
    if not cand:
        cand = [(i, s) for i, s in seps(ligne, (" \\times ",)) if i > debut]
    if not cand:
        # 3) en dernier recours : le membre de gauche passe seul sur sa ligne
        if k > 0 and visible(ligne[:k]) <= LIM_LIGNE:
            reste = coupe_somme("&" + ligne[k + 1:].strip())
            return None if reste is None else ["&" + ligne[:k].strip()] + reste
        return None
    meilleur = None
    for i, s in cand:
        g, d = ligne[:i], "&\\quad " + ligne[i + 1:].lstrip()
        if visible(g) <= LIM_LIGNE:
            score = max(visible(g), visible(d))
            if meilleur is None or score < meilleur[0]:
                meilleur = (score, g.rstrip(), d)
    if meilleur is None:
        return None
    reste = coupe_somme(meilleur[2])
    return None if reste is None else [meilleur[1]] + reste


def traite_bloc(corps):
    """corps : contenu entre $$ et $$. Renvoie le nouveau contenu, ou None si rien à faire / impossible."""
    lignes = corps.split("\\\\")
    if all(visible(l.replace(r"\begin{aligned}", "").replace(r"\end{aligned}", "")) <= LIM for l in lignes):
        return corps
    if "aligned" not in corps:
        f = corps.strip()
        parts, prec = [], 0
        for i, s in seps(f, (" = ",)):
            parts.append(f[prec:i])
            prec = i + len(s)
        parts.append(f[prec:])
        if len(parts) < 2:
            return None
        rangs = [f"{parts[0].strip()} &= {parts[1].strip()}"] + [f"&= {p.strip()}" for p in parts[2:]]
        if visible(rangs[0]) > LIM_LIGNE:
            rangs = [f"&{parts[0].strip()}"] + [f"&= {p.strip()}" for p in parts[1:]]
        out = []
        for r in rangs:
            c = coupe_somme(r)
            if c is None:
                return None
            out += c
        return "\n\\begin{aligned}\n" + " \\\\\n".join(out) + "\n\\end{aligned}\n"
    # bloc aligned : on coupe chaque ligne trop large
    m = re.match(r"(\s*\\begin\{aligned\}\s*)(.*?)(\s*\\end\{aligned\}\s*)$", corps, re.S)
    if not m:
        return None
    rangs = [r.strip() for r in m.group(2).split("\\\\")]
    out = []
    for r in rangs:
        c = coupe_somme(r)
        if c is None:
            return None
        out += c
    return "\n\\begin{aligned}\n" + " \\\\\n".join(out) + "\n\\end{aligned}\n"


def traite(p, appliquer):
    t = open(p, encoding="utf-8").read()
    problemes, n = [], 0

    def rempl(m):
        nonlocal n
        nouveau = traite_bloc(m.group(1))
        if nouveau is None:
            problemes.append(m.group(1).strip()[:100])
            return m.group(0)
        if nouveau != m.group(1):
            n += 1
        return "$$" + nouveau + "$$"
    t2 = re.sub(r"\$\$(.*?)\$\$", rempl, t, flags=re.S)
    if appliquer and t2 != t:
        open(p, "w", encoding="utf-8").write(t2)
    return n, problemes


if __name__ == "__main__":
    d = sys.argv[1]
    app = "--appliquer" in sys.argv
    for p in sorted(glob.glob(os.path.join(d, "cours_*.txt")) + glob.glob(os.path.join(d, "fiche_*.txt")) + [os.path.join(d, "exercices.txt")]):
        n, pb = traite(p, app)
        print(f"{os.path.basename(p)} : {n} bloc(s) coupé(s)" + ("" if app else " (simulation)"))
        for x in pb:
            print("   impossible :", x)
