const $ = id => document.getElementById(id);
const all = selector => [...document.querySelectorAll(selector)];
const header = document.querySelector('header');
function menu(open) {
  header.classList.toggle('open', open);
  $('menu').setAttribute('aria-expanded', open);
  $('menu').textContent = open ? '×' : '☰';
}
$('menu').onclick = () => menu(!header.classList.contains('open'));
header.addEventListener('click', e => { if(e.target.closest('a')) menu(false); });
document.addEventListener('keydown', e => { if(e.key === 'Escape') menu(false); });
function track() {
  header.classList.toggle('dark', scrollY > 40);
  const current = all('main section').filter(s => s.getBoundingClientRect().top <= 120).pop();
  for(const a of all('nav a')) {
    if(a.hash === '#'+current?.id) a.setAttribute('aria-current','location');
    else a.removeAttribute('aria-current');
  }
}
window.addEventListener('scroll',track,{passive:true});
track();

const scenes = [
  [$('headline').textContent, $('intro').innerHTML,'探索原理庫','#library'],
  ['從數百次觀察，找出一條可驗證的規律。','讀取真實案例，讓 AI 提出假設。<br>用沒見過的資料，檢驗它能走多遠。','查看研究紀錄','#research'],
  ['改變一個條件，未來會有什麼不同？','讓規律做出預測，將答案記入帳本。<br>等結果揭曉，再用誤差修正理解。','進入實驗室','#lab']
];
let index = 0;
function scene(n) {
  index = (n+scenes.length)%scenes.length;
  const [title,description,label,href] = scenes[index];
  $('headline').textContent = title;
  $('intro').innerHTML = description;
  $('enter').firstChild.textContent = label;
  $('enter').href = href;
  $('count').textContent = '0'+(index+1);
  all('#art img').forEach((img,i)=>img.classList.toggle('active', i===index));
  all('#steps button').forEach((b,i)=>{
    b.classList.toggle('on',i===index);
    b.setAttribute('aria-pressed',i===index);
  });
}
$('prev').onclick = ()=>scene(index-1);
$('next').onclick = ()=>scene(index+1);
all('#steps button').forEach((b,i)=>b.onclick=()=>scene(i));
scene(0);

function node(tag,text) {
  const el=document.createElement(tag);
  el.textContent=text;
  return el;
}
function entry(target,title,tag,content,note) {
  const details=node('details','');
  const summary=node('summary',title);
  summary.prepend(node('small',tag));
  const p=node('p',note);
  p.prepend(node('strong',content));
  details.append(summary,p);
  target.append(details);
}
const repo='https://github.com/jaylooloomi/world-formula/blob/main/';
async function get(path) {
  const response=await fetch(path);
  if(!response.ok) throw new Error(path);
  return response;
}
function fallback(id,path){
  const a=node('a','無法讀取資料，前往 GitHub 查看 ↗');
  a.href=repo+path;
  $(id).replaceChildren(a);
}
const catalog='principles/candidates.json';
get(catalog).then(r=>r.json()).then(items=>{
  // Split by item count so opening a panel never moves entries across columns.
  const columns = [node('div',''), node('div','')];
  $('catalog').replaceChildren(...columns);
  const split = Math.ceil(items.length / 2);
  for(const [i,{id,zh:[name,formula,metric,use]}] of items.entries()){
    const boundary=id==='P01'?'。以雙方意願為前提，不舒服就停止。':'';
    entry(columns[i < split ? 0 : 1],name,id,formula,'衡量方式為'+metric+'，可用於'+use+boundary);
  }
}).catch(()=>fallback('catalog',catalog));

const cases={
  'mlb-win':['上季勝率',30,70,0.01,55,'%','下一季勝場多於敗場','下一季勝場不多於敗場','這是歷史分類規則，無法保證個別球隊的結果。'],
  'nyc-air-1973':['當日最高溫',60,100,1,80,'°F','同日臭氧高於 50 ppb','同日臭氧不高於 50 ppb','限 1973 年紐約樣本，僅描述同期關聯，無法提前預報。']
};
const range=$('value');
let selected='';
async function choose(key){
  selected=key;
  all('.tabs button').forEach(b=>{
    b.classList.toggle('on',b.dataset.case===key);
    b.setAttribute('aria-pressed',b.dataset.case===key);
  });
  const path='principles/studies/'+key+'.json';
  range.disabled=true;
  try{
    const {rule,holdout}=await (await get(path)).json();
    if(key!==selected) return;
    const [label,min,max,step,value,unit,yes,no,limit]=cases[key];
    $('feature').textContent=label;
    Object.assign(range,{min,max,step,value,disabled:false});
    $('lo').textContent=min+unit;
    $('hi').textContent=max+unit;
    $('note').textContent='規則門檻為 '+rule.threshold+unit+'，初次留出測試命中 '+holdout.hits+' / '+holdout.n+'。'+limit;
    $('source').href=repo+path;
    range.oninput=()=>{
      $('number').textContent=range.value+unit;
      const above=Number(range.value)>rule.threshold;
      $('verdict').textContent=(rule.op==='>'?above:!above)?yes:no;
    };
    range.oninput();
  }catch{
    if(key===selected) fallback('model',path);
  }
}
all('.tabs button').forEach(b=>b.onclick=()=>choose(b.dataset.case));
choose('mlb-win');

const file='research/forecast/scores.csv';
get(file).then(r=>r.text()).then(text=>{
  const rows=text.trim().split(/\r?\n/).slice(1).map(s=>s.split(','));
  ['原生 AI','AI ＋ 規律','純規則','沿用上季','猜多數類別'].forEach((label,i)=>{
    const hits=rows.filter(r=>r[3+i]===r[8]).length;
    const row=node('div','');
    row.style.setProperty('--rate',100*hits/rows.length+'%');
    row.append(node('span',label),node('i',''),node('b',hits+' / '+rows.length));
    $('scores').append(row);
  });
}).catch(()=>fallback('scores',file));

for(const [cmd,label,example] of [
  ['seed','自主探索','城市氣候 最多 3 輪'],
  ['find-rules','發現規律','城市空氣品質 --from-seed'],
  ['predict','登記預測','使用 mlb-win 預測下一季勝場是否多於敗場'],
  ['simulate','比較情境','mlb-win 比較勝率 50%、51.55%、52%'],
  ['optimize','反向求解','mlb-win 目前勝率 50%，目標 1，預算 3，方案 52% 成本 2、56% 成本 4']
]) entry($('skills'),'/'+cmd,label,'/'+cmd+' '+example,'');
$('copy').onclick=async()=>{
  try{
    await navigator.clipboard.writeText($('commands').textContent);
    $('copy').textContent='已複製';
  }catch{
    window.getSelection().selectAllChildren($('commands'));
    $('copy').textContent='請手動複製選取文字';
  }
};
