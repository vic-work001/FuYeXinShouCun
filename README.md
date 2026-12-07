# 副业新手村
直接打开 dist/index.html 即可使用，无需安装依赖。部署时上传 dist 中全部文件到静态网站空间。
资源在 dist/app.js 的 groups 中编辑。上线前补充真实备案号和联系邮箱；CPS 链接接入后请同步标注佣金说明。


## 副业学习页面

打开 dist/learning.html，或在首页顶部点击“副业学习”。五阶段27节点，参考用户提供的五个阶段文档与网站内容目录，任务为应用整理，示例标注为假设。

出发卡草稿、任务记录、自查及跳过原因保存在当前浏览器，支持JSON导出和校验导入，不包含账号与跨设备自动同步。本地文件访问的存储行为依浏览器而异，换设备或清理数据前请导出备份。存储失败会在页顶提示。

验证：node --test tests/route-state.test.cjs。桌面/手机浏览器检查截图保存在design/learning。

### 找方向与文章库

“帮我找方向”进入盘点→候选比较→小试验三步流程。按用户勾选条件筛选编辑整理的服务假设，不对自由文字做自动能力推断，不预测收入。最多比较三项，所选实验带入出发卡草稿。盘点可备份恢复。

文章库现包含用户指定目录的100篇初稿原文，保留相对来源路径，按任务关联并支持全文搜索。Mermaid行动路径在阅读窗转换成有序步骤。来源库不改动。

## 阅读版副业学习（2026-11-29）

learning.html 已切换为五阶段地图、27个问题与文章阅读，不再加载填写和项目管理脚本。旧本地项目数据未删除。保留原100篇问答，新增Obsidian目录中的260篇方法文章及94篇Failory个人副业案例整理，共454篇。来源与假设情景区分；原稿事实并非本次全面核验。每篇新增资料均挂接至少一个问题，支持全文检索与独立文章页。运行 node --test tests/*.test.cjs 验证数据与逻辑。

## 热门方向栏目

`dist/careers.html` 为热门方向正式页面，沿用左侧行业分类与岗位详情，关联现有技能学习资源。`career-board.html` 保留为旧预览地址。

更新步骤：`python3 scripts/build-career-board-data.py` → `python3 scripts/build-career-board.py` → `python3 scripts/add-careers-navigation.py`。其他文章生成器运行后，也应执行最后一步，使各页顶部导航保持一致。

`热门方向` 是栏目名；目录不是实时招聘信息或热度排名。学习入口仍需区分专项教程、综合课程检索和培训信息。

当前目录：390个岗位与服务条目、15个行业类别，5个前沿观察方向单列且不计入条目总数。构建会先重建291项基础库和272项来源整理，再补全新增详情与学习关联。

### 浏览与搜索

页面保留左侧行业分类、顶部关键词搜索、方向详情和技能学习联动。分类编号、选中标记、悬停与切换动效继续可用。

条件查询模块已按用户要求移除，不再显示条件标签、组合筛选、跨行业搜索开关或条件匹配说明。旧链接中的conditions、combine、mode、scope会自动清理，不能继续隐藏方向；关键词q与行业group仍生效。

原标签整理资料保留在content/career-condition-tags.json，作为内部留档，不参与当前页面筛选。

## AdSense 接入

公开且可索引的内容页在 head 中加载一次 AdSense 脚本，发布商 ID 为 `ca-pub-6046057030696136`，与 `dist/ads.txt` 一致。预览稿（noindex）和 meta refresh 跳转页不新增广告代码。已有脚本不重复插入，不创建手动广告位，也不修改后台自动广告设置。noindex、跳转页和明确标记 `village-ads=off` 的页面移除广告加载器；资源中转页、隐私页和联系页已停用广告。

生成或导入页面后执行 `python3 scripts/adsense.py`，或执行原有收尾步骤 `python3 scripts/add-careers-navigation.py`，后者会同时补齐广告代码；热门方向生成器也已接入该步骤。部署前运行 `python3 tests/adsense.test.py` 检查代码位置、唯一性、账号与 ads.txt 一致性。

### 隐私、联系与同意设置

`python3 scripts/build-site-support.py` 重建隐私与联系页面、隐私设置脚本及全站页脚入口；页面生成后的通用收尾仍为 `python3 scripts/adsense.py`。邮箱：vic_001@126.com。隐私页提供本站统计开关与 Google 广告选择入口，页脚链接支持 Google 官方 CMP 已就绪时重新管理同意。统计开关仅控制当前浏览器、当前域名的 GA 和 Vercount，不代表广告同意。

CMP 需要在 AdSense 后台“隐私权和消息”中针对 fycun.com 发布欧洲法规消息，隐私政策 URL 使用 https://www.fycun.com/privacy.html，配置同意、不同意、管理选项并核实适用地区及服务商。站点接口不会伪造 CMP 或同意记录；后台发布前不能宣称已启用认证 CMP。若使用 Google CMP 对本站 GA 传递同意信号，还需核实后台 Consent Mode 配置。

## 百度站点验证

`dist/baidu_verify_codeva-8K1gWdhYxU.html` 是百度提供的原始验证文件，部署到域名根目录后需长期保留，不能增添 HTML、广告或其他内容。通用广告和 SEO 处理已排除该验证文件。

百度验证地址通过 `dist/_redirects` 的 200 内部代理规则读取同内容 `.txt` 文件，避免 Cloudflare 自动去掉 `.html` 的 307 跳转。原始 HTML、TXT 和这两条规则需要一起保留。
