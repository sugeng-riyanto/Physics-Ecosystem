//! Review instructions and one lesson specification shared by the script and handout.
//! The prototype cannot attest to spoken audio, rendered slides, or student understanding.
use serde_json::{Value, json};

pub fn lesson_pack(plan: &Value, audience: &str, duration: u32, id: bool) -> Value {
    let worksheet = &plan["worksheet"];
    let focus = worksheet["focus_item"].as_u64().unwrap_or(2).clamp(1, 3) as usize;
    let objective = &plan["narration_draft"]["learning_goal"];
    let audience = if audience.is_empty() {
        if id {
            "Pelajar pada tingkat silabus yang dipilih; sesuaikan contoh bila diperlukan."
        } else {
            "Learners at the selected syllabus level; adapt the example when needed."
        }
    } else {
        audience
    };
    let pause = plan["outline"][3]["answer_pause_seconds"]
        .as_u64()
        .unwrap_or(8);
    let follow_up: Vec<_> = (1..=3).filter(|n| *n != focus).collect();
    let (preflight, playback) = if id {
        (
            [
                "Kecocokan silabus: satu tujuan terukur, kata kerja, tingkat Bloom, dan prasyarat untuk audiens ini.",
                "Kedalaman materi: definisikan konsep, jelaskan sebab atau model, tunjukkan asumsi, dan cek satuan serta angka.",
                "Presentasi: satu perubahan visual per penjelasan, diagram asli yang terbaca pada layar HP, label dan grafik sesuai naskah.",
                "Pemahaman: tanyakan prediksi atau tampilkan miskonsepsi, beri jeda sebelum jawaban, lalu minta alasan.",
                "Worksheet: tujuan dan tingkat sama, soal lanjutan berbeda dari soal fokus, kunci guru berisi langkah atau kriteria penilaian.",
            ],
            [
                "Audio: dengarkan rekaman akhir; cek artikulasi, jeda, pengucapan istilah, noise, kliping, dan musik yang tidak menutup suara.",
                "Sinkronisasi: periksa slide terhadap narasi, kemunculan label, jeda soal, pembahasan, dan subtitle.",
                "Uji pemahaman: minta pelajar sasaran menjelaskan satu alasan dan menjawab satu soal transfer tanpa melihat kunci.",
                "Rilis: tinjau visual/audio akhir, sumber dan hak aset, lalu minta persetujuan versi final.",
            ],
        )
    } else {
        (
            [
                "Syllabus and audience: one measurable goal, command word, Bloom process, and appropriate prerequisites.",
                "Depth and accuracy: explain the model, reasoning and assumptions; check units, numbers and the worked example.",
                "Slides: reveal one visual change at a time, with original diagrams, correct labels and readable mobile text.",
                "Understanding: ask for a prediction or address a misconception, pause before the answer, and ask why.",
                "Worksheet: same goal and level; follow-up tasks assess transfer; separate teacher key gives working or criteria.",
            ],
            [
                "Audio: listen to the finished file for clear words, natural pauses, correct pronunciation, clipping, noise and music masking.",
                "Sync: inspect the rendered slides, spoken cues, pause, answer reveal and captions together.",
                "Learning check: ask a learner in the target audience to explain a reason and answer a transfer task without the key.",
                "Release: review the final media and rights, then obtain approval for that exact version.",
            ],
        )
    };
    json!({
        "audience":audience,"learning_goal":objective,
        "bloom":plan["narration_draft"]["bloom"],"command":plan["narration_draft"]["command"],
        "duration_target_seconds":duration,
        "focus_question_number":focus,
        "video_practice_prompt":worksheet["questions"][focus-1],
        "reveal_after_pause_seconds":pause,
        "teacher_answer_or_criteria":worksheet["answer_key"][focus-1],
        "follow_up_question_numbers":follow_up,
        "preflight_checks":preflight,"playback_checks":playback,
        "review_status":if id {"Perlu ditinjau; audio dan slide final belum diperiksa."} else {"Review needed; final audio and slides have not been checked."},
    })
}
