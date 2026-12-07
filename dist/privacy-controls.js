'use strict';
(()=>{
 const key='village-analytics-disabled', status=document.getElementById('analytics-status');
 function read(){try{return localStorage.getItem(key)==='1'}catch{return null}}
 function render(){if(status){const value=read();status.textContent=value===null?'浏览器未允许保存设置。':value?'当前浏览器：已关闭本站访问统计。':'当前浏览器：本站访问统计未关闭。'}}
 document.querySelectorAll('[data-analytics-choice]').forEach(button=>button.addEventListener('click',()=>{try{if(button.dataset.analyticsChoice==='off')localStorage.setItem(key,'1');else localStorage.removeItem(key);location.reload()}catch{if(status)status.textContent='无法保存设置，请检查浏览器存储权限。'}}));render();
 // Google's certified CMP is configured and published in AdSense, not by this script.
 const fc=window.googlefc=window.googlefc||{};fc.callbackQueue=fc.callbackQueue||[];
 fc.callbackQueue.push({CONSENT_API_READY:()=>{
  if(typeof fc.showRevocationMessage!=='function')return;
  document.querySelectorAll('[data-consent-settings]').forEach(link=>{if(link.tagName==='BUTTON')link.hidden=false;link.addEventListener('click',event=>{event.preventDefault();fc.callbackQueue.push({CONSENT_API_READY:()=>fc.showRevocationMessage()})})});
 }});
})();
