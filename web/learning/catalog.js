(() => {
const root=document.getElementById('syllabus-catalog');
if(!root)return;
const labels={
 en:{choose:'Syllabus',all:'All syllabi',query:'Find a topic',ready:'With a video or worksheet',view:'Materials',pending:'Not yet available',watch:'Watch on YouTube',play:'Play',book:'Read the companion chapter',sheet:'Student worksheet',none:'No sections match your filters.',blank:'No published video or student worksheet yet.',error:'The syllabus catalog could not be loaded.',topics:'sections',readyCount:'with resources',formats:{html:'HTML',pdf:'PDF',docx:'DOCX',epub:'EPUB',flipbook:'Flipbook'}},
 id:{choose:'Silabus',all:'Semua silabus',query:'Cari topik',ready:'Ada video atau lembar kerja',view:'Materi',pending:'Belum tersedia',watch:'Tonton di YouTube',play:'Putar',book:'Baca bab pendamping',sheet:'Lembar kerja siswa',none:'Tidak ada bagian yang cocok.',blank:'Belum ada video atau lembar kerja publik.',error:'Katalog silabus tidak dapat dimuat.',topics:'bagian',readyCount:'dengan materi',formats:{html:'HTML',pdf:'PDF',docx:'DOCX',epub:'EPUB',flipbook:'Flipbook'}}};
const make=(tag,txt,cl)=>{const n=document.createElement(tag);if(txt)n.textContent=txt;if(cl)n.className=cl;return n;};
const anchor=(txt,href)=>{const n=make('a',txt,'quiet');n.href=href;return n;};
const head=document.getElementById('catalog-heading');
const form=make('div',null,'catalog-controls'), group=make('select'), query=make('input'), ready=make('input');
group.id='catalog-programme';query.id='catalog-query';query.type='search';ready.type='checkbox';ready.id='catalog-ready';ready.checked=true;
const lab1=make('label'),lab2=make('label'),lab3=make('label',null,'catalog-check');
const name1=make('span'),name2=make('span'),name3=make('span');
lab1.append(name1,group);lab2.append(name2,query);lab3.append(ready,name3);form.append(lab1,lab2,lab3);
const status=make('p',null,'subtle');status.setAttribute('role','status');
const results=make('div',null,'catalog-results');root.append(form,status,results);
const get=async u=>{const r=await fetch(u);if(!r.ok)throw Error('catalog');return r.json();};
let syllabi=[],materials={},loaded=false,errored=false;
const lang=()=>document.documentElement.lang==='id'?'id':'en';
const vidValid=v=>typeof v==='string'&&/^[a-zA-Z0-9_-]{11}$/.test(v);
const langs={en:{en:'English',id:'Indonesian'},id:{en:'Inggris',id:'Indonesia'}};
function resources(item,L){
 const card=make('div',null,'catalog-assets'), isId=lang()==='id';
 if(item.scope)card.append(make('p',item.scope[lang()]||item.scope.en,'subtle'));
 for(const v of item.videos||[]){
  if(!vidValid(v.id))continue;
  const row=make('div',null,'video-panel'), acts=make('div',null,'actions');
  const button=make('button',L.play+' · '+langs[lang()][v.language],'primary');button.type='button';
  acts.append(button,anchor(L.watch,'https://www.youtube.com/watch?v='+v.id));
  button.addEventListener('click',()=>{
   if(row.querySelector('iframe'))return;
   const iframe=make('iframe');iframe.title='Physics Ecosystem — '+langs[lang()][v.language];
   iframe.referrerPolicy='strict-origin-when-cross-origin';iframe.allow='fullscreen; encrypted-media; picture-in-picture';iframe.allowFullscreen=true;
   iframe.src='https://www.youtube-nocookie.com/embed/'+v.id;row.append(iframe);button.hidden=true;iframe.focus();
  });
  row.append(acts);card.append(row);
 }
 if(item.book)card.append(anchor(L.book,item.book));
 if(item.worksheet){
  const row=make('div',null,'actions');row.append(make('strong',L.sheet+':'));
  for(const [name,label] of Object.entries(L.formats))if(item.worksheet[name]){
   row.append(anchor(label,item.worksheet[name]));
  }
  card.append(row);
 }
 return card;
}
function render(){
 const L=labels[lang()];name1.textContent=L.choose;name2.textContent=L.query;name3.textContent=L.ready;query.placeholder=lang()==='id'?'Contoh: momentum':'e.g. momentum';
 if(errored){status.textContent=L.error;return;} if(!loaded)return;
 group.options[0].textContent=L.all;
 const filter=query.value.toLocaleLowerCase().trim(),selected=group.value;
 results.replaceChildren();let visible=0,paired=0;
 for(const s of syllabi){
  if(selected&&s.id!==selected)continue;
  const shell=make('section',null,'catalog-syllabus');shell.append(make('h3',s.title));
  for(const t of s.topics){
   const cards=make('div',null,'catalog-sections');
   for(const sec of t.sections){
    const item=materials[sec.id];if(ready.checked&&!item)continue;
    if(filter&&![s.title,t.title,sec.title,sec.id,item?.title?.en,item?.title?.id].filter(Boolean).join(' ').toLocaleLowerCase().includes(filter))continue;
    const d=make('details',null,'catalog-section');d.id=sec.id;
    const sum=make('summary');sum.append(make('span',(item?.title?.[lang()]||sec.title)),make('span',item?L.view:L.pending,'flag'));d.append(sum);
    if(item){d.append(resources(item,L));paired++;}else d.append(make('p',L.blank,'subtle'));
    cards.append(d);visible++;
   }
   if(cards.childElementCount){const block=make('div');block.append(make('h4',t.title),cards);shell.append(block);}
  }
  if(shell.childElementCount>1)results.append(shell);
 }
 status.textContent=visible?visible+' '+L.topics+' · '+paired+' '+L.readyCount:L.none;
}
let X=document.getElementById('locale');X.addEventListener('click',render);
group.addEventListener('change',()=>{if(group.value)ready.checked=false;render()});
query.addEventListener('input',()=>{if(query.value)ready.checked=false;render()});
ready.addEventListener('change',render);
Promise.all([get('/api/catalog/syllabi'),get('/api/catalog/lessons')]).then(([s,m])=>{
 syllabi=s;materials=m;group.append(new Option(labels[lang()].all,''));
 for(const s of syllabi)group.append(new Option(s.title,s.id));
 loaded=true;render();
}).catch(()=>{errored=true;render()});
render();
})();