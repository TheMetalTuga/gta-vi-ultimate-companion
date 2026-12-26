from pathlib import Path as P
import os, base64
ROOT=P(__file__).resolve().parents[1]
os.chdir(ROOT/'src')
s=P('shell.html').read_text()
for marker,file in [('ENGINE','engine.js'),('MAP ADAPTER','map-adapter.js'),('STAGE ENGINE','stage-engine.js'),('STAGE UI','stage-ui.js'),('APPEARANCE','appearance.js')]: s=s.replace('/* '+marker+' */',P(file).read_text())
s=s.replace('/* PACKAGE FIXTURE */','window.PACKAGE_FIXTURE='+P('sample-stage-1.json').read_text().replace('</','<\\/')+';')
s=s.replace('/* OPENING STAGE */','window.OPENING_STAGE='+P('opening-stage.json').read_text().replace('</','<\\/')+';window.OPENING_UPDATE='+P('opening-update.json').read_text().replace('</','<\\/')+';').replace('/* REAL UI */',P('real-ui.js').read_text())
s=s.replace('/* ATLAS ENGINE */',P('atlas-engine.js').read_text()).replace('/* ATLAS UI */',P('atlas-ui.js').read_text())
s=s.replace('/* HOSTED UPDATES */',P('hosted-updates.js').read_text())
s=s.replace('/* PLAYTHROUGH LIBRARY */',P('library.js').read_text())
s=s.replace('/* REFERENCE IMAGES */',P('reference-images.js').read_text()).replace('/* GUIDE STARTER */','window.GUIDE_STARTER='+P('guide-rev001.json').read_text().replace('</','<\\/')+';').replace('/* WIKI CATALOG */',P('wiki-catalog.js').read_text()).replace('/* GAME GUIDE */',P('guide.js').read_text()).replace('/* MORE UI */',P('more-ui.js').read_text())
s=s.replace('/* EXPLORATION */',P('exploration.js').read_text())
s=s.replace('/* CHAPTER ONE ART */',base64.b64encode(P('chapter-01-home.webp').read_bytes()).decode('ascii'))
s=s.replace('/* SHARED BRAND ICON */',base64.b64encode((ROOT/'icon-512.png').read_bytes()).decode('ascii'))
(ROOT/'index.html').write_text(s)
