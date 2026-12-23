const C='kraftlog-v7',SHELL=['./','index.html','manifest.webmanifest','icon-192.png','icon-512.png','apple-touch-icon.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(SHELL)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C&&x!=='kraftlog-data'&&x!=='kraftlog-vendor').map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{if(e.request.method!=='GET')return;const u=new URL(e.request.url);
  if(u.origin===location.origin&&u.pathname.endsWith('/foods.json')){e.respondWith(caches.open('kraftlog-data').then(c=>c.match(e.request).then(r=>r||fetch(e.request).then(res=>{if(res.ok){c.keys().then(ks=>ks.forEach(k=>{if(k.url!==e.request.url)c.delete(k)}));c.put(e.request,res.clone())}return res}))));return}
  if(u.origin===location.origin&&u.pathname.includes('/vendor/')){e.respondWith(caches.open('kraftlog-vendor').then(c=>c.match(e.request).then(r=>r||fetch(e.request).then(res=>{if(res.ok)c.put(e.request,res.clone());return res}))));return}
  if(u.origin===location.origin){e.respondWith(fetch(e.request).then(r=>{const cp=r.clone();caches.open(C).then(c=>c.put(e.request,cp));return r}).catch(()=>caches.match(e.request).then(r=>r||caches.match('index.html'))));return}
  if(/fonts\.(googleapis|gstatic)\.com$/.test(u.hostname))e.respondWith(caches.match(e.request).then(r=>r||fetch(e.request).then(res=>{const cp=res.clone();caches.open(C).then(c=>c.put(e.request,cp));return res})))});
