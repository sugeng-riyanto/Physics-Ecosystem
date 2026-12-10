CREATE TABLE IF NOT EXISTS hub_user(
 id BIGINT PRIMARY KEY, name TEXT NOT NULL, role TEXT NOT NULL CHECK(role IN ('teacher','student'))
);
CREATE TABLE IF NOT EXISTS hub_class(
 id BIGINT PRIMARY KEY, label TEXT NOT NULL, teacher_id BIGINT NOT NULL REFERENCES hub_user(id)
);
CREATE TABLE IF NOT EXISTS hub_enrollment(
 class_id BIGINT REFERENCES hub_class(id), student_id BIGINT REFERENCES hub_user(id),
 PRIMARY KEY(class_id,student_id)
);
CREATE TABLE IF NOT EXISTS hub_session (
 token UUID PRIMARY KEY DEFAULT gen_random_uuid(), user_id BIGINT NOT NULL REFERENCES hub_user(id),
 expires_at TIMESTAMPTZ NOT NULL DEFAULT (now() + interval '2 hours')
);
CREATE TABLE IF NOT EXISTS hub_progress (
 class_id BIGINT NOT NULL, student_id BIGINT NOT NULL,
 activity TEXT NOT NULL DEFAULT 'not_started' CHECK(activity IN ('not_started','studied','practised')),
 evidence TEXT NOT NULL DEFAULT '' CHECK(char_length(evidence)<=600),
 outcome TEXT NOT NULL DEFAULT 'pending' CHECK(outcome IN ('pending','revisit','mastered')),
 feedback TEXT NOT NULL DEFAULT '' CHECK(char_length(feedback)<=600),
 score SMALLINT CHECK(score BETWEEN 0 AND 27),
 updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
 PRIMARY KEY(class_id,student_id),
 FOREIGN KEY(class_id,student_id) REFERENCES hub_enrollment(class_id,student_id)
);
INSERT INTO hub_user VALUES (10,'Demo Teacher A','teacher'), (20,'Demo Teacher B','teacher'),
 (100,'Demo Student A1','student'),(101,'Demo Student A2','student'),(200,'Demo Student B1','student') ON CONFLICT DO NOTHING;
INSERT INTO hub_class VALUES (1,'IGCSE Practice A',10),(2,'IGCSE Practice B',20) ON CONFLICT DO NOTHING;
INSERT INTO hub_enrollment VALUES (1,100),(1,101),(2,200) ON CONFLICT DO NOTHING;
