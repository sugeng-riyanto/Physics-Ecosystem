use serde_json::{Value, json};

pub fn build_plan(topic: &str, language: &str) -> Value {
    let primary = language.trim().split(['-', '_']).next().unwrap_or_default();
    let id = primary.eq_ignore_ascii_case("id");
    let topic = topic.split_whitespace().collect::<Vec<_>>().join(" ");
    let topic = if topic.is_empty() {
        if id { "Topik fisika" } else { "Physics topic" }
    } else {
        &topic
    };
    let short: String = topic.chars().take(49).collect();
    let (titles, angles, thumb, concept, summary, beats, shots, checks) = if id {
        (
            [
                format!("{short}: Konsep dan Contoh dalam 5 Menit"),
                format!("{short} dengan Satu Demonstrasi"),
                format!("{short}: Satu Miskonsepsi, Satu Latihan"),
            ],
            [
                "Mulai dari benar atau salah, lalu buktikan dengan contoh.",
                "Pilih benda sehari-hari dan minta penonton menebak hasil demonstrasi.",
                "Bedakan dua konsep yang sering tertukar, lalu cek dengan soal singkat.",
            ],
            "COBA TEBAK!",
            "Tampilkan satu benda utama dan pertanyaan singkat dengan kontras tinggi.",
            format!("Pelajari {topic} lewat demonstrasi, contoh terarah, dan satu soal latihan."),
            [
                format!("Tunjukkan contoh {topic} dan minta prediksi sebelum menjelaskan."),
                "Sebutkan tujuan belajar dan pengertian inti dengan bahasa sederhana.".into(),
                "Uji prediksi, lalu kerjakan contoh langkah demi langkah.".into(),
                "Bedakan jawaban yang benar dari miskonsepsi. Beri lima detik sebelum pembahasan."
                    .into(),
                "Rangkum aturan utama dan kapan aturan itu berlaku.".into(),
            ],
            [
                "Pembuka: close-up benda atau diagram.",
                "Tampilkan kata kunci dan beri label pada diagram.",
                "Animasi langkah demi langkah, satu perubahan per adegan.",
                "Tulisan soal, hitung mundur, lalu munculkan jawaban.",
                "Ringkasan visual tiga poin dan kredit sumber.",
            ],
            [
                "Verifikasi fakta, rumus, satuan, dan kunci jawaban.",
                "Konfirmasi izin aset dan suara; catat sumbernya.",
                "Periksa teks di ponsel, tempo narasi, dan jeda latihan.",
                "Minta persetujuan pemilik atas versi final sebelum publikasi.",
            ],
        )
    } else {
        ([format!("{short}: The Concept and an Example in 5 Minutes"), format!("{short} in One Demonstration"), format!("{short}: One Misconception, One Practice Question")],
         ["Start with a true-or-false prediction, then test it with an example.", "Use an everyday object and ask viewers to predict the outcome.", "Contrast two ideas learners might confuse, then check with a short question."],
         "CAN YOU GUESS?", "Show a single central object and a short, high-contrast question.",
         format!("Learn {topic} through a demonstration, a worked example and a practice question."),
         [format!("Show an example of {topic} and ask for a prediction before explaining."), "State the learning goal and define the core idea in plain language.".into(), "Test the prediction, then work through an example step by step.".into(), "Distinguish the correct answer from a misconception. Pause five seconds before revealing the answer.".into(), "Summarize the main rule and when it applies.".into()],
         ["Open with a close-up of the object or diagram.", "Show keywords and label the diagram.", "Animate the worked example, one change per shot.", "Show the question, countdown, and then the answer.", "End with a three-point visual recap and source credits."],
         ["Verify facts, equations, units and worked answers.", "Confirm asset and voice rights; record the sources.", "Check mobile text size, narration pacing and practice pauses.", "Obtain owner approval for the final version before publishing."])
    };
    let ideas: Vec<_> = ["prediction", "demonstration", "misconception"]
        .into_iter()
        .enumerate()
        .map(|(i, key)| json!({"id": key, "title": titles[i], "angle": angles[i]}))
        .collect();
    let outline: Vec<_> = [("hook", 0, 20), ("concept", 20, 70), ("example", 70, 175), ("practice", 175, 270), ("recap", 270, 300)]
        .into_iter().enumerate().map(|(i, (key, start, end))| json!({"id": key, "start_seconds": start, "end_seconds": end, "narration_beat": beats[i], "shot": shots[i]})).collect();
    let checklist: Vec<_> = ["facts", "rights", "accessibility", "approval"]
        .into_iter()
        .enumerate()
        .map(|(i, key)| json!({"id": key, "label": checks[i]}))
        .collect();
    json!({
        "schema_version": 1, "mode": "demo_rules", "language": if id { "id" } else { "en" }, "topic": topic,
        "evidence": {"live_analytics": false, "ai_generated": false},
        "ideas": ideas,
        "packaging": {"title": titles[0], "alternate_titles": &titles[1..], "thumbnail_text": thumb, "thumbnail_concept": concept, "description": summary},
        "outline": outline,
        "qa": {"status": "needs_review", "can_publish": false, "checklist": checklist}
    })
}
#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn reproducible_localized_and_not_live() {
        let plan = build_plan("  Ayunan\t bandul ", "ID-id");
        assert_eq!(plan, build_plan("Ayunan bandul", "id"));
        assert_eq!(plan["topic"], "Ayunan bandul");
        assert_eq!(plan["language"], "id");
        assert_eq!(plan["mode"], "demo_rules");
        assert_eq!(plan["evidence"]["live_analytics"], false);
        assert_eq!(plan["evidence"]["ai_generated"], false);
        assert_eq!(plan["qa"]["can_publish"], false);
    }
    #[test]
    fn titles_fit_and_outline_covers_five_minutes_without_gaps() {
        let plan = build_plan(&"É".repeat(160), "en");
        let mut end = 0;
        for beat in plan["outline"].as_array().unwrap() {
            assert_eq!(beat["start_seconds"].as_u64(), Some(end));
            end = beat["end_seconds"].as_u64().unwrap();
            assert!(end > beat["start_seconds"].as_u64().unwrap());
        }
        assert_eq!(end, 300);
        let ideas = plan["ideas"].as_array().unwrap();
        assert_eq!(ideas.len(), 3);
        assert!(
            ideas
                .iter()
                .all(|v| v["title"].as_str().unwrap().chars().count() <= 100)
        );
    }
}
