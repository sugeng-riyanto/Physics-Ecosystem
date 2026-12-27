# Physics Ecosystem — R5 Editorial, Scientific & Design Audit
## Independent textbook trilogy review and total-revision handoff

**Tanggal:** 27 Desember 2026 (WIB)  
**Status:** Editorial audit / revision specification, not a release approval.  
**Lingkup:** Science Checkpoint 0893 (Stages 7–9), IGCSE Physics 0625 (Core & Supplement), AS & A Level Physics 9702.  
**Untuk:** Author, PT Bahasa Cerdas Indonesia, Grok/dots dan tim reviewer.  
**Prinsip:** Lebih baik dari penerbit besar harus dibuktikan dengan akurasi, keberhasilan belajar, aksesibilitas dan keandalan produksi; bukan jumlah halaman, jumlah gambar, atau klaim marketing.

> **Keputusan editorial: HOLD untuk klaim “scientifically accurate” menyeluruh atau superioritas.** Pertahankan kekuatan proyek—cakupan, konteks, latihan, diagram, practical dan web delivery—tetapi koreksi kesalahan saintifik dan safety sebelum memperindah. Audit ini tidak mengganti PDF, tidak mengubah flipbook, tidak mengotorisasi publikasi. Semua temuan lama dan baru harus ditutup dengan bukti. R5 di sini ialah usulan nama revisi, bukan edisi yang sudah terbit.

## 1. Executive assessment — jujur, tidak memihak

| Buku | Penilaian awal konten/editorial (indikatif, bukan hasil uji belajar) | Kekuatan | Gap terbesar |
|---|---:|---|---|
| 0893 | 68/100 | Integrasi biologi, kimia, fisika, Earth & Space, inquiry; cerita bumi dan SDGs | Ketelitian konsep dasar, bahasa sesuai usia, progression stage, safety dan Thinking and Working Scientifically (TWS) yang dapat diukur |
| 0625 | 77/100 | Struktur topik, pembelajaran berbasis ujian, worked examples, practical, diagram | Core–Supplement audit, model assumptions, interpretasi grafik, keselamatan listrik, validitas soal serta proofing cover |
| 9702 | 72/100 | Derivation, perhitungan, uncertainty, practical appendix, integrasi teknologi | Konsistensi matematis, syarat berlaku persamaan, Paper 3/5, data mentah vs tabel vs solusi, tipografi simbol |

Nilai di atas merangkum audit awal sebagai penilaian profesional **kualitatif**. Bukan skor Cambridge dan bukan skor yang diperoleh dari review butir-per-butir seluruh buku; jangan dirata-ratakan sebagai hasil evaluasi kompetitor. Nilai ketiga buku belum merupakan nilai R5. Keputusan pengembangan: 0625 fondasi terkuat untuk sistem template; 0893 dan 9702 butuh perhatian disiplin yang berbeda, bukan satu template berisi teks yang diperkecil.

### Posisi relatif terhadap empat penerbit

| Penerbit | Benchmark yang patut dipelajari dari katalog, sampel atau daftar resmi | Target Physics Ecosystem | Bukti yang diperlukan |
|---|---|---|---|
| Oxford University Press (OUP) | Complete Science lower secondary: rangka pembelajaran dan bahan pendamping | Bahasa bertahap, konsep singkat namun tepat, inquiry spiral, retrieval | Matched objective review; evaluasi guru dan siswa 3 stages |
| Cambridge University Press & Assessment (CUP) | Coursebook/workbook/teacher resources dan pembelajaran berbasis kurikulum | Traceability objective–lesson–assessment; praktik dan penjelasan kesalahan | Matriks kode resmi, latihan paralel orisinal, audit independent |
| Hodder Education/Hachette Learning | Rangka exam-focused pada produk Cambridge yang relevan | Worked examples yang mengurangi bantuan secara progresif; diagnostik pilihan salah, examiner-style reasoning yang orisinal | Uji item baru, marking reliability, exam transfer |
| Marshall Cavendish Education (MCE) | Produk lower secondary dan IGCSE yang relevan: visual scaffolding dan paket belajar | Diagram ilmiah yang dapat diuji, lesson sequence, teacher planning, akses offline/online | Blind visual comprehension test + classroom trial |

**Batas pembandingan:** daftar Cambridge dan page produk bukan pemeriksaan seluruh edisi pesaing; tidak ada skor numerik kompetitor yang valid dari marketing. Daftar endorsement perlu dibaca per syllabus, edition dan tahun; status satu produk tidak ditransfer ke produk lain atau imprint lain. Ketersediaan MCE untuk 9702 dan OUP pada daftar endorsement 0625/9702 yang tepat tidak diasumsikan. Tidak menyalin desain, soal, diagram, teacher materials, wording atau protected assessment dari pesaing. Benchmark berarti belajar dari fungsi dan mutu, bukan meniru tampilan. Physics Ecosystem bukan endorsed/official Cambridge kecuali benar-benar disetujui dan boleh menggunakan penanda tersebut.

## 2. Evidence register and audit limits

Basis PDF yang benar-benar tersedia dalam workspace audit:

| Buku | Baseline | Halaman | Bab | Kata ekstraksi perkiraan | Median kata/halaman | Blok gambar terekstraksi | Halaman bertanda fragmen <7 pt |
|---|---|---:|---:|---:|---:|---:|---:|
| 0893 | Master Student Book v5.0 R4 Scientifically Accurate | 221 | 16 | 55,235 | 230 | 975 | 58 (26.2%) |
| 0625 | 23 PDF modular dari flipbook publik (front, 20 chapters, appendix A, end) | 413 | 20 | 93,733 | 217 | 1,137 | 130 (31.5%) |
| 9702 | Master Student Book v4.0 R4 Scientifically Accurate | 370 | 25 | 92,783 | 243 | 1,484 | 119 (32.2%) |
| **Total** | **25 PDF** | **1,004** | **61** | **241,751** | — | **3,596** | **307 (30.6%)** |

Metode: PyMuPDF membaca seluruh halaman, ukuran titik PDF, blok gambar, ukuran span teks, annotation links, span di luar page box; teks diekstraksi untuk penelusuran konsep, persamaan dan struktur; 186 halaman dipilih untuk thumbnail preflight (bukan 186 sertifikasi manual); cover depan/belakang ketiga buku dirender dan dibandingkan. Temuan manual spesifik dicatat di bawah; tabel bab merupakan backlog audit **semua bab**, bukan klaim bahwa tiap kalimat, persamaan, soal, atau objek sudah diuji oleh ahli. Blok gambar bukan hitungan aset unik (masks/repetition); ukuran font dari metadata tidak mengukur teks yang dibakar dalam raster; flagged span minimum panjang >12 karakter untuk mereduksi false positive. Tidak ditemukan span teks terekstraksi di luar page box atau anotasi hyperlink PDF dalam scan; itu tidak membuktikan tidak adanya overlap, crop, overflow, atau bahwa QR/URL web rusak. Dua halaman 0625 tanpa teks terekstraksi ialah depan dan belakang yang berupa gambar; ini perlu alternatif aksesibel. Ketiga baseline sekitar A4. 9702 p8 ditemukan entitas HTML literal. Tidak ada data uji belajar, raw source lengkap, ISBN sah, hak aset, akses teacher-only, atau hasil verifikasi seluruh link dalam audit ini. Semua itu menjadi gate, bukan asumsi.

**Locator:** 0893 & 9702: “p” = indeks halaman PDF, mulai 1, bukan folio cetak; 0625: “ChXX p” = halaman lokal PDF modul, “Front” dan “End” = file masing-masing. Hash snapshot di lampiran. Sebelum revisi cocokkan hash, karena halaman dapat berubah; jangan gunakan offset audit untuk menghapus konten secara otomatis.

## 3. Prioritized scientific and editorial defects (evidence-backed)

Severity: **P0** safety, misinformasi berisiko, release blocker; **P1** substantive scientific, syllabus, data/solution, or access release blocker; **P2** clarity, layout, traceability; **P3** polish. “Check” berarti indikasi perlu verifikasi, bukan vonis. Semua perubahan harus menyertakan locator lama/baru, before/after, evidence, reviewer, dan regression test. Dilarang menghapus topik demi menaikkan skor.

| ID | Locator | Severity | Temuan / risiko | Corrective action dan acceptance test |
|---|---|---|---|---|
| SC-01 | 0893 p6 periodic table | P1 | Helium diberi nomor atom 18 | Z=2, group 18 dipisah; review seluruh unsur, symbol, Z, relative mass dan header |
| SC-02 | 0893 p6 safety | P0 | Instruksi umum menangani semua tumpahan dengan banyak air | Hapus aturan universal; hentikan kegiatan, lapor guru, ikuti SDS dan risk assessment, tidak ada penanganan oleh siswa tanpa supervisi; safety specialist sign-off |
| SC-03 | 0893 p6 scientific method | P1 | “Fair test” berisiko digeneralisasi ke semua penelitian | Bedakan observation, classification, survey, pattern seeking, controlled investigation, modelling; siswa dapat memilih jenis inquiry |
| SC-04 | 0893 p13 cells | P1 | “Only plant cells” chloroplast/wall terlalu luas | Bedakan plant vs animal dalam model, jenis plant cells tidak semuanya berkloroplas, algae/fungi/bacteria mempunyai karakter berbeda |
| SC-05 | 0893 p15 concept map | P1 | Semua living organisms seolah tersusun dari specialized cells | Bedakan unicellular/multicellular; virus acellular, status “living” tergantung definisi; label diagram terbaca |
| SC-06 | 0893 p63 ionic diagram | P1 | Arrow transfer tampak antara ion yang sudah terbentuk | Show neutral atoms → transfer → ions → electrostatic attraction; charge dan electron-count conservation |
| SC-07 | 0893 p124 optics image | P2 check | Pointer warna/spektrum perlu validasi pada rendering | Raytrace bernotasi, red/violet angle benar untuk normal dispersion dan tiap boundary; foto dekoratif tidak menjadi sumber kuantitatif |
| SC-08 | 0893 p135 electricity | P1 | Current vs charge flow dan voltage berisiko dicampur | I=ΔQ/Δt; p.d. = energy transferred per charge; series/parallel charge & energy reasoning, conventional current label |
| SC-09 | 0893 p174 tides | P1 | Penjelasan hanya tarikan Bulan tanpa diferensial | Model perbedaan gravitational field, Matahari juga berperan; jangan menjanjikan pasang setiap 12 jam di semua tempat |
| SC-10 | 0893 p178 evolution/space | P2 | “dinosaurs extinct” terlalu umum | Non-avian dinosaurs; birds avian lineage; bedakan evidence dan inference |
| SC-11 | 0893 p197–199 data | P1 | Anomaly seolah otomatis harus dibuang; p199 8 mm row keempat bukan ketiga | Repeat/investigate; justifikasi setiap eksklusi, simpan raw data; referensi baris harus tepat |
| SC-12 | 0893 p200 practical | P1 check | Counting bubbles vs graduated inverted cylinder dapat ambigu | Tentukan measurement, gas volume vs bubble count bukan setara, control/repeats, schematic dan procedure konsisten |
| SC-13 | 0893 p220 glossary | P1 | Definisi Ohm/resistance needs precision | Unit Ω=V/A; resistance ratio p.d./current pada kondisi yang disebutkan; Ohm's law dengan constant temperature |
| SC-14 | 0893 p4/whole book | P1 trace | Janji chapter codes: hanya sedikit pola kode ditemukan; hazard symbols 7TWSp.05 belum terkonfirmasi | Crosswalk semua stage objectives; tidak menganggap kode tak ditemukan berarti materi tidak ada. Jangan klaim Paper 2 dominated by experiment tanpa bukti |
| IG-01 | 0625 Front p4/back | P1 visual | Solenoid/waves ilustratif tampak sebagai sumber cahaya dan medan gelombang yang sama | Pisah field-line schematic, induced emf, EM wave, dan visible spectrum; tidak ada beam keluar solenoid tanpa mekanisme |
| IG-02 | 0625 Ch01 p4 | P1 | Pendulum “exact SHM” terlalu kuat | Small-angle approximation, T bergantung panjang/g dan ideal assumptions; syllabus 0625 vs enrichment clearly labelled |
| IG-03 | 0625 Ch02 p4,15 | P1 | Distance/displacement atau speed/velocity plots berpotensi tertukar | Label axes, quantity/sign; slope and signed area; test reversal and zero-crossing |
| IG-04 | 0625 Ch02 p5,15 | P1 | Square root diperlakukan hanya positif untuk velocity; SUVAT tambahan | Physical branches dianalisis; negative velocity valid; jangan mewajibkan enrichment di luar objective |
| IG-05 | 0625 Ch09 p4 | P1 | Temperatur/kinetic energy relationship perlu kualifikasi | Kinetic model; translational mean KE proportional absolute T untuk ideal gas; tidak samakan total internal energy semua material |
| IG-06 | 0625 Ch18 p7 | P0 | Primary low voltage bukan jaminan secondary safe pada transformer | Ganti aktivitas berisiko dengan teacher-approved simulation/data, review semua electrical practical; jangan memberi petunjuk eksperimen mains/high voltage |
| IG-07 | 0625 Ch20 p5 | P1 | Big Bang dipresentasikan sebagai titik meledak ke ruang | Expansion of space; evidence redshift/CMB; model analogy limitations; Hubble age estimate assumptions |
| IG-08 | 0625 Ch20 p2 | P2 check | Waktu orbit dan phase cycle Moon wajib dibedakan | Sidereal ~27.3 d vs synodic ~29.5 d dengan diagram Sun–Earth–Moon, sesuai depth |
| IG-09 | 0625 Ch17,19 | P0 check | Safety terminology/control untuk electrical/nuclear practice | Differentiate fuse/MCB/RCD; radiation activities use approved data/simulation or authorised institution; specialist review, no DIY hazardous steps |
| IG-10 | 0625 Front p15/end | P1 trace | AO weights, ISBN/edition/barcode and syllabus edition claims need verification | Match precise official year and entries; real ISBN only, delete placeholder, confirm source and copyright |
| AL-01 | 9702 p8 formula sheet | P1 | HTML literal `&frac32;` terlihat pada teks PDF | Render fraction correct as 3/2 where scientifically intended; unit, math parser and visual glyph regression |
| AL-02 | 9702 p15 practical | P1 | Worst acceptable line / uncertainty expectation Paper 3 vs Paper 5 perlu pemisahan | Map per published component and command; do not transfer mark rules universally |
| AL-03 | 9702 p30 graph | P1 | Label squared-axis inconsistent | Axis uses squared quantity and squared units, slope units verified; solve data again independently |
| AL-04 | 9702 p188 | P1 | Vaporization “breaks all bonds” | Overcome intermolecular attractions; intramolecular bonds generally remain; compare phase vs chemical changes |
| AL-05 | 9702 p214 thermo | P1 | W=pΔV disajikan general expression | Only constant p; for quasistatic process boundary work corresponds integral p dV, define work-on vs work-by and use ΔU=Q+W_on consistently |
| AL-06 | 9702 p357 | P1 | T uncertainty ±0.03 in prose vs varying table; uncertainty for 1/L requested but missing | One canonical raw dataset incl units; recompute transformed uncertainties, verify table, question and scheme from same source |
| AL-07 | 9702 p359 | P1 | Raw amplitude uncertainties ±0.4/0.3 vs table ±0.70 etc | Resolve source, recalculate log values/uncertainties, axes, fit and answer from corrected values |
| AL-08 | 9702 p7–8 | P1 | Reference sheet “official” claim, formula conditions missing/ambiguous | Clearly author-created unless actual authorised official data; source official constants by syllabus; e.g. P=F·v; flux BA cosθ with normal |
| AL-09 | 9702 p337,365 | P2 check | Percentage difference thresholds/denominator and logarithm notation | No blanket 10/20% marking rule; specify reference denominator and tolerance evidence; log argument dimensionless (e.g. V_quantity / 1 V) |
| AL-10 | 9702 p302 practical | P0 check | Medical/nuclear/pressure source and method safety/provenance unknown | Use sourced or labelled synthetic data; apparatus claims reviewed, no risky clinical or radiation task by students |
| AL-11 | 9702 p10,21 | P2 | Diagnostic-count inconsistency | Align advertised number and actual items, TOC/links/folios generated from manifest |
| ALL-01 | All PDFs | P1 access | 307 pages with small span flags; equations/graph labels and embedded text also need review | Reflow, inspect at final print size and 360px mobile, captions/labels accessible; not simply increase all fonts without reflow |
| ALL-02 | All PDFs | P2 | No embedded PDF hyperlink annotations found, visible links/buttons not necessarily interactive | Make TOC, crosslinks, worksheets, references and URLs functional; maintain QR + short URL fallback, test offline |
| ALL-03 | All | P1 | Claims “complete”, “scientifically accurate”, official-like naming and coverage not fully verified | Full source mapping, safety & science sign-offs, disclaimers; independent title and logo, no implied endorsement |

## 4. Full chapter backlog — each row is a required review, not an unverified defect

For every row: map exact objectives, preserve original useful material, independent answer check, age/level suitability, visual spec, crosslink, accessibility and practical safety. “Check” is a test, not a finding; confirmed defects above are anchors. Each chapter must pass all applicable release gates (section 10).

### 4A. Science Checkpoint 0893 — Stages 7–9 (not one undifferentiated grade)

| Chapter & PDF range | Scientific/content acceptance priorities | Design/pedagogy priorities |
|---|---|---|
| 1 Cells 7–16 | SC-04/05; cell types, organelles vs functions, microscopy magnification vs resolution | Label micrographs and schematic scales; student draws observations, stage progression |
| 2 Human body 17–25 | Organ systems, gas exchange vs breathing vs respiration; circulation direction, disease misconceptions | Flow arrows in vessels, consistent anatomy, not gender stereotype; safety/body inclusive |
| 3 Plants/genetics 26–36 | Photosynthesis vs respiration, transport, reproduction, inherited vs environmental variation; stage limits | Process model plus evidence; labelled cross-section; sequence over time |
| 4 Ecosystems 37–46 | Food-web arrows energy transfer, decomposition and matter cycling, populations, sampling uncertainty | Local ecosystem dataset, food web legend, quadrant/transect limitations and CER |
| 5 Particles 47–58 | Particle spacing/motion, phase change vs thermal expansion; diffusion model limitations | State comparison using same particles; relative spacing schematic, no particles expanding |
| 6 Atomic structure 59–69 | SC-01/06; elements vs compounds, atoms/ions, charge/mass, isotope depth mapped | Periodic table correct, model scale caveat; before/during/after bonding diagrams |
| 7 Chemical reactions 70–80 | Conservation of atoms and mass in closed system, physical vs chemical change; reaction safety | Balanced equations, atom-count icons, observable evidence rather than color alone |
| 8 Solutions/separation/density/rate 81–91 | Solute/solvent/saturation, density units, rate vs quantity, variables, technique choice | Two-stage practical, data table before graph; hazard and disposal note |
| 9 Forces 92–104 | Weight vs mass, resultant, balanced forces not always stationary, friction | Actual free-body diagrams, arrow origins/scale, multi-context comparison |
| 10 Energy/heat 105–117 | Energy conservation, stores/transfers; temperature vs internal energy; heating processes | Sankey widths proportional, consistent legend, energy story household contexts |
| 11 Sound/light 118–129 | SC-07; medium vs vacuum, amplitude/frequency vs loudness/pitch, reflection/refraction | Normals, ray arrows, real vs virtual; oscillator visual linked to data |
| 12 Electricity/magnetism 130–143 | SC-08; charge/current/p.d., series–parallel, fields, safe low-energy demonstrations | IEC-style symbols consistent; complete circuit, conventional current, direction arrows |
| 13 Changing Earth 144–157 | Rock cycle, plate movement, weathering vs erosion; deep time and evidence | Relative scale/time caveats; cross-section and real-world maps not random layers |
| 14 Atmosphere/climate 158–170 | Weather vs climate, greenhouse mechanism, ozone distinction, evidence & uncertainty | Energy balance schematic, time series sourced, mitigation/adaptation with tradeoffs |
| 15 Earth in Space 171–183 | SC-09/10; phases not eclipses, seasons tilt, orbital gravity, scale | Sun lighting constant, relative size/distance caveat, spatial reasoning diagrams |
| 16 Science in Context 184–193 | Evidence vs claim, bias, ethics, technology, all stage-specific objectives | Inquiry project with written evidence, SDG tradeoff, differentiation |
| Appendix A 194–217; reference 218–220 | SC-11–14; variable types, measurement, graph selection, uncertainty, glossary & safety | Decision trees, annotated authentic student work (consented/anonymised or synthetic), index and formula crosslinks |

**Stage design:** each stage has diagnostic prerequisite, core outcome, scaffolded practice, independent challenge, exit ticket and spaced retrieval. TWS categories and Science in Context objectives woven through biology/chemistry/physics/Earth & Space rather than boxed as a standalone appendix. Hazard symbols and interpreting data explicitly taught, not memorisation only. Differentiation must not downplay students' potential. Use plain English, explain technical terms; target student voice, not A Level prose. Make study routes for Stage 7, 8, 9 and Checkpoint readiness.

### 4B. IGCSE Physics 0625 — 20 modules

| Chapter | Scientific/content acceptance priorities | Design/pedagogy priorities |
|---|---|---|
| 01 Physical quantities and measurement | IG-02; calibration, zero error, repeat readings, unit conversions | Show instrument actual resolution; parallax and scale reading practice |
| 02 Motion | IG-03/04; signed velocity, acceleration, gradient/area | Graph triads describing same motion; negative velocity and nonuniform cases |
| 03 Mass, weight, density | Distinguish scalar/vectors, g vs G, buoyancy not inferred without conditions | Density displacement illustration, uncertainty source; Core vs Supplement |
| 04 Effects of forces | Newton-law levels and force pairs; friction, elastic limit | Free-body diagrams, arrow scale and axis; misconception questions |
| 05 Turning effects/centre of gravity | Moment = force × perpendicular distance; equilibrium stability | Pivot, line of action and base; geometric checks |
| 06 Momentum | Vector sign, impulse, isolated-system conservation | Before/after collision diagrams, table with signs, no unlabelled vectors |
| 07 Energy, work, power | Energy transfer, efficiency system boundary and units | Quantitative Sankey, hill/engine comparison, evaluation of assumptions |
| 08 Pressure | p=F/A, Δp=ρgΔh for appropriate fluid | Depth and normal force, distinguish absolute vs gauge as enrichment |
| 09 States of matter/gases | IG-05; particle model, gas pressure, absolute temperature as applicable | Diagram same N and labelled volume, graph correct controlled variable |
| 10 Thermal properties | Specific heat capacity/latent heat, expansion and state | Heating curve with variable conditions, data & calculation separated |
| 11 Thermal energy transfer | Conduction, convection, radiation, no “cold flows” | Correct convection loop geometry and IR; compare controls |
| 12 General waves | Wavefront, wavelength, amplitude, v=fλ; distinguish particle and wave motion | Spatial vs time graph, actual axes, animations synchronized |
| 13 Light | Law of reflection, normal, refraction, TIR, image construction | Calculated angles, correct ray direction and lens focus, ray diagrams not decorative art |
| 14 EM spectrum/sound | Same vacuum speed, spectrum order, sound medium, hazards appropriately stated | Log frequency axis, distinguish scales, compare wave types |
| 15 Magnetism | Fields closed, field lines noncrossing; induced vs permanent magnets | Compass mapping, N/S convention, 3D diagram caveat |
| 16 Electricity/circuits | Series/parallel, resistance and power, I-V characteristics, conserving charge & energy | Correct instruments placement, no impossible circuits, graph labels |
| 17 Electrical safety | IG-09; fuse rating vs protective functions; no unsafe home procedures | Conceptual diagrams only where hazard; professional safety review |
| 18 EM effects | IG-06; induction, Lenz direction, transformer assumptions, energy conservation | Field/motion/current vectors, labelled ideal ratio and simulations |
| 19 Nuclear physics | Atomic/nuclear distinctions, random decay, half-life and types, protection | Decay data, statistical model; radiation educational safety review |
| 20 Space physics | IG-07/08; Moon periods, orbital motion, stellar life cycle, redshift evidence | Correct scales, Hubble plot with units, limitations and evidence |
| Appendix A & Front/End | Official components & AO, practical planning, data graph, glossary/command words | Independent marking strategy for Paper 5/6; TOC, index, references, link targets |

**Core–Supplement integrity:** tag exact syllabus objective at source level, not only “advanced” badge. Internal learning depth (basic/intermediate/advanced) distinct from Core/Supplement and cognitive processes. Support candidates taking Core without implicitly teaching Supplement as assessed Core. Enrichment clearly optional. Build separate route and topic mastery map; exam question variety match required components without reproducing past papers.

### 4C. AS & A Level Physics 9702 — every chapter and appendices

| Chapter & PDF range | Scientific/content acceptance priorities | Design/pedagogy priorities |
|---|---|---|
| 01 Physical quantities & units 9–21 | AL-02/11; dimensions, uncertainty propagation rules and approximation | Magnitude/order, instrument table, graph and method taxonomy |
| 02 Kinematics 22–34 | AL-03; vector signs, slope/area, resolving/projectile assumptions | Same trajectory and diagrams linked to equations; limits |
| 03 Dynamics 35–47 | Newton laws, system boundary, impulse, collision assumptions | Free-body vs force pairs, signed impulse chart |
| 04 Forces, density, pressure 48–60 | Moment geometry, equilibrium, pressure/hydrostatic assumptions | Reproducible vector diagram, scales, moment arms |
| 05 Work, energy, power 61–73 | Dot product, conservative forces, efficiency and reference level | Work–distance area, Sankey, multiple solution routes |
| 06 Deformation of solids 74–86 | Stress/strain, Young modulus, elastic vs proportional limit and energy | Correct graph hysteresis/region; load–extension vs stress–strain |
| 07 Waves 87–99 | Phase, path, intensity, progressive waves, wave speed | Annotated phase relation, x vs t graphs, quantitative animations |
| 08 Superposition 100–112 | Phase/coherence, standing waves, diffraction and interference | Node/antinode mapping, fringe geometry, small-angle assumptions |
| 09 Electricity 113–125 | Current/drift, resistivity, e.m.f. vs p.d., I–V | Carrier vs current direction; correct units, graph axes |
| 10 D.C. circuits 126–138 | Kirchhoff signs, sources/internal resistance, potential divider | Formal circuit symbols, current paths, power check |
| 11 Particle physics 139–151 | Quark/lepton classification, charges and conservation laws, antiparticles | Particle tables verified, schematic diagrams not literal scale |
| 12 Motion in a circle 152–164 | Centripetal acceleration not extra force, angular quantities rad | Free-body diagram, vector change vs force, limiting cases |
| 13 Gravitational fields 165–177 | Field/potential signs and reference infinity, circular orbit assumptions | Potential/field plots with direction, energy diagram |
| 14 Temperature 178–190 | AL-04; thermal equilibrium, thermodynamic scale; phase change distinction | Graph of sensor calibration, uncertainty and model limits |
| 15 Ideal gases 191–203 | Assumptions, pV=nRT=NkT, mean translational KE, absolute T | Kinetic schematic, unit checks and real-gas limitation |
| 16 Thermodynamics 204–216 | AL-05; first law sign convention, variable p, process paths | p–V area, isobaric/isochoric/isothermal comparison |
| 17 Oscillations 217–229 | a=−ω²x, phase reference, energy, damping/resonance | Matched x/v/a vs t; causal phase, not time-different screenshots |
| 18 Electric fields 230–242 | Potential vs field direction, Coulomb law limits, equipotentials | Field lines vs equipotential, normal direction and units |
| 19 Capacitance 243–255 | Series/parallel, E=½CV², time constant, assumptions | Charging/discharging plots; residual voltage safety handled conceptually |
| 20 Magnetic fields 256–268 | Lorentz force, field direction, symbol ⊙/⊗, flux linkage | Right-hand geometry and projection, tracks not electric field lines |
| 21 Alternating currents 269–281 | RMS derivation for sinusoid, rectification/smoothing, transformer assumptions | Time-aligned voltage/current, sign, units, circuit and waveform consistency |
| 22 Quantum physics 282–294 | Photon energy, photoelectric threshold and stopping potential, de Broglie | Graph intercept/slope, data provenance, avoid classical electron orbit claims |
| 23 Nuclear physics 295–307 | Binding energy mass defect, random decay, ln dimensional ratios | Decay data and units, correct mass definitions; AL-10 safety where relevant |
| 24 Medical physics 308–320 | Ultrasound, acoustic impedance, attenuation, imaging modalities per syllabus | Accurate pulse/echo/transducer models, clinical claims sourced; no DIY procedures |
| 25 Astronomy/cosmology 321–333 | Inverse-square, standard candles, redshift, distances, Hubble approximation | Log axes, uncertainties and model limitation; no misleading sky scale |
| Appendix A 334–349 | Practical skills, Paper 3/5 differences; repeat, uncertainty, limitations | Apparatus-to-table-to-graph-to-conclusion chain, marking reliability |
| Appendix B 350–365 | AL-06/07/09; gradients/intercepts, transformations, accepted uncertainty | Numeric source-of-truth, linked raw data, error bars/fit alternatives |
| Front & End 1–8, 366–370 | AL-01/08; syllabus version and formula provenance, AS vs A Level boundary | Accessible formula reference, search, TOC/list of symbols, index, proofread backmatter |

**A Level differentiation:** each derivation explicitly states model, variable definitions, domain, assumptions, algebra including dimensions, sign, limiting case, interpretation, experimental evidence. Distinguish exact relationship vs approximation vs empirical rule. Provide counterexamples and remove formula-only learning. Paper 3 apparatus execution (approved/safe), Paper 5 planning/analysis/evaluation separated; marks reasoning reviewed against official source, not mechanically copied. Preserve AS standalone route and A Level cumulative progression.

## 5. Design audit — cover, interior, visual system, PDF and digital reader

### 5.1 Cover front/back and trilogy architecture

Observation of six baseline renders (not the original layered artwork):

| Title | Observed | Direction for R5 and acceptance |
|---|---|---|
| 0893 | Teal/green identity, greenhouse, microscope, globe and water model on front; wetland/mangrove and five compact SDG groups on back. Visible BCI logo; wildlife/vegetation, no visible human figure. | Single continuous catchment/eco-landscape: inquiry → technology → ecosystem restoration across wrap. Validate water molecule bent geometry (~104.5° gas-phase ideal), optical apparatus parts, realistic greenhouse framing and solar panel orientation; no portrayal implying all technology always improves nature. |
| 0625 | Navy prism/rainbow on front and solenoid/wave graphic on back; strong physics identity, but two apparently separate visual narratives. Logo and barcode visible; barcode/ISBN validity unverified. | One coherent light/energy/measurement story across wrap. Raytrace prism with refracted/dispersion directions; no implausible source or field-line/radiation conflation. Brand and author lockup aligned with trilogy. Barcode only after publisher validation. |
| 9702 | Navy/amber research landscape with wind turbines, solar panels, bridge and optical bench; back wetland at sunset, TOK and grouped SDGs. BCI logo visible; no visible human figure. | Continuous research-to-application story with correct wind turbine blade geometry, plausible shadows and plane-of-array lighting, optical bench alignment, prism input/output, engineering load paths; show technology limitations and evidence instead of visual promise. |

Back text in 0893/9702 is inside translucent rounded panels; visible but densely packed and occupies central artwork, especially SDG rows. Improve using a planned quiet region, localized gradient/scrim, a crisp aligned grid; reduce copy before reducing size. No opaque rounded picture-obscuring cards. Preserve meaningful continuous artwork; use sufficient contrast and readable type. 0625 uses a different lockup and card style, so harmonise using shared grid and publisher mark, not identical illustrations. Do not add humans to cover; no silhouettes or faces. This constraint pertains to covers; scientifically necessary anatomy in interior stays.

**Series brand specification:** identical logo asset (verified approved publisher vector or high-resolution source; not auto-redrawn), consistent clear space, contrast, minimum printed width set by publisher; publisher mark in lower front/back safe area, author and edition aligned. Subject codes and level prominent, visual system distinct: 0893 natural teal, 0625 technical cyan/indigo, 9702 navy/amber. No unauthorised Cambridge shield/logo, endorsement wording or fictitious ISBN/QR. Actual title, year and edition synced to metadata. Book changes not represented as official syllabus changes.

**Wrap and production:** front/back composition from one physical-coordinate scene and single color grade, horizon and light direction aligned across spine; spine width derived from final paper stock, binding and page count, not arbitrary dummy. Printer-confirmed bleed (often 3 mm), trim, safe area, gutter, barcode quiet zone, embedded type, print ICC profile and proof. Front/back for digital separate crops from same scene; B5/mobile recompose typography rather than shrink A4. Verify 100% size proofs; back text readability in grayscale and color under realistic print; no clipping, white seam, stretched logo, text over meaningful scientific object, mistaken mirroring or distorted rays. Two cover concepts are already no-person visually, but inspect high-resolution every delivered crop. Do not claim fully integrated content until assembled page count, page order, book identity and interior hash verified.

### 5.2 Interior design diagnosis and requirements

The baseline is visually rich, but the large number of images does not guarantee learning. 0893 concept maps and glossary/table labels are small; 0625 module pages show variable content density and sometimes large residual whitespace (e.g. Ch02 p15); 9702 technical table/graph layout can look compressed (p357–358), formula sheet has visible encoding fault. Some space is deliberate and should be preserved for working. Replace unhelpful emptiness with a learning task or improve pagination, not ornamental content. Headers and graphics compete for vertical territory; keep visual cues purposeful. Proposed improvement priorities: diagram legibility, mathematical typography, consistent paper/digital contrast, fewer badge variants, chapter navigation, proofing of maths and linked assets. Avoid asserting every interior page has a defect.

| Element | R5 editorial house standard (proposed, not publisher official requirement) | Test |
|---|---|---|
| Body type | A4 adult physics target 10.5–12 pt; 0893 target ~11.5–13 pt with friendly line-height; caption 8.5–10 pt minimum target; graph label ~9–10 pt when feasible | Actual printer proof and 360 px viewport; footnotes not hidden as raster |
| Hierarchy | chapter objective → phenomenon/question → explanation/model → example → independent task → retrieval; three heading levels max in typical chapter | page scan, consistent color meaning; no gratuitous badges |
| Grid | consistent baseline/grid/gutter and outer margins; no headings stranded, no orphan caption, no image-text collision | rendered page inspection + geometry tests; whitespace purposeful |
| Maths | typeset real fractions, radicals, superscripts, italics quantities / upright SI units, vector/variable distinction, consistent symbols | TeX/MathJax or vector output; text and units independently checked; accessible text equivalent |
| Charts | axes quantity and unit, intentional scale, error bars and legends where relevant; label data vs model vs extrapolation | source data replay, test monotonic/order, high contrast and noncolor encodings |
| Diagrams | scientific diagram separate from editorial concept art. Label near object, arrowheads distinct; reference direction and scale noted | asset checklist and independent physics reviewer; student can explain using figure alone |
| Color | palette roles (concept, caution, example, practice, extension), not color alone; avoid saturated decorative fills | WCAG 2.2 AA web text 4.5:1 normal, 3:1 large and relevant non-text, grayscale and CVD simulation |
| Navigation | continuous folios for master; module PDF retains local locators plus global mapping. Clickable TOC, chapter/appendix links, index, list of symbols, glossary | every internal destination valid, external link smoke test, printed page references match |
| Accessibility | searchable text, language metadata, reading order, tagged headings/tables and meaningful alt descriptions; PDF/UA evaluation rather than claim by default | screen reader on web/PDF, keyboard focus, no color-only distinctions, captions and text alternatives |
| Print and mobile | A4 print master, true B5 reflow if made, responsive HTML/EPUB-like chapter route, single page mode for narrow view; zoom not only navigation | 360/390/768/desktop, keyboard, print at 100%; download/offline available |
| Reproducibility | single manifest supplies edition, figures, captions, objectives, links, numbering and generated PDFs | deterministic build plus content hash; no hand edits only to final PDF |

### 5.3 Scientifically accurate visual production (Manim/Python workflow)

- **Classify assets:** V1 quantitative diagram/data chart; V2 schematic/model (scale caveat); V3 photograph or conceptual rendering; V4 decorative illustration (no scientific claim). Give stable IDs `0625-C13-F04` etc. Every caption states what is being represented, not what artistic interpretation promises.
- Use Manim/Matplotlib/SymPy/NumPy/Pint where installed for deterministic diagram and animation: optics via Snell ray trace and geometry, vectors and free-body diagrams with declared reference frames, fields via a solved model or explicitly schematic lines, circuits via verified topology, motion graphs from same functions, waveforms using actual phase, error bars from data, and decay using fixed seed if synthetic.
- Use ImageGen only for concept/environment art or style correction where precision is not guaranteed. Overlay calculated layers programmatically; no AI-generated formula text, scale readings, ray angles, laboratory wiring, periodic tables, anatomical labels or other quantitative items without independent reconstruction and verification.
- For 3D/realistic assets: declared material (diffuse/specular), light source direction, color temperature, perspective/scale, shadows, reflections/refraction and occlusion. Same camera/light world for wrap images; physically inspired renders are not evidence of real measurements.
- Asset validation: equation → units → boundary conditions → source data → geometry test → rendered visual → subject reviewer → editorial reviewer. E.g., prism red deviation less than violet for ordinary normal dispersion; TIR only from higher to lower index above critical angle; no field intersections where vector field single-valued; circuit charge/power balance; correct shadow side; photons/particles not misleading classical balls unless model marked.
- Store original source or permissible reference, script, seed, dependency versions, parameter manifest, SVG/PNG and alt text, license and reviewer. No copied copyrighted illustrations. Where real data are licensed, cite original source; label simulated/idealised data as such.
- Accessibility test: label spacing, no crossing leader line ambiguity; no text on busy photography; caption and figure independently comprehensible; no scientific accuracy inferred from photorealism.
- Animation: play/pause, scrub, transcript and static equivalent; distinguish model time from playback time; no autoplay or flash risk. Motion not required for answers; printable diagram equivalent.

## 6. Learning design that could differentiate from established publishers

### 6.1 Architecture by level

| Layer | 0893 | 0625 | 9702 |
|---|---|---|---|
| Entry | Familiar observable event, question, prediction | Everyday phenomenon, model & quantities | Research/technology problem requiring assumptions and reasoning |
| Development | Measure/observe, classify, compare, CER (claim–evidence–reasoning) | Representation: verbal → diagram → graph → equation → application | Derive with assumptions; limiting case; quantitative and experimental evidence |
| Worked examples | Short language, explicit procedure and why, one idea at a time | Worked example → faded solution → independent exam-style → novel transfer | Algebraic reasoning, alternative routes and error/uncertainty analysis |
| Practice | Retrieval, misconceptions, short inquiry | Core and Supplement pathways, mixed and practical reasoning | AS/A Level route, multi-step, cross-topic and unseen-data tasks |
| End | Explain evidence in a local context | Solve and justify decisions, reflect on mistake | Evaluate model limitations, tradeoff or proposal; explain evidence and uncertainty |

Build learner experience around one meaningful story per unit, not decorative storytelling. Follow through on the question at end of chapter using measurable evidence. TOK-inspired prompts: “How do we know?”, “What does the model omit?”, “When should we change our explanation?”, “Who benefits and what tradeoff?” No claim of an IB TOK programme or Cambridge requirement; label optional enrichment aligned with age. Retrieval schedule (e.g. next section, next week, later chapter) planned and tested; avoid invented claims about retention. Language ladder (glossary in plain English, scientific usage, examples and misconception; optional Indonesian teacher support). Do not conflate difficulty with long English sentences.

### 6.2 Assessment and practical integrity

- Build objective x component x cognitive process x representation matrix; original item IDs, independent solution/rubric, marks and acceptable alternative reasoning. Current official syllabus controls components and weights; 0893 stage/TWS alignment different from 0625 AO and 9702 AO. Do not transfer marking conventions blindly.
- Each mapped objective: explicitly taught, at least one matched practice and an assessment opportunity (cross-objective tasks allowed when mapping is explicit); track gaps and prerequisite objective. Formative questions should diagnose a specific misconception, not trick reading.
- Item design: distinguish recall, application, reasoning, analysis, planning and evaluation (separate from difficulty). MCQ distractors plausible misconceptions, exactly one defensible best answer, no clues from grammar/length; structured questions with transparent marks and alternative solutions, units/significant figures per context.
- Keep worked examples and parallel practice different in numbers and surface situations. Repeated exact examples are not evidence of transfer. Add cumulative mixed review, diagnostic feedback and a “why the other answer fails” explanation.
- Every numeric example independently solved by script (when computable) and reviewer. Check significant figures only after intermediate calculations, rounding policy, unit conversions, vector signs and uncertainty. Carry exact data throughout; do not tweak table values to force expected result.
- Practical workflow: question → risk assessment and approved supervision → apparatus model and resolution → variables and method → raw data (units, repeats, anomaly policy) → graph fit → interpretation and uncertainty → limitations and improvement. Repeat and improve to answer scientific question, not rote “human error.” No hazardous activity merely because it appears in an example; use safe substitute or data/simulation reviewed by teacher.
- For Paper 3/5 or practical components: use current official instructions, command words, syllabus and marks; do not present universal rules for WAL or percentages. Separate gradient/intercept uncertainty, horizontal/vertical error, working and graph drawing conventions as component appropriate.
- Teacher pack: lesson plans, misconceptions, differentiation, lab setup and safety, marking guidance, alternative solutions, accessibility, extension and teaching time estimate from trial. Student answer key separated as appropriate; avoid exposing teacher-only keys publicly. No external copyrighted question bank redistribution; create original Cambridge-aligned style tasks and cite permissible evidence.

### 6.3 Cross-book spiral (shared concept map; not copy-paste)

| Thread | 0893 foundation | 0625 model | 9702 deeper reasoning |
|---|---|---|---|
| Measurement and evidence | repeat, resolution, fair test where relevant | calibration, uncertainty sources, graph | transformed uncertainties, gradients, planning & evaluation |
| Motion and force | observations and resultant | vector graphs, acceleration, momentum | equations, system boundaries, fields, oscillation |
| Energy | transfer, conservation | quantitative work/power/efficiency | thermodynamics, fields, quantum and models |
| Matter | particles and atoms | particle thermal models, nuclear | ideal gas, statistical models, particle physics |
| Electricity | charge, simple circuits | circuits, power and induction | Kirchhoff, fields, capacitance, AC |
| Waves and imaging | sound/light observation | optics, wave properties | superposition, quantum, medical imaging |
| Earth/space | cycles, ecosystems, seasons | energy, orbital/expanding universe | gravity, cosmological evidence & uncertainty |

### 6.4 SDGs scientifically connected (all 17 across trilogy, not every chapter)

Use UN goals, level-appropriate quantifiable scenario, source, scientific mechanism, uncertainty/ethical tradeoff and purposeful student task. Retain complete goal coverage at portfolio level. The 5 Ps grouping on cover can remain with readable legend, but internal lessons need specific evidence and avoid claiming one technology “solves” all.

| SDG | Meaningful science connection and evidence task |
|---|---|
| 1 No Poverty | compare energy access/cost scenarios; distinguish correlation and cause |
| 2 Zero Hunger | water/light plant-growth data, soil or food storage |
| 3 Health | health physics, clean water or air, fictional/sourced data and limitations |
| 4 Quality Education | accessibility evaluate a graph and compare learning resources |
| 5 Gender Equality | inclusive participation in STEM, anonymised or aggregate participation data, no stereotypes |
| 6 Clean Water | filtration vs dissolved pollutants, density and sampling; never declare water potable from appearance |
| 7 Clean Energy | efficiency of renewables/storage, boundaries and capacity vs energy |
| 8 Decent Work | workplace energy/noise/ergonomics, safe equipment, productivity metrics cautiously |
| 9 Industry/Innovation | sensors, material properties, engineering prototypes and failure analysis |
| 10 Reduced Inequalities | compare connectivity/energy access, cost assumptions, assistive technology |
| 11 Sustainable Cities | transport energy, thermal comfort, infrastructure and uncertainty |
| 12 Responsible Consumption | life-cycle boundary, mass balance, reuse/recycling tradeoffs |
| 13 Climate Action | greenhouse energy balance and sourced trend data, mitigation vs adaptation |
| 14 Life Below Water | ecosystems, dissolved substances, sampling and spectral sensing |
| 15 Life on Land | habitat survey, biodiversity, erosion and restoration evidence |
| 16 Peace/Justice | integrity of evidence, reproducibility, transparent measurement and decision fairness |
| 17 Partnerships | collaborative monitoring with open methods, common units and attribution |

For each selected SDG exercise require a measurable question, evidence-based answer and limitation. Where social/ethical elements exceed science, clearly differentiate evidence and values; no forced numerical pseudo-analysis.

## 7. Curriculum coverage, source discipline and version governance

Create `curriculum-map.csv` using authorised current framework (0893 stage-specific, 0625 2026–28, 9702 2025–27 including updates and separate future-version mapping if requested). Exact official objective text only where authorised; use code + original paraphrase otherwise. Columns: book, syllabus version/date, objective ID, stage/core/supplement/AS/A Level, original summary, prerequisite, chapter/page/section, taught evidence, figure IDs, practical, assessment item IDs, marking, evidence status, reviewer, date, source URL and status. Coverage must be independently confirmed, not counted by string matches; record “not applicable” justification. Explicitly list changes from previous syllabus and future syllabus separately. Maintain changelog.

Source record per claim: `claim_id, source_url, edition/date, page, access_date, source_type, evidence_note, rights, citation, reviewer`. Use official primary sources, peer-reviewed evidence, credible datasets, SI authority; do not use LLM output as source. Distinguish simulated, adapted and measured data. Verify rights for original illustrations, photo, typeface, logo, map, data, code and past-paper materials; public repo is not a license to distribute protected resources. Private review materials must stay outside public repo. Cite precisely (page/section not generic home page). No invented DOIs, ISBN, endorsement seals, results, citations or teacher sign-off. Use spelling consistent British English unless author chooses another house style. Use terminology precisely across trilogy and maintain bilingual glossary only as supplemental resource.

## 8. Proposed independent scoring rubric (100 points; apply after revision)

| Dimension | Weight | Required evidence |
|---|---:|---|
| Scientific and mathematical correctness | 20 | all formulas/claims/diagrams independently validated; no wrong numerical solutions |
| Official syllabus alignment and completeness | 15 | 100% applicable objective map with taught/practised/assessed evidence; correct tiers/components |
| Learning progression and conceptual explanations | 15 | sequence, prerequisite, misconceptions, worked/faded/independent/transfer tasks |
| Assessment and exam readiness | 12 | blueprint, original items, audited marks/alternatives, trial item analysis |
| Inquiry, practical and safety | 10 | risk sign-off, data chain, stage/component-appropriate investigations |
| Scientific visual accuracy & readability | 10 | figure registry & validation, review of all 100% authored/assembled pages |
| Editorial, typography, accessibility, UX | 8 | print/mobile proofs, text/math, accessible navigation |
| TOK/STEM/SDG authenticity and source integrity | 5 | evidence, tradeoffs, meaningful context, provenance |
| Teacher support and maintainability | 5 | teacher guide, reproducible build, documented change and regression |
| **Total** | **100** | **No compensating for P0/P1 failures** |

Rate each dimension 0–4 against evidence: 0 absent/unsafe; 1 inconsistent; 2 partial; 3 substantively meets acceptance; 4 independently verified and trial-supported with documented limits. Weighted score = sum(weight × level/4). Record reviewer scores separately, reconcile differences; do not assign invented benchmark ratings. **R5 internal target ≥90**, every dimension ≥3, all hard gates pass, no unresolved P0/P1; a score alone never authorises launch. Prior scores above are indicative and not back-calculated by this rubric. Proposed scoring packet per title includes 61 chapter review sheets, objective matrix, item checks and asset checks; publisher metrics only after data.

### Demonstrating superiority rather than claiming it

Acquire authorised editions of relevant competitor titles and accompanying student resources. Select matched objectives and comparable grade/route, blinded excerpts in random order, equal study time and comparable task difficulty; evaluate scientifically accurate comprehension, independently marked original transfer tasks, delayed retention, learner time-to-correct explanation, diagram comprehension, accessibility and teacher preparation time. Use consent/school governance for minors, anonymise data, opt-out, no personal identifiers in repo. Pre-register measures and decision rule; pilot small for defects, then larger appropriately planned comparisons, report uncertainty, sample bias, null findings, and material applicability. Example target (not a measured outcome): at least comparable learning and exam skills, improved transfer or diagram comprehension, lower accessibility friction, and no reduction in factual safety. Report each comparator and domain honestly. No blanket “better than OUP/CUP/Hodder/MCE” before robust comparative evidence.

## 9. Execution roadmap for Grok/dots (revision not yet authorised to publish)

| Phase | Tasks | Exit deliverable |
|---|---|---|
| 0 Freeze | Record baselines, hashes, Git commit/Drive IDs and Pages artifact URLs, versions; archive read-only copies with access controls | Manifest and rollback plan; no overwrite |
| 1 Blockers | Fix P0/P1 defects section 3; verify science, practical safety and key calculations first | Issue log with reviewed before/after; reviewed blocker corrections |
| 2 Curriculum | Confirm current official versions; build objectives map and identify omissions/overreach; define all 61 chapter rewrite briefs | Signed mapping, chapter content requirements, no untracked deletion |
| 3 Architecture | Design visual grids/cover wraps, student route, teacher pack, source and item registries | Three prototype chapters (one per book), sample print and responsive pages |
| 4 Rewrite | Rework concept progression and practices, create original materials, regenerate precise scientific diagrams; independently solve every numerical question | Per chapter review, source files and manifests |
| 5 Build | Compile master PDFs and flipbooks into staging; front/back integrated with interior and correct order | Build log, preflight report, PDF and staging checks |
| 6 Independent QA | Reviewer panel and teacher pilot; resolve failures; compare benchmark samples | Signed decisions, actual scores and learning evidence, no fake approvals |
| 7 Release | Owner approves separately; archive previous editions, publish approved artifacts to Drive and GitHub Pages, verify rollout and rollback | Public URL verification, checksums, changelog, release note, accessible offline files |

Suggested work items: P0 first (SC-02, IG-06, IG-09 check, AL-10 check); P1 all scientific and numerical; then objective trace; then all visual/assets and reading order; then teacher resources and trial. Parallelise only independent tasks; merge once source IDs, baseline and review rules agreed. One chapter per PR or coherent module; no sweeping rewrite without content coverage diff. Preserve book authorship, title and learning goals; archive versions rather than erase previous artifacts. Existing Creator Studio rules apply: main docs/source separate from gh-pages output, do not touch unrelated products or APIs; review generation and publication separately, owner approval for public deployment.

Suggested issue schema:

```yaml
id: AL-06
book: "9702"
baseline: "v4.0-R4"
locator: "PDF p357"
priority: P1
type: scientific-data
observed: "uncertainty prose and table inconsistent"
expected: "canonical data, propagated uncertainties, verified plot and answer"
source: "author dataset / syllabus section / independent computation"
before_after: null
figure_ids: []
objective_ids: []
status: open
reviewer: null
evidence: []
regression_test: "recompute every table row, transformed values, fit and answer"
```

Proposed project locations (do not assume they already exist): `editorial/manifest.json`, `editorial/curriculum-map.csv`, `editorial/claims.csv`, `editorial/assets.csv`, `editorial/items.csv`, `editorial/issues.csv`, `editorial/reviews/`, `editorial/build-reports/`. Avoid public answer keys or copyrighted/raw private assets. Maintain book-specific sources and shared components. Follow existing `docs/CREATOR-AGENTS.md`, `docs/LEARNING-DEPTH.md`, `docs/SYLLABUS-MAP.md`, `docs/PRODUCTION-PLAYBOOK.md`, `docs/SYLLABUS-REFERENCES.md`; do not silently override repository governance.

## 10. Hard release gates — definition of done

| Gate | Quantitative or binary acceptance | Evidence required |
|---|---|---|
| G01 Scope | 61/61 chapters and all appendices/front/back reviewed; no undocumented lost objective/content | old/new content map, chapter reviewer records |
| G02 Syllabus | 100% applicable current objectives with teach/practice/assessment evidence and correct route; years and updates verified | authorised objective map/sign-off |
| G03 Science | 100% claims, formulas, scientific objects and diagrams reviewed; all computable examples and solutions replayed; zero unresolved P0/P1 | independent reviewer, scripts/test outputs; no LLM self-certification |
| G04 Practical | all activities risk assessed and age/level matched; any high-risk method replaced or professionally approved institution-only | trained science/safety reviewer; data provenance |
| G05 Assessment | all original question/answer pairs, marks and alternatives reviewed; no copyrighted assessment leakage | assessment registry and reviewer |
| G06 Visual | every rendered page and all art reviewed at final size; zero unintended overlaps/crops/illegible labels; all <7 pt flags resolved or justified (e.g. genuine superscript) | preflight plus page-by-page signoff, source visual tests |
| G07 Accessibility | PDF text alternatives incl raster covers; 100% internal links correct, tested external/QR; keyboard and responsive tests; WCAG 2.2 AA web checks plus manual accessibility review | report, screenshots, issue closures; no unearned PDF/UA claim |
| G08 Brand & rights | 100% verified logo, asset licenses and references; no unauthorized official marks/ISBN/claims; no human figures in covers | rights register and approved print proof |
| G09 Integration | correct book front → complete interior → end → back; compare expected count, order, interior change manifest; print/mobile flipbook opens first & last and all chapters | build manifest, signed checksums; thumbnails correspond to PDF |
| G10 Deployment | staging approved; previous version archived; Drive/Pages served expected edition and hashes; paths, CORS, offline download and rollback tested | actual URLs and HTTP checks, dated verification, owner release approval |
| G11 Evidence of impact | proposed internal rubric ≥90, all dimensions ≥3; independent teacher feedback; competitive claims only if tested | actual data and study limitations |

Testing details: check PDF page box, raster DPI and embedded fonts, color profile and page dimensions; formula text encoding and math alt, image/label bounding boxes, orphan lines, duplicate headers, reference target and TOC destination, QR decode, hyperlinks, malformed HTML, image loading, keyboard focus, tab order, search and mobile text. Automated preflight detects candidates not final truth; render and inspect every page at 100%, including dark/background/contrast changes. Test all module URLs in staging, content-type/download, cache busting/version, first/last page, chapter TOC, search, accessibility fallback, viewport and offline. Don't report deployment success based on commit alone. No deploy in this audit.

## 11. References and comparison boundaries

- Cambridge Lower Secondary Science: https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-lower-secondary/curriculum/science/ ; endorsed resources https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-lower-secondary/resource-list/cambridge-lower-secondary-science-0893/
- 0893 framework copy consulted for objective pattern: https://myprotutoreducentre.com/wp-content/uploads/2024/10/Cambridge_Lower_Secondary_Science_Curriculum_0893.pdf — third-party mirror; verify against authorised current official copy before sign-off, do not redistribute it.
- Cambridge IGCSE Physics 0625 2026–2028 syllabus: https://www.cambridgeinternational.org/Images/697209-2026-2028-syllabus.pdf ; update https://www.cambridgeinternational.org/Images/748914-2026-2028-syllabus-update.pdf ; endorsed resources https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-igcse-physics-0625/endorsed-resources/
- Cambridge AS & A Level Physics 9702 2025–2027 syllabus: https://www.cambridgeinternational.org/Images/664565-2025-2027-syllabus.pdf ; updates https://www.cambridgeinternational.org/Images/766563-2025-2027-syllabus-update.pdf ; endorsed resources https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-physics-9702/endorsed-resources/
- Cambridge endorsement explanation https://www.cambridgeinternational.org/support-and-training-for-schools/endorsed-resources/ ; verify separately against the examination year and any syllabus updates; links to updates are audit references, not a claim that every later revision has been fully mapped.
- OUP product context https://www.oup.es/cambridge-lower-secondary-complete-science/ and https://oup.com.pk/school-textbooks/physics.html ; Cambridge publisher sample https://assets.cambridge.org/97811087/42788/excerpt/9781108742788_excerpt.pdf ; MCE https://www.mceducation.com/cambridge-international/cambridge-lower-secondary-science and https://www.mceducation.com/cambridge-international/cambridge-physics-chemistry-biology ; Hodder/Hachette relevant products via endorsed resource lists above. Public descriptions and sample support benchmark design, not comparative outcome estimates.
- BIPM SI Brochure https://www.bipm.org/en/si-brochure-9 ; UN SDGs https://sdgs.un.org/goals ; ACS school lab safety https://institute.acs.org/acs-center/lab-safety/education-training/high-school-labs/student-lab-code-of-conduct.html ; W3C WCAG 2.2 https://www.w3.org/TR/WCAG22/ .
- Project public 0625 modules: https://sugeng-riyanto.github.io/Physics-Ecosystem/flipbook/0625/ ; R4 master snapshots and SHA register below. Files inspected are baseline, not a guarantee current live deployment matches them. Verify current source status before work.

## Appendix — source snapshot hashes (SHA-256)

| Book | PDF baseline filename | Pages | SHA-256 |
|---|---|---:|---|
| 0893 | 0893-Checkpoint-Science-Complete-Student-Book-Master-v5.0-R4-Scientifically-Accurate.pdf | 221 | `7bce6ba36c3b7b8203884cc8944fad26ad3db183e1838f7d0b5f770c13db2daf` |
| 0625 | 0625-00-Front-Matter-Student.pdf | 16 | `52425e2c38441eedd4a187ab275ef0ca8a1ecf1cd2e72686390694376237dfcf` |
| 0625 | 0625-99-End-Matter-Student.pdf | 10 | `928e13e67e6e40413fc45c769f0a2fa25991fcb14c1f95a52c069d271ffcef92` |
| 0625 | 0625-Appendix-A-Practical-and-Exam-Skills-Handbook-Student.pdf | 26 | `4e16a55a4640046cc47f14a7a4b1619959499e39d883630ca2528755a996a34d` |
| 0625 | 0625-Ch01-1.1-Physical-Quantities-Student.pdf | 18 | `13ac63290bcfe101c4e11562e0e6241d9f11a067150d448fefdd909ad069df69` |
| 0625 | 0625-Ch02-1.2-Motion-Student.pdf | 18 | `725598e39ab7a7d531e0746b21d205c328c1a02d1d3637a0d3f389b9f15dc5b2` |
| 0625 | 0625-Ch03-1.3-1.4-Mass-Weight-Density-Student.pdf | 18 | `b96d41dec5a68f6c6b0099e5ff985253167430f4066678c9164853036c286e86` |
| 0625 | 0625-Ch04-1.5.1-Effects-of-Forces-Student.pdf | 18 | `5bedbe7389a2fc291c7104e4067f95c6d28ea05c0215b2f652f5cf511bc4a3d4` |
| 0625 | 0625-Ch05-1.5.2-1.5.3-Turning-Effect-Centre-of-Gravity-Student.pdf | 18 | `4d52af58adabbcedae6c17b455964e14c7d972cc5e59109c347a868a76c7f798` |
| 0625 | 0625-Ch06-1.6-Momentum-Student.pdf | 18 | `f1dad410435e6d08b1b788cd7bbac4ac8e8089a5424974f2ea9c87a69b66e468` |
| 0625 | 0625-Ch07-1.7-Energy-Work-Power-Student.pdf | 18 | `e13bf608a554c4b9adb002af233c02ff6510ffa60d75fc343dcd24ad6e995f6b` |
| 0625 | 0625-Ch08-1.8-Pressure-Student.pdf | 18 | `d35dbfdc2877fbd5078661c86dc58d934e29d005598ff741c19f0dd47aa92d14` |
| 0625 | 0625-Ch09-2.1-States-of-Matter-Gases-Student.pdf | 18 | `7a7c37057db6a443311c1879dd73e11eea634ad0001666f3f79cb3e0eff9da1a` |
| 0625 | 0625-Ch10-2.2-Thermal-Properties-Student.pdf | 18 | `bd1b8e6d057b6024f612f7063b0f96250fe7a9b40769a3bec42ceab16a2df7ac` |
| 0625 | 0625-Ch11-2.3-Thermal-Energy-Transfer-Student.pdf | 18 | `25fd2a3c32fc712e7aad21230e7b447e822ae37d5fa2af4ca8fdfe364fffd562` |
| 0625 | 0625-Ch12-3.1-General-Properties-of-Waves-Student.pdf | 18 | `8aeb712c9931d55ad485b763e89af85231eba393b028567bfeac99e80dbf9f91` |
| 0625 | 0625-Ch13-3.2-Light-Student.pdf | 19 | `9d3dd1c9fca9d77acab7207f9474119e8514d53badbec2c9259a732e428e91be` |
| 0625 | 0625-Ch14-3.3-3.4-EM-Spectrum-Sound-Student.pdf | 18 | `11a4769452b4c2a712ff30e5411e73664b28a75748aaa3386601f59b48691ba5` |
| 0625 | 0625-Ch15-4.1-Simple-Phenomena-of-Magnetism-Student.pdf | 18 | `ac61401c3d36a3dbf0e25bacb8506a956f1b1ac70bf557aad2680417be1d7403` |
| 0625 | 0625-Ch16-4.2-4.3-Electricity-and-Circuits-Student.pdf | 18 | `ec8a4b594aa25f6e41e2be1e1760fe28e01a0877f752b1775dd18e48152e42d1` |
| 0625 | 0625-Ch17-4.4-Electrical-Safety-Student.pdf | 18 | `5d383d41b75f3777fea5641de50ba365dae743660cf947b040bcef1b6ad36b26` |
| 0625 | 0625-Ch18-4.5-Electromagnetic-Effects-Student.pdf | 18 | `57ba97cffe520eee3809e2523aa6fa50e61bb1ea55af22aff64610885feffee8` |
| 0625 | 0625-Ch19-5.1-5.2-Nuclear-Physics-Student.pdf | 18 | `867687b401e5c776c454430eae7382dbc1f9b518af5c3e7d4617afe3b74e3cee` |
| 0625 | 0625-Ch20-6.1-6.2-Space-Physics-Student.pdf | 18 | `17b6483e9abfb02cbc2d6481782b3e9b7c966592f309c7b34eda81bbc5ce9681` |
| 9702 | 9702-AS-AL-Physics-Complete-Student-Book-Master-v4.0-R4-Scientifically-Accurate.pdf | 370 | `3efb4bb0b4994b65f2746aa3d4e8cfc06c3d26df3fd633ddf69048749a2887bd` |

**Closing instruction for revision agents:** This file is the master editorial brief and evidence register, not a substitute for professional scientific/safety review. Use the baseline hashes, preserve assets and versions, complete all chapter and gate evidence, and bring unresolved decisions to the author. Never claim compliance, deployment or publisher superiority until evidence exists.
