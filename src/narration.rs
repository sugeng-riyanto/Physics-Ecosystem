use serde::{Deserialize, Serialize};
use serde_json::Value;

#[derive(Clone, Debug, Default, Deserialize, Serialize)]
#[serde(default)]
pub struct Script {
    pub introduction: String,
    pub main: String,
    pub closing: String,
}

impl Script {
    pub fn valid(&self) -> bool {
        [&self.introduction, &self.main, &self.closing]
            .iter()
            .all(|s| {
                s.chars().count() <= 5000
                    && !s
                        .chars()
                        .any(|c| c.is_control() && c != '\r' && c != '\n' && c != '\t')
            })
    }
}

pub fn processes(depth: &str, id: bool) -> [(&'static str, &'static str); 2] {
    match (depth, id) {
        ("basic", false) => [("remember", "Remember"), ("understand", "Understand")],
        ("basic", true) => [("remember", "Mengingat"), ("understand", "Memahami")],
        ("advanced", false) => [("evaluate", "Evaluate"), ("create", "Create")],
        ("advanced", true) => [("evaluate", "Mengevaluasi"), ("create", "Mencipta")],
        (_, false) => [("apply", "Apply"), ("analyze", "Analyze")],
        (_, true) => [("apply", "Menerapkan"), ("analyze", "Menganalisis")],
    }
}

pub fn goal(topic: &str, command: &str, id: bool) -> String {
    if id {
        format!("{} dalam konteks “{}”.", command, topic)
    } else {
        format!("{} in the context of “{}”.", command, topic)
    }
}

pub fn build(
    topic: &str,
    goal: &str,
    bloom: &str,
    command: &str,
    design: &Value,
    pause: u32,
    id: bool,
    overrides: &Script,
) -> Script {
    let action = match (id, bloom) {
        (true, "remember") => "Sebutkan satu istilah atau satuan yang diperlukan.",
        (true, "understand") => "Jelaskan maknanya dengan kata-katamu sendiri.",
        (true, "analyze") => "Cari pola dan tunjukkan bagian data yang mendukungnya.",
        (true, "evaluate") => "Bandingkan dua pilihan dan pertahankan pilihanmu dengan bukti.",
        (true, "create") => "Rancang pendekatanmu sendiri dan jelaskan cara mengujinya.",
        (true, _) => "Pilih konsep yang tepat dan terapkan pada situasi baru.",
        (false, "remember") => "Name one term or unit you need.",
        (false, "understand") => "Explain the idea in your own words.",
        (false, "analyze") => "Find a pattern and point to the data that supports it.",
        (false, "evaluate") => "Compare two options and defend your choice with evidence.",
        (false, "create") => "Design your own approach and explain how you would test it.",
        _ => "Choose the relevant idea and apply it to a new situation.",
    };
    let evidence = design["evidence"].as_str().unwrap_or_default();
    let (intro, main, close) = if id {
        (
            format!(
                "Pernahkah kamu bertanya, apa gunanya mempelajari {topic}? Hari ini target kita adalah: {goal} Langkah pertama, perhatikan contoh berikut."
            ),
            format!(
                "[Masukkan contoh asli sesuai topik. Tunjukkan satu hal yang berubah dan beri label pada visual.]\n\nApa yang kamu amati? Mari gunakan definisi atau hubungan yang tepat untuk memeriksa dugaan kita.\n\n[Isi konsep, langkah penyelesaian, satuan jika relevan, dan satu miskonsepsi. Jangan baca catatan dalam kurung.]\n\nSekarang giliranmu. {command} pada contoh baru ini. {action}\n\n[Jeda {pause} detik. Tampilkan jawaban asli beserta alasannya.]\n\nGunakan ini untuk mengecek jawabanmu: {evidence}"
            ),
            format!(
                "Kembali ke tujuan kita: {goal} Coba ceritakan langkah yang kamu pakai dan kapan langkah itu bisa digunakan lagi.\n\n[Tambahkan satu kesimpulan spesifik dan arahkan ke latihan atau bagian berikutnya.]"
            ),
        )
    } else {
        (
            format!(
                "What can {topic} help us explain? Today our learning goal is: {goal} Let’s start with an example."
            ),
            format!(
                "[Insert an original, topic-specific example. Reveal one change at a time and label the visual.]\n\nWhat do you notice? Let’s use the relevant definition or relationship to check our first idea.\n\n[Add the concept, worked steps, units where relevant, and one misconception. Do not read bracketed notes aloud.]\n\nYour turn. Use the command word ‘{command}’ on this new example. {action}\n\n[Pause for {pause} seconds. Reveal the original answer and reasoning.]\n\nHere is what to check in your answer: {evidence}"
            ),
            format!(
                "Return to our learning goal: {goal} Explain the step you used and when it would work again.\n\n[Add one specific takeaway and point to the next exercise or section.]"
            ),
        )
    };
    let choose = |value: &str, fallback: String| {
        if value.trim().is_empty() {
            fallback
        } else {
            value.trim().into()
        }
    };
    Script {
        introduction: choose(&overrides.introduction, intro),
        main: choose(&overrides.main, main),
        closing: choose(&overrides.closing, close),
    }
}
