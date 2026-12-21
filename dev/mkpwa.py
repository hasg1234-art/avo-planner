import re,os,json,hashlib
from PIL import Image
OUT='/home/user/아보키친_앱';os.makedirs(OUT+'/icons',exist_ok=True)
s=open('/home/user/avo-planner/index.html').read()
ver=hashlib.sha1(s.encode()).hexdigest()[:10]
s=s.replace('<title>아보키친 주방 설계 시험판</title>','<title>아보키친 플래너</title>\n<link rel="manifest" href="manifest.webmanifest">\n<meta name="theme-color" content="#f5f5f7">\n<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-title" content="아보플래너">\n<meta name="apple-mobile-web-app-status-bar-style" content="default">\n<link rel="apple-touch-icon" href="icons/icon-180.png">\n<link rel="icon" type="image/png" href="icons/icon-192.png">',1)
s=s.replace('직원과 같이 쓰려면 claude.ai에서 공유한 화면으로 여세요','직원과 같이 쓰려면 공용 저장소 연결이 필요합니다. 그 전에는 [전체 백업]으로 자주 저장해 두세요')
s=s.replace('claude.ai에서 열면 저장할 수 있습니다','이 기기에 저장됩니다')
reg='''<script>
if('serviceWorker' in navigator&&(location.protocol==='https:'||location.hostname==='localhost')){addEventListener('load',()=>{navigator.serviceWorker.register('sw.js').then(r=>{r.addEventListener('updatefound',()=>{const n=r.installing;n&&n.addEventListener('statechange',()=>{if(n.state==='installed'&&navigator.serviceWorker.controller){const b=document.createElement('div');b.textContent='새 버전이 준비됐습니다 · 눌러서 바로 적용';b.style.cssText='position:fixed;left:50%;bottom:90px;transform:translateX(-50%);z-index:99;background:#0071e3;color:#fff;padding:10px 16px;border-radius:980px;font-size:14px;cursor:pointer;box-shadow:0 6px 20px rgba(0,0,0,.2)';b.onclick=()=>location.reload();document.body.appendChild(b)}})})}).catch(()=>{})})}
</script>
</body>'''
i=s.rindex('</body>');s=s[:i]+reg+s[i+7:]
open(OUT+'/index.html','w').write(s)
man={"name":"아보키친 플래너","short_name":"아보플래너","description":"아보키친 주방·붙박이장 설계, 견적, 계약, 발주","lang":"ko","start_url":"./","scope":"./","display":"standalone","orientation":"any","background_color":"#f5f5f7","theme_color":"#f5f5f7",
 "icons":[{"src":"icons/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icons/icon-512.png","sizes":"512x512","type":"image/png"},{"src":"icons/icon-maskable-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]}
open(OUT+'/manifest.webmanifest','w').write(json.dumps(man,ensure_ascii=False,indent=1))
sw=f'''const V='avo-{ver}';
const CORE=['./','./index.html','./manifest.webmanifest','./icons/icon-192.png','./icons/icon-512.png',
'https://cdn.jsdelivr.net/npm/three@0.128.0/build/three.min.js','https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/controls/OrbitControls.js','https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/environments/RoomEnvironment.js','https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js','https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js','https://cdnjs.cloudflare.com/ajax/libs/xlsx/0.18.5/xlsx.full.min.js'];
self.addEventListener('install',e=>{{e.waitUntil(caches.open(V).then(c=>Promise.all(CORE.map(u=>c.add(new Request(u,{{mode:u.startsWith('http')?'cors':'same-origin'}})).catch(()=>{{}})))));self.skipWaiting()}});
self.addEventListener('activate',e=>{{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))}});
self.addEventListener('fetch',e=>{{const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);
 if(u.origin===location.origin&&(r.mode==='navigate'||u.pathname.endsWith('.html'))){{e.respondWith(fetch(r).then(res=>{{const cp=res.clone();caches.open(V).then(c=>c.put('./index.html',cp));return res}}).catch(()=>caches.match('./index.html')));return}}
 e.respondWith(caches.match(r).then(hit=>hit||fetch(r).then(res=>{{if(res&&(res.ok||res.type==='opaque')){{const cp=res.clone();caches.open(V).then(c=>c.put(r,cp))}}return res}}).catch(()=>hit)))}});
'''
open(OUT+'/sw.js','w').write(sw)
lg=Image.open('/home/user/AVO_KITCHEN_로고.png').convert('RGBA');bb=lg.getbbox();lg=lg.crop(bb)
def icon(n,pad,fn):
    im=Image.new('RGBA',(n,n),(255,255,255,255));w=int(n*(1-2*pad));r=w/lg.width;h=int(lg.height*r)
    if h>w*.9:h=int(w*.9);r=h/lg.height;w=int(lg.width*r)
    l=lg.resize((w,h),Image.LANCZOS);im.paste(l,((n-w)//2,(n-h)//2),l);im.convert('RGB').save(OUT+'/icons/'+fn)
icon(192,.12,'icon-192.png');icon(512,.12,'icon-512.png');icon(512,.22,'icon-maskable-512.png');icon(180,.12,'icon-180.png')
print(ver,len(s))
