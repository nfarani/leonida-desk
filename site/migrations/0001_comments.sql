-- Reader comments (operator decision, 10 Dec 2026). Every comment is held as 'pending' until the
-- editor approves it on /moderate/. No accounts, no emails: a display name, the text and a salted
-- hash of the sender's IP address, used only to rate-limit and block spam.
CREATE TABLE comments (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  slug TEXT NOT NULL,
  name TEXT NOT NULL,
  body TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'pending' CHECK (status IN ('pending', 'approved', 'rejected')),
  ip_hash TEXT,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now')),
  moderated_at TEXT
);
CREATE INDEX comments_slug_status ON comments (slug, status, created_at);
CREATE INDEX comments_status ON comments (status, created_at);
CREATE INDEX comments_ip ON comments (ip_hash, created_at);
