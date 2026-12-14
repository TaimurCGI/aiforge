-- D1 table for kit unlock counts. One row per post per day.
CREATE TABLE IF NOT EXISTS unlocks (
  post_id TEXT NOT NULL,
  day     TEXT NOT NULL,
  n       INTEGER NOT NULL DEFAULT 0,
  PRIMARY KEY (post_id, day)
);

-- Which post sent the most unlocks:
-- SELECT post_id, SUM(n) AS unlocks FROM unlocks GROUP BY post_id ORDER BY unlocks DESC;

