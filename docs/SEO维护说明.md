# SEO维护说明

2026-11-30完成：主页和学习页标题/摘要、规范网址、社交分享标签；454篇文章静态HTML及Article结构化数据；27个问题的文章目录；robots.txt和456条网址的sitemap.xml；旧article.html?id=链接兼容跳转。广告代码保持可用。

文章源文件修改后，在项目目录运行 `node scripts/generate-seo.cjs`，重新生成文章和站点地图。然后运行 `node --test tests/*.test.cjs`。发布目录仍为dist。

部署后检查 https://fycun.com/robots.txt 和 https://fycun.com/sitemap.xml，再在Google Search Console、Bing Webmaster Tools和百度搜索资源平台验证域名并提交站点地图（如平台支持）。验证需站长账号提供指定验证记录，不能伪造。收录与排名由搜索平台决定。

文章属于原有本地整理稿，结构化数据不添加虚构作者、发布时间、评分或收入承诺。文章质量和来源核查仍需持续维护。此轮未配置托管层301跳转或HTTP缓存策略。
