(() => {
"use strict";
const $=id=>document.getElementById(id);
const tr=(en,id)=>document.documentElement.lang==="id"?id:en;
function element(tag,value){const e=document.createElement(tag);if(value!==undefined)e.textContent=value;return e;}
const pairs={casual:["Relaxed","Santai"],bright:["Energetic","Semangat"],pro:["Professional","Profesional"],formal:["Formal","Formal"]};
const profileText=t=>t.profile==="american"?tr("General American target","Target General American"):tr("Original delivery","Gaya asli");
function describe(t){
  return [t.language==="en"?"English":"Bahasa Indonesia",tr(...pairs[t.style]),profileText(t),t.elapsed+" s",new Date(t.created_at).toLocaleDateString()].join(" · ");
}
function detailsForm(importing=false){
  const f=element("form");f.className="voice-meta";
  function field(label,input){const line=element("label");line.append(element("span",label),input);f.append(line);return input;}
  function select(options){const x=element("select");for(const [v,l] of options){const o=element("option",l);o.value=v;x.append(o);}return x;}
  const title=field(tr("Title","Judul"),element("input"));title.required=true;title.maxLength=100;
  const lang=field(tr("Language","Bahasa"),select([["en","English"],["id","Bahasa Indonesia"]]));
  const style=field(tr("Style","Gaya"),select(Object.entries(pairs).map(([k,v])=>[k,tr(...v)])));
  const profile=field(tr("Delivery target","Target pelafalan"),select([["original",tr("Original delivery","Gaya asli")],["american","General American"]]));
  const hint=element("p",tr("Delivery target is a label. It does not change the recording.","Target pelafalan hanya label. Audio tidak diubah."));
  hint.className="quiet";f.append(hint);
  function sync(){const opt=profile.options[1];opt.disabled=lang.value!=="en";if(opt.disabled)profile.value="original";}
  lang.addEventListener("change",sync);
  if(importing){
    const file=element("input");file.type="file";file.accept=".wav,.webm,.ogg,.mp4,.m4a";file.required=true;
    field(tr("Audio file (max. 8 MiB, 3 min)","File audio (maks. 8 MiB, 3 menit)"),file);
    f.fileField=file;
    file.addEventListener("change",()=>{
      if(title.value.trim()||!file.files[0])return;
      title.value=file.files[0].name.replace(/\.[^.]+$/,"").slice(0,100);
    });
  }
  const submit=element("button",importing?tr("Add recording","Tambah rekaman"):tr("Save changes","Simpan perubahan"));
  submit.type="submit";submit.className="subtle";f.append(submit);
  f.titleField=title;f.submitButton=submit;
  f.get=()=>({title:title.value.trim(),language:lang.value,style:style.value,profile:profile.value});
  f.set=t=>{title.value=t.title||"";lang.value=t.language;style.value=t.style;profile.value=t.profile||"original";sync();};
  sync();return f;
}
const shown=new Set(), endpoint="/api/voice/takes";
async function voiceRequest(url,options={}){
  const response=await fetch(url,{...options,credentials:"same-origin",cache:"no-store",headers:{"X-Creator-Voice":"1",...options.headers}});
  if(!response.ok)throw new Error(String(response.status));
  return response;
}
function appendTake(label, elapsed, filename, blob, item){
  if(item && shown.has(item.id))return;
  if(item)shown.add(item.id);
  const take=element("article"), heading=element("strong"), detail=element("p"), mark=element("p",item?tr("Saved locally.","Tersimpan di database lokal"):tr("Saving locally…","Menyimpan ke database lokal…"));
  mark.setAttribute("role","status");
  function showDetails(){
    heading.textContent=item?.title||label;
    detail.textContent=item ? describe(item) : elapsed+" s";
  }
  showDetails();
  let clip=blob?URL.createObjectURL(blob):null,alive=true;
  const audio=element("audio");audio.controls=true;audio.preload="none";if(!clip)audio.classList.add("voice-audio-pending");
  if(clip)audio.src=clip;
  const play=element("button",tr("Play recording","Putar rekaman"));play.type="button";play.className="subtle";play.hidden=!!clip;
  const dl=element("a",tr("Download","Unduh rekaman"));dl.download=filename;dl.hidden=!clip;if(clip)dl.href=clip;
  play.addEventListener("click",async()=>{
    play.disabled=true;
    try{
      const data=await (await voiceRequest(endpoint+"/"+item.id)).blob();
      if(!alive)return;
      clip=URL.createObjectURL(data);audio.src=clip;audio.classList.remove("voice-audio-pending");dl.href=clip;dl.hidden=false;play.hidden=true;
      await audio.play().catch(()=>{});
    }catch{if(alive){mark.textContent="Audio gagal dimuat. Coba lagi.";play.disabled=false;}}
  });
  const discard=element("button",tr("Delete","Hapus rekaman"));discard.type="button";discard.className="subtle";discard.disabled=!item;
  discard.addEventListener("click",async()=>{
    if(!window.confirm(tr("Delete this library entry? Downloaded copies are kept.","Hapus entri ini? File unduhan tidak ikut dihapus.")))return;
    discard.disabled=true;
    try{
      if(item)await voiceRequest(endpoint+"/"+item.id,{method:"DELETE"});
      alive=false;audio.pause();if(clip)URL.revokeObjectURL(clip);
      if(item)shown.delete(item.id);take.remove();
      if(!$("voice-takes").children.length)$("voice-library-status").textContent=tr("No recordings yet.","Belum ada rekaman.");
    }catch{mark.textContent="Belum terhapus. Coba lagi.";discard.disabled=false;}
  });
  const edit=element("button",tr("Edit details","Ubah detail"));edit.type="button";edit.className="subtle";edit.disabled=!item;
  const form=detailsForm();
  form.hidden=true;
  edit.addEventListener("click",()=>{
    if(!item)return;
    form.set(item);
    form.hidden=!form.hidden;
    if(!form.hidden)form.titleField.focus();
  });
  form.addEventListener("submit",async event=>{
    event.preventDefault();
    form.submitButton.disabled=true;
    try{
      item=await (await voiceRequest(endpoint+"/"+item.id,{method:"PATCH",headers:{"Content-Type":"application/json"},body:JSON.stringify(form.get())})).json();
      showDetails();form.hidden=true;mark.textContent=tr("Details saved.","Detail tersimpan.");
    }catch{mark.textContent=tr("Could not save the changes.","Detail belum tersimpan.");}
    finally{form.submitButton.disabled=false;}
  });
  take.append(heading,detail,mark,play,audio,dl,edit,discard,form);
  if(blob)$("voice-takes").prepend(take);else $("voice-takes").append(take);
  return {mark,discard,saved(record){item=record;shown.add(item.id);edit.disabled=false;showDetails();mark.textContent=tr("Saved locally.","Tersimpan di database lokal");}};
}
function takeExtension(type){return type.includes("wav")?"wav":type.includes("mp4")?"m4a":type.includes("ogg")?"ogg":"webm";}
async function loadTakes(){
  try{
    const takes=await (await voiceRequest(endpoint)).json();
    for(const t of takes){
      const label=[t.language==="id"?"Bahasa Indonesia":"English",{casual:"Santai",bright:"Semangat",pro:"Profesional",formal:"Formal"}[t.style],
        new Date(t.created_at).toLocaleString("id-ID")].join(" · ");
      appendTake(label,t.elapsed,"PhysicsEcosystem-suara-"+t.language+"-"+t.style+"-"+t.created_at+"."+takeExtension(t.mime),null,t);
    }
    $("voice-library-status").textContent=$("voice-takes").children.length?"":tr("No recordings yet.","Belum ada rekaman.");
  }catch{
    $("voice-library-status").textContent=tr("Local database unavailable.","Database lokal tidak aktif. Unduh rekaman sebelum tab ditutup.");
  }
}

async function inspect(file){
  const extension=file.name.split(".").pop().toLowerCase();
  const mime=({wav:"audio/wav",webm:"audio/webm",ogg:"audio/ogg",m4a:"audio/mp4",mp4:"audio/mp4"})[extension];
  if(!mime||file.size<100||file.size>8*1024*1024)throw new Error(tr("Choose a supported audio file under 8 MiB.","Pilih file audio yang didukung di bawah 8 MiB."));
  const url=URL.createObjectURL(file),player=new Audio();
  try{
    const seconds=await new Promise((resolve,reject)=>{
      const timer=setTimeout(()=>reject(new Error(tr("Audio could not be read.","Audio tidak dapat dibaca."))),5000);
      player.onloadedmetadata=()=>{clearTimeout(timer);resolve(player.duration);};
      player.onerror=()=>{clearTimeout(timer);reject(new Error(tr("Audio could not be read.","Audio tidak dapat dibaca.")));};
      player.preload="metadata";player.src=url;
    });
    // Some browser-recorded WebM files do not store duration metadata.
    if(!Number.isFinite(seconds)&&extension==="webm")return [mime,0];
    if(!Number.isFinite(seconds)||seconds<=0||seconds>180)throw new Error(tr("Audio must be 3 minutes or shorter.","Durasi audio maksimal 3 menit."));
    return [mime,Math.ceil(seconds)];
  }finally{player.removeAttribute("src");player.load();URL.revokeObjectURL(url);}
}
const holder=$("voice-import");
if(holder){
  const form=detailsForm(true);
  holder.append(form);
  form.addEventListener("submit",async event=>{
    event.preventDefault();form.submitButton.disabled=true;
    const status=$("voice-library-status");
    status.textContent=tr("Adding recording…","Menambahkan rekaman…");
    try{
      const file=form.fileField.files[0];
      if(!file||!form.get().title)throw new Error(tr("Title and audio are required.","Judul dan audio wajib diisi."));
      const [mime,elapsed]=await inspect(file);
      const args=new URLSearchParams({...form.get(),elapsed:String(elapsed)});
      const t=await (await voiceRequest(endpoint+"?"+args,{method:"POST",headers:{"Content-Type":mime},body:file})).json();
      appendTake(t.title,t.elapsed,file.name,file,t);
      status.textContent=tr("Recording added to the local library.","Rekaman ditambahkan ke pustaka lokal.");
      form.reset();
    }catch(err){status.textContent=/^\d+$/.test(err.message)?tr("Could not save the recording. Check format or storage.","Rekaman belum tersimpan. Periksa format atau ruang penyimpanan."):err.message;}
    finally{form.submitButton.disabled=false;}
  });
}
window.VoiceLibrary={appendTake,voiceRequest,endpoint};
void loadTakes();
})();
