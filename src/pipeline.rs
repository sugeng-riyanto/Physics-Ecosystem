use crate::{catalog, workflow};
use serde::{Deserialize, Serialize};
use serde_json::{Value, json};

const fn default_duration() -> u32 {
    300
}
fn default_angle() -> String {
    "prediction".into()
}

#[derive(Clone, Debug, Deserialize, Serialize)]
#[serde(default)]
pub struct Brief {
    pub duration_seconds: u32,
    pub angle: String,
    pub audience: String,
    pub objective: String,
    pub chapter_id: String,
}
impl Default for Brief {
    fn default() -> Self {
        Self {
            duration_seconds: default_duration(),
            angle: default_angle(),
            audience: String::new(),
            objective: String::new(),
            chapter_id: String::new(),
        }
    }
}
impl Brief {
    fn valid_text(s: &str) -> bool {
        s.chars().count() <= 160 && !s.chars().any(char::is_control)
    }
    pub fn normalized(mut self) -> Option<Self> {
        if !matches!(self.duration_seconds, 60 | 180 | 300)
            || !matches!(
                self.angle.as_str(),
                "prediction" | "demonstration" | "misconception"
            )
            || !Self::valid_text(&self.audience)
            || !Self::valid_text(&self.objective)
            || !matches!(self.chapter_id.as_str(), "" | catalog::CHAPTER_ID)
        {
            return None;
        }
        self.audience = self.audience.trim().into();
        self.objective = self.objective.trim().into();
        Some(self)
    }
}

// One brief, one persisted draft. All steps are local, deterministic and side-effect-free.
pub fn run(topic: &str, language: &str, brief: Brief) -> Value {
    let id = language == "id";
    let mut plan = workflow::build_plan(topic, language);
    let title_topic: String = topic.chars().take(49).collect();
    let duration = brief.duration_seconds;
    let minutes = duration / 60;
    let angle = brief.angle.as_str();
    let i = match angle {
        "demonstration" => 1,
        "misconception" => 2,
        _ => 0,
    };
    let prediction_title = if id {
        format!("{title_topic}: Konsep dan Contoh dalam {minutes} Menit")
    } else {
        format!("{title_topic}: A Concept and Example in {minutes} Minutes")
    };
    plan["ideas"][0]["title"] = json!(prediction_title);
    let chosen_idea = plan["ideas"][i].clone();
    let alternates = (0..3)
        .filter(|j| *j != i)
        .map(|j| plan["ideas"][j]["title"].clone())
        .collect::<Vec<_>>();
    plan["packaging"]["title"] = chosen_idea["title"].clone();
    plan["packaging"]["alternate_titles"] = json!(alternates);
    plan["packaging"]["idea_id"] = chosen_idea["id"].clone();
    let (hook, image, thumb) = match (id, angle) {
        (true, "demonstration") => (
            "Perlihatkan alat dan hasil yang akan diukur, lalu demonstrasikan satu perubahan.",
            "Benda sehari-hari asli dengan label pengukuran yang kontras.",
            "SATU DEMO",
        ),
        (true, "misconception") => (
            "Tampilkan dua jawaban yang tampak masuk akal. Beri alasan hanya setelah penonton memilih.",
            "Dua diagram bersebelahan; sorot satu perbedaan.",
            "MANA BENAR?",
        ),
        (true, _) => (
            "Ajukan pertanyaan prediksi sebelum menunjukkan hasil.",
            "Satu objek utama dengan pertanyaan singkat berkontras tinggi.",
            "COBA TEBAK!",
        ),
        (false, "demonstration") => (
            "Show the setup and observable result, then demonstrate one change.",
            "A real everyday object with clear measurement labels.",
            "ONE DEMO",
        ),
        (false, "misconception") => (
            "Present two plausible answers and wait for a choice before explaining.",
            "Two diagrams side by side highlighting one difference.",
            "WHICH IS RIGHT?",
        ),
        (false, _) => (
            "Ask viewers to make a prediction before showing what happens.",
            "One large object and a short, high-contrast question.",
            "CAN YOU GUESS?",
        ),
    };
    plan["packaging"]["thumbnail_concept"] = json!(image);
    plan["packaging"]["thumbnail_text"] = json!(thumb);
    if let Some(outline) = plan["outline"].as_array_mut() {
        for beat in outline.iter_mut() {
            for k in ["start_seconds", "end_seconds"] {
                if let Some(seconds) = beat[k].as_u64() {
                    beat[k] = json!(seconds * u64::from(duration) / 300);
                }
            }
        }
        outline[0]["narration_beat"] = json!(format!("{topic}: {hook}"));
        outline[0]["shot"] = json!(image);
        if !brief.objective.is_empty() {
            outline[1]["narration_beat"] = json!(brief.objective);
        }
        if !brief.audience.is_empty() {
            let beat = outline[1]["narration_beat"].as_str().unwrap_or_default();
            let audience = if id {
                "Sesuaikan contoh untuk"
            } else {
                "Adapt the example for"
            };
            outline[1]["narration_beat"] = json!(format!("{beat} {audience}: {}.", brief.audience));
        }
        // Put the answer pause in the timed beat instead of leaving timing to guesswork.
        outline[3]["answer_pause_seconds"] = json!(if duration == 60 { 3 } else { 5 });
        if duration == 60 {
            outline[3]["narration_beat"] = json!(if id {
                "Tampilkan satu soal singkat, beri jeda tiga detik, lalu jelaskan jawabannya."
            } else {
                "Show one quick question, pause for three seconds, then explain the answer."
            });
        }
    }
    plan["schema_version"] = json!(2);
    plan["brief"] = json!(brief);
    plan["publication_target"] = catalog::target();
    if let Some(chapter) = catalog::chapter(&brief.chapter_id, language) {
        let link = chapter["reading_url"].as_str().expect("known reading link");
        let description = plan["packaging"]["description"]
            .as_str()
            .unwrap_or_default();
        let cta = if id {
            "Baca bab pendamping"
        } else {
            "Read the companion chapter"
        };
        plan["packaging"]["description"] = json!(format!("{description}\n\n{cta}: {link}"));
        plan["book_chapter"] = chapter;
    }
    plan["selected_idea"] = chosen_idea;
    plan["production"] = json!({
        "duration_seconds": duration,
        "visual_direction": if id { "Pakai diagram bergerak atau contoh nyata ketika membantu konsep; pakai label besar untuk ponsel." }
            else { "Use motion diagrams or real examples where they clarify the concept; use large mobile-friendly labels." },
        "narration": if id { "Draf saja. Butuh rekaman atau model suara yang disetujui pemilik." }
            else { "Draft only. Use an owner-approved recording or voice model." },
        "captions": if id { "Sinkronkan setelah narasi final; belum dihasilkan." }
            else { "Align after final narration; captions are not generated yet." },
    });
    plan["pipeline"] = json!([
        {"stage":"brief","from":[],"state":"validated"},
        {"stage":"idea","from":["brief"],"state":"draft_ready"},
        {"stage":"packaging","from":["idea","brief"],"state":"draft_ready"},
        {"stage":"outline","from":["packaging","brief"],"state":"draft_ready"},
        {"stage":"production","from":["outline"],"state":"draft_ready"},
        {"stage":"review","from":["production","outline","packaging"],"state":"needs_human_review"}
    ]);
    plan
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn selected_idea_flows_into_packaging_and_timeline() {
        let a = run(
            "Bandul",
            "id",
            Brief {
                angle: "misconception".into(),
                duration_seconds: 60,
                audience: "SMP".into(),
                objective: "Jelaskan amplitudo.".into(),
                chapter_id: catalog::CHAPTER_ID.into(),
            },
        );
        assert_eq!(a["selected_idea"]["id"], "misconception");
        assert_eq!(a["packaging"]["title"], a["selected_idea"]["title"]);
        assert_eq!(a["packaging"]["thumbnail_concept"], a["outline"][0]["shot"]);
        assert_eq!(
            a["outline"][1]["narration_beat"],
            "Jelaskan amplitudo. Sesuaikan contoh untuk: SMP."
        );
        let mut end = 0;
        for beat in a["outline"].as_array().unwrap() {
            assert_eq!(beat["start_seconds"], end);
            end = beat["end_seconds"].as_u64().unwrap();
        }
        assert_eq!(end, 60);
        assert_eq!(a["outline"][3]["answer_pause_seconds"], 3);
        assert_eq!(a["brief"]["audience"], "SMP");
        assert_eq!(a["qa"]["can_publish"], false);
        assert_eq!(a["book_chapter"]["chapter_id"], catalog::CHAPTER_ID);
        assert!(
            a["packaging"]["description"]
                .as_str()
                .unwrap()
                .contains("ASA-Summaries")
        );
        assert_eq!(a["publication_target"]["channel_id"], catalog::CHANNEL_ID);
        assert_eq!(a["pipeline"][5]["state"], "needs_human_review");
    }

    #[test]
    fn rejects_unsupported_brief_values() {
        for brief in [
            Brief {
                duration_seconds: 0,
                ..Brief::default()
            },
            Brief {
                angle: "unknown".into(),
                ..Brief::default()
            },
            Brief {
                objective: "line\nbreak".into(),
                ..Brief::default()
            },
        ] {
            assert!(brief.normalized().is_none());
        }
    }
}
