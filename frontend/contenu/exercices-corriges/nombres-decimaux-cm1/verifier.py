# -*- coding: utf-8 -*-
"""Vérification de la page « Exercices corrigés sur les nombres décimaux : CM1 ».

    python -X utf8 -B contenu/exercices-corriges/nombres-decimaux-cm1/verifier.py

1. Chaque relation écrite dans la page ou dans un schéma (égalités et
   comparaisons, avec virgules {,} et fractions \\dfrac) est recalculée en
   nombres exacts.
2. Les données sont lues dans les énoncés ; chaque réponse est recalculée à
   partir d'elles seules ; chaque phrase de méthode, d'étape, de résultat et
   d'erreur fréquente est refaite avec ces valeurs, puis cherchée dans la page.
3. Les schémas sont mesurés dans le TikZ : jetons comptés un à un par couleur,
   paquets de 10 de l'échange, chiffres des tableaux de numération et place
   de la virgule, marches du podium, droites graduées régulières et points à
   l'échelle, sauts sur les bonnes graduations, repères de l'aquarium et
   niveau de l'eau ; les schémas des énoncés ne donnent pas les réponses.
4. Référencement et forme de la page (CM1 : 3 exercices de 3 questions,
   consigne du 10/12/2026 ; le dernier est une « Synthèse », jamais « brevet » ;
   nombres décimaux jusqu'aux centièmes, arrondi à l'unité : programme de CM1).

NDCM1_TEXTE et NDCM1_FIGURES (variables d'environnement) : autre formulaire.md,
ou autre dossier de figures, à vérifier, pour les tests de mutation.
"""
import json
import math
import os
import re
import sys
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent
FRONT = ICI.parents[2]
SOURCE = Path(os.environ.get("NDCM1_TEXTE", ICI / "formulaire.md"))
TEXTE = SOURCE.read_text(encoding="utf-8")
INFO = json.loads(TEXTE.split("---")[1])
CORPS = TEXTE.split("<!-- optitab:1 -->", 1)[1]
erreurs = []
controles = 0


def ok(cond, quoi):
    global controles
    controles += 1
    if not cond:
        erreurs.append(quoi)


COUVERT = []


def arret_si(cond, quoi):
    """Données de l’énoncé illisibles : la suite n’aurait pas de sens, on s’arrête proprement."""
    if cond:
        print(f"{controles} contrôles : {quoi}, vérification arrêtée ; {len(erreurs)} erreur(s)")
        for e_ in erreurs[:40]:
            print("  ✗", e_)
        sys.exit(1)


def ecrit(fragment, quoi):
    """Le fragment doit être dans la page ; chaque endroit où il se trouve est « couvert »."""
    ok(fragment in CORPS, f"absent de la page : {quoi} ({fragment})")
    i = CORPS.find(fragment)
    while i >= 0 and fragment:
        COUVERT.append((i, i + len(fragment)))
        i = CORPS.find(fragment, i + 1)


def lire(motif, quoi):
    m_ = re.search(motif, CORPS, re.M)
    ok(m_ is not None, f"donnée illisible dans la page : {quoi}")
    if m_ is None:
        return None
    COUVERT.append(m_.span())
    return m_.groups()


sys.path.insert(0, os.environ.get("NDCM1_FIGURES", str(ICI / "figures")))
import figures as FIG  # noqa: E402

MOINS = "\u2212"


def fr(a, b):
    return rf"\dfrac{{{a}}}{{{b}}}"


def dec(q, n=None):
    """Écriture à virgule de q, calculée ici (indépendante des figures) ; n chiffres après la virgule si demandé."""
    q = F(q)
    e, r = divmod(q.numerator, q.denominator)
    s = ""
    while r and len(s) < 6:
        r *= 10
        c, r = divmod(r, q.denominator)
        s += str(c)
    ok(r == 0 and q >= 0, f"nombre qui n’est pas un décimal positif court : {q}")
    if n is not None:
        ok(len(s) <= n, f"{q} a plus de {n} chiffres après la virgule")
        s = s.ljust(n, "0")
    return str(e) + ("," + s if s else "")


def lx(q, n=None):
    return dec(q, n).replace(",", "{,}")


def lu(e, d):
    """Nombre lu dans la page : partie entière e, chiffres d après la virgule."""
    return F(int(e)) + F(int(d), 10 ** len(d))


def ndec(q):
    """Nombre de chiffres après la virgule."""
    s = dec(q)
    return len(s.split(",")[1]) if "," in s else 0


def dixiemes(q):
    return int(F(q) * 10) % 10


def centiemes2(q):
    """Les deux chiffres après la virgule, lus comme un entier (42,38 → 38 ; 42,7 → 70)."""
    return int(F(q) * 100) % 100


def arrondi(q):
    return math.floor(F(q) + F(1, 2))


def chiffres(q, rangs):
    """Chiffres de q aux rangs donnés (1 dizaines, 0 unités, -1 dixièmes, -2 centièmes)."""
    c = F(q) * 100
    ok(c.denominator == 1, f"{q} : plus fin que le centième")
    c = int(c)
    return [c // 10 ** (r + 2) % 10 for r in rangs]


def tiret(q):
    return dec(q).replace(",", "-")


def valeur(s):
    """Valeur exacte d'une expression LaTeX sans lettre (virgules {,}, fractions \\dfrac, + − × ÷), ou None."""
    s = s.strip()
    s = re.sub(r"\\dfrac\{([^{}]+)\}\{([^{}]+)\}", r"((\1)/(\2))", s)
    s = s.replace("{,}", ".").replace("\\times", "*").replace("\\div", "/").replace("\\,", "").replace(" ", "")
    if not re.fullmatch(r"[0-9.+\-*/()]+", s):
        return None
    try:
        return F(eval(re.sub(r"(\d+\.\d+|\d+)", r"F('\1')", s), {"F": F, "__builtins__": {}}))
    except Exception:
        return None


def deux(a, b):
    return rf"\begin{{tabular}}{{@{{}}c@{{}}}}{a}\\{b}\end{{tabular}}"


# ======================================================================= Exercice 1 : le jeu du banquier
ecrit(r"Au jeu du banquier, un jeton rouge vaut $1$, un jeton bleu vaut $\dfrac{1}{10}$ et un jeton vert vaut $\dfrac{1}{100}$. À la fin de la partie :", "Ex1 énoncé")
COULEURS = ("rouge", "bleu", "vert")
VAL = {"rouge": F(1), "bleu": F(1, 10), "vert": F(1, 100)}
J = {}
for mm in re.finditer(r"^- (\w+) a (.+?)(?: ;|\.)$", CORPS[:CORPS.find("[IMAGE_1]")], re.M):
    comptes = {c_: 0 for c_ in COULEURS}
    items = re.findall(r"\$(\d+)\$ jetons (rouges|bleus|verts)", mm.group(2))
    for n_, c_ in items:
        comptes[c_[:-1]] = int(n_)
    morceaux = [f"${n_}$ jetons {c_}" for n_, c_ in items]
    refait = morceaux[0] if len(morceaux) == 1 else ", ".join(morceaux[:-1]) + " et " + morceaux[-1] if morceaux else ""
    ok(refait == mm.group(2), f"Ex1 : ligne de jetons illisible « {mm.group(0)} »")
    ok([c_[:-1] for _, c_ in items] == [c_ for c_ in COULEURS if comptes[c_]], f"Ex1 : couleurs dans l’ordre rouge, bleu, vert ({mm.group(1)})")
    ok(all(int(n_) >= 2 for n_, _ in items), "Ex1 : « jetons » au pluriel")
    J[mm.group(1)] = tuple(comptes[c_] for c_ in COULEURS)
    COUVERT.append(mm.span())
arret_si(list(J) != ["Romy", "Max", "Sacha"], f"joueurs de l’exercice 1 illisibles {J}")
ok(tuple((nom, *J[nom]) for nom in J) == FIG.EX1, "schémas : données des jetons")
ok(CORPS[:CORPS.find("[IMAGE_1]")].rstrip().endswith(f"- Sacha a ${J['Sacha'][1]}$ jetons bleus."), "Ex1 : la liste se termine par un point")
rR, bR, vR = J["Romy"]
rM, bM, vM = J["Max"]
rS, bS, vS = J["Sacha"]
ok(all(2 <= k <= 9 for k in (rR, bR, vR)), "Ex1 : Romy, de 2 à 9 jetons de chaque couleur (pluriels, un chiffre par rang)")
ok(rM >= 2 and bM == 0 and 2 <= vM <= 9, "Ex1 : Max, aucun jeton bleu (le 0 des dixièmes)")
ok(rS == vS == 0 and 20 <= bS <= 99 and bS % 10 >= 2, "Ex1 : Sacha, seulement des jetons bleus, au moins 2 échanges et 2 restants")
VR = rR + F(bR, 10) + F(vR, 100)
NR = 100 * rR + 10 * bR + vR
VM = rM + F(vM, 100)
VS = F(bS, 10)
pS, resteS = divmod(bS, 10)
lire(r"^1\. Écrire le nombre de Romy avec une virgule, puis comme une fraction décimale\.$", "Ex1 Q1")
lire(r"^2\. Écrire le nombre de Max avec une virgule\.$", "Ex1 Q2")
ecrit("3. Sacha échange $10$ jetons bleus contre $1$ jeton rouge, autant de fois qu’il le peut. Combien de jetons de chaque couleur a-t-il ensuite ? "
      "Écrire son nombre avec une virgule.", "Ex1 Q3")
for phrase, quoi in (
        ("Un jeton rouge est une unité, un jeton bleu un dixième et un jeton vert un centième : on écrit chaque nombre de jetons dans sa colonne du tableau de numération.",
         "Ex1 Q1 méthode"),
        (rf"Romy a ${rR}$ unités, ${bR}$ dixièmes et ${vR}$ centièmes : ${rR} + {fr(bR, 10)} + {fr(vR, 100)} = {lx(VR)}$.", "Ex1 Q1 étape 1"),
        (rf"${rR}$ unités, ce sont ${100 * rR}$ centièmes, et ${bR}$ dixièmes, ${10 * bR}$ centièmes : ${100 * rR} + {10 * bR} + {vR} = {NR}$, donc ${lx(VR)} = {fr(NR, 100)}$.",
         "Ex1 Q1 étape 2"),
        (rf"Romy a ${lx(VR)}$, c’est-à-dire ${fr(NR, 100)}$.", "Ex1 Q1 résultat"),
        (rf"Écrire « ${fr(NR, 10)}$ ». Le dernier chiffre, ${vR}$, est celui des centièmes : on compte des centièmes. D’ailleurs ${fr(NR, 10)} = {lx(F(NR, 10))}$, dix fois trop.",
         "Ex1 Q1 erreur"),
        ("Chaque rang a son chiffre. Max n’a aucun jeton bleu : on écrit $0$ au rang des dixièmes pour garder la place.", "Ex1 Q2 méthode"),
        (rf"Max a ${rM}$ unités, $0$ dixième et ${vM}$ centièmes.", "Ex1 Q2 étape 1"),
        (rf"${rM} + {fr(vM, 100)} = {lx(VM)}$ : le $0$ tient la place des dixièmes.", "Ex1 Q2 étape 2"),
        (rf"Max a ${lx(VM)}$.", "Ex1 Q2 résultat"),
        (rf"Écrire « ${rM}{{,}}{vM}$ » : ce nombre a ${vM}$ dixièmes, pas ${vM}$ centièmes. ${rM}{{,}}{vM} = {rM} + {fr(vM, 10)}$, et ${fr(vM, 10)} = {fr(10 * vM, 100)}$, "
         rf"bien plus que ${fr(vM, 100)}$.", "Ex1 Q2 erreur"),
        (r"$10$ dixièmes font une unité, car $\dfrac{10}{10} = 1$ : chaque échange remplace $10$ jetons bleus par $1$ jeton rouge.", "Ex1 Q3 méthode"),
        (rf"${bS} = {' + '.join(['10'] * pS + [str(resteS)])}$ : Sacha fait ${pS}$ échanges et garde ${resteS}$ jetons bleus.", "Ex1 Q3 étape 1"),
        (rf"Il a ${pS}$ jetons rouges et ${resteS}$ jetons bleus : ${fr(bS, 10)} = {pS} + {fr(resteS, 10)} = {lx(VS)}$.", "Ex1 Q3 étape 2"),
        (rf"Sacha a ensuite ${pS}$ jetons rouges et ${resteS}$ jetons bleus : son nombre est ${lx(VS)}$.", "Ex1 Q3 résultat"),
        (rf"Écrire « $0{{,}}{bS}$ » en lisant ${bS}$ comme des centièmes. Les jetons bleus sont des dixièmes : ${fr(bS, 10)} = {lx(VS)}$, alors que $0{{,}}{bS} = {fr(bS, 100)}$.",
         "Ex1 Q3 erreur")):
    ecrit(phrase, quoi)

# ======================================================================= Exercice 2 : le 50 mètres nage libre
ecrit("Au $50$ mètres nage libre de la classe, le tableau d’affichage de la piscine donne le temps de chaque nageur, en secondes :", "Ex2 énoncé")
T2 = []
for mm in re.finditer(r"^- (\w+) : \$(\d+)\{,\}(\d+)\$ s(?: ;|\.)$", CORPS, re.M):
    T2.append((mm.group(1), lu(mm.group(2), mm.group(3))))
arret_si([n_ for n_, _ in T2] != ["Nora", "Elio", "Anna", "Timéo"], f"nageurs de l’exercice 2 illisibles {T2}")
ecrit(" ;\n".join(f"- {n_} : ${lx(v_)}$ s" for n_, v_ in T2) + ".", "Ex2 : liste des temps")
ok(tuple(T2) == FIG.EX2, "schémas : temps des nageurs")
TPS = dict(T2)
NORA, ELIO = TPS["Nora"], TPS["Elio"]
ORD2 = sorted(T2, key=lambda z: z[1])
(o0, v0), (o1, v1), (o2, v2), (o3, v3) = ORD2
E2 = math.floor(NORA)
ok(math.floor(ELIO) == E2 and ndec(NORA) == 1 and ndec(ELIO) == 2 and dixiemes(ELIO) < dixiemes(NORA) and centiemes2(ELIO) > dixiemes(NORA),
   "Ex2 Q1 : même partie entière, Nora au dixième, Elio au centième, et le piège 38 > 7")
ok(math.floor(v0) == E2 - 1 and all(math.floor(v_) == E2 for v_ in (v1, v2, v3)) and dixiemes(v1) < dixiemes(v2) < dixiemes(v3),
   "Ex2 Q2 : un seul temps sous la partie entière commune, dixièmes distincts (forme des phrases)")
ok(all(0 < ndec(v_) <= 2 for _, v_ in T2), "Ex2 : temps au dixième ou au centième")
ok(arrondi(v0) != math.floor(v0) and arrondi(v1) == arrondi(v2) == math.floor(v1) and arrondi(v3) == math.floor(v3) + 1, "Ex2 Q3 : formes des arrondis")
ok((o0, o3) == ("Anna", "Nora"), "Ex2 : Anna première, Nora dernière (accords des phrases)")
lire(r"^1\. Qui a nagé le plus vite, Nora ou Elio \?$", "Ex2 Q1")
lire(r"^2\. Ranger les quatre temps du plus rapide au plus lent\. Qui monte sur le podium \?$", "Ex2 Q2")
lire(r"^3\. Encadrer chaque temps entre deux nombres entiers qui se suivent, puis l’arrondir à la seconde\.$", "Ex2 Q3")
for phrase, quoi in (
        ("Le plus rapide est celui qui met le moins de temps. Pour comparer deux nombres décimaux, on compare les parties entières, puis les dixièmes, puis les centièmes.",
         "Ex2 Q1 méthode"),
        (rf"Les deux temps ont la même partie entière, ${E2}$ : on regarde les dixièmes, ${dixiemes(NORA)}$ pour Nora et ${dixiemes(ELIO)}$ pour Elio.", "Ex2 Q1 étape 1"),
        (rf"${dixiemes(ELIO)} < {dixiemes(NORA)}$, donc ${lx(ELIO)} < {lx(NORA)}$. On peut aussi écrire ${lx(NORA)} = {lx(NORA, 2)}$ et comparer : "
         rf"${centiemes2(ELIO)} < {centiemes2(NORA)}$.", "Ex2 Q1 étape 2"),
        (rf"${lx(ELIO)} < {lx(NORA)}$ : Elio a mis moins de temps, il a nagé plus vite que Nora.", "Ex2 Q1 résultat"),
        (rf"Comparer ${centiemes2(ELIO)}$ et ${dixiemes(NORA)}$ comme des nombres entiers, puis répondre « Nora ». Les chiffres après la virgule ne se comparent pas ainsi : "
         rf"${lx(NORA)} = {lx(NORA, 2)}$ et ${centiemes2(NORA)} > {centiemes2(ELIO)}$, donc c’est Nora qui a mis le plus de temps.", "Ex2 Q1 erreur"),
        ("On range les temps du plus petit au plus grand : le premier est le plus rapide.", "Ex2 Q2 méthode"),
        (rf"{o0} est la seule sous les ${E2}$ secondes : ${lx(v0)} < {E2}$, et les trois autres temps commencent par ${E2}$.", "Ex2 Q2 étape 1"),
        (rf"On compare leurs dixièmes : ${dixiemes(v1)} < {dixiemes(v2)} < {dixiemes(v3)}$, donc ${lx(v1)} < {lx(v2)} < {lx(v3)}$.", "Ex2 Q2 étape 2"),
        (rf"${lx(v0)} < {lx(v1)} < {lx(v2)} < {lx(v3)}$ : {o0}, {o1}, {o2}, puis {o3}. {o0}, {o1} et {o2} montent sur le podium.", "Ex2 Q2 résultat"),
        (rf"Ranger du plus grand temps au plus petit et donner la première place à {o3} : « {o3}, {o2}, {o1}, {o0} ». Le plus rapide met le moins de temps : "
         rf"${lx(v0)} < {lx(v1)}$, {o0} est première.", "Ex2 Q2 erreur"),
        ("Arrondir à l’unité, c’est prendre l’entier le plus proche, et le chiffre des dixièmes décide : de $0$ à $4$, on garde l’entier du dessous ; "
         "de $5$ à $9$, on prend l’entier du dessus.", "Ex2 Q3 méthode"),
        (" ; ".join(rf"${math.floor(v_)} < {lx(v_)} < {math.floor(v_) + 1}$" for _, v_ in ORD2) + ".", "Ex2 Q3 étape 1"),
        (rf"${lx(v0)}$ a ${dixiemes(v0)}$ dixièmes : il s’arrondit à ${arrondi(v0)}$. ${lx(v1)}$ et ${lx(v2)}$ ont ${dixiemes(v1)}$ et ${dixiemes(v2)}$ dixièmes : "
         rf"ils s’arrondissent à ${arrondi(v1)}$. ${lx(v3)}$ a ${dixiemes(v3)}$ dixièmes : il s’arrondit à ${arrondi(v3)}$.", "Ex2 Q3 étape 2"),
        (rf"À la seconde près : {o0} ${arrondi(v0)}$ s, {o1} ${arrondi(v1)}$ s, {o2} ${arrondi(v2)}$ s et {o3} ${arrondi(v3)}$ s.", "Ex2 Q3 résultat"),
        (rf"Arrondir ${lx(v0)}$ à « ${math.floor(v0)}$ » en gardant la partie entière. L’entier le plus proche est ${arrondi(v0)}$ : "
         rf"${arrondi(v0)} - {lx(v0)} = {lx(arrondi(v0) - v0)}$, alors que ${lx(v0)} - {math.floor(v0)} = {lx(v0 - math.floor(v0))}$.", "Ex2 Q3 erreur")):
    ecrit(phrase, quoi)

# ======================================================================= Exercice 3 : l’aquarium
g = lire(r"La classe remplit son aquarium, qui contient \$(\d+)\$ L quand il est plein\. Elle verse d’abord un broc de \$(\d+)\{,\}(\d+)\$ L, "
         r"puis une bassine de \$(\d+)\{,\}(\d+)\$ L\.", "Ex3 énoncé")
arret_si(g is None, "énoncé de l’exercice 3 illisible")
P = int(g[0])
BR, BA = lu(g[1], g[2]), lu(g[3], g[4])
g = lire(r"^3\. Une semaine après avoir été rempli, l’aquarium ne contient plus que \$(\d+)\{,\}(\d+)\$ L\. Quel volume d’eau s’est évaporé \? "
         r"Est-ce plus ou moins qu’un demi-litre \?$", "Ex3 Q3")
arret_si(g is None, "question 3 de l’exercice 3 illisible")
RE = lu(g[0], g[1])
ok((FIG.EX3_PLEIN, FIG.EX3_BROC, FIG.EX3_BASSINE, FIG.EX3_RESTE) == (P, BR, BA, RE), "schémas : données de l’aquarium")
V = BR + BA
M3 = P - V
EV = P - RE
uS, dS, cS = chiffres(BR, (0, -1, -2))
uA, dA, cA = chiffres(BA, (0, -1, -2))
c2S = centiemes2(BR)
ok(ndec(BR) == 2 and ndec(BA) == 1 and cS + cA < 10 and dS + dA >= 10 and c2S + dA < 100 and c2S + 10 * dA >= 100,
   "Ex3 Q1 : broc au centième, bassine au dixième, une retenue des dixièmes seulement (forme des phrases)")
E3 = math.floor(V) + 1
ok(V < E3 < P and BR < M3 and ndec(M3) == 2, "Ex3 Q2 : il manque plus d’un broc (forme des phrases)")
DIX3 = F(math.floor(RE * 10) + 1, 10)
ok(P - 1 < RE < DIX3 < P and ndec(RE) == 2 and EV < F(1, 2), "Ex3 Q3 : moins d’un demi-litre évaporé, au centième")
W1 = uS + uA + F(c2S + dA, 100)
W2 = (P - math.floor(V)) + (V - math.floor(V))
haut, bas = f"{P * 100:04d}", f"{int(RE * 100):04d}"
W3 = F(int("".join(str(abs(int(a_) - int(b_))) for a_, b_ in zip(haut, bas))), 100)
ok(RE + W3 > P and W3 != EV, "Ex3 Q3 : l’erreur fréquente donne un mauvais résultat")
lire(r"^1\. Combien de litres d’eau la classe a-t-elle versés \?$", "Ex3 Q1")
ecrit(rf"2. Combien de litres manque-t-il pour remplir l’aquarium ? Un deuxième broc de ${lx(BR)}$ L suffit-il ?", "Ex3 Q2")
for phrase, quoi in (
        (rf"On pose l’addition en alignant les virgules : les unités sous les unités, les dixièmes sous les dixièmes. On écrit ${lx(BA)} = {lx(BA, 2)}$ pour avoir autant de chiffres.",
         "Ex3 Q1 méthode"),
        (rf"Centièmes : ${cS} + {cA} = {cS + cA}$. Dixièmes : ${dS} + {dA} = {dS + dA}$, on écrit ${(dS + dA) % 10}$ et on retient $1$ unité.", "Ex3 Q1 étape 1"),
        (rf"Unités : $1 + {uS} + {uA} = {1 + uS + uA}$. Donc ${lx(BR)} + {lx(BA)} = {lx(V)}$.", "Ex3 Q1 étape 2"),
        (rf"La classe a versé ${lx(V)}$ L d’eau.", "Ex3 Q1 résultat"),
        (rf"Ajouter les parties entières, puis ${c2S}$ et ${dA}$, et trouver « ${lx(W1)}$ ». Les ${dA}$ dixièmes de ${lx(BA)}$ valent ${10 * dA}$ centièmes : "
         rf"${c2S} + {10 * dA} = {c2S + 10 * dA}$ centièmes, soit ${lx(F(c2S + 10 * dA, 100))}$, et ${uS} + {uA} + {lx(F(c2S + 10 * dA, 100))} = {lx(V)}$.", "Ex3 Q1 erreur"),
        (rf"On cherche ce qu’il faut ajouter à ${lx(V)}$ pour arriver à ${P}$ : on avance jusqu’à l’unité suivante, puis jusqu’à ${P}$.", "Ex3 Q2 méthode"),
        (rf"De ${lx(V)}$ à ${E3}$ : ${lx(E3 - V)}$. De ${E3}$ à ${P}$ : ${P - E3}$. En tout, ${lx(E3 - V)} + {P - E3} = {lx(M3)}$ ; on vérifie : ${lx(V)} + {lx(M3)} = {P}$.",
         "Ex3 Q2 étape 1"),
        (rf"${lx(BR)} < {lx(M3)}$ : un deuxième broc ne remplit pas l’aquarium.", "Ex3 Q2 étape 2"),
        (rf"Il manque ${lx(M3)}$ L : un deuxième broc de ${lx(BR)}$ L ne suffit pas.", "Ex3 Q2 résultat"),
        (rf"Retirer seulement la partie entière, ${P} - {math.floor(V)} = {P - math.floor(V)}$, et garder les centièmes : « ${lx(W2)}$ ». "
         rf"On vérifie : ${lx(V)} + {lx(W2)} = {lx(V + W2)}$, pas ${P}$.", "Ex3 Q2 erreur"),
        (rf"On cherche l’écart entre ${lx(RE)}$ L et ${P}$ L, puis on le compare à un demi-litre, $0{{,}}5$ L.", "Ex3 Q3 méthode"),
        (rf"De ${lx(RE)}$ à ${lx(DIX3)}$ : ${lx(DIX3 - RE)}$. De ${lx(DIX3)}$ à ${P}$ : ${lx(P - DIX3)}$. En tout, ${lx(DIX3 - RE)} + {lx(P - DIX3)} = {lx(EV)}$.",
         "Ex3 Q3 étape 1"),
        (rf"$0{{,}}5 = 0{{,}}50$, et ${centiemes2(EV)} < 50$ : ${lx(EV)} < 0{{,}}5$.", "Ex3 Q3 étape 2"),
        (rf"${lx(EV)}$ L d’eau s’est évaporé : c’est moins qu’un demi-litre.", "Ex3 Q3 résultat"),
        (rf"Soustraire dans chaque colonne le petit chiffre du grand et trouver « ${lx(W3)}$ ». On vérifie : ${lx(RE)} + {lx(W3)} = {lx(RE + W3)}$, bien plus que ${P}$.",
         "Ex3 Q3 erreur")):
    ecrit(phrase, quoi)

# ======================================================================= 1. Chaque relation
OPS = r"(=|<|>|\\neq)"
stats = {"egalites": 0, "comparaisons": 0, "affectations": 0}


def enonces(txt):
    sortie = []
    for r_ in re.findall(r"\$([^$]+)\$", txt):
        for morceau in re.split(r"\\qquad|\\quad", r_):
            sortie.append(" ".join(morceau.split()))
    return sortie


def relations(brut, ou):
    morceaux = re.split(OPS, brut)
    if len(morceaux) < 3:
        return
    membres, ops = [x.strip() for x in morceaux[0::2]], morceaux[1::2]
    if not all(membres):
        ok(False, f"{ou} : relation incomplète « {brut} »")
        return
    for i, op in enumerate(ops):
        a_, b_ = membres[i], membres[i + 1]
        va, vb = valeur(a_), valeur(b_)
        if va is None or vb is None:
            ok(False, f"{ou} : relation illisible « {brut} »")
            continue
        if op == "=":
            stats["egalites"] += 1
            ok(va == vb, f"{ou} : égalité fausse « {brut} » ({a_} ≠ {b_})")
        else:
            stats["comparaisons"] += 1
            ok({"<": va < vb, ">": va > vb, "\\neq": va != vb}[op], f"{ou} : comparaison fausse « {brut} »")


parties = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
for i in range(1, len(parties), 2):
    for brut in enonces(parties[i + 1]):
        relations(brut, f"Ex{parties[i]}")
for brut in enonces(parties[0]):
    relations(brut, "introduction")
ok(stats["egalites"] >= 34 and stats["comparaisons"] >= 24, f"relations lues : {stats}")

# calculs en texte simple (FAQ, textes des images) : « 3,46 = 346/100 », « 41,9 < 42,06 »
NBT = r"[+\u2212]?\d+(?:,\d+)?(?:/\d+)?"
MEMBRE = rf"{NBT}(?: [+\u2212×÷] {NBT})*"
CHAINE = rf"(?<![\w,./])(?<![\w)] [+\u2212×÷] ){MEMBRE}(?: (?:=|<|>) {MEMBRE})+(?![\w(/])(?! [+\u2212×÷] [\w(])"
texte_stats = {"FAQ": 0, "images": 0, "schémas": 0}


def calcul_texte(e):
    e = e.replace(MOINS, "-").replace("×", "*").replace("÷", "/")
    e = re.sub(r"(\d),(\d)", r"\1.\2", e)
    if not re.fullmatch(r"[\d.()+\-*/ ]+", e):
        return None
    try:
        return F(eval(re.sub(r"(\d+\.\d+|\d+)", r"F('\1')", e), {"F": F, "__builtins__": {}}))
    except Exception:
        return None


def relations_texte(txt, ou, cle):
    for m_ in re.finditer(CHAINE, txt):
        brut = m_.group(0)
        morceaux = re.split(r" (=|<|>) ", brut)
        vals = [calcul_texte(x) for x in morceaux[0::2]]
        for k, op in enumerate(morceaux[1::2]):
            a_, b_ = vals[k], vals[k + 1]
            if a_ is None or b_ is None:
                ok(False, f"{ou} : calcul illisible « {brut} »")
                continue
            texte_stats[cle] += 1
            ok({"=": a_ == b_, "<": a_ < b_, ">": a_ > b_}[op], f"{ou} : calcul faux « {brut} »")


# ======================================================================= 3. Les schémas
N_ = list(FIG.FIGURES)
fig = dict(FIG.FIGURES)
arret_si(len(N_) != 13, f"{len(N_)} figures au lieu de 13")
NUM = r"(-?\d+\.\d{3})"
P2 = rf"\({NUM},{NUM}\)"


def accolade_fin(s, j):
    prof = 0
    for i in range(j, len(s)):
        prof += {"{": 1, "}": -1}.get(s[i], 0)
        if prof == 0:
            return i
    raise ValueError(s)


def textes(code_):
    res = []
    for m_ in re.finditer(r"(?:\]|\))\s*\{", code_):
        fin = accolade_fin(code_, m_.end() - 1)
        if code_[fin + 1:fin + 3].lstrip().startswith(";"):
            res.append(code_[m_.end():fin])
    return res


def proche(a, b, eps=0.0011):
    return abs(float(a) - float(b)) <= eps


def noeuds(code_):
    return [(o, float(x), float(y), t_) for o, x, y, t_ in re.findall(r"^\\node\[([^\]]*)\] at " + P2 + r" \{(.*)\};$", code_, re.M)]


def traits(code_):
    return [(o, float(a), float(b), float(c), float(e)) for o, a, b, c, e in
            re.findall(r"^\\draw\[([^\]]*(?:\[[^\]]*\][^\]]*)*)\] " + P2 + " -- " + P2 + ";$", code_, re.M)]


def rectangles(code_):
    """(fond, bord, x1, y1, x2, y2) des rectangles remplis (coins rangés)."""
    res = []
    for f_, b_, x1, y1, x2, y2 in re.findall(r"^\\filldraw\[fill=([^,\]]+), draw=([^,\]]+), line width=[\d.]+pt\] " + P2 + " rectangle " + P2 + ";$", code_, re.M):
        x1, y1, x2, y2 = float(x1), float(y1), float(x2), float(y2)
        res.append((f_, b_, min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2)))
    return res


def points(code_):
    return [(c, float(x), float(y)) for c, x, y in re.findall(r"^\\fill\[([^\]]+)\] " + P2 + r" circle \(0\.075\);$", code_, re.M)]


def accolades(code_):
    """(couleur, x1, y1, x2, y2) des accolades, dans le sens du tracé."""
    return [(c, float(x1), float(y1), float(x2), float(y2)) for c, x1, y1, x2, y2 in
            re.findall(r"^\\draw\[([^,\]]+), line width=0\.8pt, decorate, decoration=\{brace, amplitude=4pt\}\] " + P2 + " -- " + P2 + ";$", code_, re.M)]


def arcs(code_):
    """(couleur, x départ, y départ, x arrivée, y arrivée, hauteur des points de contrôle) des sauts fléchés."""
    res = []
    for c, a, b, c1, c2, d1, d2, e, f_ in re.findall(r"^\\draw\[([^,\]]+), line width=1\.1pt, -\{Stealth\[length=2\.2mm\]\}\] " + P2 + r" \.\. controls " + P2 + " and " + P2
                                                    + r" \.\. " + P2 + ";$", code_, re.M):
        ok(proche(c1, a) and proche(d1, e) and proche(c2, d2) and proche(b, f_), "saut : arc symétrique")
        res.append((c, float(a), float(b), float(e), float(f_), float(c2)))
    return res


def graduations(code_, y):
    """Abscisses des graduations (traits verticaux centrés sur la hauteur y), grandes et petites."""
    gr, pe = [], []
    for o, x1, y1, x2, y2 in traits(code_):
        if o.startswith("otInk, line width=") and proche(x1, x2) and proche((y1 + y2) / 2, y):
            (gr if abs(y2 - y1) > 0.2 else pe).append(x1)
    return sorted(gr), sorted(pe)


def axe(code_):
    """Hauteur et début de l'axe fléché (le plus long trait horizontal fléché)."""
    fl = [(x2 - x1, y1, x1, x2) for o, x1, y1, x2, y2 in traits(code_) if "Stealth" in o and proche(y1, y2) and o.startswith("otInk")]
    return max(fl) if fl else None


def texte_en(code_, x, y=None, eps=0.0011):
    return [t_ for o, xx, yy, t_ in noeuds(code_) if proche(xx, x, eps) and (y is None or proche(yy, y, eps))]


def couleur(o):
    m_ = re.search(r"text=([^,]+)", o)
    return m_.group(1) if m_ else None


COUL_J = {"otRed": "rouge", "otNavy": "bleu", "otGreenDark": "vert"}


def jetons(code_):
    """(couleur, x, y, rayon) de chaque jeton."""
    res = []
    for f_, b_, x, y, r in re.findall(r"^\\filldraw\[fill=([^,\]]+), draw=([^,\]]+), line width=0\.6pt\] " + P2 + r" circle \(" + NUM + r"\);$", code_, re.M):
        c_ = COUL_J.get(f_.split("!")[0])
        ok(c_ is not None and b_ == f_.split("!")[0], f"jeton de couleur inconnue ({f_}, {b_})")
        res.append((c_, float(x), float(y), float(r)))
    return res


def chevauchements(js):
    return [(a, b) for i, a in enumerate(js) for b in js[i + 1:] if math.hypot(a[1] - b[1], a[2] - b[2]) < a[3] + b[3] - 0.001]


def compte(js):
    return tuple(sum(1 for j in js if j[0] == c_) for c_ in COULEURS)


def cellules(code_):
    """Lignes du tableau de numération, de haut en bas : [(x1, x2, y1, y2, fond, texte, options du texte)]."""
    lignes = {}
    for f_, b_, x1, y1, x2, y2 in rectangles(code_):
        if b_ != "otInk!55":
            continue
        n_ = [(o, t_) for o, xx, yy, t_ in noeuds(code_) if proche(xx, (x1 + x2) / 2) and proche(yy, (y1 + y2) / 2)]
        lignes.setdefault(round(y1, 3), []).append((x1, x2, y1, y2, f_, n_[0][1] if len(n_) == 1 else None, n_[0][0] if len(n_) == 1 else ""))
    return [sorted(v) for _, v in sorted(lignes.items(), reverse=True)]


def controle_tableau(code_, nom, entetes, lignes_att):
    """En-têtes, colonnes égales et accolées, chiffres de chaque ligne, virgule après les unités ; renvoie (lignes, colonnes)."""
    lg = cellules(code_)
    ok(len(lg) == 1 + len(lignes_att), f"{nom} : {len(lg)} lignes au tableau")
    if len(lg) != 1 + len(lignes_att):
        return lg, []
    ok([c[5] for c in lg[0]] == entetes, f"{nom} : en-têtes {[c[5] for c in lg[0]]}")
    cols = [(c[0], c[1]) for c in lg[0]]
    larg = cols[0][1] - cols[0][0]
    ok(all(proche(b - a, larg) for a, b in cols) and all(proche(cols[j][1], cols[j + 1][0]) for j in range(len(cols) - 1)), f"{nom} : colonnes égales et accolées")
    for i in range(len(lg) - 1):
        ok(proche(lg[i][0][2], lg[i + 1][0][3]), f"{nom} : lignes accolées")
    for row, att in zip(lg[1:], lignes_att):
        ok([(round(c[0], 3), round(c[1], 3)) for c in row] == [(round(a, 3), round(b, 3)) for a, b in cols], f"{nom} : cellules alignées sous les en-têtes")
        ok([c[5] for c in row] == [f"${d}$" for d in att], f"{nom} : chiffres {[c[5] for c in row]} au lieu de {att}")
    vg = [(x1, min(y1, y2), max(y1, y2)) for o, x1, y1, x2, y2 in traits(code_) if o == "otRed, line width=1.8pt" and proche(x1, x2)]
    iu = entetes.index("unités") if "unités" in entetes else 0
    ok(len(vg) == 1 and proche(vg[0][0], cols[iu][1]), f"{nom} : la virgule juste après le chiffre des unités")
    if len(vg) == 1:
        ok(vg[0][1] < lg[-1][0][2] and lg[1][0][3] <= vg[0][2] < lg[0][0][3], f"{nom} : virgule sur toutes les lignes de chiffres, sans barrer les en-têtes")
    return lg, cols


fig_rel = 0
VALEURS_TXT = {"rouge": "$1$", "bleu": rf"${fr(1, 10)}$", "vert": rf"${fr(1, 100)}$"}

# --- Ex1, énoncé : jetons comptés un à un
code = fig[N_[0]]
js = jetons(code)
ytop = max((j[2] for j in js), default=0)
leg = sorted((j for j in js if proche(j[2], ytop)), key=lambda j: j[1])
ok([j[0] for j in leg] == list(COULEURS), f"énoncé Ex1 : légende rouge, bleu, vert ({[j[0] for j in leg]})")
for j in leg:
    ok(texte_en(code, j[1] + 0.22, j[2]) == [VALEURS_TXT[j[0]]] and VAL[j[0]] == valeur(VALEURS_TXT[j[0]].strip("$")), f"énoncé Ex1 : valeur du jeton {j[0]}")
noms = {t_: (x, y) for o, x, y, t_ in noeuds(code) if t_ in J}
ok(sorted(noms, key=lambda n_: -noms[n_][1]) == list(J), "énoncé Ex1 : joueurs dans l’ordre de l’énoncé")
comptes1 = {n_: [] for n_ in J}
for j in sorted((j for j in js if not proche(j[2], ytop)), key=lambda j: (-j[2], j[1])):
    cands = [n_ for n_ in noms if noms[n_][1] >= j[2] - 0.01 and noms[n_][1] - j[2] < 0.75]
    ok(bool(cands), f"énoncé Ex1 : jeton isolé à ({j[1]:.2f}, {j[2]:.2f})")
    if cands:
        n_ = min(cands, key=lambda z: noms[z][1])
        comptes1[n_].append(j)
        ok(j[1] - j[3] > noms[n_][0] + 1.25, f"énoncé Ex1 : jeton sur le nom de {n_}")
for n_ in J:
    ok(compte(comptes1[n_]) == J[n_], f"énoncé Ex1 : jetons de {n_} {compte(comptes1[n_])} au lieu de {J[n_]}")
    seq = [j[0] for j in comptes1[n_]]
    ok(seq == sorted(seq, key=COULEURS.index), f"énoncé Ex1 : jetons de {n_} rangés par couleur")
ok(not chevauchements(js), "énoncé Ex1 : jetons qui se chevauchent")
ok(sorted(textes(code)) == sorted(["valeurs :", *VALEURS_TXT.values(), *J]), f"énoncé Ex1 : textes {textes(code)}")

# --- Ex1, Q1 et Q2 : tableaux de numération
for k_, nom, att, zero in ((1, "Romy", (rR, bR, vR), None), (2, "Max", (rM, bM, vM), 1)):
    code = fig[N_[k_]]
    lg, cols = controle_tableau(code, f"figure {N_[k_]}", ["unités", "dixièmes", "centièmes"], [att])
    if len(lg) == 2:
        ok([c[4] for c in lg[1]] == ["otOrange!25" if j == zero else "white" for j in range(3)], f"figure {N_[k_]} : seul le 0 des dixièmes est mis en valeur")
        xc = (cols[0][0] + cols[-1][1]) / 2
        bas = [t_ for o, x, y, t_ in noeuds(code) if proche(x, xc) and y < lg[1][0][2]]
        val = VR if k_ == 1 else VM
        ok(bas == [rf"${lx(val)} = {fr(NR, 100)}$" if k_ == 1 else f"${lx(val)}$"], f"figure {N_[k_]} : nombre écrit sous le tableau ({bas})")
        ok(sum(d * F(1, 10 ** j) for j, d in enumerate(att)) == val, f"figure {N_[k_]} : les chiffres du tableau donnent {dec(val)}")
    if k_ == 2:
        haut = [t_ for o, x, y, t_ in noeuds(code) if lg and y > lg[0][0][3]]
        ok(haut == ["le $0$ garde la place des dixièmes"], f"figure {N_[k_]} : phrase sur le 0 ({haut})")
    attendus = ["unités", "dixièmes", "centièmes"] + [f"${d}$" for d in att] + ([rf"${lx(VR)} = {fr(NR, 100)}$"] if k_ == 1 else [f"${lx(VM)}$", "le $0$ garde la place des dixièmes"])
    ok(sorted(textes(code)) == sorted(attendus), f"figure {N_[k_]} : textes {textes(code)}")

# --- Ex1, Q3 : l’échange, paquets de 10
code = fig[N_[3]]
js = jetons(code)
yav = [y for o, x, y, t_ in noeuds(code) if t_ == "avant"]
yap = [y for o, x, y, t_ in noeuds(code) if t_ == "après"]
ok(len(yav) == 1 and len(yap) == 1 and yav[0] > yap[0], "Ex1 Q3 : lignes « avant » et « après »")
if len(yav) == 1 and len(yap) == 1:
    seuil = (yav[0] + yap[0]) / 2
    avant = [j for j in js if j[2] > seuil]
    apres = [j for j in js if j[2] < seuil]
    ok(compte(avant) == (0, bS, 0), f"Ex1 Q3 : avant, {bS} jetons bleus ({compte(avant)})")
    ok(compte(apres) == (pS, resteS, 0), f"Ex1 Q3 : après, {pS} rouges et {resteS} bleus ({compte(apres)})")
    paq = [(min(float(a), float(c)), min(float(b), float(d)), max(float(a), float(c)), max(float(b), float(d))) for a, b, c, d in
           re.findall(r"^\\draw\[otNavy, line width=0\.8pt, dashed, rounded corners=4pt\] " + P2 + " rectangle " + P2 + ";$", code, re.M)]
    ok(len(paq) == pS, f"Ex1 Q3 : {len(paq)} paquets entourés au lieu de {pS}")
    dedans = set()
    rouges = sorted(j for j in apres if j[0] == "rouge")
    fl = [(x1, min(y1, y2), max(y1, y2)) for o, x1, y1, x2, y2 in traits(code) if o.startswith("otInk, line width=0.9pt, -{Stealth") and proche(x1, x2)]
    for x1, y1, x2, y2 in sorted(paq):
        ins = [j for j in avant if x1 + j[3] <= j[1] <= x2 - j[3] and y1 + j[3] <= j[2] <= y2 - j[3]]
        ok(len(ins) == 10, f"Ex1 Q3 : paquet de {len(ins)} jetons au lieu de 10")
        dedans.update(ins)
        xc = (x1 + x2) / 2
        r_ = [j for j in rouges if proche(j[1], xc)]
        f_ = [f for f in fl if proche(f[0], xc) and f[2] < y1 and r_ and f[1] > r_[0][2]]
        ok(len(r_) == 1 and len(f_) == 1, f"Ex1 Q3 : une flèche du paquet vers un jeton rouge (x = {xc:.2f})")
    restants = sorted(j[1] for j in avant if j not in dedans)
    ok(len(restants) == resteS and sorted(j[1] for j in apres if j[0] == "bleu") == restants, f"Ex1 Q3 : les {resteS} jetons bleus restants descendent tels quels")
ok(not chevauchements(js), "Ex1 Q3 : jetons qui se chevauchent")
ok(sorted(textes(code)) == sorted(["avant", "après", "$10$ bleus", "$1$ rouge", rf"${fr(bS, 10)} = {pS} + {fr(resteS, 10)} = {lx(VS)}$"]), f"Ex1 Q3 : textes {textes(code)}")

# --- Ex2, énoncé : la piscine
code = fig[N_[4]]
bassin = [r_ for r_ in rectangles(code) if r_[0] == "otNavy!12" and r_[1] == "otNavy"]
ok(len(bassin) == 1, "énoncé Ex2 : le bassin")
if bassin:
    _, _, xa, ya, xb, yb = bassin[0]
    sep = sorted(y1 for o, x1, y1, x2, y2 in traits(code) if o.startswith("otNavy!60, line width=0.8pt, dash pattern") and proche(y1, y2) and proche(x1, xa) and proche(x2, xb))
    nl = len(T2)
    hl = (yb - ya) / nl
    ok(len(sep) == nl - 1 and all(proche(sep[k], ya + (k + 1) * hl) for k in range(len(sep))), f"énoncé Ex2 : {nl} couloirs égaux")
    for k, (n_, v_) in enumerate(T2):
        yc = ya + (nl - 0.5 - k) * hl
        ok(texte_en(code, xa + 0.2, yc) == [n_] and texte_en(code, xb - 0.2, yc) == [f"${lx(v_)}$ s"], f"énoncé Ex2 : couloir {k + 1}, {n_} en ${lx(v_)}$ s")
    fl = [(x1, x2) for o, x1, y1, x2, y2 in traits(code) if o.startswith("otMuted") and "Stealth" in o and proche(y1, y2) and y1 > yb]
    ok(len(fl) == 1 and proche(fl[0][0], xa) and proche(fl[0][1], xb), "énoncé Ex2 : flèche des 50 m du départ à l’arrivée")
ok(sorted(textes(code)) == sorted([n_ for n_, _ in T2] + [f"${lx(v_)}$ s" for _, v_ in T2] + ["$50$ m", "départ", "arrivée"]), f"énoncé Ex2 : textes {textes(code)}")

# --- Ex2, Q1 : tableau de comparaison
code = fig[N_[5]]
lg, cols = controle_tableau(code, f"figure {N_[5]}", ["dizaines", "unités", "dixièmes", "centièmes"], [chiffres(NORA, (1, 0, -1, -2)), chiffres(ELIO, (1, 0, -1, -2))])
if len(lg) == 3:
    ok(all(row[2][4] == "otOrange!25" for row in lg) and all(c[4] != "otOrange!25" for row in lg for j, c in enumerate(row) if j != 2), "Ex2 Q1 : la colonne des dixièmes, et elle seule, en valeur")
    ok([couleur(c[6]) for c in lg[1]] == ["otInk", "otInk", "otInk", "otMuted"] and [couleur(c[6]) for c in lg[2]] == ["otInk"] * 4, "Ex2 Q1 : le 0 ajouté à 42,7 en gris")
    for row, n_ in zip(lg[1:], ("Nora", "Elio")):
        ok(texte_en(code, cols[0][0] - 0.15, (row[0][2] + row[0][3]) / 2) == [n_], f"Ex2 Q1 : {n_} devant sa ligne")
    ok(texte_en(code, cols[2][0]) == [rf"${lx(ELIO)} < {lx(NORA)}$"], "Ex2 Q1 : la comparaison sous la virgule")
ok(sorted(textes(code)) == sorted(["dizaines", "unités", "dixièmes", "centièmes", "Nora", "Elio", rf"${lx(ELIO)} < {lx(NORA)}$"]
                                  + [f"${d}$" for v_ in (NORA, ELIO) for d in chiffres(v_, (1, 0, -1, -2))]), f"Ex2 Q1 : textes {textes(code)}")

# --- Ex2, Q2 : le podium
code = fig[N_[6]]
marches = sorted((r_ for r_ in rectangles(code) if r_[0] == "otNavy!14" and r_[1] == "otNavy"), key=lambda r_: r_[2])
ok(len(marches) == 3, "Ex2 Q2 : trois marches")
places = {}
for _, _, x1, y1, x2, y2 in marches:
    t_ = texte_en(code, (x1 + x2) / 2, (y1 + y2) / 2)
    ok(len(t_) == 1 and re.fullmatch(r"\$[123]\$", t_[0] or ""), "Ex2 Q2 : numéro au milieu de la marche")
    if len(t_) == 1 and re.fullmatch(r"\$[123]\$", t_[0]):
        k = int(t_[0].strip("$"))
        places[k] = (x1, y1, x2, y2)
        n_, v_ = ORD2[k - 1]
        ok(texte_en(code, (x1 + x2) / 2, y2 + 0.08) == [deux(n_, f"${lx(v_)}$ s")], f"Ex2 Q2 : {n_} sur la marche {k}")
if sorted(places) == [1, 2, 3]:
    ok(places[2][0] < places[1][0] < places[3][0], "Ex2 Q2 : 2e à gauche, 1er au milieu, 3e à droite")
    ok(places[1][3] > places[2][3] > places[3][3] and len({round(p_[1], 3) for p_ in places.values()}) == 1, "Ex2 Q2 : marche 1 la plus haute, puis 2, puis 3, sur le même sol")
    sol = places[1][1]
    q4 = [(o, x) for o, x, y, t_ in noeuds(code) if t_ == deux(o3, f"${lx(v3)}$ s")]
    ok(len(q4) == 1 and couleur(q4[0][0]) == "otMuted" and all(not (p_[0] < q4[0][1] < p_[2]) for p_ in places.values()), f"Ex2 Q2 : {o3} à côté du podium")
    ok(any(o.startswith("otInk, line width=0.8pt") and proche(y1, sol) and proche(y2, sol) for o, x1, y1, x2, y2 in traits(code)), "Ex2 Q2 : le sol")
INEG = "$" + " < ".join(lx(v_) for _, v_ in ORD2) + "$"
ok(sorted(textes(code)) == sorted(["$1$", "$2$", "$3$", INEG] + [deux(n_, f"${lx(v_)}$ s") for n_, v_ in ORD2]), f"Ex2 Q2 : textes {textes(code)}")

# --- Ex2, Q3 : droite graduée en dixièmes, arrondis
code = fig[N_[7]]
ax = axe(code)
arret_si(ax is None, f"droite graduée de la figure {N_[7]} illisible")
_, Y7, XA7, XB7 = ax
gr, pe = graduations(code, Y7)
A7, B7 = math.floor(v0), math.floor(v3) + 1
ok(len(gr) == B7 - A7 + 1 and len(pe) == 9 * (B7 - A7) and proche(gr[0], XA7), f"Ex2 Q3 : graduations de {A7} à {B7} en dixièmes ({len(gr)} grandes, {len(pe)} petites)")
U7 = (gr[-1] - gr[0]) / (B7 - A7) if len(gr) > 1 else 1
toutes = sorted(gr + pe)
ok(all(proche(toutes[j + 1] - toutes[j], U7 / 10, 0.002) for j in range(len(toutes) - 1)), "Ex2 Q3 : graduations régulières")
ok(all(texte_en(code, g_, Y7 - 0.19) == [f"${A7 + j}$"] for j, g_ in enumerate(gr)), "Ex2 Q3 : entiers sous les grandes graduations")
X7 = lambda v_: gr[0] + float(v_ - A7) * U7  # noqa: E731
for x_ in (X7(F(2 * k + 1, 2)) for k in range(A7, B7)):
    ok(any(o.startswith("otMuted") and "dash" in o and proche(x1, x_, 0.002) and proche(x2, x_, 0.002) for o, x1, y1, x2, y2 in traits(code)), "Ex2 Q3 : pointillés aux milieux")
acc = accolades(code)
ok(len(acc) == B7 - A7, f"Ex2 Q3 : {len(acc)} accolades")
for c_, x1, y1, x2, y2 in acc:
    ok(x1 > x2 and proche(y1, y2) and y1 < Y7, "Ex2 Q3 : accolades sous la droite, pointe vers le bas")
    lab = [t_ for o, x, y, t_ in noeuds(code) if proche(x, (x1 + x2) / 2) and proche(y, y1 - 0.2)]
    m_ = re.fullmatch(r".*de \$(\d+)\$\\end\{tabular\}", lab[0]) if len(lab) == 1 else None
    ok(m_ is not None, "Ex2 Q3 : texte de l’accolade")
    if m_:
        n_ = int(m_.group(1))
        ok(lab[0] == deux("plus près", f"de ${n_}$"), "Ex2 Q3 : « plus près de … »")
        ok(proche(x2, X7(n_ - F(1, 2)), 0.002) and proche(x1, min(X7(n_ + F(1, 2)), gr[-1]), 0.002), f"Ex2 Q3 : accolade « plus près de {n_} » de {dec(n_ - F(1, 2))} à {dec(n_ + F(1, 2))}")
        for c, x, y in points(code):
            if x2 <= x <= x1:
                ok(c == c_, f"Ex2 Q3 : point à x={x:.2f} de la couleur de son accolade")
pts7 = points(code)
ok(len(pts7) == len(T2), f"Ex2 Q3 : {len(pts7)} points")
for c, x, y in pts7:
    v_ = A7 + F(round((x - gr[0]) / U7 * 1000), 1000)
    tps = [(n_, t_) for n_, t_ in T2 if proche(float(t_), A7 + (x - gr[0]) / U7, 0.001)]
    ok(proche(y, Y7) and len(tps) == 1, f"Ex2 Q3 : point à {float(v_):.3f}, sur un temps")
    if len(tps) == 1:
        n_, t_ = tps[0]
        lab = [(o, yy) for o, xx, yy, tx in noeuds(code) if proche(xx, x) and tx == deux(n_, f"${lx(t_)}$")]
        ok(len(lab) == 1 and couleur(lab[0][0]) == c and lab[0][1] > Y7, f"Ex2 Q3 : nom et temps au-dessus du point de {n_}")
        ok(c == ("otNavy" if arrondi(t_) == A7 + 1 else "otOrange!90!black"), f"Ex2 Q3 : couleur du point de {n_}")
ok(sorted(textes(code)) == sorted([f"${A7 + j}$" for j in range(B7 - A7 + 1)] + [deux("plus près", f"de ${n_}$") for n_ in range(A7 + 1, B7 + 1)]
                                  + [deux(n_, f"${lx(v_)}$") for n_, v_ in T2]), f"Ex2 Q3 : textes {textes(code)}")

# --- Ex3, énoncé : l’aquarium vide, le broc et la bassine
code = fig[N_[8]]
ok("otNavy!12" not in code, "énoncé Ex3 : l’aquarium est encore vide")
ok(sorted(textes(code)) == sorted([f"plein : ${P}$ L", "l’aquarium", deux("broc", f"${lx(BR)}$ L"), deux("bassine", f"${lx(BA)}$ L")]), f"énoncé Ex3 : textes {textes(code)}")

# --- Ex3, Q1 : addition posée
code = fig[N_[9]]
lg = cellules(code)
ok(len(lg) == 1 and [c[5] for c in lg[0]] == ["unités", "dixièmes", "centièmes"], "Ex3 Q1 : en-têtes unités, dixièmes, centièmes")
if len(lg) == 1 and len(lg[0]) == 3:
    cols = [(c[0], c[1]) for c in lg[0]]
    cx = [(a + b) / 2 for a, b in cols]
    gros = [(o, x, y, t_) for o, x, y, t_ in noeuds(code) if "fontsize{12}" in o and re.fullmatch(r"\$\d\$", t_)]
    rangs = sorted({round(y, 3) for _, _, y, _ in gros}, reverse=True)
    ok(len(rangs) == 3, f"Ex3 Q1 : {len(rangs)} lignes de chiffres")
    if len(rangs) == 3:
        for yv, v_, quoi in zip(rangs, (BR, BA, V), ("broc", "bassine", "total")):
            ligne = sorted((x, t_, couleur(o)) for o, x, y, t_ in gros if proche(y, yv))
            ok([round(x, 3) for x, _, _ in ligne] == [round(c, 3) for c in cx], f"Ex3 Q1 : chiffres du {quoi} dans les colonnes")
            ok([t_ for _, t_, _ in ligne] == [f"${d}$" for d in chiffres(v_, (0, -1, -2))], f"Ex3 Q1 : chiffres du {quoi}")
            ok([c for _, _, c in ligne] == ["otInk", "otInk", "otMuted" if ndec(v_) < 2 else "otInk"], f"Ex3 Q1 : 0 ajouté en gris ({quoi})")
            ok(len([1 for o, x, y, t_ in noeuds(code) if t_ == "$,$" and couleur(o) == "otRed" and proche(x, cols[0][1]) and proche(y, yv - 0.12)]) == 1, f"Ex3 Q1 : virgule alignée ({quoi})")
        ok(texte_en(code, cols[0][0] - 0.3, rangs[1]) == ["$+$"], "Ex3 Q1 : signe + devant la deuxième ligne")
        ok(any(o.startswith("otInk, line width=1.0pt") and proche(y1, y2) and rangs[2] < y1 < rangs[1] and x1 < cols[0][0] and x2 >= cols[-1][1] - 0.001
               for o, x1, y1, x2, y2 in traits(code)), "Ex3 Q1 : trait de l’addition")
        ret = [(x, y) for o, x, y, t_ in noeuds(code) if t_ == f"${(dS + dA) // 10}$" and couleur(o) == "otRed" and "fontsize{8.5}" in o]
        ok(len(ret) == 1 and cols[0][0] < ret[0][0] < cols[0][1] and ret[0][1] > rangs[0], "Ex3 Q1 : retenue en haut de la colonne des unités")
EXPL = rf"dixièmes : ${dS} + {dA} = {dS + dA}$, on écrit ${(dS + dA) % 10}$ et on retient ${(dS + dA) // 10}$"
ok(sorted(textes(code)) == sorted(["unités", "dixièmes", "centièmes", "$+$", f"${(dS + dA) // 10}$", EXPL] + ["$,$"] * 3
                                  + [f"${d}$" for v_ in (BR, BA, V) for d in chiffres(v_, (0, -1, -2))]), f"Ex3 Q1 : textes {textes(code)}")

# --- Ex3, Q2 : sauts sur la droite graduée
code = fig[N_[10]]
ax = axe(code)
arret_si(ax is None, f"droite graduée de la figure {N_[10]} illisible")
_, Y10, XA10, XB10 = ax
gr, pe = graduations(code, Y10)
A10 = math.floor(V)
ok(len(gr) == P - A10 + 1 and len(pe) == 9 and proche(gr[0], XA10), f"Ex3 Q2 : graduations de {A10} à {P} ({len(gr)} grandes, {len(pe)} petites)")
U10 = (gr[-1] - gr[0]) / (P - A10) if len(gr) > 1 else 1
ok(all(proche(gr[j], gr[0] + j * U10, 0.002) for j in range(len(gr))), "Ex3 Q2 : unités régulières")
ok([round(x, 3) for x in pe] == [round(gr[0] + k * U10 / 10, 3) for k in range(1, 10)], "Ex3 Q2 : dixièmes entre les deux premiers entiers")
ok(all(texte_en(code, g_, Y10 - 0.19) == [f"${A10 + j}$"] for j, g_ in enumerate(gr)), "Ex3 Q2 : entiers sous les graduations")
X10 = lambda v_: gr[0] + float(v_ - A10) * U10  # noqa: E731
pt = points(code)
ok(len(pt) == 1 and proche(pt[0][1], X10(V), 0.002) and proche(pt[0][2], Y10) and texte_en(code, pt[0][1], Y10 + 0.12) == [f"${lx(V)}$"], f"Ex3 Q2 : point {dec(V)} à l’échelle")
sa = sorted(arcs(code), key=lambda a_: a_[1])
ok(len(sa) == 2, "Ex3 Q2 : deux sauts")
if len(sa) == 2:
    ok(abs(sa[0][1] - X10(V)) < 0.06 and proche(sa[0][3], X10(E3), 0.002) and proche(sa[1][1], X10(E3), 0.002) and proche(sa[1][3], X10(P), 0.002),
       f"Ex3 Q2 : sauts {dec(V)} → {E3} → {P}")
    for a_, t_ in zip(sa, (f"$+{lx(E3 - V)}$", f"$+{P - E3}$")):
        ok([tx for o, x, y, tx in noeuds(code) if proche(x, (a_[1] + a_[3]) / 2) and y > a_[2]] == [t_], f"Ex3 Q2 : « {t_} » au-dessus de son saut")
ok(sorted(textes(code)) == sorted([f"${A10 + j}$" for j in range(P - A10 + 1)] + [f"${lx(V)}$", f"$+{lx(E3 - V)}$", f"$+{P - E3}$", rf"${lx(E3 - V)} + {P - E3} = {lx(M3)}$"]),
   f"Ex3 Q2 : textes {textes(code)}")

# --- Ex3, Q3 : repères de l’aquarium, niveau de l’eau
code = fig[N_[11]]
rep = sorted((y1, x2 - x1) for o, x1, y1, x2, y2 in traits(code) if o.startswith("otInk, line width=") and proche(y1, y2) and x2 > x1 and x2 - x1 < 0.4)
ok(len(rep) == 11, f"Ex3 Q3 : {len(rep)} repères au lieu de 11")
if len(rep) == 11:
    y11, y12 = rep[0][0], rep[-1][0]
    ok(all(proche(rep[k][0], y11 + k * (y12 - y11) / 10, 0.002) for k in range(11)), "Ex3 Q3 : repères réguliers, en dixièmes de litre")
    ok([k for k in range(11) if rep[k][1] > 0.2] == [0, 5, 10], "Ex3 Q3 : grands repères à 11 L, 11,5 L et 12 L")
    xr = [x1 for o, x1, y1, x2, y2 in traits(code) if o.startswith("otInk, line width=") and proche(y1, y11) and proche(y1, y2)]
    for k in (0, 5, 10):
        ok(texte_en(code, xr[0] + 0.38, y11 + k * (y12 - y11) / 10) == [f"${lx(P - 1 + F(k, 10))}$ L"] if xr else False, f"Ex3 Q3 : étiquette du repère {dec(P - 1 + F(k, 10))} L")
    YN = y11 + float(RE - (P - 1)) * (y12 - y11)
    niv = [y1 for o, x1, y1, x2, y2 in traits(code) if o == "otNavy, line width=1.0pt" and proche(y1, y2)]
    ok(len(niv) == 1 and proche(niv[0], YN, 0.002), f"Ex3 Q3 : niveau de l’eau à {dec(RE)} L")
    eau = re.findall(r"^\\filldraw\[fill=otNavy!12, draw=none\] " + P2 + " rectangle " + P2 + ";$", code, re.M)
    ok(len(eau) == 1 and proche(eau[0][1], y11) and proche(eau[0][3], YN, 0.002), "Ex3 Q3 : l’eau monte jusqu’au niveau")
    ok(any("dash pattern" in o and proche(y1, y12) and proche(y2, y12) for o, x1, y1, x2, y2 in traits(code)), "Ex3 Q3 : ligne « plein » à 12 L")
    ac = accolades(code)
    ok(len(ac) == 1 and proche(ac[0][1], ac[0][3]) and proche(ac[0][2], y12) and proche(ac[0][4], YN, 0.002) and ac[0][1] > xr[0] + 0.4 if ac and xr else False,
       "Ex3 Q3 : accolade du niveau de l’eau jusqu’à 12 L, à droite des repères")
    if len(ac) == 1:
        ok(texte_en(code, ac[0][1] + 0.22, (ac[0][2] + ac[0][4]) / 2, 0.002) == [f"${lx(EV)}$ L évaporés"], "Ex3 Q3 : texte de l’accolade")
ok(sorted(textes(code)) == sorted([f"${lx(P - 1)}$ L", f"${lx(P - F(1, 2))}$ L", f"${lx(P)}$ L", f"${lx(RE)}$ L", "plein", f"${lx(EV)}$ L évaporés",
                                   rf"${lx(DIX3 - RE)} + {lx(P - DIX3)} = {lx(EV)}$", rf"${lx(EV)} < 0{{,}}5$ : moins d’un demi-litre"]), f"Ex3 Q3 : textes {textes(code)}")

# --- carte : les jetons de Romy
code = fig[N_[12]]
ok(compte(jetons(code)) == J["Romy"], f"carte : les jetons de Romy ({compte(jetons(code))})")
TITRES = re.findall(r"^## Exercice \d+ : (.+) \{Primaire\}$", CORPS, re.M)
ok(len(TITRES) == 3 and sorted(textes(code)) == sorted(["Nombres décimaux", "Exercices corrigés · CM1", TITRES[0], TITRES[1], "Synthèse : " + TITRES[2][0].lower() + TITRES[2][1:]])
   if len(TITRES) == 3 else False, f"carte : textes {textes(code)}")

for nom in N_:
    for tx_ in textes(fig[nom]):
        for brut in enonces(tx_):
            avant_ = sum(stats.values())
            relations(brut, f"figure {nom}")
            fig_rel += sum(stats.values()) - avant_
        relations_texte(re.sub(r"\$[^$]*\$", " ", tx_), f"figure {nom}", "schémas")
ok(fig_rel >= 10, f"relations des schémas lues : {fig_rel}")

# schémas des énoncés : aucune réponse
for nom in (N_[0], N_[4], N_[8]):
    ecrits = " ".join(textes(fig[nom]))
    ok("=" not in ecrits and "<" not in ecrits and ">" not in ecrits, f"énoncé : le schéma {nom} donne un résultat")
ok("{,}" not in " ".join(textes(fig[N_[0]])), "énoncé Ex1 : aucun nombre à virgule")

# textes alternatifs, refaits avec les données
ALTS = [
    f"Jeu du banquier : un jeton rouge vaut 1, un bleu 1/10 et un vert 1/100 ; Romy a {rR} rouges, {bR} bleus et {vR} verts, Max {rM} rouges et {vM} verts, Sacha {bS} bleus",
    f"Tableau de numération : Romy a {rR} unités, {bR} dixièmes et {vR} centièmes, soit {dec(VR)} = {NR}/100",
    f"Tableau de numération : Max a {rM} unités, 0 dixième et {vM} centièmes, soit {dec(VM)} ; le 0 garde la place des dixièmes",
    f"Les {bS} jetons bleus de Sacha : {pS} paquets de 10 échangés contre {pS} jetons rouges, et {resteS} jetons bleus qui restent ; {bS}/10 = {pS} + {resteS}/10 = {dec(VS)}",
    f"Piscine à {len(T2)} couloirs et temps du 50 mètres nage libre : " + ", ".join(f"{n_} {dec(v_)} s" for n_, v_ in T2[:-1]) + f" et {T2[-1][0]} {dec(T2[-1][1])} s",
    f"Tableau de numération : {dec(NORA, 2)} et {dec(ELIO)} ont la même partie entière, {dixiemes(NORA)} dixièmes contre {dixiemes(ELIO)} ; {dec(ELIO)} < {dec(NORA)}",
    f"Podium : {o0} {dec(v0)} s, {o1} {dec(v1)} s et {o2} {dec(v2)} s, puis {o3} {dec(v3)} s ; " + " < ".join(dec(v_) for _, v_ in ORD2),
    f"Droite graduée de {A7} à {B7} en dixièmes : {dec(v0)}, {dec(v1)} et {dec(v2)} sont plus près de {arrondi(v0)}, et {dec(v3)} est plus près de {arrondi(v3)}",
    f"L’aquarium de la classe, de {P} L, encore vide, un broc de {dec(BR)} L et une bassine de {dec(BA)} L",
    f"Addition posée, virgules alignées : {dec(BR)} + {dec(BA, 2)} = {dec(V)}, avec une retenue des dixièmes vers les unités",
    f"Sauts sur une droite graduée : de {dec(V)} à {E3}, {dec(E3 - V)}, puis de {E3} à {P}, {P - E3} ; {dec(E3 - V)} + {P - E3} = {dec(M3)}",
    f"Repères de l’aquarium entre {P - 1} L et {P} L, en dixièmes : l’eau est à {dec(RE)} L ; {dec(DIX3 - RE)} + {dec(P - DIX3)} = {dec(EV)} et {dec(EV)} < 0,5",
    "Aperçu : exercices corrigés sur les nombres décimaux en CM1, écrire, comparer, ranger, arrondir, additionner et soustraire",
]
figs = INFO["figures"]
ok(len(ALTS) == len(figs), "un texte alternatif par figure")
for f_, a_ in zip(figs, ALTS):
    ok(f_["alt"] == a_, f"alt de {f_['nom']} :\n      page    : {f_['alt']}\n      attendu : {a_}")
for f_ in figs:
    relations_texte(f_["alt"], f"alt {f_['nom']}", "images")
ok(texte_stats["images"] >= 11, f"calculs des textes alternatifs lus : {texte_stats}")
NOMS = ["jetons-de-" + "-".join(n_.lower() for n_ in list(J)[:-1]) + f"-et-{list(J)[-1].lower()}", f"{rR}-unites-{bR}-dixiemes-{vR}-centiemes-egal-{tiret(VR)}",
        f"{tiret(VM)}-zero-au-rang-des-dixiemes", f"{bS}-dixiemes-{pS}-echanges-egal-{tiret(VS)}", "temps-du-50-metres-nage-libre", f"comparer-{tiret(NORA)}-et-{tiret(ELIO)}",
        "podium-du-50-metres-nage-libre", "arrondir-les-temps-a-la-seconde", "aquarium-broc-et-bassine", f"addition-posee-{tiret(BR)}-plus-{tiret(BA)}",
        f"de-{tiret(V)}-a-{P}-il-manque-{tiret(M3)}", f"aquarium-{tiret(RE)}-litres-{tiret(EV)}-evapores", "carte-exercices-nombres-decimaux-cm1"]
ok([f_["nom"] for f_ in figs] == NOMS, f"noms des images (nombres dans les noms) : {[f_['nom'] for f_ in figs]}")

# ======================================================================= 4. Forme de la page
from PIL import Image  # noqa: E402

EXAMEN = "Synthèse"
ok(len(INFO["titreSeo"]) <= 65, f"titreSeo trop long ({len(INFO['titreSeo'])})")
ok(140 <= len(INFO["description"]) <= 160, f"description : {len(INFO['description'])} caractères")
ok(all(re.search(r"\b3 exercices\b", INFO[c_]) for c_ in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
ok(INFO["section"] == "cm1" and INFO["niveaux"] == ["Primaire"] and INFO["ordre"] == 2, "classe, niveau et ordre")
ok(INFO["chapitresLies"] == ["cm1/fractions-decimales-et-ecriture-a-virgule", "cm1/comparer-encadrer-et-arrondir-les-decimaux", "cm1/calculer-avec-les-decimaux"],
   "chapitres remplacés (redirection des anciennes pages)")
ok(len(re.findall(r"^## Exercice \d+ :", CORPS, re.M)) == 3, "3 exercices (consigne CM1)")
niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", CORPS, re.M)
ok([k for k, _ in niveaux] == list("123"), "tableau des exercices")
for k, niv in niveaux:
    ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} ·", CORPS, re.M) is not None, f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
titres = re.findall(r"^\| \d \| ([^|]+) \| [^|]+ \|$", CORPS, re.M)
ok([x.strip() for x in titres] == TITRES, "titres du tableau = titres des exercices")
ok([niv.strip() for _, niv in niveaux].count(EXAMEN) == 1 and niveaux[-1][1].strip() == EXAMEN, f"le dernier exercice, et lui seul, est « {EXAMEN} »")
ok("brevet" not in TEXTE.lower(), "« brevet » interdit avant la 3e")
appels = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", CORPS)]
ok(appels == list(range(1, len(figs))), f"appels d'images {appels} pour {len(figs)} figures")
ok(figs[-1].get("carte") and figs[-1]["nom"] == INFO["vignette"] and figs[-1]["alt"].startswith("Aperçu : "), "la carte doit être la dernière figure")
ok(N_ == [f_["nom"] for f_ in figs], "ordre des figures : formulaire.md ≠ figures.py")
DOSSIER_IMG = ICI / "figures" / "images"
for f_ in figs:
    png = DOSSIER_IMG / (f_["nom"] + ".png")
    ok(png.exists(), f"image manquante : {png.name}")
    if png.exists():
        with Image.open(png) as im:
            ok(im.width <= 900, f"{png.name} : {im.width} px de large")
pngs = {q.stem for q in DOSSIER_IMG.glob("*.png")}
ok(pngs == {f_["nom"] for f_ in figs}, f"images en trop : {pngs - {f_['nom'] for f_ in figs}}")
exos = re.split(r"^## Exercice (\d+) :", CORPS, flags=re.M)
for i in range(1, len(exos), 2):
    k, txt = exos[i], exos[i + 1]
    en, co_ = txt.split("[CORRECTION]")
    ok("[IMAGE_" in en, f"Ex{k} : il faut un schéma dans l’énoncé")
    posees = len(re.findall(r"^\d+\. ", en, re.M))
    corrigees = len(re.findall(r"^#### Question ", co_, re.M))
    ok(posees == corrigees == 3, f"Ex{k} : {posees} questions posées, {corrigees} corrigées")
    for qq in re.split(r"^#### ", co_.split("[FIN_CORRECTION]")[0], flags=re.M)[1:]:
        for boite in ("::: methode", "::: etape", "::: resultat", "::: attention Erreur fréquente", "[IMAGE_"):
            ok(boite in qq, f"Ex{k} « {qq.splitlines()[0]} » : il manque {boite}")
        ok(qq.count("::: etape") == 2, f"Ex{k} « {qq.splitlines()[0]} » : deux étapes")
        attention = qq.split("::: attention Erreur fréquente", 1)[-1]
        ok(re.search(r"\$[^$]*\d[^$]*(?:=|<|>)[^$]*\$", attention) is not None, f"Ex{k} « {qq.splitlines()[0]} » : l’erreur fréquente sans calcul")
        for cite in re.findall(r"« ([^»]*)»", attention):
            ok(not re.search(r"\$[^$]*(=|<|>)[^$]*\$", cite), f"Ex{k} : relation fausse citée entre guillemets « {cite} »")
QTITRES = [f"Question 1 : Le nombre de {list(J)[0]}", f"Question 2 : Le nombre de {list(J)[1]}", f"Question 3 : Les échanges de {list(J)[2]}",
           "Question 1 : Nora ou Elio", "Question 2 : Le podium", "Question 3 : Encadrer et arrondir",
           "Question 1 : L’eau versée", "Question 2 : Ce qui manque", "Question 3 : L’eau évaporée"]
ok(re.findall(r"^#### (.+)$", CORPS, re.M) == QTITRES, f"titres des questions : {re.findall(r'^#### (.+)$', CORPS, re.M)}")
ok(CORPS.count("[ABONNEMENT]") == 1 and CORPS.count("[OUTIL]") == 0 and "outil" not in INFO, "marqueurs : abonnement, pas d’outil")
ok(CORPS.index("## Exercice 2") < CORPS.index("[ABONNEMENT]") < CORPS.index("## Exercice 3"), "abonnement après l’exercice 2")
for chemin in INFO["liees"]:
    fichier = FRONT / "contenu" / chemin / "formulaire.md"
    ok(fichier.exists(), f"page liée introuvable : {chemin}")
    if fichier.exists():
        autre_txt = fichier.read_text(encoding="utf-8")
        retour = json.loads(autre_txt.split("---")[1])
        ok("exercices-corriges/nombres-decimaux-cm1" in retour.get("liees", []), f"lien retour absent : {chemin}")
        ok("/ressources-gratuites/exercices-corriges/nombres-decimaux-cm1/" in autre_txt, f"lien retour sans lien dans le texte : {chemin}")
    ok(f"/ressources-gratuites/{chemin}/" in CORPS, f"page liée sans lien dans le texte : {chemin}")
for lien in re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", CORPS):
    ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
    ok((FRONT / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
sans_code = re.sub(r"`[^`]*`", "", re.sub(r"\$[^$]+\$", "", CORPS))
ok("'" not in sans_code and "'" not in json.dumps(INFO, ensure_ascii=False), "apostrophes typographiques")
ok("sweelco" not in TEXTE.lower(), "nom interdit")
ok(not re.search(r"\b(\d+) (?:chapitres|exercices corrigés en ligne)", TEXTE), "aucun chiffre du site écrit en dur")
for fichier in (SOURCE, ICI / "figures" / "figures.py", ICI / "verifier.py"):
    octets = fichier.read_bytes()
    ok(not any(c_ in octets for c_ in (b"\t", b"\x0c", b"\x08", b"\x07", b"\x0b", b"\r")), f"{fichier.name} : caractère de contrôle ou fin de ligne CRLF")
formules = re.findall(r"\$([^$]+)\$", CORPS)
ok(len(formules) > 150, f"formules lues : {len(formules)}")
for f_ in formules:
    ok(not re.search(r"(?<![\\A-Za-z])(imes|frac|dfrac|neq|times|div|text|qquad)\b", f_), f"commande LaTeX sans antislash : {f_[:40]}")
    ok(f_.count("{") == f_.count("}") and f_.count("(") == f_.count(")"), f"accolades ou parenthèses déséquilibrées : {f_[:40]}")
    ok(not re.search(r"\d,\d", f_), f"virgule décimale sans accolades : {f_[:40]}")
    ok(MOINS not in f_, f"signe − Unicode dans une formule : {f_[:40]}")
    ok("\\frac{" not in f_, f"\\frac au lieu de \\dfrac : {f_[:40]}")
    for a_, b_ in re.findall(r"\\dfrac\{(\d+)\}\{(\d+)\}", f_):
        ok(b_ in ("10", "100"), f"fraction qui n’est pas décimale : {f_[:40]}")
ok(not re.search(r"^#{2,4} [^\n]*\$", CORPS, re.M), "pas de formule dans un titre")
ok(not re.findall(r"\$[A-Za-z]\$", CORPS), "pas de lettre seule dans les formules")
# programme de CM1 : décimaux jusqu’aux centièmes
TOUT = CORPS + " ".join(f_["alt"] for f_ in figs) + " ".join(r_ for _, r_ in INFO["faq"]) + " ".join(t_ for n_ in N_ for t_ in textes(fig[n_]))
trop = re.findall(r"\d(?:\{,\}|,)(\d{3,})", TOUT)
ok(not trop, f"décimaux plus fins que le centième (hors programme de CM1) : {trop}")
ok(len(re.findall(r"\d\{,\}\d", CORPS)) >= 80, "nombres à virgule lus dans la page")

# FAQ : exemples justes, et absents des exercices
faq = " ".join(r_ for _, r_ in INFO["faq"])
ok(len(INFO["faq"]) == 6 and "$" not in faq and "\\" not in faq, "FAQ : 6 questions, sans LaTeX")
relations_texte(faq, "FAQ", "FAQ")
ok(texte_stats["FAQ"] >= 10, f"calculs de la FAQ lus : {texte_stats}")
REP = [r_ for _, r_ in INFO["faq"]]
GABARITS = [
    r"Le dénominateur donne le rang du dernier chiffre : 10 pour les dixièmes, 100 pour les centièmes\. Ainsi (\d+)/100 = (\d+),(\d+) et (\d+)/100 = (\d+),(\d+)\.",
    r"On compare d’abord les parties entières, puis les dixièmes, puis les centièmes : (\d+),(\d+) > (\d+),(\d+), car les parties entières sont égales et (\d) > (\d)\.",
    r"Un zéro ajouté à droite de la partie décimale ne change pas le nombre : (?P<e>\d+),(?P<d>\d) = (?P=e),(?P=d)0, car (?P=d) dixièmes, ce sont (?P=d)0 centièmes\.",
    r"On regarde le chiffre des dixièmes : (\d+),(\d) s’arrondit à (\d+), car \2 < 5, et (\d+),(\d) s’arrondit à (\d+), car \5 > 5\.",
    r"On aligne les virgules, puis on additionne les centièmes, les dixièmes et les unités, avec les retenues : (\d+),(\d+) \+ (\d+),(\d+) = (\d+),(\d+)\.",
    r"On regarde sa partie entière : (?P<e>\d+),(?P<d>\d+) a pour partie entière (?P=e), donc (?P=e) < (?P=e),(?P=d) < (\d+)\.",
]
# exemples choisis (absents des chapitres de CM1 et des pages liées) : un changement de nombre est une erreur
EXEMPLES_FAQ = [["58", "0", "58", "243", "2", "43"], ["7", "4", "7", "29", "4", "2"], ["8", "3"], ["15", "3", "15", "15", "8", "16"], ["9", "2", "1", "47", "10", "67"],
                ["9", "45", "10"]]
luf = [re.fullmatch(g_, r_) for g_, r_ in zip(GABARITS, REP)]
for k_, m_ in enumerate(luf):
    ok(m_ is not None, f"FAQ : réponse {k_ + 1} hors gabarit (nombre ou texte changé) : {REP[k_][:90]}…")
    ok(m_ is not None and list(m_.groups()) == EXEMPLES_FAQ[k_], f"FAQ : exemples de la réponse {k_ + 1} changés")
if all(luf):
    a_, e1, d1, b_, e2, d2 = luf[0].groups()
    ok(F(int(a_), 100) == lu(e1, d1) and F(int(b_), 100) == lu(e2, d2) and len(d1) == len(d2) == 2, "FAQ 1 : fractions décimales en centièmes")
    e1, d1, e2, d2, c1, c2 = luf[1].groups()
    ok(e1 == e2 and c1 == d1[0] and c2 == d2[0] and c1 != c2, "FAQ 2 : mêmes parties entières, les dixièmes décident")
    e1, d1, a1, e2, d2, a2 = luf[3].groups()
    ok(arrondi(lu(e1, d1)) == int(a1) and arrondi(lu(e2, d2)) == int(a2) and int(d2) != 5, "FAQ 4 : arrondis")
    ok(int(luf[5].group(3)) == int(luf[5].group("e")) + 1, "FAQ 6 : entier suivant")
    for e_, d_ in re.findall(r"(\d+),(\d+)", faq):
        ok(not re.search(rf"(?<![\d,.}}]){e_}\{{,\}}{d_}(?!\d)", CORPS), f"exemple de la FAQ repris dans la page : {e_},{d_}")
    for a_ in re.findall(r"(\d+)/100", faq):
        ok(fr(a_, 100) not in CORPS, f"exemple de la FAQ repris dans la page : {a_}/100")


# contextes et exemples : pas déjà dans les pages liées, ni dans les chapitres de CM1 de la plateforme
def present(propre, texte):
    if isinstance(propre, F):
        e_, d_ = dec(propre).split(",")
        return re.search(rf"(?<![\d,.}}]){e_}(?:,|\{{,\}}|\.){d_}(?!\d)", texte) is not None
    return re.search(rf"\b{re.escape(propre)}(?:s|x)?\b", texte, re.I) is not None


CHANTIER = FRONT / "cours" / "format_v1" / "chantier" / "cm1"
autres = [(chemin, (FRONT / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8")) for chemin in INFO["liees"]]
for dossier in ("319_fractions-decimales-et-ecriture-a-virgule", "320_comparer-encadrer-et-arrondir-les-decimaux", "321_calculer-avec-les-decimaux", "323_masses-et-contenances"):
    fichiers = sorted((CHANTIER / dossier).glob("*.txt"))
    ok(len(fichiers) >= 3, f"chapitre de la plateforme introuvable : {dossier}")
    for p_ in fichiers:
        autres.append((f"chapitre CM1 {dossier}/{p_.name}", p_.read_text(encoding="utf-8")))
PROPRES = ["banquier", "jeton", "Romy", "Sacha", "Nora", "Elio", "Timéo", "nage libre", "aquarium", "broc", "bassine",
           VR, VM, NORA, ELIO, v0, TPS["Timéo"], BR, V, M3, RE, EV, W1, W2, W3, RE + W3, V + W2, F(NR, 10), lu("36", "19")]
PROPRES += [lu(e_, d_) for e_, d_ in re.findall(r"(\d+),(\d+)", faq)]
for chemin, autre in autres:
    for propre in PROPRES:
        ok(not present(propre, autre), f"contexte ou exemple déjà présent dans {chemin} : {propre if isinstance(propre, str) else dec(propre)}")

# phrases sans calcul propre, mais dont les nombres viennent du cours
for phrase, quoi in (
        (r"Dans $36{,}19$, le chiffre $1$ est celui des dixièmes et le chiffre $9$ celui des centièmes : $36{,}19 = 36 + \dfrac{1}{10} + \dfrac{9}{100}$.", "rappel : rangs"),
        (r"$\dfrac{1}{10} = 0{,}1$ et $\dfrac{1}{100} = 0{,}01$ : $10$ centièmes font $1$ dixième, et $10$ dixièmes font $1$ unité.", "rappel : échanges"),
        (r"Un zéro ajouté à droite de la partie décimale ne change pas le nombre : $36{,}1 = 36{,}10$.", "rappel : zéro final")):
    ecrit(phrase, quoi)
non_couvertes = []
for m_ in re.finditer(r"\$[^$\n]+\$", CORPS):
    if re.search(r"\d", m_.group(0)) and not any(a_ <= m_.start() and m_.end() <= b_ for a_, b_ in COUVERT):
        non_couvertes.append(CORPS[max(0, m_.start() - 40):m_.end() + 10].replace("\n", " ⏎ "))
ok(not non_couvertes, f"{len(non_couvertes)} formule(s) chiffrée(s) contrôlée(s) par aucune phrase : " + " | ".join(non_couvertes[:12]))

print(f"{controles} contrôles ({stats['egalites']} égalités, {stats['comparaisons']} comparaisons, dont {fig_rel} relations dans les schémas ; "
      f"{sum(texte_stats.values())} calculs en texte), {len(erreurs)} erreur(s)")
for e_ in erreurs[:40]:
    print("  ✗", e_)
sys.exit(1 if erreurs else 0)
