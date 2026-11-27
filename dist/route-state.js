(function(root){
'use strict';
const KEY='village-action-project-v1';
const blank=()=>({version:1,project:null,prepareDraft:null,direction:null,nodes:{},lastNode:null,updatedAt:null});
function validate(value){
 if(!value||value.version!==1||!value.nodes||typeof value.nodes!=='object'||Array.isArray(value.nodes))throw Error('备份格式不正确');
 const result=blank();
 if(value.project){if(typeof value.project!=='object')throw Error('项目资料不正确');result.project={};for(const key of ['name','purpose','time','budget','basis','limits','goal']){const v=value.project[key];if(v!=null&&typeof v!=='string')throw Error('项目字段不正确');result.project[key]=v||''}}
 if(value.prepareDraft){if(typeof value.prepareDraft!=='object'||Array.isArray(value.prepareDraft))throw Error('出发卡草稿格式不正确');result.prepareDraft={};for(const key of ['name','purpose','time','budget','basis','limits','goal']){const v=value.prepareDraft[key];if(v!=null&&typeof v!=='string')throw Error('出发卡草稿字段不正确');result.prepareDraft[key]=v||''}}
 if(value.direction){const d=value.direction;if(typeof d!=='object'||!d.profile||typeof d.profile!=='object'||!Array.isArray(d.chosen)||d.chosen.some(v=>typeof v!=='string')||d.chosen.length>3)throw Error('方向盘点记录不正确');for(const [k,v] of Object.entries(d.profile)){if(!['skills','mode','time','budget','urgency','experiences','contacts','limits'].includes(k))throw Error('方向盘点字段不正确');if(k==='skills'){if(!Array.isArray(v)||v.some(x=>typeof x!=='string'))throw Error('技能记录不正确')}else if(typeof v!=='string')throw Error('盘点字段不正确')}result.direction={profile:d.profile,chosen:d.chosen,notes:typeof d.notes==='string'?d.notes:''}}
 for(const [id,node] of Object.entries(value.nodes)){
  if(!/^(?:[1-9]|1[0-9]|2[0-7])$/.test(id)||!node||typeof node!=='object')throw Error('节点记录不正确');
  if(!['draft','done','skipped'].includes(node.status))throw Error('节点状态不正确');
  if(!node.fields||typeof node.fields!=='object'||Array.isArray(node.fields)||!Array.isArray(node.checks)||node.checks.some(v=>typeof v!=='boolean'))throw Error('填写记录不正确');
  if(Object.entries(node.fields).some(([k,v])=>!/^field[1-9]\d*$/.test(k)||typeof v!=='string'))throw Error('填写字段不正确');
  if(node.status==='skipped'&&!(typeof node.reason==='string'&&node.reason.trim()))throw Error('跳过节点需要原因');
  result.nodes[id]={status:node.status,fields:{...node.fields},checks:[...node.checks],reason:typeof node.reason==='string'?node.reason:'',updatedAt:typeof node.updatedAt==='string'?node.updatedAt:null};
 }
 result.lastNode=Number.isInteger(value.lastNode)&&value.lastNode>=1&&value.lastNode<=27?value.lastNode:null;
 result.updatedAt=typeof value.updatedAt==='string'?value.updatedAt:null;return result;
}
function load(storage){try{const raw=storage.getItem(KEY);return {data:raw?validate(JSON.parse(raw)):blank(),error:null}}catch(error){return {data:blank(),error:'无法读取原有进度，请先导出当前记录或导入备份。不会覆盖旧记录。'}}}
function save(storage,value){const data=validate(value);storage.setItem(KEY,JSON.stringify(data));return data}
function canComplete(node,fields,checks){return node.fields.every(f=>typeof fields[f.key]==='string'&&fields[f.key].trim())&&node.checks.every((_,i)=>checks[i]===true)}
const api={KEY,blank,validate,load,save,canComplete};root.RouteState=api;if(typeof module!=='undefined')module.exports=api;
})(typeof globalThis!=='undefined'?globalThis:window);
