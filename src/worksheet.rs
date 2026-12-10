use serde::{Deserialize, Serialize};
use serde_json::{Value, json};

#[derive(Clone, Debug, Default, Deserialize, Serialize)]
#[serde(default)]
pub struct Edits {
    pub scenario: String,
    pub questions: Vec<String>,
    pub answers: Vec<String>,
}
impl Edits {
    pub fn valid(&self) -> bool {
        let sane = |s: &str| {
            s.chars().count() <= 1500
                && !s
                    .chars()
                    .any(|c| c.is_control() && c != '\n' && c != '\r' && c != '\t')
        };
        sane(&self.scenario)
            && (self.questions.is_empty() && self.answers.is_empty()
                || self.questions.len() == 3
                    && self.answers.len() == 3
                    && self
                        .questions
                        .iter()
                        .chain(&self.answers)
                        .all(|s| !s.trim().is_empty() && sane(s)))
    }
}

/// Drafts are original tasks, never reconstructions of examination questions.
pub fn build(
    topic: &str,
    section: &str,
    goal: &str,
    bloom: &str,
    command: &str,
    id: bool,
    edits: &Edits,
) -> Value {
    let (scenario, q1, a1, q2, a2, q3, a3) = match (id, section) {
        (false, "cam-9702-25-27-01-2" | "cam-9702-25-27-01-3") => (
            "A student times ten swings of a pendulum three times: 19.8 s, 20.0 s and 20.2 s. Treat these readings as practice data.",
            "Identify the quantity being measured and its unit.",
            "The time for ten oscillations, measured in seconds.",
            "Calculate the mean period of one oscillation.",
            "Mean time for ten oscillations = 20.0 s. Divide by ten: period = 2.00 s.",
            "Use half the range to estimate the uncertainty in the mean period using this simple classroom method. Justify timing ten swings rather than one.",
            "Half-range for ten swings = 0.20 s; divide by ten for ±0.02 s per swing. Timing more swings reduces the fractional impact of a similar start/stop timing uncertainty; it does not remove systematic error.",
        ),
        (false, "ib-dp-phy-2025-01-1" | "ib-dp-phy-2025-01-3") => (
            "A dynamics cart moves along a straight track. Its signed velocity changes from +0.40 m/s to +1.60 m/s over 3.0 s. The velocity–time trace is a straight line between those points.",
            "Identify what the gradient of this velocity–time graph represents.",
            "Acceleration along the track.",
            "Calculate the acceleration and the displacement over the interval.",
            "Acceleration = (1.60 − 0.40)/3.0 = +0.40 m/s². Area beneath the straight line = (0.40 + 1.60) × 3.0 / 2 = +3.0 m.",
            "A second trace has the same end velocities and duration but curves above the original line. Evaluate the claim that the displacement must be the same.",
            "The claim is false. The area under the curved trace is larger if it is above the original between the endpoints. Its average acceleration is unchanged because the net velocity change and duration are the same.",
        ),
        (true, _) => (
            "Gunakan contoh asli dari pelajaran atau pengamatan aman yang dipilih guru. Jika memakai data simulasi, tandai sebagai simulasi.",
            "Pilih satu besaran, objek atau gagasan inti dari contoh. Jelaskan cara mengenalinya.",
            "Terima jawaban yang menyebutkan unsur relevan dan ciri pembeda yang sesuai dengan contoh.",
            "Ubah satu kondisi pada contoh. Prediksi hasilnya dan jelaskan alasanmu menggunakan konsep dari pelajaran.",
            "Cek prediksi yang konsisten, alasan yang menghubungkan perubahan dengan konsep, serta satuan bila relevan.",
            "Usulkan cara menguji prediksimu. Sebutkan satu hal yang harus dikendalikan dan satu keterbatasan.",
            "Cari prosedur yang dapat diulang, kontrol yang relevan, dan keterbatasan yang menjelaskan bagaimana hasil dapat terpengaruh.",
        ),
        _ => (
            "Use the original example from the lesson or a safe teacher-selected observation. Label simulated data as simulated.",
            "Identify one key quantity, object or idea in the example. Explain how you recognise it.",
            "Accept a relevant choice and an identifying feature consistent with the example.",
            "Change one condition in the example. Predict the outcome and explain your reasoning using the lesson concept.",
            "Check for a consistent prediction and a causal explanation linking the changed condition to the outcome, with units where relevant.",
            "Propose a test of your prediction. State one control and one limitation.",
            "Look for a repeatable procedure, a relevant control and a limitation that explains how the result may be affected.",
        ),
    };
    let worked = !id
        && matches!(
            section,
            "cam-9702-25-27-01-2"
                | "cam-9702-25-27-01-3"
                | "ib-dp-phy-2025-01-1"
                | "ib-dp-phy-2025-01-3"
        );
    let focus = match (id, bloom) {
        (true, "remember" | "understand") => "Fokus: pengenalan konsep",
        (true, "evaluate" | "create") => "Fokus: evaluasi bukti atau rancangan",
        (true, _) => "Fokus: penerapan dan analisis",
        (false, "remember" | "understand") => "Focus: identify and explain",
        (false, "evaluate" | "create") => "Focus: evaluate evidence or design a test",
        _ => "Focus: apply and analyse",
    };
    let focus_item = match bloom {
        "remember" | "understand" => 1,
        "evaluate" | "create" => 3,
        _ => 2,
    };
    let questions = if edits.questions.is_empty() {
        vec![q1, q2, q3]
    } else {
        edits.questions.iter().map(|s| s.trim()).collect()
    };
    let answers = if edits.answers.is_empty() {
        vec![a1, a2, a3]
    } else {
        edits.answers.iter().map(|s| s.trim()).collect()
    };
    let scenario = if edits.scenario.trim().is_empty() {
        scenario
    } else {
        edits.scenario.trim()
    };
    json!({
        "topic":topic, "learning_goal":goal, "bloom":bloom, "command":command,
        "focus":focus, "focus_item":focus_item, "scenario":scenario,
        "kind":if worked { "worked_example" } else { "guided_worksheet" },
        "questions":questions, "answer_key":answers
    })
}
