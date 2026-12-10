-- Older plans do not have a catalogue combination yet and remain readable.
CREATE UNIQUE INDEX creator_plans_narration_draft_key_uq
    ON creator_plans ((plan->'draft_key'))
    WHERE plan ? 'draft_key';
