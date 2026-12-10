CREATE TABLE creator_plans (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    topic TEXT NOT NULL CHECK (char_length(btrim(topic)) BETWEEN 3 AND 160),
    language TEXT NOT NULL CHECK (language IN ('id', 'en')),
    status TEXT NOT NULL DEFAULT 'draft' CHECK (status = 'draft'),
    plan JSONB NOT NULL CHECK (jsonb_typeof(plan) = 'object'),
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
