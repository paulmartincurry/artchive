-- The numbers database (D1, free plan). One row per page someone opened; ev holds what they did there, in order.
CREATE TABLE IF NOT EXISTS v (
  d TEXT NOT NULL, id TEXT NOT NULL, t INTEGER, who TEXT, k INTEGER, c TEXT, dev TEXT, br TEXT, os TEXT, lang TEXT,
  ref TEXT, tag TEXT, path TEXT, act INTEGER, dep INTEGER, ev TEXT, pf TEXT, PRIMARY KEY (d, id)) WITHOUT ROWID;
CREATE TABLE IF NOT EXISTS salt (d TEXT PRIMARY KEY, s TEXT) WITHOUT ROWID;
CREATE TABLE IF NOT EXISTS extra (k TEXT PRIMARY KEY, v TEXT) WITHOUT ROWID;
