# -*- coding: utf-8 -*-
r"""Lecture des formules chemfig (topologiques ou semi-développées) pour vérifier les quiz de chimie organique.

    from quiz_chemfig import Molecule
    m = Molecule("-[:30](=[:90]O)-[:-30]-[:30](-[:90])-[:-30]")
    m.brute()        # 'C6H12O'
    m.masse()        # 100.0 (masses arrondies du lycée : C 12,0 ; H 1,0 ; O 16,0 ; N 14,0…)
    m.familles()     # {'cétone'}
    m.noms()         # {'4-méthylpentan-2-one'} (formes admises, locant omis quand il est imposé)
    m.empreinte()    # empreinte du graphe : deux dessins de la même molécule ont la même

Sous-ensemble chemfig lu : liaisons -, =, ~ (options [..] ignorées), branches ( ), cycles *n( ), atomes écrits
(OH, NH_2, H_3C, \G{O}…). Un sommet vide est un carbone qui porte les hydrogènes sous-entendus ; les autres
atomes portent exactement les hydrogènes écrits. Les valences sont contrôlées (C 4, N 3, O 2, halogènes 1).
Nomenclature : molécules sans cycle, un groupe principal (acide, ester, amide, aldéhyde, cétone, alcool, amine,
liaison C=C ou aucun), substituants méthyle, éthyle, propyle, halogènes ; règles du programme de Terminale.
"""
import re
from collections import Counter
from itertools import combinations

ORDRE = {"-": 1, "=": 2, "~": 3}
MASSES = {"C": 12.0, "H": 1.0, "O": 16.0, "N": 14.0, "Cl": 35.5, "Br": 79.9, "F": 19.0, "I": 126.9}
VALENCE = {"C": 4, "O": 2, "N": 3, "Cl": 1, "Br": 1, "F": 1, "I": 1, "H": 1}
HALO = {"F": "fluoro", "Cl": "chloro", "Br": "bromo", "I": "iodo"}
RACINE = {1: "méth", 2: "éth", 3: "prop", 4: "but", 5: "pent", 6: "hex", 7: "hept", 8: "oct"}
MULT = {2: "di", 3: "tri", 4: "tétra"}


def _texte_propre(t):
    t = re.sub(r"\\textcolor\{[^{}]*\}", "", t)
    t = re.sub(r"\\[a-zA-Z]+", "", t)
    return re.sub(r"[{}_^\s]", "", t)


def brute_txt(compte):
    """Counter -> 'C6H12O' (ordre de Hill : C, H, puis alphabétique)."""
    ordre = [e for e in ("C", "H") if compte.get(e)] + sorted(e for e in compte if e not in ("C", "H") and compte[e])
    return "".join(e + (str(compte[e]) if compte[e] > 1 else "") for e in ordre)


def masse_txt(brute):
    return sum(MASSES[e] * (int(n) if n else 1) for e, n in re.findall(r"([A-Z][a-z]?)(\d*)", brute))


class Molecule:
    def __init__(self, code):
        self.code = code
        self.at = []      # dicts : texte, el (élément lourd ou 'H' ou 'fin'), h, elements (Counter), implicite
        self.li = []      # (a, b, ordre)
        self._s, self._i = code, 0
        self._chaine(None)
        if self._i != len(self._s):
            raise ValueError(f"chemfig non lu après la position {self._i} : {code}")
        self._finir()

    # ------------------------------------------------------------------ lecture
    def _atome(self, texte):
        brut = texte
        if "cdots" in texte or "dots" in texte or _texte_propre(texte) in ("R", "R'"):
            self.at.append(dict(texte=brut, el="fin", h=0, elements=Counter(), implicite=False))
            return len(self.at) - 1
        t = _texte_propre(texte)
        el = Counter()
        for e, n in re.findall(r"([A-Z][a-z]?)(\d*)", t):
            el[e] += int(n) if n else 1
        if re.sub(r"([A-Z][a-z]?)(\d*)", "", t):
            raise ValueError(f"atome illisible : {texte!r}")
        lourds = [e for e in el if e != "H"]
        if not t:
            d = dict(texte=brut, el="C", h=None, elements=Counter(), implicite=True)
        elif lourds:
            d = dict(texte=brut, el=lourds[0] if sum(el[e] for e in lourds) == 1 else "multi", h=el["H"],
                     elements=el, implicite=False)
        else:
            d = dict(texte=brut, el="H", h=0, elements=el, implicite=False)
        self.at.append(d)
        return len(self.at) - 1

    def _lire_texte(self):
        s, i, prof = self._s, self._i, 0
        while i < len(s):
            c = s[i]
            if c == "{":
                prof += 1
            elif c == "}":
                prof -= 1
            elif prof == 0 and c in "-=~()*":
                break
            i += 1
        t, self._i = s[self._i:i], i
        return t

    def _chaine(self, cur, cycle=None):
        s, nb = self._s, 0
        while self._i < len(s):
            c = s[self._i]
            if c == ")":
                break
            if c == "(":
                self._i += 1
                self._chaine(cur)
                assert s[self._i] == ")", self.code
                self._i += 1
            elif c == "*":
                m = re.match(r"\*(\d+)\(", s[self._i:])
                self._i += m.end()
                if cur is None:
                    cur = self._atome("")
                self._chaine(cur, cycle=(cur, int(m.group(1))))
                assert s[self._i] == ")", self.code
                self._i += 1
            elif c in ORDRE:
                self._i += 1
                if self._i < len(s) and s[self._i] == "[":
                    self._i = s.index("]", self._i) + 1
                if cur is None:
                    cur = self._atome("")
                nb += 1
                if cycle and nb == cycle[1]:
                    self.li.append((cur, cycle[0], ORDRE[c]))
                    cur = cycle[0]
                else:
                    nouveau = self._atome(self._lire_texte())
                    self.li.append((cur, nouveau, ORDRE[c]))
                    cur = nouveau
            else:
                if cur is not None:
                    raise ValueError(f"deux atomes sans liaison : {self.code}")
                cur = self._atome(self._lire_texte())
        if cycle:
            assert nb == cycle[1], f"cycle incomplet ({nb}/{cycle[1]}) : {self.code}"
        return cur

    def _finir(self):
        deg = Counter()
        for a, b, o in self.li:
            deg[a] += o
            deg[b] += o
        self.deg = deg
        for k, a in enumerate(self.at):
            if a["implicite"]:
                a["h"] = 4 - deg[k]
                if a["h"] < 0:
                    raise ValueError(f"carbone à plus de 4 liaisons : {self.code}")
        # graphe des atomes lourds : les H dessinés comme atomes sont rattachés à leur voisin
        self.voisins = {k: [] for k, a in enumerate(self.at) if a["el"] not in ("H",)}
        for a, b, o in self.li:
            ea, eb = self.at[a]["el"], self.at[b]["el"]
            if ea == "H" and eb != "H":
                self.at[b]["h"] += 1
            elif eb == "H" and ea != "H":
                self.at[a]["h"] += 1
            else:
                self.voisins[a].append((b, o))
                self.voisins[b].append((a, o))
        for k in self.voisins:
            a = self.at[k]
            if a["el"] in VALENCE:
                v = sum(o for _, o in self.voisins[k]) + a["h"]
                if v != VALENCE[a["el"]]:
                    raise ValueError(f"valence de {a['el']} = {v} (atome {a['texte']!r}) : {self.code}")

    # ------------------------------------------------------------------ formule brute, masse
    def compte(self):
        c = Counter()
        for a in self.at:
            if a["el"] == "fin":
                continue
            if a["implicite"]:
                c["C"] += 1
                c["H"] += a["h"]
            else:
                c.update(a["elements"])
        return c

    def brute(self):
        return brute_txt(self.compte())

    def masse(self):
        return round(sum(MASSES[e] * n for e, n in self.compte().items()), 6)

    # ------------------------------------------------------------------ graphe
    def _lourds(self):
        return [k for k in self.voisins if self.at[k]["el"] not in ("fin", "multi")]

    def empreinte(self):
        """Raffinement des couleurs (Weisfeiler-Lehman) : exact pour les arbres et les petites molécules du lycée."""
        ks = self._lourds()
        coul = {k: f"{self.at[k]['el']}{self.at[k]['h']}" for k in ks}
        for _ in range(len(ks)):
            nouv = {k: coul[k] + "(" + ",".join(sorted(f"{o}{coul[v]}" for v, o in self.voisins[k] if v in coul)) + ")"
                    for k in ks}
            table = {c: str(i) for i, c in enumerate(sorted(set(nouv.values())))}
            if len(set(nouv.values())) == len(set(coul.values())):
                coul = nouv
                break
            coul = {k: table[nouv[k]] for k in ks}
        return tuple(sorted(Counter(coul.values()).items())), self.brute()

    def _el(self, k):
        return self.at[k]["el"]

    def groupes(self):
        """Liste de (famille, carbone porteur, atomes du groupe)."""
        res, pris = [], set()
        for k in self.voisins:
            if self._el(k) != "C":
                continue
            o2 = [v for v, o in self.voisins[k] if o == 2 and self._el(v) == "O"]
            if not o2:
                continue
            autres = [v for v, o in self.voisins[k] if v != o2[0]]
            ox = [v for v in autres if self._el(v) == "O"]
            nx = [v for v in autres if self._el(v) == "N"]
            if ox and self.at[ox[0]]["h"] >= 1:
                res.append(("acide carboxylique", k, {o2[0], ox[0]}))
                pris |= {o2[0], ox[0]}
            elif ox:
                res.append(("ester", k, {o2[0], ox[0]}))
                pris |= {o2[0], ox[0]}
            elif nx:
                res.append(("amide", k, {o2[0], nx[0]}))
                pris |= {o2[0], nx[0]}
            elif self.at[k]["h"] >= 1:
                res.append(("aldéhyde", k, {o2[0]}))
                pris.add(o2[0])
            else:
                res.append(("cétone", k, {o2[0]}))
                pris.add(o2[0])
        for k in self.voisins:
            e = self._el(k)
            if k in pris:
                continue
            cs = [v for v, o in self.voisins[k] if self._el(v) == "C"]
            if e == "O" and self.at[k]["h"] == 1 and cs:
                tetra = all(o == 1 for _, o in self.voisins[cs[0]])
                res.append(("alcool" if tetra else "énol", cs[0], {k}))
            elif e == "O" and len(cs) == 2:
                res.append(("oxyde", cs[0], {k}))
            elif e == "N" and cs:
                res.append(("amine", cs[0], {k}))
            elif e in HALO and cs:
                res.append(("halogénoalcane", cs[0], {k}))
        vus = set()
        for a, b, o in self.li:
            if o == 2 and self._el(a) == "C" and self._el(b) == "C" and (a, b) not in vus:
                vus.add((a, b))
                res.append(("alcène", a, {a, b}))
        return res

    def familles(self):
        return {f for f, _, _ in self.groupes()}

    # ------------------------------------------------------------------ nomenclature
    def _carbones(self):
        return [k for k in self.voisins if self._el(k) == "C"]

    def _cvois(self, k, interdits=()):
        return [v for v, o in self.voisins[k] if self._el(v) == "C" and v not in interdits]

    def _chemins(self, cs):
        """Tous les chemins simples entre carbones de l'ensemble cs (molécule sans cycle)."""
        res = []

        def prolonge(ch):
            res.append(ch)
            for v in self._cvois(ch[-1]):
                if v in cs and v not in ch:
                    prolonge(ch + [v])

        for k in cs:
            prolonge([k])
        return res

    def _substituant(self, depart, venant):
        """Nom d'un substituant carboné (méthyle, éthyle, propyle) partant de `depart`."""
        n, cur, prec = 1, depart, venant
        while True:
            suite = [v for v in self._cvois(cur) if v != prec]
            if any(self._el(v) != "C" for v, _ in self.voisins[cur] if v != prec) or len(suite) > 1:
                return None
            if not suite:
                return RACINE[n] + "yl"
            prec, cur, n = cur, suite[0], n + 1

    def _alkyle(self, depart, venant):
        """Nom d'un groupe alkyle d'ester (…yle), éventuellement ramifié : 1-méthyléthyle."""
        cs = self._sous_arbre(depart, venant)
        meilleur = None
        for ch in self._chemins(cs):
            if ch[0] != depart:
                continue
            pref = self._prefixes(ch, cs, venant)
            if pref is None:
                continue
            cle = (-len(ch), len(pref) and -len(pref), sorted(p for p, _ in pref))
            if meilleur is None or cle < meilleur[0]:
                meilleur = (cle, ch, pref)
        _, ch, pref = meilleur
        return self._joindre(pref) + RACINE[len(ch)] + "yle"

    def _sous_arbre(self, depart, venant):
        vus, pile = {depart}, [depart]
        while pile:
            k = pile.pop()
            for v in self._cvois(k):
                if v != venant and v not in vus:
                    vus.add(v)
                    pile.append(v)
        return vus

    def _prefixes(self, ch, cs, exclus=None, ignores=()):
        """Préfixes (nom, locant) des atomes portés par la chaîne ch (numérotée de 1 à n)."""
        pref = []
        for i, k in enumerate(ch, start=1):
            for v, o in self.voisins[k]:
                if v in ch or v == exclus or v in ignores:
                    continue
                e = self._el(v)
                if e == "C":
                    nom = self._substituant(v, k)
                    if nom is None:
                        return None
                    pref.append((nom, i))
                elif e in HALO:
                    pref.append((HALO[e], i))
                elif e == "O" and o == 1 and self.at[v]["h"] == 1:
                    pref.append(("hydroxy", i))
                elif e == "N" and o == 1:
                    pref.append(("amino", i))
                elif e == "O" and o == 2:
                    pref.append(("oxo", i))
        return pref

    @staticmethod
    def _joindre(pref):
        if not pref:
            return ""
        par = {}
        for nom, i in pref:
            par.setdefault(nom, []).append(i)
        morceaux = []
        for nom in sorted(par, key=lambda x: x.replace("é", "e")):
            loc = sorted(par[nom])
            morceaux.append(",".join(map(str, loc)) + "-" + MULT.get(len(loc), "") + nom)
        s = "-".join(morceaux)
        return s

    def noms(self):
        """Noms admis (ensemble) ; None si la molécule sort du cadre (cycle, plusieurs groupes principaux…)."""
        cs = set(self._carbones())
        if any(self._el(k) == "multi" for k in self.voisins) or len(self.li) - len(
                [1 for a, b, _ in self.li if "H" in (self._el(a), self._el(b))]) >= len(self.voisins):
            return None
        g = self.groupes()
        prio = ["acide carboxylique", "ester", "amide", "aldéhyde", "cétone", "alcool", "amine"]
        principaux = sorted({f for f, _, _ in g if f in prio}, key=prio.index)
        fam = principaux[0] if principaux else ("alcène" if any(f == "alcène" for f, _, _ in g) else "alcane")
        if fam == "ester":
            _, kc, atomes = next(x for x in g if x[0] == "ester")
            o_pont = next(v for v in atomes if self.at[v]["h"] == 0 and len(self.voisins[v]) == 2)
            alk = next(v for v, _ in self.voisins[o_pont] if v != kc)
            acyle = self._sous_arbre(kc, None) - self._sous_arbre(alk, o_pont)
            acyle = {k for k in self._sous_arbre(kc, None) if k not in self._sous_arbre(alk, None) or k == kc}
            nom_acide = self._nommer(acyle, "ester", [kc], ignores={o_pont})
            alkyle = self._alkyle(alk, o_pont)
            de = "d'" if alkyle[0] in "aeéèiou" else "de "
            return {f"{a}oate {de}{alkyle}" for a in nom_acide}
        for f, k, atomes in g:   # amines et amides substitués sur l'azote : hors programme de nomenclature
            if f in ("amine", "amide") and any(len(self._cvois(v)) > (1 if f == "amine" else 1) for v in atomes
                                               if self._el(v) == "N"):
                return None
        porteurs = [k for f, k, _ in g if f == fam] if fam != "alcène" else []
        doubles = [(a, b) for a, b, o in self.li if o == 2 and self._el(a) == "C" and self._el(b) == "C"]
        return self._nommer(cs, fam, porteurs, doubles=doubles)

    def _nommer(self, cs, fam, porteurs, doubles=(), ignores=()):
        doubles = [d for d in doubles if d[0] in cs and d[1] in cs]
        candidats = []
        for ch in self._chemins(cs):
            if not all(p in ch for p in porteurs):
                continue
            if not all(abs(ch.index(a) - ch.index(b)) == 1 for a, b in doubles if a in ch and b in ch):
                continue
            if fam == "alcène" and not all(a in ch and b in ch for a, b in doubles):
                continue
            # les groupes en bout de chaîne (acide, aldéhyde, amide, ester) imposent le carbone 1
            if fam in ("acide carboxylique", "aldéhyde", "amide", "ester") and ch[0] not in porteurs:
                continue
            loc_g = sorted(ch.index(p) + 1 for p in porteurs)
            loc_d = sorted(min(ch.index(a), ch.index(b)) + 1 for a, b in doubles if a in ch and b in ch)
            exclus = {v for p in porteurs for v, _ in self.voisins[p] if self._el(v) != "C"}
            pref = self._prefixes(ch, cs, ignores=set(ignores) | exclus)
            if pref is None:
                continue
            pref = [p for p in pref
                    if not (p[0] in ("hydroxy", "amino", "oxo") and fam in ("alcool", "amine", "cétone", "aldéhyde")
                            and ch[p[1] - 1] in porteurs)]
            cle = (-len(ch), len(doubles) - len(loc_d), -len(pref), loc_g, loc_d, sorted(i for _, i in pref),
                   [n for n, _ in sorted(pref, key=lambda x: (x[1], x[0]))])
            candidats.append((cle, ch, pref, loc_g, loc_d))
        if not candidats:
            return None
        candidats.sort(key=lambda x: x[0])
        _, ch, pref, loc_g, loc_d = candidats[0]
        n = len(ch)
        tete = self._joindre(pref)
        r = RACINE[n]
        noms = set()

        def unique(loc, positions):
            return len({min(i, positions + 1 - i) for i in range(1, positions + 1)}) == 1

        if fam == "alcène":
            loc = ",".join(map(str, loc_d))
            noms.add(f"{tete}{r}-{loc}-ène")
            if unique(loc_d[0], n - 1):
                noms.add(f"{tete}{r}ène")
            return noms
        base = r + "an"
        if loc_d:
            base = f"{r}-{','.join(map(str, loc_d))}-én"
        if fam == "alcane":
            return {f"{tete}{base}e"}
        if fam == "acide carboxylique":
            return {f"acide {tete}{base}oïque"}
        if fam == "ester":
            return {f"{tete}{base}"}
        if fam == "aldéhyde":
            return {f"{tete}{base}al"}
        if fam == "amide":
            return {f"{tete}{base}amide"}
        suffixe = {"cétone": "one", "alcool": "ol", "amine": "amine"}[fam]
        loc = ",".join(map(str, loc_g))
        mult = MULT.get(len(loc_g), "")
        noms.add(f"{tete}{base}-{loc}-{mult}{suffixe}")
        positions = range(2, n) if fam == "cétone" else range(1, n + 1)
        if len(loc_g) == 1 and len({min(i, n + 1 - i) for i in positions}) == 1:
            noms.add(f"{tete}{base}{suffixe}")
        return noms


def meme_nom(donne, admis):
    """Le nom donné (apostrophes typographiques admises) fait-il partie des noms admis ?"""
    return admis is not None and donne.replace("’", "'").strip() in admis


def meme_molecule(a, b):
    return Molecule(a).empreinte() == Molecule(b).empreinte() if isinstance(a, str) else a.empreinte() == b.empreinte()


if __name__ == "__main__":
    essais = {
        "-[:30]-[:-30]-[:30]OH": "propan-1-ol",
        "-[:30](=[:90]O)-[:-30]": "propanone",
        "-[:30]-[:-30]=[:30]O": "propanal",
        "-[:30]-[:-30](=[:-90]O)-[:30]OH": "acide propanoïque",
        "-[:30](=[:90]O)-[:-30]O-[:30]": "éthanoate de méthyle",
        "-[:30]-[:-30]-[:30]NH_2": "propan-1-amine",
        "-[:30]-[:-30](=[:-90]O)-[:30]NH_2": "propanamide",
        "-[:30]-[:-30]-[:30]Cl": "1-chloropropane",
        "HO-[:-30]-[:30]-[:-30](-[:-90])-[:30]": "3-méthylbutan-1-ol",
        "-[:30](-[:90])(-[:-90]OH)-[:-30]": "2-méthylpropan-2-ol",
        "=[:30](-[:90])-[:-30]": "2-méthylpropène",
        "-[:30]=[:-30]-[:30]": "but-2-ène",
        "=[:30]-[:-30]-[:30]": "but-1-ène",
        "-[:30]-[:-30]-[:30](=[:90]O)-[:-30]O-[:30]-[:-30]": "butanoate d'éthyle",
        "O=[:-30]-[:30]O-[:-30](-[:-90])-[:30]": "méthanoate de 1-méthyléthyle",
        "-[:0](-[:90])(-[:-90])-[:0]": "2,2-diméthylpropane",
        "-[:30](-[:90]Cl)(-[:-30])-[:30]": "2-chloro-2-méthylpropane",
        "-[:30]-[:-30](=[:-90]O)-[:30]-[:-30]": "pentan-3-one",
        "-[:30](-[:90]OH)-[:-30](=[:-90]O)-[:30]OH": "acide 2-hydroxypropanoïque",
    }
    ok = 0
    for code, nom in essais.items():
        m = Molecule(code)
        noms = m.noms()
        bon = noms is not None and nom.replace("’", "'") in noms
        ok += bon
        print("ok " if bon else "!! ", m.brute(), sorted(m.familles()), noms, "attendu :", nom)
    print(f"{ok}/{len(essais)}")
