from pathlib import Path
import re,hashlib
root=Path(__file__).resolve().parents[1];dist=root/'dist'
# Contact and ad explanations also remain correct in rebuilt homepage bundles.
p=dist/'app.js';s=p.read_text().replace('联系邮箱尚未设置。站主补充真实邮箱后，此处将提供邮件入口。','联系邮箱：vic_001@126.com。可反馈网站问题、隐私请求或版权问题。').replace('当前页面未设置付费排名，尚未接入 CPS 佣金链接。','本站使用 Google AdSense 展示广告。广告由相应服务方提供，展示不代表本站推荐。').replace('今后如含广告或 CPS 佣金链接，会在对应位置明确标注。','广告 Cookie 和数据使用方式见隐私政策；广告设置与本站访问统计开关相互独立。');p.write_text(s)
js="""'use strict';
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
"""
(dist/'privacy-controls.js').write_text(js)
version='privacy-controls.'+hashlib.sha256(js.encode()).hexdigest()[:12]+'.js';(dist/version).write_text(js)
# Store the immutable filename for the shared HTML finalizer.
(root/'scripts/privacy-asset.txt').write_text(version+'\n')
style='''.support-main{max-width:820px;margin:36px auto;padding:0 24px 40px}.support-main h1{font-size:clamp(28px,4vw,40px);line-height:1.4;margin:18px 0}.support-main h2{font-size:23px;margin:30px 0 12px}.support-main p,.support-main li{color:#3f3f3f;font-size:16px;line-height:1.9}.support-main a{color:#254b2f;text-decoration:underline;text-underline-offset:3px;overflow-wrap:anywhere}.support-main .support-card{border:2px solid #111;border-radius:14px;background:#fff9cd;box-shadow:4px 4px 0 #111;padding:20px;margin:20px 0}.support-actions{display:flex;flex-wrap:wrap;gap:12px}.support-main button{font:inherit;border:2px solid #111;border-radius:8px;background:#fff;padding:10px 14px;cursor:pointer}.support-main :focus-visible{outline:3px solid #111;outline-offset:4px}.support-main [hidden]{display:none!important}.support-main .support-date{font-size:14px;color:#666}'''
(dist/'site-support.css').write_text(style)
cssver='site-support.'+hashlib.sha256(style.encode()).hexdigest()[:12]+'.css';(dist/cssver).write_text(style)
source=(dist/'index.html').read_text();header=re.search(r'<header>.*?</header>',source,re.S)[0];header=header.replace(' class="active" aria-current="page"','')
# Root base makes inherited navigation and assets work with clean URLs too.
styles=''.join(link for link in re.findall(r'<link[^>]+rel="stylesheet"[^>]*>',source) if any(name in link for name in ['style.', 'experience.', 'comic-preview.']))
footer='''<footer><a class="footer-brand" href="/">副业新手村</a><span>慢慢探索，好好生活。</span><small>© 2026 副业新手村</small></footer>'''
privacy='''<h1>隐私政策与 Cookie 设置</h1><p class="support-date">更新日期：2026年12月7日 · 适用于 fycun.com 与 www.fycun.com</p><p>副业新手村提供岗位方向、学习资料、项目案例和资源导航。这里说明访问网站时涉及的数据、第三方服务与可用的选择方式。隐私问题请联系 <a href="mailto:vic_001@126.com">vic_001@126.com</a>。</p>
<h2>一、访问与本地保存</h2><p>网站及其托管服务在处理访问请求时可能接收 IP 地址、浏览器信息、访问路径和网络请求日志。收藏、阅读位置、统计偏好等功能可能使用浏览器本地存储；清理浏览器数据会清除相应记录。部分旧版功能可能保留用户在当前浏览器中填写的草稿，本地记录不等于已同步至本站账号。</p>
<h2>二、访问统计</h2><p>本站使用 Google Analytics 了解页面浏览、文章打开、资源点击等使用情况；使用 Vercount 提供公开浏览次数。统计可能使用 Cookie、IP 地址或其他技术标识。本站统计代码不主动上传姓名、邮箱、表单内容或完整网址查询参数，已关闭 Google Signals 与广告个性化信号。服务提供商仍会接收处理网络请求所需的信息。</p><p>Vercount 计数请求使用规范化的页面地址或资源编号，计数不代表独立人数或读完人数。你可以在下方关闭当前浏览器的本站统计。该选项同时适用于本站的 Google Analytics 与公开计数请求。</p>
<h2 id="advertising">三、Google AdSense 与第三方广告</h2><p>本站使用 Google AdSense。包括 Google 在内的第三方供应商可能使用 Cookie，根据你此前访问本站或其他网站的情况展示广告。Google 的广告 Cookie 可让 Google 及其合作伙伴基于这些访问提供广告；其他参与广告投放的供应商也可能使用 Cookie、网络信标、IP 地址等技术处理广告展示、测量或防止无效流量。</p><p>广告由相应服务方提供，展示不代表本站推荐或保证。本站不把广告展示等同于岗位、项目或收入承诺。关闭本站访问统计不会自动关闭广告 Cookie，也不会替你退出个性化广告。</p><p>可参阅 <a href="https://policies.google.com/technologies/partner-sites" target="_blank" rel="noopener noreferrer">Google 在合作伙伴网站使用信息的说明</a>、<a href="https://policies.google.com/privacy" target="_blank" rel="noopener noreferrer">Google 隐私政策</a>及 <a href="https://policies.google.com/technologies/cookies" target="_blank" rel="noopener noreferrer">Google Cookie 说明</a>。其他广告供应商的相关选择可通过广告上的隐私入口、同意管理消息或 <a href="https://optout.aboutads.info/" target="_blank" rel="noopener noreferrer">第三方广告退出工具</a>查看；其适用范围由相应服务方决定。</p>
<h2 id="choices">四、管理你的选择</h2><section class="support-card"><h3>本站访问统计</h3><p id="analytics-status" role="status">可管理当前浏览器的统计偏好。</p><div class="support-actions"><button type="button" data-analytics-choice="off">关闭本站统计</button><button type="button" data-analytics-choice="on">启用本站统计</button></div><p>设置只保存在当前浏览器和当前域名。另一个浏览器或 www / 非 www 域名需要分别设置；关闭后刷新页面生效，不会撤回已发送的统计请求。</p></section>
<section class="support-card"><h3>广告隐私与 Cookie</h3><p>你可以在 <a href="https://myadcenter.google.com/" target="_blank" rel="noopener noreferrer">Google 我的广告中心</a>管理 Google 的个性化广告选择，也可使用浏览器的 Cookie 管理功能。这些选择与本站统计开关相互独立，关闭个性化不等于不再看到广告。</p><button type="button" data-consent-settings hidden>重新管理本站广告同意选项</button><p>如果 Google 的同意管理消息适用于你且已加载，可通过消息中的选项或本站页脚“隐私设置”修改选择。没有显示管理按钮，可能是当前地区不适用、消息尚未加载或浏览器拦截；这不代表你已同意。本站不以此页面代替需要适用的同意管理消息。</p></section><noscript><p>统计设置按钮需要 JavaScript。可通过<a href="/?analytics=off">关闭统计入口</a>设置，或使用浏览器设置管理 Cookie 和本地存储。</p></noscript>
<h2>五、外部链接与联系信息</h2><p>点击外部资源或广告后，将进入其他服务方的网站，适用其隐私规则。给本站发送邮件时，邮件服务商会处理邮件；我们会为回复、纠错、处理隐私或版权请求使用你提供的信息。请勿发送身份证、密码、验证码等不必要的敏感信息。</p>
<h2>六、数据保留、请求与政策更新</h2><p>浏览器本地记录保留至你清除或功能更新；第三方统计、广告及托管数据的保留由相关服务配置与政策决定，本站不承诺统一保留期限。你可以联系 <a href="mailto:vic_001@126.com">vic_001@126.com</a>提出与本站有关的数据访问、更正或删除请求，请说明相关页面和问题，避免提供多余个人信息。第三方独立处理的数据可能需要向对应服务方提出请求。</p><p>当本站服务或数据使用方式变化时，会更新本页及更新日期。涉及需要同意的事项时，以适用的同意流程为准。</p>'''
contact='''<h1>联系副业新手村</h1><p>网站使用、链接失效、隐私请求或版权问题，可以通过邮件联系。</p><section class="support-card"><h2>联系邮箱</h2><p><a href="mailto:vic_001@126.com">vic_001@126.com</a></p><p>点击邮箱可调用邮件应用；也可以复制邮箱地址，在你常用的邮箱中发送。</p></section><h2>反馈时带上这些信息</h2><ul><li>相关页面的网址。</li><li>遇到的问题、错误提示，或希望更正的内容。</li><li>如有必要，提供已遮挡个人信息的截图。</li></ul><p>请勿发送密码、验证码、身份证或银行卡信息。邮件用于处理你的反馈，具体说明见<a href="/privacy.html">隐私政策</a>。</p><a href="/">返回首页 →</a>'''
for name,title,body in [('privacy.html','隐私政策与 Cookie 设置',privacy),('contact.html','联系副业新手村',contact)]:
 html='<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><base href="/"><meta name="village-ads" content="off"><title>'+title+' · 副业新手村</title><meta name="description" content="'+title+'，了解本站隐私、统计、广告 Cookie 与联系渠道。"><link rel="canonical" href="https://fycun.com/'+name+'">'+styles+'<link rel="stylesheet" href="'+cssver+'"></head><body>'+header+'<main class="support-main">'+body+'</main>'+footer+'</body></html>'
 (dist/name).write_text(html)
# Existing about page: retain content; link visitors to the full disclosures.
p=dist/'about.html';s=p.read_text();s=s if '<h2>联系与隐私</h2>' in s else s.replace('</main>','<section><h2>联系与隐私</h2><p>联系邮箱：<a href="mailto:vic_001@126.com">vic_001@126.com</a>。广告 Cookie、统计设置和数据使用方式见<a href="/privacy.html">隐私政策</a>。</p></section></main>',1);p.write_text(s)
# The resource intermediary is navigation-oriented and should never request ads.
p=dist/'resource.html';s=p.read_text();s=s if 'name="village-ads"' in s else s.replace('</head>','<meta name="village-ads" content="off"></head>',1);p.write_text(s)


# Refresh the homepage bundle without rewriting SEO or authored page content.
parts=['site-logos.js','channel-data.js','learning-data.js','resource-data.js','media-data.js','hot-data.js','app.js']
bundle='\n;\n'.join((dist/name).read_text() for name in parts).rstrip()+'\n'
bundle_name='home-bundle.'+hashlib.sha256(bundle.encode()).hexdigest()[:12]+'.js'
(dist/bundle_name).write_text(bundle)
p=dist/'index.html';s=p.read_text();s=re.sub(r'home-bundle\.[a-f0-9]+\.js',bundle_name,s);p.write_text(s)

from adsense import sync_directory
print("更新隐私与联系入口:", len(sync_directory(dist)), "页")
