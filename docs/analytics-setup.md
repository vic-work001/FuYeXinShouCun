# 网站统计

衡量ID：G-KZG7NYY42L。全站使用一个直接Google代码，不另外加载GTM容器。

事件：page_view（页面访问）、content_open（正文成功打开）、navigation_click（站内入口）、category_select（分类）、resource_card_click（资源卡片）、resource_detail_view（资源详情成功显示）、resource_outbound_click（前往官网）、bookmark_add（收藏成功）。事件次数分别查看，不把它们相加称为访问人数。

热点问题仅在正文成功显示后计打开，重复选当前内容不增加；返回列表后重新打开可以计新打开。资源不发送原始查询参数、表单文字、邮箱或身份信息；官方链接仅转成稳定ID与域名。GA4自身使用Cookie进行统计，关闭Google Signals和广告个性化信号。

GA4设置：增强型衡量→网页浏览量→高级设置，取消根据浏览器历史事件判断页面更改并保存，避免指南筛选翻页额外产生page_view。

报表：GA4实时与事件可先核对事件名称和次数。按文章、资源、入口拆分时，在管理→自定义定义创建事件范围维度：content_title（文章标题）、content_group（主题）、resource_name（资源名称）、resource_category（资源分类）、entry_position（入口位置）、navigation_title（导航标题）、category_name（分类名称）。然后在探索中使用事件名称、上述维度与事件数，按近7天/30天查看。自定义维度需后台注册后开始积累，代码接入不会自动创建后台报表。

站长测试：在当前浏览器打开 /?analytics=off 可持久关闭当前站点统计；/?analytics=on 重新启用。此设置只影响当前浏览器的当前站点地址。本机/file预览默认不发送。

统计发送不等待响应、不拦截跳转；资源点击只能说明前往官网，不能推断注册、接单或实际使用。


## 前台阅读与浏览次数

前台计数由 Vercount 公共服务持久化，POST https://events.vercount.one/api/v2/log，仅发送 {url:规范化页面地址,isNewUv:false}。与 GA4 独立累计，不能等同独立人数、完整阅读或资源实际使用次数。未接入 GA4 历史数据。公共接口不能提供严格反作弊保证。

文章正文底部统一灰字“阅读 N 次”；资源介绍内容底部和普通页面显示“浏览 N 次”；移除阅读时长，没有点赞控件。公共脚本不发送 Cookie、原始查询参数及用户表单；不设置 UV Cookie。资源标识采用网站域名和路径的稳定散列。规范化 www 域名、.html 后缀和查询参数；指南内联文章与其独立页共用同一计数键。每个页面生命周期内同一内容只请求一次，重新加载会累计。请求失败隐藏数字，不回退到本机伪计数；预览及站长关闭统计时不发送。

自动化验证：PLAYWRIGHT_MODULE=/path/to/playwright-core node tests/public-read-counts.test.cjs。结果见 public-read-counts-validation.json。
