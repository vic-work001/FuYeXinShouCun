// Regenerate crawlable article pages and discovery files after editing article data.
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const root=path.resolve(__dirname,'../dist'),ctx=vm.createContext({});
for(const file of ['route-articles.js','reading-articles.js','reading-data.js'])vm.runInContext(fs.readFileSync(path.join(root,file),'utf8'),ctx);
const {articles,nodes}=vm.runInContext('({articles:routeArticles,nodes:readingNodes})',ctx);
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const plain=s=>s.replace(/```[\s\S]*?```/g,'').replace(/[#*>`\[\]]/g,'').replace(/\s+/g,' ').trim();
const json=o=>JSON.stringify(o).replace(/</g,'\\u003c');
function metadata(title,description,url,type='website') {return `<meta name="description" content="${esc(description)}"><link rel="canonical" href="${url}"><meta property="og:locale" content="zh_CN"><meta property="og:type" content="${type}"><meta property="og:site_name" content="副业新手村"><meta property="og:title" content="${esc(title)}"><meta property="og:description" content="${esc(description)}"><meta property="og:url" content="${url}"><meta property="og:image" content="https://fycun.com/assets/side-hustle-shop-logo-selected.png"><meta name="twitter:card" content="summary">`;}
function setMeta(html,title,description,url){return html.replace(/<title>[\s\S]*?<\/title>/,'<title>'+esc(title)+'</title>').replace(/<meta name="description"[^>]*>/g,'').replace(/<!-- SEO START -->[\s\S]*?<!-- SEO END -->/g,'').replace('</head>','<!-- SEO START -->'+metadata(title,description,url)+'<!-- SEO END --></head>');}
let template=fs.readFileSync(path.join(root,'article.html'),'utf8');
fs.mkdirSync(path.join(root,'articles'),{recursive:true});
for(const [id,a] of Object.entries(articles)){
 let n=0,toc=[];const inline=s=>esc(s).replace(/\*\*([^*]+)\*\*/g,'<strong>$1</strong>');
 const body=a.content.split(/(```[\s\S]*?```)/g).map(part=>{if(part.startsWith('```')){if(part.startsWith('```mermaid'))return '<ol>'+[...part.matchAll(/\["([^"\]]+)"\]/g)].map(m=>'<li>'+esc(m[1])+'</li>').join('')+'</ol>';return '<pre>'+esc(part.replace(/^```[^\n]*\n/,'').replace(/```$/,''))+'</pre>';}
 return part.split(/\n\s*\n/).filter(b=>b.trim()).map(b=>{if(/^#{1,4}\s/.test(b)){const title=b.replace(/^#{1,4}\s+/,'');const anchor='section-'+(++n);toc.push(`<a href="articles/${id}.html#${anchor}">${esc(title)}</a>`);return `<h2 id="${anchor}">${inline(title)}</h2>`;}if(/^(?:\d+\.|[-*])\s/.test(b)){const tag=/^\d/.test(b)?'ol':'ul';return `<${tag}>`+b.split('\n').filter(x=>x.trim()).map(l=>'<li>'+inline(l.replace(/^(?:\d+\.|[-*])\s+/,''))+'</li>').join('')+`</${tag}>`;}return '<p>'+inline(b.replace(/^>\s?/gm,''))+'</p>';}).join('');}).join('');
 const url='https://fycun.com/articles/'+id+'.html',description=plain(a.content).slice(0,145);
 let html=setMeta(template,a.title+'｜副业新手村',description,url).replace('<head>','<head><base href="../">').replace('<h1 id="article-title"></h1>','<h1 id="article-title">'+esc(a.title)+'</h1>').replace('<p id="article-meta"></p>','<p id="article-meta">副业学习 · 约 '+Math.max(1,Math.ceil(a.content.length/350))+' 分钟阅读</p>').replace('<div id="article-body"></div>','<div id="article-body">'+body+'</div>').replace('<nav id="article-toc" aria-label="文章目录"></nav>','<nav id="article-toc" aria-label="文章目录">'+toc.join('')+'</nav>').replace(/<script src="(?:route-articles|reading-articles|article)\.js[^>]*><\/script>/g,'');
 const node=nodes.find(v=>v.methods.includes(id)||v.cases.includes(id));
 if(node){const related=[...new Set([...node.methods,...node.cases])].filter(key=>key!==id&&articles[key]).slice(0,3);html=html.replace('<div id="related"></div>','<div id="related"><h2>继续读</h2>'+related.map(key=>'<a href="articles/'+key+'.html">'+esc(articles[key].title)+' →</a>').join('')+'</div>');}
 html=html.replace('</body>',`<script>const fromNode=Number(new URLSearchParams(location.search).get('node'));if(Number.isInteger(fromNode)&&fromNode>=1&&fromNode<=27){const back=document.querySelector('.article-breadcrumb a');back.href='learning.html#node='+fromNode+'&tab=method';back.textContent='← 回到刚才的问题';document.querySelectorAll('#related a').forEach(a=>a.href+='?node='+fromNode);}</script></body>`);
 if(node)html=html.replace('href="learning.html#library">← 副业问题知识库','href="learning.html#node='+node.id+'&tab=method">← 回到相关问题');
 html=html.replace('</head>','<script type="application/ld+json">'+json({'@context':'https://schema.org','@type':'Article',headline:a.title,description,inLanguage:'zh-CN',mainEntityOfPage:url,publisher:{'@type':'Organization',name:'副业新手村',url:'https://fycun.com/'}})+'</script></head>');
 fs.writeFileSync(path.join(root,'articles',id+'.html'),html);
}
for(const [file,title,description,url] of [['index.html','副业新手村｜副业渠道、技能学习与资源导航','整理远程工作、副业兼职、技能学习、免费素材、进货摆摊和自媒体运营网站，帮助副业新手找到合适的学习与实践资源。','https://fycun.com/'],['learning.html','副业学习路线｜5个阶段与27个关键问题 - 副业新手村','从为什么做副业、选择副业、完善产品，到找到客户和复盘优化，按27个关键问题阅读相关方法与失败案例。','https://fycun.com/learning.html']]){
 let h=setMeta(fs.readFileSync(path.join(root,file),'utf8'),title,description,url);h=h.replace(/<!-- DIRECTORY START -->[\s\S]*?<!-- DIRECTORY END -->/g,'');
 if(file==='learning.html')h=h.replace('</main>','<!-- DIRECTORY START --><section class="seo-directory"><h2>按问题查阅副业文章</h2>'+nodes.map(n=>'<details><summary>'+esc(n.title)+'</summary><ul>'+[...new Set([...n.methods,...n.cases])].filter(id=>articles[id]).map(id=>'<li><a href="articles/'+id+'.html">'+esc(articles[id].title)+'</a></li>').join('')+'</ul></details>').join('')+'</section><!-- DIRECTORY END --></main>');
 fs.writeFileSync(path.join(root,file),h);
}
// Keep navigation resources usable when JavaScript is unavailable.
for(const file of ['channel-data.js','learning-data.js','resource-data.js','hot-data.js'])vm.runInContext(fs.readFileSync(path.join(root,file),'utf8'),ctx);
const sections=vm.runInContext('[...channelSections,...learningSections,...resourceSections,...hotSections]',ctx);
let home=fs.readFileSync(path.join(root,'index.html'),'utf8').replace(/<!-- RESOURCE FALLBACK -->[\s\S]*?<!-- RESOURCE FALLBACK END -->/g,'');
const fallback='<noscript><section><h2>副业资源导航</h2>'+sections.map(s=>'<h3>'+esc(s.name)+'</h3><ul>'+s.items.map(i=>'<li><a href="'+esc(i[2])+'" rel="noopener noreferrer">'+esc(i[0])+'</a>：'+esc(i[1])+'</li>').join('')+'</ul>').join('')+'</section></noscript>';
home=home.replace('</main>','<!-- RESOURCE FALLBACK -->'+fallback+'<!-- RESOURCE FALLBACK END --></main>');
fs.writeFileSync(path.join(root,'index.html'),home);
fs.writeFileSync(path.join(root,'robots.txt'),'User-agent: *\nAllow: /\n\nSitemap: https://fycun.com/sitemap.xml\n');
// Reading cards need excerpts and selected sections, not all 454 full articles.
const summaries=Object.fromEntries(Object.entries(articles).map(([id,a])=>[id,{title:a.title,kind:a.kind||'问题解答',content:a.content.split(/\n\s*\n/).find(s=>s.trim()&&!s.startsWith('#')&&!s.startsWith('```'))?.replace(/\*\*/g,'').slice(0,130)||'',exampleText:a.content.match(/## 放到一个具体情境里\s*\n([\s\S]*?)(?=\n## |$)/)?.[1].trim()||'',warningText:a.content.match(/## 使用时留意\s*\n([\s\S]*?)(?=\n## |$)/)?.[1].trim()||''}]));
fs.writeFileSync(path.join(root,'reading-summary.js'),'const routeArticles='+JSON.stringify(summaries)+';\n');
const urls=['https://fycun.com/','https://fycun.com/learning.html',...Object.keys(articles).map(id=>'https://fycun.com/articles/'+id+'.html')];
fs.writeFileSync(path.join(root,'sitemap.xml'),'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+urls.map(u=>'<url><loc>'+esc(u)+'</loc></url>').join('\n')+'\n</urlset>\n');
console.log('Generated',Object.keys(articles).length,'article pages;',urls.length,'sitemap URLs');
