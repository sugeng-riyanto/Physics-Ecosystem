ALTER TABLE voice_takes ADD COLUMN title text NOT NULL DEFAULT '' CHECK (char_length(title) <= 100);
ALTER TABLE voice_takes ADD COLUMN profile text NOT NULL DEFAULT 'original'
  CHECK (profile = 'original' OR (profile = 'american' AND language = 'en'));
ALTER TABLE voice_takes DROP CONSTRAINT voice_takes_mime_check;
ALTER TABLE voice_takes ADD CONSTRAINT voice_takes_mime_check
  CHECK (mime IN ('audio/webm','audio/mp4','audio/ogg','audio/wav'));
