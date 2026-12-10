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

pub fn chapter(key: &str, language: &str) -> Option<Value> {
    if key != CHAPTER_ID {
        return None;
    }
    let id = language == "id";
    Some(json!({
        "chapter_id": CHAPTER_ID,
        "book": "AS Level Physics 9702",
        "chapter": if id { "Topik 01: Besaran Fisika dan Satuan" } else { "Topic 01: Physical Quantities and Units" },
        "reading_url": "https://sugeng-riyanto.github.io/ASA-Summaries/topic-01-physical-quantities.html",
        "companion_videos": {
            "en": "https://www.youtube.com/watch?v=VkpriA4EkaU",
            "id": "https://www.youtube.com/watch?v=TsJfGYccRJQ"
        },
        "existing_video_for_language": if id { "https://www.youtube.com/watch?v=TsJfGYccRJQ" }
            else { "https://www.youtube.com/watch?v=VkpriA4EkaU" },
        "source_fetched_by_app": false
    }))
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn only_known_chapter_is_bound_and_target_never_publishes() {
        assert!(chapter("unknown", "id").is_none());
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
