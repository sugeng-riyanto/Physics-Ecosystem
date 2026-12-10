//! Studio-authored learning goals. Syllabus command examples and Bloom stages are separate axes.
use serde::Deserialize;
use serde_json::{Value, json};
use std::{collections::BTreeMap, sync::OnceLock};

#[derive(Deserialize)]
struct Context {
    case: String,
    measure: String,
}
fn contexts() -> &'static BTreeMap<String, Context> {
    static TABLE: OnceLock<BTreeMap<String, Context>> = OnceLock::new();
    TABLE.get_or_init(|| {
        serde_json::from_str(include_str!("../data/objective-contexts.json"))
            .expect("valid lesson cases")
    })
}
fn make(command: &str, bloom: &str, c: &Context, id: bool) -> String {
    let scene = &c.case;
    let m = &c.measure;
    let extending = matches!(bloom, "analyze" | "evaluate" | "create");
    let suffix = match (id, bloom) {
        (true, "analyze") => "; bandingkan dua hasil dan jelaskan polanya",
        (true, "evaluate") => "; nilai batas kesimpulan berdasarkan bukti",
        (true, "create") => "; usulkan cara menguji hasilnya",
        (true, "understand") => "; jelaskan alasannya",
        (false, "analyze") => "; compare results and interpret one pattern",
        (false, "evaluate") => "; use evidence to judge a limitation",
        (false, "create") => "; propose a way to check the result",
        (false, "understand") => "; explain why it matters",
        _ => "",
    };
    let lower = command.to_lowercase();
    let base = if id {
        match lower.as_str() {
            "hitung" => format!("Hitung {m} dari data yang diberikan"),
            "identifikasi" => format!("Identifikasi besaran dan ciri penting pada {scene}"),
            "nyatakan" => format!("Nyatakan besaran dan satuan yang relevan pada {scene}"),
            "amati" => format!("Amati {scene} dan catat satu pola yang dapat dibuktikan"),
            "sajikan" => format!("Sajikan data dari {scene} dengan label dan satuan yang tepat"),
            "gambarkan" => format!("Gambarkan skema berlabel untuk {scene}"),
            "turunkan" => {
                format!("Turunkan hubungan yang relevan untuk {m} dan sebutkan asumsinya")
            }
            "terapkan" => format!("Terapkan konsep yang sesuai untuk menentukan {m}"),
            "bandingkan" => format!("Bandingkan dua kondisi pada {scene} berdasarkan data"),
            "analisis" | "telaah" => {
                format!("{command} data dari {scene} dan jelaskan satu hubungan antarabesaran")
            }
            "evaluasi" => {
                format!("Evaluasi apakah data dari {scene} cukup untuk mendukung kesimpulan")
            }
            "justifikasi" => format!("Justifikasi pilihan model untuk {scene} dengan satu bukti"),
            "rancang" => {
                format!("Rancang uji atau model untuk {scene} dengan variabel yang dinyatakan")
            }
            "simpulkan" => format!("Simpulkan pola pada {scene} berdasarkan data, bukan dugaan"),
            _ => format!("{command} fenomena pada {scene} menggunakan model yang sesuai"),
        }
    } else {
        match lower.as_str() {
            "calculate" | "determine" => format!("{command} {m} from the supplied data"),
            "identify" => format!("Identify the key variables in {scene}"),
            "state" => format!("State the relevant quantity and its unit for {scene}"),
            "describe" => format!("Describe what changes in {scene}"),
            "predict" => format!("Predict what changes in {scene} when one input is varied"),
            "compare" => format!("Compare two observations from {scene} using evidence"),
            "deduce" => format!("Deduce a relationship from the supplied evidence for {scene}"),
            "show (that)" => format!("Show, with working, how the data give {m}"),
            "draw" => format!("Draw a labelled diagram or graph for {scene}"),
            "analyse" | "analyze" => format!(
                "{command} the data for {scene} to identify a relationship between variables"
            ),
            "evaluate" => {
                format!("Evaluate whether the evidence for {scene} supports the conclusion")
            }
            "justify" => format!("Justify the choice of a model for {scene} using evidence"),
            "improve" => format!(
                "Improve a procedure or model for {scene} by addressing a source of uncertainty"
            ),
            "suggest" if bloom == "create" => {
                format!("Suggest a testable design for {scene} and specify a control")
            }
            "suggest" => format!("Suggest an explanation for {scene} and state how to test it"),
            "discuss" => format!("Discuss two explanations for {scene} and the evidence for each"),
            "design" => format!("Design a fair investigation using {scene}"),
            "apply" => format!("Apply a relevant relationship to find {m}"),
            _ => format!("Explain the observation in {scene} using an appropriate model"),
        }
    };
    finish(
        &base,
        if extending || bloom == "understand" {
            suffix
        } else {
            ""
        },
    )
}
fn finish(base: &str, suffix: &str) -> String {
    if base.chars().count() + suffix.chars().count() < 160 {
        return format!("{base}{suffix}.");
    }
    if base.chars().count() < 160 {
        return format!("{base}.");
    }
    let mut s = base.chars().take(155).collect::<String>();
    if let Some((before, _)) = s.rsplit_once(' ') {
        s = before.into();
    }
    format!("{}.", s.trim_end_matches([',', ';', ':']))
}
pub fn goal(
    reference: Option<&Value>,
    topic: &str,
    command: &str,
    bloom: &str,
    language: &str,
) -> String {
    let id = language == "id";
    if let Some(context) = reference
        .filter(|r| r["syllabus_language"] == language)
        .and_then(|r| r["section_id"].as_str())
        .and_then(|k| contexts().get(k))
    {
        return make(command, bloom, context, id);
    }
    let noun = topic.chars().take(77).collect::<String>();
    let base = if id {
        match bloom {
            "remember" | "understand" => {
                format!("Jelaskan satu konsep inti dari “{noun}” dengan contoh berlabel")
            }
            "evaluate" | "create" => {
                format!("Nilai pilihan model untuk “{noun}” dan usulkan cara mengujinya")
            }
            _ => {
                format!("Gunakan data atau diagram untuk menyelesaikan satu soal tentang “{noun}”")
            }
        }
    } else {
        match bloom {
            "remember" | "understand" => {
                format!("Explain one key idea in “{noun}” using a labelled example")
            }
            "evaluate" | "create" => {
                format!("Judge the evidence for a model of “{noun}” and propose a check")
            }
            _ => format!("Use data or a diagram to solve one problem on “{noun}”"),
        }
    };
    finish(&base, "")
}
pub fn case(reference: Option<&Value>, language: &str) -> Option<&'static str> {
    let r = reference.filter(|r| r["syllabus_language"] == language)?;
    Some(contexts().get(r["section_id"].as_str()?)?.case.as_str())
}

pub fn build_tasks(
    worksheet: &mut Value,
    reference: Option<&Value>,
    goal: &str,
    command: &str,
    bloom: &str,
    language: &str,
) {
    if worksheet["kind"] != "guided_worksheet" {
        return;
    }
    let Some(case) = case(reference, language) else {
        return;
    };
    let key = reference
        .and_then(|s| s["section_id"].as_str())
        .unwrap_or_default();
    if key == "cam-0625-26-28-02-1" && language == "en" {
        *worksheet.get_mut("scenario").unwrap() = json!(
            "A sealed, rigid container holds a fixed mass of gas. It is warmed from 22 °C to 55 °C. A metal strip next to it is free to expand when heated. These are original practice examples."
        );
        let lower = command.to_lowercase();
        let (q2, a2) = match lower.as_str() {
            "calculate" | "determine" => (
                "Calculate both gas temperatures in kelvin, using the syllabus conversion T = θ + 273.",
                "22 + 273 = 295 K; 55 + 273 = 328 K. The increase is 33 K.",
            ),
            "deduce" => (
                "Deduce what happens to the gas pressure as the container is warmed. Use particle collisions in your reasoning.",
                "It rises. At fixed mass and volume, faster particles collide with the walls more frequently and transfer more momentum per collision.",
            ),
            _ => (
                "Explain why the metal strip can become longer even though its particles do not grow.",
                "Heating increases the particles’ average kinetic energy. As their vibrations increase, the average spacing can increase. The individual particles do not expand.",
            ),
        };
        let (q3, a3) = if bloom == "create" {
            (
                "Suggest a safe comparison between a fixed-volume gas and a gas held at constant pressure. Identify the measurements that would distinguish the two models.",
                "Use supplied data or a simulation, not a heated sealed vessel. The fixed-volume case tracks pressure versus temperature; the constant-pressure case tracks volume versus temperature. Keep gas mass fixed in both cases.",
            )
        } else {
            (
                "A learner says heating makes each particle larger. Evaluate this claim using the two observations.",
                "The claim is incorrect. The rigid gas warms without a volume increase; particle motion increases. In the strip the mean spacing increases. Neither observation requires the particles themselves to grow.",
            )
        };
        let (q1, a1) = match command.to_lowercase().as_str() {
            "describe" => (
                "Describe the arrangement and motion of particles in the gas compared with the metal strip.",
                "Gas particles are well separated and move throughout the container. In the solid, closely packed particles vibrate about fixed positions.",
            ),
            "state" => (
                "State what is held constant when the sealed gas is warmed.",
                "The mass of gas and the volume of its rigid container.",
            ),
            "explain" => (
                "Explain how a gas pushes on the walls of a container.",
                "Moving particles collide with the walls and exert a force. Pressure is this force per unit area.",
            ),
            _ => (
                "Identify which gas variables are held constant during the warming.",
                "The mass of gas and the volume of the rigid container.",
            ),
        };
        worksheet["questions"] = json!([q1, q2, q3]);
        worksheet["answer_key"] = json!([a1, a2, a3]);
        worksheet["kind"] = json!("worked_example");
        return;
    }
    let id = language == "id";
    let quant = matches!(
        command.to_lowercase().as_str(),
        "calculate" | "determine" | "show (that)" | "hitung" | "turunkan"
    );
    worksheet["scenario"] = json!(if id {
        format!(
            "Skenario latihan: {case}. Gunakan contoh yang dipilih guru atau data berlabel; jika angka tidak tersedia, tambahkan data sebelum dibagikan."
        )
    } else {
        format!(
            "Practice case: {case}. Use the teacher's chosen diagram or labelled data; supply numerical values before sharing if the task requires them."
        )
    });
    worksheet["questions"] = if id {
        let third = if bloom == "create" {
            "Rancang cara menguji hasil atau klaimmu; sebutkan satu variabel yang harus dikendalikan."
        } else {
            "Tinjau kesimpulanmu. Bukti apa yang paling kuat dan satu keterbatasan apa yang perlu disebut?"
        };
        json!([
            format!("Identifikasi dua hal yang perlu diamati pada {case}."),
            format!(
                "{} {}",
                goal,
                if quant {
                    "Tunjukkan langkah dan satuan."
                } else {
                    "Tunjukkan satu bukti dari contoh."
                }
            ),
            third
        ])
    } else {
        let third = if bloom == "create" {
            "Design a way to test your result or claim; state one variable to control."
        } else {
            "Review your conclusion. Which evidence is most persuasive, and what is one limitation?"
        };
        json!([
            format!("Identify two relevant observations or variables in {case}."),
            format!(
                "{} {}",
                goal,
                if quant {
                    "Show your working and units."
                } else {
                    "Cite one piece of evidence from the example."
                }
            ),
            third
        ])
    };
    worksheet["answer_key"] = if id {
        json!([
            format!(
                "Jawaban dapat bervariasi. Kedua hal harus dapat diamati atau relevan terhadap {case}."
            ),
            if quant {
                "Periksa model atau persamaan, substitusi data, satuan dan pembulatan. Isikan hasil numerik dari data yang dipilih guru."
            } else {
                "Periksa kecocokan kesimpulan dengan contoh dan hubungan sebab atau pola yang ditunjukkan."
            },
            if bloom == "create" {
                "Terima uji yang dapat diulang, dengan kontrol relevan serta pengamatan yang dapat membedakan hasil."
            } else {
                "Terima kesimpulan yang menyebut bukti spesifik dan menjelaskan dampak keterbatasan."
            }
        ])
    } else {
        json!([
            format!(
                "Accept observations or variables that are measurable or directly relevant to {case}."
            ),
            if quant {
                "Check the chosen model, substitution, units and rounding. Supply the numerical result for the teacher's selected data."
            } else {
                "Check that the reasoning fits the selected case and explicitly links to the cited evidence."
            },
            if bloom == "create" {
                "Accept a repeatable test with a relevant control and an observation that can distinguish outcomes."
            } else {
                "Accept an evidence-based judgement that explains the effect of one specific limitation."
            }
        ])
    };
    match bloom {
        "remember" | "understand" => {
            worksheet["questions"][0] = json!(goal);
            worksheet["questions"][1] = json!(if id {
                "Gunakan satu pengamatan untuk memprediksi apa yang berubah jika satu kondisi diubah."
            } else {
                "Use one observation to predict the effect of changing one condition."
            });
        }
        "evaluate" | "create" => {
            worksheet["questions"][1] = json!(if id {
                "Ringkas pola dari contoh atau data sebelum menilai model. Sebutkan satu bukti."
            } else {
                "Summarise a pattern in the supplied evidence before judging the model. Cite one observation."
            });
            worksheet["questions"][2] = json!(goal);
        }
        _ => {}
    }
}

pub const BLOOM_ORDER: [&str; 6] = [
    "remember",
    "understand",
    "apply",
    "analyze",
    "evaluate",
    "create",
];
#[derive(Clone, Debug, serde::Serialize, Deserialize)]
pub struct SupportingGoal {
    pub depth: String,
    pub bloom: String,
    pub command: String,
}
pub fn variants(reference: Option<&Value>, topic: &str, language: &str) -> Vec<Value> {
    let mut variants = Vec::new();
    for depth in ["basic", "intermediate", "advanced"] {
        let design = crate::learning::build(reference, depth, language);
        if let Some(verbs) = design["commands"].as_array() {
            for (bloom, label) in crate::narration::processes(depth, language == "id") {
                for cmd in verbs.iter().filter_map(Value::as_str) {
                    variants.push(
                        json!({"depth":depth,"bloom":bloom,"bloom_label":label,"command":cmd,
                    "goal":goal(reference,topic,cmd,bloom,language)}),
                    );
                }
            }
        }
    }
    variants
}
pub fn supports_valid(
    chosen: &[SupportingGoal],
    reference: Option<&Value>,
    depth: &str,
    primary: &str,
    language: &str,
) -> bool {
    if chosen.len() > 2 {
        return false;
    }
    let primary = if primary.is_empty() {
        crate::narration::processes(depth, language == "id")[0].0
    } else {
        primary
    };
    let mut seen = std::collections::HashSet::from([primary]);
    let options = variants(reference, "Topic", language);
    chosen.iter().all(|g| {
        seen.insert(g.bloom.as_str())
            && options.iter().any(|v| {
                v["depth"] == g.depth && v["bloom"] == g.bloom && v["command"] == g.command
            })
    })
}
pub fn options(reference: &Value, language: &str) -> Value {
    let variants = variants(
        Some(reference),
        reference["section"].as_str().unwrap_or_default(),
        language,
    );
    let key = reference["section_id"].as_str().unwrap_or_default();
    let anchor = if key == "cam-0625-26-28-02-1" {
        Some("https://www.cambridgeinternational.org/Images/697209-2026-2028-syllabus.pdf#page=19")
    } else {
        reference["source_url"].as_str()
    };
    json!({"section":reference,"language":language,"variants":variants,"objective_source":anchor,
        "case":reference["syllabus_language"].as_str().filter(|l|*l==language).and_then(|_|contexts().get(key)).map(|c|&c.case)})
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn every_catalogue_section_has_explicit_context_and_variants_for_all_allowed_choices() {
        let mut count = 0;
        let mut keys = 0;
        for s in crate::syllabi::index().as_array().unwrap() {
            let l = s["language"].as_str().unwrap();
            for t in s["topics"].as_array().unwrap() {
                for sec in t["sections"].as_array().unwrap() {
                    let id = sec["id"].as_str().unwrap();
                    assert!(
                        contexts()
                            .get(id)
                            .is_some_and(|c| c.case.len() > 15 && c.measure.len() > 8),
                        "{id}"
                    );
                    keys += 1;
                    let r = crate::syllabi::section(id).unwrap();
                    let o = options(&r, l);
                    let rows = o["variants"].as_array().unwrap();
                    assert!(rows.len() >= 12, "{id}");
                    let unique: std::collections::HashSet<_> = rows
                        .iter()
                        .map(|v| {
                            (
                                v["depth"].as_str(),
                                v["bloom"].as_str(),
                                v["command"].as_str(),
                            )
                        })
                        .collect();
                    assert_eq!(rows.len(), unique.len());
                    for v in rows {
                        let g = v["goal"].as_str().unwrap();
                        assert!((30..=160).contains(&g.chars().count()), "{id}: {g}");
                        assert!(!g.contains("in the context of"));
                    }
                    count += rows.len();
                }
            }
        }
        assert_eq!(keys, contexts().len());
        assert!(count > 3600);
    }
    #[test]
    fn thermal_example_is_concrete_and_preserves_calc_and_explain() {
        let r = crate::syllabi::section("cam-0625-26-28-02-1").unwrap();
        let calc = goal(Some(&r), "ignored", "Calculate", "apply", "en");
        let exp = goal(Some(&r), "ignored", "Explain", "analyze", "en");
        assert!(calc.contains("Kelvin temperature"));
        assert!(exp.contains("rigid container"));
        assert_ne!(calc, exp);
    }
}
