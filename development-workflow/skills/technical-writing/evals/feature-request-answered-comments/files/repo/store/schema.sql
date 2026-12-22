CREATE TABLE comments (
  id         INTEGER PRIMARY KEY,
  pr         INTEGER NOT NULL,
  author     TEXT    NOT NULL,
  body       TEXT    NOT NULL,
  created_at TEXT    NOT NULL,
  parent_id  INTEGER REFERENCES comments(id)
);
