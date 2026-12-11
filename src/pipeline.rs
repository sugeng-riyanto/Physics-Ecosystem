use crate::{catalog, goals, learning, narration, quality, syllabi, workflow, worksheet};
use serde::{Deserialize, Serialize};
use serde_json::{Value, json};

const fn default_duration() -> u32 {
    600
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
    pub source_note: String,
    pub source_label: String,
    pub chapter_id: String,
    pub syllabus_section_id: String,
    pub depth: String,
    pub bloom: String,
    pub command: String,
    pub supporting_goals: Vec<goals::SupportingGoal>,
    pub narration: narration::Script,
    pub worksheet: worksheet::Edits,
}
impl Default for Brief {
    fn default() -> Self {
        Self {
            duration_seconds: default_duration(),
            angle: default_angle(),
            audience: String::new(),
            objective: String::new(),
            source_note: String::new(),
            source_label: String::new(),
            chapter_id: String::new(),
            syllabus_section_id: String::new(),
            depth: "intermediate".into(),
            bloom: String::new(),
            command: String::new(),
            supporting_goals: Vec::new(),
            narration: narration::Script::default(),
            worksheet: worksheet::Edits::default(),
        }
    }
}
impl Brief {
    fn valid_text(s: &str) -> bool {
        s.chars().count() <= 160 && !s.chars().any(char::is_control)
    }
    pub fn normalized(mut self) -> Option<Self> {
        if !matches!(self.duration_seconds, 300 | 600 | 900)
            || !matches!(
                self.angle.as_str(),
                "prediction" | "demonstration" | "misconception"
            )
            || !matches!(self.depth.as_str(), "basic" | "intermediate" | "advanced")
            || !Self::valid_text(&self.audience)
            || !Self::valid_text(&self.objective)
            || !Self::valid_text(&self.source_label)
            || self.source_note.chars().count() > 3500
            || self
                .source_note
                .chars()
                .any(|c| c.is_control() && c != '\n' && c != '\r' && c != '\t')
            || !Self::valid_text(&self.command)
            || !Self::valid_text(&self.bloom)
            || !self.narration.valid()
            || !self.worksheet.valid()
            || (!self.chapter_id.is_empty() && !catalog::known_chapter(&self.chapter_id))
            || (!self.syllabus_section_id.is_empty()
                && (self.syllabus_section_id.len() > 100
                    || syllabi::section(&self.syllabus_section_id).is_none()))
        {
            return None;
        }
        self.audience = self.audience.trim().into();
        self.objective = self.objective.trim().into();
        Some(self)
    }
}

// One brief, one persisted draft. All steps are local, deterministic and side-effect-free.
pub fn run(topic: &str, language: &str, mut brief: Brief) -> Value {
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
    let reference = syllabi::section(&brief.syllabus_section_id);
    let design = learning::build(reference.as_ref(), &brief.depth, language);
    let default_bloom = narration::processes(&brief.depth, id)[0].0;
    if brief.bloom.is_empty() {
        brief.bloom = default_bloom.into();
    }
    if brief.command.is_empty() {
        brief.command = design["commands"][0].as_str().unwrap_or_default().into();
    }
    let goal = if brief.objective.is_empty() {
        goals::goal(
            reference.as_ref(),
            topic,
            &brief.command,
            &brief.bloom,
            language,
        )
    } else {
        brief.objective.clone()
    };
    let pause = match duration {
        300 => 5,
        900 => 12,
        _ => 8,
    };
    let mut script = narration::build(
        topic,
        &goal,
        &brief.bloom,
        &brief.command,
        &design,
        pause,
        id,
        &brief.narration,
    );
    if !brief.source_note.trim().is_empty() && brief.narration.main.trim().is_empty() {
        let label = if id {
            "Bahan dari sumber yang dipilih. Periksa istilah, angka, dan izin sebelum merekam."
        } else {
            "Material from the selected source. Check wording, figures and rights before recording."
        };
        script
            .main
            .push_str(&format!("\n\n[{label}]\n{}", brief.source_note.trim()));
    }
    // Editing title or duration does not create a duplicate for a syllabus catalogue selection.
    let identity = if brief.syllabus_section_id.is_empty() {
        format!(
            "topic:{}",
            topic
                .split_whitespace()
                .collect::<Vec<_>>()
                .join(" ")
                .to_lowercase()
        )
    } else {
        brief.syllabus_section_id.clone()
    };
    plan["draft_key"] = json!([identity, brief.depth, brief.bloom, brief.command, language]);
    plan["worksheet"] = worksheet::build(
        topic,
        &brief.syllabus_section_id,
        &goal,
        &brief.bloom,
        &brief.command,
        id,
        &brief.worksheet,
    );
    if brief.worksheet.questions.is_empty() {
        goals::build_tasks(
            &mut plan["worksheet"],
            reference.as_ref(),
            &goal,
            &brief.command,
            &brief.bloom,
            language,
        );
    }
    if !brief.worksheet.scenario.trim().is_empty() {
        plan["worksheet"]["scenario"] = json!(brief.worksheet.scenario.trim());
    }
    let selected_case = goals::case(reference.as_ref(), language);
    if let Some(case) = selected_case {
        if brief.narration.introduction.trim().is_empty() {
            script.introduction = match (id, angle) {
                (true, "demonstration") => {
                    format!("Mari amati {case}. Perhatikan apa yang berubah. Tujuan kita: {goal}")
                }
                (true, "misconception") => {
                    format!("Perhatikan {case}. Apa yang mudah disalahartikan? Tujuan kita: {goal}")
                }
                (true, _) => format!(
                    "Sebelum melihat hasil pada {case}, buat satu prediksi. Tujuan kita: {goal}"
                ),
                (false, "demonstration") => {
                    format!("Look at {case}. Notice what changes. Our learning goal: {goal}")
                }
                (false, "misconception") => format!(
                    "Consider {case}. What might we easily misread? Our learning goal: {goal}"
                ),
                (false, _) => format!(
                    "Before seeing the result for {case}, make one prediction. Our learning goal: {goal}"
                ),
            };
        }
        if brief.narration.main.trim().is_empty()
            && brief.syllabus_section_id == "cam-0625-26-28-02-1"
            && language == "en"
        {
            script.main = format!(
                "A fixed mass of gas in a rigid container warms from twenty-two to fifty-five degrees Celsius. For the absolute scale, add two hundred seventy-three. Faster particles collide with the walls more often and transfer more momentum per collision. A heated metal strip can also expand: the average spacing can increase, even though the particles themselves do not get bigger. Now use our learning goal: {goal}"
            );
            if !brief.source_note.trim().is_empty() {
                script.main.push_str(&format!(
                    "\n\n[Check the selected source before recording.]\n{}",
                    brief.source_note.trim()
                ));
            }
        }
    }
    // Closing answers the opening goal without inventing a result for a guided case.
    if brief.narration.closing.trim().is_empty() {
        let lower = brief.command.to_lowercase();
        if brief.syllabus_section_id == "cam-0625-26-28-02-1" && language == "en" {
            script.closing = match lower.as_str() {
                "calculate"|"determine" => "So, back to our opening question. The readings are 295 and 328 kelvin. The difference is 33 kelvin, just as it was 33 degrees Celsius. Changing the scale does not change the size of the temperature interval. Try the next example in the worksheet.".into(),
                "deduce" => "So, why did the pressure rise? The rigid container held the gas at constant volume. As the particles moved faster, collisions with the wall transferred more momentum. Higher pressure does not mean bigger particles. Try explaining the fixed-pressure case in the worksheet.".into(),
                _ => "So what actually expands? The metal strip gets longer because the average spacing between its particles can increase. The particles themselves do not get bigger. In the worksheet, use that distinction to explain another observation.".into(),
            };
        } else if plan["worksheet"]["kind"] == "worked_example" {
            let index = plan["worksheet"]["focus_item"]
                .as_u64()
                .unwrap_or(2)
                .clamp(1, 3) as usize
                - 1;
            let answer = plan["worksheet"]["answer_key"][index]
                .as_str()
                .unwrap_or_default();
            script.closing = if id {
                format!(
                    "Kembali ke tujuan awal. Inilah kesimpulan dari contoh kita. {answer} Sekarang coba situasi baru di worksheet dan jelaskan alasanmu."
                )
            } else {
                format!(
                    "Back to our opening question. Here is what the example tells us. {answer} Now try the next worksheet question and explain your reasoning."
                )
            };
        } else {
            script.closing = if id {
                format!(
                    "Kembali ke tujuan awal: {goal} Gunakan satu bukti untuk menjawabnya dengan kata-katamu sendiri. [Tulis kesimpulan fisika yang menjawab tujuan serta satu miskonsepsi yang perlu diluruskan sebelum merekam.] Coba soal lanjutan pada worksheet."
                )
            } else {
                format!(
                    "Back to our opening question. {goal} Use one piece of evidence to explain the result in your own words. [Write the actual scientific takeaway and correct one misconception before recording.] Try the follow-up question in your worksheet."
                )
            };
        }
    }
    if let Some(task) = design["practical"]
        .as_str()
        .filter(|_| design["practical_selected"] == true)
    {
        plan["worksheet"]["scenario"] = if brief.worksheet.scenario.trim().is_empty() {
            json!(task)
        } else {
            json!(brief.worksheet.scenario.trim())
        };
    }
    if let Some(evidence) = design["practical_evidence"].as_str() {
        plan["worksheet"]["practical_success_criteria"] = json!(evidence);
    }
    plan["references"] = json!({
        "official": reference.as_ref().and_then(|s|s["source_url"].as_str()),
        "syllabus_map": "/syllabus-map.md",
        "learning_depth": "/learning-depth.md",
    });
    plan["narration_draft"] = json!({
        "learning_goal":goal, "bloom": brief.bloom, "command":brief.command,
        "introduction":script.introduction, "main":script.main, "closing":script.closing
    });

    if let Some(outline) = plan["outline"].as_array_mut() {
        let (intro, closing) = match duration {
            300 => (15, 20),
            900 => (30, 60),
            _ => (30, 45),
        };
        let ends = [
            0,
            intro,
            duration * 23 / 100,
            duration * 58 / 100,
            duration - closing,
            duration,
        ];
        let sections = if id {
            ["Pembuka", "Isi", "Isi", "Isi", "Penutup"]
        } else {
            ["Introduction", "Main", "Main", "Main", "Closing"]
        };
        for (i, beat) in outline.iter_mut().enumerate() {
            beat["start_seconds"] = json!(ends[i]);
            beat["end_seconds"] = json!(ends[i + 1]);
            beat["part"] = json!(sections[i]);
        }
        outline[0]["narration_beat"] = json!(format!("{topic}: {hook}"));
        outline[0]["shot"] = json!(image);
        outline[1]["narration_beat"] = json!(goal);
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
        outline[3]["answer_pause_seconds"] = json!(pause);
        outline[3]["narration_beat"] = json!(if id {
            format!(
                "Berikan satu soal dengan situasi baru, beri jeda {pause} detik, lalu bahas alasan dan miskonsepsi."
            )
        } else {
            format!(
                "Give one transfer question, pause for {pause} seconds, then explain the reasoning and misconception."
            )
        });
        if duration == 900 {
            outline[2]["narration_beat"] = json!(if id {
                "Gunakan praktikum, analisis grafik, atau soal bertahap. Jelaskan alasan dan batas metode."
            } else {
                "Use a practical, graph analysis, or a multi-step problem. Explain the reasoning and limits."
            });
        }
    }
    if let Some(outline) = plan["outline"].as_array_mut() {
        outline[2]["practical_focus"] = design["practical"].clone();
        outline[3]["target_evidence"] = design["practical_evidence"]
            .as_str()
            .map_or_else(|| design["evidence"].clone(), |s| json!(s));
    }
    if !brief.source_note.trim().is_empty() {
        plan["source_notes"] = json!({
            "source":brief.source_label, "review_first": if id {"Ringkasan belum diverifikasi. Pilih satu cuplikan yang mendukung tujuan; tulis ulang sebelum publikasi."}
                else {"The excerpt has not been verified. Select one part that supports the goal; rewrite it before release."},
            "example_material":brief.source_note, "visual_idea":if id {"Gambar ulang satu diagram atau grafik dari konsep sumber; jangan salin aset yang belum diizinkan."}else{"Redraw one diagram or graph that illustrates the sourced concept; do not reuse unlicensed assets."},
        });
        if brief.worksheet.scenario.trim().is_empty()
            && plan["worksheet"]["kind"] == "guided_worksheet"
        {
            let excerpt: String = brief.source_note.trim().chars().take(650).collect();
            plan["worksheet"]["scenario"] = json!(excerpt);
        }
    }
    if !brief.supporting_goals.is_empty() {
        let mut additional = brief.supporting_goals.clone();
        let rank = |name: &str| {
            goals::BLOOM_ORDER
                .iter()
                .position(|b| *b == name)
                .unwrap_or(6)
        };
        additional.sort_by_key(|g| rank(&g.bloom));
        let additional=additional.iter().map(|g| {
            let task=goals::goal(reference.as_ref(),topic,&g.command,&g.bloom,language);
            let criteria=learning::build(reference.as_ref(),&g.depth,language)["evidence"].clone();
            json!({"depth":g.depth,"bloom":g.bloom,"command":g.command,"goal":task,"teacher_criteria":criteria})
        }).collect::<Vec<_>>();
        let mut path=additional.iter().map(|g|json!({"bloom":g["bloom"],"role":if id{"Pendukung"}else{"Supporting"},"goal":g["goal"]})).collect::<Vec<_>>();
        path.push(json!({"bloom":brief.bloom,"role":if id{"Utama"}else{"Primary"},"goal":goal}));
        path.sort_by_key(|g| rank(g["bloom"].as_str().unwrap_or_default()));
        plan["narration_draft"]["supporting_goals"] = json!(additional);
        plan["narration_draft"]["bloom_path"] = json!(path);
        plan["worksheet"]["supporting_tasks"] = json!(additional);
        if let Some(outline) = plan["outline"].as_array_mut() {
            outline[2]["supporting_tasks"] = json!(additional);
        }
    }
    let pack = quality::lesson_pack(&plan, &brief.audience, duration, id);
    if let Some(outline) = plan["outline"].as_array_mut() {
        outline[0]["shared_learning_goal"] = pack["learning_goal"].clone();
        if let Some(case) = selected_case {
            outline[2]["evidence_case"] = json!(case);
            outline[2]["shot"] = json!(if id {
                format!(
                    "Tampilkan satu data atau diagram berlabel untuk {case}; sorot bagian yang dipakai untuk menjawab tujuan."
                )
            } else {
                format!(
                    "Show one labelled diagram or dataset for {case}; highlight the evidence needed for the learning goal."
                )
            });
        }

        outline[3]["video_practice_prompt"] = pack["video_practice_prompt"].clone();
        outline[3]["teacher_answer_or_criteria"] = pack["teacher_answer_or_criteria"].clone();
    }
    plan["lesson_quality"] = pack;
    plan["video_structure"] = json!({
        "parts": if id {["Pembuka","Isi","Penutup"]} else {["Introduction","Main","Closing"]},
        "intro": if id {"Tampilkan judul dan satu tujuan yang terukur; gunakan pertanyaan singkat untuk menyiapkan contoh."} else {"Show the title and one measurable objective; use a short question to set up the example."},
        "main": if id {"Jelaskan konsep dari satu bukti atau visual. Kerjakan contoh, beri jeda untuk berpikir, lalu jelaskan mengapa jawabannya benar."} else {"Explain the concept using one visual or piece of evidence. Work through the example, allow thinking time, then explain why the answer is correct."},
        "closing": if id {"Jawab tujuan pembuka, luruskan satu miskonsepsi dan ajukan latihan transfer dari worksheet."} else {"Answer the opening objective, address one misconception, and give a transfer task from the worksheet."},
        "voice_pacing": if id {"Kalimat pendek, jeda di pergantian ide, dan jeda latihan sesuai rencana. Tempo sintetis perlu ditinjau setelah render."} else {"Use short sentences and breathing room at idea changes. Check the actual voice and cue timing after rendering."}
    });
    plan["schema_version"] = json!(7);
    plan["learning_design"] = design;
    if let Some(section) = reference {
        plan["syllabus_reference"] = section;
    }
    plan["duration_format"] = json!(match (id, duration) {
        (true, 300) => "Ringkas",
        (true, 900) => "Praktikum / soal bertahap",
        (true, _) => "Konsep mendalam",
        (false, 300) => "Quick concept",
        (false, 900) => "Practical / multi-step",
        (false, _) => "Deep concept",
    });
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
    fn one_goal_one_question_and_matching_worksheet_follow_up() {
        let p = run(
            "Motion and forces",
            "en",
            Brief {
                syllabus_section_id: "ib-dp-phy-2025-01-1".into(),
                objective: "Explain the gradient of a velocity-time graph.".into(),
                audience: "First-year IB Physics students".into(),
                ..Brief::default()
            },
        );
        let q = &p["lesson_quality"];
        let focus = q["focus_question_number"].as_u64().unwrap() as usize;
        assert_eq!(q["audience"], "First-year IB Physics students");
        assert_eq!(q["learning_goal"], p["worksheet"]["learning_goal"]);
        assert_eq!(q["learning_goal"], p["outline"][0]["shared_learning_goal"]);
        assert_eq!(
            q["video_practice_prompt"],
            p["outline"][3]["video_practice_prompt"]
        );
        assert_eq!(
            q["video_practice_prompt"],
            p["worksheet"]["questions"][focus - 1]
        );
        assert_eq!(
            q["teacher_answer_or_criteria"],
            p["worksheet"]["answer_key"][focus - 1]
        );
        assert_eq!(
            q["reveal_after_pause_seconds"],
            p["outline"][3]["answer_pause_seconds"]
        );
        assert!(
            q["follow_up_question_numbers"]
                .as_array()
                .unwrap()
                .iter()
                .all(|n| n != &json!(focus))
        );
        assert_eq!(p["qa"]["can_publish"], false);
    }

    #[test]
    fn selected_idea_flows_into_packaging_and_timeline() {
        let a = run(
            "Bandul",
            "id",
            Brief {
                angle: "misconception".into(),
                duration_seconds: 600,
                audience: "SMP".into(),
                objective: "Jelaskan amplitudo.".into(),
                source_note: String::new(),
                source_label: String::new(),
                chapter_id: catalog::CHAPTER_ID.into(),
                syllabus_section_id: String::new(),
                depth: "intermediate".into(),
                bloom: String::new(),
                command: String::new(),
                supporting_goals: Vec::new(),
                narration: narration::Script::default(),
                worksheet: worksheet::Edits::default(),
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
        assert_eq!(end, 600);
        assert_eq!(a["outline"][0]["end_seconds"], 30);
        assert_eq!(a["outline"][4]["start_seconds"], 555);
        assert_eq!(a["outline"][3]["answer_pause_seconds"], 8);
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
    fn selected_book_chapter_reaches_description() {
        let p = run(
            "Waves",
            "en",
            Brief {
                chapter_id: "as9702-topic-08".into(),
                ..Brief::default()
            },
        );
        let description = p["packaging"]["description"].as_str().unwrap();
        assert!(description.contains("Read the companion chapter: https://sugeng-riyanto.github.io/ASA-Summaries/topic-08-waves.html"));
        assert!(!description.contains("topic-01-physical-quantities"));
        assert_eq!(p["book_chapter"]["source_fetched_by_app"], false);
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
