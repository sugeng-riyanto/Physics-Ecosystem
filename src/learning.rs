use serde_json::{Value, json};
use std::sync::OnceLock;

pub fn profiles() -> &'static Value {
    static DATA: OnceLock<Value> = OnceLock::new();
    DATA.get_or_init(|| {
        serde_json::from_str(include_str!("../data/learning-depth.json"))
            .expect("valid learning-depth data")
    })
}

pub fn build(syllabus: Option<&Value>, depth: &str, language: &str) -> Value {
    let id = language == "id";
    let (label, bloom, prompts, concepts, practice, evidence) = match (id, depth) {
        (true, "basic") => (
            "Dasar",
            ["Mengingat", "Memahami"],
            ["Identifikasi", "Jelaskan"],
            "Makna, satuan, dan satu contoh.",
            "Amati satu perubahan dan catat hasilnya.",
            "Jelaskan dengan kata sendiri.",
        ),
        (true, "advanced") => (
            "Lanjut",
            ["Mengevaluasi", "Mencipta"],
            ["Evaluasi", "Rancang"],
            "Asumsi, batas model, dan alternatif.",
            "Nilai kualitas bukti dan rancang perbaikan.",
            "Beri keputusan, alasan, dan batas kesimpulan.",
        ),
        (true, _) => (
            "Menengah",
            ["Menerapkan", "Menganalisis"],
            ["Terapkan", "Analisis"],
            "Pilih model dan hubungkan dengan data.",
            "Ubah satu variabel dan bandingkan hasil.",
            "Pakai konsep pada situasi baru dengan alasan.",
        ),
        (false, "basic") => (
            "Basic",
            ["Remember", "Understand"],
            ["Identify", "Explain"],
            "Meaning, units, and one familiar example.",
            "Observe one change and record it.",
            "Explain it in your own words.",
        ),
        (false, "advanced") => (
            "Advanced",
            ["Evaluate", "Create"],
            ["Evaluate", "Design"],
            "Assumptions, limitations, and alternatives.",
            "Evaluate the quality of evidence and plan an improvement.",
            "Give a justified decision and a limitation.",
        ),
        (false, _) => (
            "Intermediate",
            ["Apply", "Analyze"],
            ["Apply", "Analyse"],
            "Choose a model and connect it to data.",
            "Change one variable and compare results.",
            "Apply the concept in a new situation and justify the reasoning.",
        ),
    };
    let profile = syllabus
        .and_then(|s| s["syllabus_id"].as_str())
        .and_then(|key| profiles().get(key));
    // Keep draft language coherent when the user deliberately overrides the syllabus language.
    let picked = profile
        .filter(|p| p["language"] == language)
        .and_then(|p| p["levels"].get(depth));
    let get =
        |key: &str, fallback: Value| picked.and_then(|p| p.get(key)).cloned().unwrap_or(fallback);
    let detail = syllabus.filter(|s| s["syllabus_language"] == language);
    let practical = detail.and_then(|s| s["practical_task"].as_str());
    let practical_evidence = detail.and_then(|s| s["practical_evidence"].as_str());
    json!({
        "depth":depth,"label":label,"bloom":bloom,
        "commands":get("commands",json!(prompts)),
        "command_basis":picked.and(profile).and_then(|p|p["command_basis"].as_str()).unwrap_or("teaching_prompts"),
        "uses_syllabus_examples":picked.is_some(),
        "priority":get("priority",json!(concepts)),
        "practical":practical.map(|t| json!(t)).unwrap_or_else(|| get("practical",json!(practice))),
        "practical_selected":practical.is_some(),
        "practical_evidence":practical_evidence,
        "evidence":get("evidence",json!(evidence)),
        "selected_section":syllabus.and_then(|s|s["section"].as_str()),
    })
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn every_syllabus_has_three_complete_levels_with_sources() {
        let data = profiles().as_object().unwrap();
        let catalogue = crate::syllabi::index().as_array().unwrap();
        assert_eq!(data.len(), catalogue.len());
        for s in catalogue {
            let key = s["id"].as_str().unwrap();
            let row = &data[key];
            assert_eq!(row["language"], s["language"]);
            assert!(row["source_url"].as_str().unwrap().starts_with("https://"));
            for id in ["basic", "intermediate", "advanced"] {
                let r = &row["levels"][id];
                assert!(r["commands"].as_array().unwrap().len() >= 2);
                assert!(r["priority"].as_str().unwrap().len() > 8);
                assert!(r["practical"].as_str().unwrap().len() > 8);
                assert!(r["evidence"].as_str().unwrap().len() > 8);
            }
        }
    }

    #[test]
    fn profile_is_section_aware_but_can_fall_back_to_the_draft_language() {
        let s = crate::syllabi::section("cam-9702-25-27-01-1").unwrap();
        let p = build(Some(&s), "advanced", "en");
        let i = build(Some(&s), "advanced", "id");
        assert_eq!(p["uses_syllabus_examples"], true);
        assert_eq!(p["selected_section"], s["section"]);
        assert_eq!(i["uses_syllabus_examples"], false);
        assert_eq!(i["label"], "Lanjut");
    }
}
