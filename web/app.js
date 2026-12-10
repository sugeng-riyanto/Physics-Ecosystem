"use strict";

const copy = {
  en: {
    voiceLibrary:"Voice Library",voiceAdd:"Add an audio file",voiceRecord:"Open Voice Studio to record",voiceLocal:"Preview, add, rename or remove local voice samples. A delivery target does not change the audio. Samples are not sent to YouTube or a voice service.",
    catalogueFilter:"Syllabus", filterToggle:"Filter by syllabus (optional)", editTitle:"Change video title (optional)", exampleTopic:"Try example: particles and temperature", customTopic:"Use as custom topic", chosenTopic:"Selected topic", extraBloom:"Add supporting Bloom skills (optional)", extraBloomHint:"Keep one main goal. Choose up to two other processes for the same lesson.", supportingTasks:"Supporting practice", supportingCriteria:"Supporting criteria", allSyllabi:"All syllabi", clearSection:"Choose another topic", pickedSection:"Syllabus section", qcAudio:"I checked the voice and pauses", qcVisual:"I checked slides, captions and thumbnail", qcLesson:"I checked the science and worksheet answer key", qcRights:"I have permission to publish the material",
    browseFull:"Browse full syllabi and practical work", quickTopic:"1 · Choose material", quickGenerate:"2 · Generate", quickReview:"3 · Review results", buildLabel:"Syllabus Auto-complete", catalogueSearch:"Search or type a topic", catalogueHint:"Choose a matching syllabus section, or use your text as a custom topic.", catalogueNoResults:"No matching section.", cataloguePractical:"Practical / data task", catalogueResults:"Matches", useGoal:"Use suggested goal", allGoals:"Explore all available objectives", chooseGoal:"Depth · Bloom · Command word", applyGoal:"Apply this combination", waitingGoal:"Preparing a measurable objective…", draftGoal:"Suggested Learning Goal", goalSource:"Topic reference", appliedGoal:"Goal applied. You can still edit it.", basicShort:"Basic", intermediateShort:"Intermediate", advancedShort:"Advanced",
    simpleFlow:"Pick a syllabus section or type a topic. Add source material if you have it, then generate and review before publishing.", advancedBrief:"Video settings (optional)", settingsHint:"Defaults are ready to use. Change these only if the lesson needs a different level, language, or pacing.", saveOnly:"Save draft only",
    sourceTitle:"Source material (optional)", sourceHint:"Read text from a PDF, Word document, Markdown, PowerPoint, or public Google Drive link; review the excerpt before using it.", sourceFile:"Select a file (up to 10 MB)", sourceLink:"Public Google Drive or Docs link", readSource:"Read text", sourceNote:"Excerpt to use (edit before saving)", sourceRead:"Text loaded. Review and edit the excerpt; PDF scans without a text layer are not supported.", sourceLimited:"Text loaded from a limited preview. Check the excerpt; images and scanned pages are not imported.", sourceFail:"Could not read the source. Private Drive files should be downloaded and selected as a local file.", sourceWait:"Reading source…",
    generated:"Video generated and verified", renderVideo:"Generate video", openPreview:"3 · Preview and YouTube", stageNames:{idle:"Not generated",queued:"Queued",preparing:"Reading draft",narration:"Creating narration",slides:"Building slides and thumbnail",encoding:"Encoding MP4",verification:"Verifying media",ready:"Preview ready",failed:"Render failed"},
    staleVideo:"The draft has changed. Generate it again to update the preview.", localVoice:"Local synthetic voice, not your recorded voice. Caption timing is approximate.", previewHelp:"Review the clip, duration, thumbnail and description below. Video length follows the narration, not the target preset.", incompleteScript:"This is a starter preview. Edit and save the Introduction, Main and Closing before sending to YouTube.",
    thumbnail:"Download thumbnail", mp4:"Download MP4", captionsDownload:"Download captions", copyDescription:"Copy description", openStudio:"Open YouTube Studio", publishVideo:"Publish to Physics Ecosystem", privacy:"Visibility", audienceFlag:"Is this video made for kids?", chooseAudience:"Select an audience classification", kids:"Yes, made for kids", general:"No, not made for kids", approveVideo:"I reviewed this exact cut, thumbnail and description and approve this upload.", connectYouTube:"Connect YouTube with the local OAuth guide before direct upload. You can also download the assets and upload in Studio.", sentVideo:"YouTube upload recorded", pendingVideo:"Sending to YouTube…", unknownVideo:"Upload outcome is unconfirmed. Check YouTube Studio before trying again.", thumbPending:"Thumbnail could not be confirmed; check it in Studio.", privacyPending:"Visibility not yet verified; check it in Studio.", copied:"Copied.", videoErrors:{busy:"Another media job is running.",upgrade_draft:"Open the old draft and save changes first.",complete_script:"Fill all three narration sections before publishing.",missing_dependencies:"Install the local video dependencies.",connect_youtube:"Connect the YouTube account first.",disk_space:"Not enough free space.",wrong_channel:"Authorization does not match Physics Ecosystem.",oauth_or_channel:"The YouTube authorization failed.",upload_denied:"YouTube rejected the request."},
    newDraft:"New draft", legacyReview:"Older draft: choose Edit draft, then Save draft only to create the current script, worksheet and review checklist.", openDraft:"View draft", importDraft:"Import JSON", exportDraft:"Export JSON",
    importReplace:"Replace the current form contents? Saved drafts will not be changed.", importInvalid:"Use a valid Creator Studio draft JSON file under 128 KB.", importReady:"Draft loaded in the form. Review it, then select Save imported draft.", importSave:"Save imported draft",
    providerTitle:"Optional vidIQ utilities", providerLabel:"Optional vidIQ connection", providerLocal:"Local (default)", providerInfo:"Check your vidIQ account and credits. Drafts still run locally. No uploads or publishing.", providerCheck:"Check connection and credits",
    providerState:{checking:"Checking vidIQ…", missing_key:"Add a vidIQ MCP API key in WSL. Do not paste it in the browser or chat.", invalid_key:"vidIQ rejected the key. Check or replace it in WSL.", unavailable:"Could not verify vidIQ. Check the key or try again.", busy:"A check is already running.", connected:"vidIQ connected. Credits remaining: ", unlimited:"Unlimited"},
    chapterLabel: "Book link for video description (optional)", standalone: "No book link", chapterHint:"Adds a link to the YouTube description. To use a book as source material, read a file or link above.", bookPractical: "Practical work", reading: "Read the chapter", previousVideo: "Existing companion video", channel: "Publishing destination", notConnected: "Automatic publishing is not connected.",
    handoff: "One brief → Ideas → Packaging → Outline → Production notes → Review",
    depth: "Learning depth", basic: "Basic · Remember and understand", intermediate: "Intermediate · Apply and analyse", advanced: "Advanced · Evaluate and create",
    duration: "Planning duration (not a render limit)", fiveMinutes: "5 minutes · Quick concept", tenMinutes: "10 minutes · Deep concept", fifteenMinutes: "15 minutes · Practical or multi-step",
    angle: "Opening approach", prediction: "Ask for a prediction", demonstration: "Show a demonstration", misconception: "Challenge a misconception",
    audience: "Audience (optional)", objective: "Main learning goal (optional edit)", bloom: "Bloom process", command: "Syllabus command word / teaching prompt", hasDraft: "Draft already generated", openExisting: "Open existing draft", duplicate: "This combination already has a draft. Open it rather than creating another.", scriptFields: "Edit narration text", scriptIntro: "Introduction / learning objective", scriptMain: "Main", scriptClose: "Closing", scriptNote: "Editable starter draft. Replace bracketed notes and verify the science before recording.", pendingDraft: "Narration draft not yet generated", worksheet: "Worksheet", answers: "Separate answer key", officialSource: "Open official source", syllabusMap: "Download syllabus map", depthGuide: "Download learning-depth guide", references: "References", guided: "Guided worksheet: use a lesson example. The key gives criteria for open answers.", focusItem: "Focus question", worksheetFields: "Edit worksheet and answer key", scenario: "Scenario", worksheetQuestions: "Questions (three lines)", worksheetAnswers: "Answers (three lines)", worksheetEditNote: "Leave everything blank to keep generated text. To replace a question or answer, provide three questions and three corresponding answers.", worksheetInvalid: "Enter three questions and three matching answers, or leave both fields blank.", export: "Export Markdown",
    stages: {brief: "Brief", idea: "Ideas", packaging: "Packaging", outline: "Outline", production: "Production notes", review: "Human review required"},
    demo: "Local demo", eyebrow: "CREATOR LAB · WORKSPACE 01", hero: "Create a physics lesson",
    intro: "Choose a topic, make a video, then review it with the matching worksheet.",
    startLabel: "01 · BRIEF", createTitle: "1 · Topic and sources", topicLabel: "Physics topic", placeholder: "e.g. Why does a pendulum keep time?",
    languageLabel: "Content language", run: "2 · Generate video", boundary: "Render locally. Nothing is sent to YouTube until you review and approve an upload.",
    outLabel: "02 · OUTPUT", plansTitle: "Results and drafts", refresh: "Refresh", footer: "Creator Lab · Physics Ecosystem", private: "Drafts stay in this workspace.",
    loading: "Loading plans…", empty: "Your video preview and worksheet will appear here. Start by choosing a topic.", readError: "Could not load plans. Try Refresh.",
    saving: "Generating your plan…", saved: "Plan created.", writeError: "Could not create a plan. Check the topic and try again.", required: "Enter a physics topic.", noData: "No draft details yet.",
    edit: "Edit draft", delete: "Delete", cancelEdit: "Cancel edit", update: "Save changes", updated: "Draft updated.", deleted: "Draft deleted.", confirmDelete: "Delete this draft? This cannot be undone.", deleteError: "Could not delete the draft.",
    ready: "Ready", draft: "Draft", completed: "Completed", pending: "Pending",
  },
  id: {
    voiceLibrary:"Pustaka Suara",voiceAdd:"Tambah file audio",voiceRecord:"Buka Voice Studio untuk merekam",voiceLocal:"Putar, tambah, ubah, atau hapus sampel suara lokal. Target pelafalan tidak mengubah audio. Sampel tidak dikirim ke YouTube atau layanan suara.",
    catalogueFilter:"Silabus", filterToggle:"Saring berdasarkan silabus (opsional)", editTitle:"Ganti judul video (opsional)", exampleTopic:"Coba contoh: partikel dan suhu", customTopic:"Pakai sebagai topik sendiri", chosenTopic:"Topik terpilih", extraBloom:"Tambah proses Bloom pendukung (opsional)", extraBloomHint:"Pertahankan satu tujuan utama. Pilih maksimal dua proses tambahan untuk materi yang sama.", supportingTasks:"Latihan pendukung", supportingCriteria:"Kriteria latihan pendukung", allSyllabi:"Semua silabus", clearSection:"Pilih topik lain", pickedSection:"Bagian silabus", qcAudio:"Saya sudah cek suara dan jeda", qcVisual:"Saya sudah cek slide, caption, dan thumbnail", qcLesson:"Saya sudah cek konsep dan kunci worksheet", qcRights:"Saya berhak memublikasikan materinya",
    browseFull:"Buka katalog silabus dan praktikum", quickTopic:"1 · Pilih materi", quickGenerate:"2 · Buat video", quickReview:"3 · Tinjau hasil", buildLabel:"Auto-complete Silabus", catalogueSearch:"Cari atau ketik topik", catalogueHint:"Pilih bagian dari silabus, atau pakai teks yang Anda ketik sebagai topik sendiri.", catalogueNoResults:"Tidak ada bagian yang cocok.", cataloguePractical:"Praktikum / analisis data", catalogueResults:"Hasil", useGoal:"Pakai tujuan saran", allGoals:"Jelajahi semua pilihan tujuan", chooseGoal:"Tingkat · Bloom · Kata kerja", applyGoal:"Pakai kombinasi ini", waitingGoal:"Menyiapkan tujuan yang terukur…", draftGoal:"Saran tujuan belajar", goalSource:"Rujukan topik", appliedGoal:"Tujuan dipakai dan masih bisa diedit.", basicShort:"Dasar", intermediateShort:"Menengah", advancedShort:"Lanjut",
    simpleFlow:"Pilih bagian silabus atau ketik topik. Tambahkan sumber bila ada, lalu buat dan tinjau video sebelum publikasi.", advancedBrief:"Pengaturan video (opsional)", settingsHint:"Pengaturan awal sudah siap. Ubah hanya jika perlu tingkat, bahasa, atau durasi rencana yang berbeda.", saveOnly:"Simpan draf saja",
    sourceTitle:"Sumber materi (opsional)", sourceHint:"Baca teks dari PDF, Word, Markdown, PowerPoint, atau link Google Drive publik. Periksa cuplikannya sebelum dipakai.", sourceFile:"Pilih file (maks. 10 MB)", sourceLink:"Link Google Drive atau Docs publik", readSource:"Baca teks", sourceNote:"Cuplikan yang akan dipakai (edit sebelum simpan)", sourceRead:"Teks sudah dimuat. Tinjau dan edit cuplikannya; PDF pindai tanpa lapisan teks tidak terbaca.", sourceLimited:"Teks dari pratinjau terbatas sudah dimuat. Periksa cuplikan; gambar dan halaman pindai tidak diimpor.", sourceFail:"Sumber tidak bisa dibaca. Unduh file Drive privat lalu pilih filenya dari perangkat.", sourceWait:"Membaca sumber…",
    generated:"Video berhasil dibuat dan diverifikasi", renderVideo:"Buat video", openPreview:"3 · Pratinjau dan YouTube", stageNames:{idle:"Belum dibuat",queued:"Dalam antrean",preparing:"Membaca draf",narration:"Membuat narasi",slides:"Menyusun slide dan thumbnail",encoding:"Membuat MP4",verification:"Memeriksa media",ready:"Pratinjau siap",failed:"Render gagal"},
    staleVideo:"Draf berubah. Buat video ulang untuk memperbarui pratinjau.", localVoice:"Suara sintetis lokal, bukan rekaman suara Bro. Waktu caption masih perkiraan.", previewHelp:"Periksa video, durasi, thumbnail dan deskripsi di bawah. Durasi mengikuti narasi, bukan dipaksa mengikuti target.", incompleteScript:"Ini pratinjau dari draf awal. Isi dan simpan Pembuka, Isi, dan Penutup sebelum mengirim ke YouTube.",
    thumbnail:"Unduh thumbnail", mp4:"Unduh MP4", captionsDownload:"Unduh caption", copyDescription:"Salin deskripsi", openStudio:"Buka YouTube Studio", publishVideo:"Publikasikan ke Physics Ecosystem", privacy:"Visibilitas", audienceFlag:"Apakah video ini dibuat untuk anak-anak?", chooseAudience:"Pilih klasifikasi audiens", kids:"Ya, dibuat untuk anak-anak", general:"Tidak, bukan khusus anak-anak", approveVideo:"Saya sudah meninjau versi video, thumbnail, dan deskripsi ini serta menyetujui unggahannya.", connectYouTube:"Hubungkan YouTube lewat panduan OAuth lokal sebelum unggah langsung. Aset juga bisa diunduh dan diunggah di Studio.", sentVideo:"Unggahan tercatat di YouTube", pendingVideo:"Mengirim ke YouTube…", unknownVideo:"Hasil unggahan belum dikonfirmasi. Cek YouTube Studio sebelum mengulang.", thumbPending:"Thumbnail belum terkonfirmasi; cek di Studio.", privacyPending:"Visibilitas belum terverifikasi; cek di Studio.", copied:"Disalin.", videoErrors:{busy:"Ada proses media lain yang berjalan.",upgrade_draft:"Buka draf lama, lalu simpan perubahan dulu.",complete_script:"Isi ketiga bagian narasi sebelum publikasi.",missing_dependencies:"Instal dependensi video lokal.",connect_youtube:"Hubungkan akun YouTube dahulu.",disk_space:"Ruang simpan tidak cukup.",wrong_channel:"Otorisasi bukan milik Physics Ecosystem.",oauth_or_channel:"Otorisasi YouTube gagal.",upload_denied:"YouTube menolak permintaan."},
    newDraft:"Draf baru", legacyReview:"Draf versi lama: pilih Edit draf lalu Simpan draf saja untuk membuat narasi, worksheet dan daftar cek versi baru.", openDraft:"Buka draf", importDraft:"Impor JSON", exportDraft:"Ekspor JSON",
    importReplace:"Ganti isi formulir saat ini? Draf yang tersimpan tidak berubah.", importInvalid:"Gunakan berkas JSON draf Creator Studio yang valid, maksimal 128 KB.", importReady:"Draf sudah dimuat ke formulir. Periksa, lalu pilih Simpan draf impor.", importSave:"Simpan draf impor",
    providerTitle:"Alat vidIQ opsional", providerLabel:"Koneksi vidIQ opsional", providerLocal:"Lokal (default)", providerInfo:"Cek akun dan kredit vidIQ. Pembuatan draf tetap lokal. Tidak ada unggahan atau publikasi.", providerCheck:"Cek koneksi dan kredit",
    providerState:{checking:"Memeriksa vidIQ…", missing_key:"Pasang API key vidIQ MCP di WSL. Jangan tempel di browser atau chat.", invalid_key:"Kunci ditolak vidIQ. Periksa atau ganti di WSL.", unavailable:"Koneksi vidIQ belum bisa diverifikasi. Periksa kunci atau coba lagi.", busy:"Pemeriksaan lain sedang berjalan.", connected:"vidIQ terhubung. Sisa kredit: ", unlimited:"Tak terbatas"},
    chapterLabel: "Link buku di deskripsi video (opsional)", standalone: "Tanpa link buku", chapterHint:"Menambahkan link ke deskripsi YouTube. Untuk memakai isi bukunya, baca file atau tautan di atas.", bookPractical: "Praktikum", reading: "Baca bab", previousVideo: "Video pendamping yang sudah tayang", channel: "Tujuan publikasi", notConnected: "Publikasi otomatis belum terhubung.",
    handoff: "Satu brief → Ide → Kemasan → Outline → Catatan produksi → Tinjauan",
    depth: "Kedalaman belajar", basic: "Dasar · Mengingat dan memahami", intermediate: "Menengah · Menerapkan dan menganalisis", advanced: "Lanjut · Mengevaluasi dan mencipta",
    duration: "Durasi rencana (bukan durasi render)", fiveMinutes: "5 menit · Ringkas", tenMinutes: "10 menit · Konsep mendalam", fifteenMinutes: "15 menit · Praktikum atau soal bertahap",
    angle: "Cara membuka", prediction: "Minta prediksi", demonstration: "Tampilkan demonstrasi", misconception: "Bahas miskonsepsi",
    audience: "Audiens (opsional)", objective: "Tujuan belajar utama (bisa diedit)", bloom: "Proses kognitif Bloom", command: "Kata kerja soal / panduan belajar", hasDraft: "Draf sudah dibuat", openExisting: "Buka draf yang ada", duplicate: "Kombinasi ini sudah punya draf. Buka draf yang ada.", scriptFields: "Edit teks narasi", scriptIntro: "Pembuka / tujuan belajar", scriptMain: "Isi", scriptClose: "Penutup", scriptNote: "Draf awal yang bisa diedit. Lengkapi catatan dalam kurung dan cek ketepatan konsep sebelum merekam.", pendingDraft: "Draf narasi belum dibuat", worksheet: "Lembar soal", answers: "Kunci jawaban terpisah", officialSource: "Buka sumber resmi", syllabusMap: "Unduh peta silabus", depthGuide: "Unduh panduan kedalaman", references: "Referensi", guided: "Lembar soal terpandu: gunakan contoh pelajaran. Kunci berisi kriteria untuk jawaban terbuka.", focusItem: "Soal fokus", worksheetFields: "Edit lembar soal dan kunci jawaban", scenario: "Skenario", worksheetQuestions: "Soal (tiga baris)", worksheetAnswers: "Jawaban (tiga baris)", worksheetEditNote: "Kosongkan untuk memakai teks otomatis. Jika mengganti satu soal atau jawaban, isi tiga soal dan tiga jawaban pasangannya.", worksheetInvalid: "Isi tiga soal dan tiga jawaban pasangannya, atau kosongkan keduanya.", export: "Unduh Markdown",
    stages: {brief: "Brief", idea: "Ide", packaging: "Kemasan", outline: "Outline", production: "Catatan produksi", review: "Perlu tinjauan manusia"},
    demo: "Demo lokal", eyebrow: "CREATOR LAB · RUANG KERJA 01", hero: "Buat materi fisika",
    intro: "Pilih materi, buat video, lalu tinjau bersama lembar soalnya.",
    startLabel: "01 · BRIEF", createTitle: "1 · Topik dan sumber", topicLabel: "Topik fisika", placeholder: "Contoh: Mengapa bandul bisa mengukur waktu?",
    languageLabel: "Bahasa konten", run: "2 · Buat video", boundary: "Render lokal. Tidak ada yang dikirim ke YouTube sampai Bro meninjau dan menyetujui unggahan.",
    outLabel: "02 · HASIL", plansTitle: "Hasil dan draf", refresh: "Muat ulang", footer: "Creator Lab · Physics Ecosystem", private: "Draf disimpan di ruang kerja ini.",
    loading: "Memuat rencana…", empty: "Pratinjau video dan lembar soal muncul di sini. Mulai dengan memilih topik.", readError: "Rencana tidak dapat dimuat. Coba Muat ulang.",
    saving: "Membuat rencana…", saved: "Rencana dibuat.", writeError: "Rencana tidak dapat dibuat. Periksa topik dan coba lagi.", required: "Masukkan topik fisika.", noData: "Belum ada rincian draf.",
    edit: "Edit draf", delete: "Hapus", cancelEdit: "Batal edit", update: "Simpan perubahan", updated: "Draf diperbarui.", deleted: "Draf dihapus.", confirmDelete: "Hapus draf ini? Tindakan ini tidak bisa dibatalkan.", deleteError: "Draf tidak dapat dihapus.",
    ready: "Siap", draft: "Draf", completed: "Selesai", pending: "Menunggu",
  },
};
const keyLabels = {
  en: { video_structure: "Three-part video structure", lesson_quality: "Lesson alignment and quality review", audience: "Audience", duration_target_seconds: "Target duration (seconds)", review_status: "Review status", focus_question_number:"Focus question in worksheet", video_practice_prompt:"On-screen question", reveal_after_pause_seconds:"Pause before answer (seconds)", teacher_answer_or_criteria:"Answer / judging criteria (teacher)", follow_up_question_numbers:"Worksheet questions for follow-up", preflight_checks:"Review before producing", playback_checks:"Review after rendering", narration_draft: "YouTube narration draft", learning_goal: "Learning Goal", introduction: "Introduction", main: "Main", closing: "Closing", ideas: "Ideas", packaging: "Packaging", learning_design: "Learning design", outline: "Script outline", production: "Production notes", shot_outline: "Shot outline", quality_checks: "Quality checks", qa: "Quality checks", review: "Review", mode: "Mode", title: "Title", description: "Description", hook: "Hook" },
  id: { video_structure: "Tiga bagian video", lesson_quality: "Keselarasan materi dan tinjauan kualitas", audience: "Audiens", duration_target_seconds: "Target durasi (detik)", review_status: "Status tinjauan", focus_question_number:"Soal fokus pada worksheet", video_practice_prompt:"Soal yang tampil di video", reveal_after_pause_seconds:"Jeda sebelum jawaban (detik)", teacher_answer_or_criteria:"Jawaban / kriteria (guru)", follow_up_question_numbers:"Nomor soal tindak lanjut", preflight_checks:"Cek sebelum produksi", playback_checks:"Cek setelah render", narration_draft: "Draf narasi YouTube", learning_goal: "Tujuan belajar", introduction: "Pembuka", main: "Isi", closing: "Penutup", ideas: "Ide konten", packaging: "Kemasan video", learning_design: "Desain pembelajaran", outline: "Rancangan naskah", production: "Catatan produksi", shot_outline: "Rancangan adegan", quality_checks: "Daftar periksa", qa: "Daftar periksa", review: "Tinjauan", mode: "Mode", title: "Judul", description: "Deskripsi", hook: "Pembuka" },
};
const $ = id => document.getElementById(id);
let isImport = false;
let locale = "en", currentStatus = [], plans = [], fetchRevision = 0, busy = false, editingId = null;
const dictionary = () => copy[locale];
const bloomByDepth = {basic:["remember","understand"],intermediate:["apply","analyze"],advanced:["evaluate","create"]};
const bloomNames = {
  en: {remember:"Remember",understand:"Understand",apply:"Apply",analyze:"Analyze",evaluate:"Evaluate",create:"Create"},
  id: {remember:"Mengingat",understand:"Memahami",apply:"Menerapkan",analyze:"Menganalisis",evaluate:"Mengevaluasi",create:"Mencipta"},
};
const fallbackVerbs = {
  en:{basic:["Identify","Explain"],intermediate:["Apply","Analyse"],advanced:["Evaluate","Design"]},
  id:{basic:["Identifikasi","Jelaskan"],intermediate:["Terapkan","Analisis"],advanced:["Evaluasi","Rancang"]},
};
let syllabusProfiles = {}, syllabusSections = new Map(), existingDraft = null;
let searchable = [], goalCache = new Map(), goalFetches = new Set(), displayedGoals = null;
let supportingGoals = [], goalTimer;
function selectCatalogue(entry,custom="") {
  const sib=$("syllabus-section"), next=entry?.section.id || "";
  const topic=entry?.section.title || custom;
  if(sib.value!==next || $("topic").value!==topic){supportingGoals=[];$("objective").value="";}
  sib.value=next;
  if(entry)$("language").value=entry.syllabus.language;
  $("topic").value=topic;
  $("topic").setCustomValidity("");
  $("catalogue-search").value="";
  $("catalogue-results").replaceChildren();
  refreshLearning();
  $("submit-plan").focus({preventScroll:true});
}

const searchKey = value => String(value??"").normalize("NFKD").toLowerCase()
  .replace(/[\u0300-\u036f]/g,"").replace(/[^a-z0-9]+/g," ").trim();
function searchCatalogue() {
  const out=$("catalogue-results");
  const query=searchKey($("catalogue-search").value);
  const filter=$("catalogue-filter").value;
  if (query.length<2 && !filter) {out.replaceChildren();return;}
  const words=query.split(" ").filter(Boolean);
  const found=searchable.filter(x=>(!filter || x.syllabus.id===filter) && words.every(word=>x.index.includes(word))).sort((a,b)=>{
    const rank=x=>x.titleKey.startsWith(query)?0:x.titleKey.includes(query)?1:2;
    return rank(a)-rank(b);
  });

  const list=node("ul",undefined,"catalogue-suggestions");
  const count=node("p",dictionary().catalogueResults+": "+Math.min(found.length,15)+" / "+found.length,"quiet");
  for(const entry of found.slice(0,15)){
    const row=node("li");
    const action=node("button",entry.section.title,"subtle");action.type="button";
    action.append(node("small",entry.syllabus.title+" · "+entry.topic.title+(entry.section.practical_task?" · "+dictionary().cataloguePractical:"")));
    action.addEventListener("click",()=>selectCatalogue(entry));
    row.append(action);list.append(row);
  }
  const title=$("catalogue-search").value.trim();
  if (!found.length) count.textContent=dictionary().catalogueNoResults;
  const nodes=[count,list];
  if ([...title].length>=3 && [...title].length<=160) {
    const custom=node("button",dictionary().customTopic+": "+title,"subtle");
    custom.type="button";custom.addEventListener("click",()=>selectCatalogue(null,title));
    nodes.push(custom);
  }
  out.replaceChildren(...nodes);
}
const choicesFor=()=>[$("depth").value,$("bloom").value,$("command").value];
const variantKey=x=>JSON.stringify([x.depth,x.bloom,x.command]);
function renderGoal(){
  const id=$("syllabus-section").value,lang=$("language").value,el=$("goal-preview");
  const topic=$("topic").value.trim();
  const panel=$("goal-options-panel");
  const code=(id||("standalone:"+topic))+"|"+lang;
  const data=goalCache.get(code);
  displayedGoals=null;
  const matched=searchable.find(x=>x.section.id===id);
  const chosen=[...topic].length>=3 || !!matched;
  $("catalogue-selection").hidden=!chosen;
  $("video-title-options").hidden=!chosen;
  $("main-goal-box").hidden=!chosen;
  $("catalogue-current").textContent=matched
    ? dictionary().pickedSection+": "+matched.syllabus.title+" · "+matched.section.title
    : chosen ? dictionary().chosenTopic+": "+topic : "";
  $("bloom-support").hidden=true;
  if(!chosen){
    panel.hidden=true;
    el.textContent="";
    return;
  }
  if(!data){
    panel.hidden=true;
    el.textContent=dictionary().waitingGoal;
    if(!goalFetches.has(code)){
      goalFetches.add(code);
      if(goalCache.size>=80)goalCache.delete(goalCache.keys().next().value);
      api("/api/goal-options/"+encodeURIComponent(id||"standalone")+"?language="+encodeURIComponent(lang)
        +(id?"":"&topic="+encodeURIComponent(topic)))
        .then(data=>{goalCache.set(code,data);renderGoal();})
        .catch(()=>{el.textContent="";})
        .finally(()=>goalFetches.delete(code));
    }
    return;
  }
  const current=JSON.stringify(choicesFor());
  const selected=data.variants.find(x=>variantKey(x)===current);
  if(!selected){panel.hidden=true;el.textContent="";return;}
  displayedGoals={data,selected};
  renderSupporting();
  panel.hidden=false;
  el.textContent=dictionary().draftGoal+": "+selected.goal;
  $("goal-case").textContent=data.case || "";
  $("goal-options-count").textContent=dictionary().allGoals+" ("+data.variants.length+")";
  setOptions($("goal-variant"),data.variants.map(x=>[variantKey(x),dictionary()[x.depth+"Short"]+" · "+x.bloom_label+" · "+x.command]),current);
  $("goal-variant-text").textContent=selected.goal;
  const out=$("goal-source");
  out.replaceChildren();
  try {
    const u=new URL(data.objective_source);
    if(u.protocol==="https:" && !u.username && !u.password){
      const a=node("a",dictionary().goalSource);
      a.href=u.href;a.target="_blank";a.rel="noopener noreferrer";
      out.append(a);
    }
  } catch {}
}

function renderSupporting(){
  const box=$("bloom-support");
  const area=$("bloom-support-options");
  if(!displayedGoals){box.hidden=true;return;}
  const rows=displayedGoals.data.variants.filter(x=>x.bloom!==displayedGoals.selected.bloom);
  supportingGoals=supportingGoals.filter(p=>rows.some(x=>variantKey(x)===variantKey(p)));
  const groups=new Map();
  for(const row of rows){if(!groups.has(row.bloom))groups.set(row.bloom,[]);groups.get(row.bloom).push(row);}
  box.hidden=false;
  area.replaceChildren();
  for(const [bloom,opts] of groups){
    const selected=supportingGoals.find(x=>x.bloom===bloom);
    const entry=node("div",undefined,"bloom-support-choice");
    const tick=node("input");tick.type="checkbox";tick.checked=!!selected;tick.disabled=!selected&&supportingGoals.length>=2;
    const label=node("label");label.append(tick,node("span",opts[0].bloom_label));entry.append(label);
    const params=x=>({depth:x.depth,bloom:x.bloom,command:x.command});
    tick.addEventListener("change",()=>{
      supportingGoals=supportingGoals.filter(x=>x.bloom!==bloom);
      if(tick.checked&&supportingGoals.length<2)supportingGoals.push(params(opts[0]));
      renderSupporting();
      // Return keyboard focus after redrawing the control group.
      area.querySelector('[data-bloom="'+bloom+'"] input')?.focus();
    });
    entry.dataset.bloom=bloom;
    if(selected){
      const select=node("select");select.setAttribute("aria-label",opts[0].bloom_label+" "+dictionary().command);
      setOptions(select,opts.map(x=>[variantKey(x),x.command]),variantKey(selected));
      const actual=opts.find(x=>variantKey(x)===variantKey(selected));
      const note=node("p",actual?.goal || "","quiet");
      select.addEventListener("change",()=>{
        const value=opts.find(x=>variantKey(x)===select.value);
        if(value){supportingGoals=supportingGoals.map(x=>x.bloom===bloom?params(value):x);note.textContent=value.goal;}
      });
      entry.append(select,note);
    }
    area.append(entry);
  }
}
function setOptions(element, entries, selected) {
  element.replaceChildren(...entries.map(([value,label]) => {
    const option = node("option",label); option.value = value; return option;
  }));
  if (entries.some(([v]) => v === selected)) element.value = selected;
}
function refreshLearning(bloom = $("bloom").value, command = $("command").value) {
  const depth = $("depth").value;
  const lang = $("language").value;
  const id = $("syllabus-section").value;
  const profile = syllabusProfiles[syllabusSections.get(id)];
  const verbs = (profile?.language === lang && profile.levels?.[depth]?.commands) || fallbackVerbs[lang][depth];
  setOptions($("bloom"),bloomByDepth[depth].map(v=>[v,bloomNames[lang][v]]),bloom);
  setOptions($("command"),verbs.map(v=>[v,v]),command);
  refreshNarrationStatus();
}
function refreshNarrationStatus() {
  const id = $("syllabus-section").value;
  const lang = $("language").value;
  const command = $("command").value;
  const topic = $("topic").value.trim();
  const identity = id || "topic:"+topic.replace(/\s+/g," ").toLowerCase();
  const key = JSON.stringify([identity,$("depth").value,$("bloom").value,command,lang]);
  existingDraft = topic || id ? plans.find(p=>String(p.id)!==String(editingId) && JSON.stringify(p.plan?.draft_key)===key) : null;
  const currentHas = !!existingDraft || (editingId != null && plans.some(p=>String(p.id)===String(editingId) && JSON.stringify(p.plan?.draft_key)===key));
  $("draft-indicator").hidden = !id && !topic;
  $("brief-references").replaceChildren(referenceRow({references:{official:syllabusProfiles[syllabusSections.get(id)]?.source_url}}));
  $("draft-exists").checked = currentHas;
  $("draft-indicator").querySelector("[data-label]").textContent = dictionary()[currentHas ? "hasDraft" : "pendingDraft"];
  $("open-existing").hidden = !existingDraft;
  $("submit-plan").disabled = busy || !!existingDraft;
  $("save-only").disabled = busy || !!existingDraft;
  renderGoal();
  document.dispatchEvent(new CustomEvent("narration-drafts", {detail:plans.filter(p=>Array.isArray(p.plan?.draft_key)).map(p=>p.plan.draft_key[0])}));
}
document.addEventListener("syllabus-narration-data", ({detail}) => {
  syllabusProfiles = detail.profiles;
  syllabusSections = new Map(detail.syllabi.flatMap(s => s.topics.flatMap(t => t.sections.map(x=>[x.id,s.id]))));
  const filter=$("catalogue-filter");
  setOptions(filter,[["",dictionary().allSyllabi],...detail.syllabi.map(s=>[s.id,s.title])],filter.value);
  searchable=detail.syllabi.flatMap(syllabus=>syllabus.topics.flatMap(topic=>topic.sections.map(section=>({
    syllabus,topic,section,titleKey:searchKey(section.title),index:searchKey(
      [syllabus.id,syllabus.title,topic.title,section.title,section.id,section.practical_task,section.practical_evidence].join(" "))
  }))));
  searchCatalogue();
  $("example-topic").disabled = !searchable.some(x=>x.section.id==="cam-0625-26-28-02-1");
  const brief = plans.find(p=>p.id===editingId)?.plan?.brief;
  refreshLearning(brief?.bloom,brief?.command);
});


function node(tag, value, className) {
  const el = document.createElement(tag);
  if (value !== undefined) el.textContent = value;
  if (className) el.className = className;
  return el;
}

function status(key, kind = "") {
  currentStatus = [key, kind];
  $("status").textContent = dictionary()[key] || "";
  $("status").dataset.kind = kind;
}

function prettyName(key) {
  return Object.hasOwn(keyLabels[locale], key) ? keyLabels[locale][key] : key.replaceAll("_", " ");
}

function renderValue(value, depth = 0) {
  if (value === null || value === undefined || depth >= 12) return node("span", dictionary().noData);
  if (Array.isArray(value)) {
    if (!value.length) return node("span", dictionary().noData);
    const list = node("ol");
    for (const entry of value) {
      const row = node("li");
      row.append(renderValue(entry, depth + 1));
      list.append(row);
    }
    return list;
  }
  if (typeof value === "object") {
    const entries = Object.entries(value);
    if (!entries.length) return node("span", dictionary().noData);
    const list = node("dl");
    for (const [key, entry] of entries) {
      const detail = node("dd");
      detail.append(renderValue(entry, depth + 1));
      list.append(node("dt", prettyName(key)), detail);
    }
    return list;
  }
  return node("span", String(value));
}

function editMode(plan, importing = false) {
  isImport = importing;
  editingId = plan?.id ?? null;
  $("topic").value = plan?.topic ?? "";
  if (plan) $("language").value = plan.language;
  const brief = plan?.plan?.brief;
  $("duration").value = [300, 600, 900].includes(brief?.duration_seconds) ? String(brief.duration_seconds) : "600";
  $("syllabus-section").value = brief?.syllabus_section_id ?? "";
  $("syllabus-section").dispatchEvent(new Event("change"));
  $("angle").value = brief?.angle ?? "prediction";
  $("depth").value = brief?.depth ?? "intermediate";
  $("audience").value = brief?.audience ?? "";
  $("chapter").value = brief?.chapter_id ?? "";
  $("objective").value = brief?.objective ?? "";
  $("source-note").value = brief?.source_note ?? "";
  sourceLabel = brief?.source_label ?? "";
  $("source-file").value = ""; $("source-link").value = ""; $("source-feedback").textContent = "";
  $("source-tools").open = !!(brief?.source_note || brief?.chapter_id);
  const draft = plan?.plan?.narration_draft;
  $("script-intro").value = brief?.narration?.introduction ?? "";
  $("script-main").value = brief?.narration?.main ?? "";
  $("script-close").value = brief?.narration?.closing ?? "";
  for (const [id,key] of [["script-intro","introduction"],["script-main","main"],["script-close","closing"]]) {
    $(id).placeholder = draft?.[key] ?? "";
  }
  $("script-edit").hidden = !plan;
  $("script-edit").open = !!plan;
  $("worksheet-edit").hidden = !plan;
  $("worksheet-edit").open = false;
  $("worksheet-scenario").value = brief?.worksheet?.scenario ?? "";
  $("worksheet-questions").value = (brief?.worksheet?.questions ?? []).join("\n");
  $("worksheet-answers").value = (brief?.worksheet?.answers ?? []).join("\n");
  $("worksheet-scenario").placeholder = plan?.plan?.worksheet?.scenario ?? "";
  $("worksheet-questions").placeholder = (plan?.plan?.worksheet?.questions ?? []).join("\n");
  $("worksheet-answers").placeholder = (plan?.plan?.worksheet?.answer_key ?? []).join("\n");
  supportingGoals=Array.isArray(brief?.supporting_goals)?brief.supporting_goals:[];
  $("bloom-support").open=supportingGoals.length>0;
  $("video-title-options").open=false;
  refreshLearning(brief?.bloom || "",brief?.command || "");
  $("cancel-edit").hidden = editingId === null && !isImport;
  $("submit-plan").querySelector("[data-label]").textContent = dictionary()[isImport ? "importSave" : "run"];
  if (plan) $("submit-plan").focus({preventScroll:true});
}

async function deletePlan(plan) {
  if (busy || !window.confirm(dictionary().confirmDelete)) return;
  busy = true;
  ++fetchRevision;
  try {
    await api("/api/plans/" + encodeURIComponent(plan.id), {method: "DELETE"});
    if (editingId === plan.id) editMode(null);
    plans = plans.filter(p => p.id !== plan.id);
    renderPlans();
    status("deleted");
  } catch {
    status("deleteError", "error");
  } finally {
    busy = false;
    refreshNarrationStatus();
    $("refresh-plans").disabled = false;
  }
}

function referenceItems(data) {
  const items = [];
  const official = data.references?.official || data.syllabus_reference?.source_url;
  try {
    const url = new URL(official);
    if (url.protocol === "https:" && !url.username && !url.password) items.push([dictionary().officialSource,url.href]);
  } catch { /* Standalone without official source. */ }
  items.push([dictionary().syllabusMap,"/syllabus-map.md"],[dictionary().depthGuide,"/learning-depth.md"]);
  return items;
}
function referenceRow(data) {
  const nav = node("div",undefined,"chapter-links");
  nav.append(node("strong",dictionary().references));
  for (const [label,url] of referenceItems(data)) {
    const a = node("a",label);
    a.href = url;
    if (url.startsWith("/")) a.download = url.slice(1);
    else { a.target = "_blank"; a.rel = "noopener noreferrer"; }
    nav.append(a);
  }
  return nav;
}
const plain = value => String(value ?? "").replace(/[<>&]/g, c => ({"<":"&lt;",">":"&gt;","&":"&amp;"})[c]);
function referenceMarkdown(data) {
  return [ "## "+dictionary().references, ...referenceItems(data).map(([label,url])=>"- ["+label+"]("+ new URL(url,location.origin).href +")"), "" ];
}
function saveMarkdown(file, body) {
  const url = URL.createObjectURL(new Blob([body],{type:"text/markdown;charset=utf-8"}));
  const a = node("a"); a.download = file; a.href = url; a.click();
  setTimeout(()=>URL.revokeObjectURL(url),1000);
}
function exportWorksheet(plan, answers) {
  const ws = plan.plan.worksheet;
  const lines = ["# "+dictionary()[answers ? "answers" : "worksheet"]+": "+plain(ws.topic),"",
    prettyName("learning_goal")+": "+plain(ws.learning_goal), plain(ws.focus),
    dictionary().focusItem+": "+ws.focus_item,"",
    ...(ws.kind==="guided_worksheet" ? [dictionary().guided,""] : []),
    plain(ws.scenario),"",
    ...(ws.practical_success_criteria ? [plain(ws.practical_success_criteria),""] : []),
    ...(answers ? ws.answer_key : ws.questions).flatMap((line,i)=>[(i+1)+". "+plain(line),""]),
    ...(ws.supporting_tasks?.length ? [
      "## " + dictionary()[answers ? "supportingCriteria" : "supportingTasks"], "",
      ...ws.supporting_tasks.map((item,i)=> (i+1)+". "+plain(answers?item.teacher_criteria:item.goal)), ""
    ] : []),
    ...referenceMarkdown(plan.plan),
  ];
  saveMarkdown((answers?"answer-key-":"worksheet-")+Number(plan.id)+".md",lines.join("\n"));
}
function exportPlan(plan) {
  const data = plan.plan;
  const pack = data.packaging ?? {};
  const out = [
    "# " + plain(pack.title || plan.topic),
    "", dictionary().boundary, "", "## " + prettyName("packaging"),
    plain(pack.description), "", plain(pack.thumbnail_concept), "",
    ...(data.book_chapter ? [plain(data.book_chapter.chapter), plain(data.book_chapter.reading_url),
      plain(data.book_chapter.existing_video_for_language), ""] : []),
    ...(data.publication_target ? [dictionary().channel + ": " + plain(data.publication_target.channel_name),
      dictionary().notConnected, ""] : []),
    ...(data.syllabus_reference ? [plain(data.syllabus_reference.syllabus) + " · " + plain(data.syllabus_reference.topic) + " · " + plain(data.syllabus_reference.section), plain(data.syllabus_reference.source_url), ""] : []),
    ...(data.learning_design ? ["## " + prettyName("learning_design"), "", plain(data.learning_design.label),
      (data.learning_design.commands ?? []).map(plain).join(", "), plain(data.learning_design.priority),
      plain(data.learning_design.practical), plain(data.learning_design.evidence), ""] : []),
    ...(data.narration_draft ? ["## " + prettyName("narration_draft"), dictionary().scriptNote, "",
      ...["learning_goal","introduction","main","closing"].flatMap(key=>["### "+prettyName(key),plain(data.narration_draft[key]),""])] : []),
    ...(data.lesson_quality ? [
      "## " + prettyName("lesson_quality"), plain(data.lesson_quality.review_status),
      prettyName("audience") + ": " + plain(data.lesson_quality.audience),
      prettyName("video_practice_prompt") + ": " + plain(data.lesson_quality.video_practice_prompt),
      prettyName("reveal_after_pause_seconds") + ": " + Number(data.lesson_quality.reveal_after_pause_seconds),
      prettyName("teacher_answer_or_criteria") + ": " + plain(data.lesson_quality.teacher_answer_or_criteria),
      prettyName("follow_up_question_numbers") + ": " + data.lesson_quality.follow_up_question_numbers.join(", "),
      "### " + prettyName("preflight_checks"),
      ...data.lesson_quality.preflight_checks.map(x=>"- [ ] "+plain(x)),
      "### " + prettyName("playback_checks"),
      ...data.lesson_quality.playback_checks.map(x=>"- [ ] "+plain(x)),
      "",
    ] : []),
    ...referenceMarkdown(data),
    "## " + prettyName("outline"), "",
    ...(data.outline ?? []).map(beat => "- " + beat.start_seconds + "–" + beat.end_seconds + " s: " + (beat.part ? plain(beat.part) + " · " : "") + plain(beat.narration_beat) + " / " + plain(beat.shot)),
    "", "## " + prettyName("production"), "",
    ...Object.values(data.production ?? {}).filter(v => typeof v === "string").map(v => "- " + plain(v)),
    "", "## " + prettyName("qa"), "",
    ...(data.qa?.checklist ?? []).map(x => "- [ ] " + plain(x.label)), "",
  ].join("\n");
  saveMarkdown("creator-studio-" + Number(plan.id) + ".md",out);
}

function exportBackup(plan) {
  const data = {format:"physics-ecosystem-draft", version:1, draft:{topic:plan.topic,language:plan.language,brief:{...(plan.plan?.brief ?? {})}}};
  // Compatibility with the oldest untimed briefs; the current app only supports these presets.
  if (![300,600,900].includes(data.draft.brief.duration_seconds)) data.draft.brief.duration_seconds = 600;
  const url = URL.createObjectURL(new Blob([JSON.stringify(data)],{type:"application/json"}));
  const a = node("a"); a.download = "physics-draft-"+Number(plan.id)+".json"; a.href=url; a.click();
  setTimeout(()=>URL.revokeObjectURL(url),1000);
}
function renderPlans(openId) {
  const container = $("plans");
  const open = new Set([...container.querySelectorAll("details[open]")].map(el => el.dataset.planId));
  if (openId != null) open.add(String(openId));
  const fragment = document.createDocumentFragment();
  for (const plan of plans) {
    if (!plan || typeof plan !== "object") continue;
    const id = String(plan.id ?? "");
    const title = plan.topic ?? dictionary().noData;
    const card = node("article", undefined, "plan");
    const details = node("details");
    details.dataset.planId = id;
    details.open = open.has(id);
    const summary = node("summary", title);
    const metadata = [
      plan.language === "id" ? "Bahasa Indonesia" : plan.language === "en" ? "English" : plan.language,
      Object.hasOwn(dictionary(), plan.status) ? dictionary()[plan.status] : plan.status,
    ].filter(Boolean).join(" · ");
    if (metadata) summary.append(node("small", metadata, "plan-meta"));
    const content = node("div", undefined, "plan-body");
    const actions = node("div", undefined, "plan-actions");
    const edit = node("button", dictionary().edit, "subtle");
    const remove = node("button", dictionary().delete, "subtle");
    const download = node("button", dictionary().export, "subtle");
    const backup = node("button",dictionary().exportDraft,"subtle");
    const view = node("button",dictionary().openDraft,"subtle");
    edit.type = remove.type = download.type = backup.type = view.type = "button";
    view.addEventListener("click", () => { details.open = true; summary.focus(); });
    backup.addEventListener("click", () => exportBackup(plan));
    edit.addEventListener("click", () => { if (!busy) editMode(plan); });
    remove.addEventListener("click", () => void deletePlan(plan));
    download.addEventListener("click", () => exportPlan(plan));
    actions.append(view, edit, backup, download, remove);
    const data = plan.plan;
    if (data?.worksheet) {
      for (const [key,answers] of [["worksheet",false],["answers",true]]) {
        const button = node("button",dictionary()[key],"subtle");
        button.type = "button";
        button.addEventListener("click",()=>exportWorksheet(plan,answers));
        actions.append(button);
      }
    }
    const sections = data && ["lesson_quality", "video_structure", "narration_draft", "source_notes", "learning_design", "ideas", "packaging", "outline", "production", "qa"].filter(k => data[k] !== undefined);

    if (data?.syllabus_reference) {
      const ref = data.syllabus_reference;
      content.append(node("p", ref.syllabus + " · " + ref.topic + " · " + ref.section, "quiet"));
    }
    const chapter = data?.book_chapter;
    if (chapter) {
      const row = node("div", undefined, "chapter-links");
      row.append(node("strong", chapter.chapter));
      for (const [key,label,host] of [
        ["reading_url", dictionary().reading, "sugeng-riyanto.github.io"],
        ["existing_video_for_language", dictionary().previousVideo, "www.youtube.com"],
      ]) {
        try {
          const u = new URL(chapter[key]);
          if (u.protocol !== "https:" || u.hostname !== host || u.username || u.password) continue;
          const a = node("a", label);
          a.href = u.href; a.target = "_blank"; a.rel = "noopener";
          row.append(a);
        } catch { /* invalid saved link */ }
      }
      content.append(row);
    }
    if (data?.narration_draft) content.append(referenceRow(data));
    if (data?.publication_target?.channel_name) content.append(node("p", dictionary().channel + ": " +
      data.publication_target.channel_name + ". " + dictionary().notConnected, "quiet"));
    if (Array.isArray(data?.pipeline)) {
      const steps = node("ol", undefined, "pipeline-steps");
      for (const step of data.pipeline) {
        const label = dictionary().stages[step.stage] ?? step.stage;
        steps.append(node("li", label, step.state === "needs_human_review" ? "review" : ""));
      }
      content.append(steps);
    }
    if (data?.narration_draft) content.append(node("p",dictionary().scriptNote,"quiet"));
    if (!data?.lesson_quality) content.append(node("p",dictionary().legacyReview,"quiet"));
    if (sections?.length) {
      for (const key of sections) {
        content.append(node("h3", prettyName(key)), renderValue(data[key]));
      }
    } else content.append(renderValue(data));
    if (data?.worksheet) {
      const worksheet = node("details");
      worksheet.append(node("summary",dictionary().worksheet), node("p",data.worksheet.scenario),
        ...(data.worksheet.practical_success_criteria ? [node("p",data.worksheet.practical_success_criteria)] : []),
        node("p",data.worksheet.focus+" · "+dictionary().focusItem+": "+data.worksheet.focus_item), renderValue(data.worksheet.questions), referenceRow(data));
      const key = node("details");
      key.append(node("summary",dictionary().answers), renderValue(data.worksheet.answer_key), referenceRow(data));
      if (data.worksheet.supporting_tasks?.length) {
        worksheet.append(node("h3",dictionary().supportingTasks),renderValue(data.worksheet.supporting_tasks.map(t=>t.goal)));
        key.append(node("h3",dictionary().supportingCriteria),renderValue(data.worksheet.supporting_tasks.map(t=>t.teacher_criteria)));
      }
      content.append(worksheet,key);
    }
    details.append(summary, content);
    card.append(details,actions,videoPanel(plan));
    fragment.append(card);
  }
  container.replaceChildren(fragment);
  refreshNarrationStatus();
}

function changeLocale(next) {
  locale = next;
  document.documentElement.lang = locale;
  for (const element of document.querySelectorAll("[data-label]")) {
    const key = element.dataset.label;
    if (Object.hasOwn(dictionary(), key)) {
      if (element.tagName === "OPTGROUP") element.label = dictionary()[key];
      else element.textContent = dictionary()[key];
    }
  }
  for (const option of $("chapter").querySelectorAll("[data-book-en]")) {
    option.textContent = locale === "id" ? option.dataset.bookId : option.dataset.bookEn;
  }
  const button = $("locale-toggle");
  button.textContent = locale === "en" ? "Bahasa Indonesia" : "English";
  $("submit-plan").querySelector("[data-label]").textContent = dictionary()[isImport ? "importSave" : "run"];
  button.lang = locale === "en" ? "id" : "en";
  $("topic").placeholder = dictionary().placeholder;
  $("topic").setCustomValidity("");
  status(...currentStatus);
  $("catalogue-filter").options[0].textContent=dictionary().allSyllabi;
  searchCatalogue();
  renderProvider();
  renderPlans();
}

async function api(url, options = {}) {
  const { headers, ...rest } = options;
  const res = await fetch(url, {
    ...rest, headers: { Accept: "application/json", ...headers },
    cache: "no-store", credentials: "same-origin",
  });
  if (!res.ok) { const body = await res.json().catch(()=>({})); throw new Error(body.code || (/^[a-z_]+$/.test(body.error) ? body.error : String(res.status))); }
  return res.status === 204 ? null : res.json();
}

async function refresh({ announce = true } = {}) {
  const request = ++fetchRevision;
  $("refresh-plans").disabled = true;
  if (announce) status("loading");
  try {
    const result = await api("/api/plans");
    if (request !== fetchRevision) return;
    const list = Array.isArray(result) ? result : result?.plans;
    if (!Array.isArray(list)) throw new Error("Invalid list");
    plans = list;
    renderPlans();
    for (const item of plans) void pollVideo(item.id);
    if (announce) status(plans.length ? "" : "empty");
  } catch {
    if (request === fetchRevision) status("readError", "error");
  } finally {
    if (request === fetchRevision) $("refresh-plans").disabled = false;
  }
}

$("locale-toggle").addEventListener("click", () => changeLocale(locale === "en" ? "id" : "en"));
function mayReplaceForm() {
  return !$("topic").value.trim() || window.confirm(dictionary().importReplace);
}
$("new-draft").addEventListener("click",()=> {
  if (busy || !mayReplaceForm()) return;
  editMode(null); status(""); $("topic").focus();
});
$("import-draft").addEventListener("click",()=> { if (!busy) $("import-file").click(); });
$("import-file").addEventListener("change",async event=>{
  const field = event.target;
  const file = field.files[0];
  field.value = "";
  if (!file || busy || !mayReplaceForm()) return;
  if (file.size > 128 * 1024) { status("importInvalid","error"); return; }
  busy = true;
  $("import-draft").disabled = true;
  try {
    const body = await file.text();
    const staged = await api("/api/plans/import-preview",{method:"POST",headers:{"Content-Type":"application/json"},body});
    editMode(staged,true);
    status("importReady");
  } catch { status("importInvalid","error"); }
  finally { busy = false; $("import-draft").disabled = false; refreshNarrationStatus(); }
});
$("cancel-edit").addEventListener("click", () => { if (!busy) editMode(null); });
$("refresh-plans").addEventListener("click", () => { if (!busy) void refresh(); });
$("catalogue-filter").addEventListener("change",searchCatalogue);
$("example-topic").addEventListener("click",()=>{
  const example=searchable.find(x=>x.section.id==="cam-0625-26-28-02-1");
  if(example)selectCatalogue(example);
});
$("catalogue-clear").addEventListener("click",()=>{
  $("syllabus-section").value="";
  $("topic").value="";
  $("objective").value="";
  supportingGoals=[];
  refreshLearning();
  $("catalogue-search").focus();
});
$("goal-variant").addEventListener("change",()=>{
  const variant=displayedGoals?.data.variants.find(x=>variantKey(x)===$("goal-variant").value);
  if(variant) $("goal-variant-text").textContent=variant.goal;
});
$("use-goal").addEventListener("click",()=>{
  if(!displayedGoals)return;
  $("objective").value=displayedGoals.selected.goal;
  status("appliedGoal");
});
$("apply-goal-variant").addEventListener("click",()=>{
  const v=displayedGoals?.data.variants.find(x=>variantKey(x)===$("goal-variant").value);
  if(!v)return;
  $("depth").value=v.depth;
  refreshLearning(v.bloom,v.command);
  $("objective").value=v.goal;
  status("appliedGoal");
});
$("topic").addEventListener("input", event => {
  event.target.setCustomValidity("");
  clearTimeout(goalTimer);
  goalTimer=setTimeout(refreshNarrationStatus,250);
});
for (const id of ["depth","language","syllabus-section"]) $(id).addEventListener("change",()=>refreshLearning());
for (const id of ["bloom","command"]) $(id).addEventListener("change",refreshNarrationStatus);
$("open-existing").addEventListener("click", () => {
  if (busy || !existingDraft) return;
  const plan = existingDraft;
  editMode(plan);
  renderPlans(plan.id);
});
refreshLearning();
$("plan-form").addEventListener("submit", async event => {
  event.preventDefault();
  if (busy || existingDraft) return;
  const makeVideo = !isImport && event.submitter?.id === "submit-plan";
  const input = $("topic");
  const topic = input.value.trim();
  if ([...topic].length < 3) {
    input.setCustomValidity(dictionary().required);
    $("catalogue-search").focus();
    status("required","error");
    return;
  }
  const lines = id => $(id).value.split(/\r?\n/).map(x=>x.trim()).filter(Boolean);
  const questions = lines("worksheet-questions"), answers = lines("worksheet-answers");
  if ((questions.length || answers.length) && (questions.length !== 3 || answers.length !== 3)) {
    status("worksheetInvalid","error"); $("worksheet-edit").open = true; $("worksheet-questions").focus(); return;
  }
  busy = true;
  ++fetchRevision;
  $("submit-plan").disabled = true;
  $("refresh-plans").disabled = true;
  input.readOnly = true;
  status("saving");
  try {
    const isEdit = editingId !== null;
    const url = isEdit ? "/api/plans/" + encodeURIComponent(editingId) : "/api/plans";
    const result = await api(url, {
      method: isEdit ? "PUT" : "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ topic, language: $("language").value, brief: {
        duration_seconds: Number($("duration").value), angle: $("angle").value,
        audience: $("audience").value, objective: $("objective").value, chapter_id: $("chapter").value, syllabus_section_id: $("syllabus-section").value, depth: $("depth").value,
        bloom: $("bloom").value, command: $("command").value,
        source_note: $("source-note").value, source_label: sourceLabel, supporting_goals:supportingGoals,
        worksheet: {scenario:$("worksheet-scenario").value, questions, answers},
        narration: {introduction:$("script-intro").value, main:$("script-main").value, closing:$("script-close").value},
      }}),
    });
    const created = result?.id != null ? result : result?.record;
    if (created?.id != null) {
      videoState.delete(String(created.id));
      plans = [created, ...plans.filter(plan => plan.id !== created.id)];
      renderPlans(created.id);
    }
    editMode(null);
    status(isEdit ? "updated" : "saved");
    if (created?.id == null) await refresh({ announce: false });
    else if (makeVideo) await startVideo(created.id,true);
  } catch (error) {
    if (error.message === "duplicate_draft") { await refresh({announce:false}); status("duplicate","error"); }
    else status("writeError", "error");
  } finally {
    busy = false;
    input.readOnly = false;
    refreshNarrationStatus();
    $("refresh-plans").disabled = false;
  }
});

let sourceLabel = "";
$("read-source").addEventListener("click",async()=>{
  const file=$("source-file").files[0];
  const link=$("source-link").value.trim();
  const kind=file?.name.split(".").at(-1)?.toLowerCase() || "link";
  const feedback=$("source-feedback");
  if ((!file && !link) || file?.size>10*1024*1024) { feedback.textContent=dictionary().sourceFail; return; }
  $("read-source").disabled=true;
  feedback.textContent=dictionary().sourceWait;
  try {
    const response=await api("/api/source/preview",{method:"POST",headers:{"X-Creator-Source":kind},body:file||link});
    $("source-note").value=[...response.source_text].slice(0,3500).join("");
    sourceLabel=(file?.name || (locale==="id"?"Dokumen Google Drive":"Google Drive document")).slice(0,160);
    feedback.textContent=dictionary()[response.limited ? "sourceLimited" : "sourceRead"];
  } catch { feedback.textContent=dictionary().sourceFail; }
  finally { $("read-source").disabled=false; }
});


let providerResult = null, providerRevision = 0;
function renderProvider() {
  const labels = dictionary().providerState;
  const enabled = $("provider").value === "vidiq";
  $("vidiq-control").hidden = !enabled;
  $("vidiq-check").disabled = providerResult?.state === "checking";
  $("vidiq-feedback").textContent = !providerResult ? "" : providerResult.state === "connected"
    ? labels.connected + (providerResult.unlimited ? labels.unlimited : String(providerResult.credits))
    : labels[providerResult.state] || labels.unavailable;
}
$("provider").value = "local";
$("provider").addEventListener("change", () => { ++providerRevision; providerResult = null; renderProvider(); });
$("vidiq-check").addEventListener("click", async () => {
  if ($("provider").value !== "vidiq" || providerResult?.state === "checking") return;
  const request = ++providerRevision;
  providerResult = {state:"checking"};
  renderProvider();
  const result = await api("/api/vidiq/balance",{method:"POST",headers:{"X-Creator-vidIQ":"balance"}}).catch(()=>({state:"unavailable"}));
  if (request === providerRevision) { providerResult = result; renderProvider(); }
});
renderProvider();

const videoState = new Map(), videoOpen = new Set(), activePoll = new Set(), videoMessages = new Map();
const activeRender = ["queued","preparing","narration","slides","encoding","verification"];
const publishActive = ["checking","uploading"];
function endpoint(id) { return "/api/plans/" + Number(id) + "/video"; }
function videoText(code) { return dictionary().videoErrors[code] || dictionary().unknownVideo; }
async function pollVideo(id) {
  const key=String(id);
  if (activePoll.has(key)) return;
  activePoll.add(key);
  try {
    const v=await api(endpoint(id));
    const prev=videoState.get(key);
    videoState.set(key,v);
    for (const panel of $("plans").querySelectorAll(".media-panel")) {
      if (panel.dataset.videoId===key && JSON.stringify(prev)!==JSON.stringify(v)) fillVideo(panel,id);
    }
    if (activeRender.includes(v.stage) || publishActive.includes(v.youtube?.stage)) {
      setTimeout(()=>void pollVideo(id),1400);
    }
  } catch {
    for (const panel of $("plans").querySelectorAll(".media-panel")) {
      if (panel.dataset.videoId===key) fillVideo(panel,id);
    }
  } finally { activePoll.delete(key); }
}
async function startVideo(id, scroll) {
  const key=String(id);
  videoOpen.add(key);
  videoMessages.delete(key);
  for (const panel of $("plans").querySelectorAll(".media-panel")) {
    if (panel.dataset.videoId===key) {panel.open=true; if(scroll) panel.scrollIntoView({block:"start"});}
  }
  try { await api(endpoint(id),{method:"POST",headers:{"X-Creator-Video":"1"}}); }
  catch(e) { videoMessages.set(key,e.message); }
  await pollVideo(id);
  setTimeout(()=>void pollVideo(id),350);
  for (const panel of $("plans").querySelectorAll(".media-panel")) {
    if (panel.dataset.videoId===key && videoMessages.has(key)) fillVideo(panel,id);
  }
}
function mediaLink(url,label,download=true) {
  const a=node("a",label,"subtle");
  a.href=url;
  if(download) a.download="";
  else {a.target="_blank";a.rel="noopener noreferrer";}
  return a;
}
function button(label,action) {
  const e=node("button",label,"subtle");e.type="button";e.addEventListener("click",action);return e;
}
function videoPanel(plan) {
  const id=plan.id,key=String(id);
  const outer=node("details",undefined,"media-panel");
  outer.dataset.videoId=key;
  outer.open=videoOpen.has(key);
  outer.addEventListener("toggle",()=>{if(outer.open){videoOpen.add(key);void pollVideo(id);}else videoOpen.delete(key);});
  fillVideo(outer,id);
  return outer;
}
function fillVideo(panel,id) {
  const lang=dictionary(),key=String(id),s=videoState.get(key)||{stage:"idle"};
  const posted=s.youtube?.stage;
  const summary=node("summary",(s.checklist_generated ? "✓ " : "")+lang.openPreview);
  const body=node("section",undefined,"media-body");
  const check=node("input");check.type="checkbox";check.checked=s.checklist_generated===true;check.disabled=true;
  const complete=node("label");complete.append(check,node("span",lang.generated));
  const progress=node("p",lang.stageNames[s.stage]||lang.stageNames.idle,"quiet");progress.setAttribute("role","status");
  body.append(complete,progress);
  const order=["preparing","narration","slides","encoding","verification","ready"];
  const steps=node("ol",undefined,"media-stages");
  const at=order.indexOf(s.stage);
  order.forEach((k,i)=>{
    const step=node("li",(i<at||s.stage==="ready"?"✓ ":"")+lang.stageNames[k]);
    if (at===i) step.setAttribute("aria-current","step");
    steps.append(step);
  });
  body.append(steps);

  if (s.stale && s.stage==="ready") body.append(node("p",lang.staleVideo,"quiet"));
  if (videoMessages.has(key) || s.error) body.append(node("p",videoText(videoMessages.get(key)||s.error),"quiet"));
  const render=button(lang.renderVideo,()=>{render.disabled=true;void startVideo(id,false);});
  render.disabled=activeRender.includes(s.stage)||publishActive.includes(posted)||s.checklist_generated===true||posted==="sent"||posted==="unknown";
  if(!s.checklist_generated) body.append(render);
  if (s.checklist_generated) {
    const url=ext=>endpoint(id)+"/assets/"+ext+"?v="+encodeURIComponent(s.version);
    const video=node("video");video.controls=true;video.preload="metadata";video.playsInline=true;
    video.src=url("preview.mp4");video.poster=url("thumbnail.jpg");
    const track=node("track");track.src=url("captions.vtt");track.kind="captions";
    track.srclang=s.metadata.default_language;track.label=track.srclang==="id"?"Bahasa Indonesia":"English";video.append(track);
    const duration=Number(s.metadata.duration_seconds)||0;
    body.append(node("p",lang.previewHelp,"quiet"),node("p",lang.localVoice,"quiet"),video,node("p",duration.toFixed(1)+" s"));
    const thumb=node("img");thumb.src=url("thumbnail.jpg");thumb.alt=lang.thumbnail;thumb.loading="lazy";
    const media=node("div",undefined,"media-actions");
    media.append(mediaLink(url("download.mp4"),lang.mp4),mediaLink(url("thumbnail.jpg"),lang.thumbnail),mediaLink(url("captions.vtt"),lang.captionsDownload));
    body.append(thumb,media,node("h3",s.metadata.title));
    body.append(node("p",s.metadata.description,"media-description"),node("p",(s.metadata.tags||[]).join(" · "),"quiet"));
    const clip=button(lang.copyDescription,async()=>{try{await navigator.clipboard.writeText(s.metadata.description);clip.textContent=lang.copied;}catch{}});
    body.append(clip,mediaLink("https://studio.youtube.com/channel/UCwWKL24pCVZB0EgMgQkN8vA",lang.openStudio,false));
    if (s.metadata.scaffold) body.append(node("p",lang.incompleteScript,"quiet"));
    if (!s.youtube_configured) body.append(node("p",lang.connectYouTube,"quiet"),
      mediaLink("https://github.com/sugeng-riyanto/Physics-Ecosystem/blob/main/docs/VIDEO-RENDER.md#hubungkan-youtube-studio",lang.references,false));
    if (posted==="sent") {
      const id=s.youtube.video_id;
      if (/^[A-Za-z0-9_-]{11}$/.test(id)) body.append(mediaLink("https://studio.youtube.com/video/"+id+"/edit",lang.sentVideo,false));
      body.append(node("p",s.youtube.confirmed?s.youtube.actual_visibility:lang.privacyPending,"quiet"));
      if(!s.youtube.thumbnail) body.append(node("p",lang.thumbPending,"quiet"));
    } else if (posted==="unknown") body.append(node("p",lang.unknownVideo,"quiet"));
    else if (publishActive.includes(posted)) body.append(node("p",lang.pendingVideo,"quiet"));
    else {
      if(posted==="failed") body.append(node("p",videoText(s.youtube.error),"quiet"));
      const visibility=node("select"),audience=node("select"),review=node("input");review.type="checkbox";
      setOptions(visibility,[["private","Private"],["public","Public"]],"private");
      setOptions(audience,[["",lang.chooseAudience],["kids",lang.kids],["general",lang.general]],"");
      const box=node("div",undefined,"publish-options");
      for(const [name,input] of [[lang.privacy,visibility],[lang.audienceFlag,audience],[lang.approveVideo,review]]) {
        const l=node("label",name);
        l.append(input);box.append(l);
      }
      const checks=[["audio","qcAudio"],["visual","qcVisual"],["lesson","qcLesson"],["rights","qcRights"]].map(([id,label])=>{
        const field=node("input");field.type="checkbox";
        const item=node("label");item.append(field,node("span",lang[label]));box.append(item);
        return [id,field];
      });
      const publish=button(lang.publishVideo,async()=>{
        if(!review.checked || !audience.value || publish.disabled)return;
        publish.disabled=true;
        videoMessages.delete(key);
        try{await api(endpoint(id)+"/publish",{method:"POST",headers:{"X-Creator-Video":"1","Content-Type":"application/json"},
          body:JSON.stringify({version:s.version,privacy:visibility.value,audience:audience.value,reviewed:true,checks:checks.filter(([,input])=>input.checked).map(([id])=>id)})});}
        catch(e){videoMessages.set(key,e.message);}
        await pollVideo(id);
        setTimeout(()=>void pollVideo(id),350);
        if(videoMessages.has(key))fillVideo(panel,id);
      });
      const enable=()=>{publish.disabled=!s.youtube_configured||s.metadata.scaffold||!review.checked||!audience.value||checks.some(([,input])=>!input.checked);};
      review.addEventListener("change",enable);audience.addEventListener("change",enable);for(const [,input] of checks)input.addEventListener("change",enable);enable();
      box.append(publish);body.append(box);
    }
  }
  panel.replaceChildren(summary,body);
}
void refresh();
