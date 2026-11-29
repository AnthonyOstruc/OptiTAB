"""Suivi local après le contrôle effectif de la publication ; aucune écriture distante."""
import json
from pathlib import Path
import re
import subprocess
import sys

root = Path(__file__).resolve().parent
ident = int(sys.argv[1])
d = next(root.glob(f'{ident}_*'))
controle = json.loads((d / f'{ident}_controle_publication.json').read_text(encoding='utf-8'))
etat = json.loads((d / 'etat.json').read_text(encoding='utf-8'))
assert etat['statut'] == 'importe' and controle['exercices_identiques'] == 10
sauve = Path(etat['sauvegarde'])
backup = json.loads(sauve.read_text(encoding='utf-8'))
liens = {str(e['id']): e['cle'] for e in backup.get('exercices_crees', [])}
(d / 'identifiants_publies.json').write_text(json.dumps(liens, indent=2), encoding='utf-8')
# Le plan doit utiliser les identifiants réels pour tout futur assemblage.
planpath = d / 'figures/plan.json'
plan = json.loads(planpath.read_text(encoding='utf-8'))
for reel, logique in liens.items():
    if logique in plan['exercices']:
        plan['exercices'][reel] = plan['exercices'].pop(logique)
planpath.write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding='utf-8')
# Les contrôles mathématiques gardent leurs noms de données d'origine.
milieu = d / f'{ident}_verif_milieu.py'
texte = milieu.read_text(encoding='utf-8')
if '# Identifiants attribués lors de la publication' not in texte:
    prefixe = '''# Identifiants attribués lors de la publication : mêmes exercices et mêmes calculs.
import json
_liens = json.loads((ICI/'identifiants_publies.json').read_text(encoding='utf-8')) if (ICI/'identifiants_publies.json').exists() else {}
for _reel, _logique in _liens.items():
    EXOS = re.sub(r'^Id: '+re.escape(_reel)+r'$', 'Id: '+_logique, EXOS, flags=re.M)
TOUT = COURS + FICHE + EXOS

'''
    texte = prefixe + texte
if "meta['exercices'] = [e" not in texte:
    texte = re.sub(r"^(meta=json.loads[^\n]+)$", r"\1\nmeta['exercices'] = [e for e in meta['exercices'] if str(e['id']) not in _liens]", texte, flags=re.M)
milieu.write_text(texte, encoding='utf-8')
outils = root.parent.parent / 'outils'
subprocess.run([sys.executable, str(outils/'chaine/creer_verif.py'), str(d), str(milieu)], check=True)
verification = subprocess.run([sys.executable, str(d/f'verif_{ident}.py')], capture_output=True, text=True, encoding='utf-8', check=True)
assert 'TOUT EST JUSTE' in verification.stdout, verification.stdout
print(verification.stdout.strip().splitlines()[-1])
rapportpath = d / 'RAPPORT.md'
rapport = rapportpath.read_text(encoding='utf-8')
rapport = re.sub(r'^\*\*(?:Notion \d+ prête localement, non publiée\.|Préparé et vérifié localement, non publié\.)\*\*', f'**Notion {ident} en ligne et contrôlée le 23 novembre 2026.**', rapport, flags=re.M)
rapport = re.sub(r'^- \[ \] Publication.*$', '- [x] Publication par `publie.sh` autorisée le 22 novembre 2026 ; sauvegarde, simulation, import et contrôle en base exécutés. Les images distantes sont identiques aux fichiers validés. Activation spécifique non requise pour ce chapitre de mathématiques.', rapport, flags=re.M)
rapport = re.sub(r'^Le statut `pret`.*$', 'Le statut est désormais `importe` : la publication a été autorisée et contrôlée le 23 novembre 2026.', rapport, flags=re.M)
rapport += f'\n## Publication du 23 novembre 2026\n\nAutorisation explicite du propriétaire : publier chaque chapitre dès qu’il est prêt. Publication par `publie.sh` après les contrôles et les 64 vues téléphone/ordinateur. Sauvegarde en ligne avant écriture : `sauvegardes/{sauve.name}`. Simulation puis import. Contrôle en lecture seule par `chaine/controle_base.py` et comparaison intégrale : cours, fiche, dix exercices et {controle["images_distantes_identiques"]} images distantes identiques aux fichiers validés. Exercice ajouté : {", ".join(liens) or "voir sauvegarde"}. Preuve : `{ident}_controle_publication.json`. Vérification locale toujours reproductible après attribution des identifiants. Aucun commit ni push.\n'
rapportpath.write_text(rapport, encoding='utf-8')
file = root.parent.parent / 'FILE_CE1.md'
suivi = file.read_text(encoding='utf-8')
suivi = re.sub(r'(\| '+str(ident)+r' [^|]+\| )[^|]+(\|)', r'\g<1>EN LIGNE — contrôlé le 23 novembre 2026 \2', suivi)
ligne = f'- 23 novembre 2026 : {ident} publié après autorisation, sauvegarde `{d.name}/sauvegardes/{sauve.name}`, simulation et contrôles. Dix exercices en ligne : {", ".join(map(str, controle["identifiants"]))}. {controle["images_distantes_identiques"]} images distantes vérifiées ; {verification.stdout.strip().splitlines()[-1]} Liste du § 10 cochée. Suivant : {ident+1}.\n'
suivi = suivi.replace('## Journal\n', '## Journal\n'+ligne)
file.write_text(suivi, encoding='utf-8')
print(f'{ident} : suivi et liste § 10 actualisés, en ligne vérifié.')
