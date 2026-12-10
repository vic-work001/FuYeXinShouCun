'use strict';
(async () => {
  const query = new URLSearchParams(location.search);
  const select = selector => document.querySelector(selector);
  const section = (parent, title, text) => {
    const block = document.createElement('section');
    const heading = document.createElement('h2');
    const paragraph = document.createElement('p');
    heading.textContent = title;
    paragraph.textContent = text;
    block.append(heading, paragraph);
    parent.append(block);
    return block;
  };
  try {
    const response = await fetch('resource-catalog.json');
    if (!response.ok) throw new Error('catalog unavailable');
    const data = await response.json();
    const item = data.find(row => row.name === query.get('name') &&
      (row.url === query.get('url') || row.previousUrls?.includes(query.get('url'))));
    if (!item) throw new Error('resource missing');
    document.title = item.name + ' · 使用指南 · 副业新手村';
    select('#name').textContent = item.name;
    select('#fallback').textContent = Array.from(item.name.trim())[0]?.toUpperCase() || '站';
    select('#category').textContent = [...new Set([item.category, item.section].filter(Boolean))].join(' / ');
    select('#summary').textContent = item.description;
    select('#visit').href = item.url;
    select('#visit').hidden = false;
    select('#domain').textContent = new URL(item.url).hostname;
    if (item.logo) {
      const logo = select('#logo');
      logo.src = item.logo;
      logo.hidden = false;
      select('#fallback').hidden = true;
      logo.onerror = () => {
        logo.hidden = true;
        select('#fallback').hidden = false;
      };
    }
    const body = select('.detail-body');
    let guide;
    try {
      const reviews = await fetch('resource-guides.json');
      if (reviews.ok) guide = (await reviews.json())[item.name];
    } catch {
      // The resource link remains usable when the editorial notes cannot load.
    }
    body.replaceChildren();
    if (guide) {
      section(body, '适合谁用', guide.fit);
      section(body, '费用怎么判断', guide.cost);
      section(body, '开始前要留意', guide.limits);
      const steps = document.createElement('section');
      const heading = document.createElement('h2');
      const list = document.createElement('ol');
      heading.textContent = '第一次打开，可以这样用';
      for (const text of guide.steps) {
        const li = document.createElement('li');
        li.textContent = text;
        list.append(li);
      }
      steps.append(heading, list);
      body.append(steps);
      section(body, '怎样判断这次有没有收获', guide.check);
      if (guide.screenshot) {
        const figure = document.createElement('figure');
        figure.className = 'resource-screenshot';
        const image = document.createElement('img');
        image.src = guide.screenshot.src;
        image.alt = guide.screenshot.alt;
        image.loading = 'lazy';
        image.width = 1200;
        image.height = 850;
        const caption = document.createElement('figcaption');
        caption.textContent = guide.screenshot.caption;
        figure.append(image, caption);
        body.append(figure);
      }
      const verification = section(body, '资料核对记录', guide.scope);
      verification.className = 'resource-verification';
      const date = document.createElement('p');
      date.textContent = '资料查看日期 ' + guide.checkedAt;
      const link = document.createElement('a');
      link.href = guide.source;
      link.target = '_blank';
      link.rel = 'noopener noreferrer';
      link.textContent = guide.sourceTitle + ' ↗';
      verification.append(date, link);
    } else {
      const questions = {
        '副业渠道': ['投递前先确认什么', '找到一条具体需求，核对交付物、预算、截止时间和是否需要付费投递。把修改次数、收款方式和预计工时写下来，再决定是否联系。注册成功、被查看和获得订单是不同结果，建议分别记录。'],
        '技能学习': ['选课前先确认什么', '先看先修要求、练习形式、访问期限和证书费用。用一节课完成一个自己的小练习，再决定要不要继续整门课；如果还无法独立操作，把卡住的步骤记下来。'],
        '进货摆摊': ['进货前先确认什么', '先问最小起订量、单价是否含税运、样品与大货差异以及退换条件。把包装、运费和未售出库存一起算进成本，先用小样检查质量，再决定采购量。'],
        '自媒体运营': ['使用前先确认什么', '先确定自己要解决选题、制作、发布还是复盘中的哪一步，再核对账号权限、导出格式、素材许可与费用。用一条真实内容试一次，记录省下的时间和仍需手动修改的部分。']
      };
      const [title, text] = questions[item.category] || ['使用前先确认什么', '先明确这次要完成的任务，检查对应功能、账号权限、费用和导出限制。用一份可公开使用的样例试一次，再判断是否值得继续投入。'];
      section(body, title, text);
      const note = document.createElement('p');
      note.className = 'detail-note';
      note.textContent = '本条为入口收录，费用和完整使用流程尚未逐项核验。使用前请在官网确认当前条件。';
      body.append(note);
    }
    for (const next of data.filter(row => row.category === item.category && row.url !== item.url).slice(0, 4)) {
      const link = document.createElement('a');
      link.href = 'resource.html?name=' + encodeURIComponent(next.name) + '&url=' + encodeURIComponent(next.url);
      const title = document.createElement('strong');
      const description = document.createElement('p');
      title.textContent = next.name;
      description.textContent = next.description;
      link.append(title, description);
      select('#related').append(link);
    }
  } catch {
    select('#name').textContent = '暂时找不到这个资源';
    select('.detail-body').textContent = '请返回资源导航，重新选择。';
    select('.related').hidden = true;
  }
})();
