import {store,purge} from './inbox.js';
const BASE=new URL('./',self.location.href), CACHE='bla-shell-v1', SHELL=['./','index.html','style.css','app.js','engine.js','asr-worker.js','inbox.js','manifest.webmanifest','assets/icon.svg','assets/icon-192.png','assets/icon-512.png'];
const url=p=>new URL(p,BASE).href;
self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE).then(c=>c.addAll(SHELL.map(url))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil((async()=>{for(const k of await caches.keys())if(k.startsWith('bla-shell-')&&k!==CACHE)await caches.delete(k);await purge().catch(()=>{});await self.clients.claim()})()));
self.addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);if(u.origin!==BASE.origin||!u.pathname.startsWith(BASE.pathname))return;
 if(r.method==='POST'&&u.href===url('share-inbox')){e.respondWith((async()=>{try{const f=await r.formData(),files=f.getAll('audio').filter(x=>x instanceof File&&x.size>0);if(!files.length||files.length>10||files.some(x=>x.size>64*1024*1024)||files.reduce((s,x)=>s+x.size,0)>128*1024*1024)throw Error('invalid share');const id=await store(files);return Response.redirect(url('./?inbox='+encodeURIComponent(id)),303)}catch{return Response.redirect(url('./?shareError=1'),303)}})());return}
 if(r.method!=='GET'){e.respondWith(new Response('Operazione non consentita',{status:405}));return}
 if(r.mode==='navigate'){e.respondWith(caches.open(CACHE).then(c=>c.match(url('index.html'))).then(x=>x||new Response('App non disponibile offline',{status:503})));return}
 if(SHELL.some(p=>url(p)===u.href))e.respondWith(caches.open(CACHE).then(c=>c.match(r)).then(x=>x||fetch(r)));
});
