// Specific service hypotheses, not income forecasts. Validate with samples and actual users.
const directionCandidates=[
  {
    "id": "sheet-cleanup",
    "title": "名单与表格整理",
    "audience": "需要整理报名、库存或客户名单的小团队",
    "deliverable": "一份去重、格式统一且附检查说明的表格",
    "skills": [
      "office"
    ],
    "mode": "online",
    "needsCommunication": false,
    "cost": "zero",
    "gap": "需要能识别重复规则、隐私字段与异常数据；若只会套格式，应先练检查。",
    "experiment": "使用虚构的30行名单做样本，请一位实际处理名单的人检查是否减少后续工作；记录耗时和改动意见。",
    "articleIds": [
      "002",
      "003",
      "004"
    ]
  },
  {
    "id": "meeting-notes",
    "title": "会议记录整理为行动清单",
    "audience": "有会议录音或文字记录的项目负责人",
    "deliverable": "按事项、负责人、日期整理的会议纪要和待办表",
    "skills": [
      "office",
      "writing"
    ],
    "mode": "online",
    "needsCommunication": false,
    "cost": "zero",
    "gap": "必须能区分确定事项与猜测，并取得录音或文字材料的处理许可。",
    "experiment": "先用自制的5分钟模拟会议制作纪要，请一位项目负责人检查有没有遗漏决定或误写负责人。",
    "articleIds": [
      "002",
      "006",
      "014"
    ]
  },
  {
    "id": "ppt-structure",
    "title": "已有PPT的结构与版式整理",
    "audience": "已有内容但汇报材料不清楚的求职者或小团队",
    "deliverable": "一份不超过10页的整理稿及前后对照说明",
    "skills": [
      "office",
      "design"
    ],
    "mode": "online",
    "needsCommunication": true,
    "cost": "zero",
    "gap": "需要独立检查内容逻辑、字体兼容与导出，不代写或虚构客户经历。",
    "experiment": "用虚构材料整理3页前后对照图，向两位近期需要汇报的人询问现有困难，再确认范围、周期与是否愿意继续讨论付费。",
    "articleIds": [
      "006",
      "011",
      "017"
    ]
  },
  {
    "id": "copy-edit",
    "title": "产品说明与活动文案整理",
    "audience": "已经有产品信息但缺清楚介绍的小店或活动组织者",
    "deliverable": "一页信息完整的产品说明或活动文案",
    "skills": [
      "writing"
    ],
    "mode": "online",
    "needsCommunication": true,
    "cost": "zero",
    "gap": "需要核实事实、受众、行动入口与表达边界；不能凭空添加效果承诺。",
    "experiment": "找一份获授权的现有介绍，做一个改写样本，请发布者判断用户是否更容易理解并完成下一步。",
    "articleIds": [
      "002",
      "012",
      "015"
    ]
  },
  {
    "id": "poster-menu",
    "title": "小店菜单与活动海报排版",
    "audience": "有现成内容、需要清楚展示信息的本地小店",
    "deliverable": "一张包含价格、时间、地点等必要信息的菜单或海报文件",
    "skills": [
      "design",
      "office"
    ],
    "mode": "local",
    "needsCommunication": true,
    "cost": "low",
    "gap": "需掌握印刷或发布尺寸、素材授权、校对及修改流程；不保证引流效果。",
    "experiment": "向一家可接触的小店了解最近一次更新菜单的过程，用虚构信息做样张，确认是否真正解决改价或阅读问题。",
    "articleIds": [
      "008",
      "012",
      "016"
    ]
  },
  {
    "id": "video-cut",
    "title": "短视频基础剪辑与字幕",
    "audience": "已有合法素材、需要简短成片的小店或内容创作者",
    "deliverable": "一条约30—60秒的基础剪辑视频，含字幕和明确的一轮修改范围",
    "skills": [
      "video"
    ],
    "mode": "online",
    "needsCommunication": true,
    "cost": "low",
    "gap": "需要处理字幕准确性、素材与音乐权限、导出格式，并测量返工耗时。",
    "experiment": "用自有素材剪一条样片，请一位目标使用者按真实发布要求检查，记录完整制作时间后再决定可承接范围。",
    "articleIds": [
      "003",
      "006",
      "014"
    ]
  },
  {
    "id": "small-web-tool",
    "title": "小型网页表单或计算工具",
    "audience": "有明确重复录入、展示或计算需求的小团队",
    "deliverable": "一个范围明确的单页表单或计算器及使用说明",
    "skills": [
      "code"
    ],
    "mode": "online",
    "needsCommunication": true,
    "cost": "low",
    "gap": "除生成代码外还需能测试输入、处理数据与部署维护；涉敏感数据时需先明确责任。",
    "experiment": "用虚构数据做一个单用途计算器，邀请一位真正做该任务的人试用，记录错误、是否节省步骤及后续维护需求。",
    "articleIds": [
      "004",
      "014",
      "019"
    ]
  },
  {
    "id": "local-photo",
    "title": "本地商品基础拍摄与整理",
    "audience": "需要更新商品展示图且你能低成本接触的小店",
    "deliverable": "一组约定数量的商品照片及按用途整理的文件",
    "skills": [
      "local",
      "design"
    ],
    "mode": "local",
    "needsCommunication": true,
    "cost": "low",
    "gap": "需要现有手机或设备、光线与构图检查能力；必须把通勤和补拍算入成本。",
    "experiment": "先拍自己的3件物品做样本，与一家店确认尺寸和用途，测一次拍摄、整理、往返及补拍的总时间。",
    "articleIds": [
      "007",
      "008",
      "016"
    ]
  }
];
