CREATE SEQUENCE IF NOT EXISTS franchise_id_seq START 1;

CREATE TABLE IF NOT EXISTS franchise (
  franchise_id INTEGER PRIMARY KEY DEFAULT nextval('franchise_id_seq'),
  name VARCHAR,
  city VARCHAR,
  start_date DATE
);