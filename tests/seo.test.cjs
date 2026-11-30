const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const root=path.join(__dirname,'../dist');
test('every sitemap article has crawlable text, one matching canonical, and preserved AdSense',()=>{
 const sitemap=fs.readFileSync(path.join(root,'sitemap.xml'),'utf8');const urls=[...sitemap.matchAll(/<loc>([^<]+)<\/loc>/g)].map(m=>m[1]);assert.equal(urls.length,456);
 for(const url of urls){const rel=new URL(url).pathname.slice(1)||'index.html';const html=fs.readFileSync(path.join(root,rel),'utf8');assert.equal((html.match(/rel="canonical"/g)||[]).length,1);assert.ok(html.includes('href="'+url+'"'));assert.ok(html.includes('ca-pub-6046057030696136'));if(rel.startsWith('articles/')){assert.match(html,/<h1 id="article-title">[^<]+<\/h1>/);assert.match(html,/<div id="article-body"><(?:p|h2|ol|ul)/);assert.ok(!html.includes('src="reading-articles.js'));JSON.parse(html.match(/<script type="application\/ld\+json">(.*?)<\/script>/s)[1]);}}
});
test('robots declares sitemap and learning offers real article links',()=>{assert.match(fs.readFileSync(path.join(root,'robots.txt'),'utf8'),/Sitemap: https:\/\/fycun.com\/sitemap.xml/);assert.match(fs.readFileSync(path.join(root,'learning.html'),'utf8'),/href="articles\/B001.html"/);});
