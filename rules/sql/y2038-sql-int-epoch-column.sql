CREATE TABLE sessions (
  id BIGINT PRIMARY KEY,
  # ruleid: y2038-sql-int-epoch-column
  created_at INT NOT NULL,
  # ruleid: y2038-sql-int-epoch-column
  `expires_ts` MEDIUMINT,
  # ruleid: y2038-sql-int-epoch-column
  "last_login_at" int4,
  # ok: y2038-sql-int-epoch-column
  updated_at BIGINT,
  # ok: y2038-sql-int-epoch-column
  retry_count INT,
  # ok: y2038-sql-int-epoch-column
  seen_at INT UNSIGNED,
  # ok: y2038-sql-int-epoch-column
  synced_at INTEGER NOT NULL
);
