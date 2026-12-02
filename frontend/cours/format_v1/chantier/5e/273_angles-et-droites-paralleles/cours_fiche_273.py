# -*- coding: utf-8 -*-
# 01/12 : le cours et la fiche du 273 gardent leurs propriétés et leurs calculs (verif_273_origine recalcule les
# égalités en degrés) ; des passages écrits sont remplacés par des figures (types d'angles, complément / supplément,
# rédaction, contre-exemple) et les exemples sont resserrés. Repart de la sauvegarde : relançable.
# Ensuite : finir_textes.py puis transition.py images <dossier>.
from pathlib import Path

ICI = Path(__file__).resolve().parent
SAUVE = ICI / "sauvegardes" / "avant_transition_20261130"
NB = chr(160)

COURS = [
    ("::: objectifs\n- Mesurer et construire un angle avec le rapporteur.\n"
     "- Reconnaître des angles adjacents, complémentaires, supplémentaires et opposés par le sommet.\n"
     "- Reconnaître des angles alternes-internes et des angles correspondants.\n"
     "- Utiliser des angles pour calculer une mesure, ou pour démontrer que deux droites sont parallèles (ou qu'elles ne le sont pas).\n"
     "- Rédiger une justification courte : « On sait que… Or… Donc… ».\n:::\n",
     "::: objectifs\n- Mesurer un angle ; reconnaître des angles adjacents, complémentaires, supplémentaires, opposés par le sommet.\n"
     "- Reconnaître des angles alternes-internes et correspondants ; démontrer un parallélisme en rédigeant.\n:::\n"),
    ("| Angle | Mesure |\n|---|---|\n| aigu | entre $0^\\circ$ et $90^\\circ$ |\n| droit | $90^\\circ$ |\n"
     "| obtus | entre $90^\\circ$ et $180^\\circ$ |\n| plat | $180^\\circ$ (ses côtés sont dans le prolongement l'un de l'autre) |\n",
     "[IMAGE:cours_types]\n"),
    ("Sur la figure, $[Ox)$ passe par le $0$ de la graduation **extérieure** : on lit sur cette graduation, entre $120$ et $140$, "
     "au grand trait du milieu ($130$) moins deux petits traits. Donc $\\widehat{xOy} = 128^\\circ$. L'angle est obtus : la mesure "
     "est cohérente. La graduation intérieure indique $52^\\circ$ à cet endroit : c'est le piège.",
     "$[Ox)$ passe par le $0$ de la graduation **extérieure** : on y lit $\\widehat{xOy} = 128^\\circ$, cohérent pour un angle "
     "obtus. La graduation intérieure indique $52^\\circ$ : c'est le piège."),
    ("Pour construire $\\widehat{xOy} = 40^\\circ$ :\n1. tracer la demi-droite $[Ox)$ ;\n"
     "2. placer le centre du rapporteur en $O$ et la ligne du zéro sur $[Ox)$ ;\n"
     "3. sur la graduation qui part de $0$ sur $[Ox)$, marquer un point au niveau de $40$ ;\n"
     "4. retirer le rapporteur et tracer la demi-droite $[Oy)$ qui passe par ce point.",
     "Pour $\\widehat{xOy} = 40^\\circ$ : tracer $[Ox)$, centre en $O$ et zéro sur $[Ox)$, marquer $40$ sur la graduation qui "
     "part de $0$, puis tracer $[Oy)$."),
    ("Sur la première figure, $\\widehat{AOB}$ et $\\widehat{BOC}$ sont adjacents : même sommet $O$, côté commun $[OB)$ (en gras), "
     "et ils sont de part et d'autre de $[OB)$. En revanche, $\\widehat{AOB}$ et $\\widehat{AOC}$ ne sont pas adjacents : l'angle "
     "$\\widehat{AOB}$ est une partie de l'angle $\\widehat{AOC}$, ils sont du même côté de $[OA)$.",
     "$\\widehat{AOB}$ et $\\widehat{BOC}$ sont adjacents (côté commun $[OB)$, de part et d'autre). $\\widehat{AOB}$ et "
     "$\\widehat{AOC}$ ne le sont pas : ils sont du même côté de $[OA)$."),
    ("- $28^\\circ + 152^\\circ = 180^\\circ$ : des angles de $28^\\circ$ et de $152^\\circ$ sont supplémentaires. Le **supplément** "
     "de $28^\\circ$ est $180^\\circ - 28^\\circ = 152^\\circ$.\n:::\n",
     "- $28^\\circ + 152^\\circ = 180^\\circ$ : des angles de $28^\\circ$ et de $152^\\circ$ sont supplémentaires. Le **supplément** "
     "de $28^\\circ$ est $180^\\circ - 28^\\circ = 152^\\circ$.\n:::\n\n[IMAGE:cours_compl_suppl]\n"),
    ("- Croire que deux angles complémentaires (ou supplémentaires) sont forcément adjacents : ces mots ne parlent que des "
     "**mesures**. Un angle de $30^\\circ$ et un angle de $60^\\circ$ dessinés à deux endroits différents sont complémentaires.",
     "- Croire que deux angles complémentaires sont forcément adjacents : ces mots ne parlent que des **mesures**."),
    ("Sur la figure, les points $A$, $O$, $B$ sont alignés : les angles adjacents $\\widehat{BOC}$ et $\\widehat{COA}$ forment "
     "l'angle plat $\\widehat{BOA}$, donc $\\widehat{BOC} = 180^\\circ - \\widehat{COA}$.\n\n"
     "Les points $C$, $O$, $D$ sont alignés : les angles adjacents $\\widehat{COA}$ et $\\widehat{AOD}$ forment l'angle plat "
     "$\\widehat{COD}$, donc $\\widehat{AOD} = 180^\\circ - \\widehat{COA}$.\n\n"
     "Les angles $\\widehat{BOC}$ et $\\widehat{AOD}$ sont égaux à la même différence : ils ont la même mesure.",
     "$A$, $O$, $B$ alignés : $\\widehat{BOC} = 180^\\circ - \\widehat{COA}$. $C$, $O$, $D$ alignés : "
     "$\\widehat{AOD} = 180^\\circ - \\widehat{COA}$. Même différence : même mesure."),
    ("Ces mots décrivent seulement la **position** des angles. Ils s'emploient même quand les droites $(d)$ et $(e)$ ne sont pas "
     "parallèles, comme sur la figure. Il y a deux paires d'angles alternes-internes et quatre paires d'angles correspondants.",
     "Ces mots décrivent seulement une **position**, même si $(d)$ et $(e)$ ne sont pas parallèles : deux paires "
     "d'alternes-internes, quatre paires de correspondants."),
    ("1. **On sait que** : écrire les données utiles (droites parallèles, mesures, position des angles).\n"
     "2. **Or** : citer la propriété utilisée, en entier.\n3. **Donc** : écrire la conclusion.\n:::\n",
     "**On sait que** (les données), **Or** (la propriété, citée en entier), **Donc** (la conclusion).\n:::\n\n"
     "[IMAGE:cours_redaction]\n"),
    ("Sur la figure des droites parallèles ci-dessus, $(d) \\parallel (e)$ et l'angle de sommet $A$ situé au-dessus de $(d)$ et à "
     "droite de $(s)$ mesure $50^\\circ$.\n"
     "- **On sait que** $(d) \\parallel (e)$ et que l'angle de sommet $B$ situé au-dessus de $(e)$ et à droite de $(s)$ est "
     "correspondant à cet angle.\n"
     "- **Or** si deux droites parallèles sont coupées par une sécante, alors deux angles correspondants ont la même mesure.\n"
     "- **Donc** cet angle de sommet $B$ mesure aussi $50^\\circ$.",
     "$(d) \\parallel (e)$ ; en $A$, au-dessus de $(d)$ et à droite de $(s)$ : $50^\\circ$.\n"
     "- **On sait que** $(d) \\parallel (e)$ et que l'angle à la même place en $B$ est correspondant.\n"
     "- **Or** deux parallèles coupées par une sécante forment des angles correspondants égaux.\n"
     "- **Donc** cet angle en $B$ mesure $50^\\circ$."),
    ("- **On sait que** ces deux angles alternes-internes ont la même mesure, $75^\\circ$.\n"
     "- **Or** si deux droites coupées par une sécante forment deux angles alternes-internes de même mesure, alors elles sont "
     "parallèles.\n- **Donc** $(u) \\parallel (v)$.",
     "- **On sait que** ces alternes-internes mesurent tous deux $75^\\circ$.\n"
     "- **Or** des alternes-internes de même mesure prouvent que les droites sont parallèles.\n- **Donc** $(u) \\parallel (v)$."),
    ("Deux angles correspondants mesurent $75^\\circ$ et $78^\\circ$. Si les droites étaient parallèles, ces angles correspondants "
     "auraient la même mesure. Or $75^\\circ \\neq 78^\\circ$. Donc les droites ne sont pas parallèles, même si elles semblent "
     "l'être sur le dessin.\n:::\n",
     "Deux correspondants mesurent $75^\\circ$ et $78^\\circ$. Si les droites étaient parallèles, ils seraient égaux. Or "
     "$75^\\circ \\neq 78^\\circ$. Donc les droites ne sont pas parallèles.\n:::\n\n[IMAGE:cours_pas_paralleles]\n"),
    ("1. tracer une droite passant par $M$ qui coupe $(d)$ en un point $A$ ;\n"
     "2. mesurer au rapporteur un angle de sommet $A$ (ici $60^\\circ$) ;\n"
     "3. construire en $M$ un angle de même mesure, **en position correspondante** ;\n"
     "4. son côté donne la droite $(e)$ cherchée : deux angles correspondants égaux, donc $(e) \\parallel (d)$.",
     "tracer une sécante par $M$ qui coupe $(d)$ en $A$, mesurer l'angle en $A$ (ici $60^\\circ$), puis le reproduire en $M$ "
     "**en position correspondante** : correspondants égaux, donc $(e) \\parallel (d)$."),
    ("- Utiliser l'égalité des angles alternes-internes ou correspondants alors que l'on ne sait pas que les droites sont parallèles.\n"
     "- Conclure que deux droites sont parallèles « parce que ça se voit » : un dessin ne prouve rien, il faut une égalité d'angles "
     "(ou une autre propriété).\n"
     "- Se tromper de sens : pour **calculer un angle**, on part des droites parallèles ; pour **démontrer un parallélisme**, on part "
     "de l'égalité de deux angles.\n"
     "- Croire que deux angles opposés par le sommet prouvent un parallélisme : ils sont égaux dans tous les cas, avec ou sans parallèles.",
     "- Écrire des alternes-internes égaux sans savoir que les droites sont parallèles.\n"
     "- Conclure au parallélisme « parce que ça se voit ».\n"
     "- Se tromper de sens : on **calcule un angle** à partir des parallèles ; on **démontre un parallélisme** à partir d'angles égaux.\n"
     "- Utiliser des angles opposés par le sommet pour un parallélisme : ils sont toujours égaux."),
]
FICHE = [
    ("::: objectifs\nRetenir l'essentiel : rapporteur, vocabulaire des angles, angles alternes-internes et correspondants, "
     "parallélisme et rédaction.\n:::\n\n", ""),
    ("- Deux angles adjacents qui forment un angle plat sont supplémentaires.\n",
     "- Deux angles adjacents qui forment un angle plat sont supplémentaires.\n\n[IMAGE:cours_compl_suppl]\n"),
]
for nom, reps in (("cours_268.txt", COURS), ("fiche_188.txt", FICHE)):
    brut = (SAUVE / nom).read_bytes().decode("utf-8")
    crlf = "\r\n" in brut
    t = brut.replace("\r\n", "\n")
    for a, n in reps:
        tn = t.replace(NB, " ")
        assert tn.count(a) == 1, (nom, a[:60])
        k = tn.index(a)
        t = t[:k] + n + t[k + len(a):]
    (ICI / nom).write_bytes((t.replace("\n", "\r\n") if crlf else t).encode("utf-8"))
    print(nom, len(t))
