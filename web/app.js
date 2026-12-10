"use strict";

const copy = {
  en: {
    chapterLabel: "Companion chapter", standalone: "Standalone video", chapter01: "AS Level 9702 · Topic 01: Physical Quantities", reading: "Read the chapter", previousVideo: "Existing companion video", channel: "Publishing destination", notConnected: "Automatic publishing is not connected.",
    handoff: "One brief → Ideas → Packaging → Outline → Production notes → Review",
    depth: "Learning depth", basic: "Basic · Remember and understand", intermediate: "Intermediate · Apply and analyse", advanced: "Advanced · Evaluate and create",
    duration: "Target duration", fiveMinutes: "5 minutes · Quick concept", tenMinutes: "10 minutes · Deep concept", fifteenMinutes: "15 minutes · Practical or multi-step",
    angle: "Opening approach", prediction: "Ask for a prediction", demonstration: "Show a demonstration", misconception: "Challenge a misconception",
    audience: "Audience (optional)", objective: "Learning goal (optional)", export: "Export Markdown",
    stages: {brief: "Brief", idea: "Ideas", packaging: "Packaging", outline: "Outline", production: "Production notes", review: "Human review required"},
    demo: "Local demo", eyebrow: "CREATOR LAB · WORKSPACE 01", hero: "From lesson to video.",
    intro: "Turn a physics topic into ideas, packaging, a shot outline, and a review checklist in one pass.",
    startLabel: "01 · BRIEF", createTitle: "New content plan", topicLabel: "Physics topic", placeholder: "e.g. Why does a pendulum keep time?",
    languageLabel: "Content language", run: "Generate plan", boundary: "Rule-based drafts only. No live channel data, paid calls, uploads, or publishing.",
    outLabel: "02 · OUTPUT", plansTitle: "Saved plans", refresh: "Refresh", footer: "Creator Lab · Physics Ecosystem", private: "Drafts stay in this workspace.",
    loading: "Loading plans…", empty: "No plans yet. Enter a topic to create the first draft.", readError: "Could not load plans. Try Refresh.",
    saving: "Generating your plan…", saved: "Plan created.", writeError: "Could not create a plan. Check the topic and try again.", required: "Enter a physics topic.", noData: "No draft details yet.",
    edit: "Edit draft", delete: "Delete", cancelEdit: "Cancel edit", update: "Save changes", updated: "Draft updated.", deleted: "Draft deleted.", confirmDelete: "Delete this draft? This cannot be undone.", deleteError: "Could not delete the draft.",
    ready: "Ready", draft: "Draft", completed: "Completed", pending: "Pending",
  },
  id: {
    chapterLabel: "Bab pendamping", standalone: "Video tanpa bab", chapter01: "AS Level 9702 · Topik 01: Besaran Fisika", reading: "Baca bab", previousVideo: "Video pendamping yang sudah tayang", channel: "Tujuan publikasi", notConnected: "Publikasi otomatis belum terhubung.",
    handoff: "Satu brief → Ide → Kemasan → Outline → Catatan produksi → Tinjauan",
    depth: "Kedalaman belajar", basic: "Dasar · Mengingat dan memahami", intermediate: "Menengah · Menerapkan dan menganalisis", advanced: "Lanjut · Mengevaluasi dan mencipta",
    duration: "Target durasi", fiveMinutes: "5 menit · Ringkas", tenMinutes: "10 menit · Konsep mendalam", fifteenMinutes: "15 menit · Praktikum atau soal bertahap",
    angle: "Cara membuka", prediction: "Minta prediksi", demonstration: "Tampilkan demonstrasi", misconception: "Bahas miskonsepsi",
    audience: "Audiens (opsional)", objective: "Tujuan belajar (opsional)", export: "Unduh Markdown",
    stages: {brief: "Brief", idea: "Ide", packaging: "Kemasan", outline: "Outline", production: "Catatan produksi", review: "Perlu tinjauan manusia"},
    demo: "Demo lokal", eyebrow: "CREATOR LAB · RUANG KERJA 01", hero: "Dari materi ke video.",
    intro: "Ubah topik fisika menjadi ide konten, kemasan video, rancangan adegan, dan daftar periksa dalam satu langkah.",
    startLabel: "01 · BRIEF", createTitle: "Rencana konten baru", topicLabel: "Topik fisika", placeholder: "Contoh: Mengapa bandul bisa mengukur waktu?",
    languageLabel: "Bahasa konten", run: "Buat rencana", boundary: "Draf berbasis aturan. Tanpa data kanal langsung, panggilan berbayar, unggahan, atau publikasi.",
    outLabel: "02 · HASIL", plansTitle: "Rencana tersimpan", refresh: "Muat ulang", footer: "Creator Lab · Physics Ecosystem", private: "Draf disimpan di ruang kerja ini.",
    loading: "Memuat rencana…", empty: "Belum ada rencana. Masukkan topik untuk membuat draf pertama.", readError: "Rencana tidak dapat dimuat. Coba Muat ulang.",
    saving: "Membuat rencana…", saved: "Rencana dibuat.", writeError: "Rencana tidak dapat dibuat. Periksa topik dan coba lagi.", required: "Masukkan topik fisika.", noData: "Belum ada rincian draf.",
    edit: "Edit draf", delete: "Hapus", cancelEdit: "Batal edit", update: "Simpan perubahan", updated: "Draf diperbarui.", deleted: "Draf dihapus.", confirmDelete: "Hapus draf ini? Tindakan ini tidak bisa dibatalkan.", deleteError: "Draf tidak dapat dihapus.",
    ready: "Siap", draft: "Draf", completed: "Selesai", pending: "Menunggu",
  },
};
const keyLabels = {
  en: { ideas: "Ideas", packaging: "Packaging", learning_design: "Learning design", outline: "Script outline", production: "Production notes", shot_outline: "Shot outline", quality_checks: "Quality checks", qa: "Quality checks", review: "Review", mode: "Mode", title: "Title", description: "Description", hook: "Hook" },
  id: { ideas: "Ide konten", packaging: "Kemasan video", learning_design: "Desain pembelajaran", outline: "Rancangan naskah", production: "Catatan produksi", shot_outline: "Rancangan adegan", quality_checks: "Daftar periksa", qa: "Daftar periksa", review: "Tinjauan", mode: "Mode", title: "Judul", description: "Deskripsi", hook: "Pembuka" },
};
const $ = id => document.getElementById(id);
let locale = "en", currentStatus = [], plans = [], fetchRevision = 0, busy = false, editingId = null;
const dictionary = () => copy[locale];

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

function editMode(plan) {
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
  $("cancel-edit").hidden = editingId === null;
  $("submit-plan").querySelector("[data-label]").textContent = dictionary()[editingId === null ? "run" : "update"];
  if (plan) $("topic").focus();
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
    $("refresh-plans").disabled = false;
  }
}

function exportPlan(plan) {
  const data = plan.plan;
  const plain = value => String(value ?? "").replace(/[<>&]/g, c => ({"<":"&lt;",">":"&gt;","&":"&amp;"})[c]);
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
    "## " + prettyName("outline"), "",
    ...(data.outline ?? []).map(beat => "- " + beat.start_seconds + "–" + beat.end_seconds + " s: " + (beat.part ? plain(beat.part) + " · " : "") + plain(beat.narration_beat) + " / " + plain(beat.shot)),
    "", "## " + prettyName("production"), "",
    ...Object.values(data.production ?? {}).filter(v => typeof v === "string").map(v => "- " + plain(v)),
    "", "## " + prettyName("qa"), "",
    ...(data.qa?.checklist ?? []).map(x => "- [ ] " + plain(x.label)), "",
  ].join("\n");
  const url = URL.createObjectURL(new Blob([out], {type: "text/markdown;charset=utf-8"}));
  const download = node("a");
  download.download = "creator-studio-" + Number(plan.id) + ".md";
  download.href = url;
  download.click();
  setTimeout(() => URL.revokeObjectURL(url),1000);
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
    const details = node("details", undefined, "plan");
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
    edit.type = remove.type = download.type = "button";
    edit.addEventListener("click", () => { if (!busy) editMode(plan); });
    remove.addEventListener("click", () => void deletePlan(plan));
    download.addEventListener("click", () => exportPlan(plan));
    actions.append(edit, download, remove);
    const data = plan.plan;
    const sections = data && ["learning_design", "ideas", "packaging", "outline", "production", "qa"].filter(k => data[k] !== undefined);
    content.append(actions);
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
    if (sections?.length) {
      for (const key of sections) {
        content.append(node("h3", prettyName(key)), renderValue(data[key]));
      }
    } else content.append(renderValue(data));
    details.append(summary, content);
    fragment.append(details);
  }
  container.replaceChildren(fragment);
}

function changeLocale(next) {
  locale = next;
  document.documentElement.lang = locale;
  for (const element of document.querySelectorAll("[data-label]")) {
    const key = element.dataset.label;
    if (Object.hasOwn(dictionary(), key)) element.textContent = dictionary()[key];
  }
  const button = $("locale-toggle");
  button.textContent = locale === "en" ? "Bahasa Indonesia" : "English";
  $("submit-plan").querySelector("[data-label]").textContent = dictionary()[editingId === null ? "run" : "update"];
  button.lang = locale === "en" ? "id" : "en";
  $("topic").placeholder = dictionary().placeholder;
  $("topic").setCustomValidity("");
  status(...currentStatus);
  renderPlans();
}

async function api(url, options = {}) {
  const { headers, ...rest } = options;
  const res = await fetch(url, {
    ...rest, headers: { Accept: "application/json", ...headers },
    cache: "no-store", credentials: "same-origin",
  });
  if (!res.ok) throw new Error(String(res.status));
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
    if (announce) status(plans.length ? "" : "empty");
  } catch {
    if (request === fetchRevision) status("readError", "error");
  } finally {
    if (request === fetchRevision) $("refresh-plans").disabled = false;
  }
}

$("locale-toggle").addEventListener("click", () => changeLocale(locale === "en" ? "id" : "en"));
$("cancel-edit").addEventListener("click", () => { if (!busy) editMode(null); });
$("refresh-plans").addEventListener("click", () => { if (!busy) void refresh(); });
$("topic").addEventListener("input", event => event.target.setCustomValidity(""));
$("plan-form").addEventListener("submit", async event => {
  event.preventDefault();
  if (busy) return;
  const input = $("topic");
  const topic = input.value.trim();
  if ([...topic].length < 3) {
    input.setCustomValidity(dictionary().required);
    input.reportValidity();
    return;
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
      }}),
    });
    const created = result?.id != null ? result : result?.record;
    if (created?.id != null) {
      plans = [created, ...plans.filter(plan => plan.id !== created.id)];
      renderPlans(created.id);
    }
    editMode(null);
    status(isEdit ? "updated" : "saved");
    if (created?.id == null) await refresh({ announce: false });
  } catch {
    status("writeError", "error");
  } finally {
    busy = false;
    input.readOnly = false;
    $("submit-plan").disabled = false;
    $("refresh-plans").disabled = false;
  }
});

void refresh();
