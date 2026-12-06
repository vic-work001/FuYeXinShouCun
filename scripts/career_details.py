"""Complete approved additions using existing learning resources, not invented courses."""
from urllib.parse import urlencode
import json

def complete_catalog(root,review):
 catalog={x['name']:x for x in json.loads((root/'dist/resource-catalog.json').read_text()) if x['category']=='技能学习'}
 def resources(names,purpose,kind='课程检索'):
  out=[]
  for name in names:
   x=catalog[name];out.append(dict(name=name,purpose=purpose,kind=kind,description=x['description'],url=x['url'],href='resource.html?'+urlencode(dict(name=name,url=x['url']))))
  return out
 # Each profile states its actual scope; generic course search is not a training certification.
 profiles={
 'writing':dict(experience='写作、阅读、资料整理、编辑或熟悉的行业知识',skills=['资料查证','叙事与结构','编辑修订'],barrier='需要作品、持续交付与修改能力；小说、推文和有声改编分别核对文本与改编授权。',trial='用自有主题写一份短稿，附资料依据和一轮修改记录；改编练习只用自有或已获授权文本。',names=['国家开放大学终身教育平台','中国大学MOOC'],purpose='检索写作、文学与表达基础课程'),
 'audio':dict(experience='录音、语言表达、配音、剪辑或声音后期经验',skills=['文本理解','录音与音频编辑','版本与授权检查'],barrier='需要样音、录音环境和交付规范；AI语音、角色声音、文本和配乐的使用权限分别确认。',trial='用自己写的短文制作30秒样音或校对示例，保留原稿、修改点和输出规格。',names=['我要自学网','Skillshare'],purpose='检索音视频工具与声音制作基础；具体配音专项课仍需核对'),
 'visual':dict(experience='视觉设计、摄影、视频剪辑、绘画或素材管理经验',skills=['构图与视觉表达','制作工具','格式与素材授权'],barrier='需要对应作品和修改交付能力；不因混剪或AI制作就免除素材、肖像与版权核对。',trial='用自有素材制作一个封面、短片或视觉练习，说明使用场景、版本与素材来源。',names=['我要自学网','Skillshare'],purpose='检索设计、剪辑与影像制作基础'),
 'operations':dict(experience='运营、销售、客服、活动执行或表格分析经验',skills=['流程与现场协同','商品与内容核对','数据复盘'],barrier='核对实际分工、平台规则、广告与商品信息、授权和绩效口径；不把流量预测当成交承诺。',trial='选一个公开可观察的直播或运营场景，写一份流程和复盘提纲，不使用他人的非公开经营数据。',names=['LinkedIn Learning','国家开放大学终身教育平台'],purpose='检索运营、商业沟通与办公分析基础'),
 'code':dict(experience='编程、软件测试、数学、计算机或系统实施经验',skills=['编程与版本管理','系统测试','技术文档'],barrier='需要可运行的作品与实际调试能力，框架、性能和项目协作要求依岗位核对。',trial='用公开工具做一个最小可运行示例，附运行步骤、测试与已知限制。',names=['freeCodeCamp','MDN Web Docs'],purpose='编程与Web开发基础，专项引擎和设备技能需另行学习'),
 'security':dict(experience='网络、系统运维、软件测试、数据治理或合规资料经验',skills=['系统与数据流程','授权和风险识别','证据与报告'],barrier='技术测试需有明确授权和范围；法规、隐私和审计岗位要求依职责核对，不在真实第三方系统上自行试验。',trial='使用本地靶场、模拟数据或纸面案例，整理检查清单和报告；不采集真实敏感个人信息。',names=['Cisco Networking Academy','Microsoft Learn'],purpose='网络、安全与系统基础；具体合规实务另核要求'),
 'game':dict(experience='游戏项目、内容制作、玩家服务、活动或技术经验',skills=['游戏分工与工具','项目交付','版本与授权'],barrier='依据策划、美术、研发、运营等具体分工核对作品与协作能力；模组、素材和周边遵守授权，不提供私服、破解或代练入口。',trial='围绕自创或允许使用的游戏素材，完成一份可展示的小样、测试报告或活动方案。',names=['我要自学网','中国大学MOOC'],purpose='检索制作工具与专业基础；游戏引擎和专项实训尚需补充'),
 'psych':dict(experience='心理相关学习、教育、社会工作、课程或服务协作经验',skills=['伦理与隐私','沟通记录','专业边界与转介'],barrier='心理咨询、心理治疗、精神障碍诊疗和日常支持必须分开；按具体地区、机构与职责核对专业训练、实践及条件，培训证明不等于通用执业许可。',trial='先核对正规机构的岗位与训练要求，用虚构案例练习资料或流程整理，不接诊或拿真实求助者做练习。',names=['中国大学MOOC','OpenLearn'],purpose='心理学相关知识检索，不代替专业训练、督导或临床资格'),
 'culture':dict(experience='历史、文学、阅读、资料整理、设计或活动策划经验',skills=['史料与出处核对','文化表达','内容或活动制作'],barrier='按文化史、民俗、文创和活动工作说明服务；不承诺预测祸福、改运消灾或诊疗效果，也不把传统观念作为人格判断依据。',trial='选一项节日、图像或文献，整理有出处的介绍与活动小样，区分史料记载和个人解释。',names=['国图公开课','中国大学MOOC'],purpose='检索历史、文学与传统文化课程；并非预测或改运培训'),
 'technical':dict(experience='工程、设备、机械、电气、生产、测试或现场服务经验',skills=['设备与工程基础','规范与安全','测试和记录'],barrier='设备、飞行、电气和车辆任务按具体作业核对训练、资格与授权，理论课程不能替代现场实操。',trial='先用公开案例或模拟环境整理流程、测试记录和知识缺口，不操作未经训练或授权的真实设备。',names=['国家职业教育智慧教育平台','智慧职教'],purpose='检索工程与职业基础课程，专项实训需另行核对'),
 'medical':dict(experience='医学或相关专业教育、设备、检验或健康服务经验',skills=['专业基础','样本与数据质量','规范与机构协作'],barrier='先核对机构实际岗位、教育与相应资格要求，医疗检验和临床工作不按普通生活服务处理。',trial='比较正规机构的招聘职责与教育条件，只用公开教学案例了解流程，不使用真实患者资料或开展诊疗。',names=['中国大学MOOC','国家高等教育智慧教育平台'],purpose='相关专业基础检索，不替代医学教育、临床训练或岗位资格'),
 'trade':dict(experience='外语、翻译、外贸、内容、客服或运营协作经验',skills=['目标语言与语境','需求与交付','渠道与授权'],barrier='核对目标市场、平台、语言水平、合作授权和回款交付条件，不把海外流量等同稳定订单。',trial='用公开产品资料制作一份双语小样或合作清单，附术语与待确认问题。',names=['British Council LearnEnglish','LinkedIn Learning'],purpose='语言和商业协作基础，目标市场专项规则另核'),
 'care':dict(experience='老人沟通、客户服务、照护协作、商品或社区活动经验',skills=['需求与信息核对','服务沟通','交接与反馈'],barrier='说明产品和服务的适用范围、费用与售后，不以健康承诺替代医疗意见，涉及照护操作需另核训练。',trial='用虚构家庭案例整理一份需求与服务交接清单，不向真实老人作未经核实的产品或健康保证。',names=['国家职业教育智慧教育平台','中国就业网'],purpose='相关专业基础与就业培训信息，不是已匹配的专项实训')}
 for r in review['roles']:
  title=r['title'];g=r['group'];new='skills' not in r
  profile='psych' if g=='psych' else 'culture' if g=='culture' else 'security' if g=='security' else 'game' if g=='game' else 'technical' if g=='industry' else 'medical' if g=='health' else 'trade' if g=='trade' else 'care' if g=='care' else 'operations'
  if g=='content':
   profile='audio' if any(k in title for k in ['配音','有声','旁白']) else 'visual' if any(k in title for k in ['剪辑','混剪','拍摄','封面','设计']) else 'operations' if any(k in title for k in ['主播','助播','场控','中控','运营','商务','选品','投流','上架','复盘','操盘']) else 'writing'
  if g=='game':
   profile='code' if any(k in title for k in ['开发','测试','数据分析','模组']) else 'visual' if any(k in title for k in ['原画','建模','动画','特效','UI','周边','剪辑']) else 'audio' if '配音' in title else 'game'
  if g=='digital':profile='code'
  p=profiles[profile]
  if new:
   for field in ['experience','skills','barrier','trial']:r[field]=p[field]
   r['topics']=[];r['section']='AI学习' if g in ('digital','security') else '英语学习' if g=='trade' else '高校公开课' if g in ('psych','culture','health') else '综合平台'
   r['learning']=resources(p['names'],p['purpose'])
   r['learningGap']='现有入口用于相关基础学习与课程检索，尚未匹配本方向的专项课程或实操路径。'
  # New categories also give inherited roles an accurate domain-specific gate.
  if g in ('psych','culture','game','security'):
   r['barrier']=p['barrier'];r['trial']=p['trial']
   if g in ('psych','culture'):r['learning']=resources(p['names'],p['purpose']);r['learningGap']='现有目录尚无已核验的对应专业训练路径；基础课程不构成从业资格。'
  if r['id'] in ('n192','n196','n231','n232','n250','n262'):
   r['type']='service';r['modes']=['service','business']
  if r['id']=='n210':r['modes']=['job','service']
  if r['id'] in ('n246','n253','n254'):
   r['barrier']='此方向须在相应专业机构、训练与职责体系内核对条件，不作为新手独立接单入口。危机支持和成瘾服务需有专业协作与转介机制，不能用普通陪伴或培训证明替代。'
   r['trial']='先了解专业教育、机构岗位分工和训练路径，只整理公开岗位信息，不独立承接个案。'
  if r['id']=='n259':r['barrier']+=' 本条按艺术表达活动整理，不以活动引导资格暗示心理治疗能力。'
  if g=='game' and '测试' in title:
   r['skills']=['测试用例','问题复现','版本与兼容检查'];r['trial']='使用自己制作或获准测试的演示项目，提交可复现的问题记录与测试用例。'
  if r['id']=='m02':r['skills']=['AI应用与数据流程','风险资料整理','规范与评估协作'];r['trial']='为虚构AI应用列出数据、内容、权限与责任清单，标明需由专业人员核对的问题。'
  if r['id']=='m01':r['skills']=['标注规范设计','质量抽检','团队与数据交接'];r['experience']='数据标注、质检、流程管理或人员协作经验';r['barrier']='需要标注项目经验、质量控制和人员协作能力，不把管理岗位当成初次标注的同义名称。';r['trial']='用自建样本制定标注规则和抽检表，记录歧义、复核与人员交接流程。';r['learning']=resources(['Datawhale','Kaggle Learn'],'数据处理与质量基础；管理与标注规范需结合项目学习')
 colors=['purple','blue','mint','peach','mint','blue','purple','blue','yellow','purple','yellow','purple','peach','purple','yellow']
 for g,color in zip(review['groups'],colors):g['color']=color
 frontier_notes={
 '量子科技':'可从物理、数学、电子测控与软件背景了解，逐项核对研发、实验支持或测试职责及实验条件。',
 '脑机接口':'交叉涉及神经科学、信号处理、电子与医疗设备；研究、设备和临床相关职责需分别核对专业条件。',
 '生物制造':'关注生物工艺、实验、质量与工程化生产的分工；按研发、工艺、质量或生产岗位核对教育和实操要求。',
 '商业航天':'可从航空航天、结构、电气、软件、制造与测试等已有专业了解，按实际机构和项目核对职责。',
 '6G':'可从通信、射频、信号处理与网络背景了解研发和测试环节；不以6G概念替代具体岗位要求。'}
 for item in review['frontier']:item['entry']=frontier_notes[item['title']]
 review['sourceCounts']=dict(userEntries=272,legacyRoles=122,macroAdditions=19)
 review['topics']=[];review['status']='已用于热门方向目录'
 tags=json.loads((root/'content/career-condition-tags.json').read_text())
 ids={r['id'] for r in review['roles']}
 review['conditions']=[]
 for condition in tags['conditions']:
  explicit=set(condition['roles'].split());assert explicit<=ids,(condition['id'],explicit-ids)
  review['conditions'].append({k:condition[k] for k in ('id','name','description')})
  for role in review['roles']:
   role.setdefault('conditions',[]);role.setdefault('conditionNotes',{})
   if role['id'] in explicit or condition.get('fromServiceModes') and 'service' in role['modes']:
    role['conditions'].append(condition['id']);role['conditionNotes'][condition['id']]=condition.get('roleReasons',{}).get(role['id'],condition['reason'])
 for role in review['roles']:
  role['conditionStatus']={c['id']:('matched' if c['id'] in role['conditions'] else 'excluded' if role['id'] in c.get('exclusions',{}) else 'unreviewed') for c in tags['conditions']}
  role['conditionExclusions']={c['id']:c['exclusions'][role['id']] for c in tags['conditions'] if role['id'] in c.get('exclusions',{})}
  assert not set(role['conditions']) & set(role['conditionExclusions'])
 review['conditionMethod']=tags['method']
 assert len(review['roles'])==390
 assert all(all(r.get(f) for f in ['skills','experience','barrier','trial']) and isinstance(r['learning'],list) for r in review['roles'])
 return review
