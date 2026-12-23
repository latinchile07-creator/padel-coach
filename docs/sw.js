// Network first, so new puzzles and fixes arrive on the next open; the saved copy covers bad or no signal.
const C='padel-coach',FILES=['./','puzzles.json','tactics.json','shots.json','lang/es.json','lang/pt.json','lang/it.json','lang/fr.json','lang/de.json','manifest.webmanifest','icon-192.png','fonts/fonts.css','fonts/barlow-latin-400-normal.woff2','fonts/barlow-latin-500-normal.woff2','fonts/barlow-latin-600-normal.woff2','fonts/barlow-semi-condensed-latin-600-normal.woff2','fonts/barlow-semi-condensed-latin-700-normal.woff2'];
addEventListener('install',e=>{skipWaiting();e.waitUntil(caches.open(C).then(c=>c.addAll(FILES)))});
addEventListener('activate',e=>e.waitUntil(clients.claim()));
addEventListener('fetch',e=>{
  if(e.request.method!=='GET'||!e.request.url.startsWith(registration.scope))return;
  const key=e.request.mode==='navigate'?'./':e.request;
  const net=fetch(e.request,{cache:'no-cache'}).then(async r=>{if(r.ok){const k=r.clone();await(await caches.open(C)).put(key,k)}return r});
  e.waitUntil(net.catch(()=>{}));
  e.respondWith((async()=>{
    const saved=await caches.match(key);
    if(!saved)return net;
    const late=new Promise(r=>setTimeout(r,3000,saved));
    return Promise.race([net.then(r=>r.ok?r:saved,()=>saved),late]);
  })());
});
