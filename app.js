const API=window.LECTURELENS_API_BASE ?? ((location.hostname==='127.0.0.1'||location.hostname==='localhost')?'http://127.0.0.1:8000':'');
let token=localStorage.getItem('lltoken'),me=null,tab='login',cid=null,lastLecture=null,pipelineDraft=null,demoModeSelected=false;
const $=s=>document.querySelector(s), hdr=()=>({'Content-Type':'application/json',...(token?{Authorization:'Bearer '+token}:{})});
const DEMO_KEY='lecturelens_browser_demo_v1';
const demoRead=()=>{try{return JSON.parse(localStorage.getItem(DEMO_KEY))||{users:[],classes:[],lectures:[],quizzes:[],enrollments:[]}}catch{return {users:[],classes:[],lectures:[],quizzes:[],enrollments:[]}}};
const demoWrite=d=>localStorage.setItem(DEMO_KEY,JSON.stringify(d));
const isDemo=()=>!!(token&&token.startsWith('ll-demo:'));
async function demoApi(p,o={}){
 const d=demoRead(),method=o.method||'GET'; let body={};try{body=o.body?JSON.parse(o.body):{}}catch{}
 const email=decodeURIComponent((token||'').slice(8)); const current=d.users.find(u=>u.email===email);
 if(p==='/api/auth/register'&&method==='POST'){
  if(d.users.some(u=>u.email===String(body.email||'').toLowerCase()))throw Error('This demo email is already registered. Sign in instead.');
  const u={id:d.users.length+1,name:String(body.name||'').trim(),email:String(body.email||'').toLowerCase(),password:String(body.password||''),role:body.role};
  if(u.name.length<2||u.password.length<10||!['teacher','student'].includes(u.role))throw Error('Enter a name, valid role and password (at least 10 characters).');
  d.users.push(u);demoWrite(d);token='ll-demo:'+encodeURIComponent(u.email);localStorage.setItem('lltoken',token);return {token,user:{id:u.id,name:u.name,role:u.role}};
 }
 if(p==='/api/auth/login'&&method==='POST'){
  const u=d.users.find(x=>x.email===String(body.email||'').toLowerCase()&&x.password===String(body.password||''));if(!u)throw Error('Demo account not found or password incorrect. Register in Browser Demo first.');
  token='ll-demo:'+encodeURIComponent(u.email);localStorage.setItem('lltoken',token);return {token,user:{id:u.id,name:u.name,role:u.role}};
 }
 if(!current)throw Error('Demo session not found. Please sign in again.');
 if(p==='/api/me')return {id:current.id,name:current.name,email:current.email,role:current.role};
 if(p==='/api/classes'&&method==='POST'){
  if(current.role!=='teacher')throw Error('Only teachers can create a class.');
  const c={id:Date.now(),teacher_id:current.id,name:String(body.name||''),subject:String(body.subject||''),code:Math.random().toString(36).slice(2,10).toUpperCase()};d.classes.push(c);demoWrite(d);return {id:c.id,join_code:c.code};
 }
 if(p==='/api/classes/join'&&method==='POST'){
  if(current.role!=='student')throw Error('Only students can join a class.');const c=d.classes.find(x=>x.code===String(body.code||'').toUpperCase());if(!c)throw Error('Class code not found in this browser.');if(!d.enrollments.some(x=>x.class_id===c.id&&x.student_id===current.id))d.enrollments.push({class_id:c.id,student_id:current.id});demoWrite(d);return {joined:true};
 }
 if(p==='/api/classes')return current.role==='teacher'?d.classes.filter(x=>x.teacher_id===current.id):d.classes.filter(x=>d.enrollments.some(e=>e.class_id===x.id&&e.student_id===current.id)).map(({id,name,subject})=>({id,name,subject}));
 let m=p.match(/^\/api\/classes\/(\d+)\/(lectures|quizzes)$/);if(m){const classId=Number(m[1]),kind=m[2];return (kind==='lectures'?d.lectures:d.quizzes).filter(x=>x.class_id===classId)}
 m=p.match(/^\/api\/classes\/(\d+)\/(lectures|quizzes)$/);if(m&&method==='POST')return {};
 throw Error('This feature needs Server Mode. Browser Demo currently supports registration, sign-in, class creation and joining.');
}
async function api(p,o={}){
 if(isDemo()||demoModeSelected)return demoApi(p,o);
 try{let r=await fetch(API+p,{...o,headers:{...hdr(),...(o.headers||{})}}),d={};try{d=await r.json()}catch{}if(!r.ok)throw Error(d.detail||'Request failed');return d}
 catch(e){if(e instanceof TypeError)throw Error('Backend unavailable. Select “Use browser-only demo mode” to register without Python.');throw e}
}
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function say(id,t){$(id).textContent=t}
document.querySelectorAll('[data-tab]').forEach(b=>b.onclick=()=>{tab=b.dataset.tab;document.querySelectorAll('[data-tab]').forEach(x=>x.classList.toggle('active',x===b));$('#namelabel').hidden=tab!=='register';$('#rolelabel').hidden=tab!=='register'});
$('#demoMode').onclick=()=>{demoModeSelected=true;localStorage.removeItem('lltoken');token=null;$('#modehint').textContent='Browser Demo selected. Demo accounts and classes stay in this browser only; do not use real passwords or personal data.';$('#authmsg').textContent='Browser Demo is ready. Choose Register to create a demo account.';};
$('#authform').onsubmit=async e=>{e.preventDefault();try{let x=Object.fromEntries(new FormData(e.target)),d=await api('/api/auth/'+(tab==='login'?'login':'register'),{method:'POST',body:JSON.stringify(x)});token=d.token;localStorage.setItem('lltoken',token);await boot()}catch(x){say('#authmsg',x.message)}};
$('#classform').onsubmit=async e=>{e.preventDefault();try{let d=await api('/api/classes',{method:'POST',body:JSON.stringify(Object.fromEntries(new FormData(e.target)))});say('#appmsg','Class created. Join code: '+d.join_code);loadClasses()}catch(x){say('#appmsg',x.message)}};
$('#joinform').onsubmit=async e=>{e.preventDefault();try{await api('/api/classes/join',{method:'POST',body:JSON.stringify(Object.fromEntries(new FormData(e.target)))});loadClasses()}catch(x){say('#appmsg',x.message)}};
function show(){ if(isDemo() && typeof window.renderRoleDashboard==='function'){ window.renderRoleDashboard(me); return; } $('#auth').hidden=true;$('#app').hidden=false;$('#hello').textContent='Welcome, '+me.name+(isDemo()?' · Browser Demo':'');$('#teacherbox').hidden=me.role!=='teacher';$('#studentbox').hidden=me.role!=='student';$('#userbar').innerHTML='<button id="logout">Sign out</button>';$('#logout').onclick=()=>{localStorage.removeItem('lltoken');token=null;location.reload()};loadClasses()}
async function boot(){try{me=await api('/api/me');show()}catch{$('#auth').hidden=false;$('#app').hidden=true}}
async function loadClasses(){try{let rows=await api('/api/classes');$('#classes').innerHTML=rows.map(c=>`<article class="card"><h3>${esc(c.name)}</h3><p>${esc(c.subject)}</p>${c.code?`<p>Join code: <b>${esc(c.code)}</b></p>`:''}<button data-c="${c.id}">Open class</button></article>`).join('')||'<p>No classes yet.</p>';document.querySelectorAll('[data-c]').forEach(b=>b.onclick=()=>openClass(+b.dataset.c))}catch(e){say('#appmsg',e.message)}}
async function openClass(id){cid=id;let w=$('#workspace');w.hidden=false;try{let [ls,qs]=await Promise.all([api(`/api/classes/${id}/lectures`),api(`/api/classes/${id}/quizzes`)]);w.innerHTML=`<h2>Class workspace</h2><h3>Lectures</h3>${ls.map(l=>`<div class="result">${esc(l.title)} · ${l.language}</div>`).join('')||'<p>No lectures yet.</p>'}<h3>Quizzes</h3>${qs.map(q=>`<div class="result">${esc(q.title)} <button data-q="${q.id}">Open</button></div>`).join('')||'<p>No quizzes yet.</p>'}${me.role==='teacher'?teacherUI():''}`;document.querySelectorAll('[data-q]').forEach(b=>b.onclick=()=>takeQuiz(+b.dataset.q));if(me.role==='teacher')wireTeacher()}catch(e){w.textContent=e.message}}
function teacherUI(){return `<div class="pipeline-card"><div class="eyebrow">NEW · END-TO-END WORKFLOW</div><h2>Build a quiz from lecture audio</h2><p>Upload a recording, add learning objectives, then review the transcript, coverage report and AI-generated MCQs before publishing.</p><form id="pipelineform"><label>Lesson title<input name="title" required minlength="2" maxlength="160" placeholder="e.g. Introduction to the Cell"></label><label>Learning objectives <span class="muted">(one per line)</span><textarea name="objectives" required placeholder="শিক্ষার্থীরা কোষের গঠন ব্যাখ্যা করতে পারবে&#10;শিক্ষার্থীরা অঙ্গাণুর কাজ শনাক্ত করতে পারবে"></textarea></label><label>Lecture audio<input name="audio" type="file" accept="audio/mpeg,audio/mp4,audio/wav,audio/webm,audio/ogg,audio/x-wav,audio/m4a" required></label><label>Lecture language<select name="language"><option value="">Auto-detect</option><option value="bn">বাংলা</option><option value="en">English</option></select></label><button class="primary" id="runpipeline">Analyse audio & create quiz draft</button></form><div class="pipeline-progress" id="pipelineprogress" hidden><span class="spinner"></span><span id="pipelinestatus">Preparing your lecture…</span></div><div id="pipelineerror" class="error" role="status"></div><div id="pipelineresult"></div></div><div class="section"><h3>Manual workflow</h3><p class="muted">You can also enter a transcript manually using the tools below.</p><h3>1. Lecture content</h3><form id="lecture"><label>Title<input name="title" required></label><label>Learning objectives (one per line)<textarea name="objectives" required></textarea></label><label>Transcript<textarea id="transcript" name="transcript" required minlength="20"></textarea></label><label>Audio upload<input id="audio" type="file" accept="audio/*"></label><button type="button" id="transcribe">Transcribe audio</button><p id="audiomsg"></p><label>Language<select name="language_override"><option value="">Auto-detect</option><option value="bn">বাংলা</option><option value="en">English</option></select></label><button class="primary">Save lecture</button></form><p id="savemsg"></p></div><div class="section"><h3>2. AI lecture coverage report</h3><button class="primary" id="analyse">Analyse objectives</button><div id="report"></div></div><div class="section"><h3>3. Generate 10 MCQs</h3><button class="primary" id="generate">Generate MCQ draft</button><div id="draft"></div></div><div class="section"><h3>4. Class analytics</h3><button id="analytics">Load aggregate results</button><div id="analyticsout"></div></div>`}
function lecturePayload(){let f=Object.fromEntries(new FormData($('#lecture')));f.objectives=(f.objectives||'').split('\n').map(x=>x.trim()).filter(Boolean);if(!f.language_override)delete f.language_override;return f}

function wirePipeline(){
 const form=$('#pipelineform'); if(!form)return;
 form.onsubmit=async e=>{
  e.preventDefault(); pipelineDraft=null; $('#pipelineresult').innerHTML=''; $('#pipelineerror').textContent='';
  const data=new FormData(form),file=data.get('audio'),title=String(data.get('title')||'').trim();
  const objectives=String(data.get('objectives')||'').split('\n').map(x=>x.trim()).filter(Boolean);
  if(!file||!file.size){$('#pipelineerror').textContent='Please choose an audio recording.';return}
  if(!objectives.length){$('#pipelineerror').textContent='Add at least one learning objective.';return}
  if(file.size>20*1024*1024){$('#pipelineerror').textContent='Audio must be 20 MB or smaller.';return}
  const fd=new FormData();fd.append('file',file);fd.append('title',title);fd.append('objectives_json',JSON.stringify(objectives));if(data.get('language'))fd.append('language_override',data.get('language'));
  $('#pipelineprogress').hidden=false;$('#runpipeline').disabled=true;$('#pipelinestatus').textContent='Transcribing audio, checking objectives and drafting MCQs…';
  try{
   const r=await fetch(API+'/api/lecture/pipeline',{method:'POST',headers:{Authorization:'Bearer '+token},body:fd});let d={};try{d=await r.json()}catch{}if(!r.ok)throw Error(d.detail||'Pipeline request failed.');
   pipelineDraft={...d,title,objectives};
   renderPipelineDraft();
  }catch(err){$('#pipelineerror').textContent=err.message+' Check your connection and AI/STT configuration, then try again.'}
  finally{$('#pipelineprogress').hidden=true;$('#runpipeline').disabled=false}
 };
}
function renderPipelineDraft(){
 const d=pipelineDraft,root=$('#pipelineresult'); if(!d)return;
 root.innerHTML=`<div class="pipeline-success"><b>Draft ready for teacher review</b><span>${d.language==='bn'?'বাংলা':'English'} · ${d.questions.length} MCQs · Not published</span></div>
 <div class="review-block"><h3>1. Transcript</h3><p class="muted">Check names, terms and punctuation against the original recording.</p><textarea id="reviewtranscript" rows="8">${esc(d.transcript)}</textarea><p class="muted">Correct transcription mistakes before saving.</p></div>
 <div class="review-block"><h3>2. Objective coverage</h3>${d.coverage.map(x=>`<div class="result"><b>${esc(x.objective)}</b><p><span class="badge">${esc(x.status)}</span> · ${Math.round(x.confidence*100)}% confidence</p><p>${esc(x.evidence||'No verified excerpt supplied.')}</p></div>`).join('')}<p class="muted">${esc(d.coverage_limitation)}</p></div>
 <div class="review-block"><h3>3. MCQ review · ${d.questions.length} questions</h3>${d.questions.map((q,i)=>`<div class="question"><b>${i+1}. ${esc(q.question)}</b>${q.options.map((o,j)=>`<p>${String.fromCharCode(65+j)}. ${esc(o)} ${j===q.correct_option_index?'✓':''}</p>`).join('')}<p class="muted">Answer: ${String.fromCharCode(65+q.correct_option_index)} · ${esc(q.explanation)}</p><p class="muted">Objective: ${esc(q.objective)} · ${esc(q.difficulty)}</p></div>`).join('')}</div>
 <div class="review-actions"><p class="muted">AI output can contain mistakes. Compare it with the recording and correct any issue before publishing. This draft is not saved or visible to students yet.</p><button class="primary" id="savepipeline">Save reviewed lecture & publish quiz</button><button id="discardpipeline">Discard draft</button><p id="pipelinefinalstatus" role="status"></p></div>`;
 $('#reviewtranscript').oninput=e=>{pipelineDraft.transcript=e.target.value;};
 $('#discardpipeline').onclick=()=>{pipelineDraft=null;root.innerHTML='';};
 $('#savepipeline').onclick=async()=>{
  const btn=$('#savepipeline');btn.disabled=true;$('#pipelinefinalstatus').textContent='Saving lecture…';
  try{
   const lecture=await api(`/api/classes/${cid}/lectures`,{method:'POST',body:JSON.stringify({title:d.title,objectives:d.objectives,transcript:d.transcript,language_override:d.language})});
   lastLecture=lecture.id;$('#pipelinefinalstatus').textContent='Lecture saved. Publishing approved quiz…';
   const pub=await api(`/api/classes/${cid}/quizzes`,{method:'POST',body:JSON.stringify({lecture_id:lecture.id,questions:d.questions,language:d.language})});
   $('#pipelinefinalstatus').textContent=`Published successfully. Quiz ID: ${pub.quiz_id}`;btn.textContent='Published';$('#discardpipeline').disabled=true;loadClasses();
  }catch(err){$('#pipelinefinalstatus').textContent='Could not complete: '+err.message+'. If the lecture was saved, check the class quiz list before retrying.';btn.disabled=false}
 };
}

function wireTeacher(){
wirePipeline();
$('#transcribe').onclick=async()=>{let f=$('#audio').files[0];if(!f){say('#audiomsg','Choose an audio file.');return}let fd=new FormData();fd.append('file',f);say('#audiomsg','Transcribing…');try{let r=await fetch(API+'/api/audio/transcribe',{method:'POST',headers:{Authorization:'Bearer '+token},body:fd}),d=await r.json();if(!r.ok)throw Error(d.detail);$('#transcript').value=d.transcript;say('#audiomsg','Transcript ready. Review it carefully before saving.')}catch(e){say('#audiomsg',e.message)}};
$('#lecture').onsubmit=async e=>{e.preventDefault();try{let d=await api(`/api/classes/${cid}/lectures`,{method:'POST',body:JSON.stringify(lecturePayload())});lastLecture=d.id;say('#savemsg','Lecture saved. Detected language: '+d.language);openClass(cid)}catch(x){say('#savemsg',x.message)}};
$('#analyse').onclick=async()=>{try{let f=lecturePayload();let d=await api('/api/lecture/analyze',{method:'POST',body:JSON.stringify(f)});$('#report').innerHTML=d.results.map(r=>`<div class="result"><b>${esc(r.objective)}</b><p><span class="badge">${esc(r.status)}</span> · Confidence ${Math.round(r.confidence*100)}%</p><p>${esc(r.evidence)}</p></div>`).join('')+`<p class="muted">${esc(d.limitation)}</p>`}catch(e){$('#report').textContent=e.message}};
$('#generate').onclick=async()=>{try{let d=await api('/api/assessment/draft',{method:'POST',body:JSON.stringify(lecturePayload())});window.draftData=d;$('#draft').innerHTML=d.questions.map((q,i)=>`<div class="question"><b>${i+1}. ${esc(q.question)}</b>${q.options.map((o,j)=>`<p>${String.fromCharCode(65+j)}. ${esc(o)}</p>`).join('')}<p class="muted">Answer: ${String.fromCharCode(65+q.correct_option_index)} — ${esc(q.explanation)}</p></div>`).join('')+'<button class="primary" id="publish">Approve and publish</button>';$('#publish').onclick=async()=>{try{let lid=lastLecture;if(!lid){let ls=await api(`/api/classes/${cid}/lectures`);if(!ls.length)throw Error('Save this lecture first.');lid=ls[0].id}await api(`/api/classes/${cid}/quizzes`,{method:'POST',body:JSON.stringify({lecture_id:lid,questions:d.questions,language:d.language})});say('#draft','Quiz published for enrolled students.');openClass(cid)}catch(e){say('#draft',e.message)}}}catch(e){say('#draft',e.message)}};
$('#analytics').onclick=async()=>{try{let d=await api(`/api/classes/${cid}/analytics`);$('#analyticsout').innerHTML=d.map(x=>`<div class="result">${esc(x.title)} · ${x.submissions} submissions · ${x.average_percent??'—'}% average</div>`).join('')||'<p>No attempts yet.</p>'}catch(e){say('#analyticsout',e.message)}}
}
async function takeQuiz(id){let w=$('#workspace');try{let d=await api('/api/quizzes/'+id);if(me.role==='student'){w.innerHTML='<h2>Quiz</h2><form id="attempt">'+d.questions.map((q,i)=>`<div class="question"><b>${i+1}. ${esc(q.question)}</b>${q.options.map((o,j)=>`<label><input style="display:inline;width:auto" type="radio" name="q${i}" value="${j}" required> ${esc(o)}</label>`).join('')}</div>`).join('')+'<button class="primary">Submit answers</button></form><p id="result"></p>';$('#attempt').onsubmit=async e=>{e.preventDefault();let fd=new FormData(e.target),answers=d.questions.map((q,i)=>+fd.get('q'+i));try{let r=await api(`/api/quizzes/${id}/submit`,{method:'POST',body:JSON.stringify({answers})});say('#result',`Your private result: ${r.score}/${r.total}`)}catch(x){say('#result',x.message)}}}else{w.innerHTML='<h2>Teacher preview</h2>'+d.questions.map(q=>`<div class="question">${esc(q.question)}</div>`).join('')}}catch(e){w.textContent=e.message}}
boot();
