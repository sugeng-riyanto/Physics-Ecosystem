use serde_json::{Value, json};
use std::sync::OnceLock;

pub fn index() -> &'static Value {
    static INDEX: OnceLock<Value> = OnceLock::new();
    INDEX.get_or_init(|| {
        serde_json::from_str(include_str!("../data/syllabi.json")).expect("valid syllabus index")
    })
}

pub fn section(id: &str) -> Option<Value> {
    if id.is_empty() {
        return None;
    }
    for syllabus in index().as_array()? {
        for topic in syllabus["topics"].as_array()? {
            if let Some(section) = topic["sections"].as_array()?.iter().find(|s| s["id"] == id) {
                return Some(json!({
                    "syllabus_id": syllabus["id"], "syllabus": syllabus["title"],
                    "syllabus_language": syllabus["language"],
                    "topic": topic["title"], "section_id": id, "section": section["title"],
                    "source_url": syllabus["source_url"],
                    "alignment": "planning_map_not_verified",
                    "practical_task": section["practical_task"],
                    "practical_evidence": section["practical_evidence"]
                }));
            }
        }
    }
    None
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::collections::HashSet;

    #[test]
    fn syllabus_sources_and_checklist_items_are_valid() {
        let syllabi = index().as_array().unwrap();
        assert_eq!(syllabi.len(), 11);
        let csca = syllabi
            .iter()
            .find(|s| s["id"] == "csca-physics-2025")
            .unwrap();
        assert_eq!(csca["group"], "csca");
        assert_eq!(
            csca["topics"]
                .as_array()
                .unwrap()
                .iter()
                .filter(|t| t["practical"] != true)
                .count(),
            5
        );
        let tka = syllabi.iter().find(|s| s["id"] == "id-tka-fisika").unwrap();
        assert_eq!(tka["group"], "indonesia");
        assert_eq!(
            tka["topics"]
                .as_array()
                .unwrap()
                .iter()
                .filter(|t| t["practical"] != true)
                .count(),
            6
        );
        let mut sections = HashSet::new();
        for syllabus in syllabi {
            let id = syllabus["id"].as_str().unwrap();
            let expected =
                if id.starts_with("cam-") || id.starts_with("ib-") || id.starts_with("csca-") {
                    "en"
                } else {
                    "id"
                };
            assert_eq!(syllabus["language"], expected);
            assert!(
                syllabus["source_url"]
                    .as_str()
                    .unwrap()
                    .starts_with("https://")
            );
            let topics = syllabus["topics"].as_array().unwrap();
            assert!(topics.len() >= 3);
            let practicals = topics
                .iter()
                .filter(|t| t["practical"] == true)
                .collect::<Vec<_>>();
            assert_eq!(practicals.len(), 1);
            for entry in practicals[0]["sections"].as_array().unwrap() {
                assert!(entry["practical_task"].as_str().unwrap().len() > 10);
                assert!(entry["practical_evidence"].as_str().unwrap().len() > 10);
            }
            for topic in topics {
                let items = topic["sections"].as_array().unwrap();
                assert!(items.len() >= 2);
                for item in items {
                    let id = item["id"].as_str().unwrap();
                    assert!(sections.insert(id), "duplicate: {id}");
                    assert_eq!(section(id).unwrap()["topic"], topic["title"]);
                }
            }
        }
        assert!(section("not-valid").is_none());
        assert_eq!(
            section("id-cp-fisika-05-4").unwrap()["section"],
            "Pilih contoh penerapan fisika modern atau teknologi digital"
        );
        assert_eq!(
            section("csca-physics-2025-05-1").unwrap()["syllabus_language"],
            "en"
        );
    }
}
