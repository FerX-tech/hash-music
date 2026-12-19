import shutil,os,json
V=open('VERSION').read().strip()
c=open('claptone.json').read().replace('</','<\\/')
t=open('template.html').read().replace('__CATALOG__',c).replace('__VERSION__',V)
open('index.html','w').write(t.replace('__WEB__','false').replace('<!--PWA-->',''))
PWA='<link rel="manifest" href="manifest.webmanifest?v='+V+'"><meta name="theme-color" content="#0f0f12"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="apple-mobile-web-app-title" content="HASH"><link rel="apple-touch-icon" href="apple-touch-icon.v'+V+'.png">'
os.makedirs('web',exist_ok=True)
open('web/index.html','w').write(t.replace('__WEB__','true').replace('<!--PWA-->',PWA))
for f in os.listdir('pwa'):
    if not f.endswith('.svg'):shutil.copy('pwa/'+f,'web/'+f)
for f in os.listdir('web'):
    if '.v' in f and f.endswith('.png'):os.remove('web/'+f)
for n in ['icon-192','icon-512','icon-maskable-512','apple-touch-icon']:
    shutil.copy(f'pwa/{n}.png',f'web/{n}.v{V}.png')
m=json.load(open('pwa/manifest.webmanifest'))
m['id']='./';m['icons']=[{'src':f'icon-192.v{V}.png','sizes':'192x192','type':'image/png'},{'src':f'icon-512.v{V}.png','sizes':'512x512','type':'image/png'},{'src':f'icon-maskable-512.v{V}.png','sizes':'512x512','type':'image/png','purpose':'maskable'}]
json.dump(m,open('web/manifest.webmanifest','w'),ensure_ascii=False,indent=1)
sw=open('web/sw.js').read()
import re
sw=re.sub(r"const V='[^']*';",f"const V='hash-{V}';",sw);open('web/sw.js','w').write(sw)
N=json.load(open('CHANGES.json')).get(V,[]) if os.path.exists('CHANGES.json') else []
json.dump({'v':V,'notes':N},open('web/version.json','w'),ensure_ascii=False)
if os.path.exists('web/img'):shutil.rmtree('web/img')
shutil.copytree('img','web/img')
print('built',V)
