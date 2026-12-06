"""Prepare a review inventory; does not overwrite the published career catalogue."""
from pathlib import Path
from copy import deepcopy
import json,collections
root=Path(__file__).resolve().parents[1];folder=root/'content/career-review'
base=json.loads((root/'content/career-board-base.json').read_text());roles=deepcopy(base['roles'])
new_groups=[('digital','AI、智能体与数字化'),('security','网络、数据与隐私安全'),('industry','智能制造、低空与设备技术'),('energy','能源、电力与绿色低碳'),('care','银发、养老与照护'),('health','医疗、康复与健康服务'),('psych','心理、情绪与关系支持'),('trade','电商、外贸与物流'),('content','内容、写作与直播'),('game','游戏、电竞与互动娱乐'),('local','本地、家政与居家服务'),('pets','宠物服务与用品'),('agri','农业、食品与农旅'),('professional','企业专业与生活服务'),('culture','传统文化、民俗与文创')]
by_id={r['id']:r for r in roles}
# Only exact matches or reviewed equivalents are merged.
merged={203:'n104',205:'n109'}
renamed={246:'医疗机构心理专业岗位',259:'艺术表达活动引导',261:'易学与传统思想文化讲解',263:'古典占星文化史科普',264:'塔罗图像与符号文化解读',265:'传统风水与建筑文化史研究',266:'手相面相民俗史料介绍',267:'历法与择吉民俗资料整理',269:'八字术数文化史料整理'}
for n,line in enumerate((folder/'additions-191-272.txt').read_text().splitlines(),191):
 title,what=line.split('|',1)
 if n in merged:
  r=by_id[merged[n]];r['sources'].append('user:'+str(n));r['aliases']=list(dict.fromkeys(r['aliases']+[title]));continue
 g='content' if n<=220 else 'game' if n<=245 else 'psych' if n<=260 else 'culture'
 kind='service' if n in (193,194,195,196,198,199,200,201,202,204,206,207,216,217,219,230,231,233,234,237,240,242,243,248,249,250,255,256,257,259) or n>=261 else 'job'
 roles.append(dict(id='n'+str(n),title=renamed.get(n,title),aliases=[title],group=g,type=kind,modes=[kind],what=what,sources=['user:'+str(n)]))
assert len(roles)==371
# Reclassify by responsibility, not by whether a role happens to use AI.
for r in roles:
 if r['id'] in ('n017','n018','n019','r05-1','r05-2'):r['group']='security'
 if r['id'] in ('n051','n122','n150'):r['group']='psych'
 if r['id'].startswith(('r13-','r14-')):r['group']='game'
 if r['id'].startswith('r36-'):r['group']='professional'
for n,line in enumerate((folder/'macro-additions.txt').read_text().splitlines(),1):
 title,g,what=line.split('|',2);roles.append(dict(id=f'm{n:02}',title=title,aliases=[],group=g,type='job',modes=['job'],what=what,sources=[f'macro:{n}']))
frontier=[dict(title=t,nature='前沿观察方向，不计入岗位数量',entry='按实际学科、机构与岗位核对研发、测试、设备、制造或项目支持要求；不作为零基础入门推荐。') for t in ['量子科技','脑机接口','生物制造','商业航天','6G']]
assert len(roles)==390
assert {int(s[5:]) for r in roles for s in r['sources'] if s.startswith('user:')}==set(range(1,273))
assert len({r['id'] for r in roles})==len(roles)
assert len({r['title'] for r in roles})==len(roles)
counts=collections.Counter(r['group'] for r in roles)
result=dict(status='已确认的整理源',date='2026-12-06',counts=dict(userInputs=272,previousCatalogue=291,afterUserListMerge=371,macroAdditionalRoles=19,totalCandidateEntries=390,frontierDirections=5),groups=[dict(id=i,name=name,count=counts[i]) for i,name in new_groups],roles=roles,frontier=frontier,notes=['岗位、接单服务、经营方向分别呈现，不把全部名称等同国家职业或实时在招岗位。','单身经济与偏异步协作仅作内部检索标签，不恢复已移除的页面专题入口。','前沿方向独立观察，不并入岗位总数。'])
context=json.loads((folder/'research-context.json').read_text())
result.update(context)
(folder/'review-2026-12-06.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
lines=['副业新手村｜岗位与行业整理候选版','整理日期：2026-12-06','状态：完整整理与来源记录；页面版本以构建结果为准。','用户编号272条，加原站条目，合并后371项；宏观方向补充19项，共390个候选岗位与服务条目。另列5个前沿观察方向，不计入岗位数。','说明：不是实时招聘或增长排名；名称中有企业岗位、可交付服务和经营方向。','']
for i,name in new_groups:
 lines+= [f'{name}（{counts[i]}项）','']
 for r in roles:
  if r['group']==i:lines +=[f"{r['title']}｜{'岗位方向' if r['type']=='job' else '接单服务' if r['type']=='service' else '经营方向'}",'工作内容：'+r['what'],'来源：'+', '.join(r['sources']),'']
lines+=['前沿观察（不计入岗位数）',*['- '+x['title'] for x in frontier],'','重要整理规则：','- 心理咨询、心理治疗、精神障碍诊疗、日常交流陪伴分开；不以一张培训证概括从业条件。','- 民俗内容仅收录文化史、文献、文创与活动，不收录预测祸福、改运或疗效承诺。','- 内容、AI配音与游戏二创需要核对素材、文本、声音、肖像、平台规则和相应授权。','- 本整理源记录职责与来源；完整门槛和学习关联见页面目录，不代表实时招聘数据库。']
lines+=['','核对依据与判断范围']
for item in context['evidence']:lines += ['',item['topic']+'｜'+item['source'],item['finding'],'解释范围：'+item['limit'],item['url']]
lines+=['','编辑整理原则',*['- '+item for item in context['editorialDecisions']]]
(folder/'岗位与行业整理候选版-2026-12-06.txt').write_text('\n'.join(lines))
print(result['counts']);print([(x['name'],x['count']) for x in result['groups']])
