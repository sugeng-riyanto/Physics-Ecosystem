/* R6.2 V4 review reader; narrowly scoped static PDF.js vendor responder.
 * Never receives, caches, uploads, or intercepts selected PDF file bytes.
 * Deploy in flipbook/r62-review/reader/ only. */
'use strict';
const PACK=new URL(self.location.href).searchParams.get('pack');
const SCOPE=new URL(self.registration.scope);
const PREFIX=SCOPE.pathname+'vendor/';
const MAX=32*1024*1024;
const isHex64=v=>typeof v==='string'&&/^[0-9a-f]{64}$/.test(v);
const safePath=v=>typeof v==='string'&&v.length<240&&v.split('/').every(x=>x!=='.'&&x!=='..'&&/^[A-Za-z0-9_.-]+$/.test(x));
let promise=null;
const hex=async data=>Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',data)),x=>x.toString(16).padStart(2,'0')).join('');
self.addEventListener('install',e=>e.waitUntil(self.skipWaiting()));
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
function local(name) {
  if(!safePath(name))throw Error('Invalid vendor asset name');
  const u=new URL(name,SCOPE);
  if(u.origin!==SCOPE.origin||!u.pathname.startsWith(SCOPE.pathname)||u.search||u.hash)throw Error('Invalid vendor URL');
  return u;
}
async function buildBundle(){
 if(!/^[a-f0-9]{16}$/.test(PACK||''))throw Error('Missing pack ID');
 let r=await fetch(local('vendor-index-'+PACK+'.json'),{cache:'no-store',credentials:'same-origin',redirect:'error'});
 if(!r.ok)throw Error('Vendor index unavailable');
 if(Number(r.headers.get('content-length')||0)>524288)throw Error('Vendor index too large');
 const txt=await r.text();if(txt.length>524288)throw Error('Vendor index too large');
 const m=JSON.parse(txt);
 if(m.version!=='6.5.438'||m.packId!==PACK||!isHex64(m.packSha256)||!m.packSha256.startsWith(PACK)||!Number.isInteger(m.size)||m.size<1||m.size>MAX||!Array.isArray(m.chunks)||!m.chunks.length||m.chunks.length>32||!m.entries||typeof m.entries!=='object'||Array.isArray(m.entries))throw Error('Invalid vendor index');
 const entries=new Map(Object.entries(m.entries));
 if(entries.size<2||entries.size>2048||!entries.has('build/pdf.mjs')||!entries.has('build/pdf.worker.mjs'))throw Error('Invalid vendor entries');
 let total=0;
 for(let i=0;i<m.chunks.length;i++){
   const c=m.chunks[i];if(!c||c.name!==('vendor-pack-'+PACK+'-'+String(i).padStart(3,'0')+'.bin')||!isHex64(c.sha256)||!Number.isInteger(c.size)||c.size<1||c.size>2*1024*1024)throw Error('Invalid vendor chunk');
   total+=c.size;
 }
 if(total!==m.size)throw Error('Vendor pack size mismatch');
 let prev=0;
 for(const [path,e] of [...entries].sort((a,b)=>a[1].offset-b[1].offset)){
   if(!safePath(path)||path.toLowerCase().endsWith('.pdf')||!e||!isHex64(e.sha256)||!Number.isInteger(e.offset)||!Number.isInteger(e.size)||e.offset!==prev||e.size<1||e.offset+e.size>m.size)throw Error('Invalid vendor entry range');
   prev=e.offset+e.size;
 }
 if(prev!==m.size)throw Error('Vendor entries do not cover pack');
 const data=new Uint8Array(m.size);let off=0;
 for(const c of m.chunks){
   r=await fetch(local(c.name),{cache:'force-cache',credentials:'same-origin',redirect:'error'});
   if(!r.ok)throw Error('Vendor chunk unavailable');
   const bytes=new Uint8Array(await r.arrayBuffer());
   if(bytes.byteLength!==c.size||await hex(bytes)!==c.sha256)throw Error('Vendor chunk fingerprint mismatch');
   data.set(bytes,off);off+=bytes.length;
 }
 if(await hex(data)!==m.packSha256)throw Error('Vendor pack fingerprint mismatch');
 return {entries,data};
}
function bundle(){
 if(!promise)promise=buildBundle().catch(err=>{promise=null;throw err;});
 return promise;
}
function mime(path){
 if(/\.(mjs|js)$/i.test(path))return 'text/javascript; charset=utf-8';
 if(/\.wasm$/i.test(path))return 'application/wasm';
 if(/\.json$/i.test(path))return 'application/json; charset=utf-8';
 if(/\.ttf$/i.test(path))return 'font/ttf';
 if(/\.otf$/i.test(path))return 'font/otf';
 if(/\.woff2$/i.test(path))return 'font/woff2';
 if(/\.woff$/i.test(path))return 'font/woff';
 if(/\.css$/i.test(path))return 'text/css; charset=utf-8';
 if(/(?:^|\/)LICENSE(?:\.txt)?$/i.test(path)||/\.txt$/i.test(path))return 'text/plain; charset=utf-8';
 return 'application/octet-stream';
}
async function asset(path){
 const {entries,data}=await bundle();const e=entries.get(path);
 if(!e)return new Response('Vendor asset not found',{status:404,headers:{'Content-Type':'text/plain; charset=utf-8'}});
 const bytes=data.slice(e.offset,e.offset+e.size);
 if(await hex(bytes)!==e.sha256)throw Error('Vendor asset fingerprint mismatch');
 return new Response(bytes,{status:200,headers:{'Content-Type':mime(path),'Content-Length':String(bytes.length),'Cache-Control':'no-store','Cross-Origin-Resource-Policy':'same-origin','X-Content-Type-Options':'nosniff'}});
}
self.addEventListener('fetch',event=>{
 const u=new URL(event.request.url);
 if(event.request.method!=='GET'||u.origin!==SCOPE.origin||!u.pathname.startsWith(PREFIX))return;
 let path;
 try{path=decodeURIComponent(u.pathname.slice(PREFIX.length));}catch(_){path='';}
 if(!safePath(path)){event.respondWith(new Response('Invalid asset path',{status:400}));return;}
 event.respondWith(asset(path).catch(()=>new Response('Secure local reader assets unavailable. Use the native PDF preview.',{status:503,headers:{'Content-Type':'text/plain; charset=utf-8','X-Content-Type-Options':'nosniff'}})));
});

