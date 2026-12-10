CREATE TABLE voice_takes (
  id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  language text NOT NULL CHECK (language IN ('id','en')),
  style text NOT NULL CHECK (style IN ('casual','bright','pro','formal')),
  elapsed integer NOT NULL CHECK (elapsed BETWEEN 0 AND 185),
  created_at bigint NOT NULL DEFAULT ((extract(epoch FROM clock_timestamp()) * 1000)::bigint),
  mime text NOT NULL CHECK (mime IN ('audio/webm','audio/mp4','audio/ogg')),
  audio bytea NOT NULL CHECK (octet_length(audio) BETWEEN 100 AND 8388608)
);
