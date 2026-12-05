# SEO维护说明

2026-12-05：按用户要求，仅优化不可见的SEO元信息，不修改网页正文、布局、导航、页脚、CSS和执行脚本；不新增专题页面。

## 关键词对应现有内容

|关键词|已有入口|
|---|---|
|副业|/learning.html：副业方向、接单、定价、交付|
|失业|/unemployment.html：登记、保障衔接、重新找工作|
|转行|/articles/guide-change-01.html：换工作与换职业的判断|
|远程|/articles/guide-home-08.html：远程岗位与职位要求|
|兼职|/articles/guide-experience-14.html：接项目过渡与求职时间安排|
|找工作|/articles/guide-experience-01.html：投递没有回音的排查|

这份映射表示内容覆盖，不是搜索量或排名数据。首页SEO标题与描述综合说明副业兼职、远程工作、转行求职与失业安排；页面可见标题保留原文。相关指南按实际主题优化唯一title和description，不添加meta keywords堆词。

## 构建与检查

配置：`content/seo-keywords.json`。执行`python3 scripts/optimize-search.py`同步title、description、OG分享信息、canonical和结构化数据，并按实际canonical重建sitemap；不修改body或样式。结构化数据沿用真实内容，Article headline对应原H1，不虚构作者、日期、岗位、收益或评分。

`python3 scripts/build-unified-library.py`末尾自动运行SEO脚本；音频Markdown更新后先运行`python3 scripts/build-mp3-library.py`再重建。不要把早期`generate-seo.cjs`或`site-seo.py`作为全站发布命令，它们会覆盖后续模板或目录。

`python3 tests/search-topics.test.py`验证六类关键词、元信息唯一性、站点地图与canonical一致性，并逐页将body、CSS和执行脚本与本轮基线对比。运行项目库正文保留、首页纯数字计数、收藏和搜索的相关测试。用户选择只检查源码，不启动浏览器。

报告：`docs/search-topics-report.json`。583个可收录canonical进入sitemap；500个原noindex页（含草稿和旧入口等）保留限制。项目库191篇待核实稿不因SEO优化自动开放。参数工具页和跳转页不进入站点地图。

## 发布后的工作

确认线上robots.txt、sitemap.xml与对应URL可访问，再通过已有权限的Google Search Console、Bing Webmaster Tools和百度搜索资源平台完成站点验证及提交。验证文件、记录或令牌必须从对应账号取得。本轮未登录站长账号，未执行提交，未核验线上抓取或排名。

核对www/非www、HTTPS和.html的实际响应，再由托管配置统一永久跳转；不在不明确部署环境时猜测修改。没有虚构lastmod日期，也不通过robots阻止爬虫读取带noindex的页面。

按周记录搜索展现、查询词、点击与对应落地页，再决定内容优化方向；站内PV不能当作自然搜索点击。收录和排名不由关键词配置保证。

依据：[Google搜索基础](https://developers.google.com/search/docs/essentials)、[标题写法](https://developers.google.com/search/docs/appearance/title-link)、[Google站点地图](https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview)、[Bing站点地图](https://www4.bing.com/webmasters/help/sitemaps-3b5cf6ed)、[百度站点验证与提交说明](https://ziyuan.baidu.com/college/articleinfo?id=3217)。百度资料较早，具体权限与入口以当前站长账号为准。
