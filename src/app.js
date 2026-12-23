const wave=document.getElementById('wave');
for(let i=0;i<28;i++){const b=document.createElement('i');b.style.animationDelay=(i*0.05)+'s';wave.appendChild(b)}
let sec=0,timer=null,recording=false,paused=false,marks=0;
const fmt=s=>String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0');
const recBtn=document.getElementById('recBtn'),recLabel=document.getElementById('recLabel'),
      recHint=document.getElementById('recHint'),recDot=document.getElementById('recDot'),
      markBtn=document.getElementById('markBtn'),pauseBtn=document.getElementById('pauseBtn');

function toast(msg){const t=document.getElementById('toast');t.textContent=msg;t.classList.add('show');clearTimeout(t._t);t._t=setTimeout(()=>t.classList.remove('show'),2200)}
function switchTab(el){document.querySelectorAll('.tab').forEach(t=>t.classList.remove('active'));el.classList.add('active');
  document.querySelectorAll('.page').forEach(p=>p.classList.remove('active'));document.getElementById('p-'+el.dataset.p).classList.add('active');
  const titles={record:['课堂速记','数据结构 · 第5讲'],notes:['智能笔记','AI 已结构化'],qa:['知识库问答','带出处溯源']};
  document.getElementById('barTitle').textContent=titles[el.dataset.p][0];document.getElementById('barSub').textContent=titles[el.dataset.p][1];}

recBtn.onclick=()=>{
  if(!recording){
    recording=true;paused=false;sec=0;marks=0;document.getElementById('timer').textContent='00:00';
    recBtn.classList.add('stop');recBtn.textContent='■';wave.classList.add('on');
    recDot.style.display='inline-block';recLabel.textContent='正在录音';recHint.textContent='点击停止并完成 AI 整理';
    markBtn.disabled=false;pauseBtn.disabled=false;pauseBtn.textContent='⏸ 暂停';
    timer=setInterval(()=>{if(!paused){sec++;document.getElementById('timer').textContent=fmt(sec)}},1000);
  }else{
    clearInterval(timer);recording=false;wave.classList.remove('on');recDot.style.display='none';
    markBtn.disabled=true;pauseBtn.disabled=true;recBtn.classList.remove('stop');recBtn.textContent='●';
    runAI();
  }
};
markBtn.onclick=()=>{marks++;toast('已标记重点 · 第 '+marks+' 处（'+fmt(sec)+'）')};
pauseBtn.onclick=()=>{paused=!paused;pauseBtn.textContent=paused?'▶ 继续':'⏸ 暂停';
  recLabel.textContent=paused?'已暂停':'正在录音';wave.classList.toggle('on',!paused)};

function runAI(){
  const ov=document.getElementById('overlay'),bar=document.getElementById('ovBar');
  const steps=['语音转写中…','抽取知识点与例题…','生成结构化笔记与复习卡片…'];
  ov.classList.add('show');bar.style.width='0%';let p=0;
  const iv=setInterval(()=>{p+=12;bar.style.width=Math.min(p,100)+'%';
    document.getElementById('ovTitle').textContent=steps[Math.min(Math.floor(p/35),2)];
    if(p>=100){clearInterval(iv);setTimeout(()=>{ov.classList.remove('show');
      document.querySelector('.tab[data-p="notes"]').click();
      toast('笔记已生成'+(marks?' · 含 '+marks+' 处重点标记':''))},350)}},220);
}

const QA={
  '枢纽':['推荐"三数取中法"：取首、中、尾三个元素的中位数作为枢纽，可避免有序数组退化为 O(n²)。','来源：第5讲 12:30 / 课件P18'],
  '稳定':['快速排序是<b>不稳定</b>的排序：分区过程中相等元素可能跨越彼此，改变相对次序。若需稳定排序可选归并排序。','来源：第5讲 08:15 / 课件P11'],
  '最坏':['最坏情况时间复杂度为 O(n²)，发生在每次划分都极不平衡（如已排序数组取首元素为枢纽）时。','来源：第5讲 15:40 / 课件P21'],
};
function ask(preset){
  const inp=document.getElementById('qaText');const q=preset||inp.value.trim();if(!q)return;inp.value='';
  const box=document.getElementById('chatBox');
  box.insertAdjacentHTML('beforeend','<div class="msg user"><div class="bubble">'+q+'</div></div>');
  let ans=['我在本班课堂笔记中没有直接找到该问题的答案，建议换个关键词，或请学委补充相关资料。','来源：知识库检索无匹配'];
  for(const k in QA){if(q.includes(k)){ans=QA[k];break}}
  box.insertAdjacentHTML('beforeend','<div class="msg ai"><div class="bubble">'+ans[0]+'<br><span class="cite">'+ans[1]+'</span></div></div>');
  box.parentElement.scrollTop=box.parentElement.scrollHeight;
  setTimeout(()=>{box.parentElement.scrollTop=box.scrollHeight},50);
}
