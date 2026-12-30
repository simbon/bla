// A short-lived, local handoff for OS shares. Delete atomically when claimed.
const DB='bla-inbox-v1', TTL=5*60*1000;
function db(){return new Promise((ok,no)=>{const r=indexedDB.open(DB,1);r.onupgradeneeded=()=>r.result.createObjectStore('inbox',{keyPath:'id'});r.onsuccess=()=>ok(r.result);r.onerror=()=>no(r.error)})}
async function tx(fn){const d=await db();try{return await new Promise((ok,no)=>{const t=d.transaction('inbox','readwrite');let result;fn(t.objectStore('inbox'),v=>result=v);t.oncomplete=()=>ok(result);t.onabort=t.onerror=()=>no(t.error||Error('Archivio locale non disponibile'))})}finally{d.close()}}
export const purge=()=>tx(s=>{const r=s.openCursor();r.onsuccess=()=>{const c=r.result;if(c){if(Date.now()-c.value.at>TTL)c.delete();c.continue()}}});
export const store=async files=>{await purge();const id=crypto.randomUUID();await tx(s=>s.put({id,at:Date.now(),files}));return id};
export const take=id=>tx((s,done)=>{const r=s.get(id);r.onsuccess=()=>{const v=r.result;s.delete(id);done(v&&Date.now()-v.at<=TTL?v.files:[])}});
export const clearInbox=()=>tx(s=>s.clear());
