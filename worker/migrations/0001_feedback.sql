-- Feedback, message board and site receipts for aibuilderx.org (see site/README.md, "Feedback").
-- Privacy: no IP address, no cookie, no full user agent; dates are stored to the day only.

CREATE TABLE IF NOT EXISTS feedback (
  id        INTEGER PRIMARY KEY AUTOINCREMENT,
  day       TEXT    NOT NULL,                 -- YYYY-MM-DD (UTC)
  kind      TEXT    NOT NULL CHECK (kind IN ('page', 'message', 'receipt')),
  lang      TEXT    NOT NULL DEFAULT 'zh',
  page      TEXT,                             -- site path the feedback is about
  rating    TEXT,                             -- page: up | down
  reason    TEXT,                             -- page: why it did not help
  type      TEXT,                             -- message: suggestion | question | share | other
  nickname  TEXT,                             -- message: optional display name
  body      TEXT,                             -- free text, redacted on arrival
  public_ok INTEGER NOT NULL DEFAULT 0,       -- message: the writer agreed to public display
  data      TEXT,                             -- receipt: JSON of the choice fields
  status    TEXT    NOT NULL DEFAULT 'new',   -- new | pending | approved | hidden | spam | done
  reply     TEXT,                             -- maintainer reply, shown with approved messages
  reply_day TEXT
);

CREATE INDEX IF NOT EXISTS idx_feedback_kind_status ON feedback (kind, status, id);
CREATE INDEX IF NOT EXISTS idx_feedback_day ON feedback (day);

-- Aggregate counters only: one row per day and name, e.g. "copy_prompt" or "read:llms_full:claude".
CREATE TABLE IF NOT EXISTS counters (
  day  TEXT    NOT NULL,
  name TEXT    NOT NULL,
  n    INTEGER NOT NULL DEFAULT 0,
  PRIMARY KEY (day, name)
);
