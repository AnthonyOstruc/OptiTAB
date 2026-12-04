# -*- coding: utf-8 -*-
r"""Coupe les formules en ligne trop longues pour un téléphone (utilisé par construire_quiz.py).

Sur un téléphone, une formule en ligne plus large que la colonne est réduite par le site jusqu'à devenir
illisible (calculs enchaînés « a = b = c ≈ d »). On la coupe donc AVANT chaque signe de relation de premier
niveau (=, ≈, <, >, ≤, ≥, ⇔, ⇒, ≠) en plusieurs formules voisines : « $a = b$ $= c$ », que le navigateur peut
renvoyer à la ligne. Rien n'est coupé à l'intérieur d'accolades, de \left…\right, de parenthèses ou
d'environnements \begin…\end ; les formules centrées ($$…$$) et le code (``` et `) ne sont pas touchés.
Le texte source des quiz reste inchangé : la coupure n'est faite que dans le JSON publié.

    python quiz_coupure.py "<texte>"      (essai)
"""
import re
import sys

LARGEUR_COUPE = 25        # au-delà (en « caractères » de largeur estimée), la formule est coupée
LARGEUR_MAX = 22          # largeur visée d'un morceau (≈ largeur utile d'une explication sur téléphone)
RELATIONS = ("\\Leftrightarrow", "\\Rightarrow", "\\approx", "\\simeq", "\\leqslant", "\\geqslant", "\\leq",
             "\\geq", "\\neq", "\\le", "\\ge", "=", "<", ">")
FONCTIONS = {"sin", "cos", "tan", "ln", "exp", "log", "lim", "max", "min", "arctan", "arcsin", "arccos", "sh", "ch", "th"}
REL_NOMS = {"approx", "simeq", "leq", "geq", "le", "ge", "neq", "leqslant", "geqslant", "in", "to", "mapsto",
            "Leftrightarrow", "Rightarrow", "iff", "implies", "longrightarrow", "rightarrow", "equiv", "propto", "sim"}


def _groupe(tex, i):
    """Argument d'une commande à partir de i : {…} ou un seul élément. Renvoie (contenu, nouvel indice)."""
    while i < len(tex) and tex[i] == " ":
        i += 1
    if i >= len(tex):
        return "", i
    if tex[i] == "{":
        prof, j = 0, i
        while j < len(tex):
            if tex[j] == "\\":
                j += 2
                continue
            if tex[j] == "{":
                prof += 1
            elif tex[j] == "}":
                prof -= 1
                if prof == 0:
                    return tex[i + 1:j], j + 1
            j += 1
        return tex[i + 1:], len(tex)
    if tex[i] == "\\":
        m = re.match(r"\\([A-Za-z]+|.)", tex[i:])
        return m.group(0), i + len(m.group(0))
    return tex[i], i + 1


def largeur(tex):
    """Largeur affichée approximative d'une formule, en « caractères » (fractions : la plus large des deux lignes)."""
    w, i = 0.0, 0
    while i < len(tex):
        c = tex[i]
        if c == "\\":
            m = re.match(r"\\([A-Za-z]+|.)", tex[i:])
            nom = m.group(1)
            i += len(m.group(0))
            if nom in ("frac", "dfrac", "tfrac", "cfrac"):
                a, i = _groupe(tex, i)
                b, i = _groupe(tex, i)
                w += (0.75 if nom == "tfrac" else 1) * max(largeur(a), largeur(b)) + 0.4
            elif nom == "sqrt":
                if i < len(tex) and tex[i] == "[":
                    i = tex.index("]", i) + 1
                a, i = _groupe(tex, i)
                w += largeur(a) + 1
            elif nom in ("left", "right", "big", "Big", "bigg", "Bigg"):
                _, i = _groupe(tex, i)
                w += 0.8
            elif nom in ("begin", "end"):
                _, i = _groupe(tex, i)
                w += 4
            elif nom in FONCTIONS:
                w += 0.9 * len(nom) + 0.3
            elif nom in REL_NOMS:
                w += 2.4
            elif nom in ("times", "cdot", "pm", "mp", "div"):
                w += 1.6
            elif nom == ",":
                w += 0.3
            elif nom in (" ", ";", ":"):
                w += 0.5
            elif nom == "quad":
                w += 2
            elif nom == "qquad":
                w += 4
            elif nom == "!":
                w -= 0.2
            elif nom in ("mathrm", "text", "mathbf", "mathit", "operatorname", "textrm", "boldsymbol", "mathcal",
                         "vec", "overrightarrow", "bar", "hat", "overline", "underline", "ce", "pu", "textbf"):
                a, i = _groupe(tex, i)
                w += largeur(a)
            else:
                w += 1
        elif c == "{":
            a, i = _groupe(tex, i)
            w += 0.3 if a == "," else largeur(a)
        elif c in "^_":
            a, i = _groupe(tex, i + 1)
            w += 0.7 * largeur(a)
        elif c in "=<>":
            w += 2
            i += 1
        elif c in "+-":
            w += 1.6
            i += 1
        elif c == " ":
            i += 1
        elif c in "()[]|":
            w += 0.8
            i += 1
        else:
            w += 1
            i += 1
    return w


def visible(tex):
    """Compatibilité : largeur estimée arrondie."""
    return round(largeur(tex))


def _coupures(seg):
    """Positions (indices) des relations de premier niveau, ou None si la formule n'est pas sûre à couper."""
    pos, prof, i = [], 0, 0
    while i < len(seg):
        c = seg[i]
        if c == "\\":
            m = re.match(r"\\([A-Za-z]+|.)", seg[i:])
            mot = m.group(0)
            if mot in ("\\left", "\\begin"):
                prof += 1
            elif mot in ("\\right", "\\end"):
                prof -= 1
            elif prof == 0 and mot in RELATIONS and not re.match(r"[A-Za-z]", seg[i + len(mot):i + len(mot) + 1] or " "):
                pos.append(i)
            i += len(mot)
            continue
        if c in "{(":
            prof += 1
        elif c in "})":
            prof -= 1
        elif prof == 0 and c in "=<>":
            pos.append(i)
        if prof < 0:
            return None
        i += 1
    return pos if prof == 0 else None


def _couper_ce(seg):
    r"""Équation chimique seule « \ce{A + B -> C + D} » : coupée avant la flèche ou le signe =
    (« \ce{A + B} \ce{-> C + D} », rendu identique par mhchem) ; None si ce n'est pas une équation seule."""
    m = re.fullmatch(r"\\ce\{(.*)\}", seg.strip(), re.S)
    if not m or "\\ce" in m.group(1):
        return None
    parts = re.split(r"\s+(?=(?:->|<=>|<->|=)\s)", m.group(1).strip())
    if len(parts) < 2:
        return None
    return [f"\\ce{{{p.strip()}}}" for p in parts]


def couper_formule(seg):
    """« a = b = c » -> ['a = b', '= c'] si la formule est trop longue ; sinon [seg]."""
    if largeur(seg) <= LARGEUR_COUPE:
        return [seg]
    ce_parts = _couper_ce(seg)
    if ce_parts:
        return ce_parts
    pos = _coupures(seg)
    if not pos:
        return [seg]
    bornes = [0] + [p for p in pos if p > 0] + [len(seg)]
    morceaux = [seg[a:b].strip() for a, b in zip(bornes[:-1], bornes[1:]) if seg[a:b].strip()]
    groupes = [morceaux[0]]
    for m in morceaux[1:]:
        if largeur(groupes[-1] + " " + m) <= LARGEUR_MAX:
            groupes[-1] = groupes[-1] + " " + m
        else:
            groupes.append(m)
    return groupes


_CODE = re.compile(r"```.*?```|`[^`\n]*`|\$\$.*?\$\$", re.S)
_MATH = re.compile(r"(?<![\\$])\$(?!\$)(.+?)(?<![\\$])\$(?!\$)", re.S)


def couper_texte(texte):
    """Applique couper_formule à toutes les formules en ligne d'un texte (hors code et formules centrées)."""
    if not isinstance(texte, str) or "$" not in texte:
        return texte, 0
    n = 0
    sortie, debut = [], 0

    def traiter(bout):
        nonlocal n

        def rempl(m):
            nonlocal n
            g = couper_formule(m.group(1))
            if len(g) > 1:
                n += 1
            return " ".join(f"${x}$" for x in g)
        return _MATH.sub(rempl, bout)

    for m in _CODE.finditer(texte):
        sortie.append(traiter(texte[debut:m.start()]))
        sortie.append(m.group(0))
        debut = m.end()
    sortie.append(traiter(texte[debut:]))
    return "".join(sortie), n


if __name__ == "__main__":
    print(couper_texte(sys.argv[1])[0])
