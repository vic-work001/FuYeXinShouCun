'use strict';
(()=>{
 const el=document.getElementById('home-visit-total');
 if(!el||window.villageHomeCountRequested)return;
 if(location.protocol!=='https:'||!['fycun.com','www.fycun.com'].includes(location.hostname)||!/^\/(?:index\.html)?$/.test(location.pathname))return;
 try{if(new URLSearchParams(location.search).get('analytics')==='off'||localStorage.getItem('village-analytics-disabled')==='1')return}catch{}
 window.villageHomeCountRequested=true;
 const controller=new AbortController(),timer=setTimeout(()=>controller.abort(),6500);
 fetch('https://events.vercount.one/api/v2/log',{
  method:'POST',headers:{'Content-Type':'application/json'},credentials:'omit',referrerPolicy:'no-referrer',
  body:JSON.stringify({url:'https://www.fycun.com/',isNewUv:false}),signal:controller.signal
 }).then(r=>{if(!r.ok)throw Error('unavailable');return r.json()}).then(json=>{
  const n=json?.data?.page_pv;
  if(json.status!=='success'||!Number.isSafeInteger(n)||n<0)return;
  el.textContent=String(n);el.setAttribute('aria-label','首页累计访问次数：'+n);el.hidden=false;
 }).catch(()=>{}).finally(()=>clearTimeout(timer));
})();
