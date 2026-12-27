/*
Physics Ecosystem: source-only private local review flipbook adapter.
REVIEW-HOLD: no published page or PDF is replaced; no private file IDs, links,
or bytes here. Read existing index.html and manifest.json from the gh-pages
branch into a LOCAL work folder. Do not commit generated HTML/config/PDFs.
Usage:
  node local-review-generator.mjs ORIGINAL.html ORIGINAL-manifest.json SYLLABUS PAGE_COUNT OUTPUT.html
Do not embed SHA or private manifest values in public code. The local manifest
is selected separately in the browser: {version:'R6.2',books:{'0625':{pages:441,
sha256:'64 hex characters'}}}. The exact manifest is supplied privately to staff.
Use ONLY Mozilla's verified current stable prebuilt PDF.js v6.5.438 release,
https://github.com/mozilla/pdf.js/releases/tag/v6.5.438. Place official distribution
in ./vendor/ (build/pdf.mjs, build/pdf.worker.mjs, cmaps/, standard_fonts/, wasm/,
iccs/ where supplied; preserve LICENSE and record asset SHA). Never vendor the
legacy 3.11.174 code. Exact PDF hash checked against locally selected private manifest is mandatory. This ESM migration has
source-level checks only; no browser or actual PDF rendering approval yet.
Start a loopback-only static server in the output folder, not public hosting:
  python -m http.server 8765 --bind 127.0.0.1
Open the HTML, choose the authorized PDF. The browser does not upload the file.
Legacy video button opens the existing public reader in a separate tab only;
no inline remote iframe or third-party script while a private PDF is selected.
Verified transformation and script syntax on all 3 original student readers;
Actual preliminary synthetic 3-page desktop/mobile and exact 441-page IGC
reader tests passed hash, navigation and zoom, but showed a worker-relative
404 for qcms_bg.wasm. Absolute same-origin asset directories now prevent that
resolution error; repeat actual network and render tests before release.
mocked PDF-outline boundary, invalid destination, missing outline and HTML
escaping checks pass. Browser/file rendering, device, print and release HOLD.
Before review delivery test a synthetic PDF, wrong-hash rejection, correct exact
authorized file, page 1/middle/last, zoom, spread/one page, mobile touch and network.
No deployment or merge in this change.
*/
import {readFileSync,writeFileSync} from "node:fs";
import {resolve} from "node:path";
import {fileURLToPath} from "node:url";
import {createHash} from "node:crypto";
function patch(s,code,pages,sourceVideos){
if (!['0893','0625','9702'].includes(code) || !Number.isInteger(pages) || pages<2 || !Array.isArray(sourceVideos)) throw Error('Invalid private local review configuration');
const once=(a,b)=>{if(typeof a==="string"){if(s.split(a).length!==2)throw Error("missing/multiple "+a);s=s.replace(a,b)}else{const q=s.match(a);if(!q)throw Error("missing "+a);s=s.replace(a,b)}};
once('<script src="https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js"></script>','');
once('<script>', '<script type="module">\n    import * as pdfjsLib from "./vendor/build/pdf.mjs";');
once('pdfjsLib.GlobalWorkerOptions.workerSrc = "https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js";','pdfjsLib.GlobalWorkerOptions.workerSrc = new URL("./vendor/build/pdf.worker.mjs", location.href).href;\n    if (pdfjsLib.version !== "6.5.438") throw Error("Unexpected PDF.js vendor version.");');
once(/<meta name="description" content="[^"]*" \/>/,`<meta name="description" content="Private R6.2 REVIEW-HOLD viewer for ${code}; ${pages} pages, not publication." />\n  <meta name="referrer" content="no-referrer" />`);
once(/<title>(.*?)<\/title>/,`<title>$1 — Private R6.2 REVIEW-HOLD</title>`);
once(/<div class="book-sub">.*?<\/div>/,`<div class="book-sub">R6.2 PRIVATE REVIEW-HOLD &bull; ${pages} pages</div>`);
once(/<a class="brand-link" href="\.\.\/\.\.\/" title="[^"]+">/,`<a class="brand-link" href="https://sugeng-riyanto.github.io/Physics-Ecosystem/flipbook/${code}/" target="_blank" rel="noopener noreferrer" title="Open existing public edition (unchanged)">`);
once(/<a class="icon-btn" href="[^"]+" target="_blank" rel="noopener" title="[^"]+PDF[^"]*">([\s\S]*?)<\/a>/,`<button class="icon-btn" id="reviewSelectAgain" title="Choose a different authorized PDF (reloads this local viewer)">$1</button>`);
s=s.replace(/(id="(?:pageInput|pageScrubber)"[^>]*?max=")\d+"/g,`$1${pages}"`).replace(/id="totalPagesLabel">\d+/g,`id="totalPagesLabel">${pages}`).replace(/Table of Contents \(\d+ pp\.\)/g,`Table of Contents (${pages} pp.)`).replace(/totalPages: \d+,/,`totalPages: ${pages},`);
once('<body>',`<body><section id="reviewGate" role="dialog" aria-modal="true" aria-labelledby="reviewTitle" style="position:fixed;inset:0;z-index:99999;display:grid;place-items:center;overflow-y:auto;background:#061a2d;color:#fff;padding:20px"><div style="max-width:560px;max-height:calc(100dvh - 40px);overflow:auto;background:#102d42;border:1px solid #54c6e6;border-radius:20px;padding:26px;box-shadow:0 18px 60px #0008"><div style="color:#54c6e6;font-weight:700;margin-bottom:8px">PHYSICS ECOSYSTEM | ${code}</div><h1 id="reviewTitle" style="font-size:25px;line-height:1.25;margin:0 0 12px">R6.2 private review flipbook</h1><p>This local viewer reads the exact ${pages}-page REVIEW-HOLD student PDF from your device. It does not upload the PDF or change the public edition. Final scientific and release gates remain pending.</p><label for="reviewManifestFile" style="display:block;margin:16px 0 6px;font-weight:700">1. Select private R6.2 review manifest (.json)</label><input id="reviewManifestFile" type="file" accept="application/json,.json" style="width:100%;max-width:100%;color:#fff"><p id="manifestStatus" role="status" aria-live="polite" style="margin:8px 0;color:#d2edf5">Choose the manifest from your authorized private folder.</p><label for="reviewFile" style="display:block;margin:16px 0 6px;font-weight:700">2. Select matching R6.2 student PDF</label><input id="reviewFile" type="file" accept="application/pdf,.pdf" disabled style="width:100%;max-width:100%;color:#fff"><p id="reviewStatus" role="status" aria-live="polite" style="min-height:2em;color:#d2edf5"></p><p style="font-size:13px">The reader checks the PDF fingerprint against the manifest you select. Select only the authorized manifest; this local consistency check is not an independent signature or access grant. The legacy Videos button opens a separate public-catalog reader; it is not a matched R6.2 resource.</p></div></section>`);
once(/async function getPdfDoc\(section\) \{[\s\S]*?\n    \}\n\n    function prefetchNeighbor/,`async function getPdfDoc(section) { return reviewDoc; }\n\n    function prefetchNeighbor`);
once('const localPage = globalPageNum - section.startPage + 1;','const localPage = globalPageNum;');
once('await page.render({ canvasContext: ctx, viewport: renderVp }).promise;','await page.render({ canvas: canvas, viewport: renderVp }).promise;');
once('if (e.target.tagName === "INPUT") return;','if (!state.manifest || e.target.tagName === "INPUT") return;');
once('function buildToc(filter = "") {','function buildToc(filter = "") {\n      if (!state.manifest) return;');
once(/function openVideos\(\) \{[\s\S]*?\n    \}\n    function closeVideos/, `function openVideos() {\n      window.open("https://sugeng-riyanto.github.io/Physics-Ecosystem/flipbook/${code}/", "_blank", "noopener,noreferrer");\n    }\n    function closeVideos`);
once(/const res = await fetch\('\.\/manifest\.json[\s\S]*?state\.manifest = await res\.json\(\);/,`state.manifest = await buildReviewManifest(reviewDoc);`);
once(/    init\(\)\.catch\(\(err\) => \{[\s\S]*?\n    \}\);/,`    let reviewDoc = null;
    const reviewExpected = { code: ${JSON.stringify(code)}, pages: ${pages} };
    let selectedManifestSha = null;
    const legacyVideos = [];
    const escapeHtml = s => String(s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
    async function buildReviewManifest(doc) {
      const starts = new Map([[1,"Front Cover"]]);
      async function walk(items) {
        for (const item of (items || [])) {
          try {
            let dest = typeof item.dest === "string" ? await doc.getDestination(item.dest) : item.dest;
            if (Array.isArray(dest) && dest.length) {
              const p = 1 + (typeof dest[0] === "number" ? dest[0] : await doc.getPageIndex(dest[0]));
              if (p>=1 && p<=doc.numPages && !starts.has(p)) starts.set(p, String(item.title||"Bookmark"));
            }
          } catch (_) {}
          await walk(item.items);
        }
      }
      await walk(await doc.getOutline());
      if (starts.size===1) starts.set(doc.numPages,"Last Page");
      const sorted = [...starts.entries()].sort((a,b)=>a[0]-b[0]);
      const sections = sorted.map(([p,title],i)=>({id:"review-"+p, unit:"PDF bookmarks / physical page",label:"p. "+p,title:escapeHtml(title),startPage:p,endPage:(sorted[i+1]?.[0]||doc.numPages+1)-1}));
      return {totalPages:doc.numPages,buildId:"R6.2-REVIEW-HOLD",sections,quickBookmarks:[{label:"Front Cover",page:1},{label:"Last Page",page:doc.numPages}],videos:legacyVideos};
    }
    const reviewInput = document.getElementById("reviewFile");
    const manifestInput = document.getElementById("reviewManifestFile");
    const manifestStatus = document.getElementById("manifestStatus");
    function parseLocalReviewManifest(value) {
      if (!value || typeof value!=="object" || value.version!=="R6.2" || !value.books || typeof value.books!=="object" || Array.isArray(value.books) || !Object.hasOwn(value.books, reviewExpected.code)) throw new Error("This is not the R6.2 manifest for the selected curriculum.");
      const rec=value.books[reviewExpected.code];
      if (!rec || typeof rec!=="object" || !Number.isInteger(rec.pages) || rec.pages!==reviewExpected.pages || typeof rec.sha256!=="string" || !/^[a-fA-F0-9]{64}$/.test(rec.sha256)) throw new Error("Manifest page count or SHA-256 is invalid for the selected curriculum.");
      return rec.sha256.toLowerCase();
    }
    manifestInput.addEventListener("change",async()=>{
      const file=manifestInput.files?.[0]; selectedManifestSha=null; reviewInput.disabled=true; reviewInput.value="";
      if(!file) { manifestStatus.textContent="Choose the authorized private manifest."; return; }
      manifestInput.disabled=true;
      try {
        if(file.size>32768) throw new Error("Manifest exceeds the 32 KB limit.");
        selectedManifestSha=parseLocalReviewManifest(JSON.parse(await file.text()));
        manifestStatus.textContent="Manifest accepted for "+reviewExpected.code+" ("+reviewExpected.pages+" pages). Choose the matching PDF.";
        reviewStatus.textContent=""; reviewInput.disabled=false;
      } catch(err) { manifestStatus.textContent="Manifest rejected: "+err.message; manifestInput.value=""; }
      finally { manifestInput.disabled=false; }
    });
    const gate = document.getElementById("reviewGate");
    const reviewStatus = document.getElementById("reviewStatus");
    document.getElementById("reviewSelectAgain").addEventListener("click",()=>location.reload());
    reviewInput.addEventListener("change",async()=>{
      const file=reviewInput.files?.[0]; if(!file || !selectedManifestSha) return;
      const expectedSha=selectedManifestSha; manifestInput.disabled=true;
      reviewInput.disabled=true;
      try {
        if (!globalThis.crypto?.subtle) throw new Error("Open this viewer on your local localhost server.");
        reviewStatus.textContent="Checking exact private PDF...";
        const data=new Uint8Array(await file.arrayBuffer());
        const hash=[...new Uint8Array(await crypto.subtle.digest("SHA-256",data))].map(b=>b.toString(16).padStart(2,"0")).join("");
        if(hash!==expectedSha) throw new Error("Wrong PDF version for this manifest. Choose the matching authorized review source.");
        const assetUrl = path => new URL("./vendor/"+path+"/", location.href).href;
        reviewDoc=await pdfjsLib.getDocument({data,cMapUrl:assetUrl("cmaps"),cMapPacked:true,standardFontDataUrl:assetUrl("standard_fonts"),wasmUrl:assetUrl("wasm"),iccUrl:assetUrl("iccs")}).promise;
        if(reviewDoc.numPages!==reviewExpected.pages) throw new Error("PDF page count mismatch.");
        if (document.activeElement===reviewInput) reviewInput.blur();
        gate.style.display="none";
        await init();
      } catch(err) {
        if(reviewDoc) { await reviewDoc.destroy().catch(()=>{}); reviewDoc=null; }
        state.manifest=null; gate.style.display="grid"; reviewStatus.textContent=err.message;
      } finally { manifestInput.disabled=false; reviewInput.disabled=!selectedManifestSha; reviewInput.value=""; }
    });`);
// CSP binds the generated inline module to its exact bytes; no CDN scripts,
// iframe, external connection, PDF transmission or form submission is needed.
const scripts=[...s.matchAll(/<script type="module">([\s\S]*?)<\/script>/g)];
if(scripts.length!==1) throw Error("Expected exactly one local module");
const digest=createHash("sha256").update(scripts[0][1],"utf8").digest("base64");
s=s.replace("<head>", `<head>\n<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'self' 'sha256-${digest}' 'wasm-unsafe-eval'; worker-src 'self' blob:; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self' data: blob:; connect-src 'self'; frame-src 'none'; object-src 'none'; form-action 'none'; base-uri 'none'">`);
s=s.replace(/<a class="brand-link" href="[^"]+" target="_blank" rel="noopener noreferrer" title="Open existing public edition \(unchanged\)">/,`<a class="brand-link" href="./index.html" title="Back to R6.2 review shelf">`);
return s;
}
export {patch};
if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
 const [input,manifest,code,pages,output]=process.argv.slice(2);
 if (!output || resolve(input)===resolve(output)) throw Error("Usage: ORIGINAL.html ORIGINAL-manifest.json SYLLABUS PAGE_COUNT OUTPUT.html; output must differ from original");
 const html=patch(readFileSync(input,"utf8"),code,Number(pages),JSON.parse(readFileSync(manifest,"utf8")).videos);
 if (!html.includes('import * as pdfjsLib from "./vendor/build/pdf.mjs"')) throw Error("Missing secure vendor ESM");
 if (html.includes("drive.google.com") || html.includes("fetch('./manifest.json")) throw Error("Old network source remains");
 writeFileSync(output,html,{flag:"wx"});
 console.log("Source generated locally; browser/physical/release verification remains HOLD.");
}
