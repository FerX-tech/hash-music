// HASH service worker: app shell offline + cached covers. Updates wait until the user taps "Actualizar"; the shell is served cache-first so the visible version always matches this worker.
const V='hash-1.1.10';
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(['./','./index.html','./manifest.webmanifest','./icon-192.png','./icon-512.png'].map(u=>new Request(u,{cache:'reload'})))))});
self.addEventListener('message',e=>{if(e.data==='skip')self.skipWaiting()});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);
  if(r.method!=='GET'||u.origin!==location.origin)return;
  // La app que se ve es siempre la de este service worker: así la versión y el aviso de actualización van a la par.
  if(r.mode==='navigate'||/\/index\.html$/.test(u.pathname)){e.respondWith(caches.open(V).then(c=>c.match('./index.html').then(m=>m||c.match('./'))).then(m=>m||fetch(r)).catch(()=>fetch(r)));return}
  if(/\/(manifest\.webmanifest|version\.json)$/.test(u.pathname)||/icon|apple-touch/.test(u.pathname)){e.respondWith(fetch(r).then(res=>{const c=res.clone();caches.open(V).then(x=>x.put(r,c));return res}).catch(()=>caches.match(r).then(m=>m||caches.match('./'))));return}
  e.respondWith(caches.match(r).then(m=>m||fetch(r).then(res=>{if(res.ok){const c=res.clone();caches.open(V).then(x=>x.put(r,c))}return res})));
});
