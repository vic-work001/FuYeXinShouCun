// Regenerate crawlable article pages and discovery files after editing article data.
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const root=path.resolve(__dirname,'../dist'),ctx=vm.createContext({});
for(const file of ['route-articles.js','reading-articles.js','reading-data.js'])vm.runInContext(fs.readFileSync(path.join(root,file),'utf8'),ctx);
const {articles,nodes}=vm.runInContext('({articles:routeArticles,nodes:readingNodes})',ctx);
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const plain=s=>s.replace(/```[\s\S]*?```/g,'').replace(/[#*>`\[\]]/g,'').replace(/\s+/g,' ').trim();
const json=o=>JSON.stringify(o).replace(/</g,'\\u003c');
function metadata(title,description,url,type='website') {return `<meta name="description" content="${esc(description)}"><link rel="canonical" href="${url}"><meta property="og:locale" content="zh_CN"><meta property="og:type" content="${type}"><meta property="og:site_name" content="u526fu4e1au65b0u624bu6751"><meta property="og:title" content="${esc(title)}"><meta property="og:description" content="${esc(description)}"><meta property="og:url" content="${url}"><meta property="og:image" content="https://fycun.com/assets/side-hustle-shop-logo-selected.png"><meta name="twitter:card" content="summary">`;}
function setMeta(html,title,description,url){return html.replace(/<title>[\s\S]*?<\/title>/,'<title>'+esc(title)+'</title>').replace(/<meta name="description"[^>]*>/g,'').replace(/<!-- SEO START -->[\s\S]*?<!-- SEO END -->/g,'').replace('</head>','<!-- SEO START -->'+metadata(title,description,url)+'<!-- SEO END --></head>');}
let template=fs.readFileSync(path.join(root,'article.html'),'utf8');
fs.mkdirSync(path.join(root,'articles'),{recursive:true});
for(const [id,a] of Object.entries(articles)){
 let n=0,toc=[];const inline=s=>esc(s).replace(/\*\*([^*]+)\*\*/g,'<strong>$1</strong>');
 const body=a.content.split(/(```[\s\S]*?```)/g).map(part=>{if(part.startsWith('```')){if(part.startsWith('```mermaid'))return '<ol>'+[...part.matchAll(/\["([^"\]]+)"\]/g)].map(m=>'<li>'+esc(m[1])+'</li>').join('')+'</ol>';return '<pre>'+esc(part.replace(/^```[^\n]*\n/,'').replace(/```$/,''))+'</pre>';}
 return part.split(/\n\s*\n/).filter(b=>b.trim()).map(b=>{if(/^#{1,4}\s/.test(b)){const title=b.replace(/^#{1,4}\s+/,'');const anchor='section-'+(++n);toc.push(`<a href="articles/${id}.html#${anchor}">${esc(title)}</a>`);return `<h2 id="${anchor}">${inline(title)}</h2>`;}if(/^(?:\d+\.|[-*])\s/.test(b)){const tag=/^\d/.test(b)?'ol':'ul';return `<${tag}>`+b.split('\n').filter(x=>x.trim()).map(l=>'<li>'+inline(l.replace(/^(?:\d+\.|[-*])\s+/,''))+'</li>').join('')+`</${tag}>`;}return '<p>'+inline(b.replace(/^>\s?/gm,''))+'</p>';}).join('');}).join('');
 const url='https://fycun.com/articles/'+id+'.html',description=plain(a.content).slice(0,145);
 let html=setMeta(template,a.title+'uff5cu526fu4e1au65b0u624bu6751',description,url).replace('<head>','<head><base href="../">').replace('<h1 id="article-title"></h1>','<h1 id="article-title">'+esc(a.title)+'</h1>').replace('<p id="article-meta"></p>','<p id="article-meta">u526fu4e1au5b66u4e60 u00b7 u7ea6 '+Math.max(1,Math.ceil(a.content.length/350))+' u5206u949fu9605u8bfb</p>').replace('<div id="article-body"></div>','<div id="article-body">'+body+'</div>').replace('<nav id="article-toc" aria-label="u6587u7ae0u76eeu5f55"></nav>','<nav id="article-toc" aria-label="u6587u7ae0u76eeu5f55">'+toc.join('')+'</nav>').replace(/<script src="(?:route-articles|reading-articles|article)\.js[^>]*><\/script>/g,'');
 const node=nodes.find(v=>v.methods.includes(id)||v.cases.includes(id));
 if(node){const related=[...new Set([...node.methods,...node.cases])].filter(key=>key!==id&&articles[key]).slice(0,3);html=html.replace('<div id="related"></div>','<div id="related"><h2>u7ee7u7eedu8bfb</h2>'+related.map(key=>'<a href="articles/'+key+'.html">'+esc(articles[key].title)+' u2192</a>').join('')+'</div>');}
 html=html.replace('</body>',`<script>const fromNode=Number(new URLSearchParams(location.search).get('node'));if(Number.isInteger(fromNode)&&fromNode>=1&&fromNode<=27){const back=document.querySelector('.article-breadcrumb a');back.href='learning.html#node='+fromNode+'&tab=method';back.textContent='u2190 u56deu5230u521au624du7684u95eeu9898';document.querySelectorAll('#related a').forEach(a=>a.href+='?node='+fromNode);}</script></body>`);
 if(node)html=html.replace('href="learning.html#library">u2190 u526fu4e1au95eeu9898u77e5u8bc6u5e93','href="learning.html#node='+node.id+'&tab=method">u2190 u56deu5230u76f8u5173u95eeu9898');
 html=html.replace('</head>','<script type="application/ld+json">'+json({'@context':'https://schema.org','@type':'Article',headline:a.title,description,inLanguage:'zh-CN',mainEntityOfPage:url,publisher:{'@type':'Organization',name:'u526fu4e1au65b0u624bu6751',url:'https://fycun.com/'}})+'</script></head>');
 fs.writeFileSync(path.join(root,'articles',id+'.html'),html);
}
for(const [file,title,description,url] of [['index.html','u526fu4e1au65b0u624bu6751uff5cu526fu4e1au6e20u9053u3001u6280u80fdu5b66u4e60u4e0eu8d44u6e90u5bfcu822a','u6574u7406u8fdcu7a0bu5de5u4f5cu3001u526fu4e1au517cu804cu3001u6280u80fdu5b66u4e60u3001u514du8d39u7d20u6750u3001u8fdbu8d27u6446u644au548cu81eau5a92u4f53u8fd0u8425u7f51u7ad9uff0cu5e2eu52a9u526fu4e1au65b0u624bu627eu5230u5408u9002u7684u5b66u4e60u4e0eu5b9eu8df5u8d44u6e90u3002','https://fycun.com/'],['learning.html','u526fu4e1au5b66u4e60u8defu7ebfuff5c5u4e2au9636u6bb5u4e0e27u4e2au5173u952eu95eeu9898 - u526fu4e1au65b0u624bu6751','u4eceu4e3au4ec0u4e48u505au526fu4e1au3001u9009u62e9u526fu4e1au3001u5b8cu5584u4ea7u54c1uff0cu5230u627eu5230u5ba2u6237u548cu590du76d8u4f18u5316uff0cu630927u4e2au5173u952eu95eeu9898u9605u8bfbu76f8u5173u65b9u6cd5u4e0eu5931u8d25u6848u4f8bu3002','https://fycun.com/learning.html']]){
 let h=setMeta(fs.readFileSync(path.join(root,file),'utf8'),title,description,url);h=h.replace(/<!-- DIRECTORY START -->[\s\S]*?<!-- DIRECTORY END -->/g,'');
 if(file==='learning.html')h=h.replace('</main>','<!-- DIRECTORY START --><section class="seo-directory"><h2>u6309u95eeu9898u67e5u9605u526fu4e1au6587u7ae0</h2>'+nodes.map(n=>'<details><summary>'+esc(n.title)+'</summary><ul>'+[...new Set([...n.methods,...n.cases])].filter(id=>articles[id]).map(id=>'<li><a href="articles/'+id+'.html">'+esc(articles[id].title)+'</a></li>').join('')+'</ul></details>').join('')+'</section><!-- DIRECTORY END --></main>');
 fs.writeFileSync(path.join(root,file),h);
}
// Keep navigation resources usable when JavaScript is unavailable.
for(const file of ['channel-data.js','learning-data.js','resource-data.js','hot-data.js'])vm.runInContext(fs.readFileSync(path.join(root,file),'utf8'),ctx);
const sections=vm.runInContext('[...channelSections,...learningSections,...resourceSections,...hotSections]',ctx);
let home=fs.readFileSync(path.join(root,'index.html'),'utf8').replace(/<!-- RESOURCE FALLBACK -->[\s\S]*?<!-- RESOURCE FALLBACK END -->/g,'');
const fallback='<noscript><section><h2>u526fu4e1au8d44u6e90u5bfcu822a</h2>'+sections.map(s=>'<h3>'+esc(s.name)+'</h3><ul>'+s.items.map(i=>'<li><a href="'+esc(i[2])+'" rel="noopener noreferrer">'+esc(i[0])+'</a>uff1a'+esc(i[1])+'</li>').join('')+'</ul>').join('')+'</section></noscript>';
home=home.replace('</main>','<!-- RESOURCE FALLBACK -->'+fallback+'<!-- RESOURCE FALLBACK END --></main>');
fs.writeFileSync(path.join(root,'index.html'),home);
fs.writeFileSync(path.join(root,'robots.txt'),'User-agent: *\nAllow: /\n\nSitemap: https://fycun.com/sitemap.xml\n');
// Reading cards need excerpts and selected sections, not all 454 full articles.
const summaries=Object.fromEntries(Object.entries(articles).map(([id,a])=>[id,{title:a.title,kind:a.kind||'u95eeu9898u89e3u7b54',content:a.content.split(/\n\s*\n/).find(s=>s.trim()&&!s.startsWith('#')&&!s.startsWith('```'))?.replace(/\*\*/g,'').slice(0,130)||'',exampleText:a.content.match(/## u653eu5230u4e00u4e2au5177u4f53u60c5u5883u91cc\s*\n([\s\S]*?)(?=\n## |$)/)?.[1].trim()||'',warningText:a.content.match(/## u4f7fu7528u65f6u7559u610f\s*\n([\s\S]*?)(?=\n## |$)/)?.[1].trim()||''}]));
fs.writeFileSync(path.join(root,'reading-summary.js'),'const routeArticles='+JSON.stringify(summaries)+';\n');
const urls=['https://fycun.com/','https://fycun.com/learning.html',...Object.keys(articles).map(id=>'https://fycun.com/articles/'+id+'.html')];
fs.writeFileSync(path.join(root,'sitemap.xml'),'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+urls.map(u=>'<url><loc>'+esc(u)+'</loc></url>').join('\n')+'\n</urlset>\n');
console.log('Generated',Object.keys(articles).length,'article pages;',urls.length,'sitemap URLs');
