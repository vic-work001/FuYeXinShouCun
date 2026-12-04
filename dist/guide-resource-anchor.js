'use strict';
(()=>{
 const valid=/^(?:category-(?:side|jobs)|section-side-(?:general|university|ai|english|computing)|section-jobs-(?:remote|parttime|skills))$/;
 let serial=0;
 function jump(){let id;try{id=decodeURIComponent(location.hash.slice(1))}catch{return}if(!valid.test(id))return;const token=++serial,group=id.startsWith('section-')?id.split('-')[1]:id.slice(9);let tries=0,filtered=false;
 function attempt(){if(token!==serial)return;const target=document.getElementById(id),filter=document.querySelector('#filters button[data-id="'+group+'"]');if(!filter){if(++tries<90)requestAnimationFrame(attempt);return}if(!filtered){filtered=true;if(filter.getAttribute('aria-pressed')!=='true')filter.click();requestAnimationFrame(()=>requestAnimationFrame(attempt));return}const current=document.getElementById(id);if(!current){if(++tries<90)requestAnimationFrame(attempt);return}window.scrollTo({top:Math.max(0,current.getBoundingClientRect().top+window.scrollY-24),behavior:'instant'})}
 attempt();
 }
 if(document.readyState==='complete')jump();else window.addEventListener('load',jump,{once:true});
 window.addEventListener('hashchange',jump);
})();
