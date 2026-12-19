import shutil,os,json
V=open('VERSION').read().strip()
c=open('claptone.json').read().replace('</','<\\/')
t=open('template.html').read().replace('__CATALOG__',c).replace('__VERSION__',V)
open('index.html','w').write(t.replace('__WEB__','false').replace('<!--PWA-->',''))
PWA='<link rel="manifest" href="manifest.webmanifest"><meta name="theme-color" content="#0f0f12"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="apple-mobile-web-app-title" content="HASH"><link rel="apple-touch-icon" href="apple-touch-icon.png">'
os.makedirs('web',exist_ok=True)
open('web/index.html','w').write(t.replace('__WEB__','true').replace('<!--PWA-->',PWA))
for f in os.listdir('pwa'):
    if not f.endswith('.svg'):shutil.copy('pwa/'+f,'web/'+f)
sw=open('web/sw.js').read()
import re
sw=re.sub(r"const V='[^']*';",f"const V='hash-{V}';",sw);open('web/sw.js','w').write(sw)
json.dump({'v':V},open('web/version.json','w'))
if os.path.exists('web/img'):shutil.rmtree('web/img')
shutil.copytree('img','web/img')
print('built',V)
