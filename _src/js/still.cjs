const {chromium}=require('playwright'),http=require('http'),fs=require('fs');
(async()=>{ const s=http.createServer((q,r)=>{const f='/tmp/still'+q.url.split('?')[0]; r.setHeader('content-type',f.endsWith('.js')?'text/javascript':'text/html'); fs.createReadStream(f).pipe(r)}).listen(8099);
 const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}); const p=await b.newPage({viewport:{width:1200,height:740}}); p.on('console',m=>console.log(m.text())); p.on('pageerror',e=>console.log('ERR',e.message));
 await p.goto('http://localhost:8099/still.html'); await p.waitForFunction(()=>window.mountModel);
 const o=JSON.parse(process.argv[2]||'{}'), out=process.argv[3]||'/tmp/still/a.png', W=+(process.argv[4]||1200),H=+(process.argv[5]||740),dpr=+(process.argv[6]||1), ed=process.argv[7];
 const d=await p.evaluate(([o,W,H,dpr,ed])=>{const h=document.getElementById('h');h.innerHTML='';h.style.width=W+'px';h.style.height=H+'px'; const m=window.mountModel(h,{...o,still:true,dpr}); return m.now().toDataURL('image/png')},[o,W,H,dpr,ed]);
 fs.writeFileSync(out,Buffer.from(d.split(',')[1],'base64')); await b.close(); s.close(); })();
