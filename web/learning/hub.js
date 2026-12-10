const translations={
en:{demo:'LOCAL DEMO · SYNTHETIC ACCOUNTS',hero:'Predict. Test. Explain.',intro:'Learn physics in public. Practise with your class. Show your reasoning before marking a skill as mastered.',library:'Library',classroom:'Classroom',browse:'Browse lessons',tryClass:'Try classroom',public:'OPEN LIBRARY',learning:'Watch, read, and practise',momentum:'Momentum and collisions',momentumBody:'Four structured problems. Follow a trolley collision, then explain why cushioning changes average force.',worksheet:'Open student worksheet',videoDraft:'The lesson video is not yet released. The worksheet is available in this demo; the teacher key is not public.',quantities:'Physical quantities and units',quantitiesBody:'Start with the chapter or browse published videos on Physics Ecosystem.',chapter:'Read chapter',private:'PRIVATE CLASSROOM',progress:'Track practice and mastery',separation:'Students submit their own evidence. Teachers review only their own class. Watching is not the same as mastery.',labelPersona:'Choose a demo account',enter:'Open demo account',exit:'Sign out',foot:'Creator Studio remains separate and local. Do not enter real student data in this demo.',check:'Record learning activity',evidence:'Evidence: one calculation or explanation (required for Practised)',save:'Save',submitted:'Progress saved.',review:'Teacher assessment',feedback:'Feedback',score:'Marks out of 27 (optional)',pending:'Awaiting review',revisit:'Needs practice',mastered:'Mastered',not_started:'Not started',studied:'Studied',practised:'Practised',key:'Teacher answer key',none:'No evidence submitted yet.',forbidden:'This record is not available to this account.',retry:'Could not complete the request. Check entries and sign in again if necessary.',teacher:'Teacher',student:'Student'},
id:{demo:'DEMO LOKAL · AKUN SINTETIS',hero:'Prediksi. Uji. Jelaskan.',intro:'Belajar fisika dari materi publik. Berlatih bersama kelas. Tunjukkan alasan sebelum suatu kemampuan dinilai dikuasai.',library:'Pustaka',classroom:'Kelas',browse:'Lihat pelajaran',tryClass:'Coba kelas',public:'PUSTAKA PUBLIK',learning:'Tonton, baca, dan berlatih',momentum:'Momentum dan tumbukan',momentumBody:'Empat soal terstruktur. Ikuti tumbukan troli, lalu jelaskan mengapa bantalan mengurangi gaya rata-rata.',worksheet:'Buka lembar kerja siswa',videoDraft:'Video belum dirilis. Lembar kerja tersedia di demo ini; kunci guru tidak terbuka untuk publik.',quantities:'Besaran dan satuan fisika',quantitiesBody:'Baca bab atau jelajahi video yang sudah tayang di Physics Ecosystem.',chapter:'Baca bab',private:'KELAS PRIVAT',progress:'Catat latihan dan penguasaan',separation:'Siswa mengirim bukti sendiri. Guru meninjau kelasnya saja. Menonton tidak sama dengan menguasai.',labelPersona:'Pilih akun demo',enter:'Buka akun demo',exit:'Keluar',foot:'Creator Studio tetap terpisah dan lokal. Jangan masukkan data siswa asli di demo ini.',check:'Catat aktivitas belajar',evidence:'Bukti: satu hitungan atau penjelasan (wajib untuk Sudah latihan)',save:'Simpan',submitted:'Progres tersimpan.',review:'Penilaian guru',feedback:'Umpan balik',score:'Markah dari 27 (opsional)',pending:'Menunggu tinjauan',revisit:'Perlu latihan',mastered:'Dikuasai',not_started:'Belum mulai',studied:'Sudah belajar',practised:'Sudah latihan',key:'Kunci jawaban guru',none:'Belum ada bukti belajar.',forbidden:'Akun ini tidak punya akses ke catatan tersebut.',retry:'Permintaan gagal. Periksa isian dan masuk kembali bila perlu.',teacher:'Guru',student:'Siswa'} };
let locale=localStorage.getItem('physics-hub-locale')==='id'?'id':'en', state=null;
const $=id=>document.getElementById(id);
const w=k=>translations[locale][k]||k;
function el(tag,s,cls){const n=document.createElement(tag);if(s!==undefined)n.textContent=s;if(cls)n.className=cls;return n;}
function link(txt,href,cls){const a=el('a',txt,cls);a.href=href;return a;}
function control(lab,input){const l=el('label');l.append(el('span',lab),input);return l;}
function select(entries,value){const s=el('select');for(const id of entries){const o=el('option',w(id));o.value=id;s.append(o)}s.value=value;return s;}
function textBox(v){const n=el('textarea');n.maxLength=600;n.value=v;return n;}
async function api(path,data){
 const opts=data===undefined?{}:{method:'POST',headers:{'content-type':'application/json','x-physics-hub':'1'},body:JSON.stringify(data)};
 const r=await fetch(path,opts);if(!r.ok)throw r.status;return r.status===204?null:r.json();
}
async function pull(){try{state=await api('/api/workspace')}catch(e){state=null;if(e!==401)throw e}draw();}
function notify(k){$('notice').textContent=w(k);}
async function act(fn,btn){
 btn.disabled=true;
 try{await fn();await pull();notify('submitted')}
 catch(e){notify(e===403||e===404?'forbidden':'retry')}
 finally{btn.disabled=false;}
}
function record(row,teacher){
 const a=el('article',undefined,'card record');
 a.append(el('h3',teacher?row.student_name:row.class_name),el('p',teacher?row.class_name:'Momentum and collisions','subtle'));
 const flags=el('div',undefined,'stats');flags.append(el('span',w(row.activity),'flag'),el('span',w(row.outcome),'flag'));
 if(row.score!==null)flags.append(el('span',row.score+' / 27','flag'));
 if(row.updated_at)flags.append(el('span',row.updated_at+' UTC','subtle'));
 a.append(flags);
 const panel=el('form',undefined,'form');
 const btn=el('button',w('save'),'primary');btn.type='submit';
 if(teacher){
  a.append(el('p',row.evidence||w('none'),'feedback'));
  const o=select(['pending','revisit','mastered'],row.outcome);
  const feedback=textBox(row.feedback);
  const n=el('input');n.type='number';n.min=0;n.max=27;n.step=1;n.value=row.score??'';
  panel.append(control(w('review'),o),control(w('score'),n),control(w('feedback'),feedback),btn);
  panel.addEventListener('submit',e=>{e.preventDefault();act(()=>api('/api/review/'+row.class_id+'/'+row.student_id,{outcome:o.value,feedback:feedback.value,score:n.value===''?null:Number(n.value)}),btn);});
 }else{
  if(row.feedback)a.append(el('p',row.feedback,'feedback'));
  const p=select(['studied','practised'],row.activity==='not_started'?'studied':row.activity);
  const evidence=textBox(row.evidence);
  panel.append(control(w('check'),p),control(w('evidence'),evidence),btn);
  panel.addEventListener('submit',e=>{e.preventDefault();act(()=>api('/api/check-in/'+row.class_id,{activity:p.value,evidence:evidence.value}),btn);});
 }
 a.append(panel);return a;
}
function draw(){
 document.documentElement.lang=locale;
 for(const n of document.querySelectorAll('[data-t]'))n.textContent=w(n.dataset.t);
 $('locale').textContent=locale==='en'?'Bahasa Indonesia':'English';
 const root=$('workspace');root.replaceChildren();$('exit').hidden=!state;
 if(!state)return;
 const teacher=state.user.role==='teacher';
 root.append(el('p',state.user.name+' · '+w(state.user.role),'who'));
 if(teacher)root.append(link(w('key'),'/api/teacher/momentum-key','quiet'));
 const shelf=el('div',undefined,'grid');for(const r of state.rows)shelf.append(record(r,teacher));root.append(shelf);
}
$('locale').addEventListener('click',()=>{locale=locale==='en'?'id':'en';localStorage.setItem('physics-hub-locale',locale);draw()});
$('enter').addEventListener('click',e=>act(()=>api('/api/demo/start',{persona:$('persona').value}),e.currentTarget));
$('exit').addEventListener('click',e=>act(()=>api('/api/demo/end',{}),e.currentTarget));
draw();pull().catch(()=>notify('retry'));
function refreshVideoCards(){
 for(const card of document.querySelectorAll('.video-panel')){
  const key=locale==='id'?card.dataset.videoId:card.dataset.videoEn;
  if(!/^[\w-]{11}$/.test(key))continue;
  for(const item of card.querySelectorAll('[data-en]'))item.textContent=item.dataset[locale];
  const watch=card.parentElement.querySelector('.yt-watch');
  if(watch){watch.href='https://www.youtube.com/watch?v='+key;watch.textContent=locale==='en'?'Open on YouTube ↗':'Tonton di YouTube ↗';}
  const frame=card.querySelector('iframe');
  if(frame&&frame.dataset.key!==key){frame.remove();card.querySelector('button').hidden=false;}
 }
}
for(const card of document.querySelectorAll('.video-panel'))card.querySelector('button').addEventListener('click',e=>{
 const key=locale==='id'?card.dataset.videoId:card.dataset.videoEn;
 if(!/^[\w-]{11}$/.test(key))return;
 const frame=document.createElement('iframe');frame.dataset.key=key;
 frame.title=locale==='en'?'Physics Ecosystem YouTube lesson':'Video pelajaran Physics Ecosystem';
 frame.referrerPolicy='strict-origin-when-cross-origin';
 frame.setAttribute('allow','fullscreen; encrypted-media; picture-in-picture');
 frame.setAttribute('allowfullscreen','');
 frame.src='https://www.youtube-nocookie.com/embed/'+key;
 card.append(frame);e.currentTarget.hidden=true;frame.focus();
});
document.getElementById('locale').addEventListener('click',refreshVideoCards);
refreshVideoCards();
