use serde_json::{Value, json};

pub const CHANNEL_ID: &str = "UCwWKL24pCVZB0EgMgQkN8vA";
pub const CHAPTER_ID: &str = "as9702-topic-01";

pub fn target() -> Value {
    json!({
        "channel_id": CHANNEL_ID,
        "channel_name": "Physics Ecosystem",
        "studio_url": "https://studio.youtube.com/channel/UCwWKL24pCVZB0EgMgQkN8vA",
        "state": "target_only",
        "requires_owner_approval": true,
        "publishing_enabled": false
    })
}

const NOTES_BASE: &str = "https://sugeng-riyanto.github.io/ASA-Summaries/";
const CHAPTERS: &[(&str, &str, &str, &str)] = &[
    (
        "as9702-topic-01",
        "topic-01-physical-quantities.html",
        "Physical Quantities & Units",
        "Besaran Fisika dan Satuan",
    ),
    (
        "as9702-topic-02",
        "topic-02-kinematics.html",
        "Kinematics & Accelerated Motion",
        "Kinematika dan Gerak Dipercepat",
    ),
    (
        "as9702-topic-03",
        "topic-03-dynamics.html",
        "Dynamics",
        "Dinamika",
    ),
    (
        "as9702-topic-04",
        "topic-04-forces-density-pressure.html",
        "Forces, Density & Pressure",
        "Gaya, Massa Jenis, dan Tekanan",
    ),
    (
        "as9702-topic-05",
        "topic-05-work-energy-power.html",
        "Work, Energy & Power",
        "Usaha, Energi, dan Daya",
    ),
    (
        "as9702-topic-06",
        "topic-06-momentum.html",
        "Momentum & Collisions",
        "Momentum dan Tumbukan",
    ),
    (
        "as9702-topic-07",
        "topic-07-matter-materials.html",
        "Matter & Materials",
        "Zat dan Material",
    ),
    (
        "as9702-topic-08",
        "topic-08-waves.html",
        "Waves",
        "Gelombang",
    ),
    (
        "as9702-topic-09",
        "topic-09-superposition.html",
        "Superposition & Stationary Waves",
        "Superposisi dan Gelombang Stasioner",
    ),
    (
        "as9702-topic-10",
        "topic-10-electricity.html",
        "Electricity: Current, p.d. & Resistance",
        "Listrik: Arus, Beda Potensial, dan Hambatan",
    ),
    (
        "as9702-topic-11",
        "topic-11-dc-circuits.html",
        "D.C. Circuits",
        "Rangkaian Arus Searah",
    ),
    (
        "as9702-topic-12",
        "topic-12-atomic-particles.html",
        "Atomic Structure & Particle Physics",
        "Struktur Atom dan Fisika Partikel",
    ),
    (
        "a9702-topic-13",
        "topic-13-circular-motion.html",
        "Motion in a Circle",
        "Gerak Melingkar",
    ),
    (
        "a9702-topic-14",
        "topic-14-gravitational-fields.html",
        "Gravitational Fields",
        "Medan Gravitasi",
    ),
    (
        "a9702-topic-15",
        "topic-15-thermal-physics.html",
        "Thermal Physics & Temperature",
        "Fisika Termal dan Suhu",
    ),
    (
        "a9702-topic-16",
        "topic-16-ideal-gases.html",
        "Ideal Gases",
        "Gas Ideal",
    ),
    (
        "a9702-topic-17",
        "topic-17-thermodynamics.html",
        "Thermodynamics",
        "Termodinamika",
    ),
    (
        "a9702-topic-18",
        "topic-18-oscillations.html",
        "Oscillations",
        "Osilasi",
    ),
    (
        "a9702-topic-19",
        "topic-19-electric-fields.html",
        "Electric Fields & Coulomb's Law",
        "Medan Listrik dan Hukum Coulomb",
    ),
    (
        "a9702-topic-20",
        "topic-20-capacitance.html",
        "Capacitance",
        "Kapasitansi",
    ),
    (
        "a9702-topic-21",
        "topic-21-magnetic-fields.html",
        "Magnetic Fields & Electromagnetism",
        "Medan Magnet dan Elektromagnetisme",
    ),
    (
        "a9702-topic-22",
        "topic-22-charged-particles.html",
        "Motion of Charged Particles",
        "Gerak Partikel Bermuatan",
    ),
    (
        "a9702-topic-23",
        "topic-23-electromagnetic-induction.html",
        "Electromagnetic Induction",
        "Induksi Elektromagnetik",
    ),
    (
        "a9702-topic-24",
        "topic-24-alternating-currents.html",
        "Alternating Currents",
        "Arus Bolak-Balik",
    ),
    (
        "a9702-topic-25",
        "topic-25-quantum-physics.html",
        "Quantum Physics",
        "Fisika Kuantum",
    ),
    (
        "a9702-topic-26",
        "topic-26-nuclear-physics.html",
        "Nuclear Physics",
        "Fisika Nuklir",
    ),
    (
        "a9702-topic-27",
        "topic-27-medical-physics.html",
        "Medical Physics & Imaging",
        "Fisika Medis dan Pencitraan",
    ),
    (
        "a9702-topic-28",
        "topic-28-astronomy-cosmology.html",
        "Astronomy & Cosmology",
        "Astronomi dan Kosmologi",
    ),
    (
        "9702-practical-p1",
        "topic-P1-practical-skills.html",
        "Practical Work & Experimental Skills",
        "Praktikum dan Keterampilan Eksperimen",
    ),
];

pub fn known_chapter(key: &str) -> bool {
    CHAPTERS.iter().any(|row| row.0 == key)
}

fn title(index: usize, name: &str, language: &str) -> String {
    if index == 28 {
        return format!("P1: {name}");
    }
    let prefix = if language == "id" { "Topik" } else { "Topic" };
    format!("{prefix} {:02}: {name}", index + 1)
}

pub fn chapter(key: &str, language: &str) -> Option<Value> {
    let (i, &(_, file, en, id)) = CHAPTERS.iter().enumerate().find(|(_, row)| row.0 == key)?;
    let book = match i {
        0..=11 => "AS Level Physics 9702",
        12..=27 => "A Level Physics 9702",
        _ => "AS & A Level Physics 9702",
    };
    let mut chapter = json!({
        "chapter_id": key,
        "book": book,
        "chapter": title(i, if language == "id" { id } else { en }, language),
        "reading_url": format!("{NOTES_BASE}{file}"),
        "source_fetched_by_app": false
    });
    if key == CHAPTER_ID {
        let en = "https://www.youtube.com/watch?v=VkpriA4EkaU";
        let id = "https://www.youtube.com/watch?v=TsJfGYccRJQ";
        chapter["companion_videos"] = json!({"en": en, "id": id});
        chapter["existing_video_for_language"] = json!(if language == "id" { id } else { en });
    }
    Some(chapter)
}

pub fn index() -> Vec<Value> {
    CHAPTERS
        .iter()
        .map(|row| {
            json!({
                "id": row.0,
                "en": chapter(row.0, "en"),
                "id_locale": chapter(row.0, "id"),
            })
        })
        .collect()
}

fn html(value: &str) -> String {
    value
        .replace('&', "&amp;")
        .replace('<', "&lt;")
        .replace('>', "&gt;")
        .replace('"', "&quot;")
}

pub fn options_html() -> String {
    let mut out = String::new();
    for (i, &(id, _, en, ind)) in CHAPTERS.iter().enumerate() {
        match i {
            0 => out.push_str("<optgroup label=\"Cambridge AS Level Physics 9702\">"),
            12 => out.push_str("</optgroup><optgroup label=\"Cambridge A Level Physics 9702\">"),
            28 => out.push_str(
                "</optgroup><optgroup label=\"Practical work\" data-label=\"bookPractical\">",
            ),
            _ => (),
        }
        out.push_str(&format!(
            "<option value=\"{}\" data-book-en=\"{}\" data-book-id=\"{}\">{}</option>",
            html(id),
            html(&title(i, en, "en")),
            html(&title(i, ind, "id")),
            html(&title(i, en, "en")),
        ));
    }
    out.push_str("</optgroup>");
    out
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn catalogue_keeps_legacy_links_and_never_publishes() {
        assert!(chapter("unknown", "id").is_none());
        assert_eq!(index().len(), 29);
        let waves = chapter("as9702-topic-08", "en").unwrap();
        assert_eq!(waves["chapter"], "Topic 08: Waves");
        assert_eq!(
            waves["reading_url"],
            format!("{NOTES_BASE}topic-08-waves.html")
        );
        assert!(waves.get("existing_video_for_language").is_none());
        assert!(options_html().contains("Work, Energy &amp; Power"));
        let a = chapter(CHAPTER_ID, "id").unwrap();
        let b = chapter(CHAPTER_ID, "en").unwrap();
        assert_eq!(a["reading_url"], b["reading_url"]);
        assert_ne!(
            a["existing_video_for_language"],
            b["existing_video_for_language"]
        );
        assert_eq!(target()["channel_id"], CHANNEL_ID);
        assert_eq!(target()["publishing_enabled"], false);
    }
}
