/* Amém?: guarda o jogo no aparelho para abrir sem internet (modo de um celular). */
const V='amem-v11',CORE=["./", "index.html", "peerjs.min.js", "favicon.png", "icone-180.png", "icone-192.png", "icone-512.png", "manifest.webmanifest", "img/atos-assassino.webp", "img/atos-capitao.webp", "img/atos-condessa.webp", "img/atos-especulador.webp", "img/atos-socialista.webp", "img/crente-assassino.webp", "img/crente-benfeitor.webp", "img/crente-bufao.webp", "img/crente-burgues.webp", "img/crente-burocrata.webp", "img/crente-capitao.webp", "img/crente-condessa.webp", "img/crente-duque.webp", "img/crente-embaixador.webp", "img/crente-especulador.webp", "img/crente-inquisidor.webp", "img/crente-socialista.webp", "img/exilio-assassino.webp", "img/exilio-bufao.webp", "img/exilio-burocrata.webp", "img/exilio-capitao.webp", "img/exilio-condessa.webp", "img/exodo-assassino.webp", "img/exodo-capitao.webp", "img/exodo-condessa.webp", "img/exodo-duque.webp", "img/exodo-inquisidor.webp", "img/genesis-assassino.webp", "img/genesis-capitao.webp", "img/genesis-condessa.webp", "img/genesis-duque.webp", "img/genesis-embaixador.webp", "img/reis-assassino.webp", "img/reis-benfeitor.webp", "img/reis-burgues.webp", "img/reis-capitao.webp", "img/reis-condessa.webp"];
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('amem-')&&k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{
  const r=e.request,u=new URL(r.url);
  if(r.method!=='GET'||u.origin!==location.origin||r.headers.has('range')||u.pathname.endsWith('.mp3')||u.pathname.endsWith('versao.json')||u.pathname.includes('/api/'))return;
  const page=r.mode==='navigate'||u.pathname.endsWith('/')||u.pathname.endsWith('index.html');
  if(page){ /* a página: sempre tenta a versão nova; sem internet, usa a guardada */
    e.respondWith(fetch(r.url,{cache:'no-store'}).then(res=>{if(res.ok){const cp=res.clone();caches.open(V).then(c=>c.put('index.html',cp))}return res}).catch(()=>caches.match('index.html')));return}
  e.respondWith(caches.match(r).then(hit=>hit||fetch(r).then(res=>{if(res.ok){const cp=res.clone();caches.open(V).then(c=>c.put(r,cp))}return res})));
});
