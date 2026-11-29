"""Encode les captures locales en formats compatibles navigateur.

Usage : python scripts/demo-video/encode-current.py desktop|mobile
"""
import os
import json
import subprocess
import sys
from pathlib import Path

import imageio_ffmpeg

mode = sys.argv[1]
if mode not in ('desktop', 'mobile'):
    raise SystemExit('Mode attendu : desktop ou mobile')
name = {'desktop': 'ordinateur', 'mobile': 'telephone'}[mode]
with open(f'scripts/demo-video/.work/current-{mode}/timing.json', encoding='utf8') as f:
    timing = json.load(f)
source = timing['source']
# L'enregistrement du navigateur débute légèrement après son lancement :
# conserver une seconde en plus évite de couper le titre au démarrage.
start = max(0, timing['start'] - 1.2)
duration = timing['duration'] + (timing['start'] - start)
target = Path('public/video')
target.mkdir(parents=True, exist_ok=True)
stem = target / f'optitab-demo-maths-physique-{name}'
ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
poster = str(stem) + '-poster.jpg'
def run(args):
    subprocess.run([ffmpeg, '-hide_banner', '-loglevel', 'error', '-y', *args], check=True)

# Coupe le préchargement, puis revient à la première image pour boucler en douceur.
run(['-ss', str(start), '-i', source, '-frames:v', '1', '-q:v', '3', poster])
args = ['-ss', str(start), '-t', str(duration), '-i', source, '-loop', '1', '-framerate', '25', '-t', '1', '-i', poster]
offset = max(0, duration - .6)
graph = f'[0:v]setpts=PTS-STARTPTS,fps=25,settb=1/25,format=yuv420p[a];[1:v]setpts=PTS-STARTPTS,fps=25,settb=1/25,format=yuv420p[b];[a][b]xfade=transition=fade:duration=0.6:offset={offset:.3f}[v]'
common = args + ['-filter_complex', graph, '-map', '[v]', '-an', '-pix_fmt', 'yuv420p']
run(common + ['-c:v', 'libx264', '-preset', 'medium', '-crf', '23', '-movflags', '+faststart', str(stem) + '.mp4'])
run(common + ['-c:v', 'libvpx-vp9', '-b:v', '0', '-crf', '35', '-deadline', 'good', '-cpu-used', '4', '-row-mt', '1', str(stem) + '.webm'])
for suffix in ('-poster.jpg', '.mp4', '.webm'):
    p = Path(str(stem) + suffix)
    print(p, round(os.path.getsize(p) / 1024), 'Ko', flush=True)
