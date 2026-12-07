# -*- coding: utf-8 -*-
r"""Vérifications du quiz « Comparer et placer jusqu’à 1 000 » (CE1, notion 372).

comparaisons et rangements recalculés ; encadrements ; lignes graduées relues (pas, intervalles, points) ; erreurs des élèves retrouvées

    python verif_quiz.py
"""
import itertools
import math
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "outils"))
from quiz_verif_commun import Verif  # noqa: E402

V = Verif(__file__)
Q, FIG = V.Q, V.FIG
BS = chr(92)


def norm(s_):
    s_ = s_.replace("−", "-").replace(BS + "dfrac", BS + "frac").replace(BS + "tfrac", BS + "frac").replace("$", "").replace("’", "'")
    for p_ in (BS + ",", BS + ";", BS + " ", BS + "displaystyle", BS + "left", BS + "right"):
        s_ = s_.replace(p_, "")
    return re.sub(r"\s+", "", s_)


def textes(code):
    return [s_.replace("\\strut ", "") for s_ in re.findall(r"\] at \([-0-9.,]+\) \{(.*)\};", code)]


def valeur(s_):
    r"""Expression LaTeX simple (décimaux à virgule, \frac{a}{b}, +, -, \times, \div, parenthèses) en fraction exacte."""
    e_ = norm(s_).replace(BS + "times", "*").replace(BS + "div", "/").replace(BS + "cdot", "*")
    e_ = re.sub(BS + BS + r"frac\{([^{}]+)\}\{([^{}]+)\}", r"(Fr(\1)/Fr(\2))", e_)
    e_ = re.sub(r"(\d+)\{,\}(\d+)", r"Fr('\1.\2')", e_)
    e_ = re.sub(r"(?<![\w'.])(\d+)(?![\w'.])", r"Fr(\1)", e_)
    return eval(e_, {"Fr": Fr})


def appariements(applicable):
    m = len(applicable)
    return sum(all(applicable[i][p[i]] for i in range(m)) for p in itertools.permutations(range(m)))


def colle(t_):
    r"""Grands nombres recollés : « 24\,306\,081 » -> « 24306081 » (pour relever les nombres entiers)."""
    return re.sub(r"(?<=\d)\\,(?=\d{3})", "", t_)


NUM = r"(?<![\d{},])\d+(?:\{,\}\d+)?(?![\d{])"

# ================================================================ structure
V.titre("Structure")
V.structure()
V.ok(all("::: attention Erreur fréquente" in q_["explication"] for q_ in V.QUESTIONS), "chaque question signale une erreur fréquente")
V.ok(all(re.search(r"^1\. \*\*", q_["explication"]) and "\n2. **" in q_["explication"] and "\n3. **" in q_["explication"]
         for q_ in V.QUESTIONS), "chaque corrigé est rédigé en étapes numérotées (au moins trois)")
V.ok(all("(figure" in q_["explication"] or "figure)" in q_["explication"] for q_ in V.QUESTIONS), "chaque corrigé renvoie à son schéma")
V.ok(all(q_.get("figure_corrige") in FIG for q_ in V.QUESTIONS), f"un schéma compilé dans chacun des {len(V.QUESTIONS)} corrigés")
V.ok(all("::: resultat\nJustes : " in q_["explication"] for q_ in V.QUESTIONS if q_["type"] == "multi"),
     "questions à cocher : le résultat nomme les affirmations justes par leur contenu (« Justes : … »)")
rang_re = re.compile(r"(la|le) (1re|1er|2e|3e|4e|5e)( |,|\.)|choix [A-E]\b|(première|deuxième|seconde|troisième|"
                     r"quatrième|cinquième|dernière) (affirmation|proposition|réponse|égalité|écriture|ligne|fraction|"
                     r"expression|justification|forme|quantité|valeur|phrase|figure|étiquette|case)|\*\*(Le|La) dernier", re.I)
V.ok(not [q_["id"] for q_ in V.QUESTIONS if rang_re.search(q_["explication"] + q_["enonce"] + " ".join(q_.get("choix", [])))],
     "aucun choix cité par son rang, ni dans les corrigés ni dans les autres choix (les choix sont mélangés à l'affichage)")
V.ok(not [q_["id"] for q_ in V.QUESTIONS for e_ in q_.get("etapes", []) if not (e_.endswith(".$") or re.fullmatch(r"\$[^$]+\$", e_)
                                                                                         or (e_.endswith(".") and not e_.endswith("$.")))],
     "étapes d'ordre : phrases terminées par un point, dans la formule si elle finit la phrase (jamais de point seul en début de ligne)")
V.ok(not [q_["id"] for q_ in V.QUESTIONS for c_ in q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", [])
          if BS + "frac{" in c_], "fractions des choix en \\dfrac (lisibles sur téléphone)")
dossier = Path(__file__).resolve().parents[1]
cours = "".join(p_.read_text(encoding="utf-8") for p_ in sorted(dossier.glob("cours_*.txt")))
exos = (dossier / "exercices.txt").read_text(encoding="utf-8")
fiche = "".join(p_.read_text(encoding="utf-8") for p_ in sorted(dossier.glob("fiche_*.txt")))
tout = cours + exos + fiche
PP = V.QUIZ["parties"]
V.ok(all(f"## {k_}. {p_}\n" in cours + "\n" for k_, p_ in enumerate(PP, start=1)) and f"## {len(PP) + 1}." not in cours,
     f"parties = titres du cours du CE1 (1 à {len(PP)})")
QZ = V.QUIZ["quiz"]
V.ok(len(QZ) == 2 and QZ[0]["parties"] + QZ[1]["parties"] == PP and QZ[0]["parties"] and QZ[1]["parties"]
     and not any(bl.get("exercice") for bl in QZ), f"2 quiz de cours ({len(QZ[0]['parties'])} + {len(QZ[1]['parties'])} parties, "
                                                     "dans l'ordre du cours), sans épreuve de synthèse (CM2 → CE1)")
V.ok(all(4 <= bl["duree"] <= 8 for bl in QZ), "durées : 4 à 8 min par quiz")
for bl in QZ:
    types = [q_["type"] for q_ in bl["questions"]]
    V.ok(len(types) == 5 and types.count("vf") >= 1 and len(set(types)) >= 4, f"« {bl['titre']} » : 5 questions de 4 types au moins, dont un vrai-faux")
    niv = [q_["niveau"][0] for q_ in bl["questions"]]
    V.ok(niv == sorted(niv, key="DEA".index) and set(niv) == set("DEA"), f"« {bl['titre']} » : Découverte → Entraînement → Approfondissement")
    V.ok({q_["partie"] for q_ in bl["questions"]} == set(bl["parties"]), f"« {bl['titre']} » : chaque partie a au moins une question")
vfs = [q_["reponse"] for q_ in V.QUESTIONS if q_["type"] == "vf"]
V.ok(vfs.count(True) >= 2 and vfs.count(False) >= 2, f"vrai-faux : {vfs.count(True)} vrais et {vfs.count(False)} faux (2 et 2 au moins)")
tout_quiz = " ".join(str(v_) for q_ in V.QUESTIONS for v_ in q_.values()) + " ".join(bl["titre"] + bl["intro"] for bl in QZ)
V.ok("brevet" not in tout_quiz.lower(), "jamais « brevet » avant la 3e")
enonces = " ".join(q_["enonce"] + " " + " ".join(q_.get("choix", []) + q_.get("gauche", []) + q_.get("droite", []) + q_.get("etapes", []))
                   for q_ in V.QUESTIONS)


def controle_donnees(donnees, deja, libelle):
    absentes = [d for d in donnees if norm(d) not in norm(enonces)]
    V.ok(not absentes, f"les {len(donnees)} données contrôlées figurent bien dans les énoncés {absentes}")
    reprises = [d for d in donnees if norm(d) in norm(tout)]
    V.ok(not reprises, f"aucune des {len(donnees)} données des énoncés n'est reprise des sources {reprises}")
    manq = [d for d in deja if norm(d) not in norm(tout)]
    V.ok(not manq and not [d for d in deja if norm(d) in norm(enonces)],
         f"exemples relevés dans les sources ({libelle}) : aucun n'est repris {manq}")


def controle_nombres(inherents=(), libelle=""):
    """Les entiers des énoncés au-delà de 45 (grands nombres recollés) sont absents du cours, des exercices et de la fiche."""
    src = set(re.findall(NUM, colle(tout)))
    nq = {n_ for n_ in set(re.findall(NUM, colle(enonces))) if "{" not in n_ and int(n_) > 45}
    inh = {n_ for n_ in nq if re.fullmatch(r"[1-9]0*", n_)} | set(inherents)
    pris = sorted(nq - inh & src, key=int)
    V.ok(not pris, f"les {len(nq)} entiers au-delà de 45 des énoncés sont absents des sources {pris}"
                   + (f" ({libelle})" if libelle else " (nombres ronds à un seul chiffre non nul admis)"))


def fin_figures():
    V.titre("Figures")
    larg = [nom for nom, code in FIG.items() for s_ in textes(code) if "\\lt" in s_ or "\\gt" in s_]
    V.ok(not larg, f"aucune commande \\lt ou \\gt dans les figures {larg}")
    attendues = sorted([f"{q_['id']}_corrige" for q_ in V.QUESTIONS] + [q_["figure"] for q_ in V.QUESTIONS if q_.get("figure")])
    V.ok(sorted(FIG) == attendues, f"{len(FIG)} figures : un corrigé par question (+ figures d'énoncé)")
    ENONCES = [n_ for n_ in FIG if n_.endswith("_enonce")]
    V.ok(all("otGreen" not in FIG[n_] and "otOrange" not in FIG[n_] for n_ in ENONCES),
         f"les {len(ENONCES)} figures d'énoncé sont sans vert ni orange (aucun élément de réponse)")
    V.ok(all("otGreen" in FIG[n_] for n_ in FIG if n_.endswith("_corrige")), "chaque corrigé est complété en vert foncé")


# ================================================================ outils de calcul des vérifications (école)
FM = V.FIGM
REL = r"(=|<|>|\\neq)"


def val(e_):
    return valeur("$" + re.sub(r"\\ \\text\{[^{}]*\}", "", e_).rstrip(". ") + "$")


def relation(e_):
    """Chaîne d'égalités ou d'inégalités d'une formule : True / False, ou None si la formule n'est pas un calcul."""
    if "ldots" in e_ or "?" in e_:
        return None
    morceaux = re.split(REL, e_.rstrip(". "))
    if len(morceaux) < 3:
        return None
    try:
        vs = [val(m_) for m_ in morceaux[0::2]]
    except Exception:
        return None
    test = {"=": lambda a, b: a == b, "<": lambda a, b: a < b, ">": lambda a, b: a > b, BS + "neq": lambda a, b: a != b}
    return all(test[o_](a, b) for o_, a, b in zip(morceaux[1::2], vs, vs[1:]))


def formules(t_):
    return re.findall(r"\$([^$]+)\$", t_)


def guillemets(t_):
    return re.findall(r"« ([^»]+) »", t_)


def entier(t_):
    r"""« $58\,213\,964$ » ou « 58 213 » -> 58213964."""
    return int(re.sub(r"[^\d]", "", norm(t_)))


def nombres(t_):
    """Entiers d'un texte, grands nombres recollés, dans l'ordre."""
    return [int(n_) for n_ in re.findall(r"(?<![\d{},])\d+(?![\d{])", colle(t_))]


def diviseurs(n_):
    return [d_ for d_ in range(1, n_ + 1) if n_ % d_ == 0]


def scan_relations(minimum=20):
    """Chaque égalité ou inégalité des corrigés (hors erreur fréquente), des étapes et des schémas est recalculée."""
    V.titre("Égalités et inégalités écrites")
    fausses, n_rel = [], 0
    affirmations = {c_.strip("$") for q_ in V.QUESTIONS if q_["type"] == "multi" for c_ in q_["choix"]}
    for q_ in V.QUESTIONS:
        for e_ in formules(q_["explication"].split("::: attention")[0]) + [f_ for s_ in q_.get("etapes", []) for f_ in formules(s_)]:
            r_ = relation(e_)
            if r_ is not None:
                n_rel += 1
                if not r_:
                    fausses.append((q_["id"], e_))
    for nom_, code_ in FIG.items():
        for t_ in textes(code_):
            for e_ in formules(t_):
                r_ = None if e_ in affirmations else relation(e_)
                if r_ is not None:
                    n_rel += 1
                    if not r_:
                        fausses.append((nom_, e_))
    V.ok(not fausses and n_rel >= minimum, f"les {n_rel} égalités et inégalités des corrigés et des schémas sont justes {fausses}")


def interdits_enonces(interdits):
    """Aucun résultat demandé écrit dans les figures d'énoncé (nombres comparés en entier, mots en sous-chaîne)."""
    def present(code, i_):
        tx = " ".join(textes(code))
        if re.fullmatch(r"\d+", i_):
            return int(i_) in nombres(tx)
        return i_ in tx
    trouves = [(n_, i_) for n_, l_ in interdits.items() for i_ in l_ if present(FIG[n_], i_)]
    V.ok(not trouves and sorted(interdits) == sorted(n_ for n_ in FIG if n_.endswith("_enonce")),
         f"énoncés : aucun résultat demandé écrit dans les schémas {sorted(set(trouves))}")
# ---------------------------------------------------------------- outils propres au quiz 372
scan_relations(12)
TB = FM.TABLEAUX
FO = FM.FORMES
GR = FM.GRADUEES


def chiffres3(n_):
    return [n_ // 100 % 10, n_ // 10 % 10, n_ % 10]


def lecture(nom):
    """Ligne graduée relue : (premier trait connu, son nombre), pas déduit de deux traits voisins connus."""
    bas = {k: nombres(t_)[0] for k, t_ in GR[nom]["bas"].items() if not t_.startswith("\\textcolor")}
    ks = sorted(bas)
    voisins = [(a_, b_) for a_, b_ in zip(ks, ks[1:]) if b_ - a_ == 1]
    if voisins:
        a_, b_ = voisins[0]
        return a_, bas[a_], bas[b_] - bas[a_]
    a_, b_ = ks[0], ks[-1]
    return a_, bas[a_], (bas[b_] - bas[a_]) // (b_ - a_)


def valeur_point(nom, lettre):
    k0, v0, pas = lecture(nom)
    k_ = [k for k, l_ in GR[nom]["points"].items() if l_ == lettre][0]
    return v0 + (k_ - k0) * pas, k_ - k0, pas


# ================================================================ quiz 1
V.titre("Quiz 1 : comparer et ranger")
q = Q["g1"]
n1 = [nombres(c_)[0] for c_ in q["choix"]]
V.cle(q, [n_ == max(n1) for n_ in n1])
V.ok([r_[0] for r_ in TB["g1_enonce"][1:]] == ["$%d$" % n_ for n_ in n1] and all(TB["g1_enonce"][i_ + 1][1:] == ["$%d$" % c_ for c_ in chiffres3(n_)] for i_, n_ in enumerate(n1))
     and max(n1, key=lambda n_: n_ % 10) != max(n1) and sorted(n1, key=chiffres3) == sorted(n1),
     f"g1 : {n1} ; le plus grand {max(n1)} ; piège « dernier chiffre » : {max(n1, key=lambda n_: n_ % 10)} ; tableau = les nombres de l'énoncé")

q = Q["g2"]
a2, b2, c2, d2 = nombres(q["enonce"])
V.vf(q, a2 > b2)
V.ok(c2 == int(str(a2)[0]) == 9 and d2 == int(str(b2)[0]) and c2 > d2 and len(str(a2)) == 2 and len(str(b2)) == 3
     and TB["g2_enonce"][1][1] == "" and TB["g2_corrige"][1][1] == "$0$",
     f"g2 : {a2} < {b2} ; piège : premiers chiffres {c2} > {d2} ; case des centaines vide pour {a2} dans l'énoncé")

q = Q["g3"]
g3 = [nombres(g_)[0] for g_ in q["gauche"]]
rang3 = sorted(g3)
app = [[rang3.index(n_) == j_ for j_ in range(4)] for n_ in g3]
V.ok(all(app[i_][i_] for i_ in range(4)) and appariements(app) == 1 and sorted(FO["g3_enonce"]["etiquettes"]) == rang3
     and FO["g3_enonce"]["etiquettes"] != rang3 and FO["g3_corrige"]["etiquettes"] == rang3
     and sorted("".join(map(str, g3[1:]))) == sorted("308380803"),
     f"g3 : rangement recalculé {rang3} ; appariement unique ; étiquettes de l'énoncé mélangées {FO['g3_enonce']['etiquettes']}")

q = Q["g4"]
a4, b4 = nombres(q["enonce"])[:2]
lu = re.search(r"« \$%d\$ est (plus petit|plus grand) que \$%d\$ »" % (a4, b4), q["enonce"]).group(1)
signe = re.search(r"\$%d (<|>) %d\$" % (a4, b4), q["enonce"]).group(1)
V.vf(q, (signe == "<") == (lu == "plus petit") and (a4 < b4) == (signe == "<"))
V.ok(FO["g4_enonce"] == {"gauche": a4, "signe": signe, "droite": b4} and chiffres3(a4)[0] == chiffres3(b4)[0] and chiffres3(a4)[1] < chiffres3(b4)[1],
     f"g4 : {a4} {signe} {b4} lu « {lu} que » ; mêmes centaines, dizaines {chiffres3(a4)[1]} et {chiffres3(b4)[1]}")

q = Q["g5"]
e5 = FO["g5_enonce"]["etiquettes"]
r5 = sorted(e5)
a5, b5 = nombres(q["choix"][3])
x5, y5 = nombres(q["choix"][4])[:2]
juste5 = [nombres(q["choix"][0])[0] == min(e5), nombres(q["choix"][1])[0] == max(e5), nombres(q["choix"][2]) == r5,
          ">" in q["choix"][3] and a5 > b5, r5.index(x5) == r5.index(y5) + 1]
V.cle(q, juste5)
V.ok(FO["g5_corrige"]["etiquettes"] == r5 and e5 != r5 and chiffres3(nombres(q["choix"][1])[0])[1] == max(chiffres3(n_)[1] for n_ in e5),
     f"g5 : étiquettes {e5} rangées {r5} ; phrases recalculées {juste5}")

# ================================================================ quiz 2
V.titre("Quiz 2 : encadrer et placer")
q = Q["h1"]
x1, lo1, hi1 = nombres(q["enonce"])
V.vf(q, lo1 < x1 < hi1)
d1 = FO["h1_corrige"]["depart"]
k1 = [k for k in GR["h1_corrige"]["points"]][0]
V.ok(lo1 == x1 // 10 * 10 and hi1 == lo1 + 10 and d1 + k1 == x1 and GR["h1_corrige"]["points"][k1] == "$%d$" % x1
     and {nombres(t_)[0] for t_ in GR["h1_enonce"]["bas"].values()} >= {lo1, hi1} and not GR["h1_enonce"]["points"],
     f"h1 : {lo1} < {x1} < {hi1} (dizaines voisines) ; point placé au trait {k1} après {d1}")

q = Q["h2"]
v2, n2, p2 = valeur_point("h2_enonce", "A")
V.cle(q, [nombres(c_)[0] == v2 for c_ in q["choix"]])
pieges2 = [lecture("h2_enonce")[1] + n2, lecture("h2_enonce")[1] + (n2 + 1) * p2]
V.ok(p2 == 10 and n2 == 4 and pieges2 == [nombres(c_)[0] for c_ in q["choix"][1:3]] and valeur_point("h2_corrige", "A")[0] == v2
     and {nombres(t_)[0] for t_ in GR["h2_corrige"]["bas"].values()} >= set(range(700, v2 + 1, 10)),
     f"h2 : pas {p2}, A à {n2} intervalles : {v2} ; pièges : pas de 1 ({pieges2[0]}), traits comptés ({pieges2[1]})")

q = Q["h3"]
v3, n3, p3 = valeur_point("h3_enonce", "B")
et3 = q["etapes"]
V.ok(p3 == 10 and v3 == 640 and n3 - 1 == 3 and "$%d$" % v3 in q["explication"] and "voisins" in et3[0] and "pas" in et3[1]
     and "intervalles" in et3[2] and "Ajouter" in et3[3] and valeur_point("h3_corrige", "B")[0] == v3
     and "$%d + 10 + 10 + 10 = %d$" % (v3 - 30, v3) in q["explication"],
     f"h3 : pas {p3} relu sur la figure ; B à {n3 - 1} intervalles après {v3 - 30} : {v3} ; étapes = méthode du cours")

q = Q["h4"]
deb4, fin4, dit4 = nombres(q["enonce"])
bas4 = {k: nombres(t_)[0] for k, t_ in GR["h4_enonce"]["bas"].items()}
k_deb, k_fin = [k for k, v_ in bas4.items() if v_ == deb4][0], [k for k, v_ in bas4.items() if v_ == fin4][0]
inter4, traits4 = k_fin - k_deb, k_fin - k_deb + 1
V.vf(q, inter4 == dit4)
V.ok(inter4 == 4 and traits4 == dit4 and (fin4 - deb4) // inter4 == 10 and FIG["h4_corrige"].count("Stealth[length=1.4mm]") == inter4,
     f"h4 : de {deb4} à {fin4} : {traits4} traits mais {inter4} intervalles (pas {(fin4 - deb4) // inter4}) ; piège = compter les traits")

q = Q["h5"]
lo5, hi5 = nombres(q["enonce"])
entre5 = list(range(lo5 + 1, hi5))
V.saisies(q, sp.Integer(len(entre5)))
V.ok(FO["h5_corrige"]["entre"] == entre5 and q["refusees"] == [str(hi5 - lo5), str(hi5 - lo5 + 1)] and lo5 < 600 < hi5,
     f"h5 : entre {lo5} et {hi5} : {entre5} = {len(entre5)} nombres ; refusées : une borne ({hi5 - lo5}), les deux ({hi5 - lo5 + 1})")

# ================================================================ données
V.titre("Données")
DON = ["Quel est le plus grand de ces quatre nombres", "$96$ est plus grand que $102$", "Associer chaque nombre à sa place",
       "$638 < 683$", "Noé a écrit ces cinq nombres", "$463$ est entre $460$ et $470$", "Quel nombre est au point A", "nombre du point B",
       "de $500$ à $540$", "entre $596$ et $603$"]
DEJA = ["347 et 374", "Encadrer 356", "Entre 497 et 502", "719 est entre 710 et 720", "500 < 568 < 600", "séparent 238 de 246"]
controle_donnees(DON, DEJA, "6 exemples des sources : 347 et 374, 356, 497 et 502, 719, 568, de 238 à 246")
controle_nombres()
interdits_enonces({"g1_enonce": ["plus grand"], "g2_enonce": ["<", ">"], "g3_enonce": ["<", "petit"], "g4_enonce": ["pointe", "petit"],
                   "g5_enonce": ["<", ">"], "h1_enonce": ["463"], "h2_enonce": ["740", "720"], "h3_enonce": ["640", "620"],
                   "h4_enonce": ["510", "4"], "h5_enonce": ["597", "6"]})

# ================================================================ figures
fin_figures()
V.fin()
