CREATE TABLE orders (
  # ruleid: y2038-sql-mysql-timestamp
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  # ruleid: y2038-sql-mysql-timestamp
  `shipped` timestamp NULL,
  # ok: y2038-sql-mysql-timestamp
  updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
  # ok: y2038-sql-mysql-timestamp
  paid_at TIMESTAMP WITH TIME ZONE,
  # ok: y2038-sql-mysql-timestamp
  synced_at TIMESTAMPTZ,
  # ok: y2038-sql-mysql-timestamp
  "pg_created_at" timestamp
);
