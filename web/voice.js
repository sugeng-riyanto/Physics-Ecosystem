"use strict";

const scripts = {
  id: {
    casual: {direction:"Hangat dan ringan, seperti ngobrol dengan satu murid. Boleh tersenyum sedikit.", text:[
      "Pernah lihat dua orang mengukur benda yang sama, / tapi hasilnya tidak persis sama? // Itu wajar.",
      "Yang penting, kita tahu apa yang diukur, / alat apa yang dipakai, / dan sejauh mana hasilnya bisa dipercaya.",
      "Ayo mulai dengan satu contoh yang dekat: / mengukur lama ayunan bandul dengan stopwatch."
    ]},
    bright: {direction:"Lebih berenergi di kalimat pertama. Turunkan tempo saat mengajak murid berpikir.", text:[
      "Siap? // Hari ini kita punya tantangan kecil: / bisakah kita mengukur ayunan bandul dengan lebih konsisten?",
      "Sebelum lihat hasilnya, coba tebak. / Lebih baik mengukur satu ayunan, / atau sepuluh ayunan sekaligus? //",
      "Simpan dugaanmu. / Kita akan uji dengan data, / lalu lihat alasannya bersama."
    ]},
    pro: {direction:"Jelas dan stabil. Beri ruang setelah angka, satuan, atau ide baru.", text:[
      "Periode adalah waktu yang dibutuhkan bandul untuk satu ayunan lengkap. //",
      "Jika sepuluh ayunan memerlukan dua puluh detik, / rata-ratanya dua detik per ayunan.",
      "Mengukur beberapa ayunan mengurangi pengaruh waktu reaksi terhadap setiap ayunan. / Karena itu, catat jumlah ayunan dan waktu totalnya."
    ]},
    formal: {direction:"Tenang, tegas, dan netral. Jangan mengejar tempo pembawa berita.", text:[
      "Dalam percobaan ini, panjang bandul merupakan variabel yang diubah. / Periode merupakan variabel yang diukur. //",
      "Untuk membandingkan data secara adil, / gunakan sudut pelepasan kecil yang serupa dan ulangi pengukuran.",
      "Kesimpulan harus mengikuti data. / Jika penyebaran hasilnya besar, / jelaskan keterbatasan pengukuran sebelum membuat klaim."
    ]}
  },
  en: {
    casual:{direction:"Santai seperti mengobrol. Tekan kata utama, bukan setiap suku kata.",text:[
      "Have you ever tried to time a swing? // It sounds easy, / until you try it twice.",
      "The two readings may be different. / That does not mean you did it wrong.",
      "Let’s look at what we measured, / and see how we can make a better estimate."
    ],cue:[
      "hav yuh EV-er traid tuh TAIM uh SWING? // it SAUNDZ EE-zee / un-TIL yuh TRAI it TWAIS.",
      "dhuh TOO REE-dingz mei bee DIF-rent. / dhat duz naat MEEN yuh DID it RONG.",
      "lets LOOK et wat wee MEH-zherd / en SEE hau wee ken MEIK uh BEH-der ES-tuh-mit."
    ],words:["swing","reading","measure","estimate"]},
    bright:{direction:"Senyum di pembuka. Beri jeda sungguhan sebelum dan sesudah prediksi.",text:[
      "Here’s a quick challenge. // Can you predict what will happen if we make the pendulum longer?",
      "Will it swing faster, / slower, / or at the same rate? // Take a moment before you answer.",
      "Keep your prediction in mind. / Now let’s test it and see how the evidence fits."
    ],cue:[
      "heerz uh KWIK CHA-lenj. // ken yuh pruh-DIKT wat wil HA-pen if wee MEIK dhuh PEN-juh-luhm LONG-er?",
      "wil it SWING FAS-ter / SLOH-er / or et dhuh SEIM REIT? // TEIK uh MOH-ment bih-FOR yuh AN-ser.",
      "keep yer pruh-DIK-shuhn in MAIND. / nau lets TEST it en SEE hau dhi EH-vuh-dens FITS."
    ],words:["challenge","predict","pendulum","evidence"]},
    pro:{direction:"Tempo stabil; baca angka, istilah, dan satuan dengan jelas. Jangan meniru nada robot.",text:[
      "The period is the time for one complete swing. //",
      "Suppose ten swings take twenty seconds. / Divide the total time by ten, / and you get two seconds per swing.",
      "Timing several swings reduces the effect of reaction time. / It does not remove every source of error."
    ],cue:[
      "dhuh PEER-ee-uhd iz dhuh TAIM fer WUN kum-PLEET SWING. //",
      "suh-POHZ TEN swingz teik TWEN-tee SEH-kundz. / dih-VAID dhuh TOH-tuhl taim bai ten / en yuh GET TOO SEH-kundz per swing.",
      "TAI-ming SEV-rul swingz rih-DOO-siz dhi ih-FEKT uhv ree-AK-shuhn taim. / it duz naat rih-MOOV EV-ree SORS uhv ER-er."
    ],words:["period","complete","divide","reaction","error"]},
    formal:{direction:"Rapi dan netral, seperti membaca metode praktikum. Turunkan nada saat menutup kalimat.",text:[
      "In this investigation, we change the length of the pendulum / and measure its period. //",
      "Keep the release angle small and consistent. / Repeat each measurement and record the units.",
      "The conclusion should follow the evidence. / If the readings vary, / explain the uncertainty before making a claim."
    ],cue:[
      "in dhis in-ves-tuh-GEI-shuhn, wee CHEINJ dhuh LENGTH uhv dhuh PEN-juh-luhm / en MEH-zher its PEER-ee-uhd. //",
      "keep dhuh rih-LEES AN-guhl SMAWL en kuhn-SIS-tent. / rih-PEET eech MEH-zher-ment en rih-KORD dhuh YOO-nits.",
      "dhuh kuhn-KLOO-zhuhn shud FAH-loh dhi EH-vuh-dens. / if dhuh REE-dingz VAIR-ee / ik-SPLEIN dhi uhn-SER-tuhn-tee bih-FOR MEI-king uh KLEIM."
    ],words:["investigation","length","consistent","conclusion","uncertainty"]}
  }
};
const $=id=>document.getElementById(id);
const active=() => scripts[$("voice-lang").value][$("voice-style").value];
let recording=null, stream=null, timer=null, busy=false, began=0, pending=0, chunks=[];
const speech=window.speechSynthesis;
let exampleRun=0, exampleTimer=null, examplePlaying=false;
function element(tag,value) {
  const el=document.createElement(tag);if(value!==undefined)el.textContent=value;return el;
}
function status(text, state="") {
  $("voice-status").textContent=text; $("voice-status").dataset.state=state;
}
function lock(value) {
  busy=value; $("voice-start").disabled=value; $("voice-stop").disabled=!value;
  $("voice-lang").disabled=value; $("voice-style").disabled=value;
  for (const b of $("voice-word-list").querySelectorAll("button")) b.disabled=value;
  syncExample();
}
function excuse(){
  if(!speech || typeof SpeechSynthesisUtterance==="undefined") return null;
  const voices=speech.getVoices().filter(v=>v.lang.toLowerCase()==="en-us"&&v.localService);
  return voices.find(v=>/natural/i.test(v.name)) || voices[0];
}
function syncExample(){
  const unavailable=!excuse();
  $("voice-play").disabled=busy||unavailable;
  $("voice-play-slow").disabled=busy||unavailable;
  $("voice-play-stop").disabled=!examplePlaying;
}
function stopExample(message=""){
  ++exampleRun; clearTimeout(exampleTimer); exampleTimer=null;
  examplePlaying=false; speech?.cancel();
  $("voice-example-status").textContent=message;
  syncExample();
}
function playExample(slow){
  if(busy)return;
  const voice=excuse();
  if(!voice)return;
  stopExample();
  const run=exampleRun, style=$("voice-style").value;
  const parts=active().text.flatMap(line=>{
    const tokens=line.split(/(\/\/|\/)/);
    return tokens.flatMap((token,index)=>index%2||!token.trim()?[]:[{
      text:token.trim(), pause:tokens[index+1]==="//"?850:tokens[index+1]?320:430
    }]);
  });
  examplePlaying=true; syncExample();
  $("voice-example-status").textContent=slow?"Memutar contoh pelan…":"Memutar contoh…";
  function next(i){
    if(run!==exampleRun)return;
    if(i>=parts.length){stopExample("Selesai. Coba baca satu frasa dulu.");return;}
    const item=new SpeechSynthesisUtterance(parts[i].text);
    item.voice=voice; item.lang="en-US";
    item.rate=slow?.78:({casual:.93,bright:1,pro:.94,formal:.89}[style]||.93);
    item.onend=()=>{if(run===exampleRun)exampleTimer=setTimeout(()=>next(i+1),parts[i].pause);};
    item.onerror=()=>{if(run===exampleRun)stopExample("Audio tidak bisa diputar. Coba buka halaman ini di Edge atau Chrome.");};
    speech.speak(item);
  }
  next(0);
}
function show(){
  const sample=active();
  $("voice-direction").textContent=sample.direction;
  $("voice-help").hidden=!sample.cue;
  $("voice-help").open=!!sample.cue;
  const script=$("voice-script");script.replaceChildren();
  const en=$("voice-lang").value==="en";
  $("voice-example").hidden=!en;
  if(!examplePlaying)$("voice-example-status").textContent=en&&!excuse()?"Suara Amerika lokal belum tersedia di browser ini. Coba Edge atau Chrome.":"";
  syncExample();
  sample.text.forEach((line,i)=>{
    const para=element("p",line);para.lang=en?"en-US":"id";
    if(sample.cue)para.append(element("small",sample.cue[i]));
    para.querySelector("small")?.classList.add("voice-cue");
    script.append(para);
  });
  const words=$("voice-word-list");words.replaceChildren();
  if(!en)return;
  if(!excuse()){
    words.append(element("p","Suara contoh Amerika lokal belum tersedia di browser ini. Ejaan bantu tetap bisa dipakai."));
    return;
  }
  words.append(element("p","Klik kata untuk mendengar contoh suara Amerika dari browser, bukan rekaman Bro."));
  for(const word of sample.words){
    const b=element("button",word);b.type="button";b.className="subtle";b.disabled=busy;b.lang="en-US";
    b.addEventListener("click",()=>{
      if(busy)return;
      const voice=excuse();if(!voice)return;
      stopExample();
      const item=new SpeechSynthesisUtterance(word);item.voice=voice;item.lang="en-US";item.rate=.83;speech.speak(item);
    });
    words.append(b);
  }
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
  const take=element("article"), mark=element("p",item?"Tersimpan di database lokal":"Menyimpan ke database lokal…");
  mark.setAttribute("role","status");
  let clip=blob?URL.createObjectURL(blob):null,alive=true;
  const audio=element("audio");audio.controls=true;audio.preload="none";if(!clip)audio.classList.add("voice-audio-pending");
  if(clip)audio.src=clip;
  const play=element("button","Muat audio");play.type="button";play.className="subtle";play.hidden=!!clip;
  const dl=element("a","Unduh rekaman");dl.download=filename;dl.hidden=!clip;if(clip)dl.href=clip;
  play.addEventListener("click",async()=>{
    play.disabled=true;
    try{
      const data=await (await voiceRequest(endpoint+"/"+item.id)).blob();
      if(!alive)return;
      clip=URL.createObjectURL(data);audio.src=clip;audio.classList.remove("voice-audio-pending");dl.href=clip;dl.hidden=false;play.hidden=true;
      await audio.play().catch(()=>{});
    }catch{if(alive){mark.textContent="Audio gagal dimuat. Coba lagi.";play.disabled=false;}}
  });
  const discard=element("button","Hapus rekaman");discard.type="button";discard.className="subtle";discard.disabled=!item;
  discard.addEventListener("click",async()=>{
    if(!window.confirm("Hapus rekaman ini dari Voice Studio? File unduhan tidak ikut dihapus."))return;
    discard.disabled=true;
    try{
      if(item)await voiceRequest(endpoint+"/"+item.id,{method:"DELETE"});
      alive=false;audio.pause();if(clip)URL.revokeObjectURL(clip);
      if(item)shown.delete(item.id);take.remove();
      if(!$("voice-takes").children.length)$("voice-library-status").textContent="Belum ada rekaman.";
    }catch{mark.textContent="Belum terhapus. Coba lagi.";discard.disabled=false;}
  });
  take.append(element("strong",label+" · "+elapsed+" detik"),mark,play,audio,dl,element("span"," "),discard);
  if(blob)$("voice-takes").prepend(take);else $("voice-takes").append(take);
  return {mark,discard,saved(record){item=record;shown.add(item.id);mark.textContent="Tersimpan di database lokal";}};
}
function takeExtension(type){return type.includes("mp4")?"m4a":type.includes("ogg")?"ogg":"webm";}
async function loadTakes(){
  try{
    const takes=await (await voiceRequest(endpoint)).json();
    for(const t of takes){
      const label=[t.language==="id"?"Bahasa Indonesia":"English",{casual:"Santai",bright:"Semangat",pro:"Profesional",formal:"Formal"}[t.style],
        new Date(t.created_at).toLocaleString("id-ID")].join(" · ");
      appendTake(label,t.elapsed,"PhysicsEcosystem-suara-"+t.language+"-"+t.style+"-"+t.created_at+"."+takeExtension(t.mime),null,t);
    }
    $("voice-library-status").textContent=$("voice-takes").children.length?"":"Belum ada rekaman.";
  }catch{
    $("voice-library-status").textContent="Database lokal tidak aktif. Rekaman baru tetap bisa diunduh sebelum tab ditutup.";
  }
}
function release(){
  clearInterval(timer);
  timer=null;
  stream?.getTracks().forEach(t=>t.stop());
  stream=null;
  recording=null;lock(false);
}
function stop(){
  ++pending;
  if (recording?.state==="recording") { recording.stop(); clearInterval(timer); }
  else {release();status("Dibatalkan. Tidak ada rekaman baru.");}
}
async function start(){
  if(busy)return;
  if(!navigator.mediaDevices?.getUserMedia || typeof MediaRecorder==="undefined"){
    status("Perekam tidak tersedia. Buka halaman ini di Chrome atau Edge pada PC Bro.");return;
  }
  stopExample();
  const run=++pending;
  const language=$("voice-lang").value, style=$("voice-style").value;
  const name=language+"-"+style;
  const label=$("voice-lang").selectedOptions[0].textContent+" · "+$("voice-style").selectedOptions[0].textContent;
  lock(true);
  status("Izinkan mikrofon di browser. Kamera tidak dipakai.");
  try{
    const got=await navigator.mediaDevices.getUserMedia({audio:{echoCancellation:false,noiseSuppression:false,autoGainControl:false},video:false});
    if(run!==pending){got.getTracks().forEach(t=>t.stop());return;}
    stream=got;
    const supported=["audio/webm;codecs=opus","audio/mp4","audio/ogg;codecs=opus"].find(x=>MediaRecorder.isTypeSupported(x));
    const recorder=new MediaRecorder(stream,supported ? {mimeType:supported} : undefined);
    recording=recorder;chunks=[];
    recorder.ondataavailable=e=>{if(e.data.size)chunks.push(e.data);};
    recorder.onerror=()=>{status("Perekaman gagal. Cek mikrofon lalu coba lagi.");release();};
    recorder.onstop=()=>{
      const type=recorder.mimeType || chunks[0]?.type || "application/octet-stream";
      const extension=type.includes("mp4")?"m4a":type.includes("ogg")?"ogg":"webm";
      const elapsed=Math.floor((Date.now()-began)/1000);
      const blob=new Blob(chunks,{type});
      chunks=[];release();
      if(blob.size<100){status("Belum ada cukup audio. Mulai lagi dan baca teksnya.");return;}
      const result=appendTake(label,elapsed,"PhysicsEcosystem-suara-"+name+"-"+Date.now()+"."+extension,blob,null);
      $("voice-library-status").textContent="";
      status("Rekaman selesai. Cek status simpan di bawah.");
      const params=new URLSearchParams({language,style,elapsed:String(elapsed)});
      void voiceRequest(endpoint+"?"+params,{method:"POST",headers:{"Content-Type":type},body:blob})
        .then(response=>response.json()).then(record=>result.saved(record))
        .catch(error=>{result.mark.textContent=error.message==="507"?"Penyimpanan penuh. Unduh rekaman atau hapus rekaman lama.":"Belum tersimpan. Unduh file sebelum menutup tab.";})
        .finally(()=>{result.discard.disabled=false;});
    };
    for(let i=3;i>0;i--){
      if(run!==pending)return;
      status("Mulai dalam "+i+"…");
      await new Promise(resolve=>setTimeout(resolve,1000));
    }
    if(run!==pending)return;
    began=Date.now();recorder.start(1000);
    $("voice-time").textContent="0:00";
    status("Merekam. Baca dengan tenang.","recording");
    timer=setInterval(()=>{
      const n=Math.floor((Date.now()-began)/1000);
      $("voice-time").textContent=Math.floor(n/60)+":"+String(n%60).padStart(2,"0");
      if(n>=180)stop();
    },250);
  }catch(e){
    if(run!==pending)return;
    release();
    status(e.name==="NotAllowedError"?"Izin mikrofon belum diberikan. Izinkan di browser lalu coba lagi.":"Mikrofon tidak bisa dibuka. Periksa perangkat lalu coba lagi.");
  }
}
for(const id of ["voice-lang","voice-style"]) $(id).addEventListener("change",()=>{stopExample();show();});
speech?.addEventListener("voiceschanged",show);
$("voice-play").addEventListener("click",()=>playExample(false));
$("voice-play-slow").addEventListener("click",()=>playExample(true));
$("voice-play-stop").addEventListener("click",()=>stopExample("Contoh dihentikan."));
$("voice-start").addEventListener("click",start);
$("voice-stop").addEventListener("click",stop);
window.addEventListener("pagehide",()=>{stopExample();if(recording){recording.onstop=null;if(recording.state==="recording")recording.stop();}release();});
show();
void loadTakes();
