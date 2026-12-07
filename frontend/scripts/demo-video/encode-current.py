"""Monte et encode le film de démonstration en formats lus par tous les navigateurs.

Usage : python scripts/demo-video/encode-current.py desktop|mobile

Lit scripts/demo-video/.work/current-<mode>/timing.json (écrit par record-current.mjs) :
coupe le préchargement, applique les coupes du montage (fondu de 0,5 s), puis finit
par un fondu vers la première image pour que la boucle soit invisible.
Écrit public/video/optitab-demo-plateforme-<ordinateur|telephone>.mp4, .webm et -poster.jpg.
"""
import json
import os
import subprocess
import sys
from pathlib import Path

import imageio_ffmpeg

mode = sys.argv[1] if len(sys.argv) > 1 else ''
if mode not in ('desktop', 'mobile'):
    raise SystemExit('Mode attendu : desktop ou mobile')
name = {'desktop': 'ordinateur', 'mobile': 'telephone'}[mode]
with open(f'scripts/demo-video/.work/current-{mode}/timing.json', encoding='utf8') as f:
    timing = json.load(f)
source = timing['source']
# L'enregistrement du navigateur débute un peu après son lancement : 0,4 s de marge
# avant la première image utile.
debut = max(0.0, timing['start'] - 0.4)
fin = timing['start'] + timing['duration']
FONDU = 0.5

# Morceaux gardés : [debut, coupe1.debut], [coupe1.fin, coupe2.debut]… [dernière fin, fin]
morceaux = []
curseur = debut
for c in timing.get('coupes') or []:
    if c.get('debut') and c.get('fin') and c['fin'] > c['debut'] > curseur:
        morceaux.append((curseur, c['debut'] + FONDU))
        curseur = c['fin']
morceaux.append((curseur, fin))

target = Path('public/video')
target.mkdir(parents=True, exist_ok=True)
stem = target / f'optitab-demo-plateforme-{name}'
ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
poster = str(stem) + '-poster.jpg'


def run(args):
    subprocess.run([ffmpeg, '-hide_banner', '-loglevel', 'error', '-y', *args], check=True)


# Affiche : la première image du film (tableau de bord)
run(['-ss', f'{debut + 0.45:.3f}', '-i', source, '-frames:v', '1', '-q:v', '3', poster])

graphe = []
for i, (a, b) in enumerate(morceaux):
    graphe.append(f'[0:v]trim=start={a:.3f}:end={b:.3f},setpts=PTS-STARTPTS,fps=25,settb=1/25,format=yuv420p[m{i}]')
courant, longueur = 'm0', morceaux[0][1] - morceaux[0][0]
for i in range(1, len(morceaux)):
    sortie = f'x{i}'
    graphe.append(f'[{courant}][m{i}]xfade=transition=fade:duration={FONDU}:offset={longueur - FONDU:.3f}[{sortie}]')
    longueur += (morceaux[i][1] - morceaux[i][0]) - FONDU
    courant = sortie
# Retour en fondu vers la première image : la boucle repart sans saut
graphe.append('[1:v]setpts=PTS-STARTPTS,fps=25,settb=1/25,format=yuv420p[p]')
graphe.append(f'[{courant}][p]xfade=transition=fade:duration=0.6:offset={max(0, longueur - 0.6):.3f}[v]')
entrees = ['-i', source, '-loop', '1', '-framerate', '25', '-t', '1', '-i', poster]
commun = entrees + ['-filter_complex', ';'.join(graphe), '-map', '[v]', '-an', '-pix_fmt', 'yuv420p']
run(commun + ['-c:v', 'libx264', '-preset', 'slow', '-crf', '23', '-movflags', '+faststart', str(stem) + '.mp4'])
run(commun + ['-c:v', 'libvpx-vp9', '-b:v', '0', '-crf', '35', '-deadline', 'good', '-cpu-used', '2', '-row-mt', '1', str(stem) + '.webm'])
print(f'Montage : {len(morceaux)} morceau(x), {longueur:.1f} s', flush=True)
for suffix in ('-poster.jpg', '.mp4', '.webm'):
    p = Path(str(stem) + suffix)
    print(p, round(os.path.getsize(p) / 1024), 'Ko', flush=True)
