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
import {data} from './data.js';
const q=s=>document.querySelector(s);
const languages=['zh-Hant','en','ja','ko'];
const picker=$('language');
const is3D=Boolean($('sky'));
const switchLink=$('editionLink');

for(const el of all('.git,.brand,h1,#commands,.section>small')) el.lang='en';
let locale=0;
const node=(tag,text='')=>Object.assign(document.createElement(tag),{textContent:text});
const labels=[];
function label(el,words,attr){
  labels.push(()=>attr?el.setAttribute(attr,words[locale]):el.textContent=words[locale]);
}
// All translations share one grid cell. Hidden variants still reserve their size.
function block(el,words){
  el.classList.add('trans');
  el.replaceChildren(...words.map((word,i)=>{
    const span=node('span',word);
    span.lang=languages[i];
    span.classList.toggle('selected',i===locale);
    return span;
  }));
  return el;
}
function translate(selector,...words){
  const el=q(selector);
  block(el,[el.textContent,...words]);
}
function apply(code){
  locale=Math.max(0,languages.indexOf(code));
  picker.value=document.documentElement.lang=languages[locale];
  for(const el of all('.trans>span')) el.classList.toggle('selected',el.lang===picker.value);
  if(switchLink) switchLink.href='./?lang='+picker.value;
  labels.forEach(fn=>fn());
  document.title='World Formula · '+scenes[0][0][locale];
  track();
}
picker.onchange=()=>{
  schedule();
  apply(picker.value);
  const url=new URL(location.href);
  if(url.searchParams.has('lang')){
    url.searchParams.set('lang',picker.value);
    history.replaceState(history.state,'',url);
  }
  try{localStorage.setItem('wf-language',picker.value)}catch{}
};
const start=['快速開始','Get started','はじめに','시작하기'];
const library=['原理庫','Principles','原理集','원리 모음'];
const lab=['推演實驗室','Lab','実験室','실험실'];
const notes=['研究紀錄','Research','研究記録','연구 기록'];
const world=['世界公式','World Formula','世界の公式','세계 공식'];
const nav=[['首頁','Home','ホーム','홈'],library,lab,notes,start];
all('nav a').forEach((a,i)=>label(a,nav[i]));
const badge=node('span'),cta=node('span');
q('.eyebrow').childNodes[1].replaceWith(badge);
q('.secondary').lastChild.replaceWith(cta);
label(badge,world);
label(cta,start);
label(q('footer a:last-child'),['回到頂端 ↑','Back to top ↑','トップへ ↑','맨 위로 ↑']);
for(const [el,words] of [
  [picker,['語言','Language','言語','언어']],
  [$('menu'),['選單','Menu','メニュー','메뉴']],
  [$('prev'),['上一幕','Previous scene','前のシーン','이전 장면']],
  [$('next'),['下一幕','Next scene','次のシーン','다음 장면']],
  [q('.scroll'),library],[q('.git'),Array(4).fill('GitHub')]
]) label(el,words,'aria-label');
const scenes=[
  [[$('headline').textContent,'Explore the world. Find patterns. Forecast change.','世界を探り、法則を見つけ、未来を読む。','세상을 탐구하고 원리를 찾아 미래를 예측하세요.'],
   ['與 AI 一起，從人類累積的知識與經驗中，\n找出解釋世界的底層原理。','Work with AI to uncover the principles behind\nwhat people have learned through experience.','人類が積み重ねた知識と経験から、\n世界を動かす原理を AI と一緒に探ろう。','인류가 쌓아 온 지식과 경험에서\n세상을 움직이는 원리를 AI와 함께 찾아보세요.'],
   ['探索原理庫','Explore rules','原理を探す','원리 탐색'],'#library'],
  [['從數百次觀察，找出一條可驗證的規律。','Turn hundreds of observations into one testable rule.','数百の観察から、検証できる法則を一つ探す。','수백 건의 관찰에서 검증할 수 있는 규칙을 찾아보세요.'],
   ['讀取真實案例，讓 AI 提出假設。\n用沒見過的資料，檢驗它能走多遠。','Let AI form a hypothesis from real cases.\nTest it on data it has never seen.','実例から AI が立てた仮説を、\n未知のデータで検証しよう。','실제 사례에서 AI가 세운 가설을\n처음 보는 데이터로 검증하세요.'],notes,'#research'],
  [['改變一個條件，未來會有什麼不同？','Change one condition. What happens next?','条件を一つ変えると、未来はどう変わる？','조건 하나를 바꾸면 미래는 어떻게 달라질까요?'],
   ['讓規律做出預測，將答案記入帳本。\n等結果揭曉，再用誤差修正理解。','Log a forecast based on a rule.\nUse the error to refine your understanding.','法則から導いた予測を記録し、\n結果とのずれを基に考えを改めよう。','규칙에 따른 예측을 기록하고\n실제 결과와의 차이로 이해를 다듬으세요.'],lab,'#lab']
];
const stepNames=[world,notes,lab];
if(is3D){
  stepNames.unshift(['地球','Earth','地球','지구']);
  scenes.splice(1,0,[
    ['人與 AI，能一起發現什麼？','What can we discover together with AI?','人と AI は一緒に何を発見できるか？','사람과 AI는 함께 무엇을 발견할 수 있을까요?'],
    ['給 AI 一個問題，從真實案例開始探索。\n把每一輪發現留給下一次研究。','Give AI a question to explore through real cases.\nSave each discovery for the next round.','実例を手がかりに、AI と問いを探ろう。\n発見を記録し、次の研究につなげよう。','실제 사례를 바탕으로 AI와 질문을 탐구하세요.\n발견한 내용을 기록해 다음 연구에 활용하세요.'],
    start,'#start'
  ]);
}
const slides=all('#art img');
let index=0;
const reducedMotion=matchMedia('(prefers-reduced-motion: reduce)');
if(is3D) reducedMotion.addEventListener('change',render);
let pauseEarth=()=>{};
function render(){
  const earth=is3D && index===0;
  slides.forEach((img,i)=>img.classList.toggle('active',i+Number(is3D)===index));
  if(!is3D)return;
  $('sky').classList.toggle('inactive',!earth);
  q('.unsupported')?.toggleAttribute('hidden',!earth);
  pauseEarth(reducedMotion.matches || !earth);
}
labels.push(()=>q('#enter span').textContent=scenes[index][2][locale]);
const home=$('home');
let timer, touch, inView=false;
function schedule(){
  clearTimeout(timer);
  if(!is3D || !inView || document.hidden || reducedMotion.matches || touch ||
     home.querySelector(':focus-visible')) return;
  timer=setTimeout(()=>scene(index+1),8000);
}
if(is3D){
  new IntersectionObserver(([entry])=>{
    inView=entry.intersectionRatio>=0.25;
    schedule();
  },{threshold:0.25}).observe(home);
  document.addEventListener('visibilitychange',schedule);
  reducedMotion.addEventListener('change',schedule);
  home.addEventListener('focusin',schedule);
  home.addEventListener('focusout',()=>queueMicrotask(schedule));
  // Leave vertical scrolling and pinch zoom to the browser.
  home.addEventListener('touchstart',e=>{
    touch=e.touches.length===1 ? e.touches[0] : null;
    schedule();
  },{passive:true});
  home.addEventListener('touchcancel',()=>{touch=null; schedule()});
  home.addEventListener('touchend',e=>{
    const start=touch;
    touch=null;
    schedule();
    if(!start || e.touches.length)return;
    const end=e.changedTouches[0];
    const dx=end.clientX-start.clientX, dy=end.clientY-start.clientY;
    if(Math.abs(dx)<48 || Math.abs(dx)<1.5*Math.abs(dy))return;
    if(e.cancelable)e.preventDefault();
    scene(index+(dx<0?1:-1));
  },{passive:false});
}
function scene(n){
  const previous=index;
  index=(n+scenes.length)%scenes.length;
  const [title,body,,href]=scenes[index];
  block($('headline'),title);
  block($('intro'),body);
  $('enter').href=href;
  $('count').textContent='0'+(index+1);
  all('#steps button').forEach((b,i)=>{
    b.classList.toggle('on',i===index);
    b.setAttribute('aria-pressed',i===index);
  });
  apply(picker.value);
  render();
  if(is3D && previous!==index && !reducedMotion.matches){
    q('.lead').animate([{opacity:0},{opacity:1}],{duration:700,easing:'ease-out'});
  }
  schedule();
}
$('prev').onclick=()=>scene(index-1);
$('next').onclick=()=>scene(index+1);
all('#steps button').forEach((b,i)=>{
  b.onclick=()=>scene(i);
  label(b,stepNames[i],'aria-label');
});
block(q('#library h2'),library);
translate('#library p','Explore a field to see its proposed rule and how to test it. These are hypotheses.','分野を選んで、経験から得た仮説と検証指標を確認できます。','분야를 선택하면 경험에서 얻은 가설과 검증 지표를 볼 수 있습니다.');
function entry(target,tag,title,content,note){
  const details=node('details'), summary=node('summary'),p=node('p');
  summary.append(tag,title);
  p.append(block(node('strong'),content));
  if(note)p.append(block(node('span'),note));
  details.append(summary,p);
  target.append(details);
}
const columns=[node('div'),node('div')];
$('catalog').append(...columns);
data.candidates.forEach(({id,zh,en,ja:[j,f,m],ko:[k,g,t]},i)=>{
  entry(columns[i<Math.ceil(data.candidates.length/2)?0:1],node('small',id),
    block(node('span'),[zh[0],en[0],j,k]),[zh[1],en[1],f,g],
    ['衡量方式為'+zh[2]+'，可用於'+zh[3]+(id==='P01'?'。以雙方意願為前提，不舒服就停止。':''),
    en[2]+(id==='P01'?'. Proceed only with mutual consent. Stop at any discomfort.':''),m,t]);
});
block(q('#lab h2'),lab);
translate('#lab p','Move the slider to see when the prediction changes.','スライダーを動かして判断が変わる点を探そう。','슬라이더를 움직여 예측이 바뀌는 지점을 찾아보세요.');
label($('source'),['查閱研究資料 ↗','Study data ↗','研究データ ↗','연구 자료 ↗']);
const range=$('value');
function choose(button){
  const key=button.dataset.case;
  const baseball=key==='mlb-win';
  const {rule,holdout}=baseball?data.baseball:data.air;
  const [min,max,step,value,unit]=baseball?[30,70,.01,55,'%']:[60,100,1,80,'°F'];
  for(const b of all('.tabs button')){
    b.classList.toggle('on',b===button);
    b.setAttribute('aria-pressed',b===button);
  }
  Object.assign(range,{min,max,step,value});
  $('lo').textContent=min+unit;
  $('hi').textContent=max+unit;
  $('source').href='https://github.com/jaylooloomi/world-formula/blob/main/principles/studies/'+key+'.json';
  block($('feature'),baseball?['上季勝率','Last win rate','前季の勝率','지난 시즌 승률']:['當日最高溫','Daily high','最高気温','최고 기온']);
  const threshold=rule.threshold+unit, score=holdout.hits+' / '+holdout.n;
  const limits=baseball?
    ['歷史分類無法保證個別球隊的結果。','Historical patterns cannot guarantee team results.','過去の傾向は各チームの成績を保証しません。','과거 패턴은 개별 팀의 성적을 보장하지 않습니다.']:
    ['僅限 1973 年紐約的同日關聯，無法提前預報。','Same-day association in 1973 New York data only. No advance forecast.','1973 年のニューヨークの同日の関連のみ。事前予報はできません。','1973년 뉴욕의 당일 상관관계로 사전 예보는 불가능합니다.'];
  block($('note'),['門檻 '+threshold+'，留出測試命中 '+score+'。','Threshold '+threshold+'. Holdout hits '+score+'. ','閾値 '+threshold+'、検証用データでの正解数 '+score+'。','기준값 '+threshold+', 검증 데이터 정답 수 '+score+'. '].map((s,i)=>s+limits[i]));
  range.oninput=()=>{
    $('number').textContent=range.value+unit;
    const yes=(Number(range.value)>rule.threshold)===(rule.op==='>');
    block($('verdict'),baseball?
      (yes?['下一季勝場多於敗場','Winning season ahead','来季は勝ち越し','다음 시즌 승리 > 패배']:['下一季勝場不多於敗場','No winning season ahead','来季は勝ち越せない','다음 시즌 승리 ≤ 패배']):
      (yes?['同日臭氧高於 50 ppb','Ozone > 50 ppb today','同日のオゾン > 50 ppb','당일 오존 > 50 ppb']:['同日臭氧不高於 50 ppb','Ozone ≤ 50 ppb today','同日のオゾン ≤ 50 ppb','당일 오존 ≤ 50 ppb']));
  };
  range.oninput();
}
all('.tabs button').forEach((b,i)=>{
  label(b,i?['城市空氣品質','Air quality','大気質','대기질']:['職棒勝率','Baseball','プロ野球','프로 야구']);
  b.onclick=()=>choose(b);
});
choose(q('.tabs button'));
block(q('#research h2'),notes);
translate('#research h3','Can one rule improve AI forecasts?','法則を一つ与えると AI の予測は改善するか？','규칙 하나로 AI 예측이 더 정확해질까요?');
translate('#research p','We hid team names and years in 90 cases from 2019, 2022 and 2025. Could last season’s results predict a winning season?','2019、2022、2025 年の計 90 件でチーム名と年を伏せ、前季の成績から次のシーズンの勝ち越しを予測しました。','2019년, 2022년, 2025년의 90건에서 팀명과 연도를 가리고 지난 시즌 성적으로 다음 시즌 승리가 패배보다 많을지 예측했습니다.');
translate('#scores + p','AI with a rule got one more case right. Only three decisions differed, too few to establish a consistent gain.','法則を使うと正解が 1 件増えました。判断の違いは 3 件のみで、安定した改善を示すには不十分です。','규칙을 사용한 AI가 한 건 더 맞혔습니다. 판단이 다른 사례는 세 건뿐이라 꾸준한 개선을 입증하기 어렵습니다.');
label(q('#research a'),['完整實驗與逐題紀錄 ↗','Full results ↗','実験の詳細 ↗','전체 실험 기록 ↗']);
[['原生 AI','AI alone','AI のみ','기본 AI'],['AI ＋ 規律','AI + rule','AI ＋ 法則','AI + 규칙'],['純規則','Rule only','法則のみ','규칙만'],['沿用上季','Last season','前季と同じ','지난 시즌'],['猜多數類別','Majority class','多数派','다수 클래스']].forEach((words,i)=>{
  const {hits,total}=data.summary;
  const row=node('div');
  row.style.setProperty('--rate',100*hits[i]/total+'%');
  row.append(block(node('span'),words),node('i'),node('b',hits[i]+' / '+total));
  $('scores').append(row);
});
translate('#start h2','Start exploring','探索を始める','탐구 시작');
translate('#start p','Run these commands, then start a new Claude Code session in the project directory. Requires Git and Python 3.9 or later.','コマンドを実行後、プロジェクト内で新しい Claude Code セッションを開きます。Git と Python 3.9 以上が必要です。','명령을 실행한 후 프로젝트 폴더에서 새 Claude Code 세션을 시작하세요. Git과 Python 3.9 이상이 필요합니다.');
const guide=q('#start p a');
guide.parentElement.replaceChildren(block(node('span'),['選擇技能查看範例','Select a skill for an example','スキルを選んで例を表示','스킬을 선택해 예시 보기']),guide);
const guides=['README.zh-TW.md','README.md','README.ja.md','README.ko.md'];
label(guide,['快速開始指南 ↗','Quick start guide ↗','クイックスタートガイド ↗','빠른 시작 가이드 ↗']);
labels.push(()=>{
  guide.href='https://github.com/jaylooloomi/world-formula/blob/main/'+guides[locale]+'#quick-start';
  guide.hreflang=languages[locale];
});
for(const [cmd,title,examples] of [
 ['seed',['自主探索','Explore','探索','탐구'],['城市氣候 最多 3 輪','Urban climate, up to 3 rounds','都市気候 最大3回','도시 기후 최대 3회']],
 ['find-rules',['發現規律','Find rules','法則の発見','규칙 발견'],['城市空氣品質 --from-seed','Urban air quality --from-seed','都市の大気質 --from-seed','도시 대기질 --from-seed']],
 ['predict',['登記預測','Predict','予測','예측'],['mlb-win 下一季勝場是否多於敗場','mlb-win Will wins exceed losses next season?','mlb-win 来季は勝ち越せるか','mlb-win 다음 시즌 승리가 패배보다 많을까']],
 ['simulate',['比較情境','Simulate','比較','비교'],['mlb-win 比較勝率','mlb-win Compare win rates','mlb-win 勝率を比較','mlb-win 승률 비교'].map(x=>x+' 50%, 51.55%, 52%')],
 ['optimize',['反向求解','Optimize','最適化','최적화'],['mlb-win 目前勝率 50%，目標 1，預算 3，方案 52% 成本 2、56% 成本 4','mlb-win Current 50%, goal 1, budget 3. Options 52% cost 2, 56% cost 4','mlb-win 現在 50%、目標 1、予算 3、候補 52% 費用 2、56% 費用 4','mlb-win 현재 50%, 목표 1, 예산 3, 대안 52% 비용 2, 56% 비용 4']]
])entry($('skills'),block(node('small'),title),node('span','/'+cmd),examples.map(x=>'/'+cmd+' '+x));
let copyState=0;
labels.push(()=>$('copy').textContent=[['複製指令','Copy commands','コピー','명령 복사'],['已複製','Copied','コピー済み','복사 완료'],['請手動複製','Copy manually','手動でコピー','직접 복사']][copyState][locale]);
$('copy').onclick=async()=>{
  try{await navigator.clipboard.writeText($('commands').textContent);copyState=1}
  catch{window.getSelection().selectAllChildren($('commands'));copyState=2}
  apply(picker.value);
};
let code=new URLSearchParams(location.search).get('lang');
try{code ||= localStorage.getItem('wf-language')}catch{}
picker.value=code||'zh-Hant';
if(is3D) q('.lead').setAttribute('aria-live','off');
scene(0);
if(is3D) import('./space.js').then(({universe})=>{
  pauseEarth=universe($('sky'));
  render();
}).catch(error=>{
  console.error(error);
  const message=node('a');
  labels.push(()=>message.href='classic.html?lang='+picker.value);
  message.className='unsupported';
  $("home").append(message);
  label(message,['WebGL 2 無法使用，請切換原版','WebGL 2 unavailable. Choose Original.','WebGL 2 非対応。旧版をご利用ください。','WebGL 2 미지원. 기존 버전을 선택하세요.']);
  apply(picker.value);
  render();
});
