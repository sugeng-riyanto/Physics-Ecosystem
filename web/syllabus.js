(() => {
  "use strict";

  const root = document.getElementById("syllabus-board");
  if (!root) return;

  const labels = {
    en: {
      topicDepth: "Depth for this topic", fullDepth: "Compare all levels in the syllabus guide",
      title: "Syllabus checklist", eyebrow: "CURRICULUM",
      intro: "Browse topics, track your progress, or start a content plan from a section.",
      select: "Syllabus", source: "Open official source", done: "completed", map: "Download syllabus map",
      groups: {cambridge: "Cambridge", ib: "International Baccalaureate", csca: "CSCA", indonesia: "Kurikulum Indonesia", osn: "OSN Indonesia"},
      use: "Use for a plan", loading: "Loading syllabi…",
      error: "Syllabi could not be loaded.", retry: "Try again",
      empty: "No syllabi available yet.", noTopics: "No topics in this syllabus.",
      noSections: "No sections in this topic.",
      pathway: "Basic → Advanced: command words and practical work", depthMap: "Download learning-depth guide", priority: "Key content", practical: "Practical focus", evidence: "Evidence of learning", commands: "Prompt verbs", sourceDepth: "Assessment / curriculum source",
      stored: "This checklist records your progress, not certification.",
      unavailable: "Browser storage is unavailable. Changes last only until you close or reload this page.",
    },
    id: {
      topicDepth: "Kedalaman untuk topik ini", fullDepth: "Bandingkan semua level di panduan silabus",
      title: "Daftar periksa silabus", eyebrow: "KURIKULUM",
      intro: "Jelajahi topik, catat kemajuan, atau buat rencana konten dari satu bagian silabus.",
      select: "Silabus", source: "Buka sumber resmi", done: "selesai", map: "Unduh peta silabus",
      groups: {cambridge: "Cambridge", ib: "International Baccalaureate", csca: "CSCA", indonesia: "Kurikulum Indonesia", osn: "OSN Indonesia"},
      use: "Pakai untuk rencana", loading: "Memuat silabus…",
      error: "Silabus tidak dapat dimuat.", retry: "Coba lagi",
      empty: "Belum ada silabus.", noTopics: "Silabus ini belum memiliki topik.",
      noSections: "Topik ini belum memiliki bagian.",
      pathway: "Dasar → Lanjut: kata kerja soal dan praktikum", depthMap: "Unduh panduan kedalaman", priority: "Konsep inti", practical: "Fokus praktikum", evidence: "Bukti pemahaman", commands: "Kata kerja soal", sourceDepth: "Sumber asesmen / kurikulum",
      stored: "Daftar ini mencatat kemajuan pribadi, bukan sertifikasi.",
      unavailable: "Penyimpanan browser tidak tersedia. Perubahan hanya berlaku sampai halaman ditutup atau dimuat ulang.",
    },
  };
  const key = "creator-lab-syllabus-progress-v1";
  const openTopics = new Set();
  let storedLocally = true;
  let checked = restore();
  let syllabi = [];
  let learning = {};
  let selectedId = "";
  let drafted = new Set();
  let state = "loading";
  let request = 0;

  function restore() {
    try {
      const records = JSON.parse(localStorage.getItem(key) || "[]");
      return new Set(Array.isArray(records) ? records.filter(record => typeof record === "string") : []);
    } catch {
      storedLocally = false;
      return new Set();
    }
  }

  function persist() {
    try {
      localStorage.setItem(key, JSON.stringify([...checked]));
      storedLocally = true;
    } catch {
      storedLocally = false;
    }
  }

  function el(tag, text, cls) {
    const element = document.createElement(tag);
    if (text !== undefined) element.textContent = text;
    if (cls) element.className = cls;
    return element;
  }

  const ui = () => labels[document.documentElement.lang.toLowerCase().split("-")[0]] || labels.en;
  const sectionKey = (syllabus, section) => JSON.stringify([syllabus.id, section.id]);
  const expansionKey = (syllabus, index) => JSON.stringify([syllabus.id, index]);

  function normalize(raw) {
    if (!Array.isArray(raw)) throw Error("Invalid syllabus response");
    return raw.filter(s => s && typeof s.id === "string" && typeof s.title === "string").map(s => ({
      id: s.id, title: s.title, group: s.group, sourceUrl: s.source_url, language: s.language === "id" ? "id" : "en",
      topics: (Array.isArray(s.topics) ? s.topics : []).filter(t => t && typeof t.title === "string").map(t => ({
        title: t.title,
        sections: (Array.isArray(t.sections) ? t.sections : []).filter(x => x && typeof x.id === "string" && typeof x.title === "string"),
      })),
    }));
  }

  function officialLink(syllabus, copy) {
    if (typeof syllabus.sourceUrl !== "string") return null;
    try {
      const url = new URL(syllabus.sourceUrl);
      if (url.protocol !== "https:" || url.username || url.password) return null;
      const link = el("a", copy.source, "syllabus-source");
      link.href = url.href;
      link.target = "_blank";
      link.rel = "noopener noreferrer";
      return link;
    } catch { return null; }
  }

  function useSection(section, language) {
    const topic = document.getElementById("topic");
    const hidden = document.getElementById("syllabus-section");
    if (!topic || !hidden) return;
    topic.value = section.title;
    topic.dispatchEvent(new Event("input", { bubbles: true }));
    hidden.value = section.id;
    const contentLanguage = document.getElementById("language");
    if (contentLanguage) {
      contentLanguage.value = language;
      contentLanguage.dispatchEvent(new Event("change", { bubbles: true }));
    }
    hidden.dispatchEvent(new Event("change", { bubbles: true }));
    topic.scrollIntoView({ block: "center" });
    topic.focus({ preventScroll: true });
  }

  function render(preferSelect = false) {
    const copy = ui();
    root.setAttribute("aria-label", copy.title);
    root.classList.add("syllabus-board");
    const heading = el("div", undefined, "syllabus-heading");
    heading.append(el("p", copy.eyebrow, "syllabus-kicker"), el("h2", copy.title), el("p", copy.intro));
    const content = el("div");
    if (state === "loading") {
      const loading = el("p", copy.loading, "syllabus-note");
      loading.setAttribute("role", "status");
      content.append(loading);
    } else if (state === "error") {
      const error = el("p", copy.error, "syllabus-note");
      error.setAttribute("role", "alert");
      const retry = el("button", copy.retry, "syllabus-action");
      retry.type = "button";
      retry.addEventListener("click", load);
      content.append(error, retry);
    } else if (!syllabi.length) {
      content.append(el("p", copy.empty, "syllabus-note"));
    } else {
      const active = syllabi.find(x => x.id === selectedId) || syllabi[0];
      selectedId = active.id;
      const select = el("select");
      select.id = "syllabus-picker";
      const groups = new Map();
      for (const syllabus of syllabi) {
        const option = el("option", syllabus.title);
        option.value = syllabus.id;
        option.lang = syllabus.language;
        const label = Object.hasOwn(copy.groups, syllabus.group) ? copy.groups[syllabus.group] : "";
        if (label) {
          if (!groups.has(label)) {
            const group = el("optgroup");
            group.label = label;
            groups.set(label, group);
            select.append(group);
          }
          groups.get(label).append(option);
        } else select.append(option);
      }
      select.value = selectedId;
      select.addEventListener("change", () => { selectedId = select.value; render(true); });
      const label = el("label", copy.select);
      label.htmlFor = select.id;
      const controls = el("div", undefined, "syllabus-controls");
      const control = el("div");
      control.append(label, select);
      controls.append(control);
      const source = officialLink(active, copy);
      if (source) controls.append(source);
      const mapLink = el("a", copy.map, "syllabus-source");
      mapLink.href = "/syllabus-map.md";
      mapLink.download = "Physics-Ecosystem-Syllabus-Map.md";
      controls.append(mapLink);
      content.append(controls);
      const depthGuide = el("a", copy.depthMap, "syllabus-source");
      depthGuide.href = "/learning-depth.md";
      depthGuide.download = "Physics-Ecosystem-Learning-Depth.md";
      controls.append(depthGuide);
      const learned = Object.hasOwn(learning, active.id) ? learning[active.id] : null;
      if (learned) {
        const card = el("details", undefined, "syllabus-topic syllabus-depth-card");
        card.append(el("summary", copy.pathway));
        const wrap = el("div", undefined, "syllabus-depth-wrap");
        const note = el("p", learned.command_note, "syllabus-note");
        note.lang = learned.language;
        const practicalContext = el("p", learned.practical_context, "syllabus-note");
        practicalContext.lang = learned.language;
        wrap.append(note, practicalContext);
        const link = officialLink({sourceUrl:learned.source_url}, {source:copy.sourceDepth});
        if (link) wrap.append(link);
        const stages = learned.language === "id" ? ["Dasar","Menengah","Lanjut"] : ["Basic","Intermediate","Advanced"];
        ["basic","intermediate","advanced"].forEach((key,index) => {
          const row = learned.levels?.[key];
          if (!row) return;
          const group = el("div", undefined, "syllabus-depth-step");
          group.append(el("h3", stages[index]));
          for (const [label, value] of [[copy.commands,row.commands.join(" · ")],[copy.priority,row.priority],[copy.practical,row.practical],[copy.evidence,row.evidence]]) {
            const field = el("p");
            const content = el("span",value);
            content.lang = learned.language;
            field.append(el("strong",label + ": "),content);
            group.append(field);
          }
          wrap.append(group);
        });
        card.append(wrap);
        content.append(card);
      }

      const sections = active.topics.flatMap(t => t.sections);
      const progress = el("p", "", "syllabus-progress");
      progress.setAttribute("role", "status");
      const note = el("p", "", "syllabus-note");
      const refreshProgress = () => {
        const complete = sections.reduce((n, section) => n + Number(checked.has(sectionKey(active, section))), 0);
        progress.textContent = `${complete} / ${sections.length} ${copy.done}`;
        note.textContent = copy.stored + (storedLocally ? "" : " " + copy.unavailable);
      };
      content.append(progress);
      const list = el("div", undefined, "syllabus-topics");
      if (!active.topics.length) list.append(el("p", copy.noTopics, "syllabus-note"));
      active.topics.forEach((topic, index) => {
        const details = el("details", undefined, "syllabus-topic");
        const token = expansionKey(active, index);
        details.open = openTopics.has(token);
        details.addEventListener("toggle", () => {
          if (details.open) openTopics.add(token);
          else openTopics.delete(token);
        });
        const summary = el("summary", topic.title);
        summary.lang = active.language;
        details.append(summary);
        if (learned) {
          const depth = el("div",undefined,"topic-depth-inline");
          const label=el("label",copy.topicDepth);
          const picker=el("select");
          picker.id="topic-depth-"+index;
          label.htmlFor=picker.id;
          const names = learned.language === "id" ? ["Dasar","Menengah","Lanjut"] : ["Basic","Intermediate","Advanced"];
          for(const [i,key] of ["basic","intermediate","advanced"].entries()) {
            const option=el("option",names[i]);option.value=key;picker.append(option);
          }
          picker.value="intermediate";
          const info=el("p","","syllabus-note");
          const show=()=> {
            const lev=learned.levels[picker.value];
            const task=topic.sections.find(x=>typeof x.practical_task==="string");
            info.textContent=copy.commands+": "+lev.commands.join(" · ")+" | "+copy.evidence+": "+
              (task?.practical_evidence || lev.evidence);
          };
          picker.addEventListener("change",show);show();
          const guide=el("a",copy.fullDepth,"syllabus-source");guide.href="/learning-depth.md";guide.download="Physics-Ecosystem-Learning-Depth.md";
          depth.append(label,picker,info,guide);
          details.append(depth);
        }
        const rows = el("ul", undefined, "syllabus-sections");
        for (const section of topic.sections) {
          const id = sectionKey(active, section);
          const row = el("li");
          const check = el("input");
          check.type = "checkbox";
          check.checked = checked.has(id);
          const tick = el("label", undefined, "syllabus-tick");
          const caption = el("span", section.title);
          caption.lang = active.language;
          if (section.practical_task) {
            const wrap = el("span");
            wrap.append(caption, el("small", copy.practical + ": " + section.practical_task, "syllabus-example"),
              el("small", copy.evidence + ": " + section.practical_evidence, "syllabus-example"));
            tick.append(check,wrap);
          } else tick.append(check,caption);
          check.addEventListener("change", () => {
            if (check.checked) checked.add(id);
            else checked.delete(id);
            persist();
            refreshProgress();
          });
          const use = el("button", copy.use, "syllabus-action");
          use.type = "button";
          use.setAttribute("aria-label", copy.use + ": " + section.title);
          use.addEventListener("click", () => useSection(section, active.language));
          const generated = el("span", document.documentElement.lang === "id" ? "✓ Draf narasi" : "✓ Narration draft", "draft-badge");
          generated.dataset.draftSection = section.id;
          generated.hidden = !drafted.has(section.id);
          row.append(tick, generated, use);
          rows.append(row);
        }
        details.append(topic.sections.length ? rows : el("p", copy.noSections, "syllabus-note"));
        list.append(details);
      });
      content.append(list, note);
      refreshProgress();
    }
    root.replaceChildren(heading, content);
    if (preferSelect) document.getElementById("syllabus-picker")?.focus();
  }

  async function load() {
    const revision = ++request;
    state = "loading";
    render();
    try {
      const response = await fetch("/api/syllabi", { headers: { Accept: "application/json" }, credentials: "same-origin", cache: "no-store" });
      if (!response.ok) throw Error("Syllabus request failed");
      const loaded = normalize(await response.json());
      const depthResponse = await fetch("/api/learning-depth",{cache:"no-store"}).catch(() => null);
      if (depthResponse?.ok) learning = await depthResponse.json().catch(() => ({}));
      if (revision !== request) return;
      syllabi = loaded;
      state = "ready";
      document.dispatchEvent(new CustomEvent("syllabus-narration-data",{detail:{syllabi,profiles:learning}}));
    } catch {
      if (revision !== request) return;
      state = "error";
    }
    render();
  }

  document.addEventListener("narration-drafts",({detail})=>{
    drafted = new Set(detail);
    for (const badge of root.querySelectorAll("[data-draft-section]")) {
      badge.hidden = !drafted.has(badge.dataset.draftSection);
    }
  });
  new MutationObserver(() => render()).observe(document.documentElement, { attributes: true, attributeFilter: ["lang"] });
  void load();
})();
