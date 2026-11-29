import json
import pathlib

ICI = pathlib.Path(__file__).resolve().parent.parent
FV1 = ICI.parent.parent.parent
M = pathlib.Path(r"C:/Users/SWEELCO-AT/.claude/projects/c--Users-SWEELCO-AT-Desktop-SWINDER-OptiTABV2/memory")

p = ICI / "figures" / "plan.json"
d = json.loads(p.read_text(encoding="utf-8"))
if any(k.startswith("nouveau-") for k in d["exercices"]):
    d["exercices"] = {str(6612 + int(k.split("-")[1])): v for k, v in d["exercices"].items()}
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")

(ICI / "RAPPORT.md").write_text("""# 515 — Signaux et capteurs (Seconde, physique-chimie)

Notion 515, cours 517, fiche 455, contexte 57, thème 142 « Ondes et signaux ». Créée INACTIVE le 23/11 (creer_pc_seconde.py 17,
simulation puis application), exportée. GO PERMANENT du propriétaire : « fais chapitre par chapitre sans attendre mon go, même règle ».

Programme (Seconde 2019) : loi des nœuds, loi des mailles (au plus deux mailles) ; mesure d’une tension et d’une intensité ;
caractéristique d’un dipôle, point de fonctionnement, modélisation U = f(I) ; loi d’Ohm ; capacité numérique (nuage de points et
modèle en Python) ; capteurs de la vie quotidienne, capteur résistif, courbe d’étalonnage ; microcontrôleur et capteur.
Hors programme : générateur réel U = E − rI (Première : la pile est donnée par sa courbe seulement), association de résistances
(l’ex. 11 Q5 passe par les lois des mailles et d’Ohm), diviseur de tension.

## État d’avancement
- [x] notion créée en base, dossier exporté, etat.json en_cours
- [x] figures/figures.py (48 schémas) ; [x] compilation ; [x] relecture à l’œil (2 passes)
- [x] cours_517.txt (14 338 car.) ; [x] fiche_455.txt
- [x] exercices : brouillon/e515a (1–4), e515b (5–8), e515c (9–12) → exercices.txt
- [x] figures/plan.json + alt
- [x] brouillon/v515_milieu.py → verif_515.py : TOUT EST JUSTE (1 251 contrôles)
- [x] pédagogie ; questions_sans_schema ; MathJax ; assembler
- [x] publie.sh ; controle_base (COURS=517) ; activer_pc.py 515 --appliquer
- [x] FILE_PC_SECONDE.md, mémoire, message au propriétaire (tableau)

## Bilan (23/11 15 h 12)
En ligne et actif. 12 exos 6613–6624 (plan.json converti en Id). 48 schémas (6 cours, 13 énoncés, 29 corrigés). Symboles
normalisés ; ampèremètre en série, voltmètre en dérivation ; courant sortant par la borne + ; flèches de tension en convention
récepteur (opposées au courant) et générateur (même sens) : la vérif contrôle ces sens dans le TikZ. Courbes calculées : lampes
U = aI + bI³, piles données par leur droite, CTN R25·exp(B(1/T − 1/298,15)), photorésistance R10·(E/10)^(−0,7).
Relecture : étiquettes déplacées (valeur de R contre le voltmètre, « lampe retirée » contre R2, I et I1 collés, titre des chaînes
recouvert) ; sens de parcours des mailles déplacé hors des étiquettes ; schémas ajoutés pour ex. 7 Q1 et ex. 9 Q2.
verif_515 : 1 251 contrôles ; cours 14 338 car. ; corrigé moyen 3 224 car. ; MathJax 818 formules, 0 erreur ; controle_base : 12 OK,
6 images au cours.
""", encoding="utf-8")

f = FV1 / "FILE_PC_SECONDE.md"
s = f.read_text(encoding="utf-8")
a = "| 17 | Signaux et capteurs | — | à créer |"
assert s.count(a) == 1
s = s.replace(a, "| 17 | Signaux et capteurs | 515 (cours 517, fiche 455) | EN LIGNE et ACTIF (23/11 15 h 12) |")
s = s.rstrip("\n") + ("\n- 2026-11-23 15 h 12 : 515 « Signaux et capteurs » ÉCRIT DE ZÉRO et ACTIVÉ (cours 517 : 14,3 k, 6 figures : circuit de "
                      "mesure, circuit à deux mailles, loi d’Ohm, point de fonctionnement, étalonnage d’une CTN, chaîne de mesure ; fiche 455 ; "
                      "12 exos 6613–6624, 48 schémas dont 29 dans les corrigés ; verif_515 : 1 251 contrôles dont les sens du courant et des "
                      "flèches de tension ; MathJax 818 formules, 0 erreur). PHYSIQUE-CHIMIE DE SECONDE TERMINÉE : 17/17 chapitres en ligne et actifs.\n")
f.write_text(s, encoding="utf-8")

m = M / "site-pc-seconde.md"
s = m.read_text(encoding="utf-8")
a = "chapitres 1 à 16 (499 → 514) écrits, publiés et activés ; GO PERMANENT : enchaîner 17 (dernier)"
assert s.count(a) == 1
s = s.replace(a, "TERMINÉE le 23/11 15 h 12 : 17/17 chapitres (499 → 515) écrits, publiés et activés")
lignes = s.split("\n")
i = max(k for k, l in enumerate(lignes) if l.startswith("- 514 "))
lignes.insert(i + 1, "- 515 « Signaux et capteurs » (cours 517, fiche 455, exos 6613–6624, 1 251 contrôles) : publié et ACTIVÉ 23/11 15 h 12. "
                     "Circuits : helpers dip() (dipôle tourné le long d’un fil), I_fl(), U_fl(), noeud() ; convention récepteur/générateur "
                     "contrôlée dans la vérif par les coordonnées des flèches. Pièges : heredoc bash qui divise les antislashs (passer par Edit) ; "
                     "variable r dans la vérif = masque la fonction r() de verif_tete ; boîtes de chaîne placées avec « below=… of » sinon "
                     "le titre est recouvert ; étiquette d’un dipôle à gauche quand le voltmètre est à droite.")
m.write_text("\n".join(lignes), encoding="utf-8")

idx = M / "MEMORY.md"
t = idx.read_text(encoding="utf-8")
a = "ctx 57 ACTIF ; 499 → 514 en ligne et actifs (514 « Lentilles minces et vision », exos 6601–6612, 23/11 14 h 41 ; 508 repris à 11 h 17)"
assert t.count(a) == 1
t = t.replace(a, "ctx 57 ACTIF ; TERMINÉE 17/17 (499 → 515) le 23/11 15 h 12 (515 « Signaux et capteurs », exos 6613–6624 ; 508 repris à 11 h 17)")
idx.write_text(t, encoding="utf-8")
print("ok")
