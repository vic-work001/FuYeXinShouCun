"""Build the approved career board, preserving every input and legacy source ID."""
from pathlib import Path
from urllib.parse import urlencode
import json,re
root=Path(__file__).resolve().parents[1]
base=json.loads((root/'content/career-explorer.json').read_text())
catalog=json.loads((root/'dist/resource-catalog.json').read_text())
resources={r['name']:r for r in catalog if r['category']=='技能学习'}
group_specs=[
 ('digital','AI、数据与数字化','purple','业务流程、数据整理、软件使用、编程或产品经验','数据处理、计算机基础、需求拆解、测试与文档','用公开或自建样例做一个最小作品，记录输入、输出、失败案例和修订过程。','AI学习'),
 ('content','内容、直播与知识服务','yellow','写作、审美、剪辑、用户沟通、教学或运营经验','内容结构、工具操作、版权判断、需求沟通','用自有或获授权的素材完成一个小作品，附上目标受众与修改说明。','综合平台'),
 ('trade','电商、外贸与物流','blue','商品、语言、客服、跟单、物流或运营经验','商品信息、表格、外语、履约与流程协同','选择一种商品与一个市场，整理商品资料、履约节点和售后问题，不先囤货。','英语学习'),
 ('industry','智能制造、低空与设备技术','mint','机械、电气、电子、生产、设备维护或现场经验','识图、设备原理、现场安全、测试与记录','对照真实岗位要求整理知识缺口，先用公开案例或模拟环境理解流程。','综合平台'),
 ('energy','能源、电力与绿色低碳','peach','电气、汽车、工程、环境、设备或数据台账经验','工程基础、设备与作业规范、数据记录','选一种设备或核算场景，整理流程图与待核对事项，再向正规企业了解岗位分工。','综合平台'),
 ('care','银发、养老与照护','mint','生活照护、家政、服务协调、社区或老人沟通经验','照护流程、观察记录、服务沟通与应急交接','先了解机构的岗位分工和正规实训要求，用纸面案例练习交接记录。','综合平台'),
 ('health','健康、运动与康复','blue','运动、医学相关教育、照护、设备或科普经验','专业基础、服务边界、记录与专业协作','先区分诊疗、训练与生活支持，对照目标机构要求核对专业背景。','高校公开课'),
 ('local','本地、家政与居家服务','yellow','手工、维修、家政、现场服务或人员管理经验','工具与材料、服务标准、损伤责任、交接与报价','选择一项服务，先向正规企业了解实操流程；练习材料与真实客户物品分开。','综合平台'),
 ('pets','宠物服务与用品','purple','实际养宠、动物照护、零售或客户服务经验','动物行为、交接、工具卫生与应急联系','先了解专业服务交接与应急流程，不用陌生动物作为未经训练的练习对象。','综合平台'),
 ('agri','农业、食品与农旅','peach','种植、食品、品控、产地、设计或旅游服务经验','生产与商品知识、质量记录、季节与履约','选一个熟悉产品或产地，整理生产、储运和销售流程，再核对实际用人需求。','综合平台'),
 ('professional','企业专业与生活服务','purple','办公、客户服务、法律财税、人事或活动组织经验','专业基础、资料准确、办公工具与客户协作','选一个岗位，比较三份职责描述，做一份不含真实客户信息的示例交付。','综合平台')]
groups=[dict(id=a,name=b,color=c) for a,b,c,*_ in group_specs]
config={x[0]:dict(experience=x[3],skills=x[4].split('、'),trial=x[5],section=x[6]) for x in group_specs}
def category(n):
 if n<=20:return 'digital'
 if n<=38:return 'energy'
 if n<=46 or n in (52,53):return 'care'
 if n<=56 or n in (76,118,122,123,142) or 146<=n<=162:return 'health'
 if n in (62,63,64,65,137):return 'pets'
 if n<=75:return 'local'
 if n<=88:return 'trade'
 if n<=96:return 'industry'
 if n<=103 or n in (121,131,138) or 163<=n<=175:return 'agri'
 if n<=114 or n in (133,176,177,178,179,182,184,186,189):return 'content'
 if n in (120,124,125,132,134,139,140,143,145):return 'local'
 if n in (180,183,185,187,188):return 'digital'
 if n in (181,190):return 'trade'
 return 'professional'
# Existing directions supply concrete domain gates and trials where roles overlap.
parent_ranges={1:1,2:1,3:1,4:1,5:2,6:4,7:4,8:2,9:1,10:3,11:3,12:3,13:1,14:2,15:9,16:3,17:5,18:5,19:5,20:6,24:23,25:22,26:21,27:18,28:18,29:49,31:22,39:27,40:27,41:27,42:27,43:27,44:28,45:28,46:27,47:34,48:34,50:36,51:36,52:27,53:27,54:35,55:2,56:32,57:44,58:44,59:45,60:46,62:41,63:41,64:41,65:40,66:28,67:46,68:46,69:26,70:47,71:47,72:54,73:60,74:44,75:37,76:33,77:51,78:51,79:51,80:51,81:51,82:54,83:54,84:54,85:52,86:55,87:10,88:51,89:15,90:15,91:15,92:15,93:15,94:17,95:16,96:16,104:10,105:12,106:12,107:11,108:11,109:10,110:9,111:9,112:11,113:12,114:8,116:59,118:33,122:36,123:39,124:19,125:20,127:8,129:3,130:55,133:11,134:28,137:41,139:46,142:33,143:26,145:42,146:33,147:34,149:36,150:36,154:11,156:32,158:40,160:37,161:33,162:35,163:12,166:17,168:9,169:54,172:11,173:47,176:11,177:9,178:10,179:9,181:51,182:8,183:2,184:3,185:4,186:12,187:2,188:1,189:8,190:55}
base_by_no={int(d['id'][1:]):d for d in base['directions']}
normalize={1:'AI训练师',56:'居家身体养护服务',59:'有害生物防制与消杀服务',71:'前置仓仓管与分拣',76:'青少年体能与体态训练',77:'跨境电商运营',109:'授权直播切片剪辑',111:'视觉设计（AI辅助）',122:'心理咨询师',135:'日常交流陪伴服务',136:'兴趣社交活动策划',137:'上门宠物照料',144:'个人财务规划服务',149:'睡眠健康支持',150:'情绪支持服务',156:'身体放松与运动恢复服务',159:'经期健康科普支持',161:'姿势与运动训练指导',175:'农业碳汇项目专员',180:'数据录入与整理',181:'独立站商品上架与排版',182:'题库整理与资料排版',184:'文档整理与格式规范',185:'数据采集与整理',187:'内容标注与打标',188:'独立工具与脚本开发',189:'图书与资料索引整理',190:'文字客服'}
# Strict aliases: different responsibilities stay separate, source IDs are never lost.
aliases={20:['云运维工程师'],24:['光伏安装技术员','光伏电站运维员'],25:['储能电站运维员'],26:['充电设施运维技术员'],27:['新能源汽车维修技师'],31:['微电网运行管理员'],39:['养老护理员'],45:['适老化设计辅助'],54:['医疗设备维修技术员'],57:['家政服务督导'],59:['有害生物防制员','消杀项目服务'],60:['家具修复技师'],64:['宠物训练服务'],77:['跨境运营专员'],82:['国际货运操作'],89:['机器人系统运维员'],105:['直播运营'],109:['授权切片剪辑'],124:['汽车美容技师'],137:['宠物照护员']}
barrier_by_group={
'digital':'需要可解释的作品与测试能力；涉及企业数据、权限与系统安全时须遵守项目规范。',
'content':'需要作品、工具能力与修改交付；素材、肖像、音乐和转载须有对应使用权限。',
'trade':'核对语言、国家与平台规则、商品要求、单证、退货和回款责任。',
'industry':'现场设备、飞行和特种作业按具体任务核对培训、资格与授权；理论课程不能替代实操。',
'energy':'核对专业基础、现场作业、机构与岗位要求；涉及电气、电池和危险介质的任务不能靠自学直接上手。',
'care':'核对照护训练、人员分工与服务机构要求，明确安全、隐私和应急交接责任。',
'health':'先明确是诊疗、康复治疗、训练还是生活支持；按具体职责核对教育、资格与机构条件，不把普通培训证明当作从业许可。',
'local':'核对材料与工具、实操训练、损伤和返工责任、上门交接与适用的经营要求。',
'pets':'动物安全、逃逸伤害与应急责任需要明确；照护与产品咨询不能代替兽医诊疗。',
'agri':'核对生产季节、食品与产品质量、场地和储运条件；农技、检测和作业任务须具备相应能力。',
'professional':'按具体职责核对专业背景、服务边界和业务要求；涉及法律、财税、保险或金融产品时另核条件。'}
role_resources={
'digital':[('Datawhale','Python、数据分析与大模型实践','技能教程'),('Microsoft Learn','AI应用与云服务基础','技能教程')],
'content':[('我要自学网','设计、剪辑与办公工具基础','课程检索'),('Skillshare','创意、设计与影像学习入口','课程检索')],
'trade':[('British Council LearnEnglish','跨语言协作的英语基础','语言基础'),('LinkedIn Learning','运营、商业与办公课程入口','课程检索')],
'industry':[('国家职业教育智慧教育平台','检索机械、电子与自动化专业基础','专业课程检索'),('智慧职教','查找对应专业课程与教学资料','专业课程检索')],
'energy':[('国家职业教育智慧教育平台','检索能源、电气与汽车专业基础','专业课程检索'),('中国大学MOOC','查找工程、环境与能源基础课程','专业课程检索')],
'care':[('国家职业教育智慧教育平台','检索照护与养老相关专业基础','专业课程检索'),('中国就业网','了解就业培训资讯与服务入口','培训信息')],
'health':[('中国大学MOOC','检索相关专业知识；不代替临床训练','专业课程检索'),('国家高等教育智慧教育平台','查找高校课程与专业知识','专业课程检索')],
'local':[('国家职业教育智慧教育平台','检索职业技能与专业基础','专业课程检索'),('中国就业网','了解就业培训资讯与服务入口','培训信息')],
'pets':[],
'agri':[('国家职业教育智慧教育平台','检索农业、食品与相关专业基础','专业课程检索'),('智慧职教','查找专业教学资料','专业课程检索')],
'professional':[('国家开放大学终身教育平台','办公与实用技能学习入口','课程检索'),('LinkedIn Learning','查找商业、管理与职业技能课程','课程检索')]}
def learning(title,g):
 picks=role_resources[g];keyword=' '.join([title])
 if g=='digital':
  if any(k in title for k in ['RAG','智能体','大模型应用']):picks=[('Hugging Face课程','模型、数据与应用实践','技能教程'),('DeepLearning.AI短课程','检索与大模型应用实践','技能教程')]
  elif any(k in title for k in ['云','IT支持']):picks=[('Microsoft Learn','云服务与系统维护基础','技能教程'),('AWS Skill Builder','AWS云服务学习入口','技能教程')]
  elif any(k in title for k in ['安全','密码','等保']):picks=[('Cisco Networking Academy','网络与网络安全基础','技能教程'),('Microsoft Learn','安全与云系统基础','技能教程')]
  elif any(k in title for k in ['数据','BI']):picks=[('Datawhale','Python与数据分析实践','技能教程'),('Kaggle Learn','数据处理与分析练习','技能教程')]
  elif any(k in title for k in ['开发','脚本','代码','测试']):picks=[('freeCodeCamp','编程基础与项目练习','技能教程'),('MDN Web Docs','Web开发知识与文档','技能教程')]
 if g=='content' and any(k in title for k in ['写','文案','图文','策划','社群']):picks=[('国家开放大学终身教育平台','实用技能与写作等课程检索','课程检索'),('LinkedIn Learning','内容、运营与商业课程检索','课程检索')]
 result=[]
 for name,purpose,kind in picks:
  assert name in resources,name
  r=resources[name];result.append(dict(name=name,purpose=purpose,kind=kind,description=r['description'],url=r['url'],href='resource.html?'+urlencode(dict(name=name,url=r['url']))))
 return result
roles=[]
raw=(root/'content/career-board-input.txt').read_text().splitlines()
for n,line in enumerate(raw,1):
 original,what=line.split('|',1);g=category(n);c=config[g];parent=base_by_no.get(parent_ranges.get(n));names=[normalize.get(n,original)]
 if n==75:names=['月嫂','育婴师']
 if n==116:names=['法务助理','企业合规专员']
 if n==177:names=['图片修图师','AI绘图师']
 for j,title in enumerate(names):
  rid=f'n{n:03}'+(f'-{j+1}' if len(names)>1 else '')
  typ='service' if n in range(131,146) or n in (56,61,62,63,64,76,108,110,111,115,124,125,142,146,147,148,149,150,152,153,156,157,159,160,161,170,174,176,177,178,179,182,184,185,186,188,189) else 'job'
  modes=['job','service'] if typ=='job' and n in (2,3,4,10,11,12,13,16,58,60,67,68,74,104,107,112,114,127,128) else [typ]
  gate=barrier_by_group[g]
  if parent and g not in ('health','industry','energy'):gate=parent['barrier']+'。'+gate
  if n==122:gate='需系统专业训练、实践、督导与伦理能力，并核实机构要求。培训结业或水平评价不等同于国家职业资格；不把心理咨询与医疗诊疗混为一谈。'
  if n==29:gate='仅在具备对应业务条件的企业内按岗位规范操作。电池识别、放电、储运与拆解风险不同，课程学习不能替代专业训练和现场授权。'
  role=dict(id=rid,title=title,aliases=list(dict.fromkeys([original,*aliases.get(n,[])])),group=g,type=typ,modes=modes,what=what,experience=parent['experience'] if parent and g not in ('health','agri') else c['experience'],skills=c['skills'],barrier=gate,trial=parent['trial'] if parent and g not in ('health','agri') else c['trial'],topics=(['solo'] if 131<=n<=145 else [])+(['async'] if n>=176 else []),sources=[f'user:{n}'],learning=learning(title,g),section=c['section'])
  if n==75:role['what']='协助产后母婴的生活照护与家庭交接。' if j==0 else '围绕婴幼儿日常养育、活动与家庭协作提供照护。'
  if n==116:role['what']='协助法律资料、合同整理与专业人员的工作交接。' if j==0 else '维护企业合规制度、业务检查与整改记录。'
  if n==177:role['what']='按用途修整图片色彩、瑕疵与输出规格。' if j==0 else '根据视觉需求生成与修订AI图像，核对素材权限与交付要求。'
  if n in (1,2,3,4,8,9,13,17,18,19,20):role['skills']={'1':['标注规范','样本质量','模型评估'],'2':['提示设计','测试用例','业务流程'],'3':['API调用','编程','应用测试'],'4':['文档处理','检索与索引','引用评估'],'8':['测试用例','模型评估','缺陷记录'],'9':['需求分析','产品流程','模型评估'],'13':['工具调用','工作流','异常处理'],'17':['网络基础','日志分析','安全响应'],'18':['密码应用基础','系统配置','测试记录'],'19':['安全标准基础','证据记录','问题分析'],'20':['操作系统','网络基础','监控与备份']}[str(n)]
  role['learningGap']='现有目录尚无已核验的宠物专项学习资源。' if g=='pets' else '以上是专业基础检索入口，目录尚未匹配本岗位的专项实操课程。' if g in ('industry','energy','care','health','local','agri') else '具体课程内容、费用与权限以资源方页面为准；学习资源不代表岗位录用或资格认证。'
  roles.append(role)
# Merge legacy roles only on exact or explicitly reviewed equivalent names.
lookup={}
for r in roles:
 for title in [r['title'],*r['aliases']]:lookup[re.sub(r'\s+','',title)]=r
old_groups={**{i:'digital' for i in range(1,8)},8:'professional',**{i:'content' for i in range(9,15)},**{i:'industry' for i in range(15,18)},**{i:'energy' for i in range(18,25)},25:'industry',26:'industry',**{i:'care' for i in range(27,32)},**{i:'health' for i in range(32,37)},37:'local',38:'local',39:'health',**{i:'pets' for i in range(40,44)},**{i:'local' for i in range(44,49)},49:'energy',50:'energy',**{i:'trade' for i in range(51,56)},56:'local',57:'local',58:'local',59:'professional',60:'professional'}
for d in base['directions']:
 g=old_groups[int(d['id'][1:])]
 for r in d['roles']:
  target=lookup.get(re.sub(r'\s+','',r['title']))
  if d['id']=='d59':target=next((x for x in roles if x['title']==('法务助理' if r['title']=='律师助理' else '企业合规专员')),None)
  if target:
   target['sources'].append('legacy:'+r['id']);target['aliases']=list(dict.fromkeys(target['aliases']+[r['title']]))
  else:
   typ='business' if d['id'] in ('d56','d57','d58') else 'service' if d['modes']==['service'] or g=='pets' else 'job'
   roles.append(dict(id=r['id'],title=r['title'],aliases=[d['title']],group=g,type=typ,modes=d['modes'],what=d['what'],experience=d['experience'],skills=config[g]['skills'],barrier=d['barrier'],trial=d['trial'],topics=[],sources=['legacy:'+r['id']],learning=learning(r['title'],g),section=config[g]['section'],learningGap='现有目录尚无已核验的宠物专项学习资源。' if g=='pets' else '以下入口用于检索相关基础知识，专项课程与实操要求仍需核对。'))
# The same family may appear under multiple topics, without duplicating a row.
for r in roles:
 if r['title'] in ('收纳整理师','上门宠物喂养师','家电清洗技师') and 'solo' not in r['topics']:r['topics'].append('solo')
 if r['type']=='service' and any(k in r['title'] for k in ['文案','剪辑','配音','修图','排版','索引','脚本']) and 'async' not in r['topics']:r['topics'].append('async')
 for link in r['learning']:assert link['name'] in resources
assert set(range(1,191))=={int(s[5:]) for r in roles for s in r['sources'] if s.startswith('user:')}
assert len([s for r in roles for s in r['sources'] if s.startswith('legacy:')])==122
assert len({r['id'] for r in roles})==len(roles)
result=dict(groups=groups,roles=roles,sourceCounts=dict(userEntries=190,legacyRoles=122),topics=[dict(id='solo',name='独居与单人生活'),dict(id='async',name='偏异步与文字协作')])
(root/'content/career-board-base.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
import runpy
runpy.run_path(str(root/'scripts/prepare-career-review.py'),run_name='__main__')
from career_details import complete_catalog
result=complete_catalog(root,json.loads((root/'content/career-review/review-2026-12-06.json').read_text()))
(root/'content/career-board.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
(root/'dist/career-board-data.js').write_text('window.careerBoardData='+json.dumps(result,ensure_ascii=False).replace('<','\\u003c')+';')
print('正式目录：',len(result['roles']),'项，',len(result['groups']),'分类，前沿观察',len(result['frontier']),'项')
